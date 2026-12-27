// A price for the ear: it is heard, then typed in figures. Nothing shows it before the answer. A wrong one is told which part does
// not hold and tried once more; then the price is given, cut as it is said. One event for the whole series (listen_answered).

import { useCallback, useEffect, useRef, useState } from 'react';
import { arreter, jouer, peutPartirSeul, peutRepondre, useLecture } from '../../audio/sons';
import { compter, decoupage, diagnostic, lireReponse, rateDe, type EcoutePrix } from '../../engine/langues/prix';
import { ProgressBar } from '../../ui/bits';
import { plural } from '../../ui/format';
import { Icon } from '../../ui/icons';
import type { Monde } from './Question';
import type { Bilan } from './Serie';
import { Panne, PetitSon, Picto, Relecture, Rond } from './pieces';

const ECART_MAX = 60_000;                    // a price left alone longer than this counts no more
const POSE_MS = 350;                         // Enter pressed twice does not go past what was just given

type Phase = 'premier' | 'second' | 'juste' | 'donne';

const Han = ({ texte, lang }: { texte: string; lang: string }) => (
  <>{texte.split(/([\u3400-\u9fff]+)/).map((part, k) => (k % 2 === 1 ? <span key={k} lang={lang}>{part}</span> : part))}</>
);

export function SeriePrix({ monde, ecoutes, onFin }: { monde: Monde; ecoutes: readonly EcoutePrix[]; onFin: (bilan: Bilan) => void }) {
  const { week, langue, pret } = monde;
  const lecture = useLecture();
  const [k, setK] = useState(0);
  const [texte, setTexte] = useState('');
  const [phase, setPhase] = useState<Phase>('premier');
  const [dit, setDit] = useState('');
  const [begun, setBegun] = useState(peutPartirSeul);
  const [heard, setHeard] = useState(false);
  const count = useRef<Bilan>({ ecoutes: 0, reussites: 0, ratees: [], ms: 0 });
  const since = useRef(performance.now());
  const judged = useRef(0);
  const over = useRef(false);
  const started = useRef(-1);
  const champ = useRef<HTMLInputElement>(null);
  const item = ecoutes[k];
  const piste = `prix:${k}`;
  const fini = phase === 'juste' || phase === 'donne';

  const play = useCallback((lent = false) => {
    if (!item) return;
    setBegun(true);
    started.current = k;
    void jouer(piste, [{ son: item.son }], lent).then((done) => { if (peutRepondre(done)) setHeard(true); });
  }, [item, piste, k]);
  useEffect(() => {
    if (!begun || !pret || !item) return undefined;
    const timer = window.setTimeout(() => { if (started.current !== k) play(); }, k === 0 ? 350 : 120);
    return () => window.clearTimeout(timer);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [k, begun, pret]);
  useEffect(() => { champ.current?.focus(); }, [k]);

  const end = useCallback(() => {
    if (over.current) return;
    over.current = true;
    arreter();
    onFin(count.current);
  }, [onFin]);
  // Left by the cross, « Précédente » or the way out: what was answered counts all the same.
  const quitter = useRef(end);
  quitter.current = end;
  useEffect(() => () => { if (count.current.ecoutes > 0) quitter.current(); else arreter(); }, []);

  const valider = (): void => {
    if (!item) return;
    if (fini) {
      if (performance.now() - judged.current < POSE_MS) return;
      if (k + 1 >= ecoutes.length) { end(); return; }
      setTexte('');
      setDit('');
      setPhase('premier');
      setHeard(false);
      setK(k + 1);
      return;
    }
    const saisi = lireReponse(texte);
    if (saisi === null) { setDit(texte.trim() === '' ? 'Écris le prix en chiffres.' : 'Écris seulement des chiffres.'); champ.current?.focus(); return; }
    if (pret && !heard && lecture.piste !== piste) { play(); return; }      // answered before the sound: it plays, now
    const t = performance.now();
    const bilan = count.current;
    bilan.ms += Math.round(Math.min(ECART_MAX, t - since.current));
    since.current = t;
    judged.current = t;
    const juste = saisi === item.prix.valeur;
    compter(bilan, phase === 'premier', juste, item.prix);
    if (juste) { setPhase('juste'); setDit(''); return; }
    if (phase === 'premier') {
      setPhase('second');
      setDit(diagnostic(saisi, item.prix.valeur));
      champ.current?.focus();
      champ.current?.select();
      play();
      return;
    }
    setPhase('donne');
    setDit(diagnostic(saisi, item.prix.valeur));
  };

  if (!item) return null;
  const son = week.sons.table[item.son];
  // Pressing a button must not take the field its keyboard on a phone.
  const garder = (event: React.MouseEvent): void => event.preventDefault();
  return (
    <div className="lg-prix">
      <div className="lg-serie-tete" data-commence={k > 0 || phase !== 'premier' ? 'true' : undefined}>
        <ProgressBar value={(k + (fini ? 1 : 0)) / ecoutes.length} label="Avancement de la série" />
        <p className="qa-hint qa-num">{k + 1} sur {ecoutes.length}{count.current.ecoutes > 0 ? ` · ${plural(count.current.reussites, 'juste', 'justes')}` : ''}</p>
      </div>
      <div className="lg-son" onMouseDown={garder}>
        <Rond etat={lecture.piste === piste ? 'son' : 'repos'} label={lecture.piste === piste ? 'Écoute' : begun ? 'Réécouter' : 'Commencer'} disabled={!pret} onClick={() => play()} action="ecouter" />
        <button type="button" className="lg-lent" disabled={!pret} onClick={() => play(true)} data-action="lentement"><Picto name="lent" size={17} />Plus lentement</button>
        <Panne />
      </div>
      <form className="lg-prix-saisie" onSubmit={(event) => { event.preventDefault(); valider(); }} noValidate>
        <input ref={champ} className="qa-input qa-num" type="text" inputMode="numeric" enterKeyHint={fini ? 'next' : 'done'} autoComplete="off" maxLength={12}
          aria-label="Le prix, en chiffres" placeholder="Le prix" value={texte} readOnly={fini} data-champ="prix"
          data-state={phase === 'juste' ? 'correct' : phase === 'premier' ? undefined : 'wrong'}
          onChange={(event) => setTexte(event.target.value)} />
        <button type="submit" className="qa-btn qa-btn-primary" onMouseDown={garder} data-action="verifier">{fini ? 'Suivant' : 'Vérifier'}</button>
      </form>
      <div className="lg-dit-serie" role="status">
        {phase === 'juste' && <p className="lg-prix-verdict"><Icon name="check" size={17} strokeWidth={2.8} />Juste.</p>}
        {dit !== '' && <p><Han texte={dit} lang={langue.lang} />{phase === 'second' ? ' Essaie encore.' : ''}</p>}
        {fini && (
          <div className="qa-rise" data-reponse-donnee>
            <p><strong className="lg-prix-nombre qa-num">{item.prix.valeur}</strong>{' '}
              <span lang="zh-Latn-pinyin">{item.prix.pinyin}</span> <span className="lg-han-court" lang={langue.lang}>{item.prix.chinois}</span></p>
            {phase === 'donne' && <p className="qa-hint">Cela se dit <span className="qa-num">{decoupage(item.prix.chinois)}</span>.</p>}
            {son && <Relecture week={week} dits={[{ cle: item.son, chinois: item.prix.chinois, pinyin: item.prix.pinyin, fr: '', son: item.son, relue_le: son.relu_le, modele: null, nom: null, extrait: false }]} />}
          </div>
        )}
      </div>
      <button type="button" className="qa-btn qa-btn-quiet lg-arreter" onClick={end} data-action="arreter-serie">Arrêter la série</button>
    </div>
  );
}

/** « 16 sur 20 »: a price counts when it was right at the first try. The missed ones can be heard again. */
export function BilanPrix({ bilan, monde }: { bilan: Bilan; monde: Monde }) {
  const { week, langue, pret } = monde;
  const rates = (week.prix ?? []).filter((one) => bilan.ratees.includes(rateDe(one)));
  if (bilan.ecoutes === 0) return <p className="lg-bilan" role="status">Aucun prix essayé.</p>;
  return (
    <>
      <p className="lg-bilan" role="status" data-bilan={`${bilan.reussites}/${bilan.ecoutes}`}>{bilan.reussites} sur {bilan.ecoutes}</p>
      <p className="qa-hint text-center">Prix justes au premier essai.{rates.length > 0 ? ' À réécouter\u202f:' : ''}</p>
      {rates.length > 0 && (
        <ul className="lg-elements">
          {rates.map((one) => (
            <li key={one.cle} data-prix-rate>
              <PetitSon dit={{ son: one.sons[0]!, fr: `${one.valeur}` }} pret={pret} />
              <span className="min-w-0"><strong className="qa-num">{one.valeur}</strong>{' '}
                <span lang="zh-Latn-pinyin">{one.pinyin}</span> <span className="lg-han-court" lang={langue.lang}>{one.chinois}</span></span>
            </li>
          ))}
        </ul>
      )}
    </>
  );
}
