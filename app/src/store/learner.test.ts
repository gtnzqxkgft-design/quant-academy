// The learner reducer (V2.md §5): notion levels, first review the next day, errors made with « Sûr »,
// quiz errors, settings; replaying the log in any order gives the same state.

import { describe, expect, it } from 'vitest';
import type { QaEvent } from './db';
import { deriveLearner, goalAt, isDue, quizOpensAt, reviewSeconds, understood } from './learner';
import { addDays, dayKey } from '../engine/time/calendar';

let n = 0;
function at(day: number, hour = 10, minute = 0): Date {
  return new Date(2026, 11, 14 + day, hour, minute);
}
function ev(kind: QaEvent['kind'], when: Date, payload: Record<string, unknown>, ref: string | null = null): QaEvent {
  n += 1;
  return {
    event_id: `00000000-0000-4000-8000-${String(n).padStart(12, '0')}`, user_id: 'default',
    ts: `${when.toISOString().slice(0, 23)}${String(n % 1000).padStart(3, '0')}Z`,
    kind, module_id: 'MATH-101', ref_id: ref, schema_v: 3, payload,
  };
}
const KP = 'MATH-101.C1:priorites';
function card(when: Date, item: string, statut: string, extra: Record<string, unknown> = {}): QaEvent {
  return ev('card_answered', when, { card_id: `c-${item}`, question_id: item, statut, essai: 1, confiance: 'sur', kp: KP, final: true, ...extra });
}
function rev(when: Date, item: string, statut: string, extra: Record<string, unknown> = {}): QaEvent {
  return ev('review_answered', when, { kp: KP, question_id: item, statut, essais: 1, confiance: 'sur', indices: 0, solution: false, duree_ms: 30_000, ...extra });
}

describe('notion levels', () => {
  it('découverte, en cours, then acquise after two clean successes on new variants', () => {
    const wrong = deriveLearner([card(at(0), 'K01/0', 'incorrect', { confiance: 'hesitant' })]);
    expect(wrong.notions.get(KP)!.level).toBe('decouverte');
    const one = deriveLearner([card(at(0), 'K01/0', 'correct')]);
    expect(one.notions.get(KP)!.level).toBe('en_cours');
    const two = deriveLearner([card(at(0), 'K01/0', 'correct'), card(at(0, 11), 'K02/0', 'correct')]);
    expect(two.notions.get(KP)!.level).toBe('acquise');
  });
  it('the same variant twice, a hint or « Au hasard » do not make a notion acquise', () => {
    expect(deriveLearner([card(at(0), 'K01/0', 'correct'), card(at(0, 11), 'K01/0', 'correct')]).notions.get(KP)!.level).toBe('en_cours');
    expect(deriveLearner([card(at(0), 'K01/0', 'correct'), card(at(0, 11), 'K02/0', 'correct', { indices: 1 })]).notions.get(KP)!.level).toBe('en_cours');
    expect(deriveLearner([card(at(0), 'K01/0', 'correct'), card(at(0, 11), 'K02/0', 'correct', { confiance: 'hasard' })]).notions.get(KP)!.level).toBe('en_cours');
  });
  it('a right quiz answer on a fallback notion does not count; a wrong one makes it due', () => {
    const miss = card(at(0), 'K01/0', 'incorrect', { confiance: 'hesitant' });
    const quiz = (when: Date, statut: string) => ev('quiz_submitted', when, {
      chapitre: 'MATH-101.C1', awarded: statut === 'correct' ? 2 : 0, points: 2, pct: 0, reussi: false, prediction: null,
      questions: [{ id: 'Q01/0', statut, kp: KP, repli: true, awarded: 0, points: 1 }, { id: 'Q05/0', statut, kp: KP, repli: true, awarded: 0, points: 1 }],
    }, 'MATH-101.C1');
    const right = deriveLearner([miss, quiz(at(1), 'correct')]).notions.get(KP)!;
    expect(right.level).toBe('decouverte');
    expect(right.streak).toBe(0);
    const wrong = deriveLearner([miss, card(at(0, 11), 'K02/0', 'correct'), quiz(at(1), 'incorrect')]);
    expect(isDue(wrong.notions.get(KP)!, at(1, 12))).toBe(true);
  });
  it('a Python « Prédis la sortie » card does not count for mastery', () => {
    const start = [card(at(0), 'K01/0', 'correct')];
    const python = ev('card_answered', at(0, 11), { card_id: 'c-py', question_id: null, statut: 'incorrect', essai: 1, kp: KP, final: false, carte: 'python' });
    const state = deriveLearner([...start, python, card(at(0, 12), 'K02/0', 'correct')]);
    expect(state.notions.get(KP)!.level).toBe('acquise');
  });
  it('prediction cards do not count for mastery', () => {
    const state = deriveLearner([card(at(0), 'K01/0', 'correct', { carte: 'predire' }), card(at(0, 11), 'K02/0', 'correct', { carte: 'predire' })]);
    expect(state.notions.get(KP)!.level).toBe('en_cours');
  });
  it('« manipuler » cards do not count for mastery: the answer can be read on the figure', () => {
    const cards = [card(at(0), 'K01/0', 'correct', { carte: 'manipuler' }), card(at(0, 11), 'K02/0', 'correct', { carte: 'manipuler' })];
    expect(deriveLearner(cards).notions.get(KP)!.level).toBe('en_cours');
    // A mistake on such a card is not counted against the notion either, and the review still asks the question.
    const clean = [card(at(0), 'K03/0', 'correct'), card(at(0, 10), 'K01/0', 'incorrect', { carte: 'manipuler' }), card(at(0, 11), 'K04/0', 'correct')];
    expect(deriveLearner(clean).notions.get(KP)!.level).toBe('acquise');
  });
  it('solide after a clean review at least 7 days later; a miss brings it back to acquise', () => {
    const start = [card(at(0), 'K01/0', 'correct'), card(at(0, 11), 'K02/0', 'correct')];
    const early = deriveLearner([...start, rev(at(3), 'K03/0', 'correct')]);
    expect(early.notions.get(KP)!.level).toBe('acquise');
    const solid = deriveLearner([...start, rev(at(8), 'K03/0', 'correct')]);
    expect(solid.notions.get(KP)!.level).toBe('solide');
    const missed = deriveLearner([...start, rev(at(8), 'K03/0', 'correct'), rev(at(20), 'K04/0', 'incorrect', { essais: 2 })]);
    expect(missed.notions.get(KP)!.level).toBe('acquise');
  });
});

describe('review dates', () => {
  it('a notion seen today is due tomorrow, not today', () => {
    const state = deriveLearner([card(at(0, 15), 'K01/0', 'correct')]);
    const notion = state.notions.get(KP)!;
    expect(dayKey(notion.due)).toBe(dayKey(at(1)));
    expect(isDue(notion, at(0, 23))).toBe(false);
    expect(isDue(notion, at(1, 8))).toBe(true);
  });
  it('after a review, FSRS sets a later day', () => {
    const state = deriveLearner([card(at(0), 'K01/0', 'correct'), rev(at(1), 'K02/0', 'correct')]);
    const notion = state.notions.get(KP)!;
    expect(notion.reviews).toBe(1);
    expect(new Date(notion.due).getTime()).toBeGreaterThan(addDays(at(1), 1).getTime());
  });
  it('an error made with « Sûr » after the first review brings the notion back the next day', () => {
    const log = [card(at(0), 'K01/0', 'correct'), rev(at(1), 'K02/0', 'correct'), rev(at(5), 'K03/0', 'correct', { essais: 1 })];
    const before = deriveLearner(log).notions.get(KP)!;
    expect(daysBetween(at(5), before.due)).toBeGreaterThan(1);
    const after = deriveLearner([...log, ev('exercise_answered', at(6), { question_id: 'E01/0', statut: 'incorrect', essai: 1, confiance: 'sur', kp: KP, indices: 0, final: false })]).notions.get(KP)!;
    expect(dayKey(after.due)).toBe(dayKey(at(7)));
  });
  it('an error made with « Sûr » in a review brings the notion back the next day', () => {
    const log = [card(at(0), 'K01/0', 'correct'), rev(at(1), 'K02/0', 'correct'), rev(at(5), 'K03/0', 'correct')];
    const after = deriveLearner([...log, rev(at(20), 'K04/0', 'incorrect', { essais: 2, confiance: 'sur' })]).notions.get(KP)!;
    expect(dayKey(after.due)).toBe(dayKey(at(21)));
    // Right at the second try: the first try was an error made with « Sûr ».
    const second = deriveLearner([...log, rev(at(20), 'K04/0', 'correct', { essais: 2, confiance: 'sur' })]).notions.get(KP)!;
    expect(dayKey(second.due)).toBe(dayKey(at(21)));
    const unsure = deriveLearner([...log, rev(at(20), 'K04/0', 'incorrect', { essais: 2, confiance: 'hesitant' })]).notions.get(KP)!;
    expect(new Date(unsure.due).getTime()).toBeGreaterThanOrEqual(at(21).getTime());
  });
  it('a quiz error makes the notion due at once', () => {
    const log = [card(at(0), 'K01/0', 'correct'), rev(at(1), 'K02/0', 'correct'), rev(at(5), 'K03/0', 'correct')];
    const quiz = ev('quiz_submitted', at(6), {
      chapitre: 'MATH-101.C1', questions: [{ id: 'Q01/0', statut: 'incorrect', kp: KP, awarded: 0, points: 1 }],
      awarded: 0, points: 1, pct: 0, reussi: false, prediction: 1,
    }, 'MATH-101.C1');
    const state = deriveLearner([...log, quiz]);
    expect(isDue(state.notions.get(KP)!, at(6, 12))).toBe(true);
    expect(state.items.get('Q01/0')!.corrected).toBe(true);
    expect(understood(state, 'MATH-101.C1')).toBe(false);
  });
});

function daysBetween(a: Date, b: string): number {
  return Math.round((new Date(b).setHours(0, 0, 0, 0) - new Date(a).setHours(0, 0, 0, 0)) / 86_400_000);
}

describe('quizzes', () => {
  const quiz = (when: Date, reussi: boolean) => ev('quiz_submitted', when, {
    chapitre: 'MATH-101.C1', questions: [], awarded: reussi ? 8 : 2, points: 8, pct: reussi ? 1 : 0.25, reussi, prediction: null,
  }, 'MATH-101.C1');
  it('the v1 cooldowns: 24 h after a first failure, 72 h after the next ones; none after a success', () => {
    const one = deriveLearner([quiz(at(0), false)]);
    expect(quizOpensAt(one, 'MATH-101.C1', [24, 72], at(0, 12))?.getTime()).toBe(at(1).getTime());
    expect(quizOpensAt(one, 'MATH-101.C1', [24, 72], at(1, 11))).toBeNull();
    const two = deriveLearner([quiz(at(0), false), quiz(at(2), false)]);
    expect(quizOpensAt(two, 'MATH-101.C1', [24, 72], at(3))?.getTime()).toBe(at(5).getTime());
    const passed = deriveLearner([quiz(at(0), false), quiz(at(2), true)]);
    expect(quizOpensAt(passed, 'MATH-101.C1', [24, 72], at(2, 11))).toBeNull();
    expect(understood(passed, 'MATH-101.C1')).toBe(true);
  });
});

describe('settings, time and replay', () => {
  it('reads the settings, keeps the history of the goal', () => {
    const state = deriveLearner([
      ev('settings_changed', at(0), { objectif_h: 20 }),
      ev('settings_changed', at(3), { objectif_h: 25, repos: null, fin_journee: '22:30', theme: 'sombre', serie: false }),
    ]);
    expect(state.settings).toMatchObject({ objectif_h: 25, repos: null, fin_journee: '22:30', theme: 'sombre', serie: false });
    expect(goalAt(state.settings, at(1).toISOString())).toBe(20);
    expect(goalAt(state.settings, at(4).toISOString())).toBe(25);
  });
  it('does not let the first screen of a new device replace the goal of the account', () => {
    const goal = (day: number, h: number, premier = false) => ev('settings_changed', at(day), { objectif_h: h, ...(premier ? { premier } : {}) });
    expect(deriveLearner([goal(0, 25), goal(3, 15, true)]).settings).toMatchObject({ objectif_h: 25, goals: [[expect.any(String), 25]] });
    expect(deriveLearner([goal(3, 15, true)]).settings.objectif_h).toBe(15);
    expect(deriveLearner([goal(0, 20, true), goal(3, 15, true), goal(5, 30)]).settings.goals.map(([, h]) => h)).toEqual([20, 30]);
  });
  it('keeps the largest record of each block, and estimates the review pace', () => {
    const block = (ms: number) => ev('block_logged', at(0), { block_id: 'b1', type: 'lecon', debut: at(0).toISOString(), fin: at(0, 11).toISOString(), active_ms: ms });
    const state = deriveLearner([block(60_000), block(120_000), block(90_000)]);
    expect(state.blocks.get('b1')!.active_ms).toBe(120_000);
    expect(reviewSeconds(state)).toBe(40);
    const reviews = deriveLearner(Array.from({ length: 7 }, (_, k) => rev(at(1, 10, k), `K0${k}/0`, 'correct', { duree_ms: 20_000 + k * 1000 })));
    expect(reviewSeconds(reviews)).toBe(23);
  });
  it('gives the same state whatever the order the events are read in', () => {
    const log = [
      card(at(0), 'K01/0', 'correct'), card(at(0, 11), 'K02/0', 'incorrect'), card(at(0, 12), 'K03/0', 'correct'),
      rev(at(1), 'K04/0', 'correct'), rev(at(4), 'K05/0', 'incorrect', { essais: 2 }), ev('settings_changed', at(0), { objectif_h: 30 }),
    ];
    const once = JSON.stringify([...deriveLearner(log).notions.values()]);
    const reversed = JSON.stringify([...deriveLearner([...log].reverse()).notions.values()]);
    expect(reversed).toBe(once);
  });
});

describe('a program left on its solution', () => {
  const exercise = (when: Date, statut: string, essai: number, final: boolean) =>
    ev('exercise_answered', when, { question_id: 'E07', statut, essai, confiance: null, kp: KP, indices: 0, final });

  it('closes the exercise without one more error', () => {
    const tries = [exercise(at(0), 'incorrect', 1, false), exercise(at(0, 11), 'incorrect', 2, false)];
    expect(deriveLearner(tries).exercises.get('E07')).toMatchObject({ first: false, tries: 2, closed: false });
    const [before, after] = [tries, [...tries, exercise(at(0, 12), 'lu', 2, true)]].map((events) => deriveLearner(events));
    expect(after!.exercises.get('E07')).toMatchObject({ first: false, tries: 2, closed: true });
    expect(after!.notions.get(KP)!.level).toBe(before!.notions.get(KP)!.level);
  });

  it('a third try that is right is counted as any other', () => {
    const events = [exercise(at(0), 'incorrect', 1, false), exercise(at(0, 11), 'incorrect', 2, false), exercise(at(0, 12), 'correct', 3, true)];
    expect(deriveLearner(events).exercises.get('E07')).toMatchObject({ first: false, tries: 3, closed: true });
  });
});
