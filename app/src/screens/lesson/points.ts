// The chapter as a constellation (ui/Nuit.tsx): one point by section, from what is really done.

import type { ChapterContent } from '../../content/types';
import type { ChapterProgress } from '../../store/derive';
import type { Point } from '../../ui/Nuit';

type Card = ChapterContent['sections'][number]['cards'][number];

export const seen = (card: Card, p: ChapterProgress | undefined): boolean =>
  (card.kind === 'mission' ? p?.mission != null : !!(p?.cards.get(card.id)?.done || p?.cards.get(card.id)?.skipped));

/** `at`: the section he is in (null: none, the chapter is over). */
export function pointsOf(chapter: ChapterContent | null, p: ChapterProgress | undefined, at: number | null): Point[] {
  return (chapter?.sections ?? []).map((section, k) => {
    const cards = section.cards.filter((card) => !card.only_if_error);
    const done = cards.filter((card) => seen(card, p)).length;
    return { titre: section.titre, etat: k === at ? 'ici' : cards.length > 0 && done === cards.length ? 'fait' : 'a-faire', part: done / Math.max(1, cards.length) };
  });
}
