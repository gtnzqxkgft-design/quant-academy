// What covers the screen, measured and kept in CSS variables on <html>, so that nothing that is read or typed stays under it
// (styles.css: scroll-padding, .qa-main, .qa-actionbar):
//   --qa-bas      the tab bar, safe area included (0 when it is away)
//   --qa-action   the bar of the main button, with the correction that rises over it
//   --qa-haut     the bar that stays at the top of a lesson
//   --qa-clavier  the keyboard, where the browser lays it over the page (iPhone); 0 where it shrinks the page

import { useCallback, useRef } from 'react';
import { dansUnChamp } from './clavier';

export type Bord = '--qa-bas' | '--qa-action' | '--qa-haut';

/** <nav ref={useHauteur('--qa-bas')}>: the variable follows the height of the element, and goes away with it. */
export function useHauteur(bord: Bord): (element: HTMLElement | null) => void {
  const watcher = useRef<ResizeObserver | null>(null);
  return useCallback((element: HTMLElement | null) => {
    const root = document.documentElement;
    watcher.current?.disconnect();
    watcher.current = null;
    if (!element || typeof ResizeObserver !== 'function') {
      root.style.removeProperty(bord);
      return;
    }
    const measure = () => root.style.setProperty(bord, `${Math.round(element.offsetHeight)}px`);
    watcher.current = new ResizeObserver(measure);
    watcher.current.observe(element);
    measure();
  }, [bord]);
}

const LEAST = 120;                         // px: a keyboard, not the bar of the browser that folds

/** Follows the keyboard: its height where it lies over the page, and data-clavier="ouvert" on <html> while it is there.
 * The field being typed in is brought back above it, clear of the bars. */
export function initEcran(): void {
  const view = window.visualViewport;
  if (!view) return;
  const root = document.documentElement;
  let tallest = window.innerHeight;
  let width = window.innerWidth;
  let open = false;
  const follow = () => {
    if (window.innerWidth !== width) { width = window.innerWidth; tallest = 0; }        // turned: another height
    tallest = Math.max(tallest, window.innerHeight);
    const typing = dansUnChamp(document.activeElement) && matchMedia('(pointer: coarse)').matches && view.scale < 1.05;
    const over = Math.round(window.innerHeight - view.offsetTop - view.height);
    const now = typing && tallest - view.height > LEAST;
    root.style.setProperty('--qa-clavier', `${now && over > 0 ? over : 0}px`);
    if (now) root.dataset.clavier = 'ouvert'; else delete root.dataset.clavier;
    if (now && !open) requestAnimationFrame(() => requestAnimationFrame(() => document.activeElement?.scrollIntoView({ block: 'nearest' })));      // once its keys are drawn
    open = now;
  };
  view.addEventListener('resize', follow);
  view.addEventListener('scroll', follow);
  document.addEventListener('focusin', follow);
  document.addEventListener('focusout', () => requestAnimationFrame(follow));
}
