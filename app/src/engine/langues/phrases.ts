// What the student reads and says: the sentence with his first name, and with his own choice in the cases to change (country,
// reason of the stay). The sound stays the model: when the words on the screen are not the ones heard, the screen says so.

import type { LangueInfo, Mot, Phrase, Replique, Semaine, Variante } from '../../content/langues';

type Nom = LangueInfo['voix']['A'];

export interface Moi {
  prenom: string;
  choix: Record<string, string>;             // case -> id chosen
  voix: LangueInfo['voix'];                  // A: the other person; B: the name heard where the first name is written
}

export interface Dit {
  cle: string;
  chinois: string;
  pinyin: string;
  fr: string;
  son: string | null;
  relue_le: string | null;
  modele: string | null;                     // the meaning of what is heard, when it is not what is shown
  nom: string | null;                        // the name heard where the first name of the student is written, or left blank
  extrait: boolean;                          // the sound is a whole sentence that holds this word
  dessin?: string;                           // the picture of a word
}

/** The first name in the place left for it. Before a space or the end, it takes the full stop the dots stood for. */
export function avecPrenom(text: string, prenom: string): string {
  const name = prenom.trim();
  return name === '' ? text : text.replace(/…+(?=([\s\S]?))/g, (_dots, after: string) => (after === '' || /\s/.test(after) ? `${name}.` : name));
}

/** The choices of the student, the first one of each case by default. */
export const choixDe = (langue: LangueInfo, dits: Record<string, string | null | undefined>): Record<string, string> =>
  Object.fromEntries(langue.cases.map((c) => [c.id, c.choix.find((one) => one.id === dits[c.id])?.id ?? c.choix[0]?.id ?? '']));

const variante = (all: readonly Variante[] | undefined, choix: Record<string, string>): Variante | null =>
  all?.find((one) => Object.entries(one.choix).every(([id, value]) => choix[id] === value)) ?? null;

export function dire(phrase: Phrase | Replique, moi: Moi): Dit {
  const mine = variante(phrase.variantes, moi.choix);
  const said = mine ?? phrase;
  const other: Nom | null = phrase.role === 'A' ? moi.voix.A : null;         // the other person says her own name
  const named = (text: string, name: string): string => (phrase.prenom ? avecPrenom(text, name) : text);
  return {
    cle: phrase.cle, chinois: named(said.chinois, other?.chinois ?? moi.prenom), pinyin: named(said.pinyin, other?.pinyin ?? moi.prenom),
    fr: named(said.fr_md, other?.pinyin ?? moi.prenom), nom: phrase.prenom && !other ? moi.voix.B.pinyin : null, son: mine?.son ?? phrase.son,
    relue_le: mine ? null : phrase.relue_le, modele: mine && mine.son === null ? phrase.fr_md.replace(/\s*…/g, '') : null, extrait: false,
  };
}

/** Anything a card names by its key: a word, a sentence, or a sound of its own (a block, a form to recognize). */
export function element(week: Semaine, key: string, moi: Moi): Dit | null {
  const phrase = week.phrases.find((one) => one.cle === key) ?? week.dialogues.flatMap((one) => one.repliques).find((one) => one.cle === key);
  if (phrase) return dire(phrase, moi);
  const mot = week.mots.find((one) => one.cle === key);
  if (mot) return duMot(mot);
  const son = week.sons.table[key];
  return son ? { cle: key, chinois: son.chinois, pinyin: son.pinyin, fr: son.fr_md ?? '', son: key, relue_le: son.relu_le, modele: null, nom: null, extrait: false } : null;
}

export const duMot = (mot: Mot): Dit => ({ cle: mot.cle, chinois: mot.chinois, pinyin: mot.pinyin, fr: mot.fr_md, son: mot.son, relue_le: null, modele: null, nom: null, extrait: mot.son_de === 'phrase', ...(mot.dessin ? { dessin: mot.dessin } : {}) });

/** Whether the card has just asked the very same thing: it is not asked twice. */
export const dejaDit = (corps: string | null | undefined, enonce: string): boolean => {
  const plain = (text: string): string => text.replace(/[\s\u00a0\u202f]+/g, ' ').trim();
  return plain(corps ?? '').endsWith(plain(enonce));
};
