// Small presentational parts: card tag (icon + word), domain chip, progress ring and bar. Buttons, panels, rows: ui/base.tsx.

import { useEffect, useRef, type ReactNode } from 'react';
import type { Domain, DomainInfo } from '../content/types';
import { Icon, labelIcon } from './icons';

/** The content writes the kind of a card in capitals (« À RETENIR »); the screen, in the letters of a sentence. */
export function sentenceCase(label: string): string {
  return label === label.toLocaleUpperCase('fr-FR') ? label.charAt(0) + label.slice(1).toLocaleLowerCase('fr-FR') : label;
}

export function CardTag({ label, kind }: { label: string; kind: string }) {
  return (
    <span className="qa-tag" data-tone={kind === 'piege' ? 'trap' : undefined}>
      <Icon name={labelIcon(label, kind)} size={17} strokeWidth={2} />
      {sentenceCase(label)}
    </span>
  );
}

/** What was open here was put away by what was done elsewhere: said at the top of the screen that takes its place.
 * `focus`: it changed by itself under the eyes of the student. The focus was in what is gone: it comes to this line, which
 * a screen reader then reads, and the keyboard goes on from there. */
export function PutAway({ focus, children, ...data }: { focus: boolean; children: ReactNode; [data: `data-${string}`]: string | undefined }) {
  const line = useRef<HTMLParagraphElement>(null);
  useEffect(() => {
    if (!focus) return undefined;
    const id = requestAnimationFrame(() => line.current?.focus());       // after the field of the card below, if any
    return () => cancelAnimationFrame(id);
  }, [focus]);
  return (
    <p ref={line} className="qa-notice-neutral mb-4" role="note" tabIndex={-1} {...data}>
      <Icon name="layers" size={18} />
      <span>{children}</span>
    </p>
  );
}

/** Two tabs of the same browser are « ailleurs » too: said so, it is true in every case. */
export const ELSEWHERE = 'ailleurs, dans un autre onglet ou sur un autre appareil';

/** A subject and its colours (styles.css): --qa-d-… for a dot, --qa-p-… for a plate, --qa-t-… for what is drawn on it. */
export type Matiere = Domain | 'langues';

const DOMAIN_LABELS: Record<Matiere, string> = {
  maths: 'Mathématiques et probabilités', physique: 'Physique et espace', info: 'Informatique', ia: 'Intelligence artificielle', logistique: 'Logistique et supply chain', finance: 'Finance', culture: 'Culture générale',
  pro: 'Développement professionnel', langues: 'Langues',
};

export function domainLabel(domain: Matiere, domains?: readonly DomainInfo[]): string {
  return domains?.find((d) => d.id === domain)?.label ?? DOMAIN_LABELS[domain] ?? '';
}

export function DomainChip({ domain, label, className }: { domain: Matiere; label?: string; className?: string }) {
  return (
    <span className={'qa-chip ' + (className ?? '')} style={{ ['--qa-dot' as string]: `var(--qa-d-${domain})` }}>
      <span className="qa-chip-dot" aria-hidden="true" />
      {label ?? domainLabel(domain)}
    </span>
  );
}

export function ProgressRing({ value, label, size = 40, title, done = false }:
  { value: number; label?: string; size?: number; title?: string; done?: boolean }) {
  const r = (size - 4) / 2;
  const c = 2 * Math.PI * r;
  const v = Math.max(0, Math.min(1, value));
  return (
    <span className="qa-ring" style={{ width: size, height: size }} role="img" aria-label={title}>
      <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`} aria-hidden="true">
        <circle className="qa-ring-track" cx={size / 2} cy={size / 2} r={r} />
        {v > 0 && (
          <circle className="qa-ring-fill" cx={size / 2} cy={size / 2} r={r} strokeDasharray={c}
            strokeDashoffset={c * (1 - v)} />
        )}
      </svg>
      {done && <span className="qa-ring-label" aria-hidden="true"><Icon name="check" size={16} strokeWidth={2.5} /></span>}
      {!done && label !== undefined && <span className="qa-ring-label" aria-hidden="true">{label}</span>}
    </span>
  );
}

export function ProgressBar({ value, label }: { value: number; label: string }) {
  const v = Math.max(0, Math.min(1, value));
  return (
    <div className="qa-bar" role="progressbar" aria-label={label} aria-valuemin={0} aria-valuemax={100}
      aria-valuenow={Math.round(v * 100)}>
      <i style={{ width: `${v * 100}%` }} />
    </div>
  );
}
