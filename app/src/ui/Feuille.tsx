// What opens beside or over the page: a sheet (from the bottom on a phone, a column on the right from 1024 px) or a small
// dialog in the middle, for a question that must be answered. The browser's own <dialog>: the page behind is out of reach,
// Échap closes, and the focus goes back where it was.
//
//   {ouvert && <Feuille titre="Raccourcis" onClose={() => setOuvert(false)}>…</Feuille>}

import { useEffect, useId, useRef, type ReactNode } from 'react';
import { Icon } from './icons';

export function Feuille({ titre, forme = 'feuille', onClose, pied, children }:
  { titre: ReactNode; forme?: 'feuille' | 'dialogue'; onClose: () => void; pied?: ReactNode; children: ReactNode }) {
  const dialog = useRef<HTMLDialogElement>(null);
  const id = useId();
  const close = useRef(onClose);
  close.current = onClose;

  useEffect(() => {
    const element = dialog.current;
    if (!element) return undefined;
    const before = document.activeElement as HTMLElement | null;
    if (!element.open) element.showModal();
    // The page behind keeps its place.
    const { overflow } = document.documentElement.style;
    document.documentElement.style.overflow = 'hidden';
    return () => {
      document.documentElement.style.overflow = overflow;
      if (element.open) element.close();
      if (before?.isConnected) before.focus({ preventScroll: true });
    };
  }, []);

  return (
    <dialog ref={dialog} className="qa-feuille" data-forme={forme} aria-labelledby={id}
      onCancel={(event) => { event.preventDefault(); close.current(); }}
      onClick={(event) => { if (event.target === dialog.current) close.current(); }}>
      {/* The panel fills the dialog: a press on the dialog itself is a press outside. */}
      <div className="qa-feuille-panneau">
        <header className="qa-feuille-tete">
          <h2 id={id} tabIndex={-1}>{titre}</h2>
          <button type="button" className="qa-icon-btn" aria-label="Fermer" onClick={() => close.current()}><Icon name="close" size={22} /></button>
        </header>
        <div className="qa-feuille-corps">{children}</div>
        {pied && <footer className="qa-feuille-pied">{pied}</footer>}
      </div>
    </dialog>
  );
}
