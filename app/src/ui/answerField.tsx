// What the fields of a typed answer share (MathInput.tsx, MatrixInput.tsx): the keys to insert a sign on a touch
// screen, and the « Lu comme » line, computed by the grader itself.

import { useEffect, useState, type RefObject } from 'react';
import type { QPart } from '../content/types';
import { previewSafe } from '../engine/grading';
import { Latex } from './katex';

export interface QuickKey { label: string; insert: string; aria: string }

const MINUS: QuickKey = { label: '−', insert: '-', aria: 'moins' };
const SLASH: QuickKey = { label: '/', insert: '/', aria: 'barre de fraction' };
const ROOT: QuickKey = { label: '√', insert: '√', aria: 'racine carrée' };
const PI: QuickKey = { label: 'π', insert: 'pi', aria: 'pi' };
const OPEN: QuickKey = { label: '(', insert: '(', aria: 'parenthèse ouvrante' };
const CLOSE: QuickKey = { label: ')', insert: ')', aria: 'parenthèse fermante' };
const SEMICOLON: QuickKey = { label: ';', insert: ' ; ', aria: 'point-virgule' };

export const QUICK: readonly QuickKey[] = [MINUS, SLASH, { label: '^', insert: '^', aria: 'puissance' }, ROOT, PI, OPEN, CLOSE];

// Sets and intervals: braces, brackets and the separator are two keyboards away on a phone.
export const QUICK_SET: readonly QuickKey[] = [
  { label: '{', insert: '{', aria: 'accolade ouvrante' },
  { label: '}', insert: '}', aria: 'accolade fermante' },
  { label: '[', insert: '[', aria: 'crochet gauche' },
  { label: ']', insert: ']', aria: 'crochet droit' },
  SEMICOLON,
  { label: '∞', insert: 'inf', aria: 'infini' },
  MINUS, SLASH, ROOT, PI,
  { label: '∪', insert: ' U ', aria: 'union' },
  { label: '\\', insert: ' \\ ', aria: 'privé de' },
];
export const QUICK_VECTOR: readonly QuickKey[] = [OPEN, SEMICOLON, CLOSE, MINUS, SLASH, ROOT, PI];
export const QUICK_LINE: readonly QuickKey[] = [{ label: '=', insert: ' = ', aria: 'égal' }, MINUS, SLASH, ROOT, OPEN, CLOSE];
export const QUICK_CELL: readonly QuickKey[] = [MINUS, SLASH, ROOT, PI, OPEN, CLOSE];

const ACTIVE_EVENT = 'qa-math-input';

export function announceActive(element: HTMLElement): void {
  window.dispatchEvent(new CustomEvent(ACTIVE_EVENT, { detail: element }));
}

/** Whether the last field typed in is inside `root`: one row of quick keys on screen, even with several parts. It stays when
 * the field loses focus: hiding it then would move what the finger is about to tap. */
export function useActiveField(root: RefObject<HTMLElement | null>): boolean {
  const [active, setActive] = useState(false);
  useEffect(() => {
    const onActive = (event: Event) => setActive(root.current?.contains((event as CustomEvent<HTMLElement>).detail) ?? false);
    window.addEventListener(ACTIVE_EVENT, onActive);
    return () => window.removeEventListener(ACTIVE_EVENT, onActive);
  }, [root]);
  return active;
}

/** A command or a formula, sign for sign: a phone turns « -- » into a dash and straightens no quote. What was typed is put back. */
export const typed = (text: string): string => text.replace(/\u2014/g, '--').replace(/[\u2013\u2212]/g, '-').replace(/[\u201c\u201d\u201e]/g, '"').replace(/[\u2018\u2019]/g, '\'').replace(/\u2026/g, '...').replace(/[\u00a0\u202f]/g, ' ');

export function useCoarsePointer(): boolean {
  const [coarse, setCoarse] = useState(() => typeof matchMedia === 'function' && matchMedia('(pointer: coarse)').matches);
  useEffect(() => {
    if (typeof matchMedia !== 'function') return;
    const query = matchMedia('(pointer: coarse)');
    const update = () => setCoarse(query.matches);
    query.addEventListener('change', update);
    return () => query.removeEventListener('change', update);
  }, []);
  return coarse;
}

/** The text of `input` with `text` typed at the caret; puts the caret back after it once React has written the value. */
export function insertAtCaret(input: HTMLInputElement, text: string): string {
  const start = input.selectionStart ?? input.value.length;
  const end = input.selectionEnd ?? input.value.length;
  requestAnimationFrame(() => {
    input.focus({ preventScroll: true });
    input.setSelectionRange(start + text.length, start + text.length);
  });
  return input.value.slice(0, start) + text + input.value.slice(end);
}

export function QuickKeys({ keys, onInsert }: { keys: readonly QuickKey[]; onInsert: (text: string) => void }) {
  return (
    <div className="qa-quickkeys" data-kind={keys.length > 8 ? 'ensemble' : undefined} role="group" aria-label="Insertion rapide">
      {keys.map((key) => (
        <button key={key.label} type="button" aria-label={key.aria}
          onPointerDown={(event) => event.preventDefault()} onClick={() => onInsert(key.insert)}>
          {key.label}
        </button>
      ))}
    </div>
  );
}

/** An answer already typed, shown again: letter for letter, except a matrix, written as one. */
export function TypedAnswer({ part, value }: { part: QPart; value: string }) {
  const preview = part.type === 'matrice' ? previewSafe(part, value) : null;
  return preview?.ok ? <Latex latex={preview.latex} /> : <>{value.trim()}</>;
}

/** « Lu comme » and what the grader reads, or why it cannot read. `quiet`: the reading only, no message. */
export function ReadAs({ part, value, quiet }: { part: QPart; value: string; quiet: boolean }) {
  const preview = value.trim() ? previewSafe(part, value) : null;
  return (
    <div className="qa-lu" aria-live="polite">
      {preview === null ? null
        : preview.ok ? (
          <>
            <span>Lu comme</span>
            <Latex className="qa-lu-math" latex={preview.latex} />
            {preview.note && <span>({preview.note})</span>}
          </>
        ) : quiet ? null : <span>{preview.message}</span>}
    </div>
  );
}
