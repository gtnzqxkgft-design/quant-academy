// Numbered options (keys 1 to 9). States: neutral, selected, right (green, ✓, « Juste »), wrong
// (orange, ✗, « Pas encore »), struck (an option already tried and wrong).

import type { QPart } from '../content/types';
import { Icon } from './icons';

export type ChoiceState = 'correct' | 'wrong' | 'struck' | undefined;

interface Props {
  part: QPart;
  order: number[];                     // display order: authored indexes
  selected: number[];                  // authored indexes
  states: Record<number, ChoiceState>;
  locked: boolean;
  onToggle: (index: number) => void;
  label: string;
}

export function Choices({ part, order, selected, states, locked, onToggle, label }: Props) {
  const multi = part.type === 'qcm_multi';
  return (
    <div className="qa-choices" role={multi ? 'group' : 'radiogroup'} aria-label={label}>
      {order.map((index, position) => {
        const choice = part.choix[index]!;
        const state = states[index];
        const checked = selected.includes(index);
        return (
          <button
            key={index}
            type="button"
            role={multi ? 'checkbox' : 'radio'}
            aria-checked={checked}
            className="qa-choice"
            data-state={state}
            data-index={index}
            disabled={locked || state === 'struck'}
            onClick={() => onToggle(index)}
          >
            <span className="qa-choice-key" data-multi={multi ? 'true' : undefined}>
              {state === 'correct' ? <Icon name="check" size={16} strokeWidth={2.5} />
                : state === 'wrong' ? <Icon name="cross" size={16} strokeWidth={2.5} /> : position + 1}
            </span>
            <span className="qa-choice-text" dangerouslySetInnerHTML={{ __html: choice.texte_html ?? choice.texte_md }} />
            {state === 'correct' && <span className="qa-choice-verdict">Juste</span>}
            {state === 'wrong' && <span className="qa-choice-verdict">Pas encore</span>}
          </button>
        );
      })}
    </div>
  );
}
