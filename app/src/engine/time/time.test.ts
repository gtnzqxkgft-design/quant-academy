// Time (synthèse §2.10 and §5.5): active-time blocks, weekly streak, the day's suggested blocks.

import { describe, expect, it } from 'vitest';
import { emptyTracker, GAP_MS, track, workTypeOf } from '../../store/activity';
import { DEFAULT_SETTINGS, type BlockRecord, type Settings } from '../../store/learner';
import { addDays, dayKey, startOfWeek, weekday, weekKey } from './calendar';
import { dayPlan, TEMPLATE } from './plan';
import { firstWeekShare, minutesByDay, minutesByWeek, todayByType, weekNumber, weeklyStreak } from './week';

describe('active time', () => {
  it('counts the time between two signs of activity, not a pause of more than 2 minutes', () => {
    let id = 0;
    const make = () => `b${(id += 1)}`;
    const t = emptyTracker();
    track(t, 'lecon', 0, make);
    track(t, 'lecon', 60_000, make);
    track(t, 'lecon', 60_000 + GAP_MS, make);         // exactly 2 min: counted
    expect(t.block!.active).toBe(60_000 + GAP_MS);
    track(t, 'lecon', 60_000 + GAP_MS + GAP_MS + 1, make);   // more than 2 min: a new block, the gap not counted
    expect(t.closed.map((b) => b.active)).toEqual([60_000 + GAP_MS]);
    expect(t.block!.id).toBe('b2');
    expect(t.block!.active).toBe(0);
  });
  it('a change of screen starts a new block of the new type', () => {
    const t = emptyTracker();
    track(t, 'lecon', 0, () => 'a');
    track(t, 'revision', 30_000, () => 'b');
    expect(t.closed[0]!.type).toBe('lecon');
    expect(t.block!.type).toBe('revision');
    expect(t.session).toBe(30_000);
  });
  it('names the work screens only', () => {
    expect(workTypeOf('#/lecon/MATH-101.C1')).toBe('lecon');
    expect(workTypeOf('#/lecon/MATH-101.C1/texte')).toBe('lecture');
    expect(workTypeOf('#/revision')).toBe('revision');
    expect(workTypeOf('#/pratique/MATH-101.C1')).toBe('pratique');
    expect(workTypeOf('#/quiz/MATH-101.C1')).toBe('quiz');
    expect(workTypeOf('#/')).toBeNull();
    expect(workTypeOf('#/moi')).toBeNull();
  });
});

function block(start: Date, minutes: number, type = 'lecon'): BlockRecord {
  return { id: `${start.toISOString()}-${type}`, type, start: start.toISOString(), end: start.toISOString(), active_ms: minutes * 60_000 };
}

describe('calendar', () => {
  it('weeks start on Monday', () => {
    const wednesday = new Date(2026, 11, 16, 12);
    expect(weekday(wednesday)).toBe(2);
    expect(dayKey(startOfWeek(wednesday))).toBe('2026-12-14');
    expect(weekKey(new Date(2026, 11, 20, 23))).toBe('2026-12-14');
    expect(weekKey(new Date(2026, 11, 21, 0, 30))).toBe('2026-12-21');
  });
});

describe('weekly streak', () => {
  const settings: Settings = { ...DEFAULT_SETTINGS, objectif_h: 20, goals: [['2026-11-01T00:00:00.000000Z', 20]] };
  const monday = (k: number) => addDays(new Date(2026, 10, 30, 10), 7 * k);   // Monday 30 November 2026 + k weeks
  it('a week counts at 60 % of the goal (12 h for 20 h)', () => {
    const blocks = [block(monday(0), 12 * 60), block(monday(1), 11 * 60)];
    const streak = weeklyStreak(minutesByWeek(blocks), settings, monday(0).toISOString(), addDays(monday(2), 2));
    expect(streak.current.threshold_min).toBe(12 * 60);
    // the week before was missed (11 h) but can still be repaired: the streak holds the first week
    expect(streak.weeks).toBe(1);
    expect(streak.repair).not.toBeNull();
    expect(Math.round(streak.repair!.missing_min)).toBe(13 * 60);   // 12 h + the hour missing
  });
  it('a missed week is repaired by catching up the next week', () => {
    const blocks = [block(monday(0), 12 * 60), block(monday(1), 11 * 60), block(monday(2), 13 * 60)];
    const streak = weeklyStreak(minutesByWeek(blocks), settings, monday(0).toISOString(), addDays(monday(2), 5));
    expect(streak.weeks).toBe(3);
    expect(streak.repair).toBeNull();
  });
  it('a week missed and not repaired breaks the streak', () => {
    const blocks = [block(monday(0), 12 * 60), block(monday(1), 2 * 60), block(monday(2), 12 * 60), block(monday(3), 12 * 60)];
    const streak = weeklyStreak(minutesByWeek(blocks), settings, monday(0).toISOString(), addDays(monday(3), 3));
    expect(streak.weeks).toBe(2);
    expect(weekNumber(monday(0).toISOString(), addDays(monday(3), 3))).toBe(4);
  });
  it('the first week, begun on Saturday, has a goal in proportion of the days left and is never a debt', () => {
    const goal25: Settings = { ...DEFAULT_SETTINGS, objectif_h: 25, goals: [['2026-11-01T00:00:00.000000Z', 25]] };
    const saturday = addDays(monday(0), 5);
    expect(firstWeekShare(saturday.toISOString(), 6, startOfWeek(saturday))).toBeCloseTo(1 / 6);
    expect(firstWeekShare(saturday.toISOString(), 6, monday(1))).toBe(1);
    const onSaturday = weeklyStreak(minutesByWeek([block(saturday, 30)]), goal25, saturday.toISOString(), saturday);
    expect(Math.round(onSaturday.current.goal_min)).toBe(250);      // 25 h / 6 work days
    expect(onSaturday.current.first).toBe(true);
    const nextMonday = weeklyStreak(minutesByWeek([block(saturday, 30)]), goal25, saturday.toISOString(), addDays(monday(1), 0));
    expect(nextMonday.repair).toBeNull();
    expect(nextMonday.current.goal_min).toBe(25 * 60);
    expect(nextMonday.current.first).toBe(false);
  });
  it('sums the minutes of today by type', () => {
    const now = new Date(2026, 11, 16, 18);
    const today = todayByType([block(new Date(2026, 11, 16, 9), 30, 'revision'), block(new Date(2026, 11, 16, 10), 50), block(new Date(2026, 11, 15, 10), 40)], now);
    expect(today.get('revision')).toBe(30);
    expect(today.get('lecon')).toBe(50);
  });
  it('counts once the minutes worked on two devices together', () => {
    const span = (id: string, from: Date, minutes: number, type: BlockRecord['type']): BlockRecord => (
      { id, type, start: from.toISOString(), end: new Date(from.getTime() + minutes * 60_000).toISOString(), active_ms: minutes * 60_000 });
    const day = (h: number, m = 0) => new Date(2026, 11, 16, h, m);
    const blocks = [
      span('tel', day(9), 30, 'revision'), span('pc', day(9), 30, 'lecon'),              // the same half hour
      span('pc2', day(10), 60, 'lecon'), span('tel2', day(10, 15), 10, 'revision'),      // inside
      span('tel3', day(10, 50), 20, 'revision'),                                         // 10 min of it alone
      span('tel4', day(12), 5, 'revision'),
    ];
    const total = (map: Map<string, number>) => [...map.values()].reduce((sum, minutes) => sum + minutes, 0);
    expect(total(minutesByDay(blocks))).toBeCloseTo(30 + 60 + 10 + 5);
    expect(total(minutesByWeek([...blocks].reverse()))).toBeCloseTo(105);
    expect(total(todayByType(blocks, day(18)))).toBeCloseTo(105);
    expect(todayByType(blocks, day(18)).get('revision')).toBeCloseTo(15);                // what the lesson had not counted
  });
});

describe('suggested blocks', () => {
  it('the template is the 30-hour week: 300 minutes a day over six days', () => {
    expect(TEMPLATE.reduce((s, b) => s + b.minutes, 0)).toBe(300);
    expect(dayPlan(30, 6).map((b) => b.minutes)).toEqual([30, 90, 90, 75, 15]);
  });
  it('scales to the goal and adds up to the day', () => {
    for (const goal of [10, 15, 20, 25, 30]) {
      for (const days of [5, 6, 7]) {
        const plan = dayPlan(goal, days);
        const day = Math.round((goal * 60) / days / 5) * 5;
        expect(plan.reduce((s, b) => s + b.minutes, 0)).toBe(day);
        for (const b of plan) expect(b.minutes % 5).toBe(0);
      }
    }
    expect(dayPlan(15, 6).map((b) => b.minutes)).toEqual([15, 45, 45, 35, 10]);
  });
});
