// The example week (tests/academy/fixtures/semaine_zh, compiled into contenu/) read as the app will read it: the list of
// files, the bundle of sounds, the order of the answers. The shape of the JSON is checked by tests/academy/test_langues.py.

import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { displayOrder, grade } from '../../src/engine/grading';
import { readList } from '../../src/offline/kept';
import { INDEX_LANGUES, LANGUES_PATH, SONS_PATH } from '../../src/content/langues';
import type { CarteLangue, FichiersLangues, IndexLangues, Semaine } from '../../src/content/langues';

const folder = fileURLToPath(new URL('./contenu/', import.meta.url));
const read = <T>(path: string): T => JSON.parse(readFileSync(folder + path, 'utf8')) as T;

const files = read<FichiersLangues>('fichiers.json');
const index = read<IndexLangues>(INDEX_LANGUES);
const info = index.langues[0]!.semaines[0]!;
const week = read<Semaine>(info.chemin);
const bundle = readFileSync(folder + week.sons.chemin);
const cards = week.jours.flatMap((day) => day.etapes.flatMap((step) => step.cartes));

/** Every sound a card plays, by its key. */
function heard(card: CarteLangue): string[] {
  const shown = (key: string) => week.mots.find((word) => word.cle === key)?.son ?? week.phrases.find((item) => item.cle === key)?.son ?? key;
  const asked = (ref: string) => {
    const question = week.questions[ref]!;
    return [...question.sons, ...question.parts[0]!.choix.flatMap((choice) => choice.son ?? [])];
  };
  const scene = (key: string) => week.dialogues.find((item) => item.cle === key)!.repliques.map((line) => line.son);
  switch (card.kind) {
    case 'carte': return (card.elements ?? []).map(shown);
    case 'repeter': return card.elements.map(shown);
    case 'predire': return asked(card.ref);
    case 'recap': return card.refs.flatMap(asked);
    case 'dialogue': return scene(card.dialogue);
    case 'dire': return card.dialogue ? scene(card.dialogue) : (card.phrases ?? []).map(shown);
    case 'ecouter':
      if (card.serie?.type === 'tons') return card.serie.tons.map((tone) => tone.son);
      if (card.serie?.type === 'prix') return week.prix!.filter((one) => (card.serie as { prix: number[] }).prix.includes(one.valeur)).flatMap((one) => one.sons);
      if (card.serie) return card.serie.paires.flatMap((id) => week.paires.find((pair) => pair.id === id)!.cotes.map((side) => side.son));
      return asked(card.ref!);
  }
}

describe('la semaine d\'exemple des langues', () => {
  it('names every file under its own key of fichiers.json', () => {
    expect(Object.keys(files.langues!).every((path) => LANGUES_PATH.test(path))).toBe(true);
    expect(Object.keys(files.sons!).every((path) => SONS_PATH.test(path))).toBe(true);
    expect(files.fichiers).toEqual({});
    expect(files.sons![week.sons.chemin]!.slice(0, 2)).toEqual([week.sons.empreinte, week.sons.octets]);
    expect(info.sons.chemin).toBe(week.sons.chemin);
  });

  it('leaves the list readable by an app that knows nothing of the languages', () => {
    const list = { ...files, fichiers: { 'chapters/MATH-101.C1.json': ['0123456789abcdef', 10, 5] } };
    expect(readList(list)).not.toBeNull();
    const moved = { ...list, fichiers: { ...list.fichiers, ...files.sons } };      // under `fichiers`, it would refuse everything
    expect(readList(moved)).toBeNull();
  });

  it('cuts whole sounds out of the bundle', () => {
    expect(createHash('sha256').update(bundle).digest('hex').slice(0, 16)).toBe(week.sons.empreinte);
    for (const sound of Object.values(week.sons.table)) {
      const part = bundle.subarray(sound.debut, sound.debut + sound.octets);
      expect(part.length).toBe(sound.octets);
      expect(part.toString('latin1', 4, 8)).toBe('ftyp');
    }
  });

  it('has a card of each kind, and a sound for everything they play', () => {
    expect(new Set(cards.map((card) => card.kind)).size).toBe(7);
    for (const card of cards) for (const key of heard(card)) expect(week.sons.table[key], `${card.id} ${key}`).toBeDefined();
  });

  it('numbers the answers that are sounds in the order of the screen, and the usual grader takes them', () => {
    const question = week.questions['zh.S1.K01']!;
    const part = question.parts[0]!;
    const shown = displayOrder(part, question.id + part.id).map((place) => part.choix[place]!.texte_md);
    expect(shown).toEqual(['Son 1', 'Son 2', 'Son 3']);
    const good = part.choix.findIndex((choice) => choice.correct);
    expect(grade(question, { [part.id]: [good] }).status).toBe('correct');
  });
});
