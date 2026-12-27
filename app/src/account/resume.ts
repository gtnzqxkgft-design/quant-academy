// « Continuer » on another device (docs/quant_academy/V2.md §5): the place in a lesson is kept on each device
// (kv `last-chapter` and `pos:<chapter>`, written by screens/Lesson.tsx). When the events received show that the
// student went on elsewhere since, the place is worked out from them and written in the same two keys, so the
// screens read it as usual. No new table online: the log already says which card was the last one.

import type { ChapterContent } from '../content/types';
import { ContentError, loadChapter } from '../content/loader';
import { afterClosed, buildSlots, openingSlot, serieOf, slotAfter } from '../engine/lesson/plan';
import type { Position } from '../screens/Lesson';
import { db, getKv, setKv, type EventKind, type QaEvent } from '../store/db';
import { chapterOfCard, closedByTest, deriveProgress, passedByTest } from '../store/derive';
import { currentPlace, eventEdition } from '../store/editions';
import { unsaved } from '../store/unsaved';
import { resumeNotes, updateResumeNotes } from './store';

/** What says where the student is in a lesson: its cards, and the tests of its sections. */
const LESSON_KINDS: ReadonlySet<EventKind> = new Set<EventKind>([
  'card_answered', 'card_skipped', 'mission_answered', 'hint_revealed', 'solution_revealed', 'section_tested',
]);

function cardOf(event: QaEvent): string | null {
  const card = event.payload['card_id'];
  return typeof card === 'string' ? card : null;
}

/** The chapter of an event of a lesson, or null for every other event. */
export function chapterOfEvent(event: QaEvent): string | null {
  if (!LESSON_KINDS.has(event.kind) || event.payload['hors_lecon'] === true) return null;
  const chapter = event.payload['chapitre'];
  if (event.kind === 'section_tested') return typeof chapter === 'string' ? chapter : null;
  const card = cardOf(event);
  return card === null ? null : chapterOfCard(card);
}

/** Said known by the test of its section: the lesson goes on after it. */
const passes = (event: QaEvent): boolean => (event.kind === 'section_tested' ? event.payload['reussi'] === true
  : event.kind === 'card_skipped' && event.payload['raison'] === 'section_connue');

/** Time of the last event of the lesson of each chapter. */
export function lastByChapter(events: readonly QaEvent[]): Map<string, string> {
  const out = new Map<string, string>();
  for (const event of events) {
    const chapter = chapterOfEvent(event);
    if (chapter !== null && event.ts > (out.get(chapter) ?? '')) out.set(chapter, event.ts);
  }
  return out;
}

/** Where the student stands in a chapter according to its events: on the last card if it is not finished, else
 * on the next one (a summary between two sections is passed); on the first card of a section whose test was missed;
 * after a section passed by its test, where the lesson goes on. A card of such a section answered since, on a device
 * that did not know, changes nothing: nothing is left to do there. null when the log says nothing about the cards of
 * today. `events`: at least every event of the lesson of the chapter. */
export function placeFrom(chapter: ChapterContent, events: readonly QaEvent[]): Position | null {
  const mine = events.filter((event) => chapterOfEvent(event) === chapter.id && eventEdition(event, chapter.id) === chapter.edition);
  const progress = deriveProgress(mine, new Map([[chapter.id, chapter.edition]])).get(chapter.id);
  const slots = buildSlots(chapter);
  const closed = closedByTest(progress);
  const slotOf = (event: QaEvent): number => {
    if (event.kind === 'section_tested') {
      return slots.findIndex((slot) => slot.kind === 'card' && slot.index === 0 && `${chapter.id}.${chapter.sections[slot.section]!.id}` === event.ref_id);
    }
    const isReturn = event.kind === 'card_answered' && event.payload['retour_mission'] === true;
    return isReturn ? slots.findIndex((slot) => slot.kind === 'mission_return')
      : slots.findIndex((slot) => (slot.kind === 'card' || slot.kind === 'mission') && slot.card?.id === cardOf(event));
  };
  let last: QaEvent | null = null;
  let ts = '';
  let k = -1;
  for (const event of mine) {
    const at = slotOf(event);
    if (at < 0) continue;
    if (event.ts > ts) ts = event.ts;
    if (!passes(event) && afterClosed(slots, at, closed) !== at) continue;
    if (last === null || event.ts > last.ts || (event.ts === last.ts && at > k)) {                  // written together: the furthest
      last = event;
      k = at;
    }
  }
  if (last === null) return null;
  const finished = last.kind === 'mission_answered' || last.kind === 'card_skipped'
    || (last.kind === 'card_answered' ? last.payload['final'] === true : progress?.cards.get(cardOf(last)!)?.done === true);
  if (passes(last)) {
    k = slotAfter(slots, slots[k]!.section);                                  // only what was left of it was passed: never by the card
  } else if (finished) {
    for (k += 1; k < slots.length - 1; k += 1) {
      const slot = slots[k]!;
      if (slot.kind === 'section_end') continue;
      if (slot.kind === 'card' && slot.card?.only_if_error) {                 // shown only after an error in its series
        const serie = serieOf(chapter, slot.card.id);
        if (serie === null || (progress?.cards.get(serie.id)?.errors ?? 0) === 0) continue;
      }
      break;
    }
  }
  const slot = slots[afterClosed(slots, Math.min(k, slots.length - 1), closed)]!;
  const section = chapter.sections[slot.section];
  return {
    key: slot.key, section: slot.section, index: slot.index, sections: chapter.sections.length,
    cards: section?.cards.length ?? 0, section_title: section?.titre ?? '', edition: chapter.edition, ts, elsewhere: true,
  };
}

/** Remembers the chapters touched by events received from another device (before they are written, so that an
 * interruption forgets nothing). */
export async function noteElsewhere(events: readonly QaEvent[]): Promise<void> {
  const touched = lastByChapter(events);
  if (touched.size === 0) return;
  await updateResumeNotes((notes) => {
    for (const [chapter, ts] of touched) if (ts > (notes[chapter] ?? '')) notes[chapter] = ts;
  });
}

/** The cards a chapter opens at without a place: the first one, or the one after the sections passed by their test. */
function openings(chapter: ChapterContent, events: readonly QaEvent[]): string[] {
  const slots = buildSlots(chapter);
  const progress = deriveProgress(events, new Map([[chapter.id, chapter.edition]])).get(chapter.id);
  return [0, openingSlot(slots, 0, passedByTest(progress))].flatMap((k) => slots[k]?.key ?? []);
}

/** The place saved here is in a section closed by its test. */
function inClosed(chapter: ChapterContent, events: readonly QaEvent[], saved: Position): boolean {
  const slots = buildSlots(chapter);
  const at = slots.findIndex((slot) => slot.key === currentPlace(saved, chapter.id, chapter.edition)?.key);
  return at >= 0 && afterClosed(slots, at, closedByTest(deriveProgress(events, new Map([[chapter.id, chapter.edition]])).get(chapter.id))) !== at;
}

interface LastChapter { id: string; ts: string }

/** 'YYYY-MM-DDTHH:MM:SS.mmmZ' and '….ffffffZ' compared on the millisecond both have. */
const newer = (a: string, b: string | undefined): boolean => b === undefined || a.slice(0, 23) > b.slice(0, 23);

let applying: Promise<void> | null = null;

/** Moves the saved places forward for the chapters noted above, when what was done elsewhere is more recent than
 * what this device shows, or when it closed the section this device is in. A chapter that cannot be read now
 * (offline) stays noted for the next exchange. */
export function applyResume(): Promise<void> {
  applying ??= apply().finally(() => { applying = null; });
  return applying;
}

async function apply(): Promise<void> {
  const notes = Object.entries(await resumeNotes()).sort((a, b) => (a[1] < b[1] ? 1 : -1));
  if (notes.length === 0) return;
  const events = [...await db.events.where('kind').anyOf([...LESSON_KINDS]).toArray(), ...unsaved().events];
  const lastTs = lastByChapter(events);
  const latest = [...lastTs].reduce((a, b) => (b[1] > a[1] ? b : a), ['', '']);
  for (const [chapterId, ts] of notes) {
    const alone = (lastTs.get(chapterId) ?? '') <= ts;                        // nothing done here since
    if (alone || events.some((event) => passes(event) && chapterOfEvent(event) === chapterId)) {
      let chapter: ChapterContent | null = null;
      try {
        chapter = await loadChapter(chapterId);
      } catch (error) {
        if (error instanceof ContentError && error.network) continue;
      }
      if (chapter !== null) {
        const saved = await getKv<Position>(`pos:${chapterId}`);
        // Opening a chapter writes the card it opens at as the place: that alone is not « being further ».
        const behind = saved === undefined || openings(chapter, events).includes(saved.key) || newer(ts, saved.ts);
        if ((alone && behind) || (saved !== undefined && inClosed(chapter, events, saved))) {
          const place = placeFrom(chapter, events);
          if (place !== null) await setKv(`pos:${chapterId}`, place);
        }
        if (alone && latest[0] === chapterId && newer(ts, (await getKv<LastChapter>('last-chapter'))?.ts)) {
          await setKv('last-chapter', { id: chapterId, ts });
        }
      }
    }
    await updateResumeNotes((all) => { if (all[chapterId] === ts) delete all[chapterId]; });
  }
}
