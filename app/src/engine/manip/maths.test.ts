import { describe as group, expect, it } from 'vitest';
import type { ManipFamily, ManipSpec } from '../../content/types';
import { axesOf, describe, givenTexts, isMaths, labelOf, labelText, readouts, runner, settingText, spokenValues } from './figure';
import { figureHeight, LOW_SCREEN, roomFor } from './heights';
import { binomial, breaks, counted, deviation, discriminant, drawn, image, lawOf, limit, mean, sample, solve, summit, tail, totals, type Fn } from './maths';
import { drawnTo, formula, formulas, marks, otherCurve } from './mathsFigure';
import { logAxis, share, ticks, tickText } from './scale';

const curve = (famille: ManipFamily, valeurs: Record<string, number>, type?: 'call' | 'put'): Fn => ({ famille, valeurs, ...(type ? { type } : {}) });
const BASE = { axes: { x_min: 0, x_max: 40 }, unites: { x: '', y: '' }, masquer: [], lettre: 'x', noms: {} };
const LINE: ManipSpec = {
  ...BASE, modele: 'fonction', famille: 'affine', valeurs: { m: -2, p: 50, x: 0 }, unites: { x: '€', y: '€' },
  curseurs: [{ nom: 'm', min: -5, max: 5, pas: 1 }, { nom: 'x', min: 0, max: 40, pas: 1 }],
};
const PARABOLA: ManipSpec = {
  ...BASE, modele: 'fonction', famille: 'trinome', valeurs: { a: -1, b: 6, c: -5, x: 0 }, axes: { x_min: 0, x_max: 8 },
  curseurs: [{ nom: 'x', min: 0, max: 8, pas: 0.5 }],
};
const CAPITAL: ManipSpec = {
  ...BASE, modele: 'fonction', famille: 'exponentielle', valeurs: { u0: 1000, taux: 0.05, x: 0, niveau: 2000 }, axes: { x_min: 0, x_max: 30 },
  unites: { x: 'ans', y: '€' }, lettre: 'n', noms: { a: 'composés', b: 'simples', y: 'capital' },
  curseurs: [{ nom: 'x', min: 0, max: 30, pas: 1 }], compare: { famille: 'affine', valeurs: { m: 50, p: 1000 } },
};
const CALL: ManipSpec = {
  ...BASE, modele: 'fonction', famille: 'option', type: 'call', valeurs: { k: 100, prime: 8 }, axes: { x_min: 60, x_max: 150 }, unites: { x: '€', y: '€' },
  curseurs: [{ nom: 'prime', min: 2, max: 20, pas: 2 }],
};
const RISK: ManipSpec = {
  ...BASE, modele: 'loi', famille: 'binomiale', valeurs: { n: 100, p: 0.05, seuil: 5 }, axes: {}, unites: {}, cote: 'droite',
  curseurs: [{ nom: 'seuil', min: 0, max: 16, pas: 1 }],
};
const BET: ManipSpec = {
  ...BASE, modele: 'loi', famille: 'finie', valeurs: { mise: 0 }, axes: {}, unites: { x: '€' },
  issues: [{ valeur: -10, proba: 0.5 }, { valeur: 0, proba: 0.2 }, { valeur: 25, proba: 0.3 }], curseurs: [{ nom: 'mise', min: 0, max: 5, pas: 0.5 }],
};
const COIN: ManipSpec = {
  ...BASE, modele: 'frequence', famille: 'piece', valeurs: { n: 0 }, axes: {}, unites: {}, curseurs: [{ nom: 'n', min: 0, max: 10, pas: 2 }],
  issues: [{ nom: 'pile', valeur: 1, proba: 0.5, favorable: true }, { nom: 'face', valeur: 0, proba: 0.5, favorable: false }], tirages: '0110100011',
};
const WHEEL: ManipSpec = {
  ...COIN, famille: 'pari', unites: { x: '€' }, tirages: '0000100000',
  issues: [{ nom: '-1', valeur: -1, proba: 36 / 37, favorable: true }, { nom: '35', valeur: 35, proba: 1 / 37, favorable: true }],
};

group('functions', () => {
  it('images', () => {
    expect(image(curve('affine', { m: -2, p: 50 }), 25)).toBe(0);
    expect(image(curve('trinome', { a: 1, b: -4, c: 3 }), 0.5)).toBe(1.25);
    expect(image(curve('exponentielle', { u0: 1000, taux: 0.05 }), 2)).toBeCloseTo(1102.5, 9);
    expect(image(curve('logarithme', { base: 2 }), 32)).toBeCloseTo(5, 12);
    expect(image(curve('logarithme', { k: 3 }), Math.E)).toBeCloseTo(3, 12);
    expect(image(curve('logarithme', { k: 3 }), 0)).toBeNaN();
    expect(image(curve('cout', { a: 80000, b: 2 }), 200)).toBe(800);
    expect(image(curve('cout', { a: 80000, b: 2 }), 0)).toBeNaN();
    expect([90, 100, 120].map((x) => image(curve('option', { k: 100, prime: 8 }), x))).toEqual([-8, -8, 12]);
    expect([80, 100, 120].map((x) => image(curve('option', { k: 100, prime: 6 }, 'put'), x))).toEqual([14, -6, -6]);
  });
  it('where a curve meets a level', () => {
    expect(solve(curve('affine', { m: -2, p: 50 }), 0)).toEqual([25]);
    expect(solve(curve('affine', { m: 0, p: 3 }), 0)).toEqual([]);
    expect(solve(curve('affine', { m: 0, p: 3 }), 3)).toBe('infinite');
    expect(solve(curve('trinome', { a: -1, b: 6, c: -5 }), 0)).toEqual([1, 5]);
    expect(solve(curve('trinome', { a: 1, b: -2, c: 1 }), 0)).toEqual([1]);
    expect(solve(curve('trinome', { a: 1, b: 0, c: 1 }), 0)).toEqual([]);
    expect(solve(curve('trinome', { a: 0, b: 2, c: -8 }), 0)).toEqual([4]);
    expect(discriminant(curve('trinome', { a: 0.1, b: 0.2, c: 0.1 }))).toBe(0);         // not 1e-17
    expect((solve(curve('exponentielle', { u0: 1000, taux: 0.05 }), 2000) as number[])[0]).toBeCloseTo(14.2067, 4);
    expect(solve(curve('exponentielle', { u0: 1000, taux: 0 }), 1000)).toBe('infinite');
    expect(solve(curve('exponentielle', { u0: 1000, taux: 0.05 }), -3)).toEqual([]);
    expect(solve(curve('logarithme', { base: 2 }), 5)).toEqual([32]);
    expect(solve(curve('cout', { a: 80000, b: 2 }), 1000)).toEqual([100, 400]);
    expect(solve(curve('cout', { a: 80000, b: 2 }), 800)).toEqual([200]);
    expect(solve(curve('cout', { a: 80000, b: 2 }), 700)).toEqual([]);
    expect(solve(curve('option', { k: 100, prime: 8 }), 0)).toEqual([108]);
    expect(solve(curve('option', { k: 100, prime: 6 }, 'put'), 0)).toEqual([94]);
    expect(solve(curve('option', { k: 100, prime: 0 }), 0)).toBe('infinite');
    expect(solve(curve('option', { k: 5, prime: 8 }, 'put'), 0)).toEqual([]);          // a price is never negative
  });
  it('the summit of a parabola, and the strike of an option, are always among the points drawn', () => {
    const f = curve('trinome', { a: -1, b: 6, c: -5 });
    expect(summit(f)).toEqual({ x: 3, y: 4 });
    expect(summit(curve('trinome', { a: 0, b: 6, c: 0 }))).toBeNull();
    expect(sample(f, 0, 8, 7).some((p) => p.x === 3 && p.y === 4)).toBe(true);
    const call = curve('option', { k: 100, prime: 8 });
    expect(breaks(call)).toEqual([100]);
    expect(sample(call, 60, 150)).toEqual([{ x: 60, y: -8 }, { x: 100, y: -8 }, { x: 150, y: 42 }]);
    expect(sample(call, 60, 80)).toEqual([{ x: 60, y: -8 }, { x: 80, y: -8 }]);
    expect(sample(curve('logarithme', { k: 1 }), 0, 1).every((p) => Number.isFinite(p.y))).toBe(true);
  });
});

group('laws and draws', () => {
  it('binomial law', () => {
    const law = binomial(4, 0.5);
    expect(law.map((c) => c.p)).toEqual([1, 4, 6, 4, 1].map((k) => k / 16));
    for (const [n, p] of [[100, 0.05], [100, 0.999], [1, 0.5], [37, 0.01]] as const) {
      const all = binomial(n, p);
      expect(all.length).toBe(n + 1);
      expect(all.reduce((sum, c) => sum + c.p, 0)).toBeCloseTo(1, 12);
      expect(mean(all)).toBeCloseTo(n * p, 9);
      expect(deviation(all)).toBeCloseTo(Math.sqrt(n * p * (1 - p)), 9);
    }
    expect(binomial(3, 0).map((c) => c.p)).toEqual([1, 0, 0, 0]);
    expect(binomial(3, 1).map((c) => c.p)).toEqual([0, 0, 0, 1]);
  });
  it('tails: the threshold is counted on both sides', () => {
    const law = binomial(100, 0.05);
    expect(tail(law, 10, 'droite')).toBeCloseTo(0.028188, 6);
    expect(tail(law, 10, 'droite') + tail(law, 10, 'gauche') - tail(law, 10, 'egal')).toBeCloseTo(1, 10);
    expect(counted(0.1 + 0.2, 0.3, 'egal')).toBe(true);
  });
  it('a stake moves the values, not the spread', () => {
    const fair = lawOf(BET, { mise: 2.5 });
    expect(fair.map((c) => c.x)).toEqual([-12.5, -2.5, 22.5]);
    expect([mean(lawOf(BET, { mise: 0 })), mean(fair)]).toEqual([2.5, 0]);
    expect(deviation(fair)).toBeCloseTo(deviation(lawOf(BET, { mise: 0 })), 12);
  });
  it('running totals of the draws of the card', () => {
    expect(totals(COIN)).toEqual([0, 1, 1, 1, 2, 2, 3, 4, 5, 5, 5]);
    expect(totals(WHEEL).slice(0, 6)).toEqual([0, -1, -2, -3, -4, 31]);
    expect(drawn(COIN, 3).map((issue) => issue.nom)).toEqual(['pile', 'face', 'face']);
    expect([limit(COIN), limit(WHEEL)]).toEqual([0.5, expect.closeTo(-1 / 37, 12)]);
  });
});

group('axes', () => {
  it('hold every setting, and never move', () => {
    expect(axesOf(LINE).y).toMatchObject({ min: -200, max: 300 });
    expect(axesOf({ ...LINE, axes: { ...LINE.axes, y_min: -50, y_max: 60 } }).y).toMatchObject({ min: -50, max: 60 });
    expect(axesOf(CALL).y).toMatchObject({ min: -20, max: 60 });
    const law = axesOf(RISK);
    expect(law.x.min).toBe(0);
    expect(law.x.max).toBe(16);                                                         // not 100: no bar there
    expect(axesOf(BET).x).toMatchObject({ min: -20, max: 30 });
    expect(axesOf({ ...RISK, axes: { y_max: 0.1 } }).y.max).toBe(0.1);
    expect(axesOf(COIN).x).toMatchObject({ min: 0, max: 10 });
  });
  it('a bar far taller than those of the opening is cut, the axis stays readable', () => {
    const wide = { ...RISK, valeurs: { n: 10, p: 0.5, seuil: 5 }, curseurs: [{ nom: 'p', min: 0, max: 1, pas: 0.1 }] };
    expect(axesOf(wide).y.max).toBe(0.6);                                                // 2 × 0,246, on a tick
    expect(axesOf({ ...wide, axes: { y_max: 1 } }).y.max).toBe(1);
  });
  it('ticks of ten million and more are short', () => {
    const axis = logAxis(100, 1e10);
    expect([100, 1e6, 2e7, 1e10].map((v) => tickText(axis, v))).toEqual(['100', '1\u202fM', '20\u202fM', '10\u202fMd']);
    expect(tickText(logAxis(1000, 1e6), 1e6)).toBe('1\u202f000\u202f000');
  });
  it('logarithmic: the same distance for the same ratio', () => {
    const axis = logAxis(1000, 93050);
    expect([axis.min, axis.max]).toEqual([1000, 100000]);
    expect(share(axis, 10000)).toBeCloseTo(0.5, 12);
    expect(ticks(axis)).toEqual([1000, 3000, 10000, 30000, 100000]);
    expect(ticks(logAxis(1, 8))).toEqual([1, 2, 5, 10]);
    expect(ticks(logAxis(1, 1e8))).toHaveLength(5);
    expect(axesOf({ ...CAPITAL, echelle: 'log' }).y).toMatchObject({ min: 1000, max: 5000, log: true });
  });
});

group('what the student reads', () => {
  const text = (spec: ManipSpec, values: Record<string, number>, id: string, open = false) => readouts(spec, { ...spec.valeurs, ...values }, open).find((r) => r.id === id)?.text;
  const say = (f: Fn, hidden: string[] = [], letter = 'x') => { const { text: t, sup } = formula(f, letter, 'f', (name) => hidden.includes(name)); return t + (sup ? `^${sup}` : ''); };
  it('the expression of the curve, with its settings', () => {
    expect(say(curve('affine', { m: -2, p: 50 }))).toBe('f(x) = −2x + 50');
    expect(say(curve('affine', { m: 1, p: 0 }))).toBe('f(x) = x');
    expect(say(curve('affine', { m: 0, p: 0 }))).toBe('f(x) = 0');
    expect(say(curve('affine', { m: 0, p: -3 }))).toBe('f(x) = −3');
    expect(say(curve('affine', { m: 2, p: 1 }), ['m'])).toBe('f(x) = ?x + 1');
    expect(say(curve('trinome', { a: -1, b: 1, c: -5 }))).toBe('f(x) = −x² + x − 5');
    expect(say(curve('trinome', { a: 0, b: -1.5, c: 0 }))).toBe('f(x) = −1,5x');
    expect(say(curve('exponentielle', { u0: 1000, taux: -0.02 }), [], 'n')).toBe('f(n) = 1000 × 0,98^n');
    expect(say(curve('exponentielle', { u0: 1000, taux: 0.05 }), ['taux'])).toBe('f(x) = 1000 × ?^x');
    expect(say(curve('logarithme', { k: 1 }))).toBe('f(x) = ln(x)');
    expect(say(curve('logarithme', { k: -3 }))).toBe('f(x) = −3\u202fln(x)');
    expect(say(curve('logarithme', { base: 10 }))).toBe('f(x) = log(x)');
    expect(say(curve('cout', { a: 800, b: 2 }))).toBe('f(x) = 800 / x + 2x');
    expect(say(curve('logarithme', { base: 2 }))).toBe('f(x) = ln(x) / ln(2)');
    expect(say(curve('option', { k: 100, prime: 8 }))).toBe('f(x) = max(x − 100\u202f; 0) − 8');
    expect(say(curve('option', { k: 100, prime: 0 }, 'put'))).toBe('f(x) = max(100 − x\u202f; 0)');
    expect(formulas(CAPITAL, CAPITAL.valeurs, false)).toHaveLength(2);
    expect(formulas(RISK, RISK.valeurs, false)).toEqual([]);
  });
  it('the curve stops at the x shown, unless the author draws it all or the question is answered', () => {
    expect(drawnTo(LINE, { ...LINE.valeurs, x: 12 }, false)).toBe(12);
    expect(drawnTo(LINE, { ...LINE.valeurs, x: 12 }, true)).toBe(40);
    expect(drawnTo({ ...LINE, trace: 'complet' }, LINE.valeurs, false)).toBe(40);
    expect(drawnTo(CALL, CALL.valeurs, false)).toBe(150);
  });
  it('a point of the curve not drawn yet is neither marked nor written', () => {
    expect(text(LINE, { x: 10 }, 'racines')).toBeNull();
    expect(text(LINE, { x: 25 }, 'racines')).toBe('25\u00a0€');
    expect(text(PARABOLA, { x: 2 }, 'racines')).toBeNull();
    expect(text(PARABOLA, { x: 2 }, 'sommet')).toBeNull();
    expect(text(PARABOLA, { x: 6 }, 'racines')).toBe('1 et 5');
    expect(text(PARABOLA, { x: 6 }, 'sommet')).toBe('(3\u202f; 4)');
    expect(marks(PARABOLA, { ...PARABOLA.valeurs, x: 2 }, false)).toEqual([]);
    expect(marks(PARABOLA, { ...PARABOLA.valeurs, x: 6 }, false).map((m) => m.id)).toEqual(['racines', 'racines', 'sommet']);
    expect(text(CAPITAL, { x: 14 }, 'antecedent')).toBeNull();
    expect(text(CAPITAL, { x: 15 }, 'antecedent')).toBe('14,21\u00a0ans');
  });
  it('a hidden value is nowhere: figure, words, marks', () => {
    for (const [spec, values, name, secret] of [
      [LINE, { x: 30 }, 'racines', /25/], [PARABOLA, { x: 8 }, 'sommet', /\(3/], [CAPITAL, { x: 20 }, 'antecedent', /14,2/],
      [CALL, { prime: 8 }, 'seuil', /108/], [LINE, { x: 10 }, 'm', /−2x/], [RISK, { seuil: 10 }, 'cumul', /0,028/], [RISK, {}, 'esperance', /espérance : 5/],
      [BET, {}, 'esperance', /2,5/], [COIN, { n: 10 }, 'effectif', /5\u00a0fois/], [WHEEL, { n: 10 }, 'esperance', /0,027/], [RISK, { seuil: 9 }, 'seuil', /≥ 9/],
    ] as [ManipSpec, Record<string, number>, string, RegExp][]) {
      const all = (hidden: ManipSpec, open: boolean) => {
        const now = { ...spec.valeurs, ...values };
        return [describe(hidden, now, open), spokenValues(hidden, now, open), ...givenTexts(hidden, now, open), ...formulas(hidden, now, open).map((f) => f.text),
          ...(spec.modele === 'fonction' ? marks(hidden, now, open).map((m) => `(${m.at.x}; ${m.at.y})`) : [])].join(' | ');
      };
      const hidden = { ...spec, masquer: [name] };
      expect(all(hidden, false), name).not.toMatch(secret);
      expect(all(hidden, true), name).toMatch(secret);
    }
  });
  it('the second curve can be the surprise', () => {
    const hidden = { ...CAPITAL, masquer: ['compare'] };
    expect(otherCurve(hidden, false)).toBeNull();
    expect(otherCurve(hidden, true)).not.toBeNull();
    expect(text(hidden, { x: 10 }, 'image_b')).toBeNull();
    expect(describe(hidden, CAPITAL.valeurs)).not.toContain('Seconde courbe');
    expect(formulas(hidden, CAPITAL.valeurs, false)).toHaveLength(1);
    expect(text(CAPITAL, { x: 10 }, 'image_b')).toBe('1500\u00a0€');
  });
  it('rounded values say so; a tiny probability is not 0', () => {
    const at = (seuil: number) => readouts(RISK, { ...RISK.valeurs, seuil }).find((r) => r.id === 'cumul')!;
    expect(at(10)).toMatchObject({ text: '0,0282', exact: false, label: 'P(X ≥ 10)' });
    expect(at(0)).toMatchObject({ text: '1', exact: true });
    expect(at(16).text).toBe('< 0,0001');
    expect(text(CAPITAL, { x: 1 }, 'image')).toBe('1050\u00a0€');
  });
  it('repetitions: nothing before the first one', () => {
    expect(text(COIN, { n: 0 }, 'frequence')).toBe('–');
    expect(text(COIN, { n: 4 }, 'frequence')).toBe('0,5');
    expect(text(WHEEL, { n: 10 }, 'total')).toBe('26\u00a0€');
    expect(givenTexts(COIN, COIN.valeurs)).toEqual(['pièce équilibrée', 'série enregistrée']);
  });
  it('a value not met yet is on no part of the figure, even after the answer', () => {
    for (const [spec, values, sans, secret] of [
      [LINE, { x: 30 }, ['racines'], /racine|25/], [PARABOLA, { x: 8 }, ['delta', 'racines', 'sommet'], /racine|sommet|discriminant/],
      [RISK, {}, ['esperance', 'ecart_type'], /espérance|écart-type/],
    ] as [ManipSpec, Record<string, number>, string[], RegExp][]) {
      const now = { ...spec.valeurs, ...values };
      const less = { ...spec, sans };
      const words = (one: ManipSpec) => [...readouts(one, now, true).map((r) => r.label), spokenValues(one, now, true)].join(' | ');
      expect(words(spec)).toMatch(secret);
      expect(words(less)).not.toMatch(secret);
      expect(readouts(less, now, true)).toHaveLength(readouts(spec, now, true).length - sans.length);
      if (spec.modele === 'fonction') expect(marks(less, now, true).filter((m) => sans.includes(m.id))).toEqual([]);
      expect(roomFor(less, 900)).toBeLessThanOrEqual(roomFor(spec, 900));
    }
  });
  it('in the words of a story: the zero has a name, and no expression of f is written', () => {
    const now = { ...LINE.valeurs, x: 30 };
    const told: ManipSpec = { ...LINE, noms: { ...LINE.noms, zero: 'résultat nul à' }, sans: ['formule'] };
    expect(formulas(LINE, now, true).length).toBeGreaterThan(0);
    expect(formulas(told, now, true)).toEqual([]);
    expect(readouts(told, now, true).map((r) => r.label)).toContain('résultat nul à');
    expect([...readouts(told, now, true).map((r) => r.label), spokenValues(told, now, true)].join(' | ')).not.toMatch(/racine/);
    expect(roomFor(told, 900)).toBeLessThan(roomFor(LINE, 900));
  });
  it('the words of the author for an experiment', () => {
    const doors = { ...COIN, experience: 'trois portes, tu changes' };
    expect(givenTexts(doors, doors.valeurs)).toEqual(['trois portes, tu changes', 'série enregistrée']);
    expect(labelText(labelOf(doors, 'n'))).toBe('répétitions n');
    expect(labelText(labelOf(COIN, 'n'))).toBe('lancers n');
  });
  it('names and units of the settings', () => {
    expect(labelText(labelOf(CALL, 'k'))).toBe('prix d\'exercice K');
    expect(labelText(labelOf(CAPITAL, 'x'))).toBe('n');
    expect(labelText(labelOf(CAPITAL, 'u0'))).toBe('valeur de départ u₀');
    expect(settingText(CAPITAL, 'taux', 0.05)).toBe('5\u00a0%');
    expect(settingText({ ...CAPITAL, curseurs: [{ nom: 'taux', min: 0, max: 0.1, pas: 0.005 }] }, 'taux', 0.05)).toBe('5,0\u00a0%');
    expect(settingText(BET, 'mise', 2.5)).toBe('2,5\u00a0€');
    expect(settingText(LINE, 'm', -2)).toBe('−2');
  });
  it('« Lancer » moves the time, or the repetitions', () => {
    expect([runner(COIN), runner(LINE), runner(RISK)]).toEqual(['n', null, null]);
    expect([COIN, LINE, RISK].every(isMaths)).toBe(true);
  });
  it('the room kept while the figure loads', () => {
    for (const spec of [LINE, PARABOLA, CAPITAL, RISK, COIN]) {
      expect(figureHeight(spec.modele, LOW_SCREEN - 1)).toBe(figureHeight(spec.modele, LOW_SCREEN) - 40);
      expect(roomFor(spec, 900)).toBeGreaterThan(figureHeight(spec.modele, 900) + 70 * spec.curseurs.length);
    }
  });
});
