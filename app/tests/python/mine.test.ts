// « Reprendre mon programme » (app/src/python/mine.ts): the last right program, of this edition, whatever the order of the events.

import { describe, expect, it } from 'vitest';
import type { QaEvent } from '../../src/store/db';
import { lastRight } from '../../src/python/mine';

const Q = 'INFO-101.C1.K30';
const answer = (ts: string, text: unknown, more: Record<string, unknown> = {}): QaEvent => ({
  user_id: 'default', module_id: 'INFO-101',
  event_id: ts, ts, kind: 'card_answered', ref_id: 'INFO-101.C1.S5.c01', schema_v: 3,
  payload: { question_id: Q, statut: 'correct', edition: 1, raw: { a: text }, ...more },
});

describe('the last right program', () => {
  it('is the latest one, whatever the order in which the events are read', () => {
    expect(lastRight([answer('2026-12-28T10:00:00Z', 'x = 2'), answer('2026-12-27T10:00:00Z', 'x = 1')], Q, 1, 'a')).toBe('x = 2');
  });
  it('is not a wrong one, nor another question, nor a card written again since', () => {
    const others = [
      answer('2026-12-29T10:00:00Z', 'faux', { statut: 'incorrect' }), answer('2026-12-29T10:00:00Z', 'lu', { statut: 'lu' }),
      answer('2026-12-29T10:00:00Z', 'autre', { question_id: 'INFO-101.C1.K28' }), answer('2026-12-29T10:00:00Z', 'ancien', { edition: 0 }),
    ];
    expect(lastRight(others, Q, 1, 'a')).toBeNull();
    expect(lastRight([...others, answer('2026-12-27T10:00:00Z', 'x = 1')], Q, 1, 'a')).toBe('x = 1');
  });
  it('is nothing when the answer has no text', () => {
    expect(lastRight([answer('2026-12-27T10:00:00Z', undefined), answer('2026-12-27T09:00:00Z', 'x = 1')], Q, 1, 'a')).toBeNull();
    expect(lastRight([answer('2026-12-27T10:00:00Z', 'x = 1', { raw: null })], Q, 1, 'a')).toBeNull();
    expect(lastRight([], Q, 1, 'a')).toBeNull();
  });
});
