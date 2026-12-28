// Pure reducer of the learner's state for lot B (docs/quant_academy/V2.md §5): settings, notions (mastery
// level and FSRS review state), items already seen, practice, quizzes, tests of what is known already,
// chapters set aside and active-time blocks. Replaying the same events always gives the same state, whatever order they are read in: no clock, no I/O.
//
// Notion levels (synthèse §2.5):
//   découverte  at least one card of the notion seen
//   en cours    at least one right answer
//   acquise     2 clean successes in a row, each on a variant never seen before (clean: right at the first
//               try, no hint, no solution, not « Au hasard »)
//   solide      a clean success in a review at least 7 days after the previous review (or the first
//               sighting), once acquise; a solide notion missed in a review goes back to acquise.
// Prediction cards (« Prédire ») are graded but do not count for mastery (synthèse §2.3).
//
// Review schedule (synthèse §2.6): a notion enters the queue the day it is first seen, its first review is
// due the next day; then FSRS. An error made with « Sûr » (lesson, practice) brings it back the next day;
// a quiz error makes it due at once.
//
// A paper (quiz, module test, section test) also measures notions that no lesson has shown yet. A right answer is
// a proof like any other: the notion enters the queue. A wrong one changes nothing for such a notion: there is
// nothing to recall yet, its lesson teaches it.

import type { QaEvent } from './db';
import type { Confidence } from './events';
import { cleanSuccess, gradeOf, type Grade } from '../engine/review/rating';
import { review as fsrsReview, type FsrsCard } from '../engine/review/scheduler';
import { daysBetween, nextDay } from '../engine/time/calendar';
import { chapterOfCard } from './derive';
import type { ThemeChoice } from '../ui/theme';

export type NotionLevel = 'decouverte' | 'en_cours' | 'acquise' | 'solide';

export const LEVEL_ORDER: readonly NotionLevel[] = ['decouverte', 'en_cours', 'acquise', 'solide'];
export const SOLID_AFTER_DAYS = 7;

export interface NotionState {
  id: string;
  level: NotionLevel;
  taught: boolean;            // shown in a lesson, the practice or a review (false: only proved by a paper)
  seen: string;               // first time a card (or a question) of the notion was answered
  successes: number;
  streak: number;             // clean successes in a row on new variants
  errors: number;             // wrong tries (any context)
  card: FsrsCard | null;      // FSRS state after the last review; null before the first one
  reviews: number;
  last_review: string | null;
  forced: string | null;      // due earlier than FSRS says (error made with « Sûr », quiz error)
  forced_at: string | null;   // when it was forced (a later review clears it)
  due: string;                // effective due time (ISO)
}

export interface ItemSeen {
  last: string;
  count: number;
  corrected: boolean;         // a quiz item whose correction was shown (never drawn again while others remain)
}

export interface Settings {
  objectif_h: number | null;  // weekly goal in hours; null until the first opening question is answered
  repos: number | null;       // day off, Monday = 0 … Sunday = 6; null: none
  fin_journee: string;        // 'HH:MM': after it, a neutral message suggests stopping
  theme: ThemeChoice;
  serie: boolean;             // weekly streak shown
  parcours: string;           // id of the learning path followed ('quant'), or WHOLE_CATALOGUE
  goals: [string, number][];  // history of the goal: [ts, hours]
}

/** `parcours` when no path is followed: « Tout le programme », the order of the catalogue. */
export const WHOLE_CATALOGUE = 'tout';
export const DEFAULT_PATH = 'quant';

export const DEFAULT_SETTINGS: Settings = {
  objectif_h: null, repos: 6, fin_journee: '23:00', theme: 'systeme', serie: true, parcours: DEFAULT_PATH, goals: [],
};

export interface BlockRecord {
  id: string;
  type: string;               // 'lecon', 'revision', 'pratique', 'quiz', 'lecture', 'langue'
  start: string;
  end: string;
  active_ms: number;
}

export interface QuizItemResult {
  id: string;
  statut: 'correct' | 'incorrect' | 'vide';
  kp: string | null;
}

export interface QuizRecord {
  chapter: string;
  ts: string;
  awarded: number;
  points: number;
  pct: number;
  passed: boolean;
  prediction: number | null;
  items: QuizItemResult[];
}

/** One chapter of a module test (« Je connais déjà ce module »). */
export interface ChapterTestRecord {
  test: string;               // the module test it belongs to
  module: string;
  chapter: string;
  ts: string;
  right: number;
  total: number;
  passed: boolean;
  items: QuizItemResult[];
}

/** The last test of a section (« Je connais cette section »). */
export interface SectionTestRecord {
  section: string;
  ts: string;
  edition: number | null;     // cards it was about
  tests: number;              // times the section was tested
  passed: boolean;
  missed: string | null;      // notion of the question missed
}

export interface ExerciseRecord {
  first: boolean | null;
  tries: number;
  closed: boolean;
  last: string;
}

export interface LearnerState {
  settings: Settings;
  notions: Map<string, NotionState>;
  items: Map<string, ItemSeen>;
  exercises: Map<string, ExerciseRecord>;
  quizzes: QuizRecord[];
  tests: ChapterTestRecord[]; // module tests, chapter by chapter, oldest first
  sections: Map<string, SectionTestRecord>;
  aside: Map<string, string>; // chapters « Connu, non vérifié », with the time they were set aside
  blocks: Map<string, BlockRecord>;
  review_ms: number[];        // durations of the reviews, oldest first (estimate of a queue's length)
  first: string | null;       // first event of the log
}

function str(value: unknown): string | null {
  return typeof value === 'string' ? value : null;
}

function num(value: unknown): number | null {
  return typeof value === 'number' && Number.isFinite(value) ? value : null;
}

function byTime(a: QaEvent, b: QaEvent): number {
  if (a.ts !== b.ts) return a.ts < b.ts ? -1 : 1;
  return a.event_id < b.event_id ? -1 : a.event_id > b.event_id ? 1 : 0;
}

function iso(date: Date): string {
  return date.toISOString();
}

function rank(level: NotionLevel): number {
  return LEVEL_ORDER.indexOf(level);
}

const CONFIDENCES = new Set(['sur', 'hesitant', 'hasard']);
/** Cards whose answer says nothing about what is known (V2.md §5): it is guessed, or read on the screen. */
const NOT_A_TEST: ReadonlySet<string> = new Set(['predire', 'manipuler', 'python']);
const GRADES = new Set(['again', 'hard', 'good']);
const THEMES = new Set(['systeme', 'clair', 'sombre']);

export function deriveLearner(events: readonly QaEvent[]): LearnerState {
  const state: LearnerState = {
    settings: { ...DEFAULT_SETTINGS, goals: [] }, notions: new Map(), items: new Map(), exercises: new Map(),
    quizzes: [], tests: [], sections: new Map(), aside: new Map(), blocks: new Map(), review_ms: [], first: null,
  };

  const notion = (kp: string, ts: string, taught = true): NotionState => {
    let found = state.notions.get(kp);
    if (found === undefined) {
      found = {
        id: kp, level: 'decouverte', taught: false, seen: ts, successes: 0, streak: 0, errors: 0, card: null, reviews: 0,
        last_review: null, forced: null, forced_at: null, due: '',
      };
      state.notions.set(kp, found);
    }
    if (taught) found.taught = true;
    return found;
  };

  const fresh = (itemId: string | null): boolean => itemId !== null && !state.items.has(itemId);

  const see = (itemId: string | null, ts: string): void => {
    if (itemId === null) return;
    const seen = state.items.get(itemId) ?? { last: ts, count: 0, corrected: false };
    seen.last = ts;
    seen.count += 1;
    state.items.set(itemId, seen);
  };

  const force = (n: NotionState, when: string, ts: string): void => {
    if (n.forced === null || when < n.forced || (n.forced_at !== null && n.last_review !== null && n.forced_at < n.last_review)) {
      n.forced = when;
      n.forced_at = ts;
    }
  };

  /** A graded answer outside the reviews (lesson card, practice, quiz). */
  const answer = (n: NotionState, ts: string, itemId: string | null, correct: boolean, firstTry: boolean,
    clean: boolean, confidence: Confidence | null, counts: boolean): void => {
    const isFresh = fresh(itemId);
    if (correct) {
      n.successes += 1;
      if (rank(n.level) < rank('en_cours')) n.level = 'en_cours';
    } else {
      n.errors += 1;
      if (confidence === 'sur') force(n, iso(nextDay(ts)), ts);
    }
    if (!counts || !firstTry) return;
    if (correct && clean && isFresh) n.streak += 1;
    else if (!correct || !clean) n.streak = 0;
    if (n.streak >= 2 && rank(n.level) < rank('acquise')) n.level = 'acquise';
  };

  /** The questions of a paper answered in one go (quiz, one chapter of a module test, section test). What is due
   * at once is a notion already taught; an error on a notion never taught leaves it to its lesson.
   * `corrected`: the correction was shown, the item is never drawn again while others remain. */
  const paper = (entries: unknown, ts: string, corrected: boolean): QuizItemResult[] => {
    const raw = Array.isArray(entries) ? entries as Record<string, unknown>[] : [];
    const right = (entry: Record<string, unknown>): boolean => entry['statut'] === 'correct';
    const items: QuizItemResult[] = [];
    // The order of the questions in the paper changes nothing: what is known is read before them, and the errors are
    // applied after the right answers (a notion both right and wrong has no success in a row left).
    const taught = new Set([...state.notions.values()].filter((n) => n.taught).map((n) => n.id));
    const proved = new Set(raw.filter((e) => right(e) && e['repli'] !== true).map((e) => str(e['kp'])));
    for (const entry of raw) {
      const id = str(entry['id']);
      if (id !== null) items.push({ id, statut: right(entry) ? 'correct' : entry['statut'] === 'vide' ? 'vide' : 'incorrect', kp: str(entry['kp']) });
    }
    for (const entry of [...raw.filter(right), ...raw.filter((e) => !right(e))]) {
      const id = str(entry['id']);
      if (id === null) continue;
      const kp = str(entry['kp']);
      if (kp !== null && right(entry) && entry['repli'] !== true) {
        // A fallback notion (the question has none of its own) only receives errors: a right answer
        // on another question of the same skill says nothing about this notion.
        answer(notion(kp, ts, false), ts, id, true, true, true, null, true);
      } else if (kp !== null && !right(entry) && (state.notions.has(kp) || proved.has(kp))) {
        const n = notion(kp, ts, false);
        answer(n, ts, id, false, true, false, null, true);
        if (taught.has(kp)) force(n, ts, ts);
      }
      const seen = state.items.get(id) ?? { last: ts, count: 0, corrected: false };
      seen.last = ts;
      seen.count += 1;
      seen.corrected = seen.corrected || corrected;
      state.items.set(id, seen);
    }
    return items;
  };

  for (const event of [...events].sort(byTime)) {
    const p = event.payload;
    if (state.first === null) state.first = event.ts;
    // Work on a chapter set aside takes it back: a card answered, a test or a quiz (whose verdict replaces it); not a
    // work done from « À faire hors de l'app », which is not the lesson.
    if (event.kind === 'card_answered' || event.kind === 'mission_answered') {
      if (p['hors_lecon'] !== true) state.aside.delete(chapterOfCard(str(p['card_id']) ?? event.ref_id ?? '') ?? '');
    } else if (event.kind === 'quiz_submitted' || event.kind === 'chapter_tested' || event.kind === 'section_tested') {
      state.aside.delete(str(p['chapitre']) ?? '');
    }
    switch (event.kind) {
      case 'settings_changed': {
        const s = state.settings;
        const goal = num(p['objectif_h']);
        // `premier`: the answer to the first screen of a new device. It never replaces a goal already chosen: the
        // student may only have opened the app there before signing in.
        if (goal !== null && goal >= 1 && goal <= 80 && !(p['premier'] === true && s.objectif_h !== null)) {
          s.objectif_h = goal;
          s.goals.push([event.ts, goal]);
        }
        if ('repos' in p) {
          const day = num(p['repos']);
          s.repos = day !== null && day >= 0 && day <= 6 ? day : null;
        }
        const end = str(p['fin_journee']);
        if (end !== null && /^\d{2}:\d{2}$/.test(end)) s.fin_journee = end;
        const theme = str(p['theme']);
        if (theme !== null && THEMES.has(theme)) s.theme = theme as ThemeChoice;
        if (typeof p['serie'] === 'boolean') s.serie = p['serie'];
        const path = str(p['parcours']);
        if (path !== null && path !== '') s.parcours = path;
        break;
      }
      case 'card_answered':
      case 'exercise_answered': {
        const kp = str(p['kp']);
        const itemId = str(p['question_id']);
        const statut = str(p['statut']);
        const graded = (statut === 'correct' || statut === 'incorrect') && p['auto_evaluation'] !== true;
        // 'lu' closes a program left on its solution: one more event, not one more error.
        if (event.kind === 'exercise_answered' && itemId !== null && (graded || (statut === 'lu' && p['final'] === true))) {
          const record = state.exercises.get(itemId) ?? { first: null, tries: 0, closed: false, last: event.ts };
          if (graded) record.tries += 1;
          record.last = event.ts;
          if (graded && record.first === null) record.first = statut === 'correct';
          if (statut === 'correct' || p['final'] === true) record.closed = true;
          state.exercises.set(itemId, record);
        }
        if (kp !== null) {
          const n = notion(kp, event.ts);
          if (p['auto_evaluation'] === true && statut === 'incorrect') n.errors += 1;
          if (graded) {
            const confidence = CONFIDENCES.has(str(p['confiance']) ?? '') ? str(p['confiance']) as Confidence : null;
            const hints = num(p['indices']) ?? 0;
            const correct = statut === 'correct';
            // A prediction is not a test, and the answer of a « manipuler » can be read on its figure.
            const counts = !NOT_A_TEST.has(str(p['carte']) ?? '');
            answer(n, event.ts, itemId, correct, num(p['essai']) === 1, hints === 0 && confidence !== 'hasard', confidence,
              counts);
          }
        }
        if (graded) see(itemId, event.ts);
        break;
      }
      case 'review_answered': {
        const kp = str(p['kp']);
        if (kp === null) break;
        const n = notion(kp, event.ts);
        const itemId = str(p['question_id']);
        const confidence = CONFIDENCES.has(str(p['confiance']) ?? '') ? str(p['confiance']) as Confidence : null;
        const outcome = {
          correct: p['statut'] === 'correct', tries: num(p['essais']) ?? 1, hints: num(p['indices']) ?? 0,
          solution: p['solution'] === true, confidence,
        };
        const recorded = str(p['note']);
        const grade: Grade = recorded !== null && GRADES.has(recorded) ? recorded as Grade : gradeOf(outcome);
        const previous = n.last_review ?? n.seen;
        const spaced = daysBetween(previous, event.ts) >= SOLID_AFTER_DAYS;
        const clean = cleanSuccess(outcome);
        const isFresh = fresh(itemId);
        n.card = fsrsReview(n.card, new Date(n.seen), new Date(event.ts), grade);
        n.reviews += 1;
        n.last_review = event.ts;
        if (n.forced !== null && n.forced_at !== null && n.forced_at <= event.ts) {
          n.forced = null;
          n.forced_at = null;
        }
        // An error made with « Sûr » brings the notion back the next day, in the reviews too. The event is the
        // final try: right at the second try means the first one was an error.
        if (confidence === 'sur' && (!outcome.correct || outcome.tries > 1)) force(n, iso(nextDay(event.ts)), event.ts);
        if (outcome.correct) {
          n.successes += 1;
          if (rank(n.level) < rank('en_cours')) n.level = 'en_cours';
        } else {
          n.errors += 1;
        }
        const wasAcquired = rank(n.level) >= rank('acquise');
        if (clean && isFresh) n.streak += 1;
        else if (!clean) n.streak = 0;
        if (n.level === 'solide' && !outcome.correct) n.level = 'acquise';
        if (wasAcquired && clean && spaced) n.level = 'solide';
        if (n.streak >= 2 && rank(n.level) < rank('acquise')) n.level = 'acquise';
        const ms = num(p['duree_ms']);
        if (ms !== null && ms > 0) state.review_ms.push(ms);
        see(itemId, event.ts);
        break;
      }
      case 'quiz_submitted': {
        const chapter = str(p['chapitre']) ?? event.ref_id ?? '';
        const items = paper(p['questions'], event.ts, true);
        const points = num(p['points']) ?? 0;
        const awarded = num(p['awarded']) ?? 0;
        state.quizzes.push({
          chapter, ts: event.ts, awarded, points, pct: num(p['pct']) ?? (points > 0 ? awarded / points : 0),
          passed: p['reussi'] === true, prediction: num(p['prediction']), items,
        });
        break;
      }
      case 'chapter_tested': {
        const chapter = str(p['chapitre']) ?? event.ref_id;
        if (chapter === null) break;
        const items = paper(p['questions'], event.ts, true);
        state.tests.push({
          test: str(p['test_id']) ?? event.event_id, module: str(p['module']) ?? event.module_id ?? '', chapter, ts: event.ts,
          right: num(p['justes']) ?? items.filter((item) => item.statut === 'correct').length,
          total: num(p['total']) ?? items.length, passed: p['reussi'] === true, items,
        });
        break;
      }
      case 'section_tested': {
        const section = str(p['section']) ?? event.ref_id;
        if (section === null) break;
        const items = paper(p['questions'], event.ts, false);
        const passed = p['reussi'] === true;
        state.sections.set(section, {
          section, ts: event.ts, edition: num(p['edition']), tests: (state.sections.get(section)?.tests ?? 0) + 1, passed,
          missed: passed ? null : items.find((item) => item.statut !== 'correct')?.kp ?? null,
        });
        break;
      }
      case 'chapter_set_aside': {
        const chapter = str(p['chapitre']) ?? event.ref_id;
        if (chapter !== null) state.aside.set(chapter, event.ts);
        break;
      }
      case 'chapter_resumed':
        state.aside.delete(str(p['chapitre']) ?? event.ref_id ?? '');
        break;
      case 'block_logged': {
        const id = str(p['block_id']);
        const start = str(p['debut']);
        const end = str(p['fin']);
        const ms = num(p['active_ms']);
        if (id === null || start === null || end === null || ms === null || ms < 0) break;
        const known = state.blocks.get(id);
        if (known === undefined || ms >= known.active_ms) {
          state.blocks.set(id, { id, type: str(p['type']) ?? 'lecon', start, end, active_ms: ms });
        }
        break;
      }
      case 'time_declared': {
        // Spoken outside the app, said by the student: it counts in the week, on the day he said it.
        const minutes = num(p['minutes']);
        if (p['type'] !== 'langue' || minutes === null || minutes <= 0 || minutes > 600) break;
        state.blocks.set(event.event_id, { id: event.event_id, type: 'langue', start: event.ts, end: event.ts, active_ms: minutes * 60_000 });
        break;
      }
      default:
        break;
    }
  }

  for (const n of state.notions.values()) {
    const scheduled = n.card !== null ? iso(n.card.due) : iso(nextDay(n.seen));
    n.due = n.forced !== null && n.forced < scheduled ? n.forced : scheduled;
  }
  return state;
}

// ---- reading the state --------------------------------------------------------------------------------

export function isDue(n: NotionState, now: Date): boolean {
  return n.due !== '' && new Date(n.due).getTime() < nextDay(now).getTime();
}

/** Quizzes of a chapter, oldest first. */
export function quizzesOf(state: LearnerState, chapter: string): QuizRecord[] {
  return state.quizzes.filter((quiz) => quiz.chapter === chapter);
}

/** Module tests of a chapter, oldest first. */
export function testsOf(state: LearnerState, chapter: string): ChapterTestRecord[] {
  return state.tests.filter((test) => test.chapter === chapter);
}

/** What proved the chapter: its quiz, or its part of a module test; null when nothing did yet. */
export function understoodBy(state: LearnerState, chapter: string): 'quiz' | 'test' | null {
  if (quizzesOf(state, chapter).some((quiz) => quiz.passed)) return 'quiz';
  return testsOf(state, chapter).some((test) => test.passed) ? 'test' : null;
}

/** A chapter is « compris » once a quiz reached the threshold (v1 rule), or its part of a module test did. */
export function understood(state: LearnerState, chapter: string): boolean {
  return understoodBy(state, chapter) !== null;
}

/** « Connu, non vérifié »: set aside without a test. What is verified is no longer set aside. */
export function setAside(state: LearnerState, chapter: string): boolean {
  return state.aside.has(chapter) && !understood(state, chapter);
}

export interface Miss {
  by: 'quiz' | 'test';        // the paper missed: the quiz of the chapter, or its part of a module test
  kps: string[];              // notions of the questions missed, each once
}

/** The last paper of a chapter that is not understood yet, missed: its notions are named again wherever the chapter is
 * still to be done. null: no paper yet, or the chapter is understood. */
export function missOf(state: LearnerState, chapter: string): Miss | null {
  if (understood(state, chapter)) return null;
  const quiz = quizzesOf(state, chapter).at(-1);
  const test = testsOf(state, chapter).at(-1);
  const last = quiz && (!test || quiz.ts > test.ts) ? quiz : test;
  if (!last) return null;
  const kps = last.items.filter((item) => item.statut !== 'correct').map((item) => item.kp);
  return { by: last === quiz ? 'quiz' : 'test', kps: [...new Set(kps)].filter((kp): kp is string => kp !== null) };
}

/** The notions of `miss` that no lesson has shown yet: the lesson is to teach them, the reviews do not have them. */
export function toTeach(state: LearnerState, miss: Miss | null): string[] {
  return (miss?.kps ?? []).filter((kp) => !state.notions.get(kp)?.taught);
}

/** The next quiz attempt is open from this time (v1 cooldowns: after a first failure, after later ones),
 * or null when it is open now. */
export function quizOpensAt(state: LearnerState, chapter: string, delaysH: readonly number[], now: Date): Date | null {
  const list = quizzesOf(state, chapter);
  let failures = 0;
  for (let k = list.length - 1; k >= 0 && !list[k]!.passed; k -= 1) failures += 1;
  if (failures === 0) return null;
  const last = list[list.length - 1]!;
  const hours = failures === 1 ? delaysH[0] ?? 0 : delaysH[1] ?? delaysH[0] ?? 0;
  const opens = new Date(new Date(last.ts).getTime() + hours * 3_600_000);
  return opens.getTime() > now.getTime() ? opens : null;
}

/** Median duration of the last reviews, in seconds (default when there is no history yet). */
export const DEFAULT_REVIEW_SECONDS = 40;

export function reviewSeconds(state: LearnerState): number {
  const recent = state.review_ms.slice(-50).filter((ms) => ms <= 10 * 60_000).sort((a, b) => a - b);
  if (recent.length < 5) return DEFAULT_REVIEW_SECONDS;
  const mid = recent[Math.floor(recent.length / 2)]!;
  return Math.max(10, Math.round(mid / 1000));
}

/** The goal (hours) that applied at `when`: the last one set before it, else the first one set. */
export function goalAt(settings: Settings, when: string): number | null {
  let goal: number | null = null;
  for (const [ts, hours] of settings.goals) {
    if (ts <= when) goal = hours;
  }
  return goal ?? settings.goals[0]?.[1] ?? settings.objectif_h;
}
