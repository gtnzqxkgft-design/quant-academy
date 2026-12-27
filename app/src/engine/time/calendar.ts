// Days and weeks in the student's local time: a day starts at midnight, a week on Monday (French use).
// Pure functions of their arguments (the time zone is the device's, as for every date shown).

export const MINUTE = 60_000;
export const HOUR = 60 * MINUTE;
export const DAY = 24 * HOUR;

export function toDate(value: Date | string | number): Date {
  return value instanceof Date ? value : new Date(value);
}

/** Midnight (local) of the day of `value`. */
export function startOfDay(value: Date | string | number): Date {
  const d = toDate(value);
  return new Date(d.getFullYear(), d.getMonth(), d.getDate());
}

/** Midnight (local) `n` days after the day of `value` (calendar days: right across a clock change). */
export function addDays(value: Date | string | number, n: number): Date {
  const d = startOfDay(value);
  return new Date(d.getFullYear(), d.getMonth(), d.getDate() + n);
}

/** Midnight (local) of the next day. */
export function nextDay(value: Date | string | number): Date {
  return addDays(value, 1);
}

/** 'YYYY-MM-DD' of the local day. */
export function dayKey(value: Date | string | number): string {
  const d = toDate(value);
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
}

/** Day of the week, Monday = 0 … Sunday = 6. */
export function weekday(value: Date | string | number): number {
  return (toDate(value).getDay() + 6) % 7;
}

/** Midnight (local) of the Monday of the week of `value`. */
export function startOfWeek(value: Date | string | number): Date {
  return addDays(value, -weekday(value));
}

/** 'YYYY-MM-DD' of the Monday of the week. */
export function weekKey(value: Date | string | number): string {
  return dayKey(startOfWeek(value));
}

/** Whole calendar days from the day of `a` to the day of `b` (negative when b is before a). */
export function daysBetween(a: Date | string | number, b: Date | string | number): number {
  return Math.round((startOfDay(b).getTime() - startOfDay(a).getTime()) / DAY);
}

export const WEEKDAYS = ['lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi', 'dimanche'] as const;
