// « Tes derniers acquis »: what was finished or proved last, from the progress log only. A chapter counts once, with its
// strongest proof: its quiz or a module test before its lesson.

import type { Manifest } from '../content/types';
import { lessonDone, type ChapterProgress } from './derive';
import type { LearnerState } from './learner';

export interface Win {
  chapter: string;
  titre: string;
  kind: 'quiz' | 'test' | 'lecon';
  ts: string;
}

export function recentWins(manifest: Manifest, learner: LearnerState, progress: ReadonlyMap<string, ChapterProgress>, max = 3): Win[] {
  const proof = new Map<string, { kind: 'quiz' | 'test'; ts: string }>();
  // The first time it was proved: passing it again later is not a new win.
  const prove = (chapter: string, kind: 'quiz' | 'test', ts: string) => {
    const known = proof.get(chapter);
    if (!known || ts < known.ts) proof.set(chapter, { kind, ts });
  };
  for (const quiz of learner.quizzes) if (quiz.passed) prove(quiz.chapter, 'quiz', quiz.ts);
  for (const test of learner.tests) if (test.passed) prove(test.chapter, 'test', test.ts);
  const wins: Win[] = [];
  for (const module of manifest.modules) {
    for (const { id, titre, n_cards } of module.chapitres) {
      const proved = proof.get(id);
      const p = progress.get(id);
      if (proved) wins.push({ chapter: id, titre, ...proved });
      else if (n_cards > 0 && p?.last_ts && lessonDone(p, n_cards, false)) wins.push({ chapter: id, titre, kind: 'lecon', ts: p.last_ts });
    }
  }
  return wins.sort((a, b) => (a.ts < b.ts ? 1 : a.ts > b.ts ? -1 : 0)).slice(0, max);
}
