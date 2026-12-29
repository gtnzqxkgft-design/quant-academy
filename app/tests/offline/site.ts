// A site and a browser in memory, for the tests of the courses kept on the device (src/offline/): chapters and figures
// with their list (content/fichiers.json) as app/scripts/render-content.mjs writes it, Python in slices when asked
// (app/scripts/python-engine.mjs), a network that breaks in all the
// ways seen in real life, and a Cache API that counts the room.

import { createHash } from 'node:crypto';
import { gunzipSync, gzipSync } from 'node:zlib';
import Dexie from 'dexie';
import { IDBFactory, IDBKeyRange } from 'fake-indexeddb';
import { vi } from 'vitest';
import type { ContentFile, ContentFiles } from '../../src/content/types';

export const BASE = 'http://localhost/app/';
export type Failure = 'ok' | 'cut' | 'hang' | 'page' | 'redirect' | 'half' | 'down';

export const chapter = (id: string, text = 'a'): Record<string, string> => ({
  [`chapters/${id}.json`]: JSON.stringify({ id, sections: [], text: text.repeat(400) }),
  [`chapters/${id}.practice.json`]: JSON.stringify({ id, variants: {}, text: `p${text}`.repeat(400) }),
  [`chapters/${id}.quiz.json`]: JSON.stringify({ id, pool: [], text: `q${text}`.repeat(400) }),
  [`figures/${id}/f.svg`]: `<svg xmlns="http://www.w3.org/2000/svg"><title>${id}</title></svg>`,
  [`figures/${id}/f.sombre.svg`]: `<svg xmlns="http://www.w3.org/2000/svg"><title>${id} sombre</title></svg>`,
});

export const print = (text: string | Buffer): string => createHash('sha256').update(text).digest('hex').slice(0, 16);

export class Site {
  files: Record<string, string> = {};
  sheets: Record<string, Buffer> = {};                         // the spreadsheet files, by path
  slices: Record<string, Buffer> = {};                         // Python: compressed, by path
  failure: Failure = 'ok';
  failsAfter = Infinity;                                       // content files given before `failure` begins
  asked: string[] = [];                                        // paths asked to the network, without the base
  rule: ((path: string) => Failure | '404' | undefined) | null = null;           // what happens to one file, whatever happens to the others
  slow: ((path: string) => Promise<unknown> | undefined) | null = null;          // what the answer for one file waits for

  constructor(...ids: string[]) {
    for (const id of ids) Object.assign(this.files, chapter(id));
  }

  /** Python, `id`: a library in one slice and a .wasm in three. */
  python(id = '11aa'): this {
    const names = ['python_stdlib.zip.00', 'pyodide.asm.wasm.00', 'pyodide.asm.wasm.01', 'pyodide.asm.wasm.02'];
    this.slices = Object.fromEntries(names.map((name, k) => [`moteur/${id}/${name}.bin`, gzipSync(Buffer.from(`${id} ${name} `.repeat(300 + k)))]));
    return this;
  }

  /** NumPy and pandas beside it, one slice each. */
  tools(id = '11aa-outils'): this {
    for (const name of ['numpy.zip.00', 'pandas.zip.00']) this.slices[`moteur/${id}/${name}.bin`] = gzipSync(Buffer.from(`${id} ${name} `.repeat(200)));
    return this;
  }

  private engine(): ContentFiles['moteur'] {
    const fichiers = Object.fromEntries(Object.entries(this.slices).map(([path, bytes]): [string, ContentFile] => {
      const raw = gunzipSync(bytes);
      return [path, [print(raw), raw.length, bytes.length]];
    }));
    const id = Object.keys(fichiers)[0]?.split('/')[1] ?? '';
    const part = (tools: boolean): Pick<NonNullable<ContentFiles['moteur']>, 'octets' | 'fichiers'> => {
      const some = Object.entries(fichiers).filter(([path]) => /\/(numpy|pandas)\./.test(path) === tools);
      const octets: Record<string, number> = {};
      for (const [path, [, size]] of some) {
        const name = /([^/]+)\.\d\d\.bin$/.exec(path)![1]!;
        octets[name] = (octets[name] ?? 0) + size;
      }
      return { octets, fichiers: Object.fromEntries(some) };
    };
    const outils = part(true);
    return id === '' ? undefined : { id, python: '3.14.2', verrou: {}, ...part(false), ...(Object.keys(outils.fichiers).length > 0 ? { outils } : {}) };
  }

  list(): ContentFiles {
    const [fichiers, classeurs] = [this.files, this.sheets].map((all) => Object.fromEntries(Object.entries(all).sort(([a], [b]) => (a < b ? -1 : 1))
      .map(([path, bytes]): [string, ContentFile] => [path, [print(bytes), Buffer.byteLength(bytes), gzipSync(bytes).length]]))) as [ContentFiles['fichiers'], ContentFiles['fichiers']];
    const moteur = this.engine();
    return { version: print(JSON.stringify({ fichiers, classeurs, moteur })), fichiers, classeurs, ...(moteur ? { moteur } : {}) };
  }

  manifest(): string {
    const ids = [...new Set(Object.keys(this.files).map((path) => /[A-Z]+-\d{3}\.C\d+/.exec(path)![0]))];
    const modules = [...new Set(ids.map((id) => id.split('.')[0]!))].map((id) => ({
      id, titre: id, chapitres: ids.filter((chapterId) => chapterId.startsWith(id)).map((chapterId) => ({ id: chapterId, publie: true, n_cards: 4 })),
    }));
    return JSON.stringify({ version: 'v', annees: [], modules, parcours: [], notions: [] });
  }

  answer(path: string, signal: AbortSignal | null | undefined): Promise<Response> {
    this.asked.push(path);
    const wait = this.slow?.(path);
    return wait === undefined ? this.given(path, signal) : wait.then(() => this.given(path, signal));
  }

  private given(path: string, signal: AbortSignal | null | undefined): Promise<Response> {
    const json = { headers: { 'content-type': 'application/json' } };
    const alone = this.rule?.(path);
    if (alone === '404') return Promise.resolve(new Response('', { status: 404 }));
    const failure = alone ?? this.failure;
    const broken = alone !== undefined || (failure !== 'ok' && this.asked.filter((asked) => asked in this.files || asked in this.sheets || asked in this.slices).length > this.failsAfter);
    const text = path.startsWith('fichiers.json') ? JSON.stringify(this.list()) : path === 'manifest.json' ? this.manifest() : this.files[path] ?? this.sheets[path] ?? this.slices[path];
    if (failure !== 'ok' && (broken || this.failsAfter === Infinity)) {
      if (failure === 'cut') return Promise.reject(new TypeError('Failed to fetch'));
      if (failure === 'page') return Promise.resolve(new Response('<!doctype html><title>Accès bloqué</title>', { headers: { 'content-type': 'text/html' } }));
      if (failure === 'down') return Promise.resolve(new Response('Bad gateway', { status: 502 }));
      if (failure === 'half') return Promise.resolve(new Response((text ?? '').slice(0, Math.min(30, (text ?? '').length >> 1)) as string, json));
      if (failure === 'redirect') {
        const response = Response.error();                     // what fetch gives with redirect: 'manual'
        Object.defineProperty(response, 'type', { value: 'opaqueredirect' });
        return Promise.resolve(response);
      }
      return new Promise((_, reject) => { signal?.addEventListener('abort', () => reject(new DOMException('', 'AbortError'))); });
    }
    return Promise.resolve(text === undefined ? new Response('', { status: 404 }) : new Response(text as string, json));
  }
}

class Shelf {
  entries = new Map<string, { bytes: ArrayBuffer; headers: [string, string][] }>();
  constructor(private readonly device: Browser) {}
  private at(key: RequestInfo | URL, ignoreSearch = false): string[] {
    const bare = (url: string): string => (ignoreSearch ? url.split('?')[0]! : url);
    const url = bare(new URL(key instanceof Request ? key.url : String(key), BASE).href);
    return [...this.entries.keys()].filter((known) => bare(known) === url);
  }
  async match(key: RequestInfo | URL, options?: CacheQueryOptions): Promise<Response | undefined> {
    const entry = this.entries.get(this.at(key, options?.ignoreSearch)[0] ?? '');
    return entry && new Response(entry.bytes, { headers: entry.headers });
  }
  async put(key: RequestInfo | URL, response: Response): Promise<void> {
    const bytes = await response.arrayBuffer();
    if (this.device.usage() + bytes.byteLength > this.device.quota) throw new DOMException('Quota exceeded.', 'QuotaExceededError');
    const url = new URL(key instanceof Request ? key.url : String(key), BASE).href;
    this.entries.delete(url);
    this.entries.set(url, { bytes, headers: [...response.headers] });
  }
  async matchAll(key: RequestInfo | URL, options?: CacheQueryOptions): Promise<Response[]> {
    return Promise.all(this.at(key, options?.ignoreSearch).map(async (url) => (await this.match(url))!));
  }
  async delete(key: RequestInfo | URL, options?: CacheQueryOptions): Promise<boolean> {
    return this.at(key, options?.ignoreSearch).filter((url) => this.entries.delete(url)).length > 0;
  }
  async keys(key?: RequestInfo | URL, options?: CacheQueryOptions): Promise<Request[]> {
    return (key === undefined ? [...this.entries.keys()] : this.at(key, options?.ignoreSearch)).map((url) => new Request(url));
  }
}

export class Browser {
  shelves = new Map<string, Shelf>();
  lines = new Map<string, string>();                           // localStorage
  registration: Record<string, unknown> | undefined;           // of the service worker, for the tests of a new version of the app
  quota = Infinity;
  told = true;                                                 // the browser says how much room there is
  usage = (): number => [...this.shelves.values()].flatMap((shelf) => [...shelf.entries.values()]).reduce((sum, entry) => sum + entry.bytes.byteLength, 0);
  open = async (name: string): Promise<Shelf> => {
    if (!this.shelves.has(name)) this.shelves.set(name, new Shelf(this));
    return this.shelves.get(name)!;
  };
  has = async (name: string): Promise<boolean> => this.shelves.has(name);
  keys = async (): Promise<string[]> => [...this.shelves.keys()];
  delete = async (name: string): Promise<boolean> => this.shelves.delete(name);
  /** 'chapters/MATH-101.C1.json?e=…', sorted. */
  kept = (): string[] => [...this.shelves.get('qa-cours')?.entries.keys() ?? []].map((url) => url.slice(`${BASE}content/`.length)).filter((path) => path.includes('?')).sort();
}

/** The app opened on this device: fresh modules, the same storage. `own`: the list that came with it (the service worker
 * answers for it, and for the manifest, whatever the network does); null before the first installation. */
export async function openApp(site: Site, browser: Browser, own: ContentFiles | null, link: Record<string, unknown> = {}) {
  Dexie.dependencies.indexedDB = new IDBFactory();
  Dexie.dependencies.IDBKeyRange = IDBKeyRange;
  const page = Object.assign(new EventTarget(), { setTimeout, clearTimeout, setInterval, clearInterval, visibilityState: 'visible' });
  const manifest = site.manifest();
  const connection = { onLine: true, connection: link };
  vi.stubGlobal('window', page);
  vi.stubGlobal('document', page);
  vi.stubGlobal('location', new URL(`${BASE}#/`));
  vi.stubGlobal('localStorage', {
    getItem: (key: string) => browser.lines.get(key) ?? null, setItem: (key: string, value: string) => { browser.lines.set(key, value); },
    removeItem: (key: string) => { browser.lines.delete(key); },
  });
  vi.stubGlobal('caches', browser);
  vi.stubGlobal('navigator', {
    ...connection,
    storage: {
      estimate: async () => (browser.told && browser.quota !== Infinity ? { quota: browser.quota, usage: browser.usage() } : {}),
      persist: async () => false, persisted: async () => false,
    },
    serviceWorker: { getRegistration: async () => browser.registration ?? (own === null ? undefined : { active: {} }) },
  });
  vi.stubGlobal('fetch', (input: string | URL, init: RequestInit = {}) => {
    const path = new URL(String(input), BASE).href.slice(`${BASE}content/`.length);
    if (own !== null && path === 'fichiers.json') return Promise.resolve(new Response(JSON.stringify(own)));
    if (own !== null && path === 'manifest.json') return Promise.resolve(new Response(manifest));
    return site.answer(path, init.signal);
  });
  vi.resetModules();
  const kept = await import('../../src/offline/kept');
  const courses = await import('../../src/offline/courses');
  const loader = await import('../../src/content/loader');
  const paquet = await import('../../src/python/paquet');
  return { ...kept, ...courses, ...loader, ...paquet, page, setOnline: (on: boolean) => { (navigator as { onLine: boolean }).onLine = on; } };
}
