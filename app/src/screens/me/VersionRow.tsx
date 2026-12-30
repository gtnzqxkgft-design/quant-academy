// « Moi », last line: which version of the app this device shows, and the newest one on demand. Updates come by themselves
// (ui/pwa.ts); this answers « est-ce que j'ai la dernière ? » without waiting.

import { useState } from 'react';
import { installNewest } from '../../ui/pwa';

const BUILT = import.meta.env.VITE_QA_DATE as string | undefined;
const LONG_MS = 25_000;

type State = 'repos' | 'cherche' | 'derniere' | 'sans-reponse';
const SAID: Record<Exclude<State, 'repos'>, string> = {
  cherche: 'Recherche en cours…',
  derniere: 'Tu as la dernière version.',
  'sans-reponse': 'Pas de réponse du réseau. Réessaie une fois connecté.',
};

export function VersionRow() {
  const [state, setState] = useState<State>('repos');
  const date = BUILT ? new Date(BUILT) : null;
  const search = async () => {
    if (!navigator.onLine) { setState('sans-reponse'); return; }
    setState('cherche');
    const late = new Promise<null>((resolve) => { window.setTimeout(() => resolve(null), LONG_MS); });
    const found = await Promise.race([installNewest().catch(() => null), late]);
    if (found !== true) setState(found === false ? 'derniere' : 'sans-reponse');      // true: the page reloads
  };
  return (
    <section className="qa-card mt-4" aria-labelledby="qa-version">
      <h2 className="qa-h2" id="qa-version">Version de l'app</h2>
      {date !== null && (
        <p className="mt-2 text-[15px] leading-relaxed">
          {date.toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' })}, {date.toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' })}
        </p>
      )}
      <button type="button" className="qa-btn qa-btn-secondary mt-4" onClick={() => void search()} disabled={state === 'cherche'}>
        Chercher une mise à jour
      </button>
      <p className="qa-hint mt-2" role="status">{state === 'repos' ? '' : SAID[state]}</p>
    </section>
  );
}
