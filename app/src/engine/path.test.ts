// The learning path (V2.md §3, parcours.toml): next chapter in the order of the path, where the student is, hours left.

import { describe, expect, it } from 'vitest';
import type { ChapterInfo, Manifest, ModuleInfo } from '../content/types';
import { nextToStudy, pathChapters, pathOf } from '../content/loader';
import { pathGroups, pathLost, pathStatus, roundHours, wholeChoice } from './path';

const chapter = (id: string, hand: boolean, cards = 10, minutes = 60): ChapterInfo => ({
  id, titre: id, duree_min: minutes, n_cards: cards, hand_written: hand, edition: hand ? 1 : 0, has_quiz: true, n_exercices: 4, notions: [],
});
const module = (id: string, chapitres: ChapterInfo[], heures = 10): ModuleInfo => ({
  id, titre: id, departement: id.split('-')[0]!, domain: id.startsWith('PHYS') ? 'physique' : 'maths', phase: 1, heures,
  statut: chapitres.length ? 'redige' : 'fiche', optionnel: false, mois_debut: 1, prerequis: [], objectifs: [], chapitres,
});
// The catalogue puts physics before Python and finance; the path has no physics.
const MANIFEST: Manifest = {
  version: 't', generated: '', domains: [], departments: [],
  parcours: [{ id: 'quant', titre: 'Quant', modules: ['MATH-101', 'INFO-101', 'FIN-101', 'MATH-102', 'INFO-102', 'PROB-101', 'MATH-103'] }], quiz_delais_h: [24, 72],
  modules: [
    module('MATH-101', [chapter('MATH-101.C1', true), chapter('MATH-101.C2', true)]), module('MATH-102', []), module('MATH-103', []),
    module('PHYS-101', [chapter('PHYS-101.C1', true)]), module('INFO-101', [chapter('INFO-101.C1', false)]), module('INFO-102', []),
    module('FIN-101', [chapter('FIN-101.C1', false, 10, 30), chapter('FIN-101.C2', false, 10, 90)], 20), module('PROB-101', [], 40),
  ],
};
const QUANT = pathOf(MANIFEST, 'quant');
const none = () => false;
const done = (...ids: string[]) => (id: string) => ids.includes(id);
const next = (id: string | null, finished: (c: string) => boolean, path = QUANT) => nextToStudy(MANIFEST, id, finished, path)?.chapter.id ?? null;

describe('next chapter on a path', () => {
  it('is known by its id; « Tout le programme », another id or an old manifest give no path', () => {
    expect(QUANT!.titre).toBe('Quant');
    expect(pathOf(MANIFEST, 'tout')).toBeNull();
    expect(pathOf(MANIFEST, 'inconnu')).toBeNull();
    expect(pathOf({ ...MANIFEST, parcours: undefined } as unknown as Manifest, 'quant')).toBeNull();
    expect(pathChapters(MANIFEST, QUANT!).map((e) => e.chapter.id))
      .toEqual(['MATH-101.C1', 'MATH-101.C2', 'INFO-101.C1', 'FIN-101.C1', 'FIN-101.C2']);
  });

  it('follows the path, chapters converted from their lesson included, and never proposes physics', () => {
    expect(next(null, none)).toBe('MATH-101.C1');
    expect(next('MATH-101.C1', done('MATH-101.C1'))).toBe('MATH-101.C2');
    expect(next('MATH-101.C2', done('MATH-101.C1', 'MATH-101.C2'))).toBe('INFO-101.C1');
    expect(next('INFO-101.C1', done('MATH-101.C1', 'MATH-101.C2', 'INFO-101.C1'))).toBe('FIN-101.C1');
    expect(next('FIN-101.C2', done('MATH-101.C1', 'MATH-101.C2', 'INFO-101.C1', 'FIN-101.C1', 'FIN-101.C2'))).toBeNull();
  });

  it('keeps its order after a chapter done out of turn', () => {
    expect(next('FIN-101.C1', done('FIN-101.C1'))).toBe('MATH-101.C1');
    expect(next('FIN-101.C1', done('FIN-101.C1', 'MATH-101.C1', 'MATH-101.C2', 'INFO-101.C1'))).toBe('FIN-101.C2');
    expect(next('PHYS-101.C1', done('PHYS-101.C1', 'MATH-101.C1'))).toBe('MATH-101.C2');
  });

  it('« Tout le programme » keeps the order of the catalogue, hand-written chapters first', () => {
    expect(next('MATH-101.C2', done('MATH-101.C1', 'MATH-101.C2'), null)).toBe('PHYS-101.C1');
    expect(next('PHYS-101.C1', done('MATH-101.C1', 'MATH-101.C2', 'PHYS-101.C1'), null)).toBe('INFO-101.C1');
  });
});

describe('where the student is', () => {
  const at = (left: (id: string) => number) => pathStatus(MANIFEST, QUANT!, left);

  it('counts the modules of the path, the hours left and the modules to come', () => {
    const start = at(() => 1);
    expect([start.position, start.total, start.current?.id, start.hours]).toEqual([1, 7, 'MATH-101', 110]);
    expect(start.written.map((m) => m.id)).toEqual(['MATH-101', 'INFO-101', 'FIN-101']);
    expect(start.coming.map((m) => m.id)).toEqual(['MATH-102', 'INFO-102', 'PROB-101']);
    // Half of MATH-101.C1: a quarter of its 10 h.
    expect(at((id) => (id === 'MATH-101.C1' ? 0.5 : 1)).hours).toBe(107.5);
    // A chapter weighs its duration: FIN-101.C2 is 90 of the 120 minutes of a 20 h module.
    expect(at((id) => (id === 'FIN-101.C2' ? 0 : 1)).hours).toBe(95);
  });

  it('is on the first module with a lesson left, then on the first one to come', () => {
    expect(at((id) => (id.startsWith('MATH-101') ? 0 : 1))).toMatchObject({ position: 2, hours: 100 });
    const all = at(() => 0);
    expect([all.position, all.current?.id, all.hours]).toEqual([4, 'MATH-102', 70]);
    // A module written before the ones that precede it in the path: that is where the work is.
    const ahead = { ...MANIFEST, modules: MANIFEST.modules.map((m) => (m.id === 'PROB-101' ? module('PROB-101', [chapter('PROB-101.C1', true)], 40) : m)) };
    expect(pathStatus(ahead, QUANT!, (id) => (id === 'PROB-101.C1' ? 1 : 0))).toMatchObject({ position: 6, hours: 70 });
  });

  it('says what comes before when the first modules of the path are not written, and never counts them as done', () => {
    // A path of finance whose first two modules are still to come, like most paths on their first day.
    const path = { id: 'credit', titre: 'Crédit', modules: ['MATH-102', 'INFO-102', 'FIN-101', 'PROB-101', 'INFO-101'] };
    const status = (left: (id: string) => number) => pathStatus(MANIFEST, path, left);
    expect(next(null, none, path)).toBe('FIN-101.C1');                                   // the home screen opens a written lesson
    expect(status(() => 1)).toMatchObject({ position: 3, waits: false, done: 0, before: 2 });
    expect(status((id) => (id.startsWith('FIN-101') ? 0 : 1))).toMatchObject({ position: 5, waits: false, done: 1, before: 3 });
    // Every lesson written is done: two modules done, not « Module 1 sur 5 » as if nothing were.
    const all = status(() => 0);
    expect([all.waits, all.done, all.before, all.current?.id]).toEqual([true, 2, 0, 'MATH-102']);
    // No lesson at all in the path: nothing to open, and it says so.
    const none_ = pathStatus(MANIFEST, { ...path, modules: ['MATH-102', 'INFO-102'] }, () => 1);
    expect([none_.waits, none_.done, none_.position]).toEqual([true, 0, 1]);
    expect(next(null, none, { ...path, modules: ['MATH-102', 'INFO-102'] })).toBeNull();
  });

  it('rounds a long estimate', () => {
    expect([roundHours(2309), roundHours(104.9), roundHours(42.4)]).toEqual([2310, 100, 42]);
  });
});

describe('the choice of a path', () => {
  const m = { ...MANIFEST, parcours: [
    { ...QUANT!, groupe: 'Marchés' },
    { id: 'credit', titre: 'Crédit', groupe: 'Banque', modules: ['FIN-101', 'PROB-101'] },
    { id: 'port', titre: 'Port', groupe: 'Opérations', publie: false, modules: ['INFO-102'] },
    { id: 'negoce', titre: 'Négoce', groupe: 'Banque', publie: true, modules: ['MATH-102'] },
  ] } as Manifest;

  it('groups the paths published, with their hours and what is written', () => {
    const groups = pathGroups(m, 'quant');
    expect(groups.map((g) => [g.groupe, g.paths.map((p) => p.id)])).toEqual([['Marchés', ['quant']], ['Banque', ['credit', 'negoce']]]);
    expect(groups[1]!.paths[0]).toMatchObject({ modules: 2, hours: 60, written: 1, lessons: 2 });
    expect(wholeChoice(m, 'tout')).toMatchObject({ id: 'tout', modules: 8, written: 4, lessons: 6 });
    // A manifest of the previous version has neither `groupe` nor `publie`.
    expect(pathGroups(MANIFEST, 'quant').map((g) => [g.groupe, g.paths.length])).toEqual([['', 1]]);
  });

  it('keeps the path followed in the list when it is not published any more, and says when it is gone', () => {
    expect(pathGroups(m, 'port').flatMap((g) => g.paths).map((p) => p.id)).toContain('port');
    expect([pathLost(m, 'port', 'tout'), pathLost(m, 'tout', 'tout'), pathLost(m, 'disparu', 'tout')]).toEqual([false, false, true]);
    expect(pathOf(m, 'disparu')).toBeNull();                                             // the whole program, meanwhile
  });
});
