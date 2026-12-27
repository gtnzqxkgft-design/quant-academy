// The languages, read from the log (docs/quant_academy/LANGUES.md). Pure, like store/learner.ts: the same events always give
// the same state. Nothing here is a notion, a card or a chapter: the words have their own queue and their own quota, so the
// 30 daily reviews, « Notions vues » and the measure of the confidence do not move.
//
// What stays on the device (kv, never in the log nor in the account): the first name, the food to avoid, the country.

import type { IndexLangues, Jour, LangueInfo, Mot, Semaine, SemaineInfo } from '../content/langues';
import type { Grade } from '../engine/review/rating';
import { shuffled } from '../engine/langues/tirage';
import { review as fsrsReview, type FsrsCard } from '../engine/review/scheduler';
import { dayKey, nextDay, weekKey } from '../engine/time/calendar';
import { dayPlan, type PlanBlock } from '../engine/time/plan';
import type { QaEvent } from './db';
import { makeEvent } from './events';
import type { BlockRecord } from './learner';

export const QUOTA_MIN = 20;                 // the words of a day never take more than this
export const WORD_S = 12;                    // one word, one way
export const EAR_GOAL_MIN = 400;             // where the gains of ear training seem to stop
export const SHORT_PER_WEEK = 2;
export const SHIFT_BELOW = 0.8;              // words found again below this…
export const SHIFT_DAYS = 3;                 // … that many days in a row: the day after repeats the day before
const SHIFT_MIN = 5;                         // a day with fewer words than this says nothing
const EAR_RECENT = 10;                       // series looked at to name the pairs most missed
const AFTER_MIN = 10;                        // a day once every day published is done: the words, then the ear

// ---- events ------------------------------------------------------------------------------------------------

/** 1: hear the word, find its meaning. 2: read the meaning, say the word. */
export type Sens = 1 | 2;

export const wordReviewed = (r: { item: string; sens: Sens; note: Grade; duree_ms: number }): QaEvent => makeEvent('word_reviewed', r.item, { ...r });

/** One event by series, never one by sound. `prix_rates`: the prices missed ('prix:35'), in a key of their own, which an older
 * app does not read: among `paires_ratees` they would take the places of its missed pairs. */
export const listenAnswered = (r: { serie: string; ecoutes: number; reussites: number; paires_ratees: string[]; prix_rates?: string[]; duree_ms: number }): QaEvent =>
  makeEvent('listen_answered', r.serie, { ...r });

export type Par = 'moi' | 'une personne';
export type SceneGenre = 'scene' | 'dialogue' | 'phrases' | 'libre';

export const sceneChecked = (r: { scene: string; genre: SceneGenre; criteres: number[]; sur: number; par: Par }): QaEvent =>
  makeEvent('scene_checked', r.scene, { ...r });

export const doseDone = (r: { langue: string; jour: string; court: boolean; duree_ms: number }): QaEvent =>
  makeEvent('dose_done', r.jour, { ...r, court: r.court ? 'oui' : 'non' });

/** Said by the student: minutes spoken outside the app. `jour`: the day they count for. */
export const timeDeclared = (minutes: number, now: Date): QaEvent => makeEvent('time_declared', null, { type: 'langue', minutes, jour: dayKey(now) }, now);

/** The settings that follow the account. */
export interface LangueSettings {
  langue_depart?: string | null;             // 'YYYY-MM-DD', given by the student
  langue_motif?: string | null;              // a choice of the case « motif »
  langue_actif?: boolean;                    // the language takes its share of the day
}

// ---- state -------------------------------------------------------------------------------------------------

export interface Dose { jour: string; n: number; ts: string; court: boolean; ms: number }
export interface WordReview { item: string; sens: Sens; note: Grade; ts: string; ms: number }
export interface Listen { serie: string; ts: string; ecoutes: number; reussites: number; ratees: string[]; prix: string[]; ms: number }
export interface SceneRecord { scene: string; genre: string; ts: string; ticked: number; of: number; by: Par }

export interface LangueState {
  doses: Dose[];                             // oldest first
  words: WordReview[];
  listens: Listen[];
  scenes: Map<string, SceneRecord>;          // the last time each was said
  depart: string | null;
  motif: string | null;
  actif: boolean;
}

const str = (value: unknown): string | null => (typeof value === 'string' && value !== '' ? value : null);
const num = (value: unknown): number => (typeof value === 'number' && Number.isFinite(value) && value > 0 ? value : 0);
const GRADES: readonly string[] = ['again', 'hard', 'good'];
export const isDate = (value: string | null): boolean => value !== null && /^\d{4}-\d{2}-\d{2}$/.test(value) && !Number.isNaN(Date.parse(value));

/** The day as it is lived: before four in the morning, it is still the one of the evening before. */
const NUIT_MS = 4 * 3_600_000;
const vecu = (when: string | Date): Date => new Date((typeof when === 'string' ? Date.parse(when) : when.getTime()) - NUIT_MS);
const jourVecu = (when: string | Date): string => dayKey(vecu(when));

export function deriveLangue(events: readonly QaEvent[], code = 'zh'): LangueState {
  const state: LangueState = { doses: [], words: [], listens: [], scenes: new Map(), depart: null, motif: null, actif: true };
  const mine = (id: string | null): id is string => id !== null && id.startsWith(`${code}.`);
  const relevant = events.filter((event) => event.kind === 'word_reviewed' || event.kind === 'listen_answered' || event.kind === 'scene_checked'
    || event.kind === 'dose_done' || event.kind === 'settings_changed');
  for (const { kind, payload: p, ts } of relevant.sort((a, b) => (a.ts !== b.ts ? (a.ts < b.ts ? -1 : 1) : a.event_id < b.event_id ? -1 : 1))) {
    if (kind === 'settings_changed') {
      if ('langue_depart' in p) state.depart = isDate(str(p['langue_depart'])) ? str(p['langue_depart']) : null;
      if ('langue_motif' in p) state.motif = str(p['langue_motif']);
      if (typeof p['langue_actif'] === 'boolean') state.actif = p['langue_actif'];
    } else if (kind === 'word_reviewed') {
      const [item, note] = [str(p['item']), str(p['note'])];
      if (mine(item) && note !== null && GRADES.includes(note)) {
        state.words.push({ item, sens: p['sens'] === 2 ? 2 : 1, note: note as Grade, ts, ms: num(p['duree_ms']) });
      }
    } else if (kind === 'listen_answered') {
      const serie = str(p['serie']);
      const textes = (list: unknown): string[] => (Array.isArray(list) ? list.filter((id): id is string => typeof id === 'string') : []);
      if (mine(serie)) state.listens.push({ serie, ts, ecoutes: num(p['ecoutes']), reussites: num(p['reussites']), ratees: textes(p['paires_ratees']), prix: textes(p['prix_rates']), ms: num(p['duree_ms']) });
    } else if (kind === 'scene_checked') {
      const scene = str(p['scene']);
      const ticked = Array.isArray(p['criteres']) ? new Set(p['criteres']).size : 0;
      if (mine(scene)) state.scenes.set(scene, { scene, genre: str(p['genre']) ?? '', ts, ticked, of: num(p['sur']), by: p['par'] === 'une personne' ? 'une personne' : 'moi' });
    } else if (kind === 'dose_done') {
      const jour = str(p['jour']);
      const n = Number(/\.J(\d+)$/.exec(jour ?? '')?.[1] ?? 0);
      // Two tabs, or two devices: the same day done twice on the same date is one day.
      if (mine(jour) && n > 0 && !state.doses.some((dose) => dose.n === n && jourVecu(dose.ts) === jourVecu(ts))) state.doses.push({ jour, n, ts, court: p['court'] === 'oui', ms: num(p['duree_ms']) });
    }
  }
  return state;
}

// ---- the day ----------------------------------------------------------------------------------------------

export interface DayInfo { id: string; n: number; titre: string; duree_min: number; court_min: number; mots: number; phrases: number; semaine: string }

export const langueOf = (index: IndexLangues | null | undefined, code = 'zh'): LangueInfo | null => index?.langues.find((langue) => langue.code === code) ?? null;

/** Every day published, in order. */
export const daysOf = (langue: LangueInfo): DayInfo[] =>
  langue.semaines.flatMap((semaine) => semaine.jours.map((jour) => ({ ...jour, semaine: semaine.id }))).sort((a, b) => a.n - b.n);

export const joursFaits = (state: LangueState): Set<number> => new Set(state.doses.map((dose) => dose.n));

/** The weeks with a day done; with `jusqua`, those that hold a day up to this one too, done or not. */
export function semainesCommencees(langue: LangueInfo, state: LangueState, jusqua = 0): SemaineInfo[] {
  const done = joursFaits(state);
  return langue.semaines.filter((semaine) => semaine.jours.some((jour) => done.has(jour.n) || jour.n <= jusqua));
}

/** Below 80 % of the words found again, three days of reviews in a row, before today and since the last day repeated:
 * the days, with their words and their sentences, move on by one. Today itself never counts: the day does not change under
 * the eyes of the student. */
export function mustShift(state: LangueState, now: Date): boolean {
  const today = jourVecu(now);
  const done = new Set<number>();
  let repeated = '';
  for (const dose of state.doses) {
    if (done.has(dose.n)) repeated = jourVecu(dose.ts);
    done.add(dose.n);
  }
  const byDay = new Map<string, [number, number]>();
  for (const word of state.words) {
    const day = jourVecu(word.ts);
    if (day >= today || day <= repeated) continue;
    const count = byDay.get(day) ?? [0, 0];
    byDay.set(day, [count[0] + (word.note === 'again' ? 0 : 1), count[1] + 1]);
  }
  const last = [...byDay].filter(([, [, n]]) => n >= SHIFT_MIN).sort(([a], [b]) => (a < b ? -1 : 1)).slice(-SHIFT_DAYS);
  return last.length === SHIFT_DAYS && last.every(([, [right, n]]) => right / n < SHIFT_BELOW);
}

export interface Today {
  /** nouveau: the next day. repris: yesterday's, again. fait: done today. fini: every day published is done. */
  kind: 'nouveau' | 'repris' | 'fait' | 'fini';
  day: DayInfo | null;                       // the one to do, or the one done today
  next: DayInfo | null;                      // fait: what comes tomorrow
}

export function dayOf(state: LangueState, days: readonly DayInfo[], now: Date): Today {
  const done = joursFaits(state);
  const after = days.find((day) => !done.has(day.n)) ?? null;
  const last = state.doses.at(-1);
  const before = days.find((day) => day.n === last?.n) ?? null;
  if (last && before && jourVecu(last.ts) === jourVecu(now)) return { kind: 'fait', day: before, next: after };
  if (after && before && mustShift(state, now)) return { kind: 'repris', day: before, next: null };
  return after ? { kind: 'nouveau', day: after, next: null } : { kind: 'fini', day: before, next: null };
}

/** Whether the end of this day is to be written: a day read again for pleasure moves nothing. */
export const compte = (state: LangueState, today: Today, n: number): boolean => !joursFaits(state).has(n) || (today.kind === 'repris' && today.day?.n === n);

/** Short days still possible this week. Nothing else ever says that a day was short. */
export function shortLeft(state: LangueState, now: Date): number {
  const week = weekKey(now);
  return Math.max(0, SHORT_PER_WEEK - state.doses.filter((dose) => dose.court && weekKey(dose.ts) === week).length);
}

// ---- the time of the week -----------------------------------------------------------------------------------

/** Minutes the language takes this week: the seven days published around the day to do; then the words and the ear. */
export function weekMinutes(today: Today, days: readonly DayInfo[]): number {
  if (today.kind === 'fini' || today.day === null) return AFTER_MIN * 7;
  const week = Math.ceil(today.day.n / 7);
  return days.filter((day) => Math.ceil(day.n / 7) === week).reduce((sum, day) => sum + day.duree_min, 0);
}

export interface Split {
  langue: number;                            // minutes of the week for the language: half of the goal at most
  autres: number;                            // minutes left for the other subjects
  blocs: PlanBlock[];                        // their blocks, each working day
  jour: number;                              // minutes of the language today
}

/** The language is inside the goal of the week, never on top of it. */
export function splitWeek(goalH: number, workDays: number, langueMin: number, today: Today): Split {
  const goal = goalH * 60;
  const langue = Math.min(langueMin, goal / 2);
  const day = today.day === null || today.kind === 'fini' ? AFTER_MIN : langue < langueMin ? today.day.court_min : today.day.duree_min;
  return { langue, autres: goal - langue, blocs: dayPlan((goal - langue) / 60, workDays), jour: day };
}

// ---- the words ----------------------------------------------------------------------------------------------

export interface WordCard {
  mot: Mot;
  sens: Sens;
  seen: string;                              // the day of the word was done, or the word was answered before
  card: FsrsCard | null;
  last: string | null;
  due: string;
  reviews: number;
}

/** Every word met, each way it is asked. A word enters the day its lesson is done; it comes back the day after. */
export function wordCards(state: LangueState, weeks: readonly Semaine[]): WordCard[] {
  const met = new Map<number, string>();
  for (const dose of state.doses) if (!met.has(dose.n)) met.set(dose.n, vecu(dose.ts).toISOString());
  const past = new Map<string, WordReview[]>();
  for (const word of state.words) {
    const key = `${word.item} ${word.sens}`;
    past.set(key, [...past.get(key) ?? [], word]);
  }
  const out: WordCard[] = [];
  for (const mot of weeks.flatMap((week) => week.mots)) {
    for (const sens of mot.sens === 2 ? [1, 2] as const : [1] as const) {
      const reviews = past.get(`${mot.cle} ${sens}`) ?? [];
      const seen = [met.get(mot.jour), reviews[0]?.ts].filter((ts): ts is string => ts !== undefined).sort()[0];
      if (seen === undefined) continue;
      let card: FsrsCard | null = null;
      for (const { ts, note } of reviews) card = fsrsReview(card, new Date(seen), new Date(ts), note);
      out.push({ mot, sens, seen, card, last: reviews.at(-1)?.ts ?? null, due: (card?.due ?? nextDay(seen)).toISOString(), reviews: reviews.length });
    }
  }
  return out;
}

export interface WordQueue {
  cards: WordCard[];                         // to do now
  postponed: number;                         // due too, left for tomorrow: the day has its 20 minutes
  seconds: number;
}

/** The words due today, within what is left of the 20 minutes. Heard first, said after. */
export function wordQueue(cards: readonly WordCard[], state: LangueState, now: Date): WordQueue {
  const end = nextDay(vecu(now)).getTime();
  const due = cards.filter((card) => Date.parse(card.due) < end).sort((a, b) => (a.due !== b.due ? (a.due < b.due ? -1 : 1) : a.sens - b.sens));
  const spent = state.words.filter((word) => jourVecu(word.ts) === jourVecu(now)).reduce((sum, word) => sum + word.ms / 1000, 0);
  const room = Math.max(0, Math.floor((QUOTA_MIN * 60 - spent) / WORD_S));
  const taken = due.slice(0, room);
  return { cards: [...taken.filter((card) => card.sens === 1), ...taken.filter((card) => card.sens === 2)], postponed: due.length - taken.length, seconds: taken.length * WORD_S };
}

/** How many words there are in these cards: one asked both ways is one word. */
export const wordsIn = (cards: readonly WordCard[]): number => new Set(cards.map((card) => card.mot.cle)).size;

/** The word and two other meanings, never one that could be right too (`a_eviter`, or a word the same sentence holds). */
export function meanings(mot: Mot, known: readonly Mot[], all: readonly Mot[], heard: string, seed: string): Mot[] {
  const right = (other: Mot): boolean => other.cle === mot.cle || other.fr_md === mot.fr_md || mot.a_eviter.includes(other.cle) || mot.a_eviter.includes(other.chinois)
    || other.a_eviter.includes(mot.cle) || other.a_eviter.includes(mot.chinois) || (mot.son_de === 'phrase' && heard.includes(other.chinois));
  const pick = (from: readonly Mot[]): Mot[] => shuffled(from.filter((other) => !right(other)), seed);
  const wrong = new Map([...pick(known), ...pick(all)].map((other) => [other.fr_md, other]));       // the words met first
  return shuffled([mot, ...[...wrong.values()].slice(0, 2)], `${seed}!`);
}

// ---- the ear, the scenes, the hours --------------------------------------------------------------------------

/** Minutes of ear training since the beginning; those of the week of `week` when it is given. */
export const earMinutes = (state: LangueState, week?: Date): number =>
  state.listens.filter((listen) => week === undefined || weekKey(listen.ts) === weekKey(week)).reduce((sum, listen) => sum + listen.ms, 0) / 60_000;

/** The same, as shown: a first series is never « 0 min ». */
export const earShown = (minutes: number): number => (minutes > 0 ? Math.max(1, Math.round(minutes)) : 0);

/** The pairs missed most in the last series, the worst first. */
export function missedPairs(state: LangueState, n = 3): { id: string; times: number }[] {
  const times = new Map<string, number>();
  for (const listen of state.listens.filter((one) => !isPrices(one)).slice(-EAR_RECENT)) for (const id of listen.ratees) times.set(id, (times.get(id) ?? 0) + 1);
  return [...times].map(([id, count]) => ({ id, times: count })).sort((a, b) => b.times - a.times || (a.id < b.id ? -1 : 1)).slice(0, n);
}

const isPrices = (listen: Listen): boolean => listen.serie.endsWith('.prix');

/** The prices missed in the last series of prices, the most often first. */
export function missedPrices(state: LangueState): string[] {
  const times = new Map<string, number>();
  for (const listen of state.listens.filter(isPrices).slice(-EAR_RECENT)) for (const id of listen.prix) times.set(id, (times.get(id) ?? 0) + 1);
  return [...times].sort((a, b) => b[1] - a[1] || (a[0] < b[0] ? -1 : 1)).map(([id]) => id);
}

/** Scenes held with every line of the list ticked, the last time they were said. */
export const scenesHeld = (state: LangueState): SceneRecord[] => [...state.scenes.values()].filter((scene) => scene.genre === 'scene' && scene.of > 0 && scene.ticked >= scene.of);

/** Minutes of the languages, measured and said. */
export const langueMinutes = (blocks: Iterable<BlockRecord>): number => [...blocks].filter((block) => block.type === 'langue').reduce((sum, block) => sum + block.active_ms, 0) / 60_000;

/** Days left before the date the student gave; null when there is none, or when it is past. */
export function daysLeft(depart: string | null, now: Date): number | null {
  if (depart === null) return null;
  const [y, m, d] = depart.split('-').map(Number) as [number, number, number];
  const left = Math.round((new Date(y, m - 1, d).getTime() - new Date(now.getFullYear(), now.getMonth(), now.getDate()).getTime()) / 86_400_000);
  return left >= 0 ? left : null;
}

export const wordsOf = (day: Jour, week: Semaine): Mot[] => day.mots.flatMap((key) => week.mots.find((mot) => mot.cle === key) ?? []);

export const AFTER_TEXT = `La suite n'est pas encore écrite. Garde ${AFTER_MIN} min par jour\u202f: tes mots, puis l'oreille.`;
