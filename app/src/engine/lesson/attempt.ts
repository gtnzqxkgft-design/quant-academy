// What happens when the student checks an answer on a card (docs/quant_academy/recherche/05_synthese.md
// §2.4): the grader's verdict, the nudge tied to the recognised error, the generic nudge or the first
// hint otherwise, the step-by-step solution after two wrong tries. An unreadable input is never
// counted as a try. Pure functions: the UI keeps the state and writes the events.

import type { Answers, QPart, Question } from '../../content/types';
import { unitLabel } from '../../ui/format';
import {
  CHOICE_TYPES, CODE, NOT_A_TRY_MESSAGE, ORDER_TYPE, SORTIE, grade, incompleteParts, keyText, nearestOrder, outputForm, type GradeResult,
} from '../grading';

export const NNBSP = ' ';

/** The rule SOLUTION_MIN_WRONG = 2 of v1: the solution comes after the second wrong try. */
export const MAX_TRIES = 2;

export const HYPERCORRECTION =
  `Erreur commise avec certitude${NNBSP}: c'est le meilleur moment pour corriger cette idée. On la revoit demain.`;
/** Same sentence for a notion that has no review question yet: no promise about tomorrow. */
export const HYPERCORRECTION_LATER =
  `Erreur commise avec certitude${NNBSP}: c'est le meilleur moment pour corriger cette idée. Relis la solution avant de continuer.`;

export type Verdict = 'correct' | 'incorrect';

export type CheckOutcome =
  | { counted: true; verdict: Verdict; result: GradeResult }
  | { counted: false; message: string; result: GradeResult };

function partLabel(question: Question, partId: string): string {
  return question.parts.length > 1 && partId ? `Partie ${partId}${NNBSP}: ` : '';
}

/** Grade the answers; an incomplete or unreadable answer is not a try (§5.6 of the SPEC). */
export function checkAnswers(question: Question, answers: Answers): CheckOutcome {
  const result = grade(question, answers);
  const incomplete = incompleteParts(question, result);
  if (incomplete.length > 0 || ['invalide', 'vide', 'ne_sait_pas'].includes(result.status)) {
    const unreadable = result.parts.find((part) => part.status === 'invalide' && part.feedback);
    const message = unreadable
      ? partLabel(question, unreadable.part_id) + unreadable.feedback!
      : NOT_A_TRY_MESSAGE;
    return { counted: false, message, result };
  }
  return { counted: true, verdict: result.status === 'correct' ? 'correct' : 'incorrect', result };
}

export interface Nudge {
  html: string | null;        // rendered HTML from the content (retour_html, indices_html)
  text: string | null;        // plain text (grader message, generic nudge)
  prefix: string;             // 'Partie b : ' on a question with several parts
  hint: number | null;        // index of the hint used, if the nudge is a hint
}

function genericNudge(part: QPart | undefined): string {
  if (part && CHOICE_TYPES.includes(part.type)) return 'Reprends les propositions une à une avant de choisir.';
  if (part && part.type === ORDER_TYPE && part.forme === CODE) return 'Suis chaque nom : quelle ligne lui donne sa valeur, et quelle ligne s\'en sert ?';
  if (part && part.type === ORDER_TYPE) return 'Trouve d\'abord le premier et le dernier, puis range les autres entre les deux.';
  if (part?.forme === SORTIE) {
    return /^\s*[A-Za-z_]\w*\s*=/m.test(part.affiche ?? '') ? 'Suis le programme ligne par ligne, sur papier : que vaut chaque nom ?'
      : 'Reprends chaque ligne : Python doit-il recopier un texte, ou faire un calcul ?';
  }
  if (part && part.type === 'texte') return 'Vérifie le mot exact demandé et son orthographe, puis réessaie.';
  return 'Reprends le calcul étape par étape, puis réessaie.';
}

/** An answer right but for a detail of typing: which one. A phone puts capitals and drops spaces by itself. */
function nearly(part: QPart | undefined, given: string): string | null {
  if (part === undefined || part.type !== 'texte' || !(part.strict || part.forme === SORTIE)) return null;
  const form = part.forme === SORTIE ? outputForm : (text: string) => text.trim();
  const same = (simple: (text: string) => string) => part.acceptees.some((key) => simple(form(key)) === simple(form(given)));
  const spaces = (text: string) => text.replace(/[^\S\n]+/g, '');
  const quotes = (text: string) => text.replace(/["'`]/g, '');
  if (part.forme === SORTIE && /\bprint\s*\(/.test(given)) return `Écris ce qui apparaît à l'écran, pas la ligne du programme${NNBSP}: que devient print${NNBSP}?`;
  if (same(spaces)) return part.forme === SORTIE ? 'Tout y est, aux espaces près. Python recopie chaque espace du texte.' : 'Tout y est, aux espaces près. Compare-les avec la leçon.';
  if (same((text) => text.toLowerCase())) return 'Tout y est, à une majuscule près. Pour l\'ordinateur, « A » et « a » sont deux lettres différentes.';
  if (same(quotes)) return part.forme === SORTIE ? 'Tout y est, mais les guillemets se voient-ils à l\'écran ?' : 'Tout y est, mais des guillemets sont en trop.';
  if (part.forme === SORTIE && same((text) => text.replace(/\s+/g, ''))) return 'Tu as les bons morceaux. À quel moment Python passe-t-il à la ligne ?';
  return null;
}

/** The nudge after a wrong try: the feedback of the recognised error, else the first hint, else a
 * generic nudge. Never the key. */
export function nudge(question: Question, result: GradeResult, answers: Answers): Nudge {
  for (const graded of result.parts) {
    if (graded.status !== 'incorrect') continue;
    const part = question.parts.find((p) => p.id === graded.part_id);
    if (part === undefined) continue;
    const prefix = partLabel(question, part.id);
    if (CHOICE_TYPES.includes(part.type)) {
      const raw = answers[part.id];
      if (Array.isArray(raw)) {
        for (const index of raw) {
          const choice = part.choix[index];
          if (choice && !choice.correct && choice.retour_html) return { html: choice.retour_html, text: null, prefix, hint: null };
        }
      }
      continue;
    }
    if (graded.error_tag) {
      const trap = part.pieges.find((t) => t.erreur === graded.error_tag && t.retour_md === graded.feedback)
        ?? part.pieges.find((t) => t.erreur === graded.error_tag);
      if (trap?.retour_html) return { html: trap.retour_html, text: null, prefix, hint: null };
      if (graded.feedback) return { html: null, text: graded.feedback, prefix, hint: null };
    }
  }
  const firstWrong = result.parts.find((p) => p.status === 'incorrect');
  const part = question.parts.find((p) => p.id === firstWrong?.part_id) ?? question.parts[0];
  const near = part === undefined ? null : nearly(part, String(answers[part.id] ?? ''));
  if (near !== null) return { html: null, text: near, prefix: partLabel(question, part!.id), hint: null };
  // Elements in the wrong order: how many are at their place, then the hint.
  const placed = part?.type === ORDER_TYPE && firstWrong?.feedback ? `${partLabel(question, part.id)}${firstWrong.feedback} `
    : part?.forme === SORTIE ? outputGap(String(answers[part.id] ?? ''), part.acceptees[0] ?? '') : '';
  const hint = question.indices_html?.[0];
  if (hint) return { html: hint, text: null, prefix: placed, hint: 0 };
  return { html: null, text: genericNudge(part), prefix: placed, hint: null };
}

/** Of an output on several lines: how many lines, or which one is not right. The words are never given. */
function outputGap(given: string, expected: string): string {
  const [mine, right] = [outputForm(given), outputForm(expected)];
  return right.includes('\n') || mine.includes('\n') ? `${compareOutput(mine, right).nudge ?? ''} ` : '';
}

export interface KeyLine {
  label: string;              // 'a)' on a question with several parts
  html: string | null;        // for choices: the HTML of the right option(s)
  math: string | null;        // for a number or a formula: text with $…$ to render with KaTeX (grading.keyText)
  text?: string;              // for an answer in words: shown as it is typed (the dollars of `$F$1` are part of it)
  items?: string[];           // elements put in order: the HTML of each one, in the right order
  code?: string;              // lines of a program, or what it prints
}

/** The expected answer of each part, as shown with the solution. */
export function keyLines(question: Question): KeyLine[] {
  return question.parts.map((part) => {
    const label = question.parts.length > 1 && part.id ? `${part.id})` : '';
    if (CHOICE_TYPES.includes(part.type)) {
      const html = part.choix.filter((c) => c.correct).map((c) => c.texte_html ?? c.texte_md).join(' ; ');
      return { label, html, math: null };
    }
    if (part.type === ORDER_TYPE && part.forme === CODE) return { label, html: null, math: null, code: part.choix.map((c) => c.texte_md).join('\n') };
    if (part.forme === SORTIE && part.acceptees.length > 0) return { label, html: null, math: null, code: part.acceptees[0]! };
    if (part.type === ORDER_TYPE) return { label, html: null, math: null, items: part.choix.map((c) => c.texte_html ?? c.texte_md) };
    // A text answer: the first accepted form only (the others are its variants: article, case).
    if (part.type === 'texte' && part.acceptees.length > 0) return { label, html: null, math: null, text: part.acceptees[0]! };
    // keyText (the grader's) writes the unit as the content does ('$50$ EUR (à $0{,}005$ près)'): said in
    // words here ('50 euros').
    const text = keyText(part);
    const unit = part.unite && part.unite !== '%' ? `$ ${part.unite}` : '';
    const at = unit ? text.indexOf(unit) : -1;
    const math = at >= 0 ? `${text.slice(0, at + 1)} ${unitLabel(part.unite!)}${text.slice(at + unit.length)}` : text;
    return { label, html: null, math };
  });
}

/** The worked solution: the question's, else the parts' solutions (labelled). */
export function solutionHtml(question: Question): string {
  if (question.solution_html && question.solution_html.trim()) return question.solution_html;
  const parts = question.parts.filter((part) => part.solution_html && part.solution_html.trim());
  if (parts.length === 0) return '';
  if (question.parts.length === 1) return parts[0]!.solution_html!;
  return parts.map((part) => `<p><strong>${part.id})</strong> ${part.solution_html}</p>`).join('');
}

/** Whether a part's raw answer is filled in (the « Vérifier » button stays off otherwise). */
export function isFilled(raw: Answers[string] | undefined): boolean {
  if (raw === undefined || raw === null) return false;
  return typeof raw === 'string' ? raw.trim().length > 0 : raw.length > 0;
}

// --- « Prédis la sortie » (python cards): exact text after line-ending normalisation ------------------

export function normalizeOutput(text: string): string {
  return text.replace(/\r\n?/g, '\n').split('\n').map((line) => line.replace(/[ \t]+$/, '')).join('\n')
    .replace(/^\n+/, '').replace(/\n+$/, '');
}

export interface OutputCheck {
  ok: boolean;
  nudge: string | null;
}

export function compareOutput(given: string, expected: string): OutputCheck {
  const a = normalizeOutput(given);
  const b = normalizeOutput(expected);
  if (a === b) return { ok: true, nudge: null };
  const got = a.split('\n');
  const want = b.split('\n');
  if (got.length !== want.length) {
    const lines = (n: number) => `${n} ligne${n > 1 ? 's' : ''}`;
    return { ok: false, nudge: `Python affiche ${lines(want.length)}${NNBSP}; ta réponse en compte ${got.length}.` };
  }
  const k = want.findIndex((line, i) => line !== got[i]);
  if (want.length === 1) return { ok: false, nudge: 'Ta réponse ne correspond pas à ce qu\'affiche Python. Suis le programme ligne par ligne, sur papier.' };
  return { ok: false, nudge: `La ligne ${k + 1} ne correspond pas à ce qu'affiche Python.` };
}
