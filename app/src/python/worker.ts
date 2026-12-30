// Python itself (Pyodide), in a worker: see python.ts, the only one to speak to it. Everything it needs comes from the slices
// kept on this device (paquet.ts): its own `fetch` serves those and nothing else, so no other site is ever asked. Before the
// first program, what could reach the network or the data of the app is taken away: against accidents, it is not a wall.
//
// academy/lab/epreuve.py runs and corrects the programs, here as for the authors: same file, same verdict.

import { loadPyodide } from 'pyodide';
// @ts-expect-error no types in the package
import createPyodideModule from 'pyodide/pyodide.asm.mjs';
import epreuve from '../../../academy/lab/epreuve.py?raw';
import graphique from '../../../academy/lab/graphique.py?raw';
import pytestCourt from '../../../academy/lab/pytest_court.py?raw';
import scipyCourt from '../../../academy/lab/scipy_court.py?raw';
import terminal from '../../../academy/lab/terminal.py?raw';
import type { BootFiles, FromWorker, GesteMoteur, Outils, ToWorker } from './python';

const REMOVED = ['fetch', 'XMLHttpRequest', 'WebSocket', 'EventSource', 'WebTransport', 'indexedDB', 'caches', 'importScripts', 'Worker', 'BroadcastChannel'];
const FOLDER = '/programme';                 // where the programs run, empty at the start of each one, and of each test
const MEMORY_MAX = 384 * 1024 * 1024;        // more, and Python says MemoryError; a phone would close the page long before the 4 Go a program may ask for

/** Calls epreuve.py with JSON, in a folder of its own. */
const BRIDGE = `
import json, os, shutil, sys, epreuve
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
def _moteur(nom, *donnees):
    if 'moteur.pont' not in sys.modules:
        return json.dumps({'absent': 'moteur'})
    pont = sys.modules['moteur.pont']
    if nom == 'lire':
        dit = pont.lire(donnees[0].to_bytes(), donnees[1])
    elif nom == 'ouvrir':
        dit = pont.ouvrir(donnees[0], json.loads(donnees[1]))
    else:
        dit = pont.poser(*donnees)
    return json.dumps(dit, ensure_ascii=False)
def _lancer(source, spec, appels):
    _dossier()
    return json.dumps(epreuve.lancer(source, json.loads(spec), json.loads(appels)), ensure_ascii=False)
`;

/** NumPy and pandas: which file brings each one, and what it needs before. They are read when a program asks for them. */
const TOOLS: readonly (readonly [name: string, file: string])[] = [['numpy', 'numpy.zip'], ['pandas', 'pandas.zip']];

interface Engine {
  verifier: (source: string, spec: string) => string;
  lancer: (source: string, spec: string, appels: string) => string;
  memoire: () => number;
  outils: (wanted: Outils) => Promise<void>;
  moteur: (geste: GesteMoteur) => string;
}

const tell = (message: FromWorker): void => { self.postMessage(message); };
let engine: Engine | null = null;

/** One file of the package, put back together. A slice that begins like gzip is decompressed; something on the way may already have done it. */
async function read(files: BootFiles, name: string, store: CacheStorage): Promise<Response> {
  const cache = await store.open(files.cache);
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
  const store = caches;                        // taken away from the programs below
  here['fetch'] = (input: RequestInfo | URL): Promise<Response> => {
    const name = String(input instanceof Request ? input.url : input).split('/').pop()!;
    return name in files.octets ? read(files, name, store) : Promise.reject(new TypeError(`hors du paquet : ${name}`));
  };
  // Compiled once: the next worker starts with it.
  WebAssembly.instantiateStreaming = async (source, imports) => {
    const response = await source;
    compiled ??= await WebAssembly.compileStreaming(response).catch(async () => WebAssembly.compile(await (await read(files, 'pyodide.asm.wasm', store)).arrayBuffer()));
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
  python.FS.writeFile(`${site}/terminal.py`, terminal);          // the terminal and the drawing of the courses, read by epreuve.py when a program
  python.FS.writeFile(`${site}/graphique.py`, graphique);        // asks for them
  python.FS.writeFile(`${site}/scipy_court.py`, scipyCourt);     // likewise: what the courses use of SciPy and pytest
  python.FS.writeFile(`${site}/pytest_court.py`, pytestCourt);
  python.runPython('import importlib; importlib.invalidate_caches()');
  python.runPython(BRIDGE);
  const heap = (python as unknown as { _module: { HEAP8: Int8Array } })._module;
  const memoire = (): number => heap.HEAP8.length;
  const bridge = python.runPython('epreuve') as { signal: unknown; memoire: unknown };
  python.globals.set('dit', () => tell({ type: 'test' }));
  bridge.signal = python.globals.get('_signal');
  bridge.memoire = memoire;
  const placed = new Set<string>();
  const outils = async (wanted: Outils): Promise<void> => {
    if (wanted === null) return;
    for (const [name, file] of TOOLS) {
      if (!placed.has(name)) {
        python.unpackArchive(await (await read(files, file, store)).arrayBuffer(), 'zip', { extractDir: site });
        python.runPython(`import importlib; importlib.invalidate_caches(); import ${name}`);
        placed.add(name);
        tell({ type: 'test' });
      }
      if (name === wanted) return;
    }
  };
  const demande = python.globals.get('_moteur') as (...donnees: unknown[]) => string;
  const moteur = (geste: GesteMoteur): string => {
    if (geste.nom === 'lire') return demande('lire', new Uint8Array(geste.octets), (faites: number, total: number) => tell({ type: 'page', faites, total }));
    if (geste.nom === 'ouvrir') return demande('ouvrir', geste.cle, JSON.stringify(geste.pages));
    if (geste.nom === 'poser') return demande('poser', geste.cle, geste.question);
    python.unpackArchive(geste.pypdf, 'zip', { extractDir: site });
    python.FS.mkdirTree(`${site}/moteur`);
    for (const [name, text] of Object.entries(geste.fichiers)) python.FS.writeFile(`${site}/moteur/${name}`, text);
    python.runPython('import importlib; importlib.invalidate_caches(); import moteur.pont, pypdf');
    return '{}';
  };
  engine = {
    verifier: python.globals.get('_verifier') as Engine['verifier'],
    lancer: python.globals.get('_lancer') as Engine['lancer'],
    memoire,
    outils,
    moteur,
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
    if (engine === null) throw new Error('pas démarré');
    await engine.outils(data.outils);
    if (data.type === 'outils') {
      tell({ type: 'fini', resultat: null, memoire: engine.memoire() });
      return;
    }
    if (data.type === 'moteur') {
      tell({ type: 'fini', resultat: JSON.parse(engine.moteur(data.geste)), memoire: engine.memoire() });
      return;
    }
    tell({ type: 'test' });
    const spec = JSON.stringify(data.spec ?? {});
    const said = data.type === 'verifier' ? engine.verifier(data.source, spec) : engine.lancer(data.source, spec, JSON.stringify(data.appels));
    tell({ type: 'fini', resultat: JSON.parse(said), memoire: engine.memoire() });
  } catch (error) {
    tell({ type: 'panne', message: error instanceof Error ? error.stack ?? error.message : String(error) });
  }
};
