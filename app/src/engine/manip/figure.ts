// What a « manipuler » figure shows for given settings: axes that hold every setting (they never move while a
// slider does), the values written beside the drawing, and the description read by a screen reader. Values the
// question asks for (`masquer`) are left out here, in one place. Pure functions of the spec.

import type { ManipSpec } from '../../content/types';
import * as analysis from './analyseFigure';
import {
  axis, corners, isAnalysis, isMaths, labelText, slider, val, type Axes, type Label, type Readout, type Tone, type Values,
} from './base';
import * as maths from './mathsFigure';
import { accelerated, add, norm, simulate, stepCount, turningPoint, uniform, type Vec } from './motion';
import { decimalsOf, fixedAxis, frComputed, frNumber, withUnit } from './scale';

export { isAnalysis, isMaths, labelText, rank, settingAt, slider, snap, steps, val, type Axes, type Label, type Readout, type Tone, type Values } from './base';

/** The models that have their own module; null for those of motion, which are here. */
function own(spec: ManipSpec): typeof maths | typeof analysis | null {
  return isMaths(spec) ? maths : isAnalysis(spec) ? analysis : null;
}

export function hasSecond(spec: ManipSpec): boolean {
  return spec.modele === 'position' ? 'x0b' in spec.valeurs : spec.modele === 'vecteurs' && 'bx' in spec.valeurs;
}

/** The slider that « Lancer » moves by itself: the time, or the number of repetitions. */
export function runner(spec: ManipSpec): string | null {
  const name = spec.modele === 'frequence' ? 'n' : own(spec) ? '' : 't';
  return slider(spec, name) ? name : null;
}

// ---- axes -------------------------------------------------------------------------------------------

export function timeEnd(spec: ManipSpec): number {
  return spec.axes['t_max'] ?? 1;
}

/** Is the motion drawn beyond the instant shown? Not while the student moves the time to answer: the crossing or
 * the stop would be read before any gesture. */
export function ahead(spec: ManipSpec, open: boolean): boolean {
  return open || slider(spec, 't') === undefined;
}

const UNIT_WORDS: Readonly<Record<string, string>> = { s: 'seconde', min: 'minute', h: 'heure', j: 'jour', ans: 'an' };

/** The note over the track: how far apart in time its marks are. */
export function traceNote(step: number, unit: string): string {
  return step === 1 && unit ? `une trace par ${UNIT_WORDS[unit] ?? unit}` : `une trace toutes les ${withUnit(frNumber(step), unit)}`;
}

export function axesOf(spec: ManipSpec): Axes {
  const other = own(spec);
  if (other) return other.axesOf(spec);
  const end = timeEnd(spec);
  const t = { ...fixedAxis(0, end, 6) };
  if (spec.modele === 'vecteurs') {
    const xs = [0];
    const ys = [0];
    for (const c of corners(spec)) {
      xs.push(val(c, 'ax'), val(c, 'bx'), val(c, 'ax') + val(c, 'bx'));
      ys.push(val(c, 'ay'), val(c, 'by'), val(c, 'ay') + val(c, 'by'));
    }
    return { t, x: axis(spec, 'x', xs, 10), y: axis(spec, 'y', ys, 10) };
  }
  if (spec.modele === 'position') {
    const xs = [0];
    for (const c of corners(spec, ['t'])) {
      xs.push(val(c, 'x0'), uniform(val(c, 'x0'), val(c, 'v'), end));
      if (hasSecond(spec)) xs.push(val(c, 'x0b'), uniform(val(c, 'x0b'), val(c, 'vb'), end));
    }
    const x = axis(spec, 'x', xs, 5);
    return { t, x, y: x };
  }
  const xs = [0];
  const vs = [0];
  for (const c of corners(spec, ['t', 'dt'])) {
    const [x0, v0, a] = [val(c, 'x0'), val(c, 'v0'), val(c, 'a')];
    const turn = turningPoint(v0, a, end);
    for (const instant of [0, end, ...(turn === null ? [] : [turn])]) {
      const m = accelerated(x0, v0, a, instant);
      xs.push(m.x);
      vs.push(m.v);
    }
    if (spec.modele === 'pas_a_pas') {
      const s = slider(spec, 'dt');
      for (const dt of s ? [s.min, s.max] : [val(c, 'dt')]) xs.push(...simulate(x0, v0, a, dt, end).map((p) => p.x));
    }
  }
  return { t, x: axis(spec, 'x', xs, 5), y: axis(spec, 'v', vs, 4) };
}

// ---- names --------------------------------------------------------------------------------------------

export function objectName(spec: ManipSpec, which: 'a' | 'b'): string {
  return spec.noms[which] ?? (which === 'a' ? 'A' : 'B');
}

/** Name of a quantity: its sign and its words (« vitesse v »), and the object it belongs to. */
export function labelOf(spec: ManipSpec, name: string): Label {
  const other = own(spec);
  if (other) return other.labelOf(spec, name);
  const x = spec.lettre;
  if (spec.modele === 'vecteurs') {
    const which = name[0] === 'b' ? 'b' : 'a';
    const across = name.endsWith('x');
    return { sign: which, sub: across ? 'x' : 'y', words: across ? 'horizontale' : 'verticale', tone: which };
  }
  const two = hasSecond(spec);
  const of = (which: 'a' | 'b', words: string) => (two ? `${words}, ${objectName(spec, which)}` : words);
  const tone: Tone = 'a';
  switch (name) {
    case 'x0': return { sign: two ? '' : x, sub: two ? '' : '0', words: of('a', 'départ'), tone };
    case 'x0b': return { sign: '', sub: '', words: of('b', 'départ'), tone: 'b' };
    case 'v': return { sign: two ? '' : 'v', sub: '', words: of('a', 'vitesse'), tone };
    case 'vb': return { sign: '', sub: '', words: of('b', 'vitesse'), tone: 'b' };
    case 'v0': return { sign: 'v', sub: '0', words: 'vitesse de départ', tone };
    case 'a': return { sign: 'a', sub: '', words: 'accélération', tone };
    case 't': return { sign: 't', sub: '', words: 'instant', tone: 'neutre' };
    default: return { sign: 'Δt', sub: '', words: 'pas de temps', tone };
  }
}

export function unitOf(spec: ManipSpec, name: string): string {
  if (spec.modele === 'vecteurs') return spec.unites['x'] ?? '';
  if (name === 't' || name === 'dt') return spec.unites['t'] ?? '';
  if (name === 'v' || name === 'vb' || name === 'v0') return spec.unites['v'] ?? '';
  if (name === 'a') return spec.unites['a'] ?? '';
  return spec.unites['x'] ?? '';
}

/** The setting of a quantity, written with the decimals of its slider: '2,5 m/s' (its width stays the same). */
export function settingText(spec: ManipSpec, name: string, value: number): string {
  const other = own(spec);
  if (other) return other.settingText(spec, name, value);
  const s = slider(spec, name);
  const digits = s ? Math.max(decimalsOf(s.pas), decimalsOf(s.min)) : undefined;
  return withUnit(frNumber(value, digits), unitOf(spec, name));
}

// ---- values beside the figure ---------------------------------------------------------------------------

function computed(value: number, unit: string, digits = 2): { text: string; exact: boolean } {
  const { text, exact } = frComputed(value, digits);
  return { text: withUnit(text, unit), exact };
}

/** The fixed quantities worth a line: the ones no slider sets, zeros of a default left out. */
function givens(spec: ManipSpec): string[] {
  const order = ['x0', 'v', 'x0b', 'vb', 'v0', 'a', 'dt', 't'];
  return order.filter((name) => name in spec.valeurs && !slider(spec, name)
    && !((name === 'x0' || name === 'v0') && spec.modele !== 'position' && spec.valeurs[name] === 0)
    && !(name === 't' && spec.valeurs[name] === 0));
}

/** The fixed quantities, one short text each: 'accélération a : −9,81 m/s²'. A single mobile has them among its
 * values (readouts), two mobiles in their table, vectors on their line. */
export function givenTexts(spec: ManipSpec, values: Values, open = false): string[] {
  const other = own(spec);
  if (other) return other.givenTexts(spec, values, open);
  if (spec.modele === 'vecteurs' || spec.modele === 'position') return [];
  return givens(spec).map((name) => `${labelText(labelOf(spec, name))}\u202f: ${!open && spec.masquer.includes(name) ? '?'
    : withUnit(frNumber(val(values, name)), unitOf(spec, name))}`);
}

/** The values written beside the figure. `open`: the question is answered, nothing is hidden any more. */
export function readouts(spec: ManipSpec, values: Values, open = false): Readout[] {
  const other = own(spec);
  if (other) return other.readouts(spec, values, open);
  const hidden = (name: string) => !open && spec.masquer.includes(name);
  const out: Readout[] = [];
  const push = (id: string, label: string, tone: Tone, shown: { text: string; exact: boolean }) => out.push(
    { id, label, tone, text: hidden(id) ? null : shown.text, exact: shown.exact });
  const [ux, uv] = [spec.unites['x'] ?? '', spec.unites['v'] ?? ''];
  const x = spec.lettre;
  const t = val(values, 't');
  if (spec.modele === 'position') {
    const two = hasSecond(spec);
    for (const name of two ? [] : givens(spec)) {
      push(name, labelText(labelOf(spec, name)), labelOf(spec, name).tone,
        { text: withUnit(frNumber(val(values, name)), unitOf(spec, name)), exact: true });
    }
    push('x', two ? `position, ${objectName(spec, 'a')}` : `position ${x}`, 'a', computed(uniform(val(values, 'x0'), val(values, 'v'), t), ux));
    if (two) push('xb', `position, ${objectName(spec, 'b')}`, 'b', computed(uniform(val(values, 'x0b'), val(values, 'vb'), t), ux));
  } else if (spec.modele === 'acceleration') {
    const m = accelerated(val(values, 'x0'), val(values, 'v0'), val(values, 'a'), t);
    push('v', 'vitesse v', 'a', computed(m.v, uv));
    out.push({ id: 'aire', label: 'aire sous v', tone: 'neutre', text: hidden('x') ? null : computed(m.area, ux).text,
      exact: computed(m.area, ux).exact });
    push('x', `position ${x}`, 'a', computed(m.x, ux));
  } else if (spec.modele === 'pas_a_pas') {
    const end = timeEnd(spec);
    const points = simulate(val(values, 'x0'), val(values, 'v0'), val(values, 'a'), val(values, 'dt'), end);
    const last = points[points.length - 1]!;
    const exact = accelerated(val(values, 'x0'), val(values, 'v0'), val(values, 'a'), end).x;
    push('exact', 'exact', 'neutre', computed(exact, ux, 3));
    push('calcule', 'pas à pas', 'a', computed(last.x, ux, 3));
    push('ecart', 'écart', 'b', computed(Math.abs(last.x - exact), ux, 3));
  }
  return out;
}

export interface MobileRow {
  id: 'a' | 'b';
  name: string;
  cells: { id: string; text: string | null; exact: boolean }[];    // start, speed, position
}

/** The lines of the table of two mobiles. */
export function mobileRows(spec: ManipSpec, values: Values, open = false): MobileRow[] {
  const position = readouts(spec, values, open);
  const cell = (name: string) => ({ id: name, exact: true,
    text: !open && spec.masquer.includes(name) ? null : settingText(spec, name, val(values, name)) });
  return ([['a', 'x0', 'v', 'x'], ['b', 'x0b', 'vb', 'xb']] as const).map(([id, x0, v, x]) => {
    const now = position.find((r) => r.id === x)!;
    return { id, name: objectName(spec, id), cells: [cell(x0), cell(v), { id: x, text: now.text, exact: now.exact }] };
  });
}

export interface VectorRow {
  id: 'a' | 'b' | 'somme';
  tone: Tone;
  name: string | null;        // name given by the author: « vent »
  parts: string | null;       // '(3 ; −4)', null when hidden
  norm: string | null;
  exact: boolean;
}

/** The lines of the vectors table: components and norm of a, b and their sum. */
export function vectorRows(spec: ManipSpec, values: Values, open = false): VectorRow[] {
  const hidden = (name: string) => !open && spec.masquer.includes(name);
  const unit = spec.unites['x'] ?? '';
  const row = (id: VectorRow['id'], v: Vec, hiddenX: boolean, hiddenY: boolean, hiddenNorm: boolean): VectorRow => {
    const n = computed(norm(v), unit);
    return {
      id, tone: id, name: id === 'somme' ? null : spec.noms[id] ?? null,
      parts: hiddenX && hiddenY ? null : `(${hiddenX ? '?' : frNumber(v.x)}\u202f; ${hiddenY ? '?' : frNumber(v.y)})`,
      norm: hiddenNorm ? null : n.text, exact: n.exact,
    };
  };
  const a = { x: val(values, 'ax'), y: val(values, 'ay') };
  const rows = [row('a', a, hidden('ax'), hidden('ay'), hidden('norme_a'))];
  if (hasSecond(spec)) {
    const b = { x: val(values, 'bx'), y: val(values, 'by') };
    rows.push(row('b', b, hidden('bx'), hidden('by'), hidden('norme_b')));
    rows.push(row('somme', add(a, b), hidden('somme'), hidden('somme'), hidden('norme_somme')));
  }
  return rows;
}

// ---- words ---------------------------------------------------------------------------------------------

function way(v: number): string {
  return v > 0 ? 'une droite qui monte' : v < 0 ? 'une droite qui descend' : 'une droite horizontale';
}

/** The drawing in words (its text alternative). It never says a hidden value. */
export function describe(spec: ManipSpec, values: Values, open = false): string {
  const other = own(spec);
  if (other) return other.describe(spec, values, open);
  const hidden = (name: string) => !open && spec.masquer.includes(name);
  const upper = (text: string) => text.charAt(0).toLocaleUpperCase('fr') + text.slice(1);
  const until = ahead(spec, open) ? '' : ', tracé jusqu\'à l\'instant montré';
  const say = (name: string, words: string) => (hidden(name) ? '' : ` ${words} ${withUnit(frNumber(val(values, name)), unitOf(spec, name))}`);
  const { t, x } = axesOf(spec);
  const times = `de 0 à ${withUnit(frNumber(t.max), spec.unites['t'])}`;
  const places = `de ${frNumber(x.min)} à ${withUnit(frNumber(x.max), spec.unites['x'])}`;
  if (spec.modele === 'vecteurs') {
    const rows = vectorRows(spec, values, open).map((row) => {
      const who = row.id === 'somme' ? 'somme a + b' : `vecteur ${row.id}${row.name ? ` (${row.name})` : ''}`;
      return `${who}${row.parts ? ` ${row.parts}` : ''}`;
    });
    return `Repère du plan : ${rows.join(', ')}.${hasSecond(spec) ? ' La somme se lit en plaçant b au bout de a.' : ''}`;
  }
  if (spec.modele === 'position') {
    const one = (which: 'a' | 'b', x0: string, v: string) => {
      const who = hasSecond(spec) ? objectName(spec, which) : 'le mobile';
      return `${who} :${say(x0, 'départ en') || ' départ non écrit'}, ${way(val(values, v))}${say(v, 'à')}`;
    };
    const lines = [one('a', 'x0', 'v'), ...(hasSecond(spec) ? [one('b', 'x0b', 'vb')] : [])];
    return `Axe des positions ${places} et graphe de la position ${times}${until}. ${upper(lines.join(' ; '))}. Instant${say('t', 'montré :') || ' non écrit'}.`;
  }
  const a = val(values, 'a');
  if (spec.modele === 'acceleration') {
    return `Deux graphes ${times}${until.replace('tracé', 'tracés')} : la vitesse, ${way(a)}${say('v0', 'depuis')}, avec l'aire sous la droite jusqu'à l'instant${say('t', 'choisi :')} ; `
      + `la position, ${a === 0 ? 'une droite' : 'une courbe en arc de parabole'}, ${places}.`;
  }
  const n = stepCount(val(values, 'dt'), timeEnd(spec));
  return `Graphe de la position ${times} : la courbe exacte, et ${n} ${n > 1 ? 'pas calculés' : 'pas calculé'} l'un après l'autre${say('dt', 'avec un pas de')}. `
    + 'L\'écart est le segment entre les deux derniers points.';
}

/** The values that changed, in one line for a screen reader. */
export function spokenValues(spec: ManipSpec, values: Values, open = false): string {
  if (spec.modele === 'vecteurs') {
    return vectorRows(spec, values, open).map((row) => `${row.id === 'somme' ? 'a + b' : row.id} : ${row.parts ?? 'composantes à trouver'}, `
      + `norme ${row.norm === null ? 'à trouver' : `${row.exact ? '' : 'environ '}${row.norm}`}`).join(' ; ');
  }
  return readouts(spec, values, open).map((r) => `${r.label} : ${r.text === null ? 'à trouver' : `${r.exact ? '' : 'environ '}${r.text}`}`).join(' ; ');
}
