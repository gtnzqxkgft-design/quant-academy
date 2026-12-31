// #/langues/zh: the day of Chinese in its parts, « Jour court », the words due, the ear, the seven days, what is held already.

import { useMemo, useState } from 'react';
import { Link, useLocation } from 'wouter';
import type { Jour, LangueInfo } from '../../content/langues';
import { reunir } from '../../engine/langues/reunir';
import { debutDe, etapesDites, MOMENTS, partFaite, partiesDe, reprendre, slotsDe, transposer, type Place } from '../../engine/langues/seance';
import { AFTER_TEXT, dayOf, daysOf, daysLeft, earMinutes, earShown, joursFaits, langueMinutes, scenesHeld, semainesCommencees, shortLeft, wordCards, wordQueue, wordsIn, type DayInfo, type LangueState } from '../../store/langues';
import type { LearnerState } from '../../store/learner';
import { useLearner, useNow } from '../../store/useLearner';
import { hoursText, plural } from '../../ui/format';
import { dessinSvg } from '../../ui/Dessin';
import { Icon } from '../../ui/icons';
import { Etapes, Nuit, type Point } from '../../ui/Nuit';
import { garderPlace, troubleText, useFiche, useLangue, useLangueState, useSemaine, useSemaines, type Fiche } from './donnees';
import { Picto } from './pieces';
import { Premieres } from './Premieres';
import './langues.css';

const href = (day: DayInfo): string => `/langues/${day.id.replace('.', '/')}`;

export function Langues() {
  const langue = useLangue();
  const { events, learner } = useLearner();
  const state = useLangueState(events);
  const fiche = useFiche();
  const [asked, setAsked] = useState(false);
  if (langue === undefined || !learner || !state || !fiche) return <div className="qa-page" aria-busy="true"><div className="qa-skeleton h-8 w-40 mt-8" /><div className="qa-skeleton h-72 mt-8" /></div>;
  if (!langue) {
    return (
      <div className="qa-page">
        <h1 className="qa-h1 mt-2">Langues</h1>
        <p className="qa-notice-neutral mt-6"><Icon name="download" size={18} />Le chinois n'est pas encore sur cet appareil. Ouvre l'app une fois avec du réseau.</p>
        <Link href="/" className="qa-btn qa-btn-secondary mt-5">Aujourd'hui</Link>
      </div>
    );
  }
  const fresh = fiche.accueil === '' && state.doses.length === 0 && state.depart === null && state.motif === null;
  if (fresh || asked) return <Premieres langue={langue} state={state} fiche={fiche} learner={learner} premiere={fresh} onFin={() => setAsked(false)} />;
  return <Accueil langue={langue} state={state} learner={learner} fiche={fiche} onReponses={() => setAsked(true)} />;
}

function Accueil({ langue, state, learner, fiche, onReponses }: { langue: LangueInfo; state: LangueState; learner: LearnerState; fiche: Fiche; onReponses: () => void }) {
  const now = useNow();
  const days = useMemo(() => daysOf(langue), [langue]);
  const today = dayOf(state, days, now);
  const done = joursFaits(state);
  const day = today.day;
  const info = langue.semaines.find((semaine) => semaine.id === (today.next ?? day)?.semaine) ?? langue.semaines[0];
  const { week, sons, trouble, retry } = useSemaine(info);
  const image = dessinSvg(info?.dessin ?? langue.dessin);
  const commencees = useSemaines(semainesCommencees(langue, state));
  const queue = useMemo(() => (commencees.pret ? wordQueue(wordCards(state, [reunir(commencees.weeks)]), state, now) : null), [commencees.pret, commencees.weeks, state, now]);
  const left = daysLeft(state.depart, now);
  const ciel: Point[] = days.filter((one) => one.semaine === info?.id).map((one) => ({
    titre: one.titre, etat: done.has(one.n) ? 'fait' : one.id === (today.next ?? day)?.id && today.kind !== 'fini' ? 'ici' : 'a-faire',
  }));
  const ear = earMinutes(state, now);
  const minutes = langueMinutes(learner.blocks.values());
  const scenes = scenesHeld(state).length;
  const jouee = [...state.scenes.values()].some((one) => one.genre === 'scene');        // no « 0 scène » before the first one came
  return (
    <div className="qa-ordi lg" data-jour={day?.id ?? ''} data-etat={today.kind} data-sons={sons}>
      <header className="mb-5 md:mb-7">
        <p className="qa-eyebrow"><Link href="/langues" className="lg-retour">Langues</Link>{left === null ? '' : left === 0 ? 'Départ aujourd\'hui' : `Départ dans ${plural(left, 'jour')}`}</p>
        <h1 className="qa-h1 mt-1">{langue.titre}</h1>
      </header>
      <div className="qa-deux" data-mele>
        <div className="qa-grande">
          <div style={{ order: 1 }}>
            {day && today.kind !== 'fini' && today.kind !== 'fait' && <AFaire day={day} image={image} repris={today.kind === 'repris'} jour={week?.jours.find((one) => one.id === day.id)} fiche={fiche} shorts={shortLeft(state, now)} ciel={ciel} />}
            {today.kind === 'fait' && day && (
              <Nuit className="qa-hero lg-nuit qa-rise" matiere="langues" dessin={image} aria-label="Le jour" data-hero={day.id}>
                <Etapes points={ciel} nom="jour" className="lg-ciel" />
                <span className="qa-tag"><Icon name="check" size={16} strokeWidth={2.4} />C'est fait pour aujourd'hui</span>
                <h2 className="qa-hero-title mt-3">Jour {day.n}{'\u202f'}: {day.titre}</h2>
                <p className="mt-3">{today.next ? `Demain, jour ${today.next.n}\u202f: ${today.next.titre}. ${today.next.duree_min} min.` : 'La suite n\'est pas encore écrite. Tes mots et ton oreille continuent.'}</p>
                <Link href={href(day)} className="qa-btn qa-btn-secondary qa-btn-block mt-6" data-action="revoir">Revoir le jour {day.n}</Link>
                {today.next && <Link href={href(today.next)} className="qa-btn qa-btn-quiet qa-btn-block mt-2" data-action="avance">Prendre de l'avance{'\u202f'}: jour {today.next.n}</Link>}
              </Nuit>
            )}
            {today.kind === 'fini' && (
              <Nuit className="qa-hero lg-nuit qa-rise" matiere="langues" dessin={image} aria-label="Le jour" data-hero="fini">
                <Etapes points={ciel} nom="jour" className="lg-ciel" />
                <span className="qa-tag"><Icon name="flag-check" size={16} strokeWidth={2} />{plural(done.size, 'jour')} sur {days.length}</span>
                <h2 className="qa-hero-title mt-3">Tous les jours écrits sont faits</h2>
                <p className="mt-3">{AFTER_TEXT}</p>
                <Link href="/langues/zh/mots" className="qa-btn qa-btn-primary qa-btn-block mt-6" data-action="continuer">Revoir mes mots</Link>
              </Nuit>
            )}
            {sons === 'absent' && (
              <p className="qa-notice-neutral qa-notice-row mt-4" role="alert"><span className="flex-1">{week ? 'Les sons ne sont pas là. ' : ''}{troubleText(trouble)}</span>
                <button type="button" className="qa-btn qa-btn-secondary qa-btn-small" onClick={retry}>Réessayer</button></p>
            )}
          </div>
          <div style={{ order: 3 }}>
            <section className="mt-10" aria-labelledby="lg-jours">
              <h2 className="qa-h2" id="lg-jours">Les jours</h2>
              <ol className="lg-jours mt-4">
                {days.map((one) => {
                  const state = done.has(one.n) ? 'fait' : one.id === (today.next ?? day)?.id && today.kind !== 'fini' ? 'ici' : 'apres';
                  const inside = (
                    <>
                      <span className="lg-jour-n qa-num" aria-hidden="true">{state === 'fait' ? <Icon name="check" size={17} strokeWidth={2.6} /> : one.n}</span>
                      <span className="flex-1 min-w-0"><span className="sr-only">Jour {one.n}, {state === 'fait' ? 'fait' : 'à venir'}. </span><span className="qa-row-title block">{one.titre}</span></span>
                      <span className="qa-hint qa-num flex-none">{one.duree_min} min</span>
                    </>
                  );
                  return <li key={one.id} data-etat={state}>{state === 'apres' ? <div className="lg-jour">{inside}</div> : <Link href={href(one)} className="lg-jour">{inside}</Link>}</li>;
                })}
              </ol>
            </section>
          </div>
        </div>
        <aside className="qa-cote" aria-label="Tes révisions et tes réponses">
          <div style={{ order: 2 }}>
            <Link href="/langues/zh/mots" className="qa-review-row mt-4" data-mots={queue?.cards.length ?? 0}>
              <span className="qa-block-icon" aria-hidden="true"><Picto name="mots" /></span>
              <span className="flex-1 min-w-0">
                <span className="qa-row-title block">Mes mots</span>
                <span className="qa-row-meta block">{queue && queue.cards.length > 0 ? `${plural(wordsIn(queue.cards), 'mot')} à revoir · environ ${Math.max(1, Math.round(queue.seconds / 60))} min` : state.doses.length > 0 ? 'Rien à revoir maintenant' : 'Ils arrivent avec le jour 1'}</span>
              </span>
              {queue && queue.cards.length > 0 && <span className="qa-count qa-num" aria-hidden="true">{wordsIn(queue.cards)}</span>}
              <Icon name="chevron-right" size={18} className="text-ink-2 flex-none" />
            </Link>
            <Link href="/langues/zh/oreille" className="qa-review-row mt-3">
              <span className="qa-block-icon" aria-hidden="true"><Picto name="oreille" /></span>
              <span className="flex-1 min-w-0">
                <span className="qa-row-title block">Oreille</span>
                <span className="qa-row-meta block">{ear > 0 ? `${earShown(ear)} min cette semaine` : 'Un son, deux réponses, quelques minutes'}</span>
              </span>
              <Icon name="chevron-right" size={18} className="text-ink-2 flex-none" />
            </Link>
          </div>
          <div style={{ order: 4 }}>
            {(minutes > 0 || jouee) && <section className="lg-chiffres mt-8" aria-label="Où tu en es">
              <p className="qa-stat"><span className="qa-stat-n">{hoursText(minutes)}</span><span className="qa-stat-l">de chinois</span></p>
              {jouee && <p className="qa-stat"><span className="qa-stat-n">{scenes}</span><span className="qa-stat-l">{scenes > 1 ? 'scènes tenues' : 'scène tenue'}</span></p>}
            </section>}
            {jouee && <p className="qa-hint mt-2">Une scène est tenue quand tous ses points sont cochés, par toi ou par une personne.</p>}

            <button type="button" className="qa-review-row mt-8 w-full text-left" onClick={onReponses} data-action="reponses">
              <span className="qa-block-icon" aria-hidden="true"><Icon name="sliders" size={20} /></span>
              <span className="flex-1 min-w-0"><span className="qa-row-title block">Tes réponses</span><span className="qa-row-meta block">Prénom, départ, motif, aliment à éviter, heures</span></span>
              <Icon name="chevron-right" size={18} className="text-ink-2 flex-none" />
            </button>
          </div>
        </aside>
      </div>
    </div>
  );
}

/** The day to do: its parts, each one opened where it starts, or where it was left. */
function AFaire({ day, image, repris, jour, fiche, shorts, ciel }: { day: DayInfo; image: string | null; repris: boolean; jour: Jour | undefined; fiche: Fiche; shorts: number; ciel: readonly Point[] }) {
  const [, navigate] = useLocation();
  const place = fiche.places.get(day.id);
  const court = place?.court === true;
  const slots = useMemo(() => (jour ? slotsDe(jour, court) : []), [jour, court]);
  const parts = useMemo(() => (jour ? partiesDe(jour, court) : []), [jour, court]);
  const at = reprendre(slots, place);
  const begun = jour ? at > 0 : (place?.ms ?? 0) > 0;         // the same word on the button before the week is read
  const keep = (key: string, short: boolean): Promise<void> => {
    const next: Place = { jour: day.id, key, court: short, ts: new Date().toISOString(), ms: place?.ms ?? 0, ...(place?.parts ? { parts: place.parts } : {}) };
    return garderPlace(next);
  };
  const open = async (k: number): Promise<void> => {
    if (slots[k]) await keep(slots[k].key, court);
    navigate(href(day));
  };
  const toggle = (): void => {
    if (!jour) return;
    const other = slotsDe(jour, !court);
    void keep(other[transposer(slots, at, other)]?.key ?? '', !court);
  };
  return (
    <Nuit className="qa-hero lg-nuit qa-rise" matiere="langues" dessin={image} aria-label="Le jour" data-hero={day.id} data-court={court ? 'true' : undefined}>
      <Etapes points={ciel} nom="jour" className="lg-ciel" />
      <span className="qa-tag"><Picto name="langue" size={18} />Jour {day.n}{repris ? ', encore' : ''}</span>
      <h2 className="qa-hero-title mt-3">{day.titre}</h2>
      {repris && <p className="qa-hint mt-2">Tes mots résistent depuis trois jours. On refait ce jour, la suite se décale. Rien n'est perdu.</p>}
      <ol className="lg-parties mt-5">
        {parts.map((part) => {
          const over = partFaite(place?.parts, part.moment);
          const here = !over && (place?.parts?.[part.moment] !== undefined || (at >= part.debut && at <= part.fin && begun));
          return (
            <li key={part.moment}>
              <button type="button" className="lg-partie" data-etat={over ? 'fait' : here ? 'ici' : undefined} data-partie={part.moment} onClick={() => void open(over ? part.debut : debutDe(slots, part.moment, place?.parts))}>
                <span className="lg-partie-rond" aria-hidden="true">{over && <Icon name="check" size={15} strokeWidth={3} />}</span>
                <span className="flex-1 min-w-0">
                  <span className="qa-row-title block">{MOMENTS[part.moment]}{over && <span className="sr-only">, fait</span>}</span>
                  <span className="qa-row-meta block">{etapesDites(part.etapes)}</span>
                </span>
                <span className="qa-hint qa-num flex-none">{part.minutes} min</span>
              </button>
            </li>
          );
        })}
        {parts.length === 0 && <li className="qa-skeleton h-16" aria-hidden="true" />}
      </ol>
      <button type="button" className="qa-btn qa-btn-primary qa-btn-block mt-6" onClick={() => void open(at)} data-action="continuer">
        {begun ? 'Reprendre' : 'Commencer'}<Icon name="arrow-right" size={18} strokeWidth={2} />
      </button>
      {(shorts > 0 || court) && day.court_min < day.duree_min && (
        <button type="button" className="qa-btn qa-btn-quiet qa-btn-block mt-2" onClick={toggle} aria-pressed={court} disabled={!jour} data-action="jour-court">
          {court ? `Revenir au jour entier, ${day.duree_min} min` : `Jour court, ${day.court_min} min`}
        </button>
      )}
      {court && <p className="qa-hint text-center mt-1">Jour court. Rien ne sera à rattraper.</p>}
    </Nuit>
  );
}
