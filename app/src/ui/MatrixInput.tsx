// The answer of a `matrice` question: a grid of small fields between two parentheses, of the size of the key. It writes the
// text that the grader reads ('1 ; 2 | 3 ; 4', matrixCells.ts); « Lu comme » shows it once every cell is filled.

import { useEffect, useRef, useState, type KeyboardEvent } from 'react';
import type { QPart } from '../content/types';
import { announceActive, insertAtCaret, QUICK_CELL, QuickKeys, ReadAs, useActiveField, useCoarsePointer } from './answerField';
import { Icon } from './icons';
import { type Cells, cellsOf, compose, pour, SEVERAL_CELLS, type Size } from './matrixCells';
import type { FieldState } from './MathInput';

interface Props {
  id: string;
  part: QPart;
  size: Size;
  cells: Cells;                 // read from `value` (MathInput.tsx)
  value: string;
  onChange: (value: string) => void;
  locked: boolean;
  state: FieldState;
  shake?: boolean;
  autoFocus?: boolean;
  label: string;
  inputRef?: (element: HTMLInputElement | null) => void;
  quietError: boolean;
}

const count = (n: number, word: string) => `${n} ${word}${n > 1 ? 's' : ''}`;

export function MatrixInput({ id, part, size, cells: read, value, onChange, locked, state, shake, autoFocus, label, inputRef, quietError }: Props) {
  const root = useRef<HTMLDivElement>(null);
  const last = useRef<{ input: HTMLInputElement; row: number; col: number } | null>(null);
  const coarse = useCoarsePointer();
  const active = useActiveField(root);
  // The cells as typed ('1,5', a space being typed): kept as long as they write the same answer.
  const [typed, setTyped] = useState<Cells>(read);
  const cells = compose(typed) === value && typed.length === size.rows ? typed : cellsOf(value, size) ?? read;
  const filled = cells.every((row) => row.every((cell) => cell.trim()));

  const field = (row: number, col: number) => root.current?.querySelector<HTMLInputElement>(`[data-cell="${row}-${col}"]`) ?? null;
  const go = (row: number, col: number) => {
    const next = field(row, col);
    if (!next) return false;
    next.focus({ preventScroll: true });
    next.select();
    return true;
  };

  useEffect(() => {
    if (autoFocus && !coarse) field(0, 0)?.focus({ preventScroll: true });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [autoFocus, coarse]);

  const write = (text: string, row: number, col: number) => {
    const next = pour(cells, text, row, col);
    setTyped(next.cells);
    onChange(compose(next.cells));
    if (next.row !== row || next.col !== col) go(next.row, next.col);       // at once: the next key belongs to that cell
  };

  const onKeyDown = (event: KeyboardEvent<HTMLInputElement>, row: number, col: number) => {
    const input = event.currentTarget;
    const [start, end] = [input.selectionStart ?? 0, input.selectionEnd ?? 0];
    const all = start === 0 && end === input.value.length;
    if (event.key === 'Escape') input.blur();
    else if (event.key === 'ArrowUp' || event.key === 'ArrowDown') {
      if (go(row + (event.key === 'ArrowDown' ? 1 : -1), col)) event.preventDefault();
    } else if (event.key === 'ArrowLeft' && (start === end || all) && start === 0) {
      if (go(row, col - 1)) event.preventDefault();
    } else if (event.key === 'ArrowRight' && (start === end || all) && end === input.value.length) {
      if (go(row, col + 1)) event.preventDefault();
    } else if (event.key === 'Enter' && !locked) {
      const order = cells.flatMap((line, r) => line.map((cell, c) => ({ r, c, empty: !cell.trim() })));
      const here = row * size.cols + col;
      const empty = [...order.slice(here + 1), ...order.slice(0, here)].find((cell) => cell.empty);
      if (empty) {                                          // the last empty cell filled, Enter checks the answer
        event.preventDefault();
        go(empty.r, empty.c);
      }
    }
  };

  return (
    <div className="qa-field" ref={root}>
      <div className="qa-matrix" role="group" aria-label={`${label} : matrice de ${count(size.rows, 'ligne')} et ${count(size.cols, 'colonne')}`}
        data-state={state} data-shake={shake ? 'true' : undefined}>
        <div className="qa-matrix-cells" style={{ gridTemplateColumns: `repeat(${size.cols}, minmax(0, 6.5rem))` }}>
          {cells.map((line, row) => line.map((cell, col) => (
            <input
              key={`${row}-${col}`}
              ref={row === 0 && col === 0 ? inputRef : undefined}
              id={row === 0 && col === 0 ? id : undefined}
              data-cell={`${row}-${col}`}
              className="qa-input"
              type="text"
              inputMode={part.variables.length > 0 ? 'text' : 'decimal'}
              enterKeyHint={filled ? 'done' : 'next'}
              autoComplete="off"
              autoCorrect="off"
              autoCapitalize="off"
              spellCheck={false}
              aria-label={`Ligne ${row + 1}, colonne ${col + 1}`}
              value={cell}
              readOnly={locked}
              data-state={state}
              onChange={(event) => write(event.target.value, row, col)}
              onPaste={(event) => {
                const text = event.clipboardData.getData('text');
                if (locked || !SEVERAL_CELLS.test(text)) return;       // a text field drops the line breaks of what is pasted
                event.preventDefault();
                write(text, row, col);
              }}
              onFocus={(event) => {
                last.current = { input: event.currentTarget, row, col };
                announceActive(event.currentTarget);
              }}
              onKeyDown={(event) => onKeyDown(event, row, col)}
            />
          )))}
        </div>
        {state && (
          <span className="qa-input-mark" data-state={state} aria-hidden="true">
            <Icon name={state === 'correct' ? 'check' : 'cross'} size={20} strokeWidth={2.25} />
          </span>
        )}
      </div>
      {coarse && active && !locked && (
        <QuickKeys keys={QUICK_CELL} onInsert={(text) => {
          const at = last.current;
          if (at) write(insertAtCaret(at.input, text), at.row, at.col);
        }} />
      )}
      <ReadAs part={part} value={filled ? value : ''} quiet={quietError} />
    </div>
  );
}
