// One drawing by subject, on its deep colour. The fine lines behind each of them are computed, never decoration alone: the
// tangents of a parabola draw the parabola, the paths of the finance cover are random walks, the grid is the one of a terminal.
// The drawings say nothing by themselves: aria-hidden.

import type { ReactNode } from 'react';
import type { Domain } from '../content/types';

export type Matiere = Domain | 'langues' | 'studio';

const L = 480;
const H = 220;
const OCRE = '#E5B871';

/** The lines y = 2ax - a², tangent to y = x² at each a: their envelope is the curve. */
export function tangentes(w: number, h: number, n: number): string {
  const X = (x: number) => (w * (0.5 + x * 0.42)).toFixed(0);
  const Y = (y: number) => (h * (1.02 - y * 0.62)).toFixed(0);
  let d = '';
  for (let k = 0; k <= n; k += 1) {
    const a = -1.15 + (2.3 * k) / n;
    d += `M${X(-1.6)} ${Y(-3.2 * a - a * a)}L${X(1.6)} ${Y(3.2 * a - a * a)}`;
  }
  return d;
}

/** The parabola itself, and its tangent at a, from a - g to a + e. */
export function parabole(w: number, h: number, a: number, g: number, e: number): { courbe: string; tangente: string; x: number; y: number } {
  const X = (x: number) => w * (0.5 + x * 0.42);
  const Y = (y: number) => h * (1.02 - y * 0.62);
  let courbe = '';
  for (let k = -23; k <= 23; k += 1) courbe += `${k === -23 ? 'M' : 'L'}${X(k / 20).toFixed(1)} ${Y((k / 20) ** 2).toFixed(1)}`;
  const t = (x: number) => `${X(x).toFixed(1)} ${Y(2 * a * x - a * a).toFixed(1)}`;
  return { courbe, tangente: `M${t(a - g)}L${t(a + e)}`, x: X(a), y: Y(a * a) };
}

/** Always the same draws: a cover does not change from one visit to the next. */
function hasard(seed: number): () => number {
  let s = seed;
  return () => {
    s = (s * 48271) % 2147483647;
    return s / 2147483647;
  };
}

function marches(n: number, seed: number, y0: number, pas: number): string {
  const r = hasard(seed);
  const gauss = () => Math.sqrt(-2 * Math.log(r())) * Math.cos(2 * Math.PI * r());
  let d = '';
  for (let k = 0; k < n; k += 1) {
    let y = y0;
    d += `M0 ${y}`;
    for (let x = 11; x <= L + 11; x += 11) {
      y += -1.1 + pas * gauss();
      d += `L${x} ${y.toFixed(1)}`;
    }
  }
  return d;
}

function reseau(): { liens: { d: string; w: number }[]; noeuds: { x: number; y: number; r: number; vif: boolean }[] } {
  const couches: [number, number[]][] = [[210, [60, 110, 160]], [290, [38, 86, 134, 182]], [370, [60, 110, 160]], [440, [110]]];
  const r = hasard(77);
  const liens: { d: string; w: number }[] = [];
  couches.slice(0, -1).forEach(([x1, a], i) => {
    const [x2, b] = couches[i + 1]!;
    for (const y of a) for (const z of b) liens.push({ d: `M${x1} ${y}L${x2} ${z}`, w: 0.6 + 2.6 * r() ** 2 });
  });
  const vifs = new Set(['1-86', '2-110', '3-110']);
  return { liens, noeuds: couches.flatMap(([x, ys], i) => ys.map((y) => ({ x, y, r: i === 3 ? 14 : 10, vif: vifs.has(`${i}-${y}`) }))) };
}

const suite = (from: number, to: number, step: number) => Array.from({ length: Math.ceil((to - from) / step) }, (_, k) => from + k * step);
const grille = `${suite(0, L, 24).map((x) => `M${x} 0V${H}`).join('')}${suite(0, H, 24).map((y) => `M0 ${y}H${L}`).join('')}`;
const RESEAU = reseau();

/** The routes of one port to forty others: each one leaves the quay and bends with its length. */
const ROUTES = suite(-60, L + 60, 15).map((x, k) => {
  const y = 34 + 26 * ((k * 5) % 4);
  return `M336 206Q${((336 + x) / 2).toFixed(0)} ${(y - 30 - Math.abs(336 - x) * 0.22).toFixed(0)} ${x} ${y}`;
}).join('');

/** Containers on the quay: left edge, top, colour, colour of the ribs. */
const BOITES: readonly (readonly [number, number, string, string])[] = [
  [196, 150, '#E9EDCB', '#A9B56E'], [290, 150, '#262C12', '#5F6B2E'], [384, 150, '#A9B56E', '#5F6B2E'],
  [243, 106, '#A9B56E', '#5F6B2E'], [337, 106, '#E9EDCB', '#A9B56E'],
];

/** A row of doors in perspective: every line of the floor and of the ceiling meets at the vanishing point. */
const FUITE = [346, 118] as const;
const FUYANTES = [0, 48, 96, 144, 192, 240].flatMap((y) => [`M-10 ${y}L${FUITE[0]} ${FUITE[1]}`, `M${L + 10} ${y}L${FUITE[0]} ${FUITE[1]}`])
  .concat([60, 140, 220, 300, 392, 440].flatMap((x) => [`M${x} -4L${FUITE[0]} ${FUITE[1]}`, `M${x} ${H + 4}L${FUITE[0]} ${FUITE[1]}`])).join('');
const PORTES = [1, 0.64, 0.41, 0.26].map((k) => {
  const [x, y] = FUITE;
  const w = 118 * k, bas = y + 92 * k, haut = y - 34 * k;
  return `M${x - w} ${bas.toFixed(1)}V${haut.toFixed(1)}a${w} ${(w * 0.72).toFixed(1)} 0 0 1 ${2 * w} 0V${bas.toFixed(1)}`;
});

/** The fine lines alone: behind the mark of a module. */
const TRAMES: Record<Matiere, ReactNode> = {
  maths: <path d={tangentes(L, H, 44)} fill="none" stroke="#DCE8F2" strokeWidth="0.9" opacity="0.32" />,
  finance: <path d={marches(20, 9, 150, 7)} fill="none" stroke="#DDEBE4" strokeLinejoin="round" opacity="0.32" />,
  ia: <g stroke="#F6E3D8" opacity="0.34">{RESEAU.liens.map(({ d, w }) => <path key={d} d={d} strokeWidth={w.toFixed(1)} />)}</g>,
  logistique: <path d={ROUTES} fill="none" stroke="#E9EDCB" strokeWidth="0.9" opacity="0.3" />,
  culture: <path d={FUYANTES} fill="none" stroke="#EFE0EB" strokeWidth="0.9" opacity="0.24" />,
  info: <path d={grille} stroke="#CFE3E4" strokeWidth="0.7" opacity="0.28" />,
  studio: <path d={grille} stroke="#CFE0F0" strokeWidth="0.7" opacity="0.16" />,
  physique: (
    <g fill="none" stroke="#C9D6E8" opacity="0.38">
      {suite(90, 420, 30).map((r) => <ellipse key={r} cx="350" cy="112" rx={r} ry={(r * 0.34).toFixed(0)} transform="rotate(-18 350 112)" />)}
    </g>
  ),
  langues: (
    <g fill="none" stroke="#F6D9CF" strokeWidth="1.4" strokeLinecap="round" opacity="0.32">
      {suite(20, 224, 34).map((y) => <path key={y} d={`M-10 ${y}h70M80 ${y + 20}l70-26M170 ${y + 4}q30 34 70 0M260 ${y - 8}l70 28M350 ${y}h70M440 ${y + 20}l70-26`} />)}
    </g>
  ),
  pro: <g fill="none" stroke="#F0E2C9" opacity="0.26">{suite(30, 420, 22).map((r) => <circle key={r} cx="390" cy="96" r={r} />)}</g>,
};

const PILES = ([[250, 3, 30], [326, 5, 34], [410, 8, 38]] as const).map(([x, n, r]) => ({ x, n, r, ry: Math.round(r * 0.28) }));

const DESSINS: Record<Matiere, ReactNode> = {
  maths: (
    <>
      <path d="M-10 214C190 214 330 170 430 6" fill="none" stroke="#fff" strokeWidth="3.5" strokeLinecap="round" />
      <path d="M262 226L470 34" stroke={OCRE} strokeWidth="2.5" strokeLinecap="round" />
      <circle cx="361" cy="134.5" r="8" fill={OCRE} stroke="var(--qa-p-maths)" strokeWidth="3" />
    </>
  ),
  finance: (
    <>
      {PILES.map(({ x, n, r, ry }) => (
        <g key={x}>
          {suite(0, n, 1).map((k) => (
            <g key={k}>
              <path d={`M${x - r} ${182 - 13 * k}v9a${r} ${ry} 0 0 0 ${2 * r} 0v-9z`} fill="#A9732F" />
              <ellipse cx={x} cy={182 - 13 * k} rx={r} ry={ry} fill={OCRE} />
            </g>
          ))}
          <ellipse cx={x} cy={182 - 13 * (n - 1)} rx={r * 0.64} ry={r * 0.17} fill="none" stroke="#B98440" strokeWidth="1.5" />
        </g>
      ))}
    </>
  ),
  ia: (
    <>
      <g stroke="#F6E3D8" opacity="0.3">{RESEAU.liens.map(({ d, w }) => <path key={d} d={d} strokeWidth={w.toFixed(1)} />)}</g>
      {RESEAU.noeuds.map(({ x, y, r, vif }) => <circle key={`${x}-${y}`} cx={x} cy={y} r={r} fill={vif ? '#F3D9B4' : '#FBF3EC'} />)}
    </>
  ),
  logistique: (
    <>
      <path d="M150 192h340" stroke="#E9EDCB" strokeWidth="3" strokeLinecap="round" opacity="0.5" />
      {BOITES.map(([x, y, fond, trait]) => (
        <g key={`${x}-${y}`}>
          <rect x={x} y={y} width="90" height="40" rx="3" fill={fond} />
          <path d={suite(x + 12, x + 84, 11).map((q) => `M${q} ${y + 8}v24`).join('')} stroke={trait} strokeWidth="2.5" />
        </g>
      ))}
      <path d="M335 -4v20M335 16l-36 24M335 16l36 24" fill="none" stroke="#F4F1E4" strokeWidth="2.5" strokeLinecap="round" />
      <rect x="290" y="40" width="90" height="40" rx="3" fill={OCRE} />
      <path d={suite(302, 374, 11).map((q) => `M${q} 48v24`).join('')} stroke="#A9732F" strokeWidth="2.5" />
    </>
  ),
  culture: (
    <>
      <circle cx={FUITE[0]} cy={FUITE[1] - 2} r="17" fill={OCRE} />
      {PORTES.map((d, k) => <path key={d} d={d} fill="none" stroke={['#F7EEF4', '#DCC2D4', '#BD97B3', '#9A6F8E'][k]} strokeWidth={[9, 6, 4, 2.6][k]} strokeLinejoin="round" />)}
      <path d={`M${FUITE[0] - 118} 210h236`} stroke="#F7EEF4" strokeWidth="3" strokeLinecap="round" opacity="0.5" />
    </>
  ),
  info: (
    <>
      <rect x="222" y="44" width="214" height="146" rx="10" fill="#10292E" />
      <path d="M222 54a10 10 0 0 1 10-10h194a10 10 0 0 1 10 10v14H222z" fill="#F1F6F5" />
      <g fill="none" strokeWidth="4" strokeLinecap="round" strokeLinejoin="round">
        <path d="M244 90l12 10-12 10" stroke={OCRE} />
        <path d="M270 110h36M320 110h50M270 158h52M336 158h64" stroke="#DCE9E8" />
        <path d="M270 134h82" stroke="#7FC3BF" />
      </g>
    </>
  ),
  studio: (
    <>
      <rect x="222" y="44" width="214" height="146" rx="10" fill="#1B222C" stroke="#33404F" />
      <g fill="none" strokeWidth="4" strokeLinecap="round">
        <path d="M242 74h34M290 74h58" stroke="#DDE4EC" />
        <path d="M242 96h62" stroke="#7FB0DC" />
        <path d="M242 118h28M284 118h44" stroke={OCRE} />
      </g>
      <g fill="#5E8BB5"><rect x="350" y="142" width="12" height="30" rx="2" /><rect x="368" y="120" width="12" height="52" rx="2" /><rect x="386" y="98" width="12" height="74" rx="2" fill="#D9A65E" /><rect x="404" y="132" width="12" height="40" rx="2" /></g>
    </>
  ),
  physique: (
    <>
      <g fill="#fff"><circle cx="60" cy="50" r="1.5" /><circle cx="130" cy="150" r="1.2" /><circle cx="210" cy="36" r="1.6" /><circle cx="455" cy="190" r="1.3" /><circle cx="250" cy="196" r="1.1" /></g>
      <path d="M244 146C286 166 440 116 456 78" fill="none" stroke={OCRE} strokeWidth="6" strokeLinecap="round" opacity="0.55" />
      <circle cx="350" cy="112" r="62" fill="#C9744A" />
      <path d="M350 50a62 62 0 0 1 0 124 84 84 0 0 0 0-124z" fill="#9C5233" />
      <path d="M244 146C252 166 456 116 456 78" fill="none" stroke={OCRE} strokeWidth="6" strokeLinecap="round" strokeDasharray="126 300" />
    </>
  ),
  langues: (
    <>
      <path d="M356 0v36" stroke="#2A1512" strokeWidth="3" />
      <path d="M332 36h48v11h-48zM332 171h48v11h-48z" fill="#2A1512" />
      <ellipse cx="356" cy="109" rx="78" ry="62" fill={OCRE} />
      <path d="M356 47a78 62 0 0 1 0 124 44 62 0 0 0 0-124z" fill="#C8924A" />
      <path d="M356 182v38M346 182v26M366 182v26" stroke={OCRE} strokeWidth="3" strokeLinecap="round" />
      <text x="356" y="129" textAnchor="middle" lang="zh-Hans" fontWeight="600" fontSize="54" fill="#7C2418">你好</text>
    </>
  ),
  pro: (
    <>
      <path d="M232 104h112a14 14 0 0 1 14 14v38a14 14 0 0 1-14 14h-66l-26 24v-24h-20a14 14 0 0 1-14-14v-38a14 14 0 0 1 14-14z" fill="#FBF6EC" />
      <path d="M332 40h92a14 14 0 0 1 14 14v36a14 14 0 0 1-14 14h-8v20l-24-20h-60a14 14 0 0 1-14-14V54a14 14 0 0 1 14-14z" fill="#2B2418" />
      <path d="M338 62h78M338 81h50" stroke={OCRE} strokeWidth="4" strokeLinecap="round" />
      <path d="M238 128h88M238 148h54" stroke="#6F5B3E" strokeWidth="4" strokeLinecap="round" />
    </>
  ),
};

/** `trame`: the fine lines without the drawing, behind the mark of a module. */
export function Couverture({ matiere, trame = false }: { matiere: Matiere; trame?: boolean }) {
  return (
    <svg viewBox={`0 0 ${L} ${H}`} preserveAspectRatio={trame ? 'xMidYMid slice' : 'xMaxYMid slice'} className="qa-couverture" data-trame={trame || undefined} aria-hidden="true">
      {TRAMES[matiere]}
      {!trame && DESSINS[matiere]}
    </svg>
  );
}

/** Behind « Reprendre »: the tangents, the curve they draw, and the one at the point. */
const GRANDE = { w: 620, h: 330 };
const NAPPE = tangentes(GRANDE.w, GRANDE.h, 60);
const POINT = parabole(GRANDE.w, GRANDE.h, 0.6, 0.55, 0.65);
export function Nappe() {
  return (
    <svg viewBox="0 0 760 300" preserveAspectRatio="xMaxYMid slice" className="qa-nappe" aria-hidden="true">
      <g transform="translate(168 -62)" fill="none">
        <path d={NAPPE} stroke="#DCE8F2" strokeWidth="0.9" opacity="0.42" />
        <path d={POINT.courbe} stroke="#fff" strokeWidth="2.4" />
        <path d={POINT.tangente} stroke={OCRE} strokeWidth="2.4" strokeLinecap="round" />
        <circle cx={POINT.x} cy={POINT.y} r="6.5" fill={OCRE} stroke="#2B4C6C" strokeWidth="2.5" />
      </g>
    </svg>
  );
}
