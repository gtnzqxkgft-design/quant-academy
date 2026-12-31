// #/lecon/:chapitre/texte — continuous reading of lecon.md (synthèse §3.4 ReadingMode): a 36 em
// column, a table of contents (on the side from 1 100 px, folded at the top below), and the way back
// to the cards. L or Échap goes back to the cards.

import { useEffect, useRef, useState } from 'react';
import { Link, useLocation } from 'wouter';
import type { ChapterContent, Manifest } from '../content/types';
import { findChapter, loadChapter, loadManifest } from '../content/loader';
import { Dessin, dessinDe } from '../ui/Dessin';
import { Html } from '../ui/Html';
import { useHauteur } from '../ui/ecran';
import { Icon } from '../ui/icons';
import { LoadError } from './Today';

function Toc({ chapter, current, onPick }: { chapter: ChapterContent; current: string; onPick: (id: string) => void }) {
  return (
    <nav className="qa-toc" aria-label="Sommaire">
      {chapter.reading.map((section, k) => (
        <button key={section.id} type="button" aria-current={current === section.id ? 'true' : undefined} onClick={() => onPick(section.id)}>
          <span className="qa-num mr-2 text-ink-2">{k + 1}</span>{section.titre}
        </button>
      ))}
    </nav>
  );
}

export function Reading({ id }: { id: string }) {
  const [, navigate] = useLocation();
  const [chapter, setChapter] = useState<ChapterContent | null>(null);
  const [manifest, setManifest] = useState<Manifest | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [attempt, setAttempt] = useState(0);
  const topBar = useHauteur('--qa-haut');
  const [current, setCurrent] = useState('');
  const refs = useRef<Record<string, HTMLElement | null>>({});
  const tocRef = useRef<HTMLDetailsElement | null>(null);

  useEffect(() => {
    let alive = true;
    setError(null);
    Promise.all([loadChapter(id), loadManifest()]).then(([c, m]) => {
      if (!alive) return;
      setChapter(c);
      setManifest(m);
      setCurrent(c.reading[0]?.id ?? '');
      window.scrollTo({ top: 0 });
    }).catch((e: unknown) => { if (alive) setError(e instanceof Error ? e.message : 'Ce chapitre est introuvable.'); });
    return () => { alive = false; };
  }, [id, attempt]);

  useEffect(() => {
    if (!chapter) return;
    const observer = new IntersectionObserver((entries) => {
      const visible = entries.filter((e) => e.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top);
      const first = visible[0];
      if (first) setCurrent((first.target as HTMLElement).dataset.section ?? '');
    }, { rootMargin: '-80px 0px -60% 0px' });
    Object.values(refs.current).forEach((el) => { if (el) observer.observe(el); });
    return () => observer.disconnect();
  }, [chapter]);

  useEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      const tag = (event.target as HTMLElement | null)?.tagName;
      if (tag === 'INPUT' || tag === 'TEXTAREA' || event.ctrlKey || event.metaKey || event.altKey) return;
      if (event.key === 'l' || event.key === 'L' || event.key === 'Escape') {
        event.preventDefault();
        navigate(`/lecon/${id}`);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [id, navigate]);

  if (error) return <LoadError message={error} onRetry={() => setAttempt((n) => n + 1)} />;
  if (!chapter || !manifest) return <div className="qa-page" aria-busy="true"><div className="qa-skeleton h-96 mt-16" /></div>;

  const entry = findChapter(manifest, chapter.id);
  const pick = (sectionId: string) => {
    refs.current[sectionId]?.scrollIntoView({ behavior: 'smooth', block: 'start' });
    if (tocRef.current) tocRef.current.open = false;
  };

  return (
    <div>
      <div className="qa-lessonbar" ref={topBar}>
        <div className="mx-auto flex h-14 max-w-[1100px] items-center justify-between gap-3 px-2 md:px-6">
          <Link href={`/lecon/${chapter.id}`} className="qa-btn qa-btn-quiet"><Icon name="arrow-left" size={18} />Retour aux cartes</Link>
          <span className="qa-hint hidden sm:inline">Lecture continue</span>
        </div>
      </div>
      <div className="mx-auto max-w-[1100px] px-4 pb-24 md:px-8 lg:grid lg:grid-cols-[220px_minmax(0,36em)] lg:gap-16 lg:justify-center">
        <aside className="hidden lg:block">
          <div className="sticky top-24">
            <p className="qa-section-label mb-2">Sommaire</p>
            <Toc chapter={chapter} current={current} onPick={pick} />
          </div>
        </aside>
        <article className="qa-reading">
          <header className="pt-6 md:pt-10">
            {entry && dessinDe(entry.chapter) && <Dessin src={dessinDe(entry.chapter)!} className="qa-lecture-image" tot />}
            {entry && <p className="qa-eyebrow">{entry.module.titre}</p>}
            <h1 className="qa-h1 mt-2">{chapter.titre}</h1>
          </header>
          <details ref={tocRef} className="qa-list mt-5 px-4 py-1 lg:hidden">
            <summary className="flex h-11 cursor-pointer items-center gap-2 font-semibold"><Icon name="list" size={18} />Sommaire</summary>
            <div className="pb-2"><Toc chapter={chapter} current={current} onPick={pick} /></div>
          </details>
          <div className="mt-8">
            {chapter.reading.map((section) => (
              <section key={section.id} className="qa-reading-section" data-section={section.id}
                ref={(el) => { refs.current[section.id] = el; }} aria-labelledby={`h-${section.id}`}>
                <h2 id={`h-${section.id}`} className="qa-reading-h">{section.titre}</h2>
                <Html html={section.body_html} className="qa-prose" />
              </section>
            ))}
          </div>
          {chapter.references_html && (
            <section className="qa-reading-section" aria-labelledby="h-refs">
              <h2 id="h-refs" className="qa-reading-h">Pour aller plus loin</h2>
              <Html html={chapter.references_html} className="qa-prose" />
            </section>
          )}
          <div className="mt-13">
            <Link href={`/lecon/${chapter.id}`} className="qa-btn qa-btn-primary">Retour aux cartes<Icon name="arrow-right" size={18} /></Link>
          </div>
        </article>
      </div>
    </div>
  );
}
