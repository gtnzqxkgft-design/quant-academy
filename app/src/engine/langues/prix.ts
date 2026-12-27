// Prices heard, typed in figures (docs/quant_academy/LANGUES.md): the order they come in, how the answer is read, and what is
// said of a wrong one without giving the right one. Pure: the same seed always gives the same order.

import type { Prix } from '../../content/langues';
import { hasard, shuffled } from './tirage';

export interface EcoutePrix {
  prix: Prix;
  son: string;                               // one of its voices
}

const voix = (list: readonly Prix[], seed: string): EcoutePrix[] => {
  const next = hasard(`${seed}:voix`);
  return list.map((prix) => ({ prix, son: prix.sons[Math.floor(next() * prix.sons.length)]! }));
};

/** `n` prices: none comes back before all of them went by, and none twice in a row. */
export function tiragePrix(list: readonly Prix[], n: number, seed: string): EcoutePrix[] {
  if (list.length === 0) return [];
  const next = hasard(seed);
  const out: Prix[] = [];
  for (let tour = 0; out.length < n; tour += 1) {
    const all = shuffled(list, `${seed}:${tour}`, next);
    if (all.length > 1 && all[0] === out.at(-1)) all.push(all.shift()!);
    out.push(...all);
  }
  return voix(out.slice(0, n), seed);
}

/** « Oreille »: each price once, the missed ones first (`rates`: their keys as the log says them, 'prix:35'). */
export function toutesLesEcoutes(list: readonly Prix[], rates: readonly string[], seed: string): EcoutePrix[] {
  const first = rates.flatMap((id) => list.find((one) => id === rateDe(one)) ?? []);
  return voix([...first, ...shuffled(list.filter((one) => !first.includes(one)), seed)], seed);
}

export const rateDe = (prix: Prix): string => `prix:${prix.valeur}`;

export const prixFaits = (list: readonly Prix[], faits: ReadonlySet<number>): Prix[] => list.filter((one) => faits.has(one.jour));

/** The number typed, spaces and currency aside. null: nothing that is a number, which is no mistake. */
export function lireReponse(text: string): number | null {
  const left = text.normalize('NFKC').replace(/[\s¥元块]/g, '');
  return /^\d+$/.test(left) ? Number(left) : null;
}

const PARTIES = ['L\'unité', 'La dizaine', 'Les centaines', 'Les milliers'];          // from the right
const PLURIEL = [false, false, true, true];

/** What is wrong in a wrong answer, never what was right. */
export function diagnostic(saisi: number, bon: number): string {
  const [a, b] = [String(saisi), String(bon)];
  const moved = [...b].flatMap((figure, k) => (a[k] === figure ? [] : [k]));
  if (a.length === b.length && moved.length === 2 && a[moved[0]!] === b[moved[1]!] && a[moved[1]!] === b[moved[0]!]) return 'Tu as inversé deux chiffres.';
  if ((bon % 100 >= 10 && bon % 100 <= 19 && saisi === bon - 10) || (bon % 10 === 0 && saisi * 10 === bon)) return 'Tu as oublié 十, le « dix ».';
  const rang = (n: number, k: number): number => Math.floor(n / 10 ** k) % 10;
  const wrong = [3, 2, 1, 0].filter((k) => rang(saisi, k) !== rang(bon, k));
  if (saisi > 9999) return 'Ton nombre est trop long.';
  const names = wrong.map((k, i) => (i === 0 ? PARTIES[k]! : PARTIES[k]!.replace(/^L/, 'l')));
  const many = wrong.length > 1 || PLURIEL[wrong[0]!]!;
  const said = names.length === 1 ? names[0]! : `${names.slice(0, -1).join(', ')} et ${names.at(-1)}`;
  return `${said} ne ${many ? 'vont' : 'va'} pas.`;
}

const CHIFFRES: Readonly<Record<string, string>> = {
  零: '0', 〇: '0', 一: '1', 幺: '1', 二: '2', 两: '2', 三: '3', 四: '4', 五: '5', 六: '6', 七: '7', 八: '8', 九: '9', 十: '10', 百: '100', 千: '1000',
};

/** The price cut as it is said: 三十五块 is « 3-10-5 ». */
export const decoupage = (chinois: string): string => [...chinois].flatMap((letter) => CHIFFRES[letter] ?? []).join('-');


/** One try counted: a price is one listening, right only when it was at the first try. */
export function compter(sum: { ecoutes: number; reussites: number; ratees: string[] }, premier: boolean, juste: boolean, prix: Prix): void {
  if (!premier) return;
  sum.ecoutes += 1;
  if (juste) sum.reussites += 1;
  else sum.ratees.push(rateDe(prix));
}
