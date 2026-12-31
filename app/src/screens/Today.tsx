// #/ — Aujourd'hui, in four parts: the band with the chapter as a line of steps and ONE main action, two gestures
// (Réviser, Chinois), the subjects, the week. The path, its chapters and the blocks of the day are in « Mon parcours »
// (library/Parcours.tsx). No identifier on screen. The first opening asks one question: the weekly goal.

import { useEffect, useMemo, useRef, useState, type ReactNode } from 'react';
import { Link } from 'wouter';
import type { ChapterContent, Manifest } from '../content/types';
import { findChapter, loadChapter, loadManifest, keepChapters, type ChapterEntry } from '../content/loader';
import { carnetOf } from '../engine/notebook/notebook';
import { pathStatus } from '../engine/path';
import { catalogOf } from '../engine/review/queue';
import { addDays, dayKey, daysBetween, startOfWeek, weekday, WEEKDAYS } from '../engine/time/calendar';
import { minutesByDay, minutesByWeek, weeklyStreak } from '../engine/time/week';
import { chapterShare, type ChapterProgress } from '../store/derive';
import type { QaEvent } from '../store/db';
import { appendAll, append, chapterResumed, chapterSetAside } from '../store/events';
import { quizOpensAt, understood, type LearnerState } from '../store/learner';
import { passModule, useDrafts } from '../store/moduleTest';
import { keptOffline, leftOf, nextOf, practiceTarget, toVerify, type ContinueMode, type Work } from '../store/next';
import { todayQueue } from '../store/review';
import { useLearner, useNow } from '../store/useLearner';
import { recentWins, type Win } from '../store/wins';
import { useNext } from '../store/useNext';
import { aboutDuration, daysAgo, hoursText, longDate, plural, shortTitle } from '../ui/format';
import { ProgressBar } from '../ui/bits';
import { Icon } from '../ui/icons';
import { chapterChoices, Known, useFocusNext, type KnownChoice } from '../ui/Known';
import { Etapes, Nuit, type Point } from '../ui/Nuit';
import { dessinDe } from '../ui/Dessin';
import { PauseOffer } from '../ui/Pause';
import '../ui/accueil.css';
import type { Position } from './Lesson';
import { pointsOf, seen } from './lesson/points';
import { moduleChoices, openChapters } from './today/Chapters';
import { FirstOpen } from './today/Premiere';
import { LangueGeste, useLangueDuJour } from './langues/LangueBloc';
import { AccountHint } from '../account/AccountHint';
import { useLangue } from './langues/donnees';
import { Tiles } from './library/Tiles';
import { WorksRow } from './me/WorksRow';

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

/** The date, and the time of the day against its goal (on the day off, the week's): a touch shows the week. */
function DayLine({ learner, now }: { learner: LearnerState; now: Date }) {
  const off = learner.settings.repos === weekday(now);
  const week = weekOf(learner, now);
  const minutes = off ? week.minutes : minutesByDay(learner.blocks.values()).get(dayKey(now)) ?? 0;
  const goalMin = off ? week.goalMin : dailyGoal(learner);
  const turn = 2 * Math.PI * 8.5;
  const v = goalMin > 0 ? Math.min(1, minutes / goalMin) : 0;
  return (
    <div className="qa-jour">
      <span>{longDate(now)}</span>
      <button type="button" data-action="semaine" aria-label={`${hoursText(minutes)} sur ${hoursText(goalMin)} ${off ? 'cette semaine' : "aujourd'hui"}, voir la semaine`}
        onClick={() => document.getElementById('semaine')?.scrollIntoView({ block: 'center', behavior: 'smooth' })}>
        <span>{hoursText(minutes)} sur {hoursText(goalMin)}</span>
        <svg width="22" height="22" viewBox="0 0 22 22" fill="none" strokeWidth="3.5" aria-hidden="true">
          <circle cx="11" cy="11" r="8.5" stroke="currentColor" strokeOpacity="0.25" />
          {v > 0 && <circle cx="11" cy="11" r="8.5" stroke="var(--qa-nuit-action)" strokeLinecap="round" strokeDasharray={turn} strokeDashoffset={turn * (1 - v)} transform="rotate(-90 11 11)" />}
        </svg>
      </button>
    </div>
  );
}

function Hero({ entry, mode, chapter, progress, position, known, detour, passed, day }: {
  entry: ChapterEntry; mode: ContinueMode; chapter: ChapterContent | null; progress: Map<string, ChapterProgress>;
  position: Position | undefined; known: KnownChoice[]; detour: { path: string; next: ChapterEntry } | null; passed: boolean; day: ReactNode;
}) {
  const p = progress.get(entry.chapter.id);
  const share = chapterShare(p, entry.chapter.n_cards);
  const resume = mode === 'resume' && position !== undefined;
  // Begun in an older version of its cards: the lesson starts again at its first card, and says why.
  const rewritten = !resume && share === 0 && p?.rewritten === true;
  // Without a saved position (a fresh import), the first section that still has a card to do.
  const open = !resume && chapter && p ? chapter.sections.findIndex((section) => section.cards.some((card) => !card.only_if_error && !seen(card, p))) : 0;
  const at = resume ? position.section : Math.max(0, open);
  const title = resume ? position.section_title : chapter?.sections[at]?.titre ?? '';
  const count = resume ? position.sections : chapter?.sections.length ?? 0;
  const points = pointsOf(chapter, p, at);
  const cards = chapter?.sections[at]?.cards.filter((card) => !card.only_if_error) ?? [];
  const left = cards.filter((card) => !seen(card, p)).length;
  const minutes = Math.max(1, Math.round((left * entry.chapter.duree_min) / Math.max(1, entry.chapter.n_cards)));
  const begun = share > 0 || resume;
  const what = rewritten ? 'reecrit' : begun ? 'suite' : mode === 'next' ? 'suivant' : 'premier';
  return (
    <Nuit bord="haut" matiere={entry.module.domain} dessin={dessinDe(entry.chapter)} className="qa-hero qa-rise" data-hero={entry.chapter.id} data-mode={what}>
      {day}
      <p className="qa-nuit-matiere">{shortTitle(entry.module.titre)}</p>
      <h1 className="qa-hero-title">{entry.chapter.titre}</h1>
      <p className="qa-hint mt-2">{count > 0 ? `Section ${at + 1} sur ${count}${title ? `\u202f: ${title.charAt(0).toLocaleLowerCase('fr') + title.slice(1)}` : ''}` : aboutDuration(entry.chapter.duree_min)}</p>
      {rewritten && (
        <p className="qa-hint mt-2">Chapitre réécrit{'\u202f'}: ses cartes sont nouvelles, tu repars de la première. Tes notions, tes révisions et tes quiz sont gardés.</p>
      )}
      <Link href={`/lecon/${entry.chapter.id}`} className="qa-btn qa-btn-primary qa-btn-block mt-5" data-action="continuer">
        {begun ? 'Continuer' : 'Commencer'}
        <Icon name="arrow-right" size={20} strokeWidth={2.2} />
      </Link>
      {left > 0 && <p className="qa-nuit-but">{begun ? 'Encore ' : ''}{plural(left, 'carte')} avant le point suivant, {hoursText(minutes)}</p>}
      {points.length > 0 && <Etapes points={points} quiz={entry.chapter.has_quiz ? (passed ? 'fait' : 'a-faire') : undefined} className="mt-5" />}
      <Known key={entry.chapter.id} label="Je connais déjà" action="connais-chapitre" className="mt-1" choices={known} />
      {detour && (
        <p className="qa-hint mt-2">
          Ce chapitre est hors du parcours {detour.path}, qui reprend à{' '}
          <Link href={`/lecon/${detour.next.chapter.id}`} className="underline underline-offset-2" data-action="reprendre-parcours">{detour.next.chapter.titre}</Link>.
        </p>
      )}
    </Nuit>
  );
}

/** Every lesson written is done, understood or set aside: what is left to do, the nearest first. */
function AllDone({ work, due, now, day }: { work: Work; due: number; now: Date; day: ReactNode }) {
  const practice = practiceTarget(work, null);
  const verify = toVerify(work, now);
  const aside = [...work.learner.aside.keys()].filter((id) => !understood(work.learner, id) && findChapter(work.manifest, id)).length;
  const arrow = <Icon name="arrow-right" size={18} strokeWidth={2} />;
  const options = [
    ...(due > 0 ? [{ key: 'reviser', label: 'Réviser', href: '/revision' }] : []),
    ...(practice ? [{ key: 'quiz', label: `Quiz\u202f: ${findChapter(work.manifest, practice)!.chapter.titre}`, href: `/quiz/${practice}` }] : []),
    ...(verify ? [{ key: 'verifier', label: `Vérifier «\u00a0${shortTitle(verify.titre)}\u00a0»`, href: `/test/${verify.id}` }] : []),
    work.path ? { key: 'autres', label: 'Voir les autres domaines', href: '/cours/parcours?autres' } : { key: 'carte', label: 'Voir la carte', href: '/carte' },
  ].slice(0, 2);
  return (
    <Nuit bord="haut" matiere="maths" className="qa-hero qa-rise" data-done="true">
      {day}
      <p className="qa-nuit-matiere mt-8">{work.path ? work.path.titre : 'Tout le programme'}</p>
      <h1 className="qa-hero-title">Aucune leçon rédigée ne t'attend</h1>
      <p className="qa-nuit-texte mt-2">La suite n'est pas encore rédigée.{aside > 0 ? ` ${plural(aside, 'chapitre')} ${aside > 1 ? 'sont mis' : 'est mis'} de côté sans être ${aside > 1 ? 'vérifiés' : 'vérifié'}${'\u202f'}: un test dit ce qui est su et ce qui reste à voir.` : ''}</p>
      {options.map(({ key, label, href }, k) => {
        const look = `qa-btn ${k === 0 ? 'qa-btn-primary mt-5' : 'qa-btn-secondary mt-2'} qa-btn-block`;
        return <Link key={key} href={href} className={look} data-action={k === 0 ? 'continuer' : 'ensuite'} data-target={key}>{label}{k === 0 && arrow}</Link>;
      })}
    </Nuit>
  );
}

/** The goal of the week shared between its working days, in minutes. */
function dailyGoal({ settings }: LearnerState): number {
  return ((settings.objectif_h ?? 0) * 60) / (settings.repos === null ? 7 : 6);
}

function weekOf(learner: LearnerState, now: Date) {
  const streak = weeklyStreak(minutesByWeek(learner.blocks.values()), learner.settings, learner.first, now);
  return { streak, minutes: streak.current.minutes, goalMin: streak.current.goal_min || (learner.settings.objectif_h ?? 0) * 60 };
}

/** The week in seven bars, each against its share of the goal. A missed week asks for nothing. */
function Week({ learner, now }: { learner: LearnerState; now: Date }) {
  const { streak, minutes, goalMin } = weekOf(learner, now);
  const { repos, serie } = learner.settings;
  const byDay = minutesByDay(learner.blocks.values());
  const daily = dailyGoal(learner);
  const monday = startOfWeek(now);
  const days = WEEKDAYS.map((name, k) => ({ name, minutes: byDay.get(dayKey(addDays(monday, k))) ?? 0 }));
  const said = days.filter((day) => day.minutes > 0).map((day) => `${day.name} ${hoursText(day.minutes)}`).join(', ') || 'rien encore cette semaine';
  return (
    <section id="semaine" className="qa-week qa-sem" aria-label="Ta semaine">
      <div className="qa-sem-ligne">
        <p className="qa-week-hours qa-num">{hoursText(minutes)}</p>
        <p className="qa-hint">{minutes >= goalMin && goalMin > 0 ? 'objectif atteint' : `sur ${hoursText(goalMin)}`}{serie && streak.weeks > 0 ? `, ${plural(streak.weeks, 'semaine tenue', 'semaines tenues')}` : ''}</p>
      </div>
      <div className="qa-barres" role="img" aria-label={`${said}. Objectif ${hoursText(daily)} par jour.`}>
        {days.map((day, k) => (
          <span key={day.name} data-auj={k === weekday(now) || undefined} data-repos={k === repos || undefined}>
            <i style={{ ['--h' as string]: `${daily > 0 ? Math.min(100, Math.round((day.minutes / daily) * 100)) : 0}%` }} />{day.name[0]!.toUpperCase()}
          </span>
        ))}
      </div>
      {streak.current.first && <p className="qa-hint mt-3">Première semaine commencée en cours de route{'\u202f'}: ton objectif est réduit aux jours qui restent.</p>}
    </section>
  );
}

/** The way to the path: where he is in it, and what comes after. */
/** The two mistakes to correct first, from the notebook: nothing before the first one. */
function Reprendre({ events, manifest, now }: { events: readonly QaEvent[]; manifest: Manifest; now: Date }) {
  const lines = useMemo(() => carnetOf(events, catalogOf(manifest), now).ouvertes, [events, manifest, now]);
  if (lines.length === 0) return null;
  return (
    <section className="qa-acquis mt-3" aria-labelledby="qa-reprendre">
      <div className="qa-tete"><h2 id="qa-reprendre">À corriger</h2><Link href="/carnet" data-action="carnet">{plural(lines.length, 'erreur')}<Icon name="chevron-right" size={16} /></Link></div>
      <ul>
        {lines.slice(0, 2).map((l) => (
          <li key={l.meta.id} data-genre="erreur">
            <Link href={l.meta.pool.length > 0 ? `/carnet/${encodeURIComponent(l.meta.id)}` : '/carnet'}>
              <i aria-hidden="true"><Icon name="rewind" size={16} strokeWidth={2.2} /></i>
              <span><b>{l.meta.titre}</b><small>{l.fautes > 1 ? `Ratée ${l.fautes} fois` : 'Ratée une fois'}{l.erreur.sur ? ', en étant sûr' : ''}</small></span>
            </Link>
          </li>
        ))}
      </ul>
    </section>
  );
}

function PathRow({ work }: { work: Work }) {
  const { path, manifest } = work;
  const status = useMemo(() => (path ? pathStatus(manifest, path, (id) => leftOf(work, id)) : null), [manifest, path, work]);
  return (
    <Link href="/cours/parcours" className="qa-review-row mt-3" data-action="parcours">
      <span className="flex-1 min-w-0">
        <span className="qa-row-title block">{path ? path.titre : 'Tous les chapitres'}</span>
        <span className="qa-row-meta block">{status && !status.waits ? `Module ${status.position} sur ${status.total}, et ce qui vient ensuite` : 'Ce qui est fait, et ce qui vient ensuite'}</span>
        {status && !status.waits && <span className="block mt-3"><ProgressBar value={status.done / Math.max(1, status.total)} label={`${plural(status.done, 'module fini', 'modules finis')} sur ${status.total}`} /></span>}
      </span>
      <Icon name="chevron-right" size={20} className="text-ink-2 flex-none" />
    </Link>
  );
}

const WIN_WORDS: Record<Win['kind'], string> = { quiz: 'Quiz réussi', test: 'Test réussi', lecon: 'Leçon terminée' };

/** What was finished or proved last: nothing is shown before the first one. */
function Wins({ wins, now }: { wins: Win[]; now: Date }) {
  if (wins.length === 0) return null;
  return (
    <section className="qa-acquis mt-3" aria-labelledby="qa-acquis">
      <h2 id="qa-acquis">Tes derniers acquis</h2>
      <ul>
        {wins.map((win) => (
          <li key={win.chapter} data-genre={win.kind}>
            <Link href={`/pratique/${win.chapter}`}>
              <i aria-hidden="true"><Icon name={win.kind === 'lecon' ? 'check' : 'sparkle'} size={16} strokeWidth={2.4} /></i>
              <span><b>{win.titre}</b><span>{WIN_WORDS[win.kind]}, {daysAgo(daysBetween(win.ts, now))}</span></span>
            </Link>
          </li>
        ))}
      </ul>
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
  const current = pick?.entry ?? null;
  // In progress outside the path: it stays first, and the way back to the path is one link away.
  const detour = work.path && current && !work.path.modules.includes(current.module.id) ? nextOf(work, null) : null;
  const rest = learner.settings.repos !== null && weekday(now) === learner.settings.repos;
  const late = lateText(now, learner.settings.fin_journee);
  const due = queue.entries.length;
  const chapters = manifest.modules.reduce((sum, module) => sum + module.chapitres.filter((one) => one.n_cards > 0).length, 0);
  const day = <DayLine learner={learner} now={now} />;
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

  return (
    <div className="qa-ordi qa-accueil">
      <div className="qa-deux" data-mele>
        <div className="qa-grande">
          <div style={{ order: 1 }}>
            <div ref={main}>
              {current ? (
                <Hero entry={current} mode={pick!.mode} chapter={chapter} progress={progress} position={position} day={day} passed={understood(learner, current.chapter.id)}
                  detour={detour ? { path: work.path!.titre, next: detour } : null} known={known()} />
              ) : <AllDone work={work} due={queue.entries.length} now={now} day={day} />}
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
          <div style={{ order: 3 }}>
            <section aria-labelledby="qa-explore" data-explore>
              <div className="qa-tete mb-1">
                <h2 className="qa-h2" id="qa-explore">Tous les cours</h2>
                <Link href="/cours" data-action="bibliotheque">{plural(chapters, 'chapitre')}<Icon name="chevron-right" size={18} /></Link>
              </div>
              <Tiles manifest={manifest} langue={langueInfo} serre />
            </section>
          </div>
        </div>
        <aside className="qa-cote" aria-label="Ta journée">
          <div style={{ order: 2 }}>
            <div className="qa-duo">
              <Link href="/revision" className="qa-geste" data-due={due}>
                <span className="qa-geste-objet qa-pile" aria-hidden="true"><i /><i /><i>{due > 0 ? Math.min(due, 99) : <Icon name="check" size={22} strokeWidth={2.6} />}</i></span>
                <b>Réviser</b>
                <span className="qa-geste-sous">{due > 0 ? `${plural(due, 'question')}, ${Math.max(1, Math.round(queue.seconds / 60))}\u00a0min` : 'Rien à revoir'}</span>
              </Link>
              {langue && <LangueGeste jour={langue} />}
            </div>
            {late && <p className="qa-notice-neutral mt-4" role="note"><Icon name="moon" size={18} />{late}</p>}
            {rest && !late && (
              <p className="qa-notice-neutral mt-4" role="note"><Icon name="sun" size={18} />
                {`Aujourd'hui, ${WEEKDAYS[weekday(now)]}, est ton jour de repos\u202f: rien n'est obligatoire.`}
              </p>
            )}
          </div>
          <div style={{ order: 4 }}>
            <Week learner={learner} now={now} />
            <Reprendre events={events} manifest={manifest} now={now} />
            <PathRow work={work} />
            <Wins wins={recentWins(manifest, learner, progress)} now={now} />
            <WorksRow className="mt-3" />
            <AccountHint events={events} />
            <PauseOffer />
          </div>
        </aside>
      </div>
    </div>
  );
}
