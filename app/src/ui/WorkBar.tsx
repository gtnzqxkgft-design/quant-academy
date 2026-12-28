// Top bar of a work screen (reviews, practice, quiz): close, progress (when there is one), where you are. Same look as
// the lesson bar.

import { useEffect, useState, type ReactNode } from 'react';
import { Link } from 'wouter';
import { useHauteur } from './ecran';
import { Icon } from './icons';

export function WorkBar({ closeHref = '/', onClose, closeLabel, value, progressLabel, sub, end }:
  { closeHref?: string; onClose?: () => void; closeLabel: string; value?: number; progressLabel?: string; sub: ReactNode;
    end?: ReactNode }) {
  const [scrolled, setScrolled] = useState(false);
  const height = useHauteur('--qa-haut');
  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 4);
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
    return () => window.removeEventListener('scroll', onScroll);
  }, []);
  const v = value === undefined ? null : Math.max(0, Math.min(1, value));
  return (
    <div className="qa-lessonbar" ref={height} data-scrolled={scrolled ? 'true' : undefined}>
      <div className="qa-lessonbar-inner">
        {onClose ? (
          <button type="button" className="qa-icon-btn" aria-label={closeLabel} onClick={onClose}><Icon name="close" size={22} /></button>
        ) : (
          <Link href={closeHref} className="qa-icon-btn" aria-label={closeLabel}><Icon name="close" size={22} /></Link>
        )}
        {v === null ? <span className="flex-1" /> : (
          <div className="qa-segs" role="progressbar" aria-label={progressLabel} aria-valuemin={0} aria-valuemax={100}
            aria-valuenow={Math.round(v * 100)}>
            <span className="qa-seg" data-current="true" style={{ flexGrow: 1, flexBasis: 0 }}><i style={{ width: `${v * 100}%` }} /></span>
          </div>
        )}
        <span />
      </div>
      <div className="qa-lesson-sub">
        <span>{sub}</span>
        <span className="qa-lesson-sub-end">{end}</span>
      </div>
    </div>
  );
}
