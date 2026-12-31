// The line that says a newer version of the app is on its way, or ready. Most of the time the app moves on by itself before it can
// be read (ui/pwa.ts); on a slow network, or with a field half filled, it answers « pourquoi je vois encore l'ancienne ? ».

import { useEffect, useState } from 'react';
import { avancee, installNewest, onApp, type Avancee } from './pwa';

const PATIENCE_MS = 1_200;                   // a version that comes faster than this is not worth a word

export function Maj() {
  const [etat, setEtat] = useState<Avancee>('rien');
  const [change, setChange] = useState(false);
  useEffect(() => {
    let timer: ReturnType<typeof setTimeout> | undefined;
    const look = () => { clearTimeout(timer); timer = setTimeout(() => setEtat(avancee()), PATIENCE_MS); };
    look();
    const stop = onApp(look);
    return () => { clearTimeout(timer); stop(); };
  }, []);
  if (etat === 'rien') return null;
  const now = () => { setChange(true); void installNewest().catch(() => false).then((done) => { if (!done) setChange(false); }); };
  return (
    <div className="qa-maj" role="status">
      <span>{etat === 'arrive' ? 'Nouvelle version en téléchargement…' : 'Une nouvelle version est prête.'}</span>
      {etat === 'prete' && <button type="button" onClick={now} disabled={change}>{change ? 'Un instant…' : 'Mettre à jour'}</button>}
    </div>
  );
}
