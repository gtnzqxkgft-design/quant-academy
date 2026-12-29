// The arrows of the « manipuler » figures and the plane they are drawn in: the same scale both ways, so that lengths,
// angles and areas can be compared.

import { useState, type PointerEvent } from 'react';
import type { ManipSlider } from '../../../content/types';
import { snap, type Axes } from '../../../engine/manip/base';
import type { Vec } from '../../../engine/manip/motion';
import { frNumber, ticks, type Axis } from '../../../engine/manip/scale';
import { gutter, holdPage, scaler, type Box } from './frame';

export interface Plane {
  box: Box;
  x: (value: number) => number;
  y: (value: number) => number;
  at: (v: Vec) => Vec;
  unit: number;               // pixels for 1
  lines: (axis: Axis) => number[];     // a line of the grid for each whole number, when they are far enough apart
}

/** `top`: the room kept over the plane. */
export function plane(axes: Axes, width: number, height: number, top = 20): Plane {
  const left = gutter([axes.y]);
  const room = { w: width - left - 14, h: height - top - 26 };
  const unit = Math.min(room.w / (axes.x.max - axes.x.min), room.h / (axes.y.max - axes.y.min));
  const w = unit * (axes.x.max - axes.x.min);
  const h = unit * (axes.y.max - axes.y.min);
  const box: Box = { left: left + (room.w - w) / 2, right: left + (room.w + w) / 2, top: top + (room.h - h) / 2, bottom: top + (room.h + h) / 2 };
  const x = scaler(axes.x, box.left, box.right);
  const y = scaler(axes.y, box.bottom, box.top);
  return { box, x, y, unit, at: (v) => ({ x: x(v.x), y: y(v.y) }), lines: (axis) => (unit >= 13 ? ticks({ ...axis, step: 1 }) : ticks(axis)) };
}

export function Arrow({ from, to, tone, dashed = false, thick = false, head = 9 }: {
  from: Vec; to: Vec; tone: string; dashed?: boolean; thick?: boolean; head?: number;
}) {
  const length = Math.hypot(to.x - from.x, to.y - from.y);
  if (length < 1) return null;
  const size = Math.min(head, length * 0.6);
  const [ux, uy] = [(to.x - from.x) / length, (to.y - from.y) / length];
  const base = { x: to.x - ux * size, y: to.y - uy * size };
  const half = size * 0.42;
  return (
    <g className="qm-arrow" data-tone={tone} data-dashed={dashed ? 'true' : undefined} data-thick={thick ? 'true' : undefined}>
      <line x1={from.x} y1={from.y} x2={base.x} y2={base.y} />
      <path d={`M${to.x} ${to.y}L${base.x - uy * half} ${base.y + ux * half}L${base.x + uy * half} ${base.y - ux * half}Z`} />
    </g>
  );
}

function toSegment(p: Vec, from: Vec, to: Vec): number {
  const [dx, dy] = [to.x - from.x, to.y - from.y];
  const length = dx * dx + dy * dy;
  const k = length === 0 ? 0 : Math.min(1, Math.max(0, ((p.x - from.x) * dx + (p.y - from.y) * dy) / length));
  return Math.hypot(p.x - from.x - k * dx, p.y - from.y - k * dy);
}

/** Where the names of the arrows go: beyond the tip when there is room, else around it, inside the grid and
 * away from the arrows and from the other names. */
export function placeNames(o: Vec, arrows: readonly { id: string; tip: Vec; half: number }[], extra: readonly (readonly [Vec, Vec])[], box: Box): Map<string, Vec> {
  const segments: (readonly [Vec, Vec])[] = [...arrows.map((arrow) => [o, arrow.tip] as const), ...extra];
  const placed: { at: Vec; half: number }[] = [];
  const out = new Map<string, Vec>();
  for (const { id, tip, half } of arrows) {
    const outward = Math.hypot(tip.x - o.x, tip.y - o.y) < 1 ? -Math.PI / 4 : Math.atan2(tip.y - o.y, tip.x - o.x);
    let best = { at: tip, score: -Infinity };
    for (let k = 0; k < 12; k += 1) {
      const angle = outward + (k * Math.PI) / 6;
      const q = { x: tip.x + Math.cos(angle) * (14 + half), y: tip.y + Math.sin(angle) * 23 };
      const out1 = Math.max(0, box.left + half + 2 - q.x, q.x - (box.right - half + 8)) + Math.max(0, box.top + 8 - q.y, q.y - (box.bottom - 8));
      const clear = Math.min(24, ...segments.map(([from, to]) => toSegment(q, from, to) - half * 0.4),
        ...placed.map((other) => Math.max(Math.abs(other.at.x - q.x) - other.half - half + 10, Math.abs(other.at.y - q.y) - 10)));
      const score = clear - out1 * 10 + Math.cos(angle - outward) * 7;
      if (score > best.score) best = { at: q, score };
    }
    placed.push({ at: best.at, half });
    out.set(id, best.at);
  }
  return out;
}

/** The grid, the two axes and their numbers. */
export function Ground({ axes, plane: { box, x, y, lines } }: { axes: Axes; plane: Plane }) {
  const [ox, oy] = [x(0), y(0)];
  // A narrow plane: one number out of two or three, so that they do not touch.
  const every = Math.max(1, Math.ceil(17 / Math.abs(x(axes.x.step) - ox)));
  const across = ticks(axes.x).filter((k) => Math.round(k / axes.x.step) % every === 0);
  return (
    <g>
      <rect className="qm-plan" x={box.left} y={box.top} width={box.right - box.left} height={box.bottom - box.top} rx={8} />
      {lines(axes.x).map((k) => <line key={`v${k}`} className="qm-grid" x1={x(k)} x2={x(k)} y1={box.top} y2={box.bottom} />)}
      {lines(axes.y).map((k) => <line key={`h${k}`} className="qm-grid" x1={box.left} x2={box.right} y1={y(k)} y2={y(k)} />)}
      <line className="qm-axis" x1={box.left} x2={box.right} y1={oy} y2={oy} />
      <line className="qm-axis" x1={ox} x2={ox} y1={box.top} y2={box.bottom} />
      {across.map((k) => <text key={k} className="qm-tick" x={x(k)} y={box.bottom + 16} textAnchor="middle">{frNumber(k)}</text>)}
      {ticks(axes.y).map((k) => <text key={k} className="qm-tick" x={box.left - 7} y={y(k) + 4} textAnchor="end">{frNumber(k)}</text>)}
      <text className="qm-title" x={box.right + 12} y={oy - 6} textAnchor="end">x</text>
      <text className="qm-title" x={ox + 7} y={box.top - 6}>y</text>
    </g>
  );
}

/** The tip of an arrow that can be pulled: `onPull` receives the place of the finger in the drawing. */
export function Handle({ at, tone, onPull }: { at: Vec; tone: string; onPull: (px: number, py: number) => void }) {
  const [used, setUsed] = useState(false);
  const drag = (event: PointerEvent<SVGCircleElement>) => {
    if (event.type === 'pointermove' && !event.currentTarget.hasPointerCapture(event.pointerId)) return;
    if (event.type === 'pointerdown') {
      event.currentTarget.setPointerCapture(event.pointerId);
      setUsed(true);
    }
    const frame = event.currentTarget.ownerSVGElement?.getBoundingClientRect();
    if (frame) onPull(event.clientX - frame.left, event.clientY - frame.top);
  };
  return (
    <g>
      <g className="qm-prise" data-tone={tone} data-used={used ? 'true' : undefined} transform={`translate(${at.x} ${at.y})`}>
        <circle className="qm-halo" r={20} />
        <circle className="qm-grip" r={14} />
      </g>
      <circle className="qm-hit" ref={holdPage} cx={at.x} cy={at.y} r={22} onPointerDown={drag} onPointerMove={drag} />
    </g>
  );
}

/** The settings of the two sliders that put the tip of an arrow the nearest to a place of the drawing. */
export function settingsAt({ box, axes }: { box: Box; axes: Axes }, across: ManipSlider | undefined, up: ManipSlider | undefined, px: number, py: number): Record<string, number> {
  const out: Record<string, number> = {};
  if (across) out[across.nom] = snap(across, axes.x.min + ((px - box.left) / (box.right - box.left)) * (axes.x.max - axes.x.min));
  if (up) out[up.nom] = snap(up, axes.y.min + ((box.bottom - py) / (box.bottom - box.top)) * (axes.y.max - axes.y.min));
  return out;
}

/** A letter with its small arrow, as vectors are written at school. */
export function VecName({ x, y, text, tone }: { x: number; y: number; text: string; tone: string }) {
  return (
    <g className="qm-vecname" data-tone={tone} transform={`translate(${x} ${y})`}>
      {[...text].map((letter, k) => {
        const at = (k - (text.length - 1) / 2) * 11;
        return (
          <g key={k} transform={`translate(${at} 0)`}>
            <text textAnchor="middle" y={4}>{letter}</text>
            {letter !== '+' && <path d="M-4.5 -8H4M1.5 -10.5L4.5 -8L1.5 -5.5" />}
          </g>
        );
      })}
    </g>
  );
}
