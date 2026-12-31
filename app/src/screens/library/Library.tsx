// #/cours — the library: every course of the app in one place. The search, one tile per subject, then one shelf per
// subject with the modules that can be opened. #/cours/matiere/:domaine: one subject alone, with what is not written yet.
// What to do today stays on « Aujourd'hui »: nothing here is a suggestion.

import { useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react';
import { Link } from 'wouter';
import type { Manifest, ModuleInfo } from '../../content/types';
import type { LangueInfo } from '../../content/langues';
import { hasLessons } from '../../engine/path';
import type { Work } from '../../store/next';
import { useLearner } from '../../store/useLearner';
import { useNext } from '../../store/useNext';
import { plural } from '../../ui/format';
import { Icon } from '../../ui/icons';
import '../../ui/library.css';
import { useLangue } from '../langues/donnees';
import { NotFound } from '../Soon';
import { LoadError, useManifest } from '../Today';
import { BookCover, CourseCard, inkOf, NIVEAUX, WeekCover } from './Cover';
import { bookOf, entriesOf, foundBy, sallesDe, search, shelves, written, type BookState, type Entry } from './library';
import { fetchModulePage } from './page';
import { PathCards } from './PathPage';
import { Reprises } from './Reprises';
import { forgetSearch, openedFrom } from './retour';
import { Salles } from './Salles';
import { Tiles } from './Tiles';
import '../../ui/accueil.css';

/** What was typed and how far the page was: found again when he comes back from a module, for this visit. */
const kept = { asked: '', y: 0, tout: false, niveaux: new Map<string, Niveau>() };
type Niveau = keyof typeof NIVEAUX;

/** How many covers a shelf shows before « Tout voir »; a computer shows one line of them (library.css). */
const ON_A_SHELF = 8;
const FIRST: Record<BookState, number> = { cours: 0, neuf: 1, fiche: 2, fini: 3 };

/** Offline before it was ever fetched: the page says so when he opens it, not here. */
const useModulePage = () => { useEffect(() => { fetchModulePage().catch(() => {}); }, []); };

export function useWork(): { work: Work | null; manifest: Manifest | null; error: string | null; retry: () => void } {
  const { manifest, error, retry } = useManifest();
  const { events, learner } = useLearner();
  const { work } = useNext(manifest, events, learner);
  return { work: events === undefined ? null : work, manifest, error, retry };
}

export function Waiting() {
  return <div className="qa-page qa-lib" aria-busy="true"><div className="qa-skeleton h-9 w-40 mt-2" /><div className="qa-skeleton h-12 mt-5" /><div className="qa-skeleton h-72 mt-5" /></div>;
}

/** The sign on the cover of each week of Chinese: the word it turns around. */
const SIGNS = ['你', '听', '买', '去', '吃', '住'];

function Row({ title, count, href, children }: { title: string; count: string; href: string; children: React.ReactNode }) {
  return (
    <section className="qa-shelf" aria-label={title}>
      <header className="qa-shelf-head">
        <h2 className="qa-h2">{title}</h2>
        <Link href={href} className="qa-shelf-all" aria-label={`${title} : tout voir`}>{count}<Icon name="chevron-right" size={16} /></Link>
      </header>
      <ul className="qa-books">{children}</ul>
    </section>
  );
}

const KIND: Record<Entry['kind'], string> = { module: 'Module', chapitre: 'Chapitre', jour: 'Jour de chinois', rayon: 'Rayon' };

function Results({ found: all, asked }: { found: Entry[]; asked: string }) {
  const [tout, setTout] = useState(kept.tout);
  const choose = (value: boolean) => { kept.tout = value; setTout(value); };
  const open = all.filter((entry) => entry.ready);
  const mixed = open.length > 0 && open.length < all.length;   // otherwise there is nothing to choose
  const found = mixed && !tout ? open : all;
  if (found.length === 0) {
    return <p className="qa-notice-neutral mt-5"><Icon name="search" size={18} /><span>Rien pour « {asked.trim()} ». Essaie un mot plus court, comme « dérivée », « bilan » ou « métro ».</span></p>;
  }
  return (
    <>
    {mixed && (
      <div className="qa-niveaux" role="group" aria-label="Résultats à montrer">
        <button type="button" aria-pressed={!tout} onClick={() => choose(false)}>Disponibles maintenant <small>{open.length}</small></button>
        <button type="button" aria-pressed={tout} onClick={() => choose(true)}>Tout <small>{all.length}</small></button>
      </div>
    )}
    <ul className="qa-list mt-5">
      {found.map((entry) => {
        const by = entry.kind === 'chapitre' ? foundBy(entry, asked) : null;
        return (
          <li key={`${entry.kind}-${entry.id}`}>
            <Link href={entry.href} className="qa-row" data-found={entry.id} onClick={() => openedFrom(asked.trim(), entry.id)}>
              <span className="qa-found-mark" style={inkOf(entry.domain)} aria-hidden="true" />
              <span className="flex-1 min-w-0">
                <span className="qa-row-title block">{entry.titre}</span>
                <span className="qa-row-meta block">{KIND[entry.kind]} · {entry.sous}{entry.ready ? '' : ' · pas encore rédigé'}</span>
                {by && <span className="qa-row-meta block">On y voit{'\u202f'}: {by}</span>}
              </span>
              <Icon name="chevron-right" size={18} className="text-ink-2 flex-none" />
            </Link>
          </li>
        );
      })}
    </ul>
    </>
  );
}

/** The two ways through the courses. */
export function Bascule({ vue }: { vue: 'matieres' | 'parcours' }) {
  return (
    <nav className="qa-bascule mt-4" aria-label="Deux façons de voir les cours">
      <Link href="/cours" aria-current={vue === 'matieres' ? 'page' : undefined}>Par matière</Link>
      <Link href="/cours/parcours" aria-current={vue === 'parcours' ? 'page' : undefined}>Mon parcours</Link>
    </nav>
  );
}

export function Library() {
  useModulePage();
  const { work, manifest, error, retry } = useWork();
  const langue = useLangue();
  const [asked, setAsked] = useState(kept.asked);
  const entries = useMemo(() => (manifest ? entriesOf(manifest, langue) : []), [manifest, langue]);
  const found = useMemo(() => search(entries, asked), [entries, asked]);
  const ready = work !== null && langue !== undefined;
  const place = useRef(kept.y);
  // A layout effect: the listener is gone before the shorter page that follows moves the scroll.
  useLayoutEffect(() => {
    if (!ready) return undefined;
    window.scrollTo({ top: place.current });
    const keep = () => { kept.y = window.scrollY; };
    window.addEventListener('scroll', keep, { passive: true });
    return () => window.removeEventListener('scroll', keep);
  }, [ready]);
  if (error) return <LoadError message={error} onRetry={retry} />;
  if (!work || !manifest || !ready) return <Waiting />;

  const rows = shelves(manifest);
  const modules = rows.flatMap((row) => row.modules);
  const begun = modules.map((module) => bookOf(work, module)).filter((book) => book.state === 'cours');
  const chapters = modules.reduce((sum, module) => sum + written(module).length, 0);
  const type = (text: string) => { kept.asked = text; setAsked(text); if (text.trim() === '') forgetSearch(); };
  return (
    <div className="qa-ordi qa-lib" data-modules={modules.length}>
      <header className="qa-tete"><h1 className="qa-h1">Cours</h1><p className="qa-hint">{plural(modules.length, 'module')}, {plural(chapters, 'chapitre')}</p></header>
      <Bascule vue="matieres" />
      <div className="qa-search mt-3" role="search">
        <Icon name="search" size={20} />
        <input type="search" value={asked} onChange={(e) => type(e.target.value)} placeholder="Un cours, une notion" aria-label="Chercher dans les cours"
          autoComplete="off" autoCorrect="off" spellCheck={false} enterKeyHint="search" onKeyDown={(e) => { if (e.key === 'Enter') e.currentTarget.blur(); }} />
        {asked !== '' && <button type="button" onClick={(e) => { type(''); e.currentTarget.parentElement?.querySelector('input')?.focus(); }} aria-label="Effacer la recherche"><Icon name="close" size={18} /></button>}
      </div>
      <p className="sr-only" role="status">{asked.trim() ? (found.length > 0 ? plural(found.length, 'résultat') : 'Aucun résultat') : ''}</p>
      {asked.trim() ? <Results found={found} asked={asked} /> : (
        <>
          {begun.length > 0 && <section className="mt-5" aria-label="Commencés" data-shelf="commences"><Reprises books={begun.slice(0, 4)} work={work} /></section>}
          <section className="mt-5" aria-label="Les matières"><Tiles manifest={manifest} langue={langue} /></section>
          <section className="mt-8" aria-labelledby="qa-lib-paths"><h2 className="qa-h2 mb-4" id="qa-lib-paths">Les parcours</h2><PathCards work={work} /></section>
          {rows.filter((row) => row.modules.length > 0).map((row) => (
            <Row key={row.id} title={row.label} count={`Tout voir (${row.modules.length})`} href={`/cours/matiere/${row.id}`}>
              {row.modules.map((module) => bookOf(work, module)).sort((a, b) => FIRST[a.state] - FIRST[b.state]).slice(0, ON_A_SHELF)
                .map((book) => <li key={book.module.id}><BookCover book={book} /></li>)}
            </Row>
          ))}
          {langue && <Weeks langue={langue} />}
        </>
      )}
    </div>
  );
}

function Weeks({ langue }: { langue: LangueInfo }) {
  return (
    <Row title={`Langues\u202f: ${langue.titre.toLocaleLowerCase('fr')}`} count={`Tout voir (${langue.semaines.length})`} href="/langues/zh">
      {langue.semaines.slice(0, ON_A_SHELF).map((semaine, k) => (
        <li key={semaine.id}><WeekCover n={k + 1} dessin={semaine.dessin} titre={semaine.titre} days={semaine.jours.length} signe={SIGNS[k] ?? '文'}
          minutes={semaine.jours.reduce((sum, jour) => sum + jour.duree_min, 0)} /></li>
      ))}
    </Row>
  );
}

/** One subject alone: its courses by theme, by level if he wants, then those not written yet. */
export function Shelf({ id }: { id: string }) {
  useModulePage();
  const { work, manifest, error, retry } = useWork();
  const [niveau, setNiveau] = useState<Niveau | null>(kept.niveaux.get(id) ?? null);
  useEffect(() => { window.scrollTo({ top: 0 }); setNiveau(kept.niveaux.get(id) ?? null); }, [id]);
  if (error) return <LoadError message={error} onRetry={retry} />;
  if (!work || !manifest) return <Waiting />;
  const row = shelves(manifest).find((one) => one.id === id);
  if (!row) return <NotFound />;
  const salles = sallesDe(manifest, row.id);
  if (salles.length > 0) {
    const rayons = salles.reduce((sum, salle) => sum + salle.rayons.length, 0);
    const prevus = salles.reduce((sum, salle) => sum + salle.rayons.reduce((n, rayon) => n + rayon.cours.length, 0), 0);
    return (
      <div className="qa-ordi qa-lib" data-domain={row.id}>
        <Back href="/cours">Cours</Back>
        <h1 className="qa-h1 mt-3">{row.label}</h1>
        <p className="qa-hint mt-2">{plural(salles.length, 'salle')}, {plural(rayons, 'rayon')}. {row.modules.length} cours prêts sur les {prevus} prévus.</p>
        <Salles manifest={manifest} salles={salles} />
      </div>
    );
  }
  const coming = manifest.departments.filter((one) => one.domain === row.id).sort((a, b) => a.order - b.order)
    .map((one) => ({ ...one, modules: manifest.modules.filter((module) => module.departement === one.id && !hasLessons(module)) })).filter((one) => one.modules.length > 0);
  const levels = (Object.keys(NIVEAUX) as Niveau[]).map((one) => ({ one, n: row.modules.filter((module) => module.niveau === one).length })).filter(({ n }) => n > 0);
  const shown = niveau && levels.some(({ one }) => one === niveau) ? row.modules.filter((module) => module.niveau === niveau) : row.modules;
  const themes = manifest.departments.filter((one) => one.domain === row.id).sort((a, b) => a.order - b.order)
    .map((one) => ({ ...one, modules: shown.filter((module) => module.departement === one.id) })).filter((one) => one.modules.length > 0);
  const choose = (one: Niveau | null) => { if (one) kept.niveaux.set(id, one); else kept.niveaux.delete(id); setNiveau(one); };
  return (
    <div className="qa-ordi qa-lib" data-domain={row.id}>
      <Back href="/cours">Cours</Back>
      <h1 className="qa-h1 mt-3">{row.label}</h1>
      <p className="qa-hint mt-2">{row.modules.length > 0 ? plural(row.modules.length, 'module prêt', 'modules prêts') : 'Aucun module prêt pour l\'instant'}{row.coming > 0 ? `, ${row.coming} en préparation` : ''}.</p>
      {levels.length > 1 && row.modules.length > 6 && (
        <div className="qa-niveaux" role="group" aria-label="Niveau">
          <button type="button" aria-pressed={shown === row.modules} onClick={() => choose(null)}>Tous</button>
          {levels.map(({ one, n }) => <button key={one} type="button" aria-pressed={shown !== row.modules && niveau === one} onClick={() => choose(one)}>{NIVEAUX[one]} <small>{n}</small></button>)}
        </div>
      )}
      {themes.map((one) => (
        <section key={one.id} className="qa-theme" aria-label={one.label}>
          {themes.length > 1 && <h2 className="qa-h2">{one.label}</h2>}
          <ul className="qa-fiches">{one.modules.map((module) => <li key={module.id}><CourseCard book={bookOf(work, module)} modules={manifest.modules} /></li>)}</ul>
        </section>
      ))}
      {coming.length > 0 && (
        <section className="mt-13" aria-labelledby="qa-coming-all">
          <h2 className="qa-h2" id="qa-coming-all">En préparation</h2>
          <p className="qa-hint mt-1 mb-4">Pas encore rédigés. Tu peux déjà lire ce que chacun t'apprendra.</p>
          <div className="flex flex-col gap-3">{coming.map((one) => <Coming key={one.id} label={one.label} modules={one.modules} />)}</div>
        </section>
      )}
    </div>
  );
}

function Coming({ label, modules }: { label: string; modules: ModuleInfo[] }) {
  return (
    <details className="qa-fold qa-disclosure">
      <summary><span className="qa-chip">{label}</span><span className="qa-hint">{plural(modules.length, 'module')}</span><Icon name="chevron-right" size={18} className="qa-disclosure-mark" /></summary>
      <ul className="qa-fold-body qa-coming-list">
        {modules.map((module) => (
          <li key={module.id}><Link href={`/cours/${module.id}`} className="qa-row">
            <span className="flex-1 min-w-0"><span className="qa-row-title block">{module.titre}</span><span className="qa-row-meta block">environ {module.heures.toLocaleString('fr-FR')} h</span></span>
            <Icon name="chevron-right" size={18} className="text-ink-2 flex-none" />
          </Link></li>
        ))}
      </ul>
    </details>
  );
}

export function Back({ href, children }: { href: string; children: React.ReactNode }) {
  return <Link href={href} className="qa-back"><Icon name="arrow-left" size={18} />{children}</Link>;
}
