import type { Question } from '../../content/types';
import { choiceOrder } from '../grading';

/** The order in which each row of a `classer` card shows its options, by part id. Rows with the same labels share one order, so
 * that a label keeps its place from row to row; the others are shuffled one by one. The file order often has the right answer first. */
export function sortOrders(question: Question): Record<string, number[]> {
  const labels = question.parts.map((part) => part.choix.map((choice) => choice.texte_md));
  const shared = [...new Set(labels[0] ?? [])];
  const same = labels.every((row) => row.length === shared.length && shared.every((label) => row.includes(label)));
  const common = choiceOrder(shared.length, question.id).map((k) => shared[k]!);
  return Object.fromEntries(question.parts.map((part, row) => [
    part.id,
    same ? common.map((label) => labels[row]!.indexOf(label)) : choiceOrder(part.choix.length, question.id + part.id),
  ]));
}
