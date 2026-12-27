// TypeScript port of academy/engine/mathobjects.py, function by function: the answers made of several
// expressions (a vector, a matrix of 3 × 3 at most, the equation of a line) and a limit (a number, plus or
// minus infinity, or none). A reader throws nothing but ParseError; the golden cases compare both sides.

import { EvalError, ParseError } from './errors';
import { Fraction, toFloat, type Num } from './fraction';
import * as mp from './mathparse';
import { RULES } from './rules';
import { pyLen, pyStrip } from './unicode';

export const VECTOR_MAX = 6;
export const MATRIX_MAX = 3;
export const LINE_VARIABLES: readonly string[] = ['x', 'y'];

export const VECTOR_MESSAGE = 'Sépare les coordonnées par un point-virgule, entre parenthèses : (7 ; -9).';
export const VECTOR_BRACES_MESSAGE = 'Un vecteur s\'écrit entre parenthèses, pas entre accolades : (7 ; -9).';
export const VECTOR_MISSING_MESSAGE = 'Il manque une coordonnée : sépare-les par « ; », comme (7 ; -9).';
export const MATRIX_MESSAGE = 'Écris la matrice ligne par ligne : « ; » entre deux nombres, « | » entre deux lignes, comme 7 ; -9 | 8 ; 6.';
export const MATRIX_SHAPE_MESSAGE = 'Toutes les lignes d\'une matrice ont le même nombre de coefficients.';
export const LINE_MESSAGE = 'Écris une équation complète, avec le signe = : y = 7x - 9, par exemple.';
export const LINE_RELATION_MESSAGE = 'L\'équation d\'une droite s\'écrit avec le signe =, pas avec une inégalité.';

const PREFIX_RE = /^[ \u00a0\u202f\u2009]*[A-Za-z]{1,2}[0-9]?'?[ \u00a0\u202f\u2009]*=/;
const LINE_NAME_RE = /^[ \u00a0\u202f\u2009]*\(?[A-Za-z][0-9]?'?\)?[ \u00a0\u202f\u2009]*:/;
const COMMA_SPACE_RE = /,[ \u00a0\u202f\u2009]/;
const LINE_BREAK_RE = /\r\n|\r|\n/g;
const SPACED_NUMBERS_RE = /[0-9][ \u00a0\u202f\u2009]+[+\-\u2212\u2013]?[0-9]/;
const SPACES = ' \u00a0\u202f\u2009';
const EDGE_SPACES_RE = /^[ \u00a0\u202f\u2009]+|[ \u00a0\u202f\u2009]+$/g;

export type Vector = readonly mp.Node[];
export type Matrix = readonly Vector[];

// --- Text helpers ------------------------------------------------------------------------------------------

function checkedText(raw: unknown): string {
  if (typeof raw !== 'string') throw new ParseError('Réponse illisible : du texte est attendu.');
  const text = pyStrip(raw);
  if (pyLen(text) > RULES.MAX_ANSWER_CHARS) {
    throw new ParseError(`Réponse trop longue : ${RULES.MAX_ANSWER_CHARS} caractères au plus.`);
  }
  if (!text) throw new ParseError('Réponse vide.');
  return text;
}

function trim(text: string): string {
  return text.replace(EDGE_SPACES_RE, '');
}

/** The text without the bracket opened by its first character, when its last one closes it. */
function unwrap(text: string): string {
  const [first, last] = [text[0], text[text.length - 1]];
  if (text.length < 2 || !((first === '(' && last === ')') || (first === '[' && last === ']'))) return text;
  let depth = 0;
  for (let index = 0; index < text.length; index += 1) {
    if (text[index] === '(' || text[index] === '[') depth += 1;
    else if (text[index] === ')' || text[index] === ']') {
      depth -= 1;
      if (depth === 0) return index === text.length - 1 ? trim(text.slice(1, -1)) : text;
    }
  }
  return text;
}

/** The pieces of a row: separated by « ; », or by a comma where it cannot be a decimal comma. */
function split(text: string, message: string): string[] {
  if (text.includes(';')) return text.split(';');
  if (COMMA_SPACE_RE.test(text)) return text.split(COMMA_SPACE_RE);
  if (text.split(',').length > 2) throw new ParseError(message);
  return text.split(',');
}

// --- Vectors -------------------------------------------------------------------------------------------------

export function parseVector(raw: unknown, variables: readonly string[] = []): Vector {
  let text = checkedText(raw);
  const prefix = PREFIX_RE.exec(text);
  if (prefix) text = trim(text.slice(prefix[0].length));
  if (text.includes('{') || text.includes('}')) throw new ParseError(VECTOR_BRACES_MESSAGE);
  if (text.includes('|')) throw new ParseError(VECTOR_MESSAGE);
  const pieces = split(unwrap(text), VECTOR_MESSAGE);
  if (pieces.length < 2) {
    if (!SPACED_NUMBERS_RE.test(pieces[0]!)) mp.parseExpression(pieces[0] || raw, variables);
    throw new ParseError(VECTOR_MESSAGE);
  }
  if (pieces.length > VECTOR_MAX) throw new ParseError(`${VECTOR_MAX} coordonnées au plus.`);
  if (pieces.some((piece) => !trim(piece))) throw new ParseError(VECTOR_MISSING_MESSAGE);
  return pieces.map((piece) => mp.parseExpression(piece, variables));
}

export function vectorToLatex(vector: Vector): string {
  return '\\left(' + vector.map((node) => mp.toLatex(node)).join(' ; ') + '\\right)';
}

const ZERO: mp.Node = { kind: 'num', value: Fraction.int(0), decimal: false };

export function isZeroVector(vector: Vector, variables: readonly string[], seed: string): boolean {
  return vector.every((node) => mp.equivalent(node, ZERO, variables, seed));
}

/** Same direction: neither vector is zero, and every 2 × 2 determinant of their components is zero. */
export function collinear(a: Vector, b: Vector, variables: readonly string[], seed: string): boolean {
  if (a.length !== b.length || isZeroVector(a, variables, seed) || isZeroVector(b, variables, seed)) return false;
  const product = (x: mp.Node, y: mp.Node): mp.Node => ({ kind: 'mul', a: x, b: y });
  for (let i = 0; i < a.length; i += 1) {
    for (let j = i + 1; j < a.length; j += 1) {
      if (!mp.equivalent(product(a[i]!, b[j]!), product(a[j]!, b[i]!), variables, seed)) return false;
    }
  }
  return true;
}

// --- Matrices ------------------------------------------------------------------------------------------------

/** The rows of '[[1, 2], [3, 4]]' or '((1 ; 2) ; (3 ; 4))'; null when the text is not written that way. */
function nestedRows(text: string): string[] | null {
  const inner = unwrap(text);
  if (inner === text || !(inner[0] === '[' || inner[0] === '(')) return null;
  const rows: string[] = [];
  let depth = 0;
  let start = 0;
  for (let index = 0; index < inner.length; index += 1) {
    const char = inner[index]!;
    if (char === '(' || char === '[') {
      if (depth === 0) start = index + 1;
      depth += 1;
    } else if (char === ')' || char === ']') {
      depth -= 1;
      if (depth === 0) rows.push(inner.slice(start, index));
      if (depth < 0) return null;
    } else if (depth === 0 && !(',;' + SPACES).includes(char)) return null;
  }
  return depth === 0 ? rows : null;
}

/** The cells of a matrix as typed: rows separated by « | » or by a line break, or written between brackets. */
export function splitMatrix(raw: unknown): string[][] {
  let text = checkedText(raw).replace(LINE_BREAK_RE, '|');
  const prefix = PREFIX_RE.exec(text);
  if (prefix) text = trim(text.slice(prefix[0].length));
  if (text.includes('{') || text.includes('}')) throw new ParseError(MATRIX_MESSAGE);
  let rows: string[];
  if (text.includes('|')) {
    rows = unwrap(text).split('|');
    if (rows.length > 2 && !trim(rows[0]!) && !trim(rows[rows.length - 1]!)) rows = rows.slice(1, -1);
  } else rows = nestedRows(text) ?? [unwrap(text)];
  return rows.map((row) => split(unwrap(trim(row)), MATRIX_MESSAGE).map(trim));
}

export function parseMatrix(raw: unknown, variables: readonly string[] = []): Matrix {
  const cells = splitMatrix(raw);
  if (cells.some((row) => row.length === 1 && SPACED_NUMBERS_RE.test(row[0]!))) throw new ParseError(MATRIX_MESSAGE);
  cells.forEach((row, i) => row.forEach((cell, j) => {
    if (!cell) throw new ParseError(`Il manque un coefficient : ligne ${i + 1}, colonne ${j + 1}.`);
  }));
  const [height, width] = [cells.length, cells[0]!.length];
  if (cells.some((row) => row.length !== width)) throw new ParseError(MATRIX_SHAPE_MESSAGE);
  if (height > MATRIX_MAX || width > MATRIX_MAX) {
    throw new ParseError(height === 1 ? MATRIX_MESSAGE : `${MATRIX_MAX} lignes et ${MATRIX_MAX} colonnes au plus.`);
  }
  if (height === 1 && width === 1) {
    mp.parseExpression(cells[0]![0]!, variables);
    throw new ParseError(MATRIX_MESSAGE);
  }
  return cells.map((row) => row.map((cell) => mp.parseExpression(cell, variables)));
}

export function matrixToLatex(matrix: Matrix): string {
  const rows = matrix.map((row) => row.map((node) => mp.toLatex(node)).join(' & ')).join(' \\\\ ');
  return `\\begin{pmatrix} ${rows} \\end{pmatrix}`;
}

// --- Lines ----------------------------------------------------------------------------------------------------

/** An equation as typed, and its coefficients (the letters in order, then the constant); null when it is no line. */
export interface Line { readonly lhs: mp.Node; readonly rhs: mp.Node; readonly coefficients: readonly Num[] | null }

const AFFINE_POINTS: readonly number[] = [2, -3, 5, -7, 11, -13];

function plus(a: Num, b: Num): Num {
  return a instanceof Fraction && b instanceof Fraction ? a.add(b) : toFloat(a) + toFloat(b);
}

function minus(a: Num, b: Num): Num {
  return a instanceof Fraction && b instanceof Fraction ? a.sub(b) : toFloat(a) - toFloat(b);
}

function times(a: Num, b: number): Num {
  return a instanceof Fraction ? a.mul(Fraction.int(b)) : a * b;
}

function lineCoefficients(difference: mp.Node, names: readonly string[]): Num[] | null {
  const exact = mp.isExact(difference);
  const at = (point: readonly number[]): Num => mp.evaluate(difference,
    new Map<string, Num>(names.map((name, i) => [name, Fraction.int(point[i]!)])), exact);
  let constant: Num;
  let slopes: Num[];
  try {
    constant = at(names.map(() => 0));
    slopes = names.map((_, i) => minus(at(names.map((__, k) => (k === i ? 1 : 0))), constant));
    for (let shift = 0; shift < 4; shift += 1) {
      const point = names.map((_, i) => AFFINE_POINTS[(shift + i) % AFFINE_POINTS.length]!);
      let expected = constant;
      slopes.forEach((slope, i) => { expected = plus(expected, times(slope, point[i]!)); });
      if (!mp.sameNumber(at(point), expected, exact)) return null;
    }
  } catch (error) {
    if (error instanceof EvalError) return null;
    throw error;
  }
  const zero: Num = exact ? Fraction.int(0) : 0;
  if (slopes.every((slope) => mp.sameNumber(slope, zero, exact))) return null;
  return [...slopes, constant];
}

export function parseLine(raw: unknown, variables: readonly string[] = LINE_VARIABLES): Line {
  let text = checkedText(raw);
  const name = LINE_NAME_RE.exec(text);
  if (name) text = text.slice(name[0].length);
  if (/[<>\u2264\u2265]/.test(text)) throw new ParseError(LINE_RELATION_MESSAGE);
  if (!text.includes('=')) {
    mp.parseExpression(text, variables);
    throw new ParseError(LINE_MESSAGE);
  }
  const [lhs, op, rhs] = mp.parseRelation(text, variables);
  if (op !== '=') throw new ParseError(LINE_RELATION_MESSAGE);
  return { lhs, rhs, coefficients: lineCoefficients({ kind: 'sub', a: lhs, b: rhs }, variables) };
}

export function lineToLatex(line: Line): string {
  return `${mp.toLatex(line.lhs)} = ${mp.toLatex(line.rhs)}`;
}

/** The same line: the coefficients of one are those of the other multiplied by one number. */
export function linesEqual(a: Line, b: Line): boolean {
  const [left, right] = [a.coefficients, b.coefficients];
  if (left === null || right === null || left.length !== right.length) return false;
  if ([...left, ...right].every((value) => value instanceof Fraction)) {
    const [x, y] = [left as readonly Fraction[], right as readonly Fraction[]];
    return x.every((_, i) => x.every((__, j) => j <= i || x[i]!.mul(y[j]!).equals(x[j]!.mul(y[i]!))));
  }
  const [first, second] = [left.map(toFloat), right.map(toFloat)];
  let pivot = 0;
  for (let i = 1; i < first.length - 1; i += 1) if (Math.abs(first[i]!) > Math.abs(first[pivot]!)) pivot = i;
  if (Math.abs(second[pivot]!) <= mp.ABS_TOL) return false;
  return first.every((x, i) => mp.sameNumber(x / first[pivot]!, second[i]! / second[pivot]!, false));
}

/** 'y = mx + p' or 'x = k', the right side developed and reduced; the two sides may be exchanged. */
export function isReducedLine(line: Line): boolean {
  for (const [left, right] of [[line.lhs, line.rhs], [line.rhs, line.lhs]] as const) {
    const letters = mp.freeVariables(right);
    if (left.kind === 'var' && !letters.has(left.name) && mp.checkForm(right, 'reduite')) return left.name === 'y' || letters.size === 0;
  }
  return false;
}

// --- Limits ----------------------------------------------------------------------------------------------------

export type LimitWord = '+inf' | '-inf' | 'aucune';
export type Limit = LimitWord | mp.Node;
const LIMIT_LATEX: Readonly<Record<LimitWord, string>> = {
  '+inf': '+\\infty', '-inf': '-\\infty', aucune: '\\text{pas de limite}',
};
const INFINITY_RE = /^(\+|plus|-|\u2212|\u2013|moins)?(?:l['\u2019])?(?:\u221e|inf|infini|infinity|oo)$/;
const NO_LIMIT_WORDS: readonly string[] = ['aucune', 'aucunelimite', 'pasdelimite', 'iln\'yapasdelimite', 'n\'existepas',
  'lalimiten\'existepas', 'n\'apasdelimite', 'n\'admetpasdelimite'];

export function parseLimit(raw: unknown, variables: readonly string[] = []): Limit {
  const text = checkedText(raw);
  const word = text.replace(/[ \u00a0\u202f\u2009]/g, '').toLowerCase().replace(/\u2019/g, '\'');
  const found = INFINITY_RE.exec(word);
  if (found) return ['-', '\u2212', '\u2013', 'moins'].includes(found[1] ?? '') ? '-inf' : '+inf';
  if (NO_LIMIT_WORDS.includes(word)) return 'aucune';
  return mp.parseExpression(raw, variables);
}

export function limitToLatex(limit: Limit): string {
  return typeof limit === 'string' ? LIMIT_LATEX[limit] : mp.toLatex(limit);
}
