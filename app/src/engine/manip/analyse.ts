// The arithmetic of the figures « secante », « limite », « combinaison » and « matrice » (academy/tools/manip_analyse.py
// computes the same numbers: tests/manip.parity.test.ts). Pure functions.

import type { ManipSpec } from '../../content/types';
import { val, type Values } from './base';
import { run } from './formule';
import type { Vec } from './motion';

/** The function of a figure. */
export function f(spec: ManipSpec, x: number): number {
  return run(spec.fonction!.calcul, x);
}

// ---- secante ----------------------------------------------------------------------------------------------

export interface Secant {
  a: number;
  h: number;
  start: number;              // f(a)
  end: number;                // f(a + h)
  rate: number;               // (f(a + h) − f(a)) / h
  slope: number;              // f′(a); NaN where it does not exist
  line: number;               // f(a) + f′(a)·h
  error: number;              // f(a + h) − line
  noise: number;              // what the rounding of the machine may add to a difference of two values
}

export function secant(spec: ManipSpec, values: Values): Secant {
  const [a, h] = [val(values, 'a'), val(values, 'h')];
  const [start, end, slope] = [f(spec, a), f(spec, a + h), run(spec.fonction!.derivee!, a)];
  const line = start + slope * h;
  return { a, h, start, end, rate: (end - start) / h, slope, line, error: end - line, noise: 1e-15 * (Math.abs(start) + Math.abs(end) + Math.abs(a) + 1) };
}

// ---- limite -----------------------------------------------------------------------------------------------

const SAMPLES = 400;

/** The sides of the point where x may be: right first. */
export function sides(spec: ManipSpec): number[] {
  return spec.cote === 'droite' ? [1] : spec.cote === 'gauche' ? [-1] : [1, -1];
}

/** Is f(x) out of the band? A value that does not exist is not. */
export function leaves(spec: ManipSpec, values: Values, x: number): boolean {
  const [limit, epsilon] = [val(values, 'limite'), val(values, 'epsilon')];
  const gap = Math.abs(f(spec, x) - limit);
  const tiny = 1e-9 * Math.max(1, Math.abs(limit));
  return spec.bande === 'ouverte' ? gap >= epsilon - tiny : gap > epsilon + tiny;
}

/** Where the sequence or the function leaves the band: the first n ≥ N (the first x ≥ A), or, near a point, the x at most
 * δ away whose image is the farthest from the limit. Null: it stays in the band. */
export function exitOf(spec: ManipSpec, values: Values): number | null {
  if (spec.suite) {
    for (let n = Math.round(val(values, 'rang')); n <= spec.axes['n_max']!; n += 1) if (leaves(spec, values, n)) return n;
    return null;
  }
  if (spec.en === 'inf') {
    const [start, end] = [val(values, 'rang'), spec.axes['x_max']!];
    for (let k = 0; k <= SAMPLES; k += 1) {
      const x = start + ((end - start) * k) / SAMPLES;
      if (leaves(spec, values, x)) return x;
    }
    return null;
  }
  let best: number | null = null;
  let farthest = 0;
  const half = SAMPLES / 2;
  for (let k = 1; k <= (spec.bande === 'ouverte' ? half - 1 : half); k += 1) {
    for (const side of sides(spec)) {
      const x = spec.en! + (side * val(values, 'delta') * k) / half;
      const gap = Math.abs(f(spec, x) - val(values, 'limite'));
      if (leaves(spec, values, x) && gap > farthest + 1e-9) [best, farthest] = [x, gap];
    }
  }
  return best;
}

/** The pieces of a curve between two x: cut where the function does not exist, and where it jumps. `tall`: the height of
 * the frame, a jump is a good part of it. */
export function branches(spec: ManipSpec, from: number, to: number, tall: number, count = 240): Vec[][] {
  const out: Vec[][] = [[]];
  const cut = () => { if (out[out.length - 1]!.length) out.push([]); };
  const gap = (p: Vec, q: Vec) => Math.abs(p.y - q.y) > tall / 5;
  let last: Vec | null = null;
  for (let k = 0; k <= count; k += 1) {
    const x = from + ((to - from) * k) / count;
    const p = { x, y: f(spec, x) };
    if (!Number.isFinite(p.y)) cut();
    else {
      if (last && gap(last, p)) {                        // steep, or broken? Look closer.
        let [left, right]: [Vec, Vec] = [last, p];
        for (let turn = 0; turn < 30 && gap(left, right); turn += 1) {
          const middle: number = (left.x + right.x) / 2;
          const y = f(spec, middle);
          if (!Number.isFinite(y)) break;
          if (Math.abs(y - left.y) > Math.abs(y - right.y)) right = { x: middle, y };
          else left = { x: middle, y };
        }
        if (gap(left, right)) {
          if (left !== last) out[out.length - 1]!.push(left);
          cut();
          if (right !== p) out[out.length - 1]!.push(right);
        }
      }
      out[out.length - 1]!.push(p);
    }
    last = Number.isFinite(p.y) ? p : null;
  }
  return out.filter((piece) => piece.length > 1);
}

// ---- combinaison -------------------------------------------------------------------------------------------

export interface Combination {
  u: Vec;
  v: Vec;
  target: Vec;
  first: Vec;                 // a·u
  second: Vec;                // b·v
  sum: Vec;
  gap: number;                // distance from the sum to the target
}

export function combine(values: Values): Combination {
  const vec = (name: string): Vec => ({ x: val(values, `${name}x`), y: val(values, `${name}y`) });
  const [u, v, target, a, b] = [vec('u'), vec('v'), vec('w'), val(values, 'a'), val(values, 'b')];
  const [first, second] = [{ x: a * u.x, y: a * u.y }, { x: b * v.x, y: b * v.y }];
  const sum = { x: first.x + second.x, y: first.y + second.y };
  return { u, v, target, first, second, sum, gap: Math.hypot(sum.x - target.x, sum.y - target.y) };
}

export function aligned(u: Vec, v: Vec): boolean {
  return Math.abs(u.x * v.y - u.y * v.x) < 1e-9;
}

// ---- matrice -----------------------------------------------------------------------------------------------

export function transform(values: Values, p: Vec): Vec {
  return { x: val(values, 'a') * p.x + val(values, 'b') * p.y, y: val(values, 'c') * p.x + val(values, 'd') * p.y };
}

export function signedArea(values: Values): number {
  return val(values, 'a') * val(values, 'd') - val(values, 'b') * val(values, 'c');
}

/** What is left of the plane: 2, the plane; 1, a line; 0, a point. */
export function dimension(values: Values): 0 | 1 | 2 {
  if (Math.abs(signedArea(values)) > 1e-9) return 2;
  return ['a', 'b', 'c', 'd'].every((name) => val(values, name) === 0) ? 0 : 1;
}

/** The numbers of a figure, by name: compared with those of Python. */
export function numbers(spec: ManipSpec, values: Values): Record<string, number | null> {
  const known = (value: number) => (Number.isFinite(value) ? value : null);
  if (spec.modele === 'secante') {
    const s = secant(spec, values);
    return { image: s.start, image_h: s.end, taux: s.rate, derivee: known(s.slope), approximation: known(s.line), erreur: known(s.error) };
  }
  if (spec.modele === 'limite') {
    const term = 'rang' in values ? f(spec, val(values, 'rang')) : NaN;
    return { sortie: exitOf(spec, values), ...('rang' in values ? { terme: known(term), ecart: known(Math.abs(term - val(values, 'limite'))) } : {}) };
  }
  if (spec.modele === 'combinaison') {
    const { sum, gap } = combine(values);
    return { x: sum.x, y: sum.y, ecart: gap };
  }
  const out: Record<string, number> = { aire: signedArea(values) };
  const points: [string, Vec][] = [['e₁', { x: 1, y: 0 }], ['e₂', { x: 0, y: 1 }],
    ...('vx' in values ? [['v', { x: val(values, 'vx'), y: val(values, 'vy') }] as [string, Vec]] : [])];
  for (const [name, p] of points) {
    const image = transform(values, p);
    out[`${name}x`] = image.x;
    out[`${name}y`] = image.y;
  }
  return out;
}
