// Draws of « Je connais déjà » (V2.md §5): five questions per chapter for a module test, three for a section.

import { describe, expect, it } from 'vitest';
import type { ChapterContent, ChapterPractice, ChapterQuiz, Question } from '../../content/types';
import type { DrawState } from '../quiz/draw';
import { drawChapterTest, drawSectionTest, isSummary, needed } from './draw';

function question(id: string, niveau: number, kp: string | null, extra: Partial<Question> = {}): Question {
  return {
    id, question_id: id.split('/')[0]!, jeu: null, usage: 'quiz', type: 'nombre', niveau, competences: ['a'], kp, points: 1,
    enonce_md: '', parts: [{ id: '', type: 'nombre' }], indices_md: [], solution_md: '', calculatrice: null, ...extra,
  } as unknown as Question;
}
function quizOf(pool: Question[]): ChapterQuiz {
  return { id: 'MATH-101.C1', pool: pool.map((q) => q.id), questions: Object.fromEntries(pool.map((q) => [q.id, q])), seuil: 0.8 } as unknown as ChapterQuiz;
}
const fresh: DrawState = { seen: () => 0, corrected: () => false };
const two = (id: string, niveau: number, kp: string | null, extra: Partial<Question> = {}) =>
  [question(`${id}/1`, niveau, kp, extra), question(`${id}/2`, niveau, kp, extra)];

describe('module test: five questions per chapter', () => {
  const pool = [
    ...['a', 'b', 'c', 'd', 'e', 'f'].flatMap((kp, k) => [...two(`Q0${k}`, 1, kp), ...two(`Q1${k}`, 2, kp)]),
    ...two('Q20', 3, 'a'),
  ];
  const quiz = quizOf(pool);

  it('takes different questions on different notions, level 2 or more when the pool has them, and is stable', () => {
    for (let attempt = 1; attempt < 40; attempt += 1) {
      const paper = drawChapterTest(quiz, fresh, attempt);
      const items = paper.map((id) => quiz.questions[id]!);
      expect(items).toHaveLength(5);
      expect(new Set(items.map((q) => q.question_id)).size).toBe(5);
      expect(new Set(items.map((q) => q.kp)).size).toBe(5);
      expect(items.every((q) => q.niveau >= 2)).toBe(true);
      expect(drawChapterTest(quiz, fresh, attempt)).toEqual(paper);
      expect(paper).toEqual([...paper].sort((a, b) => quiz.pool.indexOf(a) - quiz.pool.indexOf(b)));
    }
    expect(new Set(Array.from({ length: 20 }, (_, k) => drawChapterTest(quiz, fresh, k + 1).join())).size).toBeGreaterThan(5);
  });

  it('a second test asks other questions, never one whose correction was shown while others are left', () => {
    const first = drawChapterTest(quiz, fresh, 1);
    const after: DrawState = { seen: (id) => (first.includes(id) ? 1 : 0), corrected: (id) => first.includes(id) };
    const second = drawChapterTest(quiz, after, 2);
    expect(second.some((id) => first.includes(id))).toBe(false);
    const used = quizOf([...two('Q01', 2, 'a'), ...two('Q02', 2, 'b')]);
    expect(drawChapterTest(used, { seen: () => 1, corrected: () => true }, 2)).toHaveLength(2);
  });

  it('keeps to two choice questions, and to what the pool has', () => {
    const qcm = { type: 'qcm' } as Partial<Question>;
    const mixed = quizOf([...['a', 'b', 'c', 'd'].map((kp, k) => question(`Q0${k}`, 3, kp, qcm)), ...['e', 'f', 'g'].map((kp, k) => question(`Q1${k}`, 1, kp))]);
    for (let attempt = 1; attempt < 20; attempt += 1) {
      expect(drawChapterTest(mixed, fresh, attempt).filter((id) => mixed.questions[id]!.type === 'qcm')).toHaveLength(2);
    }
    // Chapters converted from their lesson: questions without a notion of their own, spread over the fallback one.
    const auto = quizOf([...two('Q01', 2, null, { kp_repli: 'S1' }), ...two('Q02', 2, null, { kp_repli: 'S1' }),
      ...two('Q03', 1, null, { kp_repli: 'S2' }), ...two('Q04', 2, null, { kp_repli: 'S3' })]);
    expect(new Set(drawChapterTest(auto, fresh, 1).map((id) => id.split('/')[0])).size).toBe(4);
    expect(drawChapterTest(quizOf([]), fresh, 1)).toEqual([]);
  });

  it('the threshold of the quiz: 4 of 5, 7 of 8', () => {
    expect([needed(5, 0.8), needed(8, 0.8), needed(4, 0.8)]).toEqual([4, 7, 4]);
  });
});

describe('section test: three questions', () => {
  const card = (n: number, kp: string, extra: Record<string, unknown> = {}) => ({ id: `C.S1.c0${n}`, kind: 'explication', kp, ...extra });
  const chapter = {
    id: 'MATH-101.C1',
    sections: [
      { id: 'S1', titre: 'Un', cards: [card(1, 'a', { ref: 'K01/1' }), card(2, 'b'), card(3, 'a')] },
      { id: 'S2', titre: 'Deux', cards: [card(1, 'c')] },
      { id: 'S3', titre: 'Retenir', cards: [card(1, 'a', { kind: 'serie' }), card(2, 'b', { kind: 'recap' })] },
    ],
  } as unknown as ChapterContent;
  const items = [
    ...two('K01', 1, 'a'), ...two('K02', 1, 'a'), ...two('K03', 1, 'b'), question('E01', 1, 'c'), question('E02', 1, 'c'),
    question('E03', 1, 'c', { type: 'probleme', parts: [{ id: 'a' }, { id: 'b' }] as unknown as Question['parts'] }),
  ];
  const practice = { questions: Object.fromEntries(items.map((q) => [q.id, q])) } as unknown as ChapterPractice;
  const pools = new Map([['a', ['K01/1', 'K01/2', 'K02/1', 'K02/2']], ['b', ['K03/1', 'K03/2']], ['c', ['E01', 'E02', 'E03']]]);
  const draw = (section: number, seen: (id: string) => string | null = () => null, attempt = 1) =>
    drawSectionTest(chapter, section, practice, pools, seen, attempt);

  it('spreads three different questions over the notions of the section, never the one its cards ask', () => {
    for (let attempt = 1; attempt < 20; attempt += 1) {
      const paper = draw(0, () => null, attempt)!;
      expect(paper.map((q) => q.kp)).toEqual(['a', 'b', 'a']);
      expect(new Set(paper.map((q) => q.item.split('/')[0])).size).toBe(3);
      expect(paper.some((q) => q.item === 'K01/1')).toBe(false);
      expect(draw(0, () => null, attempt)).toEqual(paper);
    }
  });

  it('asks a value set never seen before one seen already', () => {
    const paper = draw(0, (id) => (id === 'K02/1' ? '2026-12-20' : null))!;
    expect(paper.map((q) => q.item)).toContain('K02/2');
  });

  it('is not offered without three single-answer questions, nor for the closing section', () => {
    expect(draw(1)).toBeNull();
    expect([isSummary(chapter, 0), isSummary(chapter, 1), isSummary(chapter, 2)]).toEqual([false, false, true]);
    expect(draw(2)).toBeNull();
    expect(draw(9)).toBeNull();
  });
});
