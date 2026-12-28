// The night: the one strong image of the app. A band with a drawn sky, and the chapter as a constellation: one point by
// section, a star at the end for the quiz. Everything is drawn once, nothing moves by itself.
//
//   <Nuit bord="haut"><NuitTitre>L'argent qui dort</NuitTitre><Constellation points={…} quiz="a-faire" /></Nuit>

import { useId, useMemo, type ReactNode } from 'react';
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
  { bord?: 'haut' | 'panneau'; graine?: string; className?: string; children: ReactNode; [data: `data-${string}`]: string | undefined }) {
  useNightBar(bord === 'haut');
  return (
    <section className={`qa-nuit ${className}`} data-bord={bord} {...data}>
      <Ciel graine={graine} />
      <div className="qa-nuit-corps">{children}</div>
    </section>
  );
}

export interface Point { etat: Etat; titre: string }

const WIDTH = 400;
const HEIGHT = 92;
const STAR = 'M0-10L2.6-2.6 10 0 2.6 2.6 0 10-2.6 2.6-10 0-2.6-2.6z';

/** The chapter drawn: a point by section, joined by a line up to where the student is; the star is the quiz, lit once passed. */
export function Constellation({ points, quiz, graine = 'chapitre', className = '' }:
  { points: readonly Point[]; quiz?: Etat; graine?: string; className?: string }) {
  const places = useMemo(() => {
    const next = hasard(graine);
    const count = points.length + (quiz ? 1 : 0);
    return Array.from({ length: count }, (_, k) => ({
      x: count === 1 ? WIDTH / 2 : 22 + (k * (WIDTH - 44)) / (count - 1),
      y: 24 + next() * (HEIGHT - 48),
    }));
  }, [points.length, quiz === undefined, graine]);                     // eslint-disable-line react-hooks/exhaustive-deps
  const done = points.filter((point) => point.etat === 'fait').length;
  const where = points.findIndex((point) => point.etat === 'ici');
  const reached = where >= 0 ? where : done === points.length ? places.length - 1 : Math.max(0, done - 1);
  const line = (from: number, to: number) => places.slice(from, to + 1).map((p, k) => `${k === 0 ? 'M' : 'L'}${p.x.toFixed(1)} ${p.y.toFixed(1)}`).join('');
  const label = `${done} section${done > 1 ? 's' : ''} sur ${points.length} faite${done > 1 ? 's' : ''}`
    + (where >= 0 ? `, tu en es à « ${points[where]!.titre} »` : '') + (quiz === 'fait' ? ', quiz réussi' : quiz ? ', puis le quiz' : '');
  return (
    <svg className={`qa-constellation ${className}`} viewBox={`0 0 ${WIDTH} ${HEIGHT}`} role="img" aria-label={label}>
      <path className="qa-constellation-suite" d={line(reached, places.length - 1)} />
      {reached > 0 && <path className="qa-constellation-trait" d={line(0, reached)} />}
      {points.map((point, k) => {
        const { x, y } = places[k]!;
        return (
          <g key={k} transform={`translate(${x.toFixed(1)} ${y.toFixed(1)})`} data-etat={point.etat}>
            {point.etat === 'ici' && <circle className="qa-point-halo" r="13" />}
            <circle className="qa-point" r={point.etat === 'ici' ? 6.5 : point.etat === 'fait' ? 5.5 : 4.5} />
          </g>
        );
      })}
      {quiz && <path className="qa-point-etoile" data-etat={quiz} d={STAR} transform={`translate(${places.at(-1)!.x.toFixed(1)} ${places.at(-1)!.y.toFixed(1)}) scale(1.15)`} />}
    </svg>
  );
}
