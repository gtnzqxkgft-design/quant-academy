// What to do next (docs/quant_academy/V2.md §5 and §6): « Continuer », « Chapitre suivant », the chapter to practise and
// what is left of each chapter. One rule for every screen: a chapter that is done, understood or set aside is not
// offered any more, and the order is the one of the learning path when one is followed. Pure functions.

import { findChapter, lessonChapters, nextToStudy, pathChapters, pathOf, type ChapterEntry } from '../content/loader';
import type { Manifest, ModuleInfo, ParcoursInfo } from '../content/types';
import { chapterShare, lessonDone, type ChapterProgress } from './derive';
import { setAside, understood, type LearnerState } from './learner';
import { testable } from './moduleTest';

export interface Work {
  manifest: Manifest;
  progress: ReadonlyMap<string, ChapterProgress>;
  learner: LearnerState;
  path: ParcoursInfo | null;  // the path followed, or null: « Tout le programme »
}

export function workOf(manifest: Manifest, progress: ReadonlyMap<string, ChapterProgress>, learner: LearnerState): Work {
  return { manifest, progress, learner, path: pathOf(manifest, learner.settings.parcours) };
}

/** Its lesson is not offered any more: every card done, understood, or « Connu, non vérifié ». */
export function isClosed(work: Work, id: string): boolean {
  const entry = findChapter(work.manifest, id);
  return entry !== null && (setAside(work.learner, id)
    || lessonDone(work.progress.get(id), entry.chapter.n_cards, understood(work.learner, id)));
}

/** What is left of the lesson of a chapter, between 0 and 1. */
export function leftOf(work: Work, id: string): number {
  if (isClosed(work, id)) return 0;
  return 1 - chapterShare(work.progress.get(id), findChapter(work.manifest, id)?.chapter.n_cards ?? 0);
}

/** Share of the lessons written that are done, weighed by their length. */
export function shareDone(work: Work, modules: readonly ModuleInfo[]): number {
  const chapters = modules.flatMap((module) => module.chapitres).filter((chapter) => chapter.n_cards > 0);
  const all = chapters.reduce((sum, chapter) => sum + chapter.duree_min, 0);
  return all === 0 ? 0 : chapters.reduce((sum, chapter) => sum + chapter.duree_min * (1 - leftOf(work, chapter.id)), 0) / all;
}

/** The next chapter to study after `id` (null: from the start). */
export function nextOf(work: Work, id: string | null): ChapterEntry | null {
  return nextToStudy(work.manifest, id, (chapter) => isClosed(work, chapter), work.path);
}

/** The chapters the student is offered: those of the path, else all of them. */
export function offered(work: Work): ChapterEntry[] {
  return work.path ? pathChapters(work.manifest, work.path) : lessonChapters(work.manifest);
}

/** Minutes of written lessons not finished yet, among the chapters offered. */
export function readyMinutes(work: Work): number {
  return offered(work).filter((entry) => !isClosed(work, entry.chapter.id)).reduce((sum, entry) => sum + entry.chapter.duree_min, 0);
}

/** `resume`: the chapter in progress; `next`: the following one; `start`: the very first; `done`: nothing left. */
export type ContinueMode = 'resume' | 'next' | 'start' | 'done';

export interface Pick {
  entry: ChapterEntry | null;
  mode: ContinueMode;
}

/** The chapter of the last card answered, on whatever device, or null. `open`: among those still offered. */
function lastWorked(work: Work, open: boolean): ChapterEntry | null {
  let best: ChapterEntry | null = null;
  let bestTs = '';
  for (const entry of lessonChapters(work.manifest)) {
    const ts = work.progress.get(entry.chapter.id)?.last_ts ?? '';
    if (ts > bestTs && !(open && isClosed(work, entry.chapter.id))) {
      best = entry;
      bestTs = ts;
    }
  }
  return best;
}

/** The one main action: the chapter in progress, else the next one to study.
 * `last`: the chapter opened last on this device; `atEnd`: its saved place is its last screen. On a path, a chapter
 * only looked at (no card done) is not in progress: the order of the path stands. A chapter opened only to be set
 * aside, or shown again at its last screen, does not hide the one worked on last: the log says which, so every device
 * offers the same. */
export function pickContinue(work: Work, last: string | null, atEnd: boolean): Pick {
  const opened = last === null ? null : findChapter(work.manifest, last);
  const recent = lastWorked(work, false);
  const current = opened ?? recent;            // no place on this device (a fresh import): the log
  let looked = current === null;
  if (current) {
    const id = current.chapter.id;
    const p = work.progress.get(id);
    const begun = p !== undefined && (p.done > 0 || p.mission !== null || p.cards.size > 0);
    const finished = (atEnd && opened !== null) || isClosed(work, id);
    if (!finished && (work.path === null || begun)) return { entry: current, mode: 'resume' };
    if (finished && (recent === null || recent.chapter.id === id || isClosed(work, recent.chapter.id))) {
      const next = nextOf(work, id);
      if (next) return { entry: next, mode: 'next' };
    } else looked = true;
  }
  const touched = looked ? lastWorked(work, true) : null;
  if (touched) return { entry: touched, mode: 'resume' };
  const open = nextOf(work, null);
  if (open === null) return { entry: null, mode: 'done' };
  if (open.chapter.id === last) return { entry: open, mode: 'resume' };
  const { aside, tests, quizzes } = work.learner;
  const fresh = opened === null && work.progress.size + aside.size + tests.length + quizzes.length === 0;
  return { entry: open, mode: fresh ? 'start' : 'next' };
}

/** The chapter to practise: the last one whose cards are all done but whose quiz is not passed yet; else the chapter
 * in progress if it is begun; never a chapter not studied yet, nor one set aside. */
export function practiceTarget(work: Work, current: ChapterEntry | null): string | null {
  let best: string | null = null;
  let bestTs = '';
  for (const entry of lessonChapters(work.manifest)) {
    const id = entry.chapter.id;
    const p = work.progress.get(id);
    if (!p || entry.chapter.n_exercices + (entry.chapter.has_quiz ? 1 : 0) === 0) continue;
    if (chapterShare(p, entry.chapter.n_cards) >= 1 && !understood(work.learner, id) && !setAside(work.learner, id)
      && (p.last_ts ?? '') >= bestTs) {
      best = id;
      bestTs = p.last_ts ?? '';
    }
  }
  if (best) return best;
  return current && (work.progress.get(current.chapter.id)?.done ?? 0) > 0 ? current.chapter.id : null;
}

/** The first module, in the order the lessons are offered, with a chapter set aside that can be tested now: what is left
 * to do when no lesson waits any more. */
export function toVerify(work: Work, now: Date): ModuleInfo | null {
  const asides = (module: ModuleInfo): boolean => testable(module, work.learner, work.manifest.quiz_delais_h, now)
    .some((chapter) => setAside(work.learner, chapter.id));
  return offered(work).find((entry) => asides(entry.module))?.module ?? null;
}

/** The chapters whose practice and quiz files are kept for offline use: every chapter begun, and every chapter with a
 * notion in the reviews (a quiz or a test passed puts notions there without a card). */
export function keptOffline(work: Work): string[] {
  const ids = new Set(work.progress.keys());
  for (const kp of work.learner.notions.keys()) ids.add(kp.split(':')[0]!);
  return [...ids].filter((id) => findChapter(work.manifest, id) !== null).sort();
}
