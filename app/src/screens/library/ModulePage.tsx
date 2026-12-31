// #/cours/:module — one module of the library: its cover, the button that opens it where it was left, its chapters with the
// direct ways to their exercises, quiz and text, what it teaches, what comes before and after.

import { useEffect } from 'react';
import { Link } from 'wouter';
import type { ModuleInfo } from '../../content/types';
import { useDrafts } from '../../store/moduleTest';
import { useNow } from '../../store/useLearner';
import { DomainChip, domainLabel } from '../../ui/bits';
import { aboutDuration, namedModules, plural, shortTitle } from '../../ui/format';
import { Couverture } from '../../ui/Couverture';
import { couvertureDe, Dessin } from '../../ui/Dessin';
import { Icon } from '../../ui/icons';
import { MathText } from '../../ui/katex';
import { NotFound } from '../Soon';
import { LoadError } from '../Today';
import { ModuleList } from '../today/Chapters';
import { Drawing, inkOf } from './Cover';
import { Back, useWork, Waiting } from './Library';
import { bookOf, opensTo, rayonDuModule } from './library';
import { searchOf } from './retour';

const AFTER = 4;

function Near({ title, modules, ready }: { title: string; modules: ModuleInfo[]; ready: (module: ModuleInfo) => boolean }) {
  if (modules.length === 0) return null;
  return (
    <section className="mt-8" aria-label={title}>
      <h2 className="qa-h2">{title}</h2>
      <ul className="qa-list mt-3">
        {modules.map((module) => (
          <li key={module.id}><Link href={`/cours/${module.id}`} className="qa-row">
            <span className="flex-1 min-w-0">
              <span className="qa-row-title block">{shortTitle(module.titre)}</span>
              <span className="qa-row-meta block"><DomainChip domain={module.domain} />{ready(module) ? '' : ' · pas encore rédigé'}</span>
            </span>
            <Icon name="chevron-right" size={18} className="text-ink-2 flex-none" />
          </Link></li>
        ))}
      </ul>
    </section>
  );
}

export function ModulePage({ id }: { id: string }) {
  const { work, manifest, error, retry } = useWork();
  const drafts = useDrafts();
  const now = useNow();
  useEffect(() => { window.scrollTo({ top: 0 }); }, [id]);
  if (error) return <LoadError message={error} onRetry={retry} />;
  if (!work || !manifest) return <Waiting />;
  const module = manifest.modules.find((one) => one.id === id);
  if (!module) return <NotFound />;
  const book = bookOf(work, module);
  const waiting = module.chapitres.filter((chapter) => chapter.n_cards === 0);
  const before = module.prerequis.map((code) => manifest.modules.find((one) => one.id === code)).filter((one): one is ModuleInfo => one !== undefined);
  const after = opensTo(manifest, id);
  const ready = (one: ModuleInfo) => bookOf(work, one).state !== 'fiche';
  const asked = searchOf(id);
  const rayon = rayonDuModule(manifest, module);
  const image = couvertureDe(module);
  const [name, more] = module.titre.split(/\s:\s/);
  const goals = module.objectifs.length > 0 && (
        <section className="mt-8" aria-labelledby="qa-mod-goals">
          <h2 className="qa-h2" id="qa-mod-goals">Ce que tu sauras faire</h2>
          <ul className="qa-goals mt-3">
            {module.objectifs.map((goal, k) => <li key={k}><Icon name="check" size={18} /><span><MathText text={namedModules(goal, manifest.modules)} /></span></li>)}
          </ul>
        </section>
      );
  return (
    <div className="qa-page qa-lib qa-lib-module" data-module={module.id} data-state={book.state}>
      {asked !== null ? <Back href="/cours">Résultats pour « {asked} »</Back>
        : <Back href={`/cours/matiere/${module.domain}${rayon ? `/${rayon.id}` : ''}`}>{rayon?.titre ?? domainLabel(module.domain, manifest.domains)}</Back>}
      <header className="qa-modhead mt-4" data-dessin={image ? '' : undefined} style={inkOf(module.domain)}>
        {image ? <Dessin src={image} tot /> : (
          <>
            <Couverture matiere={module.domain} trame />
            <Drawing names={[module.id, module.departement, module.domain]} className="qa-modhead-art" />
          </>
        )}
        <div className="qa-modhead-corps">
        <h1 className="qa-modhead-title">{name}</h1>
        {more && <p className="qa-modhead-more">{more.charAt(0).toLocaleUpperCase('fr') + more.slice(1)}</p>}
        <p className="qa-modhead-meta">
          {book.state === 'fiche' ? `Environ ${module.heures.toLocaleString('fr-FR')} h` : `${plural(book.chapters.length, 'chapitre')} · ${aboutDuration(book.minutes)} de leçons`}
          {book.rank !== null ? ` · module ${book.rank} du parcours ${work.path!.titre}` : ''}
        </p>
        </div>
      </header>

      <div className="qa-deux mt-5" data-mele>
        <div className="qa-grande">
          <div style={{ order: 2 }}>
      {book.chapters.length > 0 && (
        <section className="mt-8" aria-labelledby="qa-mod-ch">
          <h2 className="qa-h2 mb-3" id="qa-mod-ch">Les chapitres</h2>
          <ModuleList work={work} module={module} draft={drafts?.find((one) => one.module === module.id)} now={now} ways />
          {waiting.length > 0 && <p className="qa-hint mt-3">Encore à écrire{'\u202f'}: {waiting.map((chapter) => chapter.titre).join(' ; ')}.</p>}
        </section>
      )}
          </div>
          {book.state === 'fiche' && <div style={{ order: 3 }}>{goals}</div>}
        </div>
        <aside className="qa-cote" aria-label="Autour de ce module">
          <div style={{ order: 1 }}>
      {module.relu === false && book.chapters.length > 0 && <p className="qa-notice-neutral mb-3" data-relu="non"><Icon name="help" size={18} /><span>{'Écrit et contrôlé par programme, pas encore relu. Si un passage te paraît faux, il l\'est peut-être\u202f: note-le.'}</span></p>}
      {book.next ? (
        <Link href={`/lecon/${book.next.id}`} className="qa-btn qa-btn-primary qa-btn-block mt-5" data-action="ouvrir">
          {book.state === 'fini' ? 'Revoir depuis le début' : book.state === 'cours' ? 'Continuer' : 'Commencer'}
          <Icon name="arrow-right" size={18} strokeWidth={2} />
        </Link>
      ) : (
        <p className="qa-notice-neutral mt-5"><Icon name="pencil" size={18} /><span>Ce module n'est pas encore rédigé. Voici ce qu'il t'apprendra.</span></p>
      )}
      {book.state === 'cours' && book.next && <p className="qa-hint mt-2 text-center">{book.next.titre}</p>}
          </div>
          {book.state === 'fiche' ? null : <div style={{ order: 3 }}>{goals}</div>}
          <div style={{ order: 4 }}>
      <Near title="Avant celui-ci" modules={before} ready={ready} />
      <Near title="Ensuite" modules={after.slice(0, AFTER)} ready={ready} />
          </div>
        </aside>
      </div>
    </div>
  );
}
