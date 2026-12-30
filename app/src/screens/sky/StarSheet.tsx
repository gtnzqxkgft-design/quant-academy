// The sheet of a star (synthèse §2.9): French title (never the identifier), domain, phase, estimated
// hours, the state in words, its chapters, the prerequisites still to light up, the modules it leads to,
// and « Commencer » / « Continuer » when lessons exist (otherwise: not written yet).
// Bottom sheet on a phone, card over the right side of the sky from 900 px.

import { useEffect, useRef } from 'react';
import { Link } from 'wouter';
import type { Domain, Manifest, ParcoursInfo } from '../../content/types';
import { DomainChip, ProgressRing } from '../../ui/bits';
import { plural, shortTitle, namedModules } from '../../ui/format';
import { Icon } from '../../ui/icons';
import { MathText } from '../../ui/katex';
import { PHASE_LABELS, type SkyLayout } from './layout';
import { chapterWords, isLit, levelWords, moduleStatus, nextStep, STATUS_WORDS, type Goal, type StarState } from './state';

function StarGlyph({ state, size = 22, domain }: { state: StarState; size?: number; domain?: Domain }) {
  return (
    <svg className="qa-glyph" data-level={state.level} width={size} height={size} viewBox="-12 -12 24 24" aria-hidden="true"
      style={domain ? { ['--c' as string]: `var(--qa-sky-${domain})` } : undefined}>
      {state.light > 0 && <circle r={10} className="qa-glyph-halo" style={{ opacity: 0.25 + 0.5 * state.light }} />}
      {state.light > 0
        ? <path className="qa-glyph-spark" d="M0 -9L2 -2L9 0L2 2L0 9L-2 2L-9 0L-2 -2Z" style={{ transform: `scale(${0.55 + 0.45 * state.light})` }} />
        : <circle r={state.level === 'redaction' ? 2.2 : 3} className="qa-glyph-core" />}
      {state.written && state.light === 0 && <circle r={6.5} className="qa-glyph-ring" />}
    </svg>
  );
}

export { StarGlyph };

function hoursText(hours: number): string {
  return `environ ${hours.toLocaleString('fr-FR')} h`;
}

export function StarSheet({ id, manifest, layout, states, path, current, due, goals, onPick, onClose, labelledBy }: {
  id: string;
  manifest: Manifest;
  layout: SkyLayout;
  states: ReadonlyMap<string, StarState>;
  path: ParcoursInfo | null;
  current: string | null;
  due: number;
  goals: Goal[];
  onPick: (id: string) => void;
  onClose: () => void;
  labelledBy: string;
}) {
  const star = layout.byId.get(id);
  const state = states.get(id);
  const body = useRef<HTMLDivElement>(null);
  useEffect(() => {
    body.current?.scrollTo({ top: 0 });
  }, [id]);
  if (!star || !state) return null;
  const module = star.module;
  const department = manifest.departments.find((d) => d.id === module.departement);
  const step = nextStep(state);
  const status = moduleStatus(state, star.prereqs, states, due);
  const missing = star.prereqs.filter((p) => !isLit(states.get(p)));
  const goal = goals.find((g) => g.star === id && g.kind !== 'premiere');
  const leadsTo = star.next;
  const chip = (other: string) => {
    const s = layout.byId.get(other);
    const st = states.get(other);
    if (!s || !st) return null;
    return (
      <li key={other}>
        <button type="button" className="qa-starchip" onClick={() => onPick(other)} style={{ ['--c' as string]: `var(--qa-d-${s.domain})` }}>
          <span className="qa-starchip-dot" aria-hidden="true" />
          <span className="min-w-0">{s.module.titre}</span>
        </button>
      </li>
    );
  };

  return (
    <div className="qa-starsheet-in" ref={body}>
      <div className="qa-starsheet-top">
        <DomainChip domain={module.domain} label={department?.label} />
        <button type="button" className="qa-icon-btn qa-starsheet-close" aria-label="Fermer la fiche" onClick={onClose}>
          <Icon name="close" size={20} />
        </button>
      </div>
      <h2 className="qa-starsheet-title" id={labelledBy} tabIndex={-1}>{module.titre}</h2>
      <p className="qa-hint mt-1">
        {[`Phase ${module.phase} · ${PHASE_LABELS[module.phase] ?? ''}`, `${hoursText(module.heures)} estimées`,
          module.optionnel && !path?.modules.includes(id) ? 'optionnel' : null].filter(Boolean).join(' · ')}
      </p>
      {path && (
        <p className="qa-hint mt-1" data-on-path={path.modules.includes(id) ? 'true' : 'false'}>
          {path.modules.includes(id) ? `Module ${path.modules.indexOf(id) + 1} sur ${path.modules.length} du parcours ${path.titre}` : `Hors du parcours ${path.titre}`}
        </p>
      )}

      <p className="qa-starsheet-state" data-level={state.level}>
        <StarGlyph state={state} domain={module.domain} />
        <span>
          <b className="qa-etat" data-etat={status}>{STATUS_WORDS[status]}</b>
          {levelWords(state) !== STATUS_WORDS[status] && <span className="block mt-1">{levelWords(state)}{id === current ? ' · tu es ici' : ''}</span>}
        </span>
      </p>
      {goal && <p className="qa-starsheet-goal"><Icon name="sparkle" size={16} />{goal.text}</p>}

      {step && (
        <>
          <Link href={step.href} className="qa-btn qa-btn-primary qa-btn-block mt-5" data-action="etoile">
            {step.label}
            <Icon name="arrow-right" size={18} strokeWidth={2} />
          </Link>
          <p className="qa-hint mt-2">{step.hint}</p>
        </>
      )}
      {due > 0 && (
        <Link href="/revision" className="qa-btn qa-btn-secondary qa-btn-block mt-3" data-action="etoile-reviser">
          <Icon name="review" size={18} />Réviser, {plural(due, 'question')}
        </Link>
      )}
      {!state.written && (
        <p className="qa-starsheet-note mt-4">
          <Icon name="pencil" size={17} />
          <span>Ses leçons ne sont pas encore écrites ; voici ce que le module couvrira.</span>
        </p>
      )}
      {state.written && !step && <p className="qa-hint mt-4">Tous les chapitres sont compris.</p>}

      {state.written && (
        <section className="mt-6" aria-label="Chapitres">
          <h3 className="qa-starsheet-h">Chapitres</h3>
          <ul className="qa-list mt-2">
            {state.chapters.map((c) => (
              <li key={c.info.id}>
                <Link href={`/lecon/${c.info.id}`} className="qa-row qa-starsheet-row">
                  <ProgressRing value={c.compris ? 1 : c.share} done={c.compris}
                    label={c.share >= 1 || c.compris ? undefined : String(c.index)}
                    title={`Chapitre ${c.index}, ${c.compris ? 'compris' : `${Math.round(c.share * 100)} %`}`} />
                  <span className="min-w-0 flex-1">
                    <span className="qa-row-title block">{c.info.titre}</span>
                    <span className="qa-row-meta block">{chapterWords(c)}</span>
                  </span>
                  <Icon name="chevron-right" size={18} className="text-ink-2 flex-none" />
                </Link>
              </li>
            ))}
          </ul>
        </section>
      )}

      {!state.written && module.objectifs.length > 0 && (
        <section className="mt-6" aria-label="Ce que tu sauras faire">
          <h3 className="qa-starsheet-h">Ce que tu sauras faire</h3>
          <ul className="qa-starsheet-goals mt-2">
            {module.objectifs.map((o, k) => <li key={k}><MathText text={namedModules(o, manifest.modules)} /></li>)}
          </ul>
        </section>
      )}

      <section className="mt-6" aria-label="Prérequis">
        <h3 className="qa-starsheet-h">Prérequis</h3>
        {star.prereqs.length === 0 && <p className="qa-hint mt-1">Aucun : ce module peut se commencer tout de suite.</p>}
        {star.prereqs.length > 0 && missing.length === 0 && <p className="qa-hint mt-1">Tous ses prérequis sont allumés.</p>}
        {missing.length > 0 && (
          <>
            <p className="qa-hint mt-1">{missing.length === star.prereqs.length
              ? `À allumer d'abord (${plural(missing.length, 'module')}) :`
              : `Encore à allumer (${missing.length} sur ${star.prereqs.length}) :`}</p>
            <ul className="qa-starchips mt-2">{missing.map(chip)}</ul>
          </>
        )}
      </section>

      {leadsTo.length > 0 && (
        <section className="mt-6" aria-label="Ouvre la voie à">
          <h3 className="qa-starsheet-h">Ouvre la voie à</h3>
          <ul className="qa-starchips mt-2">{leadsTo.map(chip)}</ul>
        </section>
      )}
    </div>
  );
}
