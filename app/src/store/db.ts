// IndexedDB of the v2 app (docs/quant_academy/V2.md §5): database `quant-academy-v2`, an append-only
// `events` table (same envelope as v1, schema_v 3) and a small `kv` table (settings, reading position).

import Dexie, { liveQuery, type Table } from 'dexie';
import { useEffect, useState } from 'react';

export type EventKind =
  | 'card_answered' | 'card_skipped' | 'hint_revealed' | 'solution_revealed' | 'mission_answered'
  | 'exercise_answered' | 'review_answered' | 'quiz_submitted' | 'block_logged' | 'time_declared'
  | 'settings_changed' | 'plan_written'
  | 'chapter_set_aside' | 'chapter_resumed' | 'chapter_tested' | 'section_tested'
  | 'word_reviewed' | 'listen_answered' | 'scene_checked' | 'dose_done';        // the languages (store/langues.ts)

export const EVENT_KINDS: readonly EventKind[] = [
  'card_answered', 'card_skipped', 'hint_revealed', 'solution_revealed', 'mission_answered', 'exercise_answered',
  'review_answered', 'quiz_submitted', 'block_logged', 'time_declared', 'settings_changed', 'plan_written',
  'chapter_set_aside', 'chapter_resumed', 'chapter_tested', 'section_tested',
  'word_reviewed', 'listen_answered', 'scene_checked', 'dose_done',
];

export interface QaEvent {
  event_id: string;           // uuid4
  user_id: string;            // 'default'
  ts: string;                 // UTC, fixed width: 'YYYY-MM-DDTHH:MM:SS.ffffffZ'
  kind: EventKind;
  module_id: string | null;
  ref_id: string | null;
  schema_v: 3;
  payload: Record<string, unknown>;
}

export interface KvRow {
  key: string;
  value: unknown;
}

class QaDatabase extends Dexie {
  events!: Table<QaEvent, string>;
  kv!: Table<KvRow, string>;

  constructor() {
    super('quant-academy-v2');
    this.version(1).stores({ events: '&event_id, ts, kind, ref_id', kv: '&key' });
  }
}

export const db = new QaDatabase();

/** Ask the browser not to evict the progress and the courses (navigator.storage.persist): at each opening, and when the
 * student asks for all the courses. It decides alone; Moi shows what it answered (navigator.storage.persisted). */
export async function requestPersistence(): Promise<void> {
  try {
    await navigator.storage?.persist?.();
  } catch {
    // Storage API missing, or a question the student closed: nothing to do.
  }
}

export async function getKv<T>(key: string): Promise<T | undefined> {
  const row = await db.kv.get(key);
  return row === undefined ? undefined : (row.value as T);
}

export async function setKv(key: string, value: unknown): Promise<void> {
  await db.kv.put({ key, value });
}

export async function dropKv(key: string): Promise<void> {
  await db.kv.delete(key);
}

/** Every row whose key starts with `prefix` (the module tests in progress). */
export async function listKv<T>(prefix: string): Promise<T[]> {
  return (await db.kv.where('key').startsWith(prefix).toArray()).map((row) => row.value as T);
}

/** Subscribes a component to an IndexedDB query; `undefined` until the first result. */
export function useLive<T>(query: () => Promise<T>, deps: readonly unknown[]): T | undefined {
  const [value, setValue] = useState<T | undefined>(undefined);
  useEffect(() => {
    const subscription = liveQuery(query).subscribe({
      next: (result) => setValue(() => result),
      error: () => undefined,
    });
    return () => subscription.unsubscribe();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, deps);
  return value;
}
