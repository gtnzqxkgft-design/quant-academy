// Active time and the weekly streak (synthèse §2.10), from the block_logged records of the reducer.
//
// Active minutes: time spent on cards, answers and reviews; a pause of more than 2 minutes is not counted
// (store/activity.ts measures it). A block counts on the day it started. The same minutes are never counted twice
// when two devices are used together (the lesson on the computer, the reviews on the phone).
//
// Weekly streak (V2.md §8.2, réparable et désactivable): a week counts when its active time reaches 60 % of
// the goal. A missed week is repaired by catching up within the 7 days after it: the next week then needs
// its own 60 % plus what the missed week lacked. The week of the first event has a goal in proportion of
// the work days left in it, and is never a debt to catch up.

import type { BlockRecord, Settings } from '../../store/learner';
import { goalAt } from '../../store/learner';
import { addDays, dayKey, startOfWeek, weekday, weekKey } from './calendar';

export const STREAK_SHARE = 0.6;

/** Active minutes of each block, without those already counted in a block begun earlier on another device. Inside a
 * block the pauses last 2 minutes at most, so its active time fills it from its start to its end. */
function countedMinutes(blocks: Iterable<BlockRecord>): [BlockRecord, number][] {
  const spans = [...blocks].map((block) => ({ block, from: Date.parse(block.start), to: Date.parse(block.end) }))
    .sort((a, b) => a.from - b.from || (a.block.id < b.block.id ? -1 : 1));
  let covered = Number.NEGATIVE_INFINITY;
  return spans.map(({ block, from, to }): [BlockRecord, number] => {
    const minutes = block.active_ms / 60_000;
    if (!(to > from)) return [block, minutes];
    const free = Math.max(0, to - Math.max(from, covered)) / (to - from);
    covered = Math.max(covered, to);
    return [block, minutes * free];
  });
}

export function minutesByDay(blocks: Iterable<BlockRecord>): Map<string, number> {
  const out = new Map<string, number>();
  for (const [block, minutes] of countedMinutes(blocks)) {
    const key = dayKey(block.start);
    out.set(key, (out.get(key) ?? 0) + minutes);
  }
  return out;
}

export function minutesByWeek(blocks: Iterable<BlockRecord>): Map<string, number> {
  const out = new Map<string, number>();
  for (const [block, minutes] of countedMinutes(blocks)) {
    const key = weekKey(block.start);
    out.set(key, (out.get(key) ?? 0) + minutes);
  }
  return out;
}

/** Active minutes of today, by block type. */
export function todayByType(blocks: Iterable<BlockRecord>, now: Date): Map<string, number> {
  const today = dayKey(now);
  const out = new Map<string, number>();
  for (const [block, minutes] of countedMinutes(blocks)) {
    if (dayKey(block.start) !== today) continue;
    out.set(block.type, (out.get(block.type) ?? 0) + minutes);
  }
  return out;
}

export interface WeekStatus {
  key: string;                // Monday, 'YYYY-MM-DD'
  minutes: number;
  goal_min: number;           // the first week: in proportion of the work days left (firstWeekShare)
  threshold_min: number;      // 60 % of the goal
  reached: boolean;
  repaired: boolean;
  first: boolean;             // the week of the first event: never a debt to catch up
}

/** The week of the first event starts on that day: its goal is the share of the work days left in it
 * (first event on Saturday, Sunday off: 1 day of 6). 1 for any other week. */
export function firstWeekShare(first: string | null, repos: number | null, monday: Date): number {
  if (first === null || weekKey(first) !== weekKey(monday)) return 1;
  const workDays = repos === null ? 7 : 6;
  let left = 0;
  for (let d = weekday(first); d < 7; d += 1) if (d !== repos) left += 1;
  return Math.max(1, left) / workDays;
}

export interface Streak {
  weeks: number;              // consecutive weeks reached or repaired, the current one included once reached
  current: WeekStatus;
  repair: { week: string; missing_min: number; until: Date } | null;   // last week, still repairable this week
}

function status(key: string, minutes: number, goalH: number | null, share = 1): WeekStatus {
  const goal = (goalH ?? 0) * 60 * share;
  const threshold = goal * STREAK_SHARE;
  return { key, minutes, goal_min: goal, threshold_min: threshold, reached: goal > 0 && minutes >= threshold, repaired: false,
    first: share < 1 };
}

/** The weekly streak at `now`, from the first week with an event (`first`). */
export function weeklyStreak(byWeek: ReadonlyMap<string, number>, settings: Settings, first: string | null, now: Date): Streak {
  const currentKey = weekKey(now);
  const goalOf = (monday: Date) => goalAt(settings, addDays(monday, 7).toISOString());
  const weeks: WeekStatus[] = [];
  if (first !== null) {
    for (let monday = startOfWeek(first); weekKey(monday) < currentKey; monday = addDays(monday, 7)) {
      const key = weekKey(monday);
      weeks.push(status(key, byWeek.get(key) ?? 0, goalOf(monday), firstWeekShare(first, settings.repos, monday)));
    }
  }
  const currentMonday = startOfWeek(now);
  const current = status(currentKey, byWeek.get(currentKey) ?? 0, goalAt(settings, now.toISOString()) ?? settings.objectif_h,
    firstWeekShare(first, settings.repos, currentMonday));
  const all = [...weeks, current];
  // A missed week is repaired by the week after it: its own threshold plus the missing minutes.
  for (let k = 0; k + 1 < all.length; k += 1) {
    const week = all[k]!;
    const next = all[k + 1]!;
    if (week.reached || week.goal_min <= 0 || week.first) continue;
    const missing = week.threshold_min - week.minutes;
    if (next.minutes >= next.threshold_min + missing) week.repaired = true;
  }
  let count = current.reached ? 1 : 0;
  let repair: Streak['repair'] = null;
  for (let k = weeks.length - 1; k >= 0; k -= 1) {
    const week = weeks[k]!;
    if (week.reached || week.repaired) {
      count += 1;
      continue;
    }
    if (k === weeks.length - 1 && week.goal_min > 0 && !week.first) {
      // Last week missed, still repairable until the end of this week.
      const missing = week.threshold_min - week.minutes;
      const left = Math.max(0, current.threshold_min + missing - current.minutes);
      repair = { week: week.key, missing_min: left, until: addDays(currentMonday, 7) };
      continue;
    }
    break;
  }
  return { weeks: count, current, repair };
}

/** Number of the week since the first event (week 1 = the week of the first event). */
export function weekNumber(first: string | null, now: Date): number {
  if (first === null) return 1;
  const days = Math.round((startOfWeek(now).getTime() - startOfWeek(first).getTime()) / 86_400_000);
  return Math.max(1, Math.round(days / 7) + 1);
}
