// Editions of a chapter's cards (docs/quant_academy/V2.md §3.3 and §5). A card is identified by its place
// (MATH-101.C2.S1.c05): when a chapter is rewritten, its new cards take the places of the old ones. The
// edition tells them apart: 0 for a chapter converted from its lesson, 1 when its cards are written by hand,
// then `edition = n` of cartes.toml at each rewriting. Every card event records the edition the student saw;
// an event of another edition stays in the log (notions, reviews, times and quizzes read it) but no longer
// closes a card. Pure functions: no clock, no I/O.

import type { Manifest } from '../content/types';
import type { QaEvent } from './db';

/** Chapters that were converted from their lesson before card events recorded an edition. The value is the
 * moment the hand-written cards went online (UTC), or null when an event without an edition always comes
 * from the converted cards (the rewriting comes after editions). Never remove a line: old logs need it. */
const CONVERTED_BEFORE: Readonly<Record<string, string | null>> = {
  'MATH-101.C2': '2026-12-22T16:31:22',
  'MATH-101.C3': '2026-12-22T16:31:22',
  'MATH-101.C4': '2026-12-22T16:31:22',
  'MATH-101.C5': '2026-12-22T16:31:22',
  'INFO-101.C1': null, 'INFO-101.C2': null, 'INFO-101.C3': null, 'INFO-101.C4': null,
  'FIN-101.C1': null, 'FIN-101.C2': null, 'FIN-101.C3': null, 'FIN-101.C4': null,
};

/** The edition in which something without a recorded edition was written at `ts`. Every chapter that is not in
 * the table had its first hand-written cards at that time: edition 1, whatever the current edition is today. */
function unrecorded(chapterId: string, ts: string): number {
  const until = CONVERTED_BEFORE[chapterId];
  return until !== undefined && (until === null || ts < until) ? 0 : 1;
}

function recorded(value: unknown): number | null {
  return typeof value === 'number' && Number.isInteger(value) && value >= 0 ? value : null;
}

/** The edition of the cards an event is about. */
export function eventEdition(event: Pick<QaEvent, 'ts' | 'payload'>, chapterId: string): number {
  return recorded(event.payload['edition']) ?? unrecorded(chapterId, event.ts);
}

export type Editions = ReadonlyMap<string, number>;

/** Current edition of every chapter that has cards. */
export function editionsOf(manifest: Manifest | null | undefined): Editions {
  const out = new Map<string, number>();
  for (const module of manifest?.modules ?? []) {
    for (const chapter of module.chapitres) {
      const edition = recorded(chapter.edition);       // absent from a manifest kept by an older version
      if (edition !== null) out.set(chapter.id, edition);
    }
  }
  return out;
}

/** True when what was written (an event, a saved place) is about the cards of today. Without a known
 * current edition, nothing is set aside. */
export function isCurrent(edition: number, current: number | undefined): boolean {
  return current === undefined || edition === current;
}

/** The saved place in a chapter, or undefined when it points into other cards than today's. */
export function currentPlace<P extends { ts: string; edition?: number }>(place: P | undefined, chapterId: string,
  current: number | undefined): P | undefined {
  if (place === undefined) return undefined;
  return isCurrent(recorded(place.edition) ?? unrecorded(chapterId, place.ts), current) ? place : undefined;
}
