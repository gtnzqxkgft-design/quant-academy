// What the Studio offers: the engine that questions a PDF, then the experiments by theme. A menu on a phone, a column on a wide screen.

import { Link, useLocation } from 'wouter';
import { Icon } from '../../ui/icons';
import { EXPERIENCES } from './experiences';

export const DOCUMENT = 'document';
const RAYONS = [
  { theme: 'Le moteur', liens: [{ id: DOCUMENT, titre: 'Interroger un PDF' }] },
  ...[...new Set(EXPERIENCES.map((one) => one.theme))].map((theme) => ({ theme: theme as string, liens: EXPERIENCES.filter((e) => e.theme === theme).map(({ id, titre }) => ({ id, titre })) })),
];

export function Liste({ current }: { current: string }) {
  const [, navigate] = useLocation();
  return (
    <nav className="qa-studio-liste" aria-label="Studio">
      <p className="qa-studio-nom"><Icon name="code" size={20} />Studio</p>
      <label className="qa-studio-choix">
        <span className="sr-only">Choisir ce que tu ouvres</span>
        <select value={current} onChange={(event) => navigate(`/studio/${event.target.value}`)}>
          {RAYONS.map(({ theme, liens }) => (
            <optgroup key={theme} label={theme}>{liens.map((e) => <option key={e.id} value={e.id}>{e.titre}</option>)}</optgroup>
          ))}
        </select>
      </label>
      <div className="qa-studio-rayons">
        {RAYONS.map(({ theme, liens }) => (
          <section key={theme}>
            <h2>{theme}</h2>
            <ul>{liens.map((e) => <li key={e.id}><Link href={`/studio/${e.id}`} aria-current={e.id === current ? 'page' : undefined}>{e.titre}</Link></li>)}</ul>
          </section>
        ))}
      </div>
    </nav>
  );
}
