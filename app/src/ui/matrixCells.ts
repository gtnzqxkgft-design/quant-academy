// The cells of a matrix typed in a grid, and the text the grader reads ('1 ; 2 | 3 ; 4').

import { ParseError, splitMatrix } from '../engine/grading';

export type Cells = readonly (readonly string[])[];
export interface Size { readonly rows: number; readonly cols: number }

/** The size of the grid: that of the key. Null when the key is no matrix (the answer is then typed as a text). */
export function sizeOf(key: string | null): Size | null {
  try {
    const cells = splitMatrix(key ?? '');
    return cells.every((row) => row.length === cells[0]!.length) ? { rows: cells.length, cols: cells[0]!.length } : null;
  } catch (error) {
    if (error instanceof ParseError) return null;
    throw error;
  }
}

/** The text of the answer; '' while every cell is empty. A decimal comma becomes a point: between cells, a comma could be read
 * as a separator. */
export function compose(cells: Cells): string {
  if (cells.every((row) => row.every((cell) => !cell.trim()))) return '';
  return cells.map((row) => row.map((cell) => cell.trim().replace(/,/g, '.')).join(' ; ')).join(' | ');
}

function shaped(cells: string[][], size: Size): string[][] | null {
  return cells.length === size.rows && cells.every((row) => row.length === size.cols)
    ? cells.map((row) => row.map((cell) => cell.replace(/([0-9])\.([0-9])/g, '$1,$2'))) : null;
}

/** The cells of a text already typed; null when it is no matrix of this size. */
export function cellsOf(value: string, size: Size): Cells | null {
  if (!value.trim()) return Array.from({ length: size.rows }, () => Array.from({ length: size.cols }, () => ''));
  const own = shaped(value.split('|').map((row) => row.split(';').map((cell) => cell.trim())), size);
  if (own !== null) return own;
  try {
    return shaped(splitMatrix(value), size);
  } catch (error) {
    if (error instanceof ParseError) return null;
    throw error;
  }
}

/** A text that fills several cells. */
export const SEVERAL_CELLS = /[;|\t\n\r]|\][ ,]*\[/;

/** What a cell receives: one number, or several separated by « ; », « | », a tab or a line break, that go to the next cells.
 * Returns the cells and the place where the last piece went. */
export function pour(cells: Cells, text: string, row: number, col: number): { cells: Cells; row: number; col: number } {
  const size = { rows: cells.length, cols: cells[0]!.length };
  if (!SEVERAL_CELLS.test(text)) return { cells: cells.map((line, r) => line.map((cell, c) => (r === row && c === col ? text : cell))), row, col };
  const whole = /[|\n\r[]/.test(text) || (size.rows === 1 && /;/.test(text)) ? cellsOf(text.replace(/\t/g, ' ; ').trim(), size) : null;
  if (whole !== null && whole.every((line) => line.every((cell) => cell !== ''))) {
    return { cells: whole, row: size.rows - 1, col: size.cols - 1 };
  }
  const next = cells.map((line) => [...line]);
  let [r, c] = [row, col];
  let first = true;
  for (const piece of text.split(/(;|\||\t|\r\n|\r|\n)/)) {
    if (/^(?:;|\t)$/.test(piece)) {
      c += 1;
      if (c >= size.cols) [r, c] = [r + 1, 0];
    } else if (/^(?:\||\r\n|\r|\n)$/.test(piece)) [r, c] = [r + 1, 0];
    else if (r < size.rows && (piece.trim() || first)) next[r]![c] = piece.trim();
    first = false;
  }
  return r < size.rows ? { cells: next, row: r, col: c } : { cells: next, row: size.rows - 1, col: size.cols - 1 };
}
