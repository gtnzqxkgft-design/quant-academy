// Theme: the system's by default, or a choice kept on the device (docs/quant_academy/V2.md §8.3).
// index.html applies the stored choice before the first paint; this module keeps it in sync.

import { useEffect, useState } from 'react';
import { setKv } from '../store/db';
import { append, settingsChanged } from '../store/events';

export type ThemeChoice = 'systeme' | 'clair' | 'sombre';
const KEY = 'qa-theme';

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

export function applyTheme(choice: ThemeChoice = storedTheme()): void {
  const dark = choice === 'sombre' || (choice === 'systeme' && systemDark());
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
  document.querySelectorAll('meta[name="theme-color"]').forEach((meta) => {
    meta.setAttribute('content', dark ? '#111216' : '#FAFAF7');
    meta.removeAttribute('media');
  });
}

export function initTheme(): void {
  applyTheme();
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
