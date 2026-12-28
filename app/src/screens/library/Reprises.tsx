// What is begun, one row each: the plate, where he is in it, and the button that goes back to the lesson.

import { Link } from 'wouter';
import { understood } from '../../store/learner';
import { isClosed, type Work } from '../../store/next';
import { shortTitle } from '../../ui/format';
import { Icon } from '../../ui/icons';
import { Plaque } from './Cover';
import type { Book } from './library';

/** A dot by chapter: done, the one he is in, those left. The same is said in words next to it. */
export function Pas({ book, work }: { book: Book; work?: Work }) {
  const at = book.chapters.findIndex((chapter) => chapter.id === book.next?.id);
  const done = (k: number) => (work ? isClosed(work, book.chapters[k]!.id) || understood(work.learner, book.chapters[k]!.id) : k < at);
  return <span className="qa-pas" aria-hidden="true">{book.chapters.map((chapter, k) => <i key={chapter.id} data-etat={k === at ? 'ici' : done(k) ? 'fait' : 'a-faire'} />)}</span>;
}

export function Reprises({ books, work }: { books: readonly Book[]; work: Work }) {
  return (
    <ul className="qa-reprises">
      {books.map((book) => {
        const at = book.chapters.findIndex((chapter) => chapter.id === book.next?.id);
        return (
          <li key={book.module.id} className="qa-reprise" data-reprise={book.module.id}>
            <Plaque module={book.module} grande />
            <div className="flex-1 min-w-0">
              <Link href={`/cours/${book.module.id}`} className="qa-reprise-titre">{shortTitle(book.module.titre)}</Link>
              <p className="qa-hint">{book.next ? `Chapitre ${at + 1}\u202f: ${book.next.titre}` : ''}</p>
              <Pas book={book} work={work} />
            </div>
            {book.next && <Link href={`/lecon/${book.next.id}`} className="qa-jouer" aria-label={`Continuer ${book.next.titre}`}><Icon name="play" size={20} /></Link>}
          </li>
        );
      })}
    </ul>
  );
}
