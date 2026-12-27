// The way to « À faire hors de l'app » (screens/Works.tsx): one quiet line, with how many works wait. On Aujourd'hui it
// shows only when something was put off; in Moi (`always`), as soon as the student has met one.

import { Link } from 'wouter';
import { useWorks } from '../../store/useWorks';
import { plural } from '../../ui/format';
import { Icon } from '../../ui/icons';
import { useManifest } from '../Today';

export function WorksRow({ always = false, className = '' }: { always?: boolean; className?: string }) {
  const { manifest } = useManifest();
  const works = useWorks(manifest);
  const todo = works?.todo.length ?? 0;
  const done = works?.done.length ?? 0;
  if (todo === 0 && !(always && done + (works?.rewritten.length ?? 0) > 0)) return null;
  return (
    <Link href="/travaux" className={`qa-review-row ${className}`} data-works={todo}>
      <span className="qa-block-icon" aria-hidden="true"><Icon name="checklist" size={20} /></span>
      <span className="flex-1 min-w-0">
        <span className="qa-row-title block">À faire hors de l'app</span>
        <span className="qa-row-meta block">
          {[todo > 0 ? plural(todo, 'travail reporté', 'travaux reportés') : null, always && done > 0 ? plural(done, 'fait') : null].filter(Boolean).join(' · ') || 'Un chapitre a été réécrit'}
        </span>
      </span>
      <Icon name="chevron-right" size={18} className="text-ink-2 flex-none" />
    </Link>
  );
}
