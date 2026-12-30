// The card types of a lesson (docs/quant_academy/recherche/05_synthese.md §2.3 and V2.md §3.3).
// Each card shows one idea and asks one action; « Continuer » stays off until the action is done. CardView.tsx picks the
// component of a card.

import { Fragment, useEffect, useMemo, useRef, useState, type ReactNode } from 'react';
import { plainText } from '../../ui/format';
import type { Card, ChapterContent, Domain, DomainInfo, Question } from '../../content/types';
import { figureUrl, loadPractice } from '../../content/loader';
import { ORDER_TYPE } from '../../engine/grading';
import { compareOutput, MAX_TRIES, solutionHtml } from '../../engine/lesson/attempt';
import { question as findQuestion } from '../../engine/lesson/plan';
import type { MissionRecord } from '../../store/derive';
import { TryIt } from '../../python/TryIt';
import { append, cardAnswered, cardSkipped, exerciseAnswered, solutionRevealed, type CardRef } from '../../store/events';
import { ActionBar, Sheet, type Action } from '../../ui/ActionBar';
import { TypedAnswer } from '../../ui/answerField';
import { CardTag, DomainChip, domainLabel } from '../../ui/bits';
import { CodeBlock } from '../../ui/CodeBlock';
import { confidenceLabel } from '../../ui/Confidence';
import { Html } from '../../ui/Html';
import { Icon } from '../../ui/icons';
import { MathText } from '../../ui/katex';
import { useDarkTheme } from '../../ui/theme';
import { withQuestion } from '../../ui/demande';
import { ManipSlot } from './manip/ManipSlot';
import { useQuestionRun, useReviewable, type TryInfo } from './useQuestionRun';

export interface NextInfo {
  hadError?: boolean;
}

export interface CardProps {
  chapter: ChapterContent;
  card: Card;
  domains: readonly DomainInfo[];
  onNext: (info?: NextInfo) => void;
  away?: boolean;             // opened from « À faire hors de l'app » (screens/Works.tsx), not in its lesson
}

export const EMPTY_QUESTION: Question = {
  id: '', question_id: '', jeu: null, usage: 'carte', type: 'nombre', niveau: 1, competences: [], kp: null, points: 0,
  enonce_md: '', parts: [], indices_md: [], solution_md: '', calculatrice: null,
};

export function continueAction(onClick: () => void, label = 'Continuer', disabled = false): Action {
  return { label, onClick, disabled, arrow: !disabled };
}

/** The card with the edition of its chapter, for its events. */
export function refOf(chapter: ChapterContent, card: Card, away = false): CardRef {
  return { id: card.id, edition: chapter.edition, ...(away ? { hors_lecon: true } : {}) };
}

function logRead(chapter: ChapterContent, card: Card, startedAt: number): void {
  void append(cardAnswered({
    card_id: card.id, edition: chapter.edition, question_id: null, raw: null, statut: 'lu', essai: 1, confiance: null, error_tag: null,
    duree_ms: Math.round(performance.now() - startedAt), final: true, kp: card.kp,
  }));
}

// ---- frame ------------------------------------------------------------------------------------------

function CardHead({ card, domains, extra }: { card: Card; domains: readonly DomainInfo[]; extra?: ReactNode }) {
  const domain = card.domaine as Domain | undefined;
  const chipLabel = domain ? domainLabel(domain, domains) : '';
  const sameWord = domain && chipLabel.toLocaleLowerCase('fr') === card.label.toLocaleLowerCase('fr');
  return (
    <header className="qa-tete-carte" data-kind={card.kind}>
      <CardTag label={card.label} kind={card.kind} />
      {domain && !sameWord && <DomainChip domain={domain} label={chipLabel} />}
      {domain && sameWord && <span className="qa-chip-dot" style={{ ['--qa-dot' as string]: `var(--qa-d-${domain})` }} aria-hidden="true" />}
      {extra}
    </header>
  );
}

/** A card's figure, in the app's theme (light or dark file), with its text alternative. A touch opens it
 * full screen, larger and scrollable (its labels are small on a phone). */
export function Figure({ path, alt }: { path: string; alt?: string }) {
  const dark = useDarkTheme();
  const dialog = useRef<HTMLDialogElement | null>(null);
  const src = useMemo(() => figureUrl(path, dark), [path, dark]);
  return (
    <figure className="qa-card-figure">
      <button type="button" className="qa-figure-open" onClick={() => dialog.current?.showModal()}>
        <img src={src} alt={alt ?? ''} loading="lazy" />
        <span className="qa-figure-zoom" aria-hidden="true"><Icon name="expand" size={16} strokeWidth={2} /></span>
        <span className="sr-only">Agrandir la figure</span>
      </button>
      <dialog ref={dialog} className="qa-figure-dialog" aria-label="Figure agrandie"
        onClick={(event) => { if (event.target === dialog.current) dialog.current?.close(); }}>
        <div className="qa-figure-dialog-bar">
          <span className="qa-hint">Fais glisser pour voir toute la figure.</span>
          <button type="button" className="qa-btn qa-btn-secondary" onClick={() => dialog.current?.close()}>
            <Icon name="close" size={18} />Fermer
          </button>
        </div>
        <div className="qa-figure-dialog-body"><img src={src} alt={alt ?? ''} /></div>
      </dialog>
    </figure>
  );
}

export function CardFrame({ card, domains, children, hero = false, headExtra, still = false }:
  { card: Card; domains: readonly DomainInfo[]; children?: ReactNode; hero?: boolean; headExtra?: ReactNode; still?: boolean }) {
  return (
    <article className={still ? 'qa-card' : 'qa-card qa-enter'} data-kind={card.kind} data-card={card.id} data-nom={card.titre_html && !hero ? 'true' : undefined}>
      <CardHead card={card} domains={domains} extra={headExtra} />
      {card.titre_html && <Html as="h2" html={card.titre_html} className={hero ? 'qa-card-hero-title' : 'qa-card-title'} />}
      {card.body_html && <Html html={card.body_html} className="qa-prose qa-card-body" />}
      {card.figure && <Figure path={card.figure} alt={card.figure_alt} />}
      {children}
    </article>
  );
}

export function After({ label, html, icon = 'text' }: { label: string; html: string | null | undefined; icon?: 'text' | 'bolt' }) {
  if (!html) return null;
  return (
    <div className="qa-after qa-rise">
      <p className="qa-section-label"><Icon name={icon} size={16} />{label}</p>
      <Html html={html} className="qa-prose" />
    </div>
  );
}

// ---- reading cards ----------------------------------------------------------------------------------

export function ReadCard({ card, domains, onNext, chapter, meta }: CardProps & { meta?: string }) {
  const startedAt = useRef(performance.now());
  const intro = card.kind === 'intro';
  return (
    <>
      <CardFrame card={card} domains={domains} hero={intro}>
        {intro && meta && (
          <p className="qa-hint mt-5 flex items-center gap-2"><Icon name="cards" size={16} />
            {chapter.sections.length > 1 ? `${chapter.sections.length} sections · ` : ''}{meta}</p>
        )}
      </CardFrame>
      <ActionBar primary={continueAction(() => { logRead(chapter, card, startedAt.current); onNext(); }, intro ? 'Commencer' : 'Continuer')} />
    </>
  );
}

/** « Plus tard » : a program, while Python is not on the device. The lesson goes on, and offers the card again at its end. */
function putOff(chapter: ChapterContent, card: Card, onNext: (info?: NextInfo) => void): void {
  void append(cardSkipped(refOf(chapter, card), 'python_absent'));
  onNext();
}

/** Why the answer is right, short enough for the panel: the whole text, or its first paragraph and the way to the rest. */
function whyOf(html: string | null | undefined): { text: string | null; more: boolean } {
  if (!html) return { text: null, more: false };
  const whole = plainText(html);
  if (whole.length <= 230 && !/<(img|table|svg class="qa)/.test(html)) return { text: html, more: false };
  const first = /^\s*<p>[\s\S]*?<\/p>/.exec(html)?.[0] ?? null;
  return first !== null && plainText(first).length <= 230 ? { text: first, more: true } : { text: null, more: true };
}

// ---- one question (question, explication + question, predire, manipuler, piege, memo, pont, serie, classer) ---

export function QuestionCard({ chapter, card, domains, onNext }: CardProps) {
  const q = findQuestion(chapter, card.ref) ?? EMPTY_QUESTION;
  const why = useMemo(() => whyOf(card.apres_html), [card]);
  const run = useQuestionRun(q, {
    card: refOf(chapter, card), kp: card.kp, confiance: !!card.confiance, closesCard: true,
    layout: card.kind === 'classer' ? 'sort' : 'default', carte: card.kind, autoFocus: !card.manip, showStatement: !card.manip,
    onLater: () => putOff(chapter, card, onNext), pourquoi: why.text, suite: why.more,
  });
  const reviewable = useReviewable(card.kp);
  const twin = useTwin(chapter, q, run.solutionShown && card.kind !== 'predire');
  const [twinOpen, setTwinOpen] = useState(false);
  // « manipuler »: what is told and asked, then the figure, then the answer; the card has no text of its own over them.
  const told = useMemo(() => (card.manip ? { ...card, body_html: undefined } : card), [card]);
  const afterLabel = card.kind === 'predire' ? 'Ce qu\'il fallait voir' : card.kind === 'piege' ? 'Le piège'
    : card.kind === 'manipuler' ? 'Ce que montre la figure' : 'À retenir';
  if (twinOpen && twin) {
    return <TwinCard question={twin} kp={card.kp} onNext={() => onNext({ hadError: true })} />;
  }
  return (
    <>
      <CardFrame card={told} domains={domains}>
        {card.manip ? (
          <div className="qa-question-figure qm-carte">
            <div className="qa-q-lire">
              <Html html={card.body_html} className="qa-prose qm-intro" />
              <Html html={withQuestion(q.enonce_html, q.parts.some((part) => part.enonce_html))} className="qa-prose" />
            </div>
            <div className="qa-figure-cote"><ManipSlot spec={card.manip} open={run.closed} tried={run.tried} /></div>
            <div className="qa-manip-question">{run.view}</div>
          </div>
        ) : <div className={card.body_html || card.titre_html ? 'mt-5' : 'mt-3'}>{run.view}</div>}
        {run.closed && !(run.right && why.text && !why.more) && <After label={afterLabel} html={card.apres_html} />}
        {run.closed && card.kind === 'memo' && reviewable && (
          <p className="qa-hint mt-4 flex items-center gap-2"><Icon name="review" size={16} />Cette carte reviendra dans tes révisions.</p>
        )}
        {run.closed && twin && (
          <p className="qa-hint mt-5 flex items-center gap-2"><Icon name="rewind" size={16} />
            La même question avec d'autres valeurs t'attend, pour appliquer la solution tout de suite.
          </p>
        )}
      </CardFrame>
      <ActionBar sheet={run.sheet}
        secondary={run.closed && twin ? { label: 'Continuer', onClick: () => onNext({ hadError: run.hadError }) } : run.secondary}
        primary={run.closed
          ? twin ? { label: 'Même question, autres valeurs', onClick: () => setTwinOpen(true), arrow: true }
            : continueAction(() => onNext({ hadError: run.hadError }))
          : run.primary} />
    </>
  );
}

/** After the solution of a lesson question: another value set of the same question, from the practice
 * file (loaded on demand; none offline, or when the question has a single value set). */
function useTwin(chapter: ChapterContent, q: Question, wanted: boolean): Question | null {
  const [twin, setTwin] = useState<Question | null>(null);
  useEffect(() => {
    if (!wanted || q.jeu === null || !q.question_id) return undefined;
    let alive = true;
    loadPractice(chapter.id).then((practice) => {
      if (!alive) return;
      const used = new Set(Object.keys(chapter.questions));
      const ids = (practice.variants[q.question_id] ?? []).filter((id) => id !== q.id);
      // Only a value set the lesson does not ask: otherwise no twin (the question would not be new).
      const id = ids.find((other) => !used.has(other));
      setTwin(id ? practice.questions[id] ?? null : null);
    }).catch(() => undefined);
    return () => { alive = false; };
  }, [wanted, chapter, q]);
  return wanted ? twin : null;
}

function TwinCard({ question, kp, onNext }: { question: Question; kp: string; onNext: () => void }) {
  const onTry = (info: TryInfo) => {
    void append(exerciseAnswered({
      question_id: question.id, raw: info.raw, statut: info.statut, essai: info.attempt,
      confiance: info.confidence, error_tag: info.errorTag, indices: info.hints, duree_ms: info.elapsed, final: info.final,
      kp, jumelle: true,
    }));
  };
  const run = useQuestionRun(question, { card: null, kp, confiance: true, closesCard: true, context: 'pratique', onTry, onLater: onNext });
  return (
    <>
      <article className="qa-card qa-enter" data-kind="jumelle" data-item={question.id}>
        <header className="flex items-center justify-between gap-3 flex-wrap">
          <span className="qa-tag"><Icon name="rewind" size={16} strokeWidth={2} />Question jumelle</span>
          <span className="qa-hint">Même question, nouvelles valeurs</span>
        </header>
        <div className="mt-4">{run.view}</div>
      </article>
      <ActionBar sheet={run.sheet} secondary={run.secondary} primary={run.closed ? continueAction(onNext) : run.primary} />
    </>
  );
}

// ---- worked example, faded example, proof ---------------------------------------------------------------

/** Brings an element just revealed into view (below the top bar, above the action bar). */
function useRevealScroll(target: { current: HTMLElement | null }, when: unknown): void {
  useEffect(() => {
    if (when === null || when === undefined || when === false || when === -1 || !target.current) return;
    const still = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
    target.current.scrollIntoView({ block: 'nearest', behavior: still ? 'auto' : 'smooth' });
  }, [target, when]);
}

function Steps({ card, revealed, total, newest }: { card: Card; revealed: number; total: number; newest: number }) {
  const steps = card.steps ?? [];
  const fresh = useRef<HTMLLIElement | null>(null);
  useRevealScroll(fresh, newest);
  return (
    <ol className="qa-steps" aria-label="Étapes">
      {steps.slice(0, revealed).map((step, k) => (
        <li key={k} className="qa-step" data-new={k === newest ? 'true' : undefined} ref={k === newest ? fresh : undefined}>
          <span className="qa-step-n" aria-hidden="true">{k + 1}</span>
          <div>
            <p className="qa-step-but">{step.but}</p>
            <Html html={step.body_html} className="qa-prose" />
          </div>
        </li>
      ))}
      {revealed < total && (
        <li className="qa-step qa-step-pending">
          <span className="qa-step-n" aria-hidden="true">{revealed + 1}</span>
          <p className="qa-step-but">
            {total - revealed === 1 ? 'Encore une étape' : `Encore ${total - revealed} étapes`}
          </p>
        </li>
      )}
    </ol>
  );
}

export function StepsCard({ chapter, card, domains, onNext }: CardProps) {
  const steps = card.steps ?? [];
  const total = steps.length;
  const faded = card.kind === 'estompe';
  const proof = card.kind === 'demonstration';
  const shownAtStart = faded ? Math.min(total, card.show_steps ?? 0) : 0;
  const [revealed, setRevealed] = useState(shownAtStart);
  const [newest, setNewest] = useState(-1);
  const [self, setSelf] = useState<boolean | null>(null);
  const startedAt = useRef(performance.now());
  const full = findQuestion(chapter, card.ref);
  // A faded example asks only the parts its shown steps do not already answer (`parties=` in cartes.md).
  const q = useMemo(() => (full && card.parts?.length
    ? { ...full, parts: full.parts.filter((part) => card.parts!.includes(part.id)) } : full), [full, card.parts]);
  const whyAt = card.kind === 'exemple' && q ? Math.min(total, Math.max(1, card.why_after ?? total)) : null;
  const needsSelf = card.kind === 'exemple' && !!card.self_check && !q;
  const run = useQuestionRun(q ?? EMPTY_QUESTION, {
    card: refOf(chapter, card), kp: card.kp, confiance: !!card.confiance, closesCard: true, carte: card.kind,
    onLater: () => putOff(chapter, card, onNext),
  });
  const reviewable = useReviewable(card.kp);
  // A program that is right, or read, has said the end of the solution: the last steps are there, and nothing more has to be opened.
  if (faded && q?.parts[0]?.programme && run.closed && revealed < total) setRevealed(total);

  const reveal = (n: number) => {
    setNewest(revealed);
    setRevealed(n);
  };

  const pickSelf = (found: boolean) => {
    setSelf(found);
    void append(cardAnswered({
      card_id: card.id, edition: chapter.edition, question_id: null, raw: null, statut: found ? 'correct' : 'incorrect', essai: 1, confiance: null,
      error_tag: null, duree_ms: Math.round(performance.now() - startedAt.current), final: true, kp: card.kp,
      auto_evaluation: true,
    }));
  };

  const askingWhy = whyAt !== null && revealed >= whyAt && !run.closed;
  const why = useRef<HTMLDivElement | null>(null);
  useRevealScroll(why, askingWhy);
  const fadedTurn = faded && q !== null && !run.closed;
  let primary: Action;
  let secondary: Action | null = null;
  let sheet: ReactNode | null = null;
  if (askingWhy || fadedTurn) {
    primary = run.primary;
    secondary = run.secondary;
    sheet = run.sheet;
  } else if (revealed < total) {
    primary = { label: revealed === 0 ? 'Voir la première étape' : 'Étape suivante', onClick: () => reveal(faded && q ? total : revealed + 1), arrow: true };
    if (q && run.closed) sheet = run.sheet;
  } else if (needsSelf && self === null) {
    primary = continueAction(() => undefined, 'Continuer', true);
  } else {
    primary = continueAction(() => {
      if (!q && !needsSelf) logRead(chapter, card, startedAt.current);
      onNext({ hadError: run.hadError });
    });
    if (q && run.closed) sheet = run.sheet;
  }
  if (faded && q && run.closed && revealed < total) {
    primary = { label: 'Voir la fin de la solution', onClick: () => reveal(total), arrow: true };
  }

  // A faded example says itself what is left to do (« À toi »), so it has no generic line.
  const intro = proof ? 'Avant chaque étape, essaie de prévoir la suivante.'
    : faded ? null
      : 'Essaie sur ton brouillon, puis révèle les étapes une à une.';

  return (
    <>
      <CardFrame card={card} domains={domains}>
        {intro && <p className="qa-hint mt-3">{intro}</p>}
        <Steps card={card} revealed={revealed} total={total} newest={newest} />
        {q && (whyAt !== null ? revealed >= whyAt : true) && (
          <div className="qa-after qa-rise qa-reveal" ref={why}>
            <p className="qa-section-label mb-3">{faded ? 'À toi' : 'Pourquoi'}</p>
            {run.view}
          </div>
        )}
        {needsSelf && revealed >= total && (
          <div className="qa-after qa-rise">
            <p className="qa-section-label mb-3">Avais-tu trouvé le même résultat sur ton brouillon{' '}?</p>
            <div className="qa-pair">
              <button type="button" className="qa-btn qa-btn-secondary" aria-pressed={self === true} disabled={self !== null}
                onClick={() => pickSelf(true)}>
                J'avais trouvé
              </button>
              <button type="button" className="qa-btn qa-btn-secondary" aria-pressed={self === false} disabled={self !== null}
                onClick={() => pickSelf(false)}>
                Je n'avais pas trouvé
              </button>
            </div>
            {self === false && reviewable && <p className="qa-hint mt-3">Cette notion reviendra dans tes révisions.</p>}
          </div>
        )}
      </CardFrame>
      <ActionBar sheet={sheet} secondary={secondary} primary={primary} />
    </>
  );
}

// ---- python -----------------------------------------------------------------------------------------

/** A program that draws at random: nobody can type its exact output, so the card shows it instead of asking for it. */
export const drawsAtRandom = (code: string | null | undefined): boolean => /\b(random|default_rng)\b/.test(code ?? '');

function DrawCard({ chapter, card, domains, onNext }: CardProps) {
  const [shown, setShown] = useState(false);
  const startedAt = useRef(performance.now());
  return (
    <>
      <CardFrame card={card} domains={domains}>
        {card.code && <CodeBlock code={card.code} />}
        {shown ? (
          <div className="qa-after qa-rise">
            <p className="qa-section-label mb-2"><Icon name="code" size={16} />Ce que Python affiche</p>
            <pre className="qa-output">{card.sortie}</pre>
          </div>
        ) : <p className="qa-hint mt-4">Ce programme tire des nombres au hasard. Fais-toi une idée du résultat, puis regarde.</p>}
        {shown && <After label="À retenir" html={card.apres_html} />}
        {shown && card.code && <TryIt code={card.code} />}
      </CardFrame>
      <ActionBar primary={shown ? continueAction(() => { logRead(chapter, card, startedAt.current); onNext(); })
        : { label: 'Voir le résultat', onClick: () => setShown(true) }} />
    </>
  );
}

export function PythonCard({ chapter, card, domains, onNext }: CardProps) {
  const expected = card.sortie ?? null;
  const [text, setText] = useState('');
  const [tries, setTries] = useState(0);
  const [phase, setPhase] = useState<'answer' | 'feedback' | 'closed'>('answer');
  const [verdict, setVerdict] = useState<{ ok: boolean; nudge: string | null } | null>(null);
  const startedAt = useRef(performance.now());
  const area = useRef<HTMLTextAreaElement | null>(null);

  if (expected !== null && drawsAtRandom(card.code)) return <DrawCard chapter={chapter} card={card} domains={domains} onNext={onNext} />;
  if (expected === null) {
    return (
      <>
        <CardFrame card={card} domains={domains}>{card.code && <CodeBlock code={card.code} />}</CardFrame>
        <ActionBar primary={continueAction(() => { logRead(chapter, card, startedAt.current); onNext(); })} />
      </>
    );
  }

  const check = () => {
    const outcome = compareOutput(text, expected);
    const attempt = tries + 1;
    const close = outcome.ok || attempt >= MAX_TRIES;
    setTries(attempt);
    setVerdict(outcome);
    setPhase(close ? 'closed' : 'feedback');
    void append(cardAnswered({
      card_id: card.id, edition: chapter.edition, question_id: null, raw: text, statut: outcome.ok ? 'correct' : 'incorrect', essai: attempt,
      confiance: null, error_tag: null, duree_ms: Math.round(performance.now() - startedAt.current), final: close, kp: card.kp,
      carte: 'python',
    }));
    if (!outcome.ok && close) void append(solutionRevealed(refOf(chapter, card), null));
    startedAt.current = performance.now();
  };

  let sheet: ReactNode = null;
  let primary: Action;
  if (phase === 'feedback') {
    sheet = <Sheet tone="retry" verdict="Pas encore">{verdict?.nudge}</Sheet>;
    primary = { label: 'Réessayer', onClick: () => { setPhase('answer'); requestAnimationFrame(() => area.current?.focus()); } };
  } else if (phase === 'closed') {
    sheet = verdict?.ok ? <Sheet tone="ok" verdict="Juste." /> : <Sheet tone="retry" verdict="Pas encore">Voici ce qu'affiche Python.</Sheet>;
    primary = continueAction(() => onNext({ hadError: tries > 1 || !verdict?.ok }));
  } else {
    primary = { label: 'Vérifier', onClick: check, disabled: text.trim() === '' };
  }
  const state = phase === 'answer' ? undefined : verdict?.ok ? 'correct' : 'wrong';

  return (
    <>
      <CardFrame card={card} domains={domains}>
        {card.code && <CodeBlock code={card.code} />}
        <label className="qa-section-label mt-5 mb-2 block" htmlFor={`${card.id}-out`}>Ce que Python affiche</label>
        <textarea id={`${card.id}-out`} ref={area} className="qa-input" rows={Math.max(2, expected.split('\n').length)}
          value={text} onChange={(e) => setText(e.target.value)} readOnly={phase !== 'answer'} data-state={state}
          spellCheck={false} autoCapitalize="off" autoCorrect="off" placeholder="Une ligne par ligne affichée" />
        <p className="qa-hint qa-keyboard-only mt-2">Entrée ajoute une ligne. Ctrl + Entrée vérifie.</p>
        {phase === 'closed' && (
          <div className="qa-after qa-rise">
            <p className="qa-section-label mb-2"><Icon name="code" size={16} />Sortie de Python</p>
            <pre className="qa-output">{expected}</pre>
          </div>
        )}
        {phase === 'closed' && <After label="À retenir" html={card.apres_html} />}
        {phase === 'closed' && card.code && <TryIt code={card.code} />}
      </CardFrame>
      <ActionBar sheet={sheet} primary={primary} />
    </>
  );
}

// ---- recap: questions with new values, one after the other ---------------------------------------------

function RecapStep({ chapter, card, domains, q, number, last, first, onDone }: {
  chapter: ChapterContent; card: Card; domains: readonly DomainInfo[]; q: Question; number: string; last: boolean; first: boolean;
  onDone: (hadError: boolean) => void;
}) {
  const run = useQuestionRun(q, { card: refOf(chapter, card), kp: card.kp, confiance: false, closesCard: last, number });
  return (
    <>
      <CardFrame card={card} domains={domains} still={!first}>
        <div className="mt-5 qa-rise">{run.view}</div>
      </CardFrame>
      <ActionBar sheet={run.sheet}
        primary={run.closed ? continueAction(() => onDone(run.hadError), last ? 'Continuer' : 'Question suivante') : run.primary} />
    </>
  );
}

export function RecapCard(props: CardProps) {
  const { chapter, card, domains, onNext } = props;
  const questions = (card.refs ?? []).map((id) => findQuestion(chapter, id)).filter((q): q is Question => q !== null);
  const [index, setIndex] = useState(0);
  const [errors, setErrors] = useState(false);
  if (questions.length === 0) return <ReadCard {...props} />;
  const q = questions[index]!;
  return (
    <RecapStep key={q.id + index} chapter={chapter} card={card} domains={domains} q={q} first={index === 0}
      number={`Question ${index + 1} sur ${questions.length}`} last={index === questions.length - 1}
      onDone={(hadError) => {
        const anyError = errors || hadError;
        setErrors(anyError);
        if (index + 1 < questions.length) setIndex(index + 1);
        else onNext({ hadError: anyError });
      }} />
  );
}

// ---- mission ----------------------------------------------------------------------------------------

/** What was answered, part by part: typed, letter for letter; a choice, with its maths. Empty: no answer. */
function saidParts(q: Question, raw: unknown): ReactNode[] {
  if (raw === null || typeof raw !== 'object') return [];
  const answers = raw as Record<string, unknown>;
  return q.parts.flatMap((part): ReactNode[] => {
    const value = answers[part.id];
    if (typeof value === 'string') return value.trim() ? [<TypedAnswer part={part} value={value} />] : [];
    if (!Array.isArray(value) || value.length === 0) return [];
    const said = value.map((i) => part.choix[i as number]?.texte_md ?? '');
    return [<MathText text={part.type === ORDER_TYPE ? said.map((text, k) => `${k + 1}. ${text}`).join(' ; ') : said.join(', ')} />];
  }).map((part, k) => <Fragment key={k}>{k > 0 && ' ; '}{part}</Fragment>);
}

export function MissionCard({ chapter, card, domains, onNext }: CardProps) {
  const q = findQuestion(chapter, card.ref) ?? EMPTY_QUESTION;
  const run = useQuestionRun(q, { card: refOf(chapter, card), kp: card.kp, confiance: card.confiance ?? true, mode: 'mission', closesCard: false });
  return (
    <>
      <CardFrame card={card} domains={domains}>
        <div className="mt-5">{run.view}</div>
      </CardFrame>
      <ActionBar sheet={run.sheet} primary={run.closed ? continueAction(() => onNext()) : run.primary} />
    </>
  );
}

export function MissionReturnCard({ chapter, card, domains, onNext, earlier }: CardProps & { earlier: MissionRecord | null }) {
  const q = findQuestion(chapter, card.ref) ?? EMPTY_QUESTION;
  const run = useQuestionRun(q, { card: refOf(chapter, card), kp: card.kp, confiance: false, closesCard: true, retourMission: true });
  const before = earlier ? saidParts(q, earlier.raw) : [];
  const now = saidParts(q, run.answers);
  const solution = solutionHtml(q);
  const feeling = earlier?.confiance ? ` (${confidenceLabel(earlier.confiance).toLocaleLowerCase('fr')})` : '';
  // The card puts the answer of the start next to the new one, then the solution and what the mission taught
  // (« --- apres --- » of the mission: never shown at the start, it would give the answer away).
  return (
    <>
      <article className="qa-card qa-enter" data-kind="mission-retour" data-card={card.id}>
        <CardHead card={card} domains={domains} />
        <h2 className="qa-card-title">Retour à la mission du début</h2>
        {before.length > 0 && !run.closed && (
          <p className="qa-notice mt-4">
            <Icon name="flag" size={18} />
            <span>Ta réponse au début{' '}: {before}{feeling}. Avec ce que tu sais maintenant, réponds de nouveau.</span>
          </p>
        )}
        <div className="mt-5">{run.view}</div>
        {run.closed && (
          <div className="qa-after" data-part="comparaison">
            <p className="qa-section-label">Au début, puis maintenant</p>
            <dl className="qa-compare mt-2">
              <dt>Au début</dt><dd>{before.length > 0 ? <>{before}{feeling}</> : <span className="qa-hint">pas de réponse enregistrée</span>}</dd>
              <dt>Maintenant</dt><dd>{now.length > 0 ? now : <span className="qa-hint">aucune</span>}</dd>
            </dl>
            {solution && !run.solutionShown && !run.methodShown && (
              <>
                <p className="qa-section-label mt-4">Solution</p>
                <Html html={solution} className="qa-prose mt-1" />
              </>
            )}
          </div>
        )}
        {run.closed && <After label="À retenir" html={card.apres_html} />}
      </article>
      <ActionBar sheet={run.sheet} primary={run.closed ? continueAction(() => onNext()) : run.primary} />
    </>
  );
}
