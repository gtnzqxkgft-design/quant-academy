// Typed answer (synthèse §3.4 MathInput): a plain text field, the numeric keyboard on a phone for
// numbers, a quick-insert row on touch screens, and the « Lu comme » preview recomputed as you type
// by the grader itself (what you see is what will be graded). A matrix is typed in a grid (MatrixInput.tsx).

import { useEffect, useMemo, useRef } from 'react';
import type { QPart } from '../content/types';
import { LIMITE, MATH_TYPES, NUMEROS } from '../engine/grading';
import {
  announceActive, insertAtCaret, QUICK, QUICK_LINE, QUICK_SET, QUICK_VECTOR, QuickKeys, ReadAs, typed, useActiveField, useCoarsePointer,
} from './answerField';
import { Icon } from './icons';
import { unitLabel } from './format';
import { cellsOf, sizeOf } from './matrixCells';
import { MatrixInput } from './MatrixInput';

export type FieldState = 'correct' | 'wrong' | undefined;

interface Props {
  id: string;
  part: QPart;
  value: string;
  onChange: (value: string) => void;
  locked: boolean;
  state: FieldState;
  shake?: boolean;
  autoFocus?: boolean;
  label: string;
  inputRef?: (element: HTMLInputElement | null) => void;
  quietError?: boolean;       // the card already shows the grader's message (after « Vérifier »)
}

// The three answers of a limit that are no number: a tap writes them whole.
const LIMIT_WORDS = [
  { label: '+∞', text: '+inf', aria: 'plus l\'infini' },
  { label: '−∞', text: '-inf', aria: 'moins l\'infini' },
  { label: 'pas de limite', text: 'pas de limite', aria: 'pas de limite' },
] as const;

export function MathInput(props: Props) {
  const { part, value, quietError = false } = props;
  const size = useMemo(() => (part.type === 'matrice' ? sizeOf(part.reponse) : null), [part]);
  const cells = size && cellsOf(value, size);               // null: an answer typed elsewhere, of another size
  return size && cells ? <MatrixInput {...props} size={size} cells={cells} quietError={quietError} /> : <TextInput {...props} />;
}

function TextInput({ id, part, value, onChange, locked, state, shake, autoFocus, label, inputRef, quietError = false }: Props) {
  const root = useRef<HTMLDivElement>(null);
  const ref = useRef<HTMLInputElement | null>(null);
  const coarse = useCoarsePointer();
  const active = useActiveField(root);
  const isMath = MATH_TYPES.includes(part.type);
  const limit = part.type === 'expression' && part.forme === LIMITE;
  const labels = part.type === 'ensemble' && part.forme === NUMEROS;       // the numbers of the lines chosen: digits and commas
  const numeric = part.type === 'nombre' || part.type === 'fraction' || labels;

  useEffect(() => {
    if (autoFocus && !coarse) ref.current?.focus({ preventScroll: true });
  }, [autoFocus, coarse]);

  // These examples are the key of no question (tests/academy/test_outils_web.py).
  const placeholder = part.type === 'fraction' ? 'Par exemple 7/19'
    : labels ? 'Par exemple 7 ; 9'
    : part.type === 'ensemble' ? 'Par exemple {7 ; 9} ou [7 ; 9['
    : part.type === 'vecteur' ? 'Par exemple (7 ; -9)'
    : part.type === 'matrice' ? 'Par exemple 7 ; -9 | 8 ; 6'
    : part.type === 'droite' ? 'Par exemple y = 7x - 9'
    : limit ? 'Un nombre, +inf ou -inf'
      : part.type === 'expression' ? 'Ton expression' : 'Ta réponse';
  const keys = part.type === 'ensemble' ? QUICK_SET : part.type === 'vecteur' ? QUICK_VECTOR : part.type === 'droite' ? QUICK_LINE : QUICK;

  const unit = part.unite && part.unite !== '%' ? unitLabel(part.unite) : null;
  // Said in the field while it is short; a long unit stays on its own line, the answer keeps its room.
  const inside = unit !== null && [...unit].length <= 12;

  return (
    <div className="qa-field" ref={root}>
      <div className="relative" data-unite={inside ? 'true' : undefined}
        style={inside ? { ['--qa-unite' as string]: `${[...unit].length}ch` } : undefined}>
        <input
          ref={(element) => { ref.current = element; inputRef?.(element); }}
          id={id}
          className="qa-input"
          type="text"
          inputMode={numeric ? 'decimal' : 'text'}
          enterKeyHint="done"
          autoComplete="off"
          autoCorrect="off"
          autoCapitalize="off"
          spellCheck={false}
          aria-label={inside ? `${label}, en ${unit}` : label}
          placeholder={placeholder}
          value={value}
          readOnly={locked}
          data-state={state}
          data-shake={shake ? 'true' : undefined}
          onChange={(event) => onChange(part.type === 'texte' && part.strict ? typed(event.target.value) : event.target.value)}
          onFocus={(event) => announceActive(event.currentTarget)}
          // Échap leaves the field, so that the keys of the lesson (L, 1 to 4, flèche droite) work again.
          onKeyDown={(event) => { if (event.key === 'Escape') event.currentTarget.blur(); }}
        />
        {inside && <span className="qa-input-unite" aria-hidden="true">{unit}</span>}
        {state && (
          <span className="qa-input-mark" data-state={state} aria-hidden="true">
            <Icon name={state === 'correct' ? 'check' : 'cross'} size={20} strokeWidth={2.25} />
          </span>
        )}
      </div>
      {limit && !locked && (
        <div className="qa-limitkeys" role="group" aria-label="Réponses qui ne sont pas des nombres">
          {LIMIT_WORDS.map((word) => (
            <button key={word.text} type="button" aria-label={word.aria} aria-pressed={value === word.text}
              onPointerDown={(event) => event.preventDefault()} onClick={() => onChange(value === word.text ? '' : word.text)}>
              {word.label}
            </button>
          ))}
        </div>
      )}
      {isMath && coarse && active && !locked && !labels && (
        <QuickKeys keys={keys} onInsert={(text) => { if (ref.current) onChange(insertAtCaret(ref.current, text)); }} />
      )}
      {unit !== null && !inside && <p className="qa-hint mt-2">Unité{'\u202f'}: {unit}</p>}
      {isMath && <ReadAs part={part} value={value} quiet={quietError} />}
    </div>
  );
}
