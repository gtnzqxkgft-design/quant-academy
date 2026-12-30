// The figures « fonction », « loi » and « frequence » of the « manipuler » card (engine/manip/maths.ts computes,
// engine/manip/mathsFigure.ts chooses what is shown). Same rules as figures.tsx: one unit of the drawing for one
// CSS pixel, axes that never move, names in full words beside the colours.

import type { Attempt } from '../../../engine/manip/attempt';
import type { ManipIssue } from '../../../content/types';
import { val, type Axes, type Mark } from '../../../engine/manip/base';
import { counted, deviation, drawn, image, lawOf, limit, mean, sample, solve, totals, type Fn } from '../../../engine/manip/maths';
import { axisTitle, curveName, drawnTo, mainCurve, marks, otherCurve } from '../../../engine/manip/mathsFigure';
import type { Vec } from '../../../engine/manip/motion';
import { clean, frComputed, frNumber, ticks } from '../../../engine/manip/scale';
import { Bubble, bubbleId, bubbleText, clampTo, crosses, Dot, footOf, Frame, gutter, margin, pulled, Pulls, scaler, Svg, textWidth, valueAt, type Box, type FigureProps, type Pull } from './frame';

type Props = FigureProps & { axes: Axes };
type Scale = (value: number) => number;

export function path(points: readonly Vec[], x: Scale, y: Scale): string {
  return points.map((p, k) => `${k === 0 ? 'M' : 'L'}${x(p.x).toFixed(1)} ${y(p.y).toFixed(1)}`).join('');
}

/** The line and the name of each curve, over the drawing: they never meet the curves. */
export function Legend({ items, y }: { items: readonly { tone: string; text: string; className: string }[]; y: number }) {
  let left = 0;
  return (
    <g>
      {items.map(({ tone, text, className }) => {
        const at = left;
        left += 26 + text.length * 6.7 + 16;
        return (
          <g key={tone}>
            <line className={className} data-tone={tone} x1={at} x2={at + 20} y1={y - 4} y2={y - 4} />
            <text className="qm-name" data-tone={tone} x={at + 26} y={y}>{text}</text>
          </g>
        );
      })}
    </g>
  );
}

/** The sign of a remarkable point, the same as beside its value under the figure. */
function Sign({ mark, x, y }: { mark: Mark; x: number; y: number }) {
  if (mark === 'sommet') return <path className="qm-mark" data-mark={mark} d={`M${x} ${y - 7}L${x + 7} ${y}L${x} ${y + 7}L${x - 7} ${y}Z`} />;
  return <circle className="qm-mark" data-mark={mark} cx={x} cy={y} r={5.5} />;
}

// ---- fonction -----------------------------------------------------------------------------------------------

/** A broken line with its zeros among its points: the part above zero and the part under it meet there. */
function pieces(f: Fn, from: number, to: number): Vec[] {
  const zeros = solve(f, 0);
  return [...sample(f, from, to), ...(zeros === 'infinite' ? [] : zeros.filter((at) => at > from && at < to).map((at) => ({ x: at, y: 0 })))]
    .sort((p, q) => p.x - q.x);
}

/** Where the word « niveau » goes: over or under its line, at the left or at the right, as far as possible from the
 * curves and from the vertical line of the x shown. */
function placeLevel(line: number, box: Box, curves: readonly Fn[], back: (px: number) => number, y: Scale, now: number | null): Vec {
  const half = 23;
  let best = { at: { x: box.left + half + 5, y: line - 10 }, score: -Infinity };
  for (const px of [box.left + half + 5, box.right - half - 3]) {
    for (const py of [line - 10, line + 11]) {
      const gaps = curves.flatMap((f) => [-1, -0.5, 0, 0.5, 1].map((k) => image(f, back(px + k * half))).filter(Number.isFinite).map((v) => Math.abs(y(v) - py)));
      const outside = py < box.top + 6 || py > box.bottom - 6;
      const score = Math.min(24, ...gaps, Math.abs(y(0) - py) + 4) - (now !== null && Math.abs(now - px) < half + 3 ? 12 : 0) - (outside ? 50 : 0);
      if (score > best.score + 0.01) best = { at: { x: px, y: py }, score };
    }
  }
  return best.at;
}

/** The answer refused: where it falls on the axis, what the curve is worth there, and how far that is from what was wanted. */
function Tried({ attempt, box, x, y }: { attempt: Attempt; box: Box; x: Scale; y: Scale }) {
  const keep = (value: number) => Math.min(box.bottom, Math.max(box.top, value));
  const [at, dot] = [x(attempt.x), y(attempt.y)];
  const seen = dot >= box.top - 0.5 && dot <= box.bottom + 0.5;
  const left = at + 40 > box.right;
  return (
    <g className="qm-essai">
      <line className="qm-essai-place" x1={at} x2={at} y1={box.bottom} y2={keep(dot)} />
      {attempt.goal !== null && Number.isFinite(y(attempt.goal)) && <line className="qm-essai-ecart" x1={at} x2={at} y1={keep(dot)} y2={keep(y(attempt.goal))} />}
      {seen ? <circle cx={at} cy={dot} r={6.5} /> : <path className="qm-essai-loin" d={dot < box.top ? `M${at} ${box.top - 1}l6 10h-12Z` : `M${at} ${box.bottom + 1}l6 -10h-12Z`} />}
      <text x={left ? at - 11 : at + 11} y={Math.min(box.bottom - 6, Math.max(box.top + 13, dot + 17))} textAnchor={left ? 'end' : 'start'}>toi</text>
    </g>
  );
}

export function FunctionFigure(props: Props) {
  const { spec, values, width, height, open, axes, set } = props;
  const attempt = props.attempt?.inside ? props.attempt : null;
  const hidden = (name: string) => !open && spec.masquer.includes(name);
  const f = mainCurve(spec, values);
  const other = otherCurve(spec, open);
  const named = spec.compare !== undefined || spec.noms['a'] !== undefined;
  // The slider under the figure says the name of the horizontal axis.
  const titleX = pulled(spec, 'x') && spec.noms['x'] ? '' : axisTitle(spec, 'x');
  const box: Box = { left: gutter([axes.y]), right: width - margin(axes.x), top: named ? 44 : 22, bottom: height - footOf(titleX) };
  const x = scaler(axes.x, box.left, box.right);
  const y = scaler(axes.y, box.bottom, box.top);
  // The curve goes on to the answer given: there is something to see under it.
  const end = Math.max(drawnTo(spec, values, open), attempt?.x ?? -Infinity);
  const inside = (value: number) => value >= axes.y.min - 1e-9 && value <= axes.y.max + 1e-9;
  // A curve that leaves the frame is cut by it: far points are kept near, a huge number is no path.
  const far = box.bottom - box.top;
  const near: Scale = (value) => Math.min(box.bottom + far, Math.max(box.top - far, y(value)));
  const line = sample(f, axes.x.min, end);
  const at = val(values, 'x');
  const dots = 'x' in values ? [...(other ? [{ tone: 'b', y: image(other, at) }] : []), { tone: 'a', y: image(f, at) }].filter((dot) => Number.isFinite(dot.y)) : [];
  const level = 'niveau' in values && !hidden('niveau') ? val(values, 'niveau') : null;
  const levelAt = level !== null && inside(level) ? placeLevel(y(level), box, [f, ...(other ? [other] : [])], (px) => axes.x.min + ((px - box.left) / (box.right - box.left)) * (axes.x.max - axes.x.min),
    near, 'x' in values ? x(at) : null) : null;
  // The slope: how much the line climbs for one tick of x.
  const run = axes.x.step;
  const from = clean(Math.ceil((axes.x.min + (axes.x.max - axes.x.min) * 0.35) / run) * run);
  const [low, high] = [image(f, from), image(f, from + run)];
  const slope = spec.famille === 'affine' && !hidden('m') && from + run <= end + 1e-9 && inside(low) && inside(high) && Math.abs(y(high) - y(low)) > 6;
  const slopeText = `${high > low ? '+' : ''}${frComputed(high - low).text} pour +${frNumber(run)}`;
  const slopeAt = { x: Math.min(x(from + run) + 7, box.right - textWidth(slopeText)), y: high > low ? Math.min(box.bottom - 6, y(low) + 15) : Math.max(box.top + 12, y(low) - 8) };
  // Not across the axis: under it, or over it when the line goes down.
  if (Math.abs(slopeAt.y - 4 - y(0)) < 10) slopeAt.y = y(0) + (high > low ? 15 : -7);
  // Nor on the name of the level, which sits on its own line.
  if (levelAt && Math.abs(slopeAt.y - levelAt.y - 4) < 14 && slopeAt.x < levelAt.x + 24 && slopeAt.x + textWidth(slopeText) > levelAt.x - 24) {
    slopeAt.y = levelAt.y + 4 + (high > low ? 17 : -17);
  }
  // The dots, and the bubble that says the value of the first one.
  const spot = (value: number) => Math.min(box.bottom, Math.max(box.top, y(value)));
  const main = dots.find((dot) => dot.tone === 'a');
  const pulls: Pull[] = [
    ...(main && pulled(spec, 'x') ? [{ name: 'x', at: { x: x(at), y: spot(main.y) }, tone: 'a', way: 'x' as const, to: (p: Vec) => valueAt(axes.x, box.left, box.right, p.x) }] : []),
    ...(level !== null && inside(level) && pulled(spec, 'niveau') ? [{ name: 'niveau', at: { x: box.right - 16, y: y(level) }, tone: 'neutre', way: 'y' as const, r: 11,
      to: (p: Vec) => valueAt(axes.y, box.bottom, box.top, p.y) }] : []),
  ];
  const strike = spec.famille === 'option' && !hidden('k') ? val(values, 'k') : null;
  return (
    <Svg {...props}>
      {named && <Legend y={12} items={[{ tone: 'a', text: curveName(spec, 'a'), className: 'qm-line' },
        ...(other ? [{ tone: 'b', text: curveName(spec, 'b'), className: 'qm-line-other' }] : [])]} />}
      <clipPath id="qm-clip-f"><rect x={box.left} y={box.top - 2} width={box.right - box.left + 4} height={box.bottom - box.top + 4} /></clipPath>
      <Frame box={box} tx={axes.x} ty={axes.y} x={x} y={y} titleX={titleX} titleY={axisTitle(spec, 'y')} />
      {spec.famille === 'option' && (
        <g clipPath="url(#qm-clip-f)">
          {/* What is lost, then what is won: the areas between the line and zero. */}
          {(['b', 'a'] as const).map((tone) => (
            <path key={tone} className="qm-area" data-gain={tone === 'a' ? 'plus' : 'moins'} d={`${path([{ x: axes.x.min, y: 0 },
              ...pieces(f, axes.x.min, end).map((p) => ({ x: p.x, y: tone === 'a' ? Math.max(0, p.y) : Math.min(0, p.y) })), { x: end, y: 0 }], x, near)}Z`} />
          ))}
        </g>
      )}
      {!crosses(axes.y) && line.length > 1 && (
        <path className="qm-sous-courbe" clipPath="url(#qm-clip-f)" d={`${path(line, x, near)}L${x(line[line.length - 1]!.x).toFixed(1)} ${box.bottom}H${x(line[0]!.x).toFixed(1)}Z`} />
      )}
      {level !== null && inside(level) && <line className="qm-level" x1={box.left} x2={box.right} y1={y(level)} y2={y(level)} />}
      <g clipPath="url(#qm-clip-f)">
        {slope && <path className="qm-slope" d={`M${x(from)} ${y(low)}H${x(from + run)}V${y(high)}`} />}
        {other && <path className="qm-line-other" data-tone="b" d={path(sample(other, axes.x.min, axes.x.max), x, near)} />}
        <path className="qm-line" data-tone="a" d={path(line, x, near)} />
      </g>
      {slope && <text className="qm-slope-text" x={slopeAt.x} y={slopeAt.y}>{slopeText}</text>}
      {levelAt && <text className="qm-name" x={levelAt.x} y={levelAt.y + 4} textAnchor="middle">niveau</text>}
      {strike !== null && strike > axes.x.min && strike < axes.x.max && inside(0) && (
        <g>
          <line className="qm-axis" x1={x(strike)} x2={x(strike)} y1={y(0) - 4} y2={y(0) + 4} />
          <text className="qm-name" x={x(strike)} y={y(0) - 9} textAnchor="middle">K</text>
        </g>
      )}
      {'x' in values && <line className="qm-now" x1={x(at)} x2={x(at)} y1={box.top} y2={box.bottom} />}
      {marks(spec, values, open).filter((m) => inside(m.at.y) && m.at.x >= axes.x.min - 1e-9 && m.at.x <= axes.x.max + 1e-9)
        .map((m) => <Sign key={`${m.id}${m.at.x}`} mark={m.mark} x={x(m.at.x)} y={y(m.at.y)} />)}
      {dots.map((dot) => (inside(dot.y) ? (
        <g key={dot.tone}>
          <line className="qm-now" data-tone={dot.tone} x1={box.left} x2={x(at)} y1={y(dot.y)} y2={y(dot.y)} />
          {(dot.tone === 'b' || !pulled(spec, 'x') || !set) && <Dot x={x(at)} y={y(dot.y)} tone={dot.tone} />}
        </g>
      ) : (
        <path key={dot.tone} className="qm-point" data-tone={dot.tone}
          d={dot.y > axes.y.max ? `M${x(at)} ${box.top - 1}l6 9h-12Z` : `M${x(at)} ${box.bottom + 1}l6 -9h-12Z`} />
      )))}
      {attempt && <Tried attempt={attempt} box={box} x={x} y={y} />}
      <Pulls spec={spec} values={values} box={box} list={pulls} set={set}>
        {main && <Bubble at={{ x: x(at), y: spot(main.y) }} id={bubbleId(spec)} text={bubbleText(spec, values, open)} box={box} width={width} height={height}
          away={dots.filter((dot) => dot !== main).map((dot) => y(dot.y))} />}
      </Pulls>
    </Svg>
  );
}

// ---- loi ----------------------------------------------------------------------------------------------------

/** The line between the values counted and the others: at the threshold, or as near as it can be without crossing
 * a bar. */
function wallAt(xs: readonly number[], seuil: number, side: string | undefined, x: Scale, thick: number, box: Box): number {
  const left = xs.filter((v) => (side === 'gauche' ? v <= seuil + 1e-9 : v < seuil - 1e-9));
  const right = xs.filter((v) => !left.includes(v));
  const low = left.length ? x(Math.max(...left)) + thick / 2 + 3 : box.left;
  const high = right.length ? x(Math.min(...right)) - thick / 2 - 3 : box.right;
  return low > high ? (low + high) / 2 : Math.min(high, Math.max(low, x(seuil)));
}

export function LawFigure(props: Props) {
  const { spec, values, width, height, open, axes, set } = props;
  const hidden = (name: string) => (spec.sans?.includes(name) ?? false) || (!open && spec.masquer.includes(name));
  const law = lawOf(spec, values);
  const titleX = `${spec.noms['x'] ? `${spec.noms['x']} ` : 'valeur de '}X${spec.unites['x'] ? ` (${spec.unites['x']})` : ''}`;
  const box: Box = { left: gutter([axes.y]), right: width - 4, top: spec.cote ? 62 : 36, bottom: height - (titleX ? 54 : 38) };
  // The room of one bar: the smallest distance between two values.
  const gap = law.reduce((best, c, k) => (k === 0 ? best : Math.min(best, c.x - law[k - 1]!.x)), Infinity);
  const slot = (box.right - box.left) / ((axes.x.max - axes.x.min) / (Number.isFinite(gap) ? gap : 1) + 1);
  const pad = Math.min(slot / 2, 30) + 1;
  const x = scaler(axes.x, box.left + pad, box.right - pad);
  const y = scaler(axes.y, box.bottom, box.top);
  const thick = Math.min(30, Math.max(1.6, slot * (law.length > 40 ? 0.62 : 0.74)));
  const side = spec.cote;
  const seuil = val(values, 'seuil');
  const cut = side !== undefined && !hidden('seuil');
  const wall = wallAt(law.map((c) => c.x), seuil, side, x, thick, box);
  const written = spec.famille === 'finie' && !hidden('cumul') && slot > 40;
  const [m, s] = [mean(law), deviation(law)];
  const spread = !hidden('esperance') && !hidden('ecart_type') && s > 0;
  const foot = box.bottom + 9;
  // The handle of the threshold, on top of its line.
  const grip = { x: side === 'egal' ? x(seuil) : wall, y: box.top - 18 };
  const way = side === 'gauche' ? -1 : 1;
  return (
    <Svg {...props}>
      {ticks(axes.y).map((k) => (
        <g key={k}>
          <line className="qm-grid" x1={box.left} x2={box.right} y1={y(k)} y2={y(k)} />
          <text className="qm-tick" x={box.left - 7} y={y(k) + 4} textAnchor="end">{frNumber(k)}</text>
        </g>
      ))}
      <text className="qm-title" x={0} y={12}>probabilité</text>
      {law.filter((c) => c.x >= axes.x.min - 1e-9 && c.x <= axes.x.max + 1e-9).map((c) => {
        const top = y(Math.min(c.p, axes.y.max));
        const over = c.p > axes.y.max + 1e-9;
        return (
          <g key={c.x}>
            <rect className="qm-stick" data-in={cut && counted(c.x, seuil, side) ? 'true' : undefined} x={x(c.x) - thick / 2} y={top} width={thick}
              height={Math.max(0, box.bottom - top)} rx={thick > 14 ? 6 : thick > 8 ? 3 : 0} />
            {over && <path className="qm-break" d={`M${x(c.x) - thick / 2 - 3} ${box.top + 15}l${thick + 6} -6`} />}
            {(written || over) && <text className="qm-stick-value" x={x(c.x)} y={top - 5} textAnchor="middle">{frComputed(c.p, 3).text}</text>}
          </g>
        );
      })}
      <line className="qm-axis" x1={box.left} x2={box.right} y1={box.bottom} y2={box.bottom} />
      {cut && (
        <g>
          <line className="qm-wall" x1={grip.x} x2={grip.x} y1={grip.y} y2={box.bottom} />
          {side !== 'egal' && <path className="qm-wall-way" d={`M${grip.x + way * 15} ${grip.y}h${way * 13}m${way * -4.5} -4l${way * 4.5} 4l${way * -4.5} 4`} />}
        </g>
      )}
      {spread && <path className="qm-spread" d={`M${Math.max(box.left, x(m - s))} ${foot - 4}v8m0 -4H${Math.min(box.right, x(m + s))}m0 -4v8`} />}
      {!hidden('esperance') && <path className="qm-mean" d={`M${x(m)} ${box.bottom + 2}l6.5 12h-13Z`} />}
      {ticks(axes.x).map((k) => <text key={k} className="qm-tick" x={x(k)} y={box.bottom + 32} textAnchor="middle">{frNumber(k)}</text>)}
      <text className="qm-title" x={width} y={height - 4} textAnchor="end">{titleX}</text>
      {cut && (
        <Pulls spec={spec} values={values} box={box} set={set}
          list={pulled(spec, 'seuil') ? [{ name: 'seuil', at: grip, tone: 'a', way: 'x', r: 11, to: (p) => valueAt(axes.x, box.left + pad, box.right - pad, p.x) }] : []}>
          <Bubble at={grip} id={bubbleId(spec)} text={bubbleText(spec, values, open)} box={box} width={width} height={height} beside={way} />
        </Pulls>
      )}
    </Svg>
  );
}

// ---- frequence ------------------------------------------------------------------------------------------------

/** What is written in the box of one draw: 'P', '6', '+35'. */
function drawText(issue: ManipIssue, bet: boolean, faces: boolean): string {
  if (bet) return `${issue.valeur > 0 ? '+' : ''}${frNumber(issue.valeur)}`;
  return faces ? issue.nom ?? '' : (issue.nom ?? '').charAt(0).toLocaleUpperCase('fr');
}

export function DrawFigure(props: Props) {
  const { spec, values, width, height, open, axes, set } = props;
  const hidden = (name: string) => !open && spec.masquer.includes(name);
  const n = Math.floor(val(values, 'n'));
  const bet = spec.famille === 'pari';
  const sums = totals(spec);
  const box: Box = { left: gutter([axes.y]), right: width - margin(axes.x), top: 58, bottom: height - footOf('') };
  const x = scaler(axes.x, box.left, box.right);
  const y = scaler(axes.y, box.bottom, box.top);
  const far = box.bottom - box.top;
  const near: Scale = (value) => Math.min(box.bottom + far, Math.max(box.top - far, y(value)));
  // Every one of the first draws, then one point per half pixel.
  const jump = Math.max(1, Math.floor(axes.x.max / 600));
  const points: Vec[] = [];
  for (let k = 1; k <= n; k += k < 150 ? 1 : jump) points.push({ x: k, y: sums[k]! / k });
  if (n > 0 && points[points.length - 1]!.x !== n) points.push({ x: n, y: sums[n]! / n });
  const now = n > 0 ? sums[n]! / n : null;
  const theory = limit(spec);
  const secret = hidden(bet ? 'esperance' : 'probabilite');
  const dot = { x: x(n), y: now === null ? y(clampTo(axes.y, 0)) : y(clampTo(axes.y, now)) };
  // The last draws, the newest on the right.
  const texts = spec.issues!.map((issue) => drawText(issue, bet, spec.famille === 'de'));
  const cell = Math.max(21, ...texts.map((text) => textWidth(text) + 9));
  const start = 62;
  const last = drawn(spec, n).slice(-Math.floor((width - start) / (cell + 3)));
  return (
    <Svg {...props}>
      <text className="qm-note" x={0} y={15}>{n === 0 ? 'aucun résultat : appuie sur Lancer' : 'derniers :'}</text>
      {last.map((issue, k) => {
        const good = bet ? issue.valeur > 0 : issue.favorable === true;
        return (
          <g key={k} className="qm-draw" data-good={good ? 'true' : undefined} transform={`translate(${start + k * (cell + 3)} 0)`}>
            <rect width={cell} height={21} rx={7} />
            <text x={cell / 2} y={15} textAnchor="middle">{drawText(issue, bet, spec.famille === 'de')}</text>
          </g>
        );
      })}
      <Legend y={43} items={[{ tone: 'a', text: bet ? `gain moyen${spec.unites['x'] ? ` (${spec.unites['x']})` : ''}` : 'fréquence observée', className: 'qm-line' },
        ...(secret ? [] : [{ tone: 'b', text: bet ? 'espérance' : 'probabilité', className: 'qm-line-other' }])]} />
      <Frame box={box} tx={axes.x} ty={axes.y} x={x} y={y} titleX="" titleY="" />
      <clipPath id="qm-clip-n"><rect x={box.left} y={box.top - 2} width={box.right - box.left + 4} height={box.bottom - box.top + 4} /></clipPath>
      {!secret && <line className="qm-line-other" data-tone="b" x1={box.left} x2={box.right} y1={y(theory)} y2={y(theory)} />}
      <g clipPath="url(#qm-clip-n)"><path className="qm-line-run" data-tone="a" d={path(points, x, near)} /></g>
      <Pulls spec={spec} values={values} box={box} set={set} list={[{ name: 'n', at: dot, tone: 'a', way: 'x', to: (p) => valueAt(axes.x, box.left, box.right, p.x) }]}>
        <Bubble at={dot} id={bubbleId(spec)} text={bubbleText(spec, values, open)} box={box} width={width} height={height} away={secret ? [] : [y(theory)]} />
      </Pulls>
    </Svg>
  );
}
