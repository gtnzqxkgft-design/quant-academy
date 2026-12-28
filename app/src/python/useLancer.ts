// « Lancer » (docs/quant_academy/V2.md §4.1): one program at a time, what it gives, and what is said of its errors. Shared by the program to write
// (CodeAnswer.tsx), which checks with the same `go`, and the free try (TryIt.tsx).

import { useCallback, useEffect, useRef, useState } from 'react';
import type { Programme } from '../content/types';
import { arretDit, enFrancais, erreurTitre, virgule, type Dit } from './erreurs';
import { PythonError, run, stop, type Lancer } from './python';

const SLOW_MS = 400;                               // « Arrêter » takes the place of the buttons after this

/** Leaves the program on a touch screen: the keyboard goes, and what is said takes its place. */
export const leave = (): void => { if (document.activeElement instanceof HTMLTextAreaElement && matchMedia('(pointer: coarse)').matches) document.activeElement.blur(); };

/** Runs one thing at a time, and says when it lasts. */
function useRunning() {
  const [running, setRunning] = useState(false);
  const [slow, setSlow] = useState(false);
  const busy = useRef(false);
  const alive = useRef(true);
  useEffect(() => {
    alive.current = true;
    return () => {
      alive.current = false;
      if (busy.current) stop();                    // the screen is left: its program too
    };
  }, []);
  /** null: stopped, or the screen is no longer there. */
  const go = useCallback(async <T,>(work: () => Promise<T>): Promise<T | null> => {
    if (busy.current) return null;
    busy.current = true;
    setRunning(true);
    const timer = setTimeout(() => setSlow(true), SLOW_MS);
    try {
      const result = await work();
      return alive.current ? result : null;
    } catch (error) {
      if (!(error instanceof PythonError)) throw error;
      return null;                                 // usePython says what is wrong with Python itself
    } finally {
      clearTimeout(timer);
      busy.current = false;
      if (alive.current) {
        setRunning(false);
        setSlow(false);
      }
    }
  }, []);
  return { running, slow, go };
}

/** « Lancer », for the question and for the free try: the output, and what is said of an error. */
export function useLancer(programme: Programme | null, source: string) {
  const { running, slow, go } = useRunning();
  const [seen, setSeen] = useState<{ lancer: Lancer; dit: Dit | null; warning: Dit['phrase'] | null } | null>(null);
  const appels = programme?.tests.filter((test) => !test.cache && test.appel !== null && test.avec === null).map((test) => test.appel!) ?? [];
  const launch = async (): Promise<void> => {
    leave();
    const lancer = await go(() => run(source, programme, appels));
    if (lancer === null) return;
    const plain = { html: null, suite: [], brut: null, note: null };
    const dit: Dit | null = lancer.erreur !== null
      ? { ...plain, titre: erreurTitre(lancer.erreur), phrase: enFrancais(lancer.erreur.brut, source, lancer.erreur.ligne), brut: lancer.erreur.brut, ligne: lancer.erreur.ligne }
      : lancer.arret !== null ? { ...plain, titre: 'Arrêté par l\'app', phrase: arretDit(lancer.arret, source), ligne: lancer.arret.ligne } : null;
    setSeen({ lancer, dit, warning: virgule(source)?.dit ?? null });
  };
  return { running, slow, go, seen, launch, appels, clear: useCallback(() => setSeen(null), []) };
}
