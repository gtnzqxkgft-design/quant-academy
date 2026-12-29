// What a program gave, and what is said of it: shared by the program to write (CodeAnswer.tsx) and the free try (TryIt.tsx).

import { Fragment } from 'react';
import { Html } from '../ui/Html';
import { lignes } from './dire';
import type { Dit, Piece } from './erreurs';
import type { Lancer } from './python';

/** A value given by a program. A text of several lines is shown on several lines. */
export function Valeur({ children }: { children: string }) {
  const text = lignes(children);
  return text === null ? <code className="qa-codeword">{children}</code> : <code className="qa-codeword qa-tests-lines">{text}</code>;
}

/** A word of code keeps the full stop or the comma that follows it: alone, it would start the next line. */
export function Phrase({ pieces }: { pieces: readonly Piece[] }) {
  return pieces.map((piece, k) => {
    const before = pieces[k - 1];
    const sign = (text: string) => /^[.,;)]/.test(text);
    if (typeof piece === 'string' && typeof before === 'object' && lignes(before.code) !== null && /^[.,;)]$/.test(piece)) return null;      // after a block, no lonely full stop
    if (typeof piece === 'string') return typeof before === 'object' && sign(piece) ? piece.slice(1) : piece;
    if (lignes(piece.code) !== null) return <Valeur key={k}>{piece.code}</Valeur>;
    const next = pieces[k + 1];
    const word = <code className="qa-codeword">{piece.code}</code>;
    return <Fragment key={k}>{typeof next === 'string' && sign(next) ? <span className="whitespace-nowrap">{word}{next[0]}</span> : word}</Fragment>;
  });
}

/** The sentences of a verdict, in the sheet or under the program. */
export function Explication({ dit }: { dit: Dit }) {
  const long = dit.phrase.some((piece) => typeof piece === 'object' && lignes(piece.code) !== null);      // on a phone, the question would be under the texts
  const question = dit.html !== null && <Html html={dit.html} className="qa-prose" />;
  return (
    <>
      {long && question}
      {dit.phrase.length > 0 && <p><Phrase pieces={dit.phrase} /></p>}
      {!long && question}
      {dit.suite.length > 0 && <p><Phrase pieces={dit.suite} /></p>}
      {dit.brut !== null && <p className="qa-python-says"><span className="sr-only">Message de Python{'\u202f'}: </span><code lang="en">{dit.brut}</code></p>}
      {dit.note !== null && <p className="qa-hint">{dit.note}</p>}
    </>
  );
}

export function Sortie({ lancer, appels }: { lancer: Lancer; appels: readonly string[] }) {
  const said = lancer.sortie.replace(/\n$/, '');
  return (
    <div className="qa-run qa-rise" data-etat={lancer.etat}>
      <p className="qa-section-label">Ce que Python affiche</p>
      {said === '' ? <p className="qa-hint mt-1">Rien.</p> : <pre className="qa-output mt-2" tabIndex={0}>{said}</pre>}
      {lancer.appels.length > 0 && (
        <ul className="qa-run-calls">
          {lancer.appels.map((result, k) => <li key={k}><code className="qa-codeword">{appels[k]}</code> donne <Valeur>{result}</Valeur></li>)}
        </ul>
      )}
    </div>
  );
}
