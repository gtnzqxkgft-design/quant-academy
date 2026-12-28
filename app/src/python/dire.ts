// A phrase about a program is made of text and of code (`dire`): the screen shows the second in a monospace font, whatever
// signs it holds.

export type Piece = string | { code: string };

/** A phrase whose inserted values are code: dire`${name} donne ${value}`. */
export function dire(text: TemplateStringsArray, ...codes: (string | number)[]): Piece[] {
  return text.flatMap((piece, k): Piece[] => [...(piece ? [piece] : []), ...(k < codes.length ? [{ code: String(codes[k]) }] : [])]);
}
export const plain = (pieces: readonly Piece[]): string => pieces.map((piece) => (typeof piece === 'string' ? piece : piece.code)).join('');
