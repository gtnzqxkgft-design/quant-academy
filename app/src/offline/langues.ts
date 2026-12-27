// The languages kept on this device: a cache of their own, `qa-langues`, next to the one of the courses and never mixed with
// it (docs/quant_academy/LANGUES.md). The courses say « Tous les cours sont sur cet appareil » without knowing of it.
//
// Three files a week: the list of the languages, the week, and its sounds in one bundle. One entry by file and by version,
// `content/langues/zh/S1.json?e=<fingerprint>`, checked against its bytes each time it is read: a spoilt entry is thrown away
// and asked again, never played. The bundle has its fingerprint in the week that uses it: the two always go together.
//
// By itself, a moment after the first screen that shows a language, and only when the network costs nothing; the button of
// « Moi » passes over that. The files open from the device first: a lesson begun here goes on without the network.

import { INDEX_LANGUES, LANGUES_PATH, SONS_PATH } from '../content/langues';
import type { FichiersLangues, IndexLangues, Semaine, SemaineInfo } from '../content/langues';
import type { ContentFile } from '../content/types';
import { requestPersistence } from '../store/db';
import { isFull } from '../store/unsaved';
import type { CoursesWait } from './courses';
import { fingerprint, inTurn, keyOf, ownList, room } from './kept';
import { wholeFetch, within } from './net';

export const CACHE = 'qa-langues';
const SILENT_MS = 20_000;                    // without a single byte received, the network is given up
const OLDER_MS = 4_000;                      // the time the network has when another version is on the device
const START_MS = 6_000;                      // the screen first
const RETRY_S = [30, 120, 300, 900];

/** offline: this device has no network. silence: nobody answers. page: something answers that is not the file. absent: the site no
 * longer has it. place: no room left. */
export type LanguesTrouble = 'offline' | 'silence' | 'page' | 'absent' | 'place';

export class LanguesError extends Error {
  constructor(readonly kind: LanguesTrouble) { super(kind); }
}

const urlOf = (path: string): string => new URL(`content/${path}`, location.href).href;

async function box(): Promise<Cache | null> {
  try {
    if (typeof caches === 'undefined' || globalThis.crypto?.subtle === undefined) return null;
    return await caches.open(CACHE);
  } catch {
    return null;                             // private window, storage refused: everything is read from the network
  }
}

/** The files this version of the app expects, in the order they are kept: what cannot be one is left out. null: not known. */
export async function wanted(): Promise<Record<string, ContentFile> | null> {
  const list = await ownList() as FichiersLangues | null;
  if (list === null) return null;
  const good = (files: Record<string, ContentFile> | undefined, right: RegExp): [string, ContentFile][] => Object.entries(files ?? {}).filter(([path, file]) =>
    right.test(path) && Array.isArray(file) && /^[0-9a-f]{16}$/.test(String(file[0])) && Number.isFinite(file[1]) && Number.isFinite(file[2]));
  return Object.fromEntries([...good(list.langues, LANGUES_PATH), ...good(list.sons, SONS_PATH)]);
}

/** This file as it was published, from the device. What is spoilt is thrown away. `current`: the version expected. */
async function kept(path: string, print: string | undefined): Promise<{ bytes: ArrayBuffer; current: boolean } | null> {
  const cache = await box();
  if (cache === null) return null;
  try {
    const requests = [...await cache.keys(urlOf(path), { ignoreSearch: true })].reverse();       // the last one written first
    const first = requests.findIndex((request) => request.url.endsWith(`?e=${print}`));
    if (first > 0) requests.unshift(...requests.splice(first, 1));
    for (const request of requests) {
      const mark = request.url.split('?e=')[1];
      const bytes = await (await cache.match(request))?.arrayBuffer();
      if (bytes !== undefined && await fingerprint(bytes) === mark) return { bytes, current: mark === print };
      await cache.delete(request);
    }
  } catch {
    // The storage does not answer: as if nothing was kept.
  }
  return null;
}

/** Kept when there is room; what was opened is read all the same. */
async function put(path: string, print: string, bytes: ArrayBuffer): Promise<void> {
  const cache = await box();
  if (cache === null) return;
  if (await room() < bytes.byteLength) throw new LanguesError('place');
  try {
    await cache.put(keyOf(path, print), new Response(new Blob([bytes]), { headers: { 'content-type': path.endsWith('.json') ? 'application/json' : 'application/octet-stream' } }));
  } catch (error) {
    throw isFull(error) ? new LanguesError('place') : error;
  }
}

async function ask(path: string): Promise<ArrayBuffer> {
  let response: Response;
  try {
    response = await wholeFetch(`content/${path}`, { cache: 'no-cache', redirect: 'manual' }, SILENT_MS);
  } catch {
    throw new LanguesError(navigator.onLine === false ? 'offline' : 'silence');
  }
  if (response.status === 404 || response.status === 410) throw new LanguesError('absent');
  if (response.status >= 500) throw new LanguesError('silence');
  if (!response.ok) throw new LanguesError('page');
  return response.arrayBuffer();
}

// ---- reading ------------------------------------------------------------------------------------------------

const read = (bytes: ArrayBuffer): unknown => {
  try { return JSON.parse(new TextDecoder().decode(bytes)); } catch { return null; }
};

const opened = new Map<string, Promise<unknown>>();

/** A JSON file: from the device in the version of this app, else from the network, else from the device in any version. */
function json<T extends { id: string }>(path: string, id: string, fresh = false): Promise<T> {
  const before = fresh ? undefined : opened.get(path);
  if (before) return before as Promise<T>;
  const right = (value: unknown): value is T => typeof value === 'object' && value !== null && (value as { id?: unknown }).id === id;
  const task = inTurn(`langues:${path}`, async (): Promise<T> => {
    const print = (await wanted())?.[path]?.[0];
    const here = await kept(path, print);
    const old = here === null ? null : read(here.bytes);
    if (here?.current && !fresh && right(old)) return old;
    const newer = async (): Promise<T> => {
      const bytes = await ask(path);
      const value = read(bytes);
      if (!right(value)) throw new LanguesError('page');
      await put(path, await fingerprint(bytes), bytes).catch(() => undefined);
      void lookAgain();
      return value;
    };
    return right(old) ? await within(newer().catch(() => null), OLDER_MS) ?? old : newer();
  });
  opened.set(path, task);
  task.catch(() => { if (opened.get(path) === task) opened.delete(path); });
  return task;
}

/** The languages published, or null when there is none (or when nothing is known without the network). */
export async function loadIndex(): Promise<IndexLangues | null> {
  const files = await wanted();
  if (files !== null && !(INDEX_LANGUES in files)) return null;
  try {
    return await json<IndexLangues>(INDEX_LANGUES, 'langues');
  } catch {
    return null;
  }
}

export const loadWeek = (info: SemaineInfo, fresh = false): Promise<Semaine> => json<Semaine>(info.chemin, info.id, fresh);

const bundles = new Map<string, Promise<Blob>>();

/** The sounds of a week, whole and as they were published. A bundle spoilt on the device is asked again; one spoilt on the way is refused. */
export function loadSounds(week: Semaine): Promise<Blob> {
  const { chemin, empreinte } = week.sons;
  const before = bundles.get(chemin);
  if (before) return before;
  const task = inTurn(`langues:${chemin}`, async (): Promise<Blob> => {
    const here = await kept(chemin, empreinte);
    if (here?.current) return new Blob([here.bytes]);
    const bytes = await ask(chemin);
    if (await fingerprint(bytes) !== empreinte) throw new LanguesError('page');
    await put(chemin, empreinte, bytes).catch(() => undefined);
    void lookAgain();
    return new Blob([bytes]);
  });
  bundles.set(chemin, task);
  task.catch(() => { if (bundles.get(chemin) === task) bundles.delete(chemin); });
  return task;
}

/** The last version of a week kept here with its own sounds: what opens when the new one came without its bundle. */
export async function semaineEntiere(info: SemaineInfo): Promise<{ week: Semaine; bytes: Blob } | null> {
  const cache = await box();
  if (cache === null) return null;
  for (const request of [...await cache.keys(urlOf(info.chemin), { ignoreSearch: true })].reverse()) {
    const bytes = await (await cache.match(request))?.arrayBuffer();
    if (bytes === undefined || await fingerprint(bytes) !== request.url.split('?e=')[1]) continue;
    const week = read(bytes) as Semaine | null;
    if (week?.id !== info.id) continue;
    const sons = await cache.match(keyOf(week.sons.chemin, week.sons.empreinte));
    const all = await sons?.arrayBuffer();
    if (all !== undefined && await fingerprint(all) === week.sons.empreinte) return { week, bytes: new Blob([all]) };
  }
  return null;
}

// ---- what is here ---------------------------------------------------------------------------------------------

export interface LanguesState {
  read: boolean;                             // the device has been looked at
  possible: boolean;                         // this browser can keep them
  total: number;                             // files published; 0: no language
  here: number;
  size: number;                              // bytes on this device
  left: number;                              // bytes to download
  busy: boolean;
  trouble: LanguesTrouble | null;
  wait: CoursesWait | null;                  // why nothing is downloaded without being asked
}

let state: LanguesState = { read: false, possible: true, total: 0, here: 0, size: 0, left: 0, busy: false, trouble: null, wait: null };
const listeners = new Set<() => void>();

function set(change: Partial<LanguesState>): void {
  state = { ...state, ...change };
  for (const listener of [...listeners]) listener();
}

export const languesState = (): LanguesState => state;

export function onLangues(listener: () => void): () => void {
  listeners.add(listener);
  return () => { listeners.delete(listener); };
}

/** Read whole once since the app was opened, and right: a damaged file is not « here », even without a network. */
const sains = new Set<string>();
async function sain(cache: Cache, key: string, print: string): Promise<boolean> {
  if (sains.has(key)) return true;
  const bytes = await (await cache.match(key).catch(() => undefined))?.arrayBuffer().catch(() => undefined);
  if (bytes === undefined || await fingerprint(bytes) !== print) return false;
  sains.add(key);
  return true;
}

async function missing(): Promise<{ path: string; file: ContentFile }[]> {
  const [files, cache] = await Promise.all([wanted(), box()]);
  if (cache === null) {
    set({ read: true, possible: false });
    return [];
  }
  const here = new Set((await cache.keys().catch(() => [])).map((request) => request.url));
  const all = Object.entries(files ?? {}).map(([path, file]) => ({ path, file }));
  const left: typeof all = [];
  for (const one of all) if (!here.has(keyOf(one.path, one.file[0])) || !await sain(cache, keyOf(one.path, one.file[0]), one.file[0])) left.push(one);
  const size = all.filter((one) => !left.includes(one)).reduce((sum, { file }) => sum + file[1], 0);
  set({ read: true, possible: true, total: all.length, here: all.length - left.length, size, left: left.reduce((sum, { file }) => sum + file[1], 0) });
  return left;
}

export async function lookAgain(): Promise<void> {
  await missing();
}

let running: Promise<void> | null = null;
let failures = 0;
let timer: ReturnType<typeof setTimeout> | undefined;

/** Downloads what is not here. `asked`: by the button, whatever the network costs. One at a time. */
export function keepAll(asked: boolean): Promise<void> {
  running ??= (async () => {
    clearTimeout(timer);
    try {
      const { waitFor } = await import('./courses');                   // a part of the app of its own: not with the first screen
      let bad: LanguesError | null = null;
      for (const { path, file } of await missing()) {
        const wait = asked ? null : waitFor(state.left);
        set({ wait, busy: wait === null });
        if (wait !== null) return;
        try {
          await inTurn(`langues:${path}`, async () => {
            if ((await kept(path, file[0]))?.current) return;          // opened by the student a moment ago
            const bytes = await ask(path);
            if (await fingerprint(bytes) !== file[0]) throw new LanguesError(path.endsWith('.json') && read(bytes) !== null ? 'absent' : 'page');
            await put(path, file[0], bytes);
          });
        } catch (error) {
          // A file that is gone or wrong does not hold back the other weeks; without a network or room, nothing else would come.
          if (!(error instanceof LanguesError) || (error.kind !== 'absent' && error.kind !== 'page')) throw error;
          bad ??= error;
        }
        await missing();
      }
      if (bad !== null) throw bad;
      set({ trouble: null, wait: null });
      failures = 0;
      await clean();
    } catch (error) {
      const trouble = error instanceof LanguesError ? error.kind : isFull(error) ? 'place' : 'silence';
      set({ trouble });
      if (trouble === 'offline' || trouble === 'place') return;        // the network, or the student, starts again
      timer = setTimeout(() => { void keepAll(false); }, RETRY_S[Math.min(failures, RETRY_S.length - 1)]! * 1000);
      failures += 1;
    } finally {
      running = null;
      set({ busy: false });
    }
  })();
  return running;
}

/** The button of « Moi ». */
export async function askLangues(): Promise<void> {
  if (running) await running;
  failures = 0;
  void requestPersistence();
  await keepAll(true);
}

/** Once every file of this app is here, the versions of before leave. */
async function clean(): Promise<void> {
  const [files, cache] = await Promise.all([wanted(), box()]);
  if (files === null || cache === null || state.here < state.total) return;
  const keys = new Set(Object.entries(files).map(([path, file]) => keyOf(path, file[0])));
  for (const request of await cache.keys().catch(() => [])) if (!keys.has(request.url)) await cache.delete(request).catch(() => false);
}

let started = false;

/** By itself from now on: in a moment, and each time the network comes back. */
export function start(): void {
  if (started) return;
  started = true;
  window.addEventListener('online', () => {
    failures = 0;
    void keepAll(false);
  });
  void lookAgain();
  setTimeout(() => { void keepAll(false); }, START_MS);
}
