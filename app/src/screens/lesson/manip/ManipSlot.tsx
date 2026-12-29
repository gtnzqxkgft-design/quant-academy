// The place of the figure in a « manipuler » card: its script is loaded when a chapter that has one opens
// (Lesson.tsx), so that it is there when the card comes; until then the room is kept.

import { useCallback, useEffect, useState, type ComponentType } from 'react';
import type { ChapterContent } from '../../../content/types';
import { roomFor } from '../../../engine/manip/heights';
import type { ManipProps } from './Manip';
import './carte.css';

let loaded: ComponentType<ManipProps> | null = null;

function load(): Promise<ComponentType<ManipProps>> {
  return import('./Manip').then((module) => {
    loaded = module.Manip;
    return module.Manip;
  });
}

export function preloadManip(chapter: ChapterContent): void {
  if (loaded === null && chapter.sections.some((section) => section.cards.some((card) => card.manip))) void load().catch(() => undefined);
}

export function ManipSlot(props: ManipProps) {
  const [Figure, setFigure] = useState<ComponentType<ManipProps> | null>(() => loaded);
  const [failed, setFailed] = useState(false);
  const fetchIt = useCallback(() => {
    setFailed(false);
    load().then((component) => setFigure(() => component)).catch(() => setFailed(true));
  }, []);
  useEffect(() => { if (Figure === null) fetchIt(); }, [Figure, fetchIt]);
  if (Figure) return <Figure {...props} />;
  return (
    <div className="qa-manip-room" style={{ minHeight: roomFor(props.spec, window.innerHeight) }} aria-busy={!failed}>
      {failed && (
        <>
          <p className="qa-hint">La figure n'a pas pu être chargée. La question se comprend aussi sans elle.</p>
          <button type="button" className="qa-btn qa-btn-secondary mt-3" onClick={fetchIt}>Réessayer</button>
        </>
      )}
    </div>
  );
}
