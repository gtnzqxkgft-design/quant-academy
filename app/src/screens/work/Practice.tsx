// #/pratique/:chapitre — the chapter's exercises (synthèse §2.4): typed answer, confidence, graded hints
// on demand, a nudge after a first wrong try, the solution after two; then, when the exercise has other
// value sets, a twin question with new values. A program is written and run here (src/python/); the labs of the former version stay there;
// open questions end with « J'avais trouvé / Je n'avais pas trouvé ».

import { useEffect, useMemo, useRef, useState } from 'react';
import { Link } from 'wouter';
import type { ChapterInfo, ChapterPractice, Manifest, ModuleInfo, Question } from '../../content/types';
import { loadPractice } from '../../content/loader';
import { pickVariant } from '../../engine/review/queue';
import { solutionHtml } from '../../engine/lesson/attempt';
import { chosen } from '../../engine/lesson/surLeChamp';
import { append, exerciseAnswered, solutionRevealed } from '../../store/events';
import type { LearnerState } from '../../store/learner';
import { useLearner } from '../../store/useLearner';
import { ActionBar, Sheet } from '../../ui/ActionBar';
import { DomainChip } from '../../ui/bits';
import { plural } from '../../ui/format';
import { Html } from '../../ui/Html';
import { Icon } from '../../ui/icons';
import { PauseOffer } from '../../ui/Pause';
import { useShellFocus } from '../../ui/Shell';
import { WorkBar } from '../../ui/WorkBar';
import { LoadError, useManifest } from '../Today';
import { ReviewableContext, useQuestionRun, type TryInfo } from '../lesson/useQuestionRun';
import { WITH_V1 } from '../../version1';

export function chapterInfo(manifest: Manifest, id: string): { module: ModuleInfo; chapter: ChapterInfo } | null {
  for (const module of manifest.modules) {
    const chapter = module.chapitres.find((c) => c.id === id);
    if (chapter) return { module, chapter };
  }
  return null;
}

type Status = 'first' | 'done' | 'seen' | 'todo';

/** Status of an exercise (all its value sets): right at the first try, done, tried, or not yet. */
function statusOf(practice: ChapterPractice, learner: LearnerState | undefined, itemId: string): Status {
  const question = practice.questions[itemId];
  const ids = question ? practice.variants[question.question_id] ?? [itemId] : [itemId];
  let status: Status = 'todo';
  for (const id of ids) {
    const record = learner?.exercises.get(id);
    if (!record) continue;
    if (id === ids[0] && record.first === true) return 'first';
    if (record.closed) status = 'done';
    else if (status === 'todo') status = 'seen';
  }
  return status;
}

const STATUS_TEXT: Record<Status, string> = {
  first: 'Juste du premier coup', done: 'Fait', seen: 'Commencé', todo: 'À faire',
};

const isLab = (question: Question): boolean => question.type === 'code' && !question.parts[0]?.programme;

function kindText(question: Question): string {
  if (question.type === 'code') return isLab(question) ? 'Python, dans l\'ancienne version' : 'Programme à écrire';
  if (question.type === 'ouverte') return 'Rédaction, corrigée par toi';
  if (question.type === 'probleme') return plural(question.parts.length, 'partie');
  return `Niveau ${question.niveau}`;
}

function Overview({ practice, learner, info, onOpen }:
  { practice: ChapterPractice; learner: LearnerState | undefined; info: { module: ModuleInfo; chapter: ChapterInfo }; onOpen: (k: number) => void }) {
  const statuses = practice.exercices.map((id) => statusOf(practice, learner, id));
  const done = statuses.filter((s) => s === 'first' || s === 'done').length;
  const firstTodo = statuses.findIndex((s) => s !== 'first' && s !== 'done');
  return (
    <div className="qa-page">
      <header className="mb-6">
        <p className="qa-eyebrow"><Link href={`/lecon/${info.chapter.id}`} className="underline underline-offset-2">{info.chapter.titre}</Link></p>
        <h1 className="qa-h1 mt-1">Pratique</h1>
        <p className="mt-2 flex flex-wrap items-center gap-2">
          <DomainChip domain={info.module.domain} label={info.module.titre} />
        </p>
        <p className="qa-hint mt-3">
          {done} sur {plural(practice.exercices.length, 'exercice')} faits. Un indice à la demande, la solution après deux essais faux, puis la même question avec d'autres valeurs quand il y en a.
        </p>
      </header>
      <div className="qa-list">
        {practice.exercices.map((id, k) => {
          const question = practice.questions[id];
          if (!question) return null;
          const status = statuses[k]!;
          return (
            <button key={id} type="button" className="qa-row w-full text-left" onClick={() => onOpen(k)} data-status={status}>
              <span className="qa-ex-n qa-num" data-status={status} aria-hidden="true">
                {status === 'first' || status === 'done' ? <Icon name="check" size={15} strokeWidth={2.5} /> : k + 1}
              </span>
              <span className="flex-1 min-w-0">
                <span className="qa-row-title block">Exercice {k + 1}</span>
                <span className="qa-row-meta block">{STATUS_TEXT[status]} · {kindText(question)}</span>
              </span>
              <Icon name="chevron-right" size={18} className="text-ink-2 flex-none" />
            </button>
          );
        })}
      </div>
      {firstTodo >= 0 && (
        <button type="button" className="qa-btn qa-btn-primary qa-btn-block mt-6" onClick={() => onOpen(firstTodo)}>
          {done > 0 ? 'Continuer' : 'Commencer'}<Icon name="arrow-right" size={18} strokeWidth={2} />
        </button>
      )}
      <PauseOffer />
      {info.chapter.has_quiz && (
        <Link href={`/quiz/${info.chapter.id}`} className="qa-btn qa-btn-secondary qa-btn-block mt-3"><Icon name="flag" size={18} />Quiz du chapitre</Link>
      )}
    </div>
  );
}

function V1Notice() {
  return (
    <div className="qa-after">
      <p>
        Cet exercice se fait dans l'éditeur Python de l'ancienne version, qui exécute et vérifie ton code.
        {WITH_V1 ? '' : ' Elle n\'est pas sur ce site\u202f: elle se lance sur un ordinateur, comme l\'explique le README du projet.'}
      </p>
      {WITH_V1 && <a href="./v1/" className="qa-btn qa-btn-secondary mt-3"><Icon name="code" size={18} />Ouvrir l'ancienne version</a>}
    </div>
  );
}

/** An open question: the student writes on paper, reads the solution, then says whether he had found it. */
function SelfChecked({ question, kp, onClosed }: { question: Question; kp: string | null; onClosed: () => void }) {
  const [shown, setShown] = useState(false);
  const [found, setFound] = useState<boolean | null>(null);
  const started = useRef(Date.now());
  const solution = solutionHtml(question);
  const pick = (value: boolean) => {
    setFound(value);
    void append(exerciseAnswered({
      question_id: question.id, raw: {}, statut: value ? 'correct' : 'incorrect', essai: 1, confiance: null, error_tag: null,
      indices: 0, duree_ms: Date.now() - started.current, final: true, kp, jumelle: false,
    }));
    onClosed();
  };
  return (
    <>
      {!shown ? (
        <p className="qa-hint mt-4">Rédige ta réponse sur papier, puis compare avec la solution.</p>
      ) : (
        <div className="qa-after qa-rise">
          <p className="qa-section-label">Solution</p>
          {solution && <Html html={solution} className="qa-prose" />}
          <p className="qa-section-label mt-5 mb-3">Avais-tu trouvé{' '}?</p>
          <div className="qa-pair">
            <button type="button" className="qa-btn qa-btn-secondary" aria-pressed={found === true} disabled={found !== null} onClick={() => pick(true)}>J'avais trouvé</button>
            <button type="button" className="qa-btn qa-btn-secondary" aria-pressed={found === false} disabled={found !== null} onClick={() => pick(false)}>Je n'avais pas trouvé</button>
          </div>
        </div>
      )}
      {!shown && (
        <button type="button" className="qa-btn qa-btn-secondary mt-4" onClick={() => {
          setShown(true);
          void append(solutionRevealed(null, question.id, 'pratique'));
        }}><Icon name="eye" size={18} />Voir la solution</button>
      )}
    </>
  );
}

function Exercise({ practice, index, learner, notions, endLabel, onNext, onList }: {
  practice: ChapterPractice; index: number; learner: LearnerState | undefined; notions: Map<string, string>;
  endLabel: string; onNext: () => void; onList: () => void;
}) {
  const firstId = practice.exercices[index]!;
  const first = practice.questions[firstId]!;
  const [itemId, setItemId] = useState(firstId);
  const [closed, setClosed] = useState<boolean | null>(null);   // right?
  const [twinUsed, setTwinUsed] = useState(false);
  const question = practice.questions[itemId] ?? first;
  // The notion of the exercise: its own, else the one whose review pool holds it (export_web.notion_pools).
  const kp = question.kp ?? notions.get(question.id) ?? null;
  const variants = practice.variants[first.question_id] ?? [firstId];
  const twinId = useMemo(() => {
    const others = variants.filter((id) => id !== itemId);
    return others.length > 0 ? pickVariant(others, (id) => learner?.items.get(id)?.last ?? null, `${firstId}|twin`) : null;
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [itemId]);
  const last = index + 1 >= practice.exercices.length;
  const nextAction = { label: last ? endLabel : 'Exercice suivant', onClick: last ? onList : onNext, arrow: true };
  const twinOffer = closed === false && twinId !== null && !twinUsed;

  const head = (
    <header className="flex items-center justify-between gap-3 flex-wrap">
      <span className="qa-tag"><Icon name="pencil" size={16} strokeWidth={2} />{twinUsed ? 'Question jumelle' : `Exercice ${index + 1}`}</span>
      {twinUsed && <span className="qa-hint">Même question, nouvelles valeurs</span>}
    </header>
  );

  if (isLab(question)) {
    return (
      <>
        <article className="qa-card qa-enter" data-kind="exercice">
          {head}
          <Html html={question.enonce_html} className="qa-prose mt-4" />
          <V1Notice />
        </article>
        <ActionBar primary={nextAction} />
      </>
    );
  }
  if (question.type === 'ouverte' || question.parts.every((p) => p.type === 'ouverte')) {
    return (
      <>
        <article className="qa-card qa-enter" data-kind="exercice">
          {head}
          <Html html={question.enonce_html} className="qa-prose mt-4" />
          <SelfChecked question={question} kp={kp} onClosed={() => setClosed(true)} />
        </article>
        <ActionBar primary={{ ...nextAction, disabled: closed === null }} />
      </>
    );
  }
  return (
    <GradedCard key={itemId} question={question} kp={kp} twin={twinUsed} head={head} onClosed={(right) => setClosed(right)} onLater={nextAction.onClick}
      primaryWhenClosed={twinOffer
        ? { label: 'Même question, autres valeurs', onClick: () => { setTwinUsed(true); setClosed(null); setItemId(twinId!); }, arrow: true }
        : nextAction}
      twinNote={twinOffer} />
  );
}

function GradedCard({ question, kp, twin, head, onClosed, onLater, primaryWhenClosed, twinNote }: {
  question: Question; kp: string | null; twin: boolean; head: React.ReactNode; onClosed: (right: boolean) => void; onLater: () => void;
  primaryWhenClosed: { label: string; onClick: () => void; arrow?: boolean }; twinNote: boolean;
}) {
  const onTry = (info: TryInfo) => {
    void append(exerciseAnswered({
      question_id: question.id, raw: info.raw, statut: info.statut, essai: info.attempt,
      confiance: info.confidence, error_tag: info.errorTag, indices: info.hints, duree_ms: info.elapsed, final: info.final,
      kp, jumelle: twin,
    }));
    if (info.final) onClosed(info.right);
  };
  const run = useQuestionRun(question, {
    card: null, kp: kp ?? '', confiance: true, closesCard: true, context: 'pratique', onTry, hintButton: true, onLater,
  });
  return (
    <>
      <article className="qa-card qa-enter" data-kind="exercice" data-item={question.id}>
        {head}
        <div className="mt-4">{run.view}</div>
        {run.closed && twinNote && (
          <p className="qa-hint mt-5 flex items-center gap-2"><Icon name="rewind" size={16} />
            La même question avec d'autres valeurs t'attend, pour appliquer la solution tout de suite.
          </p>
        )}
        {run.closed && <PauseOffer />}
      </article>
      <ActionBar sheet={run.sheet} secondary={run.secondary} primary={run.closed ? primaryWhenClosed : run.primary} />
    </>
  );
}

/** `choix` : « E01,E04 », the exercises asked for from the end of a section; none: the whole list. */
export function Practice({ id, choix = '' }: { id: string; choix?: string }) {
  const { manifest, error, retry } = useManifest();
  const { learner } = useLearner();
  const [whole, setWhole] = useState<ChapterPractice | null>(null);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [attempt, setAttempt] = useState(0);
  const [open, setOpen] = useState<number | null>(null);
  // Asked from the end of a section: these exercises only, one after the other, then back to the lesson.
  const few = useMemo(() => (whole ? chosen(whole.exercices, choix) : []), [whole, choix]);
  const fromLesson = few.length > 0;
  const practice = useMemo(() => (whole && fromLesson ? { ...whole, exercices: few } : whole), [whole, few, fromLesson]);
  const at = open ?? (fromLesson ? 0 : null);
  const leave = () => { if (fromLesson) location.hash = `#/lecon/${id}`; else setOpen(null); };
  useShellFocus(at !== null);

  useEffect(() => {
    let alive = true;
    setLoadError(null);
    loadPractice(id).then((p) => { if (alive) setWhole(p); })
      .catch((e: unknown) => { if (alive) setLoadError(e instanceof Error ? e.message : 'Ce chapitre est introuvable.'); });
    return () => { alive = false; };
  }, [id, attempt]);
  useEffect(() => { window.scrollTo({ top: 0 }); }, [at]);
  useEffect(() => { setOpen(null); }, [choix]);

  const reviewable = useMemo(() => {
    const out = new Set<string>();
    for (const module of manifest?.modules ?? []) for (const c of module.chapitres) for (const n of c.notions ?? []) if (n.pool.length) out.add(n.id);
    return out;
  }, [manifest]);

  const notions = useMemo(() => {
    const out = new Map<string, string>();
    const chapter = manifest ? chapterInfo(manifest, id)?.chapter : undefined;
    for (const n of chapter?.notions ?? []) for (const item of n.pool) if (!out.has(item)) out.set(item, n.id);
    return out;
  }, [manifest, id]);

  if (error || loadError) return <LoadError message={error ?? loadError!} onRetry={() => { retry(); setAttempt((n) => n + 1); }} />;
  const info = manifest ? chapterInfo(manifest, id) : null;
  if (!manifest || !practice) return <div className="qa-page" aria-busy="true"><div className="qa-skeleton h-8 w-40 mt-8" /><div className="qa-skeleton h-72 mt-8" /></div>;
  if (!info || practice.exercices.length === 0) {
    return <LoadError message="Ce chapitre n'a pas encore d'exercices." onRetry={() => { location.hash = '#/'; }} />;
  }
  if (at === null) return <Overview practice={practice} learner={learner} info={info} onOpen={setOpen} />;

  const total = practice.exercices.length;
  return (
    <div className="qa-lesson" data-screen="pratique">
      <WorkBar onClose={leave} closeLabel={fromLesson ? 'Revenir à la leçon' : 'Revenir à la liste des exercices'} value={(at + 1) / total}
        progressLabel="Avancement de la pratique" sub={`Pratique · ${info.chapter.titre}`}
        end={<span className="qa-num">{at + 1} / {total}</span>} />
      <div className="qa-stage">
        <ReviewableContext.Provider value={reviewable}>
          <Exercise key={practice.exercices[at]} practice={practice} index={at} learner={learner} notions={notions}
            endLabel={fromLesson ? 'Revenir à la leçon' : 'Retour à la liste'}
            onNext={() => setOpen(Math.min(total - 1, at + 1))} onList={leave} />
        </ReviewableContext.Provider>
      </div>
    </div>
  );
}
