// The log of the account online, through the plain HTTP interface of the service: read and add, nothing
// else (the database refuses the rest). Every failure comes out as a CloudError that says what to do.

import type { QaEvent } from '../store/db';
import { wholeFetch } from '../offline/net';
import { CLOUD_KEY, CLOUD_URL } from './config';

/** offline: no answer; service: an error on the other side, try later; session: sign in again;
 * data: this batch is refused as it is, whatever the number of tries. */
export type CloudErrorKind = 'offline' | 'service' | 'session' | 'data';

export class CloudError extends Error {
  readonly kind: CloudErrorKind;
  readonly code: string;
  constructor(kind: CloudErrorKind, code = '') {
    super(`${kind} ${code}`.trim());
    this.kind = kind;
    this.code = code;
  }
}

/** A line of the online log: an event with its arrival number, without the account. */
export type RemoteRow = Omit<QaEvent, 'user_id' | 'kind' | 'schema_v'> & { kind: string; schema_v: number; seq: number };

export interface Remote {
  readonly user: string;
  /** Adds the events that are not online yet; returns the highest arrival number given (0 when all were known). */
  insert(events: readonly QaEvent[]): Promise<number>;
  count(): Promise<number>;
  rows(after: number, limit: number): Promise<RemoteRow[]>;
  ids(after: number, limit: number): Promise<{ event_id: string; seq: number }[]>;
  bySeq(seqs: readonly number[]): Promise<RemoteRow[]>;
}

const TIMEOUT_MS = 20_000;                   // without a single byte
const COLUMNS = 'event_id,seq,ts,kind,module_id,ref_id,schema_v,payload';

/** A whole answer of the service, or `offline`: no network, or nobody at the other end (src/offline/net.ts). */
export async function timedFetch(input: RequestInfo | URL, init: RequestInit = {}, ms = TIMEOUT_MS): Promise<Response> {
  try {
    return await wholeFetch(input, { ...init, cache: 'no-store' }, ms);
  } catch {
    throw new CloudError('offline');
  }
}

/** Whether the service itself answered: it speaks JSON, errors included. On some networks, a page to sign in to the Wi-Fi,
 * or to say that a site is blocked, answers in its place, sometimes with a status that says everything is fine. */
export const isService = (response: Response): boolean => response.status === 204 || /json/i.test(response.headers.get('content-type') ?? '');

/** The JSON of an answer; undefined for anything else. */
export async function jsonOf(response: Response): Promise<unknown> {
  return response.json().catch(() => undefined);
}

async function errorOf(response: Response): Promise<CloudError> {
  const body = await jsonOf(response) as { code?: unknown } | null | undefined;
  const code = typeof body?.code === 'string' ? body.code : String(response.status);
  if (!isService(response)) return new CloudError('service', code);          // neither the session nor the events are in question
  if (response.status === 401) return new CloudError('session', code);
  if (code === '23503') return new CloudError('session', code);              // the account no longer exists
  // The database says no to a value (classes 22 and 23), or the batch is not readable or too large.
  if (/^2[23][0-9A-Z]{3}$/.test(code) || code === 'PGRST102' || response.status === 413) return new CloudError('data', code);
  return new CloudError('service', code);
}

export function wireOf(event: QaEvent): Record<string, unknown> {
  const { event_id, ts, kind, module_id, ref_id, schema_v, payload } = event;
  return { event_id, ts, kind, module_id: module_id ?? null, ref_id: ref_id ?? null, schema_v, payload };   // same keys in every line
}

export function insertRequest(token: string, events: readonly QaEvent[]): { url: string; init: RequestInit } {
  return {
    url: `${CLOUD_URL}/rest/v1/qa_events?on_conflict=user_id,event_id&select=seq`,
    init: {
      method: 'POST',
      headers: {
        apikey: CLOUD_KEY, authorization: `Bearer ${token}`, 'content-type': 'application/json',
        prefer: 'resolution=ignore-duplicates,return=representation',
      },
      body: JSON.stringify(events.map(wireOf)),
    },
  };
}

/** The highest arrival number in the answer to an insertion (0: all were known); null when it is not such an answer. */
export function topOf(rows: unknown): number | null {
  if (!Array.isArray(rows) || rows.some((row: unknown) => typeof (row as { seq?: unknown } | null)?.seq !== 'number')) return null;
  return (rows as { seq: number }[]).reduce((top, row) => Math.max(top, row.seq), 0);
}

/** `access(renew)` gives a valid token; with `renew`, a new one (the service refused the current one). `stop`: the
 * exchange took too long and was given up, it asks for nothing more. */
export function remoteLog(user: string, access: (renew: boolean) => Promise<string>, stop?: AbortSignal): Remote {
  const send = async (make: (token: string) => { url: string; init: RequestInit }): Promise<Response> => {
    for (const renew of [false, true]) {
      if (stop?.aborted) throw new CloudError('offline');
      const { url, init } = make(await access(renew));
      const response = await timedFetch(url, init);
      if (response.ok) return response;
      const error = await errorOf(response);
      if (error.kind !== 'session' || renew) throw error;
    }
    throw new CloudError('session');
  };
  const read = (query: string, init: RequestInit = {}, prefer?: string) => send((token) => ({
    url: `${CLOUD_URL}/rest/v1/qa_events?${query}`,
    init: { ...init, headers: { apikey: CLOUD_KEY, authorization: `Bearer ${token}`, ...(prefer ? { prefer } : {}) } },
  }));
  const list = async <T>(query: string): Promise<T[]> => {
    const response = await read(query);
    try {
      const rows: unknown = await response.json();
      if (Array.isArray(rows)) return rows as T[];
    } catch {
      throw new CloudError('offline');                                       // cut in the middle of the answer
    }
    throw new CloudError('service', 'forme');
  };
  return {
    user,
    async insert(events) {
      const top = topOf(await jsonOf(await send((token) => insertRequest(token, events))));
      if (top === null) throw new CloudError('service', 'forme');            // nothing says they arrived: they go again
      return top;
    },
    async count() {
      const response = await read('select=seq&limit=1', { method: 'HEAD' }, 'count=exact');
      const total = Number(/\/(\d+)$/.exec(response.headers.get('content-range') ?? '')?.[1] ?? Number.NaN);
      if (!Number.isInteger(total)) throw new CloudError('service', 'total');
      return total;
    },
    rows: (after, limit) => list<RemoteRow>(`select=${COLUMNS}&seq=gt.${after}&order=seq.asc&limit=${limit}`),
    ids: (after, limit) => list<{ event_id: string; seq: number }>(`select=event_id,seq&seq=gt.${after}&order=seq.asc&limit=${limit}`),
    bySeq: (seqs) => list<RemoteRow>(`select=${COLUMNS}&seq=in.(${seqs.join(',')})&order=seq.asc`),
  };
}
