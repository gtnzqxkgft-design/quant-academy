// The parts every language screen is made of: the round button that plays, the small one in a line, the text that comes after
// the sound, what is known of its proofreading.

import { sentenceCase } from '../../ui/bits';
import { createContext, useContext, useEffect, useRef, useState, type ComponentProps, type ReactNode } from 'react';
import { createPortal } from 'react-dom';
import type { LangueInfo, Semaine, SemaineInfo } from '../../content/langues';
import { langLecture } from './donnees';
import { semainesDites } from '../../engine/langues/reunir';
import { arreter, jouer, peutRepondre, useLecture, type Pas } from '../../audio/sons';
import type { Dit } from '../../engine/langues/phrases';
import { ActionBar } from '../../ui/ActionBar';
import { longDate } from '../../ui/format';
import { Html } from '../../ui/Html';
import { inkOf } from '../library/Cover';
import '../../ui/library.css';
import { Icon } from '../../ui/icons';

type PictoName = 'jouer' | 'arret' | 'voix' | 'oreille' | 'langue' | 'lent' | 'mots';

const PICTOS: Record<PictoName, ReactNode> = {
  jouer: <path d="M8 5.2v13.6a.6.6 0 0 0 .92.5l10.6-6.8a.6.6 0 0 0 0-1L8.92 4.7A.6.6 0 0 0 8 5.2z" fill="currentColor" />,
  arret: <rect x="7" y="7" width="10" height="10" rx="1.8" fill="currentColor" />,
  voix: <><path d="M4 11.5C4 7.4 7.6 4.5 12 4.5s8 2.9 8 7-3.6 7-8 7c-.9 0-1.8-.1-2.6-.4L5.2 20l.9-3.4A6.7 6.7 0 0 1 4 11.5z" /><path d="M8.7 11.5h.1M12 11.5h.1M15.3 11.5h.1" strokeWidth={2.4} /></>,
  oreille: <><path d="M7 9.2a5 5 0 0 1 10 0c0 3.6-3.4 4.3-3.4 7.3a3 3 0 0 1-5.4 1.8" /><path d="M9.8 9.6a2.3 2.3 0 0 1 4.5-.3c.1 1.5-1.6 2-1.6 3.5" /></>,
  langue: <><path d="M4 6.5h9M8.5 4v2.5M11.2 6.5c-.6 3.7-3.2 6.6-6.7 8" /><path d="M6 9.5c1.1 2.2 3 4 5.4 5" /><path d="M11.5 20l4.2-10 4.3 10M13 16.6h5.5" /></>,
  lent: <><circle cx="12" cy="13" r="7.5" /><path d="M12 13V8.8M9.5 3h5" /></>,
  mots: <><rect x="3.8" y="7.5" width="13" height="11.5" rx="2.2" /><path d="M8 4.8h10a2.2 2.2 0 0 1 2.2 2.2v8" /><path d="M7.5 13.2h5.6" /></>,
};

export function Picto({ name, size = 20, className }: { name: PictoName; size?: number; className?: string }) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.75} strokeLinecap="round"
      strokeLinejoin="round" aria-hidden="true" focusable="false" className={className}>{PICTOS[name]}</svg>
  );
}

/** Keys of a screen without a field: the space bar plays, the digits answer. A focused button keeps its own space bar. */
export function useTouches(on: (key: string) => boolean): void {
  const ref = useRef(on);
  ref.current = on;
  useEffect(() => {
    const down = (event: KeyboardEvent) => {
      const tag = (event.target as HTMLElement | null)?.tagName ?? '';
      if (event.defaultPrevented || event.ctrlKey || event.metaKey || event.altKey || event.repeat || /^(INPUT|TEXTAREA|SELECT)$/.test(tag)) return;
      if (event.key === ' ' && /^(BUTTON|A|SUMMARY)$/.test(tag)) return;
      if (ref.current(event.key)) event.preventDefault();
    };
    window.addEventListener('keydown', down);
    return () => window.removeEventListener('keydown', down);
  }, []);
}

const Barres = () => <span className="lg-barres" aria-hidden="true"><i /><i /><i /><i /></span>;

/** The big round button: what it does is written under it. `voix`: it is the student's turn to speak. */
export function Rond({ etat, label, onClick, disabled = false, action }:
  { etat: 'repos' | 'son' | 'voix'; label: string; onClick: () => void; disabled?: boolean; action?: string }) {
  return (
    <button type="button" className="lg-rond" data-etat={etat} onClick={onClick} disabled={disabled} data-action={action}>
      <span className="lg-rond-disque" aria-hidden="true">
        {etat === 'son' ? <Barres /> : <Picto name={etat === 'voix' ? 'voix' : 'jouer'} size={etat === 'voix' ? 44 : 42} />}
      </span>
      <span className="lg-rond-mot">{label}</span>
    </button>
  );
}

/** Why nothing was heard: the browser wants a touch first, or the sound cannot be read. */
export function Panne() {
  const { panne, bloque } = useLecture();
  if (!panne && !bloque) return null;
  return (
    <p className="qa-hint text-center mt-3" role="status">
      {bloque ? 'Touche le bouton pour lancer le son.' : 'Ce son ne se lit pas sur cet appareil. Tu peux continuer sans lui.'}
    </p>
  );
}

/** One sound, or two one after the other with a breath between them. */
export const enSuite = (sons: readonly string[]): Pas[] => sons.flatMap((son, k): Pas[] => (k === 0 ? [{ son }] : [{ silence: 500 }, { son }]));

/** The big button of one sound, and « Plus lentement » under it: slower by a quarter, at the same pitch. */
export function GrosSon({ sons, piste, pret, entendu, onEntendu }:
  { sons: readonly string[]; piste: string; pret: boolean; entendu: boolean; onEntendu?: () => void }) {
  const lecture = useLecture();
  const on = lecture.piste === piste;
  const play = (lent: boolean): void => { void jouer(piste, enSuite(sons), lent).then((done) => { if (peutRepondre(done)) onEntendu?.(); }); };
  useTouches((key) => {
    if (key !== ' ' || !pret) return false;
    play(false);
    return true;
  });
  return (
    <div className="lg-son">
      <Rond etat={on ? 'son' : 'repos'} label={on ? (sons.length > 1 ? (lecture.pas < 2 ? 'Le premier' : 'Le second') : 'Écoute') : entendu ? 'Réécouter' : 'Écouter'} disabled={!pret} onClick={() => play(false)} action="ecouter" />
      <button type="button" className="lg-lent" disabled={!pret} onClick={() => play(true)} data-action="lentement" aria-pressed={on && lecture.lent}>
        <Picto name="lent" size={17} />Plus lentement
      </button>
      <Panne />
    </div>
  );
}

/** The name under which a small button plays: a card that plays it by itself lights that button. */
export const pisteDe = (dit: { son: string | null; fr: string }): string => `petit:${dit.son}:${dit.fr}`;

/** A sound in a line of text. */
export function PetitSon({ dit, pret, onEntendu, lent = false }: { dit: { son: string | null; fr: string }; pret: boolean; onEntendu?: () => void; lent?: boolean }) {
  const lecture = useLecture();
  if (dit.son === null) return null;
  const piste = pisteDe(dit);
  const on = lecture.piste === piste;
  return (
    <button type="button" className="lg-petit" data-etat={on ? 'son' : 'repos'} disabled={!pret} aria-label={dit.fr === '' ? 'Écouter' : `Écouter\u202f: ${dit.fr}`} data-action="petit-son"
      onClick={() => { if (on) arreter(); else void jouer(piste, [{ son: dit.son! }], lent).then((done) => { if (peutRepondre(done)) onEntendu?.(); }); }}>
      {on ? <Barres /> : <Picto name="jouer" size={20} />}
    </button>
  );
}

/** What was heard, once the answer is given: it takes the place of the big button, with its text beside it. */
export function Entendu({ dit, langue, pret, sens = true }: { dit: Dit; langue: LangueInfo; pret: boolean; sens?: boolean }) {
  const lecture = useLecture();
  const son = dit.son;
  const piste = `lent:${dit.cle}`;
  return (
    <div className="lg-entendu" data-long={(dit.pinyin || dit.chinois).length > 14 ? 'true' : undefined}>
      <PetitSon dit={dit} pret={pret} />
      <Texte dit={dit} langue={langue} ouvert taille="petit" sens={sens} />
      {son !== null && (
        <button type="button" className="lg-petit" data-etat={lecture.piste === piste ? 'son' : 'calme'} disabled={!pret} aria-label={dit.fr === '' ? 'Plus lentement' : `Plus lentement\u202f: ${dit.fr}`}
          onClick={() => void jouer(piste, [{ son }], true)}><Picto name="lent" size={19} /></button>
      )}
    </div>
  );
}

/** The text of a sound, once it was heard: the meaning, the pinyin, then the characters. */
export function Texte({ dit, langue, ouvert, taille = 'moyen', sens = true }:
  { dit: Dit; langue: LangueInfo; ouvert: boolean; taille?: 'petit' | 'moyen' | 'grand'; sens?: boolean }) {
  return (
    <div className="lg-texte" data-taille={taille} data-ouvert={ouvert ? 'true' : 'false'}>
      {sens && dit.fr !== '' && <p className="lg-fr">{dit.fr}</p>}
      {ouvert ? (
        <>
          <div className="lg-ecrit">
            {dit.pinyin !== '' && <p className="lg-pinyin" lang={langLecture(langue)}>{dit.pinyin}</p>}
            <p className={dit.pinyin === '' ? 'lg-pinyin' : 'lg-han'} lang={langue.lang} dir="auto">{dit.chinois}</p>
          </div>
          {dit.extrait && <p className="qa-hint">Dit dans une phrase.</p>}
          {dit.nom !== null && <p className="qa-hint">Dans le son, le nom est {dit.nom}.</p>}
          {dit.modele !== null && <p className="qa-hint">Le son garde la phrase modèle{'\u202f'}: «{'\u00a0'}{dit.modele}{'\u00a0'}».</p>}
        </>
      ) : <p className="lg-attente">Le texte vient après l'écoute.</p>}
    </div>
  );
}

/** What is known of these sentences: proofread by a person, and said by a person or not. */
export function Relecture({ dits, week }: { dits: readonly Dit[]; week: Semaine }) {
  const shown = dits.filter((dit) => dit.son !== null || dit.chinois !== '');
  if (shown.length === 0) return null;
  const dates = shown.map((dit) => dit.relue_le);
  const [several, last] = [shown.length > 1, [...dates].sort().at(-1)];
  const read = dates.every((date) => date !== null) && last
    ? `${several ? 'Relues' : 'Relue'} le ${longDate(new Date(`${last}T12:00:00`)).replace(/^\S+ /, '')} par une personne ${week.lang.startsWith('zh') ? 'de langue chinoise' : 'dont c\'est la langue'}.`
    : `${dates.some((date) => date !== null) ? 'En partie pas encore relues' : several ? 'Pas encore relues' : 'Pas encore relue'} par une personne.`;
  const machine = shown.some((dit) => dit.son !== null && week.sons.table[dit.son]?.voix === 'synthese');
  return <p className="lg-relecture">{read}{machine ? ' Voix de synthèse.' : ''}</p>;
}

/** The frame of a card, as in the lessons. One card is the whole screen: its title is the one of the page. */
export function Cadre({ tag, picto, titre, corps, carte, kind, children }:
  { tag: string; picto: PictoName | 'text' | 'eye' | 'rewind' | 'check'; titre?: string | null; corps?: string | null; carte?: string; kind: string; children?: ReactNode }) {
  return (
    <article className="qa-card qa-enter" data-kind={kind} data-card={carte}>
      <div className="qa-tete-carte lg-tete" style={inkOf('langues')}><span className="qa-tag">{picto in PICTOS ? <Picto name={picto as PictoName} size={18} /> : <Icon name={picto as 'text'} size={17} strokeWidth={2} />}{sentenceCase(tag)}</span></div>
      {titre && <Html as="h1" html={titre} className="qa-card-title" />}
      {corps && <Html html={corps} className="qa-prose qa-card-body" />}
      {children}
    </article>
  );
}

const PlaceBarre = createContext<HTMLElement | null>(null);

/** The column of a card, with the place of its main button under it, at the bottom of the screen on a phone. */
export function Colonne({ children }: { children: ReactNode }) {
  const [place, setPlace] = useState<HTMLElement | null>(null);
  return (
    <div className="qa-stage">
      <PlaceBarre.Provider value={place}>{children}</PlaceBarre.Provider>
      <div className="lg-barre" ref={setPlace} />
    </div>
  );
}

/** The main button, asked from inside a card, put under it. */
export function Barre(props: ComponentProps<typeof ActionBar>) {
  const place = useContext(PlaceBarre);
  return place === null ? null : createPortal(<ActionBar {...props} />, place);
}

/** Time left to repeat what was just heard. */
export const laisser = (ms: number): number => Math.round(Math.max(1_300, ms * 1.4 + 800));
export type { Pas };

/** The weeks that are not on this device: what they hold waits, the rest goes on. */
export function Manquantes({ semaines, quoi, retry }: { semaines: readonly SemaineInfo[]; quoi: 'mots' | 'paires'; retry: () => void }) {
  if (semaines.length === 0) return null;
  return (
    <div className="qa-notice-neutral qa-notice-row mb-4" role="status" data-manquantes={semaines.map((one) => one.id).join(' ')}>
      <span className="flex-1">Les {quoi} {semainesDites(semaines)} ne sont pas sur cet appareil{'\u202f'}: {quoi === 'mots' ? 'ils' : 'elles'} attendent.</span>
      <button type="button" className="qa-btn qa-btn-secondary qa-btn-small" onClick={retry}>Réessayer</button>
    </div>
  );
}

const ETRANGER = /([\u0600-\u06ff]+(?: [\u0600-\u06ff]+)*|[\u0400-\u04ff\u0301]+(?: [\u0400-\u04ff\u0301]+)*|[\u3040-\u30ff\u3400-\u9fff]+)/;

/** A French sentence of the app that quotes another writing: the quoted part says its language. */
export const Ecrit = ({ texte, lang }: { texte: string; lang: string }) => (
  <>{texte.split(ETRANGER).map((part, k) => (k % 2 === 1 ? <bdi key={k} lang={lang}>{part}</bdi> : part))}</>
);
