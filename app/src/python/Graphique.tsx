// A drawing made by a program: `plt.show()` of academy/lab/graphique.py prints it on one line, which starts with a mark no
// program writes by hand. The figure has the scene and the numbers of the « manipuler » cards.

import type { ReactNode } from 'react';
import { fixedAxis, logAxis, niceAxis, type Axis } from '../engine/manip/scale';
import { Frame, footOf, gutter, margin, scaler, textWidth, type Box } from '../screens/lesson/manip/frame';
import '../screens/lesson/manip/manip.css';

export const MARQUE = '\u001dgraphique ';

type Nombre = number | null;
interface Serie { g: 'courbe' | 'points' | 'barres' | 'histogramme' | 'niveau' | 'date'; x: Nombre[]; y: Nombre[]; t: string; r?: true; n?: string; p?: true; c?: number }
type Bornes = [Nombre, Nombre];
export interface Dessin { s: Serie[]; titre?: string; x?: string; y?: string; noms?: string[]; legende?: true; lx?: true; ly?: true; bx?: Bornes; by?: Bornes }

const WIDTH = 350;
const HEIGHT = 216;
const DASH: Record<string, string> = { '--': '7 5', ':': '2 4' };

/** The output cut into what is written and what is drawn. */
export function morceaux(sortie: string): (string | Dessin)[] {
  const out: (string | Dessin)[] = [];
  let text: string[] = [];
  const write = () => {
    if (text.join('\n').trim() !== '') out.push(text.join('\n'));
    text = [];
  };
  for (const line of sortie.split('\n')) {
    let drawn: Dessin | null = null;
    if (line.startsWith(MARQUE)) {
      try { drawn = JSON.parse(line.slice(MARQUE.length)) as Dessin; } catch { drawn = null; }
    }
    if (drawn) { write(); out.push(drawn); } else text.push(line);
  }
  write();
  return out;
}

function placed(serie: Serie): Nombre[] {
  if (!serie.r) return serie.x;
  const [first, step] = serie.x as [number, number];
  return serie.y.map((_, k) => first + k * step);
}

const real = (values: readonly Nombre[], log?: boolean): number[] => values.filter((v): v is number => v !== null && (!log || v > 0));

function axisOf(values: number[], count: number, log: boolean | undefined, bounds: Bornes | undefined, tight: boolean): Axis {
  const low = bounds?.[0] ?? Math.min(...values);
  const high = bounds?.[1] ?? Math.max(...values);
  if (values.length === 0) return niceAxis(0, 1, count);
  if (log) return logAxis(low, high, !bounds);
  return (bounds || tight) && high > low ? fixedAxis(low, high, count) : niceAxis(low, high, count);
}

export function Graphique({ dessin }: { dessin: Dessin }) {
  const series = dessin.s.map((s) => ({ ...s, x: placed(s) }));
  const names = dessin.noms;
  const bars = series.some((s) => s.g === 'barres' || s.g === 'histogramme');
  const gap = (xs: number[]) => Math.min(...xs.slice(1).map((v, k) => Math.abs(v - xs[k]!)).filter((d) => d > 0), Infinity);
  const wide = (s: Serie) => { const d = gap([...real(s.x)].sort((a, b) => a - b)); return (Number.isFinite(d) ? d : 1) * 0.72; };
  const xs = series.flatMap((s) => (s.g === 'niveau' ? [] : s.g === 'barres' ? real(s.x).flatMap((v) => [v - wide(s) / 1.6, v + wide(s) / 1.6]) : real(s.x, dessin.lx)));
  const ys = series.flatMap((s) => (s.g === 'date' ? [] : real(s.y, dessin.ly)));
  const room = (width: number) => (names ? Math.max(1, Math.ceil((names.length * (Math.max(...names.map(textWidth)) + 16)) / width)) : 1);
  const cloud = series.some((s) => s.p) && !dessin.lx && !dessin.bx && xs.length > 0 ? (Math.max(...xs) - Math.min(...xs)) * 0.04 : 0;      // a dot at the edge stays whole
  const tx = axisOf(cloud ? [...xs, Math.min(...xs) - cloud, Math.max(...xs) + cloud] : xs, 5, dessin.lx, dessin.bx, true);
  const ty = axisOf(bars && !dessin.ly ? [0, ...ys] : ys, 4, dessin.ly, dessin.by, false);
  const titleX = dessin.x ?? '';
  const box: Box = { left: gutter([ty]), right: WIDTH - (names ? 14 : margin(tx)), top: dessin.y ? 26 : 10, bottom: HEIGHT - (names ? (titleX ? 40 : 23) : footOf(titleX)) };
  const every = room(box.right - box.left);
  if (names) tx.step = every;
  const x = scaler(tx, box.left, box.right);
  const y = scaler(ty, box.bottom, box.top);
  const zero = !ty.log && ty.min <= 0 && ty.max >= 0 ? y(0) : box.bottom;
  const tone = (s: Serie, k: number) => String(s.c ?? k % 5);

  const line = (s: Serie): string => {
    let d = '';
    let up = true;
    s.x.forEach((v, k) => {
      const w = s.y[k];
      if (v === null || w === null || w === undefined || (dessin.ly && w <= 0) || (dessin.lx && v <= 0)) { up = true; return; }
      d += `${up ? 'M' : 'L'}${x(v).toFixed(1)} ${y(w).toFixed(1)}`;
      up = false;
    });
    return d;
  };
  const draw = (s: Serie, k: number): ReactNode => {
    const common = { 'data-ton': tone(s, k) };
    if (s.g === 'histogramme' || s.g === 'barres') {
      const edges = s.g === 'histogramme' ? s.y.map((_, i) => [s.x[i]!, s.x[i + 1]!] as const) : s.x.map((v) => [(v ?? 0) - wide(s) / 2, (v ?? 0) + wide(s) / 2] as const);
      return <g key={k} {...common}>{s.y.map((v, i) => v !== null && v !== 0 && (
        <rect key={i} className="qa-dessin-barre" x={x(edges[i]![0]) + 0.75} width={Math.max(1, x(edges[i]![1]) - x(edges[i]![0]) - 1.5)} y={Math.min(y(v), zero)} height={Math.abs(y(v) - zero)} rx={2} />))}</g>;
    }
    if (s.g === 'niveau') return <path key={k} {...common} className="qa-dessin-trait" data-fin="true" strokeDasharray={DASH[s.t]} d={`M${box.left} ${y(s.y[0]!)}H${box.right}`} />;
    if (s.g === 'date') return <path key={k} {...common} className="qa-dessin-trait" data-fin="true" strokeDasharray={DASH[s.t]} d={`M${x(s.x[0]!)} ${box.top}V${box.bottom}`} />;
    return (
      <g key={k} {...common}>
        {s.g === 'courbe' && s.t !== '' && <path className="qa-dessin-trait" strokeDasharray={DASH[s.t]} d={line(s)} />}
        {s.p && s.x.map((v, i) => { const w = s.y[i]; return v !== null && w !== null && w !== undefined && <circle key={i} className="qa-dessin-point" cx={x(v)} cy={y(w)} r={s.x.length <= 20 ? 5 : 3.4} />; })}
      </g>
    );
  };
  const said = series.filter((s) => s.n);
  const inside = (v: number, axis: Axis) => v >= axis.min && v <= axis.max;
  const what = `Graphique${dessin.titre ? ` : ${dessin.titre}` : ''}. ${series.length} série${series.length > 1 ? 's' : ''}${said.length ? ` : ${said.map((s) => s.n).join(', ')}` : ''}.`;
  return (
    <figure className="qm qa-dessin">
      {dessin.titre && <figcaption>{dessin.titre}</figcaption>}
      <svg className="qm-svg" viewBox={`0 0 ${WIDTH} ${HEIGHT}`} role="img" aria-label={what}>
        <Frame box={box} tx={tx} ty={ty} x={x} y={y} titleX={names ? '' : titleX} titleY={dessin.y ?? ''} foot={!names} zones={false} />
        {names && names.map((name, k) => k % every === 0 && inside(k, tx) && <text key={name} className="qm-tick" x={x(k)} y={box.bottom + 17} textAnchor="middle">{name}</text>)}
        {names && titleX && <text className="qm-title" x={box.right + 6} y={box.bottom + 34} textAnchor="end">{titleX}</text>}
        <svg x={box.left} y={box.top - 4} width={box.right - box.left + 4} height={box.bottom - box.top + 8} viewBox={`${box.left} ${box.top - 4} ${box.right - box.left + 4} ${box.bottom - box.top + 8}`}>
          {series.map(draw)}
        </svg>
      </svg>
      {dessin.legende && said.length > 0 && (
        <ul className="qa-dessin-legende">{series.map((s, k) => s.n && <li key={k} data-ton={tone(s, k)}><i data-trait={s.t || 'points'} />{s.n}</li>)}</ul>
      )}
    </figure>
  );
}
