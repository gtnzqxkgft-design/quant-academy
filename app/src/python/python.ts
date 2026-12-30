// Python on this device: starts it, runs and checks programs, stops it (docs/quant_academy/V2.md §4.1 and §5.2). It lives in a
// worker of its own (worker.ts), one for the whole app: a program that never ends holds nobody back, since the page only has
// to throw the worker away and start another one, with the code already compiled.
//
// Who needs it says so (`hold`), and lets go when leaving: Python takes tens of megabytes of memory, so it is only there on a
// screen that has a program to write. academy/lab/epreuve.py says what a program is worth; nothing is decided here.

import type { Programme } from '../content/types';
import { bootFiles, mend } from './paquet';

// ---- what academy/lab/epreuve.py answers ----------------------------------------------------------------------

export interface Erreur { type: string; ligne: number | null; colonne: number | null; brut: string }
export interface Arret {
  cause: 'tours' | 'temps' | 'sortie' | 'memoire' | 'bloque' | 'plante';      // the last two are written here, never by epreuve.py: no news of the worker, or Python itself fell
  ligne: number | null;
  tours: number | null;
  noms: Record<string, string>;
}
export interface ResultatTest { ok: boolean; donne: string | null; erreur: Erreur | null; arret: Arret | null; absent: string | null }
export type Verdict =
  | { etat: 'juste'; tests: ResultatTest[]; dessins?: string[] }
  | { etat: 'faux'; tests: ResultatTest[]; rate: number; piege: number | null; dessins?: string[] }
  | { etat: 'erreur'; erreur: Erreur; sortie: string }
  | { etat: 'arret'; arret: Arret; sortie: string }
  | { etat: 'a_completer'; ligne: number }
  | { etat: 'consigne'; regle: number };
export interface Lancer { etat: 'fini' | 'erreur' | 'arret'; sortie: string; erreur: Erreur | null; arret: Arret | null; appels: string[]; dessins?: string[] }

// ---- between the page and the worker ----------------------------------------------------------------------------

/** What the worker needs to start: where the slices of each file are, in the cache of the courses. */
export interface BootFiles { cache: string; morceaux: Record<string, string[]>; octets: Record<string, number>; verrou: object }
/** The packages a program needs: none, NumPy, or pandas, which brings NumPy. */
export type Outils = 'numpy' | 'pandas' | null;
export type GesteMoteur =
  | { nom: 'monter'; fichiers: Record<string, string>; pypdf: ArrayBuffer }
  | { nom: 'lire'; octets: ArrayBuffer }
  | { nom: 'ouvrir'; cle: string; pages: string[][] }
  | { nom: 'poser'; cle: string; question: string };
export type ToWorker =
  | { type: 'demarre'; fichiers: BootFiles; module: WebAssembly.Module | null }
  | { type: 'outils'; outils: Outils }                             // reads them ahead: the screen that opens needs them
  | { type: 'verifier'; source: string; spec: Programme; outils: Outils }
  | { type: 'lancer'; source: string; spec: Programme | null; appels: string[]; outils: Outils }
  | { type: 'moteur'; geste: GesteMoteur; outils: null };           // src/moteur: a document of the student, read and questioned
export type FromWorker =
  | { type: 'pret'; module: WebAssembly.Module | null }            // the compiled code, for the next start
  | { type: 'panne'; message: string }
  | { type: 'test' }                                               // a test begins: the worker is alive
  | { type: 'page'; faites: number; total: number }                // a page of the document was read: alive too
  | { type: 'fini'; resultat: unknown; memoire: number };

const START_MS = 60_000;                     // also for NumPy and pandas, the first time
const GRACE_S = 2;                           // on top of the limit of the program: it stops by itself, most of the time
const HEAVY = 200 * 1024 * 1024;             // the memory of a worker never comes back: past this, the next program has a new one
const LEAVE_MS = 4_000;                      // from a card to the next one, Python stays

export class PythonError extends Error {
  /** absent: not on this device. panne: it does not start. arrete: the student stopped it. */
  constructor(readonly kind: 'absent' | 'panne' | 'arrete', message: string = kind) { super(message); }
}

export type Phase = 'repos' | 'demarre' | 'pret' | 'panne';

let phase: Phase = 'repos';
const listeners = new Set<() => void>();

function setPhase(next: Phase): void {
  if (phase === next) return;
  phase = next;
  for (const listener of [...listeners]) listener();
}

export const pythonPhase = (): Phase => phase;

export function onPython(listener: () => void): () => void {
  listeners.add(listener);
  return () => { listeners.delete(listener); };
}

let compiled: WebAssembly.Module | null = null;
let current: Worker | null = null;
let starting: Promise<Worker> | null = null;
let failStart: ((error: PythonError) => void) | null = null;
let round = 0;                               // a start that was given up does not come back after its worker
let holders = 0;
let leaving: ReturnType<typeof setTimeout> | undefined;

/** What these programs import, comments and texts aside: `import` is at the beginning of a line. */
export function outilsDe(...sources: string[]): Outils {
  const asks = (name: string): boolean => sources.some((source) => new RegExp(`^[ \\t]*(?:import|from)[ \\t]+(?:.*,[ \\t]*)?${name}\\b`, 'm').test(source));
  return asks('pandas') ? 'pandas' : asks('numpy') ? 'numpy' : null;
}

/** One worker, ready to run a program. */
async function open(): Promise<Worker> {
  const mine = round;
  const files = await bootFiles();
  if (files === null) throw new PythonError('absent');
  if (mine !== round) throw new PythonError('arrete');
  return new Promise<Worker>((resolve, reject) => {
    const worker = new Worker(new URL('./worker.ts', import.meta.url), { type: 'module', name: 'python' });
    current = worker;
    const over = (error: PythonError | null): void => {
      clearTimeout(timer);
      failStart = null;
      worker.onmessage = null;
      worker.onerror = null;
      if (error === null) {
        resolve(worker);
        return;
      }
      worker.terminate();
      if (current === worker) current = null;
      reject(error);
    };
    const timer = setTimeout(() => over(new PythonError('panne', 'pas de réponse')), START_MS);
    failStart = over;
    worker.onerror = (event) => {
      event.preventDefault();
      over(new PythonError('panne', event.message));
    };
    worker.onmessage = ({ data }: MessageEvent<FromWorker>) => {
      if (data.type === 'panne') over(new PythonError('panne', data.message));
      if (data.type !== 'pret') return;
      compiled ??= data.module;
      over(null);
    };
    worker.postMessage({ type: 'demarre', fichiers: files, module: compiled } satisfies ToWorker);
  });
}

/** Python, started when it is not. A start that fails is tried a second time when some of its files were damaged on the device,
 * once they have come back. */
export function start(): Promise<void> {
  if (starting === null) {
    setPhase('demarre');
    const task = open().catch(async (error: unknown) => {
      if (!(error instanceof PythonError) || error.kind !== 'panne' || !await mend()) throw error;
      compiled = null;
      return open();
    });
    starting = task;
    task.then(() => { if (starting === task) setPhase('pret'); }, (error: unknown) => {
      if (starting !== task) return;
      starting = null;
      setPhase(error instanceof PythonError && error.kind === 'panne' ? 'panne' : 'repos');
    });
  }
  return starting.then(() => undefined);
}

function drop(): void {
  round += 1;
  failStart?.(new PythonError('arrete'));
  current?.terminate();
  current = null;
  starting = null;
  setPhase('repos');
}

/** Another worker in the place of this one, if somebody still needs Python. */
function again(): void {
  drop();
  if (holders > 0) start().catch(() => undefined);
}

/** This screen needs Python: it starts now, and stays until the last one lets go. */
export function hold(): () => void {
  holders += 1;
  clearTimeout(leaving);
  start().catch(() => undefined);
  let held = true;
  return () => {
    if (!held) return;
    held = false;
    holders -= 1;
    if (holders === 0) letGo();
  };
}

function letGo(): void {
  clearTimeout(leaving);
  leaving = setTimeout(() => { if (holders === 0) drop(); }, LEAVE_MS);
}

// ---- one program at a time ----------------------------------------------------------------------------------------

let tail: Promise<unknown> = Promise.resolve();
let halt: (() => void) | null = null;        // stops the program that is running

/** Sends a program, and waits for as long as it gives news. `ended`: the answer when it gives none, or when the program brought Python
 * down (a list inside itself a thousand times, for one): it started, so the program is what to change. */
function send<T>(message: Exclude<ToWorker, { type: 'demarre' }>, seconds: number, ended: (arret: Arret) => T, suit?: (faites: number, total: number) => void): Promise<T> {
  const run = tail.then(async () => {
    await start();
    const worker = current;
    if (worker === null) throw new PythonError('arrete');
    return new Promise<T>((resolve, reject) => {
      let timer: ReturnType<typeof setTimeout> | undefined;
      const over = (): void => {
        clearTimeout(timer);
        halt = null;
        worker.onmessage = null;
        worker.onerror = null;
      };
      const alive = (wait = (seconds + GRACE_S) * 1000): void => {
        clearTimeout(timer);
        timer = setTimeout(() => {
          over();
          again();
          resolve(ended(without('bloque')));
        }, wait);
      };
      halt = () => {
        over();
        again();
        reject(new PythonError('arrete'));
      };
      worker.onerror = (event) => {
        event.preventDefault();
        over();
        again();
        resolve(ended(without('plante')));
      };
      worker.onmessage = ({ data }: MessageEvent<FromWorker>) => {
        if (data.type === 'test' || data.type === 'page') alive();
        if (data.type === 'page') suit?.(data.faites, data.total);
        if (data.type !== 'fini' && data.type !== 'panne') return;
        over();
        if (data.type === 'panne') {
          again();
          resolve(ended(without('plante')));
          return;
        }
        if (data.memoire > HEAVY) again();
        resolve(data.resultat as T);
      };
      alive(message.outils === null ? undefined : START_MS);
      worker.postMessage(message);
    });
  });
  tail = run.catch(() => undefined).then(() => { if (holders === 0) letGo(); });      // the screen was left meanwhile
  return run;
}

const without = (cause: 'bloque' | 'plante'): Arret => ({ cause, ligne: null, tours: null, noms: {} });

/** What this program is worth. Throws a PythonError when Python itself is missing, or was stopped. */
export function check(source: string, spec: Programme): Promise<Verdict> {
  return send<Verdict>({ type: 'verifier', source, spec, outils: outilsDe(source, spec.depart) }, spec.limite_s, (arret) => ({ etat: 'arret', arret, sortie: '' }));
}

/** Runs the program: its output, then what `appels` give. No verdict. */
export function run(source: string, spec: Programme | null, appels: string[] = []): Promise<Lancer> {
  return send<Lancer>({ type: 'lancer', source, spec, appels, outils: outilsDe(source, spec?.depart ?? '') }, spec?.limite_s ?? 5, (arret) => ({ etat: 'arret', sortie: '', erreur: null, arret, appels: [] }));
}

/** This screen has a program that needs them: they are read now, and not when « Vérifier » is pressed. */
export function readTools(outils: Outils): void {
  if (outils !== null) send({ type: 'outils', outils }, 0, () => null).catch(() => undefined);
}

/** One gesture of the engine that reads documents (src/moteur). null: Python gave no answer. */
export function moteur<T>(geste: GesteMoteur, suit?: (faites: number, total: number) => void): Promise<T | null> {
  return send<T | null>({ type: 'moteur', geste, outils: null }, 30, () => null, suit);
}

/** « Arrêter »: the program that is running, at once. */
export function stop(): void {
  halt?.();
}
