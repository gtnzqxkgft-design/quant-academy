// The cards where the student speaks: repeat a sentence block by block, hold a dialogue, say it alone in the recorder of the phone.
// The app plays, then leaves a silence; it listens to nothing and judges nothing. What is ticked is said by the student.

import { useEffect, useMemo, useRef, useState } from 'react';
import type { CarteLangue, Dialogue as Dialogues, PasseMode, Replique } from '../../content/langues';
import { langLecture } from './donnees';
import { arreter, duree, jouer, peutRepondre, useLecture } from '../../audio/sons';
import { dire, element, type Dit } from '../../engine/langues/phrases';
import { append } from '../../store/events';
import { sceneChecked, type Par } from '../../store/langues';
import { Html } from '../../ui/Html';
import { Icon } from '../../ui/icons';
import '../../ui/works.css';
import type { Monde } from './Question';
import { Barre, laisser, Panne, PetitSon, Picto, Relecture, Rond, Texte, useTouches, type Pas } from './pieces';

type Carte<K extends CarteLangue['kind']> = Extract<CarteLangue, { kind: K }>;

function Lenteur({ lent, onChange, disabled }: { lent: boolean; onChange: (lent: boolean) => void; disabled: boolean }) {
  return (
    <button type="button" className="lg-lent" aria-pressed={lent} disabled={disabled} onClick={() => onChange(!lent)} data-action="lentement">
      <Picto name="lent" size={17} />Plus lentement
    </button>
  );
}

const Points = ({ n, faits }: { n: number; faits: number }) => (
  <p className="lg-points"><span className="sr-only">{faits} sur {n}</span>{Array.from({ length: n }, (_, k) => <i key={k} data-fait={k < faits ? 'true' : undefined} aria-hidden="true" />)}</p>
);

/** « Répète »: the model, then the same time and a little more to say it, as many times as the card says. */
export function Repeter({ carte, monde, onNext }: { carte: Carte<'repeter'>; monde: Monde; onNext: () => void }) {
  const { week, langue, moi, pret } = monde;
  const dits = useMemo(() => carte.elements.flatMap((key) => element(week, key, moi) ?? []), [carte, week, moi]);
  const [at, setAt] = useState(0);
  const [done, setDone] = useState(0);       // times said since this block is on screen
  const [lent, setLent] = useState(false);
  const lecture = useLecture();
  const dit = dits[at];
  const piste = `repeter:${carte.id}:${at}`;
  const on = lecture.piste === piste;
  const times = Math.min(carte.fois, done + (on ? Math.floor(lecture.pas / 2) : 0));
  const run = (): void => {
    if (!dit?.son || !pret) return;
    if (on) {
      setDone(times);
      arreter();
      return;
    }
    const left = done >= carte.fois ? 1 : carte.fois - done;
    const steps: Pas[] = Array.from({ length: left }, (): Pas[] => [{ son: dit.son! }, { silence: laisser(duree(dit.son!) / (lent ? 0.75 : 1)), voix: true }]).flat();
    void jouer(piste, steps, lent).then((whole) => { if (peutRepondre(whole)) setDone((was) => was + left); });
  };
  useTouches((key) => {
    if (key !== ' ') return false;
    run();
    return true;
  });
  if (!dit) return <Barre primary={{ label: 'Continuer', onClick: onNext, arrow: true }} />;
  const last = at === dits.length - 1;
  const enough = done >= carte.fois || !pret;
  return (
    <>
      <div className="lg-bloc" data-bloc={at}>
        {dits.length > 1 && <p className="qa-hint text-center qa-num">Bloc {at + 1} sur {dits.length}</p>}
        <Texte dit={dit} langue={langue} ouvert={times > 0 || !pret} taille="grand" />
        <div className="lg-son">
          <Rond etat={on ? (lecture.voix ? 'voix' : 'son') : 'repos'} disabled={!pret} onClick={run} action="repeter"
            label={on ? (lecture.voix ? 'À toi' : 'Écoute') : done >= carte.fois ? 'Encore une fois' : done > 0 ? 'Reprendre' : `Lancer les ${carte.fois} fois`} />
          <Points n={carte.fois} faits={times} />
          <Lenteur lent={lent} onChange={setLent} disabled={!pret || on} />
          <Panne />
        </div>
        <Relecture dits={[dit]} week={week} />
      </div>
      <p role="status" className="sr-only">{on && lecture.voix ? 'À toi.' : ''}</p>
      <Barre primary={{
        label: last ? 'Continuer' : 'Bloc suivant', arrow: enough, onClick: () => {
          arreter();
          if (last) onNext();
          else {
            setAt(at + 1);
            setDone(0);
          }
        },
      }} />
    </>
  );
}

const PASSES: Record<PasseMode, { titre: string; texte: string }> = {
  ecoute: { titre: 'Écoute', texte: 'Écoute la scène en entier. Ne lis rien.' },
  replique: { titre: 'Réplique par réplique', texte: 'Écoute une réplique, puis redis-la dans le silence.' },
  A: { titre: 'Tu prends l\'autre rôle', texte: 'Dis sa réplique dans le silence. L\'app dit les tiennes.' },
  B: { titre: 'Tu fais ton rôle', texte: 'Dis ta réplique dans le silence. L\'app dit les autres.' },
  ensemble: { titre: 'En même temps', texte: 'Parle avec les voix, sans attendre.' },
  seul: { titre: 'Seul', texte: 'Dis toute la scène, les deux rôles, sans le son.' },
};

const pasDe = (lines: readonly Replique[], mode: PasseMode | 'A' | 'B', lent: boolean): Pas[] => lines.flatMap((line): Pas[] => {
  const wait = laisser(duree(line.son) / (lent ? 0.75 : 1));
  if (mode === 'seul' || mode === line.role) return [{ silence: wait + 500, voix: true, id: line.cle }];
  const said: Pas = { son: line.son, id: line.cle };
  return mode === 'replique' ? [said, { silence: wait, voix: true, id: line.cle }] : [said, { silence: 250, id: line.cle }];
});

/** The screen followed the lines while they were played: once it is over, the big button comes back under the eyes. */
function useRetour(on: boolean) {
  const ref = useRef<HTMLDivElement>(null);
  const was = useRef(false);
  useEffect(() => {
    if (was.current && !on) ref.current?.scrollIntoView({ block: 'nearest', behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    was.current = on;
  }, [on]);
  return ref;
}

/** The lines of a scene, one voice on each side. `montre`: what can be read of each; `toi`: the role the student takes. */
function Repliques({ scene, monde, actif, montre, voix, toi = 'B' }:
  { scene: Dialogues; monde: Monde; actif: string | null; voix: boolean; montre: (line: Replique) => 'rien' | 'sens' | 'tout'; toi?: 'A' | 'B' }) {
  const { langue, moi } = monde;
  const root = useRef<HTMLOListElement>(null);
  const nom = scene.repliques.map((line) => (montre(line) === 'tout' ? dire(line, moi).nom : null)).find((one) => one !== null);
  useEffect(() => {
    if (actif) root.current?.querySelector('[data-actif="true"]')?.scrollIntoView({ block: 'nearest' });
  }, [actif]);
  return (
    <>
      <ol className="lg-scene" ref={root}>
        {scene.repliques.map((line) => {
          const dit = dire(line, moi);
          const level = montre(line);
          return (
            <li key={line.cle} data-role={line.role} data-toi={line.role === toi ? 'true' : undefined} data-niveau={level} data-actif={actif === line.cle ? 'true' : undefined} data-voix={actif === line.cle && voix ? 'true' : undefined}>
              <span className="lg-qui">{line.role === toi ? 'Toi' : level === 'tout' && toi === 'B' ? langue.voix.A.pinyin : 'L\'autre voix'}{actif === line.cle && voix && <b>À toi</b>}</span>
              {level === 'rien' ? <><span className="lg-muet" aria-hidden="true"><i /><i /><i /></span><span className="sr-only">Réplique à écouter</span></> : (
                <>
                  <span className="lg-replique-fr">{dit.fr}</span>
                  {level === 'tout' && <>{dit.pinyin !== '' && <span className="lg-replique-py" lang={langLecture(langue)}>{dit.pinyin}</span>}<span className={dit.pinyin === '' ? 'lg-replique-py' : 'lg-replique-han'} lang={langue.lang} dir="auto">{dit.chinois}</span></>}
                </>
              )}
            </li>
          );
        })}
      </ol>
      {nom && <p className="qa-hint text-center mt-2">Dans le son, ton nom est {nom}.</p>}
    </>
  );
}

/** « Dialogue »: listened to without a text, then repeated, then held. */
export function Dialogue({ carte, monde, onNext }: { carte: Carte<'dialogue'>; monde: Monde; onNext: () => void }) {
  const { week, moi, pret } = monde;
  const scene = week.dialogues.find((one) => one.cle === carte.dialogue);
  const [at, setAt] = useState(0);
  const [done, setDone] = useState(0);
  const [lent, setLent] = useState(false);
  const [text, setText] = useState(false);
  const lecture = useLecture();
  const passe = carte.passes[at];
  const piste = `dialogue:${carte.id}:${at}`;
  const on = lecture.piste === piste;
  const tete = useRetour(on);
  const [entendues, setEntendues] = useState(0);                       // the lines whose sound was heard, from the first
  const rang = on && scene ? scene.repliques.findIndex((line) => line.cle === lecture.id) + (lecture.voix ? 1 : 0) : 0;
  useEffect(() => { setEntendues((was) => Math.max(was, rang)); }, [rang]);
  const run = (): void => {
    if (!scene || !passe || !pret) return;
    if (on) arreter();
    else void jouer(piste, pasDe(scene.repliques, passe.mode, lent), lent).then((whole) => { if (peutRepondre(whole)) setDone((was) => was + 1); });
  };
  useTouches((key) => {
    if (key !== ' ') return false;
    run();
    return true;
  });
  if (!scene || !passe) return <Barre primary={{ label: 'Continuer', onClick: onNext, arrow: true }} />;
  const { mode } = passe;
  const heard = at > 0 || done > 0;
  const montre = (line: Replique): 'rien' | 'sens' | 'tout' => {
    if (!pret || (text && heard)) return 'tout';
    if (mode === 'ecoute') return done < passe.fois ? 'rien' : 'sens';                 // no word on screen before the last listening
    if (mode === 'seul' || mode === line.role) return 'sens';
    return heard || scene.repliques.indexOf(line) < entendues ? 'tout' : 'sens';       // the first time, each text after its own sound
  };
  const last = at === carte.passes.length - 1;
  const enough = done >= passe.fois || !pret;
  return (
    <>
      <div className="lg-passe" ref={tete}>
        <p className="lg-passe-titre">{PASSES[mode].titre}{passe.fois > 1 ? <span className="qa-hint qa-num"> · {Math.min(done + (on ? 1 : 0), passe.fois) || 1} sur {passe.fois}</span> : null}</p>
        <p className="qa-hint">{PASSES[mode].texte}</p>
        <Points n={carte.passes.length} faits={at + (enough ? 1 : 0)} />
      </div>
      <div className="lg-son">
        <Rond etat={on ? (lecture.voix ? 'voix' : 'son') : 'repos'} disabled={!pret} onClick={run} action="dialogue"
          label={on ? (lecture.voix ? 'À toi' : mode === 'ensemble' ? 'Parle avec elle' : 'Écoute') : done === 0 ? 'Lancer la scène' : 'Encore une fois'} />
        <div className="lg-boutons">
          <Lenteur lent={lent} onChange={setLent} disabled={!pret || on} />
          {heard && <button type="button" className="lg-lent" aria-pressed={text} onClick={() => setText(!text)} data-action="texte"><Icon name="text" size={17} />{text ? 'Cacher le texte' : 'Voir le texte'}</button>}
        </div>
        <Panne />
      </div>
      <Repliques scene={scene} monde={monde} actif={on ? lecture.id : null} voix={lecture.voix} montre={montre} toi={mode === 'A' ? 'A' : 'B'} />
      <Relecture dits={scene.repliques.map((line) => dire(line, moi))} week={week} />
      <Barre primary={{
        label: last ? 'Continuer' : 'Étape suivante', arrow: enough, disabled: mode === 'ecoute' && !heard && pret, onClick: () => {
          arreter();
          if (last) onNext();
          else {
            setAt(at + 1);
            setDone(0);
            setText(false);
          }
        },
      }} />
    </>
  );
}

/** « À voix haute »: outside the app, with the recorder of the phone; then the list, ticked by the student. */
export function Dire({ carte, monde, onNext }: { carte: Carte<'dire'>; monde: Monde; onNext: () => void }) {
  const { week, langue, moi, pret } = monde;
  const scene = carte.dialogue ? week.dialogues.find((one) => one.cle === carte.dialogue) : undefined;
  const role = carte.role ?? 'B';
  const dits = useMemo((): Dit[] => (scene ? scene.repliques.map((line) => dire(line, moi)) : (carte.phrases ?? []).flatMap((key) => element(week, key, moi) ?? [])), [carte, scene, week, moi]);
  const [prises, setPrises] = useState(0);
  const [ticked, setTicked] = useState<ReadonlySet<number>>(new Set());
  const [par, setPar] = useState<Par>('moi');
  const [model, setModel] = useState(false);
  const lecture = useLecture();
  const piste = `dire:${carte.id}`;
  const on = lecture.piste === piste;
  const tete = useRetour(on);
  const run = (): void => {
    if (!scene) return;
    if (on) arreter();
    else void jouer(piste, pasDe(scene.repliques, role, false));
  };
  const next = (): void => {
    arreter();
    if (prises > 0 || ticked.size > 0) {
      void append(sceneChecked({
        scene: carte.dialogue ?? carte.phrases?.[0] ?? carte.id, genre: scene?.genre ?? (carte.phrases ? 'phrases' : 'libre'),
        criteres: [...ticked].sort((a, b) => a - b), sur: carte.grille_md.length, par,
      }));
    }
    onNext();
  };
  return (
    <>
      {scene ? (
        <>
          <div className="lg-son" ref={tete}>
            <Rond etat={on ? (lecture.voix ? 'voix' : 'son') : 'repos'} disabled={!pret} onClick={run} action="scene"
              label={on ? (lecture.voix ? 'À toi' : 'Écoute') : 'Jouer la scène avec moi'} />
            <Panne />
          </div>
          {prises === 0 && !on && <p className="qa-hint text-center mt-3">Lance le dictaphone, reviens ici, puis joue la scène. Il s'arrête quand l'app parle{'\u202f'}? Joue une fois avec elle, puis enregistre-toi seul.</p>}
          <Repliques scene={scene} monde={monde} actif={on ? lecture.id : null} voix={lecture.voix} montre={(line) => (model ? 'tout' : line.role === role ? 'sens' : on || prises > 0 ? 'sens' : 'rien')} />
        </>
      ) : dits.length > 0 && (
        <ul className="lg-consignes">
          {dits.map((dit) => (
            <li key={dit.cle}>
              {model && <PetitSon dit={dit} pret={pret} />}
              <Texte dit={dit} langue={langue} ouvert={model} taille="petit" />
            </li>
          ))}
        </ul>
      )}
      <div className="lg-prises" role="group" aria-label="Prises enregistrées">
        <p className="qa-section-label">{carte.prises > 1 ? `${carte.prises} prises avec le dictaphone de ton téléphone` : 'Une prise avec le dictaphone de ton téléphone'}</p>
        <div className="lg-prises-boutons">
          {Array.from({ length: carte.prises }, (_, k) => (
            <button key={k} type="button" className="lg-prise" aria-pressed={k < prises} onClick={() => setPrises(k < prises ? k : k + 1)} data-prise={k + 1}>
              {k < prises && <Icon name="check" size={16} strokeWidth={2.5} />}Prise {k + 1}
            </button>
          ))}
        </div>
        {dits.length > 0 && (prises > 0
          ? <button type="button" className="lg-lent" aria-pressed={model} onClick={() => setModel(!model)} data-action="modele"><Picto name="oreille" size={18} />{model ? 'Cacher le modèle' : 'Comparer avec le modèle'}</button>
          : <p className="qa-hint">Le modèle vient après ta première prise.</p>)}
      </div>
      {model && <Relecture dits={dits} week={week} />}
      <fieldset className="qa-grid-list lg-grille">
        <legend className="qa-section-label">Réécoute ta dernière prise, puis coche ce qui est vrai</legend>
        {(carte.grille_html ?? carte.grille_md).map((line, k) => (
          <label key={k} className="qa-check-row" data-on={ticked.has(k) ? 'true' : undefined}>
            <input type="checkbox" checked={ticked.has(k)} onChange={(event) => {
              const now = new Set(ticked);
              if (event.target.checked) now.add(k); else now.delete(k);
              setTicked(now);
            }} />
            <span className="qa-check-box" aria-hidden="true">{ticked.has(k) && <Icon name="check" size={16} strokeWidth={3} />}</span>
            <Html as="span" html={line} />
          </label>
        ))}
      </fieldset>
      {scene?.genre === 'scene' && (
        <div className="mt-4">
          <p className="qa-section-label mb-2" id="lg-par">Qui a jugé{'\u202f'}?</p>
          <div className="qa-seg-control qa-seg-two" role="group" aria-labelledby="lg-par">
            {([['moi', 'Moi'], ['une personne', 'Une personne']] as const).map(([value, label]) => (
              <button key={value} type="button" aria-pressed={par === value} onClick={() => setPar(value)}>{label}</button>
            ))}
          </div>
        </div>
      )}
      <p className="qa-hint mt-4">
        {ticked.size > 0 && par === 'moi' ? 'C\'est toi qui as coché. ' : ''}
        {dits.length > 0 && 'L\'app ne sait pas dire si ton ton est juste. Réécoute-toi, puis fais-toi corriger par une personne.'}
      </p>
      <Barre primary={{ label: 'Continuer', onClick: next }} />
    </>
  );
}
