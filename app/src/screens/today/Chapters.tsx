// The chapters on « Aujourd'hui » (docs/quant_academy/V2.md §6): the learning path first (where the student is, the
// hours left, its modules with their chapters, the next ones to come), the other domains folded below. Without a path
// (« Tout le programme »), every chapter by domain. Each module can be said known: tested, or set aside.

import { useMemo, useRef, useState } from 'react';
import { Link } from 'wouter';
import type { ChapterInfo, Domain, ModuleInfo, ParcoursInfo } from '../../content/types';
import { hasLessons, pathLost, pathStatus, roundHours, type PathStatus } from '../../engine/path';
import { PER_CHAPTER } from '../../engine/known/counts';
import { chapterShare, type ChapterProgress } from '../../store/derive';
import { appendAll, chapterResumed } from '../../store/events';
import { missOf, setAside, toTeach, understood, understoodBy, WHOLE_CATALOGUE } from '../../store/learner';
import { begun, moduleOpensAt, passModule, remaining, testable, type TestDraft } from '../../store/moduleTest';
import { leftOf, type Work } from '../../store/next';
import { DomainChip, domainLabel, ProgressBar, ProgressRing } from '../../ui/bits';
import { aboutDuration, dateTimeText, plural, shortTitle, someOf } from '../../ui/format';
import { Icon } from '../../ui/icons';
import { Known, useFocusNext, type KnownChoice } from '../../ui/Known';
import { Plaque } from '../library/Cover';
import { Dessin, dessinDe } from '../../ui/Dessin';
import { bookOf } from '../library/library';
import { Pas } from '../library/Reprises';

function statusLine(info: ChapterInfo, progress: ChapterProgress | undefined, by: 'quiz' | 'test' | null, aside: boolean): string {
  const n = info.n_cards;
  const done = progress?.done ?? 0;
  if (by !== null) return `Compris · ${by === 'quiz' ? 'quiz' : 'test'} réussi`;
  if (aside) return 'Connu, non vérifié';
  if (done >= n) return `Leçon terminée · ${plural(n, 'carte')}`;
  if (done > 0) return `${done} sur ${plural(n, 'carte')}`;
  if (progress?.rewritten) return `Réécrit depuis ton passage · ${plural(n, 'carte')}`;
  return `${plural(n, 'carte')} · ${aboutDuration(info.duree_min)}`;
}

/** The chapters of a module that are written and not understood, and among them those still offered. */
export function openChapters(work: Work, module: ModuleInfo): { open: ChapterInfo[]; waiting: ChapterInfo[] } {
  const open = module.chapitres.filter((c) => c.n_cards > 0 && !understood(work.learner, c.id));
  return { open, waiting: open.filter((c) => !setAside(work.learner, c.id)) };
}

const draftPlace = (draft: TestDraft, { learner, manifest }: Work, now: Date): string =>
  `chapitre ${draft.chapters.length - remaining(draft, learner, manifest.quiz_delais_h, now).length + 1} sur ${draft.chapters.length}`;

/** What can be said of a whole module: check it with its test (or go on with it), set it aside. */
export function moduleChoices(work: Work, module: ModuleInfo, draft: TestDraft | undefined, now: Date, onAside: () => void): KnownChoice[] {
  const { learner, manifest } = work;
  const tests = testable(module, learner, manifest.quiz_delais_h, now);
  const opens = moduleOpensAt(module, learner, manifest.quiz_delais_h, now);
  const out: KnownChoice[] = [];
  if (draft && begun(draft, learner, manifest.quiz_delais_h, now)) {
    out.push({ title: 'Continuer le test', icon: 'flag', action: 'continuer-test', href: `/test/${module.id}`,
      text: `Tu en es au ${draftPlace(draft, work, now)}.` });
  } else if (tests.length > 0) {
    out.push({ title: 'Le vérifier', icon: 'flag', action: 'verifier-module', href: `/test/${module.id}`,
      text: `Un test de ${plural(tests.length * PER_CHAPTER, 'question')}, ${PER_CHAPTER} par chapitre, avec un verdict pour chacun. Tu peux t'arrêter et reprendre.` });
  } else if (opens) {
    out.push({ title: 'Le vérifier', icon: 'flag', action: 'verifier-attend',
      text: `Nouveau test possible ${dateTimeText(opens)}. D'ici là, les leçons traitent ce que tu as manqué.` });
  }
  out.push({ title: 'Passer tout le module sans test', icon: 'arrow-right', action: 'passer-module', onClick: onAside,
    text: 'Ses chapitres ne sont plus proposés, n\'allument aucune étoile et n\'ajoutent aucune révision. Tu les reprends quand tu veux.' });
  return out;
}

function ChapterRow({ work, info, index, focusNext, ways = false }: { work: Work; info: ChapterInfo; index: number; focusNext: (selector: string) => void; ways?: boolean }) {
  const p = work.progress.get(info.id);
  const share = chapterShare(p, info.n_cards);
  const by = understoodBy(work.learner, info.id);
  const aside = setAside(work.learner, info.id);
  // Missed in a test or a quiz and not seen in the lesson yet: named here too, not only on the screen of the verdict.
  const missed = aside ? [] : toTeach(work.learner, missOf(work.learner, info.id));
  const names = info.notions.filter((notion) => missed.includes(notion.id)).map((notion) => notion.titre);
  const image = dessinDe(info);
  const ring = (
    <ProgressRing value={by ? 1 : share} label={share >= 1 || by ? undefined : String(index)} done={by !== null} size={image ? 30 : 40}
      title={`Chapitre ${index}, ${by ? 'compris' : aside ? 'connu, non vérifié' : `${Math.round(share * 100)} %`}`} />
  );
  const row = (
    <Link key={info.id} href={`/lecon/${info.id}`} className="qa-row" data-chapter={info.id} data-state={by ? 'compris' : aside ? 'passe' : undefined}>
      {image ? <span className="qa-vignette"><Dessin src={image} />{ring}</span> : ring}
      <span className="flex-1 min-w-0">
        <span className="qa-row-title block">{info.titre}</span>
        <span className="qa-row-meta block">{statusLine(info, p, by, aside)}</span>
        {names.length > 0 && <span className="qa-row-meta block" data-missed={names.length}>À travailler{'\u202f'}: {someOf(names)}</span>}
      </span>
      {!aside && <Icon name="chevron-right" size={18} className="text-ink-2 flex-none" />}
    </Link>
  );
  if (!aside) {
    if (!ways) return row;
    return (
      <div className="qa-way">
        {row}
        <p className="qa-ways">
          {info.n_exercices > 0 && <Link href={`/pratique/${info.id}`} aria-label={`Exercices : ${info.titre}`}>Exercices</Link>}
          {info.has_quiz && <Link href={`/quiz/${info.id}`} aria-label={`Quiz : ${info.titre}`}>Quiz</Link>}
          <Link href={`/lecon/${info.id}/texte`} aria-label={`Cours écrit : ${info.titre}`}>Cours écrit</Link>
        </p>
      </div>
    );
  }
  return (
    <div className="qa-row-line">
      {row}
      <button type="button" className="qa-btn qa-btn-secondary qa-btn-small" data-action="reprendre-chapitre" aria-label={`Reprendre : ${info.titre}`}
        onClick={() => {
          focusNext(`[data-chapter="${info.id}"]:not([data-state])`);
          void appendAll([chapterResumed(info.id, 'chapitre')]);
        }}>Reprendre</button>
    </div>
  );
}

/** The last lines of a module: go on with its test, say it is known, or take it back. */
function ModuleKnown({ work, module, draft, now, focusNext }: {
  work: Work; module: ModuleInfo; draft: TestDraft | undefined; now: Date; focusNext: (selector: string) => void;
}) {
  const [said, setSaid] = useState('');
  const { open, waiting } = openChapters(work, module);
  const aside = open.length > 0 && waiting.length === 0;
  const choices = moduleChoices(work, module, draft, now, () => {
    focusNext('[data-action="reprendre-module"]');
    setSaid(`${plural(waiting.length, 'chapitre mis', 'chapitres mis')} de côté\u202f: ${waiting.length > 1 ? 'connus, non vérifiés' : 'connu, non vérifié'}.`);
    void passModule(module, waiting.map((c) => c.id));
  });
  const test = choices.find((choice) => choice.href !== undefined);
  const going = test?.action === 'continuer-test';
  const line = test && (
    <Link href={test.href!} className="qa-row qa-row-quiet" data-action={test.action}>
      <span className="flex-1 min-w-0">{going ? `Continuer le test\u202f: ${draftPlace(draft!, work, now)}` : 'Vérifier ce module'}</span>
      {!aside && <Icon name="chevron-right" size={18} className="text-ink-2 flex-none" />}
    </Link>
  );
  return (
    <>
      {!aside && going && line}
      {aside && (
        <div className="qa-row-line">
          {line ?? <span className="qa-row qa-row-quiet">Module connu, non vérifié</span>}
          <button type="button" className="qa-btn qa-btn-secondary qa-btn-small" data-action="reprendre-module" aria-label={`Tout reprendre : ${module.titre}`}
            onClick={() => {
              focusNext('[data-action="connais-module"]');
              setSaid(`${plural(open.length, 'chapitre repris', 'chapitres repris')}.`);
              void appendAll(open.map((c) => chapterResumed(c.id, 'module')));
            }}>Tout reprendre</button>
        </div>
      )}
      {waiting.length > 0 && <Known label="Je connais déjà ce module" action="connais-module" className="qa-known-row" choices={going ? choices.filter((choice) => choice !== test) : choices} />}
      <p className="sr-only" role="status">{said}</p>
    </>
  );
}

/** The chapters of a module, then « Je connais déjà ». `ways`: with the direct ways to its exercises, its quiz and its text. */
export function ModuleList({ work, module, draft, now, ways }: { work: Work; module: ModuleInfo; draft: TestDraft | undefined; now: Date; ways?: boolean }) {
  const root = useRef<HTMLDivElement>(null);
  const focusNext = useFocusNext(root);
  return (
    <div className="qa-list" ref={root}>
      {module.chapitres.map((info, k) => (info.n_cards > 0 ? <ChapterRow key={info.id} work={work} info={info} index={k + 1} focusNext={focusNext} ways={ways} /> : null))}
      <ModuleKnown work={work} module={module} draft={draft} now={now} focusNext={focusNext} />
    </div>
  );
}

/** A module as a step: its plate and where it stands; opened, its chapters. The one he is in is open, with the way to go on. */
function ModuleBlock({ work, module, draft, now, rank, here = false }: { work: Work; module: ModuleInfo; draft: TestDraft | undefined; now: Date; rank?: number; here?: boolean }) {
  const book = bookOf(work, module);
  const at = book.next ? book.chapters.findIndex((chapter) => chapter.id === book.next!.id) + 1 : 0;
  const n = book.chapters.length;
  const meta = book.state === 'fini' ? `${plural(n, 'chapitre fait', 'chapitres faits')}` : book.state === 'cours' ? `Chapitre ${at} sur ${n}, commencé` : `${plural(n, 'chapitre')}, ${aboutDuration(book.minutes)}`;
  return (
    <details className="qa-etape" data-module={module.id} data-state={book.state} data-ici={here || undefined} open={here || undefined}>
      <summary aria-label={`${module.titre}, ${meta}`}>
        <Plaque module={module} />
        <span className="flex-1 min-w-0">
          <span className="qa-etape-titre">{shortTitle(module.titre)}</span>
          <span className="qa-hint block">{rank !== undefined && `Module ${rank} · `}{meta}</span>
          {book.state === 'cours' && <Pas book={book} />}
        </span>
        <Icon name="chevron-right" size={20} className="qa-disclosure-mark" />
      </summary>
      <div className="qa-etape-corps">
        {here && book.next && (
          <Link href={`/lecon/${book.next.id}`} className="qa-btn qa-btn-primary qa-btn-block mb-4" data-action="continuer-module">
            {book.state === 'cours' ? 'Continuer' : 'Commencer'}{'\u202f'}: {book.next.titre}
          </Link>
        )}
        <ModuleList work={work} module={module} draft={draft} now={now} />
      </div>
    </details>
  );
}

/** Hours left and weeks at the weekly goal: « Environ 2 310 h restantes, soit 92 semaines à 25 h par semaine. » */
function paceText(status: PathStatus, goalH: number): string {
  const hours = roundHours(status.hours);
  if (hours <= 0) return 'Rien ne reste à faire dans ce parcours.';
  const weeks = Math.max(1, Math.round(status.hours / Math.max(1, goalH)));
  return `Environ ${hours.toLocaleString('fr-FR')} h restantes${goalH > 0 ? `, soit ${plural(weeks, 'semaine')} à ${goalH} h par semaine` : ''}.`;
}

/** « Module 4 sur 12 » : the rank of the module he works on. Once no lesson is left, what is done. */
function placeText(status: PathStatus): string {
  return status.waits ? `${plural(status.done, 'module fait', 'modules faits')} sur ${status.total}` : `Module ${status.position} sur ${status.total}`;
}

function PathHead({ path, status, goalH }: { path: ParcoursInfo; status: PathStatus; goalH: number }) {
  return (
    <header className="qa-panneau" data-path={path.id} data-position={status.position} data-hours={Math.round(status.hours)}>
      <h2 className="qa-h2">{path.titre}</h2>
      <div className="mt-3"><ProgressBar value={status.done / Math.max(1, status.total)} label={`Parcours ${path.titre} : ${plural(status.done, 'module fait', 'modules faits')} sur ${status.total}`} /></div>
      <p className="qa-hint mt-2">{placeText(status)}. {status.waits && status.current ? `À venir\u202f: ${status.current.titre}. ` : ''}{paceText(status, goalH)}</p>
      {status.before > 0 && (
        <p className="qa-hint mt-1" data-before={status.before}>
          {status.before > 1 ? `${status.before} modules placés avant lui ne sont pas encore rédigés\u202f: tu les feras quand ils arriveront.`
            : 'Un module placé avant lui n\'est pas encore rédigé\u202f: tu le feras quand il arrivera.'}
        </p>
      )}
    </header>
  );
}

export function Chapters({ work, goalH, drafts, now, here }: { work: Work; goalH: number; drafts: TestDraft[] | undefined; now: Date; here: string | null }) {
  const { manifest, path } = work;
  const draftOf = (module: ModuleInfo) => drafts?.find((d) => d.module === module.id);
  const status = useMemo(() => (path ? pathStatus(manifest, path, (id) => leftOf(work, id)) : null), [manifest, path, work]);
  const onPath = new Set(path?.modules ?? []);
  const others = manifest.domains.map((d) => ({ domain: d, modules: manifest.modules.filter((m) => m.domain === d.id && hasLessons(m) && !onPath.has(m.id)) }))
    .filter((group) => group.modules.length > 0);

  if (!path || !status) {
    return (
      <>
        <h2 className="qa-h2 mb-1">Les chapitres</h2>
        {pathLost(manifest, work.learner.settings.parcours, WHOLE_CATALOGUE) && (
          <p className="qa-notice-neutral my-4" role="note" data-path-lost><Icon name="flag" size={18} />
            <span>Le parcours que tu suivais n'est plus proposé{'\u202f'}: en attendant, voici tout le programme. Ce que tu as fait est
              gardé. <Link href="/moi" className="underline underline-offset-2">Choisir un parcours</Link></span>
          </p>
        )}
        <p className="qa-hint mb-5">Chaque chapitre se fait en cartes{'\u202f'}: une idée, une action. Puis pratique et quiz.</p>
        <div className="flex flex-col gap-10">
          {others.map(({ domain, modules }) => (
            <section key={domain.id} aria-label={domain.label}>
              <h3 className="qa-domain-title"><DomainChip domain={domain.id} label={domain.label} /></h3>
              <div className="qa-etapes mt-3">
                {modules.map((module) => <ModuleBlock key={module.id} work={work} module={module} draft={draftOf(module)} now={now} here={module.id === here} />)}
              </div>
            </section>
          ))}
        </div>
      </>
    );
  }
  const rank = (module: ModuleInfo) => path.modules.indexOf(module.id) + 1;
  const after = status.total - status.written.length - status.coming.length;
  return (
    <>
      <PathHead path={path} status={status} goalH={goalH} />
      <div className="qa-etapes mt-8">
        {status.written.map((module) => <ModuleBlock key={module.id} work={work} module={module} draft={draftOf(module)} now={now} rank={rank(module)} here={module.id === here} />)}
      </div>
      {status.coming.length > 0 && (
        <section className="mt-8" aria-labelledby="qa-coming" data-coming={status.coming.length}>
          <h3 className="qa-section-label" id="qa-coming">À venir</h3>
          <ul className="qa-list mt-2">
            {status.coming.map((module) => (
              <li key={module.id} className="qa-row">
                <span className="qa-ex-n qa-num" aria-hidden="true">{rank(module)}</span>
                <span className="flex-1 min-w-0">
                  <span className="qa-row-title block">{module.titre}</span>
                  <span className="qa-row-meta block">Pas encore rédigé · environ {module.heures} h</span>
                </span>
              </li>
            ))}
          </ul>
          {after > 0 && <p className="qa-hint mt-2">Puis {plural(after, 'autre module', 'autres modules')}, visibles sur la <Link href="/carte" className="underline underline-offset-2">carte</Link>.</p>}
        </section>
      )}
      {others.length > 0 && (
        <section className="mt-13" aria-labelledby="qa-others">
          <h2 className="qa-h2" id="qa-others" tabIndex={-1}>Les autres domaines</h2>
          <p className="qa-hint mt-1 mb-4">Hors du parcours{'\u202f'}: rien n'y est proposé d'office, tout reste ouvert.</p>
          <div className="flex flex-col gap-3">
            {others.map(({ domain, modules }) => <OtherDomain key={domain.id} work={work} domain={domain.id} modules={modules} draftOf={draftOf} now={now} />)}
          </div>
        </section>
      )}
    </>
  );
}

function OtherDomain({ work, domain, modules, draftOf, now }:
  { work: Work; domain: Domain; modules: ModuleInfo[]; draftOf: (m: ModuleInfo) => TestDraft | undefined; now: Date }) {
  const count = modules.reduce((n, m) => n + m.chapitres.filter((c) => c.n_cards > 0).length, 0);
  return (
    <details className="qa-fold qa-disclosure" data-domain={domain}>
      <summary>
        <DomainChip domain={domain} label={domainLabel(domain, work.manifest.domains)} />
        <span className="qa-hint">{plural(modules.length, 'module')} · {plural(count, 'chapitre')}</span>
        <Icon name="chevron-right" size={18} className="qa-disclosure-mark" />
      </summary>
      <div className="qa-fold-body qa-etapes">
        {modules.map((module) => <ModuleBlock key={module.id} work={work} module={module} draft={draftOf(module)} now={now} />)}
      </div>
    </details>
  );
}
