// « Sûr / Hésitant / Au hasard », chosen before checking (hypercorrection, synthèse §2.4).

import type { Confidence as Level } from '../store/events';

export const LEVELS: { id: Level; label: string }[] = [
  { id: 'sur', label: 'Sûr' },
  { id: 'hesitant', label: 'Hésitant' },
  { id: 'hasard', label: 'Au hasard' },
];

export function Confidence({ value, onChange, locked }: { value: Level | null; onChange: (v: Level) => void; locked: boolean }) {
  return (
    <div className="qa-confidence">
      <span className="qa-section-label" id="qa-conf-label">Ta confiance</span>
      <div className="qa-seg-control" role="group" aria-labelledby="qa-conf-label">
        {LEVELS.map((level) => (
          <button key={level.id} type="button" aria-pressed={value === level.id} disabled={locked}
            onClick={() => onChange(level.id)}>
            {level.label}
          </button>
        ))}
      </div>
    </div>
  );
}

export function confidenceLabel(value: Level | null): string {
  return LEVELS.find((level) => level.id === value)?.label ?? '';
}
