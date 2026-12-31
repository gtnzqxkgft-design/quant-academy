// The illustrations: one per chapter, one per module, one per word that a picture can say (academy/tools/illustrations.py).
// They say the subject, they carry no fact: empty alternative text. Without one, the drawing of the subject takes its place.

import { useState } from 'react';
import type { ChapterInfo, ModuleInfo } from '../content/types';
import { dessinUrl } from '../content/loader';

export const dessinDe = (chapter: ChapterInfo): string | null => (chapter.dessin ? dessinUrl(chapter.id, '_dessin', chapter.dessin) : null);

/** The picture of a module travels with its first chapter, so that the device keeps them together. */
export const couvertureDe = (module: ModuleInfo): string | null =>
  (module.dessin && module.chapitres[0] ? dessinUrl(module.chapitres[0].id, '_couverture', module.dessin) : null);

/** Not reached (no network, never kept): nothing is shown, the colour behind stays. */
export function Dessin({ src, className = '', tot = false }: { src: string; className?: string; tot?: boolean }) {
  const [lost, setLost] = useState<string | null>(null);
  return lost === src ? null
    : <img src={src} alt="" className={`qa-illus ${className}`} width={480} height={300} loading={tot ? 'eager' : 'lazy'} decoding="async" draggable={false} onError={() => setLost(src)} />;
}

const url = (svg: string): string => `data:image/svg+xml,${encodeURIComponent(svg)}`;
export const dessinSvg = (svg: string | undefined): string | null => (svg ? url(svg) : null);

/** The picture of a word or of a week of a language: it comes whole with the week, so it is there without network. */
export function Vignette({ svg, className = '', ...data }: { svg: string; className?: string; [data: `data-${string}`]: string | undefined }) {
  return <img src={url(svg)} alt="" className={`qa-illus ${className}`} decoding="async" draggable={false} {...data} />;
}
