// Exact rationals on BigInt (Python's fractions.Fraction) and the float helpers that Python gets
// from its runtime: correctly rounded int/int true division, exact float -> Fraction conversion,
// exact mixed comparisons (Fraction vs float), math.isclose and format(x, '.10g').

import { PyOverflowError, PyZeroDivisionError } from './errors';

export function absBig(x: bigint): bigint {
  return x < 0n ? -x : x;
}

/** int.bit_length() of |x|. */
export function bitLength(x: bigint): number {
  const value = absBig(x);
  if (value === 0n) return 0;
  const hex = value.toString(16);
  const first = parseInt(hex.charAt(0), 16);
  return (hex.length - 1) * 4 + (32 - Math.clz32(first));
}

/** math.gcd: non-negative; gcd(0, 0) == 0. */
export function gcd(a: bigint, b: bigint): bigint {
  let x = absBig(a);
  let y = absBig(b);
  while (y !== 0n) {
    const t = x % y;
    x = y;
    y = t;
  }
  return x;
}

/** Floor division of Python ints (b > 0 in every use here). */
function floorDiv(a: bigint, b: bigint): bigint {
  const q = a / b;
  return (a % b !== 0n && (a < 0n) !== (b < 0n)) ? q - 1n : q;
}

/** A normalised fraction: den > 0, gcd(|num|, den) == 1 (the invariant of fractions.Fraction). */
export class Fraction {
  readonly num: bigint;
  readonly den: bigint;

  private constructor(num: bigint, den: bigint) {
    this.num = num;
    this.den = den;
  }

  /** Fraction(n, d): normalises; ZeroDivisionError when d == 0. */
  static of(n: bigint, d: bigint = 1n): Fraction {
    if (d === 0n) throw new PyZeroDivisionError(`Fraction(${n}, 0)`);
    let g = gcd(n, d);
    if (d < 0n) g = -g;
    return new Fraction(n / g, d / g);
  }

  /** Fraction._from_coprime_ints: the caller guarantees the invariant. */
  static coprime(n: bigint, d: bigint): Fraction {
    return new Fraction(n, d);
  }

  static int(n: number | bigint): Fraction {
    return new Fraction(BigInt(n), 1n);
  }

  add(o: Fraction): Fraction {
    return Fraction.of(this.num * o.den + o.num * this.den, this.den * o.den);
  }

  sub(o: Fraction): Fraction {
    return Fraction.of(this.num * o.den - o.num * this.den, this.den * o.den);
  }

  mul(o: Fraction): Fraction {
    return Fraction.of(this.num * o.num, this.den * o.den);
  }

  neg(): Fraction {
    return new Fraction(-this.num, this.den);
  }

  abs(): Fraction {
    return new Fraction(absBig(this.num), this.den);
  }

  /** 1 / self (int / Fraction in Python); ZeroDivisionError when self == 0. */
  inv(): Fraction {
    return Fraction.of(this.den, this.num);
  }

  /** Fraction ** int, as Fraction.__pow__ with an integral exponent. */
  powInt(power: bigint): Fraction {
    if (power >= 0n) return Fraction.coprime(this.num ** power, this.den ** power);
    const p = -power;
    if (this.num > 0n) return Fraction.coprime(this.den ** p, this.num ** p);
    if (this.num === 0n) throw new PyZeroDivisionError(`Fraction(${this.den ** p}, 0)`);
    return Fraction.coprime((-this.den) ** p, (-this.num) ** p);
  }

  isZero(): boolean {
    return this.num === 0n;
  }

  equals(o: Fraction): boolean {
    return this.num === o.num && this.den === o.den;
  }

  /** -1, 0 or 1. */
  cmp(o: Fraction): number {
    const left = this.num * o.den;
    const right = o.num * this.den;
    return left < right ? -1 : left > right ? 1 : 0;
  }

  /** float(self): int / int true division, correctly rounded; OverflowError when too large. */
  toFloat(): number {
    return ratioToFloat(this.num, this.den);
  }

  /** str(Fraction): 'n' or 'n/d' (debugging only). */
  toString(): string {
    return this.den === 1n ? `${this.num}` : `${this.num}/${this.den}`;
  }
}

// --- float <-> exact ------------------------------------------------------------------------------

const TWO53 = 2n ** 53n;
const scratch = new DataView(new ArrayBuffer(8));

/** 2**k as a double, exact for -1074 <= k <= 1023. */
function pow2(k: number): number {
  if (k > 1023) return Infinity;
  if (k < -1074) return 0;
  if (k >= -1022) {
    scratch.setUint32(0, ((k + 1023) << 20) >>> 0);
    scratch.setUint32(4, 0);
  } else {
    const bit = k + 1074;                    // 0 .. 51
    if (bit >= 32) {
      scratch.setUint32(0, (1 << (bit - 32)) >>> 0);
      scratch.setUint32(4, 0);
    } else {
      scratch.setUint32(0, 0);
      scratch.setUint32(4, (2 ** bit) >>> 0);
    }
  }
  return scratch.getFloat64(0);
}

/** n / d for Python ints (d > 0), correctly rounded to the nearest double (ties to even), as
 * CPython's long true division; raises OverflowError when the result is too large for a float. */
export function ratioToFloat(n: bigint, d: bigint): number {
  if (d <= 0n) {
    if (d === 0n) throw new PyZeroDivisionError('division by zero');
    return ratioToFloat(-n, -d);
  }
  const negative = n < 0n;
  const a = negative ? -n : n;
  if (a === 0n) return 0;
  if (a <= TWO53 && d <= TWO53) {
    const value = Number(a) / Number(d);
    return negative ? -value : value;
  }
  const shift = 55 - (bitLength(a) - bitLength(d));
  let q: bigint;
  let r: bigint;
  if (shift >= 0) {
    const scaled = a << BigInt(shift);
    q = scaled / d;
    r = scaled % d;
  } else {
    const scaled = d << BigInt(-shift);
    q = a / scaled;
    r = a % scaled;
  }
  const qbits = bitLength(q);                // 55 or 56
  const exponent = qbits - 1 - shift;        // value in [2**exponent, 2**(exponent + 1))
  if (exponent > 1023) throw new PyOverflowError('integer division result too large for a float');
  const lsb = Math.max(exponent - 52, -1074);
  const drop = lsb + shift;                  // bits of q below the last kept bit (>= 2)
  let m: bigint;
  if (drop > qbits + 1) {
    m = 0n;                                  // far below the smallest subnormal
  } else {
    const dropBig = BigInt(drop);
    m = q >> dropBig;
    const rest = q & ((1n << dropBig) - 1n);
    const half = 1n << (dropBig - 1n);
    if (rest > half || (rest === half && (r !== 0n || (m & 1n) === 1n))) m += 1n;
  }
  const value = Number(m) * pow2(lsb);
  if (!Number.isFinite(value)) throw new PyOverflowError('integer division result too large for a float');
  return negative ? -value : value;
}

/** Fraction.from_float(x): the exact value of a finite double. */
export function floatToFraction(x: number): Fraction {
  scratch.setFloat64(0, x);
  const hi = scratch.getUint32(0);
  const lo = scratch.getUint32(4);
  const negative = (hi >>> 31) === 1;
  const biased = (hi >>> 20) & 0x7ff;
  let mantissa = (BigInt(hi & 0xfffff) << 32n) | BigInt(lo);
  let exponent: number;
  if (biased === 0) {
    exponent = -1074;
  } else {
    mantissa |= 1n << 52n;
    exponent = biased - 1075;
  }
  if (negative) mantissa = -mantissa;
  if (exponent >= 0) return Fraction.of(mantissa << BigInt(exponent), 1n);
  return Fraction.of(mantissa, 1n << BigInt(-exponent));
}

// --- Python numbers: a Fraction or a float ----------------------------------------------------------

/** A value of the Python evaluator: Fraction (exact) or float (a JS number). */
export type Num = Fraction | number;

export function isFrac(value: Num): value is Fraction {
  return value instanceof Fraction;
}

/** float(value) for a Fraction or a float. */
export function toFloat(value: Num): number {
  return isFrac(value) ? value.toFloat() : value;
}

/** Python's three-way comparison of two Fraction/float values (exact, as Fraction._richcmp);
 * NaN never reaches it (the evaluator refuses non-finite results). */
export function cmpNum(a: Num, b: Num): number {
  if (isFrac(a) && isFrac(b)) return a.cmp(b);
  if (!isFrac(a) && !isFrac(b)) return a < b ? -1 : a > b ? 1 : 0;
  if (isFrac(a)) {
    const other = b as number;
    if (!Number.isFinite(other)) return 0 < other ? -1 : 0 > other ? 1 : 0;
    return a.cmp(floatToFraction(other));
  }
  return -cmpNum(b, a);
}

export function eqNum(a: Num, b: Num): boolean {
  return cmpNum(a, b) === 0;
}

export function isInf(value: Num): boolean {
  return !isFrac(value) && (value === Infinity || value === -Infinity);
}

/** math.isclose(a, b, rel_tol=rel, abs_tol=abs). */
export function isclose(a: number, b: number, relTol: number, absTol: number): boolean {
  if (a === b) return true;
  if (a === Infinity || a === -Infinity || b === Infinity || b === -Infinity) return false;
  const diff = Math.abs(b - a);
  return (diff <= Math.abs(relTol * b)) || (diff <= Math.abs(relTol * a)) || (diff <= absTol);
}

// --- format(x, '.<p>g') --------------------------------------------------------------------------

/** Python's format(x, f'.{precision}g') for a finite or infinite double (correctly rounded, ties to even). */
export function formatG(x: number, precision: number): string {
  if (Number.isNaN(x)) return 'nan';
  if (x === Infinity) return 'inf';
  if (x === -Infinity) return '-inf';
  const p = precision === 0 ? 1 : precision;
  const negative = x < 0 || Object.is(x, -0);
  if (x === 0) return negative ? '-0' : '0';
  const exact = floatToFraction(Math.abs(x));
  // decimal exponent e10 with 10**e10 <= v < 10**(e10 + 1)
  let e10 = Math.floor(Math.log10(Math.abs(x)));
  const tenPow = (k: number): Fraction => (k >= 0 ? Fraction.of(10n ** BigInt(k)) : Fraction.of(1n, 10n ** BigInt(-k)));
  while (exact.cmp(tenPow(e10)) < 0) e10 -= 1;
  while (exact.cmp(tenPow(e10 + 1)) >= 0) e10 += 1;
  // digits = round_half_even(v * 10**(p - 1 - e10))
  const scaled = exact.mul(tenPow(p - 1 - e10));
  let digits = floorDiv(scaled.num, scaled.den);
  const rest = scaled.sub(Fraction.of(digits));
  const twice = rest.add(rest).cmp(Fraction.of(1n));
  if (twice > 0 || (twice === 0 && digits % 2n === 1n)) digits += 1n;
  if (digits === 10n ** BigInt(p)) {
    digits = 10n ** BigInt(p - 1);
    e10 += 1;
  }
  let text = digits.toString().replace(/0+$/, '');
  if (text === '') text = '0';
  const sign = negative ? '-' : '';
  if (e10 < -4 || e10 >= p) {
    const mantissa = text.length > 1 ? `${text.charAt(0)}.${text.slice(1)}` : text;
    const expSign = e10 < 0 ? '-' : '+';
    const expDigits = String(Math.abs(e10)).padStart(2, '0');
    return `${sign}${mantissa}e${expSign}${expDigits}`;
  }
  const decpt = e10 + 1;
  if (decpt <= 0) return `${sign}0.${'0'.repeat(-decpt)}${text}`;
  if (decpt >= text.length) return `${sign}${text}${'0'.repeat(decpt - text.length)}`;
  return `${sign}${text.slice(0, decpt)}.${text.slice(decpt)}`;
}
