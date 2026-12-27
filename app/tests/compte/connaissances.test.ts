// « Je connais déjà » and the learning path through the account (docs/quant_academy/V2.md §5 and §5.1): the chapters set
// aside, the module tests, the section tests and the path go from one device to the other, and every device ends up
// with the same state and the same next step, whatever the order of what it receives.

import { afterEach, describe, expect, it, vi } from 'vitest';
import type { ChapterContent, ChapterInfo, Manifest, ModuleInfo } from '../../src/content/types';
import { EVENT_KINDS, type QaEvent } from '../../src/store/db';
import { deriveProgress } from '../../src/store/derive';
import { deriveLearner, missOf, quizOpensAt, setAside, understood } from '../../src/store/learner';
import { outdated, remaining, testOpensAt, type TestDraft } from '../../src/store/moduleTest';
import { pickContinue, workOf } from '../../src/store/next';
import type { Position } from '../../src/screens/Lesson';
import { accepted, canonical, Cloud, device, event, type Device } from './cloud';

const ME = 'moi';
const DELAYS = [24, 72];
const [C1, C2, C3] = ['MATH-101.C1', 'MATH-101.C2', 'MATH-101.C3'] as const;

const info = (id: string): ChapterInfo => ({
  id, titre: id, duree_min: 60, n_cards: 4, hand_written: true, edition: 1, has_quiz: true, n_exercices: 4,
  notions: [{ id: `${id}:a`, titre: 'a', competence: 'a', pool: [] }],
});
const M: Manifest = {
  version: 't', generated: '', domains: [], departments: [], quiz_delais_h: DELAYS,
  parcours: [{ id: 'quant', titre: 'Quant', modules: ['MATH-101'] }],
  modules: [{
    id: 'MATH-101', titre: 'Algèbre', departement: 'MATH', domain: 'maths', phase: 1, heures: 10, statut: 'redige', optionnel: false,
    mois_debut: 1, prerequis: [], objectifs: [], chapitres: [C1, C2, C3].map(info),
  } as ModuleInfo],
};
const chapterFile = (id: string) => ({
  id, edition: 1, titre: id, mission: null, mission_retour_section: null, notions: [], questions: {},
  sections: ['S1', 'S2'].map((s) => ({ id: s, titre: s, cards: ['c01', 'c02'].map((c) => ({ id: `${id}.${s}.${c}`, kind: 'texte', kp: `${id}:a` })) })),
}) as unknown as ChapterContent;

/** A device whose contents are the three chapters above. */
async function learnerDevice(cloud: Cloud): Promise<Device> {
  const one = await device(cloud);
  vi.stubGlobal('fetch', async (input: RequestInfo | URL, init?: RequestInit) => {
    const chapter = /^content\/chapters\/(MATH-101\.C\d)\.json/.exec(String(input))?.[1];
    return chapter ? new Response(JSON.stringify(chapterFile(chapter))) : cloud.fetch(input, init);
  });
  return one;
}

/** What a student sees of a log on a device: the state, and what « Continuer » opens. */
async function shown(one: Device) {
  const events = await one.db.events.toArray();
  const learner = deriveLearner(events);
  const progress = deriveProgress(events, new Map([C1, C2, C3].map((id) => [id, 1])));
  const last = await one.getKv<{ id: string }>('last-chapter');
  const place = last ? await one.getKv<Position>(`pos:${last.id}`) : undefined;
  const pick = pickContinue(workOf(M, progress, learner), last?.id ?? null, place?.key.endsWith('#fin') ?? false);
  const next = pick.entry?.chapter.id;
  return {
    learner: JSON.stringify([learner, [...learner.notions], [...learner.items], [...learner.aside], [...learner.sections]]),
    progress: JSON.stringify([...progress].map(([id, p]) => [id, p, [...p.cards]])),
    suite: `${pick.mode} ${next ?? '-'}`, place: next ? (await one.getKv<Position>(`pos:${next}`))?.key ?? null : null,
  };
}

/** Both devices exchange until nothing moves any more. */
async function meet(...devices: Device[]): Promise<void> {
  for (let k = 0; k < 2; k += 1) for (const one of devices) await one.exchange(ME);
  for (const one of devices) await one.applyResume();
}

type Verdict = 'correct' | 'incorrect';
const q = (id: string, statut: Verdict, kp = `${C1}:a`) => ({ id, statut, awarded: statut === 'correct' ? 1 : 0, points: 1, raw: {}, kp });
let clock = Date.parse('2026-12-23T08:00:00Z');
/** Written on `one` a minute after the last event of the test. */
function on(one: Device) {
  const now = (e: QaEvent): QaEvent => {
    clock += 60_000;
    return { ...e, ts: new Date(clock).toISOString().slice(0, 19) + '.000000Z' };
  };
  return {
    test: (chapitre: string, statut: Verdict, test_id = 't', tentative = 1) => now(one.chapterTested({
      test_id, module: 'MATH-101', chapitre, tentative, questions: [q(`${chapitre}-${test_id}`, statut, `${chapitre}:a`)], justes: statut === 'correct' ? 1 : 0, total: 1,
      seuil: 0.8, reussi: statut === 'correct', duree_ms: 1000,
    })),
    quiz: (chapitre: string, statut: Verdict) => now(one.quizSubmitted({
      chapitre, tentative: 1, questions: [q('Q-quiz', statut, `${chapitre}:a`)], awarded: 0, points: 1, pct: statut === 'correct' ? 1 : 0, seuil: 0.8,
      reussi: statut === 'correct', prediction: null, duree_ms: 1000,
    })),
    section: (chapitre: string, s: string, statut: Verdict, cards: string[] = []) => {
      const first = now(one.sectionTested({
        section: `${chapitre}.${s}`, chapitre, edition: 1, tentative: 1, questions: [q('K1', statut, `${chapitre}:a`)], reussi: statut === 'correct', duree_ms: 1000,
      }));
      return [first, ...cards.map((c) => now(one.cardSkipped({ id: `${chapitre}.${s}.${c}`, edition: 1 }, 'section_connue')))];
    },
    card: (id: string) => now({ ...event('card_answered', { card_id: id, edition: 1, statut: 'lu', kp: `${id.slice(0, 11)}:a` }), ref_id: id }),
    aside: (chapitre: string, portee: 'chapitre' | 'module' = 'chapitre') => now(one.chapterSetAside(chapitre, portee)),
    back: (chapitre: string, portee: 'chapitre' | 'module' = 'chapitre') => now(one.chapterResumed(chapitre, portee)),
    set: (settings: Record<string, unknown>) => now(one.settingsChanged(settings)),
  };
}

afterEach(() => { vi.unstubAllGlobals(); });

describe('ce qui est dit connu, sur deux appareils', () => {
  it('is accepted online, comes back, and gives the same state and the same next step', async () => {
    const cloud = new Cloud();
    const pc = await learnerDevice(cloud);
    const w = on(pc);
    await pc.append(w.set({ objectif_h: 20 }));
    await pc.append(w.test(C1, 'correct'));
    await pc.append(w.test(C2, 'incorrect'));
    await pc.append(w.card(`${C2}.S1.c01`));
    await pc.appendAll(w.section(C2, 'S1', 'correct', ['c02']));
    await pc.setKv('last-chapter', { id: C2, ts: new Date(clock).toISOString() });
    await pc.setKv(`pos:${C2}`, { key: `${C2}.S2.c01`, ts: new Date(clock).toISOString(), edition: 1 });
    await pc.append(w.aside(C3, 'module'));
    const written = await pc.db.events.toArray();
    expect(new Set(written.map((e) => e.kind))).toEqual(new Set(['settings_changed', 'chapter_tested', 'card_answered', 'section_tested', 'card_skipped', 'chapter_set_aside']));
    expect(written.every((e) => accepted(e) && EVENT_KINDS.includes(e.kind) && e.module_id === (e.kind === 'settings_changed' ? null : 'MATH-101'))).toBe(true);
    expect(await pc.pendingCount(ME)).toEqual({ all: 7, answers: 4 });           // two chapters tested, one card, one section tested
    await meet(pc);
    expect(cloud.of(ME)).toHaveLength(7);
    expect(await pc.accountDb.refused.count()).toBe(0);

    const phone = await learnerDevice(cloud);
    await meet(phone);
    expect(await phone.log()).toEqual(await pc.log());
    expect(await shown(phone)).toEqual(await shown(pc));
    expect(await shown(phone)).toMatchObject({ suite: `resume ${C2}`, place: `${C2}.S2.c01` });

    // The other way: the phone ends the chapter without a card, and takes the third one back.
    const p = on(phone);
    await phone.appendAll([...p.section(C2, 'S2', 'correct', ['c01', 'c02']), p.back(C3, 'module')]);
    await phone.setKv(`pos:${C2}`, { key: `${C2}#fin`, ts: new Date(clock).toISOString(), edition: 1 });
    await phone.setKv('last-chapter', { id: C2, ts: new Date(clock).toISOString() });
    await meet(phone, pc);
    expect(await pc.log()).toEqual(await phone.log());
    expect(await shown(pc)).toEqual(await shown(phone));
    expect((await shown(pc)).suite).toBe(`next ${C3}`);
    expect((await pc.getKv<Position>(`pos:${C2}`))?.key).toBe(`${C2}#fin`);
  });

  it('never comes back to a chapter set aside on the other device', async () => {
    const cloud = new Cloud();
    const pc = await learnerDevice(cloud);
    await pc.append(on(pc).card(`${C1}.S1.c01`));
    await pc.setKv('last-chapter', { id: C1, ts: new Date(clock).toISOString() });
    await meet(pc);
    const phone = await learnerDevice(cloud);
    await meet(phone);
    expect((await shown(phone)).suite).toBe(`resume ${C1}`);
    await phone.append(on(phone).aside(C1));
    await meet(phone, pc);
    expect([(await shown(pc)).suite, (await shown(phone)).suite]).toEqual([`next ${C2}`, `next ${C2}`]);
    await pc.append(on(pc).back(C1));
    await meet(pc, phone);
    expect([(await shown(pc)).suite, (await shown(phone)).suite]).toEqual([`resume ${C1}`, `resume ${C1}`]);
  });

  it('never comes back into a section passed on the other device, though its cards were answered here since', async () => {
    const cloud = new Cloud();
    const pc = await learnerDevice(cloud);
    const phone = await learnerDevice(cloud);
    await pc.append(on(pc).card(`${C2}.S1.c01`));
    await meet(pc, phone);
    // The phone loses the network in S1; the computer passes S1; the phone answers the next card, then comes back.
    await pc.appendAll(on(pc).section(C2, 'S1', 'correct', ['c02']));
    await pc.setKv(`pos:${C2}`, { key: `${C2}.S2.c01`, ts: new Date(clock).toISOString(), edition: 1 });
    await phone.append(on(phone).card(`${C2}.S1.c02`));
    await phone.setKv(`pos:${C2}`, { key: `${C2}.S1.c02`, ts: new Date(clock).toISOString(), edition: 1 });
    await meet(pc, phone);
    expect(await phone.log()).toEqual(await pc.log());
    expect([(await shown(pc)).place, (await shown(phone)).place]).toEqual([`${C2}.S2.c01`, `${C2}.S2.c01`]);
    expect(await shown(phone)).toEqual(await shown(pc));
  });

  it('goes on with the chapter whose section was tested last, though the test was missed', async () => {
    const cloud = new Cloud();
    const pc = await learnerDevice(cloud);
    const phone = await learnerDevice(cloud);
    const w = on(pc);
    await pc.append(w.card(`${C2}.S1.c01`));
    await pc.append(w.card(`${C1}.S1.c01`));
    await pc.append(w.section(C2, 'S2', 'incorrect')[0]!);
    await pc.setKv('last-chapter', { id: C2, ts: new Date(clock).toISOString() });
    await pc.setKv(`pos:${C2}`, { key: `${C2}.S2.c01`, ts: new Date(clock).toISOString(), edition: 1 });
    await meet(pc, phone);
    expect(await shown(phone)).toEqual(await shown(pc));
    expect(await shown(phone)).toMatchObject({ suite: `resume ${C2}`, place: `${C2}.S2.c01` });
  });

  it('depends on the log alone: every order of reception gives the same dates and the same verdicts', async () => {
    const pc = await learnerDevice(new Cloud());
    const w = on(pc);
    const log = [
      w.aside(C1), w.aside(C2, 'module'), w.quiz(C1, 'incorrect'), w.test(C1, 'incorrect', 'pc'), w.test(C2, 'incorrect', 'pc'), w.test(C1, 'incorrect', 'tel'),
      w.test(C2, 'correct', 'tel'), w.back(C1), w.aside(C1), w.quiz(C1, 'incorrect'), w.aside(C3), w.back(C3), w.aside(C3), ...w.section(C1, 'S1', 'correct', ['c01', 'c02']),
    ];
    const now = new Date(clock + 60_000);
    const seen = (events: QaEvent[]) => {
      const s = deriveLearner(events);
      return JSON.stringify([
        [C1, C2, C3].map((c) => [setAside(s, c), understood(s, c), missOf(s, c), quizOpensAt(s, c, DELAYS, now), testOpensAt(s, c, DELAYS, now)]),
        s.tests, s.quizzes, [...s.aside], [...s.sections], [...s.notions], [...s.items], [...deriveProgress(events).get(C1)!.cards],
      ]);
    };
    const state = seen(log);
    expect(JSON.parse(state)[0].map((c: unknown[]) => c.slice(0, 2))).toEqual([[false, false], [false, true], [true, false]]);
    expect(JSON.parse(state)[0][0][3]).toBe(new Date(Date.parse(log[9]!.ts) + 72 * 3_600_000).toISOString());        // two quizzes missed, one on each device
    let seed = 7;
    for (let k = 0; k < 30; k += 1) {
      const shuffled = [...log];
      for (let i = shuffled.length - 1; i > 0; i -= 1) {
        seed = (seed * 16807) % 2147483647;
        const j = seed % (i + 1);
        [shuffled[i], shuffled[j]] = [shuffled[j]!, shuffled[i]!];
      }
      expect(seen(shuffled)).toBe(state);
    }
  });

  it('one module test open on both: a verdict each at most, and the same one for the two', async () => {
    const cloud = new Cloud();
    const pc = await learnerDevice(cloud);
    const phone = await learnerDevice(cloud);
    const paper = { chapter: C1, tentative: 1, quizzes: 0, items: ['a', 'b'], answers: { a: null }, index: 1, ms: 0 };
    const draft: TestDraft = { test_id: 'pc', module: 'MATH-101', chapters: [C1, C2], paper };
    await phone.append(on(phone).test(C1, 'incorrect', 'tel'));
    await meet(phone, pc);
    const learner = deriveLearner(await pc.db.events.toArray());
    const now = new Date(clock);
    expect([outdated(paper, learner), remaining(draft, learner, DELAYS, now)]).toEqual(['test', [C2]]);
    // Both without a network: both verdicts stay in the log, the state is the same everywhere, one success is enough.
    await pc.append(on(pc).test(C2, 'incorrect', 'pc'));
    await phone.append(on(phone).test(C2, 'correct', 'tel'));
    await meet(pc, phone);
    expect(await shown(pc)).toEqual(await shown(phone));
    const both = deriveLearner(await pc.db.events.toArray());
    expect([both.tests.length, understood(both, C2), missOf(both, C2)]).toEqual([3, true, null]);
  });
});

describe('le parcours choisi', () => {
  const path = async (one: Device) => deriveLearner(await one.db.events.toArray()).settings;

  it('is the most recent choice, and a new device never replaces it by itself', async () => {
    const cloud = new Cloud();
    const pc = await learnerDevice(cloud);
    await pc.append(on(pc).set({ objectif_h: 25 }));
    await pc.append(on(pc).set({ parcours: 'tout' }));
    await meet(pc);
    const phone = await learnerDevice(cloud);
    await phone.append(on(phone).set({ objectif_h: 15, premier: true }));       // the only thing its first screen writes
    await meet(phone, pc);
    expect(await path(phone)).toMatchObject({ parcours: 'tout', objectif_h: 25 });
    expect(await path(pc)).toEqual(await path(phone));
    await phone.append(on(phone).set({ parcours: 'quant' }));                   // chosen in « Moi »
    await meet(phone, pc);
    expect([(await path(pc)).parcours, (await path(phone)).parcours]).toEqual(['quant', 'quant']);
    await pc.append(on(pc).set({ repos: 6 }));                                  // another setting says nothing about the path
    await meet(pc, phone);
    expect(await path(phone)).toMatchObject({ parcours: 'quant', repos: 6 });
  });
});

describe('appareil sans place', () => {
  const settled = async (one: Device) => { for (let k = 0; k < 200 && one.unsaved().events.length > 0; k += 1) await new Promise((r) => setTimeout(r, 5)); };

  it('keeps several events of one gesture together, sends them, and writes them with the next one', async () => {
    const cloud = new Cloud();
    const pc = await learnerDevice(cloud);
    pc.fill(true);
    const gesture = on(pc).section(C1, 'S1', 'correct', ['c01', 'c02']);
    await pc.appendAll(gesture);
    expect(await pc.db.events.count()).toBe(0);
    expect(pc.unsaved()).toMatchObject({ events: gesture, full: true });
    expect(await pc.retryUnsaved()).toBe(false);
    await expect(pc.push(pc.remoteOf(ME))).rejects.toThrow(/quota/);              // online meanwhile, though this device cannot note it
    expect(canonical(cloud.of(ME))).toEqual(canonical(gesture));
    pc.fill(false);
    await pc.appendAll([on(pc).aside(C2, 'module'), on(pc).aside(C3, 'module')]);
    await settled(pc);
    expect(pc.unsaved()).toMatchObject({ events: [], full: false });
    expect(await pc.db.events.count()).toBe(5);
    await meet(pc);
    expect(canonical(cloud.of(ME))).toEqual(await pc.log());
  });

  it('writes all of them or none: a gesture is never cut in two', async () => {
    const pc = await learnerDevice(new Cloud());
    const gesture = [C1, C2, C3].map((c) => on(pc).aside(c, 'module'));
    let room = 2;
    pc.db.events.hook('creating', () => { if ((room -= 1) < 0) throw new DOMException('The quota has been exceeded.', 'QuotaExceededError'); });
    await pc.appendAll(gesture);
    expect(await pc.db.events.count()).toBe(0);
    expect(pc.unsaved().events).toHaveLength(3);
    room = 10;
    expect(await pc.retryUnsaved()).toBe(true);
    expect(await pc.log()).toEqual(canonical(gesture));
  });

  it('keeps the answers of a module test in progress in memory, and writes them when there is room', async () => {
    const pc = await learnerDevice(new Cloud());
    const at = (n: number, module = 'MATH-101'): TestDraft => ({
      test_id: 't', module, chapters: [C1], paper: { chapter: C1, tentative: 1, quizzes: 0, items: ['a', 'b', 'c'], answers: Object.fromEntries(['a', 'b', 'c'].slice(0, n).map((i) => [i, null])), index: n, ms: 0 },
    });
    const written = async () => Object.keys((await pc.getKv<TestDraft>('test:MATH-101'))?.paper?.answers ?? {}).length;
    await pc.saveDraft(at(1));
    pc.fill(true);
    await Promise.all([pc.saveDraft(at(2)), pc.saveDraft(at(3))]);
    expect([await written(), pc.testAnswers(), pc.unsaved().full]).toEqual([1, 3, true]);
    expect(await pc.readDraft('MATH-101')).toEqual(at(3));                    // closed and opened again: the last question
    expect(await pc.retryUnsaved()).toBe(false);
    pc.fill(false);
    expect(await pc.retryUnsaved()).toBe(true);
    expect([await written(), pc.testAnswers(), pc.unsaved().full]).toEqual([3, 0, false]);

    // The next answer is enough, without « Réessayer »; so is an event of the lesson. An event that waits is written too.
    pc.fill(true);
    await pc.saveDraft(at(2));
    await pc.append(on(pc).aside(C2));
    pc.fill(false);
    await pc.saveDraft(at(3));
    expect([await written(), pc.testAnswers(), await pc.db.events.count(), pc.unsaved().events.length]).toEqual([3, 0, 1, 0]);
    pc.fill(true);
    await pc.saveDraft(at(2));
    pc.fill(false);
    await pc.append(on(pc).aside(C3));
    for (let k = 0; k < 200 && pc.testAnswers() > 0; k += 1) await new Promise((r) => setTimeout(r, 5));
    expect([await written(), pc.testAnswers()]).toEqual([2, 0]);

    // The test over, or the device erased: nothing of it comes back.
    pc.fill(true);
    await pc.saveDraft(at(3));
    await pc.dropDraft('MATH-101');
    expect([await pc.readDraft('MATH-101'), pc.testAnswers()]).toEqual([undefined, 0]);
    await pc.saveDraft(at(1));
    pc.clearUnsaved();
    pc.fill(false);
    expect(await pc.retryUnsaved()).toBe(true);
    expect([await written(), await pc.readDraft('MATH-101')]).toEqual([0, undefined]);
  });

  it('counts a test handed in as an answer, a chapter set aside as progress', async () => {
    const pc = await learnerDevice(new Cloud());
    const w = on(pc);
    const counted = [w.test(C1, 'incorrect'), w.section(C1, 'S1', 'incorrect')[0]!, w.quiz(C1, 'correct')];
    const choices = [w.aside(C1), w.back(C1), w.set({ parcours: 'tout' })];
    expect(counted.map((e) => pc.ANSWER_KINDS.includes(e.kind))).toEqual([true, true, true]);
    expect(choices.map((e) => pc.ANSWER_KINDS.includes(e.kind))).toEqual([false, false, false]);
    expect([...counted, ...choices].map(pc.isWork)).toEqual([true, true, true, true, false, false]);
  });
});
