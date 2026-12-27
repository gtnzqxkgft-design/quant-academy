// What « Continuer » opens, live: the log, the chapter opened last on this device and its saved place (store/next.ts).

import { useMemo } from 'react';
import type { Manifest } from '../content/types';
import type { Position } from '../screens/Lesson';
import { getKv, useLive, type QaEvent } from './db';
import { deriveProgress, type ChapterProgress } from './derive';
import { currentPlace, editionsOf } from './editions';
import type { LearnerState } from './learner';
import { pickContinue, workOf, type Pick, type Work } from './next';

export interface LastChapter {
  id: string;
  ts: string;
}

/** The place saved on this device in a chapter; undefined while it is read, and when there is none in its cards of today. */
function usePlace(id: string | undefined, editions: ReadonlyMap<string, number>): Position | undefined {
  const saved = useLive(async () => (id === undefined ? undefined : { id, place: await getKv<Position>(`pos:${id}`) }), [id]);
  return useMemo(() => (id !== undefined && saved?.id === id ? currentPlace(saved.place, id, editions.get(id)) : undefined), [saved, id, editions]);
}

/** `position`: the place in the chapter offered. */
export function useNext(manifest: Manifest | null, events: readonly QaEvent[] | undefined, learner: LearnerState | undefined):
  { work: Work | null; pick: Pick | null; progress: Map<string, ChapterProgress>; position: Position | undefined } {
  const last = useLive(() => getKv<LastChapter>('last-chapter'), []);
  const editions = useMemo(() => editionsOf(manifest), [manifest]);
  const progress = useMemo(() => deriveProgress(events ?? [], editions), [events, editions]);
  const lastPlace = usePlace(last?.id, editions);
  const work = useMemo(() => (manifest && learner ? workOf(manifest, progress, learner) : null), [manifest, progress, learner]);
  const pick = useMemo(() => (work ? pickContinue(work, last?.id ?? null, lastPlace?.key.endsWith('#fin') ?? false) : null),
    [work, last, lastPlace]);
  // Not always the chapter opened last: its own place then.
  const offered = pick?.entry?.chapter.id;
  const other = usePlace(offered !== undefined && offered !== last?.id ? offered : undefined, editions);
  return { work, pick, progress, position: offered === last?.id ? lastPlace : other };
}
