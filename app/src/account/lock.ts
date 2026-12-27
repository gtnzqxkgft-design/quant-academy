// One tab at a time exchanges with the account. Web Locks when the browser has them; else a dated mark in
// localStorage, which is not perfectly exclusive: that is fine, since doing an exchange twice changes nothing.

const NAME = 'qa-compte';
const LEASE_KEY = 'qa-compte-verrou';
const LEASE_MS = 15_000;
const STUCK_MS = 90_000;                     // a tab put to sleep by the system in the middle of an exchange

let blockedSince: number | null = null;

async function leased<T>(work: () => Promise<T>): Promise<T | undefined> {
  const me = Math.random().toString(36).slice(2);
  const read = (): { by: string; until: number } | null => {
    try { return JSON.parse(localStorage.getItem(LEASE_KEY) ?? 'null') as { by: string; until: number } | null; } catch { return null; }
  };
  const write = () => { try { localStorage.setItem(LEASE_KEY, JSON.stringify({ by: me, until: Date.now() + LEASE_MS })); } catch { /* no storage: one tab */ } };
  const held = read();
  if (held !== null && held.by !== me && held.until > Date.now()) return undefined;
  write();
  await new Promise((resolve) => setTimeout(resolve, 60));
  if ((read()?.by ?? me) !== me) return undefined;           // another tab wrote its mark after this one
  const renew = setInterval(write, LEASE_MS / 3);
  try {
    return await work();
  } finally {
    clearInterval(renew);
    try { if (read()?.by === me) localStorage.removeItem(LEASE_KEY); } catch { /* idem */ }
  }
}

/** Runs `work` alone, or returns undefined at once when another tab is at it. */
export async function alone<T>(work: () => Promise<T>): Promise<T | undefined> {
  const locks = typeof navigator !== 'undefined' ? navigator.locks : undefined;
  if (!locks) return leased(work);
  const steal = blockedSince !== null && Date.now() - blockedSince > STUCK_MS;
  let free = false;
  const result = await locks.request(NAME, steal ? { steal: true } : { ifAvailable: true }, async (lock) => {
    if (lock === null) return undefined;
    free = true;
    return work();
  });
  blockedSince = free ? null : blockedSince ?? Date.now();
  return result as T | undefined;
}
