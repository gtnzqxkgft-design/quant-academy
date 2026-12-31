// The covers of the library: one plate per domain, one line drawing per module (100 × 100 grid), the title.
// A module without its own drawing takes the one of its department. The drawings say nothing by themselves: aria-hidden.

import type { ReactNode } from 'react';
import { Link } from 'wouter';
import type { Domain, ModuleInfo } from '../../content/types';
import { namedModules, plural, shortTitle } from '../../ui/format';
import { Couverture } from '../../ui/Couverture';
import { couvertureDe, Dessin, Vignette } from '../../ui/Dessin';
import { Icon } from '../../ui/icons';
import { MathText } from '../../ui/katex';
import { MODULE_DRAWINGS } from './drawings';
import type { Book } from './library';

const DOT = { fill: 'currentColor', stroke: 'none' } as const;

const DRAWINGS: Record<string, ReactNode> = {
  ...MODULE_DRAWINGS,
  // modules
  'MATH-101': <><path d="M50 24v56M32 80h36M20 34h60" /><path d="M20 34L8 60h24zM80 34L68 60h24z" /><circle cx="50" cy="24" r="4" {...DOT} /></>,
  'MATH-102': <><path d="M16 12v72h72" /><path d="M22 82C26 46 44 30 88 24" /></>,
  'MATH-103': <><path d="M10 82c30 0 28-54 80-58" /><path d="M20 88L84 14" /><circle cx="51" cy="51" r="4.5" {...DOT} /></>,
  'MATH-105': <><path d="M26 14H14v72h12M74 14h12v72H74" />{[30, 50, 70].flatMap((y) => [32, 50, 68].map((x) => <circle key={`${x}-${y}`} cx={x} cy={y} r="3.6" {...DOT} />))}</>,
  'PROB-101': <><rect x="16" y="22" width="44" height="44" rx="9" /><rect x="52" y="46" width="38" height="38" rx="8" transform="rotate(14 71 65)" />{[[27, 33], [38, 44], [49, 55]].map(([x, y]) => <circle key={x} cx={x} cy={y} r="3.6" {...DOT} />)}<circle cx="71" cy="65" r="3.6" {...DOT} /></>,
  'INFO-101': <><rect x="10" y="18" width="80" height="62" rx="8" /><path d="M10 32h80" /><path d="M24 46l12 10-12 10M46 68h20" /></>,
  'FIN-101': <><path d="M22 16v64M44 28v60M66 10v58M86 20v44" /><rect x="16" y="32" width="12" height="28" {...DOT} /><rect x="38" y="44" width="12" height="28" /><rect x="60" y="22" width="12" height="28" {...DOT} /><rect x="80" y="30" width="12" height="18" /></>,
  'FIN-102': <><rect x="12" y="14" width="76" height="72" rx="6" /><path d="M50 14v72M12 32h76" /><path d="M22 45h18M22 57h12M22 69h18M60 45h18M60 57h18M60 69h10" /></>,
  'FIN-103': <><rect x="8" y="14" width="34" height="26" rx="5" /><rect x="58" y="14" width="34" height="26" rx="5" /><rect x="33" y="62" width="34" height="26" rx="5" /><path d="M42 27h16M75 40v12c0 14-8 23-8 23M25 40v12c0 14 8 23 8 23" /></>,
  'FIN-104': <><path d="M14 86V62M32 86V48M50 86V56" strokeWidth="9" /><circle cx="64" cy="36" r="20" /><path d="M78 51l14 15" strokeWidth="5" /></>,
  'PRO-104': <><rect x="10" y="16" width="80" height="68" rx="5" /><path d="M10 33h80M10 50h80M10 67h80M34 16v68M62 16v68" /><rect x="34" y="50" width="28" height="17" {...DOT} /></>,
  'PRO-107': <><rect x="10" y="32" width="80" height="52" rx="7" /><path d="M36 32v-9a6 6 0 0 1 6-6h16a6 6 0 0 1 6 6v9M10 54h80M50 48v12" /></>,
  'PHYS-101': <><circle cx="50" cy="50" r="7" {...DOT} /><circle cx="50" cy="50" r="19" /><circle cx="50" cy="50" r="31" /><circle cx="50" cy="50" r="43" /><circle cx="69" cy="50" r="3.4" {...DOT} /><circle cx="34" cy="77" r="4.4" {...DOT} /><circle cx="77" cy="16.5" r="5" {...DOT} /></>,
  'PHYS-102': <><path d="M8 84h84" /><path d="M14 82C32 8 64 8 86 82" strokeDasharray="5 6" /><path d="M14 82l17-40M31 42l-10 7M31 42l2 12" /><circle cx="50" cy="27" r="5" {...DOT} /></>,
  'REC-101': <><path d="M12 18h50a6 6 0 0 1 6 6v22a6 6 0 0 1-6 6H32L18 64V52h-6a6 6 0 0 1-6-6V24a6 6 0 0 1 6-6z" /><path d="M76 38h12a6 6 0 0 1 6 6v22a6 6 0 0 1-6 6h-6v12L68 72H46" /><path d="M20 30h34M20 40h22" /></>,
  // departments
  MATH: <path d="M68 16c-12-6-18 4-19 16L45 70c-1 12-8 20-18 14M32 46h34" />,
  PROB: <><path d="M8 82c22 0 24-60 42-60s20 60 42 60" /><path d="M8 88h84M50 22v66" /></>,
  INFO: <><circle cx="22" cy="28" r="8" /><circle cx="22" cy="72" r="8" /><circle cx="52" cy="50" r="8" /><circle cx="82" cy="50" r="8" /><path d="M29 33l16 12M29 67l16-12M60 50h14" /></>,
  CULT: <><path d="M22 30h56M26 30c-9 0-10 12-2 12 5 0 5-7 0-7M74 30c9 0 10 12 2 12-5 0-5-7 0-7" /><path d="M34 40v38M45 40v38M55 40v38M66 40v38M26 78h48M18 88h64" /><path d="M20 20h60" strokeWidth="5" /></>,
  LOG: <><rect x="10" y="58" width="22" height="22" rx="3" /><rect x="39" y="58" width="22" height="22" rx="3" {...DOT} /><rect x="68" y="58" width="22" height="22" rx="3" /><path d="M21 58V38a8 8 0 0 1 8-8h42a8 8 0 0 1 8 8v20M50 58V22M43 29l7-8 7 8M8 88h84" /></>,
  IA: <><circle cx="20" cy="30" r="7" /><circle cx="20" cy="70" r="7" /><circle cx="50" cy="18" r="7" /><circle cx="50" cy="50" r="7" {...DOT} /><circle cx="50" cy="82" r="7" /><circle cx="80" cy="50" r="7" /><path d="M27 28l16-7M26 35l18 11M26 66l18-12M27 73l16 7M24 36l22 39M24 64l22-39M57 21l18 24M57 50h16M57 79l18-24" /></>,
  FIN: <><path d="M10 80l24-24 16 14 38-44" /><path d="M66 24h24v24" /></>,
  QUANT: <path d="M76 26V16H24l28 34-28 34h52V74" />,
  PORT: <><circle cx="48" cy="52" r="34" /><path d="M48 52V18M48 52l29 18M48 52L22 74" /></>,
  HF: <><path d="M10 50c20 0 26-28 80-32" /><path d="M10 50c20 0 26 28 80 32" /><path d="M10 50h80" strokeDasharray="4 6" /></>,
  PRO: <><rect x="18" y="12" width="64" height="76" rx="7" /><path d="M30 34l5 5 9-10M30 60l5 5 9-10M54 36h16M54 62h16" /></>,
  PHYS: <><circle cx="50" cy="50" r="6" {...DOT} /><ellipse cx="50" cy="50" rx="42" ry="16" /><ellipse cx="50" cy="50" rx="42" ry="16" transform="rotate(60 50 50)" /><ellipse cx="50" cy="50" rx="42" ry="16" transform="rotate(120 50 50)" /></>,
  REC: <><circle cx="50" cy="32" r="15" /><path d="M18 88c2-22 14-32 32-32s30 10 32 32" /></>,
  // domains (the tiles)
  maths: <><path d="M10 82c30 0 28-54 80-58" /><path d="M20 88L84 14" /><circle cx="51" cy="51" r="4.5" {...DOT} /></>,
  info: <><rect x="10" y="18" width="80" height="62" rx="8" /><path d="M10 32h80" /><path d="M24 46l12 10-12 10M46 68h20" /></>,
};
DRAWINGS['physique'] = DRAWINGS['PHYS'];
DRAWINGS['finance'] = DRAWINGS['FIN-101'];
DRAWINGS['pro'] = DRAWINGS['PRO'];
DRAWINGS['ia'] = DRAWINGS['IA'];
DRAWINGS['logistique'] = DRAWINGS['LOG'];
DRAWINGS['culture'] = DRAWINGS['CULT'];
DRAWINGS['studio'] = <><path d="M30 32L12 50l18 18M70 32l18 18-18 18" /><path d="M43 36v28l22-14z" /></>;

/** `names`: the drawing asked first, then those that take its place. */
export function Drawing({ names, className }: { names: readonly string[]; className?: string }) {
  const name = names.find((one) => DRAWINGS[one] !== undefined);
  return name === undefined ? null : (
    <svg viewBox="0 0 100 100" className={className} fill="none" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      {DRAWINGS[name]}
    </svg>
  );
}

export const inkOf = (domain: Domain | 'langues') => ({ ['--qa-cover' as string]: `var(--qa-c-${domain})`, ['--qa-trait' as string]: `var(--qa-t-${domain})` });

/** The plate of a module alone, at the start of a row. */
export function Plaque({ module, grande = false }: { module: ModuleInfo; grande?: boolean }) {
  const image = couvertureDe(module);
  return (
    <span className="qa-plaque" data-grande={grande || undefined} style={inkOf(module.domain)} aria-hidden="true">
      {image ? <Dessin src={image} /> : <Drawing names={[module.id, module.departement, module.domain]} className="qa-plaque-art" />}
    </span>
  );
}

/** The words for the level a module is written at (module.toml, `niveau`). */
export const NIVEAUX = { fondamental: 'Bases', intermediaire: 'Intermédiaire', avance: 'Avancé' } as const;

/** « 1 h 50 », without « environ »: a cover has no room for it. */
export function short(minutes: number): string {
  const near = Math.max(5, Math.round(minutes / 5) * 5);
  const h = Math.floor(near / 60);
  return h === 0 ? `${near}\u00a0min` : `${h}\u00a0h${near % 60 ? `\u00a0${String(near % 60).padStart(2, '0')}` : ''}`;
}

export function BookCover({ book }: { book: Book }) {
  const { module, chapters, state, share } = book;
  const image = couvertureDe(module);
  const percent = Math.round(share * 100);
  return (
    <Link href={`/cours/${module.id}`} className="qa-book" data-module={module.id} data-state={state}>
      <span className="qa-cover" data-dessin={image ? '' : undefined} style={inkOf(module.domain)}>
        {image ? <Dessin src={image} /> : (
          <>
            <Couverture matiere={module.domain} trame />
            <Drawing names={[module.id, module.departement, module.domain]} className="qa-cover-art" />
          </>
        )}
        <span className="qa-cover-title">{shortTitle(module.titre)}</span>
        {state === 'cours' && <span className="qa-cover-bar" aria-hidden="true"><i style={{ width: `${Math.max(4, percent)}%` }} /></span>}
        {state === 'fini' && <span className="qa-cover-done" aria-hidden="true"><Icon name="check" size={16} strokeWidth={2.6} /></span>}
      </span>
      <span className="qa-book-meta">
        {plural(chapters.length, 'chapitre')} · {short(book.minutes)}
        {state === 'cours' && <span className="block">Commencé, {percent}{'\u00a0'}%</span>}
        {state === 'fini' && <span className="block">Terminé</span>}
      </span>
    </Link>
  );
}

/** A course as a card: what it teaches, its level, its length, how far he is. The whole card is the link. */
export function CourseCard({ book, modules }: { book: Book; modules: readonly ModuleInfo[] }) {
  const { module, chapters, state, share } = book;
  const percent = Math.max(1, Math.round(share * 100));
  const but = namedModules(module.objectifs[0] ?? '', modules);
  return (
    <Link href={`/cours/${module.id}`} className="qa-fiche" data-module={module.id} data-state={state} data-dessin={couvertureDe(module) ? '' : undefined}>
      <Plaque module={module} />
      <span className="qa-fiche-corps">
        <span className="qa-fiche-titre">{shortTitle(module.titre)}</span>
        {/* KaTeX is fetched only for the few aims that hold a formula */}
        {but && (but.includes('$') ? <MathText className="qa-fiche-but" text={but} /> : <span className="qa-fiche-but">{but.replace(/`/g, '')}</span>)}
        <span className="qa-fiche-meta">
          {module.niveau && <span className="qa-fiche-niveau" data-niveau={module.niveau}>{NIVEAUX[module.niveau]}</span>}
          <span>{plural(chapters.length, 'chapitre')}</span>
          <span>{short(book.minutes)}</span>
          {state === 'fini' && <span className="qa-fiche-fini"><Icon name="check" size={14} strokeWidth={2.6} />Terminé</span>}
        </span>
        {state === 'cours' && (
          <span className="qa-fiche-avance"><span className="qa-fiche-barre" aria-hidden="true"><i style={{ width: `${Math.max(3, percent)}%` }} /></span>{percent}{'\u00a0'}%<span className="sr-only"> fait</span></span>
        )}
      </span>
    </Link>
  );
}

export function WeekCover({ titre, days, minutes, signe, n, dessin }: { titre: string; days: number; minutes: number; signe: string; n: number; dessin?: string }) {
  return (
    <Link href="/langues/zh" className="qa-book" data-semaine={n}>
      <span className="qa-cover" data-dessin={dessin ? '' : undefined} style={inkOf('langues')}>
        {dessin ? <Vignette svg={dessin} /> : (
          <>
            <Couverture matiere="langues" trame />
            <span className="qa-cover-sign" lang="zh-Hans" aria-hidden="true">{signe}</span>
          </>
        )}
        <span className="qa-cover-title">{titre}</span>
      </span>
      <span className="qa-book-meta">Semaine {n} · {plural(days, 'jour')}<span className="block">{short(minutes)}</span></span>
    </Link>
  );
}
