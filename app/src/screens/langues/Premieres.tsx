// The first opening: one thing to do, day 1, and the questions folded under it. The same questions later, open: none is needed to
// begin, each can be changed. The date and the reason of the stay follow the account; the first name, the country and the food to
// avoid stay on this device.

import { useState } from 'react';
import { Link, useLocation } from 'wouter';
import type { LangueInfo } from '../../content/langues';
import { changeSettings } from '../../store/events';
import { daysOf, dayOf, splitWeek, weekMinutes, type LangueState } from '../../store/langues';
import type { LearnerState } from '../../store/learner';
import { capitalize, hoursText } from '../../ui/format';
import { dessinSvg } from '../../ui/Dessin';
import { Icon } from '../../ui/icons';
import { Etapes, Nuit } from '../../ui/Nuit';
import { garder, type Fiche } from './donnees';

const OBJECTIF = 27;

export function Premieres({ langue, state, fiche, learner, premiere, onFin }:
  { langue: LangueInfo; state: LangueState; fiche: Fiche; learner: LearnerState; premiere: boolean; onFin: () => void }) {
  const [prenom, setPrenom] = useState(fiche.prenom);
  const [pays, setPays] = useState(fiche.pays);
  const [motif, setMotif] = useState(state.motif ?? '');
  const [depart, setDepart] = useState(state.depart ?? '');
  const [aliment, setAliment] = useState(fiche.aliment);
  const goal = learner.settings.objectif_h;
  const [plus, setPlus] = useState(false);
  const [actif, setActif] = useState(state.actif);
  const [busy, setBusy] = useState(false);
  const days = daysOf(langue);
  const [, navigate] = useLocation();
  const un = days[0];
  const now = new Date();
  const wanted = plus ? OBJECTIF : goal ?? 0;
  const work = learner.settings.repos === null ? 7 : 6;
  const split = splitWeek(wanted, work, weekMinutes(dayOf(state, days, now), days), dayOf(state, days, now));
  const [paysCase, motifCase] = ['pays', 'motif'].map((id) => langue.cases.find((one) => one.id === id));

  const save = async (): Promise<void> => {
    if (busy) return;
    setBusy(true);
    const settings: Record<string, unknown> = {};
    if (depart !== (state.depart ?? '')) settings['langue_depart'] = depart || null;
    if (motif !== (state.motif ?? '')) settings['langue_motif'] = motif || null;
    if (actif !== state.actif) settings['langue_actif'] = actif;
    if (plus) settings['objectif_h'] = OBJECTIF;
    await garder({ prenom: prenom.slice(0, 40), pays, aliment: aliment.slice(0, 80), accueil: 'vu' });
    if (Object.keys(settings).length > 0) await changeSettings(settings);
    window.scrollTo({ top: 0 });
    onFin();
    if (premiere && un) navigate(`/langues/${un.id.replace('.', '/')}`);
  };

  const questions = (
    <>
      <section className="qa-card mt-4" aria-labelledby="lg-q1">
        <h2 className="qa-h2" id="lg-q1">Pour parler de toi</h2>
        <label className="lg-champ mt-4"><span className="font-medium">Ton prénom</span>
          <input className="qa-input" type="text" value={prenom} maxLength={40} autoComplete="given-name" onChange={(event) => setPrenom(event.target.value)} />
          <span className="qa-hint">Affiché dans tes phrases. Il reste sur cet appareil.</span>
        </label>
        {paysCase && (
          <label className="lg-champ mt-4"><span className="font-medium">Tu es</span>
            <select className="qa-select" value={pays || paysCase.choix[0]!.id} onChange={(event) => setPays(event.target.value)}>
              {paysCase.choix.map((one) => <option key={one.id} value={one.id}>{capitalize(one.fr_md)}</option>)}
            </select>
            <span className="qa-hint">Il reste sur cet appareil.</span>
          </label>
        )}
        {motifCase && (
          <div className="lg-champ mt-4"><span className="font-medium" id="lg-motif">Tu pars comme</span>
            <div className="qa-seg-control qa-seg-two" role="group" aria-labelledby="lg-motif">
              {motifCase.choix.map((one) => <button key={one.id} type="button" className="lg-seg" aria-pressed={(motif || motifCase.choix[0]!.id) === one.id} data-motif={one.id} onClick={() => setMotif(one.id)}>{capitalize(one.fr_md)}</button>)}
            </div>
          </div>
        )}
      </section>

      <section className="qa-card mt-4" aria-labelledby="lg-q2">
        <h2 className="qa-h2" id="lg-q2">Ton départ</h2>
        <label className="lg-champ mt-4"><span className="font-medium">Date de départ</span>
          <input className="qa-input lg-date" type="date" value={depart} onChange={(event) => setDepart(event.target.value)} data-champ="depart" />
        </label>
        <label className="lg-champ mt-4"><span className="font-medium">Un aliment à éviter</span>
          <input className="qa-input" type="text" value={aliment} maxLength={80} autoComplete="off" onChange={(event) => setAliment(event.target.value)} data-champ="aliment" />
          <span className="qa-hint">Pour tes phrases à table, plus tard. Il reste sur cet appareil.</span>
        </label>
      </section>

      <section className="qa-card mt-4" aria-labelledby="lg-q3">
        <h2 className="qa-h2" id="lg-q3">Tes heures</h2>
        {(goal ?? 0) < OBJECTIF && (
          <>
            <p className="mt-3" id="lg-heures">{goal === null ? `Viser ${OBJECTIF}\u00a0h par semaine\u202f?` : `Passer l'objectif de la semaine de ${goal} à ${OBJECTIF}\u00a0h\u202f?`}</p>
            <div className="qa-seg-control qa-seg-two mt-3" role="group" aria-labelledby="lg-heures">
              <button type="button" className="lg-seg" aria-pressed={!plus} onClick={() => setPlus(false)}>{goal === null ? 'Plus tard' : `Rester à ${goal}\u00a0h`}</button>
              <button type="button" className="lg-seg" aria-pressed={plus} onClick={() => setPlus(true)} data-action="objectif">Passer à {OBJECTIF}{'\u00a0'}h</button>
            </div>
          </>
        )}
        {wanted > 0 && (
          <>
            <div className="lg-partage mt-4" aria-hidden="true"><i style={{ flexGrow: split.langue }} /><i style={{ flexGrow: split.autres }} /></div>
            <dl className="lg-partage-mots mt-2">
              <div><dt>Chinois</dt><dd className="qa-num">{hoursText(split.langue)}</dd></div>
              <div><dt>Autres matières</dt><dd className="qa-num">{hoursText(split.autres)}</dd></div>
            </dl>
            <p className="qa-hint mt-2">Cette semaine, sur {wanted}{'\u00a0'}h. Le chinois est dans ton total, jamais en plus.</p>
          </>
        )}
        {!premiere && (
          <label className="qa-switch-row mt-4"><span className="font-medium">Le chinois dans Aujourd'hui</span>
            <input type="checkbox" role="switch" className="qa-switch" checked={actif} onChange={(event) => setActif(event.target.checked)} />
          </label>
        )}
      </section>
    </>
  );

  if (premiere && un) {
    return (
      <form className="qa-ordi lg" onSubmit={(event) => { event.preventDefault(); void save(); }} data-ecran="questions">
        <header className="mb-5 md:mb-7">
          <p className="qa-eyebrow"><Link href="/langues" className="lg-retour">Langues</Link></p>
          <h1 className="qa-h1 mt-1">{langue.titre}</h1>
        </header>
        <div className="qa-deux">
          <div className="qa-grande">
            <Nuit className="qa-hero lg-nuit qa-rise" matiere="langues" dessin={dessinSvg(langue.semaines[0]?.dessin ?? langue.dessin)} aria-label="Le premier jour">
              <Etapes points={days.filter((one) => one.semaine === un.semaine).map((one) => ({ titre: one.titre, etat: one.id === un.id ? 'ici' : 'a-faire' }))} nom="jour" className="lg-ciel" />
              <p className="qa-nuit-texte mt-3 font-medium">Jour 1</p>
              <h2 className="qa-hero-title mt-1">{un.titre}</h2>
              <p className="mt-3">{un.duree_min}{'\u00a0'}min. Tu écoutes d'abord, tu parles ensuite.</p>
              <button type="submit" className="qa-btn qa-btn-primary qa-btn-block mt-6" disabled={busy} data-action="enregistrer">Commencer<Icon name="arrow-right" size={18} strokeWidth={2} /></button>
            </Nuit>
          </div>
          <aside className="qa-cote" aria-label="Tes réponses">
            <details className="qa-groupe" data-plier="questions">
              <summary>
                <span className="qa-groupe-nom">Personnaliser tes phrases</span>
                <span className="qa-hint">Prénom, départ, aliment à éviter. Facultatif, et tout se change plus tard.</span>
                <Icon name="chevron-right" size={18} className="qa-disclosure-mark" />
              </summary>
              {questions}
            </details>
          </aside>
        </div>
      </form>
    );
  }

  return (
    <form className="qa-page lg" onSubmit={(event) => { event.preventDefault(); void save(); }} data-ecran="questions">
      <header className="mb-6">
        <p className="qa-eyebrow">{langue.titre}</p>
        <h1 className="qa-h1 mt-1">Tes réponses</h1>
        <p className="qa-hint mt-2">Rien n'est obligatoire. Tout se change plus tard.</p>
      </header>

      {questions}

      <div className="mt-6 flex flex-col gap-2 items-stretch md:items-start">
        <button type="submit" className="qa-btn qa-btn-primary" disabled={busy} data-action="enregistrer">Enregistrer<Icon name="arrow-right" size={18} strokeWidth={2} /></button>
      </div>
    </form>
  );
}
