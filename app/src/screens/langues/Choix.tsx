// #/langues: every language, each one in its place. The one that is written comes first, with where he is; the others say
// that their course is not written. #/langues/en, #/langues/ja…: what such a course will be, from its fiche.toml.

import { useMemo } from 'react';
import { Link } from 'wouter';
import type { JourInfo, LangueAVenir, LangueInfo } from '../../content/langues';
import { dayOf, daysOf, joursFaits } from '../../store/langues';
import { useLearner, useNow } from '../../store/useLearner';
import { plural } from '../../ui/format';
import { dessinSvg, Vignette } from '../../ui/Dessin';
import { Icon } from '../../ui/icons';
import { Nuit } from '../../ui/Nuit';
import { useManifest } from '../Today';
import { CODE, useIndex, useLangueState } from './donnees';
import { Ecrit } from './pieces';
import './langues.css';

const DEPART = { reprendre: 'Reprendre et aller plus loin', commencer: 'Partir de zéro' } as const;

export function ChoixLangue() {
  const index = useIndex();
  if (index === undefined) return <div className="qa-page" aria-busy="true"><div className="qa-skeleton h-8 w-40 mt-8" /><div className="qa-skeleton h-72 mt-8" /></div>;
  const zh = index?.langues.find((langue) => langue.code === CODE);
  const exemples = (index?.langues ?? []).flatMap((langue) => (langue.fiche ? [{ ...langue.fiche, dessin: langue.dessin ?? langue.fiche.dessin }] : [])).sort((a, b) => a.rang - b.rang);
  return (
    <div className="qa-page lg">
      <h1 className="qa-h1 mt-2">Langues</h1>
      {zh ? <Ecrite langue={zh} /> : (
        <p className="qa-notice-neutral mt-6"><Icon name="download" size={18} />Les cours de langue ne sont pas encore sur cet appareil. Ouvre l'app une fois avec du réseau.</p>
      )}
      {exemples.length > 0 && (
        <section className="mt-10" aria-labelledby="lg-exemples">
          <h2 className="qa-h2" id="lg-exemples">Une première séance à essayer</h2>
          <p className="qa-hint mt-1">Un jour est écrit, avec ses sons. La suite est prévue, pas encore écrite.</p>
          <ul className="lg-choix mt-4">{exemples.map((langue) => <Carte key={langue.code} langue={langue} />)}</ul>
        </section>
      )}
      {(index?.a_venir?.length ?? 0) > 0 && (
        <section className="mt-10" aria-labelledby="lg-prevues">
          <h2 className="qa-h2" id="lg-prevues">Prévues</h2>
          <p className="qa-hint mt-1">Leur cours n'est pas encore écrit. Ouvre une fiche pour voir ce qu'il contiendra.</p>
          <ul className="lg-choix mt-4">
            {index?.a_venir?.map((langue) => <Carte key={langue.code} langue={langue} />)}
          </ul>
        </section>
      )}
    </div>
  );
}

function Carte({ langue }: { langue: LangueAVenir }) {
  return (
    <li>
      <Link href={`/langues/${langue.code}`} className="lg-carte" data-langue={langue.code} data-dessin={langue.dessin ? '' : undefined}>
        {langue.dessin && <Vignette svg={langue.dessin} />}
        <span className="lg-signe" lang={langue.lang} dir={langue.sens} aria-hidden="true">{langue.signe}</span>
        <span className="min-w-0">
          <span className="qa-row-title block">{langue.titre}</span>
          <span className="qa-row-meta block"><bdi lang={langue.lang} dir={langue.sens}>{langue.nom}</bdi></span>
        </span>
        <Icon name="chevron-right" size={18} className="text-ink-2 flex-none ml-auto" />
      </Link>
    </li>
  );
}

function Ecrite({ langue }: { langue: LangueInfo }) {
  const now = useNow();
  const { events } = useLearner();
  const state = useLangueState(events);
  const days = useMemo(() => daysOf(langue), [langue]);
  const done = state ? joursFaits(state).size : 0;
  const today = state ? dayOf(state, days, now) : null;
  const next = today?.kind === 'fait' ? today.next : today?.day;
  return (
    <Nuit className="qa-hero lg-nuit qa-rise mt-6" matiere="langues" dessin={dessinSvg(langue.dessin)} aria-label={langue.titre} data-langue={langue.code}>
      <span className="qa-tag">{done > 0 ? `${plural(done, 'jour')} sur ${days.length}` : `${days.length} jours écrits`}</span>
      <h2 className="qa-hero-title mt-3">{langue.titre}</h2>
      {next && <p className="mt-2">Jour {next.n}{'\u202f'}: {next.titre}</p>}
      <Link href={`/langues/${langue.code}`} className="qa-btn qa-btn-primary qa-btn-block mt-6" data-action="ouvrir">{done > 0 ? 'Continuer' : 'Ouvrir le cours'}<Icon name="arrow-right" size={18} strokeWidth={2} /></Link>
    </Nuit>
  );
}

export function FicheLangue({ code }: { code: string }) {
  const index = useIndex();
  if (index === undefined) return <div className="qa-page" aria-busy="true"><div className="qa-skeleton h-8 w-40 mt-8" /><div className="qa-skeleton h-72 mt-8" /></div>;
  const ecrite = index?.langues.find((one) => one.code === code);
  const langue = index?.a_venir?.find((one) => one.code === code) ?? ecrite?.fiche;
  if (!langue) {
    return (
      <div className="qa-page">
        <h1 className="qa-h1 mt-2">Langues</h1>
        <p className="qa-notice-neutral mt-6">Cette langue n'est pas dans l'app.</p>
        <Link href="/langues" className="qa-btn qa-btn-secondary mt-5">Toutes les langues</Link>
      </div>
    );
  }
  return <Fiche langue={langue} jours={ecrite?.semaines.flatMap((semaine) => semaine.jours) ?? []} />;
}

function Fiche({ langue, jours }: { langue: LangueAVenir; jours: readonly JourInfo[] }) {
  const { manifest } = useManifest();
  const aide = manifest?.modules.filter((module) => langue.modules.includes(module.id)) ?? [];
  return (
    <div className="qa-page lg" data-fiche={langue.code}>
      <p className="qa-eyebrow"><Link href="/langues" className="lg-retour">Langues</Link></p>
      {langue.dessin && <Vignette svg={langue.dessin} className="qa-lecture-image mt-3" />}
      <header className="lg-fiche-tete mt-1">
        <span className="lg-signe" data-grand lang={langue.lang} dir={langue.sens} aria-hidden="true">{langue.signe}</span>
        <div className="min-w-0">
          <h1 className="qa-h1">{langue.titre}</h1>
          <p className="qa-hint"><bdi lang={langue.lang} dir={langue.sens}>{langue.nom}</bdi></p>
        </div>
      </header>
      {jours.length === 0 ? <p className="qa-notice-neutral mt-6" data-etat="a-venir"><Icon name="pencil" size={18} />Le cours n'est pas encore écrit. Voici ce qui est prévu.</p> : (
        <section className="mt-6" data-etat="exemple">
          {jours.map((jour) => (
            <Link key={jour.id} href={`/langues/${langue.code}/${jour.id.split('.')[1]}`} className="qa-btn qa-btn-primary qa-btn-block" data-action="essayer">Essayer{'\u202f'}: {jour.titre}, {jour.duree_min}{'\u00a0'}min</Link>
          ))}
          <p className="qa-hint mt-3">C'est la seule séance écrite pour l'instant. Ses phrases n'ont pas encore été relues par une personne dont c'est la langue, et ses mots n'entrent pas dans tes révisions.</p>
        </section>
      )}
      <dl className="lg-fiche mt-6">
        <div><dt>Ce que tu sauras faire</dt><dd>{langue.but}</dd></div>
        <div><dt>Ton départ</dt><dd>{DEPART[langue.depart]}</dd></div>
        <div><dt>L'écriture</dt><dd><Ecrit texte={langue.ecriture} lang={langue.lang} /></dd></div>
      </dl>
      <section className="mt-9" aria-labelledby="lg-chemin">
        <h2 className="qa-h2" id="lg-chemin">Le chemin prévu</h2>
        <ol className="lg-chemin mt-4">
          {langue.etapes.map((etape, k) => (
            <li key={etape.titre}><span className="lg-jour-n qa-num" aria-hidden="true">{k + 1}</span><span className="min-w-0"><b className="qa-row-title block">{etape.titre}</b><span className="qa-row-meta block"><Ecrit texte={etape.contenu} lang={langue.lang} /></span></span></li>
          ))}
        </ol>
      </section>
      {aide.length > 0 && (
        <section className="mt-9" aria-labelledby="lg-deja">
          <h2 className="qa-h2" id="lg-deja">Déjà écrit</h2>
          {aide.map((module) => (
            <Link key={module.id} href={`/cours/${module.id}`} className="qa-review-row mt-4">
              <span className="flex-1 min-w-0"><span className="qa-row-title block">{module.titre}</span><span className="qa-row-meta block">{plural(module.chapitres.length, 'chapitre')}</span></span>
              <Icon name="chevron-right" size={18} className="text-ink-2 flex-none" />
            </Link>
          ))}
        </section>
      )}
    </div>
  );
}
