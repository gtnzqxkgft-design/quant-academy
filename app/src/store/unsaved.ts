// What this device could not write: its storage is full, or the browser refuses it. These events wait here, in
// memory, until they are written (tried again at each later writing, and on demand). With an account they also go
// online meanwhile (account/engine.ts). The student is told at once (ui/Unsaved.tsx): nothing is lost in silence.
// The copy of a module test in progress (store/moduleTest.ts) is not an event, it stays on this device: it waits here in
// the same way.

import { useSyncExternalStore } from 'react';
import { db, type QaEvent } from './db';
import type { TestDraft } from './moduleTest';

/** Kinds of events the student calls « une réponse »: a paper handed in (quiz, module test, section test) is one. */
export const ANSWER_KINDS: readonly QaEvent['kind'][] = [
  'card_answered', 'mission_answered', 'exercise_answered', 'review_answered', 'quiz_submitted', 'chapter_tested', 'section_tested',
  'word_reviewed', 'listen_answered', 'scene_checked',
];

/** A chapter said known or taken back is a choice, not an answer: it is progress all the same. */
export const isWork = (event: QaEvent): boolean => ANSWER_KINDS.includes(event.kind) || event.kind === 'chapter_set_aside';

export interface Unsaved {
  events: readonly QaEvent[];         // not written on this device
  online: ReadonlySet<string>;        // among them, those the account has
  tests: ReadonlyMap<string, TestDraft>;      // module tests in progress whose last copy is not written, by key
  full: boolean;                      // the last writing failed because there is no room left
}

const NONE: Unsaved = { events: [], online: new Set(), tests: new Map(), full: false };
let state = NONE;
const listeners = new Set<() => void>();

function change(next: Unsaved): void {
  if (next.events.length === state.events.length && next.online.size === state.online.size && next.tests === state.tests && next.full === state.full) return;
  state = next;
  for (const listener of [...listeners]) listener();
}

export function unsaved(): Unsaved {
  return state;
}

/** The unsaved events that are nowhere else than in this page. */
export function onlyHere(from: Unsaved = state): QaEvent[] {
  return from.events.filter((event) => !from.online.has(event.event_id));
}

/** The answers of the module tests in progress whose last copy is only in this page. */
export function testAnswers(from: Unsaved = state): number {
  return [...from.tests.values()].reduce((n, draft) => n + Object.keys(draft.paper?.answers ?? {}).length, 0);
}

export function onUnsaved(listener: () => void): () => void {
  listeners.add(listener);
  return () => { listeners.delete(listener); };
}

export function useUnsaved(): Unsaved {
  return useSyncExternalStore(onUnsaved, unsaved, unsaved);
}

/** Whether a writing failed for lack of room (the error of the browser is often inside the one of Dexie). */
export function isFull(error: unknown): boolean {
  for (let e = error as { name?: string; message?: string; inner?: unknown; failures?: unknown[] } | null | undefined, k = 0; e && k < 4; k += 1) {
    if (e.name === 'QuotaExceededError' || /quota/i.test(e.message ?? '')) return true;
    e = (e.inner ?? e.failures?.[0]) as typeof e;
  }
  return false;
}

/** A writing of the app or of the account failed, or worked again. */
export function noteRoom(room: boolean): void {
  change({ ...state, full: !room });
}

/** Events that could not be written: they wait here. */
export function keepUnsaved(events: readonly QaEvent[], error: unknown): void {
  const known = new Set(state.events.map((event) => event.event_id));
  change({ ...state, events: [...state.events, ...events.filter((event) => !known.has(event.event_id))], full: isFull(error) });
}

/** The account has them: they are safe, even if this device never writes them. */
export function unsavedOnline(ids: Iterable<string>): void {
  const mine = new Set(state.events.map((event) => event.event_id));
  change({ ...state, online: new Set([...state.online, ...[...ids].filter((id) => mine.has(id))]) });
}

/** The progress was erased from this device. */
export function clearUnsaved(): void {
  copies.clear();
  change(NONE);
}

const copies = new Map<string, TestDraft>();         // the last copy of each test in progress, written or being written

/** Writes the copy of a module test in progress. When it cannot be written, it waits here until the next answer. */
export async function writeTest(key: string, draft: TestDraft): Promise<boolean> {
  copies.set(key, draft);
  try {
    await db.kv.put({ key, value: draft });
  } catch (error) {
    if (copies.get(key) === draft) change({ ...state, tests: new Map(state.tests).set(key, draft), full: isFull(error) });
    return false;
  }
  if (copies.get(key) === draft) dropWaiting(key);
  return true;
}

function dropWaiting(key: string): void {
  if (!state.tests.has(key)) return;
  const tests = new Map(state.tests);
  tests.delete(key);
  change({ ...state, tests, full: state.full && state.events.length + tests.size > 0 });
}

/** The test is over, or given up. */
export function forgetTest(key: string): void {
  copies.delete(key);
  dropWaiting(key);
}

/** Tries to write what waits. true when nothing waits any more. */
export async function retryUnsaved(): Promise<boolean> {
  const events = await retryEvents();
  let tests = true;
  for (const [key, draft] of state.tests) if (copies.get(key) === draft) tests = await writeTest(key, draft) && tests;
  return events && tests;
}

async function retryEvents(): Promise<boolean> {
  const waiting = state.events;
  if (waiting.length === 0) return true;
  const ids = waiting.map((event) => event.event_id);
  try {
    await db.transaction('rw', db.events, async () => {
      const here = new Set(await db.events.where('event_id').anyOf(ids).primaryKeys());
      await db.events.bulkAdd(waiting.filter((event) => !here.has(event.event_id)));
    });
  } catch (error) {
    noteRoom(!isFull(error));
    return false;
  }
  const written = new Set(ids);
  const events = state.events.filter((event) => !written.has(event.event_id));
  change({ ...state, events, online: new Set([...state.online].filter((id) => !written.has(id))), full: false });
  return events.length === 0;
}
