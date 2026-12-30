// #/carnet — « Le carnet »: every notion missed at a first try, with the answer given, the words of the teacher and three new
// questions; #/carnet/:notion asks them. The rules are in engine/notebook/notebook.ts. The answers are written as exercises, like
// the ones of the closing of the day (screens/work/Cloture.tsx): the notebook changes nothing of the reviews.

import './notebook.css';
import { useEffect, useMemo, useRef, useState } from 'react';
import { Link } from 'wouter';
import type { Manifest, Question } from '../../content/types';
import { ContentError, loadPractice } from '../../content/loader';
import { CONSEILS } from '../../engine/notebook/families';
import { SUITE, carnetOf, questionsOf, type Carnet, type Habitude, type Ligne } from '../../engine/notebook/notebook';
import { catalogOf, type NotionMeta } from '../../engine/review/queue';
import { dayKey } from '../../engine/time/calendar';
import { append, exerciseAnswered } from '../../store/events';
import type { LearnerState } from '../../store/learner';
import { useLearner, useNow } from '../../store/useLearner';
import { ActionBar } from '../../ui/ActionBar';
import { DomainChip, domainLabel } from '../../ui/bits';
import { plural } from '../../ui/format';
import { Icon } from '../../ui/icons';
import { Nuit } from '../../ui/Nuit';
import { useShellFocus } from '../../ui/Shell';
import { WorkBar } from '../../ui/WorkBar';
import { LoadError, useManifest } from '../Today';
import { ReviewableContext, useQuestionRun, type TryInfo } from '../lesson/useQuestionRun';
import { whenText } from '../work/Review';
import { Mistake } from './Mistake';

/** Lines shown at once: a notebook of forty open lines helps no one. */
const PAGE = 6;

/** The notebook, or `null` while the log and the courses are read. */
export function useCarnet(manifest: Manifest | null): { carnet: Carnet | null; learner: LearnerState | undefined } {
  const { events, learner } = useLearner();
  const now = useNow();
  const carnet = useMemo(() => (manifest && events ? carnetOf(events, catalogOf(manifest), now) : null), [manifest, events, now]);
  return { carnet, learner };
}

/** The last first tries of a notion, oldest first: right or wrong. */
function Points({ line }: { line: Ligne }) {
  const last = line.essais.slice(-6);
  const right = last.filter((e) => e.juste).length;
  return (
    <span className="qa-carnet-points" role="img" aria-label={`${right} juste${right > 1 ? 's' : ''} sur tes ${last.length} derniers premiers essais`}>
      {last.map((e, k) => <i key={k} data-juste={e.juste ? 'oui' : 'non'}>{e.juste ? <Icon name="check" size={11} strokeWidth={3} /> : null}</i>)}
    </span>
  );
}

function Entry({ line, learner, now, domains }: { line: Ligne; learner: LearnerState; now: Date; domains: Manifest['domains'] }) {
  const { meta } = line;
  const due = learner.notions.get(meta.id)?.due;
  return (
    <article className="qa-carnet-ligne" data-notion={meta.id} aria-labelledby={`carnet-${meta.id}`}>
      <header>
        <DomainChip domain={meta.domain} label={domainLabel(meta.domain, domains)} />
        <Points line={line} />
      </header>
      <h3 id={`carnet-${meta.id}`}>{meta.titre}</h3>
      <Mistake line={line} />
      <footer>
        {meta.pool.length > 0 && <Link href={`/carnet/${encodeURIComponent(meta.id)}`} className="qa-btn qa-btn-secondary">Trois questions<Icon name="arrow-right" size={18} /></Link>}
        <span className="qa-hint">
          {line.suite >= SUITE ? 'Juste depuis. Encore une fois un autre jour, et la ligne se ferme.'
            : due && meta.pool.length > 0 ? `En révision ${whenText(new Date(due), now)}` : ''}
        </span>
      </footer>
    </article>
  );
}

/** What comes back from one notion to another: at most three, with one gesture each. */
function Habits({ habits }: { habits: Habitude[] }) {
  const shown = habits.filter((h) => h.famille in CONSEILS).slice(0, 3);
  if (shown.length === 0) return null;
  return (
    <section className="qa-carnet-habitudes" aria-labelledby="carnet-revient">
      <h2 id="carnet-revient">Ce qui revient d'un cours à l'autre</h2>
      <ul>
        {shown.map((h) => (
          <li key={h.famille}>
            <b>{CONSEILS[h.famille]!.titre}</b>
            <span className="qa-hint">{plural(h.fois, 'erreur')} en trente jours, dans {plural(h.notions, 'notion')}</span>
            <p>{CONSEILS[h.famille]!.geste}</p>
          </li>
        ))}
      </ul>
    </section>
  );
}

const DAY = new Intl.DateTimeFormat('fr-FR', { day: 'numeric', month: 'short' });

function Closed({ lines }: { lines: Ligne[] }) {
  if (lines.length === 0) return null;
  return (
    <details className="qa-carnet-fermees">
      <summary><span>{plural(lines.length, 'erreur corrigée', 'erreurs corrigées')}</span><Icon name="chevron-down" size={18} /></summary>
      <ul>
        {lines.slice(0, 40).map((l) => (
          <li key={l.meta.id}>
            <span>{l.meta.titre}<small>Fausse le {DAY.format(new Date(l.essais.filter((e) => !e.juste).at(-1)!.ts))}, juste le {DAY.format(new Date(l.essais.at(-1)!.ts))}</small></span>
            <Points line={l} />
          </li>
        ))}
      </ul>
    </details>
  );
}

const Loading = () => <div className="qa-page" aria-busy="true"><div className="qa-skeleton h-8 w-40 mt-8" /><div className="qa-skeleton h-72 mt-8" /></div>;

export function Notebook() {
  const { manifest, error, retry } = useManifest();
  const { carnet, learner } = useCarnet(manifest);
  const now = useNow();
  const [shown, setShown] = useState(PAGE);
  if (error) return <LoadError message={error} onRetry={retry} />;
  if (!manifest || !carnet || !learner) return <Loading />;
  const { ouvertes, corrigees, habitudes } = carnet;
  const first = ouvertes.find((l) => l.meta.pool.length > 0);
  return (
    <div className="qa-page qa-carnet">
      <h1 className="qa-h1 mt-2 md:mt-0">Carnet</h1>
      <Nuit className="qa-carnet-tete mt-5 qa-rise">
        <h2 className="qa-nuit-titre">
          {ouvertes.length > 0 ? `${plural(ouvertes.length, 'erreur')} à corriger` : corrigees.length > 0 ? 'Tout est corrigé.' : 'Pas encore d\'erreur notée.'}
        </h2>
        <p className="qa-nuit-texte mt-3" style={{ maxWidth: '32em' }}>
          {ouvertes.length > 0
            ? 'Chaque question ratée du premier coup est gardée ici, avec ta réponse. Elle se ferme quand tu réussis deux fois de suite, dont une un autre jour.'
            : 'Quand tu rates une question du premier coup, elle arrive ici avec ta réponse, l\'explication et trois nouvelles questions.'}
        </p>
        {first && <Link href={`/carnet/${encodeURIComponent(first.meta.id)}`} className="qa-btn qa-btn-primary mt-5">Corriger la première<Icon name="arrow-right" size={18} /></Link>}
      </Nuit>
      <div className="qa-carnet-corps">
        <div className="qa-carnet-liste">
          {ouvertes.slice(0, shown).map((line) => <Entry key={line.meta.id} line={line} learner={learner} now={now} domains={manifest.domains} />)}
          {ouvertes.length > shown && (
            <button type="button" className="qa-btn qa-btn-secondary" onClick={() => setShown((k) => k + 2 * PAGE)}>
              Voir {plural(Math.min(2 * PAGE, ouvertes.length - shown), 'autre erreur', 'autres erreurs')}
            </button>
          )}
        </div>
        {(habitudes.length > 0 || corrigees.length > 0) && <aside><Habits habits={habitudes} /><Closed lines={corrigees} /></aside>}
      </div>
    </div>
  );
}

// ---- three questions on one line -----------------------------------------------------------------------------

function Asked({ meta, question, number, total, domains, onDone }: {
  meta: NotionMeta; question: Question; number: number; total: number; domains: Manifest['domains']; onDone: (first: boolean) => void;
}) {
  const first = useRef(false);
  const onTry = (info: TryInfo) => {
    if (info.attempt === 1) first.current = info.right && info.hints === 0;
    void append(exerciseAnswered({
      question_id: question.id, raw: info.raw, statut: info.right ? 'correct' : 'incorrect', essai: info.attempt,
      confiance: info.confidence, error_tag: info.errorTag, indices: info.hints, duree_ms: info.elapsed, final: info.final,
      kp: meta.id, jumelle: false,
    }));
  };
  const run = useQuestionRun(question, { card: null, kp: meta.id, confiance: true, closesCard: true, context: 'pratique', onTry, hintButton: true });
  return (
    <>
      <article className="qa-card qa-enter" data-kind="carnet" data-notion={meta.id} data-item={question.id}>
        <header className="flex items-center justify-between gap-3 flex-wrap">
          <span className="qa-tag"><Icon name="rewind" size={16} strokeWidth={2} />Question {number} sur {total}</span>
          <DomainChip domain={meta.domain} label={domainLabel(meta.domain, domains)} />
        </header>
        <p className="qa-hint mt-2">{meta.titre}</p>
        <div className="mt-4">{run.view}</div>
      </article>
      <ActionBar sheet={run.sheet} secondary={run.secondary}
        primary={run.closed ? { label: number < total ? 'Question suivante' : 'Terminer', onClick: () => onDone(first.current), arrow: true } : run.primary} />
    </>
  );
}

/** Before and after, with the answers themselves: the tries kept when the session opened, and the ones just made. */
function Outcome({ before, results, closed, due, now }: { before: Ligne; results: boolean[]; closed: boolean; due: string | undefined; now: Date }) {
  const right = results.filter(Boolean).length;
  const earlier = before.essais.slice(-6);
  const dots = (list: boolean[]) => (
    <span className="qa-carnet-points" aria-hidden="true">{list.map((ok, k) => <i key={k} data-juste={ok ? 'oui' : 'non'}>{ok ? <Icon name="check" size={11} strokeWidth={3} /> : null}</i>)}</span>
  );
  return (
    <>
      <article className="qa-card qa-enter" data-kind="carnet-bilan">
        <span className="qa-tag"><Icon name="flag-check" size={17} strokeWidth={2} />Carnet</span>
        <h2 className="qa-card-hero-title">{closed ? 'Erreur corrigée' : `${right} sur ${results.length} du premier coup`}</h2>
        <p className="qa-hint mt-2">{before.meta.titre}</p>
        <dl className="qa-carnet-avant">
          <div><dt>Avant</dt><dd>{dots(earlier.map((e) => e.juste))}{earlier.filter((e) => e.juste).length} sur {earlier.length}</dd></div>
          <div><dt>Aujourd'hui</dt><dd>{dots(results)}{right} sur {results.length}</dd></div>
        </dl>
        <p className="mt-5">
          {closed ? 'Tu as réussi plusieurs fois de suite, à des jours différents. La ligne passe dans les erreurs corrigées.'
            : right === results.length ? 'C\'est juste aujourd\'hui, juste après la correction. Réussis encore un autre jour, et la ligne se ferme.'
              : 'La ligne reste ouverte. Les questions suivantes auront d\'autres valeurs.'}
          {due && !closed ? ` Prochaine révision\u202f: ${whenText(new Date(due), now)}.` : ''}
        </p>
      </article>
      <ActionBar primary={{ label: 'Retour au carnet', onClick: () => { location.hash = '#/carnet'; }, arrow: true }} />
    </>
  );
}

export function NotebookLine({ id }: { id: string }) {
  const { manifest, error, retry } = useManifest();
  const { carnet, learner } = useCarnet(manifest);
  const now = useNow();
  const [session, setSession] = useState<{ line: Ligne; questions: Question[] } | null>(null);
  const [failed, setFailed] = useState<string | null>(null);
  const [attempt, setAttempt] = useState(0);
  const [results, setResults] = useState<boolean[]>([]);
  const ready = carnet !== null && learner !== undefined;
  const line = carnet ? [...carnet.ouvertes, ...carnet.corrigees].find((l) => l.meta.id === id) : undefined;
  useShellFocus(session !== null);

  useEffect(() => {
    if (session !== null || !line || !learner) return undefined;
    let alive = true;
    setFailed(null);
    loadPractice(line.meta.chapter).then((practice) => {
      if (!alive) return;
      const ids = questionsOf(line, (item) => item in practice.questions, (item) => learner.items.get(item)?.last ?? null, `${dayKey(now)}|carnet|${id}`);
      setSession({ line, questions: ids.map((item) => practice.questions[item]!) });
    }).catch((e: unknown) => {
      if (alive) setFailed(e instanceof ContentError ? e.message : 'Le contenu ne répond pas. Vérifie ta connexion, puis réessaie.');
    });
    return () => { alive = false; };
    // Chosen once: answering does not change the three questions.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [ready, attempt]);

  const reviewable = useMemo(() => new Set(line && line.meta.pool.length > 0 ? [id] : []), [line === undefined, id]); // eslint-disable-line react-hooks/exhaustive-deps
  if (error || failed) return <LoadError message={error ?? failed!} onRetry={() => { retry(); setAttempt((n) => n + 1); }} />;
  if (!manifest || !ready || (line && session === null)) return <Loading />;
  if (!line || !session || session.questions.length === 0) {
    return (
      <div className="qa-page">
        <h1 className="qa-h1 mt-2 md:mt-0">Carnet</h1>
        <section className="qa-card mt-5"><p>Rien à corriger ici pour le moment.</p>
          <Link href="/carnet" className="qa-btn qa-btn-secondary mt-5"><Icon name="arrow-left" size={18} />Carnet</Link>
        </section>
      </div>
    );
  }
  const total = session.questions.length;
  const index = results.length;
  const question = session.questions[index];
  return (
    <div className="qa-lesson" data-screen="carnet">
      <WorkBar closeHref="/carnet" closeLabel="Revenir au carnet" value={index / total} progressLabel="Avancement des questions"
        sub={question ? 'Carnet' : 'Bilan'} end={question ? <span className="qa-num">{index + 1} / {total}</span> : null} />
      <div className="qa-stage">
        <ReviewableContext.Provider value={reviewable}>
          {question ? (
            <Asked key={question.id} meta={session.line.meta} question={question} number={index + 1} total={total} domains={manifest.domains}
              onDone={(first) => setResults((list) => [...list, first])} />
          ) : (
            <Outcome before={session.line} results={results} closed={line.etat === 'corrigee' && session.line.etat === 'ouverte'} due={learner.notions.get(id)?.due} now={now} />
          )}
        </ReviewableContext.Provider>
      </div>
    </div>
  );
}
