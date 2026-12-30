// The exercises offered at the end of a section, on what was just learned: three at most, never one already done.
// A notion's review pool lists its items; an exercise is one item per value set (MATH-201.C4.E08/2).

import type { ChapterContent, NotionInfo } from '../../content/types';

const EXERCISE = /^(.+\.E[0-9]+)(?:\/[0-9]+)?$/;

/** The exercise an item belongs to, or null for a card question or a checkpoint. */
export function exerciseOf(item: string): string | null {
  return EXERCISE.exec(item)?.[1] ?? null;
}

export function sectionExercises(chapter: ChapterContent, notions: readonly NotionInfo[], section: number, done: (exercise: string) => boolean, max = 3): string[] {
  const kps = new Set(chapter.sections[section]?.cards.map((card) => card.kp).filter(Boolean));
  return oneByNotion(notions.filter((notion) => kps.has(notion.id)), done, max);
}

/** Before the quiz: four exercises not done yet, on as many notions of the chapter as possible. They are corrected at once and never count. */
export const warmUp = (notions: readonly NotionInfo[], done: (exercise: string) => boolean, max = 4): string[] => oneByNotion(notions, done, max);

function oneByNotion(notions: readonly NotionInfo[], done: (exercise: string) => boolean, max: number): string[] {
  const queues = notions
    .map((notion) => [...new Set(notion.pool.map(exerciseOf).filter((id): id is string => id !== null))].filter((id) => !done(id)));
  // One per notion first, so that they do not all ask the same idea.
  const out: string[] = [];
  for (let k = 0; out.length < max && queues.some((queue) => k < queue.length); k += 1) {
    for (const queue of queues) if (queue[k] && !out.includes(queue[k]!) && out.length < max) out.push(queue[k]!);
  }
  return out.sort();
}

/** #/pratique/MATH-201.C4/E01,E04 — and back: the exercises asked for, in the order of the chapter. */
export const choiceQuery = (exercises: readonly string[]): string => exercises.map((id) => id.slice(id.lastIndexOf('.') + 1)).join(',');

/** The same address, asked from the quiz: « quiz-E01,E04 ». The way back is then the quiz. */
export const FROM_QUIZ = 'quiz-';

export function chosen(exercices: readonly string[], choice: string): string[] {
  const wanted = new Set(choice.replace(FROM_QUIZ, '').split(',').filter(Boolean));
  return wanted.size === 0 ? [] : exercices.filter((id) => { const own = exerciseOf(id); return own !== null && wanted.has(own.slice(own.lastIndexOf('.') + 1)); });
}
