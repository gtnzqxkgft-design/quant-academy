// What this device knows about the online copy of its log, in a small database of its own
// (`quant-academy-compte`), so that the version of `quant-academy-v2` never changes because of the account.
// Everything here can be rebuilt from the two logs: losing it costs a longer first exchange, never an event.

import Dexie, { type Table } from 'dexie';
import type { AccountRecord } from './record';

export interface OnlineRow {
  user_id: string;
  event_id: string;
}

export interface RefusedRow extends OnlineRow {
  code: string;               // short code given by the online service
  at: string;
}

/** offline: no answer at all (no network, or nobody at the other end); service: an answer that is an error. */
export type Trouble = 'offline' | 'service';

export interface SyncState {
  cursor: number;             // the lines received up to this arrival number are on this device
  top: number;                // highest arrival number seen (own lines included)
  saved_at: string | null;    // last time everything here was online
  checked_at: string | null;  // last time both sides were found complete
  trouble: Trouble | null;    // how the last exchange ended
}

class AccountDatabase extends Dexie {
  online!: Table<OnlineRow, [string, string]>;       // events known to be online, by account
  refused!: Table<RefusedRow, [string, string]>;     // events the online service does not accept: kept here
  kv!: Table<{ key: string; value: unknown }, string>;

  constructor() {
    super('quant-academy-compte');
    this.version(1).stores({ online: '[user_id+event_id], user_id', refused: '[user_id+event_id], user_id', kv: '&key' });
  }
}

export const accountDb = new AccountDatabase();

async function get<T>(key: string): Promise<T | undefined> {
  return (await accountDb.kv.get(key))?.value as T | undefined;
}

const EMPTY: SyncState = { cursor: 0, top: 0, saved_at: null, checked_at: null, trouble: null };

export async function syncState(user: string): Promise<SyncState> {
  return { ...EMPTY, ...await get<Partial<SyncState>>(`sync:${user}`) };
}

export async function updateSyncState(user: string, change: Partial<SyncState>): Promise<void> {
  await accountDb.transaction('rw', accountDb.kv, async () => {
    await accountDb.kv.put({ key: `sync:${user}`, value: { ...await syncState(user), ...change } });
  });
}

/** Lines received and written up to `seq`: never goes back. */
export async function advance(user: string, seq: number): Promise<void> {
  await accountDb.transaction('rw', accountDb.kv, async () => {
    const { cursor, top } = await syncState(user);
    if (seq > cursor || seq > top) await updateSyncState(user, { cursor: Math.max(cursor, seq), top: Math.max(top, seq) });
  });
}

/** The account whose progress is on this device (kept after signing out). */
export type Owner = Pick<AccountRecord, 'id' | 'email'>;

export function owner(): Promise<Owner | undefined> {
  return get<Owner>('owner');
}

export async function setOwner(value: Owner | null): Promise<void> {
  if (value === null) await accountDb.kv.delete('owner');
  else await accountDb.kv.put({ key: 'owner', value: { id: value.id, email: value.email } });
}

/** Chapters touched on another device whose place is still to be worked out: chapter -> time (resume.ts). */
export async function resumeNotes(): Promise<Record<string, string>> {
  return await get<Record<string, string>>('resume') ?? {};
}

export async function updateResumeNotes(change: (notes: Record<string, string>) => void): Promise<void> {
  await accountDb.transaction('rw', accountDb.kv, async () => {
    const notes = await resumeNotes();
    change(notes);
    await accountDb.kv.put({ key: 'resume', value: notes });
  });
}

export async function onlineCount(user: string): Promise<number> {
  return accountDb.online.where('user_id').equals(user).count();
}

export async function onlineIds(user: string): Promise<Set<string>> {
  return new Set((await accountDb.online.where('user_id').equals(user).primaryKeys()).map(([, id]) => id));
}

export async function refusedIds(user: string): Promise<Set<string>> {
  return new Set((await accountDb.refused.where('user_id').equals(user).primaryKeys()).map(([, id]) => id));
}

export async function markOnline(user: string, ids: readonly string[]): Promise<void> {
  if (ids.length === 0) return;
  await accountDb.transaction('rw', accountDb.online, accountDb.refused, async () => {
    await accountDb.online.bulkPut(ids.map((event_id) => ({ user_id: user, event_id })));
    await accountDb.refused.bulkDelete(ids.map((id): [string, string] => [user, id]));
  });
}

export async function markRefused(user: string, id: string, code: string): Promise<void> {
  await accountDb.refused.put({ user_id: user, event_id: id, code, at: new Date().toISOString() });
}

/** Forget everything: this device is as if it had never had an account. */
export async function forgetAccounts(): Promise<void> {
  await accountDb.transaction('rw', accountDb.online, accountDb.refused, accountDb.kv, async () => {
    await accountDb.online.clear();
    await accountDb.refused.clear();
    await accountDb.kv.clear();
  });
}
