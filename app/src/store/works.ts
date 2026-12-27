// Work done outside the app (docs/quant_academy/V2.md §3.3 and §5): the personal works (« travail ») and the
// spreadsheet files (« fichier »), and what the log says of each: put off, or done, with the criteria ticked. No event
// kind of its own: a card_answered whose payload has `travail`, so the account and the older versions of the app read it
// as a card read. Pure functions.

import { lessonChapters, type ChapterEntry } from '../content/loader';
import type { Manifest, WorkInfo } from '../content/types';
import type { QaEvent } from './db';
import { editionsOf, eventEdition, isCurrent, type Editions } from './editions';
import { chapterOfCard } from './derive';

export interface WorkRecord {
  id: string;                 // card id
  etat: 'reporte' | 'fait';   // the latest said
  coches: number[];           // travail: criteria ticked, by their place in the checklist (0-based)
  ts: string;
}

const numbers = (value: unknown): number[] => (Array.isArray(value)
  ? [...new Set(value.filter((n): n is number => Number.isInteger(n) && (n as number) >= 0))].sort((a, b) => a - b) : []);

/** What an event says of a work, or null: put off or done (`travail`), or the question of a file closed. */
export function workOfEvent(event: QaEvent): Omit<WorkRecord, 'id' | 'ts'> | null {
  if (event.kind !== 'card_answered') return null;
  const said = event.payload['travail'];
  if (said !== null && typeof said === 'object') {
    const { etat, coches } = said as Record<string, unknown>;
    return etat === 'fait' || etat === 'reporte' ? { etat, coches: numbers(coches) } : null;
  }
  return event.payload['carte'] === 'fichier' && event.payload['final'] === true ? { etat: 'fait', coches: [] } : null;
}

/** The state of each work, by card id: done once is done, whatever another device says later; else the latest. Works of an
 * earlier edition of their chapter say nothing of today's. */
export function deriveWorks(events: readonly QaEvent[], editions: Editions = new Map()): Map<string, WorkRecord> {
  const out = new Map<string, WorkRecord>();
  for (const event of events) {
    const said = workOfEvent(event);
    const id = event.ref_id;
    const chapter = id === null ? null : chapterOfCard(id);
    if (said === null || id === null || chapter === null) continue;
    if (!isCurrent(eventEdition(event, chapter), editions.get(chapter))) continue;
    const before = out.get(id);
    if (before === undefined || (before.etat === said.etat ? event.ts >= before.ts : said.etat === 'fait')) out.set(id, { id, ts: event.ts, ...said });
  }
  return out;
}

export interface WorkItem {
  entry: ChapterEntry;
  info: WorkInfo;
  record: WorkRecord;
}

export interface WorkLists {
  todo: WorkItem[];           // put off, in the order of the program
  done: WorkItem[];           // done, the latest first
  rewritten: ChapterEntry[];  // their cards changed since: what was put off there is to be found again in the lesson
}

/** The works the student has met, from the manifest alone (no chapter file is opened). */
export function worksOf(manifest: Manifest, events: readonly QaEvent[]): WorkLists {
  const records = deriveWorks(events, editionsOf(manifest));
  const todo: WorkItem[] = [];
  const done: WorkItem[] = [];
  const rewritten: ChapterEntry[] = [];
  const lost = new Set([...deriveWorks(events).values()].filter((r) => r.etat === 'reporte' && !records.has(r.id)).map((r) => chapterOfCard(r.id)));
  if (records.size + lost.size === 0) return { todo, done, rewritten };
  for (const entry of lessonChapters(manifest)) {
    if (lost.has(entry.chapter.id)) rewritten.push(entry);
    for (const info of entry.chapter.travaux ?? []) {
      const record = records.get(info.id);
      if (record) (record.etat === 'fait' ? done : todo).push({ entry, info, record });
    }
  }
  done.sort((a, b) => (a.record.ts < b.record.ts ? 1 : -1));
  return { todo, done, rewritten };
}
