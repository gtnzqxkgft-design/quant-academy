// The library (#/cours): what a cover says of a module, the order of the shelves, the search. No screen here.

import { chapterShare } from '../../store/derive';
import { understood } from '../../store/learner';
import { isClosed, type Work } from '../../store/next';
import type { ChapterInfo, Domain, Manifest, ModuleInfo } from '../../content/types';
import type { LangueInfo } from '../../content/langues';
import { hasLessons } from '../../engine/path';

export const written = (module: ModuleInfo): ChapterInfo[] => module.chapitres.filter((chapter) => chapter.n_cards > 0);

/** `neuf`: written, nothing done; `cours`: begun; `fini`: every written chapter closed; `fiche`: not written yet. */
export type BookState = 'fiche' | 'neuf' | 'cours' | 'fini';

export interface Book {
  module: ModuleInfo;
  chapters: ChapterInfo[];    // the written ones
  minutes: number;            // of their lessons
  share: number;              // of their cards, between 0 and 1
  state: BookState;
  next: ChapterInfo | null;   // the chapter the main button opens: begun first, then the first one not closed
  rank: number | null;        // place in the path followed
}

export function bookOf(work: Work, module: ModuleInfo): Book {
  const chapters = written(module);
  const shareOf = (chapter: ChapterInfo) => (understood(work.learner, chapter.id) ? 1 : chapterShare(work.progress.get(chapter.id), chapter.n_cards));
  const open = chapters.filter((chapter) => !isClosed(work, chapter.id));
  const begun = open.find((chapter) => shareOf(chapter) > 0);
  const share = chapters.length > 0 ? chapters.reduce((sum, chapter) => sum + shareOf(chapter), 0) / chapters.length : 0;
  const place = work.path?.modules.indexOf(module.id) ?? -1;
  return {
    module, chapters, share, minutes: chapters.reduce((sum, chapter) => sum + chapter.duree_min, 0),
    state: chapters.length === 0 ? 'fiche' : open.length === 0 ? 'fini' : begun || open.length < chapters.length ? 'cours' : 'neuf',
    next: begun ?? open[0] ?? chapters[0] ?? null, rank: place < 0 ? null : place + 1,
  };
}

/** One shelf per domain that has something to open, in the order of the catalogue. */
export function shelves(manifest: Manifest): { id: Domain; label: string; modules: ModuleInfo[]; coming: number }[] {
  return manifest.domains.map(({ id, label }) => {
    const all = manifest.modules.filter((module) => module.domain === id);
    const modules = all.filter(hasLessons);
    return { id, label, modules, coming: all.length - modules.length };
  });
}

/** Modules that build on this one, the written ones first. */
export function opensTo(manifest: Manifest, id: string): ModuleInfo[] {
  const after = manifest.modules.filter((module) => module.prerequis.includes(id));
  return [...after.filter(hasLessons), ...after.filter((module) => !hasLessons(module))];
}

// ---------------------------------------------------------------- search

export interface Entry {
  kind: 'module' | 'chapitre' | 'jour';
  id: string;
  titre: string;
  sous: string;               // where it is: the module of a chapter, the domain of a module
  domain: Domain | 'langues';
  href: string;
  ready: boolean;
  notions: string[];
  hay: string;
  head: string;               // its title, folded
}

/** 'Écart-type' -> 'ecart type': no accent, no case, no sign. */
export function fold(text: string): string {
  return text.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/œ/g, 'oe').replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
}

export function entriesOf(manifest: Manifest, langue: LangueInfo | null | undefined): Entry[] {
  const out: Entry[] = [];
  const add = (entry: Omit<Entry, 'hay' | 'head'>, more: readonly string[]) => {
    out.push({ ...entry, head: fold(entry.titre), hay: fold([entry.titre, entry.sous, ...entry.notions, ...more].join(' ')) });
  };
  const labels = new Map(manifest.domains.map((domain) => [domain.id, domain.label]));
  for (const module of manifest.modules) {
    add({ kind: 'module', id: module.id, titre: module.titre, sous: labels.get(module.domain) ?? '', domain: module.domain,
      href: `/cours/${module.id}`, ready: hasLessons(module), notions: [] }, module.objectifs);
    for (const chapter of written(module)) {
      add({ kind: 'chapitre', id: chapter.id, titre: chapter.titre, sous: module.titre, domain: module.domain,
        href: `/lecon/${chapter.id}`, ready: true, notions: chapter.notions.map((notion) => notion.titre) }, []);
    }
  }
  for (const semaine of langue?.semaines ?? []) {
    for (const jour of semaine.jours) {
      add({ kind: 'jour', id: jour.id, titre: jour.titre, sous: `${langue!.titre}, jour ${jour.n}`, domain: 'langues', href: '/langues', ready: true, notions: [] },
        [semaine.titre, 'langues']);
    }
  }
  return out;
}

/** Every word typed is found, the last one possibly unfinished. Titles first, what can be opened before what is not written. */
export function search(entries: readonly Entry[], asked: string, most = 24): Entry[] {
  const words = fold(asked).split(' ').filter(Boolean);
  if (words.length === 0) return [];
  const inside = (text: string, word: string) => (` ${text}`).includes(` ${word}`);
  const score = (entry: Entry): number => {
    if (!words.every((word) => inside(entry.hay, word))) return 0;
    const titled = words.filter((word) => inside(entry.head, word)).length;
    return 1 + titled * 4 + (entry.head.startsWith(words.join(' ')) ? 3 : 0) + (entry.ready ? 8 : 0) + (entry.kind === 'module' ? 1 : 0);
  };
  return entries.map((entry, k) => ({ entry, k, score: score(entry) })).filter((one) => one.score > 0)
    .sort((a, b) => b.score - a.score || a.k - b.k).slice(0, most).map((one) => one.entry);
}

/** The notion that made a chapter come up, when its title does not say it. */
export function foundBy(entry: Entry, asked: string): string | null {
  const words = fold(asked).split(' ').filter(Boolean);
  if (words.every((word) => (` ${entry.head}`).includes(` ${word}`))) return null;
  return entry.notions.find((notion) => words.some((word) => (` ${fold(notion)}`).includes(` ${word}`))) ?? null;
}
