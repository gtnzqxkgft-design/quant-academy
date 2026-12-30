// What the figures « fonction », « loi » and « frequence » show for given settings: axes, names, values beside the
// drawing, marks on it, and the description read by a screen reader. A value the question asks for (`masquer`), or
// that lies on the part of a curve not drawn yet, is left out here, for the drawing and for the words alike.

import type { ManipSpec } from '../../content/types';
import {
  axis, corners, labelText, slider, span, val, type Axes, type Label, type Mark, type Readout, type Tone, type Values,
} from './base';
import {
  breaks, deviation, discriminant, image, lawOf, limit, mean, solve, summit, tail, totals, type Chance, type Fn, type Side, type Solutions,
} from './maths';
import type { Vec } from './motion';
import { clean, decimalsOf, fixedAxis, frComputed, frNumber, logAxis, niceAxis, withUnit, type Axis } from './scale';

const NARROW = '\u202f';

function isHidden(spec: ManipSpec, name: string, open: boolean): boolean {
  return !open && spec.masquer.includes(name);
}

/** A value that this figure never shows (`sans`): the student has not met it yet. */
function isOut(spec: ManipSpec, name: string): boolean {
  return spec.sans?.includes(name) ?? false;
}

// ---- fonction: the curves ---------------------------------------------------------------------------------

export function mainCurve(spec: ManipSpec, values: Values): Fn {
  return { famille: spec.famille!, valeurs: values, ...(spec.type ? { type: spec.type } : {}) };
}

/** The curve that never moves; null when there is none, or while the question hides it. */
export function otherCurve(spec: ManipSpec, open: boolean): Fn | null {
  return spec.compare && !isHidden(spec, 'compare', open) ? spec.compare : null;
}

/** Up to which x the curve is drawn. While the student moves x to answer, the rest would be the answer. */
export function drawnTo(spec: ManipSpec, values: Values, open: boolean): number {
  return !open && spec.trace !== 'complet' && slider(spec, 'x') ? val(values, 'x') : spec.axes['x_max'] ?? 1;
}

// ---- axes ---------------------------------------------------------------------------------------------------

function functionAxes(spec: ManipSpec): Axes {
  const [low, high] = [spec.axes['x_min'] ?? 0, spec.axes['x_max'] ?? 1];
  const x = fixedAxis(low, high, 5);
  const ys: number[] = spec.echelle === 'log' || spec.famille === 'logarithme' ? [] : [0];
  const reach = (f: Fn) => {
    const xs = [...Array.from({ length: 25 }, (_, k) => low + ((high - low) * k) / 24), ...breaks(f).filter((b) => b >= low && b <= high)];
    ys.push(...xs.map((at) => image(f, at)).filter(Number.isFinite));
  };
  for (const c of corners(spec, ['x'])) {
    reach(mainCurve(spec, c));
    if ('niveau' in c) ys.push(c['niveau']!);
  }
  if (spec.compare) reach(spec.compare);
  if (spec.echelle !== 'log') return { t: x, x, y: axis(spec, 'y', ys, 5) };
  const chosen = spec.axes['y_min'] !== undefined && spec.axes['y_max'] !== undefined;
  const [bottom, top] = chosen ? [spec.axes['y_min']!, spec.axes['y_max']!] : span(ys);
  return { t: x, x, y: logAxis(bottom, top, !chosen) };
}

/** A bar of a law under this probability has no height on a figure. */
const SEEN = 1e-4;

function lawAxes(spec: ManipSpec): Axes {
  const laws = corners(spec, ['seuil']).map((c) => lawOf(spec, c));
  // The bars that can be seen, and every threshold that the slider can reach: a law of 100 trials with a small p
  // lies in its first values, the rest of the axis would be empty.
  const s = slider(spec, 'seuil');
  const ends = spec.famille !== 'binomiale' || !('seuil' in spec.valeurs) ? [] : s ? [s.min, s.max] : [val(spec.valeurs, 'seuil')];
  const xs = [...laws.flatMap((law) => law.filter((c) => c.p >= SEEN).map((c) => c.x)), ...ends];
  // A binomial bar is highest at one of the extreme settings of n and p. When it towers over the bars of the
  // opening (p near 0 or 1), the axis stops lower: that bar is cut and its value written on it.
  const highest = (law: readonly Chance[]) => Math.max(...law.map((c) => c.p));
  const top = spec.axes['y_max'] ?? Math.min(Math.max(...laws.map(highest)), 2 * highest(lawOf(spec, spec.valeurs)));
  const [low, high] = span(xs);
  const x = spec.famille === 'binomiale' ? fixedAxis(low, high, 6) : niceAxis(low, high, 6);
  return { t: x, x, y: spec.axes['y_max'] === undefined ? niceAxis(0, top, 4) : fixedAxis(0, top, 4) };
}

/** From which repetition the axis holds the curve: the first ones jump from 0 to 1. */
const SETTLED = 10;

function drawAxes(spec: ManipSpec): Axes {
  const s = slider(spec, 'n');
  const sums = totals(spec);
  const most = s ? s.max : sums.length - 1;
  const x = fixedAxis(0, most, 5);
  const reached = sums.map((sum, k) => (k === 0 ? 0 : sum / k)).slice(Math.min(SETTLED, Math.ceil(most / 4)));
  return { t: x, x, y: axis(spec, 'y', [0, limit(spec), ...reached], 5) };
}

export function axesOf(spec: ManipSpec): Axes {
  return spec.modele === 'fonction' ? functionAxes(spec) : spec.modele === 'loi' ? lawAxes(spec) : drawAxes(spec);
}

// ---- names ----------------------------------------------------------------------------------------------------

const TRIALS: Readonly<Record<string, string>> = { piece: 'lancers', de: 'lancers', urne: 'tirages', pari: 'paris' };

export function curveName(spec: ManipSpec, which: 'a' | 'b'): string {
  return spec.noms[which] ?? (which === 'a' ? 'f' : 'g');
}

export function axisTitle(spec: ManipSpec, which: 'x' | 'y'): string {
  const unit = spec.unites[which];
  const words = spec.noms[which];
  if (which === 'y') return words ? `${words}${unit ? ` (${unit})` : ''}` : `f(${spec.lettre})${unit ? ` en ${unit}` : ''}`;
  return `${words ? `${words} ` : ''}${spec.lettre}${unit ? ` (${unit})` : ''}`;
}

/** The event that « frequence » counts: 'pile', '6', '2, 4, 6'. */
export function eventName(spec: ManipSpec): string {
  return spec.noms['a'] ?? (spec.issues ?? []).filter((issue) => issue.favorable).map((issue) => issue.nom).join(', ');
}

/** « 6 », never cut at its marks. */
export function quoted(text: string): string {
  return `«\u00a0${text}\u00a0»`;
}

export function labelOf(spec: ManipSpec, name: string): Label {
  const label = (words: string, sign = '', tone: Tone = 'a', sub = ''): Label => ({ sign, sub, words, tone });
  if (spec.modele === 'frequence') return label((spec.experience ? undefined : TRIALS[spec.famille ?? '']) ?? 'répétitions', 'n');
  switch (name) {
    case 'x': return label(spec.noms['x'] ?? '', spec.lettre, 'neutre');
    case 'm': return label('pente', 'm');
    case 'p': return spec.modele === 'loi' ? label('probabilité', 'p') : label('ordonnée à l\'origine', 'p');
    case 'n': return label('répétitions', 'n');
    case 'u0': return label('valeur de départ', 'u', 'a', '0');
    case 'taux': return label('taux');
    case 'k': return spec.famille === 'option' ? label('prix d\'exercice', 'K') : label('coefficient', 'k');
    case 'a': case 'b': case 'c': return label('coefficient', name);
    case 'seuil': case 'niveau': return label(name, '', 'neutre');
    default: return label(name);                          // base, prime, mise
  }
}

function unitOf(spec: ManipSpec, name: string): string {
  if (spec.modele === 'loi') return name === 'seuil' || name === 'mise' ? spec.unites['x'] ?? '' : '';
  if (spec.modele === 'frequence') return '';
  if (name === 'x' || (name === 'k' && spec.famille === 'option')) return spec.unites['x'] ?? '';
  return ['u0', 'prime', 'niveau'].includes(name) || (name === 'p' && spec.famille === 'affine') || (name === 'c' && spec.famille === 'trinome')
    ? spec.unites['y'] ?? '' : '';
}

export function settingText(spec: ManipSpec, name: string, value: number): string {
  const s = slider(spec, name);
  const by = name === 'taux' ? 100 : 1;                   // a rate is read as a percentage: 0,05 is « 5 % »
  const digits = s ? Math.max(decimalsOf(clean(s.pas * by)), decimalsOf(clean(s.min * by))) : undefined;
  return withUnit(frNumber(clean(value * by), digits), name === 'taux' ? '%' : unitOf(spec, name));
}

// ---- formulas ---------------------------------------------------------------------------------------------------

export interface Formula {
  text: string;
  sup?: string;               // written above the line, after the text
}

/** ' + 3' or ' − 3', nothing for 0. */
function plus(value: number | null, after = ''): string {
  if (value === null) return ` + ?${after}`;
  if (value === 0) return '';
  const size = Math.abs(value);
  return ` ${value < 0 ? '−' : '+'} ${size === 1 && after ? '' : frNumber(size)}${after}`;
}

/** The first term: '2x', '−x', '?x'. */
function times(value: number | null, after: string): string {
  if (value === null) return `?${after}`;
  return `${value === 1 ? '' : value === -1 ? '−' : frNumber(value)}${after}`;
}

/** The expression of a curve with its settings: 'f(x) = 2x + 1'. A hidden setting is written « ? ». */
export function formula(f: Fn, letter: string, name: string, hidden: (name: string) => boolean): Formula {
  const v = (key: string) => (hidden(key) ? null : val(f.valeurs, key));
  const start = `${name}(${letter}) = `;
  const sum = (terms: string) => ({ text: start + (terms.replace(/^ \+ /, '').replace(/^ − /, '−') || '0') });
  switch (f.famille) {
    case 'affine': return sum(`${v('m') === 0 ? '' : times(v('m'), letter)}${plus(v('p'))}`);
    case 'trinome': return sum(`${v('a') === 0 ? '' : times(v('a'), `${letter}²`)}${plus(v('b'), letter)}${plus(v('c'))}`);
    case 'exponentielle': {
      const [u0, rate] = [v('u0'), v('taux')];
      return { text: `${start}${u0 === null ? '?' : frNumber(u0)} × ${rate === null ? '?' : frNumber(clean(1 + rate))}`, sup: letter };
    }
    case 'logarithme': {
      if ('k' in f.valeurs) return { text: start + (v('k') === 0 ? '0' : times(v('k'), `${v('k') !== null && Math.abs(v('k')!) === 1 ? '' : NARROW}ln(${letter})`)) };
      return { text: v('base') === 10 ? `${start}log(${letter})` : `${start}ln(${letter}) / ln(${v('base') === null ? '?' : frNumber(v('base')!)})` };
    }
    case 'cout': return { text: `${start}${v('a') === null ? '?' : frNumber(v('a')!)} / ${letter} + ${times(v('b'), letter)}` };
    default: {
      const k = v('k') === null ? '?' : frNumber(v('k')!);
      return { text: `${start}max(${f.type === 'put' ? `${k} − ${letter}` : `${letter} − ${k}`}${NARROW}; 0)${v('prime') === null ? ' − ?' : plus(-v('prime')!)}` };
    }
  }
}

/** The expressions under the figure: the curve that moves, then the other one. */
export function formulas(spec: ManipSpec, values: Values, open: boolean): Formula[] {
  if (spec.modele !== 'fonction' || isOut(spec, 'formule')) return [];
  const other = otherCurve(spec, open);
  return [formula(mainCurve(spec, values), spec.lettre, 'f', (name) => isHidden(spec, name, open)),
    ...(other ? [formula(other, spec.lettre, 'g', () => false)] : [])];
}

const EXPERIMENTS: Readonly<Record<string, string>> = { urne: 'tirages avec remise', pari: 'paris indépendants' };

function experiment(spec: ManipSpec): string {
  if (spec.experience) return spec.experience;
  if (spec.famille === 'piece') return spec.issues![0]!.proba === 0.5 ? 'pièce équilibrée' : 'pièce truquée';
  if (spec.famille === 'de') return `dé équilibré à ${spec.issues!.length} faces`;
  return EXPERIMENTS[spec.famille ?? ''] ?? '';
}

/** The fixed quantities that no formula says. */
export function givenTexts(spec: ManipSpec, values: Values, open: boolean): string[] {
  // The draws are written in the card: playing again shows the same ones, and the figure says so.
  if (spec.modele === 'frequence') return [experiment(spec), 'série enregistrée'];
  const names = spec.modele === 'loi' ? ['n', 'p', 'mise', 'seuil'] : ['x', 'niveau'];
  return names.filter((name) => name in spec.valeurs && !slider(spec, name) && !(name === 'mise' && spec.valeurs[name] === 0))
    .map((name) => `${labelText(labelOf(spec, name))}${NARROW}: ${isHidden(spec, name, open) ? '?' : settingText(spec, name, val(values, name))}`);
}

// ---- values and marks ---------------------------------------------------------------------------------------------

/** Three figures worth reading, whatever the size; money has two decimals. */
export function measured(value: number, unit: string): { text: string; exact: boolean } {
  const size = Math.abs(value);
  const { text, exact } = frComputed(value, unit === '€' || size >= 100 ? 2 : size >= 1 ? 3 : 4);
  return { text: withUnit(text, unit), exact };
}

/** A probability: never a rounded 0 or 1. */
function chance(p: number): { text: string; exact: boolean } {
  if (p > 0 && p < 0.00005) return { text: '< 0,0001', exact: true };
  if (p < 1 && p > 0.99995) return { text: '> 0,9999', exact: true };
  return frComputed(p, 4);
}

interface Found {
  id: string;
  label: string;
  points: Vec[];
  text: string;
  exact: boolean;
  mark: Mark;
}

/** The remarkable points of a curve: where it is zero, its summit, where it meets the level. */
export function found(spec: ManipSpec, values: Values): Found[] {
  const f = mainCurve(spec, values);
  const unit = spec.unites['x'] ?? '';
  const out: Found[] = [];
  const digits = Math.max(2, decimalsOf(axesOf(spec).x.step) + 1);
  const across = (x: number) => frComputed(x, digits);
  const where = (id: string, label: string, y: number, all: Solutions, none: string) => {
    const texts = all === 'infinite' ? [] : all.map(across);
    out.push({ id, label, mark: 'racine', points: all === 'infinite' ? [] : all.map((x) => ({ x, y })),
      text: all === 'infinite' ? 'une infinité' : texts.length === 0 ? none : withUnit(texts.map((t) => t.text).join(' et '), unit), exact: texts.every((t) => t.exact) });
  };
  if (spec.famille === 'affine') where('racines', spec.noms['zero'] ?? 'racine', 0, solve(f, 0), 'aucune');
  if (spec.famille === 'trinome') {
    where('racines', spec.noms['zero'] ?? 'racines', 0, solve(f, 0), 'aucune');
    const top = summit(f);
    const [x, y] = [frComputed(top?.x ?? 0, digits), frComputed(top?.y ?? 0)];
    out.push({ id: 'sommet', label: 'sommet', mark: 'sommet', points: top ? [top] : [], text: top ? `(${x.text}${NARROW}; ${y.text})` : 'aucun',
      exact: x.exact && y.exact });
  }
  if (spec.famille === 'option') where('seuil', 'gain nul à', 0, solve(f, 0), 'jamais');
  if ('niveau' in values) where('antecedent', `niveau atteint en ${spec.lettre} =`, val(values, 'niveau'), solve(f, val(values, 'niveau')), 'aucune valeur');
  return out.filter((item) => !isOut(spec, item.id));
}

/** Is a remarkable point written? Not when the question asks for it, nor beyond the part of the curve drawn. */
function told(spec: ManipSpec, values: Values, item: Found, open: boolean): boolean {
  const end = drawnTo(spec, values, open);
  return !isHidden(spec, item.id, open) && (end >= (spec.axes['x_max'] ?? 1) || item.points.every((p) => p.x <= end + 1e-9));
}

export interface MarkPoint {
  id: string;
  mark: Mark;
  at: Vec;
}

export function marks(spec: ManipSpec, values: Values, open: boolean): MarkPoint[] {
  return found(spec, values).filter((item) => told(spec, values, item, open))
    .flatMap((item) => item.points.map((at) => ({ id: item.id, mark: item.mark, at })));
}

const SIGNS: Readonly<Record<Side, string>> = { droite: '≥', gauche: '≤', egal: '=' };

export function readouts(spec: ManipSpec, values: Values, open = false): Readout[] {
  const out: Readout[] = [];
  const push = (id: string, label: string, shown: { text: string; exact: boolean }, tone: Tone = 'neutre', mark?: Mark, hide = false) => {
    if (isOut(spec, id)) return;
    out.push({ id, label, tone, text: hide || isHidden(spec, id, open) ? null : shown.text, exact: shown.exact, ...(mark ? { mark } : {}) });
  };
  if (spec.modele === 'fonction') {
    const unit = spec.unites['y'] ?? '';
    const x = val(values, 'x');
    if ('x' in values) {
      push('image', spec.noms['a'] ?? (spec.compare ? undefined : spec.noms['y']) ?? `f(${spec.lettre})`, measured(image(mainCurve(spec, values), x), unit), 'a', 'point');
      if (spec.compare) {
        const y = image(spec.compare, x);
        push('image_b', spec.noms['b'] ?? `g(${spec.lettre})`, Number.isFinite(y) ? measured(y, unit) : { text: 'n\'existe pas', exact: true }, 'b', 'point',
          otherCurve(spec, open) === null);
      }
    }
    if (spec.famille === 'trinome') push('delta', 'discriminant Δ', measured(discriminant(mainCurve(spec, values)), ''));
    for (const item of found(spec, values)) push(item.id, item.label, item, 'neutre', item.mark, !told(spec, values, item, open));
    return out;
  }
  if (spec.modele === 'loi') {
    const law = lawOf(spec, values);
    const unit = spec.unites['x'] ?? '';
    const short = (value: number) => { const { text, exact } = frComputed(value, 3); return { text: withUnit(text, unit), exact }; };
    push('esperance', 'espérance', short(mean(law)), 'neutre', 'esperance');
    push('ecart_type', 'écart-type', short(deviation(law)), 'neutre', 'ecart');
    if (spec.cote) push('cumul', `P(X ${SIGNS[spec.cote]} ${isHidden(spec, 'seuil', open) ? '?' : frNumber(val(values, 'seuil'))})`, chance(tail(law, val(values, 'seuil'), spec.cote)), 'a', 'point');
    return out;
  }
  const n = Math.floor(val(values, 'n'));
  const sum = totals(spec)[n] ?? 0;
  const unit = spec.unites['x'] ?? '';
  const ratio = n === 0 ? { text: '–', exact: true } : frComputed(sum / n, 3);
  const theory = frComputed(limit(spec), 3);
  if (spec.famille === 'pari') {
    push('total', 'gain total', { text: withUnit(frNumber(sum), unit), exact: true });
    push('moyenne', 'gain moyen', { text: n === 0 ? '–' : withUnit(ratio.text, unit), exact: ratio.exact }, 'a');
    push('esperance', 'espérance', { text: withUnit(theory.text, unit), exact: theory.exact }, 'b');
    return out;
  }
  push('effectif', `${quoted(eventName(spec))} obtenu`, { text: `${frNumber(sum)}\u00a0fois`, exact: true });
  push('frequence', 'fréquence', ratio, 'a');
  push('probabilite', 'probabilité', theory, 'b');
  return out;
}

// ---- words -----------------------------------------------------------------------------------------------------------

const SHAPES: Readonly<Record<string, string>> = {
  exponentielle: 'une courbe exponentielle', logarithme: 'une courbe logarithme', cout: 'une courbe en creux, qui descend puis remonte', option: 'une ligne brisée : plate d\'un côté du prix d\'exercice, inclinée de l\'autre',
};

function shape(f: Fn): string {
  if (f.famille === 'affine' || (f.famille === 'trinome' && val(f.valeurs, 'a') === 0)) {
    const m = val(f.valeurs, f.famille === 'affine' ? 'm' : 'b');
    return m > 0 ? 'une droite qui monte' : m < 0 ? 'une droite qui descend' : 'une droite horizontale';
  }
  if (f.famille === 'trinome') return `une parabole tournée vers le ${val(f.valeurs, 'a') > 0 ? 'haut' : 'bas'}`;
  if (f.famille === 'exponentielle') {
    const rate = val(f.valeurs, 'taux') * Math.sign(val(f.valeurs, 'u0'));
    return `${SHAPES['exponentielle']}${rate > 0 ? ' qui monte' : rate < 0 ? ' qui descend' : ', plate'}`;
  }
  return SHAPES[f.famille]!;
}

function range(shown: Axis, unit: string | undefined): string {
  return `de ${frNumber(shown.min)} à ${withUnit(frNumber(shown.max), unit)}`;
}

export function describe(spec: ManipSpec, values: Values, open = false): string {
  const { x, y } = axesOf(spec);
  if (spec.modele === 'fonction') {
    const other = otherCurve(spec, open);
    const [one, two] = [curveName(spec, 'a'), curveName(spec, 'b')];
    const until = drawnTo(spec, values, open) < x.max ? `, tracée jusqu'à la valeur de ${spec.lettre} montrée` : '';
    const level = 'niveau' in values ? ` Ligne horizontale au niveau ${isHidden(spec, 'niveau', open) ? 'à trouver' : settingText(spec, 'niveau', val(values, 'niveau'))}.` : '';
    return `Courbe de ${one} pour ${spec.lettre} ${range(x, spec.unites['x'])} : ${shape(mainCurve(spec, values))}${until}.`
      + `${other ? ` Seconde courbe, ${two} : ${shape(other)}, qui ne bouge pas.` : ''}${level}`
      + ` Axe vertical ${range(y, spec.unites['y'])}${y.log ? ', gradué par multiplications' : ''}.`;
  }
  if (spec.modele === 'loi') {
    const law = lawOf(spec, values);
    const top = law.reduce((best, c) => (c.p > best.p ? c : best), law[0]!);
    const part = spec.cote && !isHidden(spec, 'seuil', open) ? ` Les bâtons colorés sont ceux de P(X ${SIGNS[spec.cote]} ${frNumber(val(values, 'seuil'))}).` : '';
    const many = law.filter((c) => Math.abs(c.p - top.p) < 1e-12).length > 1;
    return `Diagramme en bâtons de ${law.length} valeurs, ${range({ ...x, min: law[0]!.x, max: law[law.length - 1]!.x }, spec.unites['x'])}.`
      + ` ${many ? 'Plusieurs bâtons ont la plus grande hauteur' : `Le plus haut est en ${withUnit(frNumber(top.x), spec.unites['x'])}`}.${part}`;
  }
  const what = spec.famille === 'pari' ? 'Gain moyen' : `Fréquence de ${quoted(eventName(spec))}`;
  const line = isHidden(spec, spec.famille === 'pari' ? 'esperance' : 'probabilite', open) ? ''
    : ` La ligne en tirets est ${spec.famille === 'pari' ? 'l\'espérance' : 'la probabilité'}.`;
  return `${what} après chaque répétition, de 0 à ${frNumber(x.max)}, tracé${spec.famille === 'pari' ? '' : 'e'} jusqu'au nombre de répétitions montré.${line}`;
}
