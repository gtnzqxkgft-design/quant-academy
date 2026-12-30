// #/cours/parcours — « Mon parcours »: the steps of the path followed, the one he is in open, then what comes. On a
// computer, the blocks of the day stand beside it; on a phone they come after.

import { useEffect } from 'react';
import { Link, useSearch } from 'wouter';
import { useDrafts } from '../../store/moduleTest';
import { practiceTarget, readyMinutes, toVerify } from '../../store/next';
import { useLearner, useNow } from '../../store/useLearner';
import { useNext } from '../../store/useNext';
import { hoursText } from '../../ui/format';
import { Icon } from '../../ui/icons';
import '../../ui/library.css';
import { useLangueDuJour } from '../langues/LangueBloc';
import { LoadError, useManifest } from '../Today';
import { Blocks } from '../today/Blocks';
import { Chapters } from '../today/Chapters';
import { weekday } from '../../engine/time/calendar';
import { Bascule, Waiting } from './Library';
import { PathCards } from './PathPage';

export function Parcours() {
  const { manifest, error, retry } = useManifest();
  const { events, learner } = useLearner();
  const now = useNow();
  const { work, pick } = useNext(manifest, events, learner);
  const drafts = useDrafts();
  const langue = useLangueDuJour(events, learner, now);
  const others = useSearch().includes('autres');
  const ready = !!work && !!learner && events !== undefined;
  useEffect(() => {
    if (!ready || !others) return;
    const title = document.getElementById('qa-others');
    title?.scrollIntoView({ block: 'start' });
    title?.focus({ preventScroll: true });
  }, [ready, others]);
  if (error) return <LoadError message={error} onRetry={retry} />;
  if (!work || !learner || !ready) return <Waiting />;
  const goalH = learner.settings.objectif_h ?? 0;
  const current = pick?.entry ?? null;
  const rest = learner.settings.repos !== null && weekday(now) === learner.settings.repos;
  const readyMin = readyMinutes(work);
  return (
    <div className="qa-ordi qa-lib" data-parcours>
      <header><h1 className="qa-h1">Cours</h1></header>
      <Bascule vue="parcours" />
      {work.path && (
        <Link href={`/cours/parcours/${work.path.id}`} className="qa-btn qa-btn-quiet mt-3" data-action="presentation"><Icon name="flag" size={18} />Où mène le parcours {work.path.titre}</Link>
      )}
      <div className="qa-deux mt-6">
        <div className="qa-grande"><div><Chapters work={work} goalH={goalH} drafts={drafts} now={now} here={current?.module.id ?? null} /></div></div>
        <aside className="qa-cote" aria-label="Ta journée">
          <div>
            {!rest && <Blocks learner={learner} now={now} chapterId={current?.chapter.id ?? null} practiceId={practiceTarget(work, current)} verify={current ? null : toVerify(work, now)} langue={langue} />}
            <p className="qa-hint mt-4" data-ready-min={readyMin}>
              {hoursText(readyMin)} de leçons prêtes{work.path ? ' dans ton parcours' : ''}, pas encore finies. <Link href="/moi" className="underline underline-offset-2">Changer de parcours</Link>
            </p>
          </div>
        </aside>
      </div>
      <section className="mt-12" aria-labelledby="qa-other-paths"><h2 className="qa-h2 mb-4" id="qa-other-paths">Les autres parcours</h2><PathCards work={work} but={work.path?.id} /></section>
    </div>
  );
}
