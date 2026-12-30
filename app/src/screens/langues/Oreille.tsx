// #/langues/zh/oreille: a series by the clock on the pairs met so far, the ones missed most coming twice as often; the minutes since
// the beginning, and the three pairs to hear again. Once a day with prices is done: a series of all their prices, missed ones first.

import { useMemo, useState } from 'react';
import { Link } from 'wouter';
import type { LangueInfo, Paire, Semaine } from '../../content/langues';
import { prixFaits, toutesLesEcoutes, type EcoutePrix } from '../../engine/langues/prix';
import { reunir } from '../../engine/langues/reunir';
import { tiragePaires, type Ecoute } from '../../engine/langues/tirage';
import { append } from '../../store/events';
import { dayOf, daysOf, EAR_GOAL_MIN, earMinutes, earShown, joursFaits, listenAnswered, missedPairs, missedPrices, semainesCommencees, type LangueState } from '../../store/langues';
import { useEvents } from '../../store/useLearner';
import { ProgressBar } from '../../ui/bits';
import { plural } from '../../ui/format';
import { useShellFocus } from '../../ui/Shell';
import { WorkBar } from '../../ui/WorkBar';
import { CODE, troubleText, useFiche, useLangue, useLangueState, useMoi, useSemaines, type Plusieurs } from './donnees';
import { Cadre, Colonne, Manquantes, PetitSon, Picto } from './pieces';
import type { Monde } from './Question';
import { Attente, Introuvable } from './Seance';
import { bilanText, Serie, type Bilan } from './Serie';
import { BilanPrix, SeriePrix } from './SeriePrix';
import './langues.css';

const MINUTES = [3, 5, 10];
const PAR_MINUTE = 30;                       // more sounds than anyone hears in a minute: the clock ends the series

export function Oreille() {
  const langue = useLangue();
  const events = useEvents();
  const state = useLangueState(events);
  const fiche = useFiche();
  const moi = useMoi(langue, state, fiche);
  const n = langue && state ? jourAtteint(langue, state) : 0;
  const ouvertes = useSemaines(langue && state ? semainesCommencees(langue, state, n) : []);
  if (langue === undefined || !state || !fiche) return <Attente />;
  if (!langue) return <Introuvable texte="Le chinois n'est pas encore sur cet appareil. Il faut du réseau une première fois." />;
  if (!ouvertes.pret) return <Attente />;
  if (ouvertes.weeks.length === 0) return <Introuvable texte={troubleText(ouvertes.trouble)} retry={ouvertes.retry} />;
  return <Ecran langue={langue} state={state} weeks={ouvertes.weeks} ouvertes={ouvertes} monde={{ langue, moi, pret: ouvertes.sons === 'pret' }} />;
}

/** The last day begun: the day to do counts, it is open. */
function jourAtteint(langue: LangueInfo, state: LangueState): number {
  const { day } = dayOf(state, daysOf(langue), new Date());
  return Math.max(day?.n ?? 1, ...state.doses.map((dose) => dose.n));
}

const rencontrees = (paires: readonly Paire[], langue: LangueInfo, state: LangueState): Paire[] => {
  const n = jourAtteint(langue, state);
  return paires.filter((paire) => paire.jour <= n);
};

function Ecran({ langue, state, weeks, ouvertes, monde: sans }:
  { langue: LangueInfo; state: LangueState; weeks: Semaine[]; ouvertes: Plusieurs; monde: Omit<Monde, 'week'> }) {
  const week = useMemo(() => reunir(weeks), [weeks]);
  const monde: Monde = { ...sans, week };
  const { pret } = monde;
  const [minutes, setMinutes] = useState(5);
  const [run, setRun] = useState<{ n: number; items: Ecoute[] } | null>(null);
  const [bilan, setBilan] = useState<Bilan | null>(null);
  const [prixRun, setPrixRun] = useState<EcoutePrix[] | null>(null);
  const [prixBilan, setPrixBilan] = useState<Bilan | null>(null);
  useShellFocus(run !== null || prixRun !== null);
  const prix = useMemo(() => prixFaits(week.prix ?? [], joursFaits(state)), [week, state]);
  const known = useMemo(() => rencontrees(week.paires, langue, state), [week, langue, state]);
  const missed = missedPairs(state).flatMap(({ id, times }) => { const paire = week.paires.find((one) => one.id === id); return paire ? [{ paire, times }] : []; });
  const ear = earMinutes(state);
  const semaine = earMinutes(state, new Date());

  const begin = (): void => {
    const again = missed.map(({ paire }) => paire).filter((paire) => known.includes(paire));
    setBilan(null);
    setRun({ n: minutes, items: tiragePaires([...known, ...again], minutes * PAR_MINUTE, `oreille${Date.now()}`) });
  };
  const endPrix = (result: Bilan): void => {
    if (result.ecoutes > 0) void append(listenAnswered({ serie: `${CODE}.prix`, ecoutes: result.ecoutes, reussites: result.reussites, paires_ratees: [], prix_rates: result.ratees, duree_ms: result.ms }));
    setPrixBilan(result);
    setPrixRun(null);
  };
  const end = (result: Bilan): void => {
    if (result.ecoutes > 0) void append(listenAnswered({ serie: `${CODE}.oreille`, ecoutes: result.ecoutes, reussites: result.reussites, paires_ratees: result.ratees, duree_ms: result.ms }));
    setBilan(result);
    setRun(null);
  };

  if (prixRun) {
    return (
      <div className="qa-lesson lg" data-ecran="oreille-prix">
        <WorkBar onClose={() => setPrixRun(null)} closeLabel="Arrêter la série" sub="Oreille, les prix" />
        <Colonne><Cadre tag="Oreille" picto="oreille" kind="oreille" titre={'Combien\u202f?'}><SeriePrix monde={monde} ecoutes={prixRun} onFin={endPrix} /></Cadre></Colonne>
      </div>
    );
  }
  if (run) {
    return (
      <div className="qa-lesson lg" data-ecran="oreille-serie">
        <WorkBar onClose={() => setRun(null)} closeLabel="Arrêter la série" sub={`Oreille, ${run.n} min`} />
        <Colonne><Cadre tag="Oreille" picto="oreille" kind="oreille" titre={'Qu\'entends-tu\u202f?'}><Serie monde={monde} ecoutes={run.items} minutes={run.n} onFin={end} /></Cadre></Colonne>
      </div>
    );
  }
  return (
    <div className="qa-page lg" data-ecran="oreille">
      <header className="mb-5">
        <p className="qa-eyebrow"><Link href="/langues/zh" className="lg-retour">Chinois</Link></p>
        <h1 className="qa-h1 mt-1">Oreille</h1>
      </header>
      <Manquantes semaines={ouvertes.manquantes} quoi="paires" retry={ouvertes.retry} />
      <section className="qa-hero" aria-label="Une série">
        {bilan !== null && <p className="lg-bilan" role="status" data-bilan={`${bilan.reussites}/${bilan.ecoutes}`}>{bilanText(bilan)}</p>}
        <p className="lg-minutes"><span className="qa-goal-n qa-num">{earShown(semaine)}</span><span className="qa-hint"> min cette semaine</span></p>
        {ear > 0 && (
          <>
            <div className="mt-3"><ProgressBar value={ear / EAR_GOAL_MIN} label={`${earShown(ear)} minutes sur ${EAR_GOAL_MIN}, depuis le début`} /></div>
            <p className="qa-hint mt-1">{earShown(ear)} min depuis le début, sur les {EAR_GOAL_MIN} du parcours.</p>
          </>
        )}
        <p className="qa-hint mt-3">Un son, deux réponses. Ne cherche pas le sens, écoute la mélodie ou le souffle.</p>
        <div className="qa-seg-control mt-5" role="group" aria-label="Durée de la série">
          {MINUTES.map((n) => <button key={n} type="button" aria-pressed={minutes === n} onClick={() => setMinutes(n)}>{n} min</button>)}
        </div>
        <button type="button" className="qa-btn qa-btn-primary qa-btn-block mt-4" disabled={!pret || known.length === 0} onClick={begin} data-action="serie">
          <Picto name="jouer" size={18} />{bilan === null ? 'Lancer une série' : 'Une autre série'}
        </button>
        {ouvertes.sons === 'absent' && <p className="qa-hint mt-3" role="alert">Les sons ne sont pas là. {troubleText(ouvertes.trouble)} <button type="button" className="qa-link" onClick={ouvertes.retry}>Réessayer</button></p>}
      </section>
      {prix.length > 0 && (
        <section className="mt-8" aria-labelledby="lg-prix">
          <h2 className="qa-h2" id="lg-prix">Les prix</h2>
          <p className="qa-hint mt-2">{plural(prix.length, 'prix', 'prix')} des jours faits, les ratés d'abord. Tu écris le nombre.</p>
          {prixBilan !== null && <BilanPrix bilan={prixBilan} monde={monde} />}
          <button type="button" className={`qa-btn ${known.length === 0 ? 'qa-btn-primary' : 'qa-btn-secondary'} qa-btn-block mt-4`} disabled={!pret} data-action="serie-prix"
            onClick={() => { setPrixBilan(null); setPrixRun(toutesLesEcoutes(prix, missedPrices(state), `prix${Date.now()}`)); }}>
            <Picto name="jouer" size={18} />{prixBilan === null ? 'Lancer une série de prix' : 'Une autre série de prix'}
          </button>
        </section>
      )}
      <section className="mt-8" aria-labelledby="lg-ratees">
        <h2 className="qa-h2" id="lg-ratees">Tes paires les plus ratées</h2>
        {missed.length === 0 ? <p className="qa-hint mt-2">Aucune pour l'instant.</p> : (
          <ul className="lg-paires mt-4">
            {missed.map(({ paire, times }) => (
              <li key={paire.id} data-paire={paire.id}>
                {paire.cotes.map((cote) => (
                  <span key={cote.son} className="lg-cote">
                    <PetitSon dit={{ son: cote.son, fr: cote.etiquette }} pret={pret} />
                    <span className="min-w-0"><span className="lg-cote-py" lang="zh-Latn-pinyin">{cote.pinyin}</span><span className="qa-hint block">{cote.etiquette}</span></span>
                  </span>
                ))}
                <span className="qa-hint qa-num lg-fois">ratée {plural(times, 'fois', 'fois')}</span>
              </li>
            ))}
          </ul>
        )}
      </section>
    </div>
  );
}
