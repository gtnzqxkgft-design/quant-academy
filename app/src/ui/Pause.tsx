// Pause between two work blocks (synthèse §2.2): once 45 minutes of active work are done without a
// break, the end of a section, of a queue or of a practice offers a pause of 5 or 10 minutes: a timer,
// one sentence, « Reprendre ». Nothing is written; the time of the pause is not active time.

import { useEffect, useRef, useState } from 'react';
import { createPortal } from 'react-dom';
import { breakTaken, workedSinceBreak } from '../store/activity';
import { hoursText } from './format';
import { Icon } from './icons';

export const PAUSE_AFTER_MIN = 45;

function useWorkedMinutes(): number {
  const [minutes, setMinutes] = useState(() => Math.floor(workedSinceBreak() / 60_000));
  useEffect(() => {
    const id = window.setInterval(() => setMinutes(Math.floor(workedSinceBreak() / 60_000)), 30_000);
    return () => window.clearInterval(id);
  }, []);
  return minutes;
}

function clock(ms: number): string {
  const total = Math.max(0, Math.ceil(ms / 1000));
  return `${Math.floor(total / 60)}:${String(total % 60).padStart(2, '0')}`;
}

export function BreakTimer({ minutes, onDone }: { minutes: number; onDone: () => void }) {
  const end = useRef(Date.now() + minutes * 60_000);
  const [left, setLeft] = useState(minutes * 60_000);
  const button = useRef<HTMLButtonElement | null>(null);
  useEffect(() => {
    breakTaken();
    button.current?.focus();
    const id = window.setInterval(() => setLeft(end.current - Date.now()), 250);
    const onKey = (event: KeyboardEvent) => { if (event.key === 'Escape') onDone(); };
    window.addEventListener('keydown', onKey);
    return () => { window.clearInterval(id); window.removeEventListener('keydown', onKey); };
  }, [onDone]);
  const over = left <= 0;
  return createPortal(
    <div className="qa-break" role="dialog" aria-modal="true" aria-labelledby="qa-break-title">
      <div className="qa-break-inner">
        <p className="qa-section-label" id="qa-break-title">{over ? 'Pause terminée' : 'Pause'}</p>
        <p className="qa-break-time qa-num" aria-live="off">{clock(left)}</p>
        <p className="qa-break-text">Lève-toi, bois de l'eau, regarde au loin. Ce temps n'est pas compté dans ta semaine.</p>
        <button ref={button} type="button" className="qa-btn qa-btn-primary qa-btn-block mt-8" onClick={onDone}>
          Reprendre
        </button>
      </div>
    </div>,
    document.body,
  );
}

/** The pause offer: shown only after 45 minutes of work without a break. */
export function PauseOffer() {
  const minutes = useWorkedMinutes();
  const [timer, setTimer] = useState<number | null>(null);
  const [dismissed, setDismissed] = useState(false);
  if (timer !== null) return <BreakTimer minutes={timer} onDone={() => { setTimer(null); setDismissed(true); }} />;
  if (dismissed || minutes < PAUSE_AFTER_MIN) return null;
  return (
    <div className="qa-after qa-pause-offer">
      <p className="qa-section-label flex items-center gap-2"><Icon name="rewind" size={16} />Pause</p>
      <p className="mt-1">{`Tu travailles depuis ${hoursText(minutes)} sans pause. Une pause de 5 à 10\u00a0min est prévue entre deux blocs.`}</p>
      <div className="qa-pair mt-3">
        <button type="button" className="qa-btn qa-btn-secondary" onClick={() => setTimer(5)}>Pause de 5{'\u00a0'}min</button>
        <button type="button" className="qa-btn qa-btn-secondary" onClick={() => setTimer(10)}>Pause de 10{'\u00a0'}min</button>
      </div>
    </div>
  );
}
