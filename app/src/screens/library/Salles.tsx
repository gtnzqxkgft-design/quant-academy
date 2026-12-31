// A subject too large for one list (salles.toml): its rooms, each with its shelves, then one page per shelf with the courses
// that can be opened and the ones that are only planned. A planned course is said to be planned: it is never a link to nothing.

import { useEffect } from 'react';
import { Link } from 'wouter';
import type { CoursPrevu, Domain, Manifest, ModuleInfo, SalleInfo } from '../../content/types';
import { Dessin } from '../../ui/Dessin';
import { plural } from '../../ui/format';
import { Icon } from '../../ui/icons';
import { imageDeSalle } from '../../ui/salles';
import { NotFound } from '../Soon';
import { LoadError } from '../Today';
import { CourseCard, inkOf } from './Cover';
import { Back, useWork, Waiting } from './Library';
import { bookOf, rayonDe, rangees, type Rangee } from './library';
import { fetchModulePage } from './page';
import '../../ui/library.css';
import '../../ui/salles.css';

const NIVEAU: Record<CoursPrevu['niveau'], string> = { 1: 'L\'essentiel', 2: 'Pour approfondir', 3: 'Niveau master' };
const DEGRES = [1, 2, 3] as const;

const compte = ({ prets, attendus }: Rangee): string => (prets.length === 0 ? `${plural(attendus.length, 'cours', 'cours')} à venir`
  : `${prets.length} cours prêt${prets.length > 1 ? 's' : ''}${attendus.length > 0 ? `, ${attendus.length} à venir` : ''}`);

/** Every room of the subject, one under the other: the whole of it can be seen at a glance. */
export function Salles({ manifest, salles }: { manifest: Manifest; salles: readonly SalleInfo[] }) {
  return (
    <>
      {salles.map((salle) => {
        const image = imageDeSalle(`salle-${salle.id}`);
        return (
          <section key={salle.id} className="qa-salle" aria-labelledby={`qa-salle-${salle.id}`} style={inkOf(salle.domaine)}>
            <header className="qa-salle-tete" data-salle={salle.id}>
              {image && <span className="qa-salle-art"><Dessin src={image} tot /></span>}
              <span className="qa-salle-nom">
                <h2 className="qa-h2" id={`qa-salle-${salle.id}`}>{salle.titre}</h2>
                <p>{salle.phrase}</p>
              </span>
            </header>
            <ul className="qa-rayons">
              {rangees(manifest, salle).map((rangee) => {
                const { rayon } = rangee;
                const dessin = imageDeSalle(rayon.id);
                return (
                  <li key={rayon.id}>
                    <Link href={`/cours/matiere/${salle.domaine}/${rayon.id}`} className="qa-tile" data-rayon={rayon.id} data-vide={rangee.prets.length === 0 || undefined}>
                      <span className="qa-tile-art">{dessin && <Dessin src={dessin} />}</span>
                      <span className="qa-tile-name">{rayon.titre}</span>
                      <span className="qa-tile-meta">{compte(rangee)}</span>
                    </Link>
                  </li>
                );
              })}
            </ul>
          </section>
        );
      })}
    </>
  );
}

/** #/cours/matiere/culture/geographie: one shelf. */
export function RayonPage({ domaine, id }: { domaine: Domain; id: string }) {
  useEffect(() => { window.scrollTo({ top: 0 }); fetchModulePage().catch(() => {}); }, [id]);
  const { work, manifest, error, retry } = useWork();
  if (error) return <LoadError message={error} onRetry={retry} />;
  if (!work || !manifest) return <Waiting />;
  const place = rayonDe(manifest, domaine, id);
  if (!place) return <NotFound />;
  const { salle, rangee, avant, apres } = place;
  const { rayon, prets, attendus } = rangee;
  const image = imageDeSalle(rayon.id);
  const matiere = manifest.domains.find((one) => one.id === domaine)?.label ?? '';
  return (
    <div className="qa-ordi qa-lib" data-domain={domaine} data-rayon={rayon.id}>
      <Back href={`/cours/matiere/${domaine}`}>{matiere}</Back>
      <header className="qa-modhead mt-3" data-dessin={image ? '' : undefined} style={inkOf(domaine)}>
        {image && <Dessin src={image} tot />}
        <div className="qa-modhead-corps">
          <p className="qa-modhead-meta qa-rayon-salle">{salle.titre}</p>
          <h1 className="qa-modhead-title">{rayon.titre}</h1>
          <p className="qa-modhead-more">{rayon.question}</p>
        </div>
      </header>
      <p className="qa-rayon-utile"><strong>À quoi ça sert.</strong> {rayon.utile}</p>
      {prets.length > 0 && (
        <section className="qa-theme" aria-labelledby="qa-prets">
          <h2 className="qa-h2" id="qa-prets">{prets.length > 1 ? 'Cours prêts' : 'Cours prêt'}</h2>
          <ul className="qa-fiches">{prets.map((module) => <li key={module.id}><CourseCard book={bookOf(work, module)} modules={manifest.modules} /></li>)}</ul>
        </section>
      )}
      {attendus.length > 0 && (
        <section className="qa-theme" aria-labelledby="qa-a-venir">
          <h2 className="qa-h2" id="qa-a-venir">À venir</h2>
          <p className="qa-hint mt-1">{prets.length === 0 ? 'Aucun cours de ce rayon n\'est encore écrit. Voici ce qui est prévu.' : 'Prévus, pas encore écrits.'}</p>
          <div className="qa-prevus">
            {DEGRES.map((degre) => ({ degre, cours: attendus.filter((one) => one.niveau === degre) })).filter(({ cours }) => cours.length > 0).map(({ degre, cours }) => (
              <div key={degre} className="qa-card">
                <h3>{NIVEAU[degre]}</h3>
                <ul>{cours.map((one) => <Prevu key={one.titre} cours={one} module={manifest.modules.find((module) => module.id === one.module)} />)}</ul>
              </div>
            ))}
          </div>
        </section>
      )}
      <nav className="qa-voisins" aria-label="Autres rayons">
        {avant ? <Link href={`/cours/matiere/${domaine}/${avant.id}`}><Icon name="chevron-left" size={18} /><span><small>Rayon précédent</small>{avant.titre}</span></Link> : <span />}
        {apres && <Link href={`/cours/matiere/${domaine}/${apres.id}`} data-sens="apres"><span><small>Rayon suivant</small>{apres.titre}</span><Icon name="chevron-right" size={18} /></Link>}
      </nav>
    </div>
  );
}

/** A planned course. With its sheet in the catalogue, it says what it will teach. */
function Prevu({ cours, module }: { cours: CoursPrevu; module: ModuleInfo | undefined }) {
  const said = <><span className="qa-row-title block">{cours.titre}</span><span className="qa-row-meta block">{cours.sujet}</span></>;
  if (!module) return <li>{said}</li>;
  return <li><Link href={`/cours/${module.id}`}><span className="flex-1 min-w-0">{said}</span><Icon name="chevron-right" size={18} className="text-ink-2 flex-none" /></Link></li>;
}
