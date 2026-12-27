// The numbers of academy/engine/rules.py that the grader uses. The parity tests check them against
// the values written by academy/tools/golden_web.py (index.json, field `rules`).

export const RULES = {
  MAX_ANSWER_CHARS: 200,
  EVAL_BIT_BUDGET: 4096,
  EQUIV_POINTS: 12,
  EQUIV_MIN_VALID: 6,
  EQUIV_MAX_DRAWS: 60,
} as const;
