// End of a section and end of the chapter: what was right the first time, the notions to review (in
// words), what comes next. Facts only.

import { useContext, useEffect, useMemo, useSyncExternalStore } from 'react';
import { Link } from 'wouter';
import type { ChapterContent } from '../../content/types';
import type { ChapterEntry } from '../../content/loader';
import { coursesState, lookAgain, onCourses } from '../../offline/courses';
import { allCardIds, notionTitle, sectionCardIds } from '../../engine/lesson/plan';
import { choiceQuery, exerciseOf, sectionExercises } from '../../engine/lesson/surLeChamp';
import { notionsToReview, type ChapterProgress } from '../../store/derive';
import { useEvents, useLearner } from '../../store/useLearner';
import { deriveWorks } from '../../store/works';
import { ActionBar } from '../../ui/ActionBar';
import { PauseOffer } from '../../ui/Pause';
import { Html } from '../../ui/Html';
import { Icon } from '../../ui/icons';
import { plural } from '../../ui/format';
import { Ciel, Constellation, Nuit } from '../../ui/Nuit';
import { useNightBar } from '../../ui/theme';
import { pointsOf } from './points';
import { ReviewableContext } from './useQuestionRun';
import '../../ui/accueil.css';

function firstTryDots(progress: ChapterProgress | undefined, cardIds: readonly string[]): boolean[] {
  const out: boolean[] = [];
  if (!progress) return out;
  for (const id of cardIds) {
    const card = progress.cards.get(id);
    if (!card) continue;
    for (const record of Object.values(card.questions)) if (record.first !== null) out.push(record.first);
    if (card.self_check !== null) out.push(card.self_check);
  }
  return out;
}

function Tally({ dots }: { dots: boolean[] }) {
  if (dots.length === 0) return null;
  const first = dots.filter(Boolean).length;
  return (
    <div className="mt-6">
      <div className="qa-stat">
        <span className="qa-stat-n">{first}<span className="text-ink-2"> / {dots.length}</span></span>
        <span className="qa-stat-l">{dots.length > 1 ? 'réussies du premier coup' : 'réussie du premier coup'}</span>
      </div>
      <div className="qa-dots" role="img" aria-label={`${first} sur ${dots.length} du premier coup`}>
        {dots.map((ok, k) => <span key={k} className="qa-dot" data-first={ok ? 'true' : 'false'} />)}
      </div>
    </div>
  );
}

/** The notions of these cards that enter the review queue (they have review questions): the first
 * review is due the next day (store/learner.ts). */
function Entering({ chapter, cardIds }: { chapter: ChapterContent; cardIds: readonly string[] }) {
  const reviewable = useContext(ReviewableContext);
  const wanted = new Set(cardIds);
  const kps = new Set<string>();
  for (const section of chapter.sections) for (const card of section.cards) {
    if (wanted.has(card.id) && reviewable.has(card.kp)) kps.add(card.kp);
  }
  if (kps.size === 0) return null;
  return (
    <p className="qa-hint mt-5 flex items-start gap-2"><Icon name="review" size={16} className="mt-0.5 flex-none" />
      {kps.size > 1 ? `${kps.size} notions entrent dans tes révisions` : 'Une notion entre dans tes révisions'}{'\u202f'}: première révision demain.
    </p>
  );
}

function ToReview({ chapter, kps }: { chapter: ChapterContent; kps: string[] }) {
  const reviewable = useContext(ReviewableContext);
  const titles = [...new Set(kps.map((kp) => notionTitle(chapter, kp)).filter(Boolean))];
  if (titles.length === 0) {
    return <p className="qa-hint mt-5">Aucune erreur sur ces questions.</p>;
  }
  const back = [...new Set(kps.filter((kp) => reviewable.has(kp)).map((kp) => notionTitle(chapter, kp)).filter(Boolean))];
  // A notion whose only question needs a spreadsheet is never in the reviews: only the others are announced.
  const which = back.length === titles.length ? (back.length > 1 ? 'Elles' : 'Elle') : back.map((title) => `« ${title} »`).join(', ');
  return (
    <div className="mt-6">
      <p className="qa-section-label flex items-center gap-2"><Icon name="review" size={16} />À revoir</p>
      <ul className="mt-2 flex flex-col gap-1.5">
        {titles.map((title) => (
          <li key={title} className="flex gap-2.5 items-baseline">
            <span className="qa-chip-dot" style={{ ['--qa-dot' as string]: 'var(--qa-retry)' }} aria-hidden="true" />
            <span>{title}</span>
          </li>
        ))}
      </ul>
      {back.length > 0 && (
        <p className="qa-hint mt-3">{which} {back.length > 1 ? 'reviendront' : 'reviendra'} dans tes révisions, avec d'autres valeurs.</p>
      )}
    </div>
  );
}

/** The programs put off because Python was not on the device (« Plus tard »), offered again as soon as it is. */
function PutOffPrograms({ chapter, cardIds, progress, onOpen }:
  { chapter: ChapterContent; cardIds: readonly string[]; progress: ChapterProgress | undefined; onOpen: (cardId: string) => void }) {
  const ready = useSyncExternalStore(onCourses, coursesState, coursesState).python.ready;
  const waiting = cardIds.filter((id) => progress?.cards.get(id)?.later && !progress.cards.get(id)?.done);
  const some = waiting.length > 0;
  useEffect(() => { if (some) void lookAgain().catch(() => undefined); }, [some]);
  if (!some) return null;
  const cards = chapter.sections.flatMap((s) => s.cards).filter((card) => waiting.includes(card.id));
  return (
    <div className="qa-after" data-programs={waiting.length}>
      <p className="qa-section-label">{waiting.length > 1 ? 'Programmes laissés pour plus tard' : 'Programme laissé pour plus tard'}</p>
      {ready ? (
        <div className="qa-list mt-2">
          {cards.map((card) => (
            <button key={card.id} type="button" className="qa-row w-full text-left" onClick={() => onOpen(card.id)} data-program={card.id}>
              <Icon name="code" size={20} />
              {card.titre_html ? <Html as="span" html={card.titre_html} className="qa-row-title flex-1 min-w-0" /> : <span className="qa-row-title flex-1 min-w-0">Programme à écrire</span>}
              <Icon name="chevron-right" size={18} />
            </button>
          ))}
        </div>
      ) : <p className="qa-hint mt-1">Python n'est pas encore sur cet appareil. Dès qu'il y est, {waiting.length > 1 ? 'tu les retrouves' : 'tu le retrouves'} ici.</p>}
    </div>
  );
}

export function SectionEnd({ chapter, entry, section, quiz, progress, onNext, onOpen }:
  { chapter: ChapterContent; entry: ChapterEntry | null; section: number; quiz: boolean; progress: ChapterProgress | undefined; onNext: () => void; onOpen: (cardId: string) => void }) {
  const current = chapter.sections[section]!;
  const next = chapter.sections[section + 1];
  const ids = sectionCardIds(chapter, section);
  const dots = firstTryDots(progress, ids);
  const first = dots.filter(Boolean).length;
  const after = next?.cards.filter((card) => !card.only_if_error).length ?? 0;
  // Doing at once: up to three exercises on the ideas of this section (docs, revue de l'interface, point 2).
  const { learner } = useLearner();
  const few = useMemo(() => {
    const closed = new Set([...(learner?.exercises ?? [])].filter(([, record]) => record.closed).map(([id]) => exerciseOf(id)));
    return sectionExercises(chapter, entry?.chapter.notions ?? [], section, (id) => closed.has(id));
  }, [chapter, entry, section, learner]);
  useNightBar(true);
  return (
    <>
      <div className="qa-fin-fond" aria-hidden="true"><Ciel graine={chapter.id} /></div>
      <article className="qa-card qa-enter qa-fin" data-kind="fin-section">
        <Constellation points={pointsOf(chapter, progress, section)} quiz={quiz ? 'a-faire' : undefined} graine={chapter.id} haut={190} className="qa-fin-ciel" />
        <h2 className="qa-fin-titre">Section {section + 1} reliée</h2>
        <p className="qa-fin-dit">
          {dots.length === 0 ? current.titre : `${first} ${first > 1 ? 'réponses' : 'réponse'} sur ${dots.length} ${first > 1 ? 'justes' : 'juste'} du premier coup.`}
        </p>
        <div className="qa-fin-boite">
          <ToReview chapter={chapter} kps={notionsToReview(progress, ids)} />
          <Entering chapter={chapter} cardIds={ids} />
          <PutOffPrograms chapter={chapter} cardIds={ids} progress={progress} onOpen={onOpen} />
        </div>
        <PauseOffer />
        {next && <p className="qa-fin-suite">Ensuite{'\u202f'}: {next.titre}</p>}
      </article>
      <ActionBar secondary={few.length > 0 ? { label: few.length > 1 ? `Essayer ${few.length} exercices` : 'Essayer un exercice', onClick: () => { location.hash = `#/pratique/${chapter.id}/${choiceQuery(few)}`; } } : undefined}
        primary={{ label: after > 0 ? `Section suivante, ${plural(after, 'carte')}` : 'Section suivante', onClick: onNext, arrow: true }} />
    </>
  );
}

/** « Passer sans test », said from the lesson: set aside, what comes next, and one button to take it back. */
export function AsideEnd({ chapter, next, onResume }: { chapter: ChapterContent; next: ChapterEntry | null; onResume: () => void }) {
  return (
    <>
      <article className="qa-card qa-enter" data-kind="mis-de-cote">
        <span className="qa-tag"><Icon name="flag" size={17} strokeWidth={2} />Connu, non vérifié</span>
        <h2 className="qa-card-title">{chapter.titre}</h2>
        <p className="mt-4">Ce chapitre n'est plus proposé. Il n'allume aucune étoile et n'ajoute aucune révision. Tu le reprends d'un geste, ici ou dans la liste des chapitres.</p>
        {next && (
          <div className="qa-after">
            <p className="qa-section-label">Ensuite</p>
            <p className="mt-1 font-semibold">{next.chapter.titre}</p>
            <p className="qa-hint mt-0.5">{next.module.titre}</p>
          </div>
        )}
      </article>
      <ActionBar secondary={{ label: 'Reprendre ce chapitre', onClick: onResume }}
        primary={next ? { label: 'Chapitre suivant', onClick: () => { location.hash = `#/lecon/${next.chapter.id}`; }, arrow: true }
          : { label: 'Aujourd\'hui', onClick: () => { location.hash = '#/'; }, arrow: true }} />
    </>
  );
}

/** Cards passed by « Je connais cette section »: said in the count of the cards, never as cards read. */
function passedCards(progress: ChapterProgress | undefined): number {
  return progress ? [...progress.cards.values()].filter((card) => card.known && !card.done).length : 0;
}

/** The works of this chapter put off (V2.md §3.3): where they wait. Nothing here is required to finish the chapter. */
function PutOff({ chapter }: { chapter: ChapterContent }) {
  const events = useEvents();
  const records = deriveWorks(events ?? [], new Map([[chapter.id, chapter.edition]]));
  const titles = chapter.sections.flatMap((s) => s.cards).filter((card) => records.get(card.id)?.etat === 'reporte');
  if (titles.length === 0) return null;
  return (
    <div className="qa-after" data-put-off={titles.length}>
      <p className="qa-section-label">Reporté, à faire hors de l'app</p>
      <div className="qa-list mt-2">
        {titles.map((card) => (
          <Link key={card.id} href={`/travaux/${card.id}`} className="qa-row">
            <Icon name={card.kind === 'fichier' ? 'table' : 'checklist'} size={20} />
            <Html as="span" html={card.titre_html ?? card.titre_md} className="qa-row-title flex-1 min-w-0" />
            <Icon name="chevron-right" size={18} />
          </Link>
        ))}
      </div>
    </div>
  );
}

export function ChapterEnd({ chapter, progress, next, entry, onRestart, onOpen }:
  { chapter: ChapterContent; progress: ChapterProgress | undefined; next: ChapterEntry | null; entry: ChapterEntry | null;
    onRestart: () => void; onOpen: (cardId: string) => void }) {
  const exercises = entry?.chapter.n_exercices ?? 0;
  const quiz = entry?.chapter.has_quiz ?? false;
  const ids = allCardIds(chapter);
  const dots = firstTryDots(progress, ids);
  const total = chapter.sections.reduce((n, s) => n + s.cards.length, chapter.mission ? 1 : 0);
  const passed = passedCards(progress);
  return (
    <>
      <article className="qa-card qa-enter" data-kind="fin-chapitre">
        <Nuit graine={chapter.id} className="qa-fin-bande">
          <Constellation points={pointsOf(chapter, progress, null)} quiz={quiz ? 'a-faire' : undefined} graine={chapter.id} haut={132} className="qa-fin-ciel" />
          <p className="qa-nuit-matiere">Fin du chapitre</p>
          <h2 className="qa-card-hero-title">{chapter.titre}</h2>
        </Nuit>
        <p className="qa-hint mt-5">
          {plural(total - passed, 'carte parcourue', 'cartes parcourues')} en {plural(chapter.sections.length, 'section')}{passed > 0 ? `, ${plural(passed, 'carte passée', 'cartes passées')} après un test` : ''}.
        </p>
        <Tally dots={dots} />
        <ToReview chapter={chapter} kps={notionsToReview(progress, ids)} />
        <Entering chapter={chapter} cardIds={ids} />
        <PutOffPrograms chapter={chapter} cardIds={ids} progress={progress} onOpen={onOpen} />
        {(exercises > 0 || quiz) && (
          <div className="qa-after">
            <p className="qa-section-label">Pour fixer le chapitre</p>
            <div className="qa-list mt-2">
              {exercises > 0 && (
                <Link href={`/pratique/${chapter.id}`} className="qa-row">
                  <Icon name="pencil" size={20} />
                  <span className="flex-1 min-w-0"><span className="qa-row-title block">Pratique</span>
                    <span className="qa-row-meta block">{plural(exercises, 'exercice')}, avec indices et solutions</span></span>
                  <Icon name="chevron-right" size={18} />
                </Link>
              )}
              {quiz && (
                <Link href={`/quiz/${chapter.id}`} className="qa-row">
                  <Icon name="flag" size={20} />
                  <span className="flex-1 min-w-0"><span className="qa-row-title block">Quiz du chapitre</span>
                    <span className="qa-row-meta block">Le chapitre est compris quand le quiz est réussi</span></span>
                  <Icon name="chevron-right" size={18} />
                </Link>
              )}
            </div>
          </div>
        )}
        <PutOff chapter={chapter} />
        <PauseOffer />
        {next && (
          <div className="qa-after">
            <p className="qa-section-label">Ensuite</p>
            <p className="mt-1 font-semibold">{next.chapter.titre}</p>
            <p className="qa-hint mt-0.5">{next.module.titre}</p>
          </div>
        )}
        {chapter.references_html && (
          <details className="qa-after qa-disclosure">
            <summary className="qa-section-label cursor-pointer">
              <Icon name="chevron-right" size={16} strokeWidth={2.25} className="qa-disclosure-mark" />Pour aller plus loin
            </summary>
            <Html html={chapter.references_html} className="qa-prose mt-3" />
          </details>
        )}
        <div className="qa-after flex flex-wrap gap-2">
          <Link href={`/lecon/${chapter.id}/texte`} className="qa-btn qa-btn-secondary"><Icon name="book" size={18} />Relire le cours</Link>
          <button type="button" className="qa-btn qa-btn-secondary" onClick={onRestart}><Icon name="rewind" size={18} />Reprendre au début</button>
        </div>
      </article>
      {/* The cards are read: the next step is to practise, then the quiz; the next chapter comes after. */}
      <ActionBar
        primary={exercises > 0 ? { label: 'Pratique', onClick: () => { location.hash = `#/pratique/${chapter.id}`; }, arrow: true }
          : quiz ? { label: 'Quiz', onClick: () => { location.hash = `#/quiz/${chapter.id}`; }, arrow: true }
            : next ? { label: 'Chapitre suivant', onClick: () => { location.hash = `#/lecon/${next.chapter.id}`; }, arrow: true }
              : { label: 'Aujourd\'hui', onClick: () => { location.hash = '#/'; }, arrow: true }}
        secondary={(exercises > 0 || quiz) && next ? { label: 'Chapitre suivant', onClick: () => { location.hash = `#/lecon/${next.chapter.id}`; } } : null} />
    </>
  );
}
