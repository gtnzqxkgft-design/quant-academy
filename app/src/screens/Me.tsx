// #/moi — settings and data (V2.md §6 and §8): the account (when the app has one, account/config.ts), what he retains, his
// path, the courses kept on this device; then three folded groups for what is set once: goal and rhythm (10 to 30 h, day
// off, end of the day, weekly streak), theme and backup (export, import), sources and former version (exams, Python labs).
// Every change is a settings_changed event.

import { lazy, Suspense, useEffect, useRef, useState, type ReactNode } from 'react';
import { WEEKDAYS } from '../engine/time/calendar';
import { minutesByWeek, weeklyStreak } from '../engine/time/week';
import { backupFileName, exportEvents, importEvents, type ImportReport } from '../store/backup';
import { changeSettings } from '../store/events';
import type { QaEvent } from '../store/db';
import type { LearnerState, Settings } from '../store/learner';
import { useUnsaved } from '../store/unsaved';
import { useLearner, useNow } from '../store/useLearner';
import { capitalize, hoursText, plural } from '../ui/format';
import { Icon, type IconName } from '../ui/icons';
import { setTheme, storedTheme, type ThemeChoice } from '../ui/theme';
import { WITH_ACCOUNT } from '../account/config';
import { useAccountRecord } from '../account/record';
import { WITH_V1 } from '../version1';
import { Path } from './me/Path';
import { VersionRow } from './me/VersionRow';
import { WorksRow } from './me/WorksRow';
import { useManifest } from './Today';

const AccountCard = import.meta.env.VITE_QA_CLOUD_URL ? lazy(() => import('../account/AccountCard').then((m) => ({ default: m.AccountCard }))) : null;
const CoursesCard = lazy(() => import('../offline/CoursesCard').then((m) => ({ default: m.CoursesCard })));
const LanguesCard = lazy(() => import('../offline/LanguesCard').then((m) => ({ default: m.LanguesCard })));

const THEMES: { id: ThemeChoice; label: string; icon: IconName }[] = [
  { id: 'systeme', label: 'Système', icon: 'monitor' },
  { id: 'clair', label: 'Clair', icon: 'sun' },
  { id: 'sombre', label: 'Sombre', icon: 'moon' },
];

function Goal({ settings }: { settings: Settings }) {
  const saved = settings.objectif_h ?? 20;
  const [value, setValue] = useState(saved);
  useEffect(() => setValue(saved), [saved]);
  const commit = () => { if (value !== saved) void changeSettings({ objectif_h: value }); };
  const days = settings.repos === null ? 7 : 6;
  return (
    <section className="qa-card mt-4" aria-labelledby="qa-goal">
      <h2 className="qa-h2" id="qa-goal">Objectif de la semaine</h2>
      <p className="mt-3 flex items-baseline gap-2"><span className="qa-goal-n qa-num">{value} h</span><span className="qa-hint">par semaine</span></p>
      <input type="range" min={10} max={30} step={1} value={value} className="qa-range mt-4" aria-label="Heures par semaine"
        aria-valuetext={`${value} heures par semaine`}
        onChange={(event) => setValue(Number(event.target.value))} onPointerUp={commit} onKeyUp={commit} onBlur={commit} />
      <div className="flex justify-between qa-hint qa-num mt-1" aria-hidden="true"><span>10 h</span><span>30 h</span></div>
      <p className="qa-hint mt-3">Soit {hoursText((value * 60) / days)} par jour de travail sur {days} jours. Les blocs suggérés d'Aujourd'hui suivent ce nombre.</p>
    </section>
  );
}

/** End-of-day choices: every half hour from 19 h to 23 h 30 (plus a stored value outside them). */
function endTimes(current: string): string[] {
  const times: string[] = [];
  for (let minutes = 19 * 60; minutes <= 23 * 60 + 30; minutes += 30) {
    times.push(`${String(Math.floor(minutes / 60)).padStart(2, '0')}:${String(minutes % 60).padStart(2, '0')}`);
  }
  if (/^\d{2}:\d{2}$/.test(current) && !times.includes(current)) times.push(current);
  return times.sort();
}

function timeLabel(time: string): string {
  const [h, m] = time.split(':');
  return m === '00' ? `${Number(h)} h` : `${Number(h)} h ${m}`;
}

function Rhythm({ settings }: { settings: Settings }) {
  return (
    <section className="qa-card mt-4" aria-labelledby="qa-rhythm">
      <h2 className="qa-h2" id="qa-rhythm">Rythme</h2>
      <label className="qa-field-row mt-4">
        <span>
          <span className="block font-medium">Jour de repos</span>
          <span className="qa-hint block">Aucun bloc n'est proposé ce jour-là.</span>
        </span>
        <select className="qa-select" value={settings.repos === null ? '' : String(settings.repos)}
          onChange={(event) => void changeSettings({ repos: event.target.value === '' ? null : Number(event.target.value) })}>
          <option value="">Aucun</option>
          {WEEKDAYS.map((day, k) => <option key={day} value={k}>{capitalize(day)}</option>)}
        </select>
      </label>
      <label className="qa-field-row mt-4">
        <span>
          <span className="block font-medium">Fin de journée</span>
          <span className="qa-hint block">Après cette heure, Aujourd'hui propose d'arrêter.</span>
        </span>
        <select className="qa-select" value={settings.fin_journee}
          onChange={(event) => void changeSettings({ fin_journee: event.target.value })}>
          {endTimes(settings.fin_journee).map((time) => <option key={time} value={time}>{timeLabel(time)}</option>)}
        </select>
      </label>
    </section>
  );
}

/** The learning path followed: what « Continuer » and « Chapitre suivant » propose, and in which order. */
function Streak({ settings }: { settings: Settings }) {
  const { learner } = useLearner();
  const now = useNow();
  const streak = learner ? weeklyStreak(minutesByWeek(learner.blocks.values()), learner.settings, learner.first, now) : null;
  return (
    <section className="qa-card mt-4" aria-labelledby="qa-streak">
      <h2 className="qa-h2" id="qa-streak">Série hebdomadaire</h2>
      <p className="qa-hint mt-1">
        Une semaine compte quand tu atteins 60{' '}% de ton objectif en heures actives. Une semaine manquée se répare la semaine suivante, en rattrapant ce qui manquait.
      </p>
      {settings.serie && streak && (
        <p className="mt-3">
          {streak.weeks > 0 ? `${plural(streak.weeks, 'semaine')} d'affilée.` : 'Pas encore de semaine complète.'}{' '}
          Cette semaine{' '}: {hoursText(streak.current.minutes)} sur {hoursText(streak.current.threshold_min)} nécessaires.
          {streak.repair ? ` La semaine dernière se rattrape avec ${hoursText(streak.repair.missing_min)} de plus d'ici dimanche.` : ''}
        </p>
      )}
      <label className="qa-switch-row mt-4">
        <span className="font-medium">Afficher la série</span>
        <input type="checkbox" role="switch" className="qa-switch" checked={settings.serie}
          onChange={(event) => void changeSettings({ serie: event.target.checked })} />
      </label>
    </section>
  );
}

function Appearance() {
  const [theme, setChoice] = useState<ThemeChoice>(storedTheme());
  useEffect(() => {
    const sync = () => setChoice(storedTheme());
    window.addEventListener('qa-theme', sync);
    return () => window.removeEventListener('qa-theme', sync);
  }, []);
  return (
    <section className="qa-card mt-4" aria-labelledby="qa-theme">
      <h2 className="qa-h2" id="qa-theme">Apparence</h2>
      <p className="qa-hint mt-1">Par défaut, l'app suit le réglage de ton appareil. Les figures suivent le thème choisi.</p>
      <div className="qa-seg-control mt-4" role="group" aria-label="Thème">
        {THEMES.map((t) => (
          <button key={t.id} type="button" aria-pressed={theme === t.id} onClick={() => { setTheme(t.id); setChoice(t.id); }}
            className="inline-flex items-center justify-center gap-2">
            <Icon name={t.icon} size={17} />{t.label}
          </button>
        ))}
      </div>
    </section>
  );
}

export function Backup({ count }: { count: number }) {
  const [persisted, setPersisted] = useState<boolean | null>(null);
  const [report, setReport] = useState<ImportReport | null>(null);
  const [problem, setProblem] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const input = useRef<HTMLInputElement | null>(null);
  const account = useAccountRecord();
  const here = count - useUnsaved().events.length;             // what this device could not write is said at the top
  useEffect(() => {
    let alive = true;
    void navigator.storage?.persisted?.().then((value) => { if (alive) setPersisted(value); }).catch(() => undefined);
    return () => { alive = false; };
  }, []);

  const download = async () => {
    const backup = await exportEvents();
    const blob = new Blob([JSON.stringify(backup)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = backupFileName();
    document.body.append(link);
    link.click();
    link.remove();
    window.setTimeout(() => URL.revokeObjectURL(url), 1000);
  };

  const pick = async (file: File | undefined) => {
    if (!file) return;
    setBusy(true);
    setProblem(null);
    setReport(null);
    try {
      setReport(await importEvents(await file.text()));
    } catch (error) {
      setProblem(error instanceof Error ? error.message : 'Ce fichier ne peut pas être importé.');
    } finally {
      setBusy(false);
      if (input.current) input.current.value = '';
    }
  };

  return (
    <section className="qa-card mt-4" aria-labelledby="qa-backup">
      <h2 className="qa-h2" id="qa-backup">Sauvegarde</h2>
      <p className="mt-2 text-[15px] leading-relaxed">
        Ta progression ({plural(here, 'événement')}) est enregistrée sur cet appareil, dans ce navigateur{!WITH_ACCOUNT
          ? '. Pour la retrouver sur un autre appareil, exporte-la dans un fichier, puis importe ce fichier là-bas.'
          : account === null ? '. Pour la retrouver sur un autre appareil, crée ton compte en haut de cette page, ou exporte-la dans un fichier.'
            : account.status === 'ok' ? '. Une copie part en ligne, dans ton compte\u202f: «\u00a0Mon compte\u00a0», en haut de cette page, dit où elle en est.'
              : '. L\'enregistrement en ligne attend ta réponse, en haut de cette page.'}
      </p>
      <p className="qa-hint mt-2" data-persisted={persisted === null ? 'inconnu' : String(persisted)}>
        {persisted === null
          ? 'Ce navigateur ne dit pas s\'il garde les données à coup sûr.'
          : persisted
            ? 'Stockage persistant accordé : le navigateur ne l\'effacera pas pour faire de la place.'
            : 'Stockage persistant non accordé : le navigateur peut l\'effacer s\'il manque de place. Exporte ta progression de temps en temps.'}
      </p>
      <div className="mt-4 flex flex-wrap gap-2">
        <button type="button" className="qa-btn qa-btn-secondary" onClick={() => void download()} data-action="exporter">
          <Icon name="arrow-right" size={18} className="rotate-90" />Exporter ma progression
        </button>
        <button type="button" className="qa-btn qa-btn-secondary" disabled={busy} onClick={() => input.current?.click()}>
          <Icon name="layers" size={18} />Importer un fichier
        </button>
        <input ref={input} type="file" accept="application/json,.json" className="sr-only" aria-label="Fichier de progression à importer"
          onChange={(event) => void pick(event.target.files?.[0])} />
      </div>
      <p className="qa-hint mt-3">L'import ajoute ce qui manque et ne remplace rien{' '}: un événement déjà présent est ignoré. Mets d'abord l'app à jour sur l'autre appareil.</p>
      {report && (
        <p className="qa-report mt-3" role="status">
          {plural(report.read, 'événement lu', 'événements lus')}{' '}: {plural(report.added, 'ajouté', 'ajoutés')}, {report.already} déjà {report.already > 1 ? 'présents' : 'présent'}
          {report.unreadable > 0 ? `, ${report.unreadable} illisible${report.unreadable > 1 ? 's' : ''} (ignoré${report.unreadable > 1 ? 's' : ''})` : ''}.
        </p>
      )}
      {problem && <p className="qa-notice mt-3" role="alert"><Icon name="alert" size={18} />{problem}</p>}
    </section>
  );
}

const CONFIDENCE_WORDS: [string, string][] = [['sur', 'Quand tu réponds « Sûr »'], ['hesitant', 'Quand tu réponds « Hésitant »'], ['hasard', 'Quand tu réponds « Au hasard »']];
const MIN_ANSWERS = 5;

/** First tries with a confidence: how often each level of confidence was right (calibration). */
export function calibration(events: readonly QaEvent[]): Map<string, { n: number; right: number }> {
  const out = new Map<string, { n: number; right: number }>();
  for (const event of events) {
    const p = event.payload;
    const level = typeof p['confiance'] === 'string' ? p['confiance'] : null;
    if (level === null || p['auto_evaluation'] === true) continue;
    let right: boolean;
    if (event.kind === 'review_answered') right = p['statut'] === 'correct' && (p['essais'] ?? 1) === 1;
    else if (event.kind === 'card_answered' || event.kind === 'exercise_answered') {
      if (p['essai'] !== 1 || (p['statut'] !== 'correct' && p['statut'] !== 'incorrect')) continue;
      right = p['statut'] === 'correct';
    } else continue;
    const entry = out.get(level) ?? { n: 0, right: 0 };
    entry.n += 1;
    if (right) entry.right += 1;
    out.set(level, entry);
  }
  return out;
}

/** « Ce que tu retiens » : notions by level, the calibration of the confidence, the quiz predictions. */
function Retention({ events, learner }: { events: readonly QaEvent[]; learner: LearnerState }) {
  const levels = { vues: 0, acquises: 0, solides: 0 };
  for (const notion of learner.notions.values()) {
    levels.vues += 1;
    if (notion.level === 'acquise' || notion.level === 'solide') levels.acquises += 1;
    if (notion.level === 'solide') levels.solides += 1;
  }
  const calib = calibration(events);
  const predicted = learner.quizzes.filter((q) => q.prediction !== null);
  const gap = predicted.length > 0
    ? predicted.reduce((sum, q) => sum + Math.abs((q.prediction ?? 0) - q.items.filter((i) => i.statut === 'correct').length), 0) / predicted.length
    : null;
  return (
    <section className="qa-card mt-4" aria-labelledby="qa-retention">
      <h2 className="qa-h2" id="qa-retention">Ce que tu retiens</h2>
      {levels.vues === 0 ? (
        <p className="qa-hint mt-2">Rien encore : ce bloc se remplit avec tes réponses dans les leçons, la pratique et les révisions.</p>
      ) : (
        <>
          <div className="qa-retention-stats mt-3">
            <div className="qa-stat"><span className="qa-stat-n">{levels.vues}</span><span className="qa-stat-l">{levels.vues > 1 ? 'notions vues' : 'notion vue'}</span></div>
            <div className="qa-stat"><span className="qa-stat-n">{levels.acquises}</span><span className="qa-stat-l">{levels.acquises > 1 ? 'acquises' : 'acquise'}</span></div>
            <div className="qa-stat"><span className="qa-stat-n">{levels.solides}</span><span className="qa-stat-l">{levels.solides > 1 ? 'solides' : 'solide'}</span></div>
          </div>
          <p className="qa-hint mt-2">Acquise : juste deux fois de suite, du premier coup, sur des variantes jamais vues. Solide : encore juste en révision au moins 7 jours plus tard.</p>
        </>
      )}
      <h3 className="qa-section-label mt-5">Ta confiance et tes réponses</h3>
      <ul className="mt-2 flex flex-col gap-1.5 text-[15px]">
        {CONFIDENCE_WORDS.map(([level, words]) => {
          const c = calib.get(level);
          return (
            <li key={level}>
              {words}{' '}: {c && c.n >= MIN_ANSWERS
                ? <>juste du premier coup dans <span className="qa-num">{Math.round((100 * c.right) / c.n)}{'\u00a0'}%</span> des cas ({plural(c.n, 'réponse')}).</>
                : <span className="qa-hint">pas assez de réponses ({c?.n ?? 0} sur {MIN_ANSWERS}).</span>}
            </li>
          );
        })}
        {gap !== null && (
          <li>Prédiction de ta note au quiz{' '}: écart moyen de <span className="qa-num">{gap.toLocaleString('fr-FR', { maximumFractionDigits: 1 })}</span> question{gap >= 2 ? 's' : ''} ({plural(predicted.length, 'quiz', 'quiz')}).</li>
        )}
      </ul>
    </section>
  );
}

export function Me() {
  const { events, learner } = useLearner();
  if (!learner || !events) return <div className="qa-page" aria-busy="true"><div className="qa-skeleton h-8 w-24 mt-8" /><div className="qa-skeleton h-64 mt-8" /></div>;
  const settings = learner.settings;
  return (
    <div className="qa-ordi">
      <h1 className="qa-h1 mt-2 md:mt-0">Moi</h1>
      <div className="qa-moi">
        <div>
          {AccountCard && <Suspense fallback={<div className="qa-card mt-4 h-52" aria-busy="true" />}><AccountCard /></Suspense>}
          <Retention events={events} learner={learner} />
          <Path settings={settings} />
          <WorksRow className="mt-4" always />
        </div>
        <div>
          <Suspense fallback={<div className="qa-card mt-4 h-52" aria-busy="true" />}><CoursesCard /></Suspense>
          <VersionRow />
          <Suspense fallback={null}><LanguesCard /></Suspense>
          <Group name="Objectif et rythme" holds={`${settings.objectif_h ?? 20}\u00a0h par semaine, ${settings.repos === null ? 'sans jour de repos' : `repos le ${WEEKDAYS[settings.repos]}`}`}>
            <Goal settings={settings} />
            <Rhythm settings={settings} />
            <Streak settings={settings} />
          </Group>
          <Group name="Apparence et sauvegarde" holds="Thème, export et import de ta progression">
            <Appearance />
            <Backup count={events.length} />
          </Group>
          <Group name="À propos" holds="Sources, licences et ancienne version">
            <About />
          </Group>
        </div>
      </div>
    </div>
  );
}

/** What is set once and rarely looked at again: one line, which says what it holds. */
function Group({ name, holds, children }: { name: string; holds: string; children: ReactNode }) {
  return (
    <details className="qa-groupe mt-4">
      <summary>
        <span className="qa-groupe-nom">{name}</span>
        <span className="qa-hint">{holds}</span>
        <Icon name="chevron-right" size={18} className="qa-disclosure-mark" />
      </summary>
      {children}
    </details>
  );
}

function About() {
  return (
    <>
      <section className="qa-card mt-4" aria-labelledby="qa-v1">
        <h2 className="qa-h2" id="qa-v1">Ancienne version</h2>
        <p className="mt-2 text-[15px] leading-relaxed">
          {WITH_V1
            ? 'Les examens de module, les labs Python et le diagnostic restent dans l\'ancienne version, avec sa propre progression.'
            : 'Les examens de module, les labs Python et le diagnostic sont dans l\'ancienne version. Elle n\'est pas sur ce site\u202f: elle se lance sur un ordinateur, comme l\'explique le README du projet.'}
        </p>
        {WITH_V1 && <a href="./v1/" className="qa-btn qa-btn-secondary mt-4"><Icon name="link" size={18} />Ouvrir l'ancienne version</a>}
      </section>
      <section className="qa-card mt-4" aria-labelledby="qa-sources">
        <h2 className="qa-h2" id="qa-sources">Sources et mentions</h2>
        <ul className="mt-3 flex flex-col gap-2 text-[15px] leading-relaxed">
          <li>Méthode (cartes, révisions espacées, pratique, quiz){'\u202f'}: synthèse de recherche du projet, chaque choix avec son niveau de preuve.</li>
          <li>Calendrier des révisions{' '}: algorithme FSRS, bibliothèque ts-fsrs 5.4.2 (licence MIT), rétention visée 90{' '}%.</li>
          <li>Formules{'\u202f'}: KaTeX 0.19 (MIT). Polices{'\u202f'}: Inter, Instrument Sans et celles de KaTeX (SIL Open Font License 1.1).</li>
          <li>Interface{'\u202f'}: React 19 (MIT), Dexie 4 (Apache 2.0), wouter 3 (domaine public), Tailwind CSS 4 (MIT).</li>
          <li>Programmes{'\u202f'}: Python 3.14 (licence PSF) avec Pyodide 314 (MPL 2.0). <a href="./licences/python.txt" target="_blank" rel="noreferrer license" className="underline underline-offset-2">Composants et licences</a>. NumPy 2.4 et pandas 3.0 (BSD), avec dateutil et six{'\u202f'}: <a href="./licences/numpy-pandas.txt" target="_blank" rel="noreferrer license" className="underline underline-offset-2">leurs licences</a>.</li>
          <li>Hors ligne{'\u202f'}: Workbox 7 (MIT).{WITH_ACCOUNT ? ' Compte\u202f: Supabase auth-js 2 (MIT).' : ''}</li>
          <li>
            Textes complets des licences{'\u202f'}: <a href="./licences-logiciels.txt" target="_blank" rel="noreferrer license" className="underline underline-offset-2">bibliothèques</a>,{' '}
            <a href="./licences-polices-et-donnees.txt" target="_blank" rel="noreferrer license" className="underline underline-offset-2">polices, données et mode hors ligne</a>.
          </li>
          <li>Contenu des cours{' '}: rédigé pour ce projet{' '}; les références de chaque chapitre sont à la fin de sa leçon. Le cours de chinois reprend aussi des mots, des phrases et des sons d'autres auteurs, cités dans {'«\u00a0Sources et licences\u00a0»'}, sur sa carte.</li>
        </ul>
      </section>
    </>
  );
}
