import { describe as group, expect, it } from 'vitest';
import type { ManipSpec } from '../../content/types';
import {
  ahead, axesOf, describe, givenTexts, labelOf, labelText, mobileRows, readouts, settingText, snap, spokenValues, traceNote,
  vectorRows,
} from './figure';
import { figureHeight, LOW_SCREEN, roomFor } from './heights';
import { accelerated, add, norm, simulate, stepCount, turningPoint, uniform } from './motion';
import { clean, fixedAxis, frComputed, frNumber, niceAxis, tickStep, ticks } from './scale';

const BASE = { axes: { t_max: 10 }, unites: { x: 'm', t: 's', v: 'm/s', a: 'm/s²' }, masquer: [], lettre: 'x', noms: {} };
const POSITION: ManipSpec = {
  ...BASE, modele: 'position', valeurs: { x0: -10, v: 1, t: 0 },
  curseurs: [{ nom: 'v', min: -3, max: 5, pas: 0.5 }, { nom: 't', min: 0, max: 10, pas: 0.5 }],
};
const TWO: ManipSpec = {
  ...BASE, modele: 'position', valeurs: { x0: 0, v: 8, x0b: 20, vb: 3, t: 0 }, noms: { a: 'rover', b: 'cargo' },
  axes: { t_max: 8 }, unites: { x: 'km', t: 'h', v: 'km/h' }, curseurs: [{ nom: 't', min: 0, max: 8, pas: 0.5 }],
};
const VECTORS: ManipSpec = {
  ...BASE, modele: 'vecteurs', valeurs: { ax: 3, ay: 4, bx: -1, by: 2 }, axes: {}, unites: { x: 'm/s' }, noms: { b: 'vent' },
  curseurs: [{ nom: 'ax', min: -5, max: 5, pas: 1 }, { nom: 'ay', min: -5, max: 5, pas: 1 }],
};
const SPEED_UP: ManipSpec = {
  ...BASE, modele: 'acceleration', valeurs: { x0: 0, v0: 6, a: -2, t: 5 }, axes: { t_max: 6 },
  curseurs: [{ nom: 'a', min: -2, max: 2, pas: 0.5 }, { nom: 't', min: 0, max: 6, pas: 0.5 }],
};
const FALL: ManipSpec = {
  ...BASE, modele: 'pas_a_pas', valeurs: { x0: 80, v0: 0, a: -9.81, dt: 1 }, axes: { t_max: 4 }, lettre: 'h',
  curseurs: [{ nom: 'dt', min: 0.1, max: 1, pas: 0.1 }],
};

group('motion', () => {
  it('uniform and accelerated motion', () => {
    expect(uniform(-10, 3, 8)).toBe(14);
    expect(accelerated(0, 0, 3, 6)).toEqual({ v: 18, x: 54, area: 54 });
    // Speed that changes sign: the area below the axis is counted with a minus sign.
    expect(accelerated(5, 6, -2, 5)).toEqual({ v: -4, x: 10, area: 5 });
    expect(turningPoint(6, -2, 5)).toBe(3);
    expect(turningPoint(6, -2, 2)).toBeNull();
    expect(turningPoint(6, 0, 5)).toBeNull();
    expect(turningPoint(0, 2, 5)).toBeNull();
  });
  it('step by step: the speed first, then the position with the new speed', () => {
    expect(simulate(80, 0, -10, 1, 3)).toEqual([
      { t: 0, v: 0, x: 80 }, { t: 1, v: -10, x: 70 }, { t: 2, v: -20, x: 50 }, { t: 3, v: -30, x: 20 },
    ]);
  });
  it('the gap with the exact position is |a| tMax dt / 2: it halves with the step', () => {
    const gap = (dt: number) => Math.abs(simulate(80, 0, -9.81, dt, 4).at(-1)!.x - accelerated(80, 0, -9.81, 4).x);
    for (const dt of [1, 0.5, 0.25, 0.1]) expect(gap(dt)).toBeCloseTo((9.81 * 4 * dt) / 2, 9);
  });
  it('the last step is shortened so that every simulation ends at tMax', () => {
    expect(stepCount(0.3, 1)).toBe(4);
    expect(stepCount(0.1, 1)).toBe(10);      // 1 / 0.1 is not exact in binary
    const points = simulate(0, 0, 2, 0.3, 1);
    expect(points.map((p) => clean(p.t))).toEqual([0, 0.3, 0.6, 0.9, 1]);
    expect(points.at(-1)!.v).toBeCloseTo(2, 12);
  });
  it('vectors', () => {
    expect(add({ x: 3, y: 4 }, { x: -1, y: 2 })).toEqual({ x: 2, y: 6 });
    expect(norm({ x: 3, y: 4 })).toBe(5);
  });
});

group('axes and numbers', () => {
  it('tick steps are 1, 2 or 5 times a power of ten', () => {
    expect([tickStep(10, 5), tickStep(80, 5), tickStep(48, 4), tickStep(0.7, 5), tickStep(1200, 5)]).toEqual([2, 20, 20, 0.2, 500]);
  });
  it('a nice axis holds its values; an author\'s axis is kept as it is', () => {
    expect(niceAxis(-40, 40, 5)).toEqual({ min: -40, max: 40, step: 20 });
    expect(niceAxis(-3, 7, 5)).toEqual({ min: -4, max: 8, step: 2 });
    expect(niceAxis(0, 0, 5)).toEqual({ min: -1, max: 1, step: 0.5 });
    const own = fixedAxis(-15, 35, 5);
    expect([own.min, own.max]).toEqual([-15, 35]);
    expect(ticks(own)).toEqual([-10, 0, 10, 20, 30]);
    expect(ticks(niceAxis(0, 0.6, 3))).toEqual([0, 0.2, 0.4, 0.6]);
  });
  it('writes numbers in French', () => {
    expect([frNumber(-2.5), frNumber(3, 1), frNumber(0.1 + 0.2), frNumber(-0), frNumber(-0.001, 2), frNumber(1234), frNumber(-12345.5)])
      .toEqual(['−2,5', '3,0', '0,3', '0', '0,00', '1234', '−12\u202f345,5']);
    expect(frComputed(2.236)).toEqual({ text: '2,24', exact: false });
    expect(frComputed(-8.29)).toEqual({ text: '−8,29', exact: true });
  });
});

group('what the figure shows', () => {
  it('sliders snap to their positions', () => {
    const v = POSITION.curseurs[0]!;
    expect([snap(v, 2.3), snap(v, 2.2), snap(v, 99), snap(v, -99), snap({ nom: 'dt', min: 0.1, max: 1, pas: 0.1 }, 0.7000001)]).toEqual([2.5, 2, 5, -3, 0.7]);
  });
  it('the axes hold every setting and never move', () => {
    const { x, t } = axesOf(POSITION);
    expect([x.min, x.max, t.max]).toEqual([-40, 40, 10]);
    expect(axesOf({ ...POSITION, valeurs: { ...POSITION.valeurs, v: 5 } })).toEqual(axesOf(POSITION));
    expect(axesOf({ ...POSITION, axes: { t_max: 10, x_min: -20, x_max: 30 } }).x).toMatchObject({ min: -20, max: 30 });
    const plane = axesOf(VECTORS);
    expect([plane.x.min, plane.x.max, plane.y.min, plane.y.max]).toEqual([-6, 6, -6, 8]);
    // v0 = 6 and a = −2: the highest position is reached in the middle, at 3 s, not at an end.
    const up = axesOf({ ...SPEED_UP, curseurs: [] });
    expect(up.x.max).toBeGreaterThanOrEqual(9);
  });
  it('values beside the figure, hidden ones left out until the answer', () => {
    const at = { ...POSITION.valeurs, v: 3, t: 8 };
    expect(readouts(POSITION, at).map((r) => [r.label, r.text])).toEqual([['départ x₀', '−10 m'], ['position x', '14 m']].map(([a, b]) => [a, b!.replace(' ', '\u00a0')]));
    const hidden = { ...SPEED_UP, masquer: ['x'] };
    // The area is the same quantity as the change of position: it is hidden with it.
    expect(readouts(hidden, hidden.valeurs).map((r) => r.text)).toEqual(['−4\u00a0m/s', null, null]);
    expect(readouts(hidden, hidden.valeurs, true).map((r) => r.text)).toEqual(['−4\u00a0m/s', '5\u00a0m', '5\u00a0m']);
    expect(spokenValues(hidden, hidden.valeurs)).not.toContain('5\u00a0m');
    expect(readouts(FALL, FALL.valeurs).map((r) => r.text)).toEqual(['1,52\u00a0m', '−18,1\u00a0m', '19,62\u00a0m']);
    expect(givenTexts(FALL, FALL.valeurs)).toEqual(['départ h₀\u202f: 80\u00a0m', 'accélération a\u202f: −9,81\u00a0m/s²']);
  });
  it('two mobiles: one line each', () => {
    expect(mobileRows(TWO, { ...TWO.valeurs, t: 4 }).map((row) => [row.name, ...row.cells.map((c) => c.text)])).toEqual([
      ['rover', '0\u00a0km', '8\u00a0km/h', '32\u00a0km'], ['cargo', '20\u00a0km', '3\u00a0km/h', '32\u00a0km'],
    ]);
    expect(mobileRows({ ...TWO, masquer: ['vb'] }, TWO.valeurs)[1]!.cells[1]!.text).toBeNull();
  });
  it('vectors: components, norm and sum, each can be hidden', () => {
    expect(vectorRows(VECTORS, VECTORS.valeurs).map((row) => [row.id, row.parts, row.norm, row.exact])).toEqual([
      ['a', '(3\u202f; 4)', '5\u00a0m/s', true], ['b', '(−1\u202f; 2)', '2,24\u00a0m/s', false], ['somme', '(2\u202f; 6)', '6,32\u00a0m/s', false],
    ]);
    const hidden = vectorRows({ ...VECTORS, masquer: ['somme', 'norme_somme', 'by'] }, VECTORS.valeurs);
    expect([hidden[1]!.parts, hidden[2]!.parts, hidden[2]!.norm]).toEqual(['(−1\u202f; ?)', null, null]);
    const alone = vectorRows({ ...VECTORS, valeurs: { ax: 3, ay: 4 } }, { ax: 3, ay: 4 });
    expect(alone).toHaveLength(1);
  });
  it('settings keep the decimals of their slider, so that their width does not change', () => {
    expect(settingText(POSITION, 'v', 3)).toBe('3,0\u00a0m/s');
    expect(settingText(VECTORS, 'ax', -5)).toBe('−5\u00a0m/s');
    expect(labelText(labelOf(FALL, 'x0'))).toBe('départ h₀');
    expect(labelText(labelOf(TWO, 'vb'))).toBe('vitesse, cargo');
  });
  it('the description says the figure in words, without the hidden values', () => {
    expect(describe(POSITION, { ...POSITION.valeurs, v: -2, t: 4 })).toContain('une droite qui descend');
    expect(describe(TWO, TWO.valeurs)).toMatch(/\. Rover : départ en 0\u00a0km, .*cargo : départ en 20\u00a0km/);
    expect(describe({ ...VECTORS, masquer: ['somme'] }, VECTORS.valeurs)).not.toContain('(2\u202f; 6)');
    expect(describe(FALL, FALL.valeurs)).toContain('4 pas calculés');
    expect(describe({ ...POSITION, masquer: ['v'] }, POSITION.valeurs)).not.toContain('1\u00a0m/s');
    const still = { ...SPEED_UP, valeurs: { ...SPEED_UP.valeurs, a: 0 } };
    expect(describe(still, still.valeurs)).toContain('la position, une droite,');
    expect(describe(SPEED_UP, SPEED_UP.valeurs)).toContain('la position, une courbe en arc de parabole,');
  });
  it('a rounded value is said to be rounded', () => {
    expect(spokenValues(VECTORS, VECTORS.valeurs)).toBe(
      'a : (3\u202f; 4), norme 5\u00a0m/s ; b : (−1\u202f; 2), norme environ 2,24\u00a0m/s ; a + b : (2\u202f; 6), norme environ 6,32\u00a0m/s');
    const third = { ...SPEED_UP, valeurs: { ...SPEED_UP.valeurs, a: -1 / 3, t: 1 } };
    expect(spokenValues(third, third.valeurs)).toContain('vitesse v : environ 5,67');
  });
  it('the motion is drawn beyond the instant only when the time is not to be set, or after the answer', () => {
    expect([ahead(POSITION, false), ahead(TWO, false), ahead(SPEED_UP, false)]).toEqual([false, false, false]);
    expect(ahead(TWO, true)).toBe(true);
    expect(ahead({ ...SPEED_UP, curseurs: SPEED_UP.curseurs.slice(0, 1) }, false)).toBe(true);
    expect(describe(TWO, TWO.valeurs)).toContain('tracé jusqu\'à l\'instant montré');
    expect(describe(TWO, TWO.valeurs, true)).not.toContain('tracé jusqu');
  });
  it('the marks of the track, in words', () => {
    expect([traceNote(1, 's'), traceNote(1, 'h'), traceNote(2, 's'), traceNote(0.5, 'min')]).toEqual([
      'une trace par seconde', 'une trace par heure', 'une trace toutes les 2\u00a0s', 'une trace toutes les 0,5\u00a0min']);
  });
  it('the room kept while the figure loads grows with the sliders, and is smaller on a low screen', () => {
    expect(roomFor(POSITION, 844)).toBeGreaterThan(roomFor(TWO, 844));
    expect(roomFor(POSITION, 900) - roomFor(POSITION, 844)).toBe(40);   // 390 × 844, a common phone, is a low screen
    expect(figureHeight('position', LOW_SCREEN)).toBe(figureHeight('position', 1200));
  });
});
