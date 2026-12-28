import { describe, expect, it } from 'vitest';
import type { ChapterQuiz, Question } from '../../content/types';
import { drawQuiz, type DrawState } from './draw';

function questions(k: number, sets: number, type: 'nombre' | 'qcm' | 'code', niveau: number, skill: string): Question[] {
  const id = `MATH-101.C1.Q${String(k).padStart(2, '0')}`;
  return Array.from({ length: sets }, (_, i) => ({
    id: sets > 1 ? `${id}/${i + 1}` : id, question_id: id, jeu: sets > 1 ? i + 1 : null, usage: 'quiz', type, niveau,
    competences: [skill], kp: null, points: 1, enonce_md: '', parts: [], indices_md: [], solution_md: '', calculatrice: null,
  }) as unknown as Question);
}

function quiz(pool: Question[], competences = ['a', 'c']): ChapterQuiz {
  return {
    id: 'MATH-101.C1', pool: pool.map((q) => q.id), questions: Object.fromEntries(pool.map((q) => [q.id, q])),
    n_questions: 8, max_qcm: 3, min_niveau2: 3, competences,
  } as unknown as ChapterQuiz;
}

const fresh: DrawState = { seen: () => 0, corrected: () => false };

function check(source: ChapterQuiz, paper: string[]): Question[] {
  const items = paper.map((id) => source.questions[id]!);
  expect(new Set(paper).size).toBe(8);
  expect(items.filter((q) => q.type === 'qcm').length).toBeLessThanOrEqual(3);
  expect(items.filter((q) => q.niveau >= 2).length).toBeGreaterThanOrEqual(3);
  return items;
}

describe('quiz draw', () => {
  it('asks a question once per paper while the pool allows it, whatever its value sets', () => {
    const pool = Array.from({ length: 9 }, (_, i) => questions(i + 1, 4, i < 3 ? 'qcm' : 'nombre', i % 2 ? 1 : 2, i % 3 ? 'a' : 'c')).flat();
    const source = quiz(pool);
    const seen = (id: string) => (id.startsWith('MATH-101.C1.Q09') ? 0 : 2);
    for (let attempt = 1; attempt < 60; attempt += 1) {
      for (const state of [fresh, { ...fresh, seen }]) {
        const items = check(source, drawQuiz(source, state, attempt));
        expect(new Set(items.map((q) => q.question_id)).size).toBe(8);
      }
    }
  });

  it('repeats a question only to fill the paper', () => {
    const source = quiz(Array.from({ length: 6 }, (_, i) => questions(i + 1, 3, 'nombre', 2, i % 2 ? 'a' : 'c')).flat());
    for (let attempt = 1; attempt < 30; attempt += 1) {
      const items = check(source, drawQuiz(source, fresh, attempt));
      expect(new Set(items.map((q) => q.question_id)).size).toBe(6);
    }
  });

  it('leaves the programs out while Python is not on the device, and gives the same paper as before when there are none', () => {
    const pool = Array.from({ length: 11 }, (_, i) => questions(i + 1, 1, i < 3 ? 'code' : 'nombre', 2, i % 3 ? 'a' : 'c')).flat();
    const source = quiz(pool);
    const papers = Array.from({ length: 30 }, (_, k) => check(source, drawQuiz(source, fresh, k + 1)));
    expect(papers.some((items) => items.some((q) => q.type === 'code'))).toBe(true);
    const without = quiz(pool.filter((q) => q.type !== 'code'));
    for (let attempt = 1; attempt < 30; attempt += 1) {
      const paper = drawQuiz(source, fresh, attempt, 'default', { sansCode: true });
      expect(check(source, paper).every((q) => q.type !== 'code')).toBe(true);
      expect(paper).toEqual(drawQuiz(without, fresh, attempt));
    }
  });

  it('never serves a corrected question while the others make a paper', () => {
    const pool = Array.from({ length: 12 }, (_, i) => questions(i + 1, 2, 'nombre', 2, 'a')).flat();
    const source = quiz(pool, ['a']);
    const corrected = (id: string) => id.startsWith('MATH-101.C1.Q01');
    for (let attempt = 1; attempt < 30; attempt += 1) {
      const items = check(source, drawQuiz(source, { ...fresh, corrected }, attempt));
      expect(items.some((q) => corrected(q.id))).toBe(false);
    }
  });
});
