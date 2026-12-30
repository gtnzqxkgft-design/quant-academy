import { describe, expect, it } from 'vitest';
import type { Manifest } from '../content/types';
import type { ChapterProgress } from './derive';
import type { LearnerState } from './learner';
import { recentWins } from './wins';
import { daysAgo } from '../ui/format';

const chapter = (id: string, n_cards = 4) => ({ id, titre: `Titre ${id}`, n_cards, has_quiz: true, notions: [], duree_min: 30 });
const manifest = { modules: [{ id: 'A', chapitres: [chapter('A.C1'), chapter('A.C2'), chapter('A.C3'), chapter('A.C4', 0)] }] } as unknown as Manifest;
const learner = (quizzes: unknown[], tests: unknown[] = []) => ({ quizzes, tests }) as unknown as LearnerState;
const progress = (rows: Record<string, [number, string]>) => new Map(Object.entries(rows).map(([id, [done, last_ts]]) =>
  [id, { done, last_ts, mission: { ts: last_ts }, cards: new Map(), tested: new Map() } as unknown as ChapterProgress]));

describe('les derniers acquis', () => {
  it('ne montre rien avant la première réussite', () => {
    expect(recentWins(manifest, learner([{ chapter: 'A.C1', passed: false, ts: '2026-01-02' }]), new Map())).toEqual([]);
  });
  it('garde la preuve la plus forte, à sa première date, la plus récente en tête', () => {
    const wins = recentWins(manifest, learner(
      [{ chapter: 'A.C1', passed: true, ts: '2026-01-02' }, { chapter: 'A.C1', passed: true, ts: '2026-01-09' }],
      [{ chapter: 'A.C2', passed: true, ts: '2026-01-05' }]), new Map());
    expect(wins.map((w) => [w.chapter, w.kind, w.ts])).toEqual([['A.C2', 'test', '2026-01-05'], ['A.C1', 'quiz', '2026-01-02']]);
  });
  it('ajoute les leçons terminées, jamais celles en cours, et s\'arrête au nombre demandé', () => {
    const done = progress({ 'A.C1': [4, '2026-01-01'], 'A.C2': [2, '2026-01-08'], 'A.C3': [4, '2026-01-03'] });
    expect(recentWins(manifest, learner([]), done).map((w) => w.chapter)).toEqual(['A.C3', 'A.C1']);
    expect(recentWins(manifest, learner([]), done, 1)).toHaveLength(1);
  });
  it('dit la date en mots', () => {
    expect([0, 1, 5, 21, 90].map(daysAgo)).toEqual(["aujourd'hui", 'hier', 'il y a 5 jours', 'il y a 3 semaines', 'il y a 3 mois']);
  });
});
