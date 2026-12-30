// Builders of the progress events (docs/quant_academy/V2.md §5). Events are only appended, never
// changed; the state shown on screen is derived from them by derive.ts.

import { db, type EventKind, type QaEvent } from './db';
import { keepUnsaved, retryUnsaved } from './unsaved';
import type { Answers } from '../content/types';

let lastMicros = 0;

/** 'YYYY-MM-DDTHH:MM:SS.ffffffZ' (UTC, fixed width): string order is time order, even within a millisecond. */
export function timestamp(now: Date = new Date()): string {
  let micros = now.getTime() * 1000;
  if (micros <= lastMicros) micros = lastMicros + 1;
  lastMicros = micros;
  const date = new Date(Math.floor(micros / 1000));
  const fraction = String(micros % 1_000_000).padStart(6, '0');
  return date.toISOString().slice(0, 19) + '.' + fraction + 'Z';
}

function uuid(): string {
  if (typeof crypto !== 'undefined' && typeof crypto.randomUUID === 'function') return crypto.randomUUID();
  const bytes = new Uint8Array(16);
  crypto.getRandomValues(bytes);
  bytes[6] = (bytes[6]! & 0x0f) | 0x40;
  bytes[8] = (bytes[8]! & 0x3f) | 0x80;
  const hex = [...bytes].map((b) => b.toString(16).padStart(2, '0')).join('');
  return `${hex.slice(0, 8)}-${hex.slice(8, 12)}-${hex.slice(12, 16)}-${hex.slice(16, 20)}-${hex.slice(20)}`;
}

/** 'MATH-101.C1.S2.c04' -> 'MATH-101'. */
export function moduleOfId(id: string): string | null {
  const found = /^([A-Z]+-[0-9]{3})\./.exec(id);
  return found ? found[1]! : null;
}

export function makeEvent(kind: EventKind, refId: string | null, payload: Record<string, unknown>,
  now: Date = new Date()): QaEvent {
  return {
    event_id: uuid(),
    user_id: 'default',
    ts: timestamp(now),
    kind,
    module_id: refId === null ? null : moduleOfId(refId),
    ref_id: refId,
    schema_v: 3,
    payload,
  };
}

export async function append(event: QaEvent): Promise<void> {
  try {
    await db.events.add(event);
  } catch (error) {
    // No room left, or IndexedDB unavailable (private mode of some browsers): the lesson goes on, the event waits
    // in memory and the screen says so.
    keepUnsaved([event], error);
    return;
  }
  void retryUnsaved();                          // there is room: what waited, if anything
}

/** Several events of one gesture (a whole module set aside, the cards of a section passed): all or none. */
export async function appendAll(events: readonly QaEvent[]): Promise<void> {
  if (events.length === 0) return;
  try {
    await db.transaction('rw', db.events, () => db.events.bulkAdd([...events]));
  } catch (error) {
    keepUnsaved(events, error);                 // same as append: they wait together
    return;
  }
  void retryUnsaved();                          // there is room: what waited, if anything
}

export type Confidence = 'sur' | 'hesitant' | 'hasard';

/** Why a card was passed: the `sinon` card after a series right the first time, a section known already, or a program to write
 * while Python is not on this device yet (that card is only put off: the lesson offers it again). */
export type SkipReason = 'serie_reussie' | 'section_connue' | 'python_absent';

/** Status written in card_answered: the grader's verdict, 'lu' for a card without a question. */
export type CardStatus = 'correct' | 'incorrect' | 'lu';

/** A card as the student saw it: its place and the edition of its chapter (store/editions.ts). */
export interface CardRef {
  id: string;
  edition: number;
  hors_lecon?: true;          // opened from « À faire hors de l'app »: its events do not move the place in the lesson
}

/** What is said of a personal work (or of a spreadsheet file put off): store/works.ts. */
export interface WorkSaid {
  etat: 'fait' | 'reporte';
  coches?: number[];          // criteria ticked, by their place in the checklist (0-based)
}

export interface CardAnswer {
  card_id: string;
  edition: number;            // edition of the chapter's cards when the card was answered
  question_id: string | null;
  raw: Answers | string | null;
  statut: CardStatus;
  essai: number;              // 1 for the first counted try
  confiance: Confidence | null;
  error_tag: string | null;
  duree_ms: number;
  final: boolean;             // this answer closes the card (the card counts as done)
  kp: string | null;          // null: a personal work, which says nothing of any notion
  auto_evaluation?: boolean;  // « J'avais trouvé / Je n'avais pas trouvé »
  retour_mission?: boolean;   // the mission answered again at the end of the chapter
  carte?: string;             // kind of the card ('predire', 'manipuler' and 'python' do not count for mastery)
  travail?: WorkSaid;         // a personal work done, or a work or a file put off; never with a verdict
  hors_lecon?: true;
}

export function cardAnswered(answer: CardAnswer): QaEvent {
  return makeEvent('card_answered', answer.card_id, { ...answer });
}

/** A card of work done outside the app: « C'est fait » with the criteria ticked, or « Je le ferai plus tard ». It is
 * a card read for the lesson (nothing blocks the end of the chapter) and says nothing of any notion. */
export function workSaid(card: CardRef, carte: 'travail' | 'fichier', travail: WorkSaid, dureeMs: number): QaEvent {
  return cardAnswered({
    card_id: card.id, edition: card.edition, question_id: null, raw: null, statut: 'lu', essai: 1, confiance: null, error_tag: null,
    duree_ms: dureeMs, final: true, kp: null, carte, travail, ...away(card),
  });
}

/** Marks the events of a card opened from the list of works. */
const away = (card: CardRef | null): { hors_lecon?: true } => (card?.hors_lecon ? { hors_lecon: true } : {});

export function cardSkipped(card: CardRef, raison: SkipReason): QaEvent {
  return makeEvent('card_skipped', card.id, { card_id: card.id, edition: card.edition, raison });
}

export function missionAnswered(card: CardRef, questionId: string, raw: Answers, confiance: Confidence | null,
  dureeMs: number): QaEvent {
  return makeEvent('mission_answered', card.id,
    { card_id: card.id, edition: card.edition, question_id: questionId, raw, confiance, duree_ms: dureeMs });
}

export type Context = 'lecon' | 'pratique' | 'revision';

/** A hint shown: on a card, or in the practice and the reviews (card null, ref = the item). */
export function hintRevealed(card: CardRef | null, questionId: string, index: number, contexte: Context = 'lecon'): QaEvent {
  return makeEvent('hint_revealed', card?.id ?? questionId,
    { card_id: card?.id ?? null, question_id: questionId, index, ...(card === null ? { contexte } : { edition: card.edition, ...away(card) }) });
}

export function solutionRevealed(card: CardRef | null, questionId: string | null, contexte: Context = 'lecon'): QaEvent {
  return makeEvent('solution_revealed', card?.id ?? questionId,
    { card_id: card?.id ?? null, question_id: questionId, ...(card === null ? { contexte } : { edition: card.edition, ...away(card) }) });
}

// ---- lot B: practice, reviews, quiz, time, settings ------------------------------------------------------

export interface ExerciseAnswer {
  question_id: string;        // item id (value set)
  raw: Answers;
  statut: CardStatus;         // 'lu': a program left on its solution, with no other try
  essai: number;
  confiance: Confidence | null;
  error_tag: string | null;
  indices: number;            // hints shown before this try
  duree_ms: number;
  final: boolean;             // closes the exercise (right, or the second wrong try; a program: right, or its solution read)
  kp: string | null;
  jumelle: boolean;           // the twin question with new values after a solution
}

export function exerciseAnswered(answer: ExerciseAnswer): QaEvent {
  return makeEvent('exercise_answered', answer.question_id, { ...answer });
}

export interface ReviewAnswer {
  kp: string;
  question_id: string;        // item id (value set)
  raw: Answers;
  statut: 'correct' | 'incorrect';
  essais: number;             // counted tries (1 or 2)
  confiance: Confidence | null;
  indices: number;
  solution: boolean;
  faux?: Answers;             // the first wrong answer, when the kept one (`raw`) is right: the notebook shows it
  error_tag?: string | null;  // recognised error of the first wrong answer
  note: 'again' | 'hard' | 'good';   // FSRS rating applied (engine/review/rating.ts)
  duree_ms: number;
}

export function reviewAnswered(answer: ReviewAnswer): QaEvent {
  return makeEvent('review_answered', answer.kp, { ...answer });
}

export interface QuizQuestionResult {
  id: string;
  statut: 'correct' | 'incorrect' | 'vide';
  awarded: number;
  points: number;
  raw: Answers;
  kp: string | null;          // notion that becomes due when the answer is wrong
  repli?: boolean;            // kp is a fallback (the question has no notion of its own): a right answer does not count
}

export interface QuizSubmission {
  chapitre: string;
  tentative: number;
  questions: QuizQuestionResult[];
  awarded: number;
  points: number;
  pct: number;
  seuil: number;
  reussi: boolean;
  prediction: number | null;  // « Prédis ta note »: questions expected right
  duree_ms: number;
}

export function quizSubmitted(submission: QuizSubmission): QaEvent {
  return makeEvent('quiz_submitted', submission.chapitre, { ...submission });
}

// ---- « Je connais déjà » (V2.md §5): chapters set aside, module test, section test --------------------------

/** `portee`: said for this chapter alone, or for the whole module (one event per chapter either way). */
export type AsideScope = 'chapitre' | 'module';

/** « Passer sans test »: known, not verified. The chapter is not offered any more, and proves nothing. */
export function chapterSetAside(chapitre: string, portee: AsideScope): QaEvent {
  return makeEvent('chapter_set_aside', chapitre, { chapitre, portee });
}

/** « Reprendre »: the chapter is offered again. */
export function chapterResumed(chapitre: string, portee: AsideScope): QaEvent {
  return makeEvent('chapter_resumed', chapitre, { chapitre, portee });
}

export interface ChapterTest {
  test_id: string;            // one module test: the chapters tested in the same sitting(s)
  module: string;
  chapitre: string;
  tentative: number;          // 1 for the first test of this chapter
  questions: QuizQuestionResult[];
  justes: number;             // questions right
  total: number;
  seuil: number;              // quiz.seuil (0.8: 4 of 5)
  reussi: boolean;
  duree_ms: number;
}

/** One chapter of a module test: its questions and its verdict. Never a quiz attempt (no delay follows it). */
export function chapterTested(test: ChapterTest): QaEvent {
  return makeEvent('chapter_tested', test.chapitre, { ...test });
}

export interface SectionTest {
  section: string;            // 'MATH-101.C1.S2'
  chapitre: string;
  edition: number;            // edition of the cards passed or left to do
  tentative: number;
  questions: QuizQuestionResult[];   // those asked: the test stops at the first error
  reussi: boolean;            // every question right the first time
  duree_ms: number;
}

/** « Je connais cette section »: the questions asked and the verdict. Passed, one card_skipped per card follows. */
export function sectionTested(test: SectionTest): QaEvent {
  return makeEvent('section_tested', test.section, { ...test });
}

export interface BlockLog {
  block_id: string;
  type: string;
  debut: string;
  fin: string;
  active_ms: number;
}

/** A block of active time; written again while it grows (the reducer keeps the largest per block_id). */
export function blockLogged(block: BlockLog): QaEvent {
  return makeEvent('block_logged', null, { ...block });
}

export function planWritten(plans: string[]): QaEvent {
  return makeEvent('plan_written', null, { plans });
}

export function settingsChanged(settings: Record<string, unknown>): QaEvent {
  return makeEvent('settings_changed', null, settings);
}

/** Appends a settings change (goal, day off, end of the day, streak). */
export async function changeSettings(settings: Record<string, unknown>): Promise<void> {
  await append(settingsChanged(settings));
}

export function newId(): string {
  return uuid();
}
