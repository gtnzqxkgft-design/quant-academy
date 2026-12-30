// The language in « Aujourd'hui »: its row under the main card, and its block among the blocks of the day, taken inside their total.

import { useMemo } from 'react';
import { Link } from 'wouter';
import { dayOf, daysOf, splitWeek, weekMinutes, type Split, type Today } from '../../store/langues';
import type { QaEvent } from '../../store/db';
import type { LearnerState } from '../../store/learner';
import { ProgressBar } from '../../ui/bits';
import { hoursText } from '../../ui/format';
import { Icon } from '../../ui/icons';
import { useFiche, useLangue, useLangueState } from './donnees';
import { Picto } from './pieces';

export interface LangueDuJour { titre: string; today: Today; split: Split; reprise: boolean }

/** null: no language published, or the student took it out of his days. */
export function useLangueDuJour(events: readonly QaEvent[] | undefined, learner: LearnerState | undefined, now: Date): LangueDuJour | null {
  const langue = useLangue();
  const state = useLangueState(events);
  const fiche = useFiche();
  const [goal, repos] = [learner?.settings.objectif_h ?? 0, learner?.settings.repos ?? null];
  return useMemo(() => {
    if (!langue || !state?.actif) return null;
    const days = daysOf(langue);
    const today = dayOf(state, days, now);
    return {
      titre: langue.titre, today, reprise: today.day !== null && today.kind !== 'fait' && fiche?.places.has(today.day.id) === true,
      split: splitWeek(goal, repos === null ? 7 : 6, weekMinutes(today, days), today),
    };
  }, [langue, state, fiche, now, goal, repos]);
}

const DIT = { nouveau: '', repris: ', encore', fait: ' fait', fini: '' } as const;

const texte = ({ today, split }: LangueDuJour): string => (today.day === null || today.kind === 'fini' ? 'Tes mots, puis l\'oreille'
  : today.kind === 'fait' ? `Jour ${today.day.n} fait` : `Jour ${today.day.n}${DIT[today.kind]}, ${hoursText(split.jour)}`);

/** One of the two gestures of « Aujourd'hui ». */
export function LangueGeste({ jour }: { jour: LangueDuJour }) {
  return (
    <Link href="/langues/zh" className="qa-geste" data-langue={jour.today.kind}>
      <span className="qa-geste-objet qa-signe" lang="zh-Hans" aria-hidden="true">文</span>
      <b>{jour.titre}</b>
      <span className="qa-geste-sous">{texte(jour)}{jour.reprise ? ', commencé' : ''}</span>
    </Link>
  );
}

/** Among the blocks of the day: minutes seen, or said by the student, over the minutes of the day. */
export function LangueBloc({ jour, fait }: { jour: LangueDuJour; fait: number }) {
  const minutes = jour.split.jour;
  return (
    <Link href="/langues/zh" className="qa-row qa-block" data-block="langue" data-minutes={minutes}>
      <span className="qa-block-icon" aria-hidden="true"><Picto name="langue" size={19} /></span>
      <span className="flex-1 min-w-0">
        <span className="flex items-baseline justify-between gap-3">
          <span className="qa-row-title">{jour.titre}</span>
          <span className="qa-num qa-hint flex-none">{hoursText(fait)} / {hoursText(minutes)}</span>
        </span>
        <span className="qa-row-meta block">{jour.today.kind === 'fait' ? 'C\'est fait pour aujourd\'hui.' : 'Écouter, dire, puis lire. En plusieurs fois dans la journée.'}</span>
        <span className="mt-2 block"><ProgressBar value={minutes > 0 ? fait / minutes : 0} label={`${jour.titre} : ${hoursText(fait)} sur ${hoursText(minutes)}`} /></span>
      </span>
    </Link>
  );
}
