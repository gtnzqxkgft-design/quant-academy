// Python itself (Pyodide), in a worker: see python.ts, the only one to speak to it. Everything it needs comes from the slices
// kept on this device (paquet.ts): its own `fetch` serves those and nothing else, so no other site is ever asked. Before the
// first program, what could reach the network or the data of the app is taken away: against accidents, it is not a wall.
//
// academy/lab/epreuve.py runs and corrects the programs, here as for the authors: same file, same verdict.

import { loadPyodide } from 'pyodide';
// @ts-expect-error no types in the package
import createPyodideModule from 'pyodide/pyodide.asm.mjs';
import epreuve from '../../../academy/lab/epreuve.py?raw';
import type { BootFiles, FromWorker, ToWorker } from './python';

const REMOVED = ['fetch', 'XMLHttpRequest', 'WebSocket', 'EventSource', 'WebTransport', 'indexedDB', 'caches', 'importScripts', 'Worker', 'BroadcastChannel'];
const FOLDER = '/programme';                 // where the programs run, empty at the start of each one, and of each test
const MEMORY_MAX = 384 * 1024 * 1024;        // more, and Python says MemoryError; a phone would close the page long before the 4 Go a program may ask for

/** Calls epreuve.py with JSON, in a folder of its own. */
const BRIDGE = `
import json, os, shutil, epreuve
def _dossier():
    os.chdir('/')
    shutil.rmtree('${FOLDER}', ignore_errors=True)
    os.mkdir('${FOLDER}')
    os.chdir('${FOLDER}')
def _verifier(source, spec):
    _dossier()
    return json.dumps(epreuve.verifier(source, json.loads(spec)), ensure_ascii=False)
def _signal(k):
    _dossier()
    dit()
def _lancer(source, spec, appels):
    _dossier()
    return json.dumps(epreuve.lancer(source, json.loads(spec), json.loads(appels)), ensure_ascii=False)
`;

interface Engine {
  verifier: (source: string, spec: string) => string;
  lancer: (source: string, spec: string, appels: string) => string;
  memoire: () => number;
}

const tell = (message: FromWorker): void => { self.postMessage(message); };
let engine: Engine | null = null;

/** One file of the package, put back together. A slice that begins like gzip is decompressed; something on the way may already have done it. */
async function read(files: BootFiles, name: string): Promise<Response> {
  const cache = await caches.open(files.cache);
  const pieces: ArrayBuffer[] = [];
  for (const key of files.morceaux[name] ?? []) {
    const bytes = await (await cache.match(key))?.arrayBuffer();
    if (bytes === undefined) throw new Error(`morceau absent : ${key}`);
    const start = new Uint8Array(bytes, 0, 2);
    pieces.push(start[0] === 0x1f && start[1] === 0x8b
      ? await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer() : bytes);
  }
  const whole = new Blob(pieces);
  if (whole.size !== files.octets[name]) throw new Error(`fichier incomplet : ${name}`);
  return new Response(whole, { headers: { 'content-type': name.endsWith('.wasm') ? 'application/wasm' : 'application/zip' } });
}

async function start(files: BootFiles, module: WebAssembly.Module | null): Promise<WebAssembly.Module | null> {
  const here = self as unknown as Record<string, unknown>;
  let compiled = module;
  here['fetch'] = (input: RequestInfo | URL): Promise<Response> => {
    const name = String(input instanceof Request ? input.url : input).split('/').pop()!;
    return name in files.octets ? read(files, name) : Promise.reject(new TypeError(`hors du paquet : ${name}`));
  };
  // Compiled once: the next worker starts with it.
  WebAssembly.instantiateStreaming = async (source, imports) => {
    const response = await source;
    compiled ??= await WebAssembly.compileStreaming(response).catch(async () => WebAssembly.compile(await (await read(files, 'pyodide.asm.wasm')).arrayBuffer()));
    return { module: compiled, instance: await WebAssembly.instantiate(compiled, imports) };
  };
  const grow = WebAssembly.Memory.prototype.grow;
  WebAssembly.Memory.prototype.grow = function (this: WebAssembly.Memory, pages) {
    if (this.buffer.byteLength + pages * 65_536 > MEMORY_MAX) throw new RangeError('mémoire');
    return grow.call(this, pages);
  };
  const python = await loadPyodide({
    indexURL: '/moteur/', packageBaseUrl: '/moteur/', createPyodideModule, lockFileContents: files.verrou, jsglobals: { Object },
  } as unknown as Parameters<typeof loadPyodide>[0]);
  const site = python.runPython('import site; site.getsitepackages()[0]') as string;
  python.FS.mkdirTree(site);
  python.FS.writeFile(`${site}/epreuve.py`, epreuve);
  python.runPython('import importlib; importlib.invalidate_caches()');
  python.runPython(BRIDGE);
  const heap = (python as unknown as { _module: { HEAP8: Int8Array } })._module;
  const memoire = (): number => heap.HEAP8.length;
  const bridge = python.runPython('epreuve') as { signal: unknown; memoire: unknown };
  python.globals.set('dit', () => tell({ type: 'test' }));
  bridge.signal = python.globals.get('_signal');
  bridge.memoire = memoire;
  engine = {
    verifier: python.globals.get('_verifier') as Engine['verifier'],
    lancer: python.globals.get('_lancer') as Engine['lancer'],
    memoire,
  };
  for (const name of REMOVED) Object.defineProperty(self, name, { value: undefined, configurable: true });
  return module === null ? compiled : null;
}

self.onmessage = async ({ data }: MessageEvent<ToWorker>) => {
  try {
    if (data.type === 'demarre') {
      tell({ type: 'pret', module: await start(data.fichiers, data.module) });
      return;
    }
    const spec = JSON.stringify(data.spec ?? {});
    const said = data.type === 'verifier' ? engine!.verifier(data.source, spec) : engine!.lancer(data.source, spec, JSON.stringify(data.appels));
    tell({ type: 'fini', resultat: JSON.parse(said), memoire: engine!.memoire() });
  } catch (error) {
    tell({ type: 'panne', message: error instanceof Error ? error.stack ?? error.message : String(error) });
  }
};
