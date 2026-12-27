// Export and import of the progress (docs/quant_academy/V2.md §5): one JSON file with every event;
// the import merges on event_id (an event already there is skipped, never replaced) and reports what it
// did. An event that does not have the v2 envelope is counted as unreadable and left out.

import { db, EVENT_KINDS, type QaEvent } from './db';
import { unsaved } from './unsaved';

export const BACKUP_FORMAT = 'quant-academy-v2-progression';

export interface Backup {
  format: string;
  exporte_le: string;
  events: QaEvent[];
}

export interface ImportReport {
  read: number;               // events in the file
  added: number;
  already: number;            // same event_id already on this device
  unreadable: number;
}

const TS = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{6}Z$/;
const KINDS = new Set<string>(EVENT_KINDS);

export function isEvent(value: unknown): value is QaEvent {
  if (value === null || typeof value !== 'object') return false;
  const e = value as Record<string, unknown>;
  return typeof e['event_id'] === 'string' && e['event_id'].length >= 8 && typeof e['ts'] === 'string' && TS.test(e['ts'])
    && typeof e['kind'] === 'string' && KINDS.has(e['kind']) && e['schema_v'] === 3
    && (e['ref_id'] === null || typeof e['ref_id'] === 'string')
    && (e['module_id'] === null || typeof e['module_id'] === 'string')
    && e['payload'] !== null && typeof e['payload'] === 'object' && !Array.isArray(e['payload']);
}

export function makeBackup(events: readonly QaEvent[], now: Date = new Date()): Backup {
  const sorted = [...events].sort((a, b) => (a.ts < b.ts ? -1 : a.ts > b.ts ? 1 : a.event_id < b.event_id ? -1 : 1));
  return { format: BACKUP_FORMAT, exporte_le: now.toISOString(), events: sorted };
}

/** The events of a backup file (or of a bare list of events), and how many were unreadable. Throws a
 * French message when the file is not a backup at all. */
export function readBackup(text: string): { events: QaEvent[]; unreadable: number; read: number } {
  let data: unknown;
  try {
    data = JSON.parse(text);
  } catch {
    throw new Error('Ce fichier n\'est pas un fichier JSON lisible.');
  }
  const list = Array.isArray(data) ? data
    : data !== null && typeof data === 'object' && Array.isArray((data as Record<string, unknown>)['events'])
      ? (data as Record<string, unknown>)['events'] as unknown[] : null;
  if (list === null) throw new Error('Ce fichier ne contient pas de progression exportée par l\'app.');
  const events = list.filter(isEvent);
  return { events, unreadable: list.length - events.length, read: list.length };
}

/** Merge on event_id: what is new is added, what is known stays as it is. */
export function mergePlan(existing: ReadonlySet<string>, incoming: readonly QaEvent[]): { add: QaEvent[]; already: number } {
  const seen = new Set(existing);
  const add: QaEvent[] = [];
  let already = 0;
  for (const event of incoming) {
    if (seen.has(event.event_id)) {
      already += 1;
      continue;
    }
    seen.add(event.event_id);
    add.push(event);
  }
  return { add, already };
}

export async function exportEvents(): Promise<Backup> {
  return makeBackup([...await db.events.toArray(), ...unsaved().events]);       // what the device could not write too
}

export async function importEvents(text: string): Promise<ImportReport> {
  const { events, unreadable, read } = readBackup(text);
  const keys = await db.events.toCollection().primaryKeys();
  const { add, already } = mergePlan(new Set(keys), events);
  if (add.length > 0) await db.events.bulkAdd(add);
  return { read, added: add.length, already, unreadable };
}

/** File name of an export: 'quant-academy-progression-2026-12-16.json'. */
export function backupFileName(now: Date = new Date()): string {
  const day = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')}`;
  return `quant-academy-progression-${day}.json`;
}
