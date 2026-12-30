// The state of a language (src/store/langues.ts): the day to do, the short days, the day that comes back, the words and their
// 20 minutes, the share of the week, and the courses, which none of it moves.

import { describe, expect, it } from 'vitest';
import { deriveProgress } from '../../src/store/derive';
import { deriveLearner } from '../../src/store/learner';
import { isEvent, makeBackup, readBackup } from '../../src/store/backup';
import { ANSWER_KINDS } from '../../src/store/unsaved';
import { EVENT_KINDS, type QaEvent } from '../../src/store/db';
import { blockLogged, settingsChanged } from '../../src/store/events';
import { workTypeOf } from '../../src/store/activity';
import { dayPlan } from '../../src/engine/time/plan';
import {
  compte, dayOf, daysLeft, daysOf, deriveLangue, doseDone, earMinutes, earShown, langueMinutes, listenAnswered, meanings, missedPairs, mustShift, QUOTA_MIN,
  sceneChecked, scenesHeld, shortLeft, splitWeek, timeDeclared, weekMinutes, WORD_S, wordCards, wordQueue, wordReviewed, wordsIn, type Sens,
} from '../../src/store/langues';
import { accepted, event } from '../compte/cloud';
import { at, avecMots, langue, mot, sept, week } from './semaine';

const dose = (n: number, when: string, court = false): QaEvent => at(doseDone({ langue: 'zh', jour: `zh.J${n}`, court, duree_ms: 60_000 }), when);
const word = (item: string, note: 'again' | 'hard' | 'good', when: string, sens: Sens = 1, ms = 5_000): QaEvent => at(wordReviewed({ item, sens, note, duree_ms: ms }), when);
const now = (when: string): Date => new Date(when);
/** `right` words found again out of ten, that day. */
const reviews = (day: string, right: number): QaEvent[] => Array.from({ length: 10 }, (_, k) => word(`zh.m.${k}`, k < right ? 'good' : 'again', `${day}T08:${10 + k}:00`));

const each = (): QaEvent[] => [
  wordReviewed({ item: 'zh.m.谢谢', sens: 1, note: 'good', duree_ms: 4200 }),
  listenAnswered({ serie: 'zh.oreille', ecoutes: 20, reussites: 14, paires_ratees: Array.from({ length: 200 }, () => 'mai3-mai4'), duree_ms: 180_000 }),
  sceneChecked({ scene: 'zh.d06', genre: 'scene', criteres: [0, 1, 2], sur: 3, par: 'moi' }),
  doseDone({ langue: 'zh', jour: 'zh.J1', court: false, duree_ms: 2_700_000 }),
  timeDeclared(10, now('2027-01-04T20:00:00')),
];

describe('le journal des langues', () => {
  it('has five kinds, taken by the online table, by an export and by the count of the answers', () => {
    expect(each().map((one) => one.kind)).toEqual(['word_reviewed', 'listen_answered', 'scene_checked', 'dose_done', 'time_declared']);
    for (const one of each()) {
      expect(EVENT_KINDS).toContain(one.kind);
      expect(accepted(one), one.kind).toBe(true);
      expect(isEvent(JSON.parse(JSON.stringify(one)))).toBe(true);
      expect(one.kind).not.toBe('card_answered');
    }
    const back = readBackup(JSON.stringify(makeBackup(each())));
    expect([back.read, back.unreadable]).toEqual([5, 0]);
    expect(ANSWER_KINDS).toEqual(expect.arrayContaining(['word_reviewed', 'listen_answered', 'scene_checked']));
  });

  it('gives the same state whatever the order, and passes over what it cannot read', () => {
    const log = [dose(1, '2027-01-04T18:00:00'), word('zh.m.谢谢', 'good', '2027-01-05T08:00:00'), word('zh.m.谢谢', 'again', '2027-01-06T08:00:00'), dose(2, '2027-01-05T18:00:00')];
    expect(deriveLangue([...log].reverse())).toEqual(deriveLangue(log));
    const broken = [
      { ...word('zh.m.谢谢', 'good', '2027-01-05T08:00:00'), payload: { item: 3 } }, { ...dose(1, '2027-01-04T18:00:00'), payload: { jour: 'zh.Jx' } },
      { ...log[1]!, payload: { item: 'zh.m.谢谢', sens: 1, note: 'easy' } }, at(wordReviewed({ item: 'xx.m.1', sens: 1, note: 'good', duree_ms: 1 }), '2027-01-05T08:00:00'),
      at(settingsChanged({ langue_depart: 'demain', langue_motif: 4 }), '2027-01-05T08:00:00'),
    ] as QaEvent[];
    expect(deriveLangue(broken)).toEqual(deriveLangue([]));
  });

  it('keeps the settings of the account: the date, the reason, whether it takes its share', () => {
    const state = deriveLangue([
      at(settingsChanged({ langue_depart: '2028-09-04', langue_motif: 'etudes' }), '2027-01-04T10:00:00'), at(settingsChanged({ langue_actif: false }), '2027-01-04T11:00:00'),
      at(settingsChanged({ objectif_h: 27 }), '2027-01-04T12:00:00'),
    ]);
    expect([state.depart, state.motif, state.actif]).toEqual(['2028-09-04', 'etudes', false]);
    expect(deriveLangue([at(settingsChanged({ langue_depart: '2028-09-04' }), '2027-01-04T10:00:00'), at(settingsChanged({ langue_depart: null }), '2027-01-05T10:00:00')]).depart).toBeNull();
    expect(daysLeft('2028-09-04', now('2028-08-07T23:59:00'))).toBe(28);
    expect([daysLeft('2028-09-04', now('2028-09-04T00:01:00')), daysLeft('2028-09-04', now('2028-09-05T00:01:00')), daysLeft(null, now('2027-01-04T10:00:00'))]).toEqual([0, null, null]);
  });
});

describe('les cours ne bougent pas', () => {
  const course = [event(), event('card_answered', { statut: 'incorrect', confiance: 'sur' }), event('review_answered', { note: 'good', prevue_le: '2026-12-22T10:00:00Z' })];
  it('neither the notions, nor the confidence, nor the stars, nor the chapters', () => {
    const [before, after] = [deriveLearner(course), deriveLearner([...course, ...each()])];
    const { blocks: a, ...rest } = before;
    const { blocks: b, ...same } = after;
    expect(same).toEqual(rest);
    expect(b.size - a.size).toBe(1);                                   // the time said, and nothing else
    expect(deriveProgress([...course, ...each()])).toEqual(deriveProgress(course));
  });

  it('the minutes count in the week: those measured, and those said', () => {
    const log = [
      at(blockLogged({ block_id: 'b1', type: 'langue', debut: '2027-01-04T18:00:00Z', fin: '2027-01-04T18:31:00Z', active_ms: 30 * 60_000 }), '2027-01-04T18:31:00'),
      at(timeDeclared(10, now('2027-01-04T20:00:00')), '2027-01-04T20:00:00'),
    ];
    const { blocks } = deriveLearner(log);
    expect(langueMinutes(blocks.values())).toBe(40);
    for (const minutes of [0, -5, 700]) expect(deriveLearner([at(timeDeclared(minutes, new Date()), '2027-01-04T20:00:00')]).blocks.size).toBe(0);
    expect(deriveLearner([{ ...log[1]!, payload: { type: 'sport', minutes: 10 } }]).blocks.size).toBe(0);
    expect(['#/langues/zh/J1', '#/langues/zh/oreille', '#/langues/zh/mots', '#/langues/zh', '#/langues/ar', '#/langues', '#/'].map(workTypeOf)).toEqual(['langue', 'langue', 'langue', null, null, null, null]);
  });
});

describe('le jour à faire', () => {
  it('goes from one to the next, once a day, and says when all is done', () => {
    expect(dayOf(deriveLangue([]), sept, now('2027-01-04T10:00:00'))).toMatchObject({ kind: 'nouveau', day: { n: 1 } });
    const one = deriveLangue([dose(1, '2027-01-04T18:00:00')]);
    expect(dayOf(one, sept, now('2027-01-04T23:00:00'))).toMatchObject({ kind: 'fait', day: { n: 1 }, next: { n: 2 } });
    expect(dayOf(one, sept, now('2027-01-05T00:05:00'))).toMatchObject({ kind: 'fait', day: { n: 1 } });              // the evening is not over
    expect(dayOf(one, sept, now('2027-01-05T04:05:00'))).toMatchObject({ kind: 'nouveau', day: { n: 2 } });
    expect(dayOf(one, sept, now('2027-01-09T10:00:00'))).toMatchObject({ kind: 'nouveau', day: { n: 2 } });           // four days away: nothing to catch up
    const all = deriveLangue(sept.map((day) => dose(day.n, `2027-01-${String(3 + day.n).padStart(2, '0')}T18:00:00`)));
    expect(dayOf(all, sept, now('2027-01-11T10:00:00'))).toMatchObject({ kind: 'fini', day: { n: 7 } });
    expect(daysOf(langue).map((day) => [day.n, day.semaine])).toEqual([[1, 'zh.S1'], [2, 'zh.S1']]);
  });

  it('counts a day finished after midnight for the evening before: the next one is open in the morning', () => {
    const late = deriveLangue([dose(1, '2027-01-05T00:20:00')]);
    expect(dayOf(late, sept, now('2027-01-05T00:25:00'))).toMatchObject({ kind: 'fait', day: { n: 1 }, next: { n: 2 } });
    expect(dayOf(late, sept, now('2027-01-05T08:00:00'))).toMatchObject({ kind: 'nouveau', day: { n: 2 } });
    const cards = wordCards(late, [avecMots([mot(1, 1)])]);
    expect(wordQueue(cards, late, now('2027-01-05T00:25:00')).cards).toHaveLength(0);
    expect(wordQueue(cards, late, now('2027-01-05T08:00:00')).cards).toHaveLength(2);                                   // its words too
  });

  it('counts once the same day done on two tabs, or on two devices', () => {
    const twice = deriveLangue([dose(1, '2027-01-04T18:00:00'), dose(2, '2027-01-05T18:00:00'), dose(2, '2027-01-05T18:03:00', true), dose(2, '2027-01-06T01:00:00')]);
    expect(twice.doses.map((one) => [one.n, one.court])).toEqual([[1, false], [2, false]]);
    expect(shortLeft(twice, now('2027-01-06T10:00:00'))).toBe(2);
    expect(deriveLangue([dose(2, '2027-01-05T18:00:00'), dose(2, '2027-01-06T18:00:00')]).doses).toHaveLength(2);       // a day repeated is another day
  });

  it('allows two short days a week, and the count starts again on Monday', () => {
    const state = deriveLangue([dose(1, '2027-01-04T18:00:00', true), dose(2, '2027-01-05T18:00:00'), dose(3, '2027-01-06T18:00:00', true)]);
    expect([shortLeft(deriveLangue([]), now('2027-01-04T10:00:00')), shortLeft(state, now('2027-01-04T20:00:00')), shortLeft(state, now('2027-01-10T20:00:00')), shortLeft(state, now('2027-01-11T08:00:00'))]).toEqual([2, 0, 0, 2]);
    expect(dayOf(state, sept, now('2027-01-07T10:00:00')).day!.n).toBe(4);           // a short day is a day done
  });

  it('repeats the last day after three days under 80 %, once, and without counting today', () => {
    const doses = [dose(1, '2027-01-04T18:00:00'), dose(2, '2027-01-05T18:00:00'), dose(3, '2027-01-06T18:00:00'), dose(4, '2027-01-07T18:00:00')];
    const weak = [...reviews('2027-01-05', 7), ...reviews('2027-01-06', 6), ...reviews('2027-01-07', 7)];
    expect(mustShift(deriveLangue([...doses, ...weak]), now('2027-01-07T20:00:00'))).toBe(false);
    const shifted = deriveLangue([...doses, ...weak]);
    expect(dayOf(shifted, sept, now('2027-01-08T10:00:00'))).toMatchObject({ kind: 'repris', day: { n: 4 } });
    expect(compte(shifted, dayOf(shifted, sept, now('2027-01-08T10:00:00')), 4)).toBe(true);
    expect(compte(shifted, dayOf(shifted, sept, now('2027-01-08T10:00:00')), 2)).toBe(false);
    const repeated = deriveLangue([...doses, ...weak, ...reviews('2027-01-08', 5), dose(4, '2027-01-08T18:00:00')]);
    expect(dayOf(repeated, sept, now('2027-01-09T10:00:00'))).toMatchObject({ kind: 'nouveau', day: { n: 5 } });
    for (const third of [reviews('2027-01-07', 8), reviews('2027-01-07', 0).slice(0, 4)]) {          // 80 % is enough; four words say nothing
      expect(mustShift(deriveLangue([...doses, ...reviews('2027-01-05', 7), ...reviews('2027-01-06', 6), ...third]), now('2027-01-08T10:00:00'))).toBe(false);
    }
  });
});

describe('les mots', () => {
  const mots = [mot(1, 1), mot(2, 1, { sens: 1 }), mot(3, 2)];
  it('come in the day after their lesson, each way they are asked, and never before', () => {
    const state = deriveLangue([dose(1, '2027-01-04T18:00:00')]);
    const cards = wordCards(state, [avecMots(mots)]);
    expect(cards.map((card) => [card.mot.cle, card.sens])).toEqual([['zh.m.1', 1], ['zh.m.1', 2], ['zh.m.2', 1]]);
    expect(wordQueue(cards, state, now('2027-01-04T22:00:00')).cards).toHaveLength(0);
    const queue = wordQueue(cards, state, now('2027-01-05T04:30:00'));
    expect(queue.cards.map((card) => card.sens)).toEqual([1, 1, 2]);               // heard first, said after
    expect([queue.seconds, queue.postponed, wordsIn(queue.cards)]).toEqual([3 * WORD_S, 0, 2]);
  });

  it('come back later when found, soon when missed, with the settings of the other reviews', () => {
    const found = deriveLangue([dose(1, '2027-01-04T18:00:00'), word('zh.m.1', 'good', '2027-01-05T08:00:00'), word('zh.m.2', 'again', '2027-01-05T08:01:00')]);
    const cards = wordCards(found, [avecMots(mots)]);
    const due = (cle: string, sens: Sens) => cards.find((card) => card.mot.cle === cle && card.sens === sens)!.due;
    expect(Date.parse(due('zh.m.1', 1))).toBeGreaterThan(Date.parse('2027-01-06T23:00:00Z'));
    expect(due('zh.m.2', 1).slice(0, 10) <= '2027-01-06').toBe(true);
    expect(due('zh.m.1', 2) < due('zh.m.1', 1)).toBe(true);                        // the two ways are apart
    expect(wordQueue(cards, found, now('2027-01-05T09:00:00')).cards.map((card) => [card.mot.cle, card.sens])).toEqual([['zh.m.1', 2]]);
  });

  it('never take more than 20 minutes a day, whatever is late', () => {
    const many = Array.from({ length: 80 }, (_, k) => mot(k, 1));
    const start = [dose(1, '2027-01-04T18:00:00')];
    const queue = (log: QaEvent[]) => {
      const state = deriveLangue(log);
      return wordQueue(wordCards(state, [avecMots(many)]), state, now('2027-01-20T10:00:00'));
    };
    const whole = queue(start);
    expect([whole.cards.length, whole.postponed, whole.seconds]).toEqual([QUOTA_MIN * 60 / WORD_S, 60, QUOTA_MIN * 60]);
    const half = queue([...start, ...many.slice(0, 40).map((one) => word(one.cle, 'good', '2027-01-20T08:00:00', 1, 15_000))]);
    expect(half.cards.length).toBe(50);                                            // 10 minutes spent this morning, 10 left
    expect(queue([...start, ...many.map((one) => word(one.cle, 'good', '2027-01-20T08:00:00', 1, 15_000))])).toMatchObject({ cards: [], seconds: 0, postponed: 80 });
  });

  it('are asked among meanings that cannot be right too', () => {
    const [asked, other, close, same, held, last] = [mot(1, 1, { a_eviter: ['字3'] }), mot(2, 1), mot(3, 1), mot(4, 1, { fr_md: 'sens 1' }), mot(5, 1), mot(6, 2)];
    const all = [asked, other, close, same, held, last];
    for (let k = 0; k < 40; k += 1) {
      const shown = meanings(asked, all, all, '', `graine ${k}`);
      expect(shown).toHaveLength(3);
      expect(shown).toContain(asked);
      expect(shown).not.toContain(close);
      expect(shown).not.toContain(same);
      expect(meanings({ ...asked, son_de: 'phrase' }, all, all, '字1字5', `graine ${k}`)).not.toContain(held);
    }
    expect(new Set(Array.from({ length: 40 }, (_, k) => meanings(asked, all, all, '', `graine ${k}`).indexOf(asked))).size).toBe(3);
    expect(meanings(asked, [other], all, '', 'a').map((one) => one.cle)).toContain('zh.m.2');              // the words met first
    expect(meanings(asked, [], [asked, other], '', 'a')).toHaveLength(2);
  });
});

describe('le temps de la semaine', () => {
  const day = (n: number) => dayOf(deriveLangue(sept.slice(0, n - 1).map((one) => dose(one.n, '2027-01-04T10:00:00'))), sept, now('2027-01-20T10:00:00'));
  it('takes the language inside the goal, never on top of it', () => {
    const minutes = weekMinutes(day(1), sept);
    expect(minutes).toBe(7 * 45);
    for (const [goal, workDays] of [[25, 6], [27, 6], [30, 7], [15, 5]] as const) {
      const split = splitWeek(goal, workDays, minutes, day(1));
      expect(split.langue + split.autres).toBe(goal * 60);
      expect(split.jour).toBe(45);
      expect(split.blocs).toEqual(dayPlan((goal * 60 - minutes) / 60, workDays));
      expect(split.blocs.reduce((sum, bloc) => sum + bloc.minutes, 0)).toBeLessThan(dayPlan(goal, workDays).reduce((sum, bloc) => sum + bloc.minutes, 0));
    }
  });

  it('never takes more than half of a small goal, and then the day is the short one', () => {
    const split = splitWeek(8, 6, 7 * 45, day(1));
    expect([split.langue, split.autres, split.jour]).toEqual([240, 240, 25]);
  });

  it('keeps ten minutes a day once every day published is done', () => {
    const over = dayOf(deriveLangue(sept.map((one) => dose(one.n, '2027-01-04T10:00:00'))), sept, now('2027-01-20T10:00:00'));
    expect([weekMinutes(over, sept), splitWeek(25, 6, 70, over).jour]).toEqual([70, 10]);
    expect(weekMinutes({ kind: 'nouveau', day: null, next: null }, [])).toBe(70);
  });
});

describe('l\'oreille et les scènes', () => {
  const listen = (ratees: string[], when: string, ms = 60_000): QaEvent => at(listenAnswered({ serie: 'zh.oreille', ecoutes: 10, reussites: 10 - ratees.length, paires_ratees: ratees, duree_ms: ms }), when);
  it('counts the minutes and names the pairs missed most, lately', () => {
    const old = Array.from({ length: 3 }, (_, k) => listen(['a', 'a', 'a'], `2027-01-01T0${k}:00:00`));
    const recent = Array.from({ length: 10 }, (_, k) => listen(k < 4 ? ['b', 'c'] : ['c'], `2027-01-05T0${k}:00:00`));
    const state = deriveLangue([...old, ...recent]);
    expect(earMinutes(state)).toBe(13);
    expect([earMinutes(state, now('2027-01-05T12:00:00')), earMinutes(state, now('2027-01-12T12:00:00'))]).toEqual([10, 0]);        // those of the week
    expect(missedPairs(state)).toEqual([{ id: 'c', times: 10 }, { id: 'b', times: 4 }]);
    expect([earShown(0), earShown(0.2), earShown(1.6)]).toEqual([0, 1, 2]);
  });

  it('holds a scene when every line of its list is ticked, the last time it was said', () => {
    const scene = (criteres: number[], when: string, genre: 'scene' | 'dialogue' = 'scene') => at(sceneChecked({ scene: 'zh.d06', genre, criteres, sur: 3, par: 'moi' }), when);
    expect(scenesHeld(deriveLangue([scene([0, 1], '2027-01-09T10:00:00')]))).toHaveLength(0);
    expect(scenesHeld(deriveLangue([scene([0, 1], '2027-01-09T10:00:00'), scene([0, 1, 2], '2027-01-09T11:00:00')]))).toHaveLength(1);
    expect(scenesHeld(deriveLangue([scene([0, 1, 2], '2027-01-09T10:00:00'), scene([0, 0, 0], '2027-01-09T11:00:00')]))).toHaveLength(0);
    expect(scenesHeld(deriveLangue([scene([0, 1, 2], '2027-01-09T10:00:00', 'dialogue')]))).toHaveLength(0);
  });

  it('reads the words of the example week', () => {
    const state = deriveLangue([dose(1, '2027-01-04T18:00:00')]);
    expect(wordCards(state, [week]).every((card) => card.mot.jour === 1)).toBe(true);
    expect(wordCards(state, [week]).length).toBeGreaterThan(0);
  });
});
