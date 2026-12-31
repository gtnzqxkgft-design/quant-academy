// The words due, one by one, both ways: heard, its meaning is chosen among three; read, it is said, then compared with the model.
// Each answer is one event (word_reviewed) with its FSRS note. A word missed comes back once before the end, without a note.

import { useEffect, useMemo, useRef, useState } from 'react';
import type { Mot } from '../../content/langues';
import { arreter, jouer } from '../../audio/sons';
import { duMot } from '../../engine/langues/phrases';
import type { Grade } from '../../engine/review/rating';
import { append } from '../../store/events';
import { meanings, wordReviewed, type WordCard } from '../../store/langues';
import { Sheet } from '../../ui/ActionBar';
import { Vignette } from '../../ui/Dessin';
import { Icon } from '../../ui/icons';
import { useDepart, type Monde } from './Question';
import { Barre, Cadre, Entendu, GrosSon, pisteDe, useTouches } from './pieces';

const MOT_MAX = 60_000;                      // a word left alone longer than this counts no more

interface Tour { card: WordCard; encore: boolean }

function Entendre({ mot, monde, connus, seed, encore, onNote }:
  { mot: Mot; monde: Monde; connus: readonly Mot[]; seed: string; encore: boolean; onNote: (note: Grade) => void }) {
  const { week, langue, pret } = monde;
  const heard = week.sons.table[mot.son]?.chinois ?? '';
  const options = useMemo(() => meanings(mot, connus, week.mots, heard, seed), [mot, connus, week, heard, seed]);
  const [picked, setPicked] = useState<string[]>([]);
  const [listened, setListened] = useState(false);
  const piste = `mot:${mot.cle}:${encore}`;
  const right = picked.includes(mot.cle);
  const over = right || picked.length >= 2;
  const note: Grade = !right ? 'again' : picked.length === 1 ? 'good' : 'hard';
  useDepart(piste, [mot.son], pret, () => setListened(true));
  const give = (one: Mot | undefined): boolean => {
    if (!one || over || picked.includes(one.cle)) return false;
    setPicked([...picked, one.cle]);
    return true;
  };
  useTouches((key) => /^[1-3]$/.test(key) && give(options[Number(key) - 1]));
  return (
    <Cadre tag={encore ? 'Encore une fois' : 'Tu l\'entends'} picto="oreille" kind="mot-1" carte={mot.cle}
      titre={mot.son_de === 'phrase' ? 'Un de ces mots est dans la phrase. Lequel\u202f?' : 'Que veut dire ce mot\u202f?'}>
      {over ? <div className="lg-revele qa-rise">{mot.dessin && <Vignette svg={mot.dessin} className="lg-image" data-grande="" />}<Entendu dit={duMot(mot)} langue={langue} pret={pret} /></div>
        : <GrosSon sons={[mot.son]} piste={piste} pret={pret} entendu={listened} onEntendu={() => setListened(true)} />}
      <div className="qa-choices mt-5" role="group" aria-label="Réponses">
        {options.map((one, k) => {
          const status = over && one.cle === mot.cle ? 'correct' : picked.includes(one.cle) ? 'wrong' : undefined;
          return (
            <button key={one.cle} type="button" className="qa-choice" data-state={status} data-mot={one.cle} disabled={over || picked.includes(one.cle)} onClick={() => give(one)}>
              <span className="qa-choice-key" aria-hidden="true">{k + 1}</span>
              <span className="qa-choice-text">{one.fr_md}</span>
              {status && <span className="qa-choice-verdict"><Icon name={status === 'correct' ? 'check' : 'cross'} size={16} strokeWidth={2.5} />{status === 'correct' ? 'Juste' : 'Non'}</span>}
            </button>
          );
        })}
      </div>
      {!over && picked.length === 1 && <p className="qa-hint mt-3 text-center" role="status">Pas celui-là. Réécoute, il reste un essai.</p>}
      {over && (
        <Barre key="fin" sheet={<Sheet tone={right ? 'ok' : 'retry'} verdict={right ? (picked.length > 1 ? 'Juste, au deuxième essai.' : 'Juste.') : encore ? 'Pas encore. Il revient demain.' : 'Pas cette fois. Il revient tout à l\'heure.'} />}
          primary={{ label: 'Continuer', onClick: () => onNote(note), arrow: true, settle: true }} />
      )}
    </Cadre>
  );
}

const NOTES: { note: Grade; label: string; touche: string }[] = [
  { note: 'good', label: 'Dit sans aide', touche: '1' }, { note: 'hard', label: 'Dit en hésitant', touche: '2' }, { note: 'again', label: 'Pas trouvé', touche: '3' },
];

function DireMot({ mot, monde, encore, onNote }: { mot: Mot; monde: Monde; encore: boolean; onNote: (note: Grade) => void }) {
  const { langue, pret } = monde;
  const [said, setSaid] = useState(false);
  const play = (): void => { if (pret) void jouer(pisteDe(duMot(mot)), [{ son: mot.son }]); };
  const show = (): void => {
    setSaid(true);
    play();
  };
  useTouches((key) => {
    if (said && key === ' ') {
      play();
      return true;
    }
    const found = NOTES.find((one) => one.touche === key);
    if (!said || !found) return false;
    onNote(found.note);
    return true;
  });
  return (
    <Cadre tag={encore ? 'Encore une fois' : 'Tu le dis'} picto="voix" kind="mot-2" carte={mot.cle} titre="Dis-le à voix haute">
      {mot.dessin && <Vignette svg={mot.dessin} className="lg-image" data-grande="" />}
      <p className="lg-a-dire">{mot.fr_md}</p>
      {said ? (
        <>
          <div className="lg-revele"><Entendu dit={duMot(mot)} langue={langue} pret={pret} sens={false} /></div>
          <div className="lg-notes" role="group" aria-label="Comment l'as-tu dit ?">
            {NOTES.map(({ note, label }) => <button key={note} type="button" className="qa-btn qa-btn-secondary" data-note={note} onClick={() => onNote(note)}>{label}</button>)}
          </div>
        </>
      ) : (
        <>
          <p className="qa-hint text-center">Dis le mot avant d'écouter le modèle.</p>
          <Barre key="dit" primary={{ label: 'Je l\'ai dit, écouter le modèle', onClick: show }} />
        </>
      )}
    </Cadre>
  );
}

/** Everything due, to the end. The queue is the one of the start: what is answered here does not move it. */
export function Revision({ queue, connus, monde, onRang, onFin }: {
  queue: readonly WordCard[]; connus: readonly Mot[]; monde: Monde; onRang?: (part: number) => void; onFin: (trouves: number, faits: number) => void;
}) {
  const [tours, setTours] = useState<Tour[]>(() => queue.map((card) => ({ card, encore: false })));
  const [at, setAt] = useState(0);
  const found = useRef(0);
  const since = useRef(performance.now());
  const tour = tours[at];
  useEffect(() => { since.current = performance.now(); }, [at]);
  if (!tour) return null;
  const { card, encore } = tour;
  const note = (grade: Grade): void => {
    arreter();
    if (!encore) {
      void append(wordReviewed({ item: card.mot.cle, sens: card.sens, note: grade, duree_ms: Math.round(Math.min(MOT_MAX, performance.now() - since.current)) }));
      if (grade !== 'again') found.current += 1;
    }
    const next = !encore && grade === 'again' ? [...tours, { card, encore: true }] : tours;
    setTours(next);
    onRang?.((at + 1) / next.length);
    if (at + 1 < next.length) setAt(at + 1);
    else onFin(found.current, queue.length);
  };
  return (
    <div key={at} data-mots={tours.length - at} data-rang={at}>
      <p className="qa-hint qa-num lg-reste">{at + 1} sur {tours.length}</p>
      {card.sens === 1 ? <Entendre mot={card.mot} monde={monde} connus={connus} seed={`${card.mot.cle}${card.reviews}${encore}`} encore={encore} onNote={note} />
        : <DireMot mot={card.mot} monde={monde} encore={encore} onNote={note} />}
    </div>
  );
}
