// Browser grader of Quant Academy v2 (docs/quant_academy/V2.md §4): a TypeScript port of
// academy/engine/mathparse.py and academy/engine/grading.py whose verdicts are checked against the
// Python engine on every question of the curriculum (app/tests/grading.parity.test.ts).
//
//   import { grade, gradePart, previewSafe } from '../engine/grading';
//   grade(question, { '': '3/4' })                     -> GradeResult (same fields as Python)
//   gradePart(part, '0,75', { seed: partSeed(question.id, part.id) })
//   previewSafe(part, '2x + 1')                        -> « Lu comme » LaTeX, or the reading error

export {
  CHOICE_TYPES, CODE, CONTENT_DEFECT_MESSAGE, LIMITE, MATH_TYPES, NOT_A_TRY_MESSAGE, NUMEROS, ORDER_TYPE, STATUSES, TAG_FRACTION_REDUCIBLE,
  TAG_PERCENT, choiceOrder, combineStatus, displayOrder, fold, grade, gradePart, incompleteParts, keyText, normalizeRaw,
  nearestOrder, outputForm, partSeed, preview, previewSafe, SORTIE, startOrder,
} from './grading';
export type { GradePartOptions, GradeResult, PartResult, Preview, Status } from './grading';
export {
  checkForm, equivalent, evaluate, isExact, normalize, numberToLatex, parseExpression, parseFraction, parseNumber,
  parseSet, setToLatex, setsEqual, toLatex,
} from './mathparse';
export type { Interval, Node, SolutionSet } from './mathparse';
export { MATRIX_MAX, parseMatrix, splitMatrix } from './objects';
export { EvalError, ParseError } from './errors';
export { RULES } from './rules';
