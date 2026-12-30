// #/lecon/:chapitre — the card player. One card at a time in a 640 px column, a progress bar in
// segments (one per section), the exact place kept on the device so the lesson resumes where it was
// left. Keyboard: Entrée (Vérifier, then Continuer), 1 to 4 (options), flèche droite (Continuer),
// flèche gauche (previous card), L (reading mode). Going back shows the card again from the start; an
// answer given again is written, but a variant already seen never counts twice for mastery (learner.ts).
// « Je connais déjà » : at the first card for the whole chapter, at the first card of each section for the section.

import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { Link, useLocation } from 'wouter';
import type { Card, ChapterContent, ChapterPractice, Manifest } from '../content/types';
import { openFiles } from '../content/files';
import { findChapter, keepChapters, loadChapter, loadManifest, loadPractice } from '../content/loader';
import { PER_SECTION } from '../engine/known/counts';
import { drawSectionTest, isSummary } from '../engine/known/draw';
import { buildSlots, notionTitle, openingSlot, serieOf, slotAfter, type Slot } from '../engine/lesson/plan';
import { db, getKv, setKv } from '../store/db';
import { deriveProgress, passedByTest } from '../store/derive';
import { currentPlace, editionsOf } from '../store/editions';
import { append, cardSkipped, chapterResumed, chapterSetAside } from '../store/events';
import { deriveLearner, missOf, quizOpensAt, setAside, toTeach, understood } from '../store/learner';
import { nextOf, workOf } from '../store/next';
import { unsaved } from '../store/unsaved';
import { useEvents } from '../store/useLearner';
import { useHauteur } from '../ui/ecran';
import { Icon } from '../ui/icons';
import { aboutDuration, plural } from '../ui/format';
import { chapterChoices, Known, type KnownChoice } from '../ui/Known';
import { CardView } from './lesson/CardView';
import { MissionReturnCard, type NextInfo } from './lesson/cards';
import '../ui/library.css';
import { BackContext } from '../ui/ActionBar';
import { inkOf } from './library/Cover';
import { searchOf } from './library/retour';
import { preloadManip } from './lesson/manip/ManipSlot';
import { ReviewableContext } from './lesson/useQuestionRun';
import { openCards, SectionTest, SectionTestedElsewhere, type SectionPaper } from './lesson/SectionTest';
import { AsideEnd, ChapterEnd, SectionEnd } from './lesson/Summary';
import { LoadError } from './Today';
import { ResumeOffer } from '../account/ResumeOffer';

const PRACTICE_AFTER_MS = 800;

export interface Position {
  key: string;
  section: number;
  index: number;              // card index in its section (-1 outside cards)
  sections: number;
  cards: number;              // cards in this section
  section_title: string;
  edition?: number;           // edition of the cards (absent from a place saved by an older version)
  ts: string;
  elsewhere?: boolean;        // worked out from what was done on another device (account/resume.ts)
}

function Segments({ chapter, slot }: { chapter: ChapterContent; slot: Slot }) {
  return (
    <div className="qa-segs" role="progressbar" aria-label="Avancement dans le chapitre" aria-valuemin={0}
      aria-valuemax={chapter.sections.length} aria-valuenow={slot.section + (slot.kind === 'section_end' ? 1 : 0)}>
      {chapter.sections.map((section, s) => {
        const n = Math.max(1, section.cards.length);
        let fill = 0;
        if (slot.kind === 'chapter_end' || s < slot.section) fill = 1;
        else if (s === slot.section) fill = slot.kind === 'section_end' || slot.kind === 'mission_return' ? 1 : slot.index < 0 ? 0 : (slot.index + 1) / n;
        return (
          <span key={section.id} className="qa-seg" data-current={s === slot.section && slot.kind !== 'chapter_end' ? 'true' : undefined}
            style={{ flexGrow: n, flexBasis: 0 }}>
            <i style={{ width: `${fill * 100}%` }} />
          </span>
        );
      })}
    </div>
  );
}

/** What was explained earlier on the notion of the card on screen: the last explanation already passed. Nothing on a card
 * that asks from memory (recap), nor before the notion was explained. */
export function reminderOf(chapter: ChapterContent, slot: Slot): Card | null {
  if (slot.kind !== 'card' || !slot.card?.ref || slot.card.kind === 'recap') return null;
  const passed = chapter.sections.slice(0, slot.section + 1).flatMap((section, s) => (s < slot.section ? section.cards : section.cards.slice(0, slot.index)));
  return passed.filter((card) => card.kind === 'explication' && card.kp === slot.card!.kp && card.body_html).at(-1) ?? null;
}

/** « Revoir la règle »: beside the plan on a wide screen, under the card elsewhere (`below`). Closed again at each card. */
function Reminder({ chapter, slot, below = false }: { chapter: ChapterContent; slot: Slot; below?: boolean }) {
  const reminder = reminderOf(chapter, slot);
  if (!reminder) return null;
  return (
    <details key={slot.key} className={below ? 'qa-rappel qa-rappel-dessous' : 'qa-rappel'}
      onToggle={(event) => { if (below && event.currentTarget.open) event.currentTarget.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); }}>
      <summary>Revoir la règle<Icon name="chevron-down" size={16} /></summary>
      {reminder.titre_html && <p className="qa-rappel-titre" dangerouslySetInnerHTML={{ __html: reminder.titre_html }} />}
      <div className="qa-prose" dangerouslySetInnerHTML={{ __html: reminder.body_html! }} />
    </details>
  );
}

function Outline({ chapter, slot, done, onGo }: { chapter: ChapterContent; slot: Slot; done: (s: number) => boolean; onGo: ((s: number) => void) | null }) {
  return (
    <aside className="qa-outline" aria-label="Plan du chapitre">
      <p className="qa-section-label">Plan du chapitre</p>
      <ol>
        {chapter.sections.map((section, s) => (
          <li key={section.id} data-current={s === slot.section && slot.kind !== 'chapter_end' ? 'true' : undefined}
            data-done={done(s) ? 'true' : undefined}>
            <span className="qa-outline-mark" aria-hidden="true">{done(s) && <Icon name="check" size={12} strokeWidth={3} />}</span>
            {onGo && done(s) && s !== slot.section
              ? <button type="button" onClick={() => onGo(s)} title="Revenir à cette section">{section.titre}</button>
              : <span>{section.titre}</span>}
          </li>
        ))}
      </ol>
      <Reminder chapter={chapter} slot={slot} />
      <dl className="qa-touches" aria-label="Au clavier">
        <div><dt><kbd>Entrée</kbd></dt><dd>valider, continuer</dd></div>
        <div><dt><kbd>←</kbd></dt><dd>carte précédente</dd></div>
        <div><dt><kbd>L</kbd></dt><dd>le cours en texte</dd></div>
      </dl>
    </aside>
  );
}

/** Above the card, at the start of the chapter or of a section: what can be said known, or what was missed. */
function KnownBar({ aside, chapter, onResume, onSection, reserve, missed }: {
  aside: boolean; chapter: KnownChoice[] | null; onResume: () => void; onSection: (() => void) | null; missed: string;
  reserve: boolean;           // the section action may come with the practice file: its place is kept, so that nothing moves
}) {
  if (!aside && !chapter && !onSection && !missed && !reserve) return null;
  return (
    <div className="qa-knownbar">
      {aside && (
        <div className="qa-notice-neutral qa-notice-row">
          <span className="flex-1">Chapitre mis de côté{'\u202f'}: connu, non vérifié.</span>
          <button type="button" className="qa-btn qa-btn-secondary qa-btn-small" onClick={onResume} data-action="reprendre-chapitre">Reprendre</button>
        </div>
      )}
      {chapter && <Known label="Je connais déjà ce chapitre" action="connais-chapitre" choices={chapter} />}
      {(onSection || reserve) && (
        <button type="button" className="qa-btn qa-btn-quiet qa-known-toggle" onClick={onSection ?? undefined}
          data-action={onSection ? 'connais-section' : undefined} aria-hidden={!onSection || undefined} style={onSection ? undefined : { visibility: 'hidden' }}
          title="Trois questions sur ses notions : toutes justes, ses cartes sont passées">
          Je connais cette section<span className="qa-known-more">{' '}· {PER_SECTION} questions</span>
        </button>
      )}
      {missed && <p className="qa-notice-neutral" data-section-missed="true"><Icon name="pin" size={18} /><span>À travailler ici{'\u202f'}: {missed}.</span></p>}
    </div>
  );
}

export function Lesson({ id }: { id: string }) {
  const [, navigate] = useLocation();
  const [chapter, setChapter] = useState<ChapterContent | null>(null);
  const [manifest, setManifest] = useState<Manifest | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [cursor, setCursor] = useState<number | null>(null);
  const [attempt, setAttempt] = useState(0);
  const topBar = useHauteur('--qa-haut');
  const seriesErrors = useRef(new Map<string, boolean>());
  const reopened = useRef<{ key: string; ts: string } | undefined>(undefined);      // the place the lesson was opened at
  const events = useEvents();
  // The edition of this chapter is the one on screen (its file may be older than the manifest, offline).
  const editions = useMemo(() => {
    const out = new Map(editionsOf(manifest));
    if (chapter?.edition !== undefined) out.set(chapter.id, chapter.edition);
    return out;
  }, [manifest, chapter]);
  const progressAll = useMemo(() => (events ? deriveProgress(events, editions) : new Map<string, never>()), [events, editions]);
  const progress = progressAll.get(id);
  const slots = useMemo(() => (chapter ? buildSlots(chapter) : []), [chapter]);

  useEffect(() => {
    let alive = true;
    setChapter(null);
    setCursor(null);
    setError(null);
    Promise.all([loadChapter(id), loadManifest(), getKv<Position>(`pos:${id}`).catch(() => undefined),
      db.events.where('ref_id').startsWith(`${id}.`).toArray().catch(() => [])])
      .then(([c, m, saved, written]) => {
        if (!alive) return;
        const list = buildSlots(c);
        const pos = currentPlace(saved, id, c.edition);       // a place in other cards is not a place in these
        const at = pos ? list.findIndex((slot) => slot.key === pos.key) : -1;
        const past = [...written, ...unsaved().events.filter((event) => event.ref_id?.startsWith(`${id}.`))];
        const open = openingSlot(list, at >= 0 ? at : 0, passedByTest(deriveProgress(past, new Map([[id, c.edition ?? 1]])).get(id)));
        // The place keeps its date, also when a section passed since moves it on.
        reopened.current = pos && at >= 0 ? { key: list[open]!.key, ts: pos.ts } : undefined;
        setManifest(m);
        setChapter(c);
        setCursor(open);
        preloadManip(c);
        openFiles(c);
        // Once the lesson is shown, keep the rest of the chapter for offline use (reviews, practice, figures).
        window.setTimeout(() => { void keepChapters([id]); }, 3000);
      })
      .catch((e: unknown) => { if (alive) setError(e instanceof Error ? e.message : 'Ce chapitre est introuvable.'); });
    return () => { alive = false; };
  }, [id, attempt]);

  const slot = cursor !== null ? slots[cursor] ?? null : null;
  const learner = useMemo(() => deriveLearner(events ?? []), [events]);

  // « Je connais cette section »: offered at its first card when three questions of its notions can be asked. They come
  // from the practice file, kept offline with the lesson; without it, nothing is offered.
  const [practice, setPractice] = useState<ChapterPractice | null>(null);
  const [test, setTest] = useState<SectionPaper | null>(null);
  const [testedElsewhere, setTestedElsewhere] = useState<number | null>(null);      // the section on screen, whose test closed by itself
  useEffect(() => setTestedElsewhere(null), [chapter, cursor]);
  const [asideNow, setAsideNow] = useState(false);
  useEffect(() => {
    let alive = true;
    setPractice(null);
    setTest(null);
    setAsideNow(false);
    // A large file: the first card is on screen before it is asked for.
    const timer = window.setTimeout(() => {
      if (chapter) loadPractice(chapter.id).then((p) => { if (alive) setPractice(p); }).catch(() => undefined);
    }, PRACTICE_AFTER_MS);
    return () => {
      alive = false;
      window.clearTimeout(timer);
    };
  }, [chapter]);
  const sectionStart = useMemo((): { tentative: number; pools: Map<string, string[]> } | null => {
    if (!chapter || !manifest || !slot || slot.kind !== 'card' || slot.index !== 0 || isSummary(chapter, slot.section)) return null;
    const part = chapter.sections[slot.section]!;
    const past = learner.sections.get(`${chapter.id}.${part.id}`);
    // Missed once: the section is to be done, its first card says why. Done or passed: nothing to test.
    if ((past && !past.passed && past.edition === chapter.edition) || openCards(chapter, slot.section, progress).length === 0) return null;
    const pools = new Map((findChapter(manifest, chapter.id)?.chapter.notions ?? []).map((n) => [n.id, n.pool]));
    const questions = new Set(part.cards.flatMap((card) => pools.get(card.kp) ?? []).map((item) => item.split('/')[0]));
    return questions.size >= PER_SECTION ? { tentative: (past?.tests ?? 0) + 1, pools } : null;
  }, [chapter, manifest, learner, slot, progress]);
  const sectionTest = useMemo((): SectionPaper | null => {
    if (!chapter || !practice || !slot || !sectionStart) return null;
    const { tentative, pools } = sectionStart;
    const questions = drawSectionTest(chapter, slot.section, practice, pools, (item) => learner.items.get(item)?.last ?? null, tentative);
    return questions ? { section: slot.section, tentative, questions } : null;
  }, [chapter, practice, learner, slot, sectionStart]);
  // Its place is kept from the first display of the card, when the file was still to come.
  const awaited = useRef<string | null>(null);
  if (sectionStart && !practice && slot) awaited.current = slot.key;

  // Keep the exact place (and the last chapter opened) on the device.
  const keepPlace = useCallback((place: Slot) => {
    if (!chapter) return;
    const section = chapter.sections[place.section];
    // Opening the lesson where it was left is not a newer place: its date stays (another device may be further).
    if (reopened.current?.key !== place.key) reopened.current = undefined;
    const position: Position = {
      key: place.key, section: place.section, index: place.index, sections: chapter.sections.length,
      cards: section?.cards.length ?? 0, section_title: section?.titre ?? '', edition: chapter.edition,
      ts: reopened.current?.ts ?? new Date().toISOString(),
    };
    void setKv(`pos:${chapter.id}`, position).catch(() => undefined);
    void setKv('last-chapter', { id: chapter.id, ts: position.ts }).catch(() => undefined);
  }, [chapter]);
  useEffect(() => { if (slot) keepPlace(slot); }, [slot, keepPlace]);
  useEffect(() => { window.scrollTo({ top: 0 }); }, [chapter, slot, test, asideNow]);

  // A hairline under the top bar once the card scrolls beneath it.
  const [scrolled, setScrolled] = useState(false);
  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 4);
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
    return () => window.removeEventListener('scroll', onScroll);
  }, []);

  // The previous slot that was shown: cards reached only after an error are skipped when they were.
  const previous = useMemo(() => {
    if (cursor === null) return null;
    for (let k = cursor - 1; k >= 0; k -= 1) {
      const candidate = slots[k]!;
      if (candidate.kind === 'card' && candidate.card?.only_if_error) {
        const record = progress?.cards.get(candidate.card.id);
        if (!record || record.skipped) continue;
      }
      return k;
    }
    return null;
  }, [cursor, slots, progress]);
  const back = useCallback(() => { if (previous !== null) setCursor(previous); }, [previous]);

  // L: reading mode; flèche gauche: previous card.
  useEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      const tag = (event.target as HTMLElement | null)?.tagName;
      if (tag === 'INPUT' || tag === 'TEXTAREA' || event.ctrlKey || event.metaKey || event.altKey || event.defaultPrevented) return;
      if (event.key === 'l' || event.key === 'L') {
        event.preventDefault();
        navigate(`/lecon/${id}/texte`);
      } else if (event.key === 'ArrowLeft' && previous !== null && test === null) {
        event.preventDefault();
        back();
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [id, navigate, previous, back, test]);

  const reviewable = useMemo(() => {
    const out = new Set<string>();
    for (const module of manifest?.modules ?? []) {
      for (const info of module.chapitres) for (const notion of info.notions ?? []) if (notion.pool.length > 0) out.add(notion.id);
    }
    return out;
  }, [manifest]);

  // A program put off, opened again from the end of the section or of the chapter: that end comes back after it.
  const cameFrom = useRef<{ card: number; end: number } | null>(null);
  const openCard = useCallback((cardId: string) => {
    const at = slots.findIndex((candidate) => candidate.kind === 'card' && candidate.card?.id === cardId);
    if (at < 0 || cursor === null) return;
    cameFrom.current = { card: at, end: cursor };
    setCursor(at);
  }, [slots, cursor]);

  const advance = useCallback((info?: NextInfo) => {
    if (!chapter || cursor === null) return;
    const from = cameFrom.current;
    cameFrom.current = null;
    if (from !== null && from.card === cursor) {
      setCursor(from.end);
      return;
    }
    const here = slots[cursor];
    if (here?.card && here.card.kind === 'serie') seriesErrors.current.set(here.card.id, !!info?.hadError);
    let next = cursor + 1;
    while (next < slots.length) {
      const candidate = slots[next]!;
      if (candidate.kind === 'card' && candidate.card?.only_if_error) {
        const serie = serieOf(chapter, candidate.card.id);
        const local = serie ? seriesErrors.current.get(serie.id) : undefined;
        const fromLog = serie ? (progress?.cards.get(serie.id)?.errors ?? 0) > 0 : false;
        const hadError = local ?? fromLog;
        if (!hadError) {
          void append(cardSkipped({ id: candidate.card.id, edition: chapter.edition }, 'serie_reussie'));
          next += 1;
          continue;
        }
      }
      break;
    }
    setCursor(Math.min(next, slots.length - 1));
  }, [chapter, cursor, slots, progress]);

  if (error) return <LoadError message={error} onRetry={() => setAttempt((n) => n + 1)} />;
  if (!chapter || !slot || !manifest) {
    return (
      <div className="qa-lesson" aria-busy="true">
        <div className="qa-stage pt-20"><div className="qa-skeleton h-72" /></div>
      </div>
    );
  }

  const section = chapter.sections[slot.section];
  const entry = findChapter(manifest, chapter.id);
  const fromSearch = searchOf(chapter.id) !== null;
  const meta = entry ? `${plural(entry.chapter.n_cards, 'carte')} · ${aboutDuration(chapter.duree_min)}` : undefined;
  const sectionDone = (s: number) => {
    if (s < slot.section || slot.kind === 'chapter_end') return true;
    const ids = chapter.sections[s]?.cards.map((card) => card.id) ?? [];
    return ids.length > 0 && ids.every((cardId) => {
      const record = progress?.cards.get(cardId);
      return record ? record.done || record.skipped : false;
    });
  };
  // Passed: the lesson goes on after the section, and the place kept is already there when the result is shown.
  const afterSection = (s: number) => {
    setTest(null);
    setCursor(slotAfter(slots, s));
  };
  // Known by a test handed in elsewhere: after it, or further if the student went on there.
  const goAfter = async (s: number) => {
    const place = await getKv<Position>(`pos:${id}`).catch(() => undefined);
    setCursor(Math.max(slotAfter(slots, s), slots.findIndex((candidate) => candidate.key === place?.key)));
  };
  const work = workOf(manifest, progressAll, learner);
  const isAside = setAside(learner, chapter.id);
  const knownElsewhere = testedElsewhere !== null && learner.sections.get(`${chapter.id}.${chapter.sections[testedElsewhere]!.id}`)?.passed === true;
  // At the first card of a section still to do: its notions missed by its own test, by the quiz or by a module test.
  const missedHere = (): string => {
    if (slot.kind !== 'card' || slot.index !== 0 || !section || openCards(chapter, slot.section, progress).length === 0) return '';
    const tested = learner.sections.get(`${chapter.id}.${section.id}`);
    const here = new Set(section.cards.map((card) => card.kp));
    const kps = [tested && tested.edition === chapter.edition ? tested.missed : null, ...toTeach(learner, missOf(learner, chapter.id)).filter((kp) => here.has(kp))];
    return [...new Set(kps.map((kp) => (kp ? notionTitle(chapter, kp) : '')))].filter(Boolean).join(' ; ');
  };
  const counter = asideNow || test ? '' : slot.kind === 'card' && section ? `${slot.index + 1} / ${section.cards.length}` : '';
  const sub = slot.kind === 'mission' ? 'Mission du chapitre'
    : slot.kind === 'chapter_end' ? chapter.titre : section?.titre ?? '';

  // On a card, « Précédente » is beside the main button, under the thumb; elsewhere it stays in the bar.
  const below = previous !== null && !test && !asideNow && ['card', 'mission', 'mission_return'].includes(slot.kind);

  let body;
  if (asideNow) {
    body = <AsideEnd chapter={chapter} next={nextOf(work, chapter.id)} onResume={() => {
      void append(chapterResumed(chapter.id, 'chapitre'));
      setAsideNow(false);
    }} />;
  } else if (test && practice && entry) {
    body = <SectionTest key={test.section} chapter={chapter} info={entry.chapter} paper={test} practice={practice} progress={progress}
      given={learner.sections.get(`${chapter.id}.${chapter.sections[test.section]!.id}`)?.tests ?? 0}
      onKnown={() => keepPlace(slots[slotAfter(slots, test.section)]!)} onPassed={() => afterSection(test.section)} onStart={() => setTest(null)}
      onElsewhere={() => {
        setTest(null);
        setTestedElsewhere(test.section);
      }} />;
  } else if (slot.kind === 'section_end') {
    body = <SectionEnd key={slot.key} chapter={chapter} entry={entry} section={slot.section} quiz={entry?.chapter.has_quiz ?? false} progress={progress} onNext={() => advance()} onOpen={openCard} />;
  } else if (slot.kind === 'chapter_end') {
    body = (
      <ChapterEnd key={slot.key} chapter={chapter} progress={progress} next={nextOf(work, chapter.id)}
        entry={entry} onRestart={() => setCursor(0)} onOpen={openCard} />
    );
  } else if (slot.kind === 'mission_return' && slot.card) {
    body = (
      <MissionReturnCard key={slot.key} chapter={chapter} card={slot.card} domains={manifest.domains}
        earlier={progress?.mission ?? null} onNext={advance} />
    );
  } else if (slot.card) {
    body = <CardView key={slot.key} chapter={chapter} card={slot.card} domains={manifest.domains} onNext={advance} meta={meta} />;
  }

  return (
    <div className="qa-lesson" data-slot={slot.kind} style={entry ? inkOf(entry.module.domain) : undefined}>
      <div className="qa-lessonbar" ref={topBar} data-scrolled={scrolled ? 'true' : undefined}>
        <div className="qa-lessonbar-inner">
          <Link href={fromSearch ? '/cours' : '/'} className="qa-icon-btn" aria-label={fromSearch ? 'Fermer la leçon et revenir aux résultats' : 'Fermer la leçon'}><Icon name="close" size={22} /></Link>
          <Segments chapter={chapter} slot={slot} />
          {counter && <span className="qa-lesson-compte qa-num" aria-hidden="true">{counter}</span>}
          <Link href={`/lecon/${chapter.id}/texte`} className="qa-icon-btn" aria-label="Lire le cours en continu (L)"
            title="Lecture continue (L)"><Icon name="book" size={21} /></Link>
        </div>
        <div className="qa-lesson-sub">
          <span>{sub !== chapter.titre && <span className="qa-fil">{chapter.titre}</span>}{sub}</span>
          <span className="qa-lesson-sub-end">
            {previous !== null && !test && !asideNow && !below && (
              <button type="button" className="qa-back" onClick={back} title="Carte précédente (flèche gauche)">
                <Icon name="arrow-left" size={15} strokeWidth={2} />Précédente
              </button>
            )}
            <span className="qa-num">{counter}</span>
          </span>
        </div>
      </div>
      <div className="qa-lesson-body">
        <ReviewableContext.Provider value={reviewable}>
        <BackContext.Provider value={below ? back : null}>
          <div className="qa-stage">
            {testedElsewhere !== null && !asideNow && !test && (
              <SectionTestedElsewhere passed={knownElsewhere} onNext={() => void goAfter(testedElsewhere)} />
            )}
            {cursor === 0 && !asideNow && !test && entry?.module.relu === false && <p className="qa-hint mb-3" data-relu="non">Chapitre contrôlé par programme, pas encore relu.</p>}
            {!asideNow && !test && !knownElsewhere && <ResumeOffer chapterId={chapter.id} slots={slots} cursor={cursor ?? 0} onGo={setCursor} />}
            {events !== undefined && !asideNow && !test && (
              <KnownBar aside={isAside && cursor === 0} chapter={cursor === 0 && !isAside && !understood(learner, chapter.id)
                ? chapterChoices(chapter.id, entry?.chapter.has_quiz ?? false, quizOpensAt(learner, chapter.id, manifest.quiz_delais_h, new Date()), () => { void append(chapterSetAside(chapter.id, 'chapitre')); setAsideNow(true); }) : null}
                onResume={() => void append(chapterResumed(chapter.id, 'chapitre'))}
                onSection={sectionTest ? () => setTest(sectionTest) : null} reserve={sectionStart !== null && awaited.current === slot.key} missed={missedHere()} />
            )}
            {body}
            {!test && !asideNow && <Reminder chapter={chapter} slot={slot} below />}
          </div>
        </BackContext.Provider>
        </ReviewableContext.Provider>
        <Outline chapter={chapter} slot={slot} done={sectionDone}
          onGo={test || asideNow ? null : (s) => setCursor(slots.findIndex((candidate) => candidate.kind === 'card' && candidate.section === s))} />
      </div>
    </div>
  );
}
