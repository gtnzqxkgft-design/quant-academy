// Live access to the learner's state: the events of IndexedDB, replayed by the pure reducer each time
// they change, and a clock that ticks (screens that show « today » move on at midnight).

import { useEffect, useMemo, useState } from 'react';
import { db, useLive, type QaEvent } from './db';
import { deriveLearner, type LearnerState } from './learner';
import { useUnsaved } from './unsaved';

export function useEvents(): QaEvent[] | undefined {
  const saved = useLive(() => db.events.toArray(), []);
  const { events: waiting } = useUnsaved();                    // not written for lack of room: they count while the app is open
  return useMemo(() => {
    if (saved === undefined || waiting.length === 0) return saved;
    const ids = new Set(saved.map((event) => event.event_id));
    return [...saved, ...waiting.filter((event) => !ids.has(event.event_id))];
  }, [saved, waiting]);
}

export function useLearner(): { events: QaEvent[] | undefined; learner: LearnerState | undefined } {
  const events = useEvents();
  const learner = useMemo(() => (events ? deriveLearner(events) : undefined), [events]);
  return { events, learner };
}

/** The current time, updated every `everyMs`. */
export function useNow(everyMs = 60_000): Date {
  const [now, setNow] = useState(() => new Date());
  useEffect(() => {
    const id = window.setInterval(() => setNow(new Date()), everyMs);
    const onVisible = () => { if (document.visibilityState === 'visible') setNow(new Date()); };
    document.addEventListener('visibilitychange', onVisible);
    return () => { window.clearInterval(id); document.removeEventListener('visibilitychange', onVisible); };
  }, [everyMs]);
  return now;
}
