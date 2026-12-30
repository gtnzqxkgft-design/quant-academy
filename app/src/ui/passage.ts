// From a course's plate to its page, and back: the plate itself grows into the header, so that the eye never loses it.
// Everywhere else, and where the browser has no view transitions or he asked for less motion, the page simply changes.

import { flushSync } from 'react-dom';
import type { AroundNavHandler } from 'wouter';

const NAME = 'qa-planche';
const MODULE = /^\/cours\/([A-Z]+-\d+)$/;
/** The new page reads his progress before it draws: past this wait it changes without the plate. */
const PATIENCE = 300;

let touched: Element | null = null;
document.addEventListener('click', (e) => { touched = e.target instanceof Element ? e.target : null; }, true);

function plate(id: string): HTMLElement | null {
  const all = [...document.querySelectorAll<HTMLElement>(`:is([data-module="${id}"], [data-reprise="${id}"]) :is(.qa-cover, .qa-plaque, .qa-modhead)`)].filter((one) => {
    const box = one.getBoundingClientRect();
    return box.width > 0 && box.bottom > 0 && box.top < window.innerHeight;
  });
  return all.find((one) => touched !== null && one.closest('[data-module], [data-reprise]')!.contains(touched)) ?? all[0] ?? null;
}

async function arrival(id: string, old: HTMLElement): Promise<HTMLElement | null> {
  for (const end = performance.now() + PATIENCE; performance.now() < end;) {
    const found = plate(id);
    if (found && found !== old) return found;
    await new Promise((resolve) => { setTimeout(resolve, 12); });
  }
  return null;
}

export const passage: AroundNavHandler = (navigate, to, options) => {
  const id = (MODULE.exec(to) ?? MODULE.exec(window.location.hash.slice(1)))?.[1];
  const start = id !== undefined && to.startsWith('/cours') ? plate(id) : null;
  if (id === undefined || start === null || !document.startViewTransition || window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    navigate(to, options);
    return;
  }
  let end: HTMLElement | null = null;
  start.style.viewTransitionName = NAME;
  const change = document.startViewTransition(async () => {
    start.style.viewTransitionName = '';
    flushSync(() => navigate(to, options));
    end = await arrival(id, start);
    if (end) end.style.viewTransitionName = NAME;
  });
  const clear = () => { if (end) end.style.viewTransitionName = ''; };
  change.finished.then(clear, clear);
  change.ready.catch(() => {});   // another change of page took over: this one is skipped, the page is right
};
