// The order of what a series plays. Nothing in it can be guessed: the whole list is drawn at once, each answer as often as the
// others. A draw by rounds (one of each, then one of each again) told every second answer without a sound. Pure: the same seed
// always gives the same order.

import type { Paire, SeriePaires, SerieTons } from '../../content/langues';

const SUITE_MAX = 4;                         // the same answer never comes more often than this in a row

/** Numbers from 0 to 1, always the same ones for the same seed. */
export function hasard(seed: string): () => number {
  let h = 1779033703 ^ seed.length;
  for (const letter of seed) {
    h = Math.imul(h ^ letter.codePointAt(0)!, 3432918353);
    h = (h << 13) | (h >>> 19);
  }
  return () => {
    h = (h + 0x6d2b79f5) | 0;
    let t = Math.imul(h ^ (h >>> 15), 1 | h);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/** Always the same draw for the same seed: a card shown again keeps its answers in place. */
export function shuffled<T>(list: readonly T[], seed: string, next: () => number = hasard(seed)): T[] {
  const out = [...list];
  for (let k = out.length - 1; k > 0; k -= 1) {
    const at = Math.floor(next() * (k + 1));
    [out[k], out[at]] = [out[at]!, out[k]!];
  }
  return out;
}

export interface Ecoute {
  son: string;
  bon: string;                               // id of the right answer
  reponses: { id: string; label: string; son?: string; fr?: string }[];
  paire?: string;
}

/** `n` sounds, each one as often as the others (one more at most), in an order that says nothing. */
function melange(sons: readonly Ecoute[], n: number, seed: string): Ecoute[] {
  if (sons.length === 0) return [];
  const next = hasard(seed);
  const out = shuffled(Array.from({ length: n }, (_, k) => sons[k % sons.length]!), seed, next);
  for (let k = SUITE_MAX; k < out.length; k += 1) {
    const bon = out[k]!.bon;
    if (!out.slice(k - SUITE_MAX, k).every((one) => one.bon === bon)) continue;
    const others = out.flatMap((one, at) => (at > k && one.bon !== bon ? [at] : []));
    // Nothing else is left at the end: all of it is drawn again, further in the same numbers.
    if (others.length === 0) return melange(sons, n, `${seed}+`);
    const at = others[Math.floor(next() * others.length)]!;
    [out[k], out[at]] = [out[at]!, out[k]!];
  }
  return out;
}

/** The sounds of some pairs. A pair given twice comes twice as often. */
export function tiragePaires(paires: readonly Paire[], n: number, seed: string): Ecoute[] {
  return melange(paires.flatMap((paire) => paire.cotes.map((cote, k): Ecoute => ({
    son: cote.son, bon: String(k), paire: paire.id, reponses: paire.cotes.map((one, i) => ({ id: String(i), label: one.etiquette, son: one.son, fr: one.fr_md ?? '' })),
  }))), n, seed);
}

export function tirageDe(serie: SeriePaires | SerieTons, paires: readonly Paire[], seed: string): Ecoute[] {
  if (serie.type === 'paires') return tiragePaires(serie.paires.flatMap((id) => paires.find((one) => one.id === id) ?? []), serie.ecoutes, seed);
  const labels = [...new Map([...serie.tons].sort((a, b) => a.ton - b.ton).map((tone) => [tone.ton, tone.etiquette]))];
  return melange(serie.tons.map((tone) => ({
    son: tone.son, bon: String(tone.ton), reponses: labels.map(([ton, label]) => ({ id: String(ton), label })),
    paire: paires.find((one) => one.cotes.some((side) => side.son === tone.son))?.id,
  })), serie.ecoutes, seed);
}
