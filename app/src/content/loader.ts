// Loads the compiled content (docs/quant_academy/V2.md §3.1): content/manifest.json,
// content/chapters/<id>.json (lesson), <id>.practice.json and <id>.quiz.json (on demand), by paths relative to the page (Vite base './'), so the app works under
// any folder (/, /v2/, a local file server). Each file is read once per page and kept in memory.
//
// The device comes first (src/offline/kept.ts): a chapter kept in the version this app expects opens without asking the
// network anything. Else the network is asked, and what it says is believed only when it is the JSON of that very
// chapter; with an older version at hand, it has four seconds, once: a network that has just said nothing is not waited for
// any more (isMute), and what it may still bring is for the next time. The manifest comes from the service worker, with the app.

import { fingerprint, keep, listed, readKept, room } from '../offline/kept';
import { isMute, noteMute, wholeFetch, within } from '../offline/net';
import type { ChapterContent, ChapterInfo, ChapterPractice, ChapterQuiz, Manifest, ModuleInfo, ParcoursInfo } from './types';

const CONTENT = 'content/';
const CHAPTER_ID = /^[A-Z]+-[0-9]{3}\.C[0-9]+$/;
export const SILENT_MS = 20_000;                  // without a single byte received, the network is given up
const OLDER_MS = 4_000;                    // the time it has when an older version of the file is on the device

export class ContentError extends Error {
  /** true when the file exists but could not be fetched (no network, server down); false for a 404. */
  readonly network: boolean;
  constructor(message: string, network = false) {
    super(message);
    this.network = network;
  }
}

let manifest: Promise<Manifest> | null = null;
const chapters = new Map<string, Promise<ChapterContent>>();
const practices = new Map<string, Promise<ChapterPractice>>();
const quizzes = new Map<string, Promise<ChapterQuiz>>();

declare global {
  interface Window {
    __qaEarly?: Record<string, Promise<Response>>;   // requests started by index.html, before this code arrived
  }
}

/** A request index.html already started for this path, taken once (a retry fetches again). */
function takeEarly(path: string): Promise<Response> | undefined {
  if (typeof window === 'undefined' || window.__qaEarly === undefined) return undefined;
  const early = window.__qaEarly[path];
  delete window.__qaEarly[path];
  return early;
}

type Right = (value: Record<string, unknown>) => boolean;

/** The file as the network gives it, believed only when it is the one asked for. */
async function download(path: string, right: Right): Promise<{ value: unknown; bytes: ArrayBuffer }> {
  const silent = (): ContentError => new ContentError('Le contenu ne répond pas. Vérifie ta connexion, puis réessaie.', true);
  let response: Response;
  try {
    response = await wholeFetch(CONTENT + path, { cache: 'no-cache', redirect: 'manual' }, SILENT_MS, takeEarly(path));
  } catch {
    throw typeof navigator === 'undefined' || navigator.onLine !== false ? silent()
      : new ContentError('Tu es hors ligne, et ce cours n\'est pas encore sur cet appareil. Reconnecte-toi, puis réessaie.', true);
  }
  if (response.status === 404 || response.status === 410) throw new ContentError('Ce contenu est introuvable.');
  if (response.status >= 500) throw silent();
  const bytes = await response.arrayBuffer();
  try {
    const value: unknown = response.ok ? JSON.parse(new TextDecoder().decode(bytes)) : null;
    if (value !== null && typeof value === 'object' && right(value as Record<string, unknown>)) return { value, bytes };
  } catch {
    // Not JSON: said below.
  }
  throw new ContentError('Le réseau a répondu autre chose que ce cours, sans doute une page de connexion ou de blocage. Essaie avec un autre réseau, ou plus tard.', true);
}

/** Kept on the device as it was published. Without room, what was opened is read all the same. */
export async function keepOpened(path: string, bytes: ArrayBuffer): Promise<void> {
  try {
    if (await room() > bytes.byteLength) await keep(path, await fingerprint(bytes), bytes);
  } catch {
    // Said in Moi, with the courses.
  }
}

async function chapterFile<T>(path: string, right: Right): Promise<T> {
  const kept = await readKept(path);
  if (kept?.current) return kept.value as T;
  const asked = download(path, right).then(({ value, bytes }) => {
    noteMute(false);
    void keepOpened(path, bytes);
    return value as T;
  });
  if (kept === null) return asked;
  asked.catch(() => undefined);                                   // an older version is better than an error
  if (isMute()) return kept.value as T;
  const newer = await within(asked.catch(() => null), OLDER_MS);
  if (newer === null) noteMute(true);
  return newer ?? kept.value as T;
}

export function isChapterId(id: string): boolean {
  return CHAPTER_ID.test(id);
}

export function loadManifest(): Promise<Manifest> {
  if (manifest === null) {
    manifest = download('manifest.json', (value) => Array.isArray(value['modules'])).then(({ value }) => value as Manifest);
    manifest.catch(() => { manifest = null; });
  }
  return manifest;
}

function cached<T>(store: Map<string, Promise<T>>, id: string, kind: string, part: string): Promise<T> {
  if (!isChapterId(id)) return Promise.reject(new ContentError('Ce chapitre est introuvable.'));
  let pending = store.get(id);
  if (pending === undefined) {
    pending = chapterFile<T>(`chapters/${id}${kind}.json`, (value) => value['id'] === id && typeof value[part] === 'object');
    store.set(id, pending);
    pending.catch(() => store.delete(id));
  }
  return pending;
}

export function loadChapter(id: string): Promise<ChapterContent> {
  return cached(chapters, id, '', 'sections');
}

/** Card questions and exercises with every value set (practice, reviews): loaded on demand. */
export function loadPractice(id: string): Promise<ChapterPractice> {
  return cached(practices, id, '.practice', 'variants');
}

/** The quiz pool and its draw rules (quiz screen). */
export function loadQuiz(id: string): Promise<ChapterQuiz> {
  return cached(quizzes, id, '.quiz', 'pool');
}

/** Has the device keep every file of these chapters now (lesson, practice, quiz, figures, spreadsheet files), without
 * error, whatever is said of the other courses: what the student has begun must work offline. */
export async function keepChapters(ids: readonly string[]): Promise<void> {
  await import('../offline/courses').then((courses) => courses.keepNow(ids)).catch(() => undefined);
}

/** URL of a figure: card.figure is relative to the content folder. The exporter writes a dark twin of
 * each figure (<name>.sombre.svg): the app picks it from its own theme, not from the system's. Its version, when it
 * is known, lets the service worker (public/sw-cours.js) show the figure kept with this version of the lesson. */
export function figureUrl(path: string, dark = false): string {
  const light = path.replace(/^\/+/, '');
  const file = dark ? light.replace(/\.svg$/, '.sombre.svg') : light;
  const print = listed(file);
  return CONTENT + file + (print === null ? '' : `?e=${print}`);
}

/** URL of an illustration (ui/Dessin.tsx), one for both themes. `print`: the version the manifest was built with. */
export const dessinUrl = (chapter: string, name: '_dessin' | '_couverture', print: string): string => `${CONTENT}figures/${chapter}/${name}.svg?e=${print}`;

export interface ChapterEntry {
  module: ModuleInfo;
  chapter: ChapterInfo;
  index: number;              // 1-based position in its module
}

/** Every chapter that has cards, in the manifest order (module order, then chapter order). */
export function lessonChapters(m: Manifest): ChapterEntry[] {
  const out: ChapterEntry[] = [];
  for (const module of m.modules) {
    module.chapitres.forEach((chapter, k) => {
      if (chapter.n_cards > 0) out.push({ module, chapter, index: k + 1 });
    });
  }
  return out;
}

export function findChapter(m: Manifest, id: string): ChapterEntry | null {
  return lessonChapters(m).find((entry) => entry.chapter.id === id) ?? null;
}

/** The path followed (settings.parcours), or null: « Tout le programme », or a path this content does not have. */
export function pathOf(m: Manifest, parcours: string | null): ParcoursInfo | null {
  return (m.parcours ?? []).find((path) => path.id === parcours) ?? null;
}

/** The chapters of a path that have cards, in its order (modules of the path, then chapter order). */
export function pathChapters(m: Manifest, path: ParcoursInfo): ChapterEntry[] {
  const byModule = new Map<string, ChapterEntry[]>();
  for (const entry of lessonChapters(m)) byModule.set(entry.module.id, [...byModule.get(entry.module.id) ?? [], entry]);
  return path.modules.flatMap((id) => byModule.get(id) ?? []);
}

/** The chapter to study after `id`; `finished` is true for a chapter that is not to be offered (done, understood,
 * set aside). null when nothing is left.
 * With a path: the first chapter left in the order of the path, chapters converted from their lesson included;
 * never a chapter outside the path.
 * Without one (« Tout le programme »): the next chapter written by hand (cards with one action at a time) not
 * finished yet, in the manifest order from `id` on, then from the start; else the next chapter not finished in the
 * manifest order (a chapter converted from its lesson). */
export function nextToStudy(m: Manifest, id: string | null, finished: (chapterId: string) => boolean,
  path: ParcoursInfo | null = null): ChapterEntry | null {
  if (path) return pathChapters(m, path).find((entry) => entry.chapter.id !== id && !finished(entry.chapter.id)) ?? null;
  const list = lessonChapters(m);
  const k = id === null ? -1 : list.findIndex((entry) => entry.chapter.id === id);
  const order = [...list.slice(k + 1), ...list.slice(0, Math.max(0, k))];
  const open = order.filter((entry) => entry.chapter.id !== id && !finished(entry.chapter.id));
  return open.find((entry) => entry.chapter.hand_written) ?? open[0] ?? null;
}

/** The chapter after `id` in the manifest order, or null. */
export function nextChapter(m: Manifest, id: string): ChapterEntry | null {
  const list = lessonChapters(m);
  const k = list.findIndex((entry) => entry.chapter.id === id);
  return k >= 0 ? list[k + 1] ?? null : null;
}
