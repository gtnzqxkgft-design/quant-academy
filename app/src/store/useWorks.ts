// Live access to the works done outside the app (works.ts).

import { useMemo } from 'react';
import type { ChapterContent, Manifest } from '../content/types';
import { useEvents } from './useLearner';
import { deriveWorks, worksOf, type WorkLists, type WorkRecord } from './works';

/** What the log says of one work, for the cards on screen (their edition), or undefined. */
export function useWork(chapter: Pick<ChapterContent, 'id' | 'edition'>, cardId: string): WorkRecord | undefined {
  const events = useEvents();
  return useMemo(() => deriveWorks((events ?? []).filter((event) => event.ref_id === cardId), new Map([[chapter.id, chapter.edition]])).get(cardId),
    [events, chapter.id, chapter.edition, cardId]);
}

/** The works put off and done, or null until the manifest and the log are read. */
export function useWorks(manifest: Manifest | null): WorkLists | null {
  const events = useEvents();
  return useMemo(() => (manifest && events ? worksOf(manifest, events) : null), [manifest, events]);
}
