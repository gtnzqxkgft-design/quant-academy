// « Reprendre mon programme »: the last program of his that was right, read in his answers, so that it follows him from one device to another.

import type { QaEvent } from '../store/db';

/** Null when he never had it right in this edition of the chapter: a card written again may ask for another program. */
export function lastRight(events: readonly QaEvent[], questionId: string, edition: number, partId: string): string | null {
  let last: QaEvent | null = null;
  for (const event of events) {
    const { question_id, statut, edition: of } = event.payload;
    if (event.kind === 'card_answered' && question_id === questionId && statut === 'correct' && of === edition && (last === null || event.ts > last.ts)) last = event;
  }
  const raw = last?.payload['raw'] as Record<string, unknown> | null | undefined;
  const text = raw?.[partId];
  return typeof text === 'string' && text.trim() !== '' ? text : null;
}
