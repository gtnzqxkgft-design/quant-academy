// Prices heard and typed in figures: the draw, how the answer is read, what an error says, the log and the screen « Oreille ».

import { describe, expect, it } from 'vitest';
import type { Prix } from '../../src/content/langues';
import { compter, decoupage, diagnostic, lireReponse, prixFaits, tiragePrix, toutesLesEcoutes } from '../../src/engine/langues/prix';
import { reunir } from '../../src/engine/langues/reunir';
import { deriveLangue, listenAnswered, missedPairs, missedPrices, wordCards } from '../../src/store/langues';
import { at, week } from './semaine';

const prix = (valeur: number, jour = 1, sons = [`zh.prix.${valeur}`]): Prix => ({ cle: `zh.prix.${valeur}`, valeur, jour, chinois: '块', pinyin: 'kuài', sons });
const liste = [5, 15, 35, 53, 80, 99, 105, 250].map((n) => prix(n));

describe('the draw of prices', () => {
  it('repeats none before all of them went by, and never the same twice in a row', () => {
    for (let seed = 0; seed < 300; seed += 1) {
      const out = tiragePrix(liste, 20, `s${seed}`).map((one) => one.prix.valeur);
      expect(out).toHaveLength(20);
      expect(new Set(out.slice(0, 8)).size).toBe(8);
      expect(new Set(out.slice(8, 16)).size).toBe(8);
      expect(out.some((n, k) => n === out[k - 1])).toBe(false);
    }
  });
  it('takes one of the voices, both of them over many draws', () => {
    const deux = prix(35, 1, ['zh.prix.35', 'zh.prix.35.2']);
    expect(new Set(Array.from({ length: 40 }, (_, k) => tiragePrix([deux], 1, `v${k}`)[0]!.son))).toEqual(new Set(deux.sons));
  });
  it('« Oreille »: every price once, the missed ones first', () => {
    const out = toutesLesEcoutes(liste, ['prix:80', 'prix:15', 'prix:999'], 'x').map((one) => one.prix.valeur);
    expect(out.slice(0, 2)).toEqual([80, 15]);
    expect([...out].sort((a, b) => a - b)).toEqual(liste.map((one) => one.valeur));
  });
  it('only the days done give their prices', () => {
    expect(prixFaits([prix(5), prix(15, 2)], new Set())).toEqual([]);
    expect(prixFaits([prix(5), prix(15, 2)], new Set([1])).map((one) => one.valeur)).toEqual([5]);
  });
});

describe('the answer', () => {
  it('ignores spaces and the currency', () => {
    for (const text of ['35', ' 3 5 ', '35 ¥', '¥35', '35元', '35 块', '３５', '035', '35\u202f￥']) expect(lireReponse(text), text).toBe(35);
  });
  it('no figure, or something else than figures: not an answer', () => {
    for (const text of ['', '   ', '¥', '块', 'abc', '35a', '3,5', '-35']) expect(lireReponse(text), text).toBeNull();
  });
  it('says which part is wrong, without the answer', () => {
    const cases: [number, number, RegExp][] = [
      [35, 53, /inversé deux chiffres/], [105, 150, /inversé deux chiffres/], [35, 45, /La dizaine ne va pas/], [35, 36, /L'unité ne va pas/],
      [15, 5, /oublié 十/], [30, 3, /oublié 十/], [250, 350, /Les centaines ne vont pas/], [105, 5, /Les centaines ne vont pas/],
      [1250, 2250, /Les milliers ne vont pas/], [35, 47, /La dizaine et l'unité ne vont pas/], [35, 135, /Les centaines ne vont pas/],
    ];
    for (const [bon, saisi, dit] of cases) {
      const said = diagnostic(saisi, bon);
      expect(said, `${bon}/${saisi}`).toMatch(dit);
      expect(said).not.toContain(String(bon));
    }
  });
  it('writes the price cut as it is said', () => {
    expect(decoupage('三十五块')).toBe('3-10-5');
    expect(decoupage('两百五十块')).toBe('2-100-5-10');
    expect(decoupage('一百零五元')).toBe('1-100-0-5');
  });
});

describe('the log', () => {
  const event = listenAnswered({ serie: 'zh.prix', ecoutes: 20, reussites: 16, paires_ratees: [], prix_rates: ['prix:35', 'prix:80', 'prix:35'], duree_ms: 60_000 });
  const paires = listenAnswered({ serie: 'zh.oreille', ecoutes: 4, reussites: 3, paires_ratees: ['ma1-ma4'], duree_ms: 1_000 });
  const state = deriveLangue([at(paires, '2026-12-28T10:00:00'), ...Array.from({ length: 30 }, (_, k) => at(event, `2026-12-28T11:${String(k).padStart(2, '0')}:00`))]);
  it('keeps the missed prices apart from the pairs: an older app reads the pairs as before', () => {
    expect(event.payload['paires_ratees']).toEqual([]);
    expect(missedPrices(state).slice(0, 2)).toEqual(['prix:35', 'prix:80']);
  });
  it('series of prices push no pair out of the last series, and are no word', () => {
    expect(missedPairs(state)).toEqual([{ id: 'ma1-ma4', times: 1 }]);
    expect(wordCards(state, [week])).toEqual([]);
  });
});

describe('several weeks', () => {
  it('the prices of the weeks are gathered once each', () => {
    const one = { ...week, prix: [prix(5)] };
    const two = { ...week, id: 'zh.S2', prix: [prix(5), prix(15, 8)] };
    expect(reunir([one, two]).prix!.map((p) => p.valeur)).toEqual([5, 15]);
  });
});

describe('the sum of a series', () => {
  it('counts a price once, right only at the first try', () => {
    const sum = { ecoutes: 0, reussites: 0, ratees: [] as string[] };
    compter(sum, true, true, prix(35));
    compter(sum, true, false, prix(80));
    compter(sum, false, true, prix(80));
    compter(sum, true, false, prix(15));
    compter(sum, false, false, prix(15));
    expect(sum).toEqual({ ecoutes: 3, reussites: 1, ratees: ['prix:80', 'prix:15'] });
  });
});
