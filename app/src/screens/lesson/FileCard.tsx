// « Fichier » : a spreadsheet file to download, the work to do in the student's own program, then the typed answer that
// only a right work gives (V2.md §3.3). It can be put off (« Je le ferai plus tard »): a phone in the metro has no
// spreadsheet. The question counts for its notion, whether it is answered in the lesson or later, from the list.

import { useRef } from 'react';
import type { CardFile } from '../../content/types';
import { question as findQuestion } from '../../engine/lesson/plan';
import { append, workSaid } from '../../store/events';
import { useWork } from '../../store/useWorks';
import { ActionBar } from '../../ui/ActionBar';
import { FileOffer } from '../../ui/FileOffer';
import { After, CardFrame, continueAction, EMPTY_QUESTION, refOf, type CardProps } from './cards';
import { useQuestionRun } from './useQuestionRun';

export const LATER = 'Je le ferai plus tard';
/** Leaving a work already done: back to the list, or on with the lesson. */
export const leaveLabel = (away: boolean) => (away ? 'Fermer' : 'Continuer');

export function FileCard({ chapter, card, domains, onNext, file, away = false }: CardProps & { file: CardFile }) {
  const q = findQuestion(chapter, card.ref) ?? EMPTY_QUESTION;
  const ref = refOf(chapter, card, away);
  const run = useQuestionRun(q, {
    card: ref, kp: card.kp, confiance: !!card.confiance, closesCard: true, carte: 'fichier', autoFocus: false,
  });
  const record = useWork(chapter, card.id);
  const startedAt = useRef(performance.now());
  const done = record?.etat === 'fait';
  const later = () => {
    if (done) return onNext();
    void append(workSaid(ref, 'fichier', { etat: 'reporte' }, Math.round(performance.now() - startedAt.current)));
    return onNext();
  };
  return (
    <>
      <CardFrame card={card} domains={domains}>
        {record?.etat === 'reporte' && !run.closed && !away && (
          <p className="qa-hint mt-3">Reporté{'\u202f'}: tu le retrouves aussi dans « Moi », à faire hors de l'app.</p>
        )}
        <FileOffer file={file} />
        <div className="qa-after">
          <p className="qa-section-label mb-3">Ce que donne ton tableur</p>
          {run.view}
        </div>
        {run.closed && card.corrige && <div className="qa-after"><FileOffer file={card.corrige} title="Le classeur corrigé" how={false} /></div>}
        {run.closed && <After label="À retenir" html={card.apres_html} />}
      </CardFrame>
      <ActionBar sheet={run.sheet} secondary={run.closed ? null : { label: done ? leaveLabel(away) : LATER, onClick: later }}
        primary={run.closed ? continueAction(() => onNext({ hadError: run.hadError })) : run.primary} />
    </>
  );
}
