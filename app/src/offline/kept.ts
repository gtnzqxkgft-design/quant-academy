// The courses kept on this device (docs/quant_academy/V2.md §5.2), in one cache of the browser, `qa-cours`: one entry by
// file and by version, `content/chapters/<id>.json?e=<fingerprint>`. The fingerprint is the one of the bytes, so a file
// can only be here as it was published: a blocking page or half a file never takes its place, and a new version is
// written next to the former one, never over it. Lessons, practices and quizzes are kept compressed (101 Mo of them take
// 6,4 Mo); figures as they are, because public/sw-cours.js shows them, and spreadsheet files too, because the student gets
// those very bytes (src/content/files.ts).
//
// Two lists of files (content/fichiers.json) say what is expected:
// - the one of this version of the app, which came with it (precached by the service worker) and goes with its manifest;
// - the last one the site gave, kept in the same cache: what is downloaded ahead for the next version of the app.
// Everything here answers without the network, and never throws: no storage is « nothing kept ».
//
// Python is kept here too, in slices (`moteur` in the list, src/python/paquet.ts): they come and go together, whatever the
// chapters do.

import type { ContentFile, ContentFiles, PythonEngine, PythonTools } from '../content/types';
import { wholeFetch } from './net';

const CACHE = 'qa-cours';                          // also in public/sw-cours.js
const LIST = 'fichiers.json';
const FORMER = ['qa-contenu', 'qa-figures'];       // the caches of the app before this one, filled by its service worker (also in sw-cours.js)
const TRIAL = 'qa-essai';                          // written and removed at once, to know whether there is room (fits)
const PATH = /^(?:chapters\/([A-Z]+-[0-9]{3}\.C[0-9]+)(?:\.(?:practice|quiz))?\.json|figures\/([A-Z]+-[0-9]{3}\.C[0-9]+)\/[^/?#]+\.svg)$/;
const SHEET = /^classeurs\/([A-Z]+-[0-9]{3}\.C[0-9]+)\/([^/?#.]+)\.[0-9a-f]{8}\.(csv|xlsx)$/;      // the hash of its bytes: a corrected file is another path
const SLICE = /^moteur\/[0-9a-z.-]+\/(pyodide\.asm\.wasm|python_stdlib\.zip|numpy\.zip|pandas\.zip)\.[0-9]{2}\.bin$/;
const TYPES: Record<string, string> = {
  json: 'application/json', svg: 'image/svg+xml', csv: 'text/csv;charset=utf-8', bin: 'application/octet-stream',
  xlsx: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
};
const LIST_MS = 4_000;
/** Left free for what matters more: the answers of the student, and the next version of the app. */
export const RESERVE = 10_000_000;

/** The chapter a content file belongs to, or null when the path is not the one of a content file. */
export function chapterOf(path: string): string | null {
  const found = PATH.exec(path) ?? SHEET.exec(path);
  return found?.[1] ?? found?.[2] ?? null;
}

/** A slice of Python, which belongs to no chapter. */
export const isSlice = (path: string): boolean => SLICE.test(path);

export const typeOf = (path: string): string => TYPES[path.split('.').at(-1)!]!;

/** Whether this file, not here as this list wants it, is here in an earlier version that still serves: the same path, or a
 * spreadsheet file with the same name as long as the lesson of the list, which names another one, has not come. */
export function hasEarlier(path: string, list: ContentFiles, here: ReadonlyMap<string, ReadonlySet<string>>): boolean {
  if (here.has(path)) return true;
  const name = (one: string): string | null => SHEET.exec(one)?.slice(1).join('/') ?? null;
  const wanted = name(path);
  const lesson = `chapters/${chapterOf(path)}.json`;
  return wanted !== null && !here.get(lesson)?.has(list.fichiers[lesson]?.[0] ?? '') && [...here.keys()].some((one) => name(one) === wanted);
}

const isLesson = (path: string): boolean => /^chapters\/[^.]+\.[^.]+\.json$/.test(path);

/** The lessons of a list: one by chapter published. */
export function chaptersOf(list: ContentFiles): string[] {
  return Object.keys(list.fichiers).filter(isLesson).map((path) => chapterOf(path)!);
}

/** Every file of a list: what the device keeps, in the order it is downloaded for a chapter. The spreadsheet files come before the
 * lesson that names them: cut in between, the former lesson stays with its former files. */
export const filesOf = (list: ContentFiles | null): Record<string, ContentFile> => ({ ...list?.classeurs, ...list?.fichiers });

const good = (files: unknown, right: RegExp): boolean => typeof files === 'object' && files !== null && Object.entries(files).every(([path, file]: [string, unknown]) =>
  right.test(path) && Array.isArray(file) && typeof file[0] === 'string' && /^[0-9a-f]{16}$/.test(file[0]) && Number.isFinite(file[1]) && Number.isFinite(file[2]));

/** Python as a list gives it, or null: none, one this version of the app cannot read, or a browser that could not decompress it. */
export function engineOf(list: ContentFiles | null): PythonEngine | null {
  const engine = list?.moteur;
  return zipped && engine !== undefined && typeof engine === 'object' && good(engine.fichiers, SLICE) && Object.keys(engine.fichiers).length > 0
    && typeof engine.octets === 'object' && typeof engine.verrou === 'object' ? engine : null;
}

/** NumPy and pandas, which come with Python but after it, and without which it works; null when there are none. */
export function toolsOf(engine: PythonEngine | null): PythonTools | null {
  const tools = engine?.outils;
  return tools !== undefined && typeof tools === 'object' && typeof tools.octets === 'object' && good(tools.fichiers, SLICE)
    && Object.keys(tools.fichiers).length > 0 ? tools : null;
}

/** Every slice of Python, in the order it comes: Python itself, then its tools. */
export const slicesOf = (engine: PythonEngine | null): Record<string, ContentFile> => ({ ...engine?.fichiers, ...toolsOf(engine)?.fichiers });

/** A list of files, or null for anything else (a page of the network, half an answer, an empty list). */
export function readList(value: unknown): ContentFiles | null {
  const list = value as Partial<ContentFiles> | null | undefined;
  return typeof list?.version === 'string' && good(list.fichiers, PATH) && good(list.classeurs ?? {}, SHEET)
    && chaptersOf(list as ContentFiles).length > 0 ? list as ContentFiles : null;
}

/** Whether these bytes can be that file. What a network puts in its place (a page to sign in, a site said to be blocked) never can. */
export function looksRight(path: string, bytes: ArrayBuffer): boolean {
  const start = new TextDecoder('utf-8', { ignoreBOM: true }).decode(bytes.slice(0, 200));      // the mark at the beginning of a CSV is read too
  if (path.endsWith('.csv')) return /^\ufeff[^<]/.test(start);
  if (path.endsWith('.xlsx')) return start.startsWith('PK\x03\x04');
  if (isSlice(path)) return !/^\s*</.test(start);
  return start.startsWith(path.endsWith('.svg') ? '<svg' : `{"id":"${chapterOf(path)}"`);
}

export async function fingerprint(bytes: ArrayBuffer): Promise<string> {
  const digest = new Uint8Array(await crypto.subtle.digest('SHA-256', bytes));
  return [...digest.subarray(0, 8)].map((byte) => byte.toString(16).padStart(2, '0')).join('');
}

const gzipped = (bytes: ArrayBuffer): boolean => {
  const [one, two] = new Uint8Array(bytes.slice(0, 2));
  return one === 0x1f && two === 0x8b;
};

/** The fingerprint of a file as the list gives it: of its bytes; for a slice of Python, of what it holds once decompressed, the
 * same whether it arrived compressed or not. '' when it cannot be read. */
export async function printOf(path: string, bytes: ArrayBuffer): Promise<string> {
  if (!isSlice(path) || !gzipped(bytes)) return fingerprint(bytes);
  try {
    return await fingerprint(await through(new Blob([bytes]), new DecompressionStream('gzip')).arrayBuffer());
  } catch {
    return '';                                     // half a slice
  }
}

const urlOf = (path: string): string => new URL(`content/${path}`, location.href).href;
export const keyOf = (path: string, print: string): string => `${urlOf(path)}?e=${print}`;

/** null when this browser keeps nothing (private window, page without https, storage refused). */
async function courses(): Promise<Cache | null> {
  try {
    if (typeof caches === 'undefined' || globalThis.crypto?.subtle === undefined) return null;
    return await caches.open(CACHE);
  } catch {
    return null;
  }
}

export const canKeep = async (): Promise<boolean> => await courses() !== null;

// ---- compressed on the device --------------------------------------------------------------------------

const zipped = typeof CompressionStream !== 'undefined' && typeof DecompressionStream !== 'undefined';
const through = (body: Blob, stream: CompressionStream | DecompressionStream): Response => new Response(body.stream().pipeThrough(stream));

/** What a file takes on this device. */
export const sizeOf = (path: string, file: ContentFile): number => ((zipped && path.endsWith('.json')) || isSlice(path) ? file[2] : file[1]);

/** Room for that many bytes, the reserve left alone; Infinity when the browser does not say. Some say more than there is
 * (Chromium gives everybody the same number): the error of a writing has the last word, in courses.ts. */
export async function room(): Promise<number> {
  try {
    const { quota, usage } = await navigator.storage.estimate();
    return quota === undefined || usage === undefined ? Infinity : quota - usage - RESERVE;
  } catch {
    return Infinity;
  }
}

/** Whether this device can still take that many bytes, seen by writing them for nothing: the only way to know on a browser that
 * announces room there is not, without downloading courses that would have to be thrown away. */
export async function fits(bytes: number): Promise<boolean> {
  const piece = crypto.getRandomValues(new Uint8Array(65_536));                     // nothing a disk could make smaller
  try {
    await (await caches.open(TRIAL)).put(urlOf(TRIAL), new Response(new Blob(Array.from({ length: Math.ceil(bytes / piece.length) }, () => piece))));
    return true;
  } catch {
    return false;
  } finally {
    await caches.delete(TRIAL).catch(() => false);
  }
}

/** Keeps these bytes. Throws the error of the browser when there is no room. */
export async function keep(path: string, print: string, bytes: ArrayBuffer): Promise<void> {
  const cache = await courses();
  if (cache === null) return;
  const plain = new Blob([bytes]);
  const type = { 'content-type': typeOf(path) };
  await cache.put(keyOf(path, print), zipped && path.endsWith('.json')
    ? new Response(await through(plain, new CompressionStream('gzip')).blob(), { headers: { ...type, 'x-qa-gzip': '1' } })
    : new Response(plain, { headers: type }));
}

export const isKept = async (path: string, print: string): Promise<boolean> => await (await courses())?.match(keyOf(path, print)) !== undefined;

const turns = new Map<string, Promise<unknown>>();

/** One at a time for each file, among all that may ask for it at the same moment (a card on screen, the download of every
 * course): the second one finds it on the device. */
export function inTurn<T>(path: string, task: () => Promise<T>): Promise<T> {
  const turn = (turns.get(path) ?? Promise.resolve()).then(task, task);
  turns.set(path, turn);
  const over = (): void => { if (turns.get(path) === turn) turns.delete(path); };
  turn.then(over, over);
  return turn;
}

export async function forget(path: string, print: string): Promise<void> {
  await (await courses())?.delete(keyOf(path, print)).catch(() => false);
}

/** Every version kept, by path. */
export async function versions(): Promise<Map<string, Set<string>>> {
  const out = new Map<string, Set<string>>();
  const cache = await courses();
  const base = urlOf('');
  for (const { url } of await cache?.keys().catch(() => []) ?? []) {
    const [address, print] = url.split('?e=');
    const path = decodeURIComponent(address!.slice(base.length));
    if (print !== undefined && address!.startsWith(base) && (chapterOf(path) !== null || isSlice(path))) out.set(path, (out.get(path) ?? new Set()).add(print));
  }
  return out;
}

// ---- the lists -------------------------------------------------------------------------------------------

interface Noted { pour: string | null; date: string; liste: ContentFiles }     // pour: the version of the app that asked

let own: Promise<ContentFiles | null> | null = null;
let known: ContentFiles | null = null;

/** The list that came with this version of the app. Asked once; without a service worker, it comes from the network. */
export function ownList(): Promise<ContentFiles | null> {
  if (own === null) {
    own = wholeFetch(urlOf(LIST), { cache: 'no-cache', redirect: 'manual' }, LIST_MS)
      .then(async (response) => (response.ok ? readList(await response.json()) : null)).catch(() => null);
    void own.then((list) => {
      known = list;
      if (list === null) own = null;
    });
  }
  return own;
}

/** Python as this version of the app starts it, when its list has been read already. */
export const ownEngine = (): PythonEngine | null => engineOf(known);

export const complete = (engine: PythonEngine | PythonTools | null, here: ReadonlyMap<string, ReadonlySet<string>>): boolean =>
  engine !== null && Object.entries(engine.fichiers).every(([path, file]) => here.get(path)?.has(file[0]));

/** A slice kept on this device, as it is there. */
export async function readSlice(path: string, print: string): Promise<ArrayBuffer | null> {
  return await (await (await courses())?.match(keyOf(path, print)).catch(() => undefined))?.arrayBuffer().catch(() => undefined) ?? null;
}

/** The fingerprint this version of the app expects for a file, when its list has been read already. */
export const listed = (path: string): string | null => known?.fichiers[path]?.[0] ?? null;

export async function noteList(liste: ContentFiles, date: Date): Promise<void> {
  const note: Noted = { pour: (await ownList())?.version ?? null, date: date.toISOString(), liste };
  await (await courses())?.put(urlOf(LIST), new Response(JSON.stringify(note), { headers: { 'content-type': 'application/json' } }));
}

/** The last list the site gave, and when, with the one of this app. An app updated since goes by its own list: it is
 * the more recent one. */
export async function lastList(): Promise<{ mine: ContentFiles | null; list: ContentFiles | null; date: string | null }> {
  const mine = await ownList();
  try {
    const note = await (await (await courses())?.match(urlOf(LIST)))?.json() as Partial<Noted> | undefined;
    const list = readList(note?.liste);
    if (list !== null && (mine === null || note?.pour === mine.version)) return { mine, list, date: note?.date ?? null };
  } catch {
    // Unreadable: as if it had never been noted.
  }
  return { mine, list: mine, date: null };
}

/** Whether the version of the app that goes with this list is on the device, installed, and only waits for the next opening:
 * its own list is next to it in the cache of the service worker. `replaced`: it has already taken the place of the one on
 * this page (another window did it). */
export async function nextAppHere(version: string, replaced: boolean): Promise<boolean> {
  try {
    const found = await navigator.serviceWorker.getRegistration();
    if (!found || found.installing || !(found.waiting || (replaced && found.active))) return false;
    for (const name of await caches.keys()) {
      if (!name.includes('-precache-')) continue;
      for (const response of await (await caches.open(name)).matchAll(urlOf(LIST), { ignoreSearch: true })) {
        if (readList(await response.json().catch(() => null))?.version === version) return true;
      }
    }
  } catch {
    // The browser does not say: as if it was not there.
  }
  return false;
}

// ---- reading -----------------------------------------------------------------------------------------------

export interface Kept {
  value: unknown;                                  // the JSON of the file
  current: boolean;                                // the version expected; else another one, better than nothing
}

async function open(cache: Cache, key: string | Request, response: Response): Promise<unknown> {
  try {
    if (response.headers.get('x-qa-gzip') === null) return await response.json();
    return await through(await response.blob(), new DecompressionStream('gzip')).json();
  } catch {
    await cache.delete(key).catch(() => false);    // spoilt on the device: it will be downloaded again
    return undefined;
  }
}

/** A chapter file as the app before this one kept it, until adoptFormer has taken it over. */
async function former(path: string): Promise<{ value: unknown; print: string } | null> {
  for (const name of FORMER) {
    if (!await caches.has(name)) continue;
    const bytes = await (await (await caches.open(name)).match(urlOf(path), { ignoreSearch: true }))?.arrayBuffer();
    if (bytes === undefined || !looksRight(path, bytes)) continue;
    try {
      return { value: JSON.parse(new TextDecoder().decode(bytes)), print: await fingerprint(bytes) };
    } catch {
      // Half a file.
    }
  }
  return null;
}

/** A chapter file kept on this device: the version of this app, else the one kept for the next app, else any. */
export async function readKept(path: string): Promise<Kept | null> {
  try {
    if (typeof caches === 'undefined' || !(await Promise.all([CACHE, ...FORMER].map((name) => caches.has(name)))).includes(true)) return null;
    const cache = await courses();                 // nothing was ever kept: the first visit loses no time here
    if (cache === null) return null;
    const { mine, list } = await lastList();
    const wanted = new Set([mine?.fichiers[path]?.[0], list?.fichiers[path]?.[0]]);
    for (const print of wanted) {
      if (print === undefined) continue;
      const response = await cache.match(keyOf(path, print));
      const value = response === undefined ? undefined : await open(cache, keyOf(path, print), response);
      if (value !== undefined) return { value, current: true };
    }
    const before = await former(path);
    if (before !== null && wanted.has(before.print)) return { value: before.value, current: true };
    for (const request of [...await cache.keys(urlOf(path), { ignoreSearch: true })].reverse()) {       // the last one written first
      const response = await cache.match(request);
      const value = response === undefined ? undefined : await open(cache, request, response);
      if (value !== undefined) return { value, current: wanted.has(request.url.split('?e=')[1]) };
    }
    if (before !== null) return { value: before.value, current: false };
  } catch {
    // The storage does not answer: as if nothing was kept.
  }
  return null;
}

/** A spreadsheet file as it was published, or null. Its path holds the hash of its bytes: whichever is here is the right one. */
export async function readSheet(path: string, bytes: number): Promise<ArrayBuffer | null> {
  try {
    const cache = await courses();
    const found = await (await cache?.match(urlOf(path), { ignoreSearch: true }))?.arrayBuffer();
    if (found === undefined || found.byteLength === bytes) return found ?? null;
    await cache!.delete(urlOf(path), { ignoreSearch: true });                     // spoilt on the device
  } catch {
    // The storage does not answer: as if it was not kept.
  }
  return null;
}

/** The files of the app before this one, opened then: kept under their fingerprint, and never downloaded again. One by one,
 * each former copy leaving as soon as the new one is written: compressed, it takes far less room. Without room for one of them, the
 * others go first and make some; what cannot be taken over stays where it is, and still opens (former). */
export async function adoptFormer(): Promise<void> {
  if (typeof caches === 'undefined' || !await canKeep()) return;
  for (const name of FORMER) {
    if (!await caches.has(name)) continue;
    globalThis.indexedDB?.deleteDatabase('workbox-expiration');          // the dates of these caches
    const cache = await caches.open(name);
    let waiting = [...await cache.keys()];
    for (let left = Infinity; waiting.length > 0 && waiting.length < left;) {
      left = waiting.length;
      const refused: Request[] = [];
      for (const request of waiting) {
        try {
          const path = decodeURIComponent(request.url.split('?')[0]!.slice(urlOf('').length));
          const bytes = chapterOf(path) === null ? undefined : await (await cache.match(request))?.arrayBuffer();
          if (bytes !== undefined && looksRight(path, bytes)) await keep(path, await fingerprint(bytes), bytes);
          await cache.delete(request);
        } catch {
          refused.push(request);
        }
      }
      waiting = refused;
    }
    if (waiting.length === 0) await caches.delete(name);
  }
}

/** Removes what is no longer of any use: the versions that neither this app nor the site's last list names, once the version
 * that replaces them is here. A file that no list names any more goes with the lesson that used it. `python`: whether the student
 * wants it here; the slices of an earlier one leave once the last one is complete. */
export async function clean(python = true): Promise<void> {
  const cache = await courses();
  const { mine, list } = await lastList();
  if (cache === null || list === null) return;
  const [here, lists] = [await versions(), [filesOf(mine), filesOf(list)]];
  const wantedOf = (path: string): Set<string> => new Set(lists.flatMap((files) => files[path]?.[0] ?? []));
  const waited = (path: string): boolean => {                                     // an older version is all there is
    const wanted = wantedOf(path);
    return wanted.size > 0 && ![...here.get(path) ?? []].some((print) => wanted.has(print));
  };
  const engines = [mine, list].map((one) => slicesOf(engineOf(one)));
  const engineHere = complete({ octets: {}, fichiers: slicesOf(engineOf(list)) }, here);
  for (const [path, prints] of here) {
    if (isSlice(path)) {
      const named = new Set(engines.flatMap((files) => files[path]?.[0] ?? []));
      if (!python || engineHere) for (const print of prints) if (!python || !named.has(print)) await forget(path, print);
      continue;
    }
    const wanted = wantedOf(path);
    if (waited(wanted.size > 0 ? path : `chapters/${chapterOf(path)}.json`)) continue;
    for (const print of prints) if (!wanted.has(print)) await forget(path, print);
  }
}
