// The parts every screen is made of (looks in ui/base.css, examples in the notes of the interface): button, panel, row of
// something to do, box to tick, empty state, waiting. Night band: ui/Nuit.tsx. Sheet and dialog: ui/Feuille.tsx.

import { useId, type ButtonHTMLAttributes, type ReactNode } from 'react';
import { Link } from 'wouter';
import { Touche } from './clavier';
import { Icon, type IconName } from './icons';

// --- button ---

const GENRES = { principal: 'qa-btn-primary', second: 'qa-btn-secondary', discret: 'qa-btn-quiet' } as const;

interface BoutonProps extends Omit<ButtonHTMLAttributes<HTMLButtonElement>, 'type'> {
  genre?: keyof typeof GENRES;      // one « principal » by screen
  icone?: IconName;
  touche?: string;                  // the key that does the same, drawn on a computer (useRaccourcis does the work)
  enCours?: boolean;                // at work: a ring turns, a second press does nothing
  large?: boolean;                  // the whole width
  href?: string;                    // a link that looks like a button
  children: ReactNode;
  [data: `data-${string}`]: string | undefined;
}

export function Bouton({ genre = 'second', icone, touche, enCours = false, large = false, href, className = '', children, ...rest }: BoutonProps) {
  const look = `qa-btn ${GENRES[genre]} ${large ? 'qa-btn-block' : ''} ${className}`.trim();
  const inner = <>{icone && !enCours && <Icon name={icone} size={20} />}<span>{children}</span>{touche && <Touche t={touche} />}</>;
  if (href !== undefined) {
    const { onClick, disabled: _d, form: _f, name: _n, value: _v, ...link } = rest;
    return <Link href={href} className={look} onClick={onClick as never} {...link as object}>{inner}</Link>;
  }
  return <button type="button" className={look} aria-busy={enCours || undefined} {...rest}>{inner}</button>;
}

// --- panel ---

/** A panel with its title, and one action at most on the line of the title. */
export function Panneau({ titre, action, serre = false, className = '', children, ...data }:
  { titre?: ReactNode; action?: ReactNode; serre?: boolean; className?: string; children: ReactNode; [data: `data-${string}`]: string | undefined }) {
  const id = useId();
  return (
    <section className={`qa-panneau ${className}`} data-serre={serre || undefined} aria-labelledby={titre ? id : undefined} {...data}>
      {titre && <div className="qa-panneau-tete"><h2 className="qa-panneau-titre" id={id}>{titre}</h2>{action}</div>}
      {children}
    </section>
  );
}

// --- something to do ---

export type Etat = 'fait' | 'ici' | 'a-faire' | 'ferme';
const ETATS: Record<Etat, string> = { fait: 'fait', ici: 'en cours', 'a-faire': 'à faire', ferme: 'pas encore ouvert' };

/** A row of a list of things to do: a round that says where it stands, a title, a line under it, what it takes at the end. */
export function LigneAFaire({ etat, titre, sous, fin, href, onClick, ...data }:
  { etat: Etat; titre: ReactNode; sous?: ReactNode; fin?: ReactNode; href?: string; onClick?: () => void; [data: `data-${string}`]: string | undefined }) {
  const inner = (
    <>
      <span className="qa-rond" aria-hidden="true">{etat === 'fait' && <Icon name="check" size={16} strokeWidth={2.75} />}</span>
      <span className="qa-ligne-corps">
        <span className="qa-ligne-titre">{titre}</span><span className="sr-only">, {ETATS[etat]}</span>
        {sous && <span className="qa-ligne-sous">{sous}</span>}
      </span>
      {fin && <span className="qa-ligne-fin">{fin}</span>}
    </>
  );
  if (href !== undefined) return <Link href={href} className="qa-ligne" data-etat={etat} aria-current={etat === 'ici' ? 'step' : undefined} {...data}>{inner}</Link>;
  if (onClick) return <button type="button" className="qa-ligne" data-etat={etat} aria-current={etat === 'ici' ? 'step' : undefined} onClick={onClick} {...data}>{inner}</button>;
  return <div className="qa-ligne" data-etat={etat} {...data}>{inner}</div>;
}

/** A real box to tick: the whole line is the target. */
export function Cocher({ coche, onChange, titre, sous, disabled }:
  { coche: boolean; onChange: (coche: boolean) => void; titre: ReactNode; sous?: ReactNode; disabled?: boolean }) {
  return (
    <label className="qa-ligne" data-etat={coche ? 'fait' : 'a-faire'} data-ferme={disabled || undefined}>
      <input type="checkbox" className="qa-rond-champ" checked={coche} disabled={disabled} onChange={(event) => onChange(event.target.checked)} />
      <span className="qa-rond" data-carre="true" aria-hidden="true">{coche && <Icon name="check" size={16} strokeWidth={2.75} />}</span>
      <span className="qa-ligne-corps"><span className="qa-ligne-titre">{titre}</span>{sous && <span className="qa-ligne-sous">{sous}</span>}</span>
    </label>
  );
}

// --- nothing here, not yet ---

/** Nothing to show: what it is, why, and what to do next. */
export function Vide({ icone, titre, children, action }: { icone?: IconName; titre: string; children?: ReactNode; action?: ReactNode }) {
  return (
    <div className="qa-vide">
      {icone && <span className="qa-vide-icone" aria-hidden="true"><Icon name={icone} size={26} /></span>}
      <p className="qa-vide-titre">{titre}</p>
      {children && <div className="qa-vide-texte">{children}</div>}
      {action && <div className="qa-vide-action">{action}</div>}
    </div>
  );
}

/** While something loads: grey shapes of the size of what comes, so that nothing jumps. */
export function Attente({ lignes = 3, haut = 68 }: { lignes?: number; haut?: number }) {
  return (
    <div className="qa-attente" aria-busy="true" aria-label="Chargement">
      {Array.from({ length: lignes }, (_, k) => <div key={k} className="qa-skeleton" style={{ height: haut }} />)}
    </div>
  );
}
