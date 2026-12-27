// Where the student is in a learning path (docs/quant_academy/V2.md §3.4, parcours.toml): the module he is on, the
// hours left, the weeks at his pace, the modules written and the next ones to come; and the paths to choose from. Pure
// functions of the manifest and of what is left of each chapter.

import type { Manifest, ModuleInfo, ParcoursInfo } from '../content/types';

export interface PathStatus {
  total: number;              // modules in the path
  position: number;           // 1-based rank of the module he is on; `total` once everything is finished
  current: ModuleInfo | null; // that module (null once everything is finished)
  waits: boolean;             // no lesson left: `current` is the first module to come, not the one he works on
  done: number;               // modules with nothing left; the ones not written yet are never counted
  before: number;             // modules not written yet that come before `current` in the path
  hours: number;              // hours left, estimated (module hours of the catalogue)
  written: ModuleInfo[];      // modules with at least one chapter in cards, in the order of the path
  coming: ModuleInfo[];       // the next modules not written yet, at most UPCOMING
}

/** How many modules to come are announced. */
export const UPCOMING = 3;

export function hasLessons(module: ModuleInfo): boolean {
  return module.chapitres.some((chapter) => chapter.n_cards > 0);
}

/** `left`: what remains of a chapter, between 0 (done, understood or set aside) and 1 (nothing done). */
export function pathStatus(m: Manifest, path: ParcoursInfo, left: (chapterId: string) => number): PathStatus {
  const byId = new Map(m.modules.map((module) => [module.id, module]));
  const modules = path.modules.map((id) => byId.get(id)).filter((module): module is ModuleInfo => module !== undefined);
  // A chapter weighs its duration; one without cards yet is whole.
  const share = (module: ModuleInfo): number => {
    const minutes = module.chapitres.reduce((sum, c) => sum + c.duree_min, 0);
    if (!hasLessons(module) || minutes <= 0) return 1;
    return module.chapitres.reduce((sum, c) => sum + c.duree_min * (c.n_cards > 0 ? left(c.id) : 1), 0) / minutes;
  };
  const shares = modules.map(share);
  // The module he is on: the first one with a lesson left; once every lesson written is done, the first to come.
  const open = modules.findIndex((module) => module.chapitres.some((c) => c.n_cards > 0 && left(c.id) > 0));
  const at = open >= 0 ? open : shares.findIndex((value) => value > 0);
  return {
    total: modules.length,
    position: at < 0 ? modules.length : at + 1,
    current: at < 0 ? null : modules[at]!,
    waits: open < 0,
    done: shares.filter((value) => value <= 0).length,
    before: open < 0 ? 0 : modules.slice(0, open).filter((module) => !hasLessons(module)).length,
    hours: modules.reduce((sum, module, k) => sum + module.heures * shares[k]!, 0),
    written: modules.filter(hasLessons),
    coming: modules.filter((module) => !hasLessons(module)).slice(0, UPCOMING),
  };
}

/** Hours shown for a long estimate: to the hour under 100, to the ten above. */
export function roundHours(hours: number): number {
  return hours >= 100 ? Math.round(hours / 10) * 10 : Math.round(hours);
}

/** One line of the choice of a path (Moi). */
export interface PathChoice {
  id: string;
  titre: string;
  modules: number;
  hours: number;              // hours of the whole path, estimated
  written: number;            // modules with at least one lesson
  lessons: number;            // lessons written
}

export interface PathGroup {
  groupe: string;             // '' for paths without a group
  paths: PathChoice[];
}

function choiceOf(id: string, titre: string, modules: readonly ModuleInfo[]): PathChoice {
  return {
    id, titre, modules: modules.length,
    hours: modules.reduce((sum, module) => sum + module.heures, 0),
    written: modules.filter(hasLessons).length,
    lessons: modules.reduce((sum, module) => sum + module.chapitres.filter((c) => c.n_cards > 0).length, 0),
  };
}

/** The paths to choose from, by group, in the order of parcours.toml. A path not published yet is left out, unless it is
 * the one followed. */
export function pathGroups(m: Manifest, chosen: string): PathGroup[] {
  const byId = new Map(m.modules.map((module) => [module.id, module]));
  const out: PathGroup[] = [];
  for (const path of m.parcours ?? []) {
    if (path.publie === false && path.id !== chosen) continue;
    const modules = path.modules.map((id) => byId.get(id)).filter((module): module is ModuleInfo => module !== undefined);
    const choice = choiceOf(path.id, path.titre, modules);
    const group = out.find((g) => g.groupe === (path.groupe ?? ''));
    if (group) group.paths.push(choice); else out.push({ groupe: path.groupe ?? '', paths: [choice] });
  }
  return out;
}

/** « Tout le programme » : every module of the catalogue. */
export function wholeChoice(m: Manifest, id: string): PathChoice {
  return choiceOf(id, 'Tout le programme', m.modules);
}

/** True when the path of the settings is neither `whole` nor a path of this content: withdrawn since, or chosen in a newer
 * version of the app on another device. The app then follows the whole program, and says so. */
export function pathLost(m: Manifest, parcours: string, whole: string): boolean {
  return parcours !== whole && (m.parcours ?? []).length > 0 && !(m.parcours ?? []).some((path) => path.id === parcours);
}
