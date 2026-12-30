// One question on a card, with the error path of synthèse §2.4:
//   1st wrong try -> the nudge tied to the error (or the first hint, or a generic nudge), « Réessayer » ;
//   right at the 2nd try, or at a question of level 3 or 4 -> « Juste. » and the method ;
//   2nd wrong try -> the solution step by step ;
//   wrong while « Sûr » -> the hypercorrection sentence.
// An unreadable answer is never counted: the grader's message is shown and nothing is written.
// The hook returns the pieces (statement and inputs, feedback sheet, main action) so that each card
// can place them; in a lesson the events are written here, elsewhere (practice, reviews) the screen
// writes its own from `onTry`. Practice and reviews add graded hints on demand (indices_html, a second
// button); the quiz (`collect`) only gathers the answers: no verdict before the end.
// A program to write goes by its own rules, with the same pieces: src/python/CodeAnswer.tsx.

import { createContext, useCallback, useContext, useEffect, useMemo, useRef, useState, type ReactNode } from 'react';
import type { Tried } from '../../engine/manip/attempt';
import type { Answers, QPart, Question, RawAnswer } from '../../content/types';
import { CHOICE_TYPES, ORDER_TYPE, SORTIE, displayOrder } from '../../engine/grading';
import { programOf, useCodeRun } from '../../python/CodeAnswer';
import { TryIt } from '../../python/TryIt';
import {
  HYPERCORRECTION, HYPERCORRECTION_LATER, MAX_TRIES, checkAnswers, isFilled, keyLines, nudge, solutionHtml, type Nudge,
} from '../../engine/lesson/attempt';
import { sortOrders } from '../../engine/lesson/sortOrders';
import {
  append, cardAnswered, hintRevealed, missionAnswered, solutionRevealed, type CardRef, type CardStatus, type Confidence as Level,
  type Context,
} from '../../store/events';
import type { Action } from '../../ui/ActionBar';
import { Sheet } from '../../ui/ActionBar';
import { Choices, type ChoiceState } from '../../ui/Choices';
import { CodeBlock } from '../../ui/CodeBlock';
import { LEVELS } from '../../ui/Confidence';
import { withQuestion } from '../../ui/demande';
import { useUnsaved } from '../../store/unsaved';
import { Html } from '../../ui/Html';
import { Icon } from '../../ui/icons';
import { spokenText } from '../../ui/format';
import { MathInput, type FieldState } from '../../ui/MathInput';
import { OrderList } from '../../ui/OrderList';
import { KeyLines } from './KeyLines';

export type RunMode = 'graded' | 'mission' | 'collect';

/** Notions that have questions for the reviews (the manifest's pools): only those are announced as
 * coming back in the reviews. */
export const ReviewableContext = createContext<ReadonlySet<string>>(new Set());

export function useReviewable(kp: string | null | undefined): boolean {
  const reviewable = useContext(ReviewableContext);
  return kp != null && reviewable.has(kp);
}

/** A counted try, for the screens that write their own events (practice, reviews). */
export interface TryInfo {
  attempt: number;              // 1 or 2; more for a program
  statut: CardStatus;           // 'lu': a program left on its solution
  right: boolean;
  final: boolean;               // closes the question
  raw: Answers;
  confidence: Level | null;
  errorTag: string | null;
  hints: number;                // hints shown before this try (button and nudges)
  elapsed: number;              // ms since the question was shown (or the previous try)
  solution: boolean;            // the solution is shown after this try
}

export interface RunOptions {
  card: CardRef | null;         // the lesson card (its events carry its edition); null outside a lesson
  kp: string;
  confiance: boolean;
  mode?: RunMode;
  closesCard: boolean;          // closing this question closes the card (event `final`)
  retourMission?: boolean;
  layout?: 'default' | 'sort';  // `classer`: one row of options per item
  showStatement?: boolean;      // false when the card already shows the statement
  number?: string;              // 'Question 2 sur 3' in a recap
  carte?: string;               // kind of the card, written in card_answered (learner.ts: some kinds are not a test)
  autoFocus?: boolean;          // false when the card starts with something else than the answer (« manipuler »)
  context?: Context;            // 'lecon' (default): card events; 'pratique', 'revision': `onTry`
  onTry?: (info: TryInfo) => void;
  hintButton?: boolean;         // graded hints on demand (practice, reviews)
  initial?: Answers;            // collect: answers already given (back to an earlier question)
  onCollect?: (answers: Answers) => void;   // collect: the answer is readable, go on
  onAnswers?: (answers: Answers) => void;   // collect: every change
  pourquoi?: string | null;     // said in the panel of a right answer: why it is right, in a few lines
  suite?: boolean;              // the page says more under the answer: the panel leads to it
  onLater?: () => void;         // a program, and Python is not on the device: « Plus tard »
}

export interface QuestionRun {
  view: ReactNode;
  sheet: ReactNode | null;
  primary: Action;
  secondary: Action | null;     // « Indice » when hints are on demand
  closed: boolean;
  right: boolean;               // closed on a right answer
  firstTry: boolean | null;
  hadError: boolean;
  solutionShown: boolean;       // closed after a second wrong try: the solution is on screen
  methodShown: boolean;         // closed on a right answer, with the same text under « Méthode »
  confidence: Level | null;
  answers: Answers;
  tried: readonly Tried[];      // the numbers refused at the last check, for the figure beside the question
}

type Phase = 'answer' | 'feedback' | 'closed';

const NONE_TRIED: readonly Tried[] = [];

interface LastCheck {
  verdict: 'correct' | 'incorrect';
  partStatus: Record<string, 'correct' | 'incorrect' | 'other'>;
  nudge: Nudge | null;
  tried: Tried[];
}

export function initialAnswers(question: Question): Answers {
  const out: Answers = {};
  for (const part of question.parts) out[part.id] = CHOICE_TYPES.includes(part.type) || part.type === ORDER_TYPE ? [] : '';
  return out;
}

function firstErrorTag(result: { parts: { status: string; error_tag: string | null }[] }): string | null {
  return result.parts.find((p) => p.status === 'incorrect' && p.error_tag)?.error_tag ?? null;
}

/** One part whose statement is the question's: the exporter leaves it empty (no copy), older files
 * repeat it. */
function sameStatement(question: Question): boolean {
  if (question.parts.length !== 1) return false;
  const own = question.parts[0]!.enonce_md.trim();
  return own === '' || own === question.enonce_md.trim();
}

/** The question of a card never changes while the card is on screen: neither does the hook that asks it. */
export function useQuestionRun(question: Question, options: RunOptions): QuestionRun {
  const reviewable = useReviewable(options.kp);
  return programOf(question) !== null ? useCodeRun(question, options, reviewable) : useTypedRun(question, options, reviewable);
}

function useTypedRun(question: Question, options: RunOptions, reviewable: boolean): QuestionRun {
  const { card, kp, confiance, mode = 'graded', closesCard, retourMission = false, layout = 'default',
    autoFocus = true } = options;
  const context: Context = options.context ?? 'lecon';
  const unsaved = useUnsaved();                      // « Réponse enregistrée » only when it is
  const [answers, setAnswers] = useState<Answers>(() => options.initial ?? initialAnswers(question));
  const [hintsShown, setHintsShown] = useState(0);   // hints shown: on demand, or as the nudge of a wrong try
  const onAnswersRef = useRef(options.onAnswers);
  onAnswersRef.current = options.onAnswers;
  const [confidence, setConfidence] = useState<Level | null>(null);
  const [phase, setPhase] = useState<Phase>('answer');
  const [tries, setTries] = useState(0);
  const [firstTry, setFirstTry] = useState<boolean | null>(null);
  const [last, setLast] = useState<LastCheck | null>(null);
  const [notice, setNotice] = useState<string | null>(null);
  const [struck, setStruck] = useState<Record<string, number[]>>({});
  const [lockedParts, setLockedParts] = useState<Record<string, boolean>>({});
  const [shake, setShake] = useState(0);
  const since = useRef(performance.now());
  const inputs = useRef<Record<string, HTMLInputElement | HTMLTextAreaElement | null>>({});
  const afterRef = useRef<HTMLDivElement | null>(null);

  const orders = useMemo(() => (layout === 'sort' ? sortOrders(question)
    : Object.fromEntries(question.parts.map((part) => [part.id, displayOrder(part, question.id + part.id)]))), [question, layout]);
  // Elements to put in order, after a wrong try: they stay as the student left them, and wait for a move.
  const [leftAs, setLeftAs] = useState<Record<string, number[]>>({});

  const closed = phase === 'closed';
  const hadError = tries > 0 && firstTry === false;
  const ready = question.parts.every((part) => lockedParts[part.id] || isFilled(answers[part.id]));

  useEffect(() => { onAnswersRef.current?.(answers); }, [answers]);

  const setPart = useCallback((partId: string, value: RawAnswer) => {
    setAnswers((prev) => ({ ...prev, [partId]: value }));
    setNotice(null);
  }, []);

  const toggleChoice = useCallback((part: QPart, index: number) => {
    setAnswers((prev) => {
      const current = (prev[part.id] as number[] | null) ?? [];
      if (part.type === 'qcm') return { ...prev, [part.id]: [index] };
      const next = current.includes(index) ? current.filter((i) => i !== index) : [...current, index].sort((a, b) => a - b);
      return { ...prev, [part.id]: next };
    });
    setNotice(null);
  }, []);

  // Number keys choose an option of the first choice part (1 to 9, display order).
  useEffect(() => {
    if (layout === 'sort') return;
    const part = question.parts.find((p) => CHOICE_TYPES.includes(p.type));
    if (!part || phase !== 'answer' || lockedParts[part.id]) return;
    const onKey = (event: KeyboardEvent) => {
      const target = event.target as HTMLElement | null;
      // A slider keeps the focus once moved, and takes no digit: the number keys still choose an option.
      const typing = target?.tagName === 'TEXTAREA' || (target?.tagName === 'INPUT' && (target as HTMLInputElement).type !== 'range');
      if (typing || event.ctrlKey || event.metaKey || event.altKey) return;
      const n = Number(event.key);
      if (!Number.isInteger(n) || n < 1) return;
      const index = orders[part.id]?.[n - 1];
      if (index === undefined || (struck[part.id] ?? []).includes(index)) return;
      event.preventDefault();
      toggleChoice(part, index);
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [question, phase, orders, struck, lockedParts, layout, toggleChoice]);

  // Right at the first try: the method shows too from level 3 on, where it says how to think and what to say aloud.
  const solution = solutionHtml(question);
  const showMethod = closed && mode === 'graded' && last?.verdict === 'correct' && (tries >= 2 || question.niveau >= 3) && solution !== '';

  useEffect(() => {
    if (closed && afterRef.current && (showMethod || last?.verdict === 'incorrect')) {
      const still = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
      afterRef.current.scrollIntoView({ block: 'nearest', behavior: still ? 'auto' : 'smooth' });
    }
  }, [closed, showMethod, last]);

  // After a check, the feedback sheet rises at the bottom: keep the answer given (the chosen option, the
  // field, the confidence) visible just above it, on a phone too.
  useEffect(() => {
    if (last === null) return undefined;
    let frame = requestAnimationFrame(() => {
      frame = requestAnimationFrame(() => {
        const bar = document.querySelector('.qa-actionbar');
        const given = [...document.querySelectorAll<HTMLElement>(
          '.qa-stage [aria-checked="true"], .qa-stage .qa-field, .qa-stage input, .qa-stage textarea, .qa-stage .qa-order')].pop();
        if (!bar || !given) return;
        const overlap = given.getBoundingClientRect().bottom - bar.getBoundingClientRect().top + 16;
        const still = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
        if (overlap > 0) window.scrollBy({ top: overlap, behavior: still ? 'auto' : 'smooth' });
      });
    });
    return () => cancelAnimationFrame(frame);
  }, [last]);

  const check = (level: Level | null = confidence) => {
    const elapsed = Math.round(performance.now() - since.current);
    if (mode === 'mission') {
      setPhase('closed');
      setConfidence(level);
      if (card !== null) void append(missionAnswered(card, question.id, answers, level, elapsed));
      return;
    }
    const outcome = checkAnswers(question, answers);
    if (!outcome.counted) {
      setNotice(outcome.message);
      return;
    }
    if (mode === 'collect') {
      options.onCollect?.(answers);
      return;
    }
    since.current = performance.now();
    setConfidence(level);
    const attempt = tries + 1;
    const right = outcome.verdict === 'correct';
    const partStatus: LastCheck['partStatus'] = {};
    for (const p of outcome.result.parts) {
      partStatus[p.part_id] = p.status === 'correct' ? 'correct' : p.status === 'incorrect' ? 'incorrect' : 'other';
    }
    const willClose = right || attempt >= MAX_TRIES;
    const hint = right ? null : nudge(question, outcome.result, answers);
    setTries(attempt);
    if (attempt === 1) setFirstTry(right);
    setLast({
      verdict: outcome.verdict, partStatus, nudge: hint,
      tried: question.parts.filter((part) => partStatus[part.id] === 'incorrect' && (part.type === 'nombre' || part.type === 'fraction') && part.reponse !== null)
        .map((part) => ({ given: String(answers[part.id] ?? ''), right: part.reponse!, tolerance: part.tolerance, unite: part.unite })),
    });
    setLockedParts((prev) => {
      const next = { ...prev };
      for (const [id, status] of Object.entries(partStatus)) if (status === 'correct') next[id] = true;
      return next;
    });
    setPhase(willClose ? 'closed' : 'feedback');
    if (!right) setShake((n) => n + 1);
    const hints = hintsShown;
    if (context === 'lecon' && card !== null) {
      void append(cardAnswered({
        card_id: card.id, edition: card.edition, question_id: question.id, raw: answers, statut: right ? 'correct' : 'incorrect', essai: attempt,
        confiance: level, error_tag: firstErrorTag(outcome.result), duree_ms: elapsed, final: closesCard && willClose,
        kp, ...(retourMission ? { retour_mission: true } : {}), ...(options.carte ? { carte: options.carte } : {}),
        ...(hints > 0 ? { indices: hints } : {}), ...(card.hors_lecon ? { hors_lecon: true as const } : {}),
      }));
    } else {
      options.onTry?.({
        attempt, statut: right ? 'correct' : 'incorrect', right, final: willClose, raw: answers, confidence: level, errorTag: firstErrorTag(outcome.result), hints,
        elapsed, solution: !right && willClose,
      });
    }
    // A nudge that is the question's own hint counts as a hint shown (the next ones on demand start after it).
    if (!right && !willClose && hint?.hint !== null && hint?.hint !== undefined) {
      void append(hintRevealed(context === 'lecon' ? card : null, question.id, hint.hint, context));
      setHintsShown((n) => Math.max(n, hint.hint! + 1));
    }
    if (!right && willClose) void append(solutionRevealed(context === 'lecon' ? card : null, question.id, context));
  };

  const hintsHtml = question.indices_html ?? [];
  const showHint = () => {
    if (hintsShown >= hintsHtml.length) return;
    void append(hintRevealed(context === 'lecon' ? card : null, question.id, hintsShown, context));
    setHintsShown((n) => n + 1);
  };

  const retry = () => {
    setPhase('answer');
    setNotice(null);
    // A wrong option is struck out and unselected; a typed answer stays, selected, ready to be fixed.
    const nextStruck = { ...struck };
    const nextAnswers = { ...answers };
    let focusId: string | null = null;
    for (const part of question.parts) {
      if (last?.partStatus[part.id] !== 'incorrect') continue;
      if (CHOICE_TYPES.includes(part.type)) {
        if (part.type === 'qcm') nextStruck[part.id] = [...(nextStruck[part.id] ?? []), ...((answers[part.id] as number[]) ?? [])];
        nextAnswers[part.id] = [];
      } else if (part.type === ORDER_TYPE) {
        const tried = answers[part.id] as number[];
        setLeftAs((prev) => ({ ...prev, [part.id]: tried }));
        nextAnswers[part.id] = [];
      } else if (focusId === null) {
        focusId = part.id;
      }
    }
    setStruck(nextStruck);
    setAnswers(nextAnswers);
    if (focusId !== null) {
      const input = inputs.current[focusId];
      requestAnimationFrame(() => { input?.focus(); input?.select(); });
    }
  };

  // ---- view -----------------------------------------------------------------------------------------

  const inputLocked = (part: QPart) => phase !== 'answer' || !!lockedParts[part.id];

  const fieldState = (part: QPart): FieldState => {
    if (mode === 'mission' || phase === 'answer' && !lockedParts[part.id]) return undefined;
    const status = last?.partStatus[part.id];
    return status === 'correct' ? 'correct' : status === 'incorrect' ? 'wrong' : undefined;
  };

  const choiceStates = (part: QPart): Record<number, ChoiceState> => {
    const states: Record<number, ChoiceState> = {};
    for (const index of struck[part.id] ?? []) states[index] = 'struck';
    if (mode === 'mission' || phase === 'answer' && !lockedParts[part.id]) return states;
    const chosen = (answers[part.id] as number[]) ?? [];
    const status = last?.partStatus[part.id];
    for (const index of chosen) states[index] = status === 'correct' ? 'correct' : status === 'incorrect' ? 'wrong' : undefined;
    if (closed && status === 'incorrect') {
      part.choix.forEach((choice, index) => { if (choice.correct) states[index] = 'correct'; });
    }
    return states;
  };

  const renderInput = (part: QPart, label: string, autoFocus: boolean) => {
    const id = `${question.id}-${part.id || 'r'}`;
    if (CHOICE_TYPES.includes(part.type)) {
      if (layout === 'sort') {
        const chosen = (answers[part.id] as number[]) ?? [];
        const states = choiceStates(part);
        return (
          <div className="qa-sort-opts" role="radiogroup" aria-label={label}>
            {(orders[part.id] ?? part.choix.map((_, k) => k)).map((index) => ({ choice: part.choix[index]!, index })).map(({ choice, index }) => (
              <button key={index} type="button" role="radio" className="qa-pill" aria-checked={chosen.includes(index)} data-index={index}
                aria-label={spokenText(choice.texte_html ?? choice.texte_md) || undefined}
                data-state={states[index] === 'struck' ? undefined : states[index]} disabled={inputLocked(part)}
                onClick={() => toggleChoice(part, index)}
                dangerouslySetInnerHTML={{ __html: choice.texte_html ?? choice.texte_md }} />
            ))}
          </div>
        );
      }
      return (
        <Choices part={part} order={orders[part.id] ?? part.choix.map((_, k) => k)} selected={(answers[part.id] as number[]) ?? []}
          states={choiceStates(part)} locked={inputLocked(part)} onToggle={(index) => toggleChoice(part, index)} label={label} />
      );
    }
    if (part.type === ORDER_TYPE) {
      const given = (answers[part.id] as number[] | null) ?? [];
      const state = fieldState(part);
      return (
        <OrderList part={part} order={given.length > 0 ? given : leftAs[part.id] ?? orders[part.id]!} onOrder={(order) => setPart(part.id, order)}
          locked={inputLocked(part)} verdict={state === 'correct' ? 'correct' : state === 'wrong' ? 'incorrect' : null}
          detail={closed && state === 'wrong'} label={label} />
      );
    }
    if (part.forme === SORTIE) {
      const value = (answers[part.id] as string) ?? '';
      const lines = Math.max(value.split('\n').length, (part.affiche?.match(/\bprint\(/g) ?? []).length, 2);
      const state = fieldState(part);
      return (
        <>
          {part.affiche && <CodeBlock code={part.affiche} />}
          <label className="qa-section-label mt-5 mb-2 block" htmlFor={id}>Ce que Python affiche</label>
          <textarea id={id} className="qa-input qa-input-output" rows={Math.min(lines, 12)} value={value} onChange={(event) => setPart(part.id, event.target.value)}
            ref={(element) => { inputs.current[part.id] = element; }} readOnly={inputLocked(part)} data-state={state} aria-invalid={state === 'wrong' || undefined}
            spellCheck={false} autoCapitalize="off" autoCorrect="off" autoComplete="off" placeholder="Ligne par ligne" />
          <p className="qa-hint qa-keyboard-only mt-2">Entrée ajoute une ligne. Ctrl + Entrée vérifie.</p>
          {closed && mode === 'graded' && part.affiche && <TryIt code={part.affiche} />}
        </>
      );
    }
    return (
      <MathInput id={id} part={part} value={(answers[part.id] as string) ?? ''} onChange={(value) => setPart(part.id, value)}
        locked={inputLocked(part)} state={fieldState(part)} shake={shake > 0 && last?.partStatus[part.id] === 'incorrect'}
        autoFocus={autoFocus} label={label} inputRef={(element) => { inputs.current[part.id] = element; }}
        quietError={notice !== null} />
    );
  };

  const single = sameStatement(question);
  const statement = useMemo(() => withQuestion(question.enonce_html, question.parts.some((part) => part.enonce_html)), [question]);
  const showStatement = options.showStatement !== false;
  const keys = keyLines(question);
  const showSolution = closed && mode === 'graded' && last?.verdict === 'incorrect';

  const view = (
    <div className="qa-question">
      {(options.number || showStatement) && (
        <div className="qa-q-lire">
          {options.number && <p className="qa-section-label">{options.number}</p>}
          {showStatement && <Html html={statement} className="qa-prose" />}
        </div>
      )}
      <div className="qa-q-faire">
      {single ? (
        <div key={`shake-${shake}`}>{renderInput(question.parts[0]!, 'Ta réponse', autoFocus)}</div>
      ) : layout === 'sort' ? (
        <div className="qa-sort">
          {question.parts.map((part) => (
            <div className="qa-sort-row" key={part.id}>
              <Html html={part.enonce_html} className="qa-sort-item qa-prose" />
              {renderInput(part, `Choix pour l'élément ${part.id}`, false)}
            </div>
          ))}
        </div>
      ) : (
        <div>
          {question.parts.map((part, k) => (
            <div className="qa-part" key={part.id}>
              <div className="qa-part-head mb-2">
                <span className="qa-part-id">{part.id})</span>
                <Html html={part.enonce_html} className="qa-prose" />
              </div>
              {renderInput(part, `Réponse ${part.id}`, autoFocus && k === 0)}
            </div>
          ))}
        </div>
      )}
      {options.hintButton && hintsShown > 0 && (
        <div className="qa-hints">
          {hintsHtml.slice(0, hintsShown).map((html, k) => (
            <div key={k} className="qa-hint-box qa-rise">
              <p className="qa-section-label">{hintsHtml.length > 1 ? `Indice ${k + 1} sur ${hintsHtml.length}` : 'Indice'}</p>
              <Html html={html} className="qa-prose" />
            </div>
          ))}
        </div>
      )}
      {notice && (
        <p className="qa-notice" role="alert"><Icon name="help" size={18} />{notice}</p>
      )}
      {(showSolution || showMethod) && (
        <div className="qa-after qa-rise" ref={afterRef}>
          <p className="qa-section-label">{showMethod ? 'Méthode' : 'Solution'}</p>
          {solution && <Html html={solution} className="qa-prose" />}
          {showSolution && (
            <div className={solution ? 'mt-3' : ''}>
              <KeyLines keys={keys} />
            </div>
          )}
        </div>
      )}
      </div>
    </div>
  );

  // ---- sheet and main action ------------------------------------------------------------------------

  let sheet: ReactNode | null = null;
  const sure = confidence === 'sur';
  const hyper = reviewable ? HYPERCORRECTION : HYPERCORRECTION_LATER;
  if (mode === 'mission' && closed) {
    sheet = <Sheet tone="neutral" verdict={unsaved.events.length > 0 ? 'Réponse notée' : 'Réponse enregistrée'}>On y revient plus loin dans le chapitre.</Sheet>;
  } else if (phase === 'feedback' && last) {
    const hint = last.nudge;
    sheet = (
      <Sheet tone="retry" verdict="Pas encore" note={sure ? hyper : undefined}>
        {hint?.prefix}
        {hint?.html ? <span dangerouslySetInnerHTML={{ __html: hint.html }} /> : hint?.text}
      </Sheet>
    );
  } else if (closed && last?.verdict === 'correct') {
    sheet = (
      <Sheet tone="ok" verdict="Juste.">
        {options.pourquoi ? <Html html={options.pourquoi} className="qa-prose" /> : null}
        {(showMethod || options.suite) && (
          <button type="button" className="qa-sheet-plus" onClick={() => {
            const still = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
            document.querySelector('.qa-stage .qa-after')?.scrollIntoView({ block: 'start', behavior: still ? 'auto' : 'smooth' });
          }}>{showMethod ? 'Voir le calcul' : 'Lire la suite'}</button>
        )}
      </Sheet>
    );
  } else if (closed && last?.verdict === 'incorrect') {
    sheet = (
      <Sheet tone="retry" verdict="Pas encore" note={sure ? hyper : undefined}>
        {solution ? 'Voici la solution, étape par étape.' : 'Voici la réponse attendue.'}
      </Sheet>
    );
  }

  let primary: Action;
  if (phase === 'feedback') primary = { label: 'Réessayer', onClick: retry };
  else if (mode === 'mission') primary = { label: 'Enregistrer ma réponse', onClick: () => check(), disabled: !ready };
  else if (mode === 'collect') primary = { label: 'Valider', onClick: () => check(), disabled: !ready };
  else primary = { label: 'Vérifier', onClick: () => check(), disabled: !ready };
  if (phase === 'answer' && confiance && confidence === null) {
    // Said with the answer, in one gesture (hypercorrection, synthèse §2.4). Entrée: the first of the three takes the focus.
    primary = {
      label: primary.label, disabled: !ready, onClick: () => document.querySelector<HTMLElement>('.qa-confiance button')?.focus(),
      choix: { titre: mode === 'mission' ? 'Réponds avec ta confiance' : 'Valide avec ta confiance', options: LEVELS.map(({ id, label }) => ({ id, label, onClick: () => check(id) })) },
    };
  }

  const secondary: Action | null = options.hintButton && !closed && hintsShown < hintsHtml.length
    ? { label: hintsShown === 0 ? 'Un indice' : 'Indice suivant', onClick: showHint }
    : null;

  return { view, sheet, primary, secondary, closed, right: closed && last?.verdict === 'correct', firstTry, hadError, solutionShown: showSolution, methodShown: showMethod, confidence, answers, tried: last?.tried ?? NONE_TRIED };
}
