// A module test in progress (docs/quant_academy/V2.md §5): « Je connais déjà ce module ». The log keeps the verdicts
// (chapter_tested, one per chapter); this device keeps the paper of the chapter being answered, so that a reload or
// a closed app comes back to the same question. A copy that cannot be written waits in memory (store/unsaved.ts), and is
// read from there first. Pure functions, except those that read and write the copy.

import { useMemo } from 'react';
import type { Answers, ChapterInfo, ModuleInfo } from '../content/types';
import { nextDay } from '../engine/time/calendar';
import { dropKv, getKv, listKv, useLive } from './db';
import { appendAll, chapterSetAside } from './events';
import { quizOpensAt, quizzesOf, testsOf, understood, type ChapterTestRecord, type LearnerState } from './learner';
import { forgetTest, retryUnsaved, unsaved, useUnsaved, writeTest } from './unsaved';

const PREFIX = 'test:';

export interface TestPaper {
  chapter: string;
  tentative: number;
  quizzes: number;                             // quizzes of the chapter handed in before the questions were drawn
  items: string[];                             // the questions drawn, in order
  answers: Record<string, Answers | null>;     // null: « Je ne sais pas »
  index: number;
  ms: number;                                  // time spent before the last save
}

export interface TestDraft {
  test_id: string;
  module: string;
  chapters: string[];                          // chapters to test, in the order of the module
  paper: TestPaper | null;                     // null between two chapters
}

export const testKey = (module: string): string => PREFIX + module;

export async function saveDraft(draft: TestDraft): Promise<void> {
  if (await writeTest(testKey(draft.module), draft)) await retryUnsaved();                  // there is room again, if there was none
}

/** The last copy of the test of a module: what could not be written first, else what is on this device (another tab may
 * have gone further there). */
export async function readDraft(module: string): Promise<TestDraft | undefined> {
  return unsaved().tests.get(testKey(module)) ?? await getKv<TestDraft>(testKey(module)).catch(() => undefined);
}

export async function dropDraft(module: string): Promise<void> {
  forgetTest(testKey(module));
  await dropKv(testKey(module)).catch(() => undefined);
}

/** Every module test in progress on this device, live. */
export function useDrafts(): TestDraft[] | undefined {
  const saved = useLive(() => listKv<TestDraft>(PREFIX), []);
  const { tests } = useUnsaved();
  return useMemo(() => {
    const waiting = [...tests.values()];
    return saved && [...saved.filter((draft) => !tests.has(testKey(draft.module))), ...waiting];
  }, [saved, tests]);
}

/** The chapters a module test is about: written, with a quiz, not understood yet. */
export function untested(module: ModuleInfo, learner: LearnerState): ChapterInfo[] {
  return module.chapitres.filter((chapter) => chapter.n_cards > 0 && chapter.has_quiz && !understood(learner, chapter.id));
}

/** A chapter can be tested again from this time, or null: now. A test missed shows the answers: the next one waits for
 * the next day. A quiz missed keeps its own delay (`delaysH`, v1), which a module test does not go round. */
export function testOpensAt(learner: LearnerState, chapter: string, delaysH: readonly number[], now: Date): Date | null {
  const quiz = quizOpensAt(learner, chapter, delaysH, now);
  const last = testsOf(learner, chapter).at(-1);
  const again = last && !last.passed ? nextDay(last.ts) : null;
  const retest = again !== null && again.getTime() > now.getTime() ? again : null;
  if (quiz === null || retest === null) return quiz ?? retest;
  return quiz.getTime() > retest.getTime() ? quiz : retest;
}

/** Those a new test can ask about now. */
export function testable(module: ModuleInfo, learner: LearnerState, delaysH: readonly number[], now: Date): ChapterInfo[] {
  return untested(module, learner).filter((chapter) => testOpensAt(learner, chapter.id, delaysH, now) === null);
}

/** The first time a chapter of the module can be tested again, when none can be now. */
export function moduleOpensAt(module: ModuleInfo, learner: LearnerState, delaysH: readonly number[], now: Date): Date | null {
  const dates = untested(module, learner).map((chapter) => testOpensAt(learner, chapter.id, delaysH, now));
  if (dates.length === 0 || dates.includes(null)) return null;
  return (dates as Date[]).reduce((a, b) => (b.getTime() < a.getTime() ? b : a));
}

/** The verdicts given so far in one module test. */
export function verdictsOf(learner: LearnerState, testId: string): Map<string, ChapterTestRecord> {
  return new Map(learner.tests.filter((test) => test.test === testId).map((test) => [test.chapter, test]));
}

/** The chapters this test can ask about now: no verdict in it, not understood in another way since, and open to a test. A
 * test begun does not go round testOpensAt: a quiz missed since, or the same chapter missed on another device, has just
 * shown the answers. */
export function remaining(draft: TestDraft, learner: LearnerState, delaysH: readonly number[], now: Date): string[] {
  const done = verdictsOf(learner, draft.test_id);
  return draft.chapters.filter((chapter) => !done.has(chapter) && !understood(learner, chapter) && testOpensAt(learner, chapter, delaysH, now) === null);
}

/** What made the paper in progress useless since its questions were drawn, the last one: a test of the chapter handed in
 * elsewhere (one verdict is enough), or its quiz, here or elsewhere. Its answers are known now. null: it still counts. */
export function outdated(paper: TestPaper, learner: LearnerState): 'test' | 'quiz' | null {
  const tests = testsOf(learner, paper.chapter);
  const quizzes = quizzesOf(learner, paper.chapter);
  const test = tests.length >= paper.tentative ? tests.at(-1)! : null;
  const quiz = quizzes.length > paper.quizzes ? quizzes.at(-1)! : null;
  if (quiz !== null && (test === null || quiz.ts > test.ts)) return 'quiz';
  return test === null ? null : 'test';
}

/** The answers that are only in the copy of a test in progress: never online, lost with it. */
export function heldAnswers(draft: TestDraft, learner: LearnerState): number {
  return draft.paper === null || outdated(draft.paper, learner) !== null ? 0 : Object.keys(draft.paper.answers).length;
}

/** The test in progress, if it is worth going on with: a question answered or a chapter with its verdict, and a chapter
 * left. A test only opened is not begun. */
export function begun(draft: TestDraft | undefined, learner: LearnerState, delaysH: readonly number[], now: Date): boolean {
  if (!draft || remaining(draft, learner, delaysH, now).length === 0) return false;
  return verdictsOf(learner, draft.test_id).size > 0 || heldAnswers(draft, learner) > 0;
}

/** « Passer tout le module sans test »: one event per chapter, and its test in progress is given up. */
export async function passModule(module: ModuleInfo, chapters: readonly string[]): Promise<void> {
  await appendAll(chapters.map((id) => chapterSetAside(id, 'module')));
  await dropDraft(module.id);
}
