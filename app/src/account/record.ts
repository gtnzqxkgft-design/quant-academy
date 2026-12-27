// The account of this device, as the screens need it at once: a small line in localStorage, read without
// waiting, and an observable for React. It is in the main bundle, so it stays small: the session, the
// sending and the receiving are in engine.ts, loaded only when there is an account (start.ts).

import { useSyncExternalStore } from 'react';
import { WITH_ACCOUNT } from './config';

const KEY = 'qa-compte';

/** ok: connected. expired: the session is over, the student has to sign in again (nothing is lost).
 * question: this device holds the progress of another account, and nothing moves before the answer. */
export type AccountStatus = 'ok' | 'expired' | 'question';

export interface AccountRecord {
  id: string;
  email: string;
  status: AccountStatus;
}

const STATUSES: ReadonlySet<unknown> = new Set<AccountStatus>(['ok', 'expired', 'question']);

function parse(text: string | null): AccountRecord | null {
  if (text === null) return null;
  try {
    const value = JSON.parse(text) as Partial<AccountRecord> | null;
    return value !== null && typeof value.id === 'string' && typeof value.email === 'string' && STATUSES.has(value.status)
      ? value as AccountRecord : null;
  } catch {
    return null;
  }
}

function load(): AccountRecord | null {
  if (!WITH_ACCOUNT) return null;
  try {
    return parse(localStorage.getItem(KEY));
  } catch {
    return null;                                   // storage blocked: no account on this device
  }
}

let current: AccountRecord | null = load();
let stored = true;                                 // false when the storage refused the last change
const listeners = new Set<() => void>();

function changed(): void {
  for (const listener of [...listeners]) listener();
}

export function accountRecord(): AccountRecord | null {
  return current;
}

/** The record as it is now in the storage: another tab may have changed it a moment ago. */
export function rereadAccountRecord(): AccountRecord | null {
  if (!stored) return current;
  const now = load();
  if (JSON.stringify(now) !== JSON.stringify(current)) {
    current = now;
    changed();
  }
  return current;
}

export function setAccountRecord(next: AccountRecord | null): void {
  if (JSON.stringify(next) === JSON.stringify(current)) return;
  current = next;
  try {
    if (next === null) localStorage.removeItem(KEY);
    else localStorage.setItem(KEY, JSON.stringify(next));
    stored = true;
  } catch {
    stored = false;                                // storage blocked: the account lasts for this page
  }
  changed();
}

export function onAccountRecord(listener: () => void): () => void {
  listeners.add(listener);
  return () => { listeners.delete(listener); };
}

// Signed in, signed out or expired in another tab.
if (typeof window !== 'undefined') {
  window.addEventListener('storage', (event) => {
    if (event.key !== KEY && event.key !== null) return;
    current = load();
    changed();
  });
}

export function useAccountRecord(): AccountRecord | null {
  return useSyncExternalStore(onAccountRecord, accountRecord, accountRecord);
}

// ---- the exchange in progress, in this tab ----------------------------------------------------------------

let busy = false;
const busyListeners = new Set<() => void>();

export function setAccountBusy(value: boolean): void {
  if (busy === value) return;
  busy = value;
  for (const listener of [...busyListeners]) listener();
}

export function useAccountBusy(): boolean {
  return useSyncExternalStore((listener) => {
    busyListeners.add(listener);
    return () => { busyListeners.delete(listener); };
  }, () => busy, () => busy);
}
