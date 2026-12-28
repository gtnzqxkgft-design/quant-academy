// « invalid syntax »: Python only gives the line. What a beginner most often wrote there is found again here, sign by sign, and
// becomes a question about that very sign (erreurs.ts). Never a verdict: Python has already refused the line.

import { dire, type Piece } from './dire';
import { TROU } from './texte';

/** Words and signs of a line. `espace`: a space comes before it. */
interface Mot { genre: 'nombre' | 'nom' | 'texte' | 'signe'; mot: string; espace: boolean }

const N = '\u202f';
const LEXIQUE = /(?<texte>[rbfuRBFU]{0,2}(?:"[^"]*"|'[^']*'))|(?<nombre>\d[\d_]*(?:\.\d+)*\.?)|(?<nom>[\p{L}_][\p{L}\p{M}\d_]*)|(?<signe>\*\*|\/\/|[=<>!]=|[-+*/%]=|\S)/gu;

export function mots(line: string): Mot[] {
  const found: Mot[] = [];
  let end = 0;
  for (const match of line.matchAll(LEXIQUE)) {
    const groups = match.groups!;
    const genre = (['texte', 'nombre', 'nom', 'signe'] as const).find((name) => groups[name] !== undefined)!;
    if (genre === 'signe' && match[0] === '#') break;
    found.push({ genre, mot: match[0], espace: match.index > end });
    end = match.index + match[0].length;
  }
  return found;
}

const RESERVES = new Set(['False', 'None', 'True', 'and', 'as', 'assert', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if',
  'import', 'in', 'is', 'lambda', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']);
/** The names of Python that a beginner writes: the only ones worth comparing his own with. */
export const CONNUS = new Set(['print', 'range', 'len', 'round', 'int', 'float', 'str', 'sum', 'min', 'max', 'abs', 'list', 'dict', 'set', 'sorted', 'input', 'type', 'enumerate', 'zip', 'open', 'True', 'False', 'None']);
const COMMUNS = new Set(['print', 'range', 'len', 'round', 'int', 'float', 'str', 'sum', 'input', 'True', 'False', 'None']);
/** French words that stand for a sign. */
const OPERATIONS: Readonly<Record<string, string>> = {
  et: 'une addition', plus: 'une addition', moins: 'une soustraction', fois: 'une multiplication', x: 'une multiplication', X: 'une multiplication', sur: 'une division',
};

/** The names to which the program gives a value, and the first line that does: « loyer = », « for x in », « def f(a, b) », « import math ». */
export function nomsDonnes(source: string): Map<string, number> {
  const given = new Map<string, number>();
  source.split('\n').forEach((line, k) => {
    const all = mots(line);
    const add = (part: Mot[]) => { for (const { genre, mot } of part) if (genre === 'nom' && !given.has(mot)) given.set(mot, k + 1); };
    const at = (word: string) => all.findIndex(({ mot }) => mot === word);
    const equal = at('=');
    if (equal > 0 && all.slice(0, equal).every(({ genre, mot }) => genre === 'nom' || mot === ',')) add(all.slice(0, equal));
    if (['def', 'import', 'from', 'class'].includes(all[0]?.mot ?? '')) add(all.slice(1));
    if (at('for') >= 0 && at('in') > at('for')) add(all.slice(at('for') + 1, at('in')));
    if (at('as') >= 0) add(all.slice(at('as') + 1, at('as') + 2));
  });
  return given;
}

/** Letters only, small and without accents: « Loyer » and « loyer », « hôtel » and « hotel » are the same word. */
const nu = (name: string): string => name.normalize('NFD').replace(/[\p{M}_\d]/gu, '').toLowerCase().replace(/s$/, '');

/** The name of the program, or of Python, that this one was probably meant to be. */
export function nomProche(name: string, source: string, python: string | undefined): string | null {
  const given = [...nomsDonnes(source).keys()].filter((other) => other !== name);
  if (python !== undefined && (given.includes(python) || COMMUNS.has(python))) return python;
  return given.find((other) => nu(other) === nu(name)) ?? [...COMMUNS].find((word) => nu(word) === nu(name)) ?? null;
}

const valeur = (one: Mot | undefined): boolean => one !== undefined && (one.genre === 'nombre' || one.genre === 'texte' || (one.genre === 'nom' && !RESERVES.has(one.mot)));
const OPERATEURS = ['+', '-', '*', '/', '**', '//', '%'];

/** What the line probably meant, as a question. null: nothing known. */
export function ligneDite(source: string, number: number): Piece[] | null {
  const line = source.split('\n')[number - 1];
  if (line === undefined) return null;
  const all = mots(line);
  const known = nomsDonnes(source);
  const isKnown = (one: Mot): boolean => known.has(one.mot) || CONNUS.has(one.mot);
  const inParentheses = all.findIndex(({ mot }) => mot === '(');
  if (all.length === 0) return null;

  if (all[0]!.mot === '=') return dire`La ligne commence par ${'='}. Sous quel nom ranges-tu ce qui suit\u202f?`;
  if (all.at(-1)!.mot === '=') return dire`Il n'y a rien à droite de ${'='}. Que veux-tu ranger, et sous quel nom\u202f?`;
  if (all.filter(({ mot }, k) => mot === 'print' && all[k + 1]?.mot === '(').length > 1) return dire`Il y a deux ${'print'} sur cette ligne. Combien d'actions Python attend-il par ligne\u202f?`;

  for (let k = 0; k < all.length; k += 1) {
    const [before, one, next] = [all[k - 1], all[k]!, all[k + 1]];
    if (one.genre === 'nombre' && (one.mot.match(/\./g)?.length ?? 0) > 1) return dire`Dans ${one.mot}, il y a deux points. En Python, le point ne marque que les décimales\u202f: que deviennent ceux des milliers\u202f?`;
    if (one.mot === '=' && inParentheses >= 0 && k > inParentheses && all[0]!.mot === 'print') return dire`Dans les parenthèses de ${'print'}, Python fait le calcul lui-même. À quoi sert le signe ${'='} ici\u202f?`;
    if (one.mot === '%' && before?.genre === 'nombre' && !valeur(next) && next?.mot !== '(') return dire`En Python, ${'%'} ne veut pas dire « pour cent ». Par quel nombre à virgule remplacer ${`${before.mot} %`}\u202f?`;
    if (one.mot === '*' && next?.mot === '*' && next.espace) return ['Une espace sépare les deux étoiles. Comment Python écrit-il une puissance\u202f?'];
    if (one.mot === 'print' && next !== undefined && ['[', '{', '<'].includes(next.mot)) return dire`Après ${'print'}, Python attend un autre signe que ${next.mot}. Lequel\u202f?`;
    if (OPERATEURS.includes(one.mot) && (next === undefined || [')', ',', '*', '/'].includes(next.mot))) return dire`Il manque une valeur après ${one.mot}. Avec quoi veux-tu calculer\u202f?`;
    if (['*', '/', '**', '%'].includes(one.mot) && !valeur(before) && ![')', ']', '}'].includes(before?.mot ?? '')) return dire`Il manque une valeur avant ${one.mot}. Avec quoi veux-tu calculer\u202f?`;
    if (next === undefined || !(valeur(one) || one.mot === ')') || !valeur(next) || next.mot === TROU) continue;

    // Two values side by side, without a sign between them.
    const word = [one, next].find(({ genre, mot }) => genre === 'nom' && OPERATIONS[mot] !== undefined && !known.has(mot));
    if (word !== undefined && (k > 0 || next === word)) return dire`Python prend ${word.mot} pour un nom. Quel signe écrit `.concat(`${OPERATIONS[word.mot]!}${N}?`);
    if (/^[fF]$/.test(one.mot) && next.genre === 'texte') return dire`La lettre ${'f'} doit toucher le guillemet. Qu'y a-t-il entre les deux\u202f?`;
    if (one.genre === 'nombre' && next.genre === 'nombre') return dire`Entre ${one.mot} et ${next.mot}, il n'y a qu'une espace. Est-ce un seul nombre, ou manque-t-il un signe\u202f?`;
    if (one.genre === 'texte' && next.genre === 'nom' && !isKnown(next) && all.slice(k + 2).some(({ genre }) => genre === 'texte')) {
      return dire`Python croit que le texte se ferme juste avant ${next.mot}. Quels guillemets sont en trop\u202f?`;
    }
    if (all[k + 2]?.mot === '=' && one.genre === 'nom' && next.genre === 'nom' && k === 0) return dire`Avant ${'='}, Python attend un seul nom, sans espace. Comment écrire ${`${one.mot} ${next.mot}`} en un seul morceau\u202f?`;
    if (k === 0 && one.genre === 'nom' && !CONNUS.has(one.mot) && next.genre !== 'nom') return dire`Entre ${one.mot} et ${next.mot}, il manque un signe. Lequel range une valeur sous un nom\u202f?`;
    if (one.genre === 'texte' && next.genre === 'texte') continue;
    if (one.genre === 'nombre' && next.genre === 'nom' && !isKnown(next)) return dire`Python calcule sans unité\u202f: il ne comprend pas ${next.mot}. À quel endroit ce mot serait-il seulement affiché\u202f?`;
    if (one.genre === 'nom' && next.genre === 'nom' && !(isKnown(one) && isKnown(next))) {
      let last = k + 1;
      while (all[last + 1]?.genre === 'nom' && !isKnown(all[last + 1]!)) last += 1;
      const words = all.slice(k, last + 1).map(({ mot }) => mot);
      const whole = nomProche(words.join(''), source, undefined);
      if (whole !== null) return dire`Python lit plusieurs noms dans ${words.join(' ')}. Compare avec celui que tu as créé\u202f: ${whole}.`;
      return dire`Python prend ${words.join(' ')} pour des noms. À quoi reconnaît-il un texte\u202f?`;
    }
    if (one.genre === 'texte' || next.genre === 'texte') return dire`Il manque un signe entre ${one.mot} et ${next.mot}. Lequel sépare deux choses à afficher\u202f?`;
    return dire`Il manque un signe entre ${one.mot} et ${next.mot}. Quelle opération veux-tu\u202f?`;
  }
  return null;
}

/** « 1,04 » in the calculation of this line: two numbers for Python. Not where a list, a pair or a function takes them. */
export function deuxNombres(line: string): [string, string] | null {
  const all = mots(line);
  const equal = all.findIndex(({ mot }) => mot === '=');
  if (all.some(({ mot }) => mot === 'for') || all.slice(0, Math.max(0, equal)).some(({ mot }) => mot === ',')) return null;
  const opened: string[] = [];
  for (let k = 0; k < all.length; k += 1) {
    const [one, comma, next] = [all[k]!, all[k + 1], all[k + 2]];
    if (['(', '[', '{'].includes(one.mot)) opened.push(all[k - 1]?.mot ?? '');
    else if ([')', ']', '}'].includes(one.mot)) opened.pop();
    if (comma?.mot === ',' && !comma.espace && next !== undefined && !next.espace && [one, next].every(({ genre, mot }) => genre === 'nombre' && /^\d+$/.test(mot))
      && all[k - 1]?.mot !== ',' && all[k + 3]?.mot !== ',' && opened.every((before) => before === 'print')) return [one.mot, next.mot];
  }
  return null;
}
