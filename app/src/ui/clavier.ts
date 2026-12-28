// Keyboard of a computer: one listener for the whole app, the shortcuts of what is on screen, and the drawing of a key.
//
//   useRaccourcis([
//     { touches: '1-9', description: 'Choisir une réponse', action: (_e, n) => choisir(n - 1) },
//     { touches: 'Enter', description: 'Vérifier, puis continuer', action: verifier, champ: true, actif: pret },
//   ]);
//
// The last screen or part mounted is asked first; an action that returns false leaves the key to the next one. A letter,
// a digit or a sign typed in a field stays there, unless `champ`. Enter and Space keep their own effect on a button or a link.

import { createElement, useEffect, useRef, type ReactElement } from 'react';

export interface Raccourci {
  /** KeyboardEvent.key: 'Enter', ' ', 'Escape', 'ArrowRight', 's', '/', '?'. '1-9' stands for the nine digits. */
  touches: string | readonly string[];
  /** What it does, for the list (« ? »): an infinitive, no full stop. Without it, the shortcut works and is not listed. */
  description?: string;
  /** `n`: the digit, for '1-9'. Returns false when it had nothing to do. */
  action: (event: KeyboardEvent, n: number) => void | boolean;
  actif?: boolean;            // default true
  champ?: boolean;            // also while a field is being typed in (default: Escape only)
  feuille?: boolean;          // belongs to a sheet or a dialog: works while one is open (the others wait)
}

interface Pose { groupe: string; raccourcis: readonly Raccourci[] }
const poses: { current: Pose }[] = [];

const DIGITS = '1-9';

/** A place where what is typed is a text. A range, a box or a button is not one. */
export function dansUnChamp(target: EventTarget | null): boolean {
  if (!(target instanceof HTMLElement)) return false;
  if (target.isContentEditable || target.tagName === 'TEXTAREA' || target.tagName === 'SELECT') return true;
  return target instanceof HTMLInputElement && !/^(button|checkbox|radio|range|submit|reset|file|color|image)$/.test(target.type);
}

/** The focused control answers this key itself. */
function garde(event: KeyboardEvent): boolean {
  const target = event.target;
  if (!(target instanceof HTMLElement)) return false;
  const role = target.getAttribute('role');
  const control = target.matches('button, a[href], summary, input, select, textarea, [role="button"], [role="link"]');
  if (event.key === ' ') return control || role === 'radio' || role === 'checkbox' || role === 'switch';
  if (event.key === 'Enter') return target.matches('button, a[href], summary, [role="button"], [role="link"]') && role !== 'radio' && role !== 'checkbox';
  if (event.key.startsWith('Arrow')) return target.matches('input, select, textarea, [role="slider"], [role="radio"], [role="tab"], [role="option"]');
  return false;
}

const list = (touches: Raccourci['touches']): readonly string[] => (typeof touches === 'string' ? [touches] : touches);

/** The digit of the key, whatever the keyboard: on a French one the row gives « & é " » without Shift. */
function chiffre(event: KeyboardEvent): number {
  const typed = /^[1-9]$/.exec(event.key) ?? /^(?:Digit|Numpad)([1-9])$/.exec(event.code);
  return typed ? Number(typed[1] ?? typed[0]) : 0;
}

function convient(raccourci: Raccourci, event: KeyboardEvent, n: number): boolean {
  return list(raccourci.touches).some((touche) => (touche === DIGITS ? n > 0
    : touche.length === 1 ? touche.toLowerCase() === event.key.toLowerCase() : touche === event.key));
}

/** The shortcut called for by the key; exported for its test. */
export function surTouche(event: KeyboardEvent): void {
  if (event.defaultPrevented || event.isComposing || event.ctrlKey || event.metaKey || event.altKey) return;
  if (event.repeat && !event.key.startsWith('Arrow')) return;
  const champ = dansUnChamp(event.target);
  const ouverte = document.querySelector('dialog[open], [aria-modal="true"]') !== null;
  if (garde(event)) return;
  const n = chiffre(event);
  // The sign first, the place of the digit after: on some keyboards « / » shares the key of a digit.
  for (const digits of [false, true]) {
    for (const pose of [...poses].reverse()) {
      for (const raccourci of pose.current.raccourcis) {
        if (raccourci.actif === false || list(raccourci.touches).includes(DIGITS) !== digits) continue;
        if (ouverte && !raccourci.feuille) continue;
        if (champ && !(raccourci.champ ?? event.key === 'Escape')) continue;
        if (!convient(raccourci, event, digits ? n : 0)) continue;
        if (raccourci.action(event, n) === false) continue;
        event.preventDefault();
        return;
      }
    }
  }
}

if (typeof window !== 'undefined') window.addEventListener('keydown', surTouche);

/** The shortcuts of a screen or of a part of it, while it is mounted. `groupe`: the heading they get in the list. */
export function useRaccourcis(raccourcis: readonly Raccourci[], groupe = 'Sur cet écran'): void {
  const pose = useRef<Pose>({ groupe, raccourcis });
  pose.current = { groupe, raccourcis };
  useEffect(() => {
    poses.push(pose);
    return () => { poses.splice(poses.indexOf(pose), 1); };
  }, []);
}

export interface Ligne { touches: readonly string[]; description: string }

/** What the list shows now: the shortcuts on screen that say what they do, the nearest part first. One key, one line. */
export function raccourcisPoses(): { groupe: string; lignes: Ligne[] }[] {
  const groupes: { groupe: string; lignes: Ligne[] }[] = [];
  for (const { current } of [...poses].reverse()) {
    for (const raccourci of current.raccourcis) {
      if (raccourci.description === undefined) continue;
      const ligne = { touches: list(raccourci.touches), description: raccourci.description };
      const groupe = groupes.find((g) => g.groupe === current.groupe) ?? groupes[groupes.push({ groupe: current.groupe, lignes: [] }) - 1]!;
      if (!groupe.lignes.some((l) => l.description === ligne.description)) groupe.lignes.push(ligne);
    }
  }
  return groupes;
}

const NOMS: Record<string, string> = {
  Enter: 'Entrée', ' ': 'Espace', Escape: 'Échap', ArrowLeft: '←', ArrowRight: '→', ArrowUp: '↑', ArrowDown: '↓', [DIGITS]: '1 à 9',
};

export function nomTouche(touche: string): string {
  return NOMS[touche] ?? (touche.length === 1 ? touche.toLocaleUpperCase('fr-FR') : touche);
}

/** The key drawn on a button: <Touche t="Enter" />. It shows with a mouse and at least 1024 px (ui/base.css), and is not
 * read aloud. `toujours`: in the list of the shortcuts, on any screen. */
export function Touche({ t, toujours = false }: { t: string; toujours?: boolean }): ReactElement {
  return createElement('kbd', { className: 'qa-touche', 'data-toujours': toujours || undefined, 'aria-hidden': toujours ? undefined : true }, nomTouche(t));
}
