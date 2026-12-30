import { describe, expect, it } from 'vitest';
import type { ManipSpec } from '../../content/types';
import { attemptOn, type Tried } from './attempt';
import { axesOf } from './figure';

const BASE = { modele: 'fonction' as const, unites: {}, lettre: 'x', noms: {}, curseurs: [{ nom: 'x', min: 0, max: 30, pas: 1 }], axes: { x_min: 0, x_max: 30 } };
const CAPITAL: ManipSpec = { ...BASE, famille: 'exponentielle', valeurs: { u0: 1000, taux: 0.05, x: 0, niveau: 2000 }, unites: { x: 'ans', y: '€' }, masquer: ['antecedent'] };
const PARABOLA: ManipSpec = { ...BASE, famille: 'trinome', valeurs: { a: -1, b: 6, c: -5, x: 0 }, axes: { x_min: 0, x_max: 8 }, curseurs: [{ nom: 'x', min: 0, max: 8, pas: 0.5 }], masquer: ['sommet'] };
const OFFERS: ManipSpec = { ...BASE, famille: 'affine', valeurs: { m: 2, p: 0, x: 0 }, masquer: [], compare: { famille: 'affine', valeurs: { m: 0, p: 20 } } };
const tried = (given: string, right: string, more: Partial<Tried> = {}): Tried[] => [{ given, right, tolerance: '0', unite: null, ...more }];
const on = (spec: ManipSpec, list: Tried[], values = spec.valeurs) => attemptOn(spec, values, axesOf(spec), list);
const plain = (text: string | undefined) => text?.replace(/[\u00a0\u202f]/g, ' ');

describe('a wrong answer put back on the curve', () => {
  it('says what the curve is worth there and what was wanted, a whole number of years being the next one', () => {
    const it10 = on(CAPITAL, tried('10', '15', { unite: 'ans' }));
    expect(it10).toMatchObject({ x: 10, goal: 2000, inside: true });
    expect(plain(it10?.text)).toBe('Avec ta réponse, 10 ans, la courbe est à environ 1628,89 €. Tu cherches 2000 €.');
  });

  it('at a summit, only says which way the curve goes', () => {
    expect(on(PARABOLA, tried('6', '3'))?.text).toBe('Avec ta réponse, 6, la courbe redescend déjà.');
    expect(on(PARABOLA, tried('1,5', '3'))?.text).toBe('Avec ta réponse, 1,5, la courbe monte encore.');
    expect(on({ ...PARABOLA, valeurs: { a: 1, b: -6, c: 9, x: 0 } }, tried('6', '3'))?.text).toBe('Avec ta réponse, 6, la courbe remonte déjà.');
  });

  it('two curves: their two heights', () => {
    expect(plain(on(OFFERS, tried('5', '10'))?.text)).toBe('Avec ta réponse, 5, les courbes sont à 10 et 20 : elles ne se croisent pas là.');
  });

  it('the other zero of the curve is not called wrong', () => {
    const zeros = { ...PARABOLA, masquer: ['racines'] };
    expect(on(zeros, tried('1', '5'))?.text).toBe('Avec ta réponse, 1, la courbe est bien à 0. Relis quelle valeur est demandée.');
  });

  it('out of the drawing, it says so', () => {
    expect(plain(on(CAPITAL, tried('80', '15', { unite: 'ans' }))?.text)).toBe('Ta réponse, 80 ans, sort du dessin, qui va de 0 à 30 ans.');
  });

  it('draws nothing when the answer is not an x of this curve', () => {
    expect(on(CAPITAL, tried('10', '1628.89'))).toBeNull();                                          // a height
    expect(on(CAPITAL, tried('10', '15', { unite: '€' }))).toBeNull();                               // another unit
    expect(on(CAPITAL, tried('dix', '15'))).toBeNull();
    expect(on(CAPITAL, tried('10', '15'), { ...CAPITAL.valeurs, niveau: 1500 })).toBeNull();         // the student moved the level
    expect(on({ ...CAPITAL, masquer: ['antecedent', 'image'] }, tried('10', '15'))).toBeNull();      // the height is asked elsewhere
    expect(on({ ...OFFERS, curseurs: [{ nom: 'm', min: 0, max: 5, pas: 1 }] }, tried('5', '10'))).toBeNull();   // the slope is asked
    expect(on(CAPITAL, [])).toBeNull();
  });
});
