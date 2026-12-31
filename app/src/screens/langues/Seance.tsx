// #/langues/zh/J1, J2…: a day of Chinese, one card at a time. The sound comes first, the text last. The place is kept on the
// device; the morning, the middle of the day and the evening are three stops. A short day leaves out some steps, without a debt.

import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { Link } from 'wouter';
import type { Jour, LangueInfo, Moment } from '../../content/langues';
import { arreter } from '../../audio/sons';
import { reunir, semainesDites } from '../../engine/langues/reunir';
import { etapesDites, minutesDe, MOMENTS, noter, partiesDe, reprendre, reste, slotsDe, suivant, transposer, type Parts, type Place, type Slot } from '../../engine/langues/seance';
import { dayKey } from '../../engine/time/calendar';
import { flushActivity, GAP_MS } from '../../store/activity';
import type { QaEvent } from '../../store/db';
import { append } from '../../store/events';
import { compte, dayOf, daysOf, deriveLangue, doseDone, joursFaits, semainesCommencees, shortLeft, timeDeclared, wordCards, wordQueue, wordsOf, type DayInfo, type LangueState, type WordQueue } from '../../store/langues';
import { useEvents } from '../../store/useLearner';
import { WorkBar } from '../../ui/WorkBar';
import { Vignette } from '../../ui/Dessin';
import { plural } from '../../ui/format';
import { Icon } from '../../ui/icons';
import { duMot, type Moi } from '../../engine/langues/phrases';
import { Carte } from './Cartes';
import { garderPlace, oublierPlace, troubleText, useCode, useFiche, useLangue, useLangueState, useMoi, useSemaine, useSemaines, type Fiche, type Ouverte, type Plusieurs } from './donnees';
import { Barre, Cadre, Colonne, PetitSon, Texte } from './pieces';
import { Revision } from './Revision';
import type { Monde } from './Question';
import './langues.css';

const AVEC_VOIX: ReadonlySet<string> = new Set(['parler', 'personne']);
const CARTE_MAX = 5 * 60_000;                // a card left alone longer than this counts no more in the length of the day

export function Attente() {
  return <div className="qa-lesson" aria-busy="true"><div className="qa-stage pt-20"><div className="qa-skeleton h-72" /></div></div>;
}

export function Introuvable({ texte, retry }: { texte: string; retry?: () => void }) {
  const code = useCode();
  return (
    <div className="qa-page">
      <div className="qa-card mt-16 text-center">
        <p className="font-semibold">{texte}</p>
        <div className="mt-5 flex justify-center gap-2 flex-wrap">
          {retry && <button type="button" className="qa-btn qa-btn-primary" onClick={retry}>Réessayer</button>}
          <Link href={`/langues/${code}`} className="qa-btn qa-btn-secondary">Retour à la langue</Link>
        </div>
      </div>
    </div>
  );
}

export function Seance({ jour }: { jour: string }) {
  const code = useCode();
  const langue = useLangue();
  const events = useEvents();
  const state = useLangueState(events);
  const fiche = useFiche();
  const days = useMemo(() => (langue ? daysOf(langue) : []), [langue]);
  const day = days.find((one) => one.id === `${code}.${jour}`);
  const info = langue?.semaines.find((semaine) => semaine.id === day?.semaine);
  const ouverte = useSemaine(info);
  const moi = useMoi(langue, state, fiche);
  if (langue === undefined || !events || !state || !fiche) return <Attente />;
  if (!langue) return <Introuvable texte="Cette langue n'est pas encore sur cet appareil. Il faut du réseau une première fois." />;
  if (!day) return <Introuvable texte="Ce jour n'est pas encore écrit." />;
  const plan = ouverte.week?.jours.find((one) => one.id === day.id);
  if (!plan) return ouverte.sons === 'charge' ? <Attente /> : <Introuvable texte={troubleText(ouverte.trouble) || 'Ce jour n\'est pas encore écrit.'} retry={ouverte.retry} />;
  return <Deroule key={day.id} jour={plan} day={day} days={days} langue={langue} ouverte={ouverte} state={state} events={events} fiche={fiche} moi={moi} />;
}

function Deroule({ jour, day, days, langue, ouverte, state, events, fiche, moi }: {
  jour: Jour; day: DayInfo; days: readonly DayInfo[]; langue: LangueInfo; ouverte: Ouverte; state: LangueState; events: readonly QaEvent[]; fiche: Fiche; moi: Moi;
}) {
  const week = ouverte.week!;
  const kept = useRef<Place | undefined>(fiche.places.get(day.id));
  const [court, setCourt] = useState(() => kept.current?.court === true);
  const slots = useMemo(() => slotsDe(jour, court), [jour, court]);
  const [at, setAt] = useState(() => {
    const left = reprendre(slots, kept.current);
    const slot = slots[left];                // stopped at a rest: the student comes back for what follows
    return slot?.kind === 'pause' || slot?.kind === 'fin' ? suivant(slots, left, noter(kept.current?.parts ?? {}, slot)) : left;
  });
  const ms = useRef(kept.current?.ms ?? 0);
  const parts = useRef<Parts>(kept.current?.parts ?? {});
  const parle = useRef(0);                   // ms the week already counts for the cards where the student speaks on his own
  const since = useRef(performance.now());
  const slot = slots[Math.min(at, slots.length - 1)];
  const monde: Monde = { week, langue, moi, pret: ouverte.sons === 'pret' };

  // The place, kept each time it changes; the first card alone is no place yet.
  useEffect(() => {
    if (!slot || (at === 0 && !kept.current)) return;
    parts.current = noter(parts.current, slot);
    if (slot.kind === 'fin' && !reste(slots, slot.etape.moment, parts.current)) return;                    // the day is over
    void garderPlace({ jour: day.id, key: slot.key, court, ts: new Date().toISOString(), ms: ms.current, parts: parts.current });
  }, [slot, slots, at, court, day.id]);
  useEffect(() => {
    window.scrollTo({ top: 0 });
    return arreter;
  }, [at]);

  const next = useCallback(() => {
    const now = performance.now();
    ms.current += Math.min(CARTE_MAX, now - since.current);
    if (slots[at] && AVEC_VOIX.has(slots[at].etape.etape)) parle.current += Math.min(GAP_MS, now - since.current);
    since.current = now;
    setAt(suivant(slots, at, parts.current));
  }, [slots, at]);
  const back = (): void => setAt((k) => Math.max(0, k - 1));
  const shorten = (): void => {
    const shorter = slotsDe(jour, true);
    setCourt(true);
    setAt(transposer(slots, at, shorter));
  };

  // The end of the day is written once, when it is reached.
  const written = useRef(false);
  const counts = useRef(compte(state, dayOf(state, days, new Date()), day.n));
  const connus = useRef(joursFaits(state).has(day.n));                   // a day repeated: its words are in the reviews already
  // The last card of the last part comes before the end only when the other parts are done.
  const afaire = slot ? reste(slots, slot.etape.moment, slot.kind === 'fin' || slot.kind === 'pause' ? noter(parts.current, slot) : parts.current) : undefined;
  const over = slot?.kind === 'fin' && afaire === undefined;
  useEffect(() => {
    if (!over || written.current) return;
    written.current = true;
    flushActivity();
    if (counts.current) void append(doseDone({ langue: langue.code, jour: day.id, court, duree_ms: Math.round(ms.current) }));
    void oublierPlace(day.id);
  }, [over, court, day.id, langue.code]);

  if (!slot) return <Introuvable texte="Ce jour n'est pas encore écrit." />;
  const steps = slots.filter((one) => one.kind === 'carte' || one.kind === 'mots').length;
  const passed = slots.slice(0, at).filter((one) => one.kind === 'carte' || one.kind === 'mots').length;
  const canShorten = !court && shortLeft(state, new Date()) > 0 && slots.slice(slot.kind === 'pause' ? at + 1 : at).some((one) => one.kind !== 'fin' && !slotsDe(jour, true).some((other) => other.key === one.key));
  const moment = slot.etape.moment === 'seance' ? '' : `${MOMENTS[slot.etape.moment]} · `;
  return (
    <div className="qa-lesson lg" data-slot={slot.kind === 'fin' && !over ? 'pause' : slot.kind} data-cle={slot.key} data-sons={ouverte.sons} data-court={court ? 'true' : undefined}>
      <WorkBar closeHref={`/langues/${langue.code}`} closeLabel="Quitter la séance" value={steps > 0 ? passed / steps : 0} progressLabel="Avancement du jour"
        sub={slot.kind === 'fin' ? `Jour ${day.n}` : `${moment}${slot.etape.titre}, ${minutesDe(slot.etape, court)} min`}
        end={<>
          {at > 0 && !over && <button type="button" className="qa-back" onClick={back} data-action="precedente"><Icon name="arrow-left" size={15} strokeWidth={2} />Précédente</button>}
          {slot.kind === 'carte' && slot.sur > 1 && <span className="qa-num">{slot.rang + 1} / {slot.sur}</span>}
        </>} />
      <Colonne>
        {ouverte.sons === 'absent' && !over && (
          <div className="qa-notice-neutral qa-notice-row mb-4" role="alert">
            <span className="flex-1">Les sons ne sont pas là. {troubleText(ouverte.trouble)}</span>
            <button type="button" className="qa-btn qa-btn-secondary qa-btn-small" onClick={ouverte.retry}>Réessayer</button>
          </div>
        )}
        {ouverte.sons === 'charge' && slot.kind !== 'fin' && slot.kind !== 'pause' && <p className="qa-notice-neutral" role="status">Les sons arrivent. Un instant.</p>}
        {slot.kind === 'carte' && ouverte.sons !== 'charge' && <Carte key={slot.key} carte={slot.carte} monde={monde} onNext={next} />}
        {slot.kind === 'mots' && ouverte.sons !== 'charge' && <Mots key={slot.key} state={state} monde={monde} onNext={next} />}
        {!over && (slot.kind === 'pause' || slot.kind === 'fin') && <Pause key={slot.key} fini={slot.etape.moment} suite={afaire?.etape.moment} jour={jour} court={court} onNext={next} onCourt={canShorten ? shorten : null} />}
        {over && <Fin key={slot.key} jour={jour} day={day} days={days} monde={monde} events={events} revu={!counts.current} connus={connus.current} parle={Math.round(parle.current / 60_000)} />}
      </Colonne>
    </div>
  );
}

/** « Réviser »: the words due of every week begun, at the time the step was reached. */
function Mots({ state, monde, onNext }: { state: LangueState; monde: Monde; onNext: () => void }) {
  const { langue, week } = monde;
  // The week of the lesson first: its sounds stay the ones of its cards.
  const ouvertes = useSemaines([...langue.semaines.filter((one) => one.id === week.id), ...semainesCommencees(langue, state).filter((one) => one.id !== week.id)]);
  if (!ouvertes.pret) return <p className="qa-notice-neutral" role="status">Tes mots arrivent. Un instant.</p>;
  return <FileDuJour state={state} monde={{ ...monde, week: reunir(ouvertes.weeks), pret: ouvertes.sons === 'pret' }} ouvertes={ouvertes} onNext={onNext} />;
}

function FileDuJour({ state, monde, ouvertes, onNext }: { state: LangueState; monde: Monde; ouvertes: Plusieurs; onNext: () => void }) {
  const [fixe] = useState(monde);                                             // the queue and its words do not move once started
  const [queue] = useState<{ cards: WordQueue; connus: ReturnType<typeof wordCards> }>(() => {
    const cards = wordCards(state, [monde.week]);
    return { cards: wordQueue(cards, state, new Date()), connus: cards };
  });
  const [bilan, setBilan] = useState<[number, number] | null>(null);
  const known = useMemo(() => queue.connus.map((card) => card.mot), [queue]);
  if (queue.cards.cards.length > 0 && bilan === null) {
    return <Revision queue={queue.cards.cards} connus={known} monde={fixe} onFin={(found, done) => setBilan([found, done])} />;
  }
  return (
    <Cadre tag="Tes mots" picto="mots" kind="mots-fin" titre={bilan === null ? 'Aucun mot à revoir maintenant' : `${plural(bilan[0], 'réponse trouvée', 'réponses trouvées')} sur ${bilan[1]}`}>
      <p className="qa-hint mt-2">
        {bilan === null ? 'Un mot revient le lendemain du jour où tu l\'as appris.' : bilan[0] < bilan[1] ? 'Ce qui n\'est pas venu revient demain.' : 'Chaque mot revient au bon moment.'}
        {queue.cards.postponed > 0 ? ` Le reste attend demain${'\u202f'}: 20 minutes par jour suffisent.` : ''}
      </p>
      {ouvertes.manquantes.length > 0 && <p className="qa-hint mt-2">Les mots {semainesDites(ouvertes.manquantes)} ne sont pas sur cet appareil{'\u202f'}: ils attendent.</p>}
      <Barre key="fin" primary={{ label: 'Continuer', onClick: onNext, arrow: true, settle: true }} />
    </Cadre>
  );
}

const PLUS_TARD = { seance: 'plus tard', matin: 'ce matin', midi: 'à midi', soir: 'ce soir' } as const;
const RESTE = { seance: 'la séance', matin: 'le matin', midi: 'le midi', soir: 'le soir' } as const;
const FINIE = { seance: 'La séance est finie', matin: 'Le matin est fait', midi: 'La pause de midi est faite', soir: 'Le soir est fait' } as const;

/** Between two parts of the day: the natural place to stop. */
function Pause({ fini, suite, jour, court, onNext, onCourt }: { fini: Moment; suite: Moment | undefined; jour: Jour; court: boolean; onNext: () => void; onCourt: (() => void) | null }) {
  const code = useCode();
  const parts = partiesDe(jour, court);
  const part = parts.find((one) => one.moment === suite);
  const avant = parts.findIndex((one) => one.moment === suite) < parts.findIndex((one) => one.moment === fini);     // taken in another order
  return (
    <>
      <section className="lg-pause qa-rise" aria-labelledby="lg-pause">
        <span className="lg-pause-rond" aria-hidden="true"><Icon name="check" size={34} strokeWidth={2.4} /></span>
        <h1 className="qa-h2 mt-5" id="lg-pause">{FINIE[fini]}</h1>
        {part && <p className="mt-2">{avant ? `Il reste ${RESTE[part.moment]}` : `La suite ${PLUS_TARD[part.moment]}`}{'\u202f'}: {etapesDites(part.etapes)}. {part.minutes} min.</p>}
        <p className="qa-hint mt-2">Une langue se retient mieux en plusieurs fois. Ta place est gardée.</p>
        <Link href={`/langues/${code}`} className="qa-btn qa-btn-primary mt-7" data-action="arreter">M'arrêter ici</Link>
        <button type="button" className="qa-btn qa-btn-quiet mt-2" onClick={onNext} data-action="continuer">Continuer maintenant</button>
        {onCourt && <button type="button" className="qa-btn qa-btn-quiet mt-1" onClick={onCourt} data-action="jour-court">Passer en jour court</button>}
      </section>
    </>
  );
}

/** Minutes spoken in the recorder of the phone: the app did not see them, the student says how many. */
const DUREES = [2, 5, 10, 15];

export function Declarer({ compte: deja, events }: { compte: number; events: readonly QaEvent[] }) {
  const today = dayKey(new Date());
  const said = events.filter((event) => event.kind === 'time_declared' && event.payload['jour'] === today).reduce((sum, event) => sum + Number(event.payload['minutes'] ?? 0), 0);
  const [minutes, setMinutes] = useState<number | null>(null);          // nothing is chosen for him
  if (said > 0) return <p className="qa-hint mt-6 text-center" role="status">{said} min parlées hors de l'app, comptées dans ta semaine.</p>;
  return (
    <div className="lg-declarer mt-6">
      <p className="qa-section-label">As-tu parlé plus longtemps, hors de l'app{'\u202f'}?</p>
      <p className="qa-hint mt-1">{deja > 0 ? `Tes cartes « Parler » comptent déjà pour ${deja} min. Ajoute seulement le reste.` : 'L\'app ne voit pas ce temps. Dis combien, et il compte dans ta semaine.'}</p>
      <div className="qa-seg-control mt-3" role="group" aria-label="Temps parlé">
        {DUREES.map((n) => <button key={n} type="button" aria-pressed={minutes === n} onClick={() => setMinutes(n)} data-minutes={n}>{n}{'\u00a0'}min</button>)}
      </div>
      {minutes !== null && <button type="button" className="qa-btn qa-btn-secondary qa-btn-block mt-3" onClick={() => void append(timeDeclared(minutes, new Date()))} data-action="jai-parle">J'ai parlé {minutes} min</button>}
    </div>
  );
}

function Fin({ jour, day, days, monde, events, revu, connus, parle }:
  { jour: Jour; day: DayInfo; days: readonly DayInfo[]; monde: Monde; events: readonly QaEvent[]; revu: boolean; connus: boolean; parle: number }) {
  const { week, langue, pret } = monde;
  const words = wordsOf(jour, week);
  const state = useMemo(() => deriveLangue(events, langue.code), [events, langue.code]);
  const after = days.find((one) => one.n === day.n + 1) ?? null;
  const spoken = state.scenes.size > 0 && jour.etapes.some((etape) => AVEC_VOIX.has(etape.etape));
  const plus = `${plural(words.length, 'mot')} ${words.length > 1 ? 'entrent' : 'entre'} dans tes révisions. ${words.length > 1 ? 'Ils reviennent' : 'Il revient'} demain.`;
  return (
    <section className="lg-fin qa-rise" aria-labelledby="lg-fin">
      <div className="text-center">
        <span className="lg-pause-rond" aria-hidden="true"><Icon name="check" size={34} strokeWidth={2.4} /></span>
        <h1 className="qa-h1 mt-5" id="lg-fin">Jour {day.n} {revu ? 'revu' : 'fait'}</h1>
        {words.length > 0 && !revu && !langue.fiche && <p className="mt-2">{connus ? 'Ses mots sont déjà dans tes révisions.' : plus}</p>}
      </div>
      {words.length > 0 && (
        <ul className="lg-elements lg-fin-mots mt-6">
          {words.map((mot) => <li key={mot.cle}>{mot.dessin && <Vignette svg={mot.dessin} className="lg-image" />}<PetitSon dit={duMot(mot)} pret={pret} /><Texte dit={duMot(mot)} langue={langue} ouvert taille="petit" /></li>)}
        </ul>
      )}
      {spoken && <Declarer compte={parle} events={events} />}
      <p className="qa-hint mt-6 text-center">{revu ? 'Rien ne change dans ton programme.' : after ? `Demain, jour ${after.n}${'\u202f'}: ${after.titre}.` : langue.fiche ? 'La suite n\'est pas encore écrite.' : 'La suite n\'est pas encore écrite. Tes mots et ton oreille continuent.'}</p>
      <div className="mt-6 flex flex-col items-center gap-2">
        <Link href={`/langues/${langue.code}`} className="qa-btn qa-btn-primary" data-action="retour">{langue.fiche ? 'Voir la suite prévue' : `Retour au ${langue.titre.toLocaleLowerCase('fr')}`}</Link>
        <Link href="/" className="qa-btn qa-btn-quiet">Aujourd'hui</Link>
      </div>
    </section>
  );
}
