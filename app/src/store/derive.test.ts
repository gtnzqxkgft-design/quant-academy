// The progress reducer (docs/quant_academy/recherche/05_synthese.md §4.11): replaying a log gives the
// same state, whatever the order the events are read in.

import { describe, expect, it } from 'vitest';
import type { QaEvent } from './db';
import { chapterOfCard, chapterShare, deriveProgress, firstTryTally, notionsToReview } from './derive';

let n = 0;
function ev(kind: QaEvent['kind'], ref: string, payload: Record<string, unknown>): QaEvent {
  n += 1;
  return {
    event_id: `00000000-0000-4000-8000-${String(n).padStart(12, '0')}`,
    user_id: 'default',
    ts: `2026-12-16T10:00:${String(n).padStart(2, '0')}.000000Z`,
    kind,
    module_id: 'MATH-101',
    ref_id: ref,
    schema_v: 3,
    payload,
  };
}

const C = 'MATH-101.C1';
const log: QaEvent[] = [
  ev('card_answered', `${C}.S1.c01`, { card_id: `${C}.S1.c01`, statut: 'lu', final: true, kp: `${C}:S1` }),
  // right at the first try
  ev('card_answered', `${C}.S1.c02`, { card_id: `${C}.S1.c02`, question_id: `${C}.K01`, statut: 'correct', essai: 1,
    final: true, kp: `${C}:priorites` }),
  // wrong (« Sûr »), then right
  ev('card_answered', `${C}.S1.c03`, { card_id: `${C}.S1.c03`, question_id: `${C}.K02`, statut: 'incorrect', essai: 1,
    confiance: 'sur', final: false, kp: `${C}:signes` }),
  ev('card_answered', `${C}.S1.c03`, { card_id: `${C}.S1.c03`, question_id: `${C}.K02`, statut: 'correct', essai: 2,
    final: true, kp: `${C}:signes` }),
  // self-check « Je n'avais pas trouvé »
  ev('card_answered', `${C}.S1.c04`, { card_id: `${C}.S1.c04`, statut: 'incorrect', auto_evaluation: true, final: true,
    kp: `${C}:methode` }),
  ev('card_skipped', `${C}.S1.c05`, { card_id: `${C}.S1.c05`, raison: 'serie_reussie' }),
  ev('mission_answered', `${C}.S0.c01`, { card_id: `${C}.S0.c01`, question_id: `${C}.K04`, raw: { a: '100' },
    confiance: 'sur' }),
  ev('card_answered', `${C}.S0.c01`, { card_id: `${C}.S0.c01`, question_id: `${C}.K04`, statut: 'correct', essai: 1,
    final: true, retour_mission: true, kp: `${C}:S0` }),
  // two wrong tries: the question is closed (solution shown), not right
  ev('card_answered', `${C}.S2.c01`, { card_id: `${C}.S2.c01`, question_id: `${C}.P1`, statut: 'incorrect', essai: 1,
    final: false, kp: `${C}:S2` }),
  ev('card_answered', `${C}.S2.c01`, { card_id: `${C}.S2.c01`, question_id: `${C}.P1`, statut: 'incorrect', essai: 2,
    final: true, kp: `${C}:S2` }),
];

function snapshot(state: ReturnType<typeof deriveProgress>): unknown {
  return [...state.entries()].map(([id, chapter]) => [id, { ...chapter, cards: [...chapter.cards.entries()] }]);
}

describe('deriveProgress', () => {
  it('gives the same state when the log is replayed, in any order', () => {
    const once = snapshot(deriveProgress(log));
    expect(snapshot(deriveProgress(log))).toEqual(once);
    expect(snapshot(deriveProgress([...log].reverse()))).toEqual(once);
    const shuffled = [...log].sort((a, b) => (a.event_id.charCodeAt(35) * 7) % 11 - (b.event_id.charCodeAt(35) * 7) % 11);
    expect(snapshot(deriveProgress(shuffled))).toEqual(once);
  });

  it('counts cards done or skipped, keeps the mission and its return apart', () => {
    const chapter = deriveProgress(log).get(C)!;
    // 6 cards of the sections done or skipped, and the mission once its return is answered
    // (manifest n_cards counts the mission once).
    expect(chapter.done).toBe(7);
    const before = deriveProgress(log.filter((e) => e.payload['retour_mission'] !== true)).get(C)!;
    expect(before.done).toBe(6);
    expect(chapter.cards.get(`${C}.S1.c05`)?.skipped).toBe(true);
    expect(chapter.mission?.confiance).toBe('sur');
    expect(chapter.mission?.raw).toEqual({ a: '100' });
    expect(chapter.mission_return?.done).toBe(true);
    expect(chapter.cards.has(`${C}.S0.c01`)).toBe(false);
    expect(chapterShare(chapter, 14)).toBeCloseTo(0.5);
    expect(chapterShare(undefined, 12)).toBe(0);
  });

  it('records the first try, the errors and the errors made with certainty', () => {
    const chapter = deriveProgress(log).get(C)!;
    const c03 = chapter.cards.get(`${C}.S1.c03`)!;
    expect(c03.questions[`${C}.K02`]).toEqual({ first: false, tries: 2, closed: true });
    expect(c03.errors).toBe(1);
    expect(c03.sure_errors).toBe(1);
    const p1 = chapter.cards.get(`${C}.S2.c01`)!.questions[`${C}.P1`];
    expect(p1).toEqual({ first: false, tries: 2, closed: true });
    expect(chapter.cards.get(`${C}.S1.c04`)?.self_check).toBe(false);
    expect(chapter.cards.get(`${C}.S1.c04`)?.questions).toEqual({});
  });

  it('tallies first tries and lists the notions to review, in card order', () => {
    const chapter = deriveProgress(log).get(C)!;
    const s1 = [1, 2, 3, 4, 5].map((k) => `${C}.S1.c0${k}`);
    expect(firstTryTally(chapter, s1)).toEqual({ first: 1, total: 2 });
    expect(notionsToReview(chapter, s1)).toEqual([`${C}:signes`, `${C}:methode`]);
    expect(notionsToReview(chapter, [`${C}.S2.c01`])).toEqual([`${C}:S2`]);
  });

  it('ignores events that are not about a card of a chapter', () => {
    const state = deriveProgress([ev('settings_changed', 'theme', { theme: 'sombre' })]);
    expect(state.size).toBe(0);
    expect(chapterOfCard('MATH-101.C1.S2.c04')).toBe('MATH-101.C1');
    expect(chapterOfCard('MATH-101.C1.E01')).toBeNull();
  });
});

describe('a program put off because Python is not on the device', () => {
  const card = `${C}.S1.c09`;
  const off = ev('card_skipped', card, { card_id: card, raison: 'python_absent' });
  const read = (...events: QaEvent[]) => deriveProgress(events).get(C)!.cards.get(card)!;

  it('is neither done nor passed, until it is answered, or its solution read', () => {
    expect(read(off)).toMatchObject({ later: true, done: false, skipped: false });
    const wrong = ev('card_answered', card, { card_id: card, question_id: `${C}.K09`, statut: 'incorrect', essai: 1, final: false, kp: `${C}:S1` });
    expect(read(off, wrong)).toMatchObject({ later: true, done: false, errors: 1 });
    const right = ev('card_answered', card, { card_id: card, question_id: `${C}.K09`, statut: 'correct', essai: 2, final: true, kp: `${C}:S1` });
    expect(read(off, wrong, right)).toMatchObject({ later: false, done: true, errors: 1 });
    const solution = ev('card_answered', card, { card_id: card, question_id: `${C}.K09`, statut: 'lu', essai: 1, final: true, kp: `${C}:S1` });
    expect(read(off, wrong, solution)).toMatchObject({ later: false, done: true, errors: 1 });
  });
});
