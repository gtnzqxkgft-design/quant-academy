// Automatic FSRS rating of a review (docs/quant_academy/recherche/05_synthese.md §2.6): no Anki buttons
// for a question the machine grades. Easy is never given automatically.
//
//   wrong after 2 tries, or solution shown          -> Again
//   « Au hasard », even when right (no real recall) -> Again
//   right at the 2nd try, or with a hint            -> Hard
//   right at the 1st try, « Hésitant »              -> Hard
//   right at the 1st try, « Sûr »                   -> Good

import type { Confidence } from '../../store/events';

export type Grade = 'again' | 'hard' | 'good';

export interface ReviewOutcome {
  correct: boolean;           // the last counted try was right
  tries: number;              // counted tries (1 or 2)
  hints: number;              // hints revealed before the answer was right
  solution: boolean;          // the solution was shown
  confidence: Confidence | null;
}

export function gradeOf(outcome: ReviewOutcome): Grade {
  if (!outcome.correct || outcome.solution) return 'again';
  if (outcome.confidence === 'hasard') return 'again';
  if (outcome.tries >= 2 || outcome.hints > 0) return 'hard';
  if (outcome.confidence === 'sur') return 'good';
  return 'hard';
}

/** A success that counts for mastery: right at the first try, no hint, no solution, not a guess. */
export function cleanSuccess(outcome: ReviewOutcome): boolean {
  return outcome.correct && outcome.tries === 1 && outcome.hints === 0 && !outcome.solution
    && outcome.confidence !== 'hasard';
}
