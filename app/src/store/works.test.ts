// Work done outside the app (works.ts, V2.md §3.3): put off, done, ticked, on any device; never a proof, never the place
// in the lesson, never in the way of the end of a chapter.

import { describe, expect, it } from 'vitest';
import type { ChapterInfo, Manifest } from '../content/types';
import { chapterOfEvent } from '../account/resume';
import type { QaEvent } from './db';
import { deriveProgress } from './derive';
import { cardAnswered, workSaid, type CardRef } from './events';
import { deriveLearner } from './learner';
import { deriveWorks, workOfEvent, worksOf } from './works';

const C = 'REC-101.C1';
const TALE: CardRef = { id: `${C}.S1.c03`, edition: 2 };
const SHEET: CardRef = { id: `${C}.S2.c01`, edition: 2 };

function at(event: QaEvent, minute: number): QaEvent {
  return { ...event, ts: `2026-12-14T10:${String(minute).padStart(2, '0')}:00.000000Z` };
}
const answered = (card: CardRef, final: boolean, extra: object = {}): QaEvent => cardAnswered({
  card_id: card.id, edition: card.edition, question_id: `${C}.K05/0`, raw: '12', statut: final ? 'correct' : 'incorrect', essai: 1,
  confiance: null, error_tag: null, duree_ms: 1000, final, kp: `${C}:recit`, carte: 'fichier', ...extra,
});

const chapter = (id: string, travaux?: ChapterInfo['travaux']): ChapterInfo => ({
  id, titre: id, duree_min: 60, n_cards: 10, hand_written: true, edition: 2, has_quiz: false, n_exercices: 0, notions: [], ...(travaux ? { travaux } : {}),
});
const MANIFEST = {
  modules: [{ id: 'REC-101', chapitres: [
    chapter(C, [{ id: TALE.id, kind: 'travail', titre_md: 'Ton récit', duree_min: 30, criteres: 4 }, { id: SHEET.id, kind: 'fichier', titre_md: 'Les ventes' }]),
    chapter('REC-101.C2'),
  ] }],
} as unknown as Manifest;

describe('works', () => {
  it('reads what is said of a work, and nothing else in the log', () => {
    expect(workOfEvent(workSaid(TALE, 'travail', { etat: 'fait', coches: [2, 0] }, 5))).toEqual({ etat: 'fait', coches: [0, 2] });
    expect(workOfEvent(workSaid(SHEET, 'fichier', { etat: 'reporte' }, 5))).toEqual({ etat: 'reporte', coches: [] });
    expect(workOfEvent(answered(SHEET, false))).toBeNull();
    expect(workOfEvent(answered(SHEET, true))).toEqual({ etat: 'fait', coches: [] });
    expect(workOfEvent(answered(TALE, true, { carte: 'exercice' }))).toBeNull();
    // A state from a later version of the app says nothing here.
    const odd = workSaid(TALE, 'travail', { etat: 'fait' }, 5);
    odd.payload['travail'] = { etat: 'archive' };
    expect(workOfEvent(odd)).toBeNull();
  });

  it('keeps the latest state of each work, whatever the order the events arrive in from another device', () => {
    const later = at(workSaid(TALE, 'travail', { etat: 'reporte', coches: [1] }, 5), 1);
    const done = at(workSaid(TALE, 'travail', { etat: 'fait', coches: [0, 1, 3] }, 5), 9);
    const editions = new Map([[C, 2]]);
    for (const log of [[later, done], [done, later]]) expect(deriveWorks(log, editions).get(TALE.id)).toMatchObject({ etat: 'fait', coches: [0, 1, 3] });
    // Done once is done: a tablet that says « plus tard » afterwards does not bring the work back.
    const again = at(workSaid(TALE, 'travail', { etat: 'reporte', coches: [] }, 5), 20);
    for (const log of [[later, done, again], [again, done, later]]) expect(deriveWorks(log, editions).get(TALE.id)).toMatchObject({ etat: 'fait', coches: [0, 1, 3] });
    // Another edition of the chapter: its cards are not these ones.
    expect(deriveWorks([later], new Map([[C, 3]])).size).toBe(0);
  });

  it('lists the works put off, then those done, from the manifest alone', () => {
    const log = [at(workSaid(SHEET, 'fichier', { etat: 'reporte' }, 5), 1), at(workSaid(TALE, 'travail', { etat: 'reporte', coches: [] }, 5), 2)];
    expect(worksOf(MANIFEST, []).todo).toEqual([]);
    expect(worksOf(MANIFEST, log).todo.map((item) => item.info.id)).toEqual([TALE.id, SHEET.id]);
    const after = worksOf(MANIFEST, [...log, at(answered(SHEET, true, { hors_lecon: true }), 8)]);
    expect([after.todo.map((i) => i.info.id), after.done.map((i) => i.info.id)]).toEqual([[TALE.id], [SHEET.id]]);
  });

  it('names the chapter rewritten since a work was put off, and forgets nothing silently', () => {
    const early = { ...TALE, edition: 1 };
    const log = [at(workSaid(early, 'travail', { etat: 'reporte', coches: [0] }, 5), 1)];
    expect(worksOf(MANIFEST, log)).toMatchObject({ todo: [], done: [], rewritten: [{ chapter: { id: C } }] });
    // Said again in the new edition, or done before the change: nothing to find again.
    expect(worksOf(MANIFEST, [...log, at(workSaid(TALE, 'travail', { etat: 'reporte' }, 5), 2)]).rewritten).toEqual([]);
    expect(worksOf(MANIFEST, [at(workSaid(early, 'travail', { etat: 'fait' }, 5), 1)]).rewritten).toEqual([]);
  });

  it('makes no notion, no question and no answer count, but the card is behind him', () => {
    const log = [at(workSaid(TALE, 'travail', { etat: 'fait', coches: [0, 1, 2, 3] }, 5), 1), at(workSaid(SHEET, 'fichier', { etat: 'reporte' }, 5), 2)];
    const learner = deriveLearner(log);
    expect([learner.notions.size, learner.items.size]).toEqual([0, 0]);
    const cards = deriveProgress(log, new Map([[C, 2]])).get(C)!.cards;
    expect([cards.get(TALE.id)?.done, cards.get(SHEET.id)?.done]).toEqual([true, true]);
    expect(Object.keys(cards.get(TALE.id)!.questions)).toEqual([]);
    // The question of a file answered later counts for its notion like in the lesson.
    expect(deriveLearner([...log, at(answered(SHEET, true, { hors_lecon: true }), 3)]).notions.has(`${C}:recit`)).toBe(true);
  });

  it('opened from the list, it moves neither the place in the lessons nor a chapter set aside', () => {
    const away = { ...TALE, hors_lecon: true as const };
    const event = at(workSaid(away, 'travail', { etat: 'fait', coches: [0] }, 5), 9);
    expect(event.payload['hors_lecon']).toBe(true);
    expect(chapterOfEvent(event)).toBeNull();
    expect(chapterOfEvent(at(workSaid(TALE, 'travail', { etat: 'fait' }, 5), 9))).toBe(C);
    const first = at(answered(SHEET, true), 1);
    expect(deriveProgress([first, event], new Map([[C, 2]])).get(C)!.last_ts).toBe(first.ts);
    const aside: QaEvent = { ...first, event_id: 'x', kind: 'chapter_set_aside', ref_id: C, payload: { chapitre: C, portee: 'chapitre' } };
    expect(deriveLearner([aside, event]).aside.has(C)).toBe(true);
    expect(deriveLearner([aside, at(workSaid(TALE, 'travail', { etat: 'fait' }, 5), 9)]).aside.has(C)).toBe(false);
  });
});
