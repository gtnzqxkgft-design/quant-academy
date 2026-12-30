// A paper answered in one go: the chapter quiz (Quiz.tsx), a module test (ModuleTest.tsx) and the test of a section
// (lesson/SectionTest.tsx). One question at a time, no verdict before the end, then the correction.

import { Fragment, type ReactNode } from 'react';
import { Link } from 'wouter';
import type { Answers, ChapterInfo, NotionInfo, Question } from '../../content/types';
import { CODE, ORDER_TYPE, SORTIE, grade } from '../../engine/grading';
import { keyLines, solutionHtml } from '../../engine/lesson/attempt';
import { recall } from '../../engine/review/scheduler';
import { verdictDit, type Dit } from '../../python/erreurs';
import type { Verdict } from '../../python/python';
import { Explication } from '../../python/Sortie';
import type { QuizQuestionResult } from '../../store/events';
import type { LearnerState } from '../../store/learner';
import { ActionBar } from '../../ui/ActionBar';
import { TypedAnswer } from '../../ui/answerField';
import { CodeBlock } from '../../ui/CodeBlock';
import { Html } from '../../ui/Html';
import { Icon } from '../../ui/icons';
import { OrderSaid } from '../../ui/OrderList';
import { KeyLines } from '../lesson/KeyLines';
import { initialAnswers, useQuestionRun } from '../lesson/useQuestionRun';

export interface Graded {
  question: Question;
  answers: Answers | null;
  result: QuizQuestionResult;
  dit?: Dit;                    // a program: what is said of it
}

/** The notion a missed question sends to the reviews: the question's own; else its fallback notion
 * (`kp_repli`, the section it matches best) when that notion can be reviewed; else the most fragile
 * notion of the chapter with the same skill that was already seen, else the first one with that skill
 * and a review pool. A fallback notion only ever receives errors: a right answer counts for a notion only
 * when the question belongs to it (V2.md §4.4). */
export function notionFor(question: Question, chapter: ChapterInfo, learner: LearnerState | undefined, now: Date): string | null {
  if (question.kp) return question.kp;
  const pooled = new Set(chapter.notions.filter((n) => n.pool.length > 0).map((n) => n.id));
  if (question.kp_repli && pooled.has(question.kp_repli)) return question.kp_repli;
  const candidates = chapter.notions.filter((n) => question.competences.includes(n.competence));
  if (candidates.length === 0) return question.kp_repli ?? null;
  const seen = candidates
    .map((n) => ({ id: n.id, state: learner?.notions.get(n.id) }))
    .filter((c) => c.state !== undefined && pooled.has(c.id))
    .sort((a, b) => recall(a.state!.card, new Date(a.state!.seen), now, a.state!.errors > 0)
      - recall(b.state!.card, new Date(b.state!.seen), now, b.state!.errors > 0));
  return seen[0]?.id ?? candidates.find((n) => pooled.has(n.id))?.id ?? candidates[0]!.id;
}

/** What the student answered. Typed, it is shown letter for letter (`=$A6*D$1` keeps its dollars); a choice, as on its button: code,
 * maths and spaces already set at build. */
export function givenParts(question: Question, answers: Answers | null): ReactNode[] {
  if (answers === null) return [];
  return question.parts.flatMap((part) => {
    const value = answers[part.id];
    const label = question.parts.length > 1 && part.id ? `${part.id}) ` : '';
    if (part.programme && typeof value === 'string' && value.trim()) return [<CodeBlock key={part.id} code={value} caption="Ton programme" />];
    if (part.forme === SORTIE && typeof value === 'string' && value.trim()) return [<pre key={part.id} className="qa-output mt-2" tabIndex={0}>{value}</pre>];
    if (part.forme === CODE && Array.isArray(value) && value.length > 0) {
      return [<pre key={part.id} className="qa-output mt-2" tabIndex={0}>{value.map((i) => part.choix[i]?.texte_md ?? '').join('\n')}</pre>];
    }
    if (typeof value === 'string' && value.trim()) return [<Fragment key={part.id}>{label}<TypedAnswer part={part} value={value} /></Fragment>];
    if (Array.isArray(value) && value.length > 0 && part.type === ORDER_TYPE) {
      return [<div key={part.id}>{label}<OrderSaid items={value.map((i) => part.choix[i]?.texte_html ?? part.choix[i]?.texte_md ?? '')} /></div>];
    }
    if (Array.isArray(value) && value.length > 0) {
      const html = value.map((i) => part.choix[i]?.texte_html ?? part.choix[i]?.texte_md ?? '').join(', ');
      return [<Fragment key={part.id}>{label}<span dangerouslySetInnerHTML={{ __html: html }} /></Fragment>];
    }
    return [];
  });
}

/** Corrects a paper. A question no one answered is « vide »; a fallback notion (`repli`) is counted for an error only. `verdicts`: of the
 * programs, run before (src/python/); in a paper, anything but « juste » is wrong. */
export function gradePaper(questions: readonly Question[], all: Readonly<Record<string, Answers | null>>, chapter: ChapterInfo,
  learner: LearnerState | undefined, now: Date, verdicts: ReadonlyMap<string, Verdict> = new Map()): Graded[] {
  return questions.map((question) => {
    const given = all[question.id] ?? null;
    const kp = notionFor(question, chapter, learner, now);
    const repli = !question.kp && kp !== null ? { repli: true } : {};
    if (given === null) {
      return { question, answers: null, result: { id: question.id, statut: 'vide', awarded: 0, points: question.points, raw: {}, kp, ...repli } };
    }
    const verdict = verdicts.get(question.id);
    const part = question.parts[0];
    const said = verdict && part?.programme && verdict.etat !== 'juste'
      ? { dit: { ...verdictDit(verdict, part.programme, String(given[part.id] ?? '')), note: null } } : {};
    const result = grade(question, given, verdict);
    const statut: QuizQuestionResult['statut'] = result.status === 'correct' ? 'correct' : result.status === 'vide' ? 'vide' : 'incorrect';
    return { question, answers: given, result: { id: question.id, statut, awarded: result.awarded, points: result.points, raw: given, kp, ...repli }, ...said };
  });
}

/** The notions of the questions missed, in words, each once. */
export function missedNotions(graded: readonly Graded[], chapter: ChapterInfo): NotionInfo[] {
  const ids = new Set(graded.filter((g) => g.result.statut !== 'correct').map((g) => g.result.kp));
  return chapter.notions.filter((notion) => ids.has(notion.id));
}

/** What a paper adds to the reviews, in words: the notions its right answers prove, apart from those the lesson put there
 * already; or, for a chapter understood with none, that nothing of it comes back. */
export function ReviewsNote({ graded, chapter, learner, passed, className = '' }:
  { graded: readonly Graded[]; chapter: ChapterInfo; learner: LearnerState | undefined; passed: boolean; className?: string }) {
  const pooled = new Set(chapter.notions.filter((n) => n.pool.length > 0).map((n) => n.id));
  const proved = new Set(graded.filter((g) => g.result.statut === 'correct' && !g.result.repli).map((g) => g.result.kp)
    .filter((kp): kp is string => kp !== null && pooled.has(kp) && !learner?.notions.get(kp)?.taught));
  const n = proved.size;
  const reviewed = n > 0 || [...pooled].some((kp) => learner?.notions.has(kp));
  if (n === 0 && (!passed || reviewed)) return null;
  return (
    <p className={`qa-hint ${className}`} data-reviews={n}>
      {n > 0 ? `${n > 1 ? `${n} notions vérifiées sont` : 'Une notion vérifiée est'} dans tes révisions, à partir de demain.`
        : 'Aucune révision n\'est prévue pour ce chapitre\u202f: ses questions ne sont pas encore reliées à ses notions.'}
    </p>
  );
}

/** « À voir dans la leçon » : notions missed that no lesson has shown yet, with the way to it. */
export function MissedNotions({ notions, chapter, passed }: { notions: readonly NotionInfo[]; chapter: ChapterInfo; passed: boolean }) {
  return (
    <div className="mt-5" data-missed={notions.length}>
      <p className="qa-section-label flex items-center gap-2"><Icon name="cards" size={16} />À voir dans la leçon</p>
      <ul className="mt-2 flex flex-col gap-1.5">
        {notions.map((notion) => (
          <li key={notion.id} className="flex gap-2.5 items-baseline">
            <span className="qa-chip-dot" style={{ ['--qa-dot' as string]: 'var(--qa-retry)' }} aria-hidden="true" />
            <span>{notion.titre}</span>
          </li>
        ))}
      </ul>
      <p className="qa-hint mt-3">
        {notions.length > 1 ? 'Tu ne les as pas encore vues' : 'Tu ne l\'as pas encore vue'} en leçon{'\u202f'}: c'est elle qui {notions.length > 1 ? 'les' : 'la'} traite, pas tes révisions.
        {passed && <>{' '}<Link href={`/lecon/${chapter.id}`} className="underline underline-offset-2">Ouvrir la leçon</Link></>}
      </p>
    </div>
  );
}

export function PaperQuestion({ tag, question, initial, lastLabel, onAnswer, onSkip }:
  { tag: string; question: Question; initial: Answers | null; lastLabel: string | null; onAnswer: (a: Answers) => void; onSkip: () => void }) {
  const run = useQuestionRun(question, {
    card: null, kp: question.kp ?? '', confiance: false, closesCard: false, mode: 'collect',
    initial: initial ?? initialAnswers(question), onCollect: onAnswer,
  });
  return (
    <>
      <article className="qa-card qa-enter" data-kind="quiz" data-item={question.id}>
        <span className="qa-tag"><Icon name="flag" size={16} strokeWidth={2} />{tag}</span>
        <div className="mt-4">{run.view}</div>
      </article>
      <ActionBar primary={{ ...run.primary, label: lastLabel ?? 'Question suivante' }}
        secondary={{ label: 'Je ne sais pas', onClick: onSkip, settle: true }} />
    </>
  );
}

/** One corrected question, folded when it is right. `points`: the quiz counts points, the tests count questions. */
export function Correction({ graded, index, points = true }: { graded: Graded; index: number; points?: boolean }) {
  const { question, answers, result } = graded;
  const given = givenParts(question, answers);
  const solution = solutionHtml(question);
  const keys = keyLines(question);
  const tone = result.statut === 'correct' ? 'ok' : 'retry';
  return (
    <details className="qa-correction" data-tone={tone} open={result.statut !== 'correct'}>
      <summary>
        <span className="qa-correction-mark" aria-hidden="true">
          <Icon name={result.statut === 'correct' ? 'check' : 'cross'} size={16} strokeWidth={2.5} />
        </span>
        <span className="flex-1">Question {index + 1}</span>
        <span className="qa-num qa-hint">
          {result.statut === 'correct' ? 'juste' : result.statut === 'vide' ? 'sans réponse' : result.awarded > 0 ? 'en partie juste' : 'fausse'}
          {points && <>{' · '}{formatPoints(result.awarded)} / {formatPoints(result.points)}</>}
        </span>
      </summary>
      <div className="qa-correction-body">
        <Html html={question.enonce_html} className="qa-prose" />
        {question.parts.length > 1 && question.parts.map((part) => (
          <div key={part.id} className="qa-part-head mt-2"><span className="qa-part-id">{part.id})</span><Html html={part.enonce_html} className="qa-prose" /></div>
        ))}
        <div className="mt-3"><span className="qa-hint">Ta réponse{' '}: </span>{given.length > 0 ? given.map((part, k) => <Fragment key={k}>{k > 0 && ' ; '}{part}</Fragment>) : <span className="qa-hint">aucune</span>}</div>
        {graded.dit && <div className="qa-program-said"><p className="qa-section-label">{graded.dit.titre}</p><Explication dit={graded.dit} /></div>}
        {question.parts[0]?.programme ? <CodeBlock code={question.parts[0].programme.corrige} caption="Un programme juste" /> : <KeyLines keys={keys} className="mt-1" />}
        {solution && result.statut !== 'correct' && (
          <div className="qa-after"><p className="qa-section-label">Solution</p><Html html={solution} className="qa-prose" /></div>
        )}
      </div>
    </details>
  );
}

function formatPoints(value: number): string {
  return (Math.round(value * 100) / 100).toLocaleString('fr-FR');
}
