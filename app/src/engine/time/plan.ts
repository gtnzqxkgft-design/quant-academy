// The day's suggested blocks (synthèse §2.2 and §5.5): the template of a 30-hour week (six days of five
// hours: reviews 0 h 30, new lesson 1 h 30, practice 1 h 30, light but active block 1 h 15, closing 0 h 15),
// scaled to the goal chosen by the student and to the days he works. The split is an [Opinion] of the
// synthèse; each block has its own evidence there.

export type BlockKind = 'revisions' | 'nouveau' | 'pratique' | 'leger' | 'cloture';

export interface PlanBlock {
  kind: BlockKind;
  minutes: number;
}

/** Minutes of each block in the template day (30 h a week over 6 days = 300 min a day). */
export const TEMPLATE: readonly PlanBlock[] = [
  { kind: 'revisions', minutes: 30 },
  { kind: 'nouveau', minutes: 90 },
  { kind: 'pratique', minutes: 90 },
  { kind: 'leger', minutes: 75 },
  { kind: 'cloture', minutes: 15 },
];

const TEMPLATE_DAY = TEMPLATE.reduce((sum, block) => sum + block.minutes, 0);

function round5(value: number): number {
  return Math.round(value / 5) * 5;
}

/** Minutes of work planned per working day. */
export function dailyMinutes(goalHours: number, workDays: number): number {
  return workDays > 0 ? (goalHours * 60) / workDays : 0;
}

/** The template scaled to `goalHours` a week over `workDays` days, each block rounded to 5 min (at least
 * 5), the rounding gap absorbed by the light block so that the blocks add up to the day. */
export function dayPlan(goalHours: number, workDays: number): PlanBlock[] {
  const day = round5(dailyMinutes(goalHours, workDays));
  if (day <= 0) return [];
  const factor = day / TEMPLATE_DAY;
  const blocks = TEMPLATE.map((block) => ({ kind: block.kind, minutes: Math.max(5, round5(block.minutes * factor)) }));
  const gap = day - blocks.reduce((sum, block) => sum + block.minutes, 0);
  const light = blocks.find((block) => block.kind === 'leger')!;
  light.minutes = Math.max(5, light.minutes + gap);
  return blocks;
}
