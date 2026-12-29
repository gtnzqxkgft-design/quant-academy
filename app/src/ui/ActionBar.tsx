// The bottom of a card: the feedback sheet that rises from the bottom, and one main button
// (Entrée = Vérifier, then Continuer; flèche droite = Continuer).

import { createContext, useContext, useEffect, useRef, useState, type ReactNode } from 'react';
import { useHauteur } from './ecran';
import { Icon } from './icons';
import './accueil.css';

export interface Action {
  label: string;
  onClick: () => void;
  disabled?: boolean;
  arrow?: boolean;            // the right arrow key triggers it too (Continuer)
  settle?: boolean;           // ignored for a moment after the bar appears (SETTLE_MS)
  choix?: Choix;              // in place of the button: one touch answers and does it. Entrée goes to the first one
}

/** « Valide avec ta confiance »: the answer is checked by saying how sure one is, in one gesture. */
export interface Choix { titre: string; options: readonly { id: string; label: string; onClick: () => void }[] }

/** A button that takes the place of the one just pressed ignores this long: the second tap of a double tap (or a second
 * Entrée) was meant for the one before, and would leave a verdict unread. */
export const SETTLE_MS = 450;

/** « Précédente », given by the lesson to the bar of its cards. */
export const BackContext = createContext<(() => void) | null>(null);

export function ActionBar({ sheet, primary, secondary }: { sheet?: ReactNode; primary: Action; secondary?: Action | null }) {
  const [settled, setSettled] = useState(false);
  const goBack = useContext(BackContext);
  const height = useHauteur('--qa-action');            // what is read or typed stops clear of it (styles.css)
  const wait = (action: Action | null | undefined): boolean => !settled && action?.settle === true;
  const ref = useRef(primary);
  ref.current = wait(primary) ? { ...primary, disabled: true } : primary;

  useEffect(() => {
    const id = window.setTimeout(() => setSettled(true), SETTLE_MS);
    return () => window.clearTimeout(id);
  }, []);

  useEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      if (event.defaultPrevented || event.altKey || event.metaKey && event.key !== 'Enter') return;
      const target = event.target as HTMLElement | null;
      const tag = target?.tagName;
      const action = ref.current;
      if (event.key === 'Enter') {
        if (tag === 'BUTTON' || tag === 'A') return;                      // the focused control handles it
        if (tag === 'TEXTAREA' && !(event.ctrlKey || event.metaKey)) return; // a new line in the output
        if (action.disabled) return;
        event.preventDefault();
        action.onClick();
      } else if (event.key === 'ArrowRight' && action.arrow && !action.disabled) {
        if (tag === 'INPUT' || tag === 'TEXTAREA') return;
        event.preventDefault();
        action.onClick();
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, []);

  return (
    <div className="qa-actionbar" ref={height}>
      <div className="qa-actionbar-keys" />{/* the keys of the program being typed: src/python/CodeEditor.tsx */}
      {sheet}
      <div className="qa-actionbar-row" data-retour={goBack ? 'true' : undefined}>
        {goBack && (
          <button type="button" className="qa-back qa-back-bas" onClick={goBack} aria-label="Carte précédente" title="Carte précédente (flèche gauche)">
            <Icon name="arrow-left" size={20} strokeWidth={2} />
          </button>
        )}
        {secondary && (
          <button type="button" className="qa-btn qa-btn-secondary" disabled={secondary.disabled}
            aria-disabled={wait(secondary) || undefined} onClick={() => { if (!wait(secondary)) secondary.onClick(); }}>
            {secondary.label}
          </button>
        )}
        {primary.choix ? (
          <div className="qa-confiance" role="group" aria-labelledby="qa-confiance">
            <span id="qa-confiance">{primary.choix.titre}</span>
            <div>
              {primary.choix.options.map((one) => (
                <button key={one.id} type="button" disabled={primary.disabled} data-confiance={one.id} onClick={one.onClick}>{one.label}</button>
              ))}
            </div>
          </div>
        ) : <button type="button" className="qa-btn qa-btn-primary" disabled={primary.disabled} data-primary="true"
          aria-disabled={wait(primary) || undefined} onClick={() => { if (!wait(primary)) primary.onClick(); }}>
          {primary.label}
        </button>}
      </div>
    </div>
  );
}

export type SheetTone = 'ok' | 'retry' | 'neutral';

export function Sheet({ tone, verdict, children, note }: { tone: SheetTone; verdict?: string; children?: ReactNode; note?: ReactNode }) {
  return (
    <div className="qa-sheet" data-tone={tone} role="status" aria-live="polite">
      {verdict && (
        <div className="qa-sheet-verdict">
          {tone === 'ok' && <i><Icon name="check" size={20} strokeWidth={2.75} className="qa-check-draw" /></i>}
          {tone === 'retry' && <i><Icon name="rewind" size={20} strokeWidth={2.25} /></i>}
          <span>{verdict.replace(/\.$/, '')}</span>
        </div>
      )}
      {children && <div className="qa-sheet-body">{children}</div>}
      {note && <div className="qa-sheet-note">{note}</div>}
    </div>
  );
}
