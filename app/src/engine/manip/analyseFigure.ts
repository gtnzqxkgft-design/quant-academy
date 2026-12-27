// What the figures « secante », « limite », « combinaison » and « matrice » show for given settings: axes, names, values
// beside the drawing, and the description read by a screen reader. A value the question asks for (`masquer`) is left out
// here, for the drawing and for the words alike.

import type { ManipSpec } from '../../content/types';
import { aligned, combine, dimension, exitOf, f, secant, sides, signedArea, transform } from './analyse';
import { axis, corners, labelText, slider, val, type Axes, type Label, type Readout, type Tone, type Values } from './base';
import type { Vec } from './motion';
import { clean, decimalsOf, fixedAxis, frComputed, frNumber, withUnit, type Axis } from './scale';

const NARROW = '\u202f';

/** Values that would say a hidden one: without the derivative, neither the tangent line nor what is read on it. */
const SAYS: Readonly<Record<string, readonly string[]>> = {
  approximation: ['derivee'], erreur: ['derivee'], ecart: ['limite'], image_1: ['a', 'c'], image_2: ['b', 'd'], image_v: ['a', 'b', 'c', 'd'],
};

export function isHidden(spec: ManipSpec, name: string, open: boolean): boolean {
  return !open && [name, ...(SAYS[name] ?? [])].some((it) => spec.masquer.includes(it));
}

/** A value that this figure never shows (`sans`): the student has not met it yet. */
export function isOut(spec: ManipSpec, name: string): boolean {
  return spec.sans?.includes(name) ?? false;
}

// ---- numbers ------------------------------------------------------------------------------------------------

const POWERS = '⁰¹²³⁴⁵⁶⁷⁸⁹';

/** A difference of two computed values: rounded, « ≈ » unless the rest is only what the machine rounds (`noise`), and
 * with a power of ten when it is tiny. */
export function frDifference(value: number, digits: number, noise: number): { text: string; exact: boolean } {
  const size = Math.abs(value);
  if (size <= noise) return { text: '0', exact: true };
  if (size >= 10 ** (1 - digits)) {
    const rounded = Number(value.toFixed(digits));
    const exact = Math.abs(value - rounded) <= noise;
    return { text: exact ? frNumber(rounded) : frNumber(rounded, digits), exact };
  }
  let power = Math.floor(Math.log10(size));
  let head = Number((value / 10 ** power).toFixed(1));
  if (Math.abs(head) >= 10) [head, power] = [head / 10, power + 1];
  return { text: `${frNumber(head)} × 10⁻${[...String(-power)].map((d) => POWERS[Number(d)]).join('')}`, exact: Math.abs(value - head * 10 ** power) <= noise };
}

function measured(value: number, unit: string, digits?: number): { text: string; exact: boolean } {
  const size = Math.abs(value);
  const { text, exact } = frComputed(value, digits ?? (size >= 100 ? 2 : size >= 1 ? 3 : 4));
  return { text: withUnit(text, unit), exact };
}

/** The coordinates of a point: '(2 ; −1,5)'. */
export function pair(p: Vec, digits = 3): string {
  return `(${frComputed(p.x, digits).text}${NARROW}; ${frComputed(p.y, digits).text})`;
}

// ---- axes ---------------------------------------------------------------------------------------------------

function curveAxes(spec: ManipSpec, more: readonly number[]): Axes {
  const [low, high] = [spec.axes['x_min']!, spec.axes['x_max']!];
  const x = fixedAxis(low, high, 5);
  const seen = Array.from({ length: 101 }, (_, k) => f(spec, low + ((high - low) * k) / 100)).filter(Number.isFinite);
  return { t: x, x, y: axis(spec, 'y', [...seen, ...more], 5) };
}

/** The band at its widest, around every limit the student can try. */
function bandEnds(spec: ManipSpec): number[] {
  const [l, e] = [slider(spec, 'limite'), slider(spec, 'epsilon')];
  const wide = e ? e.max : val(spec.valeurs, 'epsilon');
  return (l ? [l.min, l.max] : [val(spec.valeurs, 'limite')]).flatMap((at) => [at - wide, at + wide]);
}

/** Room for the points, and a little air around them; ends on whole ticks, one for each whole number at most. */
function planeAxes(spec: ManipSpec, points: readonly Vec[]): Axes {
  const [xs, ys] = [[0, ...points.map((p) => p.x)], [0, ...points.map((p) => p.y)]];
  const count = (reached: readonly number[], most: number) => Math.min(most, Math.max(3, Math.floor(Math.max(...reached) - Math.min(...reached))));
  const [x, y] = [axis(spec, 'x', xs, count(xs, 10)), axis(spec, 'y', ys, count(ys, 8))];
  return { t: x, x, y };
}

export function axesOf(spec: ManipSpec): Axes {
  if (spec.modele === 'secante') return curveAxes(spec, [0]);
  if (spec.modele === 'limite') {
    if (!spec.suite) return curveAxes(spec, bandEnds(spec));
    const x = fixedAxis(0, spec.axes['n_max']!, 5);
    const terms: number[] = [];
    for (let n = spec.axes['n_min']!; n <= spec.axes['n_max']!; n += 1) terms.push(f(spec, n));
    return { t: x, x, y: axis(spec, 'y', [...terms, ...bandEnds(spec)], 5) };
  }
  if (spec.modele === 'combinaison') {
    // The vectors, the target, the start, and the way to the target when there is one. A setting that goes farther is cut
    // at the edge: holding every setting would make the vectors tiny.
    const { u, v, target, first, second, sum } = combine(spec.valeurs);
    const det = u.x * v.y - u.y * v.x;
    const a = aligned(u, v) ? 0 : (target.x * v.y - target.y * v.x) / det;
    const b = aligned(u, v) ? 0 : (u.x * target.y - u.y * target.x) / det;
    return planeAxes(spec, [u, v, target, first, second, sum, { x: a * u.x, y: a * u.y }, { x: b * v.x, y: b * v.y }, { x: -1, y: -1 }, { x: 1, y: 1 }]);
  }
  // The far corner of the square counts for the start; with many sliders it may go past the edge: the arrows stay long.
  const far = { x: 1, y: 1 };
  const reached = [transform(spec.valeurs, far), ...corners(spec).flatMap((c) => [{ x: 1, y: 0 }, { x: 0, y: 1 }, ...(spec.curseurs.length < 3 ? [far] : []),
    ...('vx' in c ? [{ x: val(c, 'vx'), y: val(c, 'vy') }] : [])].map((p) => transform(c, p)))];
  const own = 'vx' in spec.valeurs ? [{ x: val(spec.valeurs, 'vx'), y: val(spec.valeurs, 'vy') }] : [];
  return planeAxes(spec, [...reached, ...own, { x: -1, y: -1 }, { x: 2, y: 2 }]);
}

// ---- names --------------------------------------------------------------------------------------------------

export function axisTitle(spec: ManipSpec, which: 'x' | 'y'): string {
  const unit = spec.unites[which];
  const words = spec.noms[which];
  if (which === 'x' && spec.suite) return 'rang n';
  if (which === 'x') return `${words ? `${words} ` : ''}${spec.lettre}${unit ? ` (${unit})` : ''}`;
  if (words) return `${words}${unit ? ` (${unit})` : ''}`;
  return `${spec.suite ? 'u(n)' : `f(${spec.lettre})`}${unit ? ` en ${unit}` : ''}`;
}

/** The two names of the coefficients: « a » and « b », or those of the course. */
export function coefficient(spec: ManipSpec, which: 'a' | 'b'): string {
  return spec.noms[which] ?? which;
}

export function labelOf(spec: ManipSpec, name: string): Label {
  const label = (words: string, sign: string, tone: Tone = 'neutre'): Label => ({ sign, sub: '', words, tone });
  if (spec.modele === 'secante') return name === 'a' ? label('point', 'a', 'a') : label('écart', 'h', 'b');
  if (spec.modele === 'combinaison') return label('coefficient', coefficient(spec, name as 'a' | 'b'), name as Tone);
  if (spec.modele === 'matrice') {
    return name[0] === 'v' ? label(name === 'vx' ? 'v, horizontale' : 'v, verticale', '')
      : label(`ligne ${'ab'.includes(name) ? 1 : 2}, colonne ${'ac'.includes(name) ? 1 : 2}`, name, 'ac'.includes(name) ? 'a' : 'b');
  }
  switch (name) {
    case 'limite': return label('limite', 'ℓ');
    case 'epsilon': return label('écart permis', 'ε', 'neutre');
    case 'delta': return label(`distance à ${frNumber(spec.en as number)}`, 'δ', 'a');
    default: return spec.suite ? label('rang', 'N', 'a') : label('à partir de', 'A', 'a');
  }
}

function unitOf(spec: ManipSpec, name: string): string {
  if (spec.modele === 'secante' || name === 'delta' || (name === 'rang' && !spec.suite)) return spec.unites['x'] ?? '';
  return name === 'limite' || name === 'epsilon' ? spec.unites['y'] ?? '' : '';
}

export function settingText(spec: ManipSpec, name: string, value: number): string {
  const s = slider(spec, name);
  const digits = s && !s.crans ? Math.max(decimalsOf(s.pas), decimalsOf(s.min)) : undefined;
  return withUnit(frNumber(value, digits), unitOf(spec, name));
}

// ---- values beside the figure ----------------------------------------------------------------------------------

/** The edges of the band, null when the question asks for one of the numbers that make it. */
export function band(spec: ManipSpec, values: Values, open: boolean): string | null {
  if (isHidden(spec, 'limite', open) || isHidden(spec, 'epsilon', open)) return null;
  const [limit, epsilon] = [val(values, 'limite'), val(values, 'epsilon')];
  const ends = [limit - epsilon, limit + epsilon].map((at) => frNumber(clean(at)));
  return `${withUnit(`de ${ends[0]} à ${ends[1]}`, spec.unites['y'])}`;
}

/** What the matrix does to the plane, in words. */
export function effect(values: Values): string {
  const left = dimension(values);
  if (left < 2) return left === 1 ? 'tout s\'écrase sur une droite' : 'tout s\'écrase sur un point';
  return signedArea(values) > 0 ? 'le carré garde son sens' : 'le carré est retourné';
}

/** The fixed quantities, and what no value says. */
export function givenTexts(spec: ManipSpec, values: Values, open: boolean): string[] {
  const fixed = (names: readonly string[]) => names.filter((name) => name in spec.valeurs && !slider(spec, name))
    .map((name) => `${labelText(labelOf(spec, name))}${NARROW}: ${isHidden(spec, name, open) ? '?' : settingText(spec, name, val(values, name))}`);
  if (spec.modele === 'secante') return fixed(['a']);
  if (spec.modele === 'matrice') {
    const v = 'vx' in values ? [`v${NARROW}: ${pair({ x: val(values, 'vx'), y: val(values, 'vy') })}`] : [];
    return [...v, ...(isHidden(spec, 'aire', open) || isOut(spec, 'aire') ? [] : [effect(values)])];
  }
  if (spec.modele === 'combinaison') return [];
  const edges = band(spec, values, open);
  return [...fixed(['limite', 'epsilon']), ...(edges ? [`bande${NARROW}: ${edges}${spec.bande === 'ouverte' ? ', bords exclus' : ''}`] : [])];
}

/** Where the student looks: 'n = 7', 'x ≈ 6,28'. */
function place(spec: ManipSpec, at: number): string {
  if (spec.suite) return `n = ${at}`;
  const { text, exact } = frComputed(at, 2);
  return `${spec.lettre} ${exact ? '=' : '≈'} ${text}`;
}

/** The words of the first term out of the band. */
export function exitText(spec: ManipSpec, values: Values): string {
  const at = exitOf(spec, values);
  if (at !== null) return spec.suite || spec.en === 'inf' ? place(spec, at) : `${place(spec, at)} (image ${frComputed(f(spec, at), 2).text})`;
  if (spec.suite) return `aucun jusqu'à n = ${spec.axes['n_max']}`;
  return spec.en === 'inf' ? `aucun jusqu'à ${spec.lettre} = ${frNumber(spec.axes['x_max']!)}` : 'aucun';
}

export function readouts(spec: ManipSpec, values: Values, open = false): Readout[] {
  const out: Readout[] = [];
  const push = (id: string, label: string, shown: { text: string; exact: boolean }, tone: Tone = 'neutre') => {
    if (!isOut(spec, id)) out.push({ id, label, tone, text: isHidden(spec, id, open) ? null : shown.text, exact: shown.exact });
  };
  if (spec.modele === 'secante') {
    const s = secant(spec, values);
    const unit = spec.unites['y'] ?? '';
    // One digit more for each zero of h: f(a) and f(a + h) must not look equal.
    const digits = Math.max(3, 2 - Math.floor(Math.log10(Math.abs(s.h))));
    const difference = (value: number, noise: number, of: string) => {
      const { text, exact } = frDifference(value, 4, noise);
      return { text: withUnit(text, of), exact };
    };
    if (!isOut(spec, 'image')) push('image', 'f(a)', measured(s.start, unit, digits), 'a');
    if (!isOut(spec, 'image')) push('image_h', 'f(a + h)', measured(s.end, unit, digits), 'a');
    push('taux', 'taux d\'accroissement', difference(s.rate, s.noise / Math.abs(s.h), spec.unites['taux'] ?? ''), 'b');
    push('derivee', 'nombre dérivé f′(a)', Number.isFinite(s.slope) ? difference(s.slope, 1e-12, spec.unites['taux'] ?? '') : { text: 'n\'existe pas', exact: true });
    if (spec.approximation) {
      const none = { text: 'n\'existe pas', exact: true };
      push('approximation', 'f(a) + f′(a) × h', Number.isFinite(s.line) ? measured(s.line, unit, digits) : none);
      push('erreur', 'erreur commise', Number.isFinite(s.error) ? difference(s.error, s.noise, unit) : none);
    }
    return out;
  }
  if (spec.modele === 'limite') {
    if ('rang' in values) {
      const [at, limit] = [val(values, 'rang'), val(values, 'limite')];
      const term = f(spec, at);
      push('terme', spec.suite ? 'terme de rang N' : 'f(A)', measured(term, spec.unites['y'] ?? ''), 'a');
      push('ecart', 'son écart à la limite', measured(Math.abs(term - limit), spec.unites['y'] ?? ''));
    }
    const what = spec.suite ? 'dès N, premier terme hors de la bande' : spec.en === 'inf' ? `dès A, premier ${spec.lettre} hors de la bande`
      : `${spec.lettre} à moins de δ, image hors de la bande`;
    push('sortie', what, { text: exitText(spec, values), exact: true }, 'b');
    return out;
  }
  if (spec.modele === 'combinaison') {
    const { sum, gap } = combine(values);
    push('resultat', `${coefficient(spec, 'a')}·u + ${coefficient(spec, 'b')}·v`, { text: pair(sum), exact: true });
    push('ecart', 'distance à la cible', gap < 1e-9 ? { text: '0, cible atteinte', exact: true } : measured(gap, '', 2));
    return out;
  }
  push('image_1', 'image de e₁', { text: pair(transform(values, { x: 1, y: 0 })), exact: true }, 'a');
  push('image_2', 'image de e₂', { text: pair(transform(values, { x: 0, y: 1 })), exact: true }, 'b');
  if ('vx' in values) {
    const v = { x: val(values, 'vx'), y: val(values, 'vy') };
    push('image_v', 'image de v', { text: pair(transform(values, v)), exact: true });
  }
  push('aire', 'aire signée', measured(clean(signedArea(values)), ''));
  return out;
}

export interface CombinationRow {
  id: 'a' | 'b' | 'somme' | 'cible';
  tone: Tone;
  factor: string | null;      // '−2', null when hidden
  vector: Vec | null;         // u or v
  text: string | null;        // the coordinates of the result, null when hidden
}

/** The lines of the table of « combinaison »: each vector times its coefficient, their sum, the target. */
export function combinationRows(spec: ManipSpec, values: Values, open: boolean): CombinationRow[] {
  const { u, v, target, first, second, sum } = combine(values);
  const row = (id: 'a' | 'b', vector: Vec, result: Vec): CombinationRow => ({ id, tone: id, vector,
    factor: isHidden(spec, id, open) ? null : frNumber(val(values, id)), text: isHidden(spec, id, open) ? null : pair(result) });
  return [row('a', u, first), row('b', v, second),
    { id: 'somme', tone: 'somme', factor: null, vector: null, text: isHidden(spec, 'resultat', open) ? null : pair(sum) },
    { id: 'cible', tone: 'neutre', factor: null, vector: null, text: pair(target) }];
}

// ---- words -------------------------------------------------------------------------------------------------------

function range(shown: Axis, unit: string | undefined): string {
  return `de ${frNumber(shown.min)} à ${withUnit(frNumber(shown.max), unit)}`;
}

/** The value of a quantity in a sentence, nothing when the question asks for it. */
function said(spec: ManipSpec, values: Values, name: string, open: boolean): string {
  return isHidden(spec, name, open) ? 'à trouver' : settingText(spec, name, val(values, name));
}

export function describe(spec: ManipSpec, values: Values, open = false): string {
  const { x, y } = axesOf(spec);
  if (spec.modele === 'secante') {
    const s = secant(spec, values);
    const tangent = isOut(spec, 'derivee') || isHidden(spec, 'derivee', open) ? ''
      : Number.isFinite(s.slope) ? ' En tirets, la tangente à la courbe au point d\'abscisse a.' : ' La courbe n\'a pas de tangente de pente finie en a.';
    const way = s.rate > s.noise ? 'qui monte' : s.rate < -s.noise ? 'qui descend' : 'horizontale';
    return `Courbe de la fonction pour ${spec.lettre} ${range(x, spec.unites['x'])}, axe vertical ${range(y, spec.unites['y'])}. `
      + `Une droite ${way}, la sécante, passe par les points de la courbe d'abscisses a (${said(spec, values, 'a', open)}) et a + h (h : ${said(spec, values, 'h', open)}).${tangent}`;
  }
  if (spec.modele === 'limite') {
    const what = spec.suite ? `Termes de la suite, de n = ${spec.axes['n_min']} à n = ${spec.axes['n_max']}` : `Courbe de la fonction pour ${spec.lettre} ${range(x, spec.unites['x'])}`;
    const edges = band(spec, values, open);
    const zone = 'delta' in values ? `les ${spec.lettre} à moins de δ (${said(spec, values, 'delta', open)}) de ${frNumber(spec.en as number)}${sides(spec).length > 1 ? '' : `, à ${spec.cote}`}`
      : `ce qui vient à partir de ${spec.suite ? 'N' : 'A'} (${said(spec, values, 'rang', open)})`;
    const out = isHidden(spec, 'sortie', open) ? '' : exitOf(spec, values) === null ? ' Rien de ce qui est coloré ne sort de la bande.' : ' Une partie de ce qui est coloré sort de la bande.';
    return `${what}, axe vertical ${range(y, spec.unites['y'])}. Une bande horizontale est centrée sur la limite${edges ? `, ${edges}` : ''}. En couleur, ${zone}.${out}`;
  }
  if (spec.modele === 'combinaison') {
    const { u, v, target } = combine(values);
    const [a, b] = [coefficient(spec, 'a'), coefficient(spec, 'b')];
    return `Repère du plan : vecteurs u ${pair(u)} et v ${pair(v)}, cible en ${pair(target)}. Bout à bout depuis l'origine : ${a} fois u (${a} : ${said(spec, values, 'a', open)}), `
      + `puis ${b} fois v (${b} : ${said(spec, values, 'b', open)}).${open && aligned(u, v) ? ' En tirets, la droite de u et v : tous les résultats sont dessus.' : ''}`;
  }
  const words = isHidden(spec, 'aire', open) || isOut(spec, 'aire') ? '' : ` ${effect(values).replace(/^./, (c) => c.toLocaleUpperCase('fr'))}.`;
  return `Repère du plan ${range(x, '')}, avec l'image de la grille et du carré unité. `
    + `Le premier vecteur de la base va en ${isHidden(spec, 'image_1', open) ? 'un point à lire' : pair(transform(values, { x: 1, y: 0 }))}, `
    + `le second en ${isHidden(spec, 'image_2', open) ? 'un point à lire' : pair(transform(values, { x: 0, y: 1 }))}.${words}`;
}
