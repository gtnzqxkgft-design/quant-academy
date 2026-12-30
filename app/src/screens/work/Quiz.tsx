// #/quiz/:chapitre — the chapter quiz (v1 rules, academy/engine/rules.py): n_questions drawn from the
// quiz pool with the v1 draw (engine/quiz/draw.ts), « Prédis ta note » before, no verdict before the
// end, a score on points against quiz.seuil, the detailed correction at the end. A quiz at the
// threshold makes the chapter « compris », with or without its cards; every question missed makes its notion due
// in the reviews at once, except a notion the lesson has not shown yet: it is named, with its lesson. After a failure,
// the next attempt waits (v1 delays: 24 h, then 72 h). The programs to write are only drawn when Python is on the device; they are run when
// the paper is handed in, and one that Python could not run leaves the paper.

import { WorkHead } from './WorkHead';
import { useEffect, useMemo, useRef, useState } from 'react';
import { Link } from 'wouter';
import type { Answers, ChapterInfo, ChapterQuiz, Manifest, ModuleInfo } from '../../content/types';
import { loadQuiz, keepChapters } from '../../content/loader';
import { choiceQuery, exerciseOf, FROM_QUIZ, warmUp } from '../../engine/lesson/surLeChamp';
import { drawQuiz } from '../../engine/quiz/draw';
import { pythonHere } from '../../python/paquet';
import { check, hold, type Verdict } from '../../python/python';
import { append, quizSubmitted } from '../../store/events';
import { missOf, quizOpensAt, quizzesOf, toTeach, understood, type LearnerState } from '../../store/learner';
import { useLearner, useNow } from '../../store/useLearner';
import { ActionBar } from '../../ui/ActionBar';
import { ELSEWHERE, PutAway } from '../../ui/bits';
import { dateTimeText, plural } from '../../ui/format';
import { Icon } from '../../ui/icons';
import { PauseOffer } from '../../ui/Pause';
import { useShellFocus } from '../../ui/Shell';
import { WorkBar } from '../../ui/WorkBar';
import { LoadError, useManifest } from '../Today';
import { Correction, gradePaper, MissedNotions, missedNotions, PaperQuestion, ReviewsNote, type Graded } from './Paper';
import { chapterInfo } from './Practice';

type Phase = 'intro' | 'paper' | 'result';

function Result({ quiz, graded, prediction, info, reviewable, learner, now }: {
  quiz: ChapterQuiz; graded: Graded[]; prediction: number | null; info: { module: ModuleInfo; chapter: ChapterInfo };
  reviewable: ReadonlySet<string>; learner: LearnerState | undefined; now: Date;
}) {
  const awarded = graded.reduce((s, g) => s + g.result.awarded, 0);
  const points = graded.reduce((s, g) => s + g.result.points, 0);
  const pct = points > 0 ? awarded / points : 0;
  const passed = pct >= quiz.seuil - 1e-9;
  const right = graded.filter((g) => g.result.statut === 'correct').length;
  // A notion taught in the lesson is due at once; one never shown there is left to the lesson (store/learner.ts).
  const missed = missedNotions(graded, info.chapter);
  const due = missed.filter((notion) => reviewable.has(notion.id) && learner?.notions.get(notion.id)?.taught);
  const toLearn = missed.filter((notion) => !learner?.notions.get(notion.id)?.taught);
  const opens = learner ? quizOpensAt(learner, info.chapter.id, quiz.delais_h, now) : null;
  return (
    <>
      <article className="qa-card qa-enter" data-kind="resultat-quiz" data-passed={passed ? 'true' : 'false'}>
        <span className="qa-tag"><Icon name="flag-check" size={17} strokeWidth={2} />Résultat du quiz</span>
        <h2 className="qa-card-hero-title">{passed ? 'Quiz réussi' : 'Seuil non atteint'}</h2>
        <div className="mt-5 qa-stat">
          <span className="qa-stat-n">{Math.round(pct * 100)}{' '}%</span>
          <span className="qa-stat-l">{right} sur {plural(graded.length, 'question')} justes · seuil {Math.round(quiz.seuil * 100)}{' '}%</span>
        </div>
        <div className="qa-dots" role="img" aria-label={`${right} sur ${graded.length} justes`}>
          {graded.map((g, k) => <span key={k} className="qa-dot" data-first={g.result.statut === 'correct' ? 'true' : 'false'} />)}
        </div>
        <ul className="mt-5 flex flex-col gap-1.5 text-[15px]">
          {prediction !== null && (
            <li>Tu avais prédit {prediction} sur {graded.length}{'\u202f'}; tu en as réussi {right}.</li>
          )}
          {passed
            ? <li>Le chapitre «{' '}{info.chapter.titre}{' '}» est compris.</li>
            : <li>Il faut {Math.round(quiz.seuil * 100)}{' '}% des points pour réussir.{opens ? ` Prochain essai possible ${dateTimeText(opens)}.` : ''}</li>}
          {due.length > 0 && <li>{due.length > 1 ? `${due.length} notions ajoutées` : 'Une notion ajoutée'} à tes révisions d'aujourd'hui, à partir des questions manquées.</li>}
        </ul>
        {passed && <ReviewsNote graded={graded} chapter={info.chapter} learner={learner} passed={passed} className="mt-3" />}
        {toLearn.length > 0 && <MissedNotions notions={toLearn} chapter={info.chapter} passed={passed} />}
        <h3 className="qa-h2 mt-8 mb-3">Correction</h3>
        <div className="flex flex-col gap-2">
          {graded.map((g, k) => <Correction key={g.question.id} graded={g} index={k} />)}
        </div>
        <PauseOffer />
      </article>
      {!passed && toLearn.length > 0 ? (
        <ActionBar secondary={due.length > 0 ? { label: 'Réviser maintenant', onClick: () => { location.hash = '#/revision'; }, settle: true }
          : { label: 'Retour à Aujourd\'hui', onClick: () => { location.hash = '#/'; }, settle: true }}
          primary={{ label: 'Faire la leçon', onClick: () => { location.hash = `#/lecon/${info.chapter.id}`; }, arrow: true, settle: true }} />
      ) : (
        <ActionBar secondary={due.length > 0 ? { label: 'Réviser maintenant', onClick: () => { location.hash = '#/revision'; }, settle: true } : null}
          primary={{ label: 'Retour à Aujourd\'hui', onClick: () => { location.hash = '#/'; }, arrow: true, settle: true }} />
      )}
    </>
  );
}

function Intro({ quiz, info, learner, now, elsewhere, onStart }: {
  quiz: ChapterQuiz; info: { module: ModuleInfo; chapter: ChapterInfo }; learner: LearnerState; now: Date;
  elsewhere: boolean;         // handed in on another device while the paper was open here
  onStart: (prediction: number | null) => void;
}) {
  const [prediction, setPrediction] = useState<number | null>(null);
  const opens = quizOpensAt(learner, info.chapter.id, quiz.delais_h, now);
  const done = quizzesOf(learner, info.chapter.id);
  const compris = understood(learner, info.chapter.id);
  // Missed without its lesson: there is nothing to review yet, the way forward is the lesson.
  const miss = missOf(learner, info.chapter.id);
  const teach = toTeach(learner, miss);
  const toLearn = opens ? info.chapter.notions.filter((notion) => teach.includes(notion.id)) : [];
  const reviewed = (miss?.kps.length ?? 0) > teach.length;
  const n = quiz.n_questions;
  const need = Math.ceil(quiz.seuil * n - 1e-9);
  // A short warm-up, corrected at once: it is never the quiz's own questions, and it changes nothing to the score.
  const warm = useMemo(() => {
    const closed = new Set([...learner.exercises].filter(([, record]) => record.closed).map(([id]) => exerciseOf(id)));
    return warmUp(info.chapter.notions, (id) => closed.has(id));
  }, [learner, info]);
  return (
    <div className="qa-page">
      <WorkHead title="Quiz du chapitre" info={info} />
      {elsewhere && (
        <PutAway focus data-elsewhere={info.chapter.id}>
          Ce quiz a déjà été rendu {ELSEWHERE}. Ce résultat compte{'\u202f'}: la copie ouverte ici est mise de côté.
        </PutAway>
      )}
      <section className="qa-card qa-rise">
        <ul className="flex flex-col gap-2 text-[15px]">
          <li className="flex gap-2"><Icon name="list" size={18} className="mt-0.5 flex-none" />{plural(n, 'question')}, tirées parmi {quiz.pool.length}{' '}; environ {quiz.duree_min} min.</li>
          <li className="flex gap-2"><Icon name="eye" size={18} className="mt-0.5 flex-none" />Aucune correction avant la fin{' '}: tu vois tout d'un coup en rendant ta copie.</li>
          <li className="flex gap-2"><Icon name="flag" size={18} className="mt-0.5 flex-none" />Réussi à {Math.round(quiz.seuil * 100)}{' '}% des points (en général {need} sur {n}){' '}: le chapitre est alors compris.</li>
          <li className="flex gap-2"><Icon name="pencil" size={18} className="mt-0.5 flex-none" />Sans le cours{' '}; papier et calculatrice autorisés.</li>
        </ul>
        {done.length > 0 && (
          <p className="qa-hint mt-4">
            {plural(done.length, 'essai')} jusqu'ici{compris ? ', chapitre compris' : ''}. Meilleur score{' '}: {Math.round(Math.max(...done.map((q) => q.pct)) * 100)}{' '}%.
          </p>
        )}
        {opens ? (
          <div className="qa-after">
            <p className="font-semibold">Prochain essai possible {dateTimeText(opens)}.</p>
            <p className="qa-hint mt-1">
              Après un quiz manqué, l'essai suivant attend {quiz.delais_h[0]} h (puis {quiz.delais_h[1] ?? quiz.delais_h[0]} h){' '}: le temps {toLearn.length > 0 ? 'de faire la leçon' : 'de revoir les notions manquées dans tes révisions et la pratique'}.
            </p>
            {toLearn.length > 0 && <MissedNotions notions={toLearn} chapter={info.chapter} passed={false} />}
            {(toLearn.length === 0 || reviewed) && (
              <div className="mt-4 flex flex-wrap gap-2">
                <Link href="/revision" className="qa-btn qa-btn-secondary"><Icon name="review" size={18} />Réviser</Link>
                <Link href={`/pratique/${info.chapter.id}`} className="qa-btn qa-btn-secondary"><Icon name="pencil" size={18} />Pratique</Link>
              </div>
            )}
          </div>
        ) : (
          <div className="qa-after">
            <p className="font-semibold" id="qa-predict">Prédis ta note{' '}: combien de questions sur {n} vas-tu réussir{' '}?</p>
            <div className="qa-predict mt-3" role="radiogroup" aria-labelledby="qa-predict">
              {Array.from({ length: n + 1 }, (_, k) => (
                <button key={k} type="button" role="radio" aria-checked={prediction === k} className="qa-predict-btn qa-num"
                  onClick={() => setPrediction(k)}>{k}</button>
              ))}
            </div>
            <p className="qa-hint mt-2">Ta prédiction est comparée au résultat à la fin.</p>
          </div>
        )}
      </section>
      {toLearn.length > 0 && (
        <Link href={`/lecon/${info.chapter.id}`} className="qa-btn qa-btn-primary qa-btn-block mt-5" data-action="lecon">
          Faire la leçon<Icon name="arrow-right" size={18} strokeWidth={2} />
        </Link>
      )}
      {!opens && (
        <button type="button" className="qa-btn qa-btn-primary qa-btn-block mt-5" disabled={prediction === null}
          onClick={() => onStart(prediction)}>
          Commencer le quiz<Icon name="arrow-right" size={18} strokeWidth={2} />
        </button>
      )}
      {!opens && !compris && warm.length > 1 && (
        <Link href={`/pratique/${info.chapter.id}/${FROM_QUIZ}${choiceQuery(warm)}`} className="qa-btn qa-btn-secondary qa-btn-block mt-3" data-action="entrainement">
          <Icon name="pencil" size={18} />S'entraîner d'abord · {warm.length} exercices
        </Link>
      )}
    </div>
  );
}

export function Quiz({ id }: { id: string }) {
  const { manifest, error, retry } = useManifest();
  const { learner } = useLearner();
  const now = useNow();
  const [quiz, setQuiz] = useState<ChapterQuiz | null>(null);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [attempt, setAttempt] = useState(0);
  const [phase, setPhase] = useState<Phase>('intro');
  const [paper, setPaper] = useState<string[]>([]);
  const [tentative, setTentative] = useState(0);
  const [elsewhere, setElsewhere] = useState(false);
  const [index, setIndex] = useState(0);
  const [answers, setAnswers] = useState<Record<string, Answers | null>>({});
  const [prediction, setPrediction] = useState<number | null>(null);
  const [graded, setGraded] = useState<Graded[]>([]);
  const [correcting, setCorrecting] = useState(false);
  const started = useRef(0);
  // The result too, like the verdict of a module test: the bar of the app must not come under a second tap on « Rendre ».
  useShellFocus(phase !== 'intro');

  useEffect(() => {
    let alive = true;
    setLoadError(null);
    loadQuiz(id).then((q) => { if (alive) setQuiz(q); })
      .catch((e: unknown) => { if (alive) setLoadError(e instanceof Error ? e.message : 'Ce quiz est introuvable.'); });
    return () => { alive = false; };
  }, [id, attempt]);
  useEffect(() => { window.scrollTo({ top: 0 }); }, [phase, index]);

  // One paper open in two places: the first one handed in has the verdict, and its delay stands. The other is put away.
  const given = learner ? quizzesOf(learner, id).length : 0;
  useEffect(() => {
    if (phase !== 'paper' || given < tentative) return;
    setElsewhere(true);
    setPhase('intro');
  }, [phase, given, tentative]);

  const programs = phase === 'paper' && paper.some((itemId) => quiz?.questions[itemId]?.parts[0]?.programme);
  useEffect(() => (programs ? hold() : undefined), [programs]);

  const reviewable = useMemo(() => {
    const out = new Set<string>();
    for (const module of (manifest as Manifest | null)?.modules ?? []) for (const c of module.chapitres) for (const n of c.notions ?? []) if (n.pool.length) out.add(n.id);
    return out;
  }, [manifest]);

  if (error || loadError) return <LoadError message={error ?? loadError!} onRetry={() => { retry(); setAttempt((n) => n + 1); }} />;
  const info = manifest ? chapterInfo(manifest, id) : null;
  if (!manifest || !quiz || !learner) return <div className="qa-page" aria-busy="true"><div className="qa-skeleton h-8 w-40 mt-8" /><div className="qa-skeleton h-72 mt-8" /></div>;
  if (!info) return <LoadError message="Ce quiz est introuvable." onRetry={() => { location.hash = '#/'; }} />;

  const start = async (predicted: number | null) => {
    const number = quizzesOf(learner, id).length + 1;
    const sansCode = quiz.pool.some((itemId) => quiz.questions[itemId]?.type === 'code') && !await pythonHere();
    const ids = drawQuiz(quiz, {
      seen: (item) => learner.items.get(item)?.count ?? 0,
      corrected: (item) => learner.items.get(item)?.corrected ?? false,
    }, number, undefined, { sansCode });
    setTentative(number);
    setElsewhere(false);
    setPaper(ids);
    setAnswers({});
    setIndex(0);
    setPrediction(predicted);
    started.current = Date.now();
    setPhase('paper');
  };

  /** What each program of the paper is worth; those Python could not run are left out of the paper. */
  const runAll = async (all: Record<string, Answers | null>): Promise<{ verdicts: Map<string, Verdict>; left: Set<string> }> => {
    const verdicts = new Map<string, Verdict>();
    const left = new Set<string>();
    for (const itemId of paper) {
      const part = quiz.questions[itemId]!.parts[0];
      const source = all[itemId]?.[part?.id ?? ''];
      if (!part?.programme || typeof source !== 'string') continue;
      const verdict = await check(source, part.programme).catch(() => null);
      if (verdict === null || (verdict.etat === 'arret' && verdict.arret.cause === 'plante')) left.add(itemId);
      else verdicts.set(itemId, verdict);
    }
    return { verdicts, left };
  };

  const submit = async (all: Record<string, Answers | null>) => {
    if (correcting) return;
    setCorrecting(true);
    const { verdicts, left } = await runAll(all);
    setCorrecting(false);
    const list = gradePaper(paper.filter((itemId) => !left.has(itemId)).map((itemId) => quiz.questions[itemId]!), all, info.chapter, learner, new Date(), verdicts);
    const awarded = list.reduce((s, g) => s + g.result.awarded, 0);
    const points = list.reduce((s, g) => s + g.result.points, 0);
    const pct = points > 0 ? awarded / points : 0;
    void append(quizSubmitted({
      chapitre: id, tentative: quizzesOf(learner, id).length + 1, questions: list.map((g) => g.result), awarded, points, pct,
      seuil: quiz.seuil, reussi: pct >= quiz.seuil - 1e-9, prediction, duree_ms: Date.now() - started.current,
    }));
    // What it puts in the reviews can be reviewed offline: its files are kept, as for a chapter begun.
    void keepChapters([id]);
    setGraded(list);
    setPhase('result');
  };

  if (phase === 'intro') return <Intro quiz={quiz} info={info} learner={learner} now={now} elsewhere={elsewhere} onStart={(predicted) => void start(predicted)} />;

  const total = paper.length;
  if (phase === 'result') {
    return (
      <div className="qa-lesson" data-screen="quiz-resultat">
        <WorkBar closeLabel="Fermer le quiz" value={1} progressLabel="Quiz rendu" sub={`Quiz · ${info.chapter.titre}`} />
        <div className="qa-stage">
          <Result quiz={quiz} graded={graded} prediction={prediction} info={info} reviewable={reviewable} learner={learner} now={now} />
        </div>
      </div>
    );
  }

  const itemId = paper[index]!;
  const question = quiz.questions[itemId]!;
  const go = (value: Answers | null) => {
    const next = { ...answers, [itemId]: value };
    setAnswers(next);
    if (index + 1 >= total) void submit(next);
    else setIndex(index + 1);
  };
  const answered = Object.keys(answers).length;
  return (
    <div className="qa-lesson" data-screen="quiz">
      <WorkBar closeHref={`/quiz/${id}`} onClose={() => { if (window.confirm('Abandonner ce quiz ? Tes réponses ne seront pas enregistrées.')) setPhase('intro'); }}
        closeLabel="Abandonner le quiz" value={answered / total} progressLabel="Avancement du quiz"
        sub={`Quiz · ${info.chapter.titre}`}
        end={(
          <>
            {index > 0 && (
              <button type="button" className="qa-back" onClick={() => setIndex(index - 1)}>
                <Icon name="arrow-left" size={15} strokeWidth={2} />Précédente
              </button>
            )}
            <span className="qa-num">{index + 1} / {total}</span>
          </>
        )} />
      <div className="qa-stage" aria-busy={correcting || undefined}>
        {correcting && programs && <p className="qa-notice" role="status">Python lance tes programmes, puis la correction s'affiche.</p>}
        <PaperQuestion key={itemId} tag="Quiz" question={question} initial={answers[itemId] ?? null} lastLabel={index + 1 >= total ? 'Rendre ma copie' : null}
          onAnswer={(a) => go(a)} onSkip={() => go(null)} />
      </div>
    </div>
  );
}
