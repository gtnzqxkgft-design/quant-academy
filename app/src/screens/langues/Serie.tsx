// A series for the ear: one sound, two to four answers, and the next one comes by itself when it was right. An error stops: the
// two sounds, one after the other, before going on. One event for the whole series (listen_answered), never one by sound.

import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { arreter, jouer, peutPartirSeul, peutRepondre, useLecture } from '../../audio/sons';
import type { Ecoute } from '../../engine/langues/tirage';
import { plural } from '../../ui/format';
import { ProgressBar } from '../../ui/bits';
import { Icon } from '../../ui/icons';
import type { Monde } from './Question';
import { Barre, Panne, Picto, Rond, useTouches } from './pieces';
import { langLecture } from './donnees';

const JUSTE_MS = 750;                        // the right answer is seen, then the next sound comes
const ECART_MAX = 20_000;                    // a sound left alone longer than this counts no more

export interface Bilan { ecoutes: number; reussites: number; ratees: string[]; ms: number }

export function Serie({ monde, ecoutes, minutes, onFin }:
  { monde: Monde; ecoutes: readonly Ecoute[]; minutes?: number; onFin: (bilan: Bilan) => void }) {
  const { week, langue, pret } = monde;
  const lecture = useLecture();
  const [k, setK] = useState(0);
  const [given, setGiven] = useState<string | null>(null);
  const [begun, setBegun] = useState(peutPartirSeul);
  const [heard, setHeard] = useState(false);
  const [now, setNow] = useState(0);         // ms of work since the start, for a series by time
  const count = useRef<Bilan>({ ecoutes: 0, reussites: 0, ratees: [], ms: 0 });
  const since = useRef(performance.now());
  const over = useRef(false);
  const started = useRef(-1);                // the sound already started: a touch on the button is not played twice
  const item = ecoutes[k];
  const piste = `serie:${k}`;
  const limit = minutes === undefined ? null : minutes * 60_000;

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
  const next = useCallback(() => {
    if (k + 1 >= ecoutes.length || (limit !== null && count.current.ms >= limit)) {
      end();
      return;
    }
    setGiven(null);
    setHeard(false);
    setK(k + 1);
  }, [k, ecoutes, limit, end]);

  const answer = (id: string): void => {
    if (!item || given !== null) return;
    if (pret && !heard && lecture.piste !== piste) {         // touched before the sound, or after a sound cut short: it plays, now
      play();
      return;
    }
    const t = performance.now();
    const bilan = count.current;
    bilan.ms += Math.round(Math.min(ECART_MAX, t - since.current));
    since.current = t;
    bilan.ecoutes += 1;
    if (id === item.bon) bilan.reussites += 1;
    else if (item.paire) bilan.ratees.push(item.paire);
    setNow(bilan.ms);
    setGiven(id);
  };
  const right = given !== null && given === item?.bon;
  useEffect(() => {
    if (!right) return undefined;
    const timer = window.setTimeout(next, JUSTE_MS);
    return () => window.clearTimeout(timer);
  }, [right, next]);
  useTouches((key) => {
    if (key === ' ' && pret) { play(); return true; }
    const one = item?.reponses[Number(key) - 1];
    if (!/^[1-9]$/.test(key) || !one || given !== null) return false;
    answer(one.id);
    return true;
  });

  const told = useMemo(() => (item ? week.sons.table[item.son] : undefined), [item, week]);
  if (!item) return null;
  const share = limit === null ? (k + (given === null ? 0 : 1)) / ecoutes.length : now / limit;
  const wrong = given !== null && !right;
  const pair = wrong && item.reponses.every((one) => one.son);        // the two sounds, to hear one after the other in their own place
  return (
    <>
      <div className="lg-serie-tete" data-commence={k > 0 || given !== null ? 'true' : undefined}>
        <ProgressBar value={share} label="Avancement de la série" />
        <p className="qa-hint qa-num">
          {limit === null ? `${k + 1} sur ${ecoutes.length}` : `Reste ${Math.max(0, Math.ceil((limit - now) / 60_000))} min`}
          {count.current.ecoutes > 0 ? ` · ${plural(count.current.reussites, 'juste', 'justes')}` : ''}
        </p>
      </div>
      <div className="lg-son" data-n={item.reponses.length}>
        <Rond etat={lecture.piste === piste ? 'son' : 'repos'} label={lecture.piste === piste ? 'Écoute' : begun ? 'Réécouter' : 'Commencer'} disabled={!pret} onClick={() => play()} action="ecouter" />
        <button type="button" className="lg-lent" disabled={!pret} onClick={() => play(true)} data-action="lentement"><Picto name="lent" size={17} />Plus lentement</button>
        <Panne />
      </div>
      <div className="lg-reponses" data-n={item.reponses.length} role="group" aria-label="Qu'as-tu entendu ?">
        {item.reponses.map((one, place) => {
          const status = given === null ? undefined : one.id === item.bon ? 'correct' : one.id === given ? 'wrong' : undefined;
          const side = pair ? week.sons.table[one.son!] : undefined;
          const own = `${piste}:${one.id}`;
          return (
            <button key={one.id} type="button" className="lg-reponse" data-state={status} data-reponse={one.id} disabled={(given !== null && !side) || !begun || (side !== undefined && !pret)}
              onClick={() => { if (side) void jouer(own, [{ son: one.son! }]); else answer(one.id); }}>
              <span className="qa-keyboard-only lg-touche" aria-hidden="true">{place + 1}</span>
              <span className="lg-reponse-mot">{status && <Icon name={status === 'correct' ? 'check' : 'cross'} size={17} strokeWidth={2.8} />}{one.label}</span>
              {side && (
                <span className="lg-reponse-son"><Picto name={lecture.piste === own ? 'arret' : 'jouer'} size={16} /><span lang={langLecture(langue)}>{side.pinyin}</span> <span className="lg-han-court" lang={langue.lang}>{side.chinois}</span></span>
              )}
            </button>
          );
        })}
      </div>
      <div className="lg-dit-serie" role="status">
        {given !== null && told && (
          <p className="qa-rise">
            <span className="sr-only">{right ? 'Juste. ' : 'Non. '}</span>
            {pair ? 'Touche les deux pour comparer.' : wrong && <>C'était «{'\u00a0'}{item.reponses.find((one) => one.id === item.bon)?.label}{'\u00a0'}». </>}
            {!pair && <><strong lang={langLecture(langue)}>{told.pinyin}</strong> <span className="lg-han-court" lang={langue.lang}>{told.chinois}</span>{told.fr_md ? `, ${told.fr_md}` : ''}</>}
          </p>
        )}
      </div>
      {wrong ? <Barre primary={{ label: 'Suivant', onClick: next, arrow: true, settle: true }} />
        : <button type="button" className="qa-btn qa-btn-quiet lg-arreter" onClick={end} data-action="arreter-serie">Arrêter la série</button>}
    </>
  );
}

/** What a series gave, in one sentence. */
export function bilanText({ ecoutes, reussites }: Bilan): string {
  if (ecoutes === 0) return 'Aucun son écouté.';
  return `${plural(reussites, 'son juste', 'sons justes')} sur ${ecoutes}.`;
}
