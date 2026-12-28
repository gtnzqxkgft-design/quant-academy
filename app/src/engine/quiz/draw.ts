// The chapter quiz draw, ported from v1 (academy/engine/assessment.py draw_quiz_items, SPEC §5.2):
// - eligible items: never « corrigé » (an item whose correction was shown after an earlier quiz);
// - ordered by times seen, then by a seeded tie-break: sha256 of 'user|<chapitre>.QUIZ|attempt|item';
// - one item per chapter skill first, then the lowest `seen`;
// - a question comes once in a paper, whatever its number of value sets, as long as the pool allows it (question_id);
// - at most max_qcm choice questions and at least min_niveau2 items of level >= 2, enforced by an exact
//   feasibility test at every step;
// - the paper keeps the pool order;
// - `sansCode`: Python is not on this device, the programs to write leave the pool before anything else.
// One difference, documented in V2.md §5: when the eligible items cannot make a paper any more (bank used
// up), v1 refuses the quiz; v2 draws again from the whole pool, least seen first, so the quiz stays open.

import type { ChapterQuiz, Question } from '../../content/types';
import { CHOICE_TYPES } from '../grading';
import { sha256Hex, utf8 } from '../grading/pyrandom';

export interface DrawState {
  seen: (itemId: string) => number;
  corrected: (itemId: string) => boolean;
}

function isChoice(q: Question): boolean {
  return CHOICE_TYPES.includes(q.type);
}

function skillsOf(q: Question): string[] {
  const out: string[] = [];
  for (const skill of q.competences) if (!out.includes(skill)) out.push(skill);
  return out;
}

export function feasible(chosen: readonly Question[], rest: readonly Question[], n: number, maxQcm: number, minLevel2: number): boolean {
  const missing = n - chosen.length;
  const qcmChosen = chosen.filter(isChoice).length;
  const level2Chosen = chosen.filter((q) => q.niveau >= 2).length;
  if (missing < 0 || qcmChosen > maxQcm) return false;
  const qcm = rest.filter(isChoice);
  const other = rest.filter((q) => !isChoice(q));
  const qcmL2 = qcm.filter((q) => q.niveau >= 2).length;
  const otherL2 = other.filter((q) => q.niveau >= 2).length;
  for (let nQcm = 0; nQcm <= Math.min(maxQcm - qcmChosen, qcm.length); nQcm += 1) {
    const nOther = missing - nQcm;
    if (nOther < 0 || nOther > other.length) continue;
    if (level2Chosen + Math.min(nOther, otherL2) + Math.min(nQcm, qcmL2) >= minLevel2) return true;
  }
  return false;
}

export function rank(parts: readonly (string | number)[]): string {
  return sha256Hex(utf8(parts.map(String).join('|')));
}

/** The first item of every authored question (the value sets of a question share its type and level). */
function onePerQuestion(items: readonly Question[]): Question[] {
  const first = new Map<string, Question>();
  for (const q of items) if (!first.has(q.question_id)) first.set(q.question_id, q);
  return [...first.values()];
}

function drawFrom(quiz: ChapterQuiz, candidates: Question[], state: DrawState, seed: readonly (string | number)[]): Question[] | null {
  const n = quiz.n_questions;
  const ranks = new Map(candidates.map((q) => [q.id, rank([...seed, q.id])]));
  const ordered = [...candidates].sort((a, b) => state.seen(a.id) - state.seen(b.id)
    || (ranks.get(a.id)! < ranks.get(b.id)! ? -1 : ranks.get(a.id)! > ranks.get(b.id)! ? 1 : 0));
  if (!feasible([], ordered, n, quiz.max_qcm, quiz.min_niveau2)) return null;
  const distinct = feasible([], onePerQuestion(ordered), n, quiz.max_qcm, quiz.min_niveau2);   // n different questions exist
  const chosen: Question[] = [];
  const take = (candidate: Question): boolean => {
    const picked = [...chosen, candidate];
    const ids = new Set(picked.map((q) => q.id));
    const questions = new Set(picked.map((q) => q.question_id));
    const rest = distinct ? onePerQuestion(ordered.filter((q) => !questions.has(q.question_id)))
      : ordered.filter((q) => !ids.has(q.id));
    if (feasible(picked, rest, n, quiz.max_qcm, quiz.min_niveau2)) {
      chosen.push(candidate);
      return true;
    }
    return false;
  };
  // New questions first, then, if a paper of different questions does not exist, other value sets.
  function* open(): Generator<Question> {
    for (const repeat of distinct ? [false] : [false, true]) {
      for (const q of ordered) {
        if (chosen.some((other) => other.id === q.id) || chosen.some((other) => other.question_id === q.question_id) !== repeat) continue;
        yield q;
      }
    }
  }
  for (const skill of quiz.competences) {
    if (chosen.length >= n) break;
    if (chosen.some((q) => skillsOf(q).includes(skill))) continue;
    for (const candidate of open()) {
      if (skillsOf(candidate).includes(skill) && take(candidate)) break;
    }
  }
  for (const candidate of open()) {
    if (chosen.length >= n) break;
    take(candidate);
  }
  if (chosen.length < n) return null;
  const position = new Map(quiz.pool.map((id, k) => [id, k]));
  return chosen.sort((a, b) => position.get(a.id)! - position.get(b.id)!);
}

/** The item ids of the paper for attempt `attempt` (1-based). */
export function drawQuiz(quiz: ChapterQuiz, state: DrawState, attempt: number, user = 'default', { sansCode = false }: { sansCode?: boolean } = {}): string[] {
  const pool = quiz.pool.map((id) => quiz.questions[id]).filter((q): q is Question => q !== undefined && !(sansCode && q.type === 'code'));
  const seed = [user, `${quiz.id}.QUIZ`, attempt];
  const eligible = pool.filter((q) => !state.corrected(q.id));
  const paper = drawFrom(quiz, eligible, state, seed) ?? drawFrom(quiz, pool, state, seed);
  return paper ? paper.map((q) => q.id) : pool.slice(0, quiz.n_questions).map((q) => q.id);
}
