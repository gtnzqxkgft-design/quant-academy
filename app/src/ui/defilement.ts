// Where each screen was left. « Précédent » gives back the very place; so does coming back to a tab by a link (the end of a
// lesson, the cross). Any other screen opens at its top.

const TABS = ['/', '/cours', '/moi'];                // the screens that are returned to
const KEY = 'qa-places';
const PATIENCE_MS = 2500;                            // the page may still be growing: courses, images

interface Places { entries: Record<string, number>; tabs: Record<string, number> }
let places: Places = { entries: {}, tabs: {} };
let entry = '';
let path = '';
let stop: () => void = () => undefined;
let going = false;                                   // on its way back: the places passed through are not kept

const here = (): string => `/${location.hash.replace(/^#?\/?/, '').split('?')[0]}`;
const idOf = (state: unknown): string | null => {
  const id = (state as { qaPlace?: unknown } | null)?.qaPlace;
  return typeof id === 'string' ? id : null;
};

function keep(): void {
  if (!entry || going) return;
  places.entries[entry] = window.scrollY;
  if (TABS.includes(path)) places.tabs[path] = window.scrollY;
}

function name(): string {
  const id = idOf(history.state) ?? `${Date.now().toString(36)}${Math.random().toString(36).slice(2, 6)}`;
  history.replaceState({ ...(history.state as object | null), qaPlace: id }, '');
  return id;
}

/** Goes to `y` as soon as the page is long enough, then holds it while the page settles; any gesture of the student ends it. */
function goTo(y: number): void {
  stop();
  const start = performance.now();
  let reached = 0;
  let frame = 0;
  const gestures = ['wheel', 'touchstart', 'pointerdown', 'keydown'] as const;
  const end = () => {
    cancelAnimationFrame(frame);
    gestures.forEach((type) => window.removeEventListener(type, end));
    stop = () => undefined;
    going = false;
  };
  const step = () => {
    const now = performance.now();
    const room = document.documentElement.scrollHeight - window.innerHeight;
    if (room >= y - 1) {
      if (Math.abs(window.scrollY - y) > 1) window.scrollTo({ top: y });
      reached ||= now;
    }
    if ((reached && now - reached > 300) || now - start > PATIENCE_MS) end();
    else frame = requestAnimationFrame(step);
  };
  gestures.forEach((type) => window.addEventListener(type, end, { passive: true }));
  stop = end;
  going = true;
  frame = requestAnimationFrame(step);
}

/** Before React renders: its listener must come first, while the page left is still the one on screen. */
export function initDefilement(): void {
  if (!('scrollRestoration' in history)) return;
  history.scrollRestoration = 'manual';
  try { places = { entries: {}, tabs: {}, ...JSON.parse(sessionStorage.getItem(KEY) ?? '{}') as Partial<Places> }; } catch { /* no storage: this page only */ }
  const again = idOf(history.state);
  entry = name();
  path = here();
  const left = again === null ? undefined : places.entries[again];
  if (left) goTo(left);                                                                  // the page was reloaded

  window.addEventListener('scroll', keep, { passive: true });
  window.addEventListener('hashchange', () => {
    keep();
    stop();
    const before = path;
    const known = idOf(history.state);
    entry = name();
    path = here();
    const back = known !== null ? places.entries[known] : undefined;
    const tab = TABS.includes(path) ? places.tabs[path] : undefined;
    if (back !== undefined) goTo(back);
    else if (path === before) return;                                                    // the same screen, opened otherwise
    else if (tab) goTo(tab);
    else window.scrollTo({ top: 0 });
  });
  window.addEventListener('pagehide', () => {
    keep();
    const recent = Object.entries(places.entries).slice(-60);
    try { sessionStorage.setItem(KEY, JSON.stringify({ entries: Object.fromEntries(recent), tabs: places.tabs })); } catch { /* same */ }
  });
}

/** The tab already on show, touched again: back to its top. */
export function versLeHaut(): void {
  stop();
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches || window.scrollY > 4 * window.innerHeight;
  window.scrollTo({ top: 0, behavior: calm ? 'auto' : 'smooth' });
}
