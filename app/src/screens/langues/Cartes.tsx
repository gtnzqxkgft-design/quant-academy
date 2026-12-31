// One card of a language day (docs/quant_academy/LANGUES.md): which screen it gets, and what is written when it is over.
// Never a card_answered: these cards are no notion, and count in no chapter.

import { useMemo, useRef, useState } from 'react';
import type { CarteLangue } from '../../content/langues';
import { arreter } from '../../audio/sons';
import { element } from '../../engine/langues/phrases';
import { tiragePrix } from '../../engine/langues/prix';
import { tirageDe } from '../../engine/langues/tirage';
import { append } from '../../store/events';
import { listenAnswered } from '../../store/langues';
import { CODE } from './donnees';
import { plural } from '../../ui/format';
import { Vignette } from '../../ui/Dessin';
import { Question, type Monde } from './Question';
import { Barre, Cadre, PetitSon, Relecture, Texte } from './pieces';
import { bilanText, Serie, type Bilan } from './Serie';
import { BilanPrix, SeriePrix } from './SeriePrix';
import { Dialogue, Dire, Repeter } from './Voix';

type Carte<K extends CarteLangue['kind']> = Extract<CarteLangue, { kind: K }>;

/** Something explained, with its words or its sentences: each one is heard, then read. */
function Explication({ carte, monde, onNext }: { carte: Carte<'carte'>; monde: Monde; onNext: () => void }) {
  const { week, langue, moi, pret } = monde;
  const dits = useMemo(() => (carte.elements ?? []).flatMap((key) => element(week, key, moi) ?? []), [carte, week, moi]);
  const [heard, setHeard] = useState<ReadonlySet<string>>(new Set());
  const left = dits.filter((dit) => dit.son !== null && !heard.has(dit.cle)).length;
  return (
    <>
      {dits.length > 0 && (
        <ul className="lg-elements">
          {dits.map((dit) => {
            const open = heard.has(dit.cle) || dit.son === null || !pret;
            return (
              <li key={dit.cle}>
                {dit.dessin && <Vignette svg={dit.dessin} className="lg-image" />}
                <PetitSon dit={dit} pret={pret} onEntendu={() => setHeard((was) => new Set(was).add(dit.cle))} />
                <Texte dit={dit} langue={langue} ouvert={open} taille="petit" />
              </li>
            );
          })}
        </ul>
      )}
      {left < dits.length && <Relecture dits={dits} week={week} />}
      <Barre primary={{ label: left > 0 && pret ? 'Continuer sans tout écouter' : 'Continuer', onClick: () => { arreter(); onNext(); }, arrow: true }} />
    </>
  );
}

function Ecouter({ carte, monde, onNext }: { carte: Carte<'ecouter'>; monde: Monde; onNext: () => void }) {
  const { week, pret } = monde;
  const [seed] = useState(() => `${carte.id}${Date.now()}`);
  const [bilan, setBilan] = useState<Bilan | null>(null);
  const prix = carte.serie?.type === 'prix' ? carte.serie : null;
  const items = useMemo(() => (carte.serie && carte.serie.type !== 'prix' ? tirageDe(carte.serie, week.paires, seed) : []), [carte, week, seed]);
  const aDire = useMemo(() => (prix ? tiragePrix((week.prix ?? []).filter((one) => prix.prix.includes(one.valeur)), prix.ecoutes, seed) : []), [prix, week, seed]);
  const end = useRef((result: Bilan) => {
    // Prices keep one name of series, and their missed ones a key of their own (store/langues.ts).
    if (result.ecoutes > 0) void append(listenAnswered({ serie: prix ? `${CODE}.prix` : carte.id, ecoutes: result.ecoutes, reussites: result.reussites, paires_ratees: prix ? [] : result.ratees, ...(prix ? { prix_rates: result.ratees } : {}), duree_ms: result.ms }));
    setBilan(result);
  });
  if (carte.ref) {
    const question = week.questions[carte.ref];
    if (question) return <Question question={question} monde={monde} essais={2} corps={carte.body_md} apres={carte.apres_html ?? carte.apres_md} onFin={onNext} />;
  }
  if (bilan !== null || !pret || items.length + aDire.length === 0) {
    return (
      <>
        {prix && bilan !== null ? <BilanPrix bilan={bilan} monde={monde} /> : <p className="lg-bilan" role="status">{bilan === null ? 'Cette série demande le son.' : bilanText(bilan)}</p>}
        {bilan !== null && bilan.ratees.length > 0 && !monde.langue.fiche && <p className="qa-hint text-center">{prix ? 'Les prix ratés reviennent dans l\'écran Oreille.' : 'Les sons ratés reviennent dans l\'écran Oreille.'}</p>}
        <Barre key="fin" primary={{ label: 'Continuer', onClick: onNext, arrow: true, settle: true }} />
      </>
    );
  }
  if (prix) return <SeriePrix monde={monde} ecoutes={aDire} onFin={end.current} />;
  return <Serie monde={monde} ecoutes={items} onFin={end.current} />;
}

/** The questions of the day again, one after the other. */
function Recap({ carte, monde, onNext }: { carte: Carte<'recap'>; monde: Monde; onNext: () => void }) {
  const questions = carte.refs.flatMap((ref) => monde.week.questions[ref] ?? []);
  const [at, setAt] = useState(0);
  const [right, setRight] = useState(0);
  const question = questions[at];
  if (!question) {
    return (
      <>
        <p className="lg-bilan" role="status">{right} sur {plural(questions.length, 'question')} du premier coup.</p>
        <Barre key="fin" primary={{ label: 'Continuer', onClick: onNext, arrow: true, settle: true }} />
      </>
    );
  }
  return (
    <div key={question.id}>
      {questions.length > 1 && <p className="qa-hint qa-num mt-3">{at + 1} sur {questions.length}</p>}
      <Question question={question} monde={monde} essais={2} onFin={(first) => {
        if (first) setRight(right + 1);
        if (questions.length === 1) onNext();
        else setAt(at + 1);
      }} />
    </div>
  );
}

const PICTO = { carte: 'text', ecouter: 'oreille', predire: 'eye', repeter: 'voix', dialogue: 'voix', dire: 'voix', recap: 'rewind' } as const;

export function Carte({ carte, monde, onNext }: { carte: CarteLangue; monde: Monde; onNext: () => void }) {
  const question = carte.kind === 'predire' ? monde.week.questions[carte.ref] : undefined;
  return (
    <Cadre tag={carte.label} picto={PICTO[carte.kind]} titre={carte.titre_html ?? carte.titre_md} corps={carte.body_html ?? carte.body_md} carte={carte.id} kind={carte.kind}>
      {carte.kind === 'carte' && <Explication carte={carte} monde={monde} onNext={onNext} />}
      {carte.kind === 'ecouter' && <Ecouter carte={carte} monde={monde} onNext={onNext} />}
      {carte.kind === 'predire' && (question
        ? <Question question={question} monde={monde} essais={1} devine corps={carte.body_md} apres={carte.apres_html ?? carte.apres_md} onFin={onNext} />
        : <Barre primary={{ label: 'Continuer', onClick: onNext, arrow: true }} />)}
      {carte.kind === 'repeter' && <Repeter carte={carte} monde={monde} onNext={onNext} />}
      {carte.kind === 'dialogue' && <Dialogue carte={carte} monde={monde} onNext={onNext} />}
      {carte.kind === 'dire' && <Dire carte={carte} monde={monde} onNext={onNext} />}
      {carte.kind === 'recap' && <Recap carte={carte} monde={monde} onNext={onNext} />}
    </Cadre>
  );
}
