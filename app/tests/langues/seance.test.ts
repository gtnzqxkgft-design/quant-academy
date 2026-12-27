// The day cut into what the screen shows, where it starts again, and what the student reads of a sentence: his first name, his own
// case, and what the sound says when it is not that.

import { describe, expect, it } from 'vitest';
import type { Moment, Phrase, Replique } from '../../src/content/langues';
import { avecPrenom, choixDe, dejaDit, dire, element, type Moi } from '../../src/engine/langues/phrases';
import { debutDe, etapesDe, noter, partFaite, partiesDe, reprendre, reste, slotsDe, suivant, transposer, type Parts, type Place } from '../../src/engine/langues/seance';
import { langue, week } from './semaine';

const [un, deux] = [week.jours[0]!, week.jours[1]!];
const place = (key: string, court = false): Place => ({ jour: 'zh.J2', key, court, ts: '', ms: 0 });

describe('la séance', () => {
  it('shows every card in order, the words to review, a rest between the parts, then the end', () => {
    const slots = slotsDe(un, false);
    expect(slots.filter((slot) => slot.kind === 'carte').map((slot) => slot.key)).toEqual(un.etapes.flatMap((etape) => etape.cartes.map((carte) => carte.id)));
    expect(slots.at(-1)).toMatchObject({ kind: 'fin', key: 'zh.J1.fin' });
    expect(slots.some((slot) => slot.kind === 'pause')).toBe(false);
    const second = slotsDe(deux, false);
    expect(second.filter((slot) => slot.kind === 'pause').map((slot) => slot.key)).toEqual(['zh.J2.matin', 'zh.J2.midi']);
    expect(second.filter((slot) => slot.kind === 'mots')).toHaveLength(deux.etapes.filter((etape) => etape.etape === 'reviser').length);
    expect(new Set(second.map((slot) => slot.key)).size).toBe(second.length);
  });

  it('a short day leaves out what it says, and its minutes add up', () => {
    for (const jour of [un, deux]) {
      expect(partiesDe(jour, false).reduce((sum, part) => sum + part.minutes, 0)).toBe(jour.duree_min);
      expect(partiesDe(jour, true).reduce((sum, part) => sum + part.minutes, 0)).toBe(jour.court_min);
      expect(etapesDe(jour, true).every((etape) => etape.court_min > 0)).toBe(true);
      expect(slotsDe(jour, true).length).toBeLessThanOrEqual(slotsDe(jour, false).length);
    }
    expect(slotsDe(deux, true).some((slot) => slot.key.endsWith('.midi'))).toBe(false);
  });

  it('starts again at the card left, and at the first one when the card is gone', () => {
    const slots = slotsDe(deux, false);
    for (const [k, slot] of slots.entries()) expect(reprendre(slots, place(slot.key))).toBe(k);
    expect([reprendre(slots, undefined), reprendre(slots, place('zh.J2.c99'))]).toEqual([0, 0]);
  });

  it('keeps its place when the day becomes short, or whole again', () => {
    const [whole, short] = [slotsDe(deux, false), slotsDe(deux, true)];
    for (const [k, slot] of whole.entries()) {
      const to = short[transposer(whole, k, short)]!;
      const after = whole.findIndex((one) => one.key === to.key);
      expect(after, slot.key).toBeGreaterThanOrEqual(k);                         // never back to a card already done
    }
    for (const [k, slot] of short.entries()) expect(whole[transposer(short, k, whole)]!.key).toBe(slot.key);
  });
});

/** Plays the day from a part, as the screen does: the keys seen, until the end or a stop. */
function jouerDepuis(moment: Moment, parts: Parts, stop: (key: string) => boolean = () => false): { seen: string[]; parts: Parts; fini: boolean } {
  const slots = slotsDe(deux, false);
  let [at, kept] = [debutDe(slots, moment, parts), parts];
  const seen: string[] = [];
  for (let turn = 0; turn < 200; turn += 1) {
    const slot = slots[at]!;
    kept = noter(kept, slot);
    seen.push(slot.key);
    if (slot.kind === 'fin' && !reste(slots, slot.etape.moment, kept)) return { seen, parts: kept, fini: true };
    if (stop(slot.key)) break;
    at = suivant(slots, at, kept);
  }
  return { seen, parts: kept, fini: false };
}

describe('les parties du jour', () => {
  const cards = slotsDe(deux, false).filter((slot) => slot.kind === 'carte' || slot.kind === 'mots').map((slot) => slot.key);

  it('goes from the morning to the end, each card once', () => {
    const { seen, fini } = jouerDepuis('matin', {});
    expect(fini).toBe(true);
    expect(seen).toEqual(slotsDe(deux, false).map((slot) => slot.key));
  });

  it.each([['soir'], ['midi']] as [Moment][])('begun by « %s »: what was skipped is not done, and the day ends when all of it is', (moment) => {
    const slots = slotsDe(deux, false);
    const first = jouerDepuis(moment, {}, (key) => key === (moment === 'soir' ? 'zh.J2.fin' : 'zh.J2.midi'));
    expect(first.fini).toBe(false);                                              // the part is over, the morning is left
    expect([partFaite(first.parts, moment), partFaite(first.parts, 'matin')]).toEqual([true, false]);
    expect(reste(slots, moment, first.parts)?.etape.moment).toBe('matin');
    const { seen, fini } = jouerDepuis(moment, {});
    expect(fini).toBe(true);
    expect([...seen].filter((key) => cards.includes(key)).sort()).toEqual([...cards].sort());       // each card once, whatever the order
  });

  it('keeps the place of a part while another one is taken', () => {
    const half = partiesDe(deux, false).find((part) => part.moment === 'soir')!;
    const key = slotsDe(deux, false)[half.debut + 1]!.key;
    const left = jouerDepuis('soir', {}, (one) => one === key);
    expect(left.parts['soir']).toBe(key);
    const back = jouerDepuis('matin', left.parts);
    expect(back.fini).toBe(true);
    expect(back.seen.filter((one) => one === key)).toHaveLength(1);
    expect(back.seen).not.toContain(slotsDe(deux, false)[half.debut]!.key);      // the evening starts again where it was left
  });
});

describe('ses phrases', () => {
  const moi = (change: Partial<Moi> = {}): Moi => ({ prenom: '', choix: choixDe(langue, {}), voix: langue.voix, ...change });

  it('puts the first name where it goes, with the full stop the dots stood for', () => {
    expect(avecPrenom('我叫……。很高兴认识你。', 'Alix')).toBe('我叫Alix。很高兴认识你。');
    expect(avecPrenom('Wǒ jiào … Nǐ jiào shénme míngzi?', 'Alix')).toBe('Wǒ jiào Alix. Nǐ jiào shénme míngzi?');
    expect(avecPrenom('Bonjour ! Je m\'appelle …', ' Alix ')).toBe('Bonjour ! Je m\'appelle Alix.');
    expect(avecPrenom('Je m\'appelle …', '  ')).toBe('Je m\'appelle …');
  });

  it('names what is heard when it is not what is written', () => {
    const phrase = week.phrases.find((one) => one.prenom)!;
    expect(dire(phrase, moi())).toMatchObject({ nom: langue.voix.B.pinyin });                    // no first name given: the dots are not what is heard
    const mine = dire(phrase, moi({ prenom: 'Alix' }));
    expect([mine.chinois.includes('Alix'), mine.pinyin.includes('Alix.'), mine.fr.includes('Alix.'), mine.nom]).toEqual([true, true, true, langue.voix.B.pinyin]);
  });

  it('leaves her own name to the other voice', () => {
    const line = week.dialogues.flatMap((scene) => scene.repliques).find((one) => one.role === 'A' && one.prenom)
      ?? { ...week.dialogues[0]!.repliques[0]!, role: 'A', prenom: true, chinois: '我叫……。', pinyin: 'Wǒ jiào …', fr_md: 'Je m\'appelle …' } as Replique;
    const said = dire(line, moi({ prenom: 'Alix' }));
    expect([said.chinois.includes(langue.voix.A.chinois), said.pinyin.includes(langue.voix.A.pinyin), said.chinois.includes('Alix'), said.nom]).toEqual([true, true, false, null]);
  });

  it('takes the case of the student, and says so when the sound is the one of the model', () => {
    const line = week.dialogues.flatMap((scene) => scene.repliques).find((one) => (one.variantes ?? []).length > 0)!;
    const other = line.variantes![0]!;
    const mine = dire(line, moi({ choix: { ...choixDe(langue, {}), ...other.choix } }));
    expect([mine.chinois, mine.relue_le, mine.son]).toEqual([other.chinois, null, other.son ?? line.son]);
    expect(mine.modele).toBe(other.son === null ? line.fr_md : null);
    expect(dire(line, moi())).toMatchObject({ chinois: line.chinois, modele: null });
    expect(choixDe(langue, { motif: 'inconnu' })).toEqual(choixDe(langue, {}));
  });

  it('finds a word, a sentence, a line or a sound of its own by its key', () => {
    const phrase: Phrase = week.phrases[0]!;
    expect(element(week, phrase.cle, moi())).toMatchObject({ cle: phrase.cle, son: phrase.son });
    const mot = week.mots.find((one) => one.son_de === 'phrase')!;
    expect(element(week, mot.cle, moi())).toMatchObject({ extrait: true, fr: mot.fr_md });
    const alone = Object.keys(week.sons.table).find((key) => key.startsWith('zh.f'))!;
    expect(element(week, alone, moi())).toMatchObject({ son: alone });
    expect(element(week, 'zh.m.rien', moi())).toBeNull();
  });

  it('does not ask twice what the card has just asked', () => {
    expect(dejaDit('On te répond d\'une syllabe.\nQue fait la voix\u202f?', 'Que fait la voix ?')).toBe(true);
    expect(dejaDit('Que fait la voix ? Écoute.', 'Que fait la voix ?')).toBe(false);
    expect(dejaDit(undefined, 'Que fait la voix ?')).toBe(false);
  });
});
