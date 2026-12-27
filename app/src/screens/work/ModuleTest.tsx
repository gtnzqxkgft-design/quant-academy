// #/test/:module — « Je connais déjà ce module » (docs/quant_academy/V2.md §5): five questions per chapter, drawn from
// the quiz of each chapter (engine/known/draw.ts), one chapter at a time. Verdict per chapter at the threshold of the
// quiz: understood, or to do, with the notions missed and the way to the lesson. It can stop at any question and
// starts again there; a failure has no effect on the quiz of the chapter and its delays. A chapter missed is tested
// again the next day at the earliest: its answers have just been shown. A chapter tested in another tab or on another
// device while its paper was open here, or whose quiz was handed in since, is no longer asked: the paper is put away, the
// screen says why, and the test goes on with the others.

import { useEffect, useMemo, useRef, useState } from 'react';
import { Link } from 'wouter';
import type { Answers, ChapterInfo, ChapterQuiz, ModuleInfo } from '../../content/types';
import { loadQuiz, keepChapters } from '../../content/loader';
import { PER_CHAPTER } from '../../engine/known/counts';
import { drawChapterTest, needed } from '../../engine/known/draw';
import { append, chapterTested, newId } from '../../store/events';
import { missOf, quizzesOf, testsOf, understood, understoodBy, type LearnerState } from '../../store/learner';
import { dropDraft, moduleOpensAt, outdated, readDraft, remaining, saveDraft, testable, testKey, testOpensAt, untested, verdictsOf, type TestDraft } from '../../store/moduleTest';
import { useUnsaved } from '../../store/unsaved';
import { useLearner, useNow } from '../../store/useLearner';
import { ActionBar } from '../../ui/ActionBar';
import { DomainChip, ELSEWHERE, PutAway } from '../../ui/bits';
import { dateTimeText, plural } from '../../ui/format';
import { Icon } from '../../ui/icons';
import { PauseOffer } from '../../ui/Pause';
import { useShellFocus } from '../../ui/Shell';
import { WorkBar } from '../../ui/WorkBar';
import { LoadError, useManifest } from '../Today';
import { Correction, gradePaper, MissedNotions, missedNotions, PaperQuestion, ReviewsNote, type Graded } from './Paper';

const MINUTES = 10;           // about two minutes a question
const NO_DELAY: readonly number[] = [];

const home = () => { location.hash = '#/'; };

/** One chapter in the list of the test: understood already, right or missed in this test, or still to come. */
function ChapterLine({ chapter, index, word, missed, tone }:
  { chapter: ChapterInfo; index: number; word: string; missed: string; tone: 'ok' | 'retry' | null }) {
  return (
    <li className="qa-row" data-test-chapter={chapter.id}>
      <span className="qa-ex-n" data-status={tone === 'ok' ? 'done' : tone === 'retry' ? 'seen' : undefined} aria-hidden="true">
        {tone === 'ok' ? <Icon name="check" size={15} strokeWidth={2.5} /> : index}
      </span>
      <span className="flex-1 min-w-0">
        <span className="qa-row-title block">{chapter.titre}</span>
        <span className="qa-row-meta block">{word}</span>
        {missed && <span className="qa-row-meta block" data-missed="true">Notions manquées{'\u202f'}: {missed}</span>}
      </span>
      {tone === 'retry' && <Link href={`/lecon/${chapter.id}`} className="qa-btn qa-btn-secondary qa-btn-small" aria-label={`Leçon : ${chapter.titre}`}>Leçon</Link>}
    </li>
  );
}

/** `left`: the chapters the test in progress still asks about, whatever their dates. */
function ChapterList({ module, learner, testId, delaysH, now, left = [] }:
  { module: ModuleInfo; learner: LearnerState; testId: string | null; delaysH: readonly number[]; now: Date; left?: readonly string[] }) {
  const verdicts = testId ? verdictsOf(learner, testId) : new Map<string, never>();
  return (
    <ol className="qa-list">
      {module.chapitres.map((chapter, k) => {
        if (chapter.n_cards <= 0 || !chapter.has_quiz) return null;
        const verdict = verdicts.get(chapter.id) ?? null;
        const compris = understood(learner, chapter.id);
        const opens = compris || left.includes(chapter.id) ? null : testOpensAt(learner, chapter.id, delaysH, now);
        const miss = missOf(learner, chapter.id);
        const word = verdict ? `${verdict.passed ? 'Compris' : 'À faire'} · ${verdict.right} sur ${verdict.total}`
          : compris ? 'Déjà compris' : opens ? `À faire · nouveau test ${dateTimeText(opens)}` : 'À tester';
        const missed = chapter.notions.filter((notion) => miss?.kps.includes(notion.id)).map((notion) => notion.titre).join(' ; ');
        return <ChapterLine key={chapter.id} chapter={chapter} index={k + 1} word={word} missed={missed} tone={compris ? 'ok' : miss ? 'retry' : null} />;
      })}
    </ol>
  );
}

function Head({ module, title }: { module: ModuleInfo; title: string }) {
  return (
    <header className="mb-6">
      <h1 className="qa-h1 mt-1">{title}</h1>
      <p className="mt-2"><DomainChip domain={module.domain} label={module.titre} /></p>
    </header>
  );
}

/** Why a paper was put away: its chapter tested elsewhere, its quiz handed in, or its questions no longer in the content. */
interface Closed { chapter: ChapterInfo; by: 'test' | 'quiz' | 'contenu' }

/** The same in words, true on the day itself as on the days after. */
function closedText({ chapter, by }: Closed, learner: LearnerState, delaysH: readonly number[], now: Date): string {
  const name = `«\u00a0${chapter.titre}\u00a0»`;
  if (by === 'contenu') return `Les questions de ${name} ont changé depuis\u202f: son test repart de la première question.`;
  const proof = understoodBy(learner, chapter.id);
  if (proof === 'quiz') return `${name} est déjà compris, grâce à ton quiz\u202f: tu n'as plus à le tester.`;
  if (proof === 'test') return `${name} a déjà été testé ${ELSEWHERE}. Il est compris\u202f: tu n'as pas à y répondre ici.`;
  const opens = testOpensAt(learner, chapter.id, delaysH, now);
  const next = opens ? `Nouveau test possible ${dateTimeText(opens, now)}.` : 'Tu peux le retester maintenant, depuis la première question.';
  return by === 'quiz' ? `Le quiz de ${name} a été rendu depuis, et sa correction montre les réponses\u202f: ta copie du test est mise de côté. ${next}`
    : `${name} a déjà été testé ${ELSEWHERE}, et manqué. ${next}`;
}

/** `live`: the paper was put away while it was on screen. */
function Intro({ module, learner, draft, closed, live, delaysH, now, onStart }: {
  module: ModuleInfo; learner: LearnerState; draft: TestDraft | null; closed: Closed | null; live: boolean; delaysH: readonly number[]; now: Date;
  onStart: () => void;
}) {
  const left = draft ? remaining(draft, learner, delaysH, now) : testable(module, learner, delaysH, now).map((c) => c.id);
  const note = closed && <PutAway focus={live} data-elsewhere={closed.chapter.id} data-by={closed.by}>{closedText(closed, learner, delaysH, now)}</PutAway>;
  const opens = moduleOpensAt(module, learner, delaysH, now);
  const list = <div className="mt-8"><ChapterList module={module} learner={learner} testId={draft?.test_id ?? null} delaysH={delaysH} now={now} left={draft ? left : []} /></div>;
  const begun = draft !== null && verdictsOf(learner, draft.test_id).size > 0;
  if (left.length === 0 && opens) {
    const lesson = untested(module, learner)[0]!;
    return (
      <div className="qa-page" data-kind="test-attend">
        <Head module={module} title="Test du module" />
        {note}
        <section className="qa-card">
          <p className="text-[17px] font-semibold">Nouveau test possible {dateTimeText(opens)}.</p>
          <p className="mt-2">Tu as vu il y a peu les réponses des chapitres qui restent{'\u202f'}: les retester maintenant ne dirait rien de ce que tu sais. D'ici là, la leçon traite les notions manquées.</p>
        </section>
        <Link href={`/lecon/${lesson.id}`} className="qa-btn qa-btn-primary qa-btn-block mt-4" data-action="lecon">
          Faire la leçon<Icon name="arrow-right" size={18} strokeWidth={2} />
        </Link>
        {list}
      </div>
    );
  }
  if (left.length === 0) {
    return (
      <div className="qa-page">
        <Head module={module} title="Test du module" />
        {note}
        <section className="qa-card">
          <p className="text-[17px] font-semibold">Tous les chapitres de ce module sont compris.</p>
          <p className="mt-2">Rien à tester. Les leçons restent ouvertes dans la liste des chapitres.</p>
          <Link href="/" className="qa-btn qa-btn-secondary mt-6"><Icon name="arrow-left" size={18} />Aujourd'hui</Link>
        </section>
      </div>
    );
  }
  return (
    <div className="qa-page">
      <Head module={module} title="Test du module" />
      {note}
      <section className="qa-card qa-rise">
        <ul className="flex flex-col gap-2 text-[15px]">
          <li className="flex gap-2"><Icon name="list" size={18} className="mt-0.5 flex-none" />{PER_CHAPTER} questions par chapitre, réparties sur ses notions{'\u202f'}: {plural(left.length, 'chapitre')} à tester, environ {left.length * MINUTES} min.</li>
          <li className="flex gap-2"><Icon name="flag" size={18} className="mt-0.5 flex-none" />{needed(PER_CHAPTER, 0.8)} réponses justes sur {PER_CHAPTER}{'\u202f'}: le chapitre est compris. Sinon il reste à faire, et tu vois les notions manquées.</li>
          <li className="flex gap-2"><Icon name="rewind" size={18} className="mt-0.5 flex-none" />Arrête-toi quand tu veux{'\u202f'}: tu reprends à la même question.</li>
          <li className="flex gap-2"><Icon name="pencil" size={18} className="mt-0.5 flex-none" />Sans le cours{'\u202f'}; papier et calculatrice autorisés. Un chapitre manqué ne retarde pas son quiz{'\u202f'}; il se reteste le lendemain.</li>
        </ul>
      </section>
      <button type="button" className="qa-btn qa-btn-primary qa-btn-block mt-4" onClick={onStart} data-action="commencer-test">
        {begun ? 'Continuer le test' : 'Commencer le test'}<Icon name="arrow-right" size={18} strokeWidth={2} />
      </button>
      {list}
    </div>
  );
}

function Verdict({ graded, chapter, learner, seuil, last, onNext }: {
  graded: Graded[]; chapter: ChapterInfo; learner: LearnerState; seuil: number; last: boolean; onNext: () => void;
}) {
  const right = graded.filter((g) => g.result.statut === 'correct').length;
  const passed = right >= needed(graded.length, seuil);
  const missed = missedNotions(graded, chapter);
  const known = missed.filter((notion) => learner.notions.get(notion.id)?.taught);
  const toLearn = missed.filter((notion) => !learner.notions.get(notion.id)?.taught);
  return (
    <>
      <article className="qa-card qa-enter" data-kind="verdict-chapitre" data-passed={passed ? 'true' : 'false'} data-chapter={chapter.id}>
        <span className="qa-tag"><Icon name="flag-check" size={17} strokeWidth={2} />{passed ? 'Chapitre compris' : 'Chapitre à faire'}</span>
        <h2 className="qa-card-title">{chapter.titre}</h2>
        <div className="mt-6 qa-stat">
          <span className="qa-stat-n">{right}<span className="text-ink-2"> / {graded.length}</span></span>
          <span className="qa-stat-l">{right > 1 ? 'justes' : 'juste'} · il en faut {needed(graded.length, seuil)}</span>
        </div>
        <div className="qa-dots" role="img" aria-label={`${right} sur ${graded.length} justes`}>
          {graded.map((g, k) => <span key={k} className="qa-dot" data-first={g.result.statut === 'correct' ? 'true' : 'false'} />)}
        </div>
        <p className="mt-5 text-[15px]">
          {passed ? 'Sa leçon n\'est plus proposée. Elle reste ouverte dans la liste des chapitres.'
            : 'Sa leçon reste à faire. Ce test ne retarde pas son quiz\u202f; il peut être refait à partir de demain.'}
        </p>
        <ReviewsNote graded={graded} chapter={chapter} learner={learner} passed={passed} className="mt-3" />
        {known.length > 0 && (
          <p className="qa-hint mt-3">À revoir dans tes révisions d'aujourd'hui{'\u202f'}: {known.map((n) => n.titre).join(' ; ')}.</p>
        )}
        {toLearn.length > 0 && <MissedNotions notions={toLearn} chapter={chapter} passed={passed} />}
        {!passed && <Link href={`/lecon/${chapter.id}`} className="qa-btn qa-btn-secondary mt-5" data-action="lecon"><Icon name="cards" size={18} />Faire la leçon</Link>}
        <h3 className="qa-h2 mt-8 mb-3">Correction</h3>
        <div className="flex flex-col gap-2">
          {graded.map((g, k) => <Correction key={g.question.id} graded={g} index={k} points={false} />)}
        </div>
        <PauseOffer />
      </article>
      <ActionBar secondary={last ? null : { label: 'M\'arrêter là', onClick: home, settle: true }}
        primary={{ label: last ? 'Voir le bilan' : 'Chapitre suivant du test', onClick: onNext, arrow: true, settle: true }} />
    </>
  );
}

function Summary({ module, learner, testId, delaysH, now }:
  { module: ModuleInfo; learner: LearnerState; testId: string; delaysH: readonly number[]; now: Date }) {
  const verdicts = [...verdictsOf(learner, testId).values()];
  const passed = verdicts.filter((v) => v.passed).length;
  const firstMissed = verdicts.find((v) => !understood(learner, v.chapter)) ?? null;
  return (
    <div className="qa-page" data-kind="bilan-test">
      <Head module={module} title="Bilan du test" />
      <p className="mb-4 text-[17px]">
        {plural(passed, 'chapitre compris', 'chapitres compris')} sur {verdicts.length}.{' '}
        {!firstMissed ? 'Leurs leçons ne sont plus proposées.' : verdicts.length - passed > 1 ? 'Les autres restent à faire.' : verdicts.length > 1 ? 'L\'autre reste à faire.' : 'Il reste à faire.'}
      </p>
      <ChapterList module={module} learner={learner} testId={testId} delaysH={delaysH} now={now} />
      <Link href="/" className="qa-btn qa-btn-primary qa-btn-block mt-6" data-action="continuer">Aujourd'hui<Icon name="arrow-right" size={18} strokeWidth={2} /></Link>
    </div>
  );
}

export function ModuleTest({ id }: { id: string }) {
  const { manifest, error, retry } = useManifest();
  const { learner } = useLearner();
  const now = useNow();
  const module = useMemo(() => manifest?.modules.find((m) => m.id === id) ?? null, [manifest, id]);
  const [draft, setDraft] = useState<TestDraft | null | undefined>(undefined);
  const [quiz, setQuiz] = useState<ChapterQuiz | null>(null);
  const [verdict, setVerdict] = useState<{ chapter: string; graded: Graded[]; seuil: number } | null>(null);
  const [summary, setSummary] = useState<string | null>(null);
  const [failed, setFailed] = useState<string | null>(null);
  const [attempt, setAttempt] = useState(0);
  const since = useRef(Date.now());
  const paper = draft?.paper ?? null;
  const chapterId = paper?.chapter ?? null;
  const delaysH = manifest?.quiz_delais_h ?? NO_DELAY;
  // A paper whose questions left the content since, whose chapter was closed in another way, or handed in elsewhere,
  // is put away.
  const readable = paper !== null && (quiz === null || quiz.id !== paper.chapter || paper.items.every((item) => quiz.questions[item] !== undefined));
  const usable = readable && learner !== undefined && module?.chapitres.some((c) => c.id === paper.chapter) === true
    && remaining(draft!, learner, delaysH, now).includes(paper.chapter) && outdated(paper, learner) === null;
  const answering = useRef(false);                                   // a question of the paper was on screen
  useEffect(() => { if (usable && quiz?.id === chapterId) answering.current = true; }, [usable, quiz, chapterId]);
  const inMemory = useUnsaved().tests.has(testKey(id));               // the last answers could not be written
  useShellFocus(usable || verdict !== null);

  useEffect(() => {
    let alive = true;
    void readDraft(id).then((saved) => { if (alive) setDraft(saved ?? null); });
    return () => { alive = false; };
  }, [id]);
  useEffect(() => { window.scrollTo({ top: 0 }); }, [chapterId, paper?.index, verdict, summary]);

  // The quiz file of the chapter being answered (again after a reload).
  useEffect(() => {
    if (chapterId === null) return undefined;
    let alive = true;
    setFailed(null);
    since.current = Date.now();
    loadQuiz(chapterId).then((q) => { if (alive) setQuiz(q); })
      .catch((e: unknown) => { if (alive) setFailed(e instanceof Error ? e.message : 'Ce quiz est introuvable.'); });
    return () => { alive = false; };
  }, [chapterId, attempt]);

  if (error || failed) return <LoadError message={error ?? failed!} onRetry={() => { retry(); setFailed(null); setAttempt((n) => n + 1); }} />;
  if (!manifest || !learner || draft === undefined) {
    return <div className="qa-page" aria-busy="true"><div className="qa-skeleton h-8 w-40 mt-8" /><div className="qa-skeleton h-72 mt-8" /></div>;
  }
  if (!module || !module.chapitres.some((c) => c.n_cards > 0 && c.has_quiz)) return <LoadError message="Ce module n'a pas de test." onRetry={home} />;

  const update = (next: TestDraft) => {
    setDraft(next);
    void saveDraft(next);
  };

  /** Opens the next chapter to test: draws its paper once, then keeps it on the device. `shown`: the test as this page knows
   * it; another tab may have gone further since, and its answers are not asked again. */
  const open = async (shown: TestDraft) => {
    const kept = await readDraft(id);
    const current = kept && remaining(kept, learner, delaysH, new Date()).length > 0 ? kept : shown;
    const left = remaining(current, learner, delaysH, new Date());
    const begun = current.paper !== null && left.includes(current.paper.chapter) && outdated(current.paper, learner) === null ? current.paper : null;
    const next = begun?.chapter ?? left[0];
    if (next === undefined) return;
    let source: ChapterQuiz;
    try {
      source = await loadQuiz(next);
    } catch (e: unknown) {
      setFailed(e instanceof Error ? e.message : 'Ce quiz est introuvable.');
      return;
    }
    since.current = Date.now();
    setQuiz(source);
    setVerdict(null);
    if (begun !== null && begun.items.every((item) => source.questions[item] !== undefined)) {
      setDraft(current);
      return;
    }
    const tentative = testsOf(learner, next).length + 1;
    const items = drawChapterTest(source, {
      seen: (item) => learner.items.get(item)?.count ?? 0,
      corrected: (item) => learner.items.get(item)?.corrected ?? false,
    }, tentative);
    update({ ...current, paper: { chapter: next, tentative, quizzes: quizzesOf(learner, next).length, items, answers: {}, index: 0, ms: 0 } });
  };

  if (summary) return <Summary module={module} learner={learner} testId={summary} delaysH={delaysH} now={now} />;

  const position = (chapter: string): number => (draft ? draft.chapters.indexOf(chapter) + 1 : 1);
  const infoOf = (chapter: string): ChapterInfo => module.chapitres.find((c) => c.id === chapter)!;

  if (verdict && draft) {
    const left = remaining(draft, learner, delaysH, now).filter((chapter) => chapter !== verdict.chapter);
    const onNext = () => {
      if (left.length > 0) void open(draft);
      else {
        void dropDraft(id);
        setSummary(draft.test_id);
      }
    };
    return (
      <div className="qa-lesson" data-screen="test-verdict">
        <WorkBar closeLabel="Fermer le test" value={position(verdict.chapter) / draft.chapters.length} progressLabel="Avancement du test"
          sub={`Test du module · ${module.titre}`} end={<span className="qa-num">chapitre {position(verdict.chapter)} sur {draft.chapters.length}</span>} />
        <div className="qa-stage">
          <Verdict graded={verdict.graded} chapter={infoOf(verdict.chapter)} learner={learner} seuil={verdict.seuil} last={left.length === 0} onNext={onNext} />
        </div>
      </div>
    );
  }

  if (!paper || !usable) {
    const by = paper === null ? null : outdated(paper, learner) ?? (readable ? null : 'contenu');
    const chapter = paper && infoOf(paper.chapter);
    return (
      <Intro module={module} learner={learner} draft={draft && remaining(draft, learner, delaysH, now).length > 0 ? draft : null}
        closed={by && chapter ? { chapter, by } : null} live={answering.current} delaysH={delaysH} now={now}
        onStart={() => {
          const current = draft && remaining(draft, learner, delaysH, new Date()).length > 0 ? { ...draft, paper: null }
            : { test_id: newId(), module: id, chapters: testable(module, learner, delaysH, new Date()).map((c) => c.id), paper: null };
          void open(current);
        }} />
    );
  }
  if (!quiz || quiz.id !== paper.chapter) {
    return <div className="qa-stage pt-20" aria-busy="true"><div className="qa-skeleton h-72" /></div>;
  }

  const info = infoOf(paper.chapter);
  const itemId = paper.items[paper.index]!;
  const elapsed = () => paper.ms + Math.min(Date.now() - since.current, 10 * 60_000);
  const go = (value: Answers | null) => {
    const answers = { ...paper.answers, [itemId]: value };
    const ms = elapsed();
    since.current = Date.now();
    if (paper.index + 1 < paper.items.length) {
      update({ ...draft!, paper: { ...paper, answers, index: paper.index + 1, ms } });
      return;
    }
    const graded = gradePaper(paper.items.map((item) => quiz.questions[item]!), answers, info, learner, new Date());
    const right = graded.filter((g) => g.result.statut === 'correct').length;
    void append(chapterTested({
      test_id: draft!.test_id, module: id, chapitre: paper.chapter, tentative: paper.tentative, questions: graded.map((g) => g.result),
      justes: right, total: graded.length, seuil: quiz.seuil, reussi: right >= needed(graded.length, quiz.seuil), duree_ms: ms,
    }));
    // What it puts in the reviews can be reviewed offline: its files are kept, as for a chapter begun.
    void keepChapters([paper.chapter]);
    setVerdict({ chapter: paper.chapter, graded, seuil: quiz.seuil });
    update({ ...draft!, paper: null });
  };
  const back = () => update({ ...draft!, paper: { ...paper, index: paper.index - 1, ms: elapsed() } });
  const k = position(paper.chapter);
  return (
    <div className="qa-lesson" data-screen="test">
      <WorkBar closeLabel={inMemory ? 'Arrêter ici. Tes réponses sont gardées tant que l\'app reste ouverte' : 'Arrêter ici, tes réponses sont gardées'}
        value={(k - 1 + paper.index / paper.items.length) / draft!.chapters.length}
        progressLabel="Avancement du test" sub={`Chapitre ${k} sur ${draft!.chapters.length} · ${info.titre}`}
        end={(
          <>
            {paper.index > 0 && (
              <button type="button" className="qa-back" onClick={back}><Icon name="arrow-left" size={15} strokeWidth={2} />Précédente</button>
            )}
            <span className="qa-num">{paper.index + 1} / {paper.items.length}</span>
          </>
        )} />
      <div className="qa-stage">
        <PaperQuestion key={itemId} tag="Test du module" question={quiz.questions[itemId]!} initial={paper.answers[itemId] ?? null}
          lastLabel={paper.index + 1 >= paper.items.length ? 'Terminer ce chapitre' : null} onAnswer={(a) => go(a)} onSkip={() => go(null)} />
      </div>
    </div>
  );
}
