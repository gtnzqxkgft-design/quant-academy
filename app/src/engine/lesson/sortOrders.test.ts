import { describe, expect, it } from 'vitest';
import type { Question } from '../../content/types';
import { sortOrders } from './sortOrders';

const question = (id: string, rows: string[][]): Question => ({
  id, parts: rows.map((labels, k) => ({ id: 'abcdef'[k]!, type: 'qcm', choix: labels.map((texte_md) => ({ texte_md })) })),
} as unknown as Question);

describe('sortOrders', () => {
  it('keeps every label at the same place when the rows share their labels', () => {
    const rows = [['Oui', 'Non', 'Parfois'], ['Non', 'Parfois', 'Oui'], ['Parfois', 'Oui', 'Non']];
    const orders = sortOrders(question('M.C1.K01', rows));
    const shown = rows.map((row, k) => orders['abc'[k]!]!.map((index) => row[index]));
    expect(shown[1]).toEqual(shown[0]);
    expect(shown[2]).toEqual(shown[0]);
    expect([...shown[0]!].sort()).toEqual(['Non', 'Oui', 'Parfois']);
  });

  it('gives every row all its options when the labels differ', () => {
    const orders = sortOrders(question('M.C1.K02', [['A', 'B', 'C'], ['D', 'E', 'F', 'G']]));
    expect([...orders.a!].sort()).toEqual([0, 1, 2]);
    expect([...orders.b!].sort()).toEqual([0, 1, 2, 3]);
  });

  it('does not leave the first option of the file first everywhere', () => {
    let first = 0;
    for (let n = 0; n < 300; n += 1) if (sortOrders(question(`M.C1.K${n}`, [['A', 'B', 'C'], ['D', 'E', 'F']])).a![0] === 0) first += 1;
    expect(first).toBeGreaterThan(60);
    expect(first).toBeLessThan(140);
  });
});
