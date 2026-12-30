// #/revision — the day's review queue (synthèse §2.6, V2.md §5). One element per notion, the variant
// least recently seen, confidence asked before checking, graded hints on demand, the solution after two
// wrong tries; the FSRS rating is automatic (engine/review/rating.ts) and written in review_answered.
// The queue is fixed when the screen opens: what is answered leaves it, nothing comes back the same day.
// A summary closes the queue.

import { useEffect, useMemo, useRef, useState } from 'react';
import { Link } from 'wouter';
import type { DomainInfo, Manifest, Question } from '../../content/types';
import { ContentError, loadPractice } from '../../content/loader';
import { gradeOf, type Grade } from '../../engine/review/rating';
import { catalogOf, pickVariant, type NotionMeta, type QueueEntry } from '../../engine/review/queue';
import { review as fsrsReview } from '../../engine/review/scheduler';
import { dayKey, daysBetween, nextDay } from '../../engine/time/calendar';
import { append, reviewAnswered } from '../../store/events';
import { isDue, type LearnerState } from '../../store/learner';
import { todayQueue } from '../../store/review';
import { useLearner, useNow } from '../../store/useLearner';
import { ActionBar } from '../../ui/ActionBar';
import { DomainChip, domainLabel } from '../../ui/bits';
import { hoursText, plural } from '../../ui/format';
import { Nuit } from '../../ui/Nuit';
import { Icon } from '../../ui/icons';
import { PauseOffer } from '../../ui/Pause';
import { useShellFocus } from '../../ui/Shell';
import { WorkBar } from '../../ui/WorkBar';
import { LoadError, useManifest } from '../Today';
import { ReviewableContext, useQuestionRun, type TryInfo } from '../lesson/useQuestionRun';

interface Result {
  kp: string;
  domain: NotionMeta['domain'];
  first: boolean;             // right at the first try, without hint
  grade: Grade;
  ms: number;
}

interface Session {
  entries: QueueEntry[];
  postponed: number;
  started: number;
}

const DAY_NAMES = new Intl.DateTimeFormat('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' });

/** 'demain', 'dans 3 jours (samedi 19 décembre)'. */
export function whenText(due: Date, now: Date): string {
  const days = daysBetween(now, due);
  if (days <= 0) return 'aujourd\'hui';
  if (days === 1) return 'demain';
  return `dans ${days} jours (${DAY_NAMES.format(due)})`;
}

function ReviewItem({ entry, meta, question, learner, domains, onDone }: {
  entry: QueueEntry; meta: NotionMeta; question: Question; learner: LearnerState; domains: readonly DomainInfo[];
  onDone: (result: Result) => void;
}) {
  const shownAt = useRef(Date.now());
  const [closed, setClosed] = useState<{ grade: Grade; due: Date; first: boolean } | null>(null);
  const wrong = useRef<{ raw: TryInfo['raw']; tag: string | null } | null>(null);
  const onTry = (info: TryInfo) => {
    if (!info.right && wrong.current === null) wrong.current = { raw: info.raw, tag: info.errorTag };
    if (!info.final) return;
    const outcome = { correct: info.right, tries: info.attempt, hints: info.hints, solution: info.solution, confidence: info.confidence };
    const grade = gradeOf(outcome);
    const now = new Date();
    const notion = learner.notions.get(entry.kp);
    const card = fsrsReview(notion?.card ?? null, new Date(notion?.seen ?? now.toISOString()), now, grade);
    const ms = Date.now() - shownAt.current;
    void append(reviewAnswered({
      kp: entry.kp, question_id: question.id, raw: info.raw, statut: info.right ? 'correct' : 'incorrect', essais: info.attempt,
      confiance: info.confidence, indices: info.hints, solution: info.solution, note: grade, duree_ms: ms,
      ...(wrong.current ? { faux: wrong.current.raw, error_tag: wrong.current.tag } : {}),
    }));
    // An error made with « Sûr » (at any try) brings the notion back the next day, in the reviews too (V2.md §5).
    const tomorrow = nextDay(now);
    const sureError = info.confidence === 'sur' && (!info.right || info.attempt > 1);
    const due = sureError && card.due > tomorrow ? tomorrow : card.due;
    setClosed({ grade, due, first: info.right && info.attempt === 1 && info.hints === 0 });
  };
  const run = useQuestionRun(question, {
    card: null, kp: entry.kp, confiance: true, closesCard: true, context: 'revision', onTry, hintButton: true,
  });
  const finish = () => {
    if (!closed) return;
    onDone({ kp: entry.kp, domain: meta.domain, first: closed.first, grade: closed.grade, ms: Date.now() - shownAt.current });
  };
  return (
    <>
      <article className="qa-card qa-enter" data-kind="revision" data-notion={entry.kp} data-item={question.id}>
        <header className="flex items-center justify-between gap-3 flex-wrap">
          <span className="qa-tag"><Icon name="review" size={16} strokeWidth={2} />Révision</span>
          <DomainChip domain={meta.domain} label={domainLabel(meta.domain, domains)} />
        </header>
        <p className="qa-hint mt-2">{meta.titre}</p>
        <div className="mt-4">{run.view}</div>
        {closed && (
          <p className="qa-hint mt-5 flex items-center gap-2"><Icon name="review" size={16} />
            Prochaine révision de cette notion{' '}: {whenText(closed.due, new Date())}.
          </p>
        )}
      </article>
      <ActionBar sheet={run.sheet} secondary={run.secondary}
        primary={closed ? { label: 'Continuer', onClick: finish, arrow: true } : run.primary} />
    </>
  );
}

/** Under the card, on a tablet or a computer: one mark per question of the day, and what is left by subject. */
function Pile({ entries, results, index, catalog, domains }: {
  entries: readonly QueueEntry[]; results: readonly Result[]; index: number; catalog: Map<string, NotionMeta>; domains: readonly DomainInfo[];
}) {
  const answered = new Map(results.map((r) => [r.kp, r.first]));
  const left = new Map<NotionMeta['domain'], number>();
  for (const e of entries.slice(index)) {
    const domain = catalog.get(e.kp)?.domain;
    if (domain) left.set(domain, (left.get(domain) ?? 0) + 1);
  }
  const first = results.filter((r) => r.first).length;
  return (
    <aside className="qa-restant" aria-label="Les révisions du jour">
      <ol className="qa-restant-points" aria-hidden="true">
        {entries.map((e, k) => (
          <li key={e.kp} data-etat={k === index ? 'ici' : k > index ? 'reste' : answered.get(e.kp) ? 'juste' : answered.has(e.kp) ? 'revoir' : 'passe'} />
        ))}
      </ol>
      <p className="qa-restant-texte">
        {results.length > 0 && <><strong>{first} sur {results.length}</strong> du premier coup. </>}
        Il reste {[...left].sort((a, b) => b[1] - a[1]).map(([domain, n], k, all) => (
          <span key={domain}>{k === 0 ? '' : k === all.length - 1 ? ' et ' : ', '}<strong>{n}</strong> en {domainLabel(domain, domains).toLowerCase()}</span>
        ))}.
      </p>
    </aside>
  );
}

/** Loads the question of an entry (the chapter's practice file) and picks its variant. `missing`: the
 * question no longer exists (content changed since the queue was built); `failed`: the file could not be
 * fetched (offline and never opened on this device), shown with « Réessayer », never skipped. */
function useEntryQuestion(entry: QueueEntry | undefined, catalog: Map<string, NotionMeta>, learner: LearnerState | undefined,
  day: string, next: QueueEntry | undefined, attempt: number): { question: Question | null; missing: boolean; failed: string | null } {
  const [state, setState] = useState<{ key: string; question: Question | null; missing: boolean; failed: string | null }>(
    { key: '', question: null, missing: false, failed: null });
  const key = entry ? `${entry.kp}|${day}|${attempt}` : '';
  useEffect(() => {
    if (!entry || !learner) return;
    let alive = true;
    const meta = catalog.get(entry.kp);
    loadPractice(entry.chapter).then((practice) => {
      if (!alive) return;
      // An older version of the file (the new one has not arrived yet) may lack some of the questions: one of those it has.
      const itemId = meta ? pickVariant(meta.pool.filter((id) => id in practice.questions), (id) => learner.items.get(id)?.last ?? null, `${day}|${entry.kp}`) : null;
      const question = itemId ? practice.questions[itemId] ?? null : null;
      setState({ key, question, missing: question === null, failed: null });
    }).catch((e: unknown) => {
      if (!alive) return;
      if (e instanceof ContentError && e.network) setState({ key, question: null, missing: false, failed: e.message });
      else setState({ key, question: null, missing: true, failed: null });
    });
    if (next) void loadPractice(next.chapter).catch(() => undefined);
    return () => { alive = false; };
    // The variant is chosen once per entry: the learner's later events do not change it.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [key]);
  return state.key === key ? { question: state.question, missing: state.missing, failed: state.failed }
    : { question: null, missing: false, failed: null };
}

function Summary({ results, session, learner, manifest, now }:
  { results: Result[]; session: Session; learner: LearnerState | undefined; manifest: Manifest; now: Date }) {
  const first = results.filter((r) => r.first).length;
  const again = results.filter((r) => r.grade === 'again').length;
  const activeMs = results.reduce((sum, r) => sum + Math.min(r.ms, 10 * 60_000), 0);
  const byDomain = new Map<string, number>();
  for (const r of results) byDomain.set(r.domain, (byDomain.get(r.domain) ?? 0) + 1);
  const tomorrow = nextDay(now);
  const dueTomorrow = learner
    ? [...learner.notions.values()].filter((n) => catalogOf(manifest).get(n.id)?.pool.length && isDue(n, tomorrow)).length
    : 0;
  return (
    <>
      <article className="qa-card qa-enter" data-kind="bilan-revision">
        <span className="qa-tag"><Icon name="flag-check" size={17} strokeWidth={2} />Révisions terminées</span>
        <h2 className="qa-card-hero-title">{plural(results.length, 'notion')} {results.length > 1 ? 'revues' : 'revue'}</h2>
        <div className="mt-5">
          <div className="qa-stat">
            <span className="qa-stat-n">{first}<span className="text-ink-2"> / {results.length}</span></span>
            <span className="qa-stat-l">{first > 1 ? 'justes du premier coup' : 'juste du premier coup'}</span>
          </div>
          <div className="qa-dots" role="img" aria-label={`${first} sur ${results.length} du premier coup`}>
            {results.map((r, k) => <span key={k} className="qa-dot" data-first={r.first ? 'true' : 'false'} />)}
          </div>
        </div>
        <p className="mt-5 flex flex-wrap gap-2">
          {[...byDomain.entries()].map(([domain, n]) => (
            <DomainChip key={domain} domain={domain as NotionMeta['domain']} label={`${domainLabel(domain as NotionMeta['domain'], manifest.domains)} · ${n}`} />
          ))}
        </p>
        <ul className="mt-5 flex flex-col gap-1.5 text-[15px]">
          <li>Temps de réponse{' '}: {hoursText(activeMs / 60_000) === '0 min' ? 'moins d\'une minute' : hoursText(activeMs / 60_000)}.</li>
          {again > 0 && <li>{again > 1 ? `${again} notions reviennent demain` : 'Une notion revient demain'} (réponse fausse, aidée par la solution ou donnée au hasard).</li>}
          {session.postponed > 0 && <li>{plural(session.postponed, 'révision reportée', 'révisions reportées')} à demain{' '}: la file du jour s'arrête à 30 éléments ou 25 minutes.</li>}
          <li>Demain{' '}: {dueTomorrow > 0 ? plural(dueTomorrow, 'notion') + ' à revoir.' : 'aucune notion prévue pour l\'instant.'}</li>
        </ul>
        <PauseOffer />
      </article>
      <ActionBar primary={{ label: 'Retour à Aujourd\'hui', onClick: () => { location.hash = '#/'; }, arrow: true }} />
    </>
  );
}

const SHORT_DAY = new Intl.DateTimeFormat('fr', { weekday: 'short' });
const LONG_DAY = new Intl.DateTimeFormat('fr', { weekday: 'long' });

function Empty({ learner, manifest, now }: { learner: LearnerState; manifest: Manifest; now: Date }) {
  const catalog = catalogOf(manifest);
  const upcoming = [...learner.notions.values()]
    .filter((n) => (catalog.get(n.id)?.pool.length ?? 0) > 0)
    .map((n) => new Date(n.due))
    .sort((a, b) => a.getTime() - b.getTime());
  const next = upcoming[0];
  const sameDay = next ? upcoming.filter((d) => dayKey(d) === dayKey(next)).length : 0;
  const week = Array.from({ length: 7 }, (_, k) => {
    const day = new Date(now.getFullYear(), now.getMonth(), now.getDate() + k + 1, 12);
    return { day, count: upcoming.filter((d) => dayKey(d) === dayKey(day)).length };
  });
  return (
    <div className="qa-page">
      <h1 className="qa-h1 mt-2 md:mt-0">Réviser</h1>
      <Nuit className="qa-rest mt-5 qa-rise">
        <h2 className="qa-nuit-titre">{next ? 'Rien à réviser aujourd\'hui.' : 'Pas encore de révision.'}</h2>
        <p className="qa-nuit-texte mt-3" style={{ maxWidth: '34em' }}>
          {next
            ? <>Prochaine révision{'\u202f'}: {whenText(next, now)}, {plural(sameDay, 'notion')}.</>
            : 'Chaque notion vue dans une leçon arrive ici le lendemain, puis revient à des intervalles calculés sur tes réponses, toutes matières mélangées.'}
        </p>
        {next && (
          <ol className="qa-semaine-ciel mt-5" aria-label="Notions à revoir, les sept prochains jours">
            {week.map(({ day, count }) => (
              <li key={dayKey(day)} data-vide={count === 0 ? 'true' : undefined}>
                <span className="qa-num" aria-hidden="true">{count || ''}</span>
                <svg viewBox="-12 -12 24 24" aria-hidden="true"><path d="M0-10L2.6-2.6 10 0 2.6 2.6 0 10-2.6 2.6-10 0-2.6-2.6z" transform={`scale(${count === 0 ? 0.3 : Math.min(1.1, 0.6 + count / 20)})`} /></svg>
                <span aria-hidden="true">{SHORT_DAY.format(day)}</span>
                <span className="sr-only">{LONG_DAY.format(day)}{'\u202f'}: {plural(count, 'notion')}</span>
              </li>
            ))}
          </ol>
        )}
        <Link href="/" className="qa-btn qa-btn-secondary mt-5"><Icon name="arrow-left" size={18} />Aujourd'hui</Link>
      </Nuit>
      <Link href="/carnet" className="qa-review-row mt-3" data-action="carnet">
        <span className="flex-1 min-w-0">
          <span className="qa-row-title block">Carnet</span>
          <span className="qa-row-meta block">Tes erreurs gardées, expliquées et reposées</span>
        </span>
        <Icon name="chevron-right" size={20} className="text-ink-2 flex-none" />
      </Link>
    </div>
  );
}

export function Review() {
  const { manifest, error, retry } = useManifest();
  const { learner } = useLearner();
  const now = useNow();
  const [session, setSession] = useState<Session | null>(null);
  const [index, setIndex] = useState(0);
  const [results, setResults] = useState<Result[]>([]);
  const [attempt, setAttempt] = useState(0);
  const day = dayKey(now);
  const catalog = useMemo(() => (manifest ? catalogOf(manifest) : new Map<string, NotionMeta>()), [manifest]);
  const reviewable = useMemo(() => new Set([...catalog.values()].filter((m) => m.pool.length > 0).map((m) => m.id)), [catalog]);

  useEffect(() => {
    if (session || !manifest || !learner) return;
    const queue = todayQueue(manifest, learner, now);
    setSession({ entries: queue.entries, postponed: queue.postponed, started: Date.now() });
  }, [session, manifest, learner, now]);

  const entries = session?.entries ?? [];
  const entry = entries[index];
  const { question, missing, failed } = useEntryQuestion(entry, catalog, learner, day, entries[index + 1], attempt);
  const running = session !== null && index < entries.length;
  useShellFocus(running && entries.length > 0);

  // A notion whose question cannot be loaded is skipped (content changed since the queue was built).
  useEffect(() => {
    if (missing) setIndex((k) => k + 1);
  }, [missing]);

  if (error) return <LoadError message={error} onRetry={retry} />;
  if (!manifest || !learner || !session) {
    return <div className="qa-page" aria-busy="true"><div className="qa-skeleton h-8 w-40 mt-8" /><div className="qa-skeleton h-72 mt-8" /></div>;
  }
  if (entries.length === 0) return <Empty learner={learner} manifest={manifest} now={now} />;

  const done = index >= entries.length;
  const meta = entry ? catalog.get(entry.kp) : undefined;
  return (
    <div className="qa-lesson" data-screen="revision" data-pile={!done && entries.length - index > 1 ? 'oui' : undefined}>
      <WorkBar closeLabel="Arrêter les révisions" value={Math.min(index, entries.length) / entries.length} progressLabel="Avancement des révisions"
        sub={done ? 'Bilan' : 'Révisions du jour'} end={done ? null : <span className="qa-num">{index + 1} / {entries.length}</span>} />
      <div className="qa-stage">
        <ReviewableContext.Provider value={reviewable}>
          {done ? (
            <Summary results={results} session={session} learner={learner} manifest={manifest} now={now} />
          ) : failed ? (
            <div className="qa-card qa-enter text-center" data-kind="revision-indisponible">
              <p className="font-semibold">{failed}</p>
              <p className="qa-hint mt-2">{plural(entries.length - index, 'révision')} en attente{' '}: rien n'est perdu.</p>
              <button type="button" className="qa-btn qa-btn-secondary mt-5" onClick={() => setAttempt((n) => n + 1)}>Réessayer</button>
            </div>
          ) : entry && meta && question ? (
            <>
              <ReviewItem key={`${index}-${entry.kp}`} entry={entry} meta={meta} question={question} learner={learner}
                domains={manifest.domains} onDone={(result) => { setResults((list) => [...list, result]); setIndex((k) => k + 1); }} />
              <Pile entries={entries} results={results} index={index} catalog={catalog} domains={manifest.domains} />
            </>
          ) : (
            <div className="qa-skeleton h-72 mt-4" aria-busy="true" />
          )}
        </ReviewableContext.Provider>
      </div>
    </div>
  );
}
