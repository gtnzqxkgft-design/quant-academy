// #/langues/zh/mots: the words due today, in their own queue and their own 20 minutes, apart from the 30 daily reviews; then every word
// met, to hear again.

import { useMemo, useState } from 'react';
import { Link } from 'wouter';
import type { LangueInfo, Semaine } from '../../content/langues';
import { reunir } from '../../engine/langues/reunir';
import { nextDay } from '../../engine/time/calendar';
import { duMot } from '../../engine/langues/phrases';
import { semainesCommencees, wordCards, wordQueue, wordsIn, type LangueState, type WordCard } from '../../store/langues';
import { useEvents, useNow } from '../../store/useLearner';
import { Vignette } from '../../ui/Dessin';
import { dateTimeText, plural } from '../../ui/format';
import { useShellFocus } from '../../ui/Shell';
import { WorkBar } from '../../ui/WorkBar';
import { troubleText, useFiche, useLangue, useLangueState, useMoi, useSemaines, type Plusieurs } from './donnees';
import { Colonne, Manquantes, PetitSon, Texte } from './pieces';
import type { Monde } from './Question';
import { Revision } from './Revision';
import { Attente, Introuvable } from './Seance';
import './langues.css';

export function MesMots() {
  const langue = useLangue();
  const events = useEvents();
  const state = useLangueState(events);
  const fiche = useFiche();
  const moi = useMoi(langue, state, fiche);
  const ouvertes = useSemaines(langue && state ? semainesCommencees(langue, state) : []);
  if (langue === undefined || !state || !fiche) return <Attente />;
  if (!langue) return <Introuvable texte="Le chinois n'est pas encore sur cet appareil. Il faut du réseau une première fois." />;
  if (!ouvertes.pret) return <Attente />;
  if (ouvertes.weeks.length === 0 && ouvertes.manquantes.length > 0) return <Introuvable texte={troubleText(ouvertes.trouble)} retry={ouvertes.retry} />;
  return <Ecran langue={langue} state={state} weeks={ouvertes.weeks} ouvertes={ouvertes} monde={{ langue, moi, pret: ouvertes.sons === 'pret' }} />;
}

/** The next time a word comes, whichever way it is asked. */
const retour = (cards: readonly WordCard[]): string => cards.map((card) => card.due).sort()[0]!;

function Ecran({ langue, state, weeks, ouvertes, monde: sans }:
  { langue: LangueInfo; state: LangueState; weeks: Semaine[]; ouvertes: Plusieurs; monde: Omit<Monde, 'week'> }) {
  const now = useNow();
  const week = useMemo(() => reunir(weeks), [weeks]);
  const monde: Monde = { ...sans, week };
  const { pret } = monde;
  const cards = useMemo(() => wordCards(state, [week]), [state, week]);
  const queue = useMemo(() => wordQueue(cards, state, now), [cards, state, now]);
  const [run, setRun] = useState<WordCard[] | null>(null);
  const [part, setPart] = useState(0);
  const [bilan, setBilan] = useState<[number, number] | null>(null);
  useShellFocus(run !== null);
  const met = week.mots.map((mot) => ({ mot, cards: cards.filter((card) => card.mot === mot) })).filter((one) => one.cards.length > 0);
  if (run) {
    return (
      <div className="qa-lesson lg" data-ecran="mots-serie">
        <WorkBar onClose={() => setRun(null)} closeLabel="Arrêter les mots" value={part} progressLabel="Avancement des mots" sub="Mes mots" />
        <Colonne><Revision queue={run} connus={met.map((one) => one.mot)} monde={monde} onRang={setPart} onFin={(found, done) => { setBilan([found, done]); setRun(null); }} /></Colonne>
      </div>
    );
  }
  const n = wordsIn(queue.cards);
  return (
    <div className="qa-page lg" data-ecran="mots">
      <header className="mb-5">
        <p className="qa-eyebrow"><Link href="/langues/zh" className="lg-retour">Chinois</Link></p>
        <h1 className="qa-h1 mt-1">Mes mots</h1>
      </header>
      <Manquantes semaines={ouvertes.manquantes} quoi="mots" retry={ouvertes.retry} />
      <section className="qa-hero" aria-label="À revoir">
        {bilan !== null && <p className="lg-bilan" role="status">{plural(bilan[0], 'réponse trouvée', 'réponses trouvées')} sur {bilan[1]}.</p>}
        {n > 0 ? (
          <>
            <p className="lg-minutes"><span className="qa-goal-n qa-num">{n}</span><span className="qa-hint"> {n > 1 ? 'mots' : 'mot'} à revoir, environ {Math.max(1, Math.round(queue.seconds / 60))} min</span></p>
            <p className="qa-hint mt-2">D'abord tu les entends, ensuite tu les dis.{queue.postponed > 0 ? ' Le reste attend demain.' : ''}</p>
            <button type="button" className="qa-btn qa-btn-primary qa-btn-block mt-5" onClick={() => { setBilan(null); setPart(0); setRun(queue.cards); }} data-action="revoir-mots">Commencer</button>
          </>
        ) : (
          <>
            <h2 className="qa-h2">{met.length === 0 ? 'Aucun mot pour l\'instant' : 'Rien à revoir maintenant'}</h2>
            <p className="qa-hint mt-2">{met.length === 0 ? 'Les mots d\'un jour arrivent ici quand le jour est fait.'
              : queue.postponed > 0 ? 'Tes 20 minutes sont faites. Le reste attend demain.'
              : `Le prochain revient ${dateTimeText(new Date(Math.max(nextDay(now).getTime(), new Date(retour(cards)).setHours(0, 0, 0, 0))), now)}.`}</p>
            {met.length === 0 && <Link href="/langues/zh" className="qa-btn qa-btn-secondary mt-5">Retour au chinois</Link>}
          </>
        )}
      </section>
      {met.length > 0 && (
        <section className="mt-8" aria-labelledby="lg-tous">
          <h2 className="qa-h2" id="lg-tous">{plural(met.length, 'mot rencontré', 'mots rencontrés')}</h2>
          <ul className="lg-elements lg-mots mt-4">
            {met.map(({ mot }) => <li key={mot.cle}>{mot.dessin && <Vignette svg={mot.dessin} className="lg-image" />}<PetitSon dit={duMot(mot)} pret={pret} /><Texte dit={duMot(mot)} langue={langue} ouvert taille="petit" /></li>)}
          </ul>
        </section>
      )}
    </div>
  );
}
