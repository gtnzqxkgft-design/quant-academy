// FSRS scheduler of the reviews (ts-fsrs 5.4.2, synthèse §2.6): requested retention 0.9 and the default
// weights. Two scheduler options are set, both documented in V2.md §5:
// - no short-term steps (enable_short_term: false): a review is due on a later day, never in 10 minutes,
//   since the queue is built once a day;
// - no fuzz: the same log always gives the same dates (the state is replayed from the events).

import {
  createEmptyCard, fsrs, forgetting_curve, generatorParameters, Rating, State, type Card, type Grade as FsrsGrade,
} from 'ts-fsrs';
import { DAY } from '../time/calendar';
import type { Grade } from './rating';

export const RETENTION = 0.9;

export const PARAMS = generatorParameters({ request_retention: RETENTION, enable_short_term: false, enable_fuzz: false });
const scheduler = fsrs(PARAMS);

export type FsrsCard = Card;
export { State };

const RATINGS: Record<Grade, FsrsGrade> = { again: Rating.Again, hard: Rating.Hard, good: Rating.Good };

export function rating(grade: Grade): FsrsGrade {
  return RATINGS[grade];
}

/** The card after a review at `when` (a new card is created on the day the notion was first seen). */
export function review(card: FsrsCard | null, seen: Date, when: Date, grade: Grade): FsrsCard {
  const current: FsrsCard = card !== null ? card : createEmptyCard(seen);
  return scheduler.next(current, when, RATINGS[grade]).card;
}

/** Probability of recall at `now` (FSRS forgetting curve). A notion never reviewed gets the curve of a
 * first review: initial stability of « Good » (w2), or of « Again » (w0) after an error in the lesson. */
export function recall(card: FsrsCard | null, seen: Date, now: Date, hadError: boolean): number {
  if (card !== null && card.state !== State.New) return scheduler.get_retrievability(card, now, false);
  const stability = PARAMS.w[hadError ? 0 : 2]!;
  const elapsed = Math.max(0, (now.getTime() - seen.getTime()) / DAY);
  return forgetting_curve(PARAMS.w, elapsed, stability);
}
