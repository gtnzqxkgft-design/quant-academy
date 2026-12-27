// An online service and devices, in memory, for the tests of the account: the same requests as in the real
// life of the app (src/account/remote.ts), the same rules as app/supabase/schema.sql, and devices that each have
// their own IndexedDB, localStorage and modules.

import Dexie from 'dexie';
import { IDBFactory, IDBKeyRange } from 'fake-indexeddb';
import { vi } from 'vitest';
import type { QaEvent } from '../../src/store/db';

export interface CloudRow { user_id: string; event_id: string; seq: number; [column: string]: unknown }

const PASSWORD = 'phrase de test 1';

/** `lost`: the writing is done but its answer never comes. `down`: errors 500. `cut`: no network. `page`, `refus`: the
 * network answers in the place of the service, with a page (200, 401). `half`: written, but the answer is cut in the middle. */
export type Failure = 'ok' | 'lost' | 'down' | 'cut' | 'page' | 'refus' | 'half';

export class Cloud {
  rows: CloudRow[] = [];
  hidden = new Set<number>();                                  // committed later than their arrival number says
  requests: { method: string; url: URL; user: string | null; body: unknown }[] = [];
  failure: Failure = 'ok';
  closed = new Set<string>();                                  // sessions no longer accepted
  refuses: (event: QaEvent) => boolean = () => false;
  readsLeft = Infinity;                                        // pages given before the network is cut
  ahead = 0;                                                   // ms the clock of the device is ahead of this service
  private seq = 0;

  /** Arrival numbers have holes, as in the database. */
  add(user: string, events: readonly QaEvent[], visible = true): number {
    let top = 0;
    for (const { user_id: _local, ...event } of events) {
      this.seq += 1;
      if (this.rows.some((row) => row.user_id === user && row.event_id === event.event_id)) continue;
      this.rows.push({ ...structuredClone(event), user_id: user, seq: this.seq });
      if (!visible) this.hidden.add(this.seq);
      top = this.seq;
    }
    return top;
  }

  of(user: string): CloudRow[] {
    return this.rows.filter((row) => row.user_id === user && !this.hidden.has(row.seq)).sort((a, b) => a.seq - b.seq);
  }

  readonly fetch = async (input: RequestInfo | URL, init: RequestInit = {}): Promise<Response> => {
    const url = new URL(String(input));
    const method = init.method ?? 'GET';
    const user = /^Bearer jeton-(.+)$/.exec(new Headers(init.headers).get('authorization') ?? '')?.[1] ?? null;
    const body: unknown = typeof init.body === 'string' ? JSON.parse(init.body) : null;
    this.requests.push({ method, url, user, body });
    if (method === 'GET' && url.pathname.startsWith('/rest/') && (this.readsLeft -= 1) < 0) throw new TypeError('Failed to fetch');
    if (this.failure === 'cut') throw new TypeError('Failed to fetch');
    if (this.failure === 'down') return json(500, { message: 'panne' });
    if (this.failure === 'page' || this.failure === 'refus') {
      return new Response('<!doctype html><title>Accès bloqué</title>', { status: this.failure === 'page' ? 200 : 401, headers: { 'content-type': 'text/html' } });
    }
    const answer = url.pathname.startsWith('/auth/v1/') ? this.auth(url, body as Record<string, string>, user)
      : user === null || this.closed.has(user) ? json(401, { code: 'PGRST301' })
        : method === 'POST' ? this.insert(user, body as QaEvent[]) : this.select(user, url, method);
    if (this.failure === 'half') return new Response((await answer.text()).slice(0, 4), { status: answer.status, headers: answer.headers });
    if (this.failure === 'lost' && method === 'POST') throw new TypeError('Failed to fetch');
    return answer;
  };

  private auth(url: URL, body: Record<string, string>, user: string | null): Response {
    if (url.pathname.endsWith('/logout')) return new Response(null, { status: user ? 204 : 401 });
    const email = url.searchParams.get('grant_type') === 'password' ? body['email']! : (body['refresh_token'] ?? '').replace('suite-', '');
    if (url.searchParams.get('grant_type') === 'password' ? body['password'] !== PASSWORD : this.closed.has(email)) {
      return json(400, { error_code: url.searchParams.get('grant_type') === 'password' ? 'invalid_credentials' : 'refresh_token_not_found', msg: 'non' });
    }
    this.closed.delete(email);
    return json(200, {
      access_token: `jeton-${email}`, refresh_token: `suite-${email}`, token_type: 'bearer', expires_in: 3600,
      expires_at: Math.floor((Date.now() - this.ahead) / 1000) + 3600, user: { id: email, email, aud: 'authenticated', app_metadata: {}, user_metadata: {}, created_at: '' },
    });
  }

  private insert(user: string, events: QaEvent[]): Response {
    if (events.some((event) => !accepted(event) || this.refuses(event))) return json(400, { code: '23514' });   // the whole batch
    const before = this.rows.length;
    this.add(user, events);
    return json(201, this.rows.slice(before).map((row) => ({ seq: row.seq })));
  }

  private select(user: string, url: URL, method: string): Response {
    const all = this.of(user);
    const filter = url.searchParams.get('seq');
    let rows = all;
    if (filter?.startsWith('gt.')) rows = all.filter((row) => row.seq > Number(filter.slice(3)));
    else if (filter?.startsWith('in.')) {
      const wanted = new Set(filter.slice(4, -1).split(',').map(Number));
      rows = all.filter((row) => wanted.has(row.seq));
    }
    const page = rows.slice(0, Math.min(1000, Number(url.searchParams.get('limit') ?? 1000)));
    const columns = url.searchParams.get('select')!.split(',');
    const range = `${page.length > 0 ? `0-${page.length - 1}` : '*'}/${rows.length}`;
    if (method === 'HEAD') return new Response(null, { status: 200, headers: { 'content-range': range } });
    return json(200, page.map((row) => Object.fromEntries(columns.map((column) => [column, structuredClone(row[column])]))));
  }
}

/** The checks of app/supabase/schema.sql. */
export function accepted(event: QaEvent): boolean {
  const short = (value: string | null, max: number) => value === null || value.length <= max;
  return event.event_id.length >= 8 && event.event_id.length <= 64 && /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{6}Z$/.test(event.ts)
    && /^[a-z_]{3,40}$/.test(event.kind) && short(event.module_id, 32) && short(event.ref_id, 160)
    && event.payload !== null && typeof event.payload === 'object' && !Array.isArray(event.payload)
    && new TextEncoder().encode(JSON.stringify(event.payload)).length <= 65536;
}

function json(status: number, body: unknown): Response {
  return new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json' } });
}

/** A device: fresh storage and fresh modules. Only one is « in hand » at a time for localStorage and window. */
export async function device(cloud: Cloud) {
  Dexie.dependencies.indexedDB = new IDBFactory();
  Dexie.dependencies.IDBKeyRange = IDBKeyRange;
  const kept = new Map<string, string>();
  const page = Object.assign(new EventTarget(), { setTimeout, clearTimeout, setInterval, clearInterval, visibilityState: 'visible' });
  vi.stubGlobal('localStorage', {
    getItem: (key: string) => kept.get(key) ?? null, setItem: (key: string, value: string) => { kept.set(key, value); },
    removeItem: (key: string) => { kept.delete(key); },
  });
  vi.stubGlobal('window', page);
  vi.stubGlobal('document', page);
  vi.stubGlobal('location', new URL('http://localhost/#/'));
  vi.stubGlobal('navigator', { onLine: true });
  vi.stubGlobal('fetch', cloud.fetch);
  vi.stubEnv('VITE_QA_CLOUD_URL', 'http://compte.test');       // an app with an account (src/account/config.ts)
  vi.stubEnv('VITE_QA_CLOUD_KEY', 'essai');
  vi.resetModules();
  const local = await import('../../src/store/db');
  const sync = await import('../../src/account/sync');
  const store = await import('../../src/account/store');
  const remote = await import('../../src/account/remote');
  const record = await import('../../src/account/record');
  const journal = await import('../../src/store/events');
  const waiting = await import('../../src/store/unsaved');
  const tests = await import('../../src/store/moduleTest');
  const activity = await import('../../src/store/activity');
  const backup = await import('../../src/store/backup');
  const { applyResume } = await import('../../src/account/resume');
  const { engine } = await import('../../src/account/engine');
  const filled = new Set<string>();
  return {
    ...local, ...sync, ...store, ...remote, ...record, ...journal, ...waiting, ...tests, ...activity, ...backup, page, applyResume, startEngine: engine,
    remoteOf: (user: string) => remote.remoteLog(user, async () => `jeton-${user}`),
    async exchange(user: string) {
      const far = remote.remoteLog(user, async () => `jeton-${user}`);
      await sync.push(far);
      await sync.pull(far);
    },
    log: async () => canonical(await local.db.events.toArray()),
    /** The storage of the device is full: nothing new can be written, neither the progress nor the notes of the account. */
    fill(full: boolean) {
      if (filled.size === 0) {
        const refuse = () => { if (filled.has('plein')) throw new DOMException('The quota has been exceeded.', 'QuotaExceededError'); };
        for (const table of [local.db.events, local.db.kv, store.accountDb.online, store.accountDb.kv]) {
          (table as typeof local.db.events).hook('creating', refuse);
          (table as typeof local.db.events).hook('updating', refuse);
        }
      }
      filled.add('pose');
      if (full) filled.add('plein');
      else filled.delete('plein');
    },
  };
}

export type Device = Awaited<ReturnType<typeof device>>;

/** The whole log, comparable: same events, same content, whatever the order and the account. */
export function canonical(events: readonly object[]): string[] {
  const sorted = (value: unknown): unknown => (Array.isArray(value) ? value.map(sorted)
    : value !== null && typeof value === 'object'
      ? Object.fromEntries(Object.entries(value).filter(([key]) => key !== 'user_id' && key !== 'seq').sort(([a], [b]) => (a < b ? -1 : 1)).map(([key, v]) => [key, sorted(v)]))
      : value);
  return events.map((event) => JSON.stringify(sorted(event))).sort();
}

let clock = Date.parse('2026-12-22T10:00:00Z');
let serial = 0;

export function event(kind: string = 'card_answered', payload: Record<string, unknown> = {}, change: Partial<QaEvent> = {}): QaEvent {
  clock += 1000;
  serial += 1;
  return {
    event_id: `00000000-0000-4000-8000-${String(serial).padStart(12, '0')}`, user_id: 'default',
    ts: new Date(clock).toISOString().slice(0, 19) + '.000001Z', kind: kind as QaEvent['kind'], module_id: 'MATH-101',
    ref_id: 'MATH-101.C1.S1.c02', schema_v: 3,
    payload: { card_id: 'MATH-101.C1.S1.c02', edition: 1, statut: 'correct', essai: 1, final: true, kp: 'MATH-101.C1:S1', question_id: `Q${serial}`, ...payload },
    ...change,
  };
}

export const events = (n: number): QaEvent[] => Array.from({ length: n }, () => event());
export const password = PASSWORD;
