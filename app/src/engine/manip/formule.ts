// A function written by an author, compiled to a list of operations in postfix order (academy/tools/manip_analyse.py):
// 'x 2 ^ 1 -' is x² − 1. Nothing is evaluated as code. Same arithmetic as `run` in Python.

const BINARY: Readonly<Record<string, (a: number, b: number) => number>> = {
  '+': (a, b) => a + b, '-': (a, b) => a - b, '*': (a, b) => a * b, '/': (a, b) => a / b, '^': (a, b) => a ** b,
};
const UNARY: Readonly<Record<string, (a: number) => number>> = {
  neg: (a) => -a, abs: Math.abs, sqrt: Math.sqrt, ln: Math.log, log: (a) => Math.log(a) / Math.log(10), exp: Math.exp, sin: Math.sin, cos: Math.cos,
};

/** The value at x; NaN where it does not exist. */
export function run(calcul: string, x: number): number {
  const stack: number[] = [];
  for (const word of calcul.split(' ')) {
    const [two, one] = [BINARY[word], UNARY[word]];
    let value: number;
    if (two) {
      const right = stack.pop()!;
      value = two(stack.pop()!, right);
    } else if (one) value = one(stack.pop()!);
    else value = word === 'x' ? x : word === 'pi' ? Math.PI : word === 'e' ? Math.E : Number(word);
    if (!Number.isFinite(value)) return NaN;
    stack.push(value);
  }
  return stack[0]!;
}
