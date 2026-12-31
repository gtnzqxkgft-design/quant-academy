// The head of the exercises and of the quiz of a chapter: the plate of its subject, as in the library.

import { Link } from 'wouter';
import type { ReactNode } from 'react';
import type { ChapterInfo, ModuleInfo } from '../../content/types';
import { Couverture } from '../../ui/Couverture';
import { Dessin, dessinDe } from '../../ui/Dessin';
import { Drawing, inkOf } from '../library/Cover';
import '../../ui/library.css';

export function WorkHead({ title, info, children }: { title: string; info: { module: ModuleInfo; chapter: ChapterInfo }; children?: ReactNode }) {
  const { module, chapter } = info;
  const image = dessinDe(chapter);
  return (
    <header className="qa-modhead qa-workhead mb-5" data-dessin={image ? '' : undefined} style={inkOf(module.domain)}>
      {image ? <Dessin src={image} tot /> : (
        <>
          <Couverture matiere={module.domain} trame />
          <Drawing names={[module.id, module.departement, module.domain]} className="qa-modhead-art" />
        </>
      )}
      <div className="qa-modhead-corps">
      <p className="qa-workhead-module">{module.titre}</p>
      <h1 className="qa-modhead-title">{title}</h1>
      <p className="qa-modhead-more"><Link href={`/lecon/${chapter.id}`} className="underline underline-offset-2">{chapter.titre}</Link></p>
      {children && <p className="qa-modhead-meta">{children}</p>}
      </div>
    </header>
  );
}
