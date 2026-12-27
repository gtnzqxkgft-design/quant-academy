// Editions of the cards (V2.md §3.3 and §5): a chapter rewritten under the same card ids starts again at its
// first card, while the log, the notions, the reviews, the times and the quizzes keep their history.

import { describe, expect, it } from 'vitest';
import type { ChapterInfo, Manifest } from '../content/types';
import { makeBackup, mergePlan, readBackup } from './backup';
import type { QaEvent } from './db';
import { chapterShare, deriveProgress, firstTryTally, lessonDone, notionsToReview } from './derive';
import { currentPlace, editionsOf, eventEdition } from './editions';
import { cardAnswered, cardSkipped, hintRevealed, missionAnswered, solutionRevealed } from './events';
import { deriveLearner } from './learner';
import { skyStates } from '../screens/sky/state';

const C2 = 'MATH-101.C2';
const F1 = 'FIN-101.C1';
const BEFORE = '2026-12-20T09:00:00.000000Z';
const AFTER = '2026-12-23T09:00:00.000000Z';

let n = 0;
function ev(kind: QaEvent['kind'], card: string, ts: string, payload: Record<string, unknown> = {}): QaEvent {
  n += 1;
  return { event_id: `00000000-0000-4000-8000-${String(n).padStart(12, '0')}`, user_id: 'default', ts, kind,
    module_id: card.split('.')[0]!, ref_id: card, schema_v: 3, payload: { card_id: card, ...payload } };
}
const answered = (card: string, ts: string, payload: Record<string, unknown> = {}) => ev('card_answered', card, ts, {
  question_id: `${card.split('.S')[0]}.K01`, statut: 'correct', essai: 1, indices: 0, confiance: 'sur', final: true,
  kp: `${card.split('.S')[0]}:a`, ...payload });

/** The log of a student who began C2 while it was converted: no event carries an edition. */
const OLD: QaEvent[] = [
  ev('mission_answered', `${C2}.S1.c01`, BEFORE, { question_id: `${C2}.K04`, raw: { '': '12' } }),
  answered(`${C2}.S1.c02`, BEFORE),
  answered(`${C2}.S1.c03`, '2026-12-22T16:31:21.999999Z', { statut: 'incorrect', confiance: 'sur', final: false }),
  answered(`${C2}.S1.c03`, '2026-12-22T16:31:21.999999Z', { essai: 2 }),
  ev('card_skipped', `${C2}.S1.c04`, BEFORE, { raison: 'serie_reussie' }),
];
const NOW: ReadonlyMap<string, number> = new Map([[C2, 1], [F1, 0]]);

function snapshot(state: ReturnType<typeof deriveProgress>): unknown {
  return [...state.entries()].map(([id, chapter]) => [id, { ...chapter, cards: [...chapter.cards.entries()] }]);
}

describe('edition of an event', () => {
  it('is the recorded one, else the converted cards for the chapters converted then, else the first hand-written cards', () => {
    expect(eventEdition(answered(`${C2}.S1.c02`, BEFORE), C2)).toBe(0);
    expect(eventEdition(answered(`${C2}.S1.c02`, '2026-12-22T16:31:21.999999Z'), C2)).toBe(0);
    expect(eventEdition(answered(`${C2}.S1.c02`, '2026-12-22T16:31:22.000000Z'), C2)).toBe(1);
    expect(eventEdition(answered(`${C2}.S1.c02`, BEFORE, { edition: 1 }), C2)).toBe(1);
    expect(eventEdition(answered('MATH-101.C1.S1.c02', BEFORE), 'MATH-101.C1')).toBe(1);
    expect(eventEdition(answered('PHYS-101.C3.S1.c02', BEFORE), 'PHYS-101.C3')).toBe(1);
    // Converted when editions arrived: without an edition, an event is about the converted cards (edition 0,
    // current today), and stays so when the chapter is rewritten.
    expect(eventEdition(answered(`${F1}.S1.c02`, BEFORE), F1)).toBe(0);
  });

  it('is written by every card event, never by practice and reviews', () => {
    const card = { id: `${C2}.S1.c02`, edition: 2 };
    const events = [
      cardAnswered({ card_id: card.id, edition: card.edition, question_id: null, raw: null, statut: 'lu', essai: 1,
        confiance: null, error_tag: null, duree_ms: 1, final: true, kp: `${C2}:a` }),
      cardSkipped(card, 'serie_reussie'), missionAnswered(card, 'q', {}, null, 1), hintRevealed(card, 'q', 0),
      solutionRevealed(card, 'q')];
    for (const event of events) {
      expect(event.ref_id).toBe(card.id);
      expect(event.payload).toMatchObject({ card_id: card.id, edition: 2 });
    }
    expect(hintRevealed(null, 'q', 0, 'revision').payload).toEqual({ card_id: null, question_id: 'q', index: 0, contexte: 'revision' });
  });
});

describe('progress of a rewritten chapter', () => {
  it('sets an old log aside: no card done, no error, no mission', () => {
    const chapter = deriveProgress(OLD, NOW).get(C2)!;
    expect(chapter.done).toBe(0);
    expect(chapter.cards.size).toBe(0);
    expect(chapter.mission).toBeNull();
    expect(chapter.rewritten).toBe(true);
    expect(chapter.last_ts).toBe('2026-12-22T16:31:21.999999Z');
    expect(chapterShare(chapter, 10)).toBe(0);
    expect(notionsToReview(chapter, [`${C2}.S1.c03`])).toEqual([]);
    // The same log, while the chapter was still converted.
    const then = deriveProgress(OLD, new Map([[C2, 0]])).get(C2)!;
    expect(then.done).toBe(3);
    expect(then.rewritten).toBe(false);
  });

  it('counts only the new cards in a mixed log, whatever the order it is read in', () => {
    const log = [...OLD, answered(`${C2}.S1.c02`, AFTER), answered(`${C2}.S1.c05`, AFTER, { edition: 1, statut: 'incorrect', final: false })];
    const state = deriveProgress(log, NOW);
    const chapter = state.get(C2)!;
    expect([...chapter.cards.keys()]).toEqual([`${C2}.S1.c02`, `${C2}.S1.c05`]);
    expect(chapter.done).toBe(1);
    expect(firstTryTally(chapter, [`${C2}.S1.c02`, `${C2}.S1.c03`, `${C2}.S1.c05`])).toEqual({ first: 1, total: 2 });
    expect(snapshot(deriveProgress([...log].reverse(), NOW))).toEqual(snapshot(state));
    expect(log.length).toBe(OLD.length + 2);
  });

  it('follows two editions recorded in the log, and never erases one', () => {
    const log = [answered(`${F1}.S1.c01`, BEFORE), answered(`${F1}.S1.c02`, AFTER, { edition: 0 }),
      answered(`${F1}.S1.c01`, '2027-02-01T09:00:00.000000Z', { edition: 1 }),
      ev('mission_answered', `${F1}.S1.c03`, '2027-02-01T09:01:00.000000Z', { edition: 1, raw: { '': '3' } }),
      answered(`${F1}.S1.c04`, '2027-05-01T09:00:00.000000Z', { edition: 2 })];
    const at = (edition: number) => deriveProgress(log, new Map([[F1, edition]])).get(F1)!;
    expect([...at(0).cards.keys()]).toEqual([`${F1}.S1.c01`, `${F1}.S1.c02`]);
    expect([...at(1).cards.keys()]).toEqual([`${F1}.S1.c01`]);
    expect(at(1).mission?.card_id).toBe(`${F1}.S1.c03`);
    expect([...at(2).cards.keys()]).toEqual([`${F1}.S1.c04`]);
    expect(at(2).mission).toBeNull();
    // Without a known edition (manifest of an older version), nothing is set aside.
    expect(deriveProgress(log).get(F1)!.done).toBe(3);
  });

  it('sets aside the first cards of a chapter written by hand from the start, once it is rewritten', () => {
    // MATH-101.C1 and PHYS-101 were never converted: their answers without an edition are about edition 1.
    for (const id of ['MATH-101.C1', 'PHYS-101.C1', 'PHYS-101.C3']) {
      const log = [answered(`${id}.S1.c01`, BEFORE), answered(`${id}.S1.c02`, AFTER), answered(`${id}.S1.c03`, AFTER)];
      const at = (edition: number) => deriveProgress(log, new Map([[id, edition]])).get(id)!;
      expect([at(1).done, at(1).rewritten]).toEqual([3, false]);
      expect([at(2).done, at(2).rewritten, at(2).cards.size]).toEqual([0, true, 0]);
    }
    // So are the answers to the hand-written cards of a chapter converted before.
    const late = deriveProgress([answered(`${C2}.S1.c02`, AFTER)], new Map([[C2, 2]])).get(C2)!;
    expect([late.done, late.rewritten]).toEqual([0, true]);
  });

  it('does not call a chapter rewritten when the log is newer than the app', () => {
    const log = [answered(`${C2}.S1.c02`, AFTER, { edition: 2 })];
    const chapter = deriveProgress(log, NOW).get(C2)!;
    expect([chapter.done, chapter.rewritten]).toEqual([0, false]);
    expect(deriveProgress(log, new Map([[C2, 2]])).get(C2)!.done).toBe(1);
  });

  it('leaves the other chapters alone', () => {
    const log = [answered('MATH-101.C1.S1.c01', BEFORE), answered('PHYS-101.C3.S1.c01', BEFORE), answered(`${F1}.S1.c01`, BEFORE)];
    const state = deriveProgress(log, new Map([...NOW, ['MATH-101.C1', 1], ['PHYS-101.C3', 1]]));
    expect([...state.values()].map((chapter) => [chapter.done, chapter.rewritten])).toEqual([[1, false], [1, false], [1, false]]);
  });
});

describe('what keeps its history', () => {
  const quiz: QaEvent = { ...ev('quiz_submitted', C2, BEFORE), payload: { chapitre: C2, questions: [], awarded: 8, points: 8, pct: 1, reussi: true, prediction: null } };

  it('notions, errors, reviews, times and quizzes read every edition', () => {
    const block: QaEvent = { ...ev('block_logged', C2, BEFORE), ref_id: null, payload: { block_id: 'b', type: 'lecon', debut: BEFORE, fin: BEFORE, active_ms: 60000 } };
    const learner = deriveLearner([...OLD, quiz, block]);
    const notion = learner.notions.get(`${C2}:a`)!;
    expect(notion.successes).toBe(2);
    expect(notion.errors).toBe(1);
    expect(learner.quizzes.length).toBe(1);
    expect(learner.blocks.size).toBe(1);
  });

  it('a chapter understood before its rewriting is not asked for again', () => {
    const chapter = deriveProgress(OLD, NOW).get(C2);
    expect(lessonDone(chapter, 10, false)).toBe(false);
    expect(lessonDone(chapter, 10, true)).toBe(true);
    // The same rule for every chapter: understood, its lesson is not asked for, whatever cards are done.
    expect(lessonDone(deriveProgress([answered(`${C2}.S1.c02`, AFTER)], NOW).get(C2), 10, true)).toBe(true);
    expect(lessonDone(deriveProgress([answered(`${C2}.S1.c02`, AFTER)], NOW).get(C2), 10, false)).toBe(false);
    expect(lessonDone(undefined, 10, true)).toBe(true);
  });

  it('the sky shows the new cards to do, and keeps the notions and the quiz', () => {
    const info: ChapterInfo = { id: C2, titre: 'Équations', duree_min: 60, n_cards: 10, hand_written: true, edition: 1,
      has_quiz: true, n_exercices: 4, notions: [{ id: `${C2}:a`, titre: 'a', competence: 'a', pool: [] }] };
    const manifest: Manifest = { version: 't', generated: '', domains: [], departments: [], parcours: [], quiz_delais_h: [24, 72], modules: [{ id: 'MATH-101',
      titre: 'Algèbre', departement: 'MATH', domain: 'maths', phase: 1, heures: 1, statut: 'redige', optionnel: false,
      mois_debut: 1, prerequis: [], objectifs: [], chapitres: [info] }] };
    const editions = editionsOf(manifest);
    const at = (log: QaEvent[]) => skyStates(manifest, deriveLearner(log), deriveProgress(log, editions)).get('MATH-101')!.chapters[0]!;
    expect(at(OLD)).toMatchObject({ done: 0, share: 0, started: true, finished: false, compris: false });
    expect(at([...OLD, quiz])).toMatchObject({ done: 0, finished: true, compris: true });
  });
});

describe('saved place', () => {
  const place = { key: `${C2}.S2.c04`, ts: '2026-12-21T10:00:00.000Z' };
  it('is dropped when it points into the cards of another edition', () => {
    expect(currentPlace(place, C2, 1)).toBeUndefined();
    expect(currentPlace(place, C2, 0)).toBe(place);
    expect(currentPlace({ ...place, edition: 1 }, C2, 1)).toMatchObject({ edition: 1 });
    expect(currentPlace({ ...place, edition: 1 }, C2, 2)).toBeUndefined();
    expect(currentPlace({ ...place, ts: '2026-12-22T18:00:00.000Z' }, C2, 1)).toBeDefined();
    expect(currentPlace(place, 'MATH-101.C1', 1)).toBe(place);
    expect(currentPlace(place, 'MATH-101.C1', 2)).toBeUndefined();
    expect(currentPlace(undefined, C2, 1)).toBeUndefined();
  });
});

describe('backup', () => {
  it('an old export and a new one merge, and give the same progress on both devices', () => {
    const fresh = [answered(`${C2}.S1.c02`, AFTER, { edition: 1 }), answered(`${F1}.S1.c01`, AFTER, { edition: 0 })];
    const old = readBackup(JSON.stringify(makeBackup(OLD)));
    expect(old.unreadable).toBe(0);
    const known = new Set(fresh.map((event) => event.event_id));
    const merged = [...fresh, ...mergePlan(known, old.events).add];
    expect(merged.length).toBe(OLD.length + 2);
    const again = readBackup(JSON.stringify(makeBackup(merged)));
    expect(again.unreadable).toBe(0);
    expect(again.events.filter((event) => event.payload['edition'] === undefined).length).toBe(OLD.length);
    expect(snapshot(deriveProgress(again.events, NOW))).toEqual(snapshot(deriveProgress(merged, NOW)));
    expect(deriveProgress(again.events, NOW).get(C2)!.done).toBe(1);
    expect(deriveProgress(again.events, NOW).get(F1)!.done).toBe(1);
  });
});
