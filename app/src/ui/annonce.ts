// What a screen says without showing it: the title of the page, and the one zone a screen reader listens to.
//
//   useTitre('Quiz : Fractions');           // the title of this screen, while it is on show
//   annoncer('Juste. Question suivante.');  // read aloud at the next pause, on any screen

import { createElement, useEffect, type ReactElement } from 'react';

const APP = 'Quant Academy';
const ZONE = 'qa-annonces';

let general = '';                                    // of the route, set by the frame (ui/Shell.tsx)
const precis: { titre: string }[] = [];              // of the screens themselves, the last one counts
let said: string | null = null;

function poser(): void {
  const titre = precis.at(-1)?.titre ?? general;
  document.title = titre ? `${titre} · ${APP}` : APP;
}

/** The title of the screen, without the name of the app. Nothing while it is not known yet: the one of the route stays. */
export function useTitre(titre: string | null | undefined): void {
  useEffect(() => {
    if (!titre) return undefined;
    const mine = { titre };
    precis.push(mine);
    poser();
    return () => { precis.splice(precis.indexOf(mine), 1); poser(); };
  }, [titre]);
}

/** The title every screen of a route gets by default; a change of screen is said aloud, since nothing else tells it. */
export function useTitreGeneral(titre: string, path: string): void {
  useEffect(() => { general = titre; poser(); }, [titre]);
  useEffect(() => {
    const first = said === null;
    if (said === path) return undefined;
    said = path;
    if (first) return undefined;
    const id = window.setTimeout(() => annoncer(document.title.replace(` · ${APP}`, '')), 500);      // the screen has named itself by then
    return () => window.clearTimeout(id);
  }, [path]);
}

let later = 0;

/** Said by the screen reader when it has finished its sentence. The same words twice are said twice. */
export function annoncer(texte: string): void {
  const zone = document.getElementById(ZONE);
  if (!zone) return;
  zone.textContent = '';
  window.clearTimeout(later);
  later = window.setTimeout(() => { zone.textContent = texte; }, 60);
}

/** Mounted once, outside the screens (main.tsx): a zone that comes with its text is not read. */
export function ZoneAnnonces(): ReactElement {
  return createElement('div', { id: ZONE, className: 'sr-only', 'aria-live': 'polite', 'aria-atomic': true });
}
