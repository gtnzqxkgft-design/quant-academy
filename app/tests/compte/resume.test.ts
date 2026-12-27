// « Continuer » on another device (src/account/resume.ts): the place worked out from the log.

import { afterEach, describe, expect, it, vi } from 'vitest';
import type { Card, ChapterContent } from '../../src/content/types';
import { placeFrom } from '../../src/account/resume';
import type { Position } from '../../src/screens/Lesson';
import type { QaEvent } from '../../src/store/db';
import { Cloud, device, event } from './cloud';

const C = 'MATH-101.C1';
const card = (id: string, extra: Partial<Card> = {}): Card => ({ id: `${C}.${id}`, kind: 'question', label: 'QUESTION', kp: `${C}:S1`, body_md: '', ...extra });
const chapter = {
  id: C, edition: 1, titre: 'Nombres', mission: card('S1.c01', { kind: 'mission' }), mission_retour_section: 'S2',
  sections: [
    { id: 'S1', titre: 'Priorités', cards: [card('S1.c02', { kind: 'serie', sinon: `${C}.S1.c03` }), card('S1.c03', { only_if_error: true }), card('S1.c04')] },
    { id: 'S2', titre: 'Fractions', cards: [card('S2.c01'), card('S2.c02')] },
  ],
} as unknown as ChapterContent;

const answer = (id: string, payload: Record<string, unknown> = {}, kind = 'card_answered') => event(kind, { card_id: `${C}.${id}`, ...payload }, { ref_id: `${C}.${id}` });
const key = (events: QaEvent[]) => placeFrom(chapter, events)?.key ?? null;

describe('place dans un chapitre', () => {
  it('is the next card once the last one is finished, the same card otherwise', () => {
    expect(key([])).toBeNull();
    expect(key([answer('S1.c01', {}, 'mission_answered')])).toBe(`${C}.S1.c02`);
    expect(key([answer('S1.c04', { final: false, statut: 'incorrect' })])).toBe(`${C}.S1.c04`);
    expect(key([answer('S1.c04', { final: false, statut: 'incorrect' }), answer('S1.c04', {}, 'hint_revealed')])).toBe(`${C}.S1.c04`);
    expect(key([answer('S2.c01')])).toBe(`${C}.S2.c02`);
    expect(placeFrom(chapter, [answer('S2.c01')])).toMatchObject({ section: 1, index: 1, sections: 2, cards: 2, section_title: 'Fractions', edition: 1, elsewhere: true });
  });

  it('passes the summary between two sections, and the card kept for an error when there was none', () => {
    expect(key([answer('S1.c04')])).toBe(`${C}.S2.c01`);
    expect(key([answer('S1.c02')])).toBe(`${C}.S1.c04`);
    expect(key([answer('S1.c02', { final: false, statut: 'incorrect' }), answer('S1.c02')])).toBe(`${C}.S1.c03`);
    expect(key([answer('S1.c02'), answer('S1.c03', { raison: 'serie_reussie' }, 'card_skipped')])).toBe(`${C}.S1.c04`);
  });

  it('goes after the last card when a whole section is passed at once', () => {
    const passed = ['S1.c04', 'S1.c02', 'S1.c03'].map((id) => answer(id, { raison: 'section_connue' }, 'card_skipped'));
    expect(key(passed.map((e) => ({ ...e, ts: passed[0]!.ts })))).toBe(`${C}.S2.c01`);
  });

  it('goes where the lesson goes on after a section passed by its test, whatever its last cards were', () => {
    const passed = (...ids: string[]) => ids.map((id) => answer(id, { raison: 'section_connue' }, 'card_skipped'));
    // S1 half done, then said known: only the cards that were left are passed, and the last one written is not its last card.
    expect(key([answer('S1.c04'), ...passed('S1.c02')])).toBe(`${C}.S2.c01`);
    expect(key(passed('S1.c02', 'S1.c03', 'S1.c04'))).toBe(`${C}.S2.c01`);
    // Its section brings the mission back: the lesson goes there, as on the device where it was passed.
    expect(key(passed('S2.c01', 'S2.c02'))).toBe(`${C}#retour`);
    // S2 was passed on the other device, then S1 here: S2 is not shown again.
    expect(key([...passed('S2.c01', 'S2.c02'), answer('S1.c04')])).toBe(`${C}#retour`);
    // Without a mission, the last section leads to the end of the chapter.
    const plain = { ...chapter, mission: null, mission_retour_section: null } as ChapterContent;
    expect(placeFrom(plain, passed('S2.c01', 'S2.c02'))?.key).toBe(`${C}#fin`);
  });

  const sectionTest = (id: string, reussi: boolean) => event('section_tested', { section: `${C}.${id}`, chapitre: C, edition: 1, reussi }, { ref_id: `${C}.${id}` });

  it('never goes back to a section passed by its test, whichever of its cards is answered after', () => {
    const passed = (...ids: string[]) => ids.map((id) => answer(id, { raison: 'section_connue' }, 'card_skipped'));
    // S1 said known on one device, while the other one, without a network, goes on with its cards.
    const known = [sectionTest('S1', true), ...passed('S1.c02', 'S1.c03', 'S1.c04')];
    expect(key([...known, answer('S1.c02')])).toBe(`${C}.S2.c01`);
    expect(key([...known, answer('S1.c03', { final: false, statut: 'incorrect' })])).toBe(`${C}.S2.c01`);
    // What was done after S1 before that still says where the lesson is, and the place has the date of the last answer.
    const [after, late] = [answer('S2.c01'), answer('S1.c02')];
    expect(placeFrom(chapter, [...known, after, late])).toMatchObject({ key: `${C}.S2.c02`, ts: late.ts });
    // A card left to do in it (put in the lesson since) opens the section again.
    const longer = { ...chapter, sections: [{ ...chapter.sections[0]!, cards: [...chapter.sections[0]!.cards, card('S1.c05')] }, chapter.sections[1]!] } as ChapterContent;
    expect(placeFrom(longer, [...known, answer('S1.c04')])?.key).toBe(`${C}.S1.c05`);
  });

  it('is the first card of a section whose test was missed, and what follows a section whose test is all there is', () => {
    expect(key([answer('S1.c01', {}, 'mission_answered'), sectionTest('S1', false)])).toBe(`${C}.S1.c02`);
    expect(key([answer('S1.c04'), sectionTest('S2', false)])).toBe(`${C}.S2.c01`);
    expect(key([sectionTest('S2', false), answer('S2.c01')])).toBe(`${C}.S2.c02`);
    expect(key([sectionTest('S1', true)])).toBe(`${C}.S2.c01`);
    expect(key([{ ...sectionTest('S1', false), payload: { chapitre: C, edition: 0, reussi: false } }])).toBeNull();
  });

  it('is not moved by a module test or a chapter set aside', () => {
    const others = [
      event('chapter_tested', { chapitre: C, reussi: false }, { ref_id: C }),
      event('chapter_set_aside', { chapitre: C }, { ref_id: C }), event('chapter_resumed', { chapitre: C }, { ref_id: C }),
    ];
    expect(key(others)).toBeNull();
    expect(key([answer('S1.c02'), ...others])).toBe(`${C}.S1.c04`);
  });

  it('knows the return of the mission and the end of the chapter', () => {
    expect(key([answer('S2.c02')])).toBe(`${C}#retour`);
    expect(key([answer('S1.c01', { retour_mission: true, final: false, statut: 'incorrect' })])).toBe(`${C}#retour`);
    expect(key([answer('S1.c01', { retour_mission: true })])).toBe(`${C}#fin`);
  });

  it('follows the last event, whatever the order it is read in, and only on the cards of today', () => {
    const list = [answer('S1.c02'), answer('S2.c01'), answer('S1.c04')];
    expect(key([list[2]!, list[0]!, list[1]!])).toBe(`${C}.S2.c01`);
    expect(key([answer('S1.c02'), answer('S2.c01', { edition: 2 })])).toBe(`${C}.S1.c04`);
    expect(key([answer('S2.c01', { edition: 0 })])).toBeNull();
    expect(key([answer('S1.c02'), event('note_libre', { card_id: `${C}.S2.c02` }), event('exercise_answered', {}, { ref_id: `${C}.E01` })])).toBe(`${C}.S1.c04`);
  });
});

describe('reprise sur un autre appareil', () => {
  afterEach(() => { vi.unstubAllGlobals(); });

  /** A device that receives `received` while its own log and its places are as given. */
  async function after(received: QaEvent[], local: { events?: QaEvent[]; place?: Partial<Position>; last?: { id: string; ts: string } } = {}, content = chapter) {
    const cloud = new Cloud();
    cloud.add('moi', received);
    const phone = await device(cloud);
    vi.stubGlobal('fetch', async (input: RequestInfo | URL, init?: RequestInit) => (String(input).startsWith('content/chapters/')
      ? new Response(JSON.stringify(content)) : cloud.fetch(input, init)));
    if (local.events) await phone.db.events.bulkAdd(local.events);
    if (local.place) await phone.setKv(`pos:${C}`, local.place);
    if (local.last) await phone.setKv('last-chapter', local.last);
    await phone.exchange('moi');
    const { applyResume } = await import('../../src/account/resume');
    await applyResume();
    return {
      place: await phone.getKv<Position>(`pos:${C}`), last: await phone.getKv<{ id: string; ts: string }>('last-chapter'), notes: await phone.resumeNotes(),
    };
  }

  it('goes to the card reached elsewhere, on a new device or on one left behind', async () => {
    const before = answer('S1.c02');
    const done = answer('S2.c01');
    const fresh = await after([before, done]);
    expect(fresh.place?.key).toBe(`${C}.S2.c02`);
    expect(fresh.last).toEqual({ id: C, ts: done.ts });
    expect(fresh.notes).toEqual({});
    const behind = await after([done], { place: { key: `${C}.S1.c04`, ts: '2026-12-01T10:00:00.000Z', edition: 1 }, last: { id: 'FIN-101.C1', ts: '2026-12-01T10:00:00.000Z' } });
    expect(behind.place?.key).toBe(`${C}.S2.c02`);
    expect(behind.last?.id).toBe(C);
  });

  it('leaves the place of this device when it is more recent', async () => {
    const elsewhere = answer('S2.c01');
    const later = '2030-01-01T10:00:00.000Z';
    const place = { key: `${C}.S1.c04`, ts: later, edition: 1 };
    const kept = await after([elsewhere], { place, last: { id: 'FIN-101.C1', ts: later } });
    expect(kept.place).toEqual(place);
    expect(kept.last?.id).toBe('FIN-101.C1');
    const first = await after([answer('S2.c01')], { place: { key: `${C}#mission`, ts: later, edition: 1 } });      // only opened here
    expect(first.place?.key).toBe(`${C}.S2.c02`);
    const old = answer('S1.c02');
    const mine = answer('S2.c01', { final: false, statut: 'incorrect' });
    const local = await after([old], { events: [mine], place: { key: `${C}.S2.c01`, ts: '2026-12-01T10:00:00.000Z', edition: 1 } });
    expect(local.place?.key).toBe(`${C}.S2.c01`);
  });

  it('takes a lesson only opened here after a section passed for what it is, whatever the clock says', async () => {
    const later = '2030-01-01T10:00:00.000Z';
    const passed = ['S1.c02', 'S1.c03', 'S1.c04'].map((id) => answer(id, { raison: 'section_connue' }, 'card_skipped'));
    // The lesson opened here on the first card after the section passed; the other device then went further.
    const plain = { ...chapter, mission: null, mission_retour_section: null } as ChapterContent;
    const opened = await after([answer('S2.c01')], { events: passed, place: { key: `${C}.S2.c01`, ts: later, edition: 1 } }, plain);
    expect(opened.place?.key).toBe(`${C}.S2.c02`);
    const mine = await after([...passed], { events: [answer('S2.c01')], place: { key: `${C}.S2.c02`, ts: later, edition: 1 } }, plain);
    expect(mine.place).toMatchObject({ key: `${C}.S2.c02`, ts: later });
  });

  it('leaves a section passed on the other device, even when the last answer was given here', async () => {
    const passed = [event('section_tested', { chapitre: C, edition: 1, reussi: true }, { ref_id: `${C}.S1` }),
      ...['S1.c02', 'S1.c03', 'S1.c04'].map((id) => answer(id, { raison: 'section_connue' }, 'card_skipped'))];
    const mine = answer('S1.c02');                                             // answered without a network, after the test
    const place = { key: `${C}.S1.c03`, section: 0, index: 1, sections: 2, cards: 3, section_title: '', ts: '2030-01-01T10:00:00.000Z', edition: 1 };
    const here = await after(passed, { events: [mine], place, last: { id: C, ts: place.ts } });
    expect(here.place).toMatchObject({ key: `${C}.S2.c01`, elsewhere: true });
    // The device where it was passed receives the answer: it does not go back either.
    const there = await after([mine], { events: passed, place: { ...place, key: `${C}.S2.c01`, ts: '2026-12-01T10:00:00.000Z' } });
    expect(there.place?.key).toBe(`${C}.S2.c01`);
    // Another section, chosen here since: nothing moves.
    const chosen = { ...place, key: `${C}.S2.c02`, section: 1 };
    expect((await after(passed, { events: [answer('S2.c01')], place: chosen })).place).toEqual(chosen);
  });

  it('goes to the chapter whose section was tested last, missed or not', async () => {
    const before = [answer('S1.c01', {}, 'mission_answered'), event('card_answered', { card_id: 'MATH-101.C2.S1.c01' })];
    const missed = event('section_tested', { chapitre: C, edition: 1, reussi: false }, { ref_id: `${C}.S1` });
    const { place, last } = await after([...before, missed]);
    expect(place?.key).toBe(`${C}.S1.c02`);
    expect(last).toEqual({ id: C, ts: missed.ts });
  });

  it('waits for the network when the chapter cannot be read', async () => {
    const cloud = new Cloud();
    cloud.add('moi', [answer('S2.c01')]);
    const phone = await device(cloud);
    vi.stubGlobal('fetch', async (input: RequestInfo | URL, init?: RequestInit) => {
      if (String(input).startsWith('content/')) throw new TypeError('Failed to fetch');
      return cloud.fetch(input, init);
    });
    await phone.exchange('moi');
    const { applyResume } = await import('../../src/account/resume');
    await applyResume();
    expect(Object.keys(await phone.resumeNotes())).toEqual([C]);
    vi.stubGlobal('fetch', async () => new Response(JSON.stringify(chapter)));
    await applyResume();
    expect((await phone.getKv<Position>(`pos:${C}`))?.key).toBe(`${C}.S2.c02`);
    expect(await phone.resumeNotes()).toEqual({});
  });
});
