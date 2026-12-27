from __future__ import annotations

# mathparse.equivalent against sympy as an independent oracle (SPEC §4.1, §11.5). sympy is a
# test-only dependency; the whole file is skipped without it.
#
# - Rational functions in x, y (exact mode of `equivalent`): the oracle is "the expanded numerator
#   of sympy.together(A - B) is 0", a decision procedure for rational-function identity. Removable
#   singularities are ignored by both sides (documented limit of §4.1).
# - Float mode (sqrt, abs, exp, non-literal exponents): pairs built from identity templates; the
#   oracle is sympy.simplify(A - B) == 0 with real symbols, cross-checked numerically, and a pair
#   that sympy cannot decide is skipped.
# - Named cases of §11.5: a^(2n) vs (a^n)^2, (1+t)^n vs (1+t)^(n-1)(1+t), abs(x) and sqrt(x^2)
#   never equivalent to x.

import random

import pytest

sympy = pytest.importorskip('sympy')

from sympy.printing.str import StrPrinter  # noqa: E402

from academy.engine import mathparse as mp  # noqa: E402
from academy.engine import rules  # noqa: E402

X, Y, T, N, A = sympy.symbols('x y t n a', real=True)
VARIABLES = ('x', 'y', 't', 'n', 'a')


class _OurSyntax(StrPrinter):
    """Print a sympy expression in the syntax of the student parser."""

    def _print_Abs(self, expr) -> str:
        return 'abs(' + self._print(expr.args[0]) + ')'

    def _print_log(self, expr) -> str:
        return 'ln(' + self._print(expr.args[0]) + ')'

    def _print_Exp1(self, expr) -> str:
        return 'e'


def ours(expr) -> str:
    return _OurSyntax().doprint(expr)


def parse(text: str) -> tuple:
    return mp.parse_expression(text, VARIABLES)


def our_verdict(a: str, b: str, seed: str) -> bool:
    return mp.equivalent(parse(a), parse(b), VARIABLES, seed=seed)


# --- named cases --------------------------------------------------------------------------------------

@pytest.mark.parametrize('k', range(1, 9))
def test_power_of_power_with_literal_exponents(k: int) -> None:
    # exact mode: every exponent is an integer literal
    assert our_verdict(f'a^({2 * k})', f'(a^{k})^2', seed=f'pp{k}')
    assert sympy.expand(A ** (2 * k) - (A ** k) ** 2) == 0
    assert not our_verdict(f'a^({2 * k})', f'(a^{k})^3', seed=f'pp{k}')


def test_power_of_power_with_symbolic_exponent() -> None:
    assert our_verdict('a^(2n)', '(a^n)^2', seed='a2n')
    positive_a = sympy.Symbol('a', positive=True)
    assert sympy.simplify(positive_a ** (2 * N) - (positive_a ** N) ** 2) == 0
    assert not our_verdict('a^(2n)', 'a^n*2', seed='a2n')


@pytest.mark.parametrize('k', range(1, 11))
def test_compound_growth_with_literal_exponents(k: int) -> None:
    left, right = f'(1+t)^{k}', f'(1+t)^{k - 1}(1+t)'
    assert our_verdict(left, right, seed=f'cg{k}')
    assert sympy.expand((1 + T) ** k - (1 + T) ** (k - 1) * (1 + T)) == 0
    assert not our_verdict(left, f'(1+t)^{k - 1} + t', seed=f'cg{k}') or k == 1


def test_compound_growth_with_symbolic_exponent() -> None:
    assert our_verdict('(1+t)^n', '(1+t)^(n-1)(1+t)', seed='cgn')
    assert sympy.simplify((1 + T) ** N - (1 + T) ** (N - 1) * (1 + T)) == 0
    assert not our_verdict('(1+t)^n', '1 + n*t', seed='cgn')


@pytest.mark.parametrize('seed', [f's{k}' for k in range(25)])
def test_abs_and_sqrt_square_are_never_x(seed: str) -> None:
    assert not our_verdict('x', 'abs(x)', seed)
    assert not our_verdict('x', 'sqrt(x^2)', seed)
    assert not our_verdict('2x + 1', '2abs(x) + 1', seed)
    assert our_verdict('abs(x)', 'sqrt(x^2)', seed)
    assert sympy.simplify(sympy.Abs(X) - X) != 0
    assert sympy.simplify(sympy.sqrt(X ** 2) - X) != 0
    assert sympy.simplify(sympy.sqrt(X ** 2) - sympy.Abs(X)) == 0


# --- generated rational pairs (exact mode) --------------------------------------------------------------

def _random_rational(rng: random.Random, depth: int):
    if depth == 0 or rng.random() < 0.3:
        return rng.choice([X, Y, X, Y, sympy.Integer(rng.randint(-5, 5)), sympy.Rational(rng.randint(1, 5), rng.randint(2, 7))])
    op = rng.choice(['add', 'sub', 'mul', 'div', 'pow'])
    left = _random_rational(rng, depth - 1)
    if op == 'pow':
        return left ** rng.choice([2, 3, -1, -2, 0])
    right = _random_rational(rng, depth - 1)
    if op == 'add':
        return left + right
    if op == 'sub':
        return left - right
    if op == 'mul':
        return left * right
    if right == 0:
        return left
    return left / right


def _rewrites(expr, rng: random.Random) -> list:
    equivalent = [sympy.expand(expr), sympy.factor(expr), sympy.together(expr), sympy.cancel(expr)]
    different = [expr + 1, expr + X, expr.subs(X, Y), 2 * expr + sympy.Rational(1, 3),
                 expr * (X + 1), expr + X ** 2 - Y]
    return equivalent + rng.sample(different, 3)


def _rational_is_zero(expr) -> bool:
    """Decision procedure: a rational function is zero iff the expanded numerator of together() is 0."""
    numerator, _ = sympy.fraction(sympy.together(expr))
    return sympy.expand(numerator) == 0


def test_generated_rational_pairs_against_sympy() -> None:
    rng = random.Random(1815)
    checked = agreed_equal = agreed_different = 0
    for case in range(140):
        base = _random_rational(rng, rng.randint(1, 3))
        if base.has(sympy.zoo, sympy.nan, sympy.oo):
            continue
        for other in _rewrites(base, rng):
            if other.has(sympy.zoo, sympy.nan, sympy.oo):
                continue
            a, b = ours(base), ours(other)
            if max(len(a), len(b)) > rules.MAX_ANSWER_CHARS:
                continue
            truth = _rational_is_zero(base - other)
            try:
                verdict = our_verdict(a, b, seed=f'rat{case}')
            except mp.ParseError as exc:          # e.g. nesting deeper than 32 after expansion
                assert 'imbriquée' in exc.message_fr or 'longue' in exc.message_fr, (a, b, exc.message_fr)
                continue
            assert verdict == truth, f'{a}  vs  {b}: ours {verdict}, sympy {truth}'
            checked += 1
            agreed_equal += truth
            agreed_different += not truth
    assert checked >= 400 and agreed_equal >= 150 and agreed_different >= 150


# --- generated float-mode pairs -------------------------------------------------------------------------

def _random_polynomial(rng: random.Random):
    terms = [rng.randint(-3, 3) * X ** rng.randint(0, 2) * Y ** rng.randint(0, 1) for _ in range(rng.randint(1, 3))]
    poly = sum(terms)
    return poly if poly != 0 else X + 1


def _float_pairs(rng: random.Random) -> list[tuple]:
    p, q = _random_polynomial(rng), _random_polynomial(rng)
    return [
        (sympy.exp(p) * sympy.exp(q), sympy.exp(p + q)),
        (sympy.sqrt(p ** 2), sympy.Abs(p)),
        (sympy.Abs(p) * sympy.Abs(q), sympy.Abs(p * q)),
        (sympy.exp(p) ** 2, sympy.exp(2 * p)),
        (sympy.sqrt(p ** 2), p),
        (sympy.Abs(p + q), sympy.Abs(p) + sympy.Abs(q)),
        (sympy.exp(p) * sympy.exp(q), sympy.exp(p * q)),
        (sympy.sqrt(2) * p, sympy.sqrt(2 * p ** 2)),
        (sympy.pi * p, p * sympy.pi + sympy.Rational(1, 10 ** 6)),
    ]


_AXIS = [sign * (0.5 + 2.5 * k / 15) for sign in (1, -1) for k in range(16)]   # ±[0.5, 3], the sampling domain


def _disagreement_share(left, right) -> float | None:
    """Share of the grid points of ±[0.5, 3]^2 (both sides defined and real) where the sides differ."""
    f = sympy.lambdify((X, Y), left, modules='math')
    g = sympy.lambdify((X, Y), right, modules='math')
    defined = differ = 0
    for x in _AXIS:
        for y in _AXIS:
            try:
                a, b = complex(f(x, y)), complex(g(x, y))
            except (ArithmeticError, ValueError):
                continue
            if a.imag or b.imag:
                continue
            defined += 1
            differ += abs(a.real - b.real) > 1e-9 * max(1.0, abs(a.real), abs(b.real))
    return differ / defined if defined >= 200 else None


def test_generated_float_pairs_against_sympy() -> None:
    # The sampled comparison of §4.1 draws 12 points of ±[0.5, 3]: a pair that differs only on a
    # small part of that domain (|p + q| vs |p| + |q| when p and q rarely have opposite signs) can be
    # missed, which is the documented price of sampling. The oracle therefore judges only pairs that
    # are identical, or that differ on at least half of the sampling domain.
    rng = random.Random(2026)
    checked = equal = different = 0
    for case in range(25):
        for left, right in _float_pairs(rng):
            a, b = ours(left), ours(right)
            if max(len(a), len(b)) > rules.MAX_ANSWER_CHARS:
                continue
            truth = sympy.simplify(left - right) == 0
            share = _disagreement_share(left, right)
            if share is None or (truth and share > 0) or (not truth and share < 0.5):
                continue
            verdict = our_verdict(a, b, seed=f'flt{case}')
            assert verdict == truth, f'{a}  vs  {b}: ours {verdict}, sympy {truth}'
            checked += 1
            equal += truth
            different += not truth
    assert checked >= 120 and equal >= 50 and different >= 50
