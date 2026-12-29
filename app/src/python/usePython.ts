// Whether a program can be run on this screen, in words when it cannot (docs/quant_academy/V2.md §4.1). Python is asked for as soon as a
// screen needs it, by the rules of the network of the courses (src/offline/courses.ts), and started once it is here.

import { useEffect, useState, useSyncExternalStore } from 'react';
import { bringPython, coursesState, lookAgain, onCourses, switchPython } from '../offline/courses';
import { megabytes, share } from '../offline/words';
import { hold, onPython, outilsDe, pythonPhase, readTools, start } from './python';

export type Etat = 'lecture' | 'ici' | 'demarre' | 'panne' | 'arrive' | 'attend' | 'coupe' | 'impossible';

export interface PythonHere {
  etat: Etat;
  titre: string;                                   // '' when there is nothing to say
  texte: string;
  geste: { label: string; faire: () => void } | null;
}

/** `needed`: this screen has a program to run; false: nothing is asked, nothing is started. `code`: that program, which may need NumPy or pandas. */
export function usePython(needed: boolean, code = ''): PythonHere {
  const courses = useSyncExternalStore(onCourses, coursesState, coursesState);
  const phase = useSyncExternalStore(onPython, pythonPhase, pythonPhase);
  const [looked, setLooked] = useState(false);
  const outils = outilsDe(code);
  const ready = courses.python.ready && (outils === null || courses.python.tools);

  useEffect(() => {
    if (!needed) return undefined;
    let alive = true;
    void lookAgain().catch(() => undefined).then(async () => {
      if (!alive) return;
      setLooked(true);
      await bringPython(false, outils !== null).catch(() => undefined);
    });
    const again = () => void bringPython(false, outils !== null).catch(() => undefined);
    window.addEventListener('online', again);
    return () => {
      alive = false;
      window.removeEventListener('online', again);
    };
  }, [needed, outils]);
  useEffect(() => {
    if (!needed || !ready) return undefined;
    const letGo = hold();
    readTools(outils);
    return letGo;
  }, [needed, ready, outils]);

  const said = (etat: Etat, titre = '', texte = '', geste: PythonHere['geste'] = null): PythonHere => ({ etat, titre, texte, geste });
  const bring = (label: string) => ({ label, faire: () => void bringPython(true, outils !== null).catch(() => undefined) });
  if (!needed || !looked || !courses.read) return said('lecture');
  if (ready && phase === 'panne') {
    return said('panne', 'Python n\'a pas pu démarrer.', 'Ton programme est gardé.', { label: 'Réessayer', faire: () => void start().catch(() => undefined) });
  }
  if (ready) return said(phase === 'pret' ? 'ici' : 'demarre');
  const { on, here, total } = courses.python;
  if (!courses.possible || (courses.total > 0 && total === 0)) {
    return said('impossible', 'Ce navigateur ne peut pas lancer Python.', 'Tu peux écrire ton programme : il est gardé. Pour le lancer, ouvre l\'app dans un navigateur plus récent.');
  }
  if (!on) {
    return said('coupe', 'Python n\'est pas sur cet appareil.', `Il pèse ${megabytes(total)}. Tu l'as retiré dans «\u202fMoi\u202f».`,
      { label: 'Télécharger Python', faire: () => void switchPython(true).catch(() => undefined) });
  }
  if (courses.trouble === 'place') return said('attend', 'Il n\'y a plus assez de place pour Python.', `Libère ${courses.short > 0 ? `environ ${megabytes(courses.short)}` : 'de la place'} sur cet appareil, puis réessaie. Ton programme est gardé.`, bring('Réessayer'));
  if (courses.busy && navigator.onLine !== false) return said('arrive', `Python arrive\u202f: ${share(here, total)}.`, 'Écris déjà ton programme : il est gardé.');
  if (total === 0) return said('attend', 'Python n\'est pas encore sur cet appareil.', 'Il arrive quand le réseau revient. Ton programme est gardé.', bring('Réessayer'));
  return said('attend', `Python n'est pas encore là\u202f: ${share(here, total)}.`,
    navigator.onLine === false ? 'Il arrive quand le réseau revient. Ton programme est gardé.' : 'Ton réseau est lent, compté, ou coupe : l\'app attend que tu demandes.',
    bring('Télécharger Python'));
}
