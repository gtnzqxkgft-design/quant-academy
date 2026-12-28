// The text of a program while it is typed (CodeEditor.tsx): what the keyboard of a phone writes in the place of the signs of
// Python, the space at the start of a line, and the names to offer. Pure functions.

export const TROU = '___';
const STEP = '    ';

/** Everywhere, in a text too: what no program ever needs, and what a keyboard puts by itself. '' : signs nobody sees. */
const SIGNS: Readonly<Record<string, string>> = {
  '\u201c': '"', '\u201d': '"', '\u201e': '"', '\uff02': '"', '\u2018': '\'', '\u2019': '\'', '\uff07': '\'', '\u2013': '-', '\u2014': '-', '\u2212': '-', '\u2026': '...',
  '\t': STEP, '\u00a0': ' ', '\u202f': ' ', '\u2009': ' ', '\u3000': ' ', '\u00ad': '', '\u200b': '', '\u200e': '', '\u200f': '', '\u2060': '', '\ufeff': '',
};
/** Outside a text only: the signs of a Chinese keyboard, （ ） ： ， ＝ 。 */
const wide = (sign: string): string => (sign >= '\uff01' && sign <= '\uff5e' ? String.fromCharCode(sign.charCodeAt(0) - 0xfee0)
  : ({ '\u3002': '.', '\u3001': ',', '\u3010': '[', '\u3011': ']', '\u300a': '<', '\u300b': '>' } as Record<string, string>)[sign] ?? sign);
const STRANGE = /[^\n -~\u00c0-\u017f]/;
const NARROW = /[\u00a0\u202f]/;                   // the space a French keyboard puts inside its guillemets

/** The signs a phone writes by itself, put back as Python reads them. A French « guillemet » is only one of them outside a text:
 * `print("Il dit « oui »")` keeps its own; but the » that ends `print("oui»`, whose « was put back as it was typed, closes the text. */
export function propres(text: string): string {
  if (!STRANGE.test(text)) return text;
  return text.replace(/\r\n?|[\u0085\u2028\u2029]/g, '\n').split('\n').map((line) => {
    let open = '';                                 // the sign that will close the text we are in; '»' for one opened by «
    let inside = false;                            // a « of this text waits for its »
    let out = '';
    for (let k = 0; k < line.length; k += 1) {
      const typed = line[k]!;
      const sign = SIGNS[typed] ?? typed;
      const french = typed === '«' || typed === '»';
      if (open === '') {
        const plain = wide(sign);
        if (plain === '#') return out + plain + [...line.slice(k + 1)].map((one) => SIGNS[one] ?? one).join('');
        if (french || plain === '"' || plain === '\'') [open, inside] = [french ? '»' : plain, false];
        out += french ? '"' : plain;
        if (french && NARROW.test(line[k + 1] ?? '')) k += 1;
      } else if (sign === '\\') {
        k += 1;
        out += sign + (SIGNS[line[k] ?? ''] ?? line[k] ?? '');
      } else if (open === '»' ? french || sign === '"' : sign === open || (typed === '»' && open === '"' && !inside && !/["\u201c\u201d]/.test(line.slice(k + 1)))) {
        if (french && NARROW.test(line[k - 1]!)) out = out.slice(0, -1);
        out += french ? '"' : sign;
        open = '';
      } else {
        if (french) inside = typed === '«';
        out += sign;
      }
    }
    return out;
  }).join('\n');
}

/** The space that starts the line after this text: that of the line above, one step more after « : », one less after `return`. */
export function retrait(before: string): string {
  const line = before.slice(before.lastIndexOf('\n') + 1);
  const space = /^ */.exec(line)![0];
  if (/:\s*(#.*)?$/.test(line)) return space + STEP;
  return /^\s*(return|break|continue|pass)\b/.test(line) ? space.slice(STEP.length) : space;
}

/** One step to the right, or to the left, for every line touched: what to replace, by what, and what is selected after. */
export function decale(text: string, from: number, to: number, right: boolean): { de: number; a: number; texte: string; choix: [number, number] } | null {
  const de = text.lastIndexOf('\n', from - 1) + 1;
  const end = text.indexOf('\n', to);
  const a = end < 0 ? text.length : end;
  const lines = text.slice(de, a).split('\n');
  const moves = lines.map((line) => (right ? STEP.length : -/^ {0,4}/.exec(line)![0].length));
  if (moves.every((move) => move === 0)) return null;
  const texte = lines.map((line, k) => (right ? STEP + line : line.slice(-moves[k]!))).join('\n');
  const total = moves.reduce((sum, move) => sum + move, 0);
  return { de, a, texte, choix: [Math.max(de, from + moves[0]!), Math.max(de, to + total)] };
}

const WORDS = new Set(['False', 'None', 'True', 'and', 'as', 'break', 'continue', 'def', 'elif', 'else', 'for', 'from', 'if', 'import', 'in', 'is', 'not', 'or', 'pass', 'return', 'while', 'with']);
const USUAL = ['print', 'for', 'in', 'if', 'return', 'range', 'def', 'len', 'else', 'while', 'elif', 'round', 'float', 'and', 'or', 'not', 'True', 'False', 'import', 'append'];
const OFFERED = 6;

/** The names that can go on from the letters before the caret: those of the program, the last written first, then the usual words. */
export function noms(source: string, caret: number): { debut: string; liste: string[] } {
  const typed = /[\p{L}_][\p{L}\p{N}_]*$/u.exec(source.slice(0, caret))?.[0] ?? '';
  const debut = /^_+$/.test(typed) ? '' : typed;   // a blank is no name
  const code = source.replace(/"[^"\n]*"?|'[^'\n]*'?|#.*/g, ' ');
  const mine = (code.match(/[\p{L}_][\p{L}\p{N}_]*/gu) ?? []).filter((name) => name.length > 1 && !WORDS.has(name) && !/^_+$/.test(name)).reverse();
  return { debut, liste: [...new Set([...mine, ...(debut ? USUAL : [])])].filter((name) => name !== debut && name.startsWith(debut)).slice(0, OFFERED) };
}

/** Whether a line opens a block (« for », « if », « def »): the keys of the indentation come first. */
export const hasBlock = (source: string): boolean => /:[ \t]*(?:#.*)?$/m.test(source);
