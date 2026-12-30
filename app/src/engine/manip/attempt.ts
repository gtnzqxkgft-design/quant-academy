// A wrong number, put back on the curve « fonction »: where the student's x falls, what the curve is worth there, and what was
// wanted. Nothing is guessed: the answer is read as an x only when the right answer is the x of a point that this very curve
// has (a zero, a summit, a level reached, a crossing). Otherwise there is nothing to draw.

import type { ManipSpec } from '../../content/types';
import { parseNumber } from '../grading/mathparse';
import { val, type Axes, type Values } from './base';
import { image } from './maths';
import { found, mainCurve, measured } from './mathsFigure';
import { decimalsOf, frNumber, withUnit } from './scale';

/** A numeric answer refused, with what the question expected. */
export interface Tried {
  given: string;
  right: string;
  tolerance: string;
  unite: string | null;
}

export interface Attempt {
  x: number;
  y: number;
  goal: number | null;      // the height to reach; null for a summit
  inside: boolean;          // on the part of the axis that is drawn
  text: string;
}

const KINDS = ['antecedent', 'racines', 'seuil', 'sommet', 'compare'];

function numberOf(raw: string, unite: string | null): number | null {
  try {
    const value = parseNumber(raw, unite).toFloat();
    return Number.isFinite(value) ? value : null;
  } catch {
    return null;
  }
}

/** The right answer is this x, or this x rounded: at the precision it is written with, or up to the next whole one (« en quelle année »). */
function isRoundingOf(right: number, x: number, tolerance: number): boolean {
  const digits = decimalsOf(right);
  const gap = Math.abs(right - x);
  return gap <= Math.max(tolerance, 0.5 * 10 ** -digits, 1e-9) + 1e-9 || (digits === 0 && !Number.isInteger(x) && gap < 1);
}

function wanted(spec: ManipSpec, right: number, tolerance: number): { kind: string; x: number[]; goal: number | null } | null {
  const asked = spec.masquer.filter((name) => KINDS.includes(name));
  const kinds = asked.length > 0 ? asked : KINDS;
  const f = mainCurve(spec, spec.valeurs);
  if (kinds.includes('compare') && spec.compare && !spec.masquer.includes('compare')) {
    const gap = (x: number) => Math.abs(image(f, x) - image(spec.compare!, x)) / Math.max(1, Math.abs(image(f, x)));
    if (gap(right) <= 1e-6 && gap(right + 0.01 * Math.max(1, Math.abs(right))) > 1e-6) return { kind: 'compare', x: [right], goal: image(spec.compare, right) };
  }
  const points = found(spec, spec.valeurs);
  for (const kind of kinds) {
    const xs = points.find((item) => item.id === kind)?.points ?? [];
    if (!xs.some((p) => isRoundingOf(right, p.x, tolerance))) continue;
    return { kind, x: xs.map((p) => p.x), goal: kind === 'sommet' ? null : xs[0]!.y };
  }
  return null;
}

export function attemptOn(spec: ManipSpec, values: Values, axes: Axes, tried: readonly Tried[]): Attempt | null {
  if (spec.modele !== 'fonction' || spec.masquer.includes('image') || spec.sans?.includes('image')) return null;
  // The student tunes the curve itself: the answer may be a slope or a price, not an x.
  if (spec.curseurs.some((s) => s.nom !== 'x' && s.nom !== 'niveau')) return null;
  // Another curve than the one of the question: the answer has no place on it.
  if (Object.keys(spec.valeurs).some((name) => name !== 'x' && val(values, name) !== val(spec.valeurs, name))) return null;
  for (const one of tried) {
    const [x, right] = [numberOf(one.given, one.unite), numberOf(one.right, one.unite)];
    if (x === null || right === null || (one.unite && spec.unites['x'] && one.unite !== spec.unites['x'])) continue;
    const goal = wanted(spec, right, Number(one.tolerance) || 0);
    const f = mainCurve(spec, spec.valeurs);
    const y = image(f, x);
    if (!goal || !Number.isFinite(y)) continue;
    const said = withUnit(frNumber(x), spec.unites['x']);
    const inside = x >= axes.x.min - 1e-9 && x <= axes.x.max + 1e-9;
    if (!inside) {
      return { x, y, goal: goal.goal, inside, text: `Ta réponse, ${said}, sort du dessin, qui va de ${frNumber(axes.x.min)} à ${withUnit(frNumber(axes.x.max), spec.unites['x'])}.` };
    }
    const height = (v: number) => { const m = measured(v, spec.unites['y'] ?? ''); return `${m.exact ? '' : 'environ '}${m.text}`; };
    let text: string;
    if (goal.kind === 'sommet') {
      const step = (axes.x.max - axes.x.min) / 1e4;
      const climbs = image(f, x + step) > image(f, x - step);
      const top = val(spec.valeurs, 'a') < 0;
      if (goal.x.some((it) => Math.abs(it - x) < 1e-9)) continue;
      text = `Avec ta réponse, ${said}, la courbe ${climbs ? (top ? 'monte encore' : 'remonte déjà') : top ? 'redescend déjà' : 'descend encore'}.`;
    } else if (goal.kind === 'compare' && Math.abs(y - image(spec.compare!, x)) > 1e-6 * Math.max(1, Math.abs(y))) {
      text = `Avec ta réponse, ${said}, les courbes sont à ${height(y)} et ${height(image(spec.compare!, x))}\u202f: elles ne se croisent pas là.`;
    } else if (goal.kind === 'compare' || Math.abs(y - goal.goal!) <= 1e-9 * Math.max(1, Math.abs(y))) {
      text = `Avec ta réponse, ${said}, la courbe est bien à ${height(y)}. Relis quelle valeur est demandée.`;
    } else {
      text = `Avec ta réponse, ${said}, la courbe est à ${height(y)}. Tu cherches ${height(goal.goal!)}.`;
    }
    return { x, y, goal: goal.kind === 'compare' ? image(spec.compare!, x) : goal.goal, inside, text };
  }
  return null;
}
