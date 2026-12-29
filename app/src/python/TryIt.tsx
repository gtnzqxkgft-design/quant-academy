// « Modifie-le et lance-le »: a program already seen, free to change and to run. Nothing is counted nor kept, and nothing is offered while
// Python is not on the device. A program of the student's own (`mine`) can also be copied, to be kept elsewhere or taken to a computer.

import { useEffect, useId, useState, useSyncExternalStore } from 'react';
import type { Programme } from '../content/types';
import { coursesState, lookAgain, onCourses } from '../offline/courses';
import { Icon } from '../ui/icons';
import { CodeEditor } from './CodeEditor';
import { stop } from './python';
import { Explication, Phrase, Sortie } from './Sortie';
import { useLancer } from './useLancer';
import { usePython } from './usePython';

/** Puts a program in the clipboard of the device. */
function Copy({ code }: { code: string }) {
  const [copied, setCopied] = useState<boolean | null>(null);
  useEffect(() => setCopied(null), [code]);
  const copy = async () => {
    try {
      await navigator.clipboard.writeText(code.replace(/\n*$/, '\n'));
      setCopied(true);
    } catch {
      setCopied(false);                            // refused by the device, or a page without https
    }
  };
  return (
    <>
      <button type="button" className="qa-btn qa-btn-secondary" onClick={() => void copy()} data-action="copier">
        <Icon name={copied ? 'check' : 'copy'} size={18} />{copied ? 'Copié' : 'Copier'}
      </button>
      <span className="sr-only" role="status">{copied ? 'Programme copié' : ''}</span>
      {copied === false && <p className="qa-hint">La copie est refusée ici. Appuie longuement sur le programme, puis « Tout sélectionner ».</p>}
    </>
  );
}

export function TryIt({ code, programme = null, mine = false }: { code: string; programme?: Programme | null; mine?: boolean }) {
  const here = useSyncExternalStore(onCourses, coursesState, coursesState).python.ready;
  const [open, setOpen] = useState(false);
  useEffect(() => { void lookAgain().catch(() => undefined); }, []);
  if (!here && !open && !mine) return null;
  if (open) return <Open code={code} programme={programme} mine={mine} />;
  return (
    <div className="qa-try-acts">
      {here && (
        <button type="button" className="qa-btn qa-btn-secondary" onClick={() => setOpen(true)} data-action="modifier">
          <Icon name="code" size={18} />Modifie-le et lance-le
        </button>
      )}
      {mine && <Copy code={code} />}
    </div>
  );
}

function Open({ code, programme, mine }: { code: string; programme: Programme | null; mine: boolean }) {
  const id = useId();
  const [source, setSource] = useState(code.replace(/\n*$/, '\n'));
  const { seen, running, slow, launch, appels, clear } = useLancer(programme, source);
  const python = usePython(true, code);
  const stopping = slow && python.etat === 'ici';
  return (
    <div className="qa-try qa-rise" data-python={python.etat}>
      <p className="qa-section-label mt-5">Change ce que tu veux, puis lance. Rien n'est compté.</p>
      <CodeEditor id={id} value={source} onChange={(text) => { setSource(text); clear(); }} locked={running} marked={seen?.dit?.ligne ?? null} />
      <div className="qa-try-acts">
        <button type="button" className="qa-btn qa-btn-secondary" data-action="lancer" onClick={() => (stopping ? stop() : void launch())}
          disabled={python.etat !== 'ici' && python.etat !== 'demarre'}>
          {stopping ? 'Arrêter' : running && python.etat === 'demarre' ? 'Python démarre…' : 'Lancer'}
        </button>
        {mine && <Copy code={source} />}
      </div>
      {python.titre !== '' && <p className="qa-notice"><Icon name="help" size={18} /><span>{python.titre} {python.texte}</span></p>}
      {seen?.dit && <div className="qa-program-said" role="status"><p className="qa-section-label">{seen.dit.titre}</p><Explication dit={seen.dit} /></div>}
      {seen?.warning && <p className="qa-notice"><Icon name="alert" size={18} /><span><Phrase pieces={seen.warning} /></span></p>}
      {seen && <Sortie lancer={seen.lancer} appels={appels} />}
    </div>
  );
}
