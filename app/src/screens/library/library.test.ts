// The library: what a cover says, the shelves, the search.

import { describe, expect, it } from 'vitest';
import type { ChapterInfo, Manifest, ModuleInfo, SalleInfo } from '../../content/types';
import type { LangueInfo } from '../../content/langues';
import type { ChapterProgress } from '../../store/derive';
import { deriveLearner } from '../../store/learner';
import { workOf } from '../../store/next';
import { bookOf, entriesOf, fold, foundBy, opensTo, rangees, rayonDe, rayonDuModule, sallesDe, search, shelves } from './library';

const chapter = (id: string, titre: string, notions: string[] = [], cards = 10): ChapterInfo => ({
  id, titre, duree_min: 60, n_cards: cards, hand_written: true, edition: 1, has_quiz: true, n_exercices: 4,
  notions: notions.map((name, k) => ({ id: `${id}:${k}`, titre: name, competence: 'x', pool: [] })),
});
const module = (id: string, titre: string, chapitres: ChapterInfo[], prerequis: string[] = [], objectifs: string[] = []): ModuleInfo => ({
  id, titre, departement: id.split('-')[0]!, domain: id.startsWith('FIN') ? 'finance' : 'maths', phase: 1, heures: 20,
  statut: chapitres.length ? 'redige' : 'fiche', optionnel: false, mois_debut: 1, prerequis, objectifs, chapitres,
});
const MANIFEST: Manifest = {
  version: 't', generated: '', departments: [], quiz_delais_h: [24, 72],
  domains: [{ id: 'maths', label: 'Mathématiques' }, { id: 'finance', label: 'Finance' }, { id: 'info', label: 'Informatique' }],
  parcours: [{ id: 'quant', titre: 'Quant', modules: ['MATH-101', 'FIN-102'] }],
  modules: [
    module('MATH-101', 'Algèbre\u202f: équations', [chapter('MATH-101.C1', 'Fractions', ['Ordre des priorités']), chapter('MATH-101.C2', 'Puissances')]),
    module('MATH-201', 'Intégrales', [], ['MATH-101'], ['Calculer une aire sous une courbe.']),
    module('MATH-103', 'Limites et dérivées', [chapter('MATH-103.C1', 'Limites', ['Écart à la limite'])], ['MATH-101']),
    module('FIN-102', 'Lire les comptes', [chapter('FIN-102.C1', 'Le bilan'), chapter('FIN-102.C2', 'À venir', [], 0)]),
  ],
};
const LANGUE = { code: 'zh', titre: 'Chinois', semaines: [{ id: 'zh.S4', titre: 'Se déplacer', jours: [{ id: 'zh.J24', n: 24, titre: 'Le métro', duree_min: 27 }] }] } as unknown as LangueInfo;
const learner = deriveLearner([]);
const done = (n: number) => ({ done: n, cards: new Map(), mission: null, mission_return: null } as unknown as ChapterProgress);
const book = (id: string, progress: [string, ChapterProgress][] = []) => bookOf(workOf(MANIFEST, new Map(progress), learner), MANIFEST.modules.find((one) => one.id === id)!);

describe('a cover', () => {
  it('counts the written chapters only', () => {
    expect(book('FIN-102')).toMatchObject({ state: 'neuf', minutes: 60, share: 0 });
    expect(book('FIN-102').chapters.map((one) => one.id)).toEqual(['FIN-102.C1']);
    expect(book('MATH-201')).toMatchObject({ state: 'fiche', next: null });
  });
  it('opens the chapter begun, then the first one left', () => {
    expect(book('MATH-101').next?.id).toBe('MATH-101.C1');
    const begun = book('MATH-101', [['MATH-101.C2', done(4)]]);
    expect(begun.next?.id).toBe('MATH-101.C2');
    expect(begun.state).toBe('cours');
    expect(begun.share).toBeCloseTo(0.2);
    const all = book('MATH-101', [['MATH-101.C1', done(10)], ['MATH-101.C2', done(10)]]);
    expect(all).toMatchObject({ state: 'fini', share: 1 });
    expect(all.next?.id).toBe('MATH-101.C1');
  });
});

describe('the shelves', () => {
  it('keep the order of the catalogue and count what is not written', () => {
    expect(shelves(MANIFEST).map((row) => [row.id, row.modules.length, row.coming])).toEqual([['maths', 2, 1], ['finance', 1, 0], ['info', 0, 0]]);
  });
  it('say what a module opens, the written ones first', () => {
    expect(opensTo(MANIFEST, 'MATH-101').map((one) => one.id)).toEqual(['MATH-103', 'MATH-201']);
  });
});

describe('the search', () => {
  const entries = entriesOf(MANIFEST, LANGUE);
  const ids = (asked: string) => search(entries, asked).map((entry) => entry.id);
  it('forgets accents, case and signs', () => {
    expect(fold('  L’Écart-type, cœur ')).toBe('l ecart type coeur');
    expect(ids('DERIVEES')).toEqual(['MATH-103', 'MATH-103.C1']);
    expect(ids('dériv')).toEqual(ids('deriv'));
  });
  it('finds a notion, and names it', () => {
    expect(ids('priorités')).toEqual(['MATH-101.C1']);
    const hit = search(entries, 'priorites')[0]!;
    expect(foundBy(hit, 'priorites')).toBe('Ordre des priorités');
    expect(foundBy(search(entries, 'fractions')[0]!, 'fractions')).toBeNull();
  });
  it('puts what can be opened before what is not written', () => {
    expect(ids('mathematiques')).toEqual(['MATH-101', 'MATH-103', 'MATH-201']);
    expect(ids('aire courbe')).toEqual(['MATH-201']);
  });
  it('finds a day of Chinese, never a chapter without cards, nothing for nothing', () => {
    expect(ids('metro')).toEqual(['zh.J24']);
    expect(ids('a venir')).toEqual([]);
    expect(ids(' ?! ')).toEqual([]);
    expect(entriesOf(MANIFEST, null).some((entry) => entry.kind === 'jour')).toBe(false);
  });
});

describe('rooms and shelves', () => {
  const rayon = (id: string, titre: string, cours: SalleInfo['rayons'][number]['cours']) => ({ id, titre, question: 'q', utile: 'u', cours });
  const WITH: Manifest = { ...MANIFEST, salles: [
    { id: 'calcul', domaine: 'maths', titre: 'Calcul', phrase: 'p', rayons: [
      rayon('algebre', 'Algèbre', [{ niveau: 1, titre: 'Équations', sujet: 'inconnues', module: 'MATH-101' }, { niveau: 2, titre: 'Groupes', sujet: 'symétries' }]),
      rayon('analyse', 'Analyse', [{ niveau: 1, titre: 'Aires', sujet: 'sous une courbe', module: 'MATH-201' }])] },
    { id: 'ailleurs', domaine: 'finance', titre: 'Ailleurs', phrase: 'p', rayons: [rayon('comptes', 'Comptes', [{ niveau: 1, titre: 'Bilan', sujet: 'actif', module: 'FIN-102' }])] },
  ] };

  it('opens what is written, and says the rest is planned, a sheet without a chapter included', () => {
    const [algebre, analyse] = rangees(WITH, WITH.salles![0]!);
    expect(algebre!.prets.map((one) => one.id)).toEqual(['MATH-101']);
    expect(algebre!.attendus.map((one) => one.titre)).toEqual(['Groupes']);
    expect(analyse!.prets).toEqual([]);
    expect(analyse!.attendus.map((one) => one.module)).toEqual(['MATH-201']);
  });

  it('knows the neighbours of a shelf, inside its subject only', () => {
    expect(rayonDe(WITH, 'maths', 'analyse')).toMatchObject({ salle: { id: 'calcul' }, avant: { id: 'algebre' }, apres: null });
    expect(rayonDe(WITH, 'maths', 'comptes')).toBeNull();
    expect(rayonDuModule(WITH, WITH.modules[0]!)?.id).toBe('algebre');
    expect(rayonDuModule(WITH, WITH.modules[2]!)).toBeNull();
  });

  it('finds a shelf by a planned course, and does without rooms', () => {
    expect(search(entriesOf(WITH, null), 'symétries')[0]).toMatchObject({ kind: 'rayon', id: 'algebre', href: '/cours/matiere/maths/algebre', ready: true });
    expect(sallesDe(MANIFEST, 'maths')).toEqual([]);
    expect(entriesOf(MANIFEST, null).some((entry) => entry.kind === 'rayon')).toBe(false);
  });
});
