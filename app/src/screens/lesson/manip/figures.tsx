// The figures of the « manipuler » card, in SVG (motion here, functions and chance in
// mathsFigures.tsx, calculus and linear algebra in analyseFigures.tsx). They are
// drawn at the width of the card, one unit of the drawing for one CSS pixel: the text keeps its size (12 px at
// least) on a phone. The axes hold every setting, so nothing moves but what the slider moves. Heights are fixed by
// model: the card never jumps.

import {
  ahead, axesOf, hasSecond, objectName, slider, snap, timeEnd, traceNote, val, type Axes,
} from '../../../engine/manip/figure';
import { accelerated, add, norm, simulate, turningPoint, uniform, type Vec } from '../../../engine/manip/motion';
import { frComputed, frNumber, ticks, withUnit, type Axis } from '../../../engine/manip/scale';
import { Bubble, bubbleId, bubbleText, clampTo, Dot, footOf, Frame, gutter, pulled, Pulls, scaler, Svg, valueAt, type Box, type FigureProps } from './frame';
import { CombinationFigure, LimitFigure, MatrixFigure, SecantFigure } from './analyseFigures';
import { DrawFigure, FunctionFigure, LawFigure } from './mathsFigures';
import { Arrow, Ground, Handle, placeNames, plane, settingsAt, VecName } from './vectors';

/** The mobile: a plain carriage on two wheels, its window towards the motion. The text may speak of a trolley,
 * a robot or a runner; the drawing stays neutral. */
function Mobile({ x, y, tone, left }: { x: number; y: number; tone: string; left: boolean }) {
  return (
    <g className="qm-mobile" data-tone={tone} transform={`translate(${x} ${y})${left ? ' scale(-1 1)' : ''}`}>
      <path className="qm-mobile-body" d="M-14 5V-4.5C-14 -6.4 -12.9 -7.5 -11 -7.5H4.5C6.2 -7.5 7.4 -7 8.4 -5.7L12.6 -0.4C13.5 0.8 14 1.8 14 3.2V5Z" />
      <path className="qm-mobile-eye" d="M2 -4.7H4.6C5.4 -4.7 5.9 -4.5 6.4 -3.9L8.8 -0.8H2Z" />
      <circle className="qm-mobile-wheel" cx="-7.5" cy="5.2" r="3.1" />
      <circle className="qm-mobile-wheel" cx="7.5" cy="5.2" r="3.1" />
    </g>
  );
}

// ---- position ---------------------------------------------------------------------------------------

interface Rect {
  x1: number;
  x2: number;
  y1: number;
  y2: number;
}

function toRect(p: Vec, r: Rect): number {
  return Math.hypot(Math.max(r.x1 - p.x, 0, p.x - r.x2), Math.max(r.y1 - p.y, 0, p.y - r.y2));
}

/** Where the names of the two mobiles go on their graph: each one beside its own line, close to the instant
 * shown, away from the other line, the dots and the other name. The order of the lines changes when one mobile
 * overtakes the other: the places are chosen again at every setting. */
function placeMobileNames(lines: readonly { from: Vec; now: Vec; to: Vec; half: number }[], box: Box): Vec[] {
  const drawn = lines.map(({ from, to }) => Array.from({ length: 41 }, (_, k) => ({ x: from.x + ((to.x - from.x) * k) / 40, y: from.y + ((to.y - from.y) * k) / 40 })));
  const placed: Rect[] = [];
  return lines.map((line, k) => {
    let best = { at: line.now, score: -Infinity };
    for (const share of [1, 0.75, 0.5, 0.25]) {
      const p = { x: line.from.x + (line.now.x - line.from.x) * share, y: line.from.y + (line.now.y - line.from.y) * share };
      for (const side of [-1, 1, 0]) {
        for (const way of [1, -1, 0]) {
          if (side === 0 && way === 0) continue;
          const at = { x: p.x + way * (line.half + (side === 0 ? 12 : 4)), y: p.y + side * 15 };
          const rect = { x1: at.x - line.half, x2: at.x + line.half, y1: at.y - 6, y2: at.y + 6 };
          const outside = Math.max(0, box.left + 4 - rect.x1) + Math.max(0, rect.x2 - box.right - 8) + Math.max(0, box.top + 1 - rect.y1) + Math.max(0, rect.y2 - box.bottom + 3);
          const own = Math.min(...drawn[k]!.map((q) => toRect(q, rect)), toRect(line.now, rect) - 4);
          const other = Math.min(...drawn[1 - k]!.map((q) => toRect(q, rect)), toRect(lines[1 - k]!.now, rect) - 5,
            ...placed.map((r) => Math.hypot(Math.max(r.x1 - rect.x2, 0, rect.x1 - r.x2), Math.max(r.y1 - rect.y2, 0, rect.y1 - r.y2))));
          // On its own line it is hard to read; near the other one it is misleading.
          const score = Math.min(own, 3) * 4 + Math.min(other, 16) * 1.5 - (other < 3 ? 40 : 0) - outside * 12 + share * 4;
          if (score > best.score) best = { at, score };
        }
      }
    }
    placed.push({ x1: best.at.x - line.half, x2: best.at.x + line.half, y1: best.at.y - 6, y2: best.at.y + 6 });
    return best.at;
  });
}

export function PositionFigure(props: FigureProps & { axes: Axes }) {
  const { spec, values, width, height, axes, open, set } = props;
  const hidden = (name: string) => !open && spec.masquer.includes(name);
  const second = hasSecond(spec);
  const letter = spec.lettre;
  const t = val(values, 't');
  // While the student moves the time to answer, the lines stop at the instant shown: the rest would be the answer.
  const drawnTo = ahead(spec, open) ? timeEnd(spec) : t;
  const left = gutter([axes.x]);
  const titleX = pulled(spec, 't') ? '' : `t (${spec.unites['t']})`;
  const box: Box = { left, right: width - 12, top: second ? 126 : 110, bottom: height - footOf(titleX) };
  const x = scaler(axes.t, box.left, box.right);
  const y = scaler(axes.x, box.bottom, box.top);
  // The track: the axis of the positions, laid flat, with the ship on it.
  const track = scaler(axes.x, 36, width - 36);
  const line = second ? 50 : 42;
  const marks = ticks(axes.t).filter((k) => k <= t + 1e-9);
  const objects = [
    { tone: 'a', x0: val(values, 'x0'), v: val(values, 'v'), lane: line - 16 },
    ...(second ? [{ tone: 'b', x0: val(values, 'x0b'), v: val(values, 'vb'), lane: line + 16 }] : []),
  ];
  // The arrow of the speed: longest for the fastest setting.
  const fastest = Math.max(1e-9, ...['v', 'vb'].flatMap((name) => {
    const s = slider(spec, name);
    return s ? [Math.abs(s.min), Math.abs(s.max)] : [Math.abs(val(values, name))];
  }));
  // The slope: how far the line climbs during one tick of time.
  const run = axes.t.step;
  const { x0: x1, v: v1 } = objects[0]!;
  let from = Math.max(0, Math.min(timeEnd(spec) - run, Math.floor(timeEnd(spec) / run / 2) * run));
  while (from > 0 && x(from + run) + 92 > box.right) from = Math.max(0, from - run);
  const [p1, p2] = [uniform(x1, v1, from), uniform(x1, v1, from + run)];
  const slope = !second && !hidden('v') && from + run <= drawnTo + 1e-9 && Math.abs(y(p2) - y(p1)) > 4 && [p1, p2].every((p) => p >= axes.x.min && p <= axes.x.max);
  // Its label stays on the empty side of the line: under it when it climbs, over it when it goes down.
  const slopeY = v1 > 0 ? Math.min(box.bottom - 5, Math.max((y(p1) + y(p2)) / 2 + 4, y(p2) + 16)) : Math.max(box.top + 12, Math.min((y(p1) + y(p2)) / 2 + 4, y(p2) - 7));
  const names = second ? placeMobileNames(objects.map((o) => {
    const point = (instant: number): Vec => ({ x: x(instant), y: y(clampTo(axes.x, uniform(o.x0, o.v, instant))) });
    return { from: point(0), now: point(t), to: point(drawnTo), half: (objectName(spec, o.tone as 'a' | 'b').length * 7.2) / 2 };
  }), box) : [];
  const first = { x: x(t), y: y(clampTo(axes.x, uniform(x1, v1, t))) };
  const slopeText = `${v1 > 0 ? '+' : ''}${withUnit(frComputed(p2 - p1).text, spec.unites['x'])} en ${withUnit(frNumber(run), spec.unites['t'])}`;
  return (
    <Svg {...props}>
      <text className="qm-title" x={0} y={12}>{`${letter} (${spec.unites['x']})`}</text>
      <text className="qm-note" x={width} y={12} textAnchor="end">{traceNote(axes.t.step, spec.unites['t'] ?? '')}</text>
      <line className="qm-axis" x1={6} x2={width - 6} y1={line} y2={line} />
      {ticks(axes.x).map((k) => (
        <g key={k}>
          <line className="qm-axis" x1={track(k)} x2={track(k)} y1={line - 4} y2={line + 4} />
          <text className="qm-tick" x={track(k)} y={line + (second ? 41 : 21)} textAnchor="middle">{frNumber(k)}</text>
        </g>
      ))}
      {objects.map((o) => marks.map((k) => {
        const at = uniform(o.x0, o.v, k);
        return at < axes.x.min || at > axes.x.max ? null
          : <circle key={`${o.tone}${k}`} className="qm-trace" data-tone={o.tone} cx={track(at)} cy={second ? line + (o.tone === 'a' ? -5 : 5) : line} r={2.6} />;
      }))}
      {objects.map((o) => {
        const at = clampTo(axes.x, uniform(o.x0, o.v, t));
        const reach = (Math.abs(o.v) / fastest) * 40 + 18;
        const tip = o.v < 0 ? Math.max(1, track(at) - reach) : Math.min(width - 1, track(at) + reach);
        const real = uniform(o.x0, o.v, t);
        return (
          <g key={o.tone}>
            {real >= axes.x.min && real <= axes.x.max
              && <circle className="qm-dot" data-tone={o.tone} cx={track(at)} cy={second ? line + (o.tone === 'a' ? -3 : 3) : line} r={4.2} />}
            {o.v !== 0 && <Arrow from={{ x: track(at), y: o.lane }} to={{ x: tip, y: o.lane }} tone={o.tone} head={7} />}
            <Mobile x={track(at)} y={o.lane} tone={o.tone} left={o.v < 0} />
          </g>
        );
      })}

      <Frame box={box} tx={axes.t} ty={axes.x} x={x} y={y} titleX={titleX} titleY={`${letter}(t) en ${spec.unites['x']}`} />
      <clipPath id="qm-clip-x"><rect x={box.left} y={box.top - 3} width={box.right - box.left + 4} height={box.bottom - box.top + 6} /></clipPath>
      <g clipPath="url(#qm-clip-x)">
        {slope && (
          <path className="qm-slope" d={`M${x(from)} ${y(p1)}H${x(from + run)}V${y(p2)}`} />
        )}
        {objects.map((o) => (
          <g key={o.tone}>
            {drawnTo > t && <line className="qm-line-soft" data-tone={o.tone} x1={x(0)} y1={y(o.x0)} x2={x(drawnTo)} y2={y(uniform(o.x0, o.v, drawnTo))} />}
            <line className="qm-line" data-tone={o.tone} x1={x(0)} y1={y(o.x0)} x2={x(t)} y2={y(uniform(o.x0, o.v, t))} />
          </g>
        ))}
      </g>
      {slope && <text className="qm-slope-text" x={x(from + run) + 7} y={slopeY}>{slopeText}</text>}
      <line className="qm-now" x1={x(t)} x2={x(t)} y1={box.top} y2={box.bottom} />
      {objects.map((o) => {
        const at = uniform(o.x0, o.v, t);
        if (at < axes.x.min || at > axes.x.max) return null;
        return (
          <g key={o.tone}>
            <line className="qm-now" data-tone={o.tone} x1={box.left} x2={x(t)} y1={y(at)} y2={y(at)} />
            <Dot x={x(t)} y={y(at)} tone={o.tone} />
          </g>
        );
      })}
      {names.map((at, k) => {
        const tone = objects[k]!.tone;
        return <text key={tone} className="qm-name" data-tone={tone} x={at.x} y={at.y + 4.5} textAnchor="middle">{objectName(spec, tone as 'a' | 'b')}</text>;
      })}
      <Pulls spec={spec} values={values} box={box} set={set}
        list={[{ name: 't', at: first, tone: 'a', way: 'x', to: (p) => valueAt(axes.t, box.left, box.right, p.x) }]}>
        <Bubble at={first} id={bubbleId(spec)} text={bubbleText(spec, values, open)} box={box} width={width} height={height} />
      </Pulls>
    </Svg>
  );
}

// ---- vecteurs -----------------------------------------------------------------------------------------

export function VectorFigure(props: FigureProps & { axes: Axes }) {
  const { spec, values, width, height, axes, set } = props;
  const space = plane(axes, width, height);
  const { box, x, y, at } = space;
  const o = at({ x: 0, y: 0 });
  const a = { x: val(values, 'ax'), y: val(values, 'ay') };
  const second = hasSecond(spec);
  const b = { x: val(values, 'bx'), y: val(values, 'by') };
  const s = add(a, b);
  // Two arrows on one line would hide each other: the ones that build the sum are drawn beside the line.
  const flat = second && Math.abs(a.x * b.y - a.y * b.x) < 1e-9 && norm(a) > 0 && norm(b) > 0;
  const aside = flat ? { x: -a.y / norm(a), y: a.x / norm(a) } : { x: 0, y: 0 };      // a unit vector across a
  const beside = (p: Vec, by: number): Vec => ({ x: p.x + aside.x * by, y: p.y - aside.y * by });
  const [sumFrom, sumTo] = [beside(o, -9), beside(at(s), -9)];
  const [copyFrom, copyTo] = [beside(at(a), 9), beside(at(s), 9)];
  const pull = (which: 'a' | 'b') => (px: number, py: number) => set?.(settingsAt({ box, axes }, slider(spec, `${which}x`), slider(spec, `${which}y`), px, py));
  const names = placeNames(o, [{ id: 'a', tip: at(a), half: 9 }, ...(second ? [{ id: 'somme', tip: sumTo, half: 20 }, { id: 'b', tip: at(b), half: 9 }] : [])],
    second ? [[copyFrom, copyTo], ...(flat ? [[sumFrom, sumTo] as const] : [])] : [], box);
  const handle = (which: 'a' | 'b', v: Vec) => (set && (slider(spec, `${which}x`) || slider(spec, `${which}y`))
    ? <Handle at={at(v)} tone={which} onPull={pull(which)} /> : null);
  return (
    <Svg {...props}>
      <Ground axes={axes} plane={space} />
      {([['a', a], ...(second ? [['b', b]] : [])] as ['a' | 'b', Vec][]).map(([tone, v]) => (
        <path key={tone} className="qm-parts" data-tone={tone} d={`M${o.x} ${o.y}H${x(v.x)}V${y(v.y)}`} />
      ))}
      {second && <Arrow from={copyFrom} to={copyTo} tone="b" dashed />}
      {second && <Arrow from={sumFrom} to={sumTo} tone="somme" thick head={11} />}
      {/* The shorter one last: of two arrows in the same direction, both are seen. */}
      {(second && norm(b) > norm(a) ? (['b', 'a'] as const) : second ? (['a', 'b'] as const) : (['a'] as const)).map((which) => (
        <Arrow key={which} from={o} to={at(which === 'a' ? a : b)} tone={which} thick head={11} />
      ))}
      <circle className="qm-origin" cx={o.x} cy={o.y} r={3} />
      {[...names].map(([id, p]) => <VecName key={id} x={p.x} y={p.y} text={id === 'somme' ? 'a+b' : id} tone={id} />)}
      {handle('a', a)}
      {second && handle('b', b)}
    </Svg>
  );
}

// ---- acceleration --------------------------------------------------------------------------------------

function curve(points: readonly { t: number; x: number }[], x: (v: number) => number, y: (v: number) => number): string {
  return points.map((p, k) => `${k === 0 ? 'M' : 'L'}${x(p.t).toFixed(1)} ${y(p.x).toFixed(1)}`).join('');
}

function parabola(x0: number, v0: number, a: number, from: number, to: number): { t: number; x: number }[] {
  const n = a === 0 ? 1 : 40;
  return Array.from({ length: n + 1 }, (_, k) => {
    const t = from + ((to - from) * k) / n;
    return { t, x: accelerated(x0, v0, a, t).x };
  });
}

export function AccelerationFigure(props: FigureProps & { axes: Axes }) {
  const { spec, values, width, height, axes, open, set } = props;
  const end = timeEnd(spec);
  const t = val(values, 't');
  const further = ahead(spec, open);
  const [x0, v0, a] = [val(values, 'x0'), val(values, 'v0'), val(values, 'a')];
  const left = gutter([axes.x, axes.y]);
  const titleX = pulled(spec, 't') ? '' : `t (${spec.unites['t']})`;
  const up: Box = { left, right: width - 12, top: 24, bottom: 24 + Math.round((height - 62 - footOf(titleX)) * 0.44) };
  const down: Box = { left, right: width - 12, top: up.bottom + 38, bottom: height - footOf(titleX) };
  const x = scaler(axes.t, left, width - 12);
  const yv = scaler(axes.y, up.bottom, up.top);
  const yx = scaler(axes.x, down.bottom, down.top);
  const now = accelerated(x0, v0, a, t);
  const turn = turningPoint(v0, a, t);
  // The area counts below the axis with a minus sign: another colour.
  const area = (from: number, to: number) => {
    const [v1, v2] = [v0 + a * from, v0 + a * to];
    return to > from && (v1 !== 0 || v2 !== 0)
      ? <path className="qm-area" data-tone={v1 + v2 < 0 ? 'b' : 'a'} d={`M${x(from)} ${yv(0)}V${yv(v1)}L${x(to)} ${yv(v2)}V${yv(0)}Z`} /> : null;
  };
  const seen = now.x >= axes.x.min && now.x <= axes.x.max;
  const point = { x: x(t), y: yx(clampTo(axes.x, now.x)) };
  return (
    <Svg {...props}>
      <defs>
        <clipPath id="qm-clip-v"><rect x={left} y={up.top - 3} width={up.right - left + 4} height={up.bottom - up.top + 6} /></clipPath>
        <clipPath id="qm-clip-p"><rect x={left} y={down.top - 3} width={down.right - left + 4} height={down.bottom - down.top + 6} /></clipPath>
      </defs>
      <g clipPath="url(#qm-clip-v)">{turn === null ? area(0, t) : <>{area(0, turn)}{area(turn, t)}</>}</g>
      <Frame box={up} tx={axes.t} ty={axes.y} x={x} y={yv} titleX="" titleY={`v(t) en ${spec.unites['v']}`} foot={false} />
      <g clipPath="url(#qm-clip-v)">
        {further && <line className="qm-line-soft" data-tone="a" x1={x(0)} y1={yv(v0)} x2={x(end)} y2={yv(v0 + a * end)} />}
        <line className="qm-line" data-tone="a" x1={x(0)} y1={yv(v0)} x2={x(t)} y2={yv(now.v)} />
      </g>
      <Frame box={down} tx={axes.t} ty={axes.x} x={x} y={yx} titleX={titleX} titleY={`${spec.lettre}(t) en ${spec.unites['x']}`} />
      <g clipPath="url(#qm-clip-p)">
        {further && <path className="qm-line-soft" data-tone="a" d={curve(parabola(x0, v0, a, 0, end), x, yx)} />}
        <path className="qm-line" data-tone="a" d={curve(parabola(x0, v0, a, 0, t), x, yx)} />
        {/* The same quantity as the area, on the graph below: how far the position moved. */}
        {t > 0 && <line className="qm-bar" data-tone={now.area < 0 ? 'b' : 'a'} x1={x(t)} x2={x(t)} y1={yx(x0)} y2={yx(now.x)} />}
      </g>
      <line className="qm-now" x1={x(t)} x2={x(t)} y1={up.top} y2={down.bottom} />
      <Dot x={x(t)} y={yv(clampTo(axes.y, now.v))} tone="a" />
      {seen && <Dot x={x(t)} y={yx(now.x)} tone="a" />}
      <Pulls spec={spec} values={values} box={{ ...up, bottom: down.bottom }} set={set} list={[{ name: 't', at: point, tone: 'a', way: 'x', to: (p) => valueAt(axes.t, left, width - 12, p.x) }]}>
        <Bubble at={point} id={bubbleId(spec)} text={bubbleText(spec, values, open)} box={down} width={width} height={height} />
      </Pulls>
    </Svg>
  );
}

// ---- pas_a_pas -----------------------------------------------------------------------------------------

export function StepsFigure(props: FigureProps & { axes: Axes }) {
  const { spec, values, width, height, axes } = props;
  const end = timeEnd(spec);
  const [x0, v0, a, dt] = [val(values, 'x0'), val(values, 'v0'), val(values, 'a'), val(values, 'dt')];
  const points = simulate(x0, v0, a, dt, end);
  const last = points[points.length - 1]!;
  const exact = accelerated(x0, v0, a, end).x;
  const left = gutter([axes.x]);
  const box: Box = { left, right: width - 26, top: 46, bottom: height - 40 };
  const x = scaler(axes.t, box.left, box.right);
  const y = scaler(axes.x, box.bottom, box.top);
  const count = points.length - 1;
  const r = points.length > 60 ? 0 : points.length > 24 ? 2.2 : 3.6;
  const gap = Math.abs(y(last.x) - y(exact));
  const rail = box.right + 12;
  return (
    <Svg {...props}>
      <g className="qm-legend">
        <line className="qm-exact" x1={0} x2={20} y1={8} y2={8} />
        <text className="qm-name" x={26} y={12}>exact</text>
        <line className="qm-line-thin" data-tone="a" x1={78} x2={102} y1={8} y2={8} />
        <circle className="qm-point" data-tone="a" cx={90} cy={8} r={3.6} />
        <text className="qm-name" x={109} y={12}>{`${count} pas calculé${count > 1 ? 's' : ''}`}</text>
        <line className="qm-gap" x1={226} x2={226} y1={1} y2={15} />
        <text className="qm-name" x={234} y={12}>écart</text>
      </g>
      <Frame box={box} tx={axes.t} ty={axes.x} x={x} y={y} titleX={`t (${spec.unites['t']})`} titleY={`${spec.lettre}(t) en ${spec.unites['x']}`} />
      <clipPath id="qm-clip-s"><rect x={box.left - 5} y={box.top - 5} width={box.right - box.left + 24} height={box.bottom - box.top + 10} /></clipPath>
      <g clipPath="url(#qm-clip-s)">
        <path className="qm-exact" d={curve(parabola(x0, v0, a, 0, end), x, y)} />
        <path className="qm-line-thin" data-tone="a" d={curve(points, x, y)} />
        {r > 0 && points.map((p, k) => <circle key={k} className="qm-point" data-tone="a" cx={x(p.t)} cy={y(p.x)} r={r} />)}
        {gap > 0.5 && (
          <g className="qm-gap">
            <path className="qm-gap-end" d={`M${x(end) + 4} ${y(exact)}H${rail + 4}M${x(end) + 4} ${y(last.x)}H${rail + 4}`} />
            <line x1={rail} x2={rail} y1={y(exact)} y2={y(last.x)} />
          </g>
        )}
      </g>
    </Svg>
  );
}

export function ManipFigure(props: FigureProps & { axes?: Axes }) {
  const axes = props.axes ?? axesOf(props.spec);
  switch (props.spec.modele) {
    case 'position': return <PositionFigure {...props} axes={axes} />;
    case 'vecteurs': return <VectorFigure {...props} axes={axes} />;
    case 'acceleration': return <AccelerationFigure {...props} axes={axes} />;
    case 'pas_a_pas': return <StepsFigure {...props} axes={axes} />;
    case 'fonction': return <FunctionFigure {...props} axes={axes} />;
    case 'loi': return <LawFigure {...props} axes={axes} />;
    case 'frequence': return <DrawFigure {...props} axes={axes} />;
    case 'secante': return <SecantFigure {...props} axes={axes} />;
    case 'limite': return <LimitFigure {...props} axes={axes} />;
    case 'combinaison': return <CombinationFigure {...props} axes={axes} />;
    case 'matrice': return <MatrixFigure {...props} axes={axes} />;
  }
}
