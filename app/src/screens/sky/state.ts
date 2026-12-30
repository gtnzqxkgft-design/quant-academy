// What the sky shows for each module, derived from the progress log only (V2.md §5, synthèse §2.5 and
// §2.9): nothing is lit at the start, and a star lights up only with verified mastery.
//
//   pas encore rédigé   the module has no lesson yet (a « fiche »)
//   pas commencé        lessons exist, nothing done
//   commencé            cards answered, but no notion acquired yet (not lit)
//   allumée en partie   some notions acquired (2 clean successes in a row on new variants); the light
//                       of the star is the share of its notions acquired
//   allumée             every chapter of the module written, every notion acquired and every chapter
//                       « compris » (its quiz, or its part of a module test, passed): the v2 stand-in for the
//                       module exam, which stays in v1
//   brillante           the same, and every notion solid (a clean review at least 7 days later)
// A module written in part never goes past « allumée en partie », and its light counts the chapters not
// written yet (2 chapters of 5 written and mastered: 40 %).
//
// A chapter set aside (« Connu, non vérifié ») lights nothing: it is only no longer offered.
//
// Near goals (« 3 cartes avant de finir … », « 2 notions encore à acquérir dans … ») rather than a far
// counter: goal gradient (Kivetz 2006), synthèse §2.9.

import type { ChapterContent, ChapterInfo, Manifest, ModuleInfo, ParcoursInfo } from '../../content/types';
import { chapterShare, lessonDone, type ChapterProgress } from '../../store/derive';
import { setAside, understoodBy, type LearnerState } from '../../store/learner';
import { plural, shortTitle } from '../../ui/format';

export type StarLevel = 'redaction' | 'eteinte' | 'commencee' | 'partielle' | 'allumee' | 'brillante';

export interface ChapterState {
  info: ChapterInfo;
  index: number;              // 1-based, in its module
  done: number;               // cards done
  share: number;              // between 0 and 1
  started: boolean;
  finished: boolean;          // every card answered (« étudié »), or understood without them
  compris: boolean;           // quiz passed (v1 threshold), or its part of a module test
  by: 'quiz' | 'test' | null; // what proved it
  aside: boolean;             // « Connu, non vérifié »: not offered any more
  notions: number;
  acquired: number;           // notions acquired or solid
  solid: number;
  lastTs: string | null;
}

export interface StarState {
  id: string;
  level: StarLevel;
  written: boolean;
  started: boolean;
  notions: number;
  acquired: number;
  solid: number;
  light: number;              // share of notions acquired or solid, times the share of chapters written
  bright: number;             // share of notions solid, the same way
  complete: boolean;          // every chapter of the module has cards
  compris: number;            // chapters understood
  chapters: ChapterState[];   // chapters that have cards
  lastTs: string | null;      // last answer in one of its chapters
}

export interface NextStep {
  href: string;
  label: 'Commencer' | 'Continuer' | 'Vérifier';
  hint: string;
  chapter: ChapterState;
}

export interface Goal {
  text: string;
  /** A second, quieter line. */
  detail?: string;
  href: string | null;
  star: string | null;
  kind: 'cartes' | 'quiz' | 'notions' | 'premiere';
  /** For a « cartes » goal: the chapter, so its open section can name a nearer goal. */
  chapter?: string;
}

/** The first section of a chapter that still has a card to do, and how many (the same reading as « Aujourd'hui »). */
export function openSection(chapter: ChapterContent, progress: ChapterProgress | undefined):
  { titre: string; left: number; index: number; total: number } | null {
  const pending = (card: ChapterContent['sections'][number]['cards'][number]): boolean => !card.only_if_error
    && !(card.kind === 'mission' ? progress?.mission != null
      : progress?.cards.get(card.id)?.done || progress?.cards.get(card.id)?.skipped);
  for (let i = 0; i < chapter.sections.length; i += 1) {
    const section = chapter.sections[i]!;
    const left = section.cards.filter(pending).length;
    if (left > 0) return { titre: section.titre, left, index: i + 1, total: chapter.sections.length };
  }
  return null;
}

/** A « cartes » goal brought down to the open section of its chapter. */
export function sectionGoalText(goal: Goal, chapterTitle: string, open: ReturnType<typeof openSection>): Goal {
  if (goal.kind !== 'cartes' || !open || open.total < 2) return goal;
  return {
    ...goal,
    text: `${plural(open.left, 'carte')} avant de finir «\u00a0${open.titre}\u00a0»`,
    detail: `${chapterTitle} · section ${open.index} sur ${open.total}`,
  };
}

const isAcquired = (level: string | undefined): boolean => level === 'acquise' || level === 'solide';

function chapterState(info: ChapterInfo, index: number, progress: ChapterProgress | undefined,
  learner: LearnerState | undefined): ChapterState {
  const share = chapterShare(progress, info.n_cards);
  let acquired = 0;
  let solid = 0;
  let seen = false;
  for (const notion of info.notions) {
    const state = learner?.notions.get(notion.id);
    if (state) seen = true;
    if (isAcquired(state?.level)) acquired += 1;
    if (state?.level === 'solide') solid += 1;
  }
  const done = progress?.done ?? 0;
  const by = learner ? understoodBy(learner, info.id) : null;
  const compris = by !== null;
  return {
    info, index, done, share,
    started: done > 0 || progress?.mission != null || seen || compris,
    finished: lessonDone(progress, info.n_cards, compris),
    compris, by,
    aside: learner ? setAside(learner, info.id) : false,
    notions: info.notions.length, acquired, solid,
    lastTs: progress?.last_ts ?? null,
  };
}

export function starState(module: ModuleInfo, learner: LearnerState | undefined,
  progress: ReadonlyMap<string, ChapterProgress>): StarState {
  const chapters: ChapterState[] = [];
  module.chapitres.forEach((info, k) => {
    if (info.n_cards > 0) chapters.push(chapterState(info, k + 1, progress.get(info.id), learner));
  });
  const written = chapters.length > 0;
  const notions = chapters.reduce((n, c) => n + c.notions, 0);
  const acquired = chapters.reduce((n, c) => n + c.acquired, 0);
  const solid = chapters.reduce((n, c) => n + c.solid, 0);
  const started = chapters.some((c) => c.started);
  const complete = written && chapters.length === module.chapitres.length;
  const compris = chapters.filter((c) => c.compris).length;
  const verified = complete && compris === chapters.length;
  let level: StarLevel;
  if (!written) level = 'redaction';
  else if (acquired === 0) level = started ? 'commencee' : 'eteinte';
  else if (acquired < notions || !verified) level = 'partielle';
  else level = solid >= notions ? 'brillante' : 'allumee';
  const lastTs = chapters.reduce<string | null>((t, c) => (c.lastTs && (!t || c.lastTs > t) ? c.lastTs : t), null);
  const writtenShare = module.chapitres.length > 0 ? chapters.length / module.chapitres.length : 0;
  return {
    id: module.id, level, written, started, notions, acquired, solid, complete, compris,
    light: notions > 0 ? (acquired / notions) * writtenShare : 0,
    bright: notions > 0 ? (solid / notions) * writtenShare : 0,
    chapters, lastTs,
  };
}

export function skyStates(manifest: Manifest, learner: LearnerState | undefined,
  progress: ReadonlyMap<string, ChapterProgress>): Map<string, StarState> {
  return new Map(manifest.modules.map((m) => [m.id, starState(m, learner, progress)]));
}

export function isLit(state: StarState | undefined): boolean {
  return state !== undefined && (state.level === 'allumee' || state.level === 'brillante');
}

export type ModuleStatus = 'redaction' | 'attente' | 'disponible' | 'en-cours' | 'a-revoir' | 'maitrise';
export const STATUS_WORDS: Record<ModuleStatus, string> = {
  redaction: 'Pas encore rédigé', attente: 'Prérequis à voir', disponible: 'Disponible', 'en-cours': 'En cours', 'a-revoir': 'À revoir', maitrise: 'Maîtrisé',
};

/** Behind him, proved or not: a module lit up, or whose every chapter is understood or set aside. */
export function passed(state: StarState | undefined): boolean {
  return isLit(state) || (state !== undefined && state.complete && state.chapters.every((c) => c.compris || c.aside));
}

/** One word for a module: what to do with it now. A review due comes first, even on a module mastered. */
export function moduleStatus(state: StarState, prereqs: readonly string[], states: ReadonlyMap<string, StarState>, due = 0): ModuleStatus {
  if (!state.written) return 'redaction';
  if (due > 0) return 'a-revoir';
  if (isLit(state)) return 'maitrise';
  if (state.started) return 'en-cours';
  return prereqs.every((id) => passed(states.get(id))) ? 'disponible' : 'attente';
}

/** Reviews due today, by module. */
export function dueByModule(entries: readonly { chapter: string }[]): Map<string, number> {
  const out = new Map<string, number>();
  for (const { chapter } of entries) {
    const module = chapter.split('.')[0]!;
    out.set(module, (out.get(module) ?? 0) + 1);
  }
  return out;
}

/** The state in words (for the sheet, the list and screen readers). */
export function levelWords(state: StarState): string {
  switch (state.level) {
    case 'redaction':
      return 'Pas encore rédigé';
    case 'eteinte':
      return state.chapters.every((c) => c.aside) ? 'Connu, non vérifié' : 'Pas commencé';
    case 'commencee':
      return state.compris > 0
        ? `${plural(state.compris, 'chapitre compris', 'chapitres compris')} sur ${state.chapters.length}, aucune notion encore acquise`
        : 'Commencé, aucune notion encore acquise';
    case 'partielle': {
      const total = state.chapters.length;
      let text = `Allumée en partie : ${plural(state.acquired, 'notion acquise', 'notions acquises')} sur ${state.notions}`
        + (state.solid > 0 ? `, dont ${plural(state.solid, 'solide')}` : '');
      if (state.acquired >= state.notions && state.compris < total) {
        text += `, ${plural(total - state.compris, 'quiz', 'quiz')} de chapitre encore à réussir`;
      }
      if (!state.complete) text += '\u202f; le module n\'est pas encore entièrement rédigé';
      return text;
    }
    case 'allumee':
      return 'Allumée : toutes ses notions sont acquises et tous ses chapitres compris'
        + (state.solid > 0 ? ` (${plural(state.solid, 'notion solide', 'notions solides')} sur ${state.notions})` : '');
    case 'brillante':
      return 'Brillante : toutes ses notions sont solides et tous ses chapitres compris';
  }
}

/** Short state of a chapter, for its line in the sheet. */
export function chapterWords(c: ChapterState): string {
  const parts: string[] = [];
  if (c.compris) parts.push(`Compris, ${c.by === 'test' ? 'test' : 'quiz'} réussi`);
  else if (c.aside) parts.push('Connu, non vérifié');
  else if (c.finished) parts.push('Leçon terminée');
  else if (c.done > 0) parts.push(`${c.done} sur ${plural(c.info.n_cards, 'carte')}`);
  else parts.push(plural(c.info.n_cards, 'carte'));
  if (c.acquired > 0) parts.push(`${plural(c.acquired, 'notion acquise', 'notions acquises')} sur ${c.notions}`);
  return parts.join(' · ');
}

/** Where « Commencer » or « Continuer » leads: the first lesson not finished, else the practice and the
 * quiz of the first chapter not yet understood, else the test of the chapters set aside; null when everything
 * is done. */
export function nextStep(state: StarState): NextStep | null {
  const lesson = state.chapters.find((c) => !c.finished && !c.aside);
  if (lesson) {
    return {
      href: `/lecon/${lesson.info.id}`, label: state.started ? 'Continuer' : 'Commencer', chapter: lesson,
      hint: lesson.started ? `Leçon «\u00a0${lesson.info.titre}\u00a0», ${plural(lesson.info.n_cards - lesson.done, 'carte')} à faire`
        : `Leçon «\u00a0${lesson.info.titre}\u00a0»`,
    };
  }
  const quiz = state.chapters.find((c) => !c.compris && c.info.has_quiz && !c.aside);
  if (quiz) return { href: `/pratique/${quiz.info.id}`, label: 'Continuer', chapter: quiz, hint: `Pratique et quiz de «\u00a0${quiz.info.titre}\u00a0»` };
  const aside = state.chapters.filter((c) => c.aside && c.info.has_quiz);
  if (aside.length > 0) return { href: `/test/${state.id}`, label: 'Vérifier', chapter: aside[0]!, hint: `Le test du module\u202f: ${plural(aside.length, 'chapitre')} non ${aside.length > 1 ? 'vérifiés' : 'vérifié'}` };
  return null;
}

/** Modules in the order lessons are offered: the path followed, else the manifest. */
function inOrder(manifest: Manifest, path: ParcoursInfo | null): ModuleInfo[] {
  if (!path) return manifest.modules;
  const byId = new Map(manifest.modules.map((m) => [m.id, m]));
  return path.modules.map((id) => byId.get(id)).filter((m): m is ModuleInfo => m !== undefined);
}

/** The module the student is on: the chapter opened last, else the one answered last, else the next one of the path
 * followed (or of the manifest): the first with a lesson left, then the first not written yet, as on the home page.
 * A module set aside as a whole is behind him: he is not there any more. */
export function currentStar(manifest: Manifest, states: ReadonlyMap<string, StarState>, lastChapter: string | null,
  path: ParcoursInfo | null = null): string | null {
  const chaptersOf = (id: string) => states.get(id)?.chapters ?? [];
  const behind = (id: string) => chaptersOf(id).length > 0 && chaptersOf(id).every((c) => c.aside);
  if (lastChapter) {
    const module = manifest.modules.find((m) => m.chapitres.some((c) => c.id === lastChapter));
    if (module && !behind(module.id)) return module.id;
  }
  let best: StarState | null = null;
  for (const state of states.values()) if (state.lastTs && !behind(state.id) && (!best || state.lastTs > best.lastTs!)) best = state;
  if (best) return best.id;
  const order = inOrder(manifest, path);
  const written = (m: ModuleInfo) => m.chapitres.some((c) => c.n_cards > 0);
  return (order.find((m) => chaptersOf(m.id).some((c) => !c.finished && !c.aside)) ?? order.find((m) => !written(m)) ?? order.find(written))?.id ?? null;
}

/** Proved by its quiz or a module test without its lesson: nothing in it is in progress. */
const provedOnly = (c: ChapterState): boolean => c.compris && c.done === 0;

/** At most three goals, the closest first; never a chapter set aside, nor one proved without its lesson. With a path, the lessons not begun yet come
 * in its order. */
export function nearGoals(manifest: Manifest, states: ReadonlyMap<string, StarState>, lastChapter: string | null,
  path: ParcoursInfo | null = null): Goal[] {
  const goals: Goal[] = [];
  const list = (modules: readonly ModuleInfo[]) => modules
    .flatMap((m) => (states.get(m.id)?.chapters ?? []).filter((c) => !c.aside).map((c) => ({ module: m, c })));
  const all = list(manifest.modules);
  const ordered = path ? list(inOrder(manifest, path)) : all;
  const used = new Set<string>();

  // 1. The chapter in progress (opened last, else answered last): cards left, or its quiz.
  const inProgress = all.filter((e) => e.c.started && !provedOnly(e.c));
  const touched = [...inProgress].sort((a, b) => ((b.c.lastTs ?? '') < (a.c.lastTs ?? '') ? -1 : 1));
  const current = inProgress.find((e) => e.c.info.id === lastChapter) ?? touched[0];
  if (current) {
    const left = current.c.info.n_cards - current.c.done;
    if (!current.c.finished && left > 0) {
      goals.push({ kind: 'cartes', text: `${plural(left, 'carte')} avant de finir «\u00a0${current.c.info.titre}\u00a0»`,
        detail: current.module.titre, href: `/lecon/${current.c.info.id}`, star: current.module.id, chapter: current.c.info.id });
      used.add(current.c.info.id);
    } else if (!current.c.compris && current.c.info.has_quiz) {
      goals.push({ kind: 'quiz', text: `Réussir le quiz de «\u00a0${current.c.info.titre}\u00a0»`,
        detail: 'Le chapitre sera alors compris.', href: `/quiz/${current.c.info.id}`, star: current.module.id });
      used.add(current.c.info.id);
    }
  }

  // 2. The chapters closest to lighting up: fewest notions left to acquire.
  const close = inProgress.filter((e) => e.c.notions > 0 && e.c.acquired < e.c.notions)
    .sort((a, b) => (a.c.notions - a.c.acquired) - (b.c.notions - b.c.acquired)
      || ((b.c.lastTs ?? '') < (a.c.lastTs ?? '') ? -1 : 1));
  for (const e of close) {
    if (goals.length >= 3) break;
    const left = e.c.notions - e.c.acquired;
    goals.push({ kind: 'notions', text: `${plural(left, 'notion')} encore à acquérir dans «\u00a0${e.c.info.titre}\u00a0»`,
      detail: `Pour allumer «\u00a0${shortTitle(e.module.titre)}\u00a0»`,
      href: e.c.finished ? `/pratique/${e.c.info.id}` : `/lecon/${e.c.info.id}`, star: e.module.id });
    used.add(e.c.info.id);
  }

  // 2 bis. Nothing opened yet: the first lesson still to read.
  if (!current) {
    const first = ordered.find((e) => !e.c.finished && e.c.info.n_cards > 0);
    if (first) {
      const left = first.c.info.n_cards - first.c.done;
      goals.push({ kind: 'cartes', text: `${plural(left, 'carte')} avant de finir «\u00a0${first.c.info.titre}\u00a0»`,
        detail: first.module.titre, href: `/lecon/${first.c.info.id}`, star: first.module.id, chapter: first.c.info.id });
    }
  }

  // 3. Before the first star: how a star lights up.
  const anyLit = [...states.values()].some((s) => s.acquired > 0);
  if (!anyLit && goals.length < 3) {
    const first = ordered.find((e) => !e.c.finished) ?? ordered[0];
    goals.push({
      kind: 'premiere',
      text: 'Allumer ta première étoile',
      detail: 'Une notion acquise suffit : deux réponses justes d\'affilée, du premier coup, sans indice, sur des questions jamais vues.',
      href: null,
      star: first?.module.id ?? null,
    });
  }
  return goals.slice(0, 3);
}
