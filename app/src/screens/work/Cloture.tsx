// #/cloture — the closing block of the day (synthèse §2.8, bloc « Clôture ») : three questions on the
// notions worked today, without the lesson (a retrieval just before sleep), then what comes first
// tomorrow. The answers are written as exercises (`exercise_answered`, kp of the notion): a right first
// try on a variant never seen counts like any practice question; an error made with « Sûr » brings the
// notion back the next day.

import { useEffect, useMemo, useState } from 'react';
import { Link } from 'wouter';
import type { Manifest, Question } from '../../content/types';
import { ContentError, loadPractice } from '../../content/loader';
import { catalogOf, pickVariant, type NotionMeta } from '../../engine/review/queue';
import { dayKey, nextDay } from '../../engine/time/calendar';
import type { QaEvent } from '../../store/db';
import { append, exerciseAnswered } from '../../store/events';
import { isDue, type LearnerState } from '../../store/learner';
import { toVerify, type Pick, type Work } from '../../store/next';
import { useLearner, useNow } from '../../store/useLearner';
import { useNext } from '../../store/useNext';
import { ActionBar } from '../../ui/ActionBar';
import { DomainChip, domainLabel } from '../../ui/bits';
import { plural, shortTitle } from '../../ui/format';
import { Icon } from '../../ui/icons';
import { useShellFocus } from '../../ui/Shell';
import { WorkBar } from '../../ui/WorkBar';
import { LoadError, useManifest } from '../Today';
import { ReviewableContext, useQuestionRun, type TryInfo } from '../lesson/useQuestionRun';

const COUNT = 3;
const KINDS = new Set(['card_answered', 'exercise_answered', 'review_answered']);

/** The notions answered today (latest first), that have review questions: at most `COUNT`. */
export function todaysNotions(events: readonly QaEvent[], catalog: ReadonlyMap<string, NotionMeta>, now: Date): NotionMeta[] {
  const today = dayKey(now);
  const out: NotionMeta[] = [];
  const sorted = [...events].filter((e) => KINDS.has(e.kind) && dayKey(e.ts) === today).sort((a, b) => (a.ts < b.ts ? 1 : -1));
  for (const event of sorted) {
    const kp = typeof event.payload['kp'] === 'string' ? event.payload['kp'] : null;
    const meta = kp ? catalog.get(kp) : undefined;
    if (!meta || meta.pool.length === 0 || out.some((m) => m.id === meta.id)) continue;
    out.push(meta);
    if (out.length >= COUNT) break;
  }
  return out;
}

function ClosingQuestion({ meta, question, number, total, domains, onDone }: {
  meta: NotionMeta; question: Question; number: number; total: number; domains: Manifest['domains']; onDone: () => void;
}) {
  const onTry = (info: TryInfo) => {
    void append(exerciseAnswered({
      question_id: question.id, raw: info.raw, statut: info.right ? 'correct' : 'incorrect', essai: info.attempt,
      confiance: info.confidence, error_tag: info.errorTag, indices: info.hints, duree_ms: info.elapsed, final: info.final,
      kp: meta.id, jumelle: false,
    }));
  };
  const run = useQuestionRun(question, { card: null, kp: meta.id, confiance: true, closesCard: true, context: 'pratique', onTry });
  return (
    <>
      <article className="qa-card qa-enter" data-kind="cloture" data-notion={meta.id} data-item={question.id}>
        <header className="flex items-center justify-between gap-3 flex-wrap">
          <span className="qa-tag"><Icon name="flag-check" size={16} strokeWidth={2} />Question {number} sur {total}</span>
          <DomainChip domain={meta.domain} label={domainLabel(meta.domain, domains)} />
        </header>
        <p className="qa-hint mt-2">{meta.titre}</p>
        <div className="mt-4">{run.view}</div>
      </article>
      <ActionBar sheet={run.sheet} primary={run.closed ? { label: number < total ? 'Question suivante' : 'Terminer', onClick: onDone, arrow: true } : run.primary} />
    </>
  );
}

/** What « Continuer » will open, in words: the same choice as on « Aujourd'hui » (store/next.ts). */
function nextWords(pick: Pick | null, work: Work | null, now: Date): string {
  if (!pick || pick.mode === 'done' || !pick.entry) {
    const verify = work ? toVerify(work, now) : null;
    return `Aucune leçon rédigée ne t'attend${work?.path ? ' dans ton parcours' : ''}.`
      + (verify ? ` Tu peux vérifier «\u00a0${shortTitle(verify.titre)}\u00a0», mis de côté.` : '');
  }
  const title = `«\u00a0${pick.entry.chapter.titre}\u00a0»`;
  return pick.mode === 'resume' ? `Puis la leçon en cours, là où tu t'es arrêté\u202f: ${title}.` : `Puis le chapitre suivant\u202f: ${title}.`;
}

function Tomorrow({ learner, manifest, now, pick, work }:
  { learner: LearnerState; manifest: Manifest; now: Date; pick: Pick | null; work: Work | null }) {
  const catalog = catalogOf(manifest);
  const tomorrow = nextDay(now);
  const due = [...learner.notions.values()].filter((n) => (catalog.get(n.id)?.pool.length ?? 0) > 0 && isDue(n, tomorrow)).length;
  return (
    <>
      <article className="qa-card qa-enter" data-kind="cloture-demain">
        <span className="qa-tag"><Icon name="flag-check" size={17} strokeWidth={2} />Clôture</span>
        <h2 className="qa-card-hero-title">Demain</h2>
        <ul className="mt-5 flex flex-col gap-1.5 text-[15px]">
          <li>{due > 0 ? `D'abord les révisions${' '}: ${plural(due, 'notion')} à revoir.` : 'Aucune révision prévue pour l\'instant.'}</li>
          <li>{nextWords(pick, work, tomorrow)}</li>
        </ul>
        <p className="qa-hint mt-5">Le sommeil consolide ce que tu viens de rappeler.</p>
      </article>
      <ActionBar primary={{ label: 'Aujourd\'hui', onClick: () => { location.hash = '#/'; }, arrow: true }} />
    </>
  );
}

export function Cloture() {
  const { manifest, error, retry } = useManifest();
  const { events, learner } = useLearner();
  const { pick, work } = useNext(manifest, events, learner);
  const now = useNow();
  const catalog = useMemo(() => (manifest ? catalogOf(manifest) : new Map<string, NotionMeta>()), [manifest]);
  const reviewable = useMemo(() => new Set([...catalog.values()].filter((m) => m.pool.length > 0).map((m) => m.id)), [catalog]);
  const [picked, setPicked] = useState<{ meta: NotionMeta; question: Question }[] | null>(null);
  const [failed, setFailed] = useState<string | null>(null);
  const [attempt, setAttempt] = useState(0);
  const [index, setIndex] = useState(0);
  useShellFocus(picked !== null && picked.length > 0);

  useEffect(() => {
    if (picked !== null || !manifest || !learner || events === undefined) return undefined;
    let alive = true;
    const notions = todaysNotions(events, catalog, now);
    setFailed(null);
    Promise.all(notions.map(async (meta) => {
      const practice = await loadPractice(meta.chapter);
      const id = pickVariant(meta.pool.filter((item) => item in practice.questions), (item) => learner.items.get(item)?.last ?? null, `${dayKey(now)}|cloture|${meta.id}`);
      const question = id ? practice.questions[id] : undefined;
      return question ? { meta, question } : null;
    })).then((list) => {
      if (alive) setPicked(list.filter((x): x is { meta: NotionMeta; question: Question } => x !== null));
    }).catch((e: unknown) => {
      if (alive) setFailed(e instanceof ContentError ? e.message : 'Le contenu ne répond pas. Vérifie ta connexion, puis réessaie.');
    });
    return () => { alive = false; };
    // Chosen once: answering does not change the three questions.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [manifest, learner === undefined, events === undefined, attempt]);

  if (error || failed) return <LoadError message={error ?? failed!} onRetry={() => { retry(); setAttempt((n) => n + 1); }} />;
  if (!manifest || !learner || picked === null) {
    return <div className="qa-page" aria-busy="true"><div className="qa-skeleton h-8 w-40 mt-8" /><div className="qa-skeleton h-72 mt-8" /></div>;
  }
  if (picked.length === 0) {
    return (
      <div className="qa-page">
        <h1 className="qa-h1 mt-2 md:mt-0">Clôture</h1>
        <section className="qa-card mt-6 qa-rise">
          <p className="text-[17px] font-semibold">Aucune notion travaillée aujourd'hui.</p>
          <p className="mt-2">La clôture pose trois questions sur ce que tu as fait dans la journée, sans le cours. Elle sera prête après une leçon, une pratique ou des révisions.</p>
          <Link href="/" className="qa-btn qa-btn-secondary mt-6"><Icon name="arrow-left" size={18} />Aujourd'hui</Link>
        </section>
      </div>
    );
  }
  const done = index >= picked.length;
  const current = picked[index];
  return (
    <div className="qa-lesson" data-screen="cloture">
      <WorkBar closeLabel="Fermer la clôture" value={Math.min(index, picked.length) / picked.length} progressLabel="Avancement de la clôture"
        sub={done ? 'Demain' : 'Clôture · sans le cours'} end={done ? null : <span className="qa-num">{index + 1} / {picked.length}</span>} />
      <div className="qa-stage">
        <ReviewableContext.Provider value={reviewable}>
          {done || !current ? <Tomorrow learner={learner} manifest={manifest} now={now} pick={pick} work={work} /> : (
            <ClosingQuestion key={current.question.id} meta={current.meta} question={current.question} number={index + 1}
              total={picked.length} domains={manifest.domains} onDone={() => setIndex((k) => k + 1)} />
          )}
        </ReviewableContext.Provider>
      </div>
    </div>
  );
}
