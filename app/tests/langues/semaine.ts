// The example week, read once for the tests of the languages, and the words and days a test needs besides it.

import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { INDEX_LANGUES } from '../../src/content/langues';
import type { FichiersLangues, IndexLangues, Mot, Semaine } from '../../src/content/langues';
import type { QaEvent } from '../../src/store/db';
import type { DayInfo } from '../../src/store/langues';

const folder = fileURLToPath(new URL('./contenu/', import.meta.url));
export const bytesOf = (path: string): Buffer => readFileSync(folder + path);
const read = <T>(path: string): T => JSON.parse(bytesOf(path).toString('utf8')) as T;

export const files = read<FichiersLangues>('fichiers.json');
export const index = read<IndexLangues>(INDEX_LANGUES);
export const langue = index.langues[0]!;
export const info = langue.semaines[0]!;
export const week = read<Semaine>(info.chemin);

/** Seven days, as the real first week will have them. */
export const sept: DayInfo[] = Array.from({ length: 7 }, (_, k) => ({ id: `zh.J${k + 1}`, n: k + 1, titre: `Jour ${k + 1}`, duree_min: 45, court_min: 25, mots: 5, phrases: 2, semaine: 'zh.S1' }));

export const mot = (n: number, jour: number, more: Partial<Mot> = {}): Mot => ({
  cle: `zh.m.${n}`, jour, chinois: `字${n}`, pinyin: `zì${n}`, fr_md: `sens ${n}`, fr_html: `sens ${n}`, sens: 2, son: `zh.m.${n}`, son_de: 'mot', a_eviter: [], ...more,
});
export const avecMots = (mots: Mot[]): Semaine => ({ ...week, mots });

let serial = 0;

/** An event built by the app, at this hour of the student (Paris in the tests: the machine's own zone, read the same way everywhere). */
export function at(event: QaEvent, when: string): QaEvent {
  serial += 1;
  return { ...event, event_id: `00000000-0000-4000-9000-${String(serial).padStart(12, '0')}`, ts: new Date(when).toISOString().slice(0, 19) + '.000001Z' };
}
