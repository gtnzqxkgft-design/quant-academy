// On every screen: this device could not write what the student just did (no room left, most of the time). Said at
// once, at the top of the page, with one button to try again; the lesson goes on meanwhile (store/unsaved.ts).

import { useState } from 'react';
import { ANSWER_KINDS, onlyHere, retryUnsaved, testAnswers, useUnsaved, type Unsaved } from '../store/unsaved';
import { plural } from './format';
import { Icon } from './icons';
import './unsaved.css';

const T = '\u202f';                                // thin space before « : ; ? ! »

/** The last things done, with their verb: ['ta dernière réponse n'est', 'enregistrée']. */
export function lastDone(answers: number): [string, string] {
  if (answers === 0) return ['tes derniers changements ne sont', 'enregistrés'];
  return answers === 1 ? ['ta dernière réponse n\'est', 'enregistrée'] : [`tes ${plural(answers, 'dernière réponse', 'dernières réponses')} ne sont`, 'enregistrées'];
}

export function unsavedWords(state: Unsaved): string {
  const left = onlyHere(state);
  const test = testAnswers(state) > 0;                          // answers of a module test: never online, only in this page
  const count = (left.length > 0 ? left : state.events).filter((event) => ANSWER_KINDS.includes(event.kind)).length;
  const [what, verb] = lastDone(count);
  const why = state.full ? 'Cet appareil n\'a plus de place' : 'Cet appareil n\'arrive plus à enregistrer';
  const next = state.full ? 'Libère de la place, puis réessaie' : 'Réessaie';
  if (state.events.length === 0) return `${why}${T}: tes dernières réponses au test en cours ne sont pas enregistrées. ${next} sans fermer l'app.`;
  if (left.length > 0) return `${why}${T}: ${what} pas ${verb}. ${test ? 'Tes réponses au test en cours non plus. ' : ''}${next} sans fermer l'app.`;
  const online = `${why}${T}: ${what} pas ${verb} ici, mais ton compte en ligne ${count === 1 ? 'l\'a' : 'les a'} bien.`;
  return test ? `${online} Il n'a pas tes réponses au test en cours. ${next} sans fermer l'app.` : `${online} ${next}.`;
}

export function UnsavedNotice() {
  const state = useUnsaved();
  const [busy, setBusy] = useState(false);
  const [again, setAgain] = useState(false);
  if (state.events.length === 0 && testAnswers(state) === 0) return null;
  const retry = async () => {
    setBusy(true);
    setAgain(false);
    setAgain(!await retryUnsaved());
    setBusy(false);
  };
  return (
    <div className="qa-unsaved" data-unsaved={onlyHere(state).length} data-unsaved-test={testAnswers(state)}>
      <Icon name="alert" size={20} />
      <div className="flex-1 min-w-0">
        <p role="alert">{unsavedWords(state)}</p>
        <p role="status" className={again ? 'qa-hint mt-1' : 'sr-only'}>{again ? 'Toujours pas possible.' : ''}</p>
      </div>
      <button type="button" className="qa-btn qa-btn-secondary flex-none" onClick={() => void retry()} disabled={busy}>{busy ? 'Un instant…' : 'Réessayer'}</button>
    </div>
  );
}
