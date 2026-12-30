// #/cours/parcours/:id — one learning path: where it leads, what it teaches, its steps with where he is in each, and the button that
// follows it or goes on. PathCards: all the paths side by side, in « Cours » and « Mon parcours ».

import { useEffect, useMemo } from 'react';
import { Link } from 'wouter';
import type { Manifest, ModuleInfo, ParcoursInfo } from '../../content/types';
import { hasLessons, pathStatus, roundHours } from '../../engine/path';
import { changeSettings } from '../../store/events';
import { leftOf, nextOf, shareDone, workOf, type Work } from '../../store/next';
import { useTitre } from '../../ui/annonce';
import { DomainChip, domainLabel, ProgressBar, ProgressRing } from '../../ui/bits';
import { plural, shortTitle } from '../../ui/format';
import { Icon } from '../../ui/icons';
import '../../ui/library.css';
import '../../ui/path.css';
import { NotFound } from '../Soon';
import { LoadError } from '../Today';
import { bookOf, type Book } from './library';
import { Back, useWork, Waiting } from './Library';

/** Modules of one step, at most. */
const STEP = 8;

/** The paths proposed on screen, and the one followed even when it is not. */
export function pathsShown(work: Work): ParcoursInfo[] {
  return work.manifest.parcours.filter((path) => path.publie !== false || path.id === work.path?.id);
}

function modulesOf(manifest: Manifest, path: ParcoursInfo): ModuleInfo[] {
  const byId = new Map(manifest.modules.map((module) => [module.id, module]));
  return path.modules.map((id) => byId.get(id)).filter((module): module is ModuleInfo => module !== undefined);
}

const hoursOf = (modules: readonly ModuleInfo[]): number => roundHours(modules.reduce((sum, module) => sum + module.heures, 0));

const percent = (share: number): string => `${share > 0 && share < 0.01 ? 1 : Math.floor(100 * share)}\u202f%`;

export function PathCards({ work, but }: { work: Work; but?: string }) {
  return (
    <ul className="qa-path-cards">
      {pathsShown(work).filter((path) => path.id !== but).map((path) => {
        const modules = modulesOf(work.manifest, path);
        const share = shareDone(work, modules);
        const on = path.id === work.path?.id;
        return (
          <li key={path.id}>
            <Link href={`/cours/parcours/${path.id}`} className="qa-path-card" data-suivi={on ? 'oui' : undefined} data-parcours={path.id}>
              <span className="qa-path-card-name">{path.titre}</span>
              {path.promesse && <span className="qa-path-card-said">{path.promesse}</span>}
              <span className="qa-path-card-facts">
                <span>{plural(modules.length, 'module')} · {hoursOf(modules).toLocaleString('fr-FR')} h</span>
                {on ? <strong>Suivi · {percent(share)}</strong> : share > 0 ? <span>{percent(share)}</span> : null}
              </span>
            </Link>
          </li>
        );
      })}
    </ul>
  );
}

const SAID: Record<Book['state'], string> = { fiche: 'Pas encore rédigé', neuf: 'Disponible', cours: 'En cours', fini: 'Terminé' };

function Step({ n, books, here, manifest }: { n: number; books: Book[]; here: string | null; manifest: Manifest }) {
  const modules = books.map((book) => book.module);
  const done = books.filter((book) => book.state === 'fini').length;
  const subjects = [...new Set(modules.map((module) => module.domain))].map((domain) => domainLabel(domain, manifest.domains));
  const now = modules.some((module) => module.id === here);
  return (
    <details className="qa-palier" open={now || (here === null && n === 1)} data-etape={n}>
      <summary>
        <span className="qa-palier-n" data-etat={done === books.length ? 'fini' : now ? 'ici' : undefined}>{done === books.length ? <Icon name="check" size={18} /> : n}</span>
        <span className="flex-1 min-w-0">
          <span className="qa-palier-name">{subjects.slice(0, 3).join(', ')}</span>
          <span className="qa-row-meta block">{plural(books.length, 'module')} · {hoursOf(modules).toLocaleString('fr-FR')} h{done > 0 ? ` · ${done} terminé${done > 1 ? 's' : ''}` : ''}</span>
        </span>
        <Icon name="chevron-down" size={18} className="qa-palier-open" />
      </summary>
      <ol>
        {books.map((book) => (
          <li key={book.module.id}>
            <Link href={`/cours/${book.module.id}`} className="qa-row" data-etat={book.state} aria-current={book.module.id === here ? 'step' : undefined}>
              <ProgressRing value={book.share} size={26} done={book.state === 'fini'} label="" title={`${Math.round(100 * book.share)}\u202f% des cartes`} />
              <span className="flex-1 min-w-0">
                <span className="qa-row-title block">{shortTitle(book.module.titre)}</span>
                <span className="qa-row-meta block"><DomainChip domain={book.module.domain} /> · {book.module.heures.toLocaleString('fr-FR')} h · {SAID[book.state]}</span>
              </span>
              <Icon name="chevron-right" size={18} className="text-ink-2 flex-none" />
            </Link>
          </li>
        ))}
      </ol>
    </details>
  );
}

export function PathPage({ id }: { id: string }) {
  const { work, manifest, error, retry } = useWork();
  useEffect(() => { window.scrollTo({ top: 0 }); }, [id]);
  const path = manifest?.parcours.find((one) => one.id === id) ?? null;
  useTitre(path ? `Parcours : ${path.titre}` : null);
  /** The same progress, seen from this path: its own next lesson, whether or not it is the one followed. */
  const seen = useMemo(() => (work && path ? { ...workOf(work.manifest, work.progress, work.learner), path } : null), [work, path]);
  if (error) return <LoadError message={error} onRetry={retry} />;
  if (!work || !manifest) return <Waiting />;
  if (!path || !seen) return <NotFound />;
  const modules = modulesOf(manifest, path);
  const books = modules.map((module) => bookOf(seen, module));
  const status = pathStatus(manifest, path, (chapter) => leftOf(work, chapter));
  const followed = work.path?.id === path.id;
  const next = nextOf(seen, null);
  const share = shareDone(work, modules);
  const lessons = modules.reduce((sum, module) => sum + module.chapitres.filter((chapter) => chapter.n_cards > 0).length, 0);
  const steps: Book[][] = [];
  const size = Math.ceil(books.length / Math.max(1, Math.round(books.length / STEP)));
  for (let k = 0; k < books.length; k += size) steps.push(books.slice(k, k + size));
  const coming = modules.filter((module) => !hasLessons(module)).length;
  return (
    <div className="qa-ordi qa-lib" data-parcours={path.id}>
      <Back href="/cours/parcours">Les parcours</Back>
      <header className="qa-path-head mt-4">
        <div>
          <h1>{path.titre}</h1>
          {path.promesse && <p>{path.promesse}</p>}
          <dl>
            <div><dt>Modules</dt><dd>{modules.length}</dd></div>
            <div><dt>Heures</dt><dd>≈{'\u202f'}{hoursOf(modules).toLocaleString('fr-FR')}</dd></div>
            <div><dt>Leçons prêtes</dt><dd>{lessons}</dd></div>
          </dl>
        </div>
        <div className="qa-path-go">
          {(followed || share > 0) && <ProgressBar value={share} label={`${percent(share)} des leçons prêtes`} />}
          {(followed || share > 0) && <p>{percent(share)} des leçons prêtes sont faites</p>}
          {!followed && (
            <button type="button" className="qa-btn qa-btn-primary qa-btn-block" onClick={() => void changeSettings({ parcours: path.id })} data-action="suivre">Suivre ce parcours</button>
          )}
          {next && (
            <Link href={`/lecon/${next.chapter.id}`} className={`qa-btn qa-btn-block ${followed ? 'qa-btn-primary' : 'qa-btn-secondary'}`} data-action="continuer">
              {share > 0 ? 'Continuer' : 'Commencer'}<Icon name="arrow-right" size={18} strokeWidth={2} />
            </Link>
          )}
          {next && <p>{next.chapter.titre}</p>}
        </div>
      </header>
      <div className="qa-deux mt-8" data-mele>
        <div className="qa-grande">
          <section style={{ order: 2 }} aria-labelledby="qa-path-steps">
            <h2 className="qa-h2" id="qa-path-steps">Les étapes</h2>
            <div className="qa-paliers mt-4">
              {steps.map((step, k) => <Step key={k} n={k + 1} books={step} here={status.current?.id ?? null} manifest={manifest} />)}
            </div>
            {coming > 0 && <p className="qa-hint mt-4">{plural(coming, 'module')} {coming > 1 ? 'restent' : 'reste'} à écrire{'\u202f'}: ils s'ouvrent au fur et à mesure.</p>}
          </section>
        </div>
        <aside className="qa-cote" aria-label="Ce que donne ce parcours">
          {(path.acquis?.length ?? 0) > 0 && (
            <section style={{ order: 1 }} aria-labelledby="qa-path-goals">
              <h2 className="qa-h2" id="qa-path-goals">Ce que tu sauras faire</h2>
              <ul className="qa-goals mt-3">{path.acquis!.map((goal) => <li key={goal}><Icon name="check" size={18} /><span>{goal}</span></li>)}</ul>
            </section>
          )}
          <section style={{ order: 3 }} aria-labelledby="qa-path-before">
            <h2 className="qa-h2" id="qa-path-before">Avant de commencer</h2>
            <p className="mt-2 leading-relaxed">Rien à savoir{'\u202f'}: chaque module vient après ceux dont il a besoin. Ce que tu connais déjà se passe avec un test.</p>
          </section>
        </aside>
      </div>
    </div>
  );
}
