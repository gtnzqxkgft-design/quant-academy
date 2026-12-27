// One fetch for the whole app, on a network that may answer slowly, by halves, or never.

/** fetch with a time limit, body included: `ms` without receiving anything, and it is given up. The answer comes back
 * whole, so nobody ever waits for the end of a body that does not come. A slow network has its time: each piece
 * received starts the limit again. Rejects when there is no answer, or only a part of it.
 * `early`: the same request, already on its way (index.html). */
export async function wholeFetch(input: RequestInfo | URL, init: RequestInit, ms: number, early?: Promise<Response>): Promise<Response> {
  const abort = new AbortController();
  let timer: ReturnType<typeof setTimeout> | undefined;
  let giveUp: () => void = () => undefined;
  const late = new Promise<never>((_, reject) => {
    giveUp = () => {
      abort.abort();
      reject(new TypeError('no answer'));
    };
  });
  late.catch(() => undefined);
  const alive = () => {
    clearTimeout(timer);
    timer = setTimeout(giveUp, ms);
  };
  try {
    alive();
    const response = await Promise.race([early ?? fetch(input, { ...init, signal: abort.signal }), late]);
    const { statusText, headers } = response;
    const status = response.type === 'opaqueredirect' ? 302 : response.status;       // `redirect: 'manual'`: sent elsewhere, to sign in most of the time
    const reader = response.body?.getReader();
    if (reader === undefined) return new Response(null, { status, statusText, headers });
    const pieces: Uint8Array<ArrayBuffer>[] = [];
    for (;;) {
      alive();
      const { done, value } = await Promise.race([reader.read(), late]);
      if (done) break;
      pieces.push(value);
    }
    return new Response(status === 204 || status === 205 || status === 304 ? null : new Blob(pieces), { status, statusText, headers });
  } finally {
    clearTimeout(timer);
  }
}

/** `promise`, or null when it takes longer than `ms`. */
export async function within<T>(promise: Promise<T>, ms: number): Promise<T | null> {
  let timer: ReturnType<typeof setTimeout> | undefined;
  const late = new Promise<null>((resolve) => { timer = setTimeout(() => resolve(null), ms); });
  return Promise.race([promise, late]).finally(() => clearTimeout(timer));
}

// ---- a network that says nothing ---------------------------------------------------------------------------

const MUTE = 'qa-reseau-muet';                     // in localStorage: it lasts from one opening of the app to the next
let mute: boolean | null = null;

/** The last time a course was asked, nobody answered in time: nobody waits for the network when an older version is here. */
export function isMute(): boolean {
  if (mute === null) {
    try { mute = localStorage.getItem(MUTE) !== null; } catch { mute = false; }
  }
  return mute;
}

export function noteMute(on: boolean): void {
  if (isMute() === on) return;
  mute = on;
  try {
    if (on) localStorage.setItem(MUTE, '1');
    else localStorage.removeItem(MUTE);
  } catch {
    // No storage: known until this page is closed.
  }
}
