// A phrase about a program is made of text and of code (`dire`): the screen shows the second in a monospace font, whatever
// signs it holds.

export type Piece = string | { code: string };

/** A phrase whose inserted values are code: dire`${name} donne ${value}`. */
export function dire(text: TemplateStringsArray, ...codes: (string | number)[]): Piece[] {
  return text.flatMap((piece, k): Piece[] => [...(piece ? [piece] : []), ...(k < codes.length ? [{ code: String(codes[k]) }] : [])]);
}
/** A text of several lines, as Python writes it ('a\\nb'): its lines. Null for any other value, and for a text with a rarer escape. */
export function lignes(valeur: string): string | null {
  const inside = /^(['"])((?:\\[n'"\\]|(?!\1)[^\\\n])*)\1$/u.exec(valeur)?.[2];
  return inside === undefined || !/(?:^|[^\\])(?:\\\\)*\\n/.test(inside) ? null : inside.replace(/\\(.)/gu, (_, sign: string) => (sign === 'n' ? '\n' : sign));
}
export const plain = (pieces: readonly Piece[]): string => pieces.map((piece) => (typeof piece === 'string' ? piece : piece.code)).join('');
