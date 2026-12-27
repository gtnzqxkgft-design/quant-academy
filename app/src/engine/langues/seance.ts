// The day of a language, cut into what the screen shows one after the other: a card, the words to review, a rest between the
// morning, the middle of the day and the evening, the end. Pure.

import type { CarteLangue, Etape, Jour, Moment } from '../../content/langues';

export const MOMENTS: Record<Moment, string> = { seance: 'Séance', matin: 'Matin', midi: 'Midi', soir: 'Soir' };

export type Slot =
  | { key: string; kind: 'carte'; etape: Etape; carte: CarteLangue; rang: number; sur: number }
  | { key: string; kind: 'mots'; etape: Etape }
  | { key: string; kind: 'pause'; etape: Etape; suite: Moment }        // the part of the day is over; `suite` comes later
  | { key: string; kind: 'fin'; etape: Etape };

/** The steps of the day: a short day leaves some out. */
export const etapesDe = (jour: Jour, court: boolean): Etape[] => jour.etapes.filter((etape) => (court ? etape.court_min : etape.duree_min) > 0);

export const minutesDe = (etape: Etape, court: boolean): number => (court ? etape.court_min : etape.duree_min);

export function slotsDe(jour: Jour, court: boolean): Slot[] {
  const etapes = etapesDe(jour, court);
  const out: Slot[] = [];
  etapes.forEach((etape, k) => {
    if (etape.etape === 'reviser') out.push({ key: etape.id, kind: 'mots', etape });
    etape.cartes.forEach((carte, rang) => out.push({ key: carte.id, kind: 'carte', etape, carte, rang, sur: etape.cartes.length }));
    const suite = etapes[k + 1]?.moment;
    if (suite !== undefined && suite !== etape.moment) out.push({ key: `${jour.id}.${etape.moment}`, kind: 'pause', etape, suite });
  });
  const last = etapes.at(-1);
  if (last) out.push({ key: `${jour.id}.fin`, kind: 'fin', etape: last });
  return out;
}

export interface Partie { moment: Moment; etapes: Etape[]; minutes: number; debut: number; fin: number }      // debut, fin: places in the slots

/** The parts of the day, and where each one starts. */
export function partiesDe(jour: Jour, court: boolean): Partie[] {
  const slots = slotsDe(jour, court);
  const out: Partie[] = [];
  slots.forEach((slot, k) => {
    const part = out.at(-1);
    if (slot.kind === 'fin' || slot.kind === 'pause') return;
    if (part?.moment !== slot.etape.moment) out.push({ moment: slot.etape.moment, etapes: [slot.etape], minutes: minutesDe(slot.etape, court), debut: k, fin: k });
    else {
      if (!part.etapes.includes(slot.etape)) {
        part.etapes.push(slot.etape);
        part.minutes += minutesDe(slot.etape, court);
      }
      part.fin = k;
    }
  });
  return out;
}

/** Where the student stopped, on this device. */
export interface Place { jour: string; key: string; court: boolean; ts: string; ms: number; parts?: Parts }

/** Each part of the day keeps its own place: the key of a slot, or « fait » once its last card is passed. */
export type Parts = Partial<Record<Moment, string>>;
const FAIT = 'fait';
export const partFaite = (parts: Parts | undefined, moment: Moment): boolean => parts?.[moment] === FAIT;

export const noter = (parts: Parts, slot: Slot): Parts =>
  (partFaite(parts, slot.etape.moment) ? parts : { ...parts, [slot.etape.moment]: slot.kind === 'pause' || slot.kind === 'fin' ? FAIT : slot.key });

/** What a part holds, in words: « réviser, écouter ». */
export const etapesDites = (etapes: readonly Etape[]): string => etapes.map((etape) => etape.titre.toLocaleLowerCase('fr')).join(', ');

/** Where a part opens: where it was left, or its first slot. */
export function debutDe(slots: readonly Slot[], moment: Moment, parts: Parts | undefined): number {
  const kept = slots.findIndex((slot) => slot.key === parts?.[moment]);
  return kept >= 0 ? kept : slots.findIndex((slot) => slot.etape.moment === moment);
}

/** The first part that is not done, when this one is over: the student took them in the order he wanted. */
export const reste = (slots: readonly Slot[], fini: Moment, parts: Parts | undefined): Slot | undefined =>
  slots.find((slot) => slot.kind !== 'fin' && slot.etape.moment !== fini && !partFaite(parts, slot.etape.moment));

/** The slot after this one. After the rest that closes a part: the first part that is not done, whatever the order; the end when
 * all are. The last part has no rest of its own: the end takes its place, and says what is left. */
export function suivant(slots: readonly Slot[], at: number, parts: Parts): number {
  const here = slots[at];
  if (here === undefined || (at + 1 >= slots.length && here.kind !== 'fin')) return Math.max(0, slots.length - 1);
  if (here.kind !== 'pause' && here.kind !== 'fin') return at + 1;
  const left = reste(slots, here.etape.moment, parts);
  return left ? debutDe(slots, left.etape.moment, parts) : slots.length - 1;
}

/** The place kept, in the day as it is now. A card that is gone (the day was written again meanwhile) gives the first one: nothing is
 * lost by hearing it twice. */
export function reprendre(slots: readonly Slot[], place: Place | undefined): number {
  if (place === undefined) return 0;
  return Math.max(0, slots.findIndex((slot) => slot.key === place.key));
}

/** The same place when the day becomes short (or whole again): the first slot of the same step, or of the one that follows. */
export function transposer(from: readonly Slot[], at: number, to: readonly Slot[]): number {
  for (let k = at; k < from.length; k += 1) {
    const found = to.findIndex((slot) => slot.key === from[k]!.key);
    if (found >= 0) return found;
  }
  return Math.max(0, to.length - 1);
}
