// A question by ear: the sound first, then a touch on the answer. The verdict comes at once, with the sound to hear again; the
// pinyin and the characters come only then. An answer that is itself a sound is played by its touch, and chosen by the button.

import { useEffect, useMemo, useRef, useState, type ReactNode } from 'react';
import type { LangQuestion, LangueInfo, Semaine } from '../../content/langues';
import { langLecture } from './donnees';
import { displayOrder } from '../../engine/grading';
import { dejaDit, element, type Moi } from '../../engine/langues/phrases';
import { jouer, peutPartirSeul, peutRepondre, useLecture } from '../../audio/sons';
import { Sheet } from '../../ui/ActionBar';
import { Html } from '../../ui/Html';
import { Icon } from '../../ui/icons';
import { Barre, enSuite, Entendu, GrosSon, Picto, Relecture, useTouches } from './pieces';

export interface Monde { week: Semaine; langue: LangueInfo; moi: Moi; pret: boolean }      // pret: the sounds can be played

/** A sound that starts by itself when its card comes, once the student has played one. */
export function useDepart(piste: string, sons: readonly string[], pret: boolean, onEntendu: () => void): void {
  const then = useRef(onEntendu);
  then.current = onEntendu;
  const list = sons.join(' ');
  useEffect(() => {
    if (list === '' || !pret || !peutPartirSeul()) return undefined;
    const timer = window.setTimeout(() => { void jouer(piste, enSuite(list.split(' '))).then((done) => { if (peutRepondre(done)) then.current(); }); }, 350);
    return () => window.clearTimeout(timer);
  }, [piste, list, pret]);
}

export function Question({ question, monde, essais, devine = false, apres, corps, onFin, suite = 'Continuer' }: {
  question: LangQuestion; monde: Monde; essais: 1 | 2; devine?: boolean;      // devine: a guess, neither right nor wrong
  corps?: string;                                                             // what the card says above the question
  apres?: string; onFin: (premier: boolean) => void; suite?: string;
}) {
  const { week, langue, moi, pret } = monde;
  const part = question.parts[0]!;
  // Two sounds to tell apart: « Le premier » stays above « Le second ».
  const order = useMemo(() => (question.sons.length === 2 && part.choix.length === 2 ? part.choix.map((_, k) => k) : displayOrder(part, question.id + part.id)), [question, part]);
  const [picked, setPicked] = useState<number[]>([]);                 // the answers given, in the order given
  const [held, setHeld] = useState<number | null>(null);              // an answer that is a sound, played and not yet given
  const [heard, setHeard] = useState(false);
  const lecture = useLecture();
  const piste = `question:${question.id}`;
  const sounds = part.choix.some((choice) => choice.son !== undefined);
  const right = picked.some((k) => part.choix[k]!.correct);
  const over = right || picked.length >= essais;
  const last = picked.at(-1);
  // Nothing to guess before the sound (the last one) is heard; without the sounds, the question can still be answered.
  const closed = over || (pret && question.sons.length > 0 && !heard && !(lecture.piste === piste && lecture.pas >= 2 * (question.sons.length - 1)));
  useDepart(piste, question.sons, pret, () => setHeard(true));

  const give = (k: number): void => {
    if (closed || picked.includes(k)) return;
    setHeld(null);
    setHeard(true);
    setPicked((was) => [...was, k]);
  };
  const touch = (k: number): void => {
    const son = part.choix[k]!.son;
    if (son === undefined) give(k);
    else {
      if (pret) void jouer(`${piste}:${k}`, [{ son }]);
      if (!over && !picked.includes(k)) {
        setHeard(true);                      // the answers were open: they stay so when the question is cut short
        setHeld(k);
      }
    }
  };
  useTouches((key) => {
    const k = order[Number(key) - 1];
    if (!/^[1-9]$/.test(key) || k === undefined || closed) return false;
    touch(k);
    return true;
  });

  const texts = over ? [...new Set(question.sons)].flatMap((key) => element(week, key, moi) ?? []) : [];
  // On a phone, or in a low window, the sheet covers the bottom of the card: what was heard goes to the top of the screen, its answers under it.
  const revele = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (!over || revele.current === null || (window.innerWidth >= 768 && window.innerHeight >= 900)) return;
    revele.current.scrollIntoView({ block: 'start', behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  }, [over]);

  const good = part.choix.findIndex((choice) => choice.correct);
  const back = last === undefined ? null : part.choix[last]!.retour_html;
  let sheet: ReactNode = null;
  if (over) {
    const tone = right ? 'ok' as const : devine ? 'neutral' as const : 'retry' as const;
    const verdict = right ? (devine ? 'C\'est ça.' : picked.length > 1 ? 'Juste, au deuxième essai.' : 'Juste.') : devine ? 'C\'était l\'autre réponse.' : 'Pas cette fois.';
    sheet = (
      <Sheet tone={tone} verdict={devine && !right && part.choix.length > 2 ? 'C\'était une autre réponse.' : verdict}>
        {!right && back && <Html html={back} />}
        <Html html={question.solution_html ?? question.solution_md} />
      </Sheet>
    );
  } else if (last !== undefined) {
    sheet = <Sheet tone="retry" verdict="Pas celle-là. Réécoute.">{back ? <Html html={back} /> : question.indices_html?.[0] ? <Html html={question.indices_html[0]} /> : null}</Sheet>;
  }

  return (
    <>
      {!dejaDit(corps, question.enonce_md) && <Html html={question.enonce_html ?? question.enonce_md} className="qa-prose lg-enonce" />}
      {texts.length > 0 && <div className="lg-revele qa-rise" ref={revele}>{texts.map((dit) => <Entendu key={dit.cle} dit={dit} langue={langue} pret={pret} />)}</div>}
      {texts.length === 0 && question.sons.length > 0 && <GrosSon sons={question.sons} piste={piste} pret={pret} entendu={heard} onEntendu={() => setHeard(true)} />}
      <div className="qa-choices mt-5" role="group" aria-label="Réponses">
        {order.map((k, place) => {
          const choice = part.choix[k]!;
          const said = picked.includes(k);
          const status = over && k === good ? 'correct' : said ? 'wrong' : undefined;
          const playing = lecture.piste === `${piste}:${k}`;
          const text = over && choice.son !== undefined ? element(week, choice.son, moi) : null;
          return (
            <button key={k} type="button" className="qa-choice" data-state={status} data-choix={k} aria-pressed={sounds && !over ? held === k : undefined}
              data-held={held === k && !over ? 'true' : undefined}
              disabled={choice.son === undefined ? closed || said : (closed && !over) || !pret} onClick={() => touch(k)}>
              <span className="qa-choice-key" aria-hidden="true">{choice.son !== undefined ? <Picto name={playing ? 'arret' : 'jouer'} size={15} /> : place + 1}</span>
              <span className="qa-choice-text">
                {text === null ? <Html as="span" html={choice.texte_html ?? choice.texte_md} />
                  : <>{text.pinyin !== '' && <span lang={langLecture(langue)}>{text.pinyin}</span>} <span className={text.pinyin === '' ? undefined : 'lg-han-court'} lang={langue.lang} dir="auto">{text.chinois}</span>{text.fr !== '' && <span className="qa-hint block">{text.fr}</span>}</>}
              </span>
              {status !== undefined && (
                <span className="qa-choice-verdict"><Icon name={status === 'correct' ? 'check' : 'cross'} size={16} strokeWidth={2.5} />{status === 'correct' ? 'Juste' : 'Non'}</span>
              )}
            </button>
          );
        })}
      </div>
      {!over && (closed ? <p className="qa-hint mt-3 text-center">Écoute d'abord, réponds ensuite.</p>
        : sounds && held === null && <p className="qa-hint mt-3 text-center">Touche une réponse pour l'entendre.</p>)}
      {texts.length > 0 && <Relecture dits={texts} week={week} />}
      {over && apres && <div className="qa-after qa-rise"><Html html={apres} className="qa-prose" /></div>}
      {over ? <Barre key="fin" sheet={sheet} primary={{ label: suite, onClick: () => onFin(right && picked.length === 1), arrow: true, settle: true }} />
        : sounds && held !== null ? <Barre key="choix" sheet={sheet} primary={{ label: 'Choisir ce son', onClick: () => give(held) }} />
        : sheet && <div className="lg-verdict">{sheet}</div>}
    </>
  );
}
