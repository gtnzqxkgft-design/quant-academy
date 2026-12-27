// What every « manipuler » figure shares: the values of its quantities, its sliders, its names and the values
// written beside the drawing. figure.ts has the models of motion, mathsFigure.ts those of functions and chance,
// analyseFigure.ts those of calculus and linear algebra.

import type { ManipSlider, ManipSpec } from '../../content/types';
import { clean, fixedAxis, niceAxis, type Axis } from './scale';

export type Values = Readonly<Record<string, number>>;

/** Which object a line is about: its colour on the figure, always with its name beside. */
export type Tone = 'a' | 'b' | 'somme' | 'neutre';

export function isMaths(spec: ManipSpec): boolean {
  return spec.modele === 'fonction' || spec.modele === 'loi' || spec.modele === 'frequence';
}

export function isAnalysis(spec: ManipSpec): boolean {
  return ['secante', 'limite', 'combinaison', 'matrice'].includes(spec.modele);
}

export function val(values: Values, name: string): number {
  return values[name] ?? 0;
}

export function slider(spec: ManipSpec, name: string): ManipSlider | undefined {
  return spec.curseurs.find((s) => s.nom === name);
}

/** The number of steps between the two ends of a slider. */
export function steps(s: ManipSlider): number {
  return s.crans ? s.crans.length - 1 : Math.round((s.max - s.min) / s.pas);
}

/** The position of a setting on its slider, 0 at the start, in steps. */
export function rank(s: ManipSlider, value: number): number {
  if (!s.crans) return (value - s.min) / s.pas;
  return s.crans.reduce((best, at, k) => (Math.abs(at - value) < Math.abs(s.crans![best]! - value) ? k : best), 0);
}

export function settingAt(s: ManipSlider, k: number): number {
  const at = Math.min(steps(s), Math.max(0, Math.round(k)));
  return s.crans ? s.crans[at]! : clean(Math.min(s.max, s.min + at * s.pas));
}

/** The nearest position of a slider. */
export function snap(s: ManipSlider, value: number): number {
  if (s.crans) return settingAt(s, rank(s, value));
  const k = Math.round((Math.min(s.max, Math.max(s.min, value)) - s.min) / s.pas);
  return clean(Math.min(s.max, s.min + k * s.pas));
}

/** Every combination of the extreme settings: the figures are monotonic in each quantity, so the axes that
 * hold these hold them all. */
export function corners(spec: ManipSpec, but: readonly string[] = []): Values[] {
  let out: Values[] = [spec.valeurs];
  for (const s of spec.curseurs) {
    if (but.includes(s.nom)) continue;
    out = out.flatMap((values) => [{ ...values, [s.nom]: s.min }, { ...values, [s.nom]: s.max }]);
  }
  return out;
}

export function span(list: readonly number[]): [number, number] {
  return list.reduce<[number, number]>(([low, high], v) => [Math.min(low, v), Math.max(high, v)], [Infinity, -Infinity]);
}

/** The axis of a quantity: the bounds the author chose, or the ones that hold every value reached. */
export function axis(spec: ManipSpec, name: string, reached: readonly number[], count: number): Axis {
  const low = spec.axes[`${name}_min`];
  const high = spec.axes[`${name}_max`];
  if (low !== undefined && high !== undefined) return fixedAxis(low, high, count);
  return niceAxis(...span(reached), count);
}

export interface Axes {
  t: Axis;
  x: Axis;
  y: Axis;                    // vecteurs: vertical; acceleration: speed; else unused (same as x)
}

export interface Label {
  sign: string;               // 'v', 'x' (empty when the name of the object says it all)
  sub: string;                // subscript of the sign: '0', 'x'
  words: string;              // 'vitesse'
  tone: Tone;
}

/** The words then the sign, in plain text: 'vitesse de départ v₀'. */
export function labelText(label: Label): string {
  const sub = label.sub === '0' ? '₀' : label.sub;
  return label.sign ? `${label.words}${label.words ? ' ' : ''}${label.sign}${sub}` : label.words;
}

/** A dot on the curve, a ring where it meets a level, a diamond at a summit, a triangle under the
 * mean, a bar one standard deviation wide on each side of it. */
export type Mark = 'point' | 'racine' | 'sommet' | 'esperance' | 'ecart';

export interface Readout {
  id: string;
  label: string;              // 'position x à 4 s'
  tone: Tone;
  text: string | null;        // null: the question asks for it
  exact: boolean;
  mark?: Mark;                // the sign of this value on the drawing
}
