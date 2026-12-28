// « Cours sur cet appareil » in Moi (docs/quant_academy/V2.md §5.2): whether every course opens without the network, what is
// missing and why, and the button to download or to try again.

import { useEffect, useState, useSyncExternalStore } from 'react';
import type { Tone } from '../account/words';
import { useNow } from '../store/useLearner';
import { ProgressBar } from '../ui/bits';
import { Icon } from '../ui/icons';
import { askAll, coursesState, lookAgain, onCourses, switchPython } from './courses';
import { coursesWords, keptWords, megabytes } from './words';
import './courses.css';
import { WITH_V1 } from '../version1';

const TONE_ICON: Record<Tone, 'check' | 'rewind' | 'alert'> = { ok: 'check', wait: 'rewind', off: 'alert' };

/** Safari on a phone or a tablet, not from the home screen: what it keeps there does not last. */
function safariTab(): boolean {
  const apple = /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  return apple && !window.matchMedia('(display-mode: standalone)').matches && (navigator as { standalone?: boolean }).standalone !== true;
}

export function CoursesCard() {
  const state = useSyncExternalStore(onCourses, coursesState, coursesState);
  const now = useNow(20_000);
  const [asked, setAsked] = useState(false);
  const [said, setSaid] = useState('');
  useEffect(() => {
    const look = () => void lookAgain().catch(() => undefined);
    look();
    void navigator.serviceWorker?.ready.then(look);                     // the app itself may be kept while the card is on screen
  }, []);
  const view = coursesWords(state, now);
  const busy = state.busy || asked;
  const open = state.here + state.older;
  const shown = !state.read ? 'lecture' : view.done ? 'tout' : busy ? 'arrive' : state.total > 0 && state.here === state.total ? 'app' : 'reste';

  const all = async () => {
    if (busy) return;
    setAsked(true);
    setSaid('');
    await askAll().catch(() => undefined);
    setAsked(false);
    const after = coursesWords({ ...coursesState(), busy: false }, new Date());
    setSaid(after.done ? after.text : `${after.text} ${after.more}`);
  };

  return (
    <section className="qa-card qa-courses mt-4" aria-labelledby="qa-courses" data-courses={shown}
      data-here={state.here} data-total={state.total} data-trouble={state.trouble ?? ''} data-wait={state.wait ?? ''}>
      <h2 className="qa-h2" id="qa-courses">Cours sur cet appareil</h2>
      {!state.read ? <div className="qa-skeleton mt-4 h-24" aria-hidden="true" /> : (
        <>
          <p className="qa-courses-state mt-3" data-tone={view.tone}>
            <Icon name={TONE_ICON[view.tone]} size={19} strokeWidth={2} /><span>{view.text}</span>
          </p>
          {state.busy && state.total > 0 && open < state.total && <div className="mt-3"><ProgressBar value={open / state.total} label="Chapitres sur cet appareil" /></div>}
          {state.busy && state.total > 0 && open === state.total && state.python.on && state.python.here < state.python.total
            && <div className="mt-3"><ProgressBar value={state.python.here / state.python.total} label="Python sur cet appareil" /></div>}
          {view.more !== '' && <p className="qa-hint mt-2" data-courses-more>{view.more}</p>}
          {state.possible && (
            <>
              <button type="button" className="qa-btn qa-btn-secondary mt-4" onClick={() => void all()} aria-disabled={busy}>
                {busy ? 'Un instant…' : view.button}
              </button>
              <p className="qa-hint mt-3" data-persisted={state.persisted === null ? 'inconnu' : String(state.persisted)}>
                {keptWords(state.persisted, safariTab())}{WITH_V1 ? ' Les examens et les labs Python de l\'ancienne version demandent toujours du réseau.' : ''}
              </p>
              {state.python.total > 0 && (
                <label className="qa-switch-row qa-courses-python mt-3">
                  <span>
                    <span className="block font-medium">Python, pour écrire et lancer du code{'\u202f'}: {megabytes(state.python.total)}</span>
                    <span className="qa-hint block">{state.python.on ? 'Le retirer libère la place. Tes programmes restent.' : 'Sans lui, les programmes à écrire attendent, et le quiz se fait sans eux.'}</span>
                  </span>
                  <input type="checkbox" role="switch" className="qa-switch" checked={state.python.on} data-action="python"
                    onChange={(event) => void switchPython(event.target.checked).catch(() => undefined)} />
                </label>
              )}
            </>
          )}
        </>
      )}
      <p role="status" className="sr-only">{said}</p>
    </section>
  );
}
