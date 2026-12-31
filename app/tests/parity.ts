// Shared by the parity tests of the grader (grading.parity.test.ts and grading.cases*.parity.test.ts): the golden files, the strict
// comparison, and the loop over every case of every question.

import { existsSync, readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { expect, it } from 'vitest';
import type { Answers, QPart, Question, RawAnswer } from '../src/content/types';
import { Fraction, type Num } from '../src/engine/grading/fraction';
import { choiceOrder, grade, gradePart, incompleteParts, keyText, previewSafe, startOrder, type GradeResult, type PartResult } from '../src/engine/grading/grading';

const GOLDEN = fileURLToPath(new URL('./golden/', import.meta.url));
export const HAS_GOLDEN = existsSync(GOLDEN + 'index.json');

export function load<T>(name: string): T {
  return JSON.parse(readFileSync(GOLDEN + name, 'utf-8')) as T;
}

// --- strict comparison --------------------------------------------------------------------------------

/** Exact equality of JSON-like values: same keys, same types, numbers compared with Object.is. */
export function sameValue(a: unknown, b: unknown): boolean {
  if (typeof a === 'number' && typeof b === 'number') return Object.is(a, b) || (a === 0 && b === 0);
  if (a === null || b === null || typeof a !== 'object' || typeof b !== 'object') return a === b;
  if (Array.isArray(a) !== Array.isArray(b)) return false;
  if (Array.isArray(a) && Array.isArray(b)) {
    return a.length === b.length && a.every((value, index) => sameValue(value, b[index]));
  }
  const left = a as Record<string, unknown>;
  const right = b as Record<string, unknown>;
  const keys = Object.keys(left);
  if (keys.length !== Object.keys(right).length) return false;
  return keys.every((key) => Object.hasOwn(right, key) && sameValue(left[key], right[key]));
}

export class Mismatches {
  readonly items: string[] = [];
  total = 0;

  /** The label is a function where it is called millions of times: only a mismatch pays for its text. */
  check(label: string | (() => string), actual: unknown, expected: unknown): void {
    this.total += 1;
    if (!sameValue(actual, expected)) {
      this.items.push(`${typeof label === 'string' ? label : label()}\n  attendu (Python) : ${JSON.stringify(expected)}\n  obtenu (TS)      : ${JSON.stringify(actual)}`);
    }
  }

  assert(): void {
    const shown = this.items.slice(0, 25).join('\n');
    expect(this.items.length, `${this.items.length} écart(s) sur ${this.total} :\n${shown}`).toBe(0);
  }
}

export function decodeNum(text: string): Num {
  if (text.startsWith('F:')) {
    const [n, d] = text.slice(2).split('/');
    return Fraction.of(BigInt(n!), BigInt(d!));
  }
  if (text.startsWith('f:')) {
    const body = text.slice(2);
    if (body === 'inf') return Infinity;
    if (body === '-inf') return -Infinity;
    if (body === 'nan') return NaN;
    return Number(body);
  }
  throw new Error(`valeur inconnue : ${text}`);
}

export function encodeNum(value: Num): string {
  if (value instanceof Fraction) return `F:${value.num}/${value.den}`;
  return `f#${value}`;
}

export function sameNum(actual: Num, expectedText: string): boolean {
  const expected = decodeNum(expectedText);
  if (expected instanceof Fraction) return actual instanceof Fraction && actual.equals(expected);
  return typeof actual === 'number' && Object.is(actual, expected);
}

// --- golden file types ----------------------------------------------------------------------------------

export interface PartCase {
  q: string;
  p: string;
  label: string;
  raw: unknown;
  seed: string;
  result: PartResult;
  preview?: { latex: string; note: string } | { error: string } | { exception: string };
}

export interface ItemCase {
  q: string;
  label: string;
  answers: Answers;
  result: GradeResult;
  incomplete: string[];
}

export interface GroupFile {
  group: string;
  questions: Question[];
  part_cases: PartCase[];
  item_cases: ItemCase[];
  keys: { q: string; p: string; key_text: string }[];
  orders: { n: number; seed: string; order: number[]; start: number[] }[];
}

export interface IndexFile {
  python: string;
  unicode_version: string;
  rules: Record<string, number>;
  files: string[];
  counts: Record<string, number>;
}

export function previewOf(part: QPart, raw: string): unknown {
  try {
    const view = previewSafe(part, raw);
    return view.ok ? { latex: view.latex, note: view.note } : { error: view.message };
  } catch (error) {
    return { exception: (error as Error).name };
  }
}


/** Every case of one file out of `parts`, starting at `part`: four test files share the work, so four processors do it at once. */
export function checkCases(part: number, parts: number): void {
  it(`chaque cas de chaque question : verdict, aperçu, clé, ordre des options (part ${part + 1} sur ${parts})`, () => {
    const index = load<IndexFile>('index.json');
    const mismatches = new Mismatches();
    const byType = new Map<string, number>();
    let gradeTime = 0;
    let gradeCount = 0;
    let slowest = 0;
    let itemTime = 0;
    let itemCount = 0;
    let questions = 0;
    for (const file of index.files.filter((_, position) => position % parts === part)) {
      const data = load<GroupFile>(file);
      const byId = new Map(data.questions.map((question) => [question.id, question]));
      questions += data.questions.length;
      for (const c of data.part_cases) {
        const question = byId.get(c.q)!;
        const target = question.parts.find((candidate) => candidate.id === c.p)!;
        const start = performance.now();
        const actual = gradePart(target, c.raw as RawAnswer | null, { seed: c.seed });
        const elapsed = performance.now() - start;
        gradeTime += elapsed;
        slowest = Math.max(slowest, elapsed);
        gradeCount += 1;
        byType.set(target.type, (byType.get(target.type) ?? 0) + 1);
        const where = () => `${c.q}#${c.p} [${c.label}] ${JSON.stringify(c.raw)} (graine ${JSON.stringify(c.seed)})`;
        mismatches.check(where, actual, c.result);
        if (c.preview !== undefined) mismatches.check(() => `aperçu ${where()}`, previewOf(target, c.raw as string), c.preview);
      }
      for (const c of data.item_cases) {
        const question = byId.get(c.q)!;
        const start = performance.now();
        const actual = grade(question, c.answers);
        itemTime += performance.now() - start;
        itemCount += 1;
        mismatches.check(() => `question ${c.q} [${c.label}] ${JSON.stringify(c.answers)}`, actual, c.result);
        mismatches.check(() => `parties incomplètes ${c.q} [${c.label}]`, incompleteParts(question, actual), c.incomplete);
      }
      for (const k of data.keys) {
        const target = byId.get(k.q)!.parts.find((candidate) => candidate.id === k.p)!;
        mismatches.check(() => `clé ${k.q}#${k.p}`, keyText(target), k.key_text);
      }
      for (const o of data.orders) {
        mismatches.check(() => `ordre ${o.n} ${JSON.stringify(o.seed)}`, choiceOrder(o.n, o.seed), o.order);
        mismatches.check(() => `départ ${o.n} ${JSON.stringify(o.seed)}`, startOrder(o.n, o.seed), o.start);
      }
    }
    const repartition = [...byType.entries()].sort().map(([type, count]) => `${type} ${count}`).join(', ');
    console.log(`[parité ${part + 1}/${parts}] ${questions} questions, ${gradeCount} cas de partie (${repartition}), `
      + `${itemCount} cas de question ; ${mismatches.total} comparaisons ; `
      + `verdict moyen ${(1000 * gradeTime / gradeCount).toFixed(1)} µs (le plus lent ${slowest.toFixed(1)} ms), `
      + `question moyenne ${(1000 * itemTime / itemCount).toFixed(1)} µs`);
    mismatches.assert();
    expect(gradeTime / gradeCount).toBeLessThan(10);       // ms; budget of the design: < 100 ms a verdict
  });
}
