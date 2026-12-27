// Reviews (synthèse §2.6): automatic rating, FSRS options, the day's queue and the variant drawn.

import { describe, expect, it } from 'vitest';
import { createEmptyCard, State } from 'ts-fsrs';
import { cleanSuccess, gradeOf, type ReviewOutcome } from './rating';
import { PARAMS, recall, review } from './scheduler';
import { buildQueue, interleave, MAX_ITEMS, pickVariant, questionOf, type NotionMeta, type QueueEntry } from './queue';
import type { NotionState } from '../../store/learner';
import type { Domain } from '../../content/types';
import { addDays, daysBetween } from '../time/calendar';

const base: ReviewOutcome = { correct: true, tries: 1, hints: 0, solution: false, confidence: 'sur' };

describe('rating (synthèse §2.6)', () => {
  it('wrong after two tries, or with the solution shown: Again', () => {
    expect(gradeOf({ ...base, correct: false, tries: 2 })).toBe('again');
    expect(gradeOf({ ...base, solution: true })).toBe('again');
  });
  it('« Au hasard », even when right: Again', () => {
    expect(gradeOf({ ...base, confidence: 'hasard' })).toBe('again');
  });
  it('right at the second try or with a hint: Hard', () => {
    expect(gradeOf({ ...base, tries: 2 })).toBe('hard');
    expect(gradeOf({ ...base, hints: 1 })).toBe('hard');
  });
  it('right at the first try: « Hésitant » Hard, « Sûr » Good', () => {
    expect(gradeOf({ ...base, confidence: 'hesitant' })).toBe('hard');
    expect(gradeOf(base)).toBe('good');
  });
  it('never Easy, whatever the outcome', () => {
    const grades = new Set<string>();
    for (const correct of [true, false]) for (const tries of [1, 2]) for (const hints of [0, 1, 3])
      for (const solution of [true, false]) for (const confidence of ['sur', 'hesitant', 'hasard', null] as const)
        grades.add(gradeOf({ correct, tries, hints, solution, confidence }));
    expect([...grades].sort()).toEqual(['again', 'good', 'hard']);
  });
  it('a clean success is right at the first try, without help, and not a guess', () => {
    expect(cleanSuccess(base)).toBe(true);
    expect(cleanSuccess({ ...base, confidence: 'hesitant' })).toBe(true);
    expect(cleanSuccess({ ...base, hints: 1 })).toBe(false);
    expect(cleanSuccess({ ...base, confidence: 'hasard' })).toBe(false);
    expect(cleanSuccess({ ...base, tries: 2 })).toBe(false);
  });
});

describe('FSRS scheduler (ts-fsrs 5.4.2)', () => {
  const seen = new Date(2026, 11, 15, 10);
  const first = new Date(2026, 11, 16, 9);
  it('targets a retention of 0.9, without short-term steps nor fuzz', () => {
    expect(PARAMS.request_retention).toBe(0.9);
    expect(PARAMS.enable_short_term).toBe(false);
    expect(PARAMS.enable_fuzz).toBe(false);
  });
  it('a review is always due on a later day, longer after Good than after Hard than after Again', () => {
    const again = review(null, seen, first, 'again');
    const hard = review(null, seen, first, 'hard');
    const good = review(null, seen, first, 'good');
    expect(daysBetween(first, again.due)).toBeGreaterThanOrEqual(1);
    expect(again.due.getTime()).toBeLessThan(hard.due.getTime());
    expect(hard.due.getTime()).toBeLessThan(good.due.getTime());
    expect(good.state).toBe(State.Review);
  });
  it('the same log gives the same dates (no fuzz)', () => {
    const a = review(review(null, seen, first, 'good'), seen, addDays(first, 3), 'hard');
    const b = review(review(null, seen, first, 'good'), seen, addDays(first, 3), 'hard');
    expect(a.due.toISOString()).toBe(b.due.toISOString());
  });
  it('the probability of recall falls with time, faster after an error', () => {
    const later = addDays(seen, 5);
    expect(recall(null, seen, addDays(seen, 1), false)).toBeGreaterThan(recall(null, seen, later, false));
    expect(recall(null, seen, later, true)).toBeLessThan(recall(null, seen, later, false));
    expect(recall(createEmptyCard(seen), seen, later, false)).toBe(recall(null, seen, later, false));
  });
});

function notion(id: string, due: Date, errors = 0, seen = addDays(due, -1)): NotionState {
  return {
    id, level: 'en_cours', taught: true, seen: seen.toISOString(), successes: 1, streak: 0, errors, card: null, reviews: 0,
    last_review: null, forced: null, forced_at: null, due: due.toISOString(),
  };
}

function meta(id: string, domain: Domain, pool: string[] = [`${id}.Q/0`]): NotionMeta {
  return { id, titre: id, chapter: id.split(':')[0]!, domain, pool };
}

describe('the day\'s queue', () => {
  const now = new Date(2026, 11, 16, 9);
  it('holds only the notions due today that have a question to ask', () => {
    const notions = new Map([
      ['A:1', notion('A:1', addDays(now, 0))],
      ['A:2', notion('A:2', addDays(now, 1))],
      ['A:3', notion('A:3', addDays(now, -2))],
      ['A:4', notion('A:4', addDays(now, -1))],
    ]);
    const catalog = new Map([
      ['A:1', meta('A:1', 'maths')], ['A:2', meta('A:2', 'maths')], ['A:3', meta('A:3', 'maths')], ['A:4', meta('A:4', 'maths', [])],
    ]);
    const queue = buildQueue(notions, catalog, now, 40);
    expect(queue.entries.map((e) => e.kp).sort()).toEqual(['A:1', 'A:3']);
    expect(queue.due).toBe(2);
    expect(queue.postponed).toBe(0);
    expect(queue.seconds).toBe(80);
  });
  it('is capped at 30 elements, or 25 minutes with the student\'s own pace', () => {
    const notions = new Map<string, NotionState>();
    const catalog = new Map<string, NotionMeta>();
    for (let k = 0; k < 50; k += 1) {
      const id = `C${k % 5}:${k}`;
      notions.set(id, notion(id, addDays(now, -1)));
      catalog.set(id, meta(id, (['maths', 'physique', 'info', 'finance', 'pro'] as Domain[])[k % 5]!));
    }
    const fast = buildQueue(notions, catalog, now, 20);
    expect(fast.entries.length).toBe(MAX_ITEMS);
    expect(fast.postponed).toBe(20);
    const slow = buildQueue(notions, catalog, now, 100);
    expect(slow.entries.length).toBe(15);                 // 25 min / 100 s
    expect(slow.seconds).toBeLessThanOrEqual(25 * 60);
  });
  it('keeps the most fragile notions when it postpones', () => {
    const notions = new Map<string, NotionState>();
    const catalog = new Map<string, NotionMeta>();
    for (let k = 0; k < 40; k += 1) {
      const id = `C:${String(k).padStart(2, '0')}`;
      // the larger k, the longer ago the notion was seen: the lower its probability of recall
      notions.set(id, notion(id, addDays(now, -1), 0, addDays(now, -1 - k)));
      catalog.set(id, meta(id, k % 2 === 0 ? 'maths' : 'finance'));
    }
    const queue = buildQueue(notions, catalog, now, 10);
    const kept = new Set(queue.entries.map((e) => e.kp));
    expect(kept.size).toBe(30);
    for (let k = 10; k < 40; k += 1) expect(kept.has(`C:${String(k).padStart(2, '0')}`)).toBe(true);
    expect(queue.entries[0]!.kp).toBe('C:39');
  });
  it('never puts the same notion, nor while possible the same domain, twice in a row', () => {
    const entries: QueueEntry[] = [
      { kp: 'm1', chapter: 'M', domain: 'maths', recall: 0.1 },
      { kp: 'm2', chapter: 'M', domain: 'maths', recall: 0.2 },
      { kp: 'm3', chapter: 'M', domain: 'maths', recall: 0.3 },
      { kp: 'f1', chapter: 'F', domain: 'finance', recall: 0.4 },
      { kp: 'f2', chapter: 'F', domain: 'finance', recall: 0.5 },
      { kp: 'p1', chapter: 'P', domain: 'physique', recall: 0.6 },
    ];
    const order = interleave(entries);
    expect(order.map((e) => e.kp)).toEqual(['m1', 'f1', 'm2', 'f2', 'm3', 'p1']);
    for (let k = 1; k < order.length; k += 1) {
      expect(order[k]!.kp).not.toBe(order[k - 1]!.kp);
      expect(order[k]!.domain).not.toBe(order[k - 1]!.domain);
    }
  });
});

describe('the variant asked', () => {
  const pool = ['X.K01/0', 'X.K01/1', 'X.K02/0', 'X.E01/0'];
  it('is a variant never seen when there is one, from the question seen least recently', () => {
    const seen = new Map([['X.K01/0', '2026-12-10'], ['X.K02/0', '2026-12-12']]);
    const pick = pickVariant(pool, (id) => seen.get(id) ?? null, 'seed');
    expect(['X.E01/0', 'X.K01/1']).toContain(pick);
    expect(pickVariant(['X.K01/0', 'X.K01/1', 'X.K02/0', 'X.K02/1'], (id) => seen.get(id) ?? null, 's')).toBe('X.K01/1');
  });
  it('is the one seen least recently once all were seen', () => {
    const seen = new Map([['X.K01/0', '2026-12-10'], ['X.K01/1', '2026-12-09'], ['X.K02/0', '2026-12-12'], ['X.E01/0', '2026-12-11']]);
    expect(pickVariant(pool, (id) => seen.get(id) ?? null, 'seed')).toBe('X.K01/1');
  });
  it('is the same for the same seed', () => {
    expect(pickVariant(pool, () => null, 'a')).toBe(pickVariant(pool, () => null, 'a'));
    expect(pickVariant([], () => null, 'a')).toBeNull();
    expect(questionOf('MATH-101.C1.K03/2')).toBe('MATH-101.C1.K03');
  });
});
