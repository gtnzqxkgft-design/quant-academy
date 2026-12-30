import { describe, expect, it } from 'vitest';
import type { ChapterInfo, Manifest, ModuleInfo } from '../../content/types';
import type { QaEvent } from '../../store/db';
import { deriveProgress } from '../../store/derive';
import { deriveLearner } from '../../store/learner';
import { currentStar, dueByModule, isLit, levelWords, moduleStatus, nearGoals, skyStates } from './state';

function chapter(id: string, notions: string[], n_cards = 10): ChapterInfo {
  return {
    id, titre: `Chapitre ${id}`, duree_min: 60, n_cards, hand_written: true, edition: 1, has_quiz: true, n_exercices: 4,
    notions: notions.map((n) => ({ id: `${id}:${n}`, titre: n, competence: n, pool: [] })),
  };
}

function mod(id: string, chapitres: ChapterInfo[] = []): ModuleInfo {
  return {
    id, titre: `Module ${id}`, departement: id.split('-')[0]!, domain: 'maths', phase: 1, heures: 20,
    statut: chapitres.length ? 'redige' : 'fiche', optionnel: false, mois_debut: 1, prerequis: [], objectifs: [], chapitres,
  };
}

const MANIFEST: Manifest = {
  version: 't', generated: '2026-12-16', domains: [{ id: 'maths', label: 'Maths' }], departments: [], parcours: [], quiz_delais_h: [24, 72],
  modules: [
    mod('MATH-101', [chapter('MATH-101.C1', ['a', 'b']), chapter('MATH-101.C2', ['c'])]),
    mod('MATH-102'),
  ],
};

let n = 0;
function answer(kp: string, ts: string, ok = true, extra: Record<string, unknown> = {}): QaEvent {
  n += 1;
  const chapterId = kp.split(':')[0]!;
  return {
    event_id: `e${n}`, user_id: 'default', ts, kind: 'card_answered', module_id: chapterId.split('.')[0]!,
    ref_id: `${chapterId}.S1.c${String(n).padStart(2, '0')}`, schema_v: 3,
    payload: { kp, question_id: `${chapterId}.K${String(n).padStart(2, '0')}`, statut: ok ? 'correct' : 'incorrect',
      essai: 1, indices: 0, confiance: 'sur', carte: 'question', ...extra },
  };
}

function states(events: QaEvent[]) {
  return skyStates(MANIFEST, deriveLearner(events), deriveProgress(events));
}

describe('sky states', () => {
  it('lights nothing at the start', () => {
    const s = states([]);
    expect(s.get('MATH-101')!.level).toBe('eteinte');
    expect(s.get('MATH-102')!.level).toBe('redaction');
    expect([...s.values()].some((x) => x.light > 0)).toBe(false);
    expect(levelWords(s.get('MATH-102')!)).toBe('Pas encore rédigé');
  });

  it('does not light a star on answers alone, nor on a guess', () => {
    const s = states([
      answer('MATH-101.C1:a', '2026-12-01T10:00:00.000000Z'),
      answer('MATH-101.C1:a', '2026-12-01T10:01:00.000000Z', true, { confiance: 'hasard' }),
      answer('MATH-101.C1:b', '2026-12-01T10:02:00.000000Z', true, { indices: 1 }),
      answer('MATH-101.C1:b', '2026-12-01T10:03:00.000000Z'),
    ]);
    const m = s.get('MATH-101')!;
    expect(m.acquired).toBe(0);
    expect(m.light).toBe(0);
    expect(m.level).toBe('commencee');
  });

  it('lights a star in part, then fully, with verified notions only', () => {
    const one = [answer('MATH-101.C1:a', '2026-12-01T10:00:00.000000Z'), answer('MATH-101.C1:a', '2026-12-01T10:01:00.000000Z')];
    let m = states(one).get('MATH-101')!;
    expect(m.level).toBe('partielle');
    expect(m.light).toBeCloseTo(1 / 3);
    expect(isLit(m)).toBe(false);
    expect(levelWords(m)).toBe('Allumée en partie : 1 notion acquise sur 3');

    const all = [...one,
      answer('MATH-101.C1:b', '2026-12-01T10:02:00.000000Z'), answer('MATH-101.C1:b', '2026-12-01T10:03:00.000000Z'),
      answer('MATH-101.C2:c', '2026-12-01T10:04:00.000000Z'), answer('MATH-101.C2:c', '2026-12-01T10:05:00.000000Z')];
    m = states(all).get('MATH-101')!;
    // Every notion acquired, but no quiz passed yet: still in part (the quizzes stand for the module exam).
    expect(m.level).toBe('partielle');
    expect(levelWords(m)).toBe('Allumée en partie : 3 notions acquises sur 3, 2 quiz de chapitre encore à réussir');
    const quiz = (chapitre: string, ts: string): QaEvent => ({
      event_id: `q${chapitre}`, user_id: 'default', ts, kind: 'quiz_submitted', module_id: 'MATH-101', ref_id: chapitre,
      schema_v: 3, payload: { chapitre, questions: [], awarded: 8, points: 8, pct: 1, reussi: true, prediction: null },
    });
    m = states([...all, quiz('MATH-101.C1', '2026-12-02T10:00:00.000000Z'), quiz('MATH-101.C2', '2026-12-02T11:00:00.000000Z')]).get('MATH-101')!;
    expect(m.level).toBe('allumee');
    expect(isLit(m)).toBe(true);
    expect(states(all).get('MATH-102')!.light).toBe(0);
  });

  it('never lights fully a module written in part', () => {
    const partial: Manifest = { ...MANIFEST, modules: [{ ...mod('PHYS-101', [chapter('PHYS-101.C1', ['a']), chapter('PHYS-101.C2', ['b'], 0)]) }] };
    const events = [answer('PHYS-101.C1:a', '2026-12-01T10:00:00.000000Z'), answer('PHYS-101.C1:a', '2026-12-01T10:01:00.000000Z'),
      { event_id: 'qp', user_id: 'default', ts: '2026-12-02T10:00:00.000000Z', kind: 'quiz_submitted', module_id: 'PHYS-101',
        ref_id: 'PHYS-101.C1', schema_v: 3, payload: { chapitre: 'PHYS-101.C1', questions: [], awarded: 8, points: 8, pct: 1, reussi: true, prediction: null } } as QaEvent];
    const m = skyStates(partial, deriveLearner(events), deriveProgress(events)).get('PHYS-101')!;
    expect(m.level).toBe('partielle');
    expect(m.light).toBeCloseTo(1 / 2);
    expect(levelWords(m)).toBe('Allumée en partie : 1 notion acquise sur 1\u202f; le module n\'est pas encore entièrement rédigé');
  });

  it('gives near goals: the first lesson, then how a star lights up', () => {
    const s = states([]);
    const goals = nearGoals(MANIFEST, s, null);
    expect(goals[0]!.text).toBe('10 cartes avant de finir « Chapitre MATH-101.C1 »');
    expect(goals[0]!.href).toBe('/lecon/MATH-101.C1');
    expect(goals.some((g) => g.kind === 'premiere')).toBe(true);
  });

  it('puts the student where the home page sends him, not on a module set aside', () => {
    const aside = (id: string): QaEvent => ({
      event_id: `m${id}`, user_id: 'default', ts: '2026-12-02T10:00:00.000000Z', kind: 'chapter_set_aside',
      module_id: id.split('.')[0]!, ref_id: id, schema_v: 3, payload: { chapitre: id, portee: 'module' },
    });
    const here = (events: QaEvent[], last: string | null = null) => currentStar(MANIFEST, states(events), last);
    const all = [aside('MATH-101.C1'), aside('MATH-101.C2')];
    expect(here([])).toBe('MATH-101');
    expect(here([aside('MATH-101.C1')])).toBe('MATH-101');
    expect(here(all)).toBe('MATH-102');
    // Opened, or begun, then set aside as a whole: behind him too; with one chapter left, he is still there.
    expect(here(all, 'MATH-101.C1')).toBe('MATH-102');
    expect(here([answer('MATH-101.C1:a', '2026-12-01T10:00:00.000000Z'), ...all])).toBe('MATH-102');
    expect(here([aside('MATH-101.C1')], 'MATH-101.C1')).toBe('MATH-101');
  });
});

describe('one word for a module', () => {
  it('waits for the prerequisites, then is available, then in progress', () => {
    const none = states([]);
    expect(moduleStatus(none.get('MATH-102')!, ['MATH-101'], none)).toBe('redaction');
    expect(moduleStatus(none.get('MATH-101')!, [], none)).toBe('disponible');
    expect(moduleStatus(none.get('MATH-101')!, ['MATH-102'], none)).toBe('attente');
    const begun = states([answer('MATH-101.C1:a', '2026-12-16T10:00:00.000Z')]);
    expect(moduleStatus(begun.get('MATH-101')!, ['MATH-102'], begun)).toBe('en-cours');
  });
  it('a chapter set aside opens the way, and a review due comes first', () => {
    const base = states([]).get('MATH-101')!;
    const aside = new Map([['MATH-101', { ...base, chapters: base.chapters.map((c) => ({ ...c, aside: true })) }]]);
    expect(moduleStatus(base, ['MATH-101'], aside)).toBe('disponible');
    expect(moduleStatus({ ...base, level: 'allumee' }, [], aside)).toBe('maitrise');
    expect(moduleStatus({ ...base, level: 'allumee' }, [], aside, 2)).toBe('a-revoir');
  });
  it('counts the reviews by module', () => {
    expect([...dueByModule([{ chapter: 'MATH-101.C1' }, { chapter: 'MATH-101.C2' }, { chapter: 'INFO-101.C1' }])]).toEqual([['MATH-101', 2], ['INFO-101', 1]]);
  });
});
