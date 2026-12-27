// « Je connais déjà » in the log (V2.md §5): chapters set aside, module tests, section tests, and what a paper says of a
// notion no lesson has shown. Replaying the log in any order gives the same state; logs written before are read as before.

import { describe, expect, it } from 'vitest';
import { makeBackup, mergePlan, readBackup } from './backup';
import type { QaEvent } from './db';
import { deriveProgress } from './derive';
import { chapterResumed, chapterSetAside, chapterTested, quizSubmitted, sectionTested, settingsChanged, type QuizQuestionResult } from './events';
import { deriveLearner, isDue, missOf, quizOpensAt, quizzesOf, setAside, testsOf, toTeach, understood, type LearnerState } from './learner';

const C1 = 'MATH-101.C1';
const KP = `${C1}:priorites`;
const OTHER = `${C1}:fractions`;
let n = 0;
function at(event: QaEvent, day: number, minute = 0): QaEvent {
  n += 1;
  return { ...event, event_id: `00000000-0000-4000-8000-${String(n).padStart(12, '0')}`,
    ts: `2026-12-${String(14 + day).padStart(2, '0')}T10:${String(minute).padStart(2, '0')}:00.${String(n).padStart(6, '0')}Z` };
}
const when = (day: number, hour = 12) => new Date(Date.UTC(2026, 11, 14 + day, hour));
const q = (id: string, statut: QuizQuestionResult['statut'], kp: string | null = KP, extra: Partial<QuizQuestionResult> = {}): QuizQuestionResult =>
  ({ id, statut, awarded: statut === 'correct' ? 1 : 0, points: 1, raw: {}, kp, ...extra });
const quiz = (questions: QuizQuestionResult[], reussi = false) => quizSubmitted({ chapitre: C1, tentative: 1, questions, awarded: 0, points: questions.length,
  pct: reussi ? 1 : 0, seuil: 0.8, reussi, prediction: null, duree_ms: 1 });
const test = (questions: QuizQuestionResult[], reussi: boolean, chapitre = C1) => chapterTested({ test_id: 't1', module: 'MATH-101', chapitre, tentative: 1, questions,
  justes: questions.filter((x) => x.statut === 'correct').length, total: questions.length, seuil: 0.8, reussi, duree_ms: 1 });
const section = (questions: QuizQuestionResult[], reussi: boolean) => sectionTested({ section: `${C1}.S1`, chapitre: C1, edition: 1, tentative: 1, questions, reussi, duree_ms: 1 });
const card = (kp = KP, item = 'K01', statut = 'correct'): QaEvent => ({ event_id: '', user_id: 'default', ts: '', kind: 'card_answered', module_id: 'MATH-101',
  ref_id: `${C1}.S1.c02`, schema_v: 3, payload: { card_id: `${C1}.S1.c02`, edition: 1, question_id: item, statut, essai: 1, confiance: 'hesitant', final: true, kp } });

const plain = (s: LearnerState): unknown => JSON.parse(JSON.stringify(s, (_, value: unknown) => (value instanceof Map ? [...value.entries()] : value)));

describe('a paper on a notion no lesson has shown', () => {
  it('a wrong answer does not put it in the reviews, whatever the paper', () => {
    for (const event of [quiz([q('Q01', 'incorrect'), q('Q02', 'vide')]), test([q('Q01', 'incorrect')], false), section([q('K02', 'incorrect')], false)]) {
      const state = deriveLearner([at(event, 0)]);
      expect(state.notions.has(KP)).toBe(false);
      expect(state.items.size).toBeGreaterThan(0);
    }
  });

  it('a right one proves it: it enters the reviews the next day, like after a quiz', () => {
    for (const event of [quiz([q('Q01', 'correct'), q('Q02', 'correct')], true), test([q('Q01', 'correct'), q('Q02', 'correct')], true), section([q('K02', 'correct'), q('K03', 'correct')], true)]) {
      const notion = deriveLearner([at(event, 0)]).notions.get(KP)!;
      expect(notion).toMatchObject({ level: 'acquise', taught: false, successes: 2 });
      expect(isDue(notion, when(0))).toBe(false);
      expect(isDue(notion, when(1))).toBe(true);
    }
  });

  it('a notion taught in a lesson and missed is due at once, as before', () => {
    for (const event of [quiz([q('Q01', 'incorrect')]), test([q('Q01', 'incorrect')], false), section([q('K02', 'incorrect')], false)]) {
      const notion = deriveLearner([at(card(), 0), at(event, 0, 5)]).notions.get(KP)!;
      expect(notion).toMatchObject({ taught: true, errors: 1, streak: 0 });
      expect(isDue(notion, when(0))).toBe(true);
    }
  });

  it('proved then missed without a lesson: it keeps its date in the reviews, the error is counted', () => {
    const state = deriveLearner([at(quiz([q('Q01', 'correct')]), 0), at(quiz([q('Q02', 'incorrect')]), 0, 5)]);
    expect(state.notions.get(KP)).toMatchObject({ taught: false, errors: 1, streak: 0, forced: null });
    expect(isDue(state.notions.get(KP)!, when(0))).toBe(false);
  });

  it('the order of the questions in the paper changes neither what is proved nor what is due', () => {
    const mixed = [q('Q01', 'incorrect'), q('Q02', 'correct'), q('Q03', 'incorrect', OTHER)];
    for (const questions of [mixed, [...mixed].reverse()]) {
      const state = deriveLearner([at(quiz(questions), 0)]);
      expect([...state.notions.keys()]).toEqual([KP]);
      expect(state.notions.get(KP)).toMatchObject({ level: 'en_cours', errors: 1, successes: 1, streak: 0, forced: null });
      expect(quizzesOf(state, C1)[0]!.items.map((item) => item.id)).toEqual(questions.map((x) => x.id));
    }
    // Two right and one missed: not acquired, wherever the error stands.
    const three = [q('Q01', 'correct'), q('Q02', 'incorrect'), q('Q03', 'correct')];
    const states = [three, [three[1]!, three[0]!, three[2]!], [three[0]!, three[2]!, three[1]!]].map((questions) => {
      const { level, streak, errors, successes, due } = deriveLearner([at(card(), 0), { ...at(quiz(questions), 0, 5), ts: '2026-12-14T10:05:00.000000Z' }]).notions.get(KP)!;
      return { level, streak, errors, successes, due };
    });
    expect(states[1]).toEqual(states[0]);
    expect(states[2]).toEqual(states[0]);
    expect(states[0]!.streak).toBe(0);
  });

  it('a fallback notion receives errors only once taught, and never a success', () => {
    const repli = { repli: true };
    expect(deriveLearner([at(quiz([q('Q01', 'incorrect', KP, repli), q('Q02', 'correct', KP, repli)]), 0)]).notions.size).toBe(0);
    const state = deriveLearner([at(card(), 0), at(quiz([q('Q01', 'incorrect', KP, repli), q('Q02', 'correct', KP, repli)]), 0, 5)]);
    expect(state.notions.get(KP)).toMatchObject({ successes: 1, errors: 1 });
  });
});

describe('module test', () => {
  it('at the threshold the chapter is « compris »; under it, neither the quiz nor its delay move', () => {
    const passed = deriveLearner([at(test([q('Q01', 'correct')], true), 0)]);
    expect(understood(passed, C1)).toBe(true);
    const failed = deriveLearner([at(test([q('Q01', 'correct'), q('Q02', 'incorrect', OTHER)], false), 0)]);
    expect(understood(failed, C1)).toBe(false);
    expect(quizzesOf(failed, C1)).toEqual([]);
    expect(quizOpensAt(failed, C1, [24, 72], when(0))).toBeNull();
    expect(testsOf(failed, C1)[0]).toMatchObject({ test: 't1', module: 'MATH-101', right: 1, total: 2, passed: false });
    // A quiz missed before: the test that follows does not lengthen its delay.
    const log = [at(quiz([q('Q03', 'incorrect')]), 0), at(test([q('Q01', 'incorrect')], false), 0, 30)];
    expect(quizOpensAt(deriveLearner(log), C1, [24, 72], when(0))).toEqual(quizOpensAt(deriveLearner(log.slice(0, 1)), C1, [24, 72], when(0)));
  });

  it('its items are corrected: the quiz draws others', () => {
    expect(deriveLearner([at(test([q('Q01', 'correct')], true), 0)]).items.get('Q01')).toMatchObject({ count: 1, corrected: true });
    expect(deriveLearner([at(section([q('K02', 'correct')], true), 0)]).items.get('K02')).toMatchObject({ count: 1, corrected: false });
  });
});

describe('what the last paper missed', () => {
  it('is kept until the chapter is understood: named by the quiz or the test, each notion once', () => {
    const missed = [q('Q01', 'incorrect'), q('Q02', 'vide', OTHER), q('Q03', 'incorrect'), q('Q04', 'incorrect', null), q('Q05', 'correct', `${C1}:c`)];
    expect(missOf(deriveLearner([]), C1)).toBeNull();
    const failed = deriveLearner([at(test(missed, false), 0)]);
    expect(missOf(failed, C1)).toEqual({ by: 'test', kps: [KP, OTHER] });
    expect(toTeach(failed, missOf(failed, C1))).toEqual([KP, OTHER]);
    expect(missOf(failed, 'MATH-101.C2')).toBeNull();
    // The last one speaks; a notion the lesson has shown since is no longer to teach.
    const later = deriveLearner([at(test(missed, false), 0), at(quiz([q('Q06', 'incorrect', OTHER)]), 1), at(card(OTHER), 1, 5)]);
    expect(missOf(later, C1)).toEqual({ by: 'quiz', kps: [OTHER] });
    expect(toTeach(later, missOf(later, C1))).toEqual([]);
    expect(missOf(deriveLearner([at(test(missed, false), 0), at(quiz([q('Q01', 'correct')], true), 2)]), C1)).toBeNull();
  });
});

describe('section test', () => {
  it('keeps the last verdict and the notion missed', () => {
    const miss = at(section([q('K02', 'correct'), q('K03', 'incorrect', OTHER)], false), 0);
    expect(deriveLearner([miss]).sections.get(`${C1}.S1`)).toMatchObject({ passed: false, missed: OTHER, tests: 1 });
    expect(deriveLearner([miss, at(section([q('K04', 'correct')], true), 1)]).sections.get(`${C1}.S1`)).toMatchObject({ passed: true, missed: null, tests: 2 });
  });
});

describe('a chapter set aside', () => {
  const aside = at(chapterSetAside(C1, 'chapitre'), 0, 10);

  it('proves nothing, enters no review, and is taken back by one event', () => {
    const state = deriveLearner([aside]);
    expect(setAside(state, C1)).toBe(true);
    expect(understood(state, C1)).toBe(false);
    expect(state.notions.size).toBe(0);
    expect(setAside(deriveLearner([aside, at(chapterResumed(C1, 'chapitre'), 0, 20)]), C1)).toBe(false);
    expect(setAside(deriveLearner([aside, at(chapterResumed(C1, 'module'), 0, 20), at(chapterSetAside(C1, 'module'), 0, 30)]), C1)).toBe(true);
  });

  it('is taken back by work on it: a card, a quiz or a test (their verdict replaces « non vérifié »)', () => {
    for (const event of [card(), quiz([q('Q01', 'incorrect')]), test([q('Q01', 'incorrect')], false), test([q('Q01', 'correct')], true), section([q('K02', 'correct')], true)]) {
      expect(setAside(deriveLearner([aside, at(event, 0, 20)]), C1)).toBe(false);
      expect(setAside(deriveLearner([at(event, 0, 5), aside]), C1)).toBe(event.payload['reussi'] !== true || event.kind === 'section_tested');
    }
  });

  it('says nothing about the cards', () => {
    expect(deriveProgress([aside, at(test([q('Q01', 'correct')], true), 0, 20), at(section([q('K02', 'correct')], true), 0, 30)]).size).toBe(0);
  });
});

describe('the log', () => {
  const LOG = [at(settingsChanged({ objectif_h: 25 }), 0), at(card(), 0, 1), at(chapterSetAside('MATH-101.C2', 'module'), 0, 2), at(test([q('Q01', 'correct'), q('Q02', 'incorrect', OTHER)], false), 0, 3),
    at(section([q('K02', 'incorrect')], false), 1), at(quiz([q('Q05', 'correct', OTHER)], true), 2), at(settingsChanged({ parcours: 'tout' }), 2, 1), at(chapterResumed('MATH-101.C2', 'module'), 3)];

  it('gives the same state in any order, and travels in the export', () => {
    const state = plain(deriveLearner(LOG));
    for (let k = 0; k < 12; k += 1) {
      const shuffled = [...LOG].sort((a, b) => ((a.event_id + String(k)).split('').reverse().join('') < (b.event_id + String(k)).split('').reverse().join('') ? -1 : 1));
      expect(plain(deriveLearner(k % 2 ? shuffled : shuffled.reverse()))).toEqual(state);
    }
    const read = readBackup(JSON.stringify(makeBackup(LOG)));
    expect(read).toMatchObject({ unreadable: 0, read: LOG.length });
    expect(plain(deriveLearner(read.events))).toEqual(state);
    expect(mergePlan(new Set(LOG.slice(0, 3).map((e) => e.event_id)), read.events)).toMatchObject({ already: 3, add: LOG.slice(3) });
  });

  it('the path is « Quant » until another one is chosen', () => {
    expect(deriveLearner([]).settings.parcours).toBe('quant');
    expect(deriveLearner([at(settingsChanged({ objectif_h: 20 }), 0)]).settings.parcours).toBe('quant');
    expect(deriveLearner([at(settingsChanged({ parcours: 'tout' }), 0), at(settingsChanged({ parcours: 7 }), 1)]).settings.parcours).toBe('tout');
  });
});
