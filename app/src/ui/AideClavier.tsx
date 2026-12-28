// « ? »: the keys that work on the screen in front of the student, then those of every screen.

import { useState } from 'react';
import { Touche, raccourcisPoses } from './clavier';
import { Feuille } from './Feuille';

export function AideClavier({ onClose }: { onClose: () => void }) {
  const [groupes] = useState(raccourcisPoses);       // what is behind the sheet when it opens
  return (
    <Feuille titre="Raccourcis clavier" onClose={onClose}>
      {groupes.map(({ groupe, lignes }) => (
        <section key={groupe} className="qa-aide">
          <h3>{groupe}</h3>
          <dl>
            {lignes.map(({ touches, description }) => (
              <div key={description}>
                <dt>{touches.map((t) => <Touche key={t} t={t} toujours />)}</dt>
                <dd>{description}</dd>
              </div>
            ))}
          </dl>
        </section>
      ))}
      <p className="qa-hint mt-4">Dans un champ, les lettres et les chiffres s'écrivent normalement.</p>
    </Feuille>
  );
}
