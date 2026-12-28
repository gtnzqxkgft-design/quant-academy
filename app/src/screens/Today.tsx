// #/ — Aujourd'hui (synthèse §3.5): the day and the week, the ring of active hours against the weekly
// goal, ONE main action « Continuer », « Réviser » with the reviews due and their estimated time, the
// mission of the current chapter, the day's suggested blocks (template §5.5 scaled to the goal), the
// content ready, then the learning path and the chapters (today/Chapters.tsx). What comes next follows the path
// chosen in Moi (store/next.ts). No identifier on screen. The first opening asks one question: the weekly goal.

import { useEffect, useRef, useState } from 'react';
import { Link } from 'wouter';
import type { ChapterContent, Manifest, ModuleInfo } from '../content/types';
import { findChapter, loadChapter, loadManifest, keepChapters, type ChapterEntry } from '../content/loader';
import { weekday, WEEKDAYS } from '../engine/time/calendar';
import { dayPlan, type BlockKind } from '../engine/time/plan';
import { minutesByWeek, todayByType, weekNumber, weeklyStreak } from '../engine/time/week';
import { chapterShare, type ChapterProgress } from '../store/derive';
import { appendAll, append, changeSettings, chapterResumed, chapterSetAside } from '../store/events';
import { quizOpensAt, understood, type LearnerState } from '../store/learner';
import { passModule, useDrafts } from '../store/moduleTest';
import { keptOffline, nextOf, practiceTarget, readyMinutes, toVerify, type ContinueMode, type Work } from '../store/next';
import { todayQueue } from '../store/review';
import { useLearner, useNow } from '../store/useLearner';
import { useNext } from '../store/useNext';
import { DomainChip, ProgressBar } from '../ui/bits';
import { aboutDuration, hoursText, longDate, plural, shortTitle } from '../ui/format';
import { Html } from '../ui/Html';
import { Icon, type IconName } from '../ui/icons';
import { chapterChoices, Known, useFocusNext, type KnownChoice } from '../ui/Known';
import { PauseOffer } from '../ui/Pause';
import type { Position } from './Lesson';
import { Chapters, moduleChoices, openChapters } from './today/Chapters';
import { LangueBloc, LangueRow, useLangueDuJour, type LangueDuJour } from './langues/LangueBloc';
import { AccountHint, AlreadyHere } from '../account/AccountHint';
import { useLangue } from './langues/donnees';
import { Tiles } from './library/Tiles';
import { WorksRow } from './me/WorksRow';
import { WITH_V1 } from '../version1';

export function LoadError({ message, onRetry }: { message: string; onRetry: () => void }) {
  return (
    <div className="qa-page">
      <div className="qa-card mt-16 text-center">
        <p className="font-semibold">{message}</p>
        <button type="button" className="qa-btn qa-btn-secondary mt-5" onClick={onRetry}>Réessayer</button>
      </div>
    </div>
  );
}

export function useManifest(): { manifest: Manifest | null; error: string | null; retry: () => void } {
  const [manifest, setManifest] = useState<Manifest | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    let alive = true;
    setError(null);
    loadManifest().then((m) => { if (alive) setManifest(m); })
      .catch((e: unknown) => { if (alive) setError(e instanceof Error ? e.message : 'Le contenu ne répond pas.'); });
    return () => { alive = false; };
  }, [attempt]);
  return { manifest, error, retry: () => setAttempt((n) => n + 1) };
}

/** One segment per section, filled with the cards done (the same picture as in the lesson). */
function ChapterMap({ chapter, progress, current }: { chapter: ChapterContent; progress: ChapterProgress | undefined; current: number }) {
  return (
    <div className="qa-segs" aria-hidden="true">
      {chapter.sections.map((section, s) => {
        const n = Math.max(1, section.cards.length);
        const done = section.cards.filter((card) => {
          const record = progress?.cards.get(card.id);
          return record ? record.done || record.skipped : false;
        }).length;
        return (
          <span key={section.id} className="qa-seg" data-current={s === current ? 'true' : undefined} style={{ flexGrow: n, flexBasis: 0 }}>
            <i style={{ width: `${(done / n) * 100}%` }} />
          </span>
        );
      })}
    </div>
  );
}

function Hero({ entry, mode, chapter, progress, position, known, detour }: {
  entry: ChapterEntry; mode: ContinueMode; chapter: ChapterContent | null; progress: Map<string, ChapterProgress>;
  position: Position | undefined; known: KnownChoice[]; detour: { path: string; next: ChapterEntry } | null;
}) {
  const p = progress.get(entry.chapter.id);
  const share = chapterShare(p, entry.chapter.n_cards);
  const resume = mode === 'resume' && position !== undefined;
  // Begun in an older version of its cards: the lesson starts again at its first card, and says why.
  const rewritten = !resume && share === 0 && p?.rewritten === true;
  // Without a saved position (a fresh import), the first section that still has a card to do.
  const open = !resume && chapter && p
    ? chapter.sections.findIndex((section) => section.cards.some((card) => !card.only_if_error
      && !(card.kind === 'mission' ? p.mission !== null : p.cards.get(card.id)?.done || p.cards.get(card.id)?.skipped)))
    : 0;
  const sectionIndex = resume ? position.section : Math.max(0, open);
  const sectionTitle = resume ? position.section_title : chapter?.sections[sectionIndex]?.titre ?? '';
  const sections = resume ? position.sections : chapter?.sections.length ?? 0;
  const left = Math.max(0, Math.round(entry.chapter.duree_min * (1 - share)));
  return (
    <section className="qa-hero qa-rise" aria-label="Continuer" data-hero={entry.chapter.id}>
      <span className="qa-tag"><Icon name="play" size={16} strokeWidth={2} />{rewritten ? 'Chapitre réécrit' : mode === 'resume' || share > 0 ? 'Continuer' : mode === 'next' ? 'Chapitre suivant' : 'Premier chapitre'}</span>
      <h2 className="qa-hero-title mt-3">{entry.chapter.titre}</h2>
      <p className="mt-2"><DomainChip domain={entry.module.domain} label={entry.module.titre} /></p>
      <div className="mt-6">
        {chapter ? <ChapterMap chapter={chapter} progress={p} current={sectionIndex} />
          : <ProgressBar value={share} label="Avancement du chapitre" />}
      </div>
      <div className="mt-3 flex items-baseline justify-between gap-4 text-[15px]">
        <span className="min-w-0 font-medium">{sectionTitle}</span>
        <span className="qa-num flex-none text-ink-2">{Math.round(share * 100)}{' '}%</span>
      </div>
      <p className="qa-hint mt-1">
        {[
          sections > 0 ? `Section ${sectionIndex + 1} sur ${sections}` : null,
          resume && position.index >= 0 ? `carte ${position.index + 1} sur ${position.cards}` : plural(entry.chapter.n_cards, 'carte'),
          share > 0 ? `reste ${aboutDuration(left)}` : aboutDuration(entry.chapter.duree_min),
        ].filter(Boolean).join(' · ')}
      </p>
      {rewritten && (
        <p className="qa-hint mt-2">Ses cartes sont nouvelles depuis ton passage{'\u202f'}: tu repars de la première. Tes notions, tes révisions et tes quiz sont gardés.</p>
      )}
      <Link href={`/lecon/${entry.chapter.id}`} className="qa-btn qa-btn-primary qa-btn-block mt-6" data-action="continuer">
        {share > 0 || resume ? 'Continuer' : 'Commencer'}
        <Icon name="arrow-right" size={18} strokeWidth={2} />
      </Link>
      <Known key={entry.chapter.id} label="Je connais déjà" action="connais-chapitre" className="mt-2" choices={known} />
      {detour && (
        <p className="qa-hint mt-2">
          Ce chapitre est hors du parcours {detour.path}, qui reprend à{' '}
          <Link href={`/lecon/${detour.next.chapter.id}`} className="underline underline-offset-2" data-action="reprendre-parcours">{detour.next.chapter.titre}</Link>.
        </p>
      )}
    </section>
  );
}

/** « Les autres domaines », further down this page: shown and read out, not only scrolled to. */
function showOthers() {
  const title = document.getElementById('qa-others');
  title?.scrollIntoView({ block: 'start' });
  title?.focus({ preventScroll: true });
}

/** Every lesson written is done, understood or set aside: what is left to do, the nearest first. */
function AllDone({ work, due, now }: { work: Work; due: number; now: Date }) {
  const practice = practiceTarget(work, null);
  const verify = toVerify(work, now);
  const aside = [...work.learner.aside.keys()].filter((id) => !understood(work.learner, id) && findChapter(work.manifest, id)).length;
  const arrow = <Icon name="arrow-right" size={18} strokeWidth={2} />;
  const options = [
    ...(due > 0 ? [{ key: 'reviser', label: 'Réviser', href: '/revision' }] : []),
    ...(practice ? [{ key: 'quiz', label: `Quiz\u202f: ${findChapter(work.manifest, practice)!.chapter.titre}`, href: `/quiz/${practice}` }] : []),
    ...(verify ? [{ key: 'verifier', label: `Vérifier «\u00a0${shortTitle(verify.titre)}\u00a0»`, href: `/test/${verify.id}` }] : []),
    work.path ? { key: 'autres', label: 'Voir les autres domaines', href: null } : { key: 'carte', label: 'Voir la carte', href: '/carte' },
  ].slice(0, 2);
  return (
    <section className="qa-hero qa-rise" aria-label="Continuer" data-done="true">
      <span className="qa-tag"><Icon name="flag-check" size={16} strokeWidth={2} />{work.path ? `Parcours ${work.path.titre}` : 'Tout le programme'}</span>
      <h2 className="qa-hero-title mt-3">Aucune leçon rédigée ne t'attend</h2>
      <p className="mt-2">La suite n'est pas encore rédigée.{aside > 0 ? ` ${plural(aside, 'chapitre')} ${aside > 1 ? 'sont mis' : 'est mis'} de côté sans être ${aside > 1 ? 'vérifiés' : 'vérifié'}${'\u202f'}: un test dit ce qui est su et ce qui reste à voir.` : ''}</p>
      {options.map(({ key, label, href }, k) => {
        const look = `qa-btn ${k === 0 ? 'qa-btn-primary mt-6' : 'qa-btn-secondary mt-2'} qa-btn-block`;
        return href
          ? <Link key={key} href={href} className={look} data-action={k === 0 ? 'continuer' : 'ensuite'} data-target={key}>{label}{k === 0 && arrow}</Link>
          : <button key={key} type="button" className={look} data-action={k === 0 ? 'continuer' : 'ensuite'} data-target={key} onClick={showOthers}>{label}</button>;
      })}
    </section>
  );
}

/** The ring of the week: active hours against the goal. */
function WeekRing({ minutes, goalMin }: { minutes: number; goalMin: number }) {
  const size = 76;
  const r = (size - 8) / 2;
  const c = 2 * Math.PI * r;
  const v = goalMin > 0 ? Math.max(0, Math.min(1, minutes / goalMin)) : 0;
  return (
    <span className="qa-weekring" role="img" aria-label={`${hoursText(minutes)} sur ${hoursText(goalMin)} cette semaine`}>
      <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`} aria-hidden="true">
        <circle className="qa-ring-track" cx={size / 2} cy={size / 2} r={r} />
        {v > 0 && <circle className="qa-weekring-fill" cx={size / 2} cy={size / 2} r={r} strokeDasharray={c} strokeDashoffset={c * (1 - v)} />}
      </svg>
      <span className="qa-weekring-pct qa-num" aria-hidden="true">{Math.round(v * 100)}{' '}%</span>
    </span>
  );
}

/** 1.95 -> '2 semaines', 1.6 -> '1,6 semaine' (the plural follows the number shown). */
function weeksText(weeks: number): string {
  const shown = Math.round(weeks * 10) / 10;
  return `${shown.toLocaleString('fr-FR', { maximumFractionDigits: 1 })} semaine${shown >= 2 ? 's' : ''}`;
}

function workDaysLeft(now: Date, repos: number | null): number {
  let n = 0;
  for (let d = weekday(now); d < 7; d += 1) if (d !== repos) n += 1;
  return n;
}

function Week({ learner, now }: { learner: LearnerState; now: Date }) {
  const goal = learner.settings.objectif_h ?? 0;
  const byWeek = minutesByWeek(learner.blocks.values());
  const streak = weeklyStreak(byWeek, learner.settings, learner.first, now);
  const minutes = streak.current.minutes;
  const goalMin = streak.current.goal_min || goal * 60;
  const left = Math.max(0, goalMin - minutes);
  const days = workDaysLeft(now, learner.settings.repos);
  return (
    <section className="qa-week qa-rise" aria-label="Ta semaine">
      <WeekRing minutes={minutes} goalMin={goalMin} />
      <div className="min-w-0">
        <p className="qa-week-hours qa-num">{hoursText(minutes)}<span className="text-ink-2"> / {hoursText(goalMin)}</span></p>
        <p className="qa-hint">
          {streak.current.first ? `Première semaine commencée en cours de route${'\u202f'}: tes ${goal} h sont réduites aux jours qui restent. ` : ''}
          {left > 0
            ? `Heures actives cette semaine. Reste ${hoursText(left)}${days > 0 ? `, soit ${hoursText(left / days)} par jour de travail d'ici dimanche` : ''}.`
            : 'Heures actives cette semaine : objectif atteint.'}
        </p>
        {learner.settings.serie && (
          <p className="qa-hint mt-1">
            {streak.repair
              ? `Série : ${plural(streak.weeks, 'semaine')}. La semaine dernière se rattrape avec ${hoursText(streak.repair.missing_min)} de plus d'ici dimanche.`
              : streak.weeks > 0
                ? `Série : ${plural(streak.weeks, 'semaine')} à 60${' '}% de l'objectif ou plus.`
                : `Série : une semaine compte à partir de ${hoursText(streak.current.threshold_min)} (60${' '}% de l'objectif).`}
          </p>
        )}
      </div>
    </section>
  );
}

const BLOCKS: Record<BlockKind, { title: string; text: string; icon: IconName; types: string[] }> = {
  revisions: { title: 'Révisions', text: 'La file du jour, toutes matières mélangées.', icon: 'review', types: ['revision'] },
  nouveau: { title: 'Nouveau', text: 'La leçon en cours, carte par carte.', icon: 'cards', types: ['lecon', 'lecture'] },
  pratique: { title: 'Pratique', text: 'Exercices du chapitre, puis son quiz.', icon: 'pencil', types: ['pratique', 'quiz'] },
  leger: { title: 'Bloc léger mais actif', text: WITH_V1 ? 'Lab Python ou projet dans l\'ancienne version, ou relecture du cours.' : 'Projet Python sur ton ordinateur, ou relecture du cours.', icon: 'code', types: [] },
  cloture: { title: 'Clôture', text: 'Trois questions de la journée sans regarder le cours, puis ce que tu feras demain.', icon: 'flag-check', types: ['cloture'] },
};

function Blocks({ learner, now, chapterId, practiceId, verify, langue }:
  { learner: LearnerState; now: Date; chapterId: string | null; practiceId: string | null; verify: ModuleInfo | null; langue: LangueDuJour | null }) {
  const goal = learner.settings.objectif_h ?? 0;
  const workDays = learner.settings.repos === null ? 7 : 6;
  const plan = langue ? langue.split.blocs : dayPlan(goal, workDays);      // the language is inside the total, never on top of it
  const today = todayByType(learner.blocks.values(), now);
  const total = plan.reduce((sum, b) => sum + b.minutes, langue?.split.jour ?? 0);
  const href: Partial<Record<BlockKind, string>> = {
    revisions: '/revision',
    nouveau: chapterId ? `/lecon/${chapterId}` : undefined,
    pratique: practiceId ? `/pratique/${practiceId}` : verify ? `/test/${verify.id}` : undefined,
    cloture: '/cloture',
  };
  // No lesson waits: the blocks say so, and « Pratique » checks what was set aside.
  const instead: Partial<Record<BlockKind, string>> = chapterId ? {} : {
    nouveau: 'Aucune leçon rédigée ne t\'attend.',
    pratique: !practiceId && verify ? `Le test de «\u00a0${shortTitle(verify.titre)}\u00a0», mis de côté sans être vérifié.` : undefined,
  };
  return (
    <section className="mt-10" aria-labelledby="qa-blocks">
      <h2 className="qa-h2" id="qa-blocks">Blocs suggérés</h2>
      <p className="qa-hint mt-1 mb-4">
        {hoursText(total)} aujourd'hui pour {goal} h par semaine{langue ? `, ${langue.titre.toLocaleLowerCase('fr')} compris` : ` sur ${workDays} jours`}{' '}; une pause de 5 à 10 min entre deux blocs.
      </p>
      <div className="qa-list">
        {langue && <LangueBloc jour={langue} fait={today.get('langue') ?? 0} />}
        {plan.map((block) => {
          const meta = BLOCKS[block.kind];
          const done = meta.types.reduce((sum, t) => sum + (today.get(t) ?? 0), 0);
          const measured = meta.types.length > 0;
          const content = (
            <>
              <span className="qa-block-icon" aria-hidden="true"><Icon name={meta.icon} size={19} /></span>
              <span className="flex-1 min-w-0">
                <span className="flex items-baseline justify-between gap-3">
                  <span className="qa-row-title">{meta.title}</span>
                  <span className="qa-num qa-hint flex-none">{measured ? `${hoursText(done)} / ${hoursText(block.minutes)}` : hoursText(block.minutes)}</span>
                </span>
                <span className="qa-row-meta block">{instead[block.kind] ?? meta.text}</span>
                {measured && <span className="mt-2 block"><ProgressBar value={block.minutes > 0 ? done / block.minutes : 0} label={`${meta.title} : ${hoursText(done)} sur ${hoursText(block.minutes)}`} /></span>}
              </span>
            </>
          );
          const target = href[block.kind];
          // The light block opens the old version (Python labs and projects), outside this app.
          if (WITH_V1 && block.kind === 'leger') return <a key={block.kind} href="./v1/" className="qa-row qa-block" data-block={block.kind}>{content}</a>;
          return target
            ? <Link key={block.kind} href={target} className="qa-row qa-block" data-block={block.kind}>{content}</Link>
            : <div key={block.kind} className="qa-row qa-block" data-block={block.kind}>{content}</div>;
        })}
      </div>
    </section>
  );
}

function lateText(now: Date, end: string): string | null {
  const [h, m] = end.split(':').map(Number) as [number, number];
  const endMin = h * 60 + m;
  const nowMin = now.getHours() * 60 + now.getMinutes();
  const late = nowMin >= endMin || (endMin >= 18 * 60 && nowMin < 5 * 60);
  if (!late) return null;
  return `Il est ${now.getHours()} h ${String(now.getMinutes()).padStart(2, '0')}, après ta fin de journée (${h} h${m ? ` ${String(m).padStart(2, '0')}` : ''}). Le sommeil consolide ce que tu as appris aujourd'hui${' '}: la suite peut attendre demain.`;
}

const GOALS = [15, 20, 25, 30];

/** First opening: one question, the weekly goal (changed later in Moi, from 10 to 30 h). */
function FirstOpen() {
  const [busy, setBusy] = useState(false);
  return (
    <div className="qa-page qa-first">
      <section className="qa-rise" aria-labelledby="qa-first-q">
        <h1 className="qa-h1" id="qa-first-q">Combien d'heures veux-tu travailler par semaine{' '}?</h1>
        <p className="qa-hint mt-3">Les blocs de chaque jour sont calculés à partir de ce nombre. Tu pourras le changer dans Moi, de 10 à 30 h.</p>
        <div className="qa-goal-grid mt-8">
          {GOALS.map((h) => (
            <button key={h} type="button" className="qa-goal" disabled={busy}
              onClick={() => { setBusy(true); void changeSettings({ objectif_h: h, premier: true }); }}>
              <span className="qa-goal-n qa-num">{h} h</span>
              <span className="qa-hint">{hoursText((h * 60) / 6)} par jour sur 6 jours</span>
            </button>
          ))}
        </div>
        <AlreadyHere />
      </section>
    </div>
  );
}

export function Today() {
  const { manifest, error, retry } = useManifest();
  const { events, learner } = useLearner();
  const now = useNow();
  const { work, pick, progress, position } = useNext(manifest, events, learner);
  const drafts = useDrafts();
  const langue = useLangueDuJour(events, learner, now);
  const langueInfo = useLangue();
  // What was just set aside from the main card: said below it, with one button to take it back.
  const [putAside, setPutAside] = useState<{ ids: string[]; scope: 'chapitre' | 'module'; titre: string } | null>(null);
  const main = useRef<HTMLDivElement>(null);
  const focusNext = useFocusNext(main);
  const chapterId = pick?.entry?.chapter.id ?? '';
  const [chapter, setChapter] = useState<ChapterContent | null>(null);
  useEffect(() => {
    // The chapter the student is about to open: fetch it now (it is also ready when the lesson opens).
    let alive = true;
    setChapter(null);
    if (chapterId) loadChapter(chapterId).then((c) => { if (alive) setChapter(c); }).catch(() => undefined);
    return () => { alive = false; };
  }, [chapterId]);
  // Every chapter begun or proved: its practice and quiz files are fetched while online, so that the service worker
  // keeps them and the reviews of tomorrow work offline (each file once per visit: loader cache).
  const kept = work ? keptOffline(work).join(' ') : '';
  useEffect(() => {
    if (!kept) return undefined;
    const timer = window.setTimeout(() => { void keepChapters(kept.split(' ')); }, 5000);
    return () => window.clearTimeout(timer);
  }, [kept]);

  if (error) return <LoadError message={error} onRetry={retry} />;
  if (!manifest || !learner || !work || events === undefined) {
    return <div className="qa-page" aria-busy="true"><div className="qa-skeleton h-8 w-48 mt-8" /><div className="qa-skeleton h-64 mt-8" /></div>;
  }
  if (learner.settings.objectif_h === null) return <FirstOpen />;

  const queue = todayQueue(manifest, learner, now);
  const readyMin = readyMinutes(work);
  const goalH = learner.settings.objectif_h ?? 0;
  const current = pick?.entry ?? null;
  // In progress outside the path: it stays first, and the way back to the path is one link away.
  const detour = work.path && current && !work.path.modules.includes(current.module.id) ? nextOf(work, null) : null;
  const rest = learner.settings.repos !== null && weekday(now) === learner.settings.repos;
  const late = lateText(now, learner.settings.fin_journee);
  const mission = chapter?.mission ?? null;
  const missionQuestion = mission?.ref ? chapter?.questions[mission.ref] ?? null : null;
  const setAsideNow = (ids: string[], scope: 'chapitre' | 'module', titre: string) => {
    // The main card changes: the focus goes to the same action of the next one, or to what is left to do.
    const gone = scope === 'module' ? `[data-hero^="${current!.module.id}."]` : `[data-hero="${ids[0]}"]`;
    focusNext(`.qa-hero:not(${gone}) [data-action="connais-chapitre"], .qa-hero[data-done] [data-action="continuer"]`);
    setPutAside({ ids, scope, titre });
  };
  const known = (): KnownChoice[] => {
    const { module, chapter: info } = current!;
    const { waiting } = openChapters(work, module);
    return [
      ...chapterChoices(info.id, info.has_quiz, quizOpensAt(learner, info.id, manifest.quiz_delais_h, now), () => {
        void append(chapterSetAside(info.id, 'chapitre'));
        setAsideNow([info.id], 'chapitre', info.titre);
      }),
      ...(waiting.length > 1 ? [{
        title: 'Tout le module', icon: 'layers' as const, action: 'connais-module-entier',
        text: `«\u00a0${shortTitle(module.titre)}\u00a0»\u202f: ${waiting.length < module.chapitres.length ? `les ${waiting.length} chapitres qui restent` : `ses ${waiting.length} chapitres`} d'un coup, avec un test ou sans.`,
        sub: moduleChoices(work, module, drafts?.find((d) => d.module === module.id), now, () => {
          const ids = waiting.map((c) => c.id);
          void passModule(module, ids);
          setAsideNow(ids, 'module', shortTitle(module.titre));
        }),
      }] : []),
    ];
  };
  const missionDone = chapter !== null && !!progress.get(chapter.id)?.mission_return?.done;

  return (
    <div className="qa-ordi">
      <header className="mb-5 md:mb-7">
        <p className="qa-eyebrow">{longDate(now)} · semaine {weekNumber(learner.first, now)}</p>
        <div className="flex flex-wrap items-center justify-between gap-x-3">
          <h1 className="qa-h1">Aujourd'hui</h1>
          <Link href="/cours" className="qa-to-lib" data-action="bibliotheque"><Icon name="library" size={18} />Tous les cours</Link>
        </div>
      </header>

      <div className="qa-deux" data-mele>
        <div className="qa-grande">
          <div style={{ order: 2 }}>
            {rest && langue && <LangueRow jour={langue} className="mb-4" />}
            <div className="mt-6" ref={main}>
              {current ? (
                <Hero entry={current} mode={pick!.mode} chapter={chapter} progress={progress} position={position}
                  detour={detour ? { path: work.path!.titre, next: detour } : null} known={known()} />
              ) : <AllDone work={work} due={queue.entries.length} now={now} />}
              <div role="status">
                {putAside && putAside.ids.every((id) => learner.aside.has(id)) && (
                  <p className="qa-notice-neutral qa-notice-row mt-3">
                    <span className="flex-1">«{'\u00a0'}{putAside.titre}{'\u00a0'}» est mis de côté{'\u202f'}: {putAside.scope === 'module' ? `${putAside.ids.length} chapitres connus, non vérifiés` : 'connu, non vérifié'}.</span>
                    <button type="button" className="qa-btn qa-btn-secondary qa-btn-small" data-action="annuler-passer"
                      onClick={() => {
                        focusNext('.qa-hero[data-hero] [data-action="continuer"]');
                        void appendAll(putAside.ids.map((id) => chapterResumed(id, putAside.scope)));
                        setPutAside(null);
                      }}>Reprendre</button>
                  </p>
                )}
              </div>
            </div>
          </div>
          <div style={{ order: 4 }}>
            {mission && !missionDone && (
              <section className="qa-mission mt-4" aria-label="Mission du chapitre">
                <p className="qa-section-label flex items-center gap-2"><Icon name="sparkle" size={16} />Mission du chapitre</p>
                {missionQuestion?.enonce_html
                  ? <Html html={missionQuestion.enonce_html} className="qa-prose qa-mission-body mt-1" />
                  : mission.body_html && <Html html={mission.body_html} className="qa-prose qa-mission-body mt-1" />}
                <p className="qa-hint mt-2">Tu y réponds au début du chapitre, puis de nouveau une fois les outils vus.</p>
              </section>
            )}
          </div>
          <div style={{ order: 5 }}>
            <section className="mt-9" aria-labelledby="qa-explore" data-explore>
              <h2 className="qa-h2 mb-3" id="qa-explore">Explorer les cours</h2>
              <Tiles manifest={manifest} langue={langueInfo} />
            </section>
          </div>
          <div style={{ order: 8 }}>
            <Chapters work={work} goalH={goalH} drafts={drafts} now={now} />
          </div>
        </div>
        <aside className="qa-cote" aria-label="Ta journée">
          <div style={{ order: 1 }}>
            <Week learner={learner} now={now} />

            {late && <p className="qa-notice-neutral mt-5" role="note"><Icon name="moon" size={18} />{late}</p>}
            {rest && !late && (
              <p className="qa-notice-neutral mt-5" role="note"><Icon name="sun" size={18} />
                {`Aujourd'hui, ${WEEKDAYS[weekday(now)]}, est ton jour de repos\u202f: ${langue ? `seul le ${langue.titre.toLocaleLowerCase('fr')} est proposé` : 'aucun bloc n\'est proposé'}. Les révisions dues restent disponibles.`}
              </p>
            )}
          </div>
          <div style={{ order: 3 }}>
            {!rest && langue && <LangueRow jour={langue} />}
            <Link href="/revision" className="qa-review-row mt-4" data-due={queue.entries.length}>
              <span className="qa-block-icon" aria-hidden="true"><Icon name="review" size={20} /></span>
              <span className="flex-1 min-w-0">
                <span className="qa-row-title block">Réviser</span>
                <span className="qa-row-meta block">
                  {queue.entries.length > 0
                    ? `${plural(queue.entries.length, 'révision')} · environ ${Math.max(1, Math.round(queue.seconds / 60))} min${queue.postponed > 0 ? ` · ${queue.postponed} pour demain` : ''}`
                    : 'Aucune révision due aujourd\'hui'}
                </span>
              </span>
              {queue.entries.length > 0 && <span className="qa-count qa-num" aria-hidden="true">{queue.entries.length}</span>}
              <Icon name="chevron-right" size={18} className="text-ink-2 flex-none" />
            </Link>

            <WorksRow className="mt-3" />

            <AccountHint events={events} />
          </div>
          <div style={{ order: 6 }}>
            {!rest && <Blocks learner={learner} now={now} chapterId={current?.chapter.id ?? null}
              practiceId={practiceTarget(work, current)} verify={current ? null : toVerify(work, now)} langue={langue} />}
          </div>
          <div style={{ order: 7 }}>
            <p className="qa-hint mt-4" data-ready-min={readyMin}>
              Contenu prêt{' '}: {hoursText(readyMin)} de leçons rédigées{work.path ? ' dans ton parcours' : ''} que tu n'as pas encore finies{goalH > 0 ? ` (${weeksText(readyMin / 60 / goalH)} à ${goalH} h)` : ''}.
            </p>

            <PauseOffer />
          </div>
        </aside>
      </div>
    </div>
  );
}
