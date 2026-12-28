// Pure reducer of the progress log (docs/quant_academy/V2.md §5): replaying the same events always
// gives the same state. No I/O, no clock: everything comes from the events.

import type { QaEvent } from './db';
import { eventEdition, isCurrent, type Editions } from './editions';
import type { CardStatus, Confidence } from './events';

export interface QuestionRecord {
  first: boolean | null;      // verdict of the first counted try (true: right the first time)
  tries: number;
  closed: boolean;            // right, or wrong twice (solution shown)
}

export interface CardRecord {
  id: string;
  kp: string | null;
  done: boolean;              // the card was closed (answered, read, or self-checked)
  skipped: boolean;           // passed: a `sinon` card after a series right the first time, or a section known already
  known: boolean;             // passed by the test of its section (« Je connais cette section »)
  later: boolean;             // a program put off because Python was not on the device: neither done nor passed, offered again
  errors: number;             // wrong tries on this card
  sure_errors: number;        // wrong tries declared « Sûr »
  questions: Record<string, QuestionRecord>;
  self_check: boolean | null; // « J'avais trouvé » (true) / « Je n'avais pas trouvé » (false)
  last_ts: string;
}

export interface MissionRecord {
  card_id: string;
  raw: unknown;
  confiance: Confidence | null;
  ts: string;
}

export interface ChapterProgress {
  id: string;
  cards: Map<string, CardRecord>;
  done: number;               // cards done or skipped; the mission counts once its return is answered
  mission: MissionRecord | null;
  mission_return: CardRecord | null;
  last_ts: string | null;     // last card event of the lesson, whatever its edition
  rewritten: boolean;         // the log has cards of an earlier edition: the chapter was rewritten since
}

const CARD_ID = /^([A-Z]+-[0-9]{3}\.C[0-9]+)\.S[0-9]+\.c[0-9]+$/;

/** 'MATH-101.C1.S2.c04' -> 'MATH-101.C1'. */
export function chapterOfCard(cardId: string): string | null {
  const found = CARD_ID.exec(cardId);
  return found ? found[1]! : null;
}

function byTime(a: QaEvent, b: QaEvent): number {
  if (a.ts !== b.ts) return a.ts < b.ts ? -1 : 1;
  return a.event_id < b.event_id ? -1 : a.event_id > b.event_id ? 1 : 0;
}

function emptyChapter(id: string): ChapterProgress {
  return { id, cards: new Map(), done: 0, mission: null, mission_return: null, last_ts: null, rewritten: false };
}

function emptyCard(id: string, ts: string): CardRecord {
  return { id, kp: null, done: false, skipped: false, known: false, later: false, errors: 0, sure_errors: 0, questions: {}, self_check: null,
    last_ts: ts };
}

function str(value: unknown): string | null {
  return typeof value === 'string' ? value : null;
}

/** Progress by chapter and by card. `editions`: the current edition of each chapter (editionsOf(manifest)). An
 * event of another edition says nothing about the cards of today: it only leaves `last_ts` and `rewritten`. */
export function deriveProgress(events: readonly QaEvent[], editions: Editions = new Map()): Map<string, ChapterProgress> {
  const out = new Map<string, ChapterProgress>();
  const chapterFor = (cardId: string): ChapterProgress | null => {
    const id = chapterOfCard(cardId);
    if (id === null) return null;
    let chapter = out.get(id);
    if (chapter === undefined) {
      chapter = emptyChapter(id);
      out.set(id, chapter);
    }
    return chapter;
  };

  for (const event of [...events].sort(byTime)) {
    const cardId = str(event.payload['card_id']) ?? event.ref_id;
    if (cardId === null) continue;
    const chapter = chapterFor(cardId);
    if (chapter === null) continue;
    // A work done from « À faire hors de l'app » is not where the student is in the lessons.
    if (event.payload['hors_lecon'] !== true) chapter.last_ts = event.ts;
    const edition = eventEdition(event, chapter.id);
    const current = editions.get(chapter.id);
    if (!isCurrent(edition, current)) {
      // A newer edition (a log imported into an app that is not up to date yet) is not a rewriting.
      if (current !== undefined && edition < current) chapter.rewritten = true;
      continue;
    }
    const p = event.payload;

    if (event.kind === 'mission_answered') {
      chapter.mission = { card_id: cardId, raw: p['raw'], confiance: (str(p['confiance']) as Confidence | null), ts: event.ts };
      continue;
    }
    if (event.kind !== 'card_answered' && event.kind !== 'card_skipped') continue;

    const isReturn = event.kind === 'card_answered' && p['retour_mission'] === true;
    let card: CardRecord;
    if (isReturn) {
      card = chapter.mission_return ?? emptyCard(cardId, event.ts);
      chapter.mission_return = card;
    } else {
      card = chapter.cards.get(cardId) ?? emptyCard(cardId, event.ts);
      chapter.cards.set(cardId, card);
    }
    card.last_ts = event.ts;

    if (event.kind === 'card_skipped' && p['raison'] === 'python_absent') {
      card.later = true;
      continue;
    }
    if (event.kind === 'card_skipped') {
      card.skipped = true;
      card.known = card.known || p['raison'] === 'section_connue';
      continue;
    }
    card.kp = str(p['kp']) ?? card.kp;
    const statut = str(p['statut']) as CardStatus | null;
    const questionId = str(p['question_id']);
    if (p['auto_evaluation'] === true) card.self_check = statut === 'correct';
    if (statut === 'incorrect') {
      card.errors += 1;
      if (p['confiance'] === 'sur') card.sure_errors += 1;
    }
    if (questionId !== null && (statut === 'correct' || statut === 'incorrect') && p['auto_evaluation'] !== true) {
      const record = card.questions[questionId] ?? { first: null, tries: 0, closed: false };
      record.tries += 1;
      if (record.first === null) record.first = statut === 'correct';
      if (statut === 'correct' || record.tries >= 2) record.closed = true;
      card.questions[questionId] = record;
    }
    if (p['final'] === true) {
      card.done = true;
      card.later = false;
    }
  }

  for (const chapter of out.values()) {
    // manifest n_cards counts the mission once (it is answered at the start, graded at its return).
    chapter.done = [...chapter.cards.values()].filter((card) => card.done || card.skipped).length
      + (chapter.mission_return?.done ? 1 : 0);
  }
  return out;
}

/** The cards passed by the test of their section and never answered: a lesson never opens on a section of those
 * (engine/lesson/plan.ts, openingSlot). */
export function passedByTest(progress: ChapterProgress | undefined): (cardId: string) => boolean {
  return (cardId) => {
    const card = progress?.cards.get(cardId);
    return card !== undefined && card.known && !card.done;
  };
}

/** A section closed by its test: some of its cards were passed by it, and nothing is left to do in the others. An answer
 * given to one of them since (on a device that did not know of the test yet) does not open it again. */
export function closedByTest(progress: ChapterProgress | undefined): (cardIds: readonly string[]) => boolean {
  return (cardIds) => {
    const cards = cardIds.map((id) => progress?.cards.get(id));
    return cards.some((card) => card?.known) && cards.every((card) => card !== undefined && (card.done || card.skipped));
  };
}

/** Share of the chapter's cards done, between 0 and 1. */
export function chapterShare(progress: ChapterProgress | undefined, nCards: number): number {
  if (progress === undefined || nCards <= 0) return 0;
  return Math.min(1, progress.done / nCards);
}

/** Nothing left to do in the lesson: every card done, or the chapter understood (learner.ts `understood`), with
 * or without its cards. What was verified is not taught again: the lesson stays open in the list, it is never
 * asked for. */
export function lessonDone(progress: ChapterProgress | undefined, nCards: number, compris: boolean): boolean {
  return compris || chapterShare(progress, nCards) >= 1;
}

export interface QuestionTally {
  first: number;              // questions right at the first try
  total: number;              // questions answered
}

/** First-try tally over some cards (the questions of a section, or of the whole chapter). */
export function firstTryTally(progress: ChapterProgress | undefined, cardIds: readonly string[]): QuestionTally {
  const tally = { first: 0, total: 0 };
  if (progress === undefined) return tally;
  for (const id of cardIds) {
    const card = progress.cards.get(id);
    if (card === undefined) continue;
    for (const record of Object.values(card.questions)) {
      if (record.first === null) continue;
      tally.total += 1;
      if (record.first) tally.first += 1;
    }
  }
  return tally;
}

/** Notions (kp) of the given cards that had at least one wrong try or a « Je n'avais pas trouvé ». */
export function notionsToReview(progress: ChapterProgress | undefined, cardIds: readonly string[]): string[] {
  if (progress === undefined) return [];
  const out: string[] = [];
  for (const id of cardIds) {
    const card = progress.cards.get(id);
    if (card === undefined || card.kp === null) continue;
    if ((card.errors > 0 || card.self_check === false) && !out.includes(card.kp)) out.push(card.kp);
  }
  return out;
}
