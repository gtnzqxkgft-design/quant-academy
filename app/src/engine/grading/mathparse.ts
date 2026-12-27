// TypeScript port of academy/engine/mathparse.py (SPEC §4.1): normalisation, tokenizer,
// recursive-descent parser, exact (BigInt fractions, same size budget) and float evaluation, seeded
// equivalence with CPython's Mersenne Twister, forms, solution sets and the LaTeX of « Lu comme ».
// Every message, rule and limit is the Python one; the parity tests (app/tests/grading.parity.test.ts)
// compare this file with the Python engine on every question of the curriculum.

import { EvalError, ParseError, PyOverflowError, PyValueError, PyZeroDivisionError } from './errors';
import {
  Fraction, type Num, bitLength, cmpNum, eqNum, floatToFraction, formatG, gcd, isFrac, isInf, isclose,
  toFloat,
} from './fraction';
import { crExp, crLog, crPow } from './crmath';
import { type PyRandom, seededRng } from './pyrandom';
import { RULES } from './rules';
import { codePoints, pyIsPrintable, pyIsSpace, pyLen, pyLstripChars, pyRstrip, pyStrip } from './unicode';

export { EvalError, ParseError } from './errors';

export const MAX_DEPTH = 32;
export const MAX_NODES = 400;
export const EXACT_EXPONENT_MAX = 64;
export const EXACT_NUMERATORS: readonly number[] = Array.from({ length: 18 }, (_, k) => k + 2);   // range(2, 20)
export const EXACT_DENOMINATORS: readonly number[] = [1, 2, 3, 5, 7];
export const FLOAT_RANGE: readonly [number, number] = [0.5, 3.0];
export const REL_TOL = 1e-9;
export const ABS_TOL = 1e-12;
export const FUNCS: readonly string[] = ['sqrt', 'racine', 'ln', 'log', 'exp', 'abs'];

export const SET_COMMA_MESSAGE = 'Dans un ensemble, sépare les éléments par « ; » : {7 ; 9}. Un nombre décimal tout seul '
  + 's\'écrit avec un point : {7.5}.';
// Answers written the natural way: they are not read, the message says how to write them.
export const INEQUALITY_MESSAGE = 'Écris l\'intervalle des solutions, pas l\'inégalité : x > 7 s\'écrit ]7 ; +inf[, et 1 <= x < 2 '
  + 's\'écrit [1 ; 2[.';
export const SET_WORDS_MESSAGE = 'Écris les valeurs entre accolades : {7 ; 9}. Pour réunir deux intervalles, écris U entre eux.';
export const LABELS_MESSAGE = 'Écris seulement les numéros, séparés par une virgule ou un point-virgule : 7 ; 9.';
export const LABELS_GLUED_MESSAGE = 'Sépare les numéros par un point-virgule : 7 ; 9.';
export const LEFT_SIDE_MESSAGE = 'Pas d\'égalité ici : donne seulement ce qui suit le signe =.';
export const TEN_POWER_MESSAGE = 'Donne un nombre, pas un calcul : écris-le sans puissance de 10 (exemple : 0,05 pour 5 fois 10 '
  + 'puissance -2).';
export const FRACTION_MESSAGE = 'Donne un nombre, pas un calcul ni une fraction : écris sa valeur décimale (exemple : -12,5).';
const INEQUALITY_RE = /[<>\u2264\u2265]/;
const SET_WORDS_RE = /(?:^|[^A-Za-z])(?:ou|et)(?:[^A-Za-z]|$)/;
const LEFT_SIDE_RE = /^[ \u00a0\u202f\u2009]*[A-Za-z][ \u00a0\u202f\u2009]*(?:\([^()=]*\))?[ \u00a0\u202f\u2009]*=/;
const TEN_POWER_RE = new RegExp('^[+\\-\u2212\u2013]?[0-9][0-9., \u00a0\u202f\u2009]*(?:[*\u00d7\u00b7x][ \u00a0\u202f\u2009]*10[ \u00a0\u202f\u2009]*'
  + '(?:\\^|\\*\\*)|[eE])[ \u00a0\u202f\u2009]*\\(?[+\\-\u2212\u2013]?[0-9]+\\)?$');

// --- AST -------------------------------------------------------------------------------------------

export type BinaryKind = 'add' | 'sub' | 'mul' | 'div' | 'pow';

/** The Python tuples: ('num', Fraction, is_decimal), ('var', name), ('const', 'pi'|'e'), ('neg', a),
 * (op, a, b), ('call', func, a). */
export type Node =
  | { readonly kind: 'num'; readonly value: Fraction; readonly decimal: boolean }
  | { readonly kind: 'var'; readonly name: string }
  | { readonly kind: 'const'; readonly name: string }
  | { readonly kind: 'neg'; readonly a: Node }
  | { readonly kind: BinaryKind; readonly a: Node; readonly b: Node }
  | { readonly kind: 'call'; readonly func: string; readonly a: Node };

const BINARY: ReadonlySet<string> = new Set(['add', 'sub', 'mul', 'div', 'pow']);

function isBinary(node: Node): node is { readonly kind: BinaryKind; readonly a: Node; readonly b: Node } {
  return BINARY.has(node.kind);
}

function binary(kind: BinaryKind, a: Node, b: Node): Node {
  return { kind, a, b };
}

/** Children in the push order of the Python stacks ([1] then [2]). */
function children(node: Node): Node[] {
  if (isBinary(node)) return [node.a, node.b];
  if (node.kind === 'neg' || node.kind === 'call') return [node.a];
  return [];
}

export interface Interval {
  readonly lo: Num;
  readonly hi: Num;
  readonly lo_closed: boolean;
  readonly hi_closed: boolean;
  readonly lo_tex: string | null;      // display only
  readonly hi_tex: string | null;
}

export interface SolutionSet {
  readonly intervals: readonly Interval[];
}

function interval(lo: Num, hi: Num, loClosed: boolean, hiClosed: boolean,
  loTex: string | null = null, hiTex: string | null = null): Interval {
  return { lo, hi, lo_closed: loClosed, hi_closed: hiClosed, lo_tex: loTex, hi_tex: hiTex };
}

// --- 1. Normalisation ------------------------------------------------------------------------------

const REPLACEMENTS: readonly (readonly [string, string])[] = [
  ['−', '-'],      // minus sign
  ['–', '-'],      // en dash
  ['×', '*'],      // multiplication sign
  ['·', '*'],      // middle dot
  ['⋅', '*'],      // dot operator
  ['÷', '/'],      // division sign
  ['²', '^2'],     // superscript two
  ['³', '^3'],     // superscript three
  [' ', ' '],      // no-break space
  [' ', ' '],      // narrow no-break space
  [' ', ' '],      // thin space
  ['∞', 'inf'],    // infinity
  ['∪', 'U'],      // union
  ['ℝ', 'R'],      // double-struck capital R
  ['∅', 'vide'],   // empty set
  ['**', '^'],
];
export const SQRT_SIGN = '√';
const ALLOWED: ReadonlySet<string> = new Set(
  ('0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ+-*/^()[]{};,.=<>! %' + SQRT_SIGN).split(''));
const CHAR_HINTS: Readonly<Record<string, string>> = {
  '|': ' : écris abs(…) pour une valeur absolue',
  '≤': ' : écris <=',
  '≥': ' : écris >=',
  '≠': ' : écris !=',
  '⁄': ' : écris /',
  '∕': ' : écris /',
  '€': ' : tape la valeur seule, sans l\'unité',
};

function replaceAll(text: string, old: string, replacement: string): string {
  return text.split(old).join(replacement);
}

/** Apply step 1; raise ParseError on a forbidden character or an over-long input. */
export function normalize(raw: unknown): string {
  if (typeof raw !== 'string') throw new ParseError('Réponse illisible : du texte est attendu.');
  let text = pyStrip(raw);
  if (pyLen(text) > RULES.MAX_ANSWER_CHARS) {
    throw new ParseError(`Réponse trop longue : ${RULES.MAX_ANSWER_CHARS} caractères au plus.`);
  }
  for (const [old, replacement] of REPLACEMENTS) text = replaceAll(text, old, replacement);
  text = pyStrip(text);
  for (const char of text) {
    if (!ALLOWED.has(char)) {
      const cp = char.codePointAt(0)!;
      const shown = pyIsPrintable(cp) && !pyIsSpace(cp)
        ? char : `U+${cp.toString(16).toUpperCase().padStart(4, '0')}`;
      throw new ParseError(`Caractère non autorisé : « ${shown} »${CHAR_HINTS[char] ?? ''}.`);
    }
  }
  return text;
}

// --- 2. Tokens -------------------------------------------------------------------------------------

export interface Tok {
  readonly kind: 'num' | 'name' | 'op' | 'kw' | 'end';
  readonly text: string;
  readonly space_before: boolean;
  readonly value: Fraction | null;
  readonly is_decimal: boolean;
}

function tok(kind: Tok['kind'], text: string, spaceBefore: boolean, value: Fraction | null = null,
  isDecimal = false): Tok {
  return { kind, text, space_before: spaceBefore, value, is_decimal: isDecimal };
}

const NUM_RE = /[0-9]+(?:[.,][0-9]+)?/y;
const NAME_RE = /[A-Za-z]+/y;
const SET_KEYWORDS: Readonly<Record<string, string>> = { U: 'U', u: 'U', R: 'R', vide: 'vide', inf: 'inf' };
const RELATIONS: readonly string[] = ['=', '!=', '<', '<=', '>', '>='];

/** Fraction(literal.replace(',', '.')) of a token '12', '1,5', '0.25'. */
function decimalLiteral(literal: string): Fraction {
  const [whole, decimals = ''] = literal.replace(',', '.').split('.');
  return Fraction.of(BigInt(whole! + decimals), 10n ** BigInt(decimals.length));
}

function isAsciiDigit(char: string): boolean {
  return char >= '0' && char <= '9' && char.length === 1;
}

function isAlpha(char: string): boolean {
  // After normalize only ASCII letters can reach the tokenizer (√ is a symbol).
  return /^[A-Za-z]$/.test(char);
}

export function tokenize(text: string, setMode = false): Tok[] {
  const tokens: Tok[] = [];
  let i = 0;
  const n = text.length;
  let space = false;
  while (i < n) {
    const char = text.charAt(i);
    if (char === ' ') {
      space = true;
      i += 1;
      continue;
    }
    if (isAsciiDigit(char)) {
      NUM_RE.lastIndex = i;
      const match = NUM_RE.exec(text)!;
      const literal = match[0];
      tokens.push(tok('num', literal, space, decimalLiteral(literal), literal.includes('.') || literal.includes(',')));
      i = NUM_RE.lastIndex;
    } else if (isAlpha(char)) {
      NAME_RE.lastIndex = i;
      const match = NAME_RE.exec(text)!;
      const word = match[0];
      if (setMode && Object.prototype.hasOwnProperty.call(SET_KEYWORDS, word)) {
        tokens.push(tok('kw', SET_KEYWORDS[word]!, space));
      } else {
        tokens.push(tok('name', word, space));
      }
      i = NAME_RE.lastIndex;
    } else if ('<>!='.includes(char)) {
      if (i + 1 < n && text.charAt(i + 1) === '=' && char !== '=') {
        tokens.push(tok('op', char + '=', space));
        i += 2;
      } else {
        tokens.push(tok('op', char, space));
        i += 1;
      }
    } else {
      // one code point (√ is in the BMP; nothing else reaches here after normalize)
      const cp = text.codePointAt(i)!;
      const width = cp > 0xffff ? 2 : 1;
      tokens.push(tok('op', text.slice(i, i + width), space));
      i += width;
    }
    space = false;
  }
  tokens.push(tok('end', '', space));
  return tokens;
}

// --- 3. Parser ---------------------------------------------------------------------------------------

const UNSUPPORTED_FUNCS: readonly string[] = ['sin', 'cos', 'tan', 'arcsin', 'arccos', 'arctan', 'sinh', 'cosh', 'tanh'];

/** Python's `text in chars` for a str (substring test, '' is in every string). */
function inStr(text: string, chars: string): boolean {
  return chars.includes(text);
}

class Parser {
  readonly tokens: Tok[];
  i = 0;
  readonly variables: ReadonlySet<string>;
  readonly setMode: boolean;
  depth = 0;

  constructor(tokens: Tok[], variables: readonly string[] = [], setMode = false) {
    this.tokens = tokens;
    this.variables = new Set(variables);
    this.setMode = setMode;
  }

  peek(offset = 0): Tok {
    return this.tokens[Math.min(this.i + offset, this.tokens.length - 1)]!;
  }

  take(): Tok {
    const token = this.tokens[this.i]!;
    if (token.kind !== 'end') this.i += 1;
    return token;
  }

  isOp(token: Tok, ...texts: string[]): boolean {
    return token.kind === 'op' && texts.includes(token.text);
  }

  enter(): void {
    this.depth += 1;
    if (this.depth > MAX_DEPTH) throw new ParseError(`Expression trop imbriquée : ${MAX_DEPTH} niveaux au plus.`);
  }

  leave(): void {
    this.depth -= 1;
  }

  expectClose(): void {
    const token = this.take();
    if (!this.isOp(token, ')')) {
      if (token.kind === 'end') throw new ParseError('Parenthèse fermante manquante.');
      throw this.unexpected(token);
    }
  }

  startsAtom(token: Tok): boolean {
    return token.kind === 'num' || token.kind === 'name' || this.isOp(token, '(', SQRT_SIGN);
  }

  expr(): Node {
    let node = this.term();
    while (this.isOp(this.peek(), '+', '-')) {
      const op = this.take().text;
      node = binary(op === '+' ? 'add' : 'sub', node, this.term());
    }
    return node;
  }

  term(): Node {
    let node = this.unary();
    for (;;) {
      const token = this.peek();
      if (this.isOp(token, '*', '/')) {
        this.take();
        node = binary(token.text === '*' ? 'mul' : 'div', node, this.unary());
      } else if (this.startsAtom(token)) {
        if (token.kind === 'num') {
          const previous = this.tokens[this.i - 1]!;
          if (this.setMode) {
            if (previous.kind === 'num' && token.space_before && token.text.length === 3) {
              throw new ParseError('Sépare les valeurs par « ; », et écris un grand nombre seul sans '
                + 'espace : {7 ; 9} ou {2000}.');
            }
            throw new ParseError('Dans un ensemble, sépare les bornes et les valeurs par « ; » : [7 ; 9] ou {7 ; 9}.');
          }
          if (previous.kind === 'num' && token.space_before) {
            throw new ParseError('Écris les nombres sans espace : 1000, pas 1 000.');
          }
          throw new ParseError('Un nombre ne peut pas suivre un facteur sans opérateur : '
            + 'écris 2x pour un produit, x^2 pour une puissance.');
        }
        node = binary('mul', node, this.power());
      } else {
        return node;
      }
    }
  }

  unary(): Node {
    const token = this.peek();
    if (this.isOp(token, '+', '-')) {
      this.take();
      this.enter();
      const operand = this.unary();
      this.leave();
      return token.text === '-' ? { kind: 'neg', a: operand } : operand;
    }
    return this.power();
  }

  power(): Node {
    const word = this.peek().kind === 'name';
    const base = this.atom();
    if (this.isOp(this.peek(), '^')) {
      this.take();
      this.enter();
      const exponent = this.unary();
      this.leave();
      if (word && base.kind === 'mul') {                  // 'ab^2' is a times b^2, 'xe^x' is x times e^x
        return binary('mul', base.a, binary('pow', base.b, exponent));
      }
      return binary('pow', base, exponent);
    }
    return base;
  }

  atom(): Node {
    const token = this.take();
    if (token.kind === 'num') return { kind: 'num', value: token.value!, decimal: token.is_decimal };
    if (token.kind === 'name') return this.name(token);
    if (this.isOp(token, '(')) {
      this.enter();
      if (this.isOp(this.peek(), ')')) throw new ParseError('Parenthèses vides.');
      const node = this.expr();
      this.expectClose();
      this.leave();
      return node;
    }
    if (this.isOp(token, SQRT_SIGN)) {
      this.enter();
      const operand = this.atom();
      this.leave();
      return { kind: 'call', func: 'sqrt', a: operand };
    }
    throw this.unexpected(token);
  }

  call(word: string): Node {
    if (word === 'log' && this.peek().text === '10' && !this.peek().space_before && this.isOp(this.peek(1), '(')) {
      this.take();                                        // 'log10(x)'
    }
    if (!this.isOp(this.peek(), '(')) throw new ParseError(`Écris ${word}(…) avec des parenthèses.`);
    this.take();
    this.enter();
    if (this.isOp(this.peek(), ')')) throw new ParseError(`Écris ce que contient ${word}(…).`);
    const argument = this.expr();
    this.expectClose();
    this.leave();
    return { kind: 'call', func: word === 'racine' ? 'sqrt' : word, a: argument };
  }

  name(token: Tok): Node {
    const word = token.text;
    if (FUNCS.includes(word)) return this.call(word);
    if (word === 'pi') return { kind: 'const', name: 'pi' };
    if (['Ln', 'LN'].includes(word)) throw new ParseError('Écris ln(…), en minuscules, pour le logarithme népérien.');
    if (['lg', 'Log', 'LOG'].includes(word)) {
      throw new ParseError('En minuscules : écris log(…) pour le logarithme décimal, ln(…) pour le logarithme népérien.');
    }
    if (UNSUPPORTED_FUNCS.includes(word)) throw new ParseError(`La fonction ${word} n'est pas prise en charge ici.`);
    if (['inf', 'U', 'R', 'vide'].includes(word)) {
      throw new ParseError(`« ${word} » ne s'écrit que dans un ensemble ou un intervalle.`);
    }
    const glued = this.gluedFunction(word);
    const factors: Node[] = [];
    for (const letter of word.slice(0, word.length - glued.length)) {
      if (this.variables.has(letter)) factors.push({ kind: 'var', name: letter });
      else if (letter === 'e') factors.push({ kind: 'const', name: 'e' });
      else throw new ParseError(this.unknownNameMessage(word, letter));
    }
    if (glued) factors.push(this.call(glued));
    let node = factors[0]!;
    for (const factor of factors.slice(1)) node = binary('mul', node, factor);
    return node;
  }

  /** 'ln' in 'xln(x)': the function that ends a word, when letters of the question come before it. */
  gluedFunction(word: string): string {
    if (!this.isOp(this.peek(), '(')) return '';
    const known = (letters: string) => [...letters].every((letter) => letter === 'e' || this.variables.has(letter));
    return FUNCS.find((func) => word.endsWith(func) && known(word.slice(0, word.length - func.length))) ?? '';
  }

  unknownNameMessage(word: string, letter: string): string {
    for (const prefix of FUNCS) {
      if (word.startsWith(prefix) && word !== prefix) return `Écris ${prefix}(…) avec des parenthèses.`;
    }
    for (const prefix of UNSUPPORTED_FUNCS) {
      if (word.startsWith(prefix)) return `La fonction ${prefix} n'est pas prise en charge ici.`;
    }
    if (word.startsWith('pi') && word.length > 2) return `Sépare pi du facteur suivant : écris pi*${word.slice(2)}.`;
    if (this.variables.size > 0) {
      const allowed = [...this.variables].sort(pyStrCompare).join(', ');
      return `« ${word} » n'est pas lisible : « ${letter} » n'est pas une variable de la `
        + `question (variables : ${allowed}).`;
    }
    return `« ${word} » n'est pas lisible : la réponse attendue ne contient pas de lettre.`;
  }

  unexpected(token: Tok): ParseError {
    const text = token.text;
    if (token.kind === 'end') return new ParseError('Expression incomplète.');
    if (token.kind === 'kw') return new ParseError(`« ${text} » est mal placé dans cet ensemble.`);
    if (RELATIONS.includes(text) || text === '!') {
      if (text === '!') return new ParseError('Le point d\'exclamation n\'est pas accepté.');
      return new ParseError('Donne une expression, pas une égalité ni une inégalité.');
    }
    if (text === ')') return new ParseError('Parenthèse fermante en trop.');
    if (inStr(text, '[]{}')) return new ParseError('Dans un calcul, utilise des parenthèses ( ).');
    if (text === ';') return new ParseError('Le point-virgule ne sert qu\'à séparer les éléments d\'un ensemble.');
    if (inStr(text, ',.')) return new ParseError('Virgule ou point mal placé : écris un décimal sans espace, comme 1,5.');
    if (text === '%') return new ParseError('Le signe % n\'est pas accepté dans un calcul : écris /100.');
    if (inStr(text, '+-*/^')) return new ParseError(`Opérateur « ${text} » mal placé.`);
    return new ParseError(`« ${text} » est mal placé.`);
  }
}

/** Python's default str ordering (code points). */
export function pyStrCompare(a: string, b: string): number {
  const left = codePoints(a);
  const right = codePoints(b);
  const n = Math.min(left.length, right.length);
  for (let k = 0; k < n; k++) {
    if (left[k]! !== right[k]!) return left[k]! < right[k]! ? -1 : 1;
  }
  return left.length - right.length;
}

function countNodes(node: Node): number {
  let count = 0;
  const stack: Node[] = [node];
  while (stack.length > 0) {
    const current = stack.pop()!;
    count += 1;
    if (count > MAX_NODES) break;
    stack.push(...children(current));
  }
  return count;
}

function checkSize(node: Node): void {
  if (countNodes(node) > MAX_NODES) throw new ParseError(`Expression trop longue : ${MAX_NODES} éléments au plus.`);
}

function parseTokens(text: string, variables: readonly string[]): [Parser, Node] {
  if (!text) throw new ParseError('Réponse vide.');
  const parser = new Parser(tokenize(text), variables);
  const node = parser.expr();
  return [parser, node];
}

/** Parse an expression into an AST with the grammar above. */
export function parseExpression(raw: unknown, variables: readonly string[] = []): Node {
  if (typeof raw === 'string' && LEFT_SIDE_RE.test(raw)) throw new ParseError(LEFT_SIDE_MESSAGE);
  const [parser, node] = parseTokens(normalize(raw), variables);
  const token = parser.peek();
  if (token.kind !== 'end') throw parser.unexpected(token);
  checkSize(node);
  return node;
}

/** Parse 'lhs OP rhs' with OP in = != < <= > >= (verif only in Python; ported for completeness). */
export function parseRelation(raw: unknown, variables: readonly string[] = []): [Node, string, Node] {
  const [parser, lhs] = parseTokens(normalize(raw), variables);
  const token = parser.take();
  if (!(token.kind === 'op' && RELATIONS.includes(token.text))) {
    if (token.kind === 'end') {
      throw new ParseError('Relation attendue : g = d, g != d, g < d, g <= d, g > d ou g >= d.');
    }
    throw parser.unexpected(token);
  }
  const rhs = parser.expr();
  const end = parser.peek();
  if (end.kind !== 'end') {
    if (end.kind === 'op' && RELATIONS.includes(end.text)) throw new ParseError('Une seule relation est acceptée.');
    throw parser.unexpected(end);
  }
  checkSize(lhs);
  checkSize(rhs);
  return [lhs, token.text, rhs];
}

// --- Numbers and fractions ------------------------------------------------------------------------------

const NUMBER_RE = /^([+-]?) ?([0-9]{1,3}(?: [0-9]{3})+|[0-9]+)(?:[.,]([0-9]+))?$/;
const SPACED_NUMBER_RE = /^[+-]? ?[0-9][0-9 ]*(?:[.,][0-9]+)?$/;
const FRACTION_RE = /^([+-]?) *([0-9]+)(?: *\/ *([+-]?) *([0-9]+))?$/;

// What follows a number: a word or a unit ('4 s', '120 satellites', '62,16 €'), read before normalize refuses
// its characters.
const UNIT_TAIL_RE = new RegExp('^([+\\-\u2212\u2013]?[ \u00a0\u202f\u2009]*[0-9][0-9 \u00a0\u202f\u2009]*(?:[.,][0-9]+)?)'
  + '[ \u00a0\u202f\u2009]*([A-Za-z\u00c0-\u00ff\u20ac$\u00b0\u00b5\u03bc][\\s\\S]*)$');
const PLURAL_UNIT_RE = /^[a-z\u00e0-\u00ff]{2,}s$/;             // 'objets', 'ans', not 's' or 'ns'
const EURO_WORDS: readonly string[] = ['\u20ac', 'EUR', 'eur', 'euros', 'euro', 'Euros', 'Euro'];
export const UNIT_MESSAGE = 'Tape le nombre seul, sans lettre ni unité.';
const UNIT_NAMES: Readonly<Record<string, string>> = {
  EUR: 'euros', 'M EUR': 'millions d\'euros', 'millions EUR': 'millions d\'euros', 'Md EUR': 'milliards d\'euros',
  USD: 'dollars',
};

/** The ways a student may type the expected unit: as displayed, and the usual words for euros. */
function unitSpellings(unite: string): readonly string[] {
  if (unite === 'EUR' || unite === 'euros') return EURO_WORDS;
  if (unite === 'M EUR') return ['M EUR', 'M\u20ac', 'M \u20ac'];
  if (PLURAL_UNIT_RE.test(unite)) return [unite, unite.slice(0, -1)];          // 'objets', 'objet'
  return [unite];
}

// Plain writing of a unit: signs a keyboard has, words for the usual symbols (lower case, without a plural s).
const UNIT_SIGNS: readonly (readonly [string, string])[] = [
  ['\u00b9', '1'], ['\u00b2', '2'], ['\u00b3', '3'], ['\u207b', '-'], ['\u2212', '-'], ['\u2013', '-'], ['**', '^'],
  ['\u00b7', '*'], ['\u22c5', '*'], ['\u00d7', '*'], ['.', '*'], ['\u00a0', ' '], ['\u202f', ' '], ['\u2009', ' '],
  ['\u03bc', '\u00b5'], ['\u2019', '\''], ['\u20ac', 'EUR'], ['$', 'USD'], [' par ', '/'],
];
const UNIT_AMOUNTS: Readonly<Record<string, string>> = {
  'millions d\'euros': 'MEUR', 'million d\'euros': 'MEUR', 'millions EUR': 'MEUR', 'M EUR': 'MEUR',
  'milliards d\'euros': 'MdEUR', 'milliard d\'euros': 'MdEUR', 'Md EUR': 'MdEUR',
};
const UNIT_WORDS: Readonly<Record<string, string>> = {
  eur: 'EUR', euro: 'EUR', usd: 'USD', dollar: 'USD', ans: 'an', 'ann\u00e9e': 'an', annee: 'an', j: 'jour',
  heure: 'h', minute: 'min', seconde: 's', sec: 's', 'm\u00e8tre': 'm', metre: 'm', 'kilom\u00e8tre': 'km',
  kilometre: 'km',
};
const UNIT_FACTOR_RE = /(^|[*/]) ?([A-Za-z\u00b0\u00b5\u00c0-\u00ff']+)(?: ?\^ ?(-?[0-9])|(-?[0-9]))? ?/y;
const LOWER_RE = /^[a-z\u00b5\u00df-\u00f6\u00f8-\u00ff']+$/;

function unitWord(typed: string): string {
  let word = typed;
  if (word.length >= 3 && LOWER_RE.test(word.slice(1))) {       // a word, not a symbol: 'Jours', 'objets', 'Ans'
    word = word.toLowerCase();
    if (word.length >= 4 && word.endsWith('s')) word = word.slice(0, -1);
  }
  return Object.hasOwn(UNIT_WORDS, word) ? UNIT_WORDS[word]! : word;
}

/** A unit as symbols with their powers: 'm/s2', 'm/s²' and 'm.s^-2' are the same; null when unreadable. The Python
 * tuple, as text. */
export function unitKey(typed: string): string | null {
  let text = typed;
  for (const [old, sign] of UNIT_SIGNS) text = replaceAll(text, old, sign);
  text = text.replace(/^ +| +$/g, '');
  if (Object.hasOwn(UNIT_AMOUNTS, text)) text = UNIT_AMOUNTS[text]!;
  const powers = new Map<string, number>();
  let at = 0;
  while (at < text.length) {
    UNIT_FACTOR_RE.lastIndex = at;
    const found = UNIT_FACTOR_RE.exec(text);
    if (found === null || (found[1] === '') !== (at === 0)) return null;
    const power = Number(found[3] ?? found[4] ?? '1');
    const word = unitWord(found[2]!);
    powers.set(word, (powers.get(word) ?? 0) + (found[1] === '/' ? -power : power));
    at = UNIT_FACTOR_RE.lastIndex;
  }
  const key = [...powers].filter(([, power]) => power !== 0).map(([word, power]) => `${word}^${power}`).sort(pyStrCompare);
  return key.length > 0 ? key.join('*') : null;
}

function isUnit(typed: string, unite: string): boolean {
  if (unitSpellings(unite).includes(typed)) return true;
  const key = unitKey(unite);
  return key !== null && unitKey(typed) === key;
}

/** `raw` without the expected unit typed after the number; ParseError on another word or unit. */
function withoutUnit(raw: unknown, unite: string | null): unknown {
  if (typeof raw !== 'string') return raw;
  const match = UNIT_TAIL_RE.exec(pyStrip(raw));
  if (match === null) return raw;
  if (unite && isUnit(pyStrip(match[2]!), unite)) return match[1]!;
  throw new ParseError(unite
    ? `Tape le nombre seul : la réponse est attendue en ${UNIT_NAMES[unite] ?? unite}.` : UNIT_MESSAGE);
}

/** Read one signed decimal literal ('1 234,5', '-0.5'); a trailing % is dropped when unite == '%', and so is the
 * expected unit typed after the number ('4 s'). */
export function parseNumber(raw: unknown, unite: string | null = null): Fraction {
  if (typeof raw === 'string' && TEN_POWER_RE.test(pyStrip(raw))) throw new ParseError(TEN_POWER_MESSAGE);
  let text = normalize(withoutUnit(raw, unite));
  if (!text) throw new ParseError('Réponse vide.');
  if (text.endsWith('%')) {
    if (unite !== '%') throw new ParseError('Le signe % n\'est pas attendu ici : donne le nombre seul.');
    text = pyRstrip(text.slice(0, -1));
    if (!text) throw new ParseError('Donne un nombre avant le signe %.');
  }
  if (text.includes(',') && text.includes('.')) {
    throw new ParseError('Un nombre ne peut pas contenir à la fois une virgule et un point : '
      + 'écris 1234,5 ou 1234.5.');
  }
  const match = NUMBER_RE.exec(text);
  if (match === null) {
    if (pyLstripChars(text, '+- ').includes(' ') && SPACED_NUMBER_RE.test(text)) {
      throw new ParseError('Les espaces ne sont acceptés qu\'entre groupes de trois chiffres : '
        + 'écris 1234 ou 1 234.');
    }
    throw new ParseError(FRACTION_RE.test(text) ? FRACTION_MESSAGE : 'Donne un nombre, pas un calcul (exemple : -12,5).');
  }
  const sign = match[1] ?? '';
  const whole = (match[2] ?? '').split(' ').join('');
  const decimals = match[3] ?? '';
  const value = Fraction.of(BigInt(whole + decimals), 10n ** BigInt(decimals.length));
  return sign === '-' ? value.neg() : value;
}

/** Read 'p/q' or an integer as typed, without simplifying; q > 0; decimals are refused. */
export function parseFraction(raw: unknown): [bigint, bigint] {
  const text = normalize(raw);
  if (!text) throw new ParseError('Réponse vide.');
  if (text.includes(',') || text.includes('.')) {
    throw new ParseError('Donne une fraction p/q ou un entier, sans virgule ni point.');
  }
  const match = FRACTION_RE.exec(text);
  if (match === null) {
    throw new ParseError('Écris une fraction sous la forme p/q (exemple : -7/19) ou un entier.');
  }
  const numerator = BigInt(match[2]!);
  const denominator = match[4] !== undefined ? BigInt(match[4]) : 1n;
  if (denominator === 0n) throw new ParseError('Le dénominateur ne peut pas être nul.');
  const negative = (match[1] === '-') !== (match[3] === '-');
  return [negative ? -numerator : numerator, denominator];
}

export const PROBABILITY_MESSAGE = 'Écris ta réponse comme un nombre, une fraction ou un pourcentage : 0,47, 47/100 ou 47 %.';
const PERCENT_TEX = '\\,\\%';

/** LaTeX of a number with `places` decimals at most, and whether it is exact (half up otherwise). */
export function shortDecimal(value: Fraction, places = 4): [string, boolean] {
  const scale = 10n ** BigInt(places);
  if (value.mul(Fraction.of(scale)).den === 1n) return [numberToLatex(value), true];
  const magnitude = value.num < 0n ? -value.num : value.num;
  const rounded = (2n * magnitude * scale + value.den) / (2n * value.den);
  return [numberToLatex(Fraction.of(value.num < 0n ? -rounded : rounded, scale)), false];
}

/** [value, LaTeX as read] of '0,25', '25 %' or '1/4': the same number, written three ways. */
export function parseProbability(raw: unknown): [Fraction, string] {
  const text = normalize(withoutUnit(raw, null));
  if (!text) throw new ParseError('Réponse vide.');
  if (text.endsWith('%')) {
    const body = pyRstrip(text.slice(0, -1));
    if (!body || body.includes('/')) throw new ParseError(PROBABILITY_MESSAGE);
    const percent = parseNumber(body);
    const value = percent.mul(Fraction.of(1n, 100n));
    return [value, `${numberToLatex(percent)}${PERCENT_TEX} = ${numberToLatex(value)}`];
  }
  if (text.includes('/') && !text.includes(',') && !text.includes('.') && FRACTION_RE.test(text)) {
    const [numerator, denominator] = parseFraction(text);
    const value = Fraction.of(numerator, denominator);
    const [decimal, exact] = shortDecimal(value);
    const written = fractionToLatex(numerator, denominator);
    return [value, denominator === 1n ? written : `${written} ${exact ? '=' : '\\approx'} ${decimal}`];
  }
  if (!NUMBER_RE.test(text) && !SPACED_NUMBER_RE.test(text)) throw new ParseError(PROBABILITY_MESSAGE);
  const value = parseNumber(text);
  return [value, numberToLatex(value)];
}

// --- Exactness and evaluation ---------------------------------------------------------------------------

function isIntegerLiteral(node: Node): boolean {
  const inner = node.kind === 'neg' ? node.a : node;
  return inner.kind === 'num' && !inner.decimal && inner.value.den === 1n
    && (inner.value.num < 0n ? -inner.value.num : inner.value.num) <= BigInt(EXACT_EXPONENT_MAX);
}

/** True if the tree has no sqrt, ln, log, exp, pi, e, and every exponent is an integer literal of |value| <= 64. */
export function isExact(node: Node): boolean {
  const stack: Node[] = [node];
  while (stack.length > 0) {
    const current = stack.pop()!;
    if (current.kind === 'const') return false;
    if (current.kind === 'call') {
      if (current.func !== 'abs') return false;
      stack.push(current.a);
    } else if (current.kind === 'pow') {
      if (!isIntegerLiteral(current.b)) return false;
      stack.push(current.a);
    } else if (isBinary(current)) {
      stack.push(current.a, current.b);
    } else if (current.kind === 'neg') {
      stack.push(current.a);
    }
  }
  return true;
}

/** Names of the 'var' nodes of a tree. */
export function freeVariables(node: Node): Set<string> {
  const names = new Set<string>();
  const stack: Node[] = [node];
  while (stack.length > 0) {
    const current = stack.pop()!;
    if (current.kind === 'var') names.add(current.name);
    else stack.push(...children(current));
  }
  return names;
}

const BUDGET_MESSAGE = 'Calcul trop grand pour être évalué.';

function checked(value: Fraction): Fraction {
  const budget = RULES.EVAL_BIT_BUDGET;
  if (bitLength(value.num) > budget || bitLength(value.den) > budget) throw new EvalError(BUDGET_MESSAGE);
  return value;
}

function exactMul(a: Fraction, b: Fraction): Fraction {
  // Cross-reduce first, then refuse before multiplying when the reduced product is certain to exceed
  // the budget (a p-bit times a q-bit integer has >= p+q-1 bits).
  const g1 = gcd(a.num, b.den);
  const g2 = gcd(b.num, a.den);
  const n1 = floorDivBig(a.num, g1);
  const n2 = floorDivBig(b.num, g2);
  const d1 = floorDivBig(a.den, g2);
  const d2 = floorDivBig(b.den, g1);
  const budget = RULES.EVAL_BIT_BUDGET;
  if ((n1 !== 0n && n2 !== 0n && bitLength(n1) + bitLength(n2) - 1 > budget)
    || bitLength(d1) + bitLength(d2) - 1 > budget) {
    throw new EvalError(BUDGET_MESSAGE);
  }
  return checked(Fraction.of(n1 * n2, d1 * d2));
}

/** Python's // on ints (exact divisions here, but the sign rule is kept). */
function floorDivBig(a: bigint, b: bigint): bigint {
  const q = a / b;
  return (a % b !== 0n && (a < 0n) !== (b < 0n)) ? q - 1n : q;
}

function exactPow(base: Fraction, exponent: Fraction): Fraction {
  if (exponent.den !== 1n) throw new EvalError('Exposant non entier : calcul exact impossible.');
  const power = exponent.num;
  const absPower = power < 0n ? -power : power;
  if (BigInt(Math.max(bitLength(base.num), bitLength(base.den))) * absPower > BigInt(RULES.EVAL_BIT_BUDGET)) {
    throw new EvalError(BUDGET_MESSAGE);
  }
  if (base.isZero() && power < 0n) throw new EvalError('Division par zéro.');
  return checked(base.powInt(power));
}

function toFraction(value: unknown): Fraction {
  if (value instanceof Fraction) return checked(value);
  if (typeof value === 'bigint') return checked(Fraction.of(value));
  if (typeof value === 'number' && Number.isFinite(value)) return checked(floatToFraction(value));
  throw new EvalError('Valeur de variable invalide.');
}

/** An environment: variable name -> Fraction or float. */
export type Env = ReadonlyMap<string, Num>;

function evalExact(node: Node, env: Env): Fraction {
  switch (node.kind) {
    case 'num':
      return checked(node.value);
    case 'var': {
      if (!env.has(node.name)) throw new EvalError(`Variable sans valeur : ${node.name}.`);
      return toFraction(env.get(node.name));
    }
    case 'neg':
      return evalExact(node.a, env).neg();
    case 'add':
    case 'sub':
    case 'mul':
    case 'div':
    case 'pow': {
      const a = evalExact(node.a, env);
      const b = evalExact(node.b, env);
      if (node.kind === 'add') return checked(a.add(b));
      if (node.kind === 'sub') return checked(a.sub(b));
      if (node.kind === 'mul') return exactMul(a, b);
      if (node.kind === 'div') {
        if (b.isZero()) throw new EvalError('Division par zéro.');
        return exactMul(a, b.inv());
      }
      return exactPow(a, b);
    }
    case 'call':
      if (node.func === 'abs') return evalExact(node.a, env).abs();
      throw new EvalError(`Calcul exact impossible avec ${node.func}.`);
    case 'const':
      throw new EvalError('Calcul exact impossible avec une constante.');
  }
}

/** Marker of a complex result (Python's float ** returns a complex for a negative base). */
class ComplexResult extends Error {}

function finite(value: number): number {
  if (!Number.isFinite(value)) throw new EvalError('Résultat non fini.');
  return value;
}

function isOddInteger(value: number): boolean {
  return Math.abs(value) % 2 === 1;      // fmod(fabs(iw), 2.0) == 1.0
}

/** CPython float_pow for finite a, b with not (a == 0 and b < 0). */
function floatPow(a: number, b: number): number {
  if (b === 0) return 1;
  if (a === 0) return isOddInteger(b) ? a : 0;
  let base = a;
  let negate = false;
  if (base < 0) {
    if (b !== Math.floor(b)) {
      // complex result; complex_pow raises OverflowError when |a| ** b overflows
      if (-base !== 1) crPow(-base, b);                   // throws PyOverflowError on overflow
      throw new ComplexResult();
    }
    base = -base;
    negate = isOddInteger(b);
  }
  if (base === 1) return negate ? -1 : 1;
  const result = crPow(base, b);                         // the C library's pow, correctly rounded
  return negate ? -result : result;
}

function evalFloat(node: Node, env: Env): number {
  switch (node.kind) {
    case 'num':
      return finite(node.value.toFloat());
    case 'var': {
      if (!env.has(node.name)) throw new EvalError(`Variable sans valeur : ${node.name}.`);
      const value = env.get(node.name);
      if (value instanceof Fraction) return finite(value.toFloat());
      if (typeof value === 'number') return finite(value);
      throw new EvalError('Valeur de variable invalide.');
    }
    case 'const':
      return node.name === 'pi' ? Math.PI : Math.E;
    case 'neg':
      return -evalFloat(node.a, env);
    case 'add':
    case 'sub':
    case 'mul':
    case 'div':
    case 'pow': {
      const a = evalFloat(node.a, env);
      const b = evalFloat(node.b, env);
      if (node.kind === 'add') return finite(a + b);
      if (node.kind === 'sub') return finite(a - b);
      if (node.kind === 'mul') return finite(a * b);
      if (node.kind === 'div') {
        if (b === 0) throw new EvalError('Division par zéro.');
        return finite(a / b);
      }
      if (a === 0 && b < 0) throw new EvalError('Division par zéro.');
      try {
        return finite(floatPow(a, b));
      } catch (error) {
        if (error instanceof ComplexResult) throw new EvalError('Résultat complexe : calcul hors du domaine réel.');
        throw error;
      }
    }
    case 'call': {
      const a = evalFloat(node.a, env);
      const func = node.func;
      if (func === 'abs') return Math.abs(a);
      if (func === 'sqrt') {
        if (a < 0) throw new EvalError('Racine carrée d\'un nombre négatif.');
        return Math.sqrt(a);
      }
      if (func === 'ln') {
        if (a <= 0) throw new EvalError('Logarithme d\'un nombre négatif ou nul.');
        return crLog(a);
      }
      if (func === 'log') {
        if (a <= 0) throw new EvalError('Logarithme d\'un nombre négatif ou nul.');
        return crLog(a) / crLog(10);
      }
      if (func === 'exp') {
        return finite(crExp(a));                           // PyOverflowError when too large
      }
      throw new EvalError(`Fonction inconnue : ${func}.`);
    }
  }
}

/** Evaluate in Fractions when exact, else in floats; raise EvalError (the Python wrapper's mapping). */
export function evaluate(node: Node, env: Env | null, exact: boolean): Num {
  const values: Env = env ?? new Map();
  try {
    return exact ? evalExact(node, values) : evalFloat(node, values);
  } catch (error) {
    if (error instanceof EvalError) throw error;
    if (error instanceof PyOverflowError) throw new EvalError('Résultat trop grand.');
    if (error instanceof PyZeroDivisionError) throw new EvalError('Division par zéro.');
    if (error instanceof PyValueError) throw new EvalError('Calcul hors du domaine.');
    throw new EvalError('Calcul impossible.');                     // malformed or absurdly deep tree
  }
}

// --- Equivalence ----------------------------------------------------------------------------------------

export { seededRng } from './pyrandom';

/** mathparse._same: equal Fractions, or floats within REL_TOL and ABS_TOL. */
export function sameNumber(a: Num, b: Num, exact: boolean): boolean {
  if (exact) return eqNum(a, b);
  return isclose(toFloat(a), toFloat(b), REL_TOL, ABS_TOL);
}

function draw(rng: PyRandom, exact: boolean): Num {
  const sign = rng.choice([1, -1]);
  if (exact) {
    const numerator = sign * rng.choice(EXACT_NUMERATORS);
    const denominator = rng.choice(EXACT_DENOMINATORS);
    return Fraction.of(BigInt(numerator), BigInt(denominator));
  }
  return sign * rng.uniform(FLOAT_RANGE[0], FLOAT_RANGE[1]);
}

/** Compare two expressions at seeded points (values drawn for the variables of either tree, in sorted order). */
export function equivalent(a: Node, b: Node, _variables: readonly string[], seed: string): boolean {
  const names = [...new Set([...freeVariables(a), ...freeVariables(b)])].sort(pyStrCompare);
  const exact = isExact(a) && isExact(b);
  if (names.length === 0) {
    try {
      const left = evaluate(a, null, exact);
      const right = evaluate(b, null, exact);
      return sameNumber(left, right, exact);
    } catch (error) {
      if (error instanceof EvalError) return false;
      throw error;
    }
  }
  const rng = seededRng(seed);
  let valid = 0;
  for (let k = 0; k < RULES.EQUIV_MAX_DRAWS; k++) {
    const env = new Map<string, Num>();
    for (const name of names) env.set(name, draw(rng, exact));
    let va: Num;
    let vb: Num;
    try {
      va = evaluate(a, env, exact);
      vb = evaluate(b, env, exact);
    } catch (error) {
      if (error instanceof EvalError) continue;
      throw error;
    }
    if (!sameNumber(va, vb, exact)) return false;
    valid += 1;
    if (valid >= RULES.EQUIV_POINTS) break;
  }
  return valid >= RULES.EQUIV_MIN_VALID;
}

// --- Forms ------------------------------------------------------------------------------------------------

function unneg(node: Node): Node {
  let current = node;
  while (current.kind === 'neg') current = current.a;
  return current;
}

function* walk(node: Node): Generator<Node> {
  const stack: Node[] = [node];
  while (stack.length > 0) {
    const current = stack.pop()!;
    yield current;
    stack.push(...children(current));
  }
}

function isSum(node: Node): boolean {
  const kind = unneg(node).kind;
  return kind === 'add' || kind === 'sub';
}

/** The factors of a product, left to right, with +1 above the fraction bar and -1 below; the signs in front of
 * the product are dropped (a sign inside it stays: a 'neg' factor). */
function productFactors(node: Node): [Node, number][] {
  const split = (start: Node, side: number, leading: boolean): [Node, number][] => {
    const current = leading ? unneg(start) : start;
    if (current.kind === 'mul') return [...split(current.a, side, leading), ...split(current.b, side, false)];
    if (current.kind === 'div') return [...split(current.a, side, leading), ...split(current.b, -side, false)];
    return [[current, side]];
  };
  return split(node, 1, true);
}

/** n of 'x^n' when the exponent is an integer literal, else null. */
function integerPower(node: { readonly b: Node }): number | null {
  const exponent = node.b;
  if (!isIntegerLiteral(exponent)) return null;
  const inner = exponent.kind === 'neg' ? exponent.a : exponent;
  const value = Number((inner as { readonly value: Fraction }).value.num);
  return exponent.kind === 'neg' ? -value : value;
}

interface ReducedTerm { readonly value: Fraction; readonly key: string; readonly powers: ReadonlyMap<string, number> }

/** Absolute coefficient and letters with their powers of a term written with one number at most and each letter
 * once ('6x^2', '-x/3', '3ab'); null when it still holds a calculation ('3x*2x', '2^2', '6x/2'). */
function reducedTerm(node: Node): ReducedTerm | null {
  const above: Fraction[] = [];
  const below: Fraction[] = [];
  const powers = new Map<string, number>();
  for (const [factor, side] of productFactors(node)) {
    if (factor.kind === 'num') {
      (side > 0 ? above : below).push(factor.value);
      continue;
    }
    let power = 1;
    let name: string;
    if (factor.kind === 'var') {
      name = factor.name;
    } else if (factor.kind === 'pow' && factor.a.kind === 'var' && integerPower(factor) !== null) {
      name = factor.a.name;
      power = integerPower(factor)!;
    } else if (factor.kind === 'neg' || ((factor.kind === 'add' || factor.kind === 'sub') && side > 0)
      || (factor.kind === 'pow' && factor.a.kind !== 'const' && factor.a.kind !== 'call' && integerPower(factor) !== null)) {
      return null;                                        // 3*(-x), (x+1)/2, 2^2, (3x)^2
    } else {
      name = toLatex(factor);                             // sqrt(2), pi, 2^(1/2), 1/(x+1): one opaque letter
    }
    if (powers.has(name) || power === 0) return null;
    powers.set(name, side * power);
  }
  if (above.length > 1 || below.length > 1) return null;
  const top = above[0] ?? Fraction.of(1n);
  const bottom = below[0] ?? Fraction.of(1n);
  if (bottom.isZero() || (below.length > 0 && top.den === 1n && bottom.den === 1n && gcd(top.num, bottom.num) > 1n)) {
    return null;                                          // 6x/2
  }
  const key = JSON.stringify([...powers].sort((p, q) => pyStrCompare(p[0], q[0])));
  return { value: top.mul(bottom.inv()), key, powers };
}

/** The terms of a sum with their signs, parentheses after a plus sign included. */
function sumTerms(start: Node): [Node, number][] {
  if (start.kind === 'add') return [...sumTerms(start.a), ...sumTerms(start.b)];
  if (start.kind === 'sub') {
    return [...sumTerms(start.a), ...sumTerms(start.b).map(([term, sign]): [Node, number] => [term, -sign])];
  }
  let sign = 1;
  let node = start;
  while (node.kind === 'neg') {
    node = node.a;
    sign = -sign;
  }
  if (node.kind === 'add' || node.kind === 'sub') {
    return sumTerms(node).map(([term, inner]): [Node, number] => [term, sign * inner]);
  }
  // '-2x' is read (-2)x: the sign sits on the leftmost factor
  let first: Node = node;
  while (first.kind === 'mul' || first.kind === 'div') {
    first = first.a;
    while (first.kind === 'neg') {
      first = first.a;
      sign = -sign;
    }
  }
  return [[node, sign]];
}

function isDeveloped(node: Node): boolean {
  for (const current of walk(node)) {
    if (current.kind === 'mul') {
      if (isSum(current.a) || isSum(current.b)) return false;
    } else if (current.kind === 'pow' && isSum(current.a)) {
      return false;
    } else if (current.kind === 'neg' && isSum(current.a)) {
      return false;
    } else if (current.kind === 'sub' && isSum(current.b)) {
      return false;
    }
  }
  return true;
}

/** The terms of a developed and reduced sum with their signed coefficients; null when it is not one. */
function reducedTerms(node: Node): ReducedTerm[] | null {
  if (!isDeveloped(node)) return null;
  const terms = sumTerms(node);
  const found = new Map<string, ReducedTerm>();
  for (const [term, sign] of terms) {
    const reduced = reducedTerm(term);
    if (reduced === null || found.has(reduced.key) || (reduced.value.isZero() && terms.length > 1)) return null;
    found.set(reduced.key, { ...reduced, value: sign < 0 ? reduced.value.neg() : reduced.value });
  }
  return [...found.values()];
}

function isPerfectSquare(value: bigint): boolean {
  if (value < 0n) return false;
  let root = BigInt(Math.floor(Math.sqrt(Number(value))));
  while (root * root > value) root -= 1n;
  while ((root + 1n) * (root + 1n) <= value) root += 1n;
  return root * root === value;
}

function rationalSquare(value: Fraction): boolean {
  return value.num >= 0n && isPerfectSquare(value.num) && isPerfectSquare(value.den);
}

/** A factor that a factorisation may stop at: reduced, without a common factor, and, for a polynomial of degree 2
 * in one letter (or a homogeneous one in two letters), without a rational root. */
function isFinishedFactor(node: Node): boolean {
  if (!isSum(node)) return true;
  const terms = reducedTerms(unneg(node));
  if (terms === null) return false;
  const letters = [...new Set(terms.flatMap((term) => [...term.powers.keys()]))].sort(pyStrCompare);
  if (letters.some((name) => terms.every((term) => (term.powers.get(name) ?? 0) > 0))) return false;   // 3x^2 - 4x
  if (terms.every((term) => term.value.den === 1n) && terms.reduce((acc, term) => gcd(acc, term.value.num), 0n) > 1n) {
    return false;                                         // 9x - 12: 3 is common
  }
  if (letters.length === 0 || letters.length > 2) return true;
  const square = [Fraction.of(0n), Fraction.of(0n), Fraction.of(0n)];   // of 1, u and u^2 (v^2, uv and u^2)
  for (const term of terms) {
    const degree = term.powers.get(letters[0]!) ?? 0;
    if (degree < 0 || degree > 2 || (letters.length === 2 && degree + (term.powers.get(letters[1]!) ?? 0) !== 2)) return true;
    square[degree] = term.value;
  }
  const [c, b, a] = square as [Fraction, Fraction, Fraction];
  return a.isZero() || !rationalSquare(b.mul(b).sub(Fraction.of(4n).mul(a).mul(c)));
}

/** True when the last operation is not an addition or a subtraction (first test of `factorisee`). */
export function isProduct(node: Node): boolean {
  return !isSum(node);
}

function isFactorised(node: Node): boolean {
  if (!isProduct(node)) return false;
  const stack: Node[] = [node];
  while (stack.length > 0) {
    const current = stack.pop()!;
    if (current.kind === 'neg') stack.push(current.a);
    else if (current.kind === 'mul' || current.kind === 'div') stack.push(current.a, current.b);
    else if (current.kind === 'pow' && integerPower(current) !== null) stack.push(current.a);
    else if (!isFinishedFactor(current)) return false;
  }
  return true;
}

/** Syntactic predicate on the student's tree: libre, developpee, reduite, factorisee, sans_decimale. */
export function checkForm(node: Node, forme: string | null): boolean {
  if (forme === null || forme === '' || forme === 'libre') return true;
  if (forme === 'developpee') return isDeveloped(node);
  if (forme === 'reduite') return reducedTerms(node) !== null;
  if (forme === 'factorisee') return isFactorised(node);
  if (forme === 'sans_decimale') {
    for (const current of walk(node)) if (current.kind === 'num' && current.decimal) return false;
    return true;
  }
  throw new PyValueError(`forme inconnue : ${forme}`);
}

// --- LaTeX ------------------------------------------------------------------------------------------------

function groupThousands(digits: string): string {
  if (digits.length < 4) return digits;
  const head = digits.length % 3 || 3;
  const groups = [digits.slice(0, head)];
  for (let k = head; k < digits.length; k += 3) groups.push(digits.slice(k, k + 3));
  return groups.join('\\,');
}

function terminatingDigits(denominator: bigint): number | null {
  let d = denominator;
  let twos = 0;
  let fives = 0;
  while (d % 2n === 0n) {
    d /= 2n;
    twos += 1;
  }
  while (d % 5n === 0n) {
    d /= 5n;
    fives += 1;
  }
  return d === 1n ? Math.max(twos, fives) : null;
}

/** (sign, integer digits, decimal digits) of a terminating Fraction, else null. */
export function decimalParts(value: Fraction): [string, string, string] | null {
  const places = terminatingDigits(value.den);
  if (places === null) return null;
  const absNum = value.num < 0n ? -value.num : value.num;
  const scaled = absNum * ((10n ** BigInt(places)) / value.den);
  const text = scaled.toString().padStart(places + 1, '0');
  const whole = places ? text.slice(0, -places) : text;
  const decimals = places ? text.slice(-places) : '';
  return [value.num < 0n ? '-' : '', whole, decimals];
}

/** LaTeX of p/q as typed: '-\dfrac{3}{4}', or 'p' when q == 1. */
export function fractionToLatex(numerator: bigint, denominator: bigint): string {
  const absNum = numerator < 0n ? -numerator : numerator;
  if (denominator === 1n) return (numerator < 0n ? '-' : '') + groupThousands(absNum.toString());
  const sign = (numerator < 0n) !== (denominator < 0n) ? '-' : '';
  const absDen = denominator < 0n ? -denominator : denominator;
  return `${sign}\\dfrac{${absNum}}{${absDen}}`;
}

/** French LaTeX of a number (Fraction, float or integer). */
export function numberToLatex(value: Num | bigint): string {
  if (typeof value === 'number') {
    if (value === Infinity) return '+\\infty';
    if (value === -Infinity) return '-\\infty';
    if (Number.isNaN(value)) return '\\text{NaN}';
    const text = formatG(value, 10);
    if (text.includes('e')) {
      const [mantissa, exponent] = text.split('e');
      return `${mantissa!.replace('.', '{,}')} \\times 10^{${parseInt(exponent!, 10)}}`;
    }
    const sign = text.startsWith('-') ? '-' : '';
    const unsigned = text.replace(/^-+/, '');
    const dot = unsigned.indexOf('.');
    const whole = dot < 0 ? unsigned : unsigned.slice(0, dot);
    const decimals = dot < 0 ? '' : unsigned.slice(dot + 1);
    return sign + groupThousands(whole) + (decimals ? '{,}' + decimals : '');
  }
  const fraction = typeof value === 'bigint' ? Fraction.of(value) : value;
  const parts = decimalParts(fraction);
  if (parts === null) return fractionToLatex(fraction.num, fraction.den);
  const [sign, whole, decimals] = parts;
  return sign + groupThousands(whole) + (decimals ? '{,}' + decimals : '');
}

function paren(text: string): string {
  return '\\left(' + text + '\\right)';
}

function leadingDigit(node: Node): boolean {
  if (node.kind === 'num') return true;
  if (node.kind === 'mul' || node.kind === 'pow' || node.kind === 'add' || node.kind === 'sub') {
    return leadingDigit(node.a);
  }
  return node.kind === 'div';
}

function numLatex(node: { readonly value: Fraction; readonly decimal: boolean }): string {
  let text = numberToLatex(node.value);
  if (node.decimal && node.value.den === 1n) text += '{,}0';
  return text;
}

/** LaTeX of the tree as read, for the « Lu comme » preview. */
export function toLatex(node: Node): string {
  switch (node.kind) {
    case 'num':
      return numLatex(node);
    case 'var':
      return node.name;
    case 'const':
      return node.name === 'pi' ? '\\pi' : '\\mathrm{e}';
    case 'neg': {
      const inner = toLatex(node.a);
      return '-' + (['add', 'sub', 'neg'].includes(node.a.kind) ? paren(inner) : inner);
    }
    case 'call': {
      const inner = toLatex(node.a);
      if (node.func === 'sqrt') return '\\sqrt{' + inner + '}';
      if (node.func === 'abs') return '\\left\\lvert ' + inner + ' \\right\\rvert';
      return '\\' + node.func + paren(inner);
    }
    case 'add': {
      const right = toLatex(node.b);
      return toLatex(node.a) + ' + ' + (node.b.kind === 'neg' ? paren(right) : right);
    }
    case 'sub': {
      const right = toLatex(node.b);
      return toLatex(node.a) + ' - ' + (['add', 'sub', 'neg'].includes(node.b.kind) ? paren(right) : right);
    }
    case 'div':
      return '\\dfrac{' + toLatex(node.a) + '}{' + toLatex(node.b) + '}';
    case 'mul': {
      let left = toLatex(node.a);
      if (node.a.kind === 'add' || node.a.kind === 'sub') left = paren(left);
      const right = toLatex(node.b);
      if (['add', 'sub', 'neg'].includes(node.b.kind)) return left + ' ' + paren(right);
      const separator = leadingDigit(node.b) ? ' \\times ' : ' ';
      return left + separator + right;
    }
    case 'pow': {
      let base = toLatex(node.a);
      const a = node.a;
      if (!(a.kind === 'num' || a.kind === 'var' || a.kind === 'const')
        && !(a.kind === 'call' && (a.func === 'sqrt' || a.func === 'abs'))) {
        base = paren(base);
      }
      return base + '^{' + toLatex(node.b) + '}';
    }
  }
}

// --- Solution sets ---------------------------------------------------------------------------------------

const INF = Infinity;

function constValue(node: Node): Num {
  try {
    return evaluate(node, null, isExact(node));
  } catch (error) {
    if (error instanceof EvalError) throw new ParseError(`Valeur non définie dans l'ensemble : ${error.message_fr}`);
    throw error;
  }
}

class SetParser extends Parser {
  endpoint(): [Num, string] {
    const token = this.peek();
    if (this.isOp(token, '+', '-') && this.peek(1).kind === 'kw' && this.peek(1).text === 'inf') {
      this.take();
      this.take();
      return token.text === '-' ? [-INF, '-\\infty'] : [INF, '+\\infty'];
    }
    if (token.kind === 'kw' && token.text === 'inf') {
      this.take();
      return [INF, '+\\infty'];
    }
    if (!(this.startsAtom(token) || this.isOp(token, '+', '-'))) {
      if (token.kind === 'end') throw new ParseError('Ensemble incomplet.');
      throw new ParseError('Une borne ou une valeur est attendue ici.');
    }
    const node = this.expr();
    checkSize(node);
    return [constValue(node), toLatex(node)];
  }

  element(): [Num, string] {
    const [value, tex] = this.endpoint();
    if (isInf(value)) throw new ParseError('Une valeur infinie ne peut pas être un élément : utilise un intervalle.');
    return [value, tex];
  }

  piece(): Interval[] {
    const token = this.take();
    if (this.isOp(token, '[', ']')) {
      const [lo, loTex] = this.endpoint();
      const separator = this.take();
      if (!this.isOp(separator, ';')) throw new ParseError('Sépare les deux bornes d\'un intervalle par « ; ».');
      const [hi, hiTex] = this.endpoint();
      const close = this.take();
      if (!this.isOp(close, '[', ']')) throw new ParseError('Ferme l\'intervalle avec [ ou ].');
      const loClosed = token.text === '[';
      const hiClosed = close.text === ']';
      if ((eqNum(lo, -INF) && loClosed) || (eqNum(hi, INF) && hiClosed)) {
        throw new ParseError('Une borne infinie est toujours ouverte : écris ]-inf ; 2] ou [2 ; +inf[.');
      }
      if (eqNum(lo, INF) || eqNum(hi, -INF) || cmpNum(lo, hi) > 0 || (eqNum(lo, hi) && !(loClosed && hiClosed))) {
        throw new ParseError('Intervalle vide ou bornes dans le désordre : écris la plus petite borne '
          + 'à gauche, ou vide.');
      }
      return [interval(lo, hi, loClosed, hiClosed, loTex, hiTex)];
    }
    if (this.isOp(token, '{')) {
      const points: Interval[] = [];
      if (this.isOp(this.peek(), '}')) {
        this.take();
        return points;
      }
      for (;;) {
        const [value, tex] = this.element();
        points.push(interval(value, value, true, true, tex, tex));
        const separator = this.take();
        if (this.isOp(separator, '}')) return points;
        if (!this.isOp(separator, ';')) {
          if (separator.kind === 'end') throw new ParseError('Accolade fermante } manquante.');
          throw new ParseError('Dans un ensemble, sépare les éléments par « ; ».');
        }
      }
    }
    if (token.kind === 'kw' && token.text === 'R') return [interval(-INF, INF, false, false)];
    if (token.kind === 'kw' && token.text === 'vide') return [];
    throw new ParseError('Écris un ensemble : un intervalle comme [7 ; 9], des valeurs entre accolades '
      + 'comme {7}, R ou vide.');
  }
}

/** Python's sorted(pieces, key=lambda i: (i.lo, not i.lo_closed)) (stable). */
function sortPieces(pieces: readonly Interval[]): Interval[] {
  return [...pieces].sort((x, y) => {
    const byLo = cmpNum(x.lo, y.lo);
    if (byLo !== 0) return byLo;
    const xKey = x.lo_closed ? 0 : 1;
    const yKey = y.lo_closed ? 0 : 1;
    return xKey - yKey;
  });
}

function merge(pieces: readonly Interval[]): SolutionSet {
  const merged: Interval[] = [];
  for (const current of sortPieces(pieces)) {
    if (merged.length > 0) {
      const last = merged[merged.length - 1]!;
      const touches = cmpNum(current.lo, last.hi) < 0
        || (eqNum(current.lo, last.hi) && (last.hi_closed || current.lo_closed));
      if (touches) {
        let hi: Num;
        let hiClosed: boolean;
        let hiTex: string | null;
        if (cmpNum(current.hi, last.hi) > 0) {
          [hi, hiClosed, hiTex] = [current.hi, current.hi_closed, current.hi_tex];
        } else if (eqNum(current.hi, last.hi)) {
          [hi, hiClosed, hiTex] = [last.hi, last.hi_closed || current.hi_closed, last.hi_tex];
        } else {
          [hi, hiClosed, hiTex] = [last.hi, last.hi_closed, last.hi_tex];
        }
        const loClosed = last.lo_closed || (eqNum(current.lo, last.lo) && current.lo_closed);
        merged[merged.length - 1] = interval(last.lo, hi, loClosed, hiClosed, last.lo_tex, hiTex);
        continue;
      }
    }
    merged.push(current);
  }
  return { intervals: merged };
}

const SET_PIECE_RE = /\{[^{}]*\}|[[\]][^[\]{}]*[[\]]/g;          // one {…} or one interval
const SET_GROUPS_RE = /(^|[^0-9.,])([0-9]{1,3}(?: [0-9]{3})+)(?![0-9])/g;
const SET_COMMA_RE = /([0-9]),([0-9])/g;

/** '[1 200 ; 2,5[' -> '[1200 ; 2.5[': thousands groups and decimal commas, only inside a bracket whose elements
 * are separated by « ; », where neither can be mistaken for a separator. */
function frenchSetNumbers(text: string): string {
  return text.replace(SET_PIECE_RE, (found) => (found.includes(';')
    ? found.replace(SET_GROUPS_RE, (_all, before: string, number: string) => before + number.split(' ').join(''))
      .replace(SET_COMMA_RE, '$1.$2') : found));
}

// 'R \\ {2}', 'R privé de 2': one set without another. 'R*', 'R+', 'R-', 'R*+', 'R*-': the usual names of parts of R.
const WITHOUT_RE = /\\|\u2216|priv\u00e9e? (?:de|du)(?= )|prive (?:de|du)(?= )/;
const REAL_PARTS_RE = /(^|[^A-Za-z])R ?(\*\+|\+\*|\*-|-\*|\*|\+|-)(?= *(?:[Uu]|$))/g;
const REAL_PARTS: Readonly<Record<string, string>> = {
  '*': ']-inf ; 0[ U ]0 ; +inf[', '+': '[0 ; +inf[', '-': ']-inf ; 0]', '*+': ']0 ; +inf[', '+*': ']0 ; +inf[',
  '*-': ']-inf ; 0[', '-*': ']-inf ; 0[',
};
export const WITHOUT_MESSAGE = 'Écris ce que tu retires une seule fois, entre accolades : R \\ {7 ; 9}.';

/** The elements of `whole` that are not in `removed`. */
function without(whole: SolutionSet, removed: SolutionSet): SolutionSet {
  let left = [...whole.intervals];
  for (const cut of removed.intervals) {
    const kept: Interval[] = [];
    for (const piece of left) {
      if (cmpNum(cut.hi, piece.lo) < 0 || cmpNum(cut.lo, piece.hi) > 0) {
        kept.push(piece);
        continue;
      }
      const before = cmpNum(piece.lo, cut.lo);
      if (before < 0 || (before === 0 && piece.lo_closed && !cut.lo_closed)) {
        kept.push(interval(piece.lo, cut.lo, piece.lo_closed, !cut.lo_closed, piece.lo_tex, cut.lo_tex));
      }
      const after = cmpNum(cut.hi, piece.hi);
      if (after < 0 || (after === 0 && piece.hi_closed && !cut.hi_closed)) {
        kept.push(interval(cut.hi, piece.hi, !cut.hi_closed, piece.hi_closed, cut.hi_tex, piece.hi_tex));
      }
    }
    left = kept;
  }
  return merge(left);
}

/** Read ']-inf ; 2] U {5}', '{-2 ; 5}', '[1,5 ; 3[', 'vide', 'R', 'R \\ {2}', 'R*', or 'x = 3' as {3}. */
export function parseSet(raw: unknown): SolutionSet {
  if (typeof raw === 'string' && pyLen(pyStrip(raw)) <= RULES.MAX_ANSWER_CHARS) {
    const parts = raw.split(WITHOUT_RE);
    if (parts.length > 2 || (parts.length === 2 && parts.some((part) => !pyStrip(part)))) throw new ParseError(WITHOUT_MESSAGE);
    if (parts.length === 2) {
      const removed = pyStrip(parts[1]!);
      const bare = '+-\u2212\u20130123456789'.includes(removed[0]!);               // 'R privé de 2'
      return without(parseSet(parts[0]), parseSet(bare ? `{${removed}}` : removed));
    }
  }
  if (typeof raw === 'string' && INEQUALITY_RE.test(raw)) throw new ParseError(INEQUALITY_MESSAGE);
  if (typeof raw === 'string' && SET_WORDS_RE.test(raw)) throw new ParseError(SET_WORDS_MESSAGE);
  const text = frenchSetNumbers(normalize(raw).replace(REAL_PARTS_RE, (_, before: string, name: string) => before + REAL_PARTS[name]!));
  if (text.includes(',')) throw new ParseError(SET_COMMA_MESSAGE);
  if (!text) throw new ParseError('Réponse vide.');
  const parser = new SetParser(tokenize(text, true), [], true);
  const first = parser.peek();
  const second = parser.peek(1);
  if (first.kind === 'name' && pyLen(first.text) === 1 && parser.isOp(second, '=')) {
    const following = parser.peek(2);
    parser.take();
    parser.take();
    if (!(parser.isOp(following, '[', ']', '{') || following.kind === 'kw')) {
      const [value, tex] = parser.element();          // 'x = 3' is read as {3}
      if (parser.peek().kind !== 'end') {
        throw new ParseError('Après « x = », donne une seule valeur ; pour plusieurs, écris {a ; b}.');
      }
      return { intervals: [interval(value, value, true, true, tex, tex)] };
    }
  }
  const pieces = parser.piece();
  for (;;) {
    const token = parser.take();
    if (token.kind === 'end') break;
    if (token.kind === 'kw' && token.text === 'U') {
      pieces.push(...parser.piece());
      continue;
    }
    throw new ParseError('Pour réunir deux morceaux, écris U entre eux : ]-inf ; 7] U {9}.');
  }
  return merge(pieces);
}

const LABELS_RE = /^(?:[ \u00a0\u202f\u2009;,.&+/-]|[eE][tT])*[0-9]{1,2}(?:(?:[ \u00a0\u202f\u2009;,.&+/-]|[eE][tT])+[0-9]{1,2})*(?:[ \u00a0\u202f\u2009;,.&+/-]|[eE][tT])*$/;

/** The numbers of the lines chosen (forme = 'numeros'): '1 ; 4', '1, 4', '1 et 4', '1 4' and '{1 ; 4}' are one answer.
 * `most` is the largest number a line can have: '14' typed for '1 ; 4' is unreadable, not wrong. */
export function parseLabels(raw: unknown, most = 99): SolutionSet {
  if (typeof raw !== 'string') throw new ParseError('Réponse illisible : du texte est attendu.');
  let text = pyStrip(raw);
  if (pyLen(text) > RULES.MAX_ANSWER_CHARS) {
    throw new ParseError(`Réponse trop longue : ${RULES.MAX_ANSWER_CHARS} caractères au plus.`);
  }
  if (text.startsWith('{') && text.endsWith('}')) text = text.slice(1, -1);
  if (!LABELS_RE.test(text)) throw new ParseError(LABELS_MESSAGE);
  const labels = [...new Set((text.match(/[0-9]+/g) ?? []).map(Number))].sort((a, b) => a - b);
  if (labels[labels.length - 1]! > most) throw new ParseError(LABELS_GLUED_MESSAGE);
  return { intervals: labels.map((label) => interval(Fraction.of(BigInt(label), 1n), Fraction.of(BigInt(label), 1n), true, true, null, null)) };
}

export function labelsToLatex(s: SolutionSet): string {
  return s.intervals.map((piece) => String(toFloat(piece.lo))).join(' ; ');
}

/** Membership test (verif in Python). */
export function setContains(s: SolutionSet, x: Num): boolean {
  if (typeof x === 'number' && Number.isNaN(x)) return false;
  for (const piece of s.intervals) {
    const above = cmpNum(x, piece.lo) > 0 || (eqNum(x, piece.lo) && piece.lo_closed);
    const below = cmpNum(x, piece.hi) < 0 || (eqNum(x, piece.hi) && piece.hi_closed);
    if (above && below) return true;
  }
  return false;
}

function sameEndpoint(a: Num, b: Num): boolean {
  if (isFrac(a) && isFrac(b)) return a.equals(b);
  if (isInf(a) || isInf(b)) return eqNum(a, b);
  return isclose(toFloat(a), toFloat(b), REL_TOL, ABS_TOL);
}

/** Equal sets: same intervals and brackets; float endpoints compared with isclose. */
export function setsEqual(a: SolutionSet, b: SolutionSet): boolean {
  if (a.intervals.length !== b.intervals.length) return false;
  for (let k = 0; k < a.intervals.length; k++) {
    const left = a.intervals[k]!;
    const right = b.intervals[k]!;
    if (left.lo_closed !== right.lo_closed || left.hi_closed !== right.hi_closed) return false;
    if (!(sameEndpoint(left.lo, right.lo) && sameEndpoint(left.hi, right.hi))) return false;
  }
  return true;
}

/** (number of isolated elements, number of intervals) of a solution set. */
export function setCounts(s: SolutionSet): [number, number] {
  const points = s.intervals.filter((piece) => eqNum(piece.lo, piece.hi)).length;
  return [points, s.intervals.length - points];
}

function endpointLatex(value: Num, tex: string | null): string {
  if (isInf(value)) return (value as number) > 0 ? '+\\infty' : '-\\infty';
  return tex !== null ? tex : numberToLatex(value);
}

/** LaTeX of a solution set with French brackets (\left and \right give '] -2' its delimiter spacing). */
export function setToLatex(s: SolutionSet): string {
  if (s.intervals.length === 0) return '\\varnothing';
  const only = s.intervals[0]!;
  if (s.intervals.length === 1 && eqNum(only.lo, -INF) && eqNum(only.hi, INF)) return '\\mathbb{R}';
  const chunks: string[] = [];
  let points: string[] = [];
  for (const piece of s.intervals) {
    if (eqNum(piece.lo, piece.hi)) {
      points.push(endpointLatex(piece.lo, piece.lo_tex));
      continue;
    }
    if (points.length > 0) {
      chunks.push('\\{' + points.join(' ; ') + '\\}');
      points = [];
    }
    chunks.push((piece.lo_closed ? '\\left[' : '\\left]') + endpointLatex(piece.lo, piece.lo_tex)
      + ' ; ' + endpointLatex(piece.hi, piece.hi_tex)
      + (piece.hi_closed ? '\\right]' : '\\right['));
  }
  if (points.length > 0) chunks.push('\\{' + points.join(' ; ') + '\\}');
  return chunks.join(' \\cup ');
}
