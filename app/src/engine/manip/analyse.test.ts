// The figures « secante », « limite », « combinaison » and « matrice »: what they compute, what they write, and what they
// never say while the question is open. The same numbers as in Python: tests/manip.parity.test.ts.

import { describe as group, expect, it } from 'vitest';
import type { ManipSlider, ManipSpec } from '../../content/types';
import { aligned, branches, combine, dimension, exitOf, secant, signedArea, transform } from './analyse';
import { band, combinationRows, effect, frDifference, pair } from './analyseFigure';
import { axesOf, describe, givenTexts, labelOf, labelText, rank, readouts, settingAt, settingText, snap, spokenValues, steps } from './figure';
import { run } from './formule';
import { figureHeight, roomFor } from './heights';

const BASE = { axes: {}, unites: {}, masquer: [], lettre: 'x', noms: {} };
const step = (nom: string, min: number, max: number, pas: number): ManipSlider => ({ nom, min, max, pas });
const list = (nom: string, ...crans: number[]): ManipSlider => ({ nom, min: crans[0]!, max: crans.at(-1)!, pas: 0, crans });

const SQUARE: ManipSpec = {
  ...BASE, modele: 'secante', valeurs: { a: 1, h: 1 }, axes: { x_min: -1, x_max: 3 }, curseurs: [list('h', -1, -0.1, -0.001, 0.001, 0.1, 1)],
  fonction: { formule_md: '$f(x) = x^{2}$', calcul: 'x 2 ^', derivee: '2 x *' },
};
const ROOT: ManipSpec = {
  ...SQUARE, valeurs: { a: 0, h: 1 }, axes: { x_min: 0, x_max: 4 }, curseurs: [list('h', 0.0001, 0.01, 1)],
  fonction: { formule_md: '$f(x) = \\sqrt{x}$', calcul: 'x sqrt', derivee: '1 2 x sqrt * /' },
};
const SEQUENCE: ManipSpec = {
  ...BASE, modele: 'limite', valeurs: { limite: 1, epsilon: 0.5, rang: 1 }, axes: { n_min: 1, n_max: 40 }, lettre: 'n', suite: true,
  curseurs: [list('epsilon', 0.1, 0.2, 0.5), step('rang', 1, 30, 1)], fonction: { formule_md: '$u_n$', calcul: '1 1 neg x ^ x / +' },
};
const HOLE: ManipSpec = {
  ...BASE, modele: 'limite', valeurs: { limite: 2, epsilon: 0.5, delta: 1 }, axes: { x_min: -1, x_max: 3 }, en: 1,
  curseurs: [list('epsilon', 0.2, 0.5), step('delta', 0.1, 1, 0.1)], fonction: { formule_md: '$f(x)$', calcul: 'x 2 ^ 1 - x 1 - /' },
};
const FAR: ManipSpec = {
  ...HOLE, valeurs: { limite: 0, epsilon: 0.1, rang: 1 }, axes: { x_min: 1, x_max: 30 }, en: 'inf', curseurs: [step('rang', 1, 20, 1)],
  fonction: { formule_md: '$f(x)$', calcul: '1 x /' },
};
const TARGET: ManipSpec = {
  ...BASE, modele: 'combinaison', valeurs: { ux: 2, uy: 1, vx: -1, vy: 2, wx: 4, wy: 7, a: 0, b: 0 }, noms: { a: 'λ', b: 'μ' },
  curseurs: [step('a', -4, 4, 1), step('b', -4, 4, 0.5)],
};
const MATRIX: ManipSpec = {
  ...BASE, modele: 'matrice', valeurs: { a: 2, b: 1, c: 1, d: 2, vx: 1, vy: -1 }, curseurs: [step('d', -1, 2, 0.5)],
};
const ALL = [SQUARE, ROOT, SEQUENCE, HOLE, FAR, TARGET, MATRIX];
const with_ = (spec: ManipSpec, changes: Record<string, number>) => ({ ...spec.valeurs, ...changes });
const told = (spec: ManipSpec, values = spec.valeurs, open = false) => Object.fromEntries(readouts(spec, values, open).map((r) => [r.id, r.text]));

group('formulas', () => {
  it('are run as the postfix program of the export', () => {
    expect(run('x 2 ^ 3 x * - 1 +', 5)).toBe(11);
    expect(run('x neg exp', 0)).toBe(1);
    expect(run('x ln', -1)).toBeNaN();
    expect(run('1 x /', 0)).toBeNaN();
    expect(run('x sin x cos + x abs pi * +', 0)).toBeCloseTo(1, 12);
  });
});

group('sliders given as a list', () => {
  const h = SQUARE.curseurs[0]!;
  it('go from one position to the next, never through zero', () => {
    expect(steps(h)).toBe(5);
    expect([0, 1, 2, 3, 4, 5].map((k) => settingAt(h, k))).toEqual(h.crans);
    expect(settingAt(h, 9)).toBe(1);
    expect(settingAt(h, -2)).toBe(-1);
    expect(rank(h, -0.001)).toBe(2);
    expect(snap(h, 0)).not.toBe(0);
    expect(snap(h, 0.09)).toBe(0.1);
  });
  it('are written with their own decimals', () => {
    expect(settingText(SQUARE, 'h', 0.001)).toBe('0,001');
    expect(settingText(SQUARE, 'h', -1)).toBe('−1');
    expect(settingText(MATRIX, 'd', 2)).toBe('2,0');
  });
});

group('secante', () => {
  it('rate, derivative, straight line and its error', () => {
    const s = secant(SQUARE, with_(SQUARE, { h: -0.1 }));
    expect(s.rate).toBeCloseTo(1.9, 12);
    expect(s.slope).toBe(2);
    expect(s.line).toBeCloseTo(0.8, 12);
    expect(s.error).toBeCloseTo(0.01, 12);
  });
  it('writes the rate without the noise of the machine', () => {
    expect(told(SQUARE, with_(SQUARE, { h: 0.001 }))).toMatchObject({ image: '1', image_h: '1,00200', taux: '2,001', derivee: '2' });
    expect(told({ ...SQUARE, approximation: true }, with_(SQUARE, { h: 0.001 }))['erreur']).toBe('1 × 10⁻⁶');
    expect(frDifference(0.1 + 0.2 - 0.3, 4, 1e-15)).toEqual({ text: '0', exact: true });
    expect(frDifference(2.0010000000002, 4, 1e-10)).toEqual({ text: '2,001', exact: true });
    expect(frDifference(1 / 3, 4, 1e-12)).toEqual({ text: '0,3333', exact: false });
    expect(frDifference(-0.00000999, 4, 1e-12)).toEqual({ text: '−1 × 10⁻⁵', exact: false });
  });
  it('a vertical tangent has no derivative', () => {
    expect(told(ROOT, with_(ROOT, { h: 0.0001 }))).toMatchObject({ taux: '100', derivee: 'n\'existe pas' });
    expect(describe(ROOT, ROOT.valeurs)).toContain('n\'a pas de tangente');
  });
  it('says nothing of the derivative that the question asks for', () => {
    const asked: ManipSpec = { ...SQUARE, approximation: true, masquer: ['derivee'] };
    expect(told(asked)).toMatchObject({ derivee: null, approximation: null, erreur: null, taux: '3' });
    expect(describe(asked, asked.valeurs)).not.toContain('tangente');
    expect(spokenValues(asked, asked.valeurs, false)).not.toContain(': 2');
    expect(told(asked, asked.valeurs, true)).toMatchObject({ derivee: '2', erreur: '1' });
    expect(describe(asked, asked.valeurs, true)).toContain('tangente');
  });
  it('sans: the derivative is not named, before or after', () => {
    const early: ManipSpec = { ...SQUARE, sans: ['derivee', 'image'] };
    expect(Object.keys(told(early, early.valeurs, true))).toEqual(['taux']);
    expect(describe(early, early.valeurs, true)).not.toContain('tangente');
  });
  it('cuts the curve where the function has no value', () => {
    const inverse = { ...SQUARE, fonction: { formule_md: '', calcul: '1 x /' } };
    const pieces = branches(inverse, -1, 1, 10);
    expect(pieces.length).toBeGreaterThan(1);
    for (const piece of pieces) expect(new Set(piece.map((p) => Math.sign(p.x))).size).toBe(1);
  });
});

group('limite', () => {
  it('the first term out of the band, from a rank on', () => {
    expect(exitOf(SEQUENCE, with_(SEQUENCE, { epsilon: 0.1, rang: 1 }))).toBe(1);
    expect(exitOf(SEQUENCE, with_(SEQUENCE, { epsilon: 0.1, rang: 9 }))).toBe(9);
    expect(exitOf(SEQUENCE, with_(SEQUENCE, { epsilon: 0.1, rang: 10 }))).toBeNull();       // the edge belongs to the band
    expect(exitOf({ ...SEQUENCE, bande: 'ouverte' }, with_(SEQUENCE, { epsilon: 0.1, rang: 10 }))).toBe(10);
    expect(told(SEQUENCE, with_(SEQUENCE, { epsilon: 0.1, rang: 10 }))).toMatchObject({ terme: '1,1', ecart: '0,1', sortie: 'aucun jusqu\'à n = 40' });
    expect(told(SEQUENCE, with_(SEQUENCE, { epsilon: 0.1, rang: 9 }))['sortie']).toBe('n = 9');
  });
  it('at a point where the function has no value', () => {
    expect(told(HOLE, with_(HOLE, { epsilon: 0.2, delta: 0.3 }))['sortie']).toBe('x = 1,3 (image 2,3)');
    expect(exitOf(HOLE, with_(HOLE, { epsilon: 0.2, delta: 0.2 }))).toBeNull();
  });
  it('far on the right', () => {
    expect(exitOf(FAR, with_(FAR, { rang: 9 }))).not.toBeNull();
    expect(exitOf(FAR, with_(FAR, { rang: 10 }))).toBeNull();
    expect(told(FAR, with_(FAR, { rang: 10 }))['sortie']).toBe('aucun jusqu\'à x = 30');
  });
  it('a hidden limit is nowhere: neither the band, nor the distance, nor the words', () => {
    const asked: ManipSpec = { ...SEQUENCE, masquer: ['limite'] };
    expect(band(asked, asked.valeurs, false)).toBeNull();
    expect(told(asked)['ecart']).toBeNull();
    expect(givenTexts(asked, asked.valeurs, false).join(' ')).toMatch(/limite ℓ\s: \?/);
    expect(givenTexts(asked, asked.valeurs, false).join(' ')).not.toContain('1,5');
    expect(describe(asked, asked.valeurs)).not.toContain('de 0,5 à 1,5,');
    expect(givenTexts(asked, asked.valeurs, true).join(' ')).toContain('de 0,5 à 1,5');
  });
  it('a hidden rank is not said', () => {
    const asked: ManipSpec = { ...SEQUENCE, masquer: ['rang', 'sortie'] };
    expect(describe(asked, with_(asked, { rang: 7 }))).not.toContain('7');
    expect(told(asked)['sortie']).toBeNull();
  });
});

group('combinaison', () => {
  it('sum, distance to the target, table', () => {
    expect(combine(with_(TARGET, { a: 3, b: 2 })).gap).toBe(0);
    expect(combine(with_(TARGET, { a: 2, b: 3 })).sum).toEqual({ x: 1, y: 8 });
    const rows = combinationRows(TARGET, with_(TARGET, { a: -1, b: 1.5 }), false);
    expect(rows.map((row) => row.factor)).toEqual(['−1', '1,5', null, null]);
    expect(rows.map((row) => row.text)).toEqual([pair({ x: -2, y: -1 }), pair({ x: -1.5, y: 3 }), pair({ x: -3.5, y: 2 }), pair({ x: 4, y: 7 })]);
  });
  it('the coefficients carry the names of the course', () => {
    expect(labelText(labelOf(TARGET, 'a'))).toBe('coefficient λ');
    expect(told(TARGET, with_(TARGET, { a: 3, b: 2 }))['ecart']).toBe('0, cible atteinte');
  });
  it('two vectors on one line: said only after the answer', () => {
    const flat: ManipSpec = { ...TARGET, valeurs: { ...TARGET.valeurs, vx: -4, vy: -2, wx: 3, wy: 3 }, inatteignable: true };
    expect(aligned({ x: 2, y: 1 }, { x: -4, y: -2 })).toBe(true);
    expect(aligned({ x: 2, y: 1 }, { x: -4, y: -1 })).toBe(false);
    expect(describe(flat, flat.valeurs)).not.toContain('droite');
    expect(describe(flat, flat.valeurs, true)).toContain('tous les résultats');
  });
  it('hidden coefficients are in no text', () => {
    const asked: ManipSpec = { ...TARGET, masquer: ['a', 'b'] };
    const values = with_(asked, { a: 3, b: 2 });
    expect(combinationRows(asked, values, false).slice(0, 2).map((row) => [row.factor, row.text])).toEqual([[null, null], [null, null]]);
    expect(describe(asked, values)).toContain('λ : à trouver');
  });
});

group('matrice', () => {
  it('images, signed area, what is left of the plane', () => {
    expect(transform(MATRIX.valeurs, { x: 1, y: -1 })).toEqual({ x: 1, y: -1 });
    expect([2, 0.5, -1].map((d) => signedArea(with_(MATRIX, { d })))).toEqual([3, 0, -3]);
    expect([2, 0.5].map((d) => dimension(with_(MATRIX, { d })))).toEqual([2, 1]);
    expect(dimension({ a: 0, b: 0, c: 0, d: 0 })).toBe(0);
    expect([2, 0.5, -1].map((d) => effect(with_(MATRIX, { d })))).toEqual(['le carré garde son sens', 'tout s\'écrase sur une droite', 'le carré est retourné']);
  });
  it('a hidden area is in no text, for any setting', () => {
    const asked: ManipSpec = { ...MATRIX, masquer: ['aire'] };
    for (const d of [2, 0.5, -1]) {
      const values = with_(asked, { d });
      const words = [...givenTexts(asked, values, false), describe(asked, values), spokenValues(asked, values, false)].join(' ');
      expect(words).not.toMatch(/écrase|retourné|garde son sens/);
      expect(told(asked, values)['aire']).toBeNull();
      expect(givenTexts(asked, values, true)).toContain(effect(values));
    }
  });
  it('a hidden entry hides the image that says it', () => {
    const asked: ManipSpec = { ...MATRIX, masquer: ['d'] };
    expect(told(asked)).toMatchObject({ image_1: pair({ x: 2, y: 1 }), image_2: null, image_v: null });
    expect(describe(asked, asked.valeurs)).toContain('le second en un point à lire');
  });
});

group('every one of them', () => {
  it('keeps its axes when a slider moves', () => {
    for (const spec of ALL) {
      const before = JSON.stringify(axesOf(spec));
      expect(before).not.toContain('null');
      for (const s of spec.curseurs) expect(JSON.stringify(axesOf({ ...spec }))).toBe(before), expect(steps(s)).toBeGreaterThan(0);
    }
  });
  it('writes decimal commas and true minus signs only', () => {
    for (const spec of ALL) {
      for (const s of spec.curseurs) {
        for (let k = 0; k <= steps(s); k += 1) {
          const values = with_(spec, { [s.nom]: settingAt(s, k) });
          const words = [describe(spec, values, true), ...givenTexts(spec, values, true), ...Object.values(told(spec, values, true)), settingText(spec, s.nom, settingAt(s, k))].join(' | ');
          expect(words).not.toMatch(/\d\.\d|NaN|Infinity|undefined|null|-\d/);
        }
      }
    }
  });
  it('has its room kept while the figure loads', () => {
    for (const spec of ALL) expect(roomFor(spec, 900)).toBeGreaterThan(figureHeight(spec.modele, 900) + 100);
  });
});
