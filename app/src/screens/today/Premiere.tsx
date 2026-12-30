// The very first screen: one question to try before anything is asked of him. A thousand nights are drawn, a point each;
// his guess given, the answer is counted under his eyes (PROB-101.C4 teaches it). The weekly goal comes right below.
// Nothing here is recorded: it is a taste, not an answer.

import { useEffect, useRef, useState } from 'react';
import { Link } from 'wouter';
import { AlreadyHere } from '../../account/AccountHint';
import { changeSettings } from '../../store/events';
import { hoursText } from '../../ui/format';
import { Icon } from '../../ui/icons';
import { Nuit } from '../../ui/Nuit';
import '../../ui/premiere.css';

const GOALS = [15, 20, 25, 30];

const DAYS = 1000, COLUMNS = 40, CRASHES = 10, CAUGHT = 9, FALSE_ALARMS = 89;
const ALERTS = CAUGHT + FALSE_ALARMS;                 // 98: a block of 14 by 7
const RIGHT = Math.round((CAUGHT / ALERTS) * 100);    // 9 %

type Kind = 'krach' | 'manque' | 'fausse' | 'calme';
interface Day { kind: Kind; x: number; y: number; to: { x: number; y: number } | null }

/** The days in order, forty by row; which ones are crashes or alarms is drawn once and never changes. */
const SKY: readonly Day[] = (() => {
  let seed = 11;
  const draw = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
  const order = Array.from({ length: DAYS }, (_, k) => k);
  for (let k = DAYS - 1; k > 0; k--) { const j = Math.floor(draw() * (k + 1)); [order[k], order[j]] = [order[j]!, order[k]!]; }
  const rank = new Map(order.map((day, k) => [day, k]));
  return Array.from({ length: DAYS }, (_, day): Day => {
    const k = rank.get(day)!;
    const kind: Kind = k < CAUGHT ? 'krach' : k < CRASHES ? 'manque' : k < CRASHES + FALSE_ALARMS ? 'fausse' : 'calme';
    const place = kind === 'krach' ? k : kind === 'fausse' ? k - 1 : -1;
    return {
      kind, x: 5 + (day % COLUMNS) * 10, y: 5 + Math.floor(day / COLUMNS) * 10,
      to: place < 0 ? null : { x: 18 + (place % 14) * 28, y: 41 + Math.floor(place / 14) * 28 },
    };
  });
})();

/** 0: the question; 1: the crashes; 2: the alarms; 3: the alarms alone, counted. */
type Step = 0 | 1 | 2 | 3;
const PACE = 1300;

const still = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/** Where a point stands and how big it is: the ones that count grow, then gather in a block. */
function at(day: Day, step: Step): string {
  if (step === 3 && day.to) return `translate(${day.to.x}px, ${day.to.y}px) scale(3.8)`;
  const crash = day.kind === 'krach' || day.kind === 'manque';
  const size = step === 1 && crash ? 2.2 : step === 2 && crash ? 2 : step === 2 && day.kind === 'fausse' ? 1.6 : 1;
  return `translate(${day.x}px, ${day.y}px) scale(${size})`;
}

function Thousand({ step }: { step: Step }) {
  const said = ['Mille points\u202f: mille jours.', 'Mille jours, dont dix jours de krach.', 'L\'alarme a sonné 98 fois.', '98 alarmes, dont 9 vraies.'][step];
  return (
    <figure className="qa-mille" data-etape={step}>
      <svg viewBox="0 0 400 250" role="img" aria-label={said}>
        {SKY.map((day, k) => (
          <circle key={k} data-jour={day.kind} r={2.1} style={{ transform: at(day, step) }} />
        ))}
      </svg>
      <figcaption>{said}</figcaption>
    </figure>
  );
}

function verdict(guess: number): string {
  if (Math.abs(guess - RIGHT) <= 3) return `Tu as dit ${guess}\u00a0%. Tu y es\u202f: environ ${RIGHT}\u00a0%.`;
  return `Tu as dit ${guess}\u00a0%. C'est environ ${RIGHT}\u00a0%.`;
}

function Try({ onDone }: { onDone: () => void }) {
  const [guess, setGuess] = useState(50);
  const [step, setStep] = useState<Step>(0);
  const result = useRef<HTMLHeadingElement>(null);
  useEffect(() => {
    if (step === 0 || step === 3) return undefined;
    const timer = window.setTimeout(() => setStep((step + 1) as Step), PACE);
    return () => window.clearTimeout(timer);
  }, [step]);
  const over = step === 3;
  useEffect(() => { if (over) result.current?.focus({ preventScroll: true }); }, [over]);
  return (
    <Nuit bord="haut" graine="premiere" className="qa-first-nuit qa-rise" data-etape={String(step)}>
      <div className="qa-essai">
        <div className="qa-essai-dire">
          <p className="qa-nuit-matiere">Essaie d'abord. Une minute.</p>
          <h1 className="qa-nuit-titre">L'alarme krach a sonné. Tu vends{'\u202f'}?</h1>
          {step === 0 ? (
            <>
              <p className="qa-nuit-texte mt-3">Un krach arrive 1 jour sur 100. Ton modèle en repère 9 sur 10. Mais il sonne aussi, pour rien, 9 % des autres jours.</p>
              <label className="qa-essai-pari" htmlFor="qa-essai-pari">Il vient de sonner. Quelle est la chance que ce soit un vrai krach{'\u202f'}?</label>
              <div className="qa-essai-curseur">
                <input id="qa-essai-pari" type="range" min={0} max={100} step={1} value={guess} onChange={(e) => setGuess(Number(e.target.value))} aria-valuetext={`${guess} %`} className="qa-range" />
                <output htmlFor="qa-essai-pari" className="qa-num">{guess}{'\u00a0'}%</output>
              </div>
              <button type="button" className="qa-btn qa-btn-primary qa-btn-block mt-3" data-action="essayer" onClick={() => { setStep(still() ? 3 : 1); window.scrollTo({ top: 0 }); }}>
                Compter les vraies alarmes
              </button>
            </>
          ) : (
            <div className="qa-essai-suite" aria-live="polite">
              <ol>
                <li>Sur mille jours, <b>10</b> krachs. Le modèle en repère <b>9</b>.</li>
                {step >= 2 && <li className="qa-rise">Les 990 autres jours, il sonne quand même <b>89</b> fois.</li>}
              </ol>
              {over && (
                <div className="qa-rise">
                  <h2 ref={result} tabIndex={-1}>{verdict(guess)}</h2>
                  <p className="qa-nuit-texte">9 vraies alarmes sur 98. Le modèle n'est pas mauvais{'\u202f'}: un krach est rare, alors presque toutes ses alarmes sont fausses.</p>
                  <button type="button" className="qa-btn qa-btn-primary qa-btn-block" data-action="rythme" onClick={onDone}>Choisir mon rythme<Icon name="arrow-right" size={18} strokeWidth={2} /></button>
                  <Link href="/lecon/PROB-101.C4" className="qa-btn qa-btn-quiet qa-btn-block">Voir la leçon d'où vient cette question</Link>
                </div>
              )}
            </div>
          )}
        </div>
        <Thousand step={step} />
      </div>
    </Nuit>
  );
}

/** First opening: a question to try, then the weekly goal (changed later in Moi, from 10 to 30 h). */
export function FirstOpen() {
  const [busy, setBusy] = useState(false);
  const pace = useRef<HTMLHeadingElement>(null);
  const toPace = () => {
    pace.current?.scrollIntoView({ behavior: still() ? 'auto' : 'smooth', block: 'start' });
    pace.current?.focus({ preventScroll: true });
  };
  return (
    <div className="qa-ordi qa-first">
      <Try onDone={toPace} />
      <section className="qa-first-rythme" aria-labelledby="qa-first-q">
        <h2 className="qa-h2" id="qa-first-q" ref={pace} tabIndex={-1}>Combien d'heures <span className="whitespace-nowrap">veux-tu</span> travailler par semaine{'\u202f'}?</h2>
        <p className="qa-hint mt-1">Chaque journée est préparée à partir de ce nombre. Tu pourras le changer dans Moi, de 10 à 30 h.</p>
        <div className="qa-goal-grid mt-5">
          {GOALS.map((h) => (
            <button key={h} type="button" className="qa-goal" disabled={busy}
              onClick={() => { setBusy(true); void changeSettings({ objectif_h: h, premier: true }); }}>
              <span className="qa-goal-n qa-num">{h} h</span>
              <span className="qa-hint">{hoursText((h * 60) / 6)} par jour sur 6 jours</span>
            </button>
          ))}
        </div>
      </section>
      <AlreadyHere />
    </div>
  );
}
