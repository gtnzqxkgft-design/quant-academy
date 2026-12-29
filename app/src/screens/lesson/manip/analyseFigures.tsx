// The figures « secante », « limite », « combinaison » and « matrice » of the « manipuler » card (engine/manip/analyse.ts
// computes, engine/manip/analyseFigure.ts chooses what is shown). Same rules as figures.tsx: one unit of the drawing for
// one CSS pixel, axes that never move, names in full words beside the colours.

import type { ReactNode } from 'react';
import { aligned, branches, combine, dimension, exitOf, f, leaves, secant, sides, signedArea, transform } from '../../../engine/manip/analyse';
import { axisTitle, isHidden, isOut } from '../../../engine/manip/analyseFigure';
import { slider, val, type Axes } from '../../../engine/manip/base';
import type { Vec } from '../../../engine/manip/motion';
import { frComputed, frNumber } from '../../../engine/manip/scale';
import { Bubble, bubbleId, bubbleText, Dot, footOf, Frame, gutter, margin, pulled, Pulls, scaler, Svg, textWidth, valueAt, type Box, type FigureProps, type Pull } from './frame';
import { Legend, path } from './mathsFigures';
import { Arrow, Ground, Handle, placeNames, plane, settingsAt, VecName } from './vectors';

type Props = FigureProps & { axes: Axes };
type Scale = (value: number) => number;

/** What is drawn inside a frame, cut at its edges. */
function Inside({ id, box, by = 2, children }: { id: string; box: Box; by?: number; children: ReactNode }) {
  return (
    <g>
      <clipPath id={id}><rect x={box.left - by} y={box.top - by} width={box.right - box.left + 2 * by} height={box.bottom - box.top + 2 * by} /></clipPath>
      <g clipPath={`url(#${id})`}>{children}</g>
    </g>
  );
}

/** Far points are kept near the frame: a huge number is no path. */
function nearTo(y: Scale, box: Box): Scale {
  const far = box.bottom - box.top;
  return (value) => Math.min(box.bottom + far, Math.max(box.top - far, y(value)));
}

// ---- secante --------------------------------------------------------------------------------------------------

export function SecantFigure(props: Props) {
  const { spec, values, width, height, open, axes, set } = props;
  const s = secant(spec, values);
  const box: Box = { left: gutter([axes.y]), right: width - margin(axes.x), top: 44, bottom: height - footOf(axisTitle(spec, 'x')) };
  const [x, y] = [scaler(axes.x, box.left, box.right), scaler(axes.y, box.bottom, box.top)];
  const near = nearTo(y, box);
  const tall = axes.y.max - axes.y.min;
  const curve = branches(spec, axes.x.min, axes.x.max, tall);
  const across = (rate: number) => {                         // the whole line through A
    const [left, right] = [axes.x.min, axes.x.max].map((at) => s.start + rate * (at - s.a));
    return { x1: box.left, y1: y(left!), x2: box.right, y2: y(right!) };
  };
  const tangent = Number.isFinite(s.slope) && !isOut(spec, 'derivee') && !isHidden(spec, 'derivee', open);
  const [ax, ay, mx, my] = [x(s.a), y(s.start), x(s.a + s.h), y(s.end)];
  const side = s.h > 0 ? 1 : -1;
  const wide = Math.abs(mx - ax);
  const gap = Boolean(spec.approximation) && tangent && !isHidden(spec, 'erreur', open);
  const legs = wide > 10;
  // The rise is named on the outer side of the vertical leg, on two lines when one is too long, else nowhere.
  const free = (side > 0 ? box.right - mx : mx - box.left) + 4;
  const rise = [['f(a + h) − f(a)'], ['f(a + h)', '− f(a)']].find((lines) => Math.max(...lines.map(textWidth)) < free) ?? [];
  const under = s.end >= s.start && ay + 17 < box.bottom;     // the name of h, out of the triangle and off the numbers of the axis
  const turned = side > 0 && ax - 5 - textWidth('a') < box.left;       // no room for « a » on the left of the axis
  return (
    <Svg {...props}>
      <Legend y={12} items={[{ tone: 'a', text: 'courbe', className: 'qm-line' }, { tone: 'b', text: 'sécante', className: 'qm-line' },
        ...(tangent ? [{ tone: 'neutre', text: 'tangente', className: 'qm-line-other' }] : [])]} />
      <Frame box={box} tx={axes.x} ty={axes.y} x={x} y={y} titleX={axisTitle(spec, 'x')} titleY={axisTitle(spec, 'y')} />
      <Inside id="qm-clip-s" box={box}>
        {[[ax, ay], [mx, my]].map(([px, py], k) => <line key={k} className="qm-now" x1={px} x2={px} y1={Math.min(py!, box.bottom)} y2={box.bottom} />)}
        {curve.map((piece, k) => <path key={k} className="qm-line" data-tone="a" d={path(piece, x, near)} />)}
        <line className="qm-line qm-secant" data-tone="b" {...across(s.rate)} />
        {tangent && <line className="qm-line-other" data-tone="neutre" {...across(s.slope)} />}
        {legs && <path className="qm-slope" d={`M${ax} ${ay}H${mx}V${my}`} />}
        {gap && Math.abs(my - y(s.line)) > 1.5 && <g className="qm-gap"><line x1={mx} x2={mx} y1={near(s.line)} y2={near(s.end)} /></g>}
      </Inside>
      {wide > 30 && <text className="qm-slope-text" x={(ax + mx) / 2} y={ay + (under ? 15 : -7)} textAnchor="middle">h</text>}
      {gap ? Math.abs(my - y(s.line)) > 16 && (
        <text className="qm-slope-text" x={mx + (side > 0 && mx + 50 > box.right ? -8 : 8)} y={(my + y(s.line)) / 2 + 4} textAnchor={side > 0 && mx + 50 > box.right ? 'end' : 'start'}>erreur</text>
      ) : legs && Math.abs(my - ay) > 12 + 15 * rise.length && wide > 24 && rise.map((line, k) => (
        <text key={line} className="qm-slope-text" x={mx + side * 8} y={(my + ay) / 2 + 4 + 15 * (k - (rise.length - 1) / 2)} textAnchor={side > 0 ? 'start' : 'end'}>{line}</text>
      ))}
      {gap && <circle className="qm-mark" cx={mx} cy={y(s.line)} r={4.5} />}
      <Pulls spec={spec} values={values} box={box} set={set} list={[
        { name: 'a', at: { x: ax, y: near(s.start) }, tone: 'a', way: 'x', r: 10, to: (p) => valueAt(axes.x, box.left, box.right, p.x) },
        { name: 'h', at: { x: mx, y: near(s.end) }, tone: 'b', way: 'x', r: 10, to: (p) => valueAt(axes.x, box.left, box.right, p.x) - s.a },
      ]}>
        {!pulled(spec, 'h') && <Dot x={mx} y={my} tone="b" />}
        {!pulled(spec, 'a') && <Dot x={ax} y={ay} tone="a" />}
        <Bubble at={{ x: mx, y: Math.min(box.bottom, Math.max(box.top, my)) }} id={bubbleId(spec)} text={bubbleText(spec, values, open)} box={box} width={width} height={height}
          away={wide < 60 ? [ay] : []} />
      </Pulls>
      <text className="qm-name" x={turned ? ax + 7 : ax - side * 5} y={box.bottom - (turned ? 9 : 6)} textAnchor={side > 0 && !turned ? 'end' : 'start'}>a</text>
      <text className="qm-name" x={turned ? Math.max(mx + 5, ax + 24) : mx + side * 5} y={box.bottom - (turned ? 9 : 6)} textAnchor={side > 0 ? 'start' : 'end'}>a + h</text>
    </Svg>
  );
}

// ---- limite ---------------------------------------------------------------------------------------------------

/** A curve cut in runs that are inside the band and runs that are out of it. */
function runs(pieces: readonly Vec[][], out: (x: number) => boolean): { out: boolean; points: Vec[] }[] {
  const found: { out: boolean; points: Vec[] }[] = [];
  for (const piece of pieces) {
    let last: { out: boolean; points: Vec[] } | null = null;
    for (const p of piece) {
      const now = out(p.x);
      if (last && last.out !== now) last.points.push(p);
      if (!last || last.out !== now) found.push(last = { out: now, points: [] });
      last.points.push(p);
    }
  }
  return found;
}

export function LimitFigure(props: Props) {
  const { spec, values, width, height, open, axes, set } = props;
  const box: Box = { left: gutter([axes.y]), right: width - Math.max(18, margin(axes.x)), top: 38, bottom: height - footOf(axisTitle(spec, 'x')) };
  const [x, y] = [scaler(axes.x, box.left, box.right), scaler(axes.y, box.bottom, box.top)];
  const near = nearTo(y, box);
  const [limit, epsilon] = [val(values, 'limite'), val(values, 'epsilon')];
  const told = !isHidden(spec, 'sortie', open);
  const out = (at: number) => told && leaves(spec, values, at);
  const exit = told ? exitOf(spec, values) : null;
  const [top, bottom] = [Math.max(box.top, y(limit + epsilon)), Math.min(box.bottom, y(limit - epsilon))];
  // Where the student looks: from N (or A) on, or at most δ away from the point.
  const point = typeof spec.en === 'number' ? spec.en : null;
  const around = point === null ? [] : sides(spec);
  const delta = val(values, 'delta');
  const zone = point === null ? [val(values, 'rang'), axes.x.max]
    : [around.includes(-1) ? point - delta : point, around.includes(1) ? point + delta : point];
  const [from, to] = [x(zone[0]!), x(zone[1]!)];
  const terms: Vec[] = [];
  if (spec.suite) for (let n = spec.axes['n_min']!; n <= spec.axes['n_max']!; n += 1) terms.push({ x: n, y: f(spec, n) });
  const dot = Math.min(3.6, Math.max(1.7, ((box.right - box.left) / Math.max(1, terms.length)) * 0.36));
  const inside = (value: number) => value >= axes.y.min - 1e-9 && value <= axes.y.max + 1e-9;
  const tall = axes.y.max - axes.y.min;
  const parts = point === null ? [[axes.x.min, axes.x.max]] : [[axes.x.min, point], [point, axes.x.max]];
  const live = spec.suite ? [] : point === null ? [[zone[0]!, axes.x.max]] : around.map((side) => (side > 0 ? [point, point + delta] : [point - delta, point]));
  // The hole: what the curve approaches at a point where the function has no value.
  const tiny = (axes.x.max - axes.x.min) * 1e-6;
  const holes = point === null || Number.isFinite(f(spec, point)) ? [] : [...new Set(sides({ ...spec, cote: undefined } as typeof spec)
    .map((side) => f(spec, point + side * tiny)).filter((v) => Number.isFinite(v) && inside(v)).map((v) => Number(v.toFixed(4))))];
  const where = exit === null ? null : { x: x(exit), y: near(f(spec, exit)) };
  const name = exit === null ? '' : spec.suite ? `n = ${exit}` : `${spec.lettre} ${frComputed(exit).exact ? '=' : '≈'} ${frComputed(exit).text}`;
  const half = textWidth(name) / 2;
  const over = exit !== null && f(spec, exit) > limit ? where!.y - 11 > box.top + 8 : where !== null && where.y + 18 > box.bottom - 4;
  // What can be pulled: the edge of the zone on its axis, and the band by its upper edge or by its middle.
  const right = point === null || around.includes(1);
  const across = (p: Vec) => valueAt(axes.x, box.left, box.right, p.x);
  const up = (p: Vec) => valueAt(axes.y, box.bottom, box.top, p.y);
  const pulls: Pull[] = [
    { name: 'rang', at: { x: from, y: box.bottom - 15 }, tone: 'a', way: 'x', r: 11, to: across },
    { name: 'delta', at: { x: right ? to : from, y: box.bottom - 15 }, tone: 'a', way: 'x', r: 11, to: (p) => Math.abs(across(p) - (point ?? 0)) },
    { name: 'epsilon', at: { x: box.right - 14, y: top }, tone: 'neutre', way: 'y', r: 9, to: (p) => Math.abs(up(p) - limit) },
    { name: 'limite', at: { x: box.right - 14, y: Math.min(box.bottom, Math.max(box.top, y(limit))) }, tone: 'neutre', way: 'y', r: 9, to: up },
  ];
  const edge = (at: number, text: string, anchor: 'start' | 'end') => (
    <g>
      <line className="qm-wall" x1={at} x2={at} y1={box.top} y2={box.bottom} />
      <text className="qm-name" data-tone="a" x={at} y={box.top - 5} textAnchor={anchor}>{text}</text>
    </g>
  );
  return (
    <Svg {...props}>
      <text className="qm-title" x={0} y={12}>{axisTitle(spec, 'y')}</text>
      <Frame box={box} tx={axes.x} ty={axes.y} x={x} y={y} titleX={axisTitle(spec, 'x')} titleY="" zones={false} />
      <Inside id="qm-clip-l" box={box}>
        <rect className="qm-band" x={box.left} y={top} width={box.right - box.left} height={Math.max(0, bottom - top)} />
        <rect className="qm-zone" x={from} y={box.top} width={Math.max(0, to - from)} height={box.bottom - box.top} />
        {[limit - epsilon, limit + epsilon].map((at) => <line key={at} className="qm-band-edge" x1={box.left} x2={box.right} y1={y(at)} y2={y(at)} />)}
        <line className="qm-level" x1={box.left} x2={box.right} y1={y(limit)} y2={y(limit)} />
        {!spec.suite && parts.flatMap(([low, high]) => branches(spec, low!, high!, tall)).map((piece, k) => <path key={k} className="qm-line-rest" d={path(piece, x, near)} />)}
        {runs(live.flatMap(([low, high]) => branches(spec, low!, high!, tall)), out)
          .map((run, k) => <path key={k} className="qm-line" data-tone={run.out ? 'b' : 'a'} d={path(run.points, x, near)} />)}
      </Inside>
      <text className="qm-name" x={box.right + 5} y={y(limit) + 4}>ℓ</text>
      {point === null ? edge(from, spec.suite ? 'N' : 'A', 'start') : (
        <g>
          {around.includes(-1) && edge(from, `${frNumber(point)} − δ`, 'end')}
          {around.includes(1) && edge(to, `${frNumber(point)} + δ`, 'start')}
        </g>
      )}
      {terms.map((p) => {
        const active = p.x >= zone[0]!;
        const tone = active && out(p.x) ? 'b' : active ? 'a' : 'rest';
        return inside(p.y) ? <circle key={p.x} className="qm-term" data-tone={tone} cx={x(p.x)} cy={y(p.y)} r={tone === 'b' ? dot + 1 : dot} />
          : <path key={p.x} className="qm-term" data-tone={tone} d={p.y > axes.y.max ? `M${x(p.x)} ${box.top}l4 6h-8Z` : `M${x(p.x)} ${box.bottom}l4 -6h-8Z`} />;
      })}
      {holes.map((v) => <circle key={v} className="qm-mark" cx={x(point!)} cy={y(v)} r={4.5} />)}
      {where && (
        <g>
          <circle className="qm-ring" cx={where.x} cy={where.y} r={9} />
          {!spec.suite && <Dot x={where.x} y={where.y} tone="b" r={4.5} />}
          <text className="qm-name" data-tone="b" x={Math.min(box.right - half, Math.max(box.left + half + 3, where.x))} y={over ? where.y - 14 : where.y + 23} textAnchor="middle">{name}</text>
        </g>
      )}
      <Pulls spec={spec} values={values} box={box} list={pulls} set={set} />
    </Svg>
  );
}

// ---- combinaison ------------------------------------------------------------------------------------------------

/** The two ends, in the drawing, of a long line of the plane through p along d. */
function through(p: Vec, d: Vec, at: (v: Vec) => Vec): { x1: number; y1: number; x2: number; y2: number } {
  const far = 60 / Math.hypot(d.x, d.y);
  const [from, to] = [at({ x: p.x - far * d.x, y: p.y - far * d.y }), at({ x: p.x + far * d.x, y: p.y + far * d.y })];
  return { x1: from.x, y1: from.y, x2: to.x, y2: to.y };
}

const MESH = Array.from({ length: 41 }, (_, k) => k - 20);

export function CombinationFigure(props: Props) {
  const { spec, values, width, height, open, axes } = props;
  const space = plane(axes, width, height);
  const { box, at } = space;
  const { u, v, target, first, sum, gap } = combine(values);
  const o = at({ x: 0, y: 0 });
  const flat = aligned(u, v);
  // On one line, the second arrow would hide the first one: it is drawn beside the line.
  const aside = flat ? { x: -u.y / Math.hypot(u.x, u.y), y: u.x / Math.hypot(u.x, u.y) } : { x: 0, y: 0 };
  const beside = (p: Vec, by: number): Vec => ({ x: p.x + aside.x * by, y: p.y - aside.y * by });
  const goal = at(target);
  const reached = gap < 1e-9 && !isHidden(spec, 'ecart', open);
  const names = placeNames(o, [{ id: 'u', tip: at(u), half: 9 }, { id: 'v', tip: at(v), half: 9 }, { id: 'cible', tip: goal, half: 18 }],
    [[o, at(first)], [beside(at(first), 7), beside(at(sum), 7)]], box);
  return (
    <Svg {...props}>
      <Ground axes={axes} plane={space} />
      <Inside id="qm-clip-n" box={box} by={0}>
        {spec.maillage && !flat && MESH.map((k) => (
          <g key={k}>
            <line className="qm-mesh" data-tone="a" {...through({ x: k * v.x, y: k * v.y }, u, at)} />
            <line className="qm-mesh" data-tone="b" {...through({ x: k * u.x, y: k * u.y }, v, at)} />
          </g>
        ))}
        {flat && open && <line className="qm-reach" {...through({ x: 0, y: 0 }, u, at)} />}
      </Inside>
      <Inside id="qm-clip-c" box={box} by={6}>
        <Arrow from={o} to={at(sum)} tone="somme" head={10} />
        <Arrow from={o} to={at(first)} tone="a" thick head={11} />
        <Arrow from={beside(at(first), 7)} to={beside(at(sum), 7)} tone="b" thick head={11} />
        <g className="qm-base">
          <Arrow from={o} to={at(u)} tone="a" head={8} />
          <Arrow from={o} to={at(v)} tone="b" head={8} />
        </g>
      </Inside>
      <circle className="qm-origin" cx={o.x} cy={o.y} r={3} />
      <g className="qm-target" data-reached={reached ? 'true' : undefined}>
        <circle cx={goal.x} cy={goal.y} r={9} />
        <circle cx={goal.x} cy={goal.y} r={2.5} />
      </g>
      {[...names].map(([id, p]) => (id === 'cible' ? <text key={id} className="qm-name" x={p.x} y={p.y + 4} textAnchor="middle">cible</text>
        : <VecName key={id} x={p.x} y={p.y} text={id} tone={id === 'u' ? 'a' : 'b'} />))}
    </Svg>
  );
}

// ---- matrice ----------------------------------------------------------------------------------------------------

/** A letter F in the unit square: its image shows whether the plane is turned over. */
const FLAG: readonly Vec[] = [{ x: 0.3, y: 0.18 }, { x: 0.3, y: 0.82 }, { x: 0.72, y: 0.82 }, { x: 0.3, y: 0.82 }, { x: 0.3, y: 0.52 }, { x: 0.6, y: 0.52 }];

export function MatrixFigure(props: Props) {
  const { spec, values, width, height, open, axes, set } = props;
  const space = plane(axes, width, height);
  const { box, at } = space;
  const image = (p: Vec) => at(transform(values, p));
  const [e1, e2, o] = [{ x: 1, y: 0 }, { x: 0, y: 1 }, at({ x: 0, y: 0 })];
  const left = dimension(values);
  const turned = signedArea(values) < 0;
  const outline = (points: readonly Vec[]) => points.map((p, k) => `${k === 0 ? 'M' : 'L'}${p.x.toFixed(1)} ${p.y.toFixed(1)}`).join('');
  const square = [{ x: 0, y: 0 }, e1, { x: 1, y: 1 }, e2];
  const v = 'vx' in values ? { x: val(values, 'vx'), y: val(values, 'vy') } : null;
  const secret = isHidden(spec, 'aire', open) || isOut(spec, 'aire');
  const tips = [{ tone: 'a', p: e1, across: 'a', up: 'c' }, { tone: 'b', p: e2, across: 'b', up: 'd' }] as const;
  const order = Math.hypot(val(values, 'a'), val(values, 'c')) >= Math.hypot(val(values, 'b'), val(values, 'd')) ? tips : [...tips].reverse();
  const names = v ? placeNames(o, [{ id: 'v', tip: at(v), half: 9 }], [[o, image(e1)], [o, image(e2)], [o, image(v)]], box) : new Map<string, Vec>();
  return (
    <Svg {...props}>
      <defs>
        <pattern id="qm-hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line className="qm-hatch" x1="0" x2="0" y1="0" y2="7" /></pattern>
      </defs>
      <Ground axes={axes} plane={space} />
      <path className="qm-unit" d={`${outline(square.map(at))}Z`} />
      <Inside id="qm-clip-n" box={box} by={0}>
        {left > 0 && MESH.map((k) => (
          <g key={k}>
            {([[{ x: k, y: 0 }, e2], [{ x: 0, y: k }, e1]] as const).map(([p, d], n) => {
              const [q, way] = [transform(values, p), transform(values, d)];
              return way.x === 0 && way.y === 0 ? null : <line key={n} className="qm-mesh" data-tone={n === 0 ? 'b' : 'a'} {...through(q, way, at)} />;
            })}
          </g>
        ))}
      </Inside>
      <Inside id="qm-clip-m" box={box} by={6}>
        {left === 2 && <path className="qm-square" fill={turned && !secret ? 'url(#qm-hatch)' : undefined} data-turned={turned && !secret ? 'true' : undefined} d={`${outline(square.map(image))}Z`} />}
        {left === 2 && <path className="qm-flag" d={outline(FLAG.map(image))} />}
        {v && <Arrow from={o} to={at(v)} tone="somme" dashed head={9} />}
        {v && <Arrow from={o} to={image(v)} tone="somme" thick head={11} />}
        {order.map((tip) => <Arrow key={tip.tone} from={o} to={image(tip.p)} tone={tip.tone} thick head={11} />)}
      </Inside>
      <circle className="qm-origin" cx={o.x} cy={o.y} r={3} />
      {[...names].map(([id, p]) => <VecName key={id} x={p.x} y={p.y} text={id} tone="somme" />)}
      {set && v && (slider(spec, 'vx') || slider(spec, 'vy')) && (
        <Handle at={at(v)} tone="somme" onPull={(px, py) => set(settingsAt({ box, axes }, slider(spec, 'vx'), slider(spec, 'vy'), px, py))} />
      )}
      {set && tips.map(({ tone, p, across, up }) => (slider(spec, across) || slider(spec, up)
        ? <Handle key={tone} at={image(p)} tone={tone} onPull={(px, py) => set(settingsAt({ box, axes }, slider(spec, across), slider(spec, up), px, py))} /> : null))}
    </Svg>
  );
}
