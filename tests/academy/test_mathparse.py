from __future__ import annotations

# Tests of academy/engine/mathparse.py (SPEC §4.1, §11.5): accepted notations corpus, refusals with
# their French messages, exact/float evaluation and its budget, seeded equivalence, forms, LaTeX,
# solution sets, and a hostile-input fuzz (only ParseError/EvalError, every call within a bound).
# Non-ASCII characters are written with chr() so that invisible ones stay visible in the source.

import random
import time
from fractions import Fraction

import pytest

from academy.engine import mathparse as mp
from academy.engine import rules
from academy.engine.mathparse import EvalError, Interval, ParseError, SolutionSet

NBSP, NNBSP, THIN = chr(0xA0), chr(0x202F), chr(0x2009)
MINUS, TIMES, MIDDOT, DIVIDE = chr(0x2212), chr(0xD7), chr(0xB7), chr(0xF7)
SQUARE, CUBE, INFINITY, UNION = chr(0xB2), chr(0xB3), chr(0x221E), chr(0x222A)
REALS, EMPTY, SQRT = chr(0x211D), chr(0x2205), chr(0x221A)
X = ('x',)
XY = ('x', 'y')
F = Fraction


def num(value: int | str, decimal: bool = False) -> tuple:
    return ('num', F(value), decimal)


def var(name: str) -> tuple:
    return ('var', name)


def expr(text: str, variables: tuple[str, ...] = X) -> tuple:
    return mp.parse_expression(text, variables)


def parse_error(func, *args, **kwargs) -> str:
    with pytest.raises(ParseError) as info:
        func(*args, **kwargs)
    assert isinstance(info.value, ValueError)
    assert info.value.message_fr == str(info.value)
    return info.value.message_fr


# --- normalize ------------------------------------------------------------------------------------------

@pytest.mark.parametrize('raw, expected', [
    ('  2x  ', '2x'),
    (MINUS + '3', '-3'),
    ('2' + TIMES + '3', '2*3'),
    ('2' + MIDDOT + 'x', '2*x'),
    ('6' + DIVIDE + '2', '6/2'),
    ('x' + SQUARE, 'x^2'),
    ('x' + CUBE, 'x^3'),
    ('2**3', '2^3'),
    ('1' + NBSP + '000', '1 000'),
    ('1' + NNBSP + '000', '1 000'),
    ('1' + THIN + '000', '1 000'),
    ('2' + chr(0x2013) + '1', '2-1'),
    ('2' + chr(0x22C5) + 'x', '2*x'),
    (']-' + INFINITY + ' ; 2]', ']-inf ; 2]'),
    ('[1 ; 2] ' + UNION + ' {5}', '[1 ; 2] U {5}'),
    (REALS, 'R'),
    (EMPTY, 'vide'),
    (SQRT + '2', SQRT + '2'),
    (NBSP + 'x' + NBSP, 'x'),
])
def test_normalize_maps_the_listed_characters(raw: str, expected: str) -> None:
    assert mp.normalize(raw) == expected


def test_normalize_length_limit_applies_after_strip() -> None:
    limit = rules.MAX_ANSWER_CHARS
    assert mp.normalize('x' * limit) == 'x' * limit
    assert mp.normalize('   ' + 'x' * limit + '   ') == 'x' * limit
    assert 'trop longue' in parse_error(mp.normalize, 'x' * (limit + 1))


@pytest.mark.parametrize('raw', ['caf' + chr(0xE9), '$x$', "x'", '"2"', 'x' + chr(9) + '2', '2 ' + chr(0x20AC),
                                 '&', '#', 'x_1', 'a:b', '2' + chr(0x2264) + '3', '|x|', 'x\n2', chr(0xFF11)])
def test_normalize_rejects_characters_outside_the_alphabet(raw: str) -> None:
    assert 'Caractère non autorisé' in parse_error(mp.normalize, raw)


def test_normalize_hints() -> None:
    assert 'abs(' in parse_error(mp.normalize, '|x|')
    assert '<=' in parse_error(mp.normalize, 'x' + chr(0x2264) + '2')
    assert 'U+0009' in parse_error(mp.normalize, 'x' + chr(9) + '2')


def test_normalize_refuses_non_strings() -> None:
    parse_error(mp.normalize, 12)            # type: ignore[arg-type]
    parse_error(mp.normalize, None)          # type: ignore[arg-type]


# --- parse_number ----------------------------------------------------------------------------------------

@pytest.mark.parametrize('raw, unite, expected', [
    ('1 234,5', None, F('1234.5')),
    ('1' + NBSP + '234,5', None, F('1234.5')),
    ('1' + NNBSP + '234.5', None, F('1234.5')),
    ('1 000 000', None, F(1000000)),
    ('-0.5', None, F(-1, 2)),
    ('-0,5', None, F(-1, 2)),
    (MINUS + '0,5', None, F(-1, 2)),
    ('- 3', None, F(-3)),
    ('+3', None, F(3)),
    ('007', None, F(7)),
    ('0,25', None, F(1, 4)),
    ('1234.50', None, F('1234.5')),
    ('12,5 %', '%', F('12.5')),
    ('12,5%', '%', F('12.5')),
    ('12.5', '%', F('12.5')),
    ('-19,44 %', '%', F('-19.44')),
    ('0.000001', None, F(1, 1000000)),
    # the expected unit typed after the number
    ('4 s', 's', F(4)),
    ('62,16 €', 'EUR', F('62.16')),
    ('2315,25 euros', 'euros', F('2315.25')),
    ('1' + NNBSP + '200€', 'EUR', F(1200)),
    (MINUS + '3 EUR', 'EUR', F(-3)),
    ('120 satellites', 'satellites', F(120)),
    ('1 satellite', 'satellites', F(1)),
    ('9,8 m/s', 'm/s', F('9.8')),
    ('12 kg/m³', 'kg/m³', F(12)),
    # the same unit written the plain way
    ('9,8 m/s2', 'm/s²', F('9.8')),
    ('9,8 m/s^2', 'm/s²', F('9.8')),
    ('9,8 m.s-2', 'm/s²', F('9.8')),
    ('9,8 m·s⁻²', 'm/s²', F('9.8')),
    ('12 m2', 'm²', F(12)),
    ('12m^2', 'm²', F(12)),
    ('12 m3', 'm³', F(12)),
    ('12 kg/m^3', 'kg/m³', F(12)),
    ('5 euros', '€', F(5)),
    ('5 euro', 'EUR', F(5)),
    ('3 ans', 'an', F(3)),
    ('1 an', 'ans', F(1)),
    ('3 années', 'an', F(3)),
    ('3 jours', 'jour', F(3)),
    ('1 j', 'jours', F(1)),
    ('4 minutes', 'min', F(4)),
    ('40 euros par jour', '€/jour', F(40)),
    ('2 millions d’euros', 'M EUR', F(2)),
    ('2 M€', 'millions EUR', F(2)),
    ('3 N.s', 'N·s', F(3)),
])
def test_parse_number_accepts(raw: str, unite: str | None, expected: Fraction) -> None:
    value = mp.parse_number(raw, unite=unite)
    assert value == expected and isinstance(value, Fraction)


@pytest.mark.parametrize('raw, fragment', [
    ('1/2', 'donne un nombre, pas un calcul'),
    ('2+3', 'donne un nombre, pas un calcul'),
    ('1e3', 'sans puissance de 10'),
    ('--3', 'donne un nombre, pas un calcul'),
    ('.5', 'donne un nombre, pas un calcul'),
    ('5.', 'donne un nombre, pas un calcul'),
    ('abc', 'donne un nombre, pas un calcul'),
    ('3 x', 'sans lettre ni unité'),
    ('62,16 €', 'sans lettre ni unité'),
    ('€', 'sans l\'unité'),
    ('1,234.5', 'virgule et un point'),
    ('1.234,5', 'virgule et un point'),
    ('12 34', 'groupes de trois chiffres'),
    ('1234 567', 'groupes de trois chiffres'),
    ('1 2', 'groupes de trois chiffres'),
    ('12%', 'signe %'),
    ('', 'vide'),
    ('   ', 'vide'),
])
def test_parse_number_refuses(raw: str, fragment: str) -> None:
    assert fragment.casefold() in parse_error(mp.parse_number, raw).casefold()


def test_parse_number_percent_only_with_unit() -> None:
    assert mp.parse_number('5 %', unite='%') == 5
    parse_error(mp.parse_number, '5 %')
    parse_error(mp.parse_number, '5 %', unite='EUR')
    parse_error(mp.parse_number, '%', unite='%')


def test_parse_number_refuses_another_unit_and_names_the_expected_one() -> None:
    assert parse_error(mp.parse_number, '5 km', unite='m') == 'Tape le nombre seul : la réponse est attendue en m.'
    assert parse_error(mp.parse_number, '3 USD', unite='EUR').endswith('attendue en euros.')
    assert parse_error(mp.parse_number, '4 S', unite='s').endswith('attendue en s.')


@pytest.mark.parametrize('raw, unite', [
    ('9,8 m/s', 'm/s²'), ('12 m', 'm²'), ('12 m2', 'm³'), ('12 m3', 'm²'), ('12 m//s', 'm/s'), ('3 mois', 'ans'),
    ('3 J', 'jour'), ('3 j', 'J'), ('5 Ns', 'N·s'), ('5 ms', 'm/s'), ('5 Km', 'km'), ('5 M€', '€'), ('5 €', 'M EUR'), ('5 $', '€'),
    ('5 €/jour', '€'), ('5 min', 'm'), ('5 Mm', 'mm'),
])
def test_parse_number_refuses_a_wrong_unit_with_the_same_message(raw: str, unite: str) -> None:
    named = {'€': '€', 'M EUR': "millions d'euros"}.get(unite, unite)
    assert parse_error(mp.parse_number, raw, unite=unite) == f'Tape le nombre seul : la réponse est attendue en {named}.'


# --- parse_probability -----------------------------------------------------------------------------------

@pytest.mark.parametrize('raw, value, latex', [
    ('0,25', F(1, 4), '0{,}25'),
    ('0.25', F(1, 4), '0{,}25'),
    ('25 %', F(1, 4), '25\\,\\% = 0{,}25'),
    ('25%', F(1, 4), '25\\,\\% = 0{,}25'),
    ('12,5 %', F(1, 8), '12{,}5\\,\\% = 0{,}125'),
    ('1/4', F(1, 4), '\\dfrac{1}{4} = 0{,}25'),
    ('2 / 8', F(1, 4), '\\dfrac{2}{8} = 0{,}25'),
    ('1/3', F(1, 3), '\\dfrac{1}{3} \\approx 0{,}3333'),
    ('2/3', F(2, 3), '\\dfrac{2}{3} \\approx 0{,}6667'),
    ('25', F(25), '25'),
    ('1/1', F(1), '1'),
])
def test_parse_probability(raw: str, value: Fraction, latex: str) -> None:
    assert mp.parse_probability(raw) == (value, latex)


@pytest.mark.parametrize('raw, fragment', [
    ('', 'vide'), ('%', '47/100 ou 47 %'), ('1/4 %', '47/100 ou 47 %'), ('0,5/2', '47/100 ou 47 %'), ('0,1+0,2', '47/100 ou 47 %'),
    ('1/0', 'dénominateur'), ('0,25 €', 'sans lettre'), ('3 sur 4', 'sans lettre'), ('12 34', 'groupes de trois'),
])
def test_parse_probability_refuses(raw: str, fragment: str) -> None:
    assert fragment in parse_error(mp.parse_probability, raw)


# --- parse_fraction --------------------------------------------------------------------------------------

@pytest.mark.parametrize('raw, expected', [
    ('3/4', (3, 4)),
    ('6/8', (6, 8)),            # never simplified
    ('-3/4', (-3, 4)),
    ('3/-4', (-3, 4)),
    ('-3/-4', (3, 4)),
    (MINUS + '3/4', (-3, 4)),
    ('5', (5, 1)),
    ('-5', (-5, 1)),
    ('0', (0, 1)),
    (' 9 / 4 ', (9, 4)),
    ('+9/4', (9, 4)),
])
def test_parse_fraction_accepts(raw: str, expected: tuple[int, int]) -> None:
    assert mp.parse_fraction(raw) == expected


@pytest.mark.parametrize('raw, fragment', [
    ('0.5', 'sans virgule'),
    ('1,5/2', 'sans virgule'),
    ('1/0', 'nul'),
    ('1 2/3', 'p/q'),
    ('3/4/5', 'p/q'),
    ('(3/4)', 'p/q'),
    ('x/2', 'p/q'),
    ('', 'vide'),
])
def test_parse_fraction_refuses(raw: str, fragment: str) -> None:
    assert fragment in parse_error(mp.parse_fraction, raw)


# --- parse_expression ------------------------------------------------------------------------------------

@pytest.mark.parametrize('raw, variables, expected', [
    ('2x', X, ('mul', num(2), var('x'))),
    ('2(x+1)', X, ('mul', num(2), ('add', var('x'), num(1)))),
    ('(x+1)(x-1)', X, ('mul', ('add', var('x'), num(1)), ('sub', var('x'), num(1)))),
    ('3' + SQRT + '2', (), ('mul', num(3), ('call', 'sqrt', num(2)))),
    (SQRT + '(x+1)', X, ('call', 'sqrt', ('add', var('x'), num(1)))),
    ('racine(2)', (), ('call', 'sqrt', num(2))),
    ('sqrt(2)', (), ('call', 'sqrt', num(2))),
    ('xy', XY, ('mul', var('x'), var('y'))),
    ('2xy', XY, ('mul', num(2), ('mul', var('x'), var('y')))),
    ('x^2^3', X, ('pow', var('x'), ('pow', num(2), num(3)))),
    ('-x^2', X, ('neg', ('pow', var('x'), num(2)))),
    ('2^-1', (), ('pow', num(2), ('neg', num(1)))),
    ('1,5x', X, ('mul', num('1.5', True), var('x'))),
    ('1.5x', X, ('mul', num('1.5', True), var('x'))),
    ('x' + SQUARE, X, ('pow', var('x'), num(2))),
    ('2' + TIMES + '3', (), ('mul', num(2), num(3))),
    ('6' + DIVIDE + '2', (), ('div', num(6), num(2))),
    (MINUS + 'x', X, ('neg', var('x'))),
    ('+x', X, var('x')),
    ('2**3', (), ('pow', num(2), num(3))),
    ('abs(x)', X, ('call', 'abs', var('x'))),
    ('ln(x)', X, ('call', 'ln', var('x'))),
    ('exp(x)', X, ('call', 'exp', var('x'))),
    ('e^x', X, ('pow', ('const', 'e'), var('x'))),
    ('e', ('e',), var('e')),
    ('xe', X, ('mul', var('x'), ('const', 'e'))),
    ('pi', (), ('const', 'pi')),
    ('2pi', (), ('mul', num(2), ('const', 'pi'))),
    ('pi x', X, ('mul', ('const', 'pi'), var('x'))),
    ('1/2x', X, ('mul', ('div', num(1), num(2)), var('x'))),     # left to right, shown by "Lu comme"
    ('2 x', X, ('mul', num(2), var('x'))),
    ('x(x+1)', X, ('mul', var('x'), ('add', var('x'), num(1)))),
    ('((x))', X, var('x')),
    ('1 - 2 - 3', (), ('sub', ('sub', num(1), num(2)), num(3))),
    ('8/4/2', (), ('div', ('div', num(8), num(4)), num(2))),
    ('2*-3', (), ('mul', num(2), ('neg', num(3)))),
])
def test_parse_expression_corpus(raw: str, variables: tuple[str, ...], expected: tuple) -> None:
    assert mp.parse_expression(raw, variables) == expected


@pytest.mark.parametrize('raw, fragment', [
    ('1 000 + 1', 'sans espace'),
    ('2 3', 'sans espace'),
    ('Ln(x)', 'cris ln('),
    ('Log(x)', 'log(…) pour le logarithme décimal'),
    ('log x', 'cris log(…) avec des parenthèses'),
    ('ln 2', 'cris ln(…) avec des parenthèses'),
    ('yln(x)', 'n\'est pas une variable'),
    ('x2', 'écris 2x'),
    ('(x+1)2', 'écris 2x'),
    ('sqrt 2', 'parenthèses'),
    ('sqrtx', 'parenthèses'),
    ('sqrt()', 'contient'),
    ('y', 'variable'),
    ('X', 'variable'),
    ('pix', 'pi*x'),
    ('sin(x)', 'prise en charge'),
    ('inf', 'ensemble'),
    ('x = 2', 'égalité'),
    ('x < 2', 'égalité'),
    ('5%', '%'),
    ('', 'vide'),
    ('2 +', 'incomplète'),
    ('(x+1', 'manquante'),
    ('x+1)', 'en trop'),
    ('()', 'vides'),
    ('[x+1]', 'parenthèses'),
    ('{x}', 'parenthèses'),
    ('1;2', 'point-virgule'),
    ('1,5,3', 'Virgule'),
    ('.5', 'Virgule'),
    ('x!', 'exclamation'),
    ('*x', 'mal placé'),
    ('(' * 33 + 'x' + ')' * 33, 'imbriquée'),
    ('-' * 40 + 'x', 'imbriquée'),
    ('2' + '^2' * 40, 'imbriquée'),
    (SQRT * 40 + '2', 'imbriquée'),
])
def test_parse_expression_refuses_with_a_french_message(raw: str, fragment: str) -> None:
    assert fragment in parse_error(mp.parse_expression, raw, X)


def test_parse_expression_depth_limit_is_32() -> None:
    assert mp.parse_expression('(' * 32 + 'x' + ')' * 32, X) == var('x')
    parse_error(mp.parse_expression, '(' * 33 + 'x' + ')' * 33, X)


def test_parse_expression_node_budget(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(mp, 'MAX_NODES', 10)
    mp.parse_expression('x+x+x+x+x', X)          # 9 nodes
    assert 'trop longue' in parse_error(mp.parse_expression, 'x+x+x+x+x+x', X)


def test_longest_inputs_stay_within_the_node_budget() -> None:
    node = mp.parse_expression('xy' * 100, XY)
    assert mp._count_nodes(node) <= mp.MAX_NODES


# --- parse_relation ----------------------------------------------------------------------------------------

@pytest.mark.parametrize('raw, op', [
    ('3 - 2*x <= 7', '<='), ('5 - 3*x > 11', '>'), ('4 - x/2 >= 6', '>='), ('x^2 = 2', '='),
    ('x != 2', '!='), ('x < 1', '<'),
])
def test_parse_relation(raw: str, op: str) -> None:
    lhs, found, rhs = mp.parse_relation(raw, X)
    assert found == op and lhs[0] and rhs[0]


def test_parse_relation_sides() -> None:
    assert mp.parse_relation('2*(x - 1) >= 5*x + 4', X) == (
        ('mul', num(2), ('sub', var('x'), num(1))), '>=', ('add', ('mul', num(5), var('x')), num(4)))


@pytest.mark.parametrize('raw', ['x', 'x < 2 < 3', 'x == 2', 'x =< 2', '= 2', 'x < ', 'x ! 2'])
def test_parse_relation_refuses(raw: str) -> None:
    parse_error(mp.parse_relation, raw, X)


# --- is_exact and evaluate ---------------------------------------------------------------------------------

@pytest.mark.parametrize('raw, exact', [
    ('2^3', True), ('x^64', True), ('x^-64', True), ('x^65', False), ('x^(-2)', True), ('x^2.0', False),
    ('x^(1/2)', False), ('x^(2*3)', False), ('(x^3)^2', True), ('sqrt(2)', False), ('pi', False), ('e', False),
    ('abs(x)', True), ('0.5x + 1/3', True), ('ln(x)', False), ('exp(1)', False), ('x^x', False),
])
def test_is_exact(raw: str, exact: bool) -> None:
    assert mp.is_exact(expr(raw)) is exact


@pytest.mark.parametrize('raw, expected', [
    ('0.1 + 0.2', F(3, 10)),
    ('(2/3)^(-2)', F(9, 4)),
    ('2^(-3) / 2^(-5)', F(4)),
    ('1 + (-2.5)/100', F(39, 40)),
    ('abs(-3/4)', F(3, 4)),
    ('(-2)^3', F(-8)),
    ('0^0', F(1)),
    ('((1 - 0.1944)*(1 + 0.2423) - 1)*100', F('0.079688')),
    ('2^64', F(2 ** 64)),
])
def test_evaluate_exact_gives_fractions(raw: str, expected: Fraction) -> None:
    node = expr(raw)
    assert mp.is_exact(node)
    value = mp.evaluate(node, exact=True)
    assert isinstance(value, Fraction) and value == expected


@pytest.mark.parametrize('raw, expected', [
    ('sqrt(2)^2', 2.0), ('ln(e)', 1.0), ('exp(0)', 1.0), ('pi', 3.141592653589793), ('(-8)^(1/1)', -8.0),
    ('4^(1/2)', 2.0), ('(-2)^3', -8.0), ('2^0.5 * 2^0.5', 2.0),
])
def test_evaluate_float(raw: str, expected: float) -> None:
    value = mp.evaluate(expr(raw), exact=False)
    assert isinstance(value, float) and value == pytest.approx(expected, rel=1e-12)


def test_evaluate_with_environment() -> None:
    node = expr('x^2 + 1')
    assert mp.evaluate(node, {'x': F(1, 2)}, exact=True) == F(5, 4)
    assert mp.evaluate(node, {'x': 0.5}, exact=False) == 1.25
    assert mp.evaluate(node, {'x': 3}, exact=True) == 10
    with pytest.raises(EvalError):
        mp.evaluate(node, {}, exact=True)
    with pytest.raises(EvalError):
        mp.evaluate(node, {'x': float('nan')}, exact=True)


UNDEFINED_EVERYWHERE = [
    '(-8)^(1/3)', '1/0', '1/(1-1)', 'ln(0)', 'ln(-1)', 'sqrt(-1)', 'exp(1000)', '0^(-1)', '(-1)^0.5',
    '((((9^64)^64)^64)^64)', '(((((9^64)^64)^64)^64)^64)', '1/(2^60)^60 / (2^60)^60', '2^4097',
    'exp(exp(exp(10)))', '(2^64)^64',
]
UNDEFINED_IN_FLOATS = ['10^400', '(2^60)^60 * (2^60)^60', '9^64^64']


@pytest.mark.parametrize('raw', UNDEFINED_EVERYWHERE)
@pytest.mark.parametrize('mode', ['is_exact', 'float', 'exact'])
def test_evaluate_raises_only_evalerror(raw: str, mode: str) -> None:
    node = expr(raw)
    exact = mp.is_exact(node) if mode == 'is_exact' else mode == 'exact'
    start = time.perf_counter()
    with pytest.raises(EvalError) as info:
        mp.evaluate(node, exact=exact)
    assert time.perf_counter() - start < 0.1
    assert isinstance(info.value, ArithmeticError) and info.value.message_fr


@pytest.mark.parametrize('raw', UNDEFINED_IN_FLOATS)
def test_evaluate_overflow_in_floats(raw: str) -> None:
    node = expr(raw)
    with pytest.raises(EvalError):
        mp.evaluate(node, exact=False)
    if mp.is_exact(node):
        with pytest.raises(EvalError):            # and over the 4096-bit budget in exact mode
            mp.evaluate(node, exact=True)


def test_power_tower_fails_fast() -> None:
    node = expr('((((9^64)^64)^64)^64)')
    assert mp.is_exact(node)               # every exponent is the integer literal 64
    start = time.perf_counter()
    with pytest.raises(EvalError):
        mp.evaluate(node, exact=True)
    assert time.perf_counter() - start < 0.1


def test_cube_root_of_negative_is_an_error() -> None:
    node = expr('(-8)^(1/3)')
    assert not mp.is_exact(node)
    for exact in (True, False):
        with pytest.raises(EvalError):
            mp.evaluate(node, exact=exact)


def test_exact_mode_never_returns_float_or_complex() -> None:
    for raw in ('(4/9)^2', '(-3/2)^(-3)', '(2/3)^64', '(-1)^63'):
        value = mp.evaluate(expr(raw), exact=True)
        assert type(value) is Fraction


def test_budget_boundaries() -> None:
    assert mp.evaluate(expr('(2^60)^60'), exact=True) == F(2) ** 3600       # 61 bits x 60 <= 4096
    with pytest.raises(EvalError):
        mp.evaluate(expr('(2^64)^64'), exact=True)                          # 65 x 64 > 4096


# --- equivalent --------------------------------------------------------------------------------------------

@pytest.mark.parametrize('a, b, variables, expected', [
    ('2x+2', '2(x+1)', X, True),
    ('x^2-1', '(x-1)(x+1)', X, True),
    ('(x+1)^2', 'x^2+2x+1', X, True),
    ('x*x', 'x^2', X, True),
    ('x', 'abs(x)', X, False),
    ('x', 'sqrt(x^2)', X, False),
    ('abs(x)', 'sqrt(x^2)', X, True),
    ('x^2', 'x^3', X, False),
    ('x+y', 'y+x', XY, True),
    ('x-y', 'y-x', XY, False),
    ('2+2', '4', (), True),
    ('1/3', '0.333333333', (), False),
    ('0.5', '1/2', (), True),
    ('1/x', '0', X, False),
    ('(x^2-1)/(x-1)', 'x+1', X, True),          # documented limit: domains are not compared
    ('ln(x^2)', '2ln(x)', X, True),             # documented limit
    ('sqrt(x-5)', 'sqrt(x-5)', X, False),       # fewer than 6 valid points
    ('exp(x+1)', 'e*exp(x)', X, True),
    ('x/2', '0.5x', X, True),
])
def test_equivalent_named_cases(a: str, b: str, variables: tuple[str, ...], expected: bool) -> None:
    assert mp.equivalent(expr(a, variables), expr(b, variables), variables, seed='MATH-101.C1.E01') is expected


def test_equivalent_is_deterministic_and_seeded() -> None:
    a, b = expr('x^3 - x'), expr('x(x-1)(x+1)')
    results = {mp.equivalent(a, b, X, seed=f'seed{k}') for k in range(20)}
    assert results == {True}
    assert mp.seeded_rng('abc').random() == mp.seeded_rng('abc').random()
    assert mp.seeded_rng('abc').random() != mp.seeded_rng('abd').random()


def test_equivalent_float_points_take_both_signs() -> None:
    # abs(x) and x agree on every positive point: they must still differ.
    for k in range(50):
        assert not mp.equivalent(expr('sqrt(2) * abs(x)'), expr('sqrt(2) * x'), X, seed=str(k))
        assert not mp.equivalent(expr('abs(x)'), expr('x'), X, seed=str(k))


def test_equivalent_survives_undefined_trees() -> None:
    assert not mp.equivalent(expr('1/0'), expr('1/0'), (), seed='s')
    assert not mp.equivalent(expr('((((9^64)^64)^64)^64) + x'), expr('x'), X, seed='s')


# --- check_form ----------------------------------------------------------------------------------------------

@pytest.mark.parametrize('raw, forme, expected', [
    ('x^2+2x+1', 'developpee', True),
    ('-x^2 + 3', 'developpee', True),
    ('(x+1)/2', 'developpee', True),          # §4.1 only looks at mul and pow
    ('(x+1)^2', 'developpee', False),
    ('2(x+1)', 'developpee', False),
    ('x(x+1)', 'developpee', False),
    ('-(x+1)*3', 'developpee', False),
    ('2*-(x+1)', 'developpee', False),
    ('(-(x+1))^2', 'developpee', False),
    ('(x-1)(x+1)', 'factorisee', True),
    ('2(x+1)', 'factorisee', True),
    ('-(x+1)^2', 'factorisee', True),
    ('x', 'factorisee', True),
    ('3', 'factorisee', True),
    ('sqrt(x)', 'factorisee', True),
    ('x^2-1', 'factorisee', False),
    # Review: a quotient at the root is the product 1/b * a that §4.1 accepts ('1/2(x+1)' is a mul),
    # so '(x-1)(x+1)/2', a correct factorised answer, is no longer marked forme:factorisee_attendue.
    ('(x+1)/2', 'factorisee', True),
    ('(x-1)(x+1)/2', 'factorisee', True),
    ('-(x-1)(x+1)/2', 'factorisee', True),
    ('1/2(x-1)(x+1)', 'factorisee', True),
    ('x^2/2 - 1/2', 'factorisee', False),
    ('(x-1)(x+1)/2 + 1', 'factorisee', False),
    # Review: a parenthesised sum under a minus sign is a product by -1, so it is not developed.
    ('-(x+1)', 'developpee', False),
    ('x^2 - (2x - 1)', 'developpee', False),
    ('3 - (x + 1)', 'developpee', False),
    ('x^2 + (2x - 1)', 'developpee', True),
    ('x - (-1)', 'developpee', True),
    ('2 - -x', 'developpee', True),
    ('-(-x^2)', 'developpee', True),
    ('0.5x', 'sans_decimale', False),
    ('1,5', 'sans_decimale', False),
    ('x/2', 'sans_decimale', True),
    ('(x+1)^2', 'libre', True),
    ('0.5x', 'libre', True),
    # Second review: a calculation left undone is not the form asked for.
    ('6x^2', 'reduite', True),
    ('3x*2x', 'reduite', False),
    ('x*x', 'reduite', False),
    ('x^2 + 4x - 12', 'reduite', True),
    ('-12 + 4x + x^2', 'reduite', True),
    ('x*4 + x^2', 'reduite', True),
    ('x^2 - 2x + 6x - 12', 'reduite', False),
    ('7 - 3x + 2', 'reduite', False),
    ('9x^2 + 2*3x*2 + 4', 'reduite', False),
    ('(3x)^2 + 1', 'reduite', False),
    ('4x^2 + 20x + 5^2', 'reduite', False),
    ('6x/2', 'reduite', False),
    ('3*(-x)', 'reduite', False),
    ('0x + 3', 'reduite', False),
    ('0', 'reduite', True),
    ('-(2x)/3 + 1/2', 'reduite', True),
    ('x^2 + (2x - 1)', 'reduite', True),
    ('sqrt(2)x + 1', 'reduite', True),
    ('2(x+1)', 'reduite', False),
    ('(x+1)/2', 'reduite', False),
    ('3x(3x-4)', 'factorisee', True),
    ('3(3x^2-4x)', 'factorisee', False),
    ('x(9x-12)', 'factorisee', False),
    ('(x+4)(3x+2)', 'factorisee', True),
    ('((2x+3)-(x-1))((2x+3)+(x-1))', 'factorisee', False),
    ('1*(x^2-64)', 'factorisee', False),
    ('1*(x^2+10x+25)', 'factorisee', False),
    ('1*(x^2+4x-21)', 'factorisee', False),
    ('2(5x^2-2x)', 'factorisee', False),
    ('(4x-2)^2/4', 'factorisee', False),
    ('(x+5)(x+5)', 'factorisee', True),
    ('2(x^2+9)', 'factorisee', True),
    ('2(x^2-2)', 'factorisee', True),          # no rational root
    ('4(x-3/2)(x+3/2)', 'factorisee', True),
    ('-(8-x)(x+8)', 'factorisee', True),
])
def test_check_form(raw: str, forme: str, expected: bool) -> None:
    assert mp.check_form(expr(raw), forme) is expected


def test_check_form_unknown() -> None:
    with pytest.raises(ValueError):
        mp.check_form(expr('x'), 'irreductible')


# --- LaTeX -------------------------------------------------------------------------------------------------

@pytest.mark.parametrize('raw, latex', [
    ('2x', '2 x'),
    ('2*3', r'2 \times 3'),
    ('x*2', r'x \times 2'),
    ('1/2', r'\dfrac{1}{2}'),
    ('(x+1)^2', r'\left(x + 1\right)^{2}'),
    ('-(x+1)', r'-\left(x + 1\right)'),
    ('x - (x - 1)', r'x - \left(x - 1\right)'),
    ('x + -1', r'x + \left(-1\right)'),
    ('2*(-x)', r'2 \left(-x\right)'),
    ('sqrt(2)', r'\sqrt{2}'),
    ('abs(x)', r'\left\lvert x \right\rvert'),
    ('ln(x)', r'\ln\left(x\right)'),
    ('exp(x)', r'\exp\left(x\right)'),
    ('pi', r'\pi'),
    ('e', r'\mathrm{e}'),
    ('1,5', '1{,}5'),
    ('2.0', '2{,}0'),
    ('12345', r'12\,345'),
    ('3' + SQRT + '2', r'3 \sqrt{2}'),
    ('x^-1', 'x^{-1}'),
    ('(x^2)^3', r'\left(x^{2}\right)^{3}'),
    ('ln(x)^2', r'\left(\ln\left(x\right)\right)^{2}'),
])
def test_to_latex(raw: str, latex: str) -> None:
    assert mp.to_latex(expr(raw)) == latex


@pytest.mark.parametrize('value, latex', [
    (1500, r'1\,500'), (999, '999'), (-3, '-3'), (F(1, 2), '0{,}5'), (F(2, 3), r'\dfrac{2}{3}'),
    (F(-2, 3), r'-\dfrac{2}{3}'), (F('1234567.25'), r'1\,234\,567{,}25'), (F(1, 8), '0{,}125'),
    (float('inf'), r'+\infty'), (float('-inf'), r'-\infty'), (1.5, '1{,}5'), (0, '0'),
])
def test_number_to_latex(value: object, latex: str) -> None:
    assert mp.number_to_latex(value) == latex      # type: ignore[arg-type]


def test_fraction_to_latex_keeps_the_typed_fraction() -> None:
    assert mp.fraction_to_latex(6, 8) == r'\dfrac{6}{8}'
    assert mp.fraction_to_latex(-3, 4) == r'-\dfrac{3}{4}'
    assert mp.fraction_to_latex(5, 1) == '5'


# --- sets --------------------------------------------------------------------------------------------------

INF = float('inf')


def intervals(raw: str) -> list[tuple]:
    return [(i.lo, i.hi, i.lo_closed, i.hi_closed) for i in mp.parse_set(raw).intervals]


@pytest.mark.parametrize('raw, expected', [
    (']-inf ; 2] U {5}', [(-INF, 2, False, True), (5, 5, True, True)]),
    ('{-2 ; 5}', [(-2, -2, True, True), (5, 5, True, True)]),
    ('{5 ; -2 ; 5}', [(-2, -2, True, True), (5, 5, True, True)]),
    ('[1.5 ; 3[', [(F(3, 2), 3, True, False)]),
    ('vide', []),
    (EMPTY, []),
    ('{}', []),
    ('R', [(-INF, INF, False, False)]),
    (REALS, [(-INF, INF, False, False)]),
    ('x = 3', [(3, 3, True, True)]),
    ('x=-1.5', [(F(-3, 2), F(-3, 2), True, True)]),
    ('S = [1 ; 2]', [(1, 2, True, True)]),
    (']-' + INFINITY + ' ; 2]', [(-INF, 2, False, True)]),
    ('[2 ; ' + INFINITY + '[', [(2, INF, True, False)]),
    ('[2 ; inf[', [(2, INF, True, False)]),
    ('[2;+inf[', [(2, INF, True, False)]),
    ('[1 ; 2] U [2 ; 3]', [(1, 3, True, True)]),
    ('[1 ; 2[ U ]2 ; 3]', [(1, 2, True, False), (2, 3, False, True)]),
    ('[1 ; 2[ U {2}', [(1, 2, True, True)]),
    ('{2} U ]2 ; 3]', [(2, 3, True, True)]),
    ('[0 ; 5] U [1 ; 2]', [(0, 5, True, True)]),
    ('[3 ; 4] u [1 ; 2]', [(1, 2, True, True), (3, 4, True, True)]),
    ('[1 ; 2] ' + UNION + ' R', [(-INF, INF, False, False)]),
    ('vide U {1}', [(1, 1, True, True)]),
    ('[-3/2 ; 1/2]', [(F(-3, 2), F(1, 2), True, True)]),
    ('[2 ; 2]', [(2, 2, True, True)]),
])
def test_parse_set_accepts(raw: str, expected: list[tuple]) -> None:
    assert intervals(raw) == expected


@pytest.mark.parametrize('raw', ['{1,2}', '[1, 5 ; 2]', ']-inf , 2]', '{1,5} U {2 ; 3}', 'x = 1,5'])
def test_parse_set_refuses_commas_with_the_separator_message(raw: str) -> None:
    assert parse_error(mp.parse_set, raw) == mp.SET_COMMA_MESSAGE
    assert '{7 ; 9}' in mp.SET_COMMA_MESSAGE and '{7.5}' in mp.SET_COMMA_MESSAGE


@pytest.mark.parametrize('raw, same', [
    ('[119,5 ; 120,5]', '[119.5 ; 120.5]'),
    ('[-273,15 ; +inf[', '[-273.15 ; +inf['),
    ('{1 ; 2,5}', '{1 ; 2.5}'),
    (']2 000 ; +inf[', ']2000 ; +inf['),
    (']0 ; 1' + NNBSP + '000[', ']0 ; 1000['),
    ('{1 200 ; 1 500,5} U ]2 000 ; 3 000]', '{1200 ; 1500.5} U ]2000 ; 3000]'),
])
def test_parse_set_reads_french_numbers_between_semicolons(raw: str, same: str) -> None:
    assert mp.sets_equal(mp.parse_set(raw), mp.parse_set(same))


@pytest.mark.parametrize('raw', ['1 ; 4', '1;4', '1, 4', '1,4', '1 4', '1 et 4', '4 ; 1', '{1 ; 4}', '{1, 4}', ' 1 ; 4 ; 4 '])
def test_parse_labels_reads_every_way_of_listing_line_numbers(raw: str) -> None:
    labels = mp.parse_labels(raw)
    assert mp.sets_equal(labels, mp.parse_set('{1 ; 4}')) and mp.labels_to_latex(labels) == '1 ; 4'


@pytest.mark.parametrize('raw, most, message', [
    ('14', 9, mp.LABELS_GLUED_MESSAGE), ('[1 ; 4]', 9, mp.LABELS_MESSAGE), ('1 ; 2,5 et le reste', 9, mp.LABELS_MESSAGE),
    ('phrases 1 et 4', 9, mp.LABELS_MESSAGE),
])
def test_parse_labels_refuses_with_a_neutral_example(raw: str, most: int, message: str) -> None:
    assert parse_error(lambda text: mp.parse_labels(text, most), raw) == message


def test_two_figures_are_a_line_number_when_the_list_is_long() -> None:
    assert mp.sets_equal(mp.parse_labels('3 ; 14'), mp.parse_set('{3 ; 14}'))


def test_parse_set_keeps_a_lone_spaced_number_unread() -> None:
    # without « ; », a space or a comma may be a forgotten separator
    assert '{2000}' in parse_error(mp.parse_set, '{2 000}')
    assert 'par « ; »' in parse_error(mp.parse_set, '[1 200 5 ; 3]')


@pytest.mark.parametrize('raw, fragment', [
    ('[-inf ; 2]', 'infinie'),
    (']-inf ; +inf]', 'infinie'),
    ('[3 ; 1]', 'désordre'),
    ('[2 ; 2[', 'désordre'),
    (']+inf ; 3[', 'désordre'),
    ('{1/0}', 'non définie'),
    ('{((((9^64)^64)^64)^64)}', 'non définie'),
    ('{sqrt(-1)}', 'non définie'),
    ('3', 'Écris un ensemble'),
    ('[1 ; 2', 'Ferme'),
    ('[1 2]', 'par « ; »'),
    ('[1 ; 2 3]', 'par « ; »'),
    ('[1 ; ]', 'borne'),
    ('{1 ; 2', 'manquante'),
    ('{1 2}', 'par « ; »'),
    ('{1 ; 2 ] }', 'sépare les éléments'),
    ('[1 ; 2] [3 ; 4]', 'U'),
    ('{inf}', 'infinie'),
    ('{x}', 'lettre'),
    ('x = 1 ; 2', 'une seule valeur'),
    ('', 'vide'),
    ('U', 'Écris un ensemble'),
    ('[1 ; 2] U', 'Écris un ensemble'),
])
def test_parse_set_refuses(raw: str, fragment: str) -> None:
    assert fragment in parse_error(mp.parse_set, raw)


def test_parse_set_keeps_endpoints_as_typed_for_display() -> None:
    solution = mp.parse_set('[1/2 ; sqrt(2)]')
    assert solution.intervals[0].hi == pytest.approx(2 ** 0.5)
    assert mp.set_to_latex(solution) == r'\left[\dfrac{1}{2} ; \sqrt{2}\right]'
    # display fields never change equality
    assert Interval(F(1), F(2), True, True, 'a', 'b') == Interval(F(1), F(2), True, True)


@pytest.mark.parametrize('raw, latex', [
    ('{1.5 ; 3}', r'\{1{,}5 ; 3\}'),
    (']-inf ; 2] U {5}', r'\left]-\infty ; 2\right] \cup \{5\}'),
    ('vide', r'\varnothing'),
    ('R', r'\mathbb{R}'),
    ('{1} U [2 ; 3] U {5 ; 7}', r'\{1\} \cup \left[2 ; 3\right] \cup \{5 ; 7\}'),
    ('[-2 ; +inf[', r'\left[-2 ; +\infty\right['),
    ('x = 3', r'\{3\}'),
])
def test_set_to_latex(raw: str, latex: str) -> None:
    assert mp.set_to_latex(mp.parse_set(raw)) == latex


@pytest.mark.parametrize('raw, counts', [
    ('{1.5 ; 3}', (2, 0)), (']-inf ; 2] U {5}', (1, 1)), ('vide', (0, 0)), ('R', (0, 1)),
    ('[1 ; 2[ U ]2 ; 3]', (0, 2)),
])
def test_set_counts(raw: str, counts: tuple[int, int]) -> None:
    assert mp.set_counts(mp.parse_set(raw)) == counts


def test_set_contains() -> None:
    s = mp.parse_set(']-inf ; 2] U {5}')
    assert all(mp.set_contains(s, x) for x in (2, -100, 5, F(3, 2), 1.99))
    assert not any(mp.set_contains(s, x) for x in (3, F(5, 2), 5.5, float('nan')))
    half_open = mp.parse_set('[1 ; 2[')
    assert mp.set_contains(half_open, 1) and not mp.set_contains(half_open, 2)
    assert not mp.set_contains(mp.parse_set('vide'), 0)
    assert mp.set_contains(mp.parse_set('R'), -1e300)


def test_sets_equal() -> None:
    assert mp.sets_equal(mp.parse_set('[1 ; sqrt(2)]'), mp.parse_set('[1 ; 1.4142135623730951]'))
    assert mp.sets_equal(mp.parse_set('{2 ; 1}'), mp.parse_set('{1 ; 2}'))
    assert mp.sets_equal(mp.parse_set('x = 1.5'), mp.parse_set('{3/2}'))
    assert not mp.sets_equal(mp.parse_set('[1 ; 2]'), mp.parse_set('[1 ; 2['))
    assert not mp.sets_equal(mp.parse_set('{1}'), mp.parse_set('{1 ; 2}'))
    assert not mp.sets_equal(mp.parse_set('[1 ; +inf['), mp.parse_set('[1 ; 1e300['.replace('1e300', '1' + '0' * 30)))
    assert mp.sets_equal(SolutionSet(()), mp.parse_set('vide'))


# --- hostile input ---------------------------------------------------------------------------------------------

CALL_BOUND_S = 1.0
FUZZ_ALPHABET = ('0123456789xyzeinfpsqrtlnabcUR+-*/^()[]{};,.=<>!% ' + SQRT + MINUS + SQUARE + NBSP
                 + INFINITY + chr(0xE9) + '$' + chr(9))
FUZZ_TOKENS = ('x', 'y', '2', '9', '64', '0', '1,5', '0.5', '(', ')', '(', ')', '^', '^', '-', '+', '*', '/',
               'sqrt(', 'ln(', 'exp(', 'abs(', 'pi', 'e', SQRT, ' ', '[', ']', ';', '{', '}', 'U', 'inf', '=',
               '<=', '%', ',', 'racine(', '1000')
HOSTILE = [
    '(' * 1000, ')' * 300, '-' * 199 + '1', '9^9^9^9^9^9', '2^' * 66 + '2', 'x' * 200, 'x' * 201,
    '((((9^64)^64)^64)^64)^64', '1/(1-1)', '[' * 100, '{' * 100 + '1', '0' * 200, '9' * 200 + '^64',
    '((((9^64)^64)^64)^64)', '(2^64)^64', 'exp(exp(exp(exp(9))))', 'sqrt(' * 40 + 'x' + ')' * 40,
    '1' + '0' * 199, '[1 ; ' + '9' * 190 + ']', '{' + ' ; '.join(['1'] * 60) + '}',
    'e^e^e^e^e^e^e^e', '(x^64)^64', 'abs(' * 20 + 'x' + ')' * 20, '2^-' + '9' * 150,
    chr(0) + 'x', chr(0xFEFF) + 'x', chr(0x202E) + 'x', '\r\n2', 'x' * 10 ** 6,
]


def _timed(func, *args, **kwargs) -> object:
    start = time.perf_counter()
    try:
        return func(*args, **kwargs)
    except (ParseError, EvalError):
        return None
    finally:
        elapsed = time.perf_counter() - start
        assert elapsed < CALL_BOUND_S, f'{func.__name__}{args!r} took {elapsed:.3f} s'


def _exercise(text: str) -> None:
    _timed(mp.normalize, text)
    _timed(mp.parse_number, text)
    _timed(mp.parse_number, text, unite='%')
    _timed(mp.parse_fraction, text)
    _timed(mp.parse_relation, text, XY)
    solution = _timed(mp.parse_set, text)
    if isinstance(solution, SolutionSet):
        _timed(mp.set_to_latex, solution)
        _timed(mp.set_contains, solution, F(1, 3))
        _timed(mp.sets_equal, solution, solution)
    node = _timed(mp.parse_expression, text, XY)
    if isinstance(node, tuple):
        _timed(mp.to_latex, node)
        for forme in ('libre', 'developpee', 'factorisee', 'sans_decimale'):
            _timed(mp.check_form, node, forme)
        exact = mp.is_exact(node)
        env = {'x': F(3, 2), 'y': F(-2)}
        _timed(mp.evaluate, node, env, exact=exact)
        _timed(mp.evaluate, node, {'x': 1.5, 'y': -2.0}, exact=False)
        _timed(mp.equivalent, node, node, XY, seed=text)
        _timed(mp.equivalent, node, ('var', 'x'), XY, seed=text)


@pytest.mark.parametrize('text', HOSTILE)
def test_hostile_inputs(text: str) -> None:
    _exercise(text)


def test_fuzz_random_characters() -> None:
    rng = random.Random(20261215)
    for _ in range(1500):
        _exercise(''.join(rng.choice(FUZZ_ALPHABET) for _ in range(rng.randint(0, 40))))


def test_fuzz_random_tokens() -> None:
    rng = random.Random(1215)
    parsed = 0
    for _ in range(1500):
        text = ''.join(rng.choice(FUZZ_TOKENS) for _ in range(rng.randint(1, 25)))
        _exercise(text)
        try:
            mp.parse_expression(text, XY)
            parsed += 1
        except ParseError:
            pass
    assert parsed > 20        # the token fuzz reaches the evaluator, not only the tokenizer


_LEAVES = ('x', 'y', '2', '9', '64', '0', '1,5', '0.5', '1000', 'pi', 'e', '3/7')
_UNARY = ('sqrt({})', 'ln({})', 'exp({})', 'abs({})', '-{}', '({})', SQRT + '({})', 'racine({})')
_BINARY = ('{}+{}', '{}-{}', '{}*{}', '{}/{}', '({})^({})', '{}^{}', '({})({})', '2{}')


def _random_expression(rng: random.Random, depth: int) -> str:
    if depth == 0 or rng.random() < 0.25:
        return rng.choice(_LEAVES)
    if rng.random() < 0.35:
        return rng.choice(_UNARY).format(_random_expression(rng, depth - 1))
    template = rng.choice(_BINARY)
    return template.format(*(_random_expression(rng, depth - 1) for _ in range(template.count('{}'))))


def test_fuzz_grammar_expressions() -> None:
    rng = random.Random(4096)
    parsed = 0
    for _ in range(1200):
        text = _random_expression(rng, rng.randint(1, 7))
        _exercise(text)
        if len(text) <= rules.MAX_ANSWER_CHARS:
            try:
                mp.parse_expression(text, XY)
                parsed += 1
            except ParseError:
                pass
    assert parsed > 600


# --- Logarithms, exponentials, words of several letters ---------------------------------------------------

@pytest.mark.parametrize('typed, meant, variables', [
    ('xe^x', 'x*(e^x)', ('x',)),
    ('xe^(2x)', 'x*exp(2x)', ('x',)),
    ('e^(2x)', 'exp(2x)', ('x',)),
    ('ab^2', 'a*(b^2)', ('a', 'b')),
    ('-ab^2', '-(a*b^2)', ('a', 'b')),
    ('xln(x)', 'x*ln(x)', ('x',)),
    ('2xln(x)', '2*x*ln(x)', ('x',)),
    ('xln(x)^2', 'x*(ln(x)*ln(x))', ('x',)),
    ('xexp(x)', 'x*exp(x)', ('x',)),
    ('log(x)', 'ln(x)/ln(10)', ('x',)),
    ('log10(x)', 'log(x)', ('x',)),
    ('log(1000)', '3', ()),
    ('ln(2)/ln(1,05)', 'log(2)/log(1.05)', ()),
    ('1000e^(x*ln(1,05))', '1000*1.05^x', ('x',)),
])
def test_exponentials_and_logarithms_are_read_as_written(typed: str, meant: str, variables: tuple[str, ...]) -> None:
    left, right = mp.parse_expression(typed, variables), mp.parse_expression(meant, variables)
    assert mp.equivalent(left, right, variables, seed='logs')


def test_log_is_shown_as_log_and_is_never_exact() -> None:
    node = mp.parse_expression('log(2)')
    assert mp.to_latex(node) == '\\log\\left(2\\right)' and not mp.is_exact(node)
    with pytest.raises(mp.EvalError):
        mp.evaluate(mp.parse_expression('log(0)'), exact=False)


# --- Answers written the natural way: refused without costing a try, with the way to write them --------------

@pytest.mark.parametrize('raw', ['-2 < x < 5', 'x <= 3', 'x ≤ 3', '−2 ≤ x ≤ 5', 'x < -2 ou x > 5'])
def test_an_inequality_is_not_a_set(raw: str) -> None:
    assert parse_error(mp.parse_set, raw) == mp.INEQUALITY_MESSAGE
    assert mp.parse_set(']7 ; +inf[') and mp.parse_set('[1 ; 2[')            # what the message shows is read


def test_values_joined_by_a_word_are_not_a_set() -> None:
    for raw in ('x = 3 ou x = 5', '3 et 5', '{3} ou {5}'):
        assert parse_error(mp.parse_set, raw) == mp.SET_WORDS_MESSAGE
    assert parse_error(mp.parse_set, 'roue') != mp.SET_WORDS_MESSAGE


@pytest.mark.parametrize('raw', ['y = 2x + 10', 'f(x) = 2x + 10', 'C ( x ) = 3', 'x = 2'])
def test_an_expression_is_what_follows_the_equal_sign(raw: str) -> None:
    assert parse_error(mp.parse_expression, raw, ('x',)) == mp.LEFT_SIDE_MESSAGE


@pytest.mark.parametrize('raw', ['4*10^-3', '4 × 10^-3', '-1,5·10^(2)', '4e-3', '2 x 10^4', '1.5E3'])
def test_a_power_of_ten_is_not_a_plain_number(raw: str) -> None:
    assert parse_error(mp.parse_number, raw) == mp.TEN_POWER_MESSAGE


def test_a_fraction_typed_for_a_number_and_a_function_in_capitals_say_what_to_do() -> None:
    assert parse_error(mp.parse_number, '4/1000') == mp.FRACTION_MESSAGE
    assert parse_error(mp.parse_number, '2+3') != mp.FRACTION_MESSAGE
    assert 'en minuscules' in parse_error(mp.parse_expression, 'LN(5)', ())
