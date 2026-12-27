// Export and import of the progress: merge on event_id, with a report.

import { describe, expect, it } from 'vitest';
import type { QaEvent } from './db';
import { BACKUP_FORMAT, isEvent, makeBackup, mergePlan, readBackup } from './backup';

function ev(k: number): QaEvent {
  return {
    event_id: `00000000-0000-4000-8000-${String(k).padStart(12, '0')}`, user_id: 'default',
    ts: `2026-12-16T10:00:${String(k).padStart(2, '0')}.000000Z`, kind: 'card_answered', module_id: 'MATH-101',
    ref_id: 'MATH-101.C1.S1.c01', schema_v: 3, payload: { statut: 'lu' },
  };
}

describe('backup', () => {
  it('exports every event, oldest first, in a file that reads back', () => {
    const backup = makeBackup([ev(3), ev(1), ev(2)], new Date(2026, 11, 16));
    expect(backup.format).toBe(BACKUP_FORMAT);
    expect(backup.events.map((e) => e.ts)).toEqual([ev(1).ts, ev(2).ts, ev(3).ts]);
    const read = readBackup(JSON.stringify(backup));
    expect(read.events.length).toBe(3);
    expect(read.unreadable).toBe(0);
  });
  it('merges on event_id: what is known is skipped, never replaced', () => {
    const plan = mergePlan(new Set([ev(1).event_id, ev(2).event_id]), [ev(1), ev(2), ev(3), ev(3)]);
    expect(plan.add.map((e) => e.event_id)).toEqual([ev(3).event_id]);
    expect(plan.already).toBe(3);
  });
  it('counts what it cannot read, and refuses a file that is not a backup', () => {
    const broken = { ...ev(4), schema_v: 2 };
    const read = readBackup(JSON.stringify({ events: [ev(1), broken, { hello: 1 }] }));
    expect(read.events.length).toBe(1);
    expect(read.unreadable).toBe(2);
    expect(isEvent({ ...ev(1), kind: 'inconnu' })).toBe(false);
    expect(() => readBackup('pas du json')).toThrow(/JSON/);
    expect(() => readBackup('{"a": 1}')).toThrow(/progression/);
  });
});
