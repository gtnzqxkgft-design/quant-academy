// The path through a chapter in cards (docs/quant_academy/recherche/05_synthese.md §2.3, §6.3): the
// opening mission, every section's cards, the mission again after its return section, a summary at
// the end of each section and at the end of the chapter. Pure functions of the chapter content.

import type { Card, ChapterContent, Question } from '../../content/types';

export type SlotKind = 'card' | 'mission' | 'mission_return' | 'section_end' | 'chapter_end';

export interface Slot {
  key: string;                // stable across builds: the card id, or `<chapter>#<what>`
  kind: SlotKind;
  card: Card | null;
  section: number;            // index of the section the slot belongs to
  index: number;              // 0-based position among the section's cards (-1 for other slots)
}

export function buildSlots(chapter: ChapterContent): Slot[] {
  const slots: Slot[] = [];
  const last = chapter.sections.length - 1;
  if (chapter.mission !== null) {
    slots.push({ key: `${chapter.id}#mission`, kind: 'mission', card: chapter.mission, section: 0, index: -1 });
  }
  chapter.sections.forEach((section, s) => {
    section.cards.forEach((card, k) => slots.push({ key: card.id, kind: 'card', card, section: s, index: k }));
    if (chapter.mission !== null && chapter.mission_retour_section === section.id) {
      slots.push({ key: `${chapter.id}#retour`, kind: 'mission_return', card: chapter.mission, section: s, index: -1 });
    }
    if (s < last) slots.push({ key: `${chapter.id}#fin-${section.id}`, kind: 'section_end', card: null, section: s, index: -1 });
  });
  if (chapter.mission !== null && chapter.mission_retour_section !== null
    && !chapter.sections.some((section) => section.id === chapter.mission_retour_section)) {
    slots.push({ key: `${chapter.id}#retour`, kind: 'mission_return', card: chapter.mission, section: Math.max(0, last), index: -1 });
  }
  slots.push({ key: `${chapter.id}#fin`, kind: 'chapter_end', card: null, section: Math.max(0, last), index: -1 });
  return slots;
}

/** Where a lesson goes once section `s` is known: the mission if it comes back at its end, else the next section,
 * else the end of the chapter. */
export function slotAfter(slots: readonly Slot[], s: number): number {
  const at = slots.findIndex((slot) => (slot.kind === 'mission_return' && slot.section === s) || slot.section > s || slot.kind === 'chapter_end');
  return at >= 0 ? at : slots.length - 1;
}

/** Where a lesson opens for the place `at`: never on the first card of a section passed by its test, whose cards are
 * all done with. `passed`: the card was passed by such a test, and never answered. */
export function openingSlot(slots: readonly Slot[], at: number, passed: (cardId: string) => boolean): number {
  let here = at;
  for (let slot = slots[here]; slot?.kind === 'card' && slot.index === 0; slot = slots[here]) {
    const section = slot.section;
    if (!slots.every((other) => other.kind !== 'card' || other.section !== section || passed(other.key))) break;
    here = slotAfter(slots, section);
  }
  return here;
}

/** Where the log leads for the place `at`: never on a card of a section closed by its test, whatever the card. (A place
 * chosen inside such a section on this device is only moved by openingSlot, off its first card.) `closed`: see
 * closedByTest (store/derive.ts). */
export function afterClosed(slots: readonly Slot[], at: number, closed: (cardIds: readonly string[]) => boolean): number {
  let here = at;
  for (let slot = slots[here]; slot?.kind === 'card'; slot = slots[here]) {
    const section = slot.section;
    if (!closed(slots.filter((other) => other.kind === 'card' && other.section === section).map((other) => other.key))) break;
    here = slotAfter(slots, section);
  }
  return here;
}

/** The series whose `sinon` card is `cardId` (the card shown only after an error), or null. */
export function serieOf(chapter: ChapterContent, cardId: string): Card | null {
  for (const section of chapter.sections) {
    for (const card of section.cards) if (card.sinon === cardId) return card;
  }
  return null;
}

export function sectionCardIds(chapter: ChapterContent, section: number): string[] {
  return chapter.sections[section]?.cards.map((card) => card.id) ?? [];
}

export function allCardIds(chapter: ChapterContent): string[] {
  return chapter.sections.flatMap((section) => section.cards.map((card) => card.id));
}

export function question(chapter: ChapterContent, id: string | null | undefined): Question | null {
  if (!id) return null;
  return chapter.questions[id] ?? null;
}

/** Title of a notion, in words; falls back to the section title for an automatic notion. */
export function notionTitle(chapter: ChapterContent, kp: string): string {
  const notion = chapter.notions.find((n) => n.id === kp);
  if (notion) return notion.titre;
  const section = /:(S[0-9]+)$/.exec(kp);
  if (section) return chapter.sections.find((s) => s.id === section[1])?.titre ?? '';
  return '';
}
