// Active time (synthèse §2.10): time spent on cards, answers and reviews. Every interaction on a work
// screen (lesson, reading, practice, quiz, reviews) is a sign of activity; the time between two signs
// counts when it is 2 minutes or less, and a longer pause is not counted at all. Each run of activity
// of one type is a block, written as `block_logged` (again while it grows: the reducer keeps the largest
// record of a block_id). Pure arithmetic is in `track`, tested on its own; the rest wires the browser.

import { append, blockLogged, newId } from './events';

export const GAP_MS = 2 * 60_000;            // a pause longer than this is not counted
export const BREAK_GAP_MS = 5 * 60_000;      // a pause at least this long counts as a break (pause proposals)
const FLUSH_MS = 30_000;

export type WorkType = 'lecon' | 'lecture' | 'revision' | 'pratique' | 'quiz' | 'cloture' | 'langue';

export interface Block {
  id: string;
  type: WorkType;
  start: number;
  last: number;
  active: number;
}

export interface Tracker {
  block: Block | null;
  closed: Block[];            // blocks finished since the last flush
  session: number;            // active ms since the last break (pause taken, or 5 min without activity)
}

export function emptyTracker(): Tracker {
  return { block: null, closed: [], session: 0 };
}

/** One sign of activity of `type` at time `t` (ms); returns the same tracker, updated. */
export function track(tracker: Tracker, type: WorkType, t: number, makeId: () => string = newId): Tracker {
  const block = tracker.block;
  if (block !== null && block.type === type && t >= block.last && t - block.last <= GAP_MS) {
    tracker.session += t - block.last;
    block.active += t - block.last;
    block.last = t;
    return tracker;
  }
  if (block !== null) {
    if (t - block.last >= BREAK_GAP_MS) tracker.session = 0;
    else if (t - block.last <= GAP_MS && t >= block.last) tracker.session += t - block.last;
    tracker.closed.push(block);
  }
  tracker.block = { id: makeId(), type, start: t, last: t, active: 0 };
  return tracker;
}

// ---- browser wiring ---------------------------------------------------------------------------------

const tracker = emptyTracker();
const written = new Map<string, number>();     // block id -> active ms already written

export function workTypeOf(hash: string): WorkType | null {
  if (/^#\/lecon\/[^/]+\/texte/.test(hash)) return 'lecture';
  if (hash.startsWith('#/lecon/')) return 'lecon';
  if (hash.startsWith('#/revision')) return 'revision';
  if (hash.startsWith('#/pratique/')) return 'pratique';
  if (hash.startsWith('#/cloture')) return 'cloture';
  if (/^#\/langues\/[a-z]+\/./.test(hash)) return 'langue';      // a day, the words, the ear; not the page of a language
  if (hash.startsWith('#/quiz/') || hash.startsWith('#/test/')) return 'quiz';
  return null;
}

function write(block: Block): void {
  if (block.active <= 0 || written.get(block.id) === block.active) return;
  written.set(block.id, block.active);
  void append(blockLogged({
    block_id: block.id, type: block.type, debut: new Date(block.start).toISOString(),
    fin: new Date(block.last).toISOString(), active_ms: Math.round(block.active),
  }));
}

export function flushActivity(): void {
  for (const block of tracker.closed.splice(0)) write(block);
  if (tracker.block) write(tracker.block);
}

/** The progress was erased from this device: the time measured so far leaves with it. */
export function resetActivity(): void {
  Object.assign(tracker, emptyTracker());
  written.clear();
}

/** A sign of activity now, on the current screen (ignored outside the work screens). */
export function ping(now: number = Date.now()): void {
  if (typeof location === 'undefined') return;
  const type = workTypeOf(location.hash);
  if (type === null) return;
  track(tracker, type, now);
  if (tracker.closed.length > 0) flushActivity();
}

/** Active ms since the last break (for the pause proposals). */
export function workedSinceBreak(now: number = Date.now()): number {
  const block = tracker.block;
  if (block !== null && now - block.last >= BREAK_GAP_MS) return 0;
  return tracker.session;
}

/** The student took a break: the next proposal waits for another 45 minutes of work. */
export function breakTaken(): void {
  tracker.session = 0;
}

let started = false;

export function initActivity(): void {
  if (started || typeof window === 'undefined') return;
  started = true;
  let lastScroll = 0;
  const onInput = () => ping();
  window.addEventListener('pointerdown', onInput, { passive: true, capture: true });
  window.addEventListener('keydown', onInput, { capture: true });
  window.addEventListener('scroll', () => {
    const now = Date.now();
    if (now - lastScroll > 5_000) {
      lastScroll = now;
      ping(now);
    }
  }, { passive: true });
  window.addEventListener('hashchange', () => { flushActivity(); ping(); });
  document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden') flushActivity(); });
  window.addEventListener('pagehide', flushActivity);
  window.setInterval(flushActivity, FLUSH_MS);
  ping();
}
