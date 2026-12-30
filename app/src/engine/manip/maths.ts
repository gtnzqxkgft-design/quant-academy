// The arithmetic of the figures « fonction », « loi » and « frequence » (docs/quant_academy/V2.md §3.3): pure
// functions of the settings. academy/tools/manip_maths.py computes the same values for the authors.

import type { ManipFamily, ManipIssue, ManipSpec } from '../../content/types';
import { val, type Values } from './base';
import type { Vec } from './motion';
import { clean } from './scale';

// ---- functions ----------------------------------------------------------------------------------------

export interface Fn {
  famille: ManipFamily;
  valeurs: Values;
  type?: 'call' | 'put';
}

/** f(x); NaN where the function does not exist. */
export function image(f: Fn, x: number): number {
  const v = (name: string) => val(f.valeurs, name);
  switch (f.famille) {
    case 'affine': return v('m') * x + v('p');
    case 'trinome': return v('a') * x * x + v('b') * x + v('c');
    case 'exponentielle': return v('u0') * (1 + v('taux')) ** x;
    case 'logarithme':
      if (x <= 0) return NaN;
      return 'k' in f.valeurs ? v('k') * Math.log(x) : Math.log(x) / Math.log(v('base'));
    case 'cout': return x > 0 ? v('a') / x + v('b') * x : NaN;
    default: return Math.max(f.type === 'put' ? v('k') - x : x - v('k'), 0) - v('prime');
  }
}

/** The x where f(x) = y, in increasing order; 'infinite' when a whole stretch of the curve is at this level. */
export type Solutions = number[] | 'infinite';

function line(m: number, p: number, y: number): Solutions {
  if (m === 0) return p === y ? 'infinite' : [];
  return [clean((y - p) / m)];
}

export function discriminant(f: Fn, y = 0): number {
  const [a, b, c] = [val(f.valeurs, 'a'), val(f.valeurs, 'b'), val(f.valeurs, 'c') - y];
  const d = b * b - 4 * a * c;
  return Math.abs(d) <= 1e-12 * (b * b + Math.abs(4 * a * c)) ? 0 : clean(d);
}

export function solve(f: Fn, y: number): Solutions {
  const v = (name: string) => val(f.valeurs, name);
  switch (f.famille) {
    case 'affine': return line(v('m'), v('p'), y);
    case 'trinome': {
      const [a, b] = [v('a'), v('b')];
      if (a === 0) return line(b, v('c'), y);
      const d = discriminant(f, y);
      if (d < 0) return [];
      if (d === 0) return [clean(-b / (2 * a))];
      return [(-b - Math.sqrt(d)) / (2 * a), (-b + Math.sqrt(d)) / (2 * a)].map(clean).sort((p, q) => p - q);
    }
    case 'exponentielle': {
      if (v('taux') === 0) return v('u0') === y ? 'infinite' : [];
      const ratio = y / v('u0');
      return ratio > 0 && Number.isFinite(ratio) ? [clean(Math.log(ratio) / Math.log(1 + v('taux')))] : [];
    }
    case 'logarithme':
      if (!('k' in f.valeurs)) return [clean(v('base') ** y)];
      return v('k') === 0 ? (y === 0 ? 'infinite' : []) : [clean(Math.exp(y / v('k')))];
    case 'cout': {                                         // b·x² − y·x + a = 0, for x > 0
      const d = discriminant({ famille: 'trinome', valeurs: { a: v('b'), b: -y, c: v('a') } });
      if (y <= 0 || d < 0) return [];
      return (d === 0 ? [y / (2 * v('b'))] : [(y - Math.sqrt(d)) / (2 * v('b')), (y + Math.sqrt(d)) / (2 * v('b'))]).map(clean);
    }
    default: {
      const gain = y + v('prime');
      if (gain <= 0) return gain === 0 ? 'infinite' : [];
      const x = clean(f.type === 'put' ? v('k') - gain : v('k') + gain);
      return x >= 0 ? [x] : [];
    }
  }
}

/** The summit of a parabola. */
export function summit(f: Fn): Vec | null {
  const a = val(f.valeurs, 'a');
  if (f.famille !== 'trinome' || a === 0) return null;
  const x = clean(-val(f.valeurs, 'b') / (2 * a));
  return { x, y: clean(image(f, x)) };
}

/** The x where the curve changes its formula: they are always among the points drawn. */
export function breaks(f: Fn): number[] {
  if (f.famille === 'cout') return [Math.sqrt(val(f.valeurs, 'a') / val(f.valeurs, 'b'))];        // the bottom of the curve
  return f.famille === 'option' ? [val(f.valeurs, 'k')] : f.famille === 'trinome' && summit(f) ? [summit(f)!.x] : [];
}

/** The curve between two x: straight pieces have only their ends. */
export function sample(f: Fn, from: number, to: number, count = 120): Vec[] {
  const n = f.famille === 'affine' || f.famille === 'option' ? 1 : count;
  const xs = Array.from({ length: n + 1 }, (_, k) => from + ((to - from) * k) / n);
  for (const x of breaks(f)) if (x > from && x < to) xs.push(x);
  return xs.sort((p, q) => p - q).map((x) => ({ x, y: image(f, x) })).filter((p) => Number.isFinite(p.y));
}

// ---- laws ---------------------------------------------------------------------------------------------

export interface Chance {
  x: number;
  p: number;
}

/** The binomial law, from its highest bar outwards: no power of p underflows for n up to 100. */
export function binomial(n: number, p: number): Chance[] {
  if (p <= 0 || p >= 1) return Array.from({ length: n + 1 }, (_, k) => ({ x: k, p: k === (p <= 0 ? 0 : n) ? 1 : 0 }));
  const top = Math.min(n, Math.floor((n + 1) * p));
  const weights = new Array<number>(n + 1).fill(0);
  weights[top] = 1;
  for (let k = top + 1; k <= n; k += 1) weights[k] = (weights[k - 1]! * (n - k + 1) * p) / (k * (1 - p));
  for (let k = top - 1; k >= 0; k -= 1) weights[k] = (weights[k + 1]! * (k + 1) * (1 - p)) / ((n - k) * p);
  const total = weights.reduce((sum, w) => sum + w, 0);
  return weights.map((w, k) => ({ x: k, p: w / total }));
}

export function lawOf(spec: ManipSpec, values: Values): Chance[] {
  if (spec.famille === 'binomiale') return binomial(Math.round(val(values, 'n')), val(values, 'p'));
  return (spec.issues ?? []).map((issue) => ({ x: clean(issue.valeur - val(values, 'mise')), p: issue.proba }));
}

export function mean(law: readonly Chance[]): number {
  return clean(law.reduce((sum, c) => sum + c.x * c.p, 0));
}

export function deviation(law: readonly Chance[]): number {
  const m = law.reduce((sum, c) => sum + c.x * c.p, 0);
  return clean(Math.sqrt(law.reduce((sum, c) => sum + (c.x - m) ** 2 * c.p, 0)));
}

export type Side = 'droite' | 'gauche' | 'egal';

/** Is a value counted by P(X ≥ s), P(X ≤ s) or P(X = s)? */
export function counted(x: number, seuil: number, side: Side): boolean {
  const gap = x - seuil;
  return Math.abs(gap) < 1e-9 || (side === 'droite' ? gap > 0 : side === 'gauche' ? gap < 0 : false);
}

export function tail(law: readonly Chance[], seuil: number, side: Side): number {
  return clean(law.reduce((sum, c) => sum + (counted(c.x, seuil, side) ? c.p : 0), 0));
}

// ---- repeated experiment --------------------------------------------------------------------------------

/** What one draw adds: 1 when it is a favourable outcome, or the gain of a bet. */
function weight(spec: ManipSpec, issue: ManipIssue): number {
  return spec.famille === 'pari' ? issue.valeur : issue.favorable ? 1 : 0;
}

/** The outcomes drawn, in order. */
export function drawn(spec: ManipSpec, n: number): ManipIssue[] {
  return [...(spec.tirages ?? '').slice(0, n)].map((char) => spec.issues![parseInt(char, 12)]!);
}

const TOTALS = new WeakMap<ManipSpec, number[]>();

/** Running totals: [0], then the count (or the total gain) after each draw. */
export function totals(spec: ManipSpec): number[] {
  let out = TOTALS.get(spec);
  if (!out) {
    out = [0];
    for (const issue of drawn(spec, Infinity)) out.push(clean(out[out.length - 1]! + weight(spec, issue)));
    TOTALS.set(spec, out);
  }
  return out;
}

/** The probability, or the mean gain, that the frequency comes near to. */
export function limit(spec: ManipSpec): number {
  return clean((spec.issues ?? []).reduce((sum, issue) => sum + weight(spec, issue) * issue.proba, 0));
}
