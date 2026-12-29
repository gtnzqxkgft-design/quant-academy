// The night: the one strong image of the app. A band with a drawn sky, and the chapter as a constellation: one point by
// section, a star at the end for the quiz. Everything is drawn once, nothing moves by itself.
//
//   <Nuit bord="haut"><Constellation points={…} quiz="a-faire" /><h1 className="qa-nuit-titre">…</h1></Nuit>

import { useId, useLayoutEffect, useMemo, useRef, useState, type ReactNode } from 'react';
import { useNightBar } from './theme';
import type { Etat } from './base';

/** The same sky every time: numbers between 0 and 1 drawn from a word. */
export function hasard(graine: string): () => number {
  let h = 2166136261;
  for (let k = 0; k < graine.length; k += 1) h = Math.imul(h ^ graine.charCodeAt(k), 16777619);
  return () => {
    h = Math.imul(h ^ (h >>> 15), 2246822507);
    h = Math.imul(h ^ (h >>> 13), 3266489909);
    h ^= h >>> 16;
    return (h >>> 0) / 4294967296;
  };
}

/** The stars behind a band: 44 points, faint towards the bottom, where the text and the button are. */
export function Ciel({ graine = 'nuit' }: { graine?: string }) {
  const id = useId();
  const stars = useMemo(() => {
    const next = hasard(graine);
    return Array.from({ length: 44 }, () => ({ x: next() * 400, y: next() * 220, r: 0.5 + next() * 0.9, o: 0.15 + next() * 0.45 }));
  }, [graine]);
  return (
    <svg className="qa-ciel" viewBox="0 0 400 220" preserveAspectRatio="xMidYMin slice" aria-hidden="true">
      <defs>
        <linearGradient id={`${id}g`} x1="0" y1="0" x2="0" y2="1"><stop offset="0.45" stopColor="#fff" /><stop offset="1" stopColor="#000" /></linearGradient>
        <mask id={`${id}m`}><rect width="400" height="220" fill={`url(#${id}g)`} /></mask>
      </defs>
      <g mask={`url(#${id}m)`} fill="currentColor">
        {stars.map((star, k) => <circle key={k} cx={star.x.toFixed(1)} cy={star.y.toFixed(1)} r={star.r.toFixed(2)} opacity={star.o.toFixed(2)} />)}
      </g>
    </svg>
  );
}

/** `bord="haut"`: the first thing of a page. On a phone it runs from edge to edge under the clock, and the bar of the browser
 * takes its colour; from 768 px it is a panel like the others. */
export function Nuit({ bord = 'panneau', graine, className = '', children, ...data }:
  { bord?: 'haut' | 'panneau'; graine?: string; className?: string; children: ReactNode; 'aria-label'?: string; [data: `data-${string}`]: string | undefined }) {
  useNightBar(bord === 'haut');
  return (
    <section className={`qa-nuit ${className}`} data-bord={bord} {...data}>
      <Ciel graine={graine} />
      <div className="qa-nuit-corps">{children}</div>
    </section>
  );
}

export interface Point { etat: Etat; titre: string; part?: number }     // part: done of the section he is in, 0 to 1

const STAR = 'M0-10L2.6-2.6 10 0 2.6 2.6 0 10-2.6 2.6-10 0-2.6-2.6z';
const court = (titre: string): string => (titre.length > 34 ? `${titre.slice(0, 32).trimEnd()}…` : titre);

/** The chapter drawn: a point by section, joined up to where the student is; the star is the quiz, lit once passed. Drawn at
 * the size of its box, so that the names keep the size of a caption on every screen. */
export function Constellation({ points, quiz, haut = 132, noms = true, graine = 'chapitre', className = '', nom = 'section' }:
  { points: readonly Point[]; quiz?: Etat; nom?: 'section' | 'jour'; haut?: number; noms?: boolean; graine?: string; className?: string }) {
  const box = useRef<HTMLDivElement>(null);
  const [width, setWidth] = useState(350);
  useLayoutEffect(() => {
    const el = box.current;
    if (!el) return undefined;
    const read = () => { if (el.clientWidth > 0) setWidth(el.clientWidth); };
    read();
    if (typeof ResizeObserver === 'undefined') return undefined;
    const watch = new ResizeObserver(read);
    watch.observe(el);
    return () => watch.disconnect();
  }, []);
  const count = points.length + (quiz ? 1 : 0);
  const places = useMemo(() => {
    const next = hasard(graine);
    const edge = Math.min(24, width / 12);
    return Array.from({ length: count }, (_, k) => ({
      x: count === 1 ? width / 2 : edge + (k * (width - 2 * edge)) / (count - 1),
      y: quiz && k === count - 1 ? haut * 0.38 : haut * (k % 2 ? 0.4 : 0.74) + (next() - 0.5) * haut * 0.16,
    }));
  }, [count, quiz === undefined, graine, width, haut]);                // eslint-disable-line react-hooks/exhaustive-deps
  const done = points.filter((point) => point.etat === 'fait').length;
  const where = points.findIndex((point) => point.etat === 'ici');
  const lit = (k: number) => (points[k]?.etat === 'fait' ? 1 : points[k]?.etat === 'ici' ? points[k]!.part ?? 0 : 0);
  const label = `${done} ${nom}${done > 1 ? 's' : ''} sur ${points.length} ${nom === 'jour' ? 'fait' : 'faite'}${done > 1 ? 's' : ''}`
    + (where >= 0 ? `, tu en es à « ${points[where]!.titre} »` : '') + (quiz === 'fait' ? ', quiz réussi' : quiz ? ', puis le quiz' : '');
  // Two names at most: where he is, and the quiz. The second gives way when they would touch.
  const half = (text: string) => text.length * 3.7;
  const name = (k: number, text: string) => {
    const { x, y } = places[k]!;
    return { x: Math.min(Math.max(x, half(text) + 2), width - half(text) - 2), y: y > haut * 0.56 ? y + 28 : y - 20, text };
  };
  const here = noms && where >= 0 ? name(where, court(points[where]!.titre)) : null;
  const end = noms && quiz ? name(count - 1, 'Quiz') : null;
  const clash = here && end && Math.abs(here.y - end.y) < 18 && Math.abs(here.x - end.x) < half(here.text) + half(end.text) + 8;
  return (
    <div className={`qa-constellation ${className}`} ref={box} style={{ height: haut }}>
      <svg width={width} height={haut} viewBox={`0 0 ${width} ${haut}`} role="img" aria-label={label}>
        {places.slice(0, -1).map((a, k) => {
          const b = places[k + 1]!;
          const part = lit(k);
          return (
            <g key={k}>
              {part < 1 && <path className="qa-constellation-suite" d={`M${a.x.toFixed(1)} ${a.y.toFixed(1)}L${b.x.toFixed(1)} ${b.y.toFixed(1)}`} />}
              {part > 0 && <path className="qa-constellation-trait" d={`M${a.x.toFixed(1)} ${a.y.toFixed(1)}L${(a.x + (b.x - a.x) * part).toFixed(1)} ${(a.y + (b.y - a.y) * part).toFixed(1)}`} />}
            </g>
          );
        })}
        {points.map((point, k) => {
          const { x, y } = places[k]!;
          return (
            <g key={k} transform={`translate(${x.toFixed(1)} ${y.toFixed(1)})`} data-etat={point.etat}>
              {point.etat === 'ici' && <circle className="qa-point-halo" r="15" />}
              <circle className="qa-point" r={point.etat === 'ici' ? 6.5 : point.etat === 'fait' ? 5.5 : 4.5} />
            </g>
          );
        })}
        {quiz && <path className="qa-point-etoile" data-etat={quiz} d={STAR} transform={`translate(${places.at(-1)!.x.toFixed(1)} ${places.at(-1)!.y.toFixed(1)}) scale(${quiz === 'fait' ? 1.5 : 1.25})`} />}
        {[here, clash ? null : end].map((one, k) => one && <text key={k} x={one.x} y={one.y} textAnchor="middle" aria-hidden="true">{one.text}</text>)}
      </svg>
    </div>
  );
}
