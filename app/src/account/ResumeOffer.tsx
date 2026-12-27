// In an open lesson: what was done on another device has just arrived, and it goes further than the card on
// screen. The card is never changed under the student's eyes: a line says so, and a button goes there.

import type { Slot } from '../engine/lesson/plan';
import type { Position } from '../screens/Lesson';
import { getKv, useLive } from '../store/db';
import { Icon } from '../ui/icons';

export function ResumeOffer({ chapterId, slots, cursor, onGo }: {
  chapterId: string; slots: readonly Slot[]; cursor: number; onGo: (cursor: number) => void;
}) {
  const place = useLive(() => getKv<Position>(`pos:${chapterId}`), [chapterId]);
  const target = place?.elsewhere ? slots.findIndex((slot) => slot.key === place.key) : -1;
  if (target <= cursor) return null;
  return (
    <div className="qa-notice-neutral mb-4" role="status">
      <Icon name="layers" size={18} />
      <span>
        Tu es allé plus loin sur un autre appareil.{' '}
        <button type="button" className="font-semibold underline underline-offset-2" onClick={() => onGo(target)}>Reprendre à cet endroit</button>
      </span>
    </div>
  );
}
