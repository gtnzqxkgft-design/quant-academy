// #/travaux — « À faire hors de l'app »: the personal works and the spreadsheet files put off in the lessons, then those
// done, with what was ticked (store/works.ts). #/travaux/:carte opens one of them alone, without going through its
// lesson; nothing done here moves the place in the lesson. Reached from Moi, and from Aujourd'hui when something waits.

import { useEffect, useMemo, useState } from 'react';
import { Link, useLocation } from 'wouter';
import type { ChapterContent } from '../content/types';
import { openFiles } from '../content/files';
import { keepChapters, loadChapter } from '../content/loader';
import { chapterOfCard } from '../store/derive';
import { useWorks } from '../store/useWorks';
import type { WorkItem } from '../store/works';
import { plural } from '../ui/format';
import { Html } from '../ui/Html';
import { Icon } from '../ui/icons';
import { WorkBar } from '../ui/WorkBar';
import { LoadError, useManifest } from './Today';
import { FileCard } from './lesson/FileCard';
import { ReviewableContext } from './lesson/useQuestionRun';
import { WorkCard } from './lesson/WorkCard';

/** 'Lire le bilan · 30 minutes', 'Lire le bilan · dans ton tableur', 'Lire le bilan · 3 critères sur 4'. */
function meta({ entry, info, record }: WorkItem): string {
  if (info.kind === 'fichier') return `${entry.chapter.titre} · dans ton tableur`;
  if (record.etat === 'fait') return `${entry.chapter.titre} · ${record.coches.length} critère${record.coches.length > 1 ? 's' : ''} sur ${info.criteres ?? record.coches.length}`;
  return `${entry.chapter.titre} · ${plural(info.duree_min ?? 0, 'minute')}`;
}

function Rows({ items }: { items: readonly WorkItem[] }) {
  return (
    <div className="qa-list mt-2">
      {items.map((item) => (
        <Link key={item.info.id} href={`/travaux/${item.info.id}`} className="qa-row" data-work={item.info.id} data-etat={item.record.etat}>
          <Icon name={item.info.kind === 'fichier' ? 'table' : 'checklist'} size={20} />
          <span className="flex-1 min-w-0">
            <Html as="span" html={item.info.titre_html ?? item.info.titre_md} className="qa-row-title block" />
            <span className="qa-row-meta block">{meta(item)}</span>
          </span>
          <Icon name="chevron-right" size={18} />
        </Link>
      ))}
    </div>
  );
}

export function Works() {
  const { manifest, error, retry } = useManifest();
  const works = useWorks(manifest);
  if (error) return <LoadError message={error} onRetry={retry} />;
  if (!works) return <div className="qa-page" aria-busy="true"><div className="qa-skeleton h-8 w-60 mt-8" /><div className="qa-skeleton h-40 mt-8" /></div>;
  return (
    <div className="qa-page" data-screen="travaux">
      <Link href="/moi" className="qa-back mt-2"><Icon name="arrow-left" size={15} strokeWidth={2} />Moi</Link>
      <h1 className="qa-h1 mt-2">À faire hors de l'app</h1>
      {works.todo.length > 0 ? <Rows items={works.todo} /> : (
        <p className="qa-hint mt-4">
          Rien n'est reporté. Quand une leçon te donne un travail à écrire, à dire à voix haute ou à faire dans un tableur,
          « Je le ferai plus tard » le range ici.
        </p>
      )}
      {works.rewritten.length > 0 && (
        <p className="qa-hint mt-4" data-rewritten={works.rewritten.length}>
          {works.rewritten.length > 1 ? 'Chapitres réécrits' : 'Chapitre réécrit'} depuis ton passage{'\u202f'}: {works.rewritten.map((entry) => entry.chapter.titre).join(', ')}.
          Ce que tu y avais reporté se reprend dans la leçon.
        </p>
      )}
      {works.done.length > 0 && (
        <section className="mt-8" aria-labelledby="qa-works-done">
          <h2 className="qa-section-label" id="qa-works-done">Faits</h2>
          <Rows items={works.done} />
        </section>
      )}
    </div>
  );
}

export function WorkAlone({ id }: { id: string }) {
  const [, navigate] = useLocation();
  const { manifest, error, retry } = useManifest();
  const [chapter, setChapter] = useState<ChapterContent | null>(null);
  const [problem, setProblem] = useState<string | null>(null);
  const [attempt, setAttempt] = useState(0);
  const chapterId = chapterOfCard(id);

  useEffect(() => {
    let alive = true;
    setProblem(null);
    if (chapterId === null) {
      setProblem('Ce travail est introuvable.');
      return undefined;
    }
    loadChapter(chapterId).then((c) => {
      if (!alive) return;
      setChapter(c);
      openFiles(c);                                                // the finished workbook too, shown once the question is closed
      void keepChapters([c.id]);
    }).catch((e: unknown) => { if (alive) setProblem(e instanceof Error ? e.message : 'Ce chapitre est introuvable.'); });
    return () => { alive = false; };
  }, [chapterId, attempt]);
  useEffect(() => { window.scrollTo({ top: 0 }); }, [chapter]);

  const reviewable = useMemo(() => new Set((manifest?.modules ?? []).flatMap((m) => m.chapitres).flatMap((c) => c.notions ?? [])
    .filter((n) => n.pool.length > 0).map((n) => n.id)), [manifest]);

  if (error || problem) return <LoadError message={error ?? problem!} onRetry={() => { retry(); setAttempt((n) => n + 1); }} />;
  if (!manifest || !chapter) return <div className="qa-lesson" aria-busy="true"><div className="qa-stage pt-20"><div className="qa-skeleton h-72" /></div></div>;
  const card = chapter.sections.flatMap((section) => section.cards).find((c) => c.id === id && (c.kind === 'travail' || c.kind === 'fichier'));
  if (!card) return <LoadError message="Le chapitre a été réécrit : ce travail n'y est plus." onRetry={() => navigate('/travaux')} />;
  const props = { chapter, card, domains: manifest.domains, onNext: () => navigate('/travaux'), away: true };
  return (
    <div className="qa-lesson" data-screen="travail">
      <WorkBar closeHref="/travaux" closeLabel="Revenir à la liste" sub={chapter.titre}
        end={<Link href={`/lecon/${chapter.id}`} className="qa-back">La leçon</Link>} />
      <div className="qa-lesson-body">
        <ReviewableContext.Provider value={reviewable}>
          <div className="qa-stage">
            {card.kind === 'fichier' && card.fichier ? <FileCard {...props} file={card.fichier} /> : <WorkCard {...props} />}
          </div>
        </ReviewableContext.Provider>
      </div>
    </div>
  );
}
