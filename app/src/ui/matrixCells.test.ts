import { describe, expect, it } from 'vitest';
import { gradePart } from '../engine/grading';
import type { QPart } from '../content/types';
import { cellsOf, compose, pour, sizeOf } from './matrixCells';

const part = (reponse: string): QPart => ({
  id: '', type: 'matrice', enonce_md: '', points: 1, niveau: 1, reponse, tolerance: '0', unite: null, forme: null, variables: [],
  acceptees: [], strict: false, choix: [], pieges: [], solution_md: '', lab: null,
} as unknown as QPart);
const EMPTY = [['', ''], ['', '']];

describe('la grille d\'une matrice', () => {
  it('prend la taille de la clé', () => {
    expect(sizeOf('1 ; 2 | 3 ; 4')).toEqual({ rows: 2, cols: 2 });
    expect(sizeOf('1 ; 2 ; 3')).toEqual({ rows: 1, cols: 3 });
    expect(sizeOf('1 | 2 | 3')).toEqual({ rows: 3, cols: 1 });
    expect(sizeOf('1 ; 2 | 3')).toBeNull();
    expect(sizeOf(null)).toBeNull();
  });

  it('écrit le texte que le correcteur lit, avec un point décimal', () => {
    expect(compose(EMPTY)).toBe('');
    expect(compose([['1,5', ' -2 '], ['1/3', '0']])).toBe('1.5 ; -2 | 1/3 ; 0');
    expect(gradePart(part('1.5 | 2'), compose([['1,5'], ['2']]), { seed: '' }).status).toBe('correct');
    expect(gradePart(part('1,5 ; -2 | 1/3 ; 0'), compose([['1,5', '-2'], ['2/6', '0']]), { seed: '' }).status).toBe('correct');
  });

  it('relit ce qu\'elle a écrit, même en partie, avec la virgule', () => {
    const size = { rows: 3, cols: 1 };
    expect(cellsOf(compose([[''], ['5,5'], ['']]), size)).toEqual([[''], ['5,5'], ['']]);
    expect(cellsOf('', { rows: 2, cols: 2 })).toEqual(EMPTY);
    expect(cellsOf('[[1, 2], [3, 4]]', { rows: 2, cols: 2 })).toEqual([['1', '2'], ['3', '4']]);
    expect(cellsOf('1 ; 2 ; 3', { rows: 2, cols: 2 })).toBeNull();
    expect(cellsOf('é{', { rows: 2, cols: 2 })).toBeNull();
  });

  it('un signe de séparation passe à la case suivante, une matrice collée remplit la grille', () => {
    const start = [['', '9'], ['', '']];
    expect(pour(start, '7', 0, 0)).toEqual({ cells: [['7', '9'], ['', '']], row: 0, col: 0 });
    expect(pour(start, '7;', 0, 0)).toEqual({ cells: [['7', '9'], ['', '']], row: 0, col: 1 });
    expect(pour(start, '7|', 0, 0)).toEqual({ cells: [['7', '9'], ['', '']], row: 1, col: 0 });
    expect(pour(start, '1 ; 2 | 3 ; 4', 1, 1)).toEqual({ cells: [['1', '2'], ['3', '4']], row: 1, col: 1 });
    expect(pour(start, '[[1, 2], [3, 4]]', 0, 0).cells).toEqual([['1', '2'], ['3', '4']]);
    expect(pour(start, '1\t2\n3\t4\n', 0, 0).cells).toEqual([['1', '2'], ['3', '4']]);
    expect(pour(start, '5 ; 6 ; 7 ; 8 ; 9', 1, 0)).toEqual({ cells: [['', '9'], ['5', '6']], row: 1, col: 1 });
    expect(pour([['', '', '']], '1;2;3', 0, 0).cells).toEqual([['1', '2', '3']]);
  });
});
