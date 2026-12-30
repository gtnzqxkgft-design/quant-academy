// The last error of a notion, as a teacher keeps it: the question, what the student answered, and why it is not that.

import { Fragment, useEffect, useState } from 'react';
import type { Question } from '../../content/types';
import { loadPractice, loadQuiz } from '../../content/loader';
import { checkAnswers, keyLines, nudge, solutionHtml } from '../../engine/lesson/attempt';
import type { Essai, Ligne } from '../../engine/notebook/notebook';
import { CodeBlock } from '../../ui/CodeBlock';
import { Html } from '../../ui/Html';
import { Icon } from '../../ui/icons';
import { KeyLines } from '../lesson/KeyLines';
import { givenParts } from '../work/Paper';

const DATE = new Intl.DateTimeFormat('fr-FR', { day: 'numeric', month: 'long' });
const WHERE: Record<Essai['ou'], string> = { lecon: 'dans la leçon', pratique: 'dans un exercice', revision: 'en révision', quiz: 'au quiz' };

/** « Le 28 décembre, en révision ». */
export const whenSaid = (e: Essai): string => `Le ${DATE.format(new Date(e.ts))}, ${WHERE[e.ou]}`;

/** `undefined`: on its way; `null`: the question no longer exists, or the file is not on this device. */
function useMissed(line: Ligne): Question | null | undefined {
  const { chapter } = line.meta;
  const { item, ou } = line.erreur;
  const [found, setFound] = useState<Question | null | undefined>(undefined);
  useEffect(() => {
    let alive = true;
    const load = ou === 'quiz' ? loadQuiz(chapter) : loadPractice(chapter);
    load.then((file) => { if (alive) setFound(file.questions[item] ?? null); }).catch(() => { if (alive) setFound(null); });
    return () => { alive = false; };
  }, [chapter, item, ou]);
  return found;
}

export function Mistake({ line }: { line: Ligne }) {
  const question = useMissed(line);
  const { erreur } = line;
  if (question === undefined) return <div className="qa-carnet-faute" aria-busy="true"><div className="qa-skeleton h-16" /></div>;
  if (!question || !erreur.raw) return <p className="qa-hint mt-3">{whenSaid(erreur)}.</p>;
  const outcome = checkAnswers(question, erreur.raw);
  // Of a question in several parts, only the ones missed.
  const missed = question.parts.filter((part) => outcome.result.parts.some((r) => r.part_id === part.id && r.status !== 'correct'));
  const several = question.parts.length > 1;
  const given = givenParts({ ...question, parts: missed }, erreur.raw);
  if (given.length === 0) return <p className="qa-hint mt-3">{whenSaid(erreur)}.</p>;
  // The words of the recognised error only: a hint or a general advice would say nothing of this answer.
  const said = outcome.counted && outcome.verdict === 'incorrect' ? nudge(question, outcome.result, erreur.raw) : null;
  const words = said && said.hint === null && said.html ? said.html : null;
  return (
    <div className="qa-carnet-faute">
      <p className="qa-hint">{whenSaid(erreur)}{erreur.sur ? ', en étant sûr' : ''}</p>
      <div className="qa-carnet-deux">
      <div className="qa-carnet-enonce">
        <Html html={question.enonce_html} className="qa-prose" />
        {several && missed.map((part) => (
          <div key={part.id} className="qa-part-head mt-2"><span className="qa-part-id">{part.id})</span><Html html={part.enonce_html} className="qa-prose" /></div>
        ))}
      </div>
      <div>
      <div className="qa-carnet-dit" data-tone="retry">
        <b>Ta réponse</b>
        <div>{given.map((part, k) => <Fragment key={k}>{k > 0 && ' ; '}{part}</Fragment>)}</div>
      </div>
      {words && (
        <div className="qa-carnet-dit">
          <b>Le prof</b>
          <Html html={words} className="qa-prose" />
        </div>
      )}
      </div>
      </div>
      <details className="qa-carnet-solution">
        <summary>Voir la solution<Icon name="chevron-down" size={16} /></summary>
        {question.parts[0]?.programme ? <CodeBlock code={question.parts[0].programme.corrige} caption="Un programme juste" /> : <KeyLines keys={keyLines(question)} className="mt-1" />}
        <Html html={solutionHtml(question)} className="qa-prose mt-2" />
      </details>
    </div>
  );
}
