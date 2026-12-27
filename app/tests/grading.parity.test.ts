// Parity of the browser grader with the Python engine (docs/quant_academy/V2.md §4).
//
// The golden cases are written by `python3 -m academy.tools.golden_web --out app/tests/golden`
// (`npm run test:grading` regenerates them, then runs this file). Every case must give exactly the
// Python verdict: every field of PartResult / GradeResult, the « Lu comme » preview, the key text,
// the QCM order, plus the building blocks (Mersenne Twister, Unicode tables, number formatting,
// parser corpus).

import { existsSync, readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import type { Answers, QPart, Question, RawAnswer } from '../src/content/types';
import { crExp, crLog, crPow } from '../src/engine/grading/crmath';
import { PyOverflowError } from '../src/engine/grading/errors';
import { Fraction, formatG, ratioToFloat, type Num } from '../src/engine/grading/fraction';
import {
  choiceOrder, grade, gradePart, incompleteParts, keyText, previewSafe, startOrder, type GradeResult, type PartResult,
} from '../src/engine/grading/grading';
import * as mp from '../src/engine/grading/mathparse';
import { PyRandom, seededRng, sha256Hex, utf8 } from '../src/engine/grading/pyrandom';
import { RULES } from '../src/engine/grading/rules';
import { fold, pyIsPrintable, pyIsSpace, pyLen, pyStrip } from '../src/engine/grading/unicode';
import { PY_UNICODE_VERSION } from '../src/engine/grading/unicodeData';

const GOLDEN = fileURLToPath(new URL('./golden/', import.meta.url));
const HAS_GOLDEN = existsSync(GOLDEN + 'index.json');

function load<T>(name: string): T {
  return JSON.parse(readFileSync(GOLDEN + name, 'utf-8')) as T;
}

// --- strict comparison --------------------------------------------------------------------------------

/** Exact equality of JSON-like values: same keys, same types, numbers compared with Object.is. */
function sameValue(a: unknown, b: unknown): boolean {
  if (typeof a === 'number' && typeof b === 'number') return Object.is(a, b) || (a === 0 && b === 0);
  if (a === null || b === null || typeof a !== 'object' || typeof b !== 'object') return a === b;
  if (Array.isArray(a) !== Array.isArray(b)) return false;
  if (Array.isArray(a) && Array.isArray(b)) {
    return a.length === b.length && a.every((value, index) => sameValue(value, b[index]));
  }
  const left = a as Record<string, unknown>;
  const right = b as Record<string, unknown>;
  const keys = Object.keys(left).sort();
  const otherKeys = Object.keys(right).sort();
  if (keys.length !== otherKeys.length || keys.some((key, index) => key !== otherKeys[index])) return false;
  return keys.every((key) => sameValue(left[key], right[key]));
}

class Mismatches {
  readonly items: string[] = [];
  total = 0;

  check(label: string, actual: unknown, expected: unknown): void {
    this.total += 1;
    if (!sameValue(actual, expected)) {
      this.items.push(`${label}\n  attendu (Python) : ${JSON.stringify(expected)}\n  obtenu (TS)      : ${JSON.stringify(actual)}`);
    }
  }

  assert(): void {
    const shown = this.items.slice(0, 25).join('\n');
    expect(this.items.length, `${this.items.length} écart(s) sur ${this.total} :\n${shown}`).toBe(0);
  }
}

function decodeNum(text: string): Num {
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

function encodeNum(value: Num): string {
  if (value instanceof Fraction) return `F:${value.num}/${value.den}`;
  return `f#${value}`;
}

function sameNum(actual: Num, expectedText: string): boolean {
  const expected = decodeNum(expectedText);
  if (expected instanceof Fraction) return actual instanceof Fraction && actual.equals(expected);
  return typeof actual === 'number' && Object.is(actual, expected);
}

// --- golden file types ----------------------------------------------------------------------------------

interface PartCase {
  q: string;
  p: string;
  label: string;
  raw: unknown;
  seed: string;
  result: PartResult;
  preview?: { latex: string; note: string } | { error: string } | { exception: string };
}

interface ItemCase {
  q: string;
  label: string;
  answers: Answers;
  result: GradeResult;
  incomplete: string[];
}

interface GroupFile {
  group: string;
  questions: Question[];
  part_cases: PartCase[];
  item_cases: ItemCase[];
  keys: { q: string; p: string; key_text: string }[];
  orders: { n: number; seed: string; order: number[]; start: number[] }[];
}

interface IndexFile {
  python: string;
  unicode_version: string;
  rules: Record<string, number>;
  files: string[];
  counts: Record<string, number>;
}

function previewOf(part: QPart, raw: string): unknown {
  try {
    const view = previewSafe(part, raw);
    return view.ok ? { latex: view.latex, note: view.note } : { error: view.message };
  } catch (error) {
    return { exception: (error as Error).name };
  }
}

// --- the tests --------------------------------------------------------------------------------------------

describe.runIf(HAS_GOLDEN)('parité du correcteur avec Python (golden_web)', () => {
  const index = HAS_GOLDEN ? load<IndexFile>('index.json') : null;

  it('mêmes règles et même version Unicode', () => {
    expect(index!.rules).toStrictEqual({ ...RULES });
    expect(index!.unicode_version).toBe(PY_UNICODE_VERSION);
  });

  it('chaque cas de chaque question : verdict, aperçu, clé, ordre des options', () => {
    const mismatches = new Mismatches();
    const byType = new Map<string, number>();
    let gradeTime = 0;
    let gradeCount = 0;
    let slowest = 0;
    let itemTime = 0;
    let itemCount = 0;
    let questions = 0;
    for (const file of index!.files) {
      const data = load<GroupFile>(file);
      const byId = new Map(data.questions.map((question) => [question.id, question]));
      questions += data.questions.length;
      for (const c of data.part_cases) {
        const question = byId.get(c.q)!;
        const part = question.parts.find((candidate) => candidate.id === c.p)!;
        const start = performance.now();
        const actual = gradePart(part, c.raw as RawAnswer | null, { seed: c.seed });
        const elapsed = performance.now() - start;
        gradeTime += elapsed;
        slowest = Math.max(slowest, elapsed);
        gradeCount += 1;
        byType.set(part.type, (byType.get(part.type) ?? 0) + 1);
        const where = `${c.q}#${c.p} [${c.label}] ${JSON.stringify(c.raw)} (graine ${JSON.stringify(c.seed)})`;
        mismatches.check(where, actual, c.result);
        if (c.preview !== undefined) mismatches.check(`aperçu ${where}`, previewOf(part, c.raw as string), c.preview);
      }
      for (const c of data.item_cases) {
        const question = byId.get(c.q)!;
        const start = performance.now();
        const actual = grade(question, c.answers);
        itemTime += performance.now() - start;
        itemCount += 1;
        mismatches.check(`question ${c.q} [${c.label}] ${JSON.stringify(c.answers)}`, actual, c.result);
        mismatches.check(`parties incomplètes ${c.q} [${c.label}]`, incompleteParts(question, actual), c.incomplete);
      }
      for (const k of data.keys) {
        const part = byId.get(k.q)!.parts.find((candidate) => candidate.id === k.p)!;
        mismatches.check(`clé ${k.q}#${k.p}`, keyText(part), k.key_text);
      }
      for (const o of data.orders) {
        mismatches.check(`ordre ${o.n} ${JSON.stringify(o.seed)}`, choiceOrder(o.n, o.seed), o.order);
        mismatches.check(`départ ${o.n} ${JSON.stringify(o.seed)}`, startOrder(o.n, o.seed), o.start);
      }
    }
    const pythonByType = Object.fromEntries(Object.entries(index!.counts)
      .filter(([key]) => key.startsWith('type:')).map(([key, value]) => [key.slice(5), value]));
    expect(Object.fromEntries([...byType.entries()].sort())).toStrictEqual(pythonByType);
    const repartition = [...byType.entries()].sort().map(([type, count]) => `${type} ${count}`).join(', ');
    console.log(`[parité] ${questions} questions, ${gradeCount} cas de partie (${repartition}), `
      + `${itemCount} cas de question ; ${mismatches.total} comparaisons ; `
      + `verdict moyen ${(1000 * gradeTime / gradeCount).toFixed(1)} µs (le plus lent ${slowest.toFixed(1)} ms), `
      + `question moyenne ${(1000 * itemTime / itemCount).toFixed(1)} µs`);
    mismatches.assert();
    expect(gradeTime / gradeCount).toBeLessThan(10);       // ms; budget of the design: < 100 ms a verdict
  });

  it('générateur de CPython (Mersenne Twister, graines SHA-256)', () => {
    interface Script {
      random: number[];
      getrandbits: [number, number][];
      randbelow: [number, number][];
      shuffle: number[];
      choice: number[];
      uniform: number[];
      numerators: number[];
      denominators: number[];
      after_10000: number[];
    }
    const data = load<{
      strings: { seed: string; sha256: string; script: Script; choice_order: Record<string, number[]> }[];
      ints: { seed: string; script: Script }[];
    }>('rng.json');
    const run = (rng: PyRandom): Script => {
      const out: Script = {
        random: Array.from({ length: 5 }, () => rng.random()),
        getrandbits: [1, 2, 5, 17, 31, 32].map((k) => [k, rng.getrandbits(k)]),
        randbelow: [1, 2, 3, 5, 7, 18, 100, 1000, 2 ** 31 - 1].map((n) => [n, rng.randbelow(n)]),
        shuffle: [],
        choice: [],
        uniform: [],
        numerators: [],
        denominators: [],
        after_10000: [],
      };
      const order = Array.from({ length: 10 }, (_, k) => k);
      rng.shuffle(order);
      out.shuffle = order;
      out.choice = Array.from({ length: 6 }, () => rng.choice([1, -1]));
      out.uniform = Array.from({ length: 4 }, () => rng.uniform(0.5, 3.0));
      out.numerators = Array.from({ length: 6 }, () => rng.choice(mp.EXACT_NUMERATORS));
      out.denominators = Array.from({ length: 6 }, () => rng.choice(mp.EXACT_DENOMINATORS));
      const tail = Array.from({ length: 10000 }, () => rng.random());
      out.after_10000 = tail.slice(-3);
      return out;
    };
    const mismatches = new Mismatches();
    for (const c of data.strings) {
      mismatches.check(`sha256 ${JSON.stringify(c.seed)}`, sha256Hex(utf8(c.seed)), c.sha256);
      mismatches.check(`graine ${JSON.stringify(c.seed)}`, run(seededRng(c.seed)), c.script);
      for (const [n, order] of Object.entries(c.choice_order)) {
        mismatches.check(`choice_order(${n}, ${JSON.stringify(c.seed)})`, choiceOrder(Number(n), c.seed), order);
      }
    }
    for (const c of data.ints) mismatches.check(`Random(${c.seed})`, run(new PyRandom(BigInt(c.seed))), c.script);
    mismatches.assert();
  });

  it('Unicode de Python : fold, isprintable, isspace sur tous les points de code ; strip, NFC, len', () => {
    const data = load<{
      block: number;
      fold_blocks: string[];
      class_blocks: string[];
      strings: { s: string; fold: string; strip: string; strict: string; len: number }[];
    }>('unicode.json');
    const mismatches = new Mismatches();
    data.fold_blocks.forEach((expected, blockIndex) => {
      const start = blockIndex * data.block;
      const folded: string[] = [];
      let classes = '';
      for (let cp = start; cp < start + data.block; cp++) {
        folded.push(fold(String.fromCodePoint(cp)));
        classes += String(Number(pyIsPrintable(cp)) + 2 * Number(pyIsSpace(cp)));
      }
      mismatches.check(`fold bloc U+${start.toString(16)}`, sha256Hex(utf8(folded.join(','))), expected);
      mismatches.check(`classes bloc U+${start.toString(16)}`, sha256Hex(utf8(classes)), data.class_blocks[blockIndex]);
    });
    for (const c of data.strings) {
      mismatches.check(`fold ${JSON.stringify(c.s)}`, fold(c.s), c.fold);
      mismatches.check(`strip ${JSON.stringify(c.s)}`, pyStrip(c.s), c.strip);
      mismatches.check(`NFC ${JSON.stringify(c.s)}`, pyStrip(c.s).normalize('NFC'), c.strict);
      mismatches.check(`len ${JSON.stringify(c.s)}`, pyLen(c.s), c.len);
    }
    mismatches.assert();
  });

  it('nombres : format .10g/.12g, LaTeX, division entière correctement arrondie', () => {
    const data = load<{
      floats: { x: string; g10: string; g12: string; latex: string }[];
      fractions: { x: string; latex: string }[];
      ratios: { n: string; d: string; float: string }[];
    }>('latex.json');
    const mismatches = new Mismatches();
    for (const c of data.floats) {
      const x = decodeNum(c.x) as number;
      mismatches.check(`format(${c.x}, '.10g')`, formatG(x, 10), c.g10);
      mismatches.check(`format(${c.x}, '.12g')`, formatG(x, 12), c.g12);
      mismatches.check(`number_to_latex(${c.x})`, mp.numberToLatex(x), c.latex);
    }
    for (const c of data.fractions) mismatches.check(`number_to_latex(${c.x})`, mp.numberToLatex(decodeNum(c.x)), c.latex);
    for (const c of data.ratios) {
      let actual: string;
      try {
        actual = encodeNum(ratioToFloat(BigInt(c.n), BigInt(c.d)));
      } catch (error) {
        actual = error instanceof PyOverflowError ? 'overflow' : `exception ${(error as Error).name}`;
      }
      const expected = c.float === 'overflow' ? 'overflow' : encodeNum(Number(c.float));
      mismatches.check(`${c.n.slice(0, 20)}… / ${c.d.slice(0, 20)}…`, actual, expected);
    }
    mismatches.assert();
  });

  it('corpus du lecteur : normalize, nombres, fractions, expressions, ensembles, équivalence', () => {
    type Outcome<T> = { ok: T } | { error: string };
    interface Entry {
      raw: string;
      normalize: Outcome<string>;
      number: Record<string, Outcome<string>>;
      fraction: Outcome<string[]>;
      expression: Record<string, Record<string, unknown>>;
      set: { latex: string; counts: number[]; intervals: [string, string, boolean, boolean][] } | { error: string };
    }
    const data = load<{
      entries: Entry[];
      pairs: { a: string; b: string; vars: string[]; seed: string; equivalent: boolean }[];
      set_sources: string[];
      set_pairs: { a: number; b: number; equal: boolean | string }[];
    }>('parse.json');
    const outcome = <T>(reader: () => T): Outcome<T> => {
      try {
        return { ok: reader() };
      } catch (error) {
        if (error instanceof mp.ParseError) return { error: error.message_fr };
        throw error;
      }
    };
    const mismatches = new Mismatches();
    for (const entry of data.entries) {
      const raw = entry.raw;
      const label = JSON.stringify(raw);
      mismatches.check(`normalize ${label}`, outcome(() => mp.normalize(raw)), entry.normalize);
      for (const unite of Object.keys(entry.number)) {
        const value = outcome(() => mp.parseNumber(raw, unite === 'None' ? null : unite));
        const encoded = 'ok' in value ? { ok: `F:${value.ok.num}/${value.ok.den}` } : value;
        mismatches.check(`parse_number(${label}, ${unite})`, encoded, entry.number[unite]);
      }
      const fraction = outcome(() => mp.parseFraction(raw).map(String));
      mismatches.check(`parse_fraction ${label}`, fraction, entry.fraction);
      for (const [name, expected] of Object.entries(entry.expression)) {
        const variables = name ? name.split(',') : [];
        let node: mp.Node;
        try {
          node = mp.parseExpression(raw, variables);
        } catch (error) {
          if (!(error instanceof mp.ParseError)) throw error;
          mismatches.check(`parse_expression(${label}, ${name})`, { error: error.message_fr }, expected);
          continue;
        }
        if ('error' in expected) {
          mismatches.check(`parse_expression(${label}, ${name})`, { latex: mp.toLatex(node) }, expected);
          continue;
        }
        const names = [...mp.freeVariables(node)].sort(mp.pyStrCompare);
        const actual: Record<string, unknown> = {
          latex: mp.toLatex(node),
          exact: mp.isExact(node),
          vars: names,
          forms: Object.fromEntries(['libre', 'developpee', 'reduite', 'factorisee', 'sans_decimale']
            .map((forme) => [forme, mp.checkForm(node, forme)])),
        };
        const info = expected as Record<string, unknown>;
        for (const mode of ['exact', 'float'] as const) {
          const key = `value_${mode}`;
          if (mode === 'exact' && !actual['exact']) continue;
          const env = new Map<string, Num>(names.map((varName, k) => [varName,
            mode === 'exact' ? Fraction.of(3n + 2n * BigInt(k), 2n) : 1.5 + k]));
          let text: string;
          try {
            const value = mp.evaluate(node, env, mode === 'exact');
            const expectedText = info[key];
            text = typeof expectedText === 'string' && !expectedText.startsWith('error:') && sameNum(value, expectedText)
              ? expectedText : encodeNum(value);
          } catch (error) {
            if (!(error instanceof mp.EvalError)) throw error;
            text = 'error:' + error.message_fr;
          }
          actual[key] = text;
        }
        mismatches.check(`expression(${label}, ${name})`, actual, expected);
      }
      let set: unknown;
      try {
        const solution = mp.parseSet(raw);
        const expectedSet = entry.set;
        set = {
          latex: mp.setToLatex(solution),
          counts: mp.setCounts(solution),
          intervals: solution.intervals.map((piece, k) => {
            const expectedPiece = 'intervals' in expectedSet ? expectedSet.intervals[k] : undefined;
            const lo = expectedPiece && sameNum(piece.lo, expectedPiece[0]) ? expectedPiece[0] : encodeNum(piece.lo);
            const hi = expectedPiece && sameNum(piece.hi, expectedPiece[1]) ? expectedPiece[1] : encodeNum(piece.hi);
            return [lo, hi, piece.lo_closed, piece.hi_closed];
          }),
        };
      } catch (error) {
        if (!(error instanceof mp.ParseError)) throw error;
        set = { error: error.message_fr };
      }
      mismatches.check(`parse_set ${label}`, set, entry.set);
    }
    for (const pair of data.pairs) {
      const a = mp.parseExpression(pair.a, pair.vars);
      const b = mp.parseExpression(pair.b, pair.vars);
      mismatches.check(`equivalent(${pair.a}, ${pair.b}, ${JSON.stringify(pair.seed)})`,
        mp.equivalent(a, b, pair.vars, pair.seed), pair.equivalent);
    }
    const sets = data.set_sources.map((source) => mp.parseSet(source));
    for (const pair of data.set_pairs) {
      let equal: boolean | string;
      try {
        equal = mp.setsEqual(sets[pair.a]!, sets[pair.b]!);
      } catch (error) {
        equal = error instanceof PyOverflowError ? 'overflow' : `exception ${(error as Error).name}`;
      }
      mismatches.check(`sets_equal(${data.set_sources[pair.a]}, ${data.set_sources[pair.b]})`, equal, pair.equal);
    }
    mismatches.assert();
  });

  it('ln, exp et ** correctement arrondis (référence : decimal à 50 chiffres)', () => {
    const data = load<{ cases: { f: string; x: string; y: string; python: string; reference: string | null }[] }>(
      'transcendantes.json');
    const mismatches = new Mismatches();
    let ambiguous = 0;
    let libraryDiffers = 0;
    let differsFromPython = 0;
    const start = performance.now();
    for (const c of data.cases) {
      const x = Number(c.x);
      const y = Number(c.y);
      let actual: string;
      try {
        const value = c.f === 'log' ? crLog(x) : c.f === 'exp' ? crExp(x) : crPow(x, y);
        actual = `f:${encodeNum(value).slice(2)}`;
      } catch (error) {
        actual = error instanceof PyOverflowError ? 'overflow' : `exception ${(error as Error).name}`;
      }
      const expected = c.python === 'overflow' ? 'overflow' : `f:${encodeNum(decodeNum(c.python)).slice(2)}`;
      const reference = c.reference === null ? null
        : c.reference === 'overflow' ? 'overflow' : `f:${encodeNum(decodeNum(c.reference)).slice(2)}`;
      if (reference === null) ambiguous += 1;
      else mismatches.check(`${c.f}(${c.x}, ${c.y}) contre la référence`, actual, reference);
      if (reference !== null && reference !== expected) libraryDiffers += 1;
      else mismatches.check(`${c.f}(${c.x}, ${c.y}) contre Python`, actual, expected);
      if (actual !== expected) differsFromPython += 1;
    }
    const elapsed = performance.now() - start;
    console.log(`[transcendantes] ${data.cases.length} cas ; ${ambiguous} trop près d'un arrondi (exclus) ; `
      + `bibliothèque C de Python différente de l'arrondi correct : ${libraryDiffers} ; `
      + `TS différent de Python : ${differsFromPython} ; ${(1000 * elapsed / data.cases.length).toFixed(1)} µs par appel`);
    expect(differsFromPython).toBe(libraryDiffers);
    mismatches.assert();
  });
});

describe.runIf(!HAS_GOLDEN)('parité du correcteur avec Python', () => {
  it('cas de référence absents', () => {
    expect.fail('app/tests/golden/ est absent : lance « npm run test:grading » (il exécute '
      + 'python3 -m academy.tools.golden_web --out app/tests/golden puis ce test).');
  });
});
