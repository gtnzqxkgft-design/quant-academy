// The order of the series (src/engine/langues/tirage.ts): nobody answers right without listening. Three ways of answering with the
// sound off are played over a thousand draws of every series of the real week and of « Oreille ».

import { describe, expect, it } from 'vitest';
import type { Paire, Serie } from '../../src/content/langues';
import { hasard, shuffled, tirageDe, tiragePaires, type Ecoute } from '../../src/engine/langues/tirage';

const paire = (id: string): Paire => ({
  id, contraste: 'tons', jour: 1,
  cotes: [1, 2].map((k) => ({ chinois: `${id}${k}`, pinyin: `${id}${k}`, etiquette: k === 1 ? 'Elle monte' : 'Elle tombe', son: `zh.o.${id}.${k}` })),
});
const paires = ['a', 'b', 'c', 'd'].map(paire);
const tons: Serie = { type: 'tons', ecoutes: 36, tons: Array.from({ length: 16 }, (_, k) => ({ son: `zh.s.${k}`, ton: (k % 4) + 1, etiquette: `ton ${(k % 4) + 1}` })) };
const TIRAGES = 1000;
const seeds = Array.from({ length: TIRAGES }, (_, k) => `zh.J1.c06${1_766_500_000_000 + k * 7919}`);

const SERIES: [string, number, (seed: string) => Ecoute[]][] = [
  ['une paire, 16 sons', 16, (seed) => tiragePaires(paires.slice(0, 1), 16, seed)],
  ['une paire, 12 sons', 12, (seed) => tiragePaires(paires.slice(0, 1), 12, seed)],
  ['deux paires, 24 sons', 24, (seed) => tiragePaires(paires.slice(0, 2), 24, seed)],
  ['trois paires, 24 sons', 24, (seed) => tiragePaires(paires.slice(0, 3), 24, seed)],
  ['Oreille, une paire de plus deux fois', 90, (seed) => tiragePaires([...paires, paires[0]!], 90, seed)],
];

/** How often a rule that listens to nothing is right: what it answers comes from the answers before. */
function part(tirage: (seed: string) => Ecoute[], regle: (bons: readonly string[], k: number, items: readonly Ecoute[]) => string | null): number {
  let [right, all] = [0, 0];
  for (const seed of seeds) {
    const items = tirage(seed);
    const bons = items.map((one) => one.bon);
    for (let k = 1; k < items.length; k += 1) {
      const said = regle(bons, k, items);
      if (said === null) continue;
      all += 1;
      right += said === bons[k] ? 1 : 0;
    }
  }
  return right / all;
}
const autre = (bon: string): string => (bon === '0' ? '1' : '0');

describe('le tirage des séries', () => {
  it.each(SERIES)('%s: no rule finds the answer without the sound', (_name, n, tirage) => {
    expect(tirage(seeds[0]!)).toHaveLength(n);
    expect(part(tirage, (bons, k) => autre(bons[k - 1]!))).toBeLessThan(0.6);                                  // always the other one
    expect(part(tirage, (bons, k) => (k % 2 === 1 ? autre(bons[k - 1]!) : bons[k - 1]!))).toBeLessThan(0.6);   // the other one, then the same
    expect(part(tirage, (bons, k, items) => {                                                                  // the other side of the same pair
      const before = items.slice(0, k).map((one) => one.paire).lastIndexOf(items[k]!.paire);
      return before < 0 ? null : autre(bons[before]!);
    })).toBeLessThan(0.6);
  });

  it('plays each side as often as the other, and the same answer four times in a row at most', () => {
    for (const [name, n, tirage] of SERIES.slice(0, 4)) {
      for (const seed of seeds) {
        const items = tirage(seed);
        const times = new Map<string, number>();
        for (const one of items) times.set(one.son, (times.get(one.son) ?? 0) + 1);
        expect(Math.max(...times.values()) - Math.min(...times.values()), name).toBeLessThanOrEqual(1);
        expect(items.filter((one) => one.bon === '0'), name).toHaveLength(n / 2);
        expect(items.some((one, k) => k >= 4 && [1, 2, 3, 4].every((back) => items[k - back]!.bon === one.bon)), name).toBe(false);
      }
    }
  });

  it('mixes the four tones: each as often as the others, the answers always in the same place', () => {
    for (const seed of seeds.slice(0, 200)) {
      const items = tirageDe(tons, paires, seed);
      expect(items).toHaveLength(36);
      expect(['1', '2', '3', '4'].map((ton) => items.filter((one) => one.bon === ton).length)).toEqual([9, 9, 9, 9]);
      expect(items.every((one) => one.reponses.map((answer) => answer.id).join('') === '1234')).toBe(true);
    }
    expect(part((seed) => tirageDe(tons, paires, seed), (bons, k) => String((Number(bons[k - 1]) % 4) + 1))).toBeLessThan(0.35);
  });

  it('gives the same order for the same seed, another one for another', () => {
    expect(tiragePaires(paires, 24, 'x')).toEqual(tiragePaires(paires, 24, 'x'));
    expect(new Set(seeds.map((seed) => tiragePaires(paires.slice(0, 1), 16, seed).map((one) => one.bon).join(''))).size).toBeGreaterThan(900);
    expect(tiragePaires([], 16, 'x')).toEqual([]);
    expect([shuffled([1, 2, 3, 4], 'x'), shuffled([], 'x')]).toEqual([shuffled([1, 2, 3, 4], 'x'), []]);
  });

  it('puts each element in each place as often as the others', () => {
    const first = seeds.map((seed) => shuffled([0, 1, 2], seed)[0]);
    for (const value of [0, 1, 2]) expect(first.filter((one) => one === value).length / TIRAGES).toBeCloseTo(1 / 3, 1);
    const next = hasard('x');
    expect(Array.from({ length: 1000 }, next).every((value) => value >= 0 && value < 1)).toBe(true);
  });
});
