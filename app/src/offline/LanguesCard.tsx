// « Garder le chinois » in Moi (docs/quant_academy/LANGUES.md): whether the lessons and the sounds open without the network, the
// button to download or to try again; then who said and wrote what is heard, and under which licence.

import { useEffect, useState, useSyncExternalStore } from 'react';
import type { LangueInfo } from '../content/langues';
import { useLangue } from '../screens/langues/donnees';
import { ProgressBar } from '../ui/bits';
import { Html } from '../ui/Html';
import { Icon } from '../ui/icons';
import { askLangues, languesState, lookAgain, onLangues, type LanguesState } from './langues';
import { megabytes } from './words';
import './courses.css';

const T = '\u202f';

const TROUBLES: Record<NonNullable<LanguesState['trouble']>, string> = {
  offline: 'Pas de réseau. Le téléchargement reprend quand il revient, si l\'app est ouverte.',
  silence: 'Le site ne répond pas. L\'app réessaie toute seule tant qu\'elle est ouverte.',
  page: 'Le réseau a répondu autre chose que le cours, sans doute une page de connexion ou de blocage. Essaie avec un autre réseau.',
  absent: 'Le cours a changé sur le site. Ferme l\'app et ouvre-la de nouveau.',
  place: `Cet appareil n'a plus assez de place${T}: libères-en un peu, puis réessaie.`,
};
const WAITS: Record<NonNullable<LanguesState['wait']>, string> = {
  economie: `Ton appareil économise les données${T}: l'app attend le bouton.`,
  lent: `Le réseau est très lent${T}: l'app attend un meilleur réseau, ou le bouton.`,
  mobile: `Tu es sur le réseau mobile${T}: l'app attend un autre réseau, ou le bouton.`,
};

interface View { tone: 'ok' | 'wait' | 'off'; text: string; more: string; button: string; done: boolean }

/** The state in one sentence, what goes with it, and the button. */
export function languesWords(state: LanguesState, titre: string): View {
  const name = titre.toLocaleLowerCase('fr');
  if (!state.possible) {
    return { tone: 'off', done: false, button: '', text: `Ce navigateur ne peut pas garder le ${name}. Ouvre l'app dans un autre navigateur, et pas en navigation privée.`, more: '' };
  }
  if (state.total > 0 && state.here === state.total) {
    return { tone: 'ok', done: true, button: '', text: `Le ${name} est sur cet appareil, avec ses sons. Il s'ouvre sans réseau.`, more: `${megabytes(state.size).replace('moins', 'Moins')}.` };
  }
  const left = `Il reste ${megabytes(state.left)} à télécharger.`;
  if (state.busy) return { tone: 'wait', done: false, button: '', text: `Le ${name} arrive.`, more: left };
  const why = state.trouble !== null ? TROUBLES[state.trouble] : state.wait !== null ? WAITS[state.wait] : 'Il se télécharge tout seul quand l\'app est ouverte avec du réseau.';
  return {
    tone: state.trouble === null ? 'wait' : 'off', done: false, button: state.trouble !== null ? 'Réessayer' : `Garder le ${name}`,
    text: state.here > 0 ? `Une partie du ${name} est sur cet appareil.` : `Le ${name} n'est pas encore sur cet appareil.`, more: `${left} ${why}`,
  };
}

function Sources({ langue }: { langue: LangueInfo }) {
  return (
    <details className="qa-disclosure mt-3">
      <summary className="font-medium"><Icon name="chevron-right" size={17} className="qa-disclosure-mark" />Sources et licences</summary>
      <p className="qa-hint mt-2">« Pas encore relue », sous une phrase{T}: aucune personne de langue chinoise ne l'a encore vérifiée.</p>
      <ul className="mt-3 flex flex-col gap-3 text-[15px] leading-relaxed" data-sources={langue.sources.length}>
        {langue.sources.map((source) => (
          <li key={source.id}>
            <span className="block font-medium">{source.url ? <a href={source.url} target="_blank" rel="noreferrer" className="underline underline-offset-2">{source.titre}</a> : source.titre}</span>
            <span className="block">{source.auteurs}. {source.licence_url ? <a href={source.licence_url} target="_blank" rel="noreferrer license" className="underline underline-offset-2">{source.licence}</a> : source.licence}.</span>
            <Html as="span" html={source.usage_html ?? source.usage_md} className="qa-hint block" />
          </li>
        ))}
      </ul>
    </details>
  );
}

export function LanguesCard() {
  const langue = useLangue();
  const state = useSyncExternalStore(onLangues, languesState, languesState);
  const [asked, setAsked] = useState(false);
  const [said, setSaid] = useState('');
  useEffect(() => { void lookAgain().catch(() => undefined); }, []);
  if (!langue) return null;
  const view = languesWords(state, langue.titre);
  const busy = state.busy || asked;
  const all = async (): Promise<void> => {
    if (busy) return;
    setAsked(true);
    setSaid('');
    await askLangues().catch(() => undefined);
    setAsked(false);
    const after = languesWords({ ...languesState(), busy: false }, langue.titre);
    setSaid(`${after.text} ${after.more}`);
  };
  return (
    <section className="qa-card mt-4" aria-labelledby="qa-langues" data-langues={!state.read ? 'lecture' : view.done ? 'tout' : busy ? 'arrive' : 'reste'} data-trouble={state.trouble ?? ''}>
      <h2 className="qa-h2" id="qa-langues">{langue.titre} sur cet appareil</h2>
      {!state.read ? <div className="qa-skeleton mt-4 h-16" aria-hidden="true" /> : (
        <>
          <p className="qa-courses-state mt-3" data-tone={view.tone}>
            <Icon name={view.tone === 'ok' ? 'check' : view.tone === 'off' ? 'alert' : 'rewind'} size={19} strokeWidth={2} /><span>{view.text}</span>
          </p>
          {state.busy && state.total > 0 && <div className="mt-3"><ProgressBar value={state.here / state.total} label="Fichiers sur cet appareil" /></div>}
          {view.more !== '' && <p className="qa-hint mt-2">{view.more}</p>}
          {state.possible && !view.done && (
            <button type="button" className="qa-btn qa-btn-secondary mt-4" onClick={() => void all()} aria-disabled={busy} data-action="garder-chinois">
              {busy ? 'Un instant…' : view.button}
            </button>
          )}
        </>
      )}
      <Sources langue={langue} />
      <p role="status" className="sr-only">{said}</p>
    </section>
  );
}
