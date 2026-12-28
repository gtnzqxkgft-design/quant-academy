// TypeScript port of the grading part of academy/engine/grading.py (SPEC §4.2, §4.3): one grader per
// question type (a `code` part with a lab gets the status Python gives when no run is recorded; without, its program was
// run by src/python/, whose verdict is given here), the item status rule, the « Lu comme » preview and the
// human-readable key. Results carry the field names of the Python dataclasses (snake_case).
// Student input never makes these functions throw.

import type { Answers, Programme, QPart, Question, RawAnswer } from '../../content/types';
import type { Verdict } from '../../python/python';
import { ParseError, PyValueError } from './errors';
import { Fraction, floatToFraction, gcd } from './fraction';
import * as mp from './mathparse';
import * as mo from './objects';
import { seededRng } from './pyrandom';
import { RULES } from './rules';
import { fold, pyLen, pyStrip } from './unicode';

export type Status = 'correct' | 'incorrect' | 'invalide' | 'vide' | 'en_attente' | 'ne_sait_pas';
export const STATUSES: readonly Status[] = ['correct', 'incorrect', 'invalide', 'vide', 'en_attente', 'ne_sait_pas'];
/** Answers made of several expressions: objects.ts. */
export const OBJECT_TYPES: readonly string[] = ['vecteur', 'matrice', 'droite'];
export const MATH_TYPES: readonly string[] = ['nombre', 'fraction', 'expression', 'ensemble', ...OBJECT_TYPES];
export const CHOICE_TYPES: readonly string[] = ['qcm', 'qcm_multi'];
/** Elements to put in order: part.choix, written in the right order; the raw answer lists them in the student's order. */
export const ORDER_TYPE = 'ordre';

export const TAG_PERCENT = 'unite:pourcentage_decimal';
export const TAG_FRACTION_REDUCIBLE = 'forme:fraction_non_simplifiee';
export const TAG_PERCENT_SIGN = 'unite:signe_pourcentage_oublie';
export const TAG_NOT_PROBABILITY = 'notion:probabilite_hors_bornes';
export const TAG_LOG = 'notion:ln_ou_log';
export const TAG_EXACT = 'forme:valeur_exacte_attendue';
export const TAG_ROUNDING = 'calcul:arrondi_trop_large';
export const TAG_VECTOR_SIZE = 'forme:nombre_de_coordonnees';
export const TAG_ZERO_VECTOR = 'notion:vecteur_nul';
export const TAG_MATRIX_SIZE = 'forme:taille_matrice';
export const TAG_NOT_A_LINE = 'forme:equation_de_droite';
export const TAG_LINE_FORM = 'forme:equation_reduite_attendue';
const APPROXIMATE = 0.01;        // relative gap under which a decimal is a rounded value of the key

export const NOT_A_TRY_MESSAGE = 'Réponds à toutes les parties avant de valider.';
export const DECIMAL_COMMA_MESSAGE = 'Python écrit les décimales avec un point.';
export const CONTENT_DEFECT_MESSAGE = 'Clé de la question illisible : contenu à corriger, cette partie n\'est pas notée.';

const FEEDBACK: Readonly<Record<string, string>> = {
  [TAG_PERCENT]: 'La réponse est attendue en % : relis l\'unité demandée.',
  [TAG_FRACTION_REDUCIBLE]: 'Ta fraction peut-elle encore être simplifiée ?',
  [TAG_PERCENT_SIGN]: 'Un pourcentage s\'écrit avec son signe % : sans lui, ton nombre est cent fois plus grand. Comment '
    + 'l\'écrire entre 0 et 1 ?',
  [TAG_NOT_PROBABILITY]: 'Une probabilité est toujours comprise entre 0 et 1 : à quelle étape ton calcul en sort-il ?',
  [TAG_LOG]: 'ln est le logarithme népérien, log le logarithme décimal : lequel demande la question ?',
  [TAG_EXACT]: 'C\'est une valeur approchée : comment écrire la valeur exacte, sans arrondir ?',
  [TAG_ROUNDING]: 'Tu es proche, mais ton arrondi n\'est pas assez précis : relis la précision demandée.',
  'forme:developpee_attendue': 'La forme demandée est développée : reste-t-il un produit à développer ?',
  'forme:reduite_attendue': 'Ton expression est égale à la réponse, mais elle n\'est pas réduite : reste-t-il un '
    + 'produit à calculer, ou des termes semblables à regrouper ?',
  'forme:factorisee_attendue': 'La forme demandée est factorisée : peux-tu écrire ton résultat comme un produit ?',
  'forme:factorisation_incomplete': 'Ton produit est égal à l\'expression, mais il n\'est pas terminé : quel facteur '
    + 'peux-tu encore réduire ou factoriser ?',
  'forme:sans_decimale_attendue': 'La forme demandée n\'utilise pas de nombre décimal : comment l\'écrire avec des fractions ?',
  [TAG_VECTOR_SIZE]: 'Compte tes coordonnées : combien en faut-il ici ?',
  [TAG_ZERO_VECTOR]: 'Le vecteur nul n\'a pas de direction : lequel, non nul, convient ?',
  [TAG_MATRIX_SIZE]: 'Relis la taille de ta matrice : combien de lignes et combien de colonnes faut-il ici ?',
  [TAG_NOT_A_LINE]: 'Ton équation n\'est pas celle d\'une droite : quelles puissances de x et de y peut-elle contenir ?',
  [TAG_LINE_FORM]: 'C\'est bien la droite demandée, mais son équation n\'est pas réduite : peux-tu isoler une lettre d\'un seul '
    + 'côté et regrouper le reste ?',
};

/** The form asked for, in words, after the key (keyText). */
const FORM_LABELS: Readonly<Record<string, string>> = {
  developpee: 'forme développée',
  reduite: 'forme développée et réduite',
  factorisee: 'forme factorisée',
  sans_decimale: 'sans nombre décimal',
};
const FORMES_EXPRESSION: readonly string[] = ['libre', ...Object.keys(FORM_LABELS)];
export const LIMITE = 'limite';                            // the form of an `expression`: a number, + or - infinity, none
export const COLINEAIRE = 'colineaire';                    // the form of a `vecteur`: any vector of this direction
const REDUITE = 'reduite';                                 // the form of a `droite`: y = mx + p, or x = k
const OBJECT_FORMS: Readonly<Record<string, readonly string[]>> = { vecteur: [COLINEAIRE], matrice: [], droite: [REDUITE] };
const OBJECT_LABELS: Readonly<Record<string, string>> = {
  [COLINEAIRE]: 'ou tout autre vecteur non nul de même direction', [REDUITE]: 'équation réduite',
};
export const NUMEROS = 'numeros';                          // the form of an `ensemble` made of line numbers
export const CODE = 'code';                                // the form of an `ordre` made of lines of code
export const SORTIE = 'sortie';                            // the form of a `texte`: what the program shown prints
const PROBABILITE = 'probabilite';                         // the form of a `nombre` read as a probability

/** grading.PartResult. */
export interface PartResult {
  part_id: string;
  status: Status;
  awarded: number;
  points: number;
  auto: boolean;                 // false for 'ouverte'
  error_tag: string | null;
  feedback: string | null;       // a nudge; never contains the key
  lu_comme: string | null;       // LaTeX of the answer as parsed
}

/** grading.GradeResult. */
export interface GradeResult {
  item_id: string;
  status: Status;
  awarded: number;
  points: number;
  parts: PartResult[];
}

/** grading.Preview. */
export interface Preview {
  latex: string;
  note: string;                  // '2 éléments', '1 intervalle', '' otherwise
}

/** The content of a part (key, tolerance, forme) cannot be read. */
class ContentDefect extends Error {}

// --- Small helpers -----------------------------------------------------------------------------------

/** Seed of `equivalent` for one part: the item id plus the part id (§4.3). */
export function partSeed(itemId: string, partId: string): string {
  return itemId + partId;
}

export { fold } from './unicode';

function strictForm(text: string): string {
  return pyStrip(text).normalize('NFC');
}

const OUTPUT_SIGNS: Readonly<Record<string, string>> = {
  '\u2018': "'", '\u2019': "'", '\u201c': '"', '\u201d': '"', '\u00ab': '"', '\u00bb': '"', '\u00a0': ' ', '\u202f': ' ',
  '\u2212': '-', '\u2013': '-', '\t': ' ',
};

/** grading.output_form: the form under which a predicted output and the real one are compared. The spaces around , [ ] ( ) { }
 * and the kind of quotes do not count; capitals, lines and 3 against 3.0 do. */
export function outputForm(text: string): string {
  return text.normalize('NFC').replace(/[\u2018\u2019\u201c\u201d\u00ab\u00bb\u00a0\u202f\u2212\u2013\t]/g, (sign) => OUTPUT_SIGNS[sign]!)
    .replace(/\r\n?/g, '\n').replaceAll('"', "'").split('\n')
    .map((line) => line.replace(/ +/g, ' ').replace(/ ?([,[\](){}]) ?/g, '$1').replace(/^ +| +$/g, '')).join('\n').replace(/^\n+|\n+$/g, '');
}

/** Deterministic permutation of n QCM options (§5.2: seed = attempt_id | item_id). */
export function choiceOrder(n: number, seed: string): number[] {
  const order = Array.from({ length: Math.max(0, n) }, (_, k) => k);
  seededRng(seed).shuffle(order);
  return order;
}

/** grading.start_order: the order in which the elements of an `ordre` part are first shown, never the right one. */
export function startOrder(n: number, seed: string): number[] {
  const order = choiceOrder(n, seed);
  return order.every((element, place) => element === place) ? [...order.slice(1), ...order.slice(0, 1)] : order;
}

/** grading.display_order: the order in which the options or the elements of a part are shown; [] for the others. */
export function displayOrder(part: QPart, seed: string): number[] {
  if (CHOICE_TYPES.includes(part.type)) return choiceOrder(part.choix.length, seed);
  return part.type === ORDER_TYPE ? startOrder(part.choix.length, seed) : [];
}

/** model.normalize_raw: str, list of non-negative ints, or null; throws PyValueError otherwise. */
export function normalizeRaw(value: unknown): RawAnswer | null {
  if (value === null) return null;
  if (typeof value === 'string') return value;
  if (Array.isArray(value)) {
    const indexes: number[] = [];
    for (const element of value as unknown[]) {
      if (typeof element !== 'number' || !Number.isInteger(element)) {
        throw new PyValueError('réponse invalide : indice d\'option non entier');
      }
      if (element < 0) throw new PyValueError('réponse invalide : indice d\'option négatif');
      indexes.push(element);
    }
    return indexes;
  }
  throw new PyValueError('réponse invalide : type (attendu : texte, liste d\'entiers ou null)');
}

function isEmpty(raw: RawAnswer): boolean {
  return typeof raw === 'string' ? !pyStrip(raw) : raw.length === 0;
}

function content<T>(reader: () => T): T {
  try {
    return reader();
  } catch (error) {
    if (error instanceof ParseError) throw new ContentDefect(error.message_fr);
    if (error instanceof PyValueError) throw new ContentDefect(error.message);
    throw error;
  }
}

function tolerance(part: QPart): Fraction {
  return content(() => mp.parseNumber(part.tolerance || '0')).abs();
}

function unitLatex(unite: string | null): string {
  return unite === '%' ? '\\,\\%' : '';
}

function numberLatex(value: Fraction, unite: string | null): string {
  return mp.numberToLatex(value) + unitLatex(unite);
}

// --- Graders -----------------------------------------------------------------------------------------

interface ResultExtras {
  error_tag?: string | null;
  feedback?: string | null;
  lu_comme?: string | null;
}

function result(part: QPart, status: Status, extras: ResultExtras = {}): PartResult {
  const points = Number(part.points);
  return {
    part_id: part.id,
    status,
    awarded: status === 'correct' ? points : 0,
    points,
    auto: part.type !== 'ouverte',
    error_tag: extras.error_tag ?? null,
    feedback: extras.feedback ?? null,
    lu_comme: extras.lu_comme ?? null,
  };
}

function wrong(part: QPart, luComme: string | null, tag: string | null, feedback: string | null): PartResult {
  return result(part, 'incorrect', { error_tag: tag, feedback, lu_comme: luComme });
}

function trapResult<T>(part: QPart, luComme: string | null, matches: (value: T) => boolean,
  reader: (text: string) => T): PartResult {
  for (const trap of part.pieges) {
    let value: T;
    try {
      value = reader(trap.reponse);
    } catch (error) {
      if (error instanceof ParseError || error instanceof PyValueError) continue;   // broken trap: content defect
      throw error;
    }
    if (matches(value)) return wrong(part, luComme, trap.erreur, trap.retour_md);
  }
  return wrong(part, luComme, null, null);
}

function gradeQcm(part: QPart, raw: RawAnswer): PartResult {
  if (typeof raw === 'string') return result(part, 'invalide', { feedback: 'Choisis une option dans la liste.' });
  const chosen = new Set(raw);
  if ([...chosen].some((index) => index >= part.choix.length)) {
    return result(part, 'invalide', { feedback: 'Option inconnue : choisis dans la liste.' });
  }
  if (part.type === 'qcm') {
    if (chosen.size !== 1) return result(part, 'invalide', { feedback: 'Choisis une seule réponse.' });
    const choice = part.choix[[...chosen][0]!]!;
    if (choice.correct) return result(part, 'correct');
    return wrong(part, null, choice.erreur, choice.retour_md);
  }
  const expected = new Set<number>();
  part.choix.forEach((choice, index) => {
    if (choice.correct) expected.add(index);
  });
  if (chosen.size === expected.size && [...chosen].every((index) => expected.has(index))) {
    return result(part, 'correct');
  }
  return wrong(part, null, null, null);
}

/** '3 avant 1' (ranks in the right order, from 1): the student puts element 3 before element 1. */
function orderTrap(part: QPart, text: string): [number, number] {
  const found = /^([1-9]) avant ([1-9])$/.exec(pyStrip(text));
  if (found === null) throw new ParseError('écris deux rangs du bon ordre, par exemple « 3 avant 1 »');
  const [first, second] = [Number(found[1]), Number(found[2])];
  if (Math.max(first, second) > part.choix.length || first <= second) throw new ParseError('rangs impossibles');
  return [first - 1, second - 1];
}

/** grading.right_orders: the order written, then those of `acceptees` ('1,0,2,3'), for lines of code that can be swapped. */
export function rightOrders(part: QPart): number[][] {
  const written = part.choix.map((_, k) => k);
  return [written, ...part.acceptees.map((text) => {
    const order = /^[0-9](?:,[0-9])*$/.test(text) ? text.split(',').map(Number) : [];
    if ([...order].sort((a, b) => a - b).join() !== written.join()) throw new ParseError(`ordre « ${text} » illisible`);
    return order;
  })];
}

/** The right order nearest to the one given: what the lines at their place are counted, and shown, against. */
export function nearestOrder(part: QPart, raw: readonly number[]): number[] {
  const at = (order: readonly number[]): number => order.filter((element, place) => element === raw[place]).length;
  return rightOrders(part).reduce((best, order) => (at(order) > at(best) ? order : best));
}

function gradeOrdre(part: QPart, raw: RawAnswer): PartResult {
  const count = part.choix.length;
  if (typeof raw === 'string' || raw.length !== count || [...raw].sort((a, b) => a - b).some((element, place) => element !== place)) {
    return result(part, 'invalide', { feedback: 'Réponse illisible : chaque élément a une place, une seule.' });
  }
  const right = content(() => nearestOrder(part, raw));
  const placed = raw.filter((element, place) => element === right[place]).length;
  if (placed === count) return result(part, 'correct');
  const trapped = trapResult(part, null, ([first, second]: [number, number]) => raw.indexOf(first) < raw.indexOf(second),
    (text) => orderTrap(part, text));
  if (trapped.error_tag !== null) return trapped;
  return wrong(part, null, null, placed === 0 ? 'Aucun élément n\'est encore à sa place.'
    : placed === 1 ? `Un seul élément sur ${count} est à sa place.` : `${placed} éléments sur ${count} sont à leur place.`);
}

/** [value, LaTeX as read] of a number typed for this part; a probability is read in its three writings. */
function readNombre(part: QPart, raw: string): [Fraction, string] {
  if (part.forme === PROBABILITE) return mp.parseProbability(raw);
  const value = mp.parseNumber(raw, part.unite);
  return [value, numberLatex(value, part.unite)];
}

function gradeNombre(part: QPart, raw: string): PartResult {
  if (part.forme && part.forme !== PROBABILITE) {
    throw new ContentDefect(`forme inconnue pour un nombre : ${part.forme}`);
  }
  const key = content(() => readNombre(part, part.reponse ?? '')[0]);
  const tol = tolerance(part);
  const [value, luComme] = readNombre(part, raw);
  if (value.sub(key).abs().cmp(tol) <= 0) return result(part, 'correct', { lu_comme: luComme });
  if (part.unite === '%' && Fraction.int(100).mul(value).sub(key).abs().cmp(tol) <= 0) {
    return wrong(part, luComme, TAG_PERCENT, FEEDBACK[TAG_PERCENT]!);
  }
  let trapped = trapResult(part, luComme, (trap: Fraction) => value.sub(trap).abs().cmp(tol) <= 0,
    (text) => readNombre(part, text)[0]);
  if (trapped.error_tag === null) trapped = nearTrap(part, value, luComme);
  if (trapped.error_tag === null && part.forme === PROBABILITE) {
    const hundred = Fraction.int(100);
    if (value.sub(hundred.mul(key)).abs().cmp(hundred.mul(tol)) <= 0) {
      return wrong(part, luComme, TAG_PERCENT_SIGN, FEEDBACK[TAG_PERCENT_SIGN]!);
    }
    if (value.cmp(Fraction.int(0)) < 0 || value.cmp(Fraction.int(1)) > 0) {
      return wrong(part, luComme, TAG_NOT_PROBABILITY, FEEDBACK[TAG_NOT_PROBABILITY]!);
    }
  }
  return trapped;
}

/** The first trap whose own `tolerance` holds the answer: 0,3, 0,33 and 0,333 are the same error. Read after the
 * exact traps, so that a wide one never hides a precise one. */
function nearTrap(part: QPart, value: Fraction, luComme: string | null): PartResult {
  for (const trap of part.pieges) {
    if (trap.tolerance === undefined) continue;
    let found: boolean;
    try {
      const reach = mp.parseNumber(trap.tolerance).abs();
      found = value.sub(readNombre(part, trap.reponse)[0]).abs().cmp(reach) <= 0;
    } catch (error) {
      if (error instanceof ParseError || error instanceof PyValueError) continue;   // broken trap: content defect
      throw error;
    }
    if (found) return wrong(part, luComme, trap.erreur, trap.retour_md);
  }
  return wrong(part, luComme, null, null);
}

function gradeFraction(part: QPart, raw: string): PartResult {
  const [keyP, keyQ] = content(() => mp.parseFraction(part.reponse ?? ''));
  if (!(part.forme === null || part.forme === '' || part.forme === 'irreductible' || part.forme === 'libre')) {
    throw new ContentDefect(`forme inconnue pour une fraction : ${part.forme}`);
  }
  const [p, q] = mp.parseFraction(raw);
  const value = Fraction.of(p, q);
  const luComme = mp.fractionToLatex(p, q);
  if (value.equals(Fraction.of(keyP, keyQ))) {
    if (part.forme === 'libre' || gcd(p, q) === 1n) return result(part, 'correct', { lu_comme: luComme });
    return wrong(part, luComme, TAG_FRACTION_REDUCIBLE, FEEDBACK[TAG_FRACTION_REDUCIBLE]!);
  }
  return trapResult(part, luComme, (trap: Fraction) => trap.equals(value),
    (text) => {
      const [tp, tq] = mp.parseFraction(text);
      return Fraction.of(tp, tq);
    });
}

/** The form error of an answer equal to the key: the first step still missing. */
function formTag(node: mp.Node, forme: string): string {
  if (forme === 'reduite' && !mp.checkForm(node, 'developpee')) return 'forme:developpee_attendue';
  if (forme === 'factorisee' && mp.isProduct(node)) return 'forme:factorisation_incomplete';
  return `forme:${forme}_attendue`;
}

function floatValue(node: mp.Node): number {
  return mp.evaluate(node, null, false) as number;
}

/** Two expressions without a letter whose values differ by `reach` at most ('ln(2)/ln(1,05)' and '14,2'). */
function sameValue(a: mp.Node, b: mp.Node, reach: Fraction): boolean {
  if (reach.isZero() || mp.freeVariables(a).size > 0 || mp.freeVariables(b).size > 0) return false;
  try {
    return Math.abs(floatValue(a) - floatValue(b)) <= reach.toFloat();
  } catch (error) {
    if (error instanceof mp.EvalError) return false;
    throw error;
  }
}

/** The same tree with ln and log exchanged, and whether one of them was there. */
function otherLog(node: mp.Node): [mp.Node, boolean] {
  if (node.kind === 'num' || node.kind === 'var' || node.kind === 'const') return [node, false];
  const [a, inA] = otherLog(node.a);
  if (node.kind === 'neg') return [{ ...node, a }, inA];
  if (node.kind === 'call') {
    const func = node.func === 'ln' ? 'log' : node.func === 'log' ? 'ln' : node.func;
    return [{ ...node, func, a }, inA || func !== node.func];
  }
  const [b, inB] = otherLog(node.b);
  return [{ ...node, a, b }, inA || inB];
}

/** A decimal typed where the key is not one: 0,69 for ln(2). */
function isRounded(node: mp.Node, key: mp.Node): boolean {
  const number = node.kind === 'neg' ? node.a : node;
  if (number.kind !== 'num' || !number.decimal || mp.isExact(key) || mp.freeVariables(key).size > 0) return false;
  try {
    const exact = floatValue(key);
    return Math.abs(floatValue(node) - exact) <= APPROXIMATE * Math.abs(exact);
  } catch (error) {
    if (error instanceof mp.EvalError) return false;
    throw error;
  }
}

function gradeExpression(part: QPart, raw: string, seed: string): PartResult {
  const variables = [...part.variables];
  const key = content(() => mp.parseExpression(part.reponse ?? '', variables));
  const forme = part.forme || 'libre';
  if (!FORMES_EXPRESSION.includes(forme)) {
    throw new ContentDefect(`forme inconnue pour une expression : ${forme}`);
  }
  const tol = tolerance(part);
  const node = mp.parseExpression(raw, variables);
  const luComme = mp.toLatex(node);
  const same = (other: mp.Node) => mp.equivalent(node, other, variables, seed) || sameValue(node, other, tol);
  if (same(key)) {
    if (mp.checkForm(node, forme)) return result(part, 'correct', { lu_comme: luComme });
    const tag = formTag(node, forme);
    return wrong(part, luComme, tag, FEEDBACK[tag] ?? null);
  }
  const trapped = trapResult(part, luComme, same, (text) => mp.parseExpression(text, variables));
  if (trapped.error_tag !== null) return trapped;
  const tag = usualError(node, key, variables, tol, seed);
  return tag === null ? trapped : wrong(part, luComme, tag, FEEDBACK[tag]!);
}

/** The tag of a rounded value of the key, or of ln typed for log; null otherwise. */
function usualError(node: mp.Node, key: mp.Node, variables: readonly string[], tol: Fraction, seed: string): string | null {
  if (isRounded(node, key)) return tol.isZero() ? TAG_EXACT : TAG_ROUNDING;   // a tolerance: a rounded value is asked for
  const [other, swapped] = otherLog(node);
  return swapped && mp.equivalent(other, key, variables, seed) ? TAG_LOG : null;
}

// A vector, a matrix, a line, a limit (objects.ts): read, compared with the key, then with the pièges.

type ObjectValue =
  | { readonly kind: 'vecteur'; readonly cells: mo.Vector }
  | { readonly kind: 'matrice'; readonly rows: mo.Matrix; readonly cells: mo.Vector }
  | { readonly kind: 'droite'; readonly line: mo.Line }
  | { readonly kind: 'limite'; readonly limit: mo.Limit };

function isObject(part: QPart): boolean {
  return OBJECT_TYPES.includes(part.type) || (part.type === 'expression' && part.forme === LIMITE);
}

/** The letters an answer may use; the equation of a line has at least x and y. */
function objectVariables(part: QPart): readonly string[] {
  return part.type === 'droite' && part.variables.length < 2 ? mo.LINE_VARIABLES : part.variables;
}

/** [value, LaTeX as read] of a vector, a matrix, the equation of a line or a limit. */
function readObject(part: QPart, raw: string): [ObjectValue, string] {
  const variables = objectVariables(part);
  if (part.type === 'vecteur') {
    const cells = mo.parseVector(raw, variables);
    return [{ kind: 'vecteur', cells }, mo.vectorToLatex(cells)];
  }
  if (part.type === 'matrice') {
    const rows = mo.parseMatrix(raw, variables);
    return [{ kind: 'matrice', rows, cells: rows.flat() }, mo.matrixToLatex(rows)];
  }
  if (part.type === 'droite') {
    const line = mo.parseLine(raw, variables);
    return [{ kind: 'droite', line }, mo.lineToLatex(line)];
  }
  const limit = mo.parseLimit(raw, variables);
  return [{ kind: 'limite', limit }, mo.limitToLatex(limit)];
}

function sameCells(part: QPart, a: mo.Vector, b: mo.Vector, seed: string): boolean {
  const variables = objectVariables(part);
  const tol = tolerance(part);
  return a.length === b.length
    && a.every((x, k) => mp.equivalent(x, b[k]!, variables, seed) || sameValue(x, b[k]!, tol));
}

function sameObject(part: QPart, a: ObjectValue, b: ObjectValue, seed: string): boolean {
  if (a.kind === 'vecteur' && b.kind === 'vecteur') {
    return part.forme === COLINEAIRE ? mo.collinear(a.cells, b.cells, objectVariables(part), seed) : sameCells(part, a.cells, b.cells, seed);
  }
  if (a.kind === 'matrice' && b.kind === 'matrice') return a.rows.length === b.rows.length && sameCells(part, a.cells, b.cells, seed);
  if (a.kind === 'droite' && b.kind === 'droite') return mo.linesEqual(a.line, b.line);
  if (a.kind !== 'limite' || b.kind !== 'limite') return false;
  if (typeof a.limit === 'string' || typeof b.limit === 'string') return a.limit === b.limit;      // an infinity, no limit
  return sameCells(part, [a.limit], [b.limit], seed);
}

/** The tag of an error that the reading alone shows: a size, a power of x, a rounded value. */
function objectError(part: QPart, value: ObjectValue, key: ObjectValue, seed: string): string | null {
  const variables = objectVariables(part);
  const tol = tolerance(part);
  if (value.kind === 'droite') return value.line.coefficients === null ? TAG_NOT_A_LINE : null;
  if (value.kind === 'limite') {
    if (typeof value.limit === 'string' || key.kind !== 'limite' || typeof key.limit === 'string') return null;
    return usualError(value.limit, key.limit, variables, tol, seed);
  }
  if (value.kind === 'vecteur' && key.kind === 'vecteur') {
    if (value.cells.length !== key.cells.length) return TAG_VECTOR_SIZE;
    if (part.forme === COLINEAIRE) return mo.isZeroVector(value.cells, variables, seed) ? TAG_ZERO_VECTOR : null;
  } else if (value.kind === 'matrice' && key.kind === 'matrice') {
    if (value.rows.length !== key.rows.length || value.rows[0]!.length !== key.rows[0]!.length) return TAG_MATRIX_SIZE;
  } else return null;
  let rounded = false;
  for (const [k, cell] of value.cells.entries()) {
    const expected = key.cells[k]!;
    if (sameCells(part, [cell], [expected], seed)) continue;
    if (!isRounded(cell, expected)) return null;
    rounded = true;
  }
  if (!rounded) return null;
  return tol.isZero() ? TAG_EXACT : TAG_ROUNDING;
}

function gradeObject(part: QPart, raw: string, seed: string): PartResult {
  if (part.type !== 'expression' && part.forme && !OBJECT_FORMS[part.type]!.includes(part.forme)) {
    throw new ContentDefect(`forme inconnue pour le type ${part.type} : ${part.forme}`);
  }
  const key = content(() => readObject(part, part.reponse ?? ''))[0];
  tolerance(part);                                             // an unreadable one is a content defect
  const [value, luComme] = readObject(part, raw);
  if (sameObject(part, value, key, seed)) {
    if (value.kind === 'droite' && part.forme === REDUITE && !mo.isReducedLine(value.line)) {
      return wrong(part, luComme, TAG_LINE_FORM, FEEDBACK[TAG_LINE_FORM]!);
    }
    return result(part, 'correct', { lu_comme: luComme });
  }
  const trapped = trapResult(part, luComme, (trap: ObjectValue) => sameObject(part, value, trap, seed),
    (text) => readObject(part, text)[0]);
  if (trapped.error_tag !== null) return trapped;
  const tag = objectError(part, value, key, seed);
  return tag === null ? trapped : wrong(part, luComme, tag, FEEDBACK[tag]!);
}

/** [set, LaTeX as read] of an answer: a solution set, or the numbers of the lines chosen (forme = 'numeros'). */
function readEnsemble(part: QPart, raw: string): [mp.SolutionSet, string] {
  if (part.forme !== NUMEROS) {
    const solution = mp.parseSet(raw);
    return [solution, mp.setToLatex(solution)];
  }
  let most = 9;
  try {
    mp.parseLabels(part.reponse ?? '', most);
  } catch (error) {
    if (!(error instanceof ParseError)) throw error;
    most = 99;
  }
  const labels = mp.parseLabels(raw, most);
  return [labels, mp.labelsToLatex(labels)];
}

function gradeEnsemble(part: QPart, raw: string): PartResult {
  if (part.forme && part.forme !== NUMEROS) throw new ContentDefect(`forme inconnue pour un ensemble : ${part.forme}`);
  const key = content(() => readEnsemble(part, part.reponse ?? ''))[0];
  const [solution, luComme] = readEnsemble(part, raw);
  if (mp.setsEqual(solution, key)) return result(part, 'correct', { lu_comme: luComme });
  return trapResult(part, luComme, (trap: mp.SolutionSet) => mp.setsEqual(solution, trap), (text: string) => readEnsemble(part, text)[0]);
}

/** What two answers of a `texte` part have in common when they are the same answer. */
function texteForm(part: QPart, text: string): string {
  if (part.forme === SORTIE) return outputForm(text);
  return part.strict ? strictForm(text) : fold(text);
}

const texteMatches = (part: QPart, answer: string, candidate: string): boolean => texteForm(part, answer) === texteForm(part, candidate);

function gradeTexte(part: QPart, raw: string): PartResult {
  if (part.acceptees.length === 0) throw new ContentDefect('aucune réponse acceptée');
  if (pyLen(pyStrip(raw)) > RULES.MAX_ANSWER_CHARS) {
    return result(part, 'invalide', { feedback: `Réponse trop longue : ${RULES.MAX_ANSWER_CHARS} caractères au plus.` });
  }
  if (part.acceptees.some((accepted) => texteMatches(part, raw, accepted))) return result(part, 'correct');
  for (const trap of part.pieges) {
    if (texteMatches(part, raw, trap.reponse)) return wrong(part, null, trap.erreur, trap.retour_md);
  }
  if (part.forme === SORTIE) {
    const typed = raw.replace(/([0-9]),(?=[0-9])/g, '$1.');
    if (part.acceptees.some((accepted) => texteMatches(part, typed, accepted))) return result(part, 'invalide', { feedback: DECIMAL_COMMA_MESSAGE });
  }
  return wrong(part, null, null, null);
}

/** A `code` part without any lab run (the browser grader never receives runs): Python's verdict. */
function gradeCode(part: QPart): PartResult {
  return result(part, 'vide', { feedback: 'Aucune exécution de ce lab n\'est enregistrée.' });
}

/** A program from the verdict of academy/lab/epreuve.py: only « juste » and « faux » count as a try. The feedback is the question
 * of the typical mistake recognised, else that of the first failed test. */
function gradeProgramme(part: QPart, programme: Programme, verdict: Verdict | undefined): PartResult {
  if (verdict === undefined) return result(part, 'en_attente');
  if (verdict.etat === 'juste') return result(part, 'correct');
  if (verdict.etat !== 'faux') {
    return result(part, 'invalide', { feedback: verdict.etat === 'consigne' ? programme.interdit[verdict.regle]!.message_md : null });
  }
  const trap = verdict.piege === null ? null : programme.pieges[verdict.piege]!;
  return trap === null ? wrong(part, null, null, programme.tests[verdict.rate]!.message_md) : wrong(part, null, trap.erreur, trap.retour_md);
}

export interface GradePartOptions {
  seed: string;
  verdict?: Verdict;             // a program written in the app: what src/python/ said of it; without it, the part waits
}

/** Grade one atomic part with the rules of §4.2; never throws on student input. */
export function gradePart(part: QPart, raw: RawAnswer | null, opts: GradePartOptions): PartResult {
  if (part.type === 'ouverte') return result(part, 'en_attente');
  if (part.type === 'code' && part.programme) {
    try {
      return gradeProgramme(part, part.programme, opts.verdict);
    } catch {
      return result(part, 'invalide', { feedback: CONTENT_DEFECT_MESSAGE });      // a verdict that does not match the question
    }
  }
  if (part.type === 'code') return gradeCode(part);
  let answer: RawAnswer | null;
  try {
    answer = normalizeRaw(raw);
  } catch {
    return result(part, 'invalide', { feedback: 'Réponse illisible.' });
  }
  if (answer === null) return result(part, 'ne_sait_pas');
  if (isEmpty(answer)) return result(part, 'vide');
  try {
    if (CHOICE_TYPES.includes(part.type)) return gradeQcm(part, answer);
    if (part.type === ORDER_TYPE) return gradeOrdre(part, answer);
    if (typeof answer !== 'string') {
      return result(part, 'invalide', { feedback: 'Réponse illisible : du texte est attendu.' });
    }
    if (isObject(part)) return gradeObject(part, answer, opts.seed);
    switch (part.type) {
      case 'nombre':
        return gradeNombre(part, answer);
      case 'fraction':
        return gradeFraction(part, answer);
      case 'expression':
        return gradeExpression(part, answer, opts.seed);
      case 'ensemble':
        return gradeEnsemble(part, answer);
      case 'texte':
        return gradeTexte(part, answer);
      default:
        return result(part, 'invalide', { feedback: CONTENT_DEFECT_MESSAGE });
    }
  } catch (error) {
    if (error instanceof ParseError) return result(part, 'invalide', { feedback: error.message_fr });
    if (error instanceof ContentDefect) return result(part, 'invalide', { feedback: CONTENT_DEFECT_MESSAGE });
    return result(part, 'invalide', { feedback: 'Réponse illisible.' });   // last resort (§4.3)
  }
}

/** Item status from its parts (§4.3); an exercise leaves its `ouverte` parts out. */
export function combineStatus(results: readonly PartResult[], exercise = false): Status {
  const considered = results.filter((r) => r.auto || !exercise);
  if (considered.some((r) => r.status === 'invalide')) return 'invalide';
  if (considered.some((r) => r.status === 'en_attente')) return 'en_attente';
  const auto = considered.filter((r) => r.auto);
  if (auto.length === 0) return 'vide';
  if (auto.every((r) => r.status === 'correct')) return 'correct';
  if (auto.every((r) => r.status === 'vide')) return 'vide';
  if (auto.every((r) => r.status === 'ne_sait_pas' || r.status === 'vide')) return 'ne_sait_pas';
  return 'incorrect';
}

/** Grade every part of a question; answers are keyed by part id ('' for an atomic question). A part
 * missing from `answers` is 'vide'; null is 'ne_sait_pas'. `verdict`: that of the program of a `code` question. */
export function grade(question: Question, answers: Answers, verdict?: Verdict): GradeResult {
  const given: Answers = answers !== null && typeof answers === 'object' && !Array.isArray(answers) ? answers : {};
  const results = question.parts.map((part) => {
    const raw = Object.prototype.hasOwnProperty.call(given, part.id) ? given[part.id]! : '';
    return gradePart(part, raw === undefined ? '' : raw, { seed: partSeed(question.id, part.id), ...(verdict ? { verdict } : {}) });
  });
  const exercise = question.usage === 'exercice';
  const counted = results.filter((r) => r.auto || !exercise);
  return {
    item_id: question.id,
    status: combineStatus(results, exercise),
    awarded: counted.reduce((sum, r) => sum + r.awarded, 0),
    points: counted.reduce((sum, r) => sum + r.points, 0),
    parts: results,
  };
}

/** Ids of the typed auto-graded parts that are 'vide' or 'invalide' (code and ouverte left out):
 * such a submission is not a try (§5.6, message NOT_A_TRY_MESSAGE). */
export function incompleteParts(question: Question, graded: GradeResult): string[] {
  const typed = new Set(question.parts.filter((p) => p.type !== 'code' && p.type !== 'ouverte').map((p) => p.id));
  return graded.parts.filter((r) => typed.has(r.part_id) && (r.status === 'vide' || r.status === 'invalide'))
    .map((r) => r.part_id);
}

// --- Preview and key text ------------------------------------------------------------------------------

function setNote(solution: mp.SolutionSet): string {
  const [points, intervals] = mp.setCounts(solution);
  const words: string[] = [];
  if (points) words.push(`${points} élément` + (points > 1 ? 's' : ''));
  if (intervals) words.push(`${intervals} intervalle` + (intervals > 1 ? 's' : ''));
  return words.length > 0 ? words.join(', ') : 'ensemble vide';
}

/** The « Lu comme » LaTeX of a typed answer and its note; throws ParseError (message_fr) when unreadable. */
export function preview(part: QPart, raw: string): Preview {
  if (typeof raw !== 'string' || !pyStrip(raw)) return { latex: '', note: '' };
  if (part.type === 'nombre') return { latex: readNombre(part, raw)[1], note: '' };
  if (part.type === 'fraction') {
    const [p, q] = mp.parseFraction(raw);
    return { latex: mp.fractionToLatex(p, q), note: '' };
  }
  if (isObject(part)) return { latex: readObject(part, raw)[1], note: '' };
  if (part.type === 'expression') return { latex: mp.toLatex(mp.parseExpression(raw, [...part.variables])), note: '' };
  if (part.type === 'ensemble') {
    const [solution, latex] = readEnsemble(part, raw);
    return { latex, note: part.forme === NUMEROS ? '' : setNote(solution) };
  }
  return { latex: '', note: '' };
}

/** preview() that never throws: { ok: false, message } carries the French reading error. */
export function previewSafe(part: QPart, raw: string):
  ({ ok: true } & Preview) | { ok: false; message: string } {
  try {
    return { ok: true, ...preview(part, raw) };
  } catch (error) {
    if (error instanceof ParseError) return { ok: false, message: error.message_fr };
    return { ok: false, message: 'Réponse illisible.' };
  }
}

/** ' (environ $14{,}2067$, à $0{,}05$ près)' for an expression that accepts a rounded value. */
function valueNote(part: QPart): string {
  const tol = mp.parseNumber(part.tolerance || '0').abs();
  if (tol.isZero()) return '';
  try {
    const value = floatToFraction(floatValue(mp.parseExpression(part.reponse ?? '', [...part.variables])));
    return ` (environ $${mp.shortDecimal(value)[0]}$, à $${mp.numberToLatex(tol)}$ près)`;
  } catch (error) {
    if (error instanceof mp.EvalError) return '';
    throw error;
  }
}

function objectKeyText(part: QPart): string {
  const [value, latex] = readObject(part, part.reponse ?? '');
  const label = OBJECT_LABELS[part.forme ?? ''];
  const text = `$${latex}$` + (label === undefined ? '' : ` (${label})`);
  if (value.kind === 'limite') return typeof value.limit === 'string' ? text : text + valueNote(part);
  if (value.kind === 'droite') return text;
  const tol = mp.parseNumber(part.tolerance || '0').abs();
  return text + (tol.isZero() ? '' : ` (chaque nombre à $${mp.numberToLatex(tol)}$ près)`);
}

/** Human-readable key of a part (grading.key_text), shown once the correction is released. For an
 * `ouverte` part Python lists the grid criteria, which the web question does not carry: '' here. */
export function keyText(part: QPart): string {
  try {
    if (CHOICE_TYPES.includes(part.type)) {
      const texts = part.choix.filter((choice) => choice.correct).map((choice) => choice.texte_md);
      return texts.length > 0 ? texts.join(' ; ') : '(aucune option correcte)';
    }
    if (part.type === ORDER_TYPE) return part.choix.map((choice, k) => `${k + 1}. ${choice.texte_md}`).join(' ; ');
    if (part.type === 'nombre') {
      let text = `$${readNombre(part, part.reponse ?? '')[1]}$`;
      if (part.unite && part.unite !== '%') text += ` ${part.unite}`;
      const tol = mp.parseNumber(part.tolerance || '0').abs();
      if (!tol.isZero()) text += ` (à $${mp.numberToLatex(tol)}$ près)`;
      return text;
    }
    if (part.type === 'fraction') {
      const [p, q] = mp.parseFraction(part.reponse ?? '');
      return `$${mp.fractionToLatex(p, q)}$`;
    }
    if (isObject(part)) return objectKeyText(part);
    if (part.type === 'expression') {
      let text = `$${mp.toLatex(mp.parseExpression(part.reponse ?? '', [...part.variables]))}$`;
      if (part.forme && part.forme !== 'libre') text += ` (${FORM_LABELS[part.forme] ?? part.forme})`;
      return text + valueNote(part);
    }
    if (part.type === 'ensemble') return `$${readEnsemble(part, part.reponse ?? '')[1]}$`;
    if (part.type === 'texte') return part.acceptees.join(' ou ');
    if (part.type === 'code' && part.programme) return `\`\`\`python\n${part.programme.corrige}\`\`\``;
    if (part.type === 'code') return `Lab ${part.lab ?? 'None'} : tous les tests réussis.`;
    if (part.type === 'ouverte') return '';
  } catch (error) {
    if (!(error instanceof ParseError)) throw error;
  }
  return part.reponse || '';
}
