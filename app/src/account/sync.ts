// Sending and receiving (docs/quant_academy/V2.md §5): two append-only logs that must end up with the same
// events. The device comes first: an event is written here before anything is sent, and nothing received ever
// replaces an event already here. Every step can be interrupted and done again: sending twice adds nothing
// (key account + event_id), and the arrival cursor only moves once the received events are written.

import { db, type QaEvent } from '../store/db';
import { ANSWER_KINDS, isFull, noteRoom, onlyHere, unsaved, unsavedOnline } from '../store/unsaved';
import { CloudError, type Remote, type RemoteRow } from './remote';
import { noteElsewhere } from './resume';
import {
  accountDb, advance, markOnline, markRefused, onlineCount, onlineIds, refusedIds, syncState, updateSyncState,
} from './store';

export const BATCH = 200;                    // events in one sending
const BATCH_BYTES = 400_000;
const READ = 500;                            // events read at once on the device
const PAGE = 1000;                           // the service never gives more lines in one answer
const PACKET = 5000;                         // received lines written at once
const PACKET_MS = 3_000;                     // or what came in this time
export const OVERLAP = 400;                  // two sendings at the same time can appear out of order
const MAX_ISOLATION = 120;                   // sendings spent on finding refused events in one exchange

/** Events being written by this module: they come from the account, there is nothing to send. */
export const incoming = new Set<string>();

/** Events of this device not known to be online, oldest first; refused ones apart. */
export async function pendingIds(user: string): Promise<string[]> {
  const [total, online, refused] = await Promise.all([
    db.events.count(), onlineCount(user), accountDb.refused.where('user_id').equals(user).count(),
  ]);
  if (total === online + refused) return [];                    // nothing new: no need to read the keys
  const [ids, known, no] = await Promise.all([db.events.orderBy('ts').primaryKeys(), onlineIds(user), refusedIds(user)]);
  return ids.filter((id) => !known.has(id) && !no.has(id));
}

/** What waits on this device: everything, and the answers among it. */
export async function pendingCount(user: string): Promise<{ all: number; answers: number }> {
  const ids = await pendingIds(user);
  if (ids.length === 0) return { all: 0, answers: 0 };
  const answers = new Set(await db.events.where('kind').anyOf([...ANSWER_KINDS]).primaryKeys());
  return { all: ids.length, answers: ids.filter((id) => answers.has(id)).length };
}

/** An event marked as online but missing here (the browser lost its log): forget the mark, so it comes back. */
export async function audit(user: string): Promise<void> {
  const here = new Set(await db.events.toCollection().primaryKeys());
  const lost = [...await onlineIds(user)].filter((id) => !here.has(id));
  if (lost.length === 0) return;
  await accountDb.online.bulkDelete(lost.map((id): [string, string] => [user, id]));
}

/** Refused events get another chance (the service may have changed): on demand, and once a day. */
export async function retryRefused(user: string, olderThan: Date): Promise<void> {
  const limit = olderThan.toISOString();
  await accountDb.refused.where('user_id').equals(user).filter((row) => row.at <= limit).delete();
}

function batches(events: readonly QaEvent[]): QaEvent[][] {
  const out: QaEvent[][] = [];
  let batch: QaEvent[] = [];
  let bytes = 0;
  for (const event of events) {
    const size = JSON.stringify(event).length;
    if (batch.length > 0 && (batch.length >= BATCH || bytes + size > BATCH_BYTES)) {
      out.push(batch);
      batch = [];
      bytes = 0;
    }
    batch.push(event);
    bytes += size;
  }
  if (batch.length > 0) out.push(batch);
  return out;
}

/** These events are online now: written for the events of the log, noted in memory for those this device could not
 * write. A device without room cannot even note it: they are sent again at the next exchange, which adds nothing. */
export async function confirmOnline(user: string, ids: readonly string[]): Promise<void> {
  const held = new Set(unsaved().events.map((event) => event.event_id));
  unsavedOnline(ids);
  try {
    await markOnline(user, ids.filter((id) => !held.has(id)));
  } catch (error) {
    if (!isFull(error)) throw error;
    noteRoom(false);
  }
}

/** Sends everything that is not online yet, the events this device could not write included. A refused event is
 * isolated (the batch is cut in two until it is alone), kept on this device and counted; the others go through.
 * Throws a CloudError for the rest. */
export async function push(remote: Remote): Promise<{ sent: number; refused: number }> {
  const user = remote.user;
  const ids = await pendingIds(user);
  let sent = 0;
  let refused = 0;
  let isolation = MAX_ISOLATION;
  let top = 0;
  let direct = false;                                           // events that are not in the log of this device

  const send = async (events: QaEvent[]): Promise<void> => {
    try {
      top = Math.max(top, await remote.insert(events));
    } catch (error) {
      if (!(error instanceof CloudError) || error.kind !== 'data') throw error;
      isolation -= 1;
      if (isolation < 0) throw new CloudError('service', error.code);        // too many: the rest at the next exchange
      if (events.length === 1) {
        if (direct) return;                                                  // only in memory: tried again next time
        await markRefused(user, events[0]!.event_id, error.code);
        refused += 1;
        return;
      }
      const middle = Math.ceil(events.length / 2);
      await send(events.slice(0, middle));
      await send(events.slice(middle));
      return;
    }
    await confirmOnline(user, events.map((event) => event.event_id));
    sent += events.length;
  };

  for (let k = 0; k < ids.length; k += READ) {
    const events = (await db.events.bulkGet(ids.slice(k, k + READ))).filter((event) => event !== undefined);
    for (const batch of batches(events)) await send(batch);
  }
  direct = true;
  for (const batch of batches(onlyHere())) await send(batch);
  if (top > 0) await updateSyncState(user, { top: Math.max(top, (await syncState(user)).top) });
  return { sent, refused };
}

function isRow(row: unknown): row is RemoteRow {
  if (row === null || typeof row !== 'object') return false;
  const r = row as Record<string, unknown>;
  return typeof r['event_id'] === 'string' && typeof r['seq'] === 'number' && typeof r['ts'] === 'string' && typeof r['kind'] === 'string'
    && r['payload'] !== null && typeof r['payload'] === 'object' && !Array.isArray(r['payload']);
}

/** Which of these events are on this device. Many at once: reading every key is faster than looking for each. */
async function present(ids: readonly string[]): Promise<Set<string>> {
  return new Set(await (ids.length > 200 ? db.events.toCollection() : db.events.where('event_id').anyOf(ids)).primaryKeys());
}

/** Writes the received events that are not here yet. A kind this version does not know (a newer app on the
 * other device) is kept like the others: the reducers skip it, and the next version of the app will read it. */
async function merge(user: string, rows: readonly RemoteRow[]): Promise<number> {
  const events = rows.filter(isRow).map((row) => ({
    event_id: row.event_id, user_id: 'default', ts: row.ts, kind: row.kind, module_id: row.module_id, ref_id: row.ref_id,
    schema_v: row.schema_v, payload: row.payload,
  }) as QaEvent);
  if (events.length === 0) return 0;
  const ids = events.map((event) => event.event_id);
  for (const id of ids) incoming.add(id);
  try {
    const known = await present(ids);
    await noteElsewhere(events.filter((event) => !known.has(event.event_id)));        // before: an interruption forgets nothing
    const added = await db.transaction('rw', db.events, async () => {
      const here = await present(ids);
      const fresh = events.filter((event) => !here.has(event.event_id));
      await db.events.bulkAdd(fresh);
      return fresh.length;
    });
    await markOnline(user, ids);
    if (added > 0) noteRoom(true);
    return added;
  } finally {
    for (const id of ids) incoming.delete(id);
  }
}

/** Received lines, written by large packets: each writing makes the screens read the whole log again. A slow
 * reception is written every few seconds all the same, and what arrived before a failure is written too, so that
 * the next exchange starts from there. */
class Packet {
  added = 0;
  private rows: RemoteRow[] = [];
  private since = Date.now();
  constructor(private readonly user: string, private readonly written: (last: number) => Promise<void> = async () => undefined) {}

  /** Adds what `next` brings, and gives it back. */
  async take(next: () => Promise<RemoteRow[]>): Promise<RemoteRow[]> {
    let rows: RemoteRow[];
    try {
      rows = await next();
    } catch (error) {
      await this.write();
      throw error;
    }
    this.rows.push(...rows);
    if (this.rows.length >= PACKET || Date.now() - this.since >= PACKET_MS) await this.write();
    return rows;
  }

  async write(): Promise<number> {
    const rows = this.rows;
    this.rows = [];
    if (rows.length > 0) {
      this.added += await merge(this.user, rows);
      await this.written(rows[rows.length - 1]!.seq);
    }
    this.since = Date.now();
    return this.added;
  }
}

/** Every line after `after`, by increasing arrival number. The place is kept after each packet written: a first
 * reception cut again and again ends all the same. */
async function receiveAfter(remote: Remote, after: number): Promise<number> {
  const packet = new Packet(remote.user, (last) => advance(remote.user, last));
  let last = after;
  for (;;) {
    const rows = await packet.take(() => remote.rows(last, PAGE));
    if (rows.length < PAGE) return packet.write();
    last = rows[rows.length - 1]!.seq;
  }
}

/** Reads every identifier online, brings the missing events, and corrects what this device believes to be
 * online (events the service no longer has are sent again). */
async function fullCheck(remote: Remote): Promise<number> {
  const user = remote.user;
  const believed = await onlineIds(user);
  const there = new Set<string>();
  const missing: number[] = [];
  let last = 0;
  for (;;) {
    const page = await remote.ids(last, PAGE);
    for (const row of page) {
      there.add(row.event_id);
      if (!believed.has(row.event_id)) missing.push(row.seq);
    }
    if (page.length > 0) last = page[page.length - 1]!.seq;
    if (page.length < PAGE) break;
  }
  const packet = new Packet(user);
  for (let k = 0; k < missing.length; k += 100) await packet.take(() => remote.bySeq(missing.slice(k, k + 100)));
  const added = await packet.write();
  const gone = [...believed].filter((id) => !there.has(id));
  if (gone.length > 0) await accountDb.online.bulkDelete(gone.map((id): [string, string] => [user, id]));
  return added;
}

/** Receives what the other devices sent. The number of events online is compared with the number known here:
 * equal, there is nothing to do (one tiny request). Else, what arrived after the cursor; then a little before
 * it (a sending can appear after a later one); then, if a gap remains, every identifier. */
export async function pull(remote: Remote): Promise<{ added: number }> {
  const user = remote.user;
  const { cursor } = await syncState(user);
  let added = 0;
  const complete = async (): Promise<boolean> => await remote.count() === await onlineCount(user);
  let done = await complete();
  for (const after of new Set([cursor, Math.max(0, cursor - OVERLAP)])) {
    if (done) break;
    added += await receiveAfter(remote, after);
    done = await complete();
  }
  if (!done) {
    added += await fullCheck(remote);
    done = await complete();
  }
  // Complete: everything up to the highest number seen is here, the next exchange starts after it.
  if (done) await advance(user, (await syncState(user)).top);
  return { added };
}
