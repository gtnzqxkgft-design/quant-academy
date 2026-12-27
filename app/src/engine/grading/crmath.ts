// Correctly rounded ln, exp and pow (round to nearest, ties to even) on BigInt fixed point.
//
// Python's math.log, math.exp and float ** call the C library. JavaScript engines use their own
// implementations (fdlibm ports in V8 and SpiderMonkey, the system libm in JavaScriptCore), which
// differ from glibc in the last bit for some arguments (V8: Math.log(3) = 1.0986122886681096,
// glibc: 1.0986122886681098). An exact comparison of two set bounds can depend on that bit, so the
// port computes the correctly rounded value, which is what glibc returns for almost every argument
// and what every browser computes identically. Method: the value is computed with a working
// precision P plus guard bits and an error bound; when the bound straddles a rounding boundary
// (Ziv's test), P is doubled. Overflow raises PyOverflowError, as Python's OverflowError.

import { PyOverflowError } from './errors';
import { bitLength, ratioToFloat } from './fraction';

const GUARD = 32;                                  // guard bits above the target precision
const ERROR_UNITS = 1n << 24n;                     // error bound, in units of 2**-W (actual < 2**18)
const PRECISIONS = [96, 192, 384, 768, 1536];
const scratch = new DataView(new ArrayBuffer(8));

/** x = M * 2**E exactly, for a finite x > 0. */
function decompose(x: number): [bigint, number] {
  scratch.setFloat64(0, x);
  const hi = scratch.getUint32(0);
  const lo = scratch.getUint32(4);
  const biased = (hi >>> 20) & 0x7ff;
  let mantissa = (BigInt(hi & 0xfffff) << 32n) | BigInt(lo);
  if (biased === 0) return [mantissa, -1074];
  mantissa |= 1n << 52n;
  return [mantissa, biased - 1075];
}

function shift(value: bigint, bits: number): bigint {
  return bits >= 0 ? value << BigInt(bits) : value >> BigInt(-bits);
}

/** atanh(s) * 2**W for s = sFixed / 2**W, |s| <= 1/3 (truncation error of a few units a term). */
function atanhFixed(sFixed: bigint, W: number): bigint {
  if (sFixed < 0n) return -atanhFixed(-sFixed, W);          // odd function; the loop needs s >= 0
  const w = BigInt(W);
  const s2 = (sFixed * sFixed) >> w;
  let term = sFixed;
  let sum = sFixed;
  let k = 1n;
  while (term !== 0n) {
    term = (term * s2) >> w;
    k += 2n;
    sum += term / k;
  }
  return sum;
}

const ln2Cache = new Map<number, bigint>();

/** ln 2 * 2**W = 2 atanh(1/3) * 2**W. */
function ln2Fixed(W: number): bigint {
  let value = ln2Cache.get(W);
  if (value === undefined) {
    value = 2n * atanhFixed((1n << BigInt(W)) / 3n, W);
    ln2Cache.set(W, value);
  }
  return value;
}

/** ln(x) * 2**W for a finite x > 0. */
function lnFixed(x: number, W: number): bigint {
  const [M, E] = decompose(x);
  const top = bitLength(M) - 1;
  let exponent = E + top;                  // x = (M / 2**top) * 2**exponent, M / 2**top in [1, 2)
  const numerator = M;
  let denominator = 1n << BigInt(top);
  if (numerator * numerator > 2n * denominator * denominator) {   // bring m into [sqrt(1/2), sqrt(2))
    denominator <<= 1n;
    exponent += 1;
  }
  const sFixed = ((numerator - denominator) << BigInt(W)) / (numerator + denominator);
  return BigInt(exponent) * ln2Fixed(W) + 2n * atanhFixed(sFixed, W);
}

/** exp(t) for t = tFixed / 2**W, as [N, S] with exp(t) ~ N / 2**S (relative error a few units). */
function expFixed(tFixed: bigint, W: number): [bigint, number] {
  const ln2 = ln2Fixed(W);
  let k = tFixed / ln2;
  if (tFixed < 0n && k * ln2 !== tFixed) k -= 1n;              // floor: r in [0, ln 2)
  const r = tFixed - k * ln2;
  const w = BigInt(W);
  let sum = 1n << w;
  let term = 1n << w;
  for (let n = 1n; term !== 0n; n += 1n) {
    term = ((term * r) >> w) / n;
    sum += term;
  }
  return [sum, W - Number(k)];
}

/** Round N / 2**S to the nearest double when N ± err gives the same double; null otherwise. */
function roundChecked(N: bigint, S: number, err: bigint): number | null {
  let numerator = N;
  let bound = err;
  let exponent = S;
  if (exponent < 0) {
    numerator <<= BigInt(-exponent);
    bound <<= BigInt(-exponent);
    exponent = 0;
  }
  const denominator = 1n << BigInt(exponent);
  let low: number | 'overflow';
  let high: number | 'overflow';
  try {
    low = ratioToFloat(numerator - bound, denominator);
  } catch (error) {
    if (!(error instanceof PyOverflowError)) throw error;
    low = 'overflow';
  }
  try {
    high = ratioToFloat(numerator + bound, denominator);
  } catch (error) {
    if (!(error instanceof PyOverflowError)) throw error;
    high = 'overflow';
  }
  if (low === 'overflow' && high === 'overflow') throw new PyOverflowError('Numerical result out of range');
  if (low === 'overflow' || high === 'overflow') return null;
  if (low !== high) return null;
  return high === 0 ? (N < 0n ? -0 : 0) : high;
}

/** ln(x), correctly rounded, for a finite x > 0. */
export function crLog(x: number): number {
  if (x === 1) return 0;
  let last = 0n;
  let lastW = 0;
  for (const P of PRECISIONS) {
    const W = P + GUARD;
    last = lnFixed(x, W);
    lastW = W;
    const rounded = roundChecked(last, W, ERROR_UNITS);
    if (rounded !== null) return rounded;
  }
  return roundChecked(last, lastW, 0n)!;
}

/** exp(x), correctly rounded, for a finite x; PyOverflowError when the result is too large. */
export function crExp(x: number): number {
  if (x === 0) return 1;
  if (x > 710) throw new PyOverflowError('math range error');
  if (x < -746) return 0;
  const [M, E] = decompose(Math.abs(x));
  const sign = x < 0 ? -1n : 1n;
  let last: [bigint, number] = [0n, 0];
  for (const P of PRECISIONS) {
    const W = P + GUARD;
    const tFixed = sign * shift(M, W + E);
    last = expFixed(tFixed, W);
    const rounded = roundChecked(last[0], last[1], ERROR_UNITS);
    if (rounded !== null) return rounded;
  }
  return roundChecked(last[0], last[1], 0n)!;
}

/** x ** y for integral y, exactly then correctly rounded (y small enough to expand). */
function exactIntegerPow(x: number, y: number): number {
  const [M, E] = decompose(x);
  const n = BigInt(Math.abs(y));
  const power = M ** n;
  const twos = E * Math.abs(y);
  if (y > 0) {
    return twos >= 0 ? ratioToFloat(power << BigInt(twos), 1n) : ratioToFloat(power, 1n << BigInt(-twos));
  }
  return twos >= 0 ? ratioToFloat(1n, power << BigInt(twos)) : ratioToFloat(1n << BigInt(-twos), power);
}

/** Integer square root (floor) of n >= 0. */
function isqrt(n: bigint): bigint {
  if (n < 2n) return n;
  let root = 1n << BigInt((bitLength(n) + 1) >> 1);       // >= sqrt(n)
  for (;;) {
    const next = (root + n / root) >> 1n;
    if (next >= root) return root;
    root = next;
  }
}

/** 2**t * root**n as a double (t, n BigInt; root odd), PyOverflowError when too large. */
function scaledPower(root: bigint, n: bigint, t: bigint): number {
  if (root === 1n) {
    if (t > 1100n) throw new PyOverflowError('Numerical result out of range');
    if (t < -1100n) return 0;
  }
  const power = root ** (n < 0n ? -n : n);
  let numerator = n < 0n ? 1n : power;
  let denominator = n < 0n ? power : 1n;
  if (t >= 0n) numerator <<= t;
  else denominator <<= -t;
  return ratioToFloat(numerator, denominator);
}

/** x ** y when the exact value can be a double or a midpoint between two doubles (x a power of two,
 * or y = p / 2**j with x a perfect 2**j-th power and |p| <= 64): computed exactly, since a rounding
 * test cannot settle an exact tie. null in every other case. */
function dyadicPow(x: number, y: number): number | null {
  let [a, b] = decompose(x);
  while ((a & 1n) === 0n) { a >>= 1n; b += 1; }           // x = a * 2**b, a odd
  let [p, e] = decompose(Math.abs(y));
  while ((p & 1n) === 0n) { p >>= 1n; e += 1; }           // |y| = p * 2**e, p odd
  if (y < 0) p = -p;
  let root = a;
  let twos = BigInt(b);
  let n: bigint;
  if (e >= 0) {
    n = p << BigInt(e);                                    // integral y
  } else {
    const j = -e;
    if (j > 11) return null;                               // no perfect 2**j-th power but 1 (x = 1 excluded)
    for (let i = 0; i < j; i += 1) {
      const s = isqrt(root);
      if (s * s !== root) return null;
      root = s;
    }
    const divisor = 1n << BigInt(j);
    if (twos % divisor !== 0n) return null;
    twos /= divisor;
    n = p;
  }
  if (root !== 1n && (n > 64n || n < -64n)) return null; // more than 54 significant bits: never a tie
  return scaledPower(root, n, twos * n);
}

/** x ** y, correctly rounded, for finite x > 0, x != 1 and finite y != 0 (the cases CPython hands to
 * the C library); PyOverflowError when the result is too large. */
export function crPow(x: number, y: number): number {
  if (Number.isInteger(y) && Math.abs(y) <= 64) return exactIntegerPow(x, y);
  const exact = dyadicPow(x, y);
  if (exact !== null) return exact;
  const estimate = y * Math.log(x);
  if (estimate > 720) throw new PyOverflowError('Numerical result out of range');
  if (estimate < -760) return 0;
  const [My, Ey] = decompose(Math.abs(y));
  const signY = y < 0 ? -1n : 1n;
  const yBits = Math.max(0, bitLength(My) + Ey);           // |y| < 2**yBits
  let last: [bigint, number] = [0n, 0];
  for (const P of PRECISIONS) {
    const W = P + GUARD;
    const WL = W + yBits + 8;
    const L = lnFixed(x, WL);                              // ln(x) * 2**WL
    const tFixed = signY * shift(My * L, Ey - (WL - W));   // y ln(x) * 2**W
    if (tFixed > 720n << BigInt(W)) throw new PyOverflowError('Numerical result out of range');
    if (tFixed < -(760n << BigInt(W))) return 0;
    last = expFixed(tFixed, W);
    const rounded = roundChecked(last[0], last[1], ERROR_UNITS);
    if (rounded !== null) return rounded;
  }
  return roundChecked(last[0], last[1], 0n)!;
}
