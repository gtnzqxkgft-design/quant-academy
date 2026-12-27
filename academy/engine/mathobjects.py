from __future__ import annotations

# Answers made of several expressions: a vector, a matrix (3 × 3 at most), the equation of a line, a limit
# (a number, plus or minus infinity, or no limit). Each reader splits the text into expressions and gives them to
# mathparse.parse_expression, so that a component is read exactly like the answer of an `expression` question.
#
# Port: app/src/engine/grading/objects.ts, function by function (golden_web.py compares them). As in mathparse.py, a
# reader raises nothing but ParseError, whose message is shown to the student: it never gives the answer, and every
# example in it is the key of no question (tests/academy/test_outils_web.py).

import re
from collections.abc import Sequence
from dataclasses import dataclass
from fractions import Fraction

from academy.engine import mathparse as mp
from academy.engine import rules

VECTOR_MAX = 6                       # components of a vector
MATRIX_MAX = 3                       # rows and columns of a matrix
LINE_VARIABLES = ('x', 'y')

VECTOR_MESSAGE = 'Sépare les coordonnées par un point-virgule, entre parenthèses : (7 ; -9).'
VECTOR_BRACES_MESSAGE = 'Un vecteur s\'écrit entre parenthèses, pas entre accolades : (7 ; -9).'
VECTOR_MISSING_MESSAGE = 'Il manque une coordonnée : sépare-les par « ; », comme (7 ; -9).'
MATRIX_MESSAGE = 'Écris la matrice ligne par ligne : « ; » entre deux nombres, « | » entre deux lignes, comme 7 ; -9 | 8 ; 6.'
MATRIX_SHAPE_MESSAGE = 'Toutes les lignes d\'une matrice ont le même nombre de coefficients.'
LINE_MESSAGE = 'Écris une équation complète, avec le signe = : y = 7x - 9, par exemple.'
LINE_RELATION_MESSAGE = 'L\'équation d\'une droite s\'écrit avec le signe =, pas avec une inégalité.'

_SPACES = ' \u00a0\u202f\u2009'
_PREFIX_RE = re.compile(f'[{_SPACES}]*[A-Za-z]{{1,2}}[0-9]?\'?[{_SPACES}]*=')            # 'u =', 'AB =', 'A2 ='
_LINE_NAME_RE = re.compile(f'[{_SPACES}]*\\(?[A-Za-z][0-9]?\'?\\)?[{_SPACES}]*:')         # 'd :', '(D) :', "d' :"
_COMMA_SPACE_RE = re.compile(f',[{_SPACES}]')
_LINE_BREAK_RE = re.compile('\r\n|\r|\n')
_SPACED_NUMBERS_RE = re.compile(f'[0-9][{_SPACES}]+[+\\-\u2212\u2013]?[0-9]')               # '2 -1', '1 2': a space is no separator


# --- Text helpers -----------------------------------------------------------------------------------------

def _checked_text(raw: object) -> str:
    if not isinstance(raw, str):
        raise mp.ParseError('Réponse illisible : du texte est attendu.')
    text = raw.strip()
    if len(text) > rules.MAX_ANSWER_CHARS:
        raise mp.ParseError(f'Réponse trop longue : {rules.MAX_ANSWER_CHARS} caractères au plus.')
    if not text:
        raise mp.ParseError('Réponse vide.')
    return text


def _trim(text: str) -> str:
    return text.strip(_SPACES)


def _unwrap(text: str) -> str:
    """The text without the bracket opened by its first character, when its last one closes it: '(7 ; -9)' but not
    '(a+1)/2 ; (b-1)'."""
    if len(text) < 2 or (text[0], text[-1]) not in (('(', ')'), ('[', ']')):
        return text
    depth = 0
    for index, char in enumerate(text):
        if char in '([':
            depth += 1
        elif char in ')]':
            depth -= 1
            if depth == 0:
                return _trim(text[1:-1]) if index == len(text) - 1 else text
    return text


def _split(text: str, message: str) -> list[str]:
    """The pieces of a row: separated by « ; », or by a comma where it cannot be a decimal comma."""
    if ';' in text:
        return text.split(';')
    if _COMMA_SPACE_RE.search(text):
        return _COMMA_SPACE_RE.split(text)
    if text.count(',') > 1:
        raise mp.ParseError(message)                      # '1,5,2': where does a number end?
    return text.split(',')


def _expressions(pieces: Sequence[str], variables: Sequence[str], missing: str) -> tuple[tuple, ...]:
    if any(not _trim(piece) for piece in pieces):
        raise mp.ParseError(missing)
    return tuple(mp.parse_expression(piece, variables) for piece in pieces)


# --- Vectors ------------------------------------------------------------------------------------------------

def parse_vector(raw: str, variables: Sequence[str] = ()) -> tuple[tuple, ...]:
    """'(2 ; -1)', '2 ; -1', '[2 ; -1]', 'u = (2, -1)': the expressions of the components, 2 to 6 of them."""
    text = _checked_text(raw)
    prefix = _PREFIX_RE.match(text)
    if prefix:
        text = _trim(text[prefix.end():])
    if '{' in text or '}' in text:
        raise mp.ParseError(VECTOR_BRACES_MESSAGE)
    if '|' in text:
        raise mp.ParseError(VECTOR_MESSAGE)
    pieces = _split(_unwrap(text), VECTOR_MESSAGE)
    if len(pieces) < 2:
        if not _SPACED_NUMBERS_RE.search(pieces[0]):
            mp.parse_expression(pieces[0] or raw, variables)      # a clearer message when the text itself is unreadable
        raise mp.ParseError(VECTOR_MESSAGE)
    if len(pieces) > VECTOR_MAX:
        raise mp.ParseError(f'{VECTOR_MAX} coordonnées au plus.')
    return _expressions(pieces, variables, VECTOR_MISSING_MESSAGE)


def vector_to_latex(vector: Sequence[tuple]) -> str:
    return '\\left(' + ' ; '.join(mp.to_latex(node) for node in vector) + '\\right)'


def _is_zero(node: tuple, variables: Sequence[str], seed: str) -> bool:
    return mp.equivalent(node, ('num', Fraction(0), False), variables, seed=seed)


def collinear(a: Sequence[tuple], b: Sequence[tuple], variables: Sequence[str], seed: str) -> bool:
    """Same direction: neither vector is zero, and every 2 × 2 determinant of their components is zero."""
    if len(a) != len(b) or is_zero_vector(a, variables, seed) or is_zero_vector(b, variables, seed):
        return False
    return all(mp.equivalent(('mul', a[i], b[j]), ('mul', a[j], b[i]), variables, seed=seed)
               for i in range(len(a)) for j in range(i + 1, len(a)))


def is_zero_vector(vector: Sequence[tuple], variables: Sequence[str], seed: str) -> bool:
    return all(_is_zero(node, variables, seed) for node in vector)


# --- Matrices -----------------------------------------------------------------------------------------------

def _nested_rows(text: str) -> list[str] | None:
    """The rows of '[[1, 2], [3, 4]]' or '((1 ; 2) ; (3 ; 4))'; None when the text is not written that way."""
    inner = _unwrap(text)
    if inner == text or inner[:1] not in ('[', '('):
        return None
    rows: list[str] = []
    depth, start = 0, 0
    for index, char in enumerate(inner):
        if char in '([':
            if depth == 0:
                start = index + 1
            depth += 1
        elif char in ')]':
            depth -= 1
            if depth == 0:
                rows.append(inner[start:index])
            if depth < 0:
                return None
        elif depth == 0 and char not in ',;' + _SPACES:
            return None                                   # '((1+2)/3 ; 4)' is one row
    return rows if depth == 0 else None


def split_matrix(raw: str) -> list[list[str]]:
    """The cells of a matrix as typed: rows separated by « | » or by a line break, or written between brackets."""
    text = _LINE_BREAK_RE.sub('|', _checked_text(raw))
    prefix = _PREFIX_RE.match(text)
    if prefix:
        text = _trim(text[prefix.end():])
    if '{' in text or '}' in text:
        raise mp.ParseError(MATRIX_MESSAGE)
    if '|' in text:
        text = _unwrap(text)
        rows = text.split('|')
        if rows and not _trim(rows[0]) and not _trim(rows[-1]) and len(rows) > 2:
            rows = rows[1:-1]                             # '| 1 ; 2 | 3 ; 4 |'
    else:
        nested = _nested_rows(text)
        rows = nested if nested is not None else [_unwrap(text)]
    return [[_trim(cell) for cell in _split(_unwrap(_trim(row)), MATRIX_MESSAGE)] for row in rows]


def parse_matrix(raw: str, variables: Sequence[str] = ()) -> tuple[tuple[tuple, ...], ...]:
    """'1 ; 2 | 3 ; 4' or '[[1, 2], [3, 4]]': the rows of expressions, 3 × 3 at most."""
    cells = split_matrix(raw)
    if any(len(row) == 1 and _SPACED_NUMBERS_RE.search(row[0]) for row in cells):
        raise mp.ParseError(MATRIX_MESSAGE)
    for i, row in enumerate(cells, 1):
        for j, cell in enumerate(row, 1):
            if not cell:
                raise mp.ParseError(f'Il manque un coefficient : ligne {i}, colonne {j}.')
    if len({len(row) for row in cells}) > 1:
        raise mp.ParseError(MATRIX_SHAPE_MESSAGE)
    if len(cells) > MATRIX_MAX or len(cells[0]) > MATRIX_MAX:
        raise mp.ParseError(MATRIX_MESSAGE if len(cells) == 1 else
                            f'{MATRIX_MAX} lignes et {MATRIX_MAX} colonnes au plus.')
    if len(cells) == len(cells[0]) == 1:
        mp.parse_expression(cells[0][0], variables)
        raise mp.ParseError(MATRIX_MESSAGE)
    return tuple(tuple(mp.parse_expression(cell, variables) for cell in row) for row in cells)


def matrix_to_latex(matrix: Sequence[Sequence[tuple]]) -> str:
    rows = ' \\\\ '.join(' & '.join(mp.to_latex(node) for node in row) for row in matrix)
    return '\\begin{pmatrix} ' + rows + ' \\end{pmatrix}'


# --- Lines ---------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Line:
    """An equation as typed, and its coefficients: sum(a[i] * x[i]) + c = 0; None when it is no equation of a line."""
    lhs: tuple
    rhs: tuple
    coefficients: tuple[mp.Number, ...] | None            # the letters in order, then c


_AFFINE_POINTS = (2, -3, 5, -7, 11, -13)                  # coordinates of the points that check that a side is affine


def _value(node: tuple, names: Sequence[str], point: Sequence[int], exact: bool) -> mp.Number:
    return mp.evaluate(node, {name: Fraction(x) for name, x in zip(names, point)}, exact=exact)


def _coefficients(difference: tuple, names: Sequence[str]) -> tuple[mp.Number, ...] | None:
    exact = mp.is_exact(difference)
    count = len(names)
    try:
        constant = _value(difference, names, (0,) * count, exact)
        slopes = [_value(difference, names, tuple(int(k == i) for k in range(count)), exact) - constant for i in range(count)]
        for shift in range(4):
            point = tuple(_AFFINE_POINTS[(shift + i) % len(_AFFINE_POINTS)] for i in range(count))
            expected = constant
            for slope, x in zip(slopes, point):
                expected = expected + slope * x
            if not mp._same(_value(difference, names, point, exact), expected, exact):
                return None
    except mp.EvalError:
        return None
    zero = Fraction(0) if exact else 0.0
    if all(mp._same(slope, zero, exact) for slope in slopes):
        return None                                       # '3 = 3', '0x = 2'
    return (*slopes, constant)


def parse_line(raw: str, variables: Sequence[str] = LINE_VARIABLES) -> Line:
    """'y = 2x - 3', '2x - y = 3', 'x = 4', 'd : y = 2x - 3'; three letters give the equation of a plane."""
    text = _checked_text(raw)
    name = _LINE_NAME_RE.match(text)
    if name:
        text = text[name.end():]
    if re.search('[<>\u2264\u2265]', text):
        raise mp.ParseError(LINE_RELATION_MESSAGE)
    if '=' not in text:
        mp.parse_expression(text, variables)              # a clearer message when the text itself is unreadable
        raise mp.ParseError(LINE_MESSAGE)
    lhs, op, rhs = mp.parse_relation(text, variables)
    if op != '=':
        raise mp.ParseError(LINE_RELATION_MESSAGE)
    return Line(lhs, rhs, _coefficients(('sub', lhs, rhs), tuple(variables)))


def line_to_latex(line: Line) -> str:
    return f'{mp.to_latex(line.lhs)} = {mp.to_latex(line.rhs)}'


def lines_equal(a: Line, b: Line) -> bool:
    """The same line: the coefficients of one are those of the other multiplied by one number."""
    if a.coefficients is None or b.coefficients is None or len(a.coefficients) != len(b.coefficients):
        return False
    left, right = a.coefficients, b.coefficients
    if all(isinstance(value, Fraction) for value in (*left, *right)):
        return all(left[i] * right[j] == left[j] * right[i] for i in range(len(left)) for j in range(i + 1, len(left)))
    first, second = [float(value) for value in left], [float(value) for value in right]
    pivot = max(range(len(first) - 1), key=lambda i: abs(first[i]))
    if abs(second[pivot]) <= mp.ABS_TOL:
        return False
    return all(mp._same(x / first[pivot], y / second[pivot], False) for x, y in zip(first, second))


def is_reduced_line(line: Line) -> bool:
    """'y = mx + p' or 'x = k', the right side developed and reduced; the two sides may be exchanged."""
    for left, right in ((line.lhs, line.rhs), (line.rhs, line.lhs)):
        if left[0] == 'var' and left[1] not in mp.free_variables(right) and mp.check_form(right, 'reduite'):
            return left[1] == 'y' or not mp.free_variables(right)
    return False


# --- Limits ---------------------------------------------------------------------------------------------------

PLUS_INFINITY = '+inf'
MINUS_INFINITY = '-inf'
NO_LIMIT = 'aucune'
Limit = str | tuple                                       # one of the three words above, or an expression
_LIMIT_LATEX = {PLUS_INFINITY: '+\\infty', MINUS_INFINITY: '-\\infty', NO_LIMIT: '\\text{pas de limite}'}
_INFINITY_RE = re.compile("(\\+|plus|-|\u2212|\u2013|moins)?(?:l['\u2019])?(?:\u221e|inf|infini|infinity|oo)")
_NO_LIMIT_WORDS = ('aucune', 'aucunelimite', 'pasdelimite', "iln'yapasdelimite", "n'existepas", "lalimiten'existepas",
                   "n'apasdelimite", "n'admetpasdelimite")


def parse_limit(raw: str, variables: Sequence[str] = ()) -> Limit:
    """'+inf', '-∞', 'plus l'infini', 'pas de limite', or the expression of a finite limit."""
    text = _checked_text(raw)
    word = ''.join(char for char in text if char not in _SPACES).lower().replace('\u2019', "'")
    found = _INFINITY_RE.fullmatch(word)
    if found:
        return MINUS_INFINITY if found.group(1) in ('-', '\u2212', '\u2013', 'moins') else PLUS_INFINITY
    if word in _NO_LIMIT_WORDS:
        return NO_LIMIT
    return mp.parse_expression(raw, variables)


def limit_to_latex(limit: Limit) -> str:
    return _LIMIT_LATEX[limit] if isinstance(limit, str) else mp.to_latex(limit)
