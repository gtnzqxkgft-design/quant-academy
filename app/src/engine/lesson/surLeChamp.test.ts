import { describe, expect, it } from 'vitest';
import type { ChapterContent, NotionInfo } from '../../content/types';
import { choiceQuery, chosen, exerciseOf, FROM_QUIZ, sectionExercises, warmUp } from './surLeChamp';

const chapter = {
  sections: [{ cards: [{ kp: 'a' }, { kp: 'b' }, { kp: null }] }, { cards: [{ kp: 'c' }] }],
} as unknown as ChapterContent;

const notions = [
  { id: 'a', pool: ['M.C1.K01', 'M.C1.E01/1', 'M.C1.E01/2', 'M.C1.E02', 'M.C1.E05'] },
  { id: 'b', pool: ['M.C1.P1', 'M.C1.E03'] },
  { id: 'c', pool: ['M.C1.K09'] },
] as unknown as NotionInfo[];

describe('exercices proposés à la fin d\'une section', () => {
  it('reconnaît un exercice, avec ou sans jeu de valeurs', () => {
    expect(exerciseOf('M.C1.E08/2')).toBe('M.C1.E08');
    expect(exerciseOf('M.C1.K08')).toBeNull();
  });
  it('en propose trois au plus, une notion après l\'autre', () => {
    expect(sectionExercises(chapter, notions, 0, () => false)).toEqual(['M.C1.E01', 'M.C1.E02', 'M.C1.E03']);
  });
  it('saute ceux qui sont faits', () => {
    expect(sectionExercises(chapter, notions, 0, (id) => id === 'M.C1.E01')).toEqual(['M.C1.E02', 'M.C1.E03', 'M.C1.E05']);
  });
  it('ne propose rien quand la section n\'a que des questions de cartes', () => {
    expect(sectionExercises(chapter, notions, 1, () => false)).toEqual([]);
    expect(sectionExercises(chapter, notions, 7, () => false)).toEqual([]);
  });
  it('avant le quiz, en propose quatre sur tout le chapitre, jamais un déjà fait', () => {
    expect(warmUp(notions, () => false)).toEqual(['M.C1.E01', 'M.C1.E02', 'M.C1.E03', 'M.C1.E05']);
    expect(warmUp(notions, (id) => id !== 'M.C1.E05')).toEqual(['M.C1.E05']);
    expect(chosen(['M.C1.E01/1', 'M.C1.E02'], `${FROM_QUIZ}E02`)).toEqual(['M.C1.E02']);
  });
  it('passe par l\'adresse et revient', () => {
    const list = ['M.C1.E01/1', 'M.C1.E02', 'M.C1.E03'];
    expect(chosen(list, choiceQuery(['M.C1.E01', 'M.C1.E03']))).toEqual(['M.C1.E01/1', 'M.C1.E03']);
    expect(chosen(list, '')).toEqual([]);
    expect(chosen(list, 'E99')).toEqual([]);
  });
});
