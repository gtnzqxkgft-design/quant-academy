// Theme and size of the text: the system's by default, or a choice kept on the device (docs/quant_academy/V2.md §8.3).
// index.html applies both before the first paint; this module keeps them in sync.

import { useEffect, useState } from 'react';
import { setKv } from '../store/db';
import { append, settingsChanged } from '../store/events';

export type ThemeChoice = 'systeme' | 'clair' | 'sombre';
const KEY = 'qa-theme';

/** Colour of the browser's own bar: the ground of the page (--qa-bg), or the top of the night band (--qa-nuit). */
const BAR = { light: '#F4F2ED', dark: '#10151C', night: '#1B344F' } as const;
let nights = 0;                                     // screens on show whose top is the night

export function storedTheme(): ThemeChoice {
  try {
    const value = localStorage.getItem(KEY);
    return value === 'clair' || value === 'sombre' ? value : 'systeme';
  } catch {
    return 'systeme';
  }
}

function systemDark(): boolean {
  return typeof matchMedia === 'function' && matchMedia('(prefers-color-scheme: dark)').matches;
}

function paintBar(): void {
  const color = nights > 0 ? BAR.night : document.documentElement.dataset.theme === 'dark' ? BAR.dark : BAR.light;
  document.querySelectorAll('meta[name="theme-color"]').forEach((meta) => {
    meta.setAttribute('content', color);
    meta.removeAttribute('media');
  });
}

export function applyTheme(choice: ThemeChoice = storedTheme()): void {
  const dark = choice === 'sombre' || (choice === 'systeme' && systemDark());
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
  paintBar();
}

export function initTheme(): void {
  applyTheme();
  applyTextSize();
  if (typeof matchMedia === 'function') {
    matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => applyTheme());
  }
}

export function setTheme(choice: ThemeChoice): void {
  try {
    if (choice === 'systeme') localStorage.removeItem(KEY);
    else localStorage.setItem(KEY, choice);
  } catch {
    // Storage blocked: the choice lasts for this page.
  }
  applyTheme(choice);
  void setKv('theme', choice);
  void append(settingsChanged({ theme: choice }));
  window.dispatchEvent(new Event('qa-theme'));
}

/** While the screen is on show, the bar of the browser carries on the night band that starts at its top (a phone). */
export function useNightBar(on = true): void {
  useEffect(() => {
    if (!on) return undefined;
    nights += 1;
    paintBar();
    return () => {
      nights -= 1;
      paintBar();
    };
  }, [on]);
}

/** The theme the page shows now (the choice, or the system's): follows every change. */
export function useDarkTheme(): boolean {
  const read = () => typeof document !== 'undefined' && document.documentElement.dataset.theme === 'dark';
  const [dark, setDark] = useState(read);
  useEffect(() => {
    const observer = new MutationObserver(() => setDark(read()));
    observer.observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
    setDark(read());
    return () => observer.disconnect();
  }, []);
  return dark;
}

// --- size of the text: 100, 115 or 130 %. It belongs to the screen in front of the student: it stays on the device, and is
// not written in the log. Every size of styles.css is in rem, so the whole app follows.

export type TextSize = 100 | 115 | 130;
export const TEXT_SIZES: readonly TextSize[] = [100, 115, 130];
const SIZE_KEY = 'qa-taille';

export function storedTextSize(): TextSize {
  try {
    const value = Number(localStorage.getItem(SIZE_KEY));
    return value === 115 || value === 130 ? value : 100;
  } catch {
    return 100;
  }
}

export function applyTextSize(size: TextSize = storedTextSize()): void {
  const root = document.documentElement;
  if (size === 100) delete root.dataset.taille;
  else root.dataset.taille = String(size);
}

export function setTextSize(size: TextSize): void {
  try {
    if (size === 100) localStorage.removeItem(SIZE_KEY);
    else localStorage.setItem(SIZE_KEY, String(size));
  } catch {
    // Storage blocked: the choice lasts for this page.
  }
  applyTextSize(size);
  window.dispatchEvent(new Event('qa-taille'));
}

/** [size on show, change it]. */
export function useTextSize(): [TextSize, (size: TextSize) => void] {
  const [size, setSize] = useState(storedTextSize);
  useEffect(() => {
    const follow = () => {
      const now = Number(document.documentElement.dataset.taille ?? 100);
      setSize(now === 115 || now === 130 ? now : 100);
    };
    window.addEventListener('qa-taille', follow);
    return () => window.removeEventListener('qa-taille', follow);
  }, []);
  return [size, setTextSize];
}
