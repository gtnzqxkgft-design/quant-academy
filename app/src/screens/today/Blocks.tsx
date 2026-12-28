// « À faire aujourd'hui »: the hours of the day split into blocks, the language inside the total. Shown in « Mon parcours ».

import { Link } from 'wouter';
import type { ModuleInfo } from '../../content/types';
import { dayPlan, type BlockKind } from '../../engine/time/plan';
import { todayByType } from '../../engine/time/week';
import type { LearnerState } from '../../store/learner';
import { ProgressBar } from '../../ui/bits';
import { hoursText, shortTitle } from '../../ui/format';
import { Icon, type IconName } from '../../ui/icons';
import { WITH_V1 } from '../../version1';
import { LangueBloc, type LangueDuJour } from '../langues/LangueBloc';

const BLOCKS: Record<BlockKind, { title: string; text: string; icon: IconName; types: string[] }> = {
  revisions: { title: 'Révisions', text: 'La file du jour, toutes matières mélangées.', icon: 'review', types: ['revision'] },
  nouveau: { title: 'Nouveau', text: 'La leçon en cours, carte par carte.', icon: 'cards', types: ['lecon', 'lecture'] },
  pratique: { title: 'Pratique', text: 'Exercices du chapitre, puis son quiz.', icon: 'pencil', types: ['pratique', 'quiz'] },
  leger: { title: 'Bloc léger mais actif', text: WITH_V1 ? 'Lab Python ou projet dans l\'ancienne version, ou relecture du cours.' : 'Projet Python sur ton ordinateur, ou relecture du cours.', icon: 'code', types: [] },
  cloture: { title: 'Clôture', text: 'Trois questions de la journée sans regarder le cours, puis ce que tu feras demain.', icon: 'flag-check', types: ['cloture'] },
};

export function Blocks({ learner, now, chapterId, practiceId, verify, langue }:
  { learner: LearnerState; now: Date; chapterId: string | null; practiceId: string | null; verify: ModuleInfo | null; langue: LangueDuJour | null }) {
  const goal = learner.settings.objectif_h ?? 0;
  const workDays = learner.settings.repos === null ? 7 : 6;
  const plan = langue ? langue.split.blocs : dayPlan(goal, workDays);      // the language is inside the total, never on top of it
  const today = todayByType(learner.blocks.values(), now);
  const total = plan.reduce((sum, b) => sum + b.minutes, langue?.split.jour ?? 0);
  const href: Partial<Record<BlockKind, string>> = {
    revisions: '/revision',
    nouveau: chapterId ? `/lecon/${chapterId}` : undefined,
    pratique: practiceId ? `/pratique/${practiceId}` : verify ? `/test/${verify.id}` : undefined,
    cloture: '/cloture',
  };
  // No lesson waits: the blocks say so, and « Pratique » checks what was set aside.
  const instead: Partial<Record<BlockKind, string>> = chapterId ? {} : {
    nouveau: 'Aucune leçon rédigée ne t\'attend.',
    pratique: !practiceId && verify ? `Le test de «\u00a0${shortTitle(verify.titre)}\u00a0», mis de côté sans être vérifié.` : undefined,
  };
  return (
    <section aria-labelledby="qa-blocks">
      <h2 className="qa-h2" id="qa-blocks">À faire aujourd'hui</h2>
      <p className="qa-hint mt-1 mb-4">
        {hoursText(total)} aujourd'hui pour {goal} h par semaine{langue ? `, ${langue.titre.toLocaleLowerCase('fr')} compris` : ` sur ${workDays} jours`}{' '}; une pause de 5 à 10 min entre deux blocs.
      </p>
      <div className="qa-list">
        {langue && <LangueBloc jour={langue} fait={today.get('langue') ?? 0} />}
        {plan.map((block) => {
          const meta = BLOCKS[block.kind];
          const done = meta.types.reduce((sum, t) => sum + (today.get(t) ?? 0), 0);
          const measured = meta.types.length > 0;
          const content = (
            <>
              <span className="qa-block-icon" aria-hidden="true"><Icon name={meta.icon} size={19} /></span>
              <span className="flex-1 min-w-0">
                <span className="flex items-baseline justify-between gap-3">
                  <span className="qa-row-title">{meta.title}</span>
                  <span className="qa-num qa-hint flex-none">{measured ? `${hoursText(done)} / ${hoursText(block.minutes)}` : hoursText(block.minutes)}</span>
                </span>
                <span className="qa-row-meta block">{instead[block.kind] ?? meta.text}</span>
                {measured && <span className="mt-2 block"><ProgressBar value={block.minutes > 0 ? done / block.minutes : 0} label={`${meta.title} : ${hoursText(done)} sur ${hoursText(block.minutes)}`} /></span>}
              </span>
            </>
          );
          const target = href[block.kind];
          // The light block opens the old version (Python labs and projects), outside this app.
          if (WITH_V1 && block.kind === 'leger') return <a key={block.kind} href="./v1/" className="qa-row qa-block" data-block={block.kind}>{content}</a>;
          return target
            ? <Link key={block.kind} href={target} className="qa-row qa-block" data-block={block.kind}>{content}</Link>
            : <div key={block.kind} className="qa-row qa-block" data-block={block.kind}>{content}</div>;
        })}
      </div>
    </section>
  );
}
