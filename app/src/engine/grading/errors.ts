// Exceptions of the grading port. They mirror the Python exceptions that academy/engine/mathparse.py
// and academy/engine/grading.py raise or catch, so that every `except` clause can be ported as is.

/** Input could not be read (mathparse.ParseError); `message_fr` is shown to the student. */
export class ParseError extends Error {
  readonly message_fr: string;
  constructor(message_fr: string) {
    super(message_fr);
    this.name = 'ParseError';
    this.message_fr = message_fr;
  }
}

/** Division by zero, domain error, non-finite result, size budget (mathparse.EvalError). */
export class EvalError extends Error {
  readonly message_fr: string;
  constructor(message_fr: string) {
    super(message_fr);
    this.name = 'EvalError';
    this.message_fr = message_fr;
  }
}

/** Python's OverflowError (float conversion of a huge ratio, float ** or math.exp overflow). */
export class PyOverflowError extends Error {
  constructor(message = 'Numerical result out of range') {
    super(message);
    this.name = 'PyOverflowError';
  }
}

/** Python's ZeroDivisionError (Fraction with a zero denominator). */
export class PyZeroDivisionError extends Error {
  constructor(message = 'division by zero') {
    super(message);
    this.name = 'PyZeroDivisionError';
  }
}

/** Python's ValueError raised by a helper (unknown forme, invalid raw answer). */
export class PyValueError extends Error {
  constructor(message: string) {
    super(message);
    this.name = 'PyValueError';
  }
}
