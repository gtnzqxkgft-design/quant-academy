// Door to the account engine, in the main bundle: nothing is downloaded and nothing is asked online while the
// device has no account. With one, the engine arrives once the page is shown, so the opening stays as fast.

import { WITH_ACCOUNT } from './config';
import { accountRecord, onAccountRecord } from './record';
import type { Engine } from './engine';

let pending: Promise<Engine> | null = null;

/** The engine (session, sending, receiving), loaded once; a failed download is tried again at the next call. */
export function accountEngine(): Promise<Engine> {
  if (!import.meta.env.VITE_QA_CLOUD_URL) return Promise.reject(new Error('this app has no account'));      // config.ts
  if (pending === null) {
    pending = import('./engine').then((module) => module.engine());
    pending.catch(() => { pending = null; });
  }
  return pending;
}

let started = false;

export function startAccount(): void {
  if (!WITH_ACCOUNT || started || typeof window === 'undefined') return;
  started = true;
  const wake = () => { if (accountRecord() !== null) void accountEngine().catch(() => undefined); };
  const later = () => {
    if (typeof window.requestIdleCallback === 'function') window.requestIdleCallback(wake, { timeout: 2_000 });
    else window.setTimeout(wake, 800);
  };
  if (document.readyState === 'complete') later();
  else window.addEventListener('load', later, { once: true });
  onAccountRecord(wake);                                      // an account appears (this tab or another one)
  window.addEventListener('online', wake);                    // the engine could not be downloaded offline
}
