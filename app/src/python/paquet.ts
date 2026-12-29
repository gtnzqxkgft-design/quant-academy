// Python on this device: 6,4 Mo in twelve slices, kept with the courses (docs/quant_academy/V2.md §5.2, src/offline/kept.ts).
// src/offline/courses.ts brings them, last, by the same rules as the courses; this file says whether they are all here, gives
// them to the worker, and has the switch of « Moi »: a device short of room can do without, and then nothing counts them.

import { complete, engineOf, forget, isSlice, keyOf, ownList, printOf, readSlice, slicesOf, toolsOf, versions } from '../offline/kept';
import type { PythonEngine } from '../content/types';
import type { BootFiles } from './python';

const SWITCH = 'qa-python';                        // in localStorage, 'non' when switched off: this device only

export function pythonOn(): boolean {
  try { return localStorage.getItem(SWITCH) !== 'non'; } catch { return true; }
}

/** The switch. Off, the files leave at once; on, courses.ts brings them back. */
export async function setPythonOn(on: boolean): Promise<void> {
  try {
    if (on) localStorage.removeItem(SWITCH);
    else localStorage.setItem(SWITCH, 'non');
  } catch {
    // No storage: known until the next opening.
  }
  if (on) return;
  for (const [path, prints] of await versions()) if (isSlice(path)) for (const print of prints) await forget(path, print);
}

/** Python as this version of the app starts it, all of it on the device; null otherwise. */
async function here(): Promise<PythonEngine | null> {
  if (!pythonOn()) return null;
  const engine = engineOf(await ownList());
  return engine !== null && complete(engine, await versions()) ? engine : null;
}

/** Whether a program can be written and checked now, with or without the network. */
export const pythonHere = async (): Promise<boolean> => await here().catch(() => null) !== null;

/** What the worker reads to start, or null when a slice of Python is missing. NumPy and pandas are named too: they may come later. */
export async function bootFiles(): Promise<BootFiles | null> {
  const engine = await here();
  if (engine === null) return null;
  const morceaux: Record<string, string[]> = {};
  const [octets, slices] = [{ ...engine.octets, ...toolsOf(engine)?.octets }, slicesOf(engine)];
  for (const name of Object.keys(octets)) {
    morceaux[name] = Object.keys(slices).filter((path) => path.includes(`/${name}.`)).sort().map((path) => keyOf(path, slices[path]![0]));
  }
  return { cache: 'qa-cours', morceaux, octets, verrou: engine.verrou };
}

/** Python did not start: reads its slices again, throws away those spoilt on the device and asks for them. True when they have
 * come back. When every slice is right, nothing is thrown away: on a slow network, or without one, they would be missed. */
export async function mend(): Promise<boolean> {
  const engine = await here();
  if (engine === null) return false;
  let spoilt = 0;
  for (const [path, [print]] of Object.entries(slicesOf(engine))) {
    const bytes = await readSlice(path, print);
    if (bytes === null && !(path in engine.fichiers)) continue;            // a tool on its way
    if (bytes !== null && await printOf(path, bytes) === print) continue;
    await forget(path, print);
    spoilt += 1;
  }
  if (spoilt === 0) return false;
  const { bringPython } = await import('../offline/courses');
  await bringPython();
  return pythonHere();
}
