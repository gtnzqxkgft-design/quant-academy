// What is offered next (V2.md §5 and §6): the chapter in progress first, then the order of the path; a chapter done,
// understood or set aside is never offered; the module test starts again where it stopped.

import { describe, expect, it } from 'vitest';
import type { ChapterInfo, Manifest, ModuleInfo } from '../content/types';
import type { QaEvent } from './db';
import { deriveProgress } from './derive';
import { chapterResumed, chapterSetAside, chapterTested, quizSubmitted, settingsChanged } from './events';
import { deriveLearner } from './learner';
import { begun, heldAnswers, moduleOpensAt, outdated, remaining, testable, testOpensAt, untested, verdictsOf, type TestDraft } from './moduleTest';
import { isClosed, keptOffline, leftOf, nextOf, pickContinue, practiceTarget, readyMinutes, toVerify, workOf, type Work } from './next';
import { nearGoals, nextStep, skyStates, chapterWords, currentStar, levelWords } from '../screens/sky/state';

const chapter = (id: string, hand: boolean): ChapterInfo => ({
  id, titre: id, duree_min: 60, n_cards: 4, hand_written: hand, edition: hand ? 1 : 0, has_quiz: true, n_exercices: 4,
  notions: [{ id: `${id}:a`, titre: 'a', competence: 'a', pool: [] }],
});
const module = (id: string, chapitres: ChapterInfo[]): ModuleInfo => ({
  id, titre: id, departement: id.split('-')[0]!, domain: id.startsWith('PHYS') ? 'physique' : 'maths', phase: 1, heures: 10,
  statut: chapitres.length ? 'redige' : 'fiche', optionnel: false, mois_debut: 1, prerequis: [], objectifs: [], chapitres,
});
const M: Manifest = {
  version: 't', generated: '', domains: [], departments: [],
  parcours: [{ id: 'quant', titre: 'Quant', modules: ['MATH-101', 'FIN-101', 'MATH-102'] }], quiz_delais_h: [24, 72],
  modules: [module('MATH-101', [chapter('MATH-101.C1', true), chapter('MATH-101.C2', true)]), module('MATH-102', []),
    module('PHYS-101', [chapter('PHYS-101.C1', true)]), module('FIN-101', [chapter('FIN-101.C1', false)])],
};

let n = 0;
function at(event: QaEvent): QaEvent {
  n += 1;
  return { ...event, event_id: `00000000-0000-4000-8000-${String(n).padStart(12, '0')}`, ts: `2026-12-23T10:00:00.${String(n).padStart(6, '0')}Z` };
}
const card = (c: string, k: number): QaEvent => at({ event_id: '', user_id: 'default', ts: '', kind: 'card_answered', module_id: c.split('.')[0]!,
  ref_id: `${c}.S1.c0${k}`, schema_v: 3, payload: { card_id: `${c}.S1.c0${k}`, edition: c.startsWith('FIN') ? 0 : 1, statut: 'lu', essai: 1, final: true, kp: `${c}:a` } });
const lesson = (c: string): QaEvent[] => [1, 2, 3, 4].map((k) => card(c, k));
const quiz = (c: string, reussi: boolean) => at(quizSubmitted({ chapitre: c, tentative: 1, questions: [], awarded: 0, points: 8, pct: reussi ? 1 : 0, seuil: 0.8, reussi, prediction: null, duree_ms: 1 }));
const test = (c: string, reussi: boolean, test_id = 't1') => at(chapterTested({ test_id, module: c.split('.')[0]!, chapitre: c, tentative: 1, questions: [], justes: 0, total: 5, seuil: 0.8, reussi, duree_ms: 1 }));
const aside = (c: string) => at(chapterSetAside(c, 'chapitre'));
const NOW = new Date('2026-12-23T12:00:00Z');
const DELAYS = [24, 72];
const ALL = at(settingsChanged({ parcours: 'tout' }));
const work = (...events: QaEvent[]): Work => workOf(M, deriveProgress(events, new Map([['MATH-101.C1', 1], ['MATH-101.C2', 1], ['PHYS-101.C1', 1], ['FIN-101.C1', 0]])), deriveLearner(events));
const pick = (w: Work, last: string | null = null, end = false) => {
  const p = pickContinue(w, last, end);
  return `${p.mode} ${p.entry?.chapter.id ?? '-'}`;
};

describe('« Continuer »', () => {
  it('follows the path by default: never physics, converted chapters included', () => {
    expect(pick(work())).toBe('start MATH-101.C1');
    const maths = [...lesson('MATH-101.C1'), ...lesson('MATH-101.C2')];
    expect(pick(work(...maths), 'MATH-101.C2', true)).toBe('next FIN-101.C1');
    expect(pick(work(...maths, ALL), 'MATH-101.C2', true)).toBe('next PHYS-101.C1');
    expect(pick(work(...maths, ...lesson('FIN-101.C1')), 'FIN-101.C1', true)).toBe('done -');
  });

  it('keeps a chapter begun first, even outside the path; one only looked at does not count', () => {
    expect(pick(work(card('PHYS-101.C1', 1)), 'PHYS-101.C1')).toBe('resume PHYS-101.C1');
    expect(pick(work(), 'PHYS-101.C1')).toBe('next MATH-101.C1');
    expect(pick(work(card('FIN-101.C1', 1)), 'PHYS-101.C1')).toBe('resume FIN-101.C1');
    expect(pick(work(), 'MATH-101.C1')).toBe('resume MATH-101.C1');
    expect(pick(work(ALL), 'PHYS-101.C1')).toBe('resume PHYS-101.C1');
    // No place on this device: the chapter begun, from the log.
    expect(pick(work(card('MATH-101.C2', 1)))).toBe('resume MATH-101.C2');
  });

  it('never offers a chapter understood by its quiz or by a module test, whatever its cards', () => {
    expect(pick(work(quiz('MATH-101.C1', true)))).toBe('next MATH-101.C2');
    expect(pick(work(card('MATH-101.C1', 1), test('MATH-101.C1', true)), 'MATH-101.C1')).toBe('next MATH-101.C2');
    expect(pick(work(quiz('MATH-101.C1', false)), 'MATH-101.C1')).toBe('resume MATH-101.C1');
    expect(pick(work(test('MATH-101.C1', false)))).toBe('next MATH-101.C1');
  });

  it('never offers a chapter set aside, until it is taken back', () => {
    const w = work(aside('MATH-101.C1'), aside('MATH-101.C2'));
    expect([pick(w), leftOf(w, 'MATH-101.C1'), isClosed(w, 'MATH-101.C1')]).toEqual(['next FIN-101.C1', 0, true]);
    expect(readyMinutes(w)).toBe(60);
    expect(readyMinutes(work())).toBe(180);
    expect(readyMinutes(work(ALL))).toBe(240);
    expect(pick(work(aside('MATH-101.C1'), at(chapterResumed('MATH-101.C1', 'chapitre'))))).toBe('start MATH-101.C1');
    // Set aside in the middle of the chapter: the next one, and its cards stay done when it is taken back.
    const half = [card('MATH-101.C1', 1), aside('MATH-101.C1')];
    expect(pick(work(...half), 'MATH-101.C1')).toBe('next MATH-101.C2');
    expect(leftOf(work(...half, at(chapterResumed('MATH-101.C1', 'chapitre'))), 'MATH-101.C1')).toBe(0.75);
  });

  it('is the same on the device that opened the chapter and on the one that only has the log', () => {
    // FIN-101.C1 in progress; MATH-101.C1 opened here, and set aside at its first card without being worked on.
    const w = work(card('FIN-101.C1', 1), aside('MATH-101.C1'));
    expect(pick(w, 'MATH-101.C1')).toBe('resume FIN-101.C1');
    expect(pick(w, 'FIN-101.C1')).toBe('resume FIN-101.C1');
    expect(pick(w)).toBe('resume FIN-101.C1');
    // Worked on, then closed by its test: the order of the path, on both, whatever was begun before.
    const closed = work(card('PHYS-101.C1', 1), card('MATH-101.C1', 1), test('MATH-101.C1', true));
    expect([pick(closed, 'MATH-101.C1'), pick(closed)]).toEqual(['next MATH-101.C2', 'next MATH-101.C2']);
    // The last screen of a finished chapter shown again does not hide the chapter in progress.
    const done = work(...lesson('MATH-101.C1'), card('FIN-101.C1', 1));
    expect([pick(done, 'MATH-101.C1', true), pick(done, 'FIN-101.C1')]).toEqual(['resume FIN-101.C1', 'resume FIN-101.C1']);
    // Without a path, the chapter after the one that was closed.
    const all = work(ALL, card('MATH-101.C2', 1), aside('MATH-101.C2'));
    expect([pick(all, 'MATH-101.C2'), pick(all)]).toEqual(['next PHYS-101.C1', 'next PHYS-101.C1']);
  });

  it('the end of a lesson and the practice follow the same rule', () => {
    expect(nextOf(work(...lesson('MATH-101.C1'), aside('MATH-101.C2')), 'MATH-101.C1')?.chapter.id).toBe('FIN-101.C1');
    expect(practiceTarget(work(...lesson('MATH-101.C1')), null)).toBe('MATH-101.C1');
    expect(practiceTarget(work(...lesson('MATH-101.C1'), aside('MATH-101.C1')), null)).toBeNull();
    expect(practiceTarget(work(...lesson('MATH-101.C1'), test('MATH-101.C1', true)), null)).toBeNull();
  });
});

describe('when no lesson waits', () => {
  it('names the first module of the path with a chapter set aside that can be tested', () => {
    const maths = [aside('MATH-101.C1'), aside('MATH-101.C2')];
    expect(toVerify(work(...maths, aside('FIN-101.C1')), NOW)?.id).toBe('MATH-101');
    expect(toVerify(work(...maths, quiz('MATH-101.C1', true), quiz('MATH-101.C2', true), aside('FIN-101.C1')), NOW)?.id).toBe('FIN-101');
    expect(toVerify(work(quiz('MATH-101.C1', true)), NOW)).toBeNull();
    expect(toVerify(work(aside('PHYS-101.C1')), NOW)).toBeNull();
    expect(toVerify(work(aside('PHYS-101.C1'), ALL), NOW)?.id).toBe('PHYS-101');
    // A quiz missed, then set aside: nothing can be checked before the delay is over.
    expect(toVerify(work(quiz('MATH-101.C1', false), aside('MATH-101.C1')), NOW)).toBeNull();
  });
  it('keeps offline the chapters begun and those a paper put in the reviews', () => {
    const proved = at(quizSubmitted({ chapitre: 'FIN-101.C1', tentative: 1, awarded: 1, points: 1, pct: 1, seuil: 0.8, reussi: true, prediction: null, duree_ms: 1,
      questions: [{ id: 'Q01', statut: 'correct', awarded: 1, points: 1, raw: {}, kp: 'FIN-101.C1:a' }] }));
    expect(keptOffline(work())).toEqual([]);
    expect(keptOffline(work(card('MATH-101.C1', 1), proved))).toEqual(['FIN-101.C1', 'MATH-101.C1']);
  });
});

describe('module test in progress', () => {
  const maths = M.modules[0]!;
  it('asks for the chapters not understood yet, set aside ones included', () => {
    expect(testable(maths, deriveLearner([]), DELAYS, NOW).map((c) => c.id)).toEqual(['MATH-101.C1', 'MATH-101.C2']);
    expect(testable(maths, deriveLearner([quiz('MATH-101.C1', true), aside('MATH-101.C2')]), DELAYS, NOW).map((c) => c.id)).toEqual(['MATH-101.C2']);
  });
  it('a chapter missed is tested again the next day at the earliest, and never before its quiz', () => {
    const ids = (events: QaEvent[], when = NOW) => testable(maths, deriveLearner(events), DELAYS, when).map((c) => c.id);
    const missed = [test('MATH-101.C1', false)];
    expect(ids(missed)).toEqual(['MATH-101.C2']);
    expect(untested(maths, deriveLearner(missed)).map((c) => c.id)).toEqual(['MATH-101.C1', 'MATH-101.C2']);
    const midnight = new Date(2026, 11, 24);
    expect(testOpensAt(deriveLearner(missed), 'MATH-101.C1', DELAYS, NOW)).toEqual(midnight);
    expect(ids(missed, midnight)).toEqual(['MATH-101.C1', 'MATH-101.C2']);
    // The quiz missed: its own delay, 24 h.
    const quizMissed = [quiz('MATH-101.C1', false)];
    expect(ids(quizMissed, midnight)).toEqual(['MATH-101.C2']);
    expect(ids(quizMissed, new Date('2026-12-24T10:01:00Z'))).toEqual(['MATH-101.C1', 'MATH-101.C2']);
    // Nothing to test now: the first date. Something to test, or nothing left at all: no date.
    expect(moduleOpensAt(maths, deriveLearner([...missed, quiz('MATH-101.C2', false)]), DELAYS, NOW)).toEqual(midnight);
    expect(moduleOpensAt(maths, deriveLearner(missed), DELAYS, NOW)).toBeNull();
    expect(moduleOpensAt(maths, deriveLearner([quiz('MATH-101.C1', true), quiz('MATH-101.C2', true)]), DELAYS, NOW)).toBeNull();
  });
  it('a test only opened is not begun; an answer or a verdict makes it so', () => {
    const paper = { chapter: 'MATH-101.C1', tentative: 1, quizzes: 0, items: ['Q01'], answers: {}, index: 0, ms: 0 };
    const draft: TestDraft = { test_id: 't1', module: 'MATH-101', chapters: ['MATH-101.C1', 'MATH-101.C2'], paper };
    expect(begun(undefined, deriveLearner([]), DELAYS, NOW)).toBe(false);
    expect(begun(draft, deriveLearner([]), DELAYS, NOW)).toBe(false);
    expect(begun({ ...draft, paper: { ...paper, answers: { Q01: null } } }, deriveLearner([]), DELAYS, NOW)).toBe(true);
    expect(begun({ ...draft, paper: null }, deriveLearner([test('MATH-101.C1', false)]), DELAYS, NOW)).toBe(true);
    expect(begun({ ...draft, paper: null }, deriveLearner([test('MATH-101.C1', false), quiz('MATH-101.C2', true)]), DELAYS, NOW)).toBe(false);
  });
  it('starts again at the first chapter without a verdict in this test', () => {
    const draft: TestDraft = { test_id: 't1', module: 'MATH-101', chapters: ['MATH-101.C1', 'MATH-101.C2'], paper: null };
    const before = deriveLearner([test('MATH-101.C1', false, 'before')]);
    expect(remaining(draft, before, DELAYS, new Date(2026, 11, 24))).toEqual(['MATH-101.C1', 'MATH-101.C2']);
    const learner = deriveLearner([test('MATH-101.C1', false)]);
    expect(remaining(draft, learner, DELAYS, NOW)).toEqual(['MATH-101.C2']);
    expect(verdictsOf(learner, 't1').get('MATH-101.C1')!.passed).toBe(false);
    expect(remaining(draft, deriveLearner([test('MATH-101.C1', false), quiz('MATH-101.C2', true)]), DELAYS, NOW)).toEqual([]);
  });
});

describe('the same module test open on two devices', () => {
  const C1 = 'MATH-101.C1';
  const paper = { chapter: C1, tentative: 1, quizzes: 0, items: ['Q01', 'Q02'], answers: { Q01: null }, index: 1, ms: 0 };
  const draft: TestDraft = { test_id: 'ici', module: 'MATH-101', chapters: [C1, 'MATH-101.C2'], paper };
  const midnight = new Date(2026, 11, 24);

  it('one verdict is enough: the chapter tested elsewhere is no longer asked here', () => {
    expect([outdated(paper, deriveLearner([])), begun(draft, deriveLearner([]), DELAYS, NOW)]).toEqual([null, true]);
    for (const passed of [true, false]) {
      const learner = deriveLearner([test(C1, passed, 'ailleurs')]);
      expect(outdated(paper, learner)).toBe('test');
      expect(remaining(draft, learner, DELAYS, NOW)).toEqual(['MATH-101.C2']);
      // Nothing was answered here but in the paper put away: it is a test to begin, not to go on with.
      expect(begun(draft, learner, DELAYS, NOW)).toBe(false);
    }
  });
  it('missed elsewhere, it is asked again the next day, with new questions', () => {
    const learner = deriveLearner([test(C1, false, 'ailleurs')]);
    expect(remaining(draft, learner, DELAYS, midnight)).toEqual([C1, 'MATH-101.C2']);
    expect(outdated(paper, learner)).toBe('test');
    expect(outdated({ ...paper, tentative: 2 }, learner)).toBeNull();
  });
  it('a quiz missed since closes the chapter in the test in progress, here or elsewhere, until its own hour', () => {
    const learner = deriveLearner([quiz(C1, false)]);
    expect(remaining(draft, learner, DELAYS, NOW)).toEqual(['MATH-101.C2']);
    expect([outdated(paper, learner), heldAnswers(draft, learner), begun(draft, learner, DELAYS, NOW)]).toEqual(['quiz', 0, false]);
    expect(remaining(draft, learner, DELAYS, midnight)).toEqual(['MATH-101.C2']);
    // The hour of the next quiz: the chapter is asked again, never with the paper drawn before the answers were shown.
    const later = new Date('2026-12-24T10:01:00Z');
    expect(remaining(draft, learner, DELAYS, later)).toEqual([C1, 'MATH-101.C2']);
    expect(outdated(paper, learner)).toBe('quiz');
    expect(outdated({ ...paper, quizzes: 1 }, learner)).toBeNull();
  });
  it('says what put the paper away: the last of the two', () => {
    const at = (event: QaEvent, hour: number) => ({ ...event, ts: `2026-12-23T${hour}:00:00.000000Z` });
    expect(outdated(paper, deriveLearner([at(quiz(C1, true), 11), at(test(C1, false, 'ailleurs'), 10)]))).toBe('quiz');
    expect(outdated(paper, deriveLearner([at(quiz(C1, false), 10), at(test(C1, true, 'ailleurs'), 11)]))).toBe('test');
    expect(heldAnswers(draft, deriveLearner([]))).toBe(1);
  });
  it('everything tested elsewhere: nothing is left here, and nothing is blocked', () => {
    const learner = deriveLearner([test(C1, true, 'ailleurs'), test('MATH-101.C2', false, 'ailleurs')]);
    expect(remaining(draft, learner, DELAYS, NOW)).toEqual([]);
    expect(begun(draft, learner, DELAYS, NOW)).toBe(false);
    expect(moduleOpensAt(M.modules[0]!, learner, DELAYS, NOW)).toEqual(midnight);
  });
});

describe('the sky with a path and chapters set aside', () => {
  const sky = (...events: QaEvent[]) => {
    const w = work(...events);
    return skyStates(M, w.learner, w.progress);
  };
  const path = M.parcours[0]!;
  it('a chapter set aside lights nothing and is no longer a goal; its test is one step away', () => {
    const states = sky(aside('MATH-101.C1'), aside('MATH-101.C2'));
    const star = states.get('MATH-101')!;
    expect(star).toMatchObject({ level: 'eteinte', light: 0, acquired: 0 });
    expect(chapterWords(star.chapters[0]!)).toBe('Connu, non vérifié');
    expect(nextStep(star)).toMatchObject({ href: '/test/MATH-101', label: 'Vérifier' });
    expect(nearGoals(M, states, null, path)[0]!.href).toBe('/lecon/FIN-101.C1');
    expect(nearGoals(M, states, null)[0]!.href).toBe('/lecon/PHYS-101.C1');
  });
  it('a module proved without its lessons is not « pas commencé », lights nothing, and is not a goal', () => {
    // Its questions belong to no notion: nothing is acquired, everything is understood.
    const states = sky(quiz('FIN-101.C1', true), test('MATH-101.C1', true));
    expect(states.get('FIN-101')).toMatchObject({ level: 'commencee', light: 0, compris: 1 });
    expect(levelWords(states.get('FIN-101')!)).toBe('1 chapitre compris sur 1, aucune notion encore acquise');
    expect(levelWords(states.get('MATH-101')!)).toBe('1 chapitre compris sur 2, aucune notion encore acquise');
    const goals = nearGoals(M, states, 'FIN-101.C1', path);
    expect(goals[0]).toMatchObject({ kind: 'cartes', href: '/lecon/MATH-101.C2' });
    expect(goals.some((goal) => goal.kind === 'notions')).toBe(false);
    expect(levelWords(sky(aside('FIN-101.C1')).get('FIN-101')!)).toBe('Connu, non vérifié');
    expect(levelWords(sky(aside('MATH-101.C1')).get('MATH-101')!)).toBe('Pas commencé');
  });
  it('says what proved a chapter, and starts on the path', () => {
    expect(chapterWords(sky(test('MATH-101.C1', true)).get('MATH-101')!.chapters[0]!)).toBe('Compris, test réussi');
    expect(chapterWords(sky(quiz('MATH-101.C1', true)).get('MATH-101')!.chapters[0]!)).toBe('Compris, quiz réussi');
    expect(currentStar(M, sky(), null, { ...path, modules: ['FIN-101', 'MATH-101'] })).toBe('FIN-101');
  });
});
