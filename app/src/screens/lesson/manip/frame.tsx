// What the figures of the « manipuler » card share: the box with its axes and grid, the scale of an axis, the dot.

import type { ReactNode } from 'react';
import type { ManipSpec } from '../../../content/types';
import { describe, type Values } from '../../../engine/manip/figure';
import { share, ticks, tickText, type Axis } from '../../../engine/manip/scale';

export interface FigureProps {
  spec: ManipSpec;
  values: Values;
  width: number;
  height: number;
  open: boolean;              // answered: hidden values are shown
  set?: (changes: Record<string, number>) => void;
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

/** Two axes, their grid and their titles. `foot`: write the instants under the drawing. */
export function Frame({ box, tx, ty, x, y, titleX, titleY, foot = true }: {
  box: Box; tx: Axis; ty: Axis; x: (v: number) => number; y: (v: number) => number; titleX: string; titleY: string; foot?: boolean;
}) {
  const xs = ticks(tx);
  const ys = ticks(ty);
  const zero = !ty.log && ty.min <= 0 && ty.max >= 0;
  return (
    <g>
      {xs.map((k) => <line key={`v${k}`} className="qm-grid" x1={x(k)} x2={x(k)} y1={box.top} y2={box.bottom} />)}
      {ys.map((k) => <line key={`h${k}`} className="qm-grid" x1={box.left} x2={box.right} y1={y(k)} y2={y(k)} />)}
      {ys.map((k) => <text key={`t${k}`} className="qm-tick" x={box.left - 7} y={y(k) + 4} textAnchor="end">{tickText(ty, k)}</text>)}
      {foot && xs.map((k) => <text key={`f${k}`} className="qm-tick" x={x(k)} y={box.bottom + 17} textAnchor="middle">{tickText(tx, k)}</text>)}
      <line className="qm-axis" x1={box.left} x2={box.left} y1={box.top - 4} y2={box.bottom} />
      <line className="qm-axis" x1={box.left} x2={box.right + 4} y1={zero ? y(0) : box.bottom} y2={zero ? y(0) : box.bottom} />
      <text className="qm-title" x={0} y={box.top - 11}>{titleY}</text>
      {foot && <text className="qm-title" x={box.right + 6} y={box.bottom + 33} textAnchor="end">{titleX}</text>}
    </g>
  );
}

/** A dot with a ring of the card's colour, so that it stays readable on a line. */
export function Dot({ x, y, tone, r = 5.5 }: { x: number; y: number; tone: string; r?: number }) {
  return <circle className="qm-dot" data-tone={tone} cx={x} cy={y} r={r} />;
}

export function clampTo(axis: Axis, value: number): number {
  return Math.min(axis.max, Math.max(axis.min, value));
}

export function Svg({ spec, values, width, height, open, children }: FigureProps & { children: ReactNode }) {
  return (
    <svg className="qm-svg" width={width} height={height} viewBox={`0 0 ${width} ${height}`} role="img"
      aria-label={describe(spec, values, open)}>
      {children}
    </svg>
  );
}
