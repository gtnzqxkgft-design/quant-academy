// Axes and numbers of the « manipuler » figures: round tick steps, and French number writing (decimal comma,
// true minus sign, thousands apart). Pure functions.

export interface Axis {
  min: number;
  max: number;
  step: number;               // distance between two ticks
  log?: boolean;              // the same distance for the same ratio; the ticks are 1, 2 or 5 times powers of ten
}

const TINY = 1e-9;

/** Nearest number without the noise of binary arithmetic (0.1 + 0.2 -> 0.3). */
export function clean(value: number): number {
  const rounded = Number(value.toPrecision(12));
  return Object.is(rounded, -0) || Math.abs(rounded) < 1e-12 ? 0 : rounded;
}

/** 1, 2 or 5 times a power of ten: the tick step that cuts `span` into at most `count` intervals. */
export function tickStep(span: number, count: number): number {
  const raw = Math.max(span, TINY) / Math.max(1, count);
  const power = 10 ** Math.floor(Math.log10(raw) + TINY);
  const ratio = raw / power;
  return clean((ratio <= 1 + TINY ? 1 : ratio <= 2 + TINY ? 2 : ratio <= 5 + TINY ? 5 : 10) * power);
}

/** An axis that holds [low, high] and ends on ticks. */
export function niceAxis(low: number, high: number, count: number): Axis {
  if (high - low < TINY) return niceAxis(low - 1, high + 1, count);
  const step = tickStep(high - low, count);
  return { min: clean(Math.floor(low / step + TINY) * step), max: clean(Math.ceil(high / step - TINY) * step), step };
}

/** An axis with the bounds an author chose; its ticks are the multiples of the step inside them. */
export function fixedAxis(min: number, max: number, count: number): Axis {
  return { min, max, step: tickStep(max - min, count) };
}

/** A logarithmic axis that holds [low, high], both positive. `ends`: on ticks, else exactly there. */
export function logAxis(low: number, high: number, ends = true): Axis {
  const around = (value: number, up: boolean): number => {
    const power = 10 ** Math.floor(Math.log10(value) + TINY);
    const found = [1, 2, 5, 10].map((k) => clean(k * power));
    return up ? found.find((v) => v >= value * (1 - TINY))! : [...found].reverse().find((v) => v <= value * (1 + TINY))!;
  };
  const [min, max] = ends ? [around(low, false), around(high, true)] : [low, high];
  return { min, max: max > min ? max : min * 10, step: 0, log: true };
}

function logTicks(axis: Axis): number[] {
  const decades = Math.log10(axis.max / axis.min);
  const kept = decades > 3 ? [1] : decades > 1.5 ? [1, 3] : [1, 2, 5];
  const out: number[] = [];
  for (let power = Math.floor(Math.log10(axis.min)); power <= Math.ceil(Math.log10(axis.max)); power += Math.max(1, Math.ceil(decades / 7))) {
    for (const k of kept) out.push(clean(k * 10 ** power));
  }
  return out.filter((v) => v >= axis.min * (1 - TINY) && v <= axis.max * (1 + TINY));
}

/** Where a value is on its axis: 0 at one end, 1 at the other. */
export function share(axis: Axis, value: number): number {
  return axis.log ? Math.log(Math.max(value, 1e-300) / axis.min) / Math.log(axis.max / axis.min) : (value - axis.min) / (axis.max - axis.min);
}

export function ticks(axis: Axis): number[] {
  if (axis.log) return logTicks(axis);
  const out: number[] = [];
  const first = Math.ceil(axis.min / axis.step - TINY);
  const last = Math.floor(axis.max / axis.step + TINY);
  for (let k = first; k <= last; k += 1) out.push(clean(k * axis.step));
  return out;
}

/** Digits after the decimal point of a number written by an author (0.25 -> 2). */
export function decimalsOf(value: number): number {
  const text = String(clean(value));
  const dot = text.indexOf('.');
  return text.includes('e') ? 6 : dot < 0 ? 0 : text.length - dot - 1;
}

const THIN = '\u202f';

/** '-1234.5' -> '−1 234,5'. `digits`: fixed number of decimals, else as many as the number has. */
export function frNumber(value: number, digits?: number): string {
  const v = clean(value);
  let text = digits === undefined ? String(Math.abs(v)) : Math.abs(v).toFixed(digits);
  if (text.includes('e')) text = Math.abs(v).toPrecision(3);
  const [whole = '0', part] = text.split('.');
  const grouped = whole.length > 4 ? whole.replace(/\B(?=(\d{3})+$)/g, THIN) : whole;
  const zero = Number(text) === 0;
  return `${v < 0 && !zero ? '−' : ''}${grouped}${part ? `,${part}` : ''}`;
}

/** The label of a tick. From ten million on, an axis writes 20 M (millions) and 3 Md (milliards): the whole number
 * would be cut on a phone. */
export function tickText(axis: Axis, value: number): string {
  const size = Math.abs(value);
  if (Math.max(Math.abs(axis.min), Math.abs(axis.max)) < 1e7 || size < 1e6) return frNumber(value);
  return size < 1e9 ? `${frNumber(value / 1e6)}${THIN}M` : `${frNumber(value / 1e9)}${THIN}Md`;
}

/** A computed value: written in full when it has at most `digits` decimals, else rounded and marked « ≈ ». */
export function frComputed(value: number, digits = 2): { text: string; exact: boolean } {
  const v = clean(value);
  if (decimalsOf(v) <= digits) return { text: frNumber(v), exact: true };
  return { text: frNumber(v, digits), exact: false };
}

/** Value and unit, apart by a narrow no-break space: '−2,5 m/s'. */
export function withUnit(text: string, unit: string | undefined): string {
  return unit ? `${text}\u00a0${unit}` : text;
}
