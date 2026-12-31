// The app frame: tab bar at the bottom on a phone, rail on the left from 768 px
// (docs/quant_academy/recherche/05_synthese.md §3.5). In a lesson (`focus`), the phone shows the
// lesson alone: its own top bar and its main button take the place of the tab bar.

import { createContext, lazy, Suspense, useContext, useEffect, useMemo, useState, type MouseEvent, type ReactNode } from 'react';
import { Link, useLocation } from 'wouter';
import { loadManifest } from '../content/loader';
import type { Manifest } from '../content/types';
import { shareDone } from '../store/next';
import { todayQueue } from '../store/review';
import { useLearner, useNow } from '../store/useLearner';
import { useNext } from '../store/useNext';
import { useTitreGeneral } from './annonce';
import { ProgressBar } from './bits';
import { useRaccourcis } from './clavier';
import { versLeHaut } from './defilement';
import { useHauteur } from './ecran';
import { Icon, type IconName } from './icons';
import { Maj } from './Maj';

const AideClavier = lazy(() => import('./AideClavier').then((m) => ({ default: m.AideClavier })));

interface Tab {
  href: string;
  label: string;
  icon: IconName;
  match: (path: string) => boolean;
  wide?: true;                 // only in the rail: a phone keeps five tabs, and reaches this one from « Cours » and « Moi »
}

const TABS: Tab[] = [
  { href: '/', label: 'Aujourd\'hui', icon: 'today', match: (p) => p === '/' || p.startsWith('/lecon') || p.startsWith('/pratique') || p.startsWith('/quiz') || p.startsWith('/test') },
  { href: '/cours', label: 'Cours', icon: 'library', match: (p) => p.startsWith('/cours') || p.startsWith('/langues') },
  { href: '/revision', label: 'Réviser', icon: 'review', match: (p) => p.startsWith('/revision') },
  { href: '/carnet', label: 'Carnet', icon: 'rewind', match: (p) => p.startsWith('/carnet'), wide: true },
  { href: '/carte', label: 'Carte', icon: 'sky', match: (p) => p.startsWith('/carte') },
  { href: '/studio', label: 'Studio', icon: 'code', match: (p) => p.startsWith('/studio'), wide: true },
  { href: '/moi', label: 'Moi', icon: 'me', match: (p) => p.startsWith('/moi') || p.startsWith('/travaux') },
];

/** Title of the page until the screen gives its own (useTitre, ui/annonce.ts). */
const TITLES: [string, string][] = [
  ['/lecon', 'Leçon'], ['/pratique', 'Exercices'], ['/quiz', 'Quiz'], ['/test', 'Test'], ['/cours', 'Cours'], ['/langues', 'Langues'],
  ['/revision', 'Réviser'], ['/carnet', 'Carnet'], ['/carte', 'Carte'], ['/cloture', 'Fin de la journée'], ['/travaux', 'Travaux'], ['/studio', 'Studio'], ['/moi', 'Moi'],
];
const titleOf = (path: string): string => (path === '/' ? 'Aujourd\'hui' : TITLES.find(([start]) => path.startsWith(start))?.[1] ?? '');

/** Sent when the tab already on show is touched again, after the page went back to its top: a screen that keeps a search or a
 * choice open closes it (`window.addEventListener('qa-onglet', …)`). */
export const TAB_AGAIN = 'qa-onglet';

/** « / »: the search of the screen, or the one of the courses. */
const SEARCH = '[data-recherche], .qa-search input';

/** A work screen (reviews, practice, quiz) hides the tab bar on a phone while it runs. */
const FocusSetter = createContext<(on: boolean) => void>(() => undefined);

export function useShellFocus(on: boolean): void {
  const set = useContext(FocusSetter);
  useEffect(() => {
    set(on);
    return () => set(false);
  }, [on, set]);
}

/** What the navigation says of the student: reviews of today's queue (the number on the « Réviser » tab), and the path he follows. */
function useStanding(): { due: number; path: { id: string; titre: string; share: number } | null } {
  const [manifest, setManifest] = useState<Manifest | null>(null);
  const { events, learner } = useLearner();
  const now = useNow();
  useEffect(() => {
    let alive = true;
    loadManifest().then((m) => { if (alive) setManifest(m); }).catch(() => undefined);
    return () => { alive = false; };
  }, []);
  const due = useMemo(() => (manifest && learner ? todayQueue(manifest, learner, now).entries.length : 0), [manifest, learner, now]);
  const { work } = useNext(manifest, events, learner);
  const path = useMemo(() => {
    if (!work?.path) return null;
    const ids = new Set(work.path.modules);
    return { id: work.path.id, titre: work.path.titre, share: shareDone(work, work.manifest.modules.filter((module) => ids.has(module.id))) };
  }, [work]);
  return { due, path };
}

function Tabs({ due, wide = false }: { due: number; wide?: boolean }) {
  const [path] = useLocation();
  /** The screen of the tab itself is on show: back to its top. From a page inside it, the tab opens its first screen. */
  const again = (event: MouseEvent<HTMLAnchorElement>, href: string) => {
    if (path !== href || event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    versLeHaut();
    window.dispatchEvent(new Event(TAB_AGAIN));
  };
  return (
    <>
      {TABS.filter((tab) => wide || !tab.wide).map((tab) => {
        const current = tab.match(path);
        const badge = tab.href === '/revision' && due > 0 ? due : null;
        return (
          <Link key={tab.href} href={tab.href} className="qa-tab" aria-current={current ? 'page' : undefined} onClick={(event) => again(event, tab.href)}>
            <span className="qa-tab-icon">
              <Icon name={tab.icon} size={22} strokeWidth={current ? 2 : 1.75} />
              {badge !== null && <span className="qa-badge qa-num" aria-hidden="true">{badge}</span>}
            </span>
            <span className="qa-tab-name">{tab.label}</span>
            {/* The name read aloud starts with the visible label (WCAG 2.5.3), then the count of the badge. */}
            {badge !== null && <span className="sr-only">, {badge} {badge > 1 ? 'révisions dues' : 'révision due'}</span>}
          </Link>
        );
      })}
    </>
  );
}

export function Mark({ size = 30 }: { size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 32 32" aria-hidden="true">
      <rect width="32" height="32" rx="9" fill="#1F3A57" />
      <path d="M5 24.5C12.5 24.5 20 20 26.5 6.5" fill="none" stroke="#fff" strokeWidth="2.4" strokeLinecap="round" />
      <path d="M11.5 27L27 14" stroke="#E5B871" strokeWidth="2" strokeLinecap="round" />
      <circle cx="19.6" cy="17.8" r="2.6" fill="#E5B871" stroke="#1F3A57" strokeWidth="1.2" />
    </svg>
  );
}

export function Shell({ children, focus = false }: { children: ReactNode; focus?: boolean }) {
  const [working, setWorking] = useState(false);
  const [help, setHelp] = useState(false);
  const [path, navigate] = useLocation();
  const { due, path: followed } = useStanding();
  const [narrow, setNarrow] = useState(() => document.documentElement.dataset.rail === 'etroit');
  const fold = () => {
    const next = !narrow;
    setNarrow(next);
    if (next) document.documentElement.dataset.rail = 'etroit'; else delete document.documentElement.dataset.rail;
    try { localStorage.setItem('qa-rail', next ? 'etroit' : 'large'); } catch { /* private window: for this visit */ }
  };
  const bar = useHauteur('--qa-bas');
  const hidden = focus || working;
  useTitreGeneral(titleOf(path), path);
  useRaccourcis([
    { touches: '/', description: 'Chercher un cours', action: () => findSearch(() => navigate('/cours')) },
    { touches: '?', description: 'Afficher cette liste', action: () => setHelp(true) },
    { touches: 'Escape', description: 'Fermer une feuille ou une figure', action: () => false },
  ], 'Partout');
  return (
    <div className="qa-shell" data-focus={hidden ? 'true' : 'false'}>
      <nav className="qa-rail" aria-label="Navigation principale">
        <Link href="/" className="qa-rail-mark" aria-label="Quant Academy, accueil"><Mark /><span className="qa-rail-name" aria-hidden="true">Quant Academy</span></Link>
        <Tabs due={due} wide />
        {followed && (
          <Link href={`/cours/parcours/${followed.id}`} className="qa-rail-path" aria-current={path === `/cours/parcours/${followed.id}` ? 'page' : undefined}>
            <span>Mon parcours</span>
            <strong>{followed.titre}</strong>
            <ProgressBar value={followed.share} label={`${Math.floor(100 * followed.share)}\u202f% des leçons prêtes sont faites`} />
          </Link>
        )}
        <button type="button" className="qa-rail-fold" onClick={fold} aria-pressed={narrow} aria-label="Réduire le menu" title={narrow ? 'Agrandir le menu' : 'Réduire le menu'}>
          <Icon name={narrow ? 'chevron-right' : 'chevron-left'} size={20} /><span>Réduire</span>
        </button>
      </nav>
      <FocusSetter.Provider value={setWorking}>
        <main className="qa-main">{children}</main>
      </FocusSetter.Provider>
      {!hidden && <Maj />}
      <nav className="qa-tabbar" aria-label="Navigation principale" ref={bar}>
        <Tabs due={due} />
      </nav>
      {help && <Suspense fallback={null}><AideClavier onClose={() => setHelp(false)} /></Suspense>}
    </div>
  );
}

/** Puts the cursor in the search on show; without one, opens the courses first and waits for theirs. */
function findSearch(open: () => void): void {
  const here = document.querySelector<HTMLInputElement>(SEARCH);
  if (here) { here.focus(); here.select(); return; }
  open();
  const until = Date.now() + 3000;
  const look = () => {
    const field = document.querySelector<HTMLInputElement>(SEARCH);
    if (field) field.focus();
    else if (Date.now() < until) window.setTimeout(look, 60);
  };
  look();
}
