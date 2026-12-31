// Every course on this device, before the network is gone (docs/quant_academy/V2.md §5.2). By itself, a few seconds
// after the opening, one tab at a time, three files at once: the site's list of files (content/fichiers.json) is
// compared with what is kept (kept.ts), and only what is missing or has changed is downloaded, the chapters the
// student needs first in front. Each file is kept as soon as it has arrived and its fingerprint is right: a cut costs the
// files on their way, never the others, and a file that does not come never holds the others back. « Moi » shows the state
// and has the button (CoursesCard.tsx).
//
// By itself only when the network costs nothing: not with the data saver, nor on a very slow network, nor a large
// download on the mobile network. The button passes over that. Loaded after the opening (src/ui/pwa.ts).
//
// Python (src/python/paquet.ts) comes with them, after everything else, or before it when a program waits to be run
// (bringPython).

import { loadManifest, pathChapters, pathOf, lessonChapters } from '../content/loader';
import type { ContentFile, ContentFiles } from '../content/types';
import { db, getKv, requestPersistence } from '../store/db';
import { deriveLearner } from '../store/learner';
import { isFull } from '../store/unsaved';
import { afterChange, appMoved, onApp, updateApp } from '../ui/pwa';
import {
  adoptFormer, canKeep, chapterOf, chaptersOf, clean, complete, engineOf, filesOf, fits, forget, hasEarlier, inTurn, isKept, isSlice, keep, lastList, looksRight,
  nextAppHere, noteList, ownEngine, printOf, readList, room, sizeOf, versions, slicesOf, toolsOf,
} from './kept';
import { pythonOn, setPythonOn } from '../python/paquet';
import { noteMute, wholeFetch, within } from './net';

const SILENT_MS = 20_000;                    // without a single byte received, the network is given up
const AT_ONCE = 3;
const GIVE_UP = 5;                           // that many failures without one file in between: the network is given up for now
const MOBILE_MAX = 20_000_000;               // on the mobile network, more than this waits for the button
const RETRY_S = [30, 120, 300, 900];
const AGAIN_MS = 30 * 60_000;                // the list is asked again when the student comes back after this
const OTHER_TAB_MS = 3_000;
const OTHER_TAB_TRIES = 20;                  // a tab put to sleep in the middle of its work does not hold the others back
const LAST_MS = 1_000;                       // the network once given up, what has already arrived has that long to be written
const APP_MS = 20_000;                       // the button waits that long for a new version of the app
const GIVEN_BACK = 1_000_000;                // on a device really full, left to the answers of the student
const FULL = 'qa-cours-plein';               // in localStorage: the device was really full the last time

/** offline: this device has no network. sans_reponse: nobody answers. page: something answers that is not the courses.
 * partie: the site answers, but not for every file. place: no room left. */
export type CoursesTrouble = 'offline' | 'sans_reponse' | 'page' | 'partie' | 'place';
/** Why nothing is downloaded without being asked: data saver, very slow network, a lot to download on the mobile network. */
export type CoursesWait = 'economie' | 'lent' | 'mobile';

export interface PythonState {
  on: boolean;                               // wanted on this device (the switch of « Moi »)
  total: number;                             // bytes to download, all of it; 0: the site has none, or this browser could not run it
  here: number;                              // of which on this device
  ready: boolean;                            // the one this version of the app starts is all here
  tools: boolean;                            // so are NumPy and pandas
}

export interface CoursesState {
  read: boolean;                             // the device has been looked at
  possible: boolean;                         // this browser can keep the courses
  app: boolean;                              // the app itself opens without the network
  behind: boolean;                           // but not yet in the version that shows these courses
  next: boolean;                             // that version is here, and waits for the next opening
  persisted: boolean | null;                 // the browser promised not to remove them for lack of room; null: it does not say
  total: number;                             // chapters published
  here: number;                              // chapters whose files are all here, in their last version
  older: number;                             // chapters here in an older version, or in part in an older one: they open too
  size: number;                              // bytes on this device
  left: number;                              // bytes to download
  short: number;                             // place: bytes missing on this device (0: the browser does not say)
  checked_at: string | null;                 // the last time the site gave its list
  busy: boolean;
  coming: boolean;                           // busy, and files do arrive
  trouble: CoursesTrouble | null;
  wait: CoursesWait | null;
  python: PythonState;                       // counted in `size` and `left` when it is on
}

let state: CoursesState = {
  read: false, possible: true, app: false, behind: false, next: false, persisted: null, total: 0, here: 0, older: 0, size: 0, left: 0, short: 0,
  checked_at: null, busy: false, coming: false, trouble: null, wait: null, python: { on: true, total: 0, here: 0, ready: false, tools: false },
};
const listeners = new Set<() => void>();

function set(change: Partial<CoursesState>): void {
  state = { ...state, ...change };
  for (const listener of [...listeners]) listener();
}

export const coursesState = (): CoursesState => state;

export function onCourses(listener: () => void): () => void {
  listeners.add(listener);
  return () => { listeners.delete(listener); };
}

class Trouble extends Error {
  constructor(readonly kind: CoursesTrouble, readonly short = 0) { super(kind); }
}
/** The site does not have this file as its list says: it was published again a moment ago (`list`, the new one), or this file
 * is wrong there. */
class Moved extends Error {
  constructor(path: string, readonly list: ContentFiles | null = null) { super(path); }
}

const noAnswer = (): Trouble => new Trouble(navigator.onLine === false ? 'offline' : 'sans_reponse');

// ---- what is here ----------------------------------------------------------------------------------------

type Need = { path: string; file: ContentFile };

const pythonOf = (list: ContentFiles): [string, ContentFile][] => (pythonOn() ? Object.entries(slicesOf(engineOf(list))) : []);

function pythonState(list: ContentFiles, here: ReadonlyMap<string, ReadonlySet<string>>): PythonState {
  const slices = Object.entries(slicesOf(engineOf(list)));
  const weigh = (some: typeof slices): number => some.reduce((sum, [path, file]) => sum + sizeOf(path, file), 0);
  const on = pythonOn();
  return { on, total: weigh(slices), here: weigh(slices.filter(([path, file]) => here.get(path)?.has(file[0]))), ready: on && complete(ownEngine(), here), tools: on && complete(toolsOf(ownEngine()), here) };
}

function count(list: ContentFiles, here: ReadonlyMap<string, ReadonlySet<string>>): Partial<CoursesState> {
  const missing = new Set<string>();                               // chapters with a file not here in its last version
  const absent = new Set<string>();                                // with a file not here at all
  let [size, left] = [0, 0];
  for (const [path, file] of Object.entries(filesOf(list))) {
    if (here.get(path)?.has(file[0])) {
      size += sizeOf(path, file);
      continue;
    }
    left += file[2];
    missing.add(chapterOf(path)!);
    if (!hasEarlier(path, list, here)) absent.add(chapterOf(path)!);
  }
  const chapters = chaptersOf(list);
  const python = pythonState(list, here);
  if (python.on) [size, left] = [size + python.here, left + python.total - python.here];
  return {
    python, total: chapters.length, here: chapters.filter((id) => !missing.has(id)).length,
    older: chapters.filter((id) => missing.has(id) && !absent.has(id)).length, size, left,
  };
}

/** Looks at the device again: what is kept, the app itself, the promise of the browser. */
export async function lookAgain(): Promise<void> {
  if (!('serviceWorker' in navigator) || !await canKeep()) {
    set({ read: true, possible: false });
    return;
  }
  const [{ mine, list, date }, here, app, persisted] = await Promise.all([
    lastList(), versions(),
    navigator.serviceWorker.getRegistration().then((found) => found?.active != null).catch(() => false),
    Promise.resolve(navigator.storage?.persisted?.()).then((value) => value ?? null).catch(() => null),
  ]);
  const newer = mine !== null && list !== null && mine.version !== list.version;
  const next = newer && await nextAppHere(list.version, appMoved());
  set({ read: true, possible: true, app, behind: newer && !next, next, persisted, checked_at: date, ...(list === null ? {} : count(list, here)) });
}

// ---- downloading -----------------------------------------------------------------------------------------

async function ask(path: string): Promise<ArrayBuffer> {
  let response: Response;
  try {
    response = await wholeFetch(new URL(`content/${path}`, location.href), { cache: 'no-cache', redirect: 'manual', priority: 'low' }, SILENT_MS);
  } catch {
    throw noAnswer();
  }
  if (response.status === 404) throw new Moved(path);
  if (response.status >= 500) throw new Trouble('sans_reponse');
  if (!response.ok) throw new Trouble('page');
  return response.arrayBuffer();
}

/** The list of the site, as it is now: the service worker keeps the one of the app, `?a=` passes by it. */
async function askList(): Promise<ContentFiles> {
  const bytes = await ask(`fichiers.json?a=${Date.now()}`).catch((error: unknown) => { throw error instanceof Moved ? new Trouble('page') : error; });
  let value: unknown = null;
  try { value = JSON.parse(new TextDecoder().decode(bytes)); } catch { /* a page of the network */ }
  const list = readList(value);
  if (list === null) throw new Trouble('page');
  noteMute(false);
  await noteList(list, new Date());
  return list;
}

/** The chapters in the order they are useful: the one opened last, those with an answer (their reviews come back), then
 * along the path followed, then the others. */
async function byUse(): Promise<string[]> {
  try {
    const [manifest, last, changes, answered] = await Promise.all([
      loadManifest(), getKv<{ id: string }>('last-chapter'), db.events.where('kind').equals('settings_changed').toArray(),
      db.events.orderBy('ref_id').uniqueKeys(),
    ]);
    const begun = new Set(answered.map((ref) => /^[A-Z]+-\d{3}\.C\d+/.exec(String(ref))?.[0]));
    const path = pathOf(manifest, deriveLearner(changes).settings.parcours);
    const all = lessonChapters(manifest).map((entry) => entry.chapter.id);
    const offered = path === null ? all : pathChapters(manifest, path).map((entry) => entry.chapter.id);
    const from = Math.max(0, offered.indexOf(last?.id ?? ''));
    return [...new Set([...last ? [last.id] : [], ...all.filter((id) => begun.has(id)), ...offered.slice(from), ...offered, ...all])];
  } catch {
    return [];                                                     // any order will do
  }
}

let missed: ReadonlySet<string> = new Set();        // what did not come the last time goes after the rest

function needsOf(list: ContentFiles, here: ReadonlyMap<string, ReadonlySet<string>>, order: readonly string[]): Need[] {
  const place = new Map(order.map((id, k) => [id, k]));
  const rank = (path: string): number => (isSlice(path) ? 2e6 : place.get(chapterOf(path)!) ?? order.length) + (missed.has(path) ? 1e6 : 0);
  return [...Object.entries(filesOf(list)), ...pythonOf(list)].filter(([path, file]) => !here.get(path)?.has(file[0]))
    .map(([path, file]) => ({ path, file })).sort((a, b) => rank(a.path) - rank(b.path));      // stable: the files of a chapter stay together
}

/** Downloads these files, the first ones first, and keeps each one as it arrives: that stays, whatever happens next. A file
 * that does not come is put aside, and asked once more after the others; only a network that gives nothing any more, or a device
 * without room, stops them all. `spare`: nobody asked, so it stops when the network begins to cost something, and says why. */
async function download(needs: readonly Need[], list: ContentFiles, spare: boolean): Promise<CoursesWait | null> {
  const here = await versions();
  const added: Need[] = [];
  let free = await room();
  let stopped: unknown = null;
  let first = false;                                               // nothing had come yet when it stopped
  let over = false;                                                // the requests still on their way when the network is given up say nothing more
  let leave: () => void = () => undefined;
  const left = new Promise<void>((resolve) => { leave = resolve; });
  const stop = (error: unknown): void => {
    if (stopped === null) [stopped, first] = [error, added.length === 0];
  };
  let paused: CoursesWait | null = null;
  let row = 0;                                                     // failures since the last file received
  let asked: Promise<ContentFiles | null> | null = null;
  const publishedAgain = (): Promise<ContentFiles | null> => (asked ??= askList().then((now) => (now.version === list.version ? null : now), () => null));
  const failed = new Set<string>();

  /** The files of this round, by AT_ONCE; those worth another try. */
  const round = async (queue: Need[]): Promise<Need[]> => {
    const aside: Need[] = [];
    const worker = async (): Promise<void> => {
      const following = (): Need | undefined => {
        const slice = hurry ? queue.findIndex(({ path }) => isSlice(path)) : -1;
        return slice > 0 ? queue.splice(slice, 1)[0] : queue.shift();
      };
      for (let need = following(); need !== undefined; need = following()) {
        await afterChange();                                       // a new version of the app is taking its place
        if (spare && !agreed) paused ??= waitFor(state.left);
        if (stopped !== null || paused !== null) return;
        const { path, file } = need;
        const size = sizeOf(path, file);
        try {
          if (free < size) throw new Trouble('place', size - free + queue.reduce((sum, next) => sum + sizeOf(next.path, next.file), 0));
          const came = await inTurn(path, async () => {
            if (await isKept(path, file[0])) return false;         // the student has just opened it
            const bytes = await ask(path);
            // Another version of the file, or something of the network in its place?
            if (await printOf(path, bytes) !== file[0]) throw looksRight(path, bytes) ? new Moved(path) : new Trouble('page');
            await keep(path, file[0], bytes);
            return true;
          });
          if (over) return;
          if (came) {
            free -= size;
            [row, failures] = [0, 0];
            added.push(need);
          }
          failed.delete(path);
          here.set(path, (here.get(path) ?? new Set()).add(file[0]));
          set({ coming: true, trouble: null, short: 0, ...count(list, here) });
        } catch (error) {
          if (over) return;
          failed.add(path);
          if (error instanceof Moved) {                            // the site answered: the list has changed, or this file is wrong there
            const now = await publishedAgain();
            if (now !== null) stop(new Moved(path, now));
            continue;
          }
          row += 1;
          aside.push(need);
          if (isFull(error) || (error instanceof Trouble && error.kind === 'place')) stop(error);
          else if (row >= GIVE_UP || navigator.onLine === false) {
            stop(error);
            setTimeout(leave, LAST_MS);
          }
        }
      }
    };
    await Promise.race([Promise.all(Array.from({ length: AT_ONCE }, worker)), left]);
    return aside;
  };

  for (let rest = [...needs], before = -1; rest.length > 0 && added.length > before && stopped === null && paused === null;) {
    before = added.length;
    rest = await round(rest);
  }
  over = true;
  // After a network cut in the middle, the order of the student stays; when nothing came at all, the first ones hold the rest back.
  missed = stopped === null || first ? failed : new Set();
  if (stopped !== null && isFull(stopped)) {
    // The device is really full: the last files go, so that the answers of the student can still be written.
    for (let freed = 0; freed < GIVEN_BACK && added.length > 0;) {
      const { path, file } = added.pop()!;
      await forget(path, file[0]);
      freed += sizeOf(path, file);
    }
    noteFull(true);
    throw new Trouble('place');
  }
  if (stopped !== null) throw stopped;
  if (paused === null && failed.size > 0) throw new Trouble('partie');
  return paused;
}

/** Remembered from one opening to the next: without it, each one would download the same files to throw them away. */
function noteFull(full: boolean): void {
  try {
    if (full) localStorage.setItem(FULL, '1');
    else localStorage.removeItem(FULL);
  } catch {
    // No storage: known until the next opening.
  }
}

/** The device was full the last time, and it still is: nothing would be gained by downloading. */
async function stillFull(needs: readonly Need[]): Promise<boolean> {
  try { if (localStorage.getItem(FULL) === null) return false; } catch { return false; }
  // More than what was left to the answers: room was made since.
  if (!await fits(GIVEN_BACK + Math.min(2 * GIVEN_BACK, needs.reduce((sum, { path, file }) => sum + sizeOf(path, file), 0)))) return true;
  noteFull(false);
  return false;
}

interface Link extends Partial<EventTarget> { saveData?: boolean; effectiveType?: string; type?: string }
const link = (): Link | undefined => (navigator as { connection?: Link }).connection;

/** Why nothing is downloaded without being asked, or null. Browsers that say nothing of the network (Safari, Firefox)
 * download: the whole is the weight of a few web pages. */
export function waitFor(bytes: number): CoursesWait | null {
  const { saveData, effectiveType, type } = link() ?? {};
  if (saveData === true) return 'economie';
  if (/2g/.test(effectiveType ?? '')) return 'lent';
  return type === 'cellular' && bytes > MOBILE_MAX ? 'mobile' : null;
}

/** `only`: these chapters now, whatever the network costs, and nothing said when it fails; or Python alone. */
async function work(only: readonly string[] | 'python' | null): Promise<void> {
  await adoptFormer().catch(() => undefined);
  await lookAgain();
  if (!state.possible) return;
  try {
    if (navigator.onLine === false) throw new Trouble('offline');
    let now: ContentFiles | null = null;
    for (let turn = 0; ; turn += 1) {
      const list: ContentFiles = now ?? (only !== null ? (await lastList()).list : null) ?? await askList();
      const here = await versions();
      const all = needsOf(list, here, only === 'python' ? [] : only ?? await byUse());
      const needs = only === null ? all : all.filter(({ path }) => (only === 'python' ? isSlice(path) : only.includes(chapterOf(path)!)));
      set({ checked_at: (await lastList()).date, ...count(list, here) });
      const wait = needs.length === 0 || only !== null || agreed ? null : waitFor(state.left);
      if (only === null) set({ wait });
      if (wait !== null) break;
      if (needs.length > 0 && !pressed && await stillFull(needs)) throw new Trouble('place');
      if (only === null) pressed = false;
      try {
        const paused = await download(needs, list, only === null);
        if (only === null) set({ wait: paused });
        break;
      } catch (error) {
        if (!(error instanceof Moved)) throw error;
        if (turn === 2) throw new Trouble('partie');               // published again and again: later
        now = error.list;
      }
    }
    if (only === null) {
      if (state.wait === null) noteFull(false);
      set({ trouble: null, short: 0 });
    }
    await clean(pythonOn());
  } catch (error) {
    const trouble = error instanceof Trouble ? error : new Trouble(isFull(error) ? 'place' : 'sans_reponse');
    if (only === null || only === 'python' || trouble.kind === 'place') set({ trouble: trouble.kind, short: trouble.short });
    await clean(pythonOn()).catch(() => undefined);
    throw trouble;
  } finally {
    await lookAgain().catch(() => undefined);
  }
}

// ---- when --------------------------------------------------------------------------------------------------

let tail: Promise<unknown> = Promise.resolve();
let running: Promise<void> | null = null;
let agreed = false;                          // the student asked for all of it, in this page
let pressed = false;                         // and has just done it: the device may have room again
let failures = 0;
let otherTab = 0;
let timer: ReturnType<typeof setTimeout> | undefined;
let last = 0;                                // when the list was asked for the last time

function later(ms: number): void {
  clearTimeout(timer);
  timer = setTimeout(() => { if (document.visibilityState !== 'hidden') void bringAll(); }, ms);
}

/** Alone among the tabs when the browser can tell; undefined when another one is at it. */
async function alone(task: () => Promise<void>): Promise<true | undefined> {
  const locks = navigator.locks as LockManager | undefined;
  const run = async (): Promise<true> => {
    await task();
    return true;
  };
  if (locks === undefined || otherTab >= OTHER_TAB_TRIES) return run();
  return locks.request('qa-cours', { ifAvailable: true }, async (lock) => (lock === null ? undefined : run()));
}

function next<T>(task: () => Promise<T>): Promise<T> {
  const run = tail.then(task);
  tail = run.catch(() => undefined);
  return run;
}

/** Compares with the site, and downloads what is missing. One at a time: asked again meanwhile, it is the same one. */
export function bringAll(): Promise<void> {
  running ??= next(async () => {
    clearTimeout(timer);
    last = Date.now();
    set({ busy: true, coming: false });
    try {
      const done = await alone(() => work(null));
      if (done === undefined) {                                    // the other tab does it for both: look at what it brings
        otherTab += 1;
        await lookAgain();
        later(OTHER_TAB_MS);
        return;
      }
      otherTab = 0;
      failures = 0;
    } catch (error) {
      otherTab = 0;
      const kind = error instanceof Trouble ? error.kind : null;
      if (kind === 'offline' || kind === 'place') return;          // the `online` event, or the student, starts again
      later(RETRY_S[Math.min(failures, RETRY_S.length - 1)]! * 1000);
      failures += 1;
    } finally {
      running = null;
      if (otherTab === 0) set({ busy: false, coming: false });
      if (state.behind) void updateApp().then(lookAgain).catch(() => undefined);      // these courses are for a newer app
    }
  });
  return running;
}

/** The button: all of it, whatever the network costs, and the version of the app that shows it. */
export async function askAll(): Promise<void> {
  [agreed, pressed] = [true, true];
  failures = 0;
  const app = within(updateApp(), APP_MS);
  void requestPersistence().then(lookAgain).catch(() => undefined);      // some browsers ask the student: nothing waits for it
  if (running !== null) await running;         // it does what is asked, unless it stopped to spare the data, or for lack of room
  if (running === null && (state.wait !== null || pressed)) await bringAll();
  await app;
  await lookAgain();
}

/** Every file of these chapters, now. */
export async function keepNow(ids: readonly string[]): Promise<void> {
  for (let k = 0; k < OTHER_TAB_TRIES && navigator.onLine !== false; k += 1) {
    if (await next(() => alone(() => work(ids).catch(() => undefined))) === true) return;
    await new Promise((resolve) => setTimeout(resolve, OTHER_TAB_MS));
  }
}

let hurry = false;                           // a program waits to be run: the slices of Python pass before the courses

/** Python now, because a program has to be run; `tools`: with NumPy and pandas. Not asked by a button, it respects what the network costs, like the rest. */
export async function bringPython(asked = true, tools = false): Promise<void> {
  await lookAgain();
  const { on, total, here } = state.python;
  const came = (): boolean => state.python.ready && (!tools || state.python.tools);
  if (!state.possible || !on || came() || (!asked && waitFor(total - here) !== null)) return;
  hurry = true;
  try {
    if (running !== null) {                    // the courses are on their way: it goes first among them
      let off: () => void = () => undefined;
      await Promise.race([running, new Promise<void>((resolve) => { off = onCourses(() => { if (came()) resolve(); }); })]);
      off();
    }
    for (let k = 0; k < OTHER_TAB_TRIES && !came() && navigator.onLine !== false; k += 1) {
      set({ busy: true });
      const done = await next(() => alone(() => work('python').catch(() => undefined)));
      await lookAgain();
      if (done === true) break;
      await new Promise((resolve) => setTimeout(resolve, OTHER_TAB_MS));       // the other tab may be bringing it
    }
    if (navigator.onLine === false && !came()) set({ trouble: 'offline' });
  } finally {
    hurry = false;
    if (running === null) set({ busy: false, coming: false });
  }
}

/** The switch of « Moi ». */
export async function switchPython(on: boolean): Promise<void> {
  await setPythonOn(on);
  await lookAgain();
  if (on) await bringPython();
}

let started = false;

/** By itself, from now on: at once, when the network comes back, and when the student comes back after a while. */
export function start(): void {
  if (started) return;
  started = true;
  window.addEventListener('online', () => {
    failures = 0;
    noteMute(false);
    void bringAll();
  });
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'hidden') return;
    if (otherTab > 0) later(0);
    // Without room, each try would download for nothing: less often.
    const soon = state.trouble !== 'place' && (state.trouble !== null || state.left > 0);
    if (Date.now() - last > (soon ? RETRY_S[0]! * 1000 : AGAIN_MS)) void bringAll();
  });
  onApp(() => { void lookAgain().catch(() => undefined); });
  link()?.addEventListener?.('change', () => { if (state.wait !== null) void bringAll(); });      // from the mobile network to the Wi-Fi
  void bringAll();
}
