// The account at work (docs/quant_academy/V2.md §5): session, and the moments when the log is exchanged. Loaded
// on demand (start.ts). The app never waits for it: an answer is written on the device, and this module sends it
// a little later. Moments: sign-in, opening, 2.5 s after an event, back on screen, leaving the screen (a sending
// that outlives the page), network back, every minute while visible; after a failure, further and further apart.

import { GoTrueClient, isAuthRetryableFetchError, type AuthError, type Session } from '@supabase/auth-js';
import { flushActivity, resetActivity } from '../store/activity';
import { db, type QaEvent } from '../store/db';
import { clearUnsaved, isFull, noteRoom, onlyHere, onUnsaved, retryUnsaved, unsaved } from '../store/unsaved';
import { CLOUD_KEY, CLOUD_URL } from './config';
import { alone } from './lock';
import { accountRecord, onAccountRecord, rereadAccountRecord, setAccountBusy, setAccountRecord } from './record';
import { CloudError, insertRequest, isService, jsonOf, remoteLog, timedFetch, topOf } from './remote';
import { applyResume } from './resume';
import { accountDb, forgetAccounts, onlineIds, owner, setOwner, syncState, updateSyncState } from './store';
import { audit, confirmOnline, incoming, pendingCount, pendingIds, pull, push, retryRefused } from './sync';

const SESSION_KEY = 'qa-compte-session';
const ERASED_KEY = 'qa-compte-efface';           // changes each time the progress is erased from this device
const AFTER_EVENT_MS = 2_500;
const TICK_MS = 60_000;
const RETRY_S = [5, 15, 45, 120, 300, 600];
const KEEPALIVE_BYTES = 60_000;                  // the browser keeps at most 64 Ko of requests after the page is closed
const DAY_MS = 24 * 3_600_000;
const NO_ROOM_MS = 10 * 60_000;
const EXCHANGE_MS = 5 * 60_000;                  // an exchange still going on after this is given up; the next one goes on from there

/** What went wrong with the account, for a sentence on screen (words.ts). offline: this device has no network;
 * sans_reponse: it has one, and the online service does not answer. */
export type AccountProblem =
  | 'offline' | 'sans_reponse' | 'service' | 'identifiants' | 'non_active' | 'trop_d_essais' | 'code' | 'email'
  | 'mot_de_passe' | 'mot_de_passe_vide' | 'mot_de_passe_long' | 'email_pris' | 'complet' | 'compte_inconnu' | 'attente' | 'en_cours';

export class AccountFailure extends Error {
  readonly problem: AccountProblem;
  constructor(problem: AccountProblem) {
    super(problem);
    this.problem = problem;
  }
}

const noAnswer = (): AccountProblem => (navigator.onLine === false ? 'offline' : 'sans_reponse');
/** The answer may have been lost on the way after the work was done. */
const maybeDone = (problem: AccountProblem): boolean => problem === 'offline' || problem === 'sans_reponse' || problem === 'service';

/** How the last request of the sign-in library ended, for the case where it is still trying again. */
let authTrouble: 'offline' | 'service' = 'offline';

/** Requests of the sign-in library. A service that is down, paused or overloaded (any 5xx, too many requests while
 * renewing), or a page of the network in its place, must read as « try later »: the library closes the session on the
 * answers it does not know. The end of a session is counted from now on the clock of this device: with the date given
 * by the service, a clock an hour fast finds every session over, renews it at each request and sends nothing when the
 * page closes. */
const authFetch: typeof fetch = async (input, init) => {
  authTrouble = 'offline';
  const response = await timedFetch(input, init, 15_000);
  authTrouble = 'service';
  const url = String(input instanceof Request ? input.url : input);
  const renewing = url.includes('grant_type=refresh_token');
  if (response.status >= 500 || response.status === 408 || (renewing && response.status === 429) || !isService(response)) return new Response('{}', { status: 503 });
  if (!response.ok || !url.includes('/token?')) return response;
  const session = await response.json().catch(() => null) as { expires_in?: unknown } | null;
  if (typeof session?.expires_in !== 'number') return new Response('{}', { status: 503 });       // not an answer of the service
  return new Response(JSON.stringify({ ...session, expires_at: Math.floor(Date.now() / 1000) + session.expires_in }),
    { status: response.status, headers: { 'content-type': 'application/json' } });
};

function forgetSession(): void {
  try { localStorage.removeItem(SESSION_KEY); } catch { /* storage blocked: it was only in memory */ }
}

function erasedMark(): string | null {
  try { return localStorage.getItem(ERASED_KEY); } catch { return null; }
}

type Mode = 'push' | 'full';

interface Job {
  mode: Mode;
  wait: boolean;                                 // asked by the student: worth waiting for another tab to finish
  promise: Promise<boolean>;
}

function within<T>(promise: Promise<T>, ms: number, late: () => Error): Promise<T> {
  let timer = 0;
  return Promise.race([promise, new Promise<never>((_, reject) => { timer = window.setTimeout(() => reject(late()), ms); })])
    .finally(() => window.clearTimeout(timer));
}

export class Engine {
  private readonly auth = new GoTrueClient({
    url: `${CLOUD_URL}/auth/v1`, headers: { apikey: CLOUD_KEY }, storageKey: SESSION_KEY, persistSession: true,
    autoRefreshToken: false,                     // renewed when an exchange needs it, by the tab that does it
    detectSessionInUrl: false, fetch: authFetch,
  });
  private token: { value: string; user: string; until: number } | null = null;
  private readonly outbox = new Map<string, QaEvent>();        // of this page and this account, not confirmed online yet
  private readonly leaving = new Set<string>();                // in a sending that outlives the page
  private leavingBytes = 0;
  private tail: Promise<unknown> = Promise.resolve();
  private queued: Job | null = null;
  private pushTimer = 0;
  private retryTimer = 0;
  private failures = 0;
  private noRoomUntil = 0;                                     // this device could not write what it received: not asked again before
  private audited: string | null = null;                       // account whose log was checked since the page opened
  private seen = '';
  private account: string | null = null;                       // the account the outbox and the token belong to
  private erased = erasedMark();

  constructor() {
    db.events.hook('creating', (_key, event, transaction) => {
      if (incoming.has(event.event_id)) return;
      transaction.on('complete', () => this.onEvent(event));
    });
    onUnsaved(() => {
      for (const event of onlyHere()) if (!this.outbox.has(event.event_id)) this.onEvent(event);
    });
    onAccountRecord(() => this.onRecord());
    window.addEventListener('storage', (event) => { if (event.key === ERASED_KEY) this.leaveErased(); });
    window.addEventListener('pageshow', () => this.leaveErased());
    window.addEventListener('online', () => { this.forgetFailures(); void this.exchange('full'); });
    window.addEventListener('offline', () => { void this.exchange('push'); });          // notes that the network is gone
    window.addEventListener('pagehide', () => this.leave());
    document.addEventListener('visibilitychange', () => {
      if (document.visibilityState === 'hidden') this.leave();
      else {
        this.leaveErased();
        void this.exchange('full');
      }
    });
    window.setInterval(() => void this.tick(), TICK_MS);
    this.onRecord();
  }

  // ---- when -------------------------------------------------------------------------------------------

  /** Signed in, signed in again or answered the question, in this tab or another one: exchange at once. */
  private onRecord(): void {
    const record = accountRecord();
    if ((record?.id ?? null) !== this.account) {               // what waits here is in the log: it never goes to another account
      this.account = record?.id ?? null;
      this.outbox.clear();
      this.token = null;
    }
    const now = record === null ? '' : `${record.id} ${record.status}`;
    if (now === this.seen) return;
    this.seen = now;
    this.failures = 0;
    if (record?.status === 'ok') {
      for (const event of onlyHere()) this.outbox.set(event.event_id, event);
      void this.exchange('full');
    } else {
      window.clearTimeout(this.pushTimer);
      window.clearTimeout(this.retryTimer);
      this.pushTimer = this.retryTimer = 0;
    }
  }

  /** The progress was erased from this device in another tab: this page still holds some of it (the lesson on screen,
   * the time measured), which must not come back, or go to the next account. */
  private leaveErased(): void {
    const mark = erasedMark();
    if (mark === this.erased) return;
    this.erased = mark;
    this.outbox.clear();
    resetActivity();
    clearUnsaved();
    if (typeof location.reload !== 'function') return;
    history.replaceState(null, '', '#/');
    location.reload();
  }

  private onEvent(event: QaEvent): void {
    if (accountRecord()?.status !== 'ok') return;
    this.outbox.set(event.event_id, event);
    if (document.visibilityState === 'hidden') this.leave();
    else if (this.failures === 0) this.sendSoon(AFTER_EVENT_MS);
  }

  private sendSoon(ms: number): void {
    if (this.pushTimer !== 0) return;
    this.pushTimer = window.setTimeout(() => { this.pushTimer = 0; void this.exchange('push'); }, ms);
  }

  private async tick(): Promise<void> {
    const record = accountRecord();
    if (document.visibilityState !== 'visible' || record?.status !== 'ok' || this.failures > 0) return;
    // Both ways a moment ago, by another tab? A sending alone does not count: while the student answers here, what the
    // other devices did must still arrive. A date in the future comes from a clock that was put right since.
    const age = Date.now() - Date.parse((await syncState(record.id)).checked_at ?? '');
    if (age >= 0 && age < TICK_MS / 2 && this.outbox.size === 0) return;
    await this.exchange('full');
  }

  /** The network is back, or the student asks: what failed before counts no more. The sign-in library would answer from
   * memory for a minute after a renewal that failed (a field of its own; without it, it only takes that minute). */
  private forgetFailures(): void {
    this.failures = 0;
    (this.auth as unknown as { lastRefreshFailure: unknown }).lastRefreshFailure = null;
  }

  private retryLater(): void {
    const seconds = RETRY_S[Math.min(this.failures, RETRY_S.length - 1)]!;
    this.failures += 1;
    window.clearTimeout(this.retryTimer);
    this.retryTimer = window.setTimeout(() => { this.retryTimer = 0; void this.exchange('full'); }, seconds * (800 + 400 * Math.random()));
  }

  // ---- exchange ---------------------------------------------------------------------------------------

  /** Exchanges now, or right after the exchange in progress. true when everything here is online. */
  exchange(mode: Mode, wait = false): Promise<boolean> {
    if (this.queued !== null) {
      if (mode === 'full') this.queued.mode = 'full';
      this.queued.wait ||= wait;
      return this.queued.promise;
    }
    const job: Job = { mode, wait, promise: Promise.resolve(false) };
    job.promise = this.tail.then(async () => {
      this.queued = null;
      return this.once(job.mode, job.wait);
    });
    this.queued = job;
    this.tail = job.promise.catch(() => undefined);
    return job.promise;
  }

  private async once(mode: Mode, wait: boolean): Promise<boolean> {
    const record = accountRecord();
    if (record?.status !== 'ok') return false;
    const user = record.id;
    const note = (trouble: 'offline' | 'service') => updateSyncState(user, { trouble }).catch(() => undefined);
    window.clearTimeout(this.retryTimer);
    this.retryTimer = 0;
    if (navigator.onLine === false) {                            // the `online` event starts again
      await note('offline');
      return false;
    }
    setAccountBusy(true);
    const stop = new AbortController();
    try {
      const remote = remoteLog(user, (renew) => this.access(user, renew), stop.signal);
      const both = async (): Promise<boolean> => {
        if (this.audited !== user) {
          await audit(user);
          await retryRefused(user, new Date(Date.now() - DAY_MS));
          if (await owner() === undefined) await setOwner(record);
          this.audited = user;
        }
        const room = await retryUnsaved();
        await push(remote);
        if (!room) return onlyHere().length === 0;               // sent all the same; nothing can be received here
        const date = () => new Date().toISOString();
        if (mode === 'full' && (wait || Date.now() >= this.noRoomUntil)) {
          await pull(remote);
          if ((await pendingIds(user)).length > 0) await push(remote);      // the service had lost some
          await updateSyncState(user, { saved_at: date(), checked_at: date(), trouble: null });
          noteRoom(true);                                        // everything is here, and it could be noted
        } else await updateSyncState(user, { saved_at: date(), trouble: null });
        return true;
      };
      // Whatever never ends (a storage or a network that no longer answers) must not hold the next exchanges back.
      const work = () => within(both(), EXCHANGE_MS, () => { stop.abort(); return new CloudError('offline'); });
      let done = await alone(work);
      for (let k = 0; done === undefined && k < (wait ? 40 : 4); k += 1) {   // another tab is at it: it may miss the last event
        await new Promise((resolve) => setTimeout(resolve, 700));
        done = await alone(work);
      }
      if (done === undefined) {                                  // still at it: it does the work for both, check a little later
        this.sendSoon(2 * AFTER_EVENT_MS);
        return false;
      }
      this.failures = 0;
      await this.forgetSent(user);
      if (mode === 'full') void applyResume().catch(() => undefined);
      return done;
    } catch (error) {
      if (rereadAccountRecord()?.id !== user) return false;        // signed out or changed in the meantime, maybe in another tab
      if (error instanceof DOMException && error.name === 'AbortError') return false;       // another tab took over
      if (error instanceof CloudError && error.kind === 'session') {
        setAccountRecord({ ...record, status: 'expired' });
        return false;
      }
      if (isFull(error)) {                                       // said as such: it is not the service, and answers still go online
        noteRoom(false);
        this.noRoomUntil = Date.now() + NO_ROOM_MS;
        return false;
      }
      await note(error instanceof CloudError && error.kind === 'offline' ? 'offline' : 'service');
      this.retryLater();
      return false;
    } finally {
      setAccountBusy(false);
    }
  }

  /** A valid token of this account, renewed when it is about to expire or when the service refused it. */
  private async access(user: string, renew: boolean): Promise<string> {
    const read = async (): Promise<{ session: Session | null; error: AuthError | null }> => {
      const asked: Promise<{ data: { session: Session | null }; error: AuthError | null }> = renew ? this.auth.refreshSession() : this.auth.getSession();
      const { data, error } = await within(asked, 10_000, () => new CloudError(authTrouble));
      return { session: data.session, error };
    };
    let { session, error } = await read();
    if (error?.name === 'AuthRefreshDiscardedError') ({ session, error } = await read());     // another tab renewed it meanwhile
    if (session === null || session.user.id !== user) {
      if (error !== null && isAuthRetryableFetchError(error)) throw new CloudError((error.status ?? 0) === 0 ? 'offline' : 'service');
      throw new CloudError('session', error?.code ?? '');
    }
    this.token = { value: session.access_token, user, until: (session.expires_at ?? 0) * 1000 };
    return session.access_token;
  }

  private async forgetSent(user: string): Promise<void> {
    for (const id of unsaved().online) this.outbox.delete(id);
    const ids = [...this.outbox.keys()];
    if (ids.length === 0) return;
    const rows = await accountDb.online.bulkGet(ids.map((id): [string, string] => [user, id]));
    rows.forEach((row, k) => { if (row !== undefined) this.outbox.delete(ids[k]!); });
  }

  /** The page is leaving the screen: what this page wrote and nobody confirmed goes in one request the browser
   * finishes even if the page is closed. Best effort: the next opening sends whatever did not arrive. */
  private leave(): void {
    const record = accountRecord();
    if (record?.status !== 'ok' || this.token === null || this.token.user !== record.id || this.token.until < Date.now() + 5_000) return;
    const events: QaEvent[] = [];
    let bytes = 0;
    for (const event of this.outbox.values()) {
      if (this.leaving.has(event.event_id)) continue;
      const size = new TextEncoder().encode(JSON.stringify(event)).length;
      if (this.leavingBytes + bytes + size > KEEPALIVE_BYTES) break;
      bytes += size;
      events.push(event);
    }
    if (events.length === 0) return;
    const ids = events.map((event) => event.event_id);
    const { url, init } = insertRequest(this.token.value, events);
    this.leavingBytes += bytes;
    for (const id of ids) this.leaving.add(id);
    void fetch(url, { ...init, keepalive: true }).then(async (response) => {
      if (!response.ok || topOf(await jsonOf(response)) === null) return;
      await confirmOnline(record.id, ids);
      for (const id of ids) this.outbox.delete(id);
      if ((await pendingIds(record.id)).length === 0) await updateSyncState(record.id, { saved_at: new Date().toISOString(), trouble: null });
    }).catch(() => undefined).finally(() => {
      this.leavingBytes -= bytes;
      for (const id of ids) this.leaving.delete(id);
    });
  }

  // ---- what the student asks for ------------------------------------------------------------------------

  /** « Enregistrer maintenant »: both ways, refused events included. */
  async saveNow(): Promise<boolean> {
    const record = accountRecord();
    if (record?.status !== 'ok') return false;
    this.forgetFailures();
    flushActivity();
    await retryRefused(record.id, new Date());
    return this.exchange('full', true);
  }

  async signIn(email: string, password: string): Promise<void> {
    if (navigator.onLine === false) throw new AccountFailure('offline');
    const { data, error } = await this.auth.signInWithPassword({ email: email.trim().toLowerCase(), password });
    if (error !== null || data.user === null) {
      if (error !== null && isAuthRetryableFetchError(error)) throw new AccountFailure((error.status ?? 0) === 0 ? noAnswer() : 'service');
      if (error?.code === 'invalid_credentials') throw new AccountFailure('identifiants');
      if (error?.code === 'email_not_confirmed') throw new AccountFailure('non_active');
      if (error?.status === 429) throw new AccountFailure('trop_d_essais');
      throw new AccountFailure(error?.status === 400 || error?.status === 422 ? 'identifiants' : 'service');
    }
    await this.joined({ id: data.user.id, email: data.user.email ?? email.trim().toLowerCase() });
  }

  /** The progress already on this device is kept and joined with the account's, unless it belongs to another
   * account: then nothing moves before the student has answered. */
  private async joined(account: { id: string; email: string }): Promise<void> {
    const previous = await owner();
    const another = previous !== undefined && previous.id !== account.id && previous.email !== account.email
      && (await db.events.count() > 0 || unsaved().events.length > 0);
    if (!another) {
      await setOwner(account).catch((error: unknown) => {        // no room on this device: noted at a later exchange
        if (!isFull(error)) throw error;
        noteRoom(false);
      });
    }
    setAccountRecord({ ...account, status: another ? 'question' : 'ok' });
  }

  /** Answer to the question: `join` adds this device's progress to the new account; `replace` erases it from the
   * device (only when all of it is online in the former account) and shows the new account's. */
  async answerOtherAccount(choice: 'join' | 'replace'): Promise<void> {
    const record = accountRecord();
    if (record?.status !== 'question') return;
    if (choice === 'replace') {
      const previous = await owner();
      flushActivity();
      await new Promise((resolve) => setTimeout(resolve, 100));
      if (previous === undefined || !await everythingOnline(previous.id) || !await this.erase(previous)) throw new AccountFailure('attente');
    }
    await setOwner(record);
    setAccountRecord({ ...record, status: 'ok' });
  }

  /** Creates the account, then opens it. When the answer was lost on the way, the account may exist already with
   * this very password: opening it tells. */
  async create(email: string, password: string, code: string): Promise<void> {
    await this.askAndOpen('creer', email, password, code, (problem) => problem === 'email_pris' || maybeDone(problem));
  }

  /** Same thing for a forgotten password: a lost answer does not mean that it was not changed. */
  async newPassword(email: string, password: string, code: string): Promise<void> {
    await this.askAndOpen('nouveau_mot_de_passe', email, password, code, maybeDone);
  }

  private async askAndOpen(action: string, email: string, password: string, code: string, perhaps: (problem: AccountProblem) => boolean): Promise<void> {
    try {
      await this.ask(action, email, password, code);
    } catch (error) {
      if (!perhaps(error instanceof AccountFailure ? error.problem : 'service')) throw error;
      await this.signIn(email, password).catch(() => { throw error; });
      return;
    }
    await this.signIn(email, password);
  }

  private async ask(action: string, email: string, password: string, code: string): Promise<void> {
    if (navigator.onLine === false) throw new AccountFailure('offline');
    let response: Response;
    try {
      response = await timedFetch(`${CLOUD_URL}/functions/v1/compte`, {
        method: 'POST', headers: { apikey: CLOUD_KEY, 'content-type': 'application/json' },
        body: JSON.stringify({ action, email: email.trim().toLowerCase(), mot_de_passe: password, code }),
      }, 30_000);
    } catch {
      throw new AccountFailure(noAnswer());
    }
    const body = await jsonOf(response) as { ok?: unknown; erreur?: unknown } | null | undefined;
    if (response.ok && body?.ok === true) return;
    const known: readonly AccountProblem[] = ['code', 'email', 'mot_de_passe', 'mot_de_passe_long', 'email_pris', 'complet', 'compte_inconnu', 'trop_d_essais'];
    throw new AccountFailure(known.find((problem) => problem === body?.erreur) ?? 'service');
  }

  /** Signs this device out. The progress stays here; with `erase`, it is removed from this device, once both
   * sides have been found complete (else: `attente`, and nothing changes). */
  async signOut(erase = false): Promise<void> {
    const record = accountRecord();
    if (record === null) return;
    if (record.status === 'ok') {
      flushActivity();
      await new Promise((resolve) => setTimeout(resolve, 100));
      const saved = await within(this.exchange('full', true), erase ? 60_000 : 6_000, () => new Error('late')).catch(() => false);
      if (erase && (!saved || !await everythingOnline(record.id))) throw new AccountFailure('attente');
    } else if (erase) throw new AccountFailure('attente');
    // The session leaves the device at once; the service is told without waiting for its answer (a slow one would
    // come after the next sign-in).
    const session = await within(this.auth.getSession(), 4_000, () => new Error('late')).then((r) => r.data.session).catch(() => null);
    forgetSession();
    setAccountRecord(null);
    if (session !== null) {
      void fetch(`${CLOUD_URL}/auth/v1/logout?scope=local`, {
        method: 'POST', headers: { apikey: CLOUD_KEY, authorization: `Bearer ${session.access_token}` }, keepalive: true, cache: 'no-store',
      }).catch(() => undefined);
    }
    void this.tail.then(() => { if (accountRecord() === null) forgetSession(); });          // an exchange may have renewed it
    if (erase) {
      await within(this.tail, 10_000, () => new Error('late')).catch(() => undefined);
      await this.erase(record);
    }
  }

  /** Removes the progress of this account from this device, with everything known about its online copies. The other
   * tabs start again from an empty app (leaveErased). An event written at the very last moment is not online: it stays,
   * and so does the name of its account, so that another account is asked about it. true when nothing stays. */
  private async erase(account: { id: string; email: string }): Promise<boolean> {
    resetActivity();
    clearUnsaved();
    this.outbox.clear();
    this.erased = `${Date.now()}-${Math.random()}`;
    try { localStorage.setItem(ERASED_KEY, this.erased); } catch { /* storage blocked: one tab */ }
    await new Promise((resolve) => setTimeout(resolve, 150));    // what they were writing is written
    const online = await onlineIds(account.id);
    const left = await db.transaction('rw', db.events, db.kv, async () => {
      const here = await db.events.toCollection().primaryKeys();
      const kept = here.filter((id) => !online.has(id));
      if (kept.length === 0) await db.events.clear();
      else await db.events.bulkDelete(here.filter((id) => online.has(id)));
      await db.kv.where('key').notEqual('theme').delete();       // the look of the app belongs to the device
      return kept.length;
    });
    await forgetAccounts();
    if (left > 0) await setOwner(account);
    this.audited = null;
    return left === 0;
  }
}

/** Nothing on this device that the account does not have. */
export async function everythingOnline(user: string): Promise<boolean> {
  return onlyHere().length === 0 && (await pendingCount(user)).all === 0
    && await accountDb.refused.where('user_id').equals(user).count() === 0;
}

let instance: Engine | null = null;

export function engine(): Engine {
  instance ??= new Engine();
  return instance;
}
