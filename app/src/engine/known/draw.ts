// Questions of « Je connais déjà » (docs/quant_academy/V2.md §5): five per chapter for a module test, taken from
// the quiz of each chapter; three for a section of a lesson, taken from the review pools of its notions. Both draws
// are deterministic (sha256 tie-break of the quiz draw), so a reload asks the same questions.

import type { ChapterContent, ChapterPractice, ChapterQuiz, Question } from '../../content/types';
import { CHOICE_TYPES } from '../grading';
import { rank, type DrawState } from '../quiz/draw';
import { PER_CHAPTER, PER_SECTION } from './counts';

/** Choice questions at most in the five: the share the quiz allows (4 of 8), rounded down. */
export const MAX_CHOICES = 2;

const isChoice = (q: Question): boolean => CHOICE_TYPES.includes(q.type);

/** Questions right needed out of `total`. */
export function needed(total: number, seuil: number): number {
  return Math.ceil(total * seuil - 1e-9);
}

/** The items of one chapter of a module test, in the order of the quiz pool. `attempt` is 1 for the first test of
 * this chapter. By preference, each time: a notion not asked yet, then level 2 or more, then the question seen
 * least. Never the same question twice; an item already corrected only when nothing else is left. No program to write. */
export function drawChapterTest(quiz: ChapterQuiz, state: DrawState, attempt: number, user = 'default'): string[] {
  const pool = quiz.pool.map((id) => quiz.questions[id]).filter((q): q is Question => q !== undefined && q.type !== 'code');
  const ranks = new Map(pool.map((q) => [q.id, rank([user, `${quiz.id}.TEST`, attempt, q.id])]));
  const total = Math.min(PER_CHAPTER, new Set(pool.map((q) => q.question_id)).size);
  const others = new Set(pool.filter((q) => !isChoice(q)).map((q) => q.question_id)).size;
  const maxChoices = Math.max(MAX_CHOICES, total - others);          // a pool of choice questions stays usable
  const chosen: Question[] = [];
  // Seen: any value set of the question, so that a second test asks other questions, not the same with new values.
  const seen = new Map<string, number>();
  for (const q of pool) seen.set(q.question_id, (seen.get(q.question_id) ?? 0) + state.seen(q.id));
  const notionOf = (q: Question): string => q.kp ?? q.kp_repli ?? q.question_id;
  while (chosen.length < total) {
    const asked = new Set(chosen.map((q) => q.question_id));
    const notions = new Set(chosen.map(notionOf));
    const choices = chosen.filter(isChoice).length;
    const open = pool.filter((q) => !asked.has(q.question_id) && (choices < maxChoices || !isChoice(q)));
    const score = (q: Question): number[] => [
      state.corrected(q.id) ? 1 : 0, notions.has(notionOf(q)) ? 1 : 0, q.niveau >= 2 ? 0 : 1,
      seen.get(q.question_id)!, state.seen(q.id),
    ];
    open.sort((a, b) => {
      const x = score(a);
      const y = score(b);
      for (let k = 0; k < x.length; k += 1) if (x[k] !== y[k]) return x[k]! - y[k]!;
      return ranks.get(a.id)! < ranks.get(b.id)! ? -1 : 1;
    });
    if (open.length === 0) break;
    chosen.push(open[0]!);
  }
  const position = new Map(quiz.pool.map((id, k) => [id, k]));
  return chosen.sort((a, b) => position.get(a.id)! - position.get(b.id)!).map((q) => q.id);
}

// ---- a section of a lesson -----------------------------------------------------------------------------

/** The last section of a chapter when it only sums up: a few cards, one of which is the closing « À retenir ». */
export function isSummary(chapter: ChapterContent, section: number): boolean {
  const cards = chapter.sections[section]?.cards ?? [];
  return section === chapter.sections.length - 1 && cards.length <= 4 && cards.some((card) => card.kind === 'recap');
}

/** Single-answer questions that can be asked without the lesson: one part, corrected by the machine. */
function askable(q: Question): boolean {
  return q.parts.length === 1 && q.type !== 'probleme' && q.parts[0]!.type !== 'code' && q.parts[0]!.type !== 'ouverte';
}

/** The three questions of a section, or null when its notions do not have enough of them (or for a closing
 * section): then nothing is offered. Different questions, spread over the notions of the section, value sets never
 * seen first, and those the cards of the section do not ask first. `pools`: review pool of each notion. */
export function drawSectionTest(chapter: ChapterContent, section: number, practice: ChapterPractice,
  pools: ReadonlyMap<string, readonly string[]>, lastSeen: (itemId: string) => string | null, attempt: number): { kp: string; item: string }[] | null {
  const part = chapter.sections[section];
  if (!part || isSummary(chapter, section)) return null;
  const onCards = new Set(part.cards.flatMap((card) => [card.ref ?? '', ...card.refs ?? []]));
  const kps = [...new Set(part.cards.map((card) => card.kp))];
  // One item per question and per notion: the best of its value sets.
  const queues = kps.map((kp) => {
    const items = (pools.get(kp) ?? []).map((id) => practice.questions[id]).filter((q): q is Question => q !== undefined && askable(q));
    // A date never seen is written '0': it sorts before any date.
    const key = new Map(items.map((q) => [q.id, [onCards.has(q.id) ? '1' : '0', lastSeen(q.id) ?? '0',
      rank(['default', `${chapter.id}.${part.id}.TEST`, attempt, q.id])].join(' ')]));
    items.sort((a, b) => (key.get(a.id)! < key.get(b.id)! ? -1 : 1));
    return { kp, items };
  });
  const out: { kp: string; item: string }[] = [];
  const asked = new Set<string>();
  for (let progress = true; progress && out.length < PER_SECTION;) {
    progress = false;
    for (const { kp, items } of queues) {
      const q = items.find((item) => !asked.has(item.question_id));
      if (!q || out.length >= PER_SECTION) continue;
      asked.add(q.question_id);
      out.push({ kp, item: q.id });
      progress = true;
    }
  }
  return out.length >= PER_SECTION ? out : null;
}
