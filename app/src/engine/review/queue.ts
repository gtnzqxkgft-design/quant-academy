// The day's review queue (synthèse §2.6): one element per notion, never a quiz, exam or diagnostic
// question (the pools come from the exporter), and:
// - only notions due today (FSRS due date, or forced earlier) whose pool has a question;
// - at most 30 elements or 25 minutes (estimated with the student's own review times); what does not
//   fit is postponed, starting with the highest probability of recall;
// - the most fragile first (lowest probability of recall);
// - never the same notion twice in a row, domains mixed (no two neighbours of the same domain while
//   another domain is left).

import type { Domain, Manifest } from '../../content/types';
import type { NotionState } from '../../store/learner';
import { isDue } from '../../store/learner';
import { recall } from './scheduler';

export const MAX_ITEMS = 30;
export const MAX_MINUTES = 25;

export interface NotionMeta {
  id: string;
  titre: string;
  chapter: string;
  domain: Domain;
  pool: readonly string[];
}

export interface QueueEntry {
  kp: string;
  chapter: string;
  domain: Domain;
  recall: number;
}

export interface Queue {
  entries: QueueEntry[];
  due: number;                // notions due today with a pool
  postponed: number;          // due but left for another day (cap)
  seconds: number;            // estimated length of the queue
}

/** Notions due today that can be reviewed, with their probability of recall at `now`. */
export function dueNotions(notions: ReadonlyMap<string, NotionState>, catalog: ReadonlyMap<string, NotionMeta>,
  now: Date): QueueEntry[] {
  const out: QueueEntry[] = [];
  for (const n of notions.values()) {
    const meta = catalog.get(n.id);
    if (meta === undefined || meta.pool.length === 0 || !isDue(n, now)) continue;
    out.push({ kp: n.id, chapter: meta.chapter, domain: meta.domain, recall: recall(n.card, new Date(n.seen), now, n.errors > 0) });
  }
  return out.sort((a, b) => a.recall - b.recall || (a.kp < b.kp ? -1 : a.kp > b.kp ? 1 : 0));
}

/** Orders the entries so that two neighbours never share a notion and, while possible, a domain; the
 * most fragile entry that fits is taken each time. */
export function interleave(entries: readonly QueueEntry[]): QueueEntry[] {
  const left = [...entries];
  const out: QueueEntry[] = [];
  while (left.length > 0) {
    const previous = out[out.length - 1];
    let k = previous ? left.findIndex((e) => e.domain !== previous.domain && e.kp !== previous.kp) : 0;
    if (k < 0) k = left.findIndex((e) => e.kp !== previous!.kp);
    if (k < 0) k = 0;
    out.push(left.splice(k, 1)[0]!);
  }
  return out;
}

export function buildQueue(notions: ReadonlyMap<string, NotionState>, catalog: ReadonlyMap<string, NotionMeta>, now: Date,
  secondsPerItem: number, maxItems = MAX_ITEMS, maxMinutes = MAX_MINUTES): Queue {
  const due = dueNotions(notions, catalog, now);
  const cap = Math.max(1, Math.min(maxItems, Math.floor((maxMinutes * 60) / Math.max(1, secondsPerItem))));
  const kept = due.slice(0, cap);
  return {
    entries: interleave(kept),
    due: due.length,
    postponed: due.length - kept.length,
    seconds: kept.length * secondsPerItem,
  };
}

/** The notions that can come back in the reviews, from the manifest (pools written by the exporter). */
export function catalogOf(manifest: Manifest): Map<string, NotionMeta> {
  const out = new Map<string, NotionMeta>();
  for (const module of manifest.modules) {
    for (const chapter of module.chapitres) {
      for (const notion of chapter.notions ?? []) {
        out.set(notion.id, { id: notion.id, titre: notion.titre, chapter: chapter.id, domain: module.domain, pool: notion.pool });
      }
    }
  }
  return out;
}

// ---- the variant asked ---------------------------------------------------------------------------------

function hash(text: string): number {
  let h = 0x811c9dc5;
  for (let k = 0; k < text.length; k += 1) {
    h ^= text.charCodeAt(k);
    h = Math.imul(h, 0x01000193) >>> 0;
  }
  return h;
}

/** Authored question of an item id: 'MATH-101.C1.K03/2' -> 'MATH-101.C1.K03'. */
export function questionOf(itemId: string): string {
  return itemId.split('/', 1)[0]!;
}

/** The variant to ask: one never seen if there is one (from the question seen least recently), else the
 * one seen least recently; ties broken by a hash of `seed` (the day and the notion), so that the same day
 * gives the same choice. */
export function pickVariant(pool: readonly string[], lastSeen: (itemId: string) => string | null, seed: string): string | null {
  if (pool.length === 0) return null;
  const questionLast = new Map<string, string>();
  for (const item of pool) {
    const seen = lastSeen(item);
    const q = questionOf(item);
    if (seen !== null && (questionLast.get(q) ?? '') < seen) questionLast.set(q, seen);
  }
  const scored = pool.map((item) => ({
    item,
    seen: lastSeen(item),
    question: questionLast.get(questionOf(item)) ?? '',
    tie: hash(`${seed}|${item}`),
  }));
  scored.sort((a, b) => {
    if ((a.seen === null) !== (b.seen === null)) return a.seen === null ? -1 : 1;
    if (a.seen === null) return a.question < b.question ? -1 : a.question > b.question ? 1 : a.tie - b.tie;
    return a.seen! < b.seen! ? -1 : a.seen! > b.seen! ? 1 : a.tie - b.tie;
  });
  return scored[0]!.item;
}
