// What the figures of the « manipuler » card share, so that they all look alike: the scene with its soft zones and
// its scale, the thick dot, the handle that is pulled with a finger and the dark bubble that says its value.

import { useLayoutEffect, useRef, useState, type PointerEvent, type ReactNode } from 'react';
import type { Attempt } from '../../../engine/manip/attempt';
import type { ManipSpec } from '../../../content/types';
import { describe, hasSecond, readouts, slider, snap, val, type Values } from '../../../engine/manip/figure';
import type { Vec } from '../../../engine/manip/motion';
import { share, ticks, tickText, type Axis } from '../../../engine/manip/scale';

export interface FigureProps {
  spec: ManipSpec;
  values: Values;
  width: number;
  height: number;
  open: boolean;              // answered: hidden values are shown
  set?: (changes: Record<string, number>) => void;
  attempt?: Attempt | null;    // the wrong answer, put back on the curve
}

const TEXT = 6.9;             // width of a character at 12 px (tabular figures)

export function textWidth(text: string): number {
  return text.length * TEXT;
}

export interface Box {
  left: number;
  right: number;
  top: number;
  bottom: number;
}

export function scaler(axis: Axis, from: number, to: number): (value: number) => number {
  return (value) => from + share(axis, value) * (to - from);
}

/** Room for the tick labels on the left. */
export function gutter(axes: readonly Axis[]): number {
  return Math.min(64, Math.max(26, 10 + Math.max(...axes.flatMap((axis) => ticks(axis).map((k) => textWidth(tickText(axis, k)))))));
}

/** Room on the right for the half of the last tick label that goes past the axis. */
export function margin(axis: Axis): number {
  const last = ticks(axis).filter((k) => k > axis.max - (axis.max - axis.min) * 0.06).pop();
  return Math.max(14, last === undefined ? 0 : textWidth(tickText(axis, last)) / 2 + 2);
}

/** The two soft zones of a scene: over zero, and under it. */
function Zones({ box, zero }: { box: Box; zero: number }) {
  return (
    <g>
      <rect x={box.left} y={box.top} width={box.right - box.left} height={Math.max(0, zero - box.top)} fill="url(#qm-plus)" />
      <rect x={box.left} y={zero} width={box.right - box.left} height={Math.max(0, box.bottom - zero)} fill="url(#qm-moins)" />
    </g>
  );
}

/** Does this axis have values on both sides of zero? Then the scene has its two zones. */
export function crosses(axis: Axis): boolean {
  return !axis.log && axis.min < 0 && axis.max > 0;
}

/** Room under a scene: its numbers, and the name of the axis when no slider says it. */
export function footOf(titleX: string): number {
  return titleX.length > 2 ? 40 : 23;
}

/** A scene: its zones, the line of zero with its marks, the numbers and the titles. `foot`: write the numbers of the
 * horizontal axis. `zones`: false when the figure has zones of its own. */
export function Frame({ box, tx, ty, x, y, titleX, titleY, foot = true, zones = true }: {
  box: Box; tx: Axis; ty: Axis; x: (v: number) => number; y: (v: number) => number; titleX: string; titleY: string; foot?: boolean; zones?: boolean;
}) {
  const xs = ticks(tx);
  const ys = ticks(ty);
  const zero = !ty.log && ty.min <= 0 && ty.max >= 0;
  const base = zero ? y(0) : box.bottom;
  return (
    <g>
      {zones && crosses(ty) && <Zones box={box} zero={y(0)} />}
      {ys.map((k) => <line key={`h${k}`} className="qm-grid" x1={box.left} x2={box.right} y1={y(k)} y2={y(k)} />)}
      {ys.map((k) => <text key={`t${k}`} className="qm-tick" x={box.left - 7} y={y(k) + 4} textAnchor="end">{tickText(ty, k)}</text>)}
      {foot && xs.map((k) => <text key={`f${k}`} className="qm-tick" x={x(k)} y={box.bottom + 17} textAnchor="middle">{tickText(tx, k)}</text>)}
      <path className="qm-axis" d={`M${box.left} ${base}H${box.right}${xs.map((k) => `M${x(k)} ${base - 4}v8`).join('')}`} />
      {titleY && <text className="qm-title" x={0} y={box.top - 10}>{titleY}</text>}
      {foot && titleX && (titleX.length > 2 ? <text className="qm-title" x={box.right + 6} y={box.bottom + 34} textAnchor="end">{titleX}</text>
        : <text className="qm-title" x={box.right - 1} y={base - 8} textAnchor="end">{titleX}</text>)}
    </g>
  );
}

/** A dot with a ring of the card's colour, so that it stays readable on a line. */
export function Dot({ x, y, tone, r = 7 }: { x: number; y: number; tone: string; r?: number }) {
  return <circle className="qm-dot" data-tone={tone} cx={x} cy={y} r={r} />;
}

// ---- the value said by the figure ---------------------------------------------------------------------

/** The value written in the dark bubble: it is not written a second time under the figure. */
export function bubbleId(spec: ManipSpec): string | null {
  switch (spec.modele) {
    case 'fonction': return 'x' in spec.valeurs ? 'image' : null;
    case 'position': case 'acceleration': return hasSecond(spec) ? null : 'x';
    case 'frequence': return spec.famille === 'pari' ? 'moyenne' : 'frequence';
    case 'loi': return spec.cote ? 'cumul' : null;
    case 'secante': return 'taux';
    default: return null;
  }
}

/** Its text; null when the question asks for it and is not answered yet. */
export function bubbleText(spec: ManipSpec, values: Values, open: boolean): string | null {
  const id = bubbleId(spec);
  const shown = id === null ? undefined : readouts(spec, values, open).find((r) => r.id === id);
  if (!shown || shown.text === null || shown.text === '–') return null;
  return `${spec.modele === 'secante' ? 'taux ' : ''}${shown.exact ? '' : '≈ '}${shown.text}`;
}

const NARROW_SIGNS = /[\s\u00a0\u202f,.()|]/;

function bubbleWidth(text: string): number {
  return [...text].reduce((sum, sign) => sum + (NARROW_SIGNS.test(sign) ? 5.2 : 10.4), 20);
}

/** The dark bubble: over its dot, or under it when there is no room or when something else is there (`away`: heights
 * to keep clear). `beside`: on a line with the dot, on this side of it. */
export function Bubble({ at, id, text, box, width, height, away = [], beside }: {
  at: Vec; id: string | null; text: string | null; box: Box; width: number; height: number; away?: readonly number[]; beside?: 1 | -1;
}) {
  const mark = useRef<SVGGElement>(null);
  // The bubble moves with the hand: a name it would cover is not drawn while it is there.
  useLayoutEffect(() => {
    const svg = mark.current?.ownerSVGElement;
    if (!svg) return undefined;
    const under = mark.current!.getBoundingClientRect();
    const covered = [...svg.querySelectorAll('text')].filter((el) => {
      if (mark.current!.contains(el)) return false;
      const r = el.getBoundingClientRect();
      return Math.min(r.right, under.right) - Math.max(r.left, under.left) > 1 && Math.min(r.bottom, under.bottom) - Math.max(r.top, under.top) > 2;
    });
    covered.forEach((el) => el.setAttribute('data-sous', ''));
    return () => covered.forEach((el) => el.removeAttribute('data-sous'));
  });
  if (text === null) return null;
  const w = bubbleWidth(text);
  const inside = (x: number) => Math.min(width - w / 2, Math.max(box.left + w / 2 + 2, x));
  let place = { x: inside(at.x), y: at.y };
  if (beside) {
    const reach = 36 + w / 2;
    const fits = (way: number) => Math.abs(inside(at.x + way * reach) - at.x) > w / 2 + 14;
    place.x = inside(at.x + (fits(beside) ? beside : -beside) * reach);
  } else {
    const cost = (y: number) => (y < 15 || y > height - 15 ? 100 : 0) + (y - 15 < box.top - 24 ? 5 : 0) + away.filter((other) => Math.abs(other - y) < 24).length * 10 + (y > at.y ? 1 : 0);
    const [over, under] = [at.y - 39, at.y + 39];
    place = { x: place.x, y: Math.min(height - 15, Math.max(15, cost(over) <= cost(under) ? over : under)) };
  }
  return (
    <g ref={mark} className="qm-bulle" data-valeur={id ?? undefined} transform={`translate(${place.x} ${place.y})`}>
      <rect x={-w / 2} y={-15} width={w} height={30} rx={11} />
      <text y={6.5} textAnchor="middle">{text}</text>
    </g>
  );
}

// ---- what is pulled ---------------------------------------------------------------------------------------

/** The value of an axis at a place of the drawing. */
export function valueAt(axis: Axis, from: number, to: number, px: number): number {
  const k = Math.min(1, Math.max(0, (px - from) / (to - from)));
  return axis.log ? axis.min * (axis.max / axis.min) ** k : axis.min + k * (axis.max - axis.min);
}

/** A slider that is also a handle of the figure. */
export interface Pull {
  name: string;
  at: Vec;
  tone: string;
  way: 'x' | 'y';
  to: (at: Vec) => number;    // the value for a place of the finger
  r?: number;
}

/** The sliders that a figure lets pull: the others keep their own line under it. */
export function pulled(spec: ManipSpec, name: string): boolean {
  if (!slider(spec, name)) return false;
  switch (spec.modele) {
    case 'fonction': return name === 'x' || name === 'niveau';
    case 'position': case 'acceleration': return name === 't';
    case 'loi': return name === 'seuil' && spec.cote !== undefined;
    case 'secante': case 'limite': return true;
    case 'frequence': return name === 'n';
    default: return false;
  }
}

/** A finger on a handle pulls it, not the page (touch-action is not read inside an SVG). */
export function holdPage(element: SVGElement | null): (() => void) | undefined {
  if (!element) return undefined;
  const hold = (event: Event) => event.preventDefault();
  element.addEventListener('touchstart', hold, { passive: false });
  return () => element.removeEventListener('touchstart', hold);
}

/** The round handle, with its halo that calls the finger once or twice. */
export function Grip({ at, tone, r = 13, used = false }: { at: Vec; tone: string; r?: number; used?: boolean }) {
  return (
    <g className="qm-prise" data-tone={tone} data-used={used ? 'true' : undefined} transform={`translate(${at.x} ${at.y})`}>
      <circle className="qm-halo" r={r + 11} />
      <circle className="qm-dot qm-prise-point" data-tone={tone} r={r} />
    </g>
  );
}

/** The handles of a scene. The whole scene answers too: a tap brings the nearest handle there, a finger that slides
 * sideways takes it along; a finger that goes up or down scrolls the page and changes nothing. */
export function Pulls({ spec, values, box, list, set, children }: {
  spec: ManipSpec; values: Values; box: Box; list: readonly Pull[]; set: FigureProps['set']; children?: ReactNode;
}) {
  const [used, setUsed] = useState(false);
  const held = useRef<{ name: string; from: Vec; before: number; live: boolean } | null>(null);
  const shown = list.filter((pull) => slider(spec, pull.name));
  if (!set || shown.length === 0) return <>{children}</>;
  const place = (event: PointerEvent<SVGGElement>): Vec => {
    const frame = event.currentTarget.ownerSVGElement!.getBoundingClientRect();
    return { x: event.clientX - frame.left, y: event.clientY - frame.top };
  };
  const send = (at: Vec) => {
    const pull = shown.find((one) => one.name === held.current?.name);
    if (pull) set({ [pull.name]: snap(slider(spec, pull.name)!, pull.to(at)) });
  };
  const down = (event: PointerEvent<SVGGElement>) => {
    if (event.button !== 0 || held.current) return;
    const at = place(event);
    const own = (event.target as Element).getAttribute('data-pull');
    const far = (pull: Pull) => (shown.some((one) => one.way !== pull.way) ? Math.hypot(pull.at.x - at.x, pull.at.y - at.y) : Math.abs(pull.at[pull.way] - at[pull.way]));
    const pull = shown.find((one) => one.name === own) ?? [...shown].sort((p, q) => far(p) - far(q))[0]!;
    held.current = { name: pull.name, from: at, before: val(values, pull.name), live: own !== null || event.pointerType === 'mouse' };
    if (held.current.live) event.currentTarget.setPointerCapture(event.pointerId);
    if (own === null && held.current.live) send(at);
    setUsed(true);
  };
  const move = (event: PointerEvent<SVGGElement>) => {
    const now = held.current;
    if (!now) return;
    const at = place(event);
    if (!now.live) {
      if (Math.abs(at.x - now.from.x) < 6) return;
      now.live = true;
      event.currentTarget.setPointerCapture(event.pointerId);
    }
    send(at);
  };
  const up = (event: PointerEvent<SVGGElement>) => {
    const now = held.current;
    const at = place(event);
    if (now && !now.live && Math.hypot(at.x - now.from.x, at.y - now.from.y) < 10) send(at);
    held.current = null;
  };
  const cancel = () => {
    const now = held.current;
    if (now?.live) set({ [now.name]: now.before });
    held.current = null;
  };
  return (
    <g className="qm-pulls" onPointerDown={down} onPointerMove={move} onPointerUp={up} onPointerCancel={cancel}>
      <rect className="qm-toucher" x={box.left - 8} y={box.top} width={box.right - box.left + 16} height={box.bottom - box.top} />
      {shown.map((pull) => <Grip key={pull.name} at={pull.at} tone={pull.tone} r={pull.r} used={used} />)}
      {children}
      {shown.map((pull) => <circle key={pull.name} className="qm-hit" ref={holdPage} data-pull={pull.name} cx={pull.at.x} cy={pull.at.y} r={24} />)}
    </g>
  );
}

export function clampTo(axis: Axis, value: number): number {
  return Math.min(axis.max, Math.max(axis.min, value));
}

export function Svg({ spec, values, width, height, open, children }: FigureProps & { children: ReactNode }) {
  return (
    <svg className="qm-svg" width={width} height={height} viewBox={`0 0 ${width} ${height}`} role="img"
      aria-label={describe(spec, values, open)}>
      <defs>
        <linearGradient id="qm-plus" x1="0" y1="0" x2="0" y2="1"><stop className="qm-plus" offset="0" /><stop className="qm-plus" data-pale="true" offset="1" /></linearGradient>
        <linearGradient id="qm-moins" x1="0" y1="0" x2="0" y2="1"><stop className="qm-moins" data-pale="true" offset="0" /><stop className="qm-moins" offset="1" /></linearGradient>
        <linearGradient id="qm-sous" x1="0" y1="0" x2="0" y2="1"><stop className="qm-sous" offset="0" /><stop className="qm-sous" data-pale="true" offset="1" /></linearGradient>
      </defs>
      {children}
    </svg>
  );
}
