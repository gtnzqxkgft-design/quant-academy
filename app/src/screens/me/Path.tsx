// The learning path in Moi (V2.md §3.4 and §6): the one followed first, always in sight; « Changer de parcours » opens the
// others, by group, each with its size, its hours and what is written. A choice is applied at once, said in words (what
// changes, what is kept), and taken back with one button.

import { useRef, useState } from 'react';
import { flushSync } from 'react-dom';
import { pathOf } from '../../content/loader';
import { pathGroups, pathLost, wholeChoice, type PathChoice } from '../../engine/path';
import { changeSettings } from '../../store/events';
import { WHOLE_CATALOGUE, type Settings } from '../../store/learner';
import { nextOf, type Pick as Offer, type Work } from '../../store/next';
import { useLearner } from '../../store/useLearner';
import { useNext } from '../../store/useNext';
import { plural } from '../../ui/format';
import { Icon } from '../../ui/icons';
import { useManifest } from '../Today';
import '../../ui/path.css';

const hoursOf = (choice: PathChoice): string => `${plural(choice.modules, 'module')} · environ ${Math.round(choice.hours / 10) * 10 || Math.round(choice.hours)} h`;

/** '9 leçons rédigées, dans 2 modules', 'Aucune leçon rédigée pour l'instant' (the line above says how many modules). */
function writtenOf(choice: PathChoice): string {
  if (choice.written === 0) return 'Aucune leçon rédigée pour l\'instant';
  if (choice.written === choice.modules) return `${plural(choice.lessons, 'leçon')}, tout est rédigé`;
  return `${plural(choice.lessons, 'leçon rédigée', 'leçons rédigées')}, dans ${plural(choice.written, 'module')}`;
}

function Row({ choice, on, onPick }: { choice: PathChoice; on: boolean; onPick: () => void }) {
  return (
    <button type="button" className="qa-path-row" aria-pressed={on} data-path={choice.id} onClick={onPick}>
      <span className="flex-1 min-w-0">
        <span className="qa-row-title block">{choice.titre}</span>
        <span className="qa-row-meta block">{hoursOf(choice)}</span>
        <span className="qa-row-meta block">{writtenOf(choice)}</span>
      </span>
      <span className="qa-path-mark" aria-hidden="true">{on && <Icon name="check" size={16} strokeWidth={2.75} />}</span>
    </button>
  );
}

/** What Aujourd'hui offers now, by the same rule: a lesson begun comes first, then the path. '' when nothing is left. */
function whatsNext(work: Work | null, offer: Offer | null): string {
  if (!work || !offer?.entry) return '';
  const title = offer.entry.chapter.titre;
  if (offer.mode !== 'resume') return ` Prochaine leçon proposée\u202f: ${title}.`;
  const after = nextOf(work, offer.entry.chapter.id);
  return ` Tu finis d'abord la leçon commencée, ${title}.${after ? ` Ensuite\u202f: ${after.chapter.titre}.` : ''}`;
}

export function Path({ settings }: { settings: Settings }) {
  const { manifest } = useManifest();
  const { events, learner } = useLearner();
  const { work, pick: offer } = useNext(manifest, events, learner);
  const [open, setOpen] = useState(false);
  const [changed, setChanged] = useState<{ from: string; to: string } | null>(null);
  const toggle = useRef<HTMLButtonElement>(null);
  const card = useRef<HTMLElement>(null);
  if (!manifest || !(manifest.parcours ?? []).length) return null;

  const lost = pathLost(manifest, settings.parcours, WHOLE_CATALOGUE);
  const chosen = pathOf(manifest, settings.parcours)?.id ?? WHOLE_CATALOGUE;
  const groups = pathGroups(manifest, chosen);
  const whole = wholeChoice(manifest, WHOLE_CATALOGUE);
  const all = [...groups.flatMap((group) => group.paths), whole];
  const current = all.find((choice) => choice.id === chosen) ?? whole;
  const pick = (id: string) => {
    if (id !== settings.parcours) {
      void changeSettings({ parcours: id });
      setChanged(lost ? null : { from: chosen, to: id });
    }
    // The list closes: the path now followed, above it, comes back in sight, and the focus goes to the button that opened it.
    flushSync(() => setOpen(false));
    toggle.current?.focus({ preventScroll: true });
    card.current?.scrollIntoView({ block: 'start' });
  };
  const back = changed && changed.to === chosen ? all.find((choice) => choice.id === changed.from) : undefined;

  return (
    <section ref={card} className="qa-card mt-4 scroll-mt-3" aria-labelledby="qa-path">
      <h2 className="qa-h2" id="qa-path">Parcours</h2>
      <p className="qa-hint mt-1">Il décide de l'ordre des leçons qu'Aujourd'hui te propose.</p>

      <div className="qa-path-now mt-4" data-path-now={chosen} data-lost={lost ? 'true' : undefined}>
        <p className="qa-hint">{lost ? 'Ton parcours n\'est plus proposé. En attendant' : 'Tu suis'}</p>
        <p className="qa-path-title">{current.titre}</p>
        <p className="qa-hint">{hoursOf(current)}</p>
        <p className="qa-hint">{writtenOf(current)}</p>
      </div>
      <div role="status">
        {lost && <p className="mt-3 text-[15px]">Rien de ce que tu as fait n'est perdu. Choisis un autre parcours dans la liste.</p>}
        {back && (
          <div className="qa-notice-neutral qa-notice-row mt-3" data-path-changed={chosen}>
            <span className="flex-1">
              Parcours changé.{whatsNext(work, offer)} Tes leçons, tes révisions, tes étoiles et tes heures restent les mêmes.
            </span>
            <button type="button" className="qa-btn qa-btn-secondary qa-btn-small" data-action="parcours-retour" onClick={() => pick(back.id)}>Revenir à {back.titre}</button>
          </div>
        )}
      </div>

      <button ref={toggle} type="button" className="qa-btn qa-btn-secondary mt-4" aria-expanded={open} aria-controls="qa-path-list"
        data-action="changer-parcours" onClick={() => setOpen(!open)}>
        <Icon name={open ? 'chevron-up' : 'chevron-down'} size={18} />{open ? 'Fermer la liste' : lost ? 'Choisir un parcours' : 'Changer de parcours'}
      </button>
      <div id="qa-path-list" className="qa-path-list" hidden={!open}>
        <p className="qa-hint">Changer ne supprime rien{'\u202f'}: les modules communs restent faits, et tu peux revenir quand tu veux.</p>
        {[...groups, { groupe: groups.some((g) => g.groupe) ? 'Sans parcours' : '', paths: [whole] }].map((group, k) => (
          <div key={group.groupe || k} role="group" aria-label={group.groupe || 'Parcours'}>
            {group.groupe && <h3 className="qa-section-label">{group.groupe}</h3>}
            <div className="qa-list">
              {group.paths.map((choice) => <Row key={choice.id} choice={choice} on={!lost && choice.id === chosen} onPick={() => pick(choice.id)} />)}
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}
