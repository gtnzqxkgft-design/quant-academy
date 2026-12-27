from __future__ import annotations

# Maths input of Quant Academy (SPEC §4.1): normalisation, tokenizer, recursive-descent parser,
# exact/float evaluator with a size budget, seeded equivalence, solution sets and the LaTeX of the
# "Lu comme" preview. Standard library only; nothing here ever calls eval, exec or compile.
#
# The parsers raise nothing but ParseError (unreadable input; .message_fr is shown to the student
# and never counts as a wrong answer); the evaluator raises nothing but EvalError (division by zero,
# domain error, complex or non-finite result, size budget exceeded).
#
# Additions to the §4.1 listing (documented in the WP-B report):
# - Interval carries two display-only fields, lo_tex and hi_tex (compare=False), so that the
#   preview shows an endpoint as typed (sqrt(2), 3/2) rather than as a float;
# - sets_equal, set_counts, number_to_latex, fraction_to_latex, decimal_parts, free_variables,
#   seeded_rng: small helpers
#   shared by grading.py and by the linter;
# - normalize also maps the en dash, the thin space and the dot operator (same meaning as the
#   characters the spec maps), and refuses an implicit product whose right factor is a number
#   ('x2', '(x+1)2'), so that 'x2' is never silently read as 2x;
# - check_form: `reduite` (developed, every term computed, no like terms left) and a stricter
#   `factorisee` (no factor that can still be reduced or factorised), see the function;
# - parse_set reads the French decimal comma and thousands groups when « ; » separates the elements of
#   the same bracket ('[119,5 ; 120,5]', ']2 000 ; +inf['); '{1,5}' stays unreadable, being ambiguous;
# - parse_number drops the expected unit typed after the number ('4 s', '62,16 €'), written the plain way too
#   ('9,8 m/s2', '12 m^2', '3 ans' for an, 'euros' for €): unit_key;
# - parse_probability reads '0,25', '25 %' and '1/4' as the same number (forme = 'probabilite');
# - parse_labels reads the numbers of the lines chosen in a list, without braces (forme = 'numeros');
# - log(…) is the decimal logarithm; an exponent belongs to the last letter of a word ('xe^x' is x times e^x),
#   and a letter may touch the function that follows it ('xln(x)').

import hashlib
import math
import random
import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from fractions import Fraction

from academy.engine import rules

MAX_DEPTH = 32                  # nesting of parentheses, signs, exponents, functions
MAX_NODES = 400                 # nodes of one expression tree
EXACT_EXPONENT_MAX = 64         # exact mode only with integer-literal exponents up to 64
EXACT_NUMERATORS = range(2, 20)          # exact test points: Fraction(±p, q)
EXACT_DENOMINATORS = (1, 2, 3, 5, 7)
FLOAT_RANGE = (0.5, 3.0)                 # float test points: ±uniform(0.5, 3.0)
REL_TOL, ABS_TOL = 1e-9, 1e-12
FUNCS = ('sqrt', 'racine', 'ln', 'log', 'exp', 'abs')

SET_COMMA_MESSAGE = ('Dans un ensemble, sépare les éléments par « ; » : {7 ; 9}. Un nombre décimal tout seul '
                     's\'écrit avec un point : {7.5}.')
# Answers written the natural way: they are not read, the message says how to write them.
# Every example shown to the student uses numbers that are no key of the content (test_outils_web.py checks it): a message
# must never give the answer.
INEQUALITY_MESSAGE = ('Écris l\'intervalle des solutions, pas l\'inégalité : x > 7 s\'écrit ]7 ; +inf[, et 1 <= x < 2 '
                      's\'écrit [1 ; 2[.')
SET_WORDS_MESSAGE = 'Écris les valeurs entre accolades : {7 ; 9}. Pour réunir deux intervalles, écris U entre eux.'
LABELS_MESSAGE = 'Écris seulement les numéros, séparés par une virgule ou un point-virgule : 7 ; 9.'
LABELS_GLUED_MESSAGE = 'Sépare les numéros par un point-virgule : 7 ; 9.'
LEFT_SIDE_MESSAGE = 'Pas d\'égalité ici : donne seulement ce qui suit le signe =.'
TEN_POWER_MESSAGE = ('Donne un nombre, pas un calcul : écris-le sans puissance de 10 (exemple : 0,05 pour 5 fois 10 '
                     'puissance -2).')
FRACTION_MESSAGE = 'Donne un nombre, pas un calcul ni une fraction : écris sa valeur décimale (exemple : -12,5).'
_INEQUALITY_RE = re.compile('[<>\u2264\u2265]')
_SET_WORDS_RE = re.compile('(?:^|[^A-Za-z])(?:ou|et)(?:[^A-Za-z]|$)')
_LEFT_SIDE_RE = re.compile('[ \u00a0\u202f\u2009]*[A-Za-z][ \u00a0\u202f\u2009]*(?:\\([^()=]*\\))?[ \u00a0\u202f\u2009]*=')
_TEN_POWER_RE = re.compile('[+\\-\u2212\u2013]?[0-9][0-9., \u00a0\u202f\u2009]*(?:[*\u00d7\u00b7x][ \u00a0\u202f\u2009]*10[ \u00a0\u202f\u2009]*'
                           '(?:\\^|\\*\\*)|[eE])[ \u00a0\u202f\u2009]*\\(?[+\\-\u2212\u2013]?[0-9]+\\)?')

Node = tuple
Number = Fraction | float


class ParseError(ValueError):
    """Input could not be read; .message_fr is shown to the student; it is never a wrong answer."""

    def __init__(self, message_fr: str) -> None:
        super().__init__(message_fr)
        self.message_fr = message_fr


class EvalError(ArithmeticError):
    """Division by zero, domain error, complex or non-finite result, or size budget exceeded."""

    def __init__(self, message_fr: str) -> None:
        super().__init__(message_fr)
        self.message_fr = message_fr


@dataclass(frozen=True)
class Interval:
    lo: Fraction | float
    hi: Fraction | float
    lo_closed: bool
    hi_closed: bool
    lo_tex: str | None = field(default=None, compare=False, repr=False)   # endpoint as typed (display only)
    hi_tex: str | None = field(default=None, compare=False, repr=False)


@dataclass(frozen=True)
class SolutionSet:
    intervals: tuple[Interval, ...]   # sorted, disjoint, merged; a point is [a ; a]


# --- 1. Normalisation ------------------------------------------------------------------------------

_REPLACEMENTS: tuple[tuple[str, str], ...] = (
    (chr(0x2212), '-'),      # minus sign
    (chr(0x2013), '-'),      # en dash (word processors turn '-' into it)
    (chr(0x00D7), '*'),      # multiplication sign
    (chr(0x00B7), '*'),      # middle dot
    (chr(0x22C5), '*'),      # dot operator
    (chr(0x00F7), '/'),      # division sign
    (chr(0x00B2), '^2'),     # superscript two
    (chr(0x00B3), '^3'),     # superscript three
    (chr(0x00A0), ' '),      # no-break space
    (chr(0x202F), ' '),      # narrow no-break space
    (chr(0x2009), ' '),      # thin space
    (chr(0x221E), 'inf'),    # infinity
    (chr(0x222A), 'U'),      # union
    (chr(0x211D), 'R'),      # double-struck capital R
    (chr(0x2205), 'vide'),   # empty set
    ('**', '^'),
)
SQRT_SIGN = chr(0x221A)
_ALLOWED = frozenset('0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
                     '+-*/^()[]{};,.=<>! %' + SQRT_SIGN)
_CHAR_HINTS = {
    '|': ' : écris abs(…) pour une valeur absolue',
    chr(0x2264): ' : écris <=',      # less-than or equal to
    chr(0x2265): ' : écris >=',      # greater-than or equal to
    chr(0x2260): ' : écris !=',      # not equal to
    chr(0x2044): ' : écris /',       # fraction slash
    chr(0x2215): ' : écris /',       # division slash
    chr(0x20AC): ' : tape la valeur seule, sans l\'unité',      # euro sign
}


def normalize(raw: str) -> str:
    """Apply step 1; raise ParseError on a forbidden character or an over-long input."""
    if not isinstance(raw, str):
        raise ParseError('Réponse illisible : du texte est attendu.')
    text = raw.strip()
    if len(text) > rules.MAX_ANSWER_CHARS:
        raise ParseError(f'Réponse trop longue : {rules.MAX_ANSWER_CHARS} caractères au plus.')
    for old, new in _REPLACEMENTS:
        text = text.replace(old, new)
    text = text.strip()
    for char in text:
        if char not in _ALLOWED:
            shown = char if char.isprintable() and not char.isspace() else f'U+{ord(char):04X}'
            raise ParseError(f'Caractère non autorisé : « {shown} »{_CHAR_HINTS.get(char, "")}.')
    return text


# --- 2. Tokens ---------------------------------------------------------------------------------------

@dataclass(frozen=True)
class _Tok:
    kind: str                     # 'num', 'name', 'op', 'kw', 'end'
    text: str
    space_before: bool = False
    value: Fraction | None = None
    is_decimal: bool = False


_NUM_RE = re.compile(r'[0-9]+(?:[.,][0-9]+)?')
_NAME_RE = re.compile(r'[A-Za-z]+')
_SET_KEYWORDS = {'U': 'U', 'u': 'U', 'R': 'R', 'vide': 'vide', 'inf': 'inf'}
_RELATIONS = ('=', '!=', '<', '<=', '>', '>=')


def _tokenize(text: str, *, set_mode: bool = False) -> list[_Tok]:
    tokens: list[_Tok] = []
    i, n, space = 0, len(text), False
    while i < n:
        char = text[i]
        if char == ' ':
            space, i = True, i + 1
            continue
        if '0' <= char <= '9':
            match = _NUM_RE.match(text, i)
            assert match is not None
            literal = match.group()
            value = Fraction(literal.replace(',', '.'))
            tokens.append(_Tok('num', literal, space, value, '.' in literal or ',' in literal))
            i = match.end()
        elif char.isalpha():
            match = _NAME_RE.match(text, i)
            assert match is not None
            word = match.group()
            if set_mode and word in _SET_KEYWORDS:
                tokens.append(_Tok('kw', _SET_KEYWORDS[word], space))
            else:
                tokens.append(_Tok('name', word, space))
            i = match.end()
        elif char in '<>!=':
            if i + 1 < n and text[i + 1] == '=' and char != '=':
                tokens.append(_Tok('op', char + '=', space))
                i += 2
            else:
                tokens.append(_Tok('op', char, space))
                i += 1
        else:
            tokens.append(_Tok('op', char, space))
            i += 1
        space = False
    tokens.append(_Tok('end', '', space))
    return tokens


# --- 3. Parser -----------------------------------------------------------------------------------------

_BINARY = ('add', 'sub', 'mul', 'div', 'pow')
_UNSUPPORTED_FUNCS = ('sin', 'cos', 'tan', 'arcsin', 'arccos', 'arctan', 'sinh', 'cosh', 'tanh')


class _Parser:
    def __init__(self, tokens: list[_Tok], variables: Sequence[str] = (), *, set_mode: bool = False) -> None:
        self.tokens = tokens
        self.i = 0
        self.variables = frozenset(variables)
        self.set_mode = set_mode
        self.depth = 0

    # token helpers
    def peek(self, offset: int = 0) -> _Tok:
        return self.tokens[min(self.i + offset, len(self.tokens) - 1)]

    def take(self) -> _Tok:
        token = self.tokens[self.i]
        if token.kind != 'end':
            self.i += 1
        return token

    def is_op(self, token: _Tok, *texts: str) -> bool:
        return token.kind == 'op' and token.text in texts

    def enter(self) -> None:
        self.depth += 1
        if self.depth > MAX_DEPTH:
            raise ParseError(f'Expression trop imbriquée : {MAX_DEPTH} niveaux au plus.')

    def leave(self) -> None:
        self.depth -= 1

    def expect_close(self) -> None:
        token = self.take()
        if not self.is_op(token, ')'):
            if token.kind == 'end':
                raise ParseError('Parenthèse fermante manquante.')
            raise self.unexpected(token)

    def starts_atom(self, token: _Tok) -> bool:
        return token.kind in ('num', 'name') or self.is_op(token, '(', SQRT_SIGN)

    # grammar
    def expr(self) -> Node:
        node = self.term()
        while self.is_op(self.peek(), '+', '-'):
            op = self.take().text
            node = ('add' if op == '+' else 'sub', node, self.term())
        return node

    def term(self) -> Node:
        node = self.unary()
        while True:
            token = self.peek()
            if self.is_op(token, '*', '/'):
                self.take()
                node = ('mul' if token.text == '*' else 'div', node, self.unary())
            elif self.starts_atom(token):
                if token.kind == 'num':
                    previous = self.tokens[self.i - 1]
                    if self.set_mode:
                        if previous.kind == 'num' and token.space_before and len(token.text) == 3:
                            raise ParseError('Sépare les valeurs par « ; », et écris un grand nombre seul sans '
                                             'espace : {7 ; 9} ou {2000}.')
                        raise ParseError('Dans un ensemble, sépare les bornes et les valeurs par « ; » : '
                                         '[7 ; 9] ou {7 ; 9}.')
                    if previous.kind == 'num' and token.space_before:
                        raise ParseError('Écris les nombres sans espace : 1000, pas 1 000.')
                    raise ParseError('Un nombre ne peut pas suivre un facteur sans opérateur : '
                                     'écris 2x pour un produit, x^2 pour une puissance.')
                node = ('mul', node, self.power())
            else:
                return node

    def unary(self) -> Node:
        token = self.peek()
        if self.is_op(token, '+', '-'):
            self.take()
            self.enter()
            operand = self.unary()
            self.leave()
            return ('neg', operand) if token.text == '-' else operand
        return self.power()

    def power(self) -> Node:
        word = self.peek().kind == 'name'
        base = self.atom()
        if self.is_op(self.peek(), '^'):
            self.take()
            self.enter()
            exponent = self.unary()
            self.leave()
            if word and base[0] == 'mul':                 # 'ab^2' is a times b^2, 'xe^x' is x times e^x
                return ('mul', base[1], ('pow', base[2], exponent))
            return ('pow', base, exponent)
        return base

    def atom(self) -> Node:
        token = self.take()
        if token.kind == 'num':
            assert token.value is not None
            return ('num', token.value, token.is_decimal)
        if token.kind == 'name':
            return self.name(token)
        if self.is_op(token, '('):
            self.enter()
            if self.is_op(self.peek(), ')'):
                raise ParseError('Parenthèses vides.')
            node = self.expr()
            self.expect_close()
            self.leave()
            return node
        if self.is_op(token, SQRT_SIGN):
            self.enter()
            operand = self.atom()
            self.leave()
            return ('call', 'sqrt', operand)
        raise self.unexpected(token)

    def call(self, word: str) -> Node:
        if word == 'log' and self.peek().text == '10' and not self.peek().space_before and self.is_op(self.peek(1), '('):
            self.take()                                   # 'log10(x)'
        if not self.is_op(self.peek(), '('):
            raise ParseError(f'Écris {word}(…) avec des parenthèses.')
        self.take()
        self.enter()
        if self.is_op(self.peek(), ')'):
            raise ParseError(f'Écris ce que contient {word}(…).')
        argument = self.expr()
        self.expect_close()
        self.leave()
        return ('call', 'sqrt' if word == 'racine' else word, argument)

    def name(self, token: _Tok) -> Node:
        word = token.text
        if word in FUNCS:
            return self.call(word)
        if word == 'pi':
            return ('const', 'pi')
        if word in ('Ln', 'LN'):
            raise ParseError('Écris ln(…), en minuscules, pour le logarithme népérien.')
        if word in ('lg', 'Log', 'LOG'):
            raise ParseError('En minuscules : écris log(…) pour le logarithme décimal, ln(…) pour le logarithme népérien.')
        if word in _UNSUPPORTED_FUNCS:
            raise ParseError(f'La fonction {word} n\'est pas prise en charge ici.')
        if word in ('inf', 'U', 'R', 'vide'):
            raise ParseError(f'« {word} » ne s\'écrit que dans un ensemble ou un intervalle.')
        glued = self.glued_function(word)
        factors: list[Node] = []
        for letter in word[:len(word) - len(glued)]:
            if letter in self.variables:
                factors.append(('var', letter))
            elif letter == 'e':
                factors.append(('const', 'e'))
            else:
                raise ParseError(self.unknown_name_message(word, letter))
        if glued:
            factors.append(self.call(glued))
        node = factors[0]
        for factor in factors[1:]:
            node = ('mul', node, factor)
        return node

    def glued_function(self, word: str) -> str:
        """'ln' in 'xln(x)': the function that ends a word, when letters of the question come before it."""
        if self.is_op(self.peek(), '('):
            for func in FUNCS:
                if word.endswith(func) and all(letter == 'e' or letter in self.variables
                                               for letter in word[:len(word) - len(func)]):
                    return func
        return ''

    def unknown_name_message(self, word: str, letter: str) -> str:
        for prefix in FUNCS:
            if word.startswith(prefix) and word != prefix:
                return f'Écris {prefix}(…) avec des parenthèses.'
        for prefix in _UNSUPPORTED_FUNCS:
            if word.startswith(prefix):
                return f'La fonction {prefix} n\'est pas prise en charge ici.'
        if word.startswith('pi') and len(word) > 2:
            return f'Sépare pi du facteur suivant : écris pi*{word[2:]}.'
        if self.variables:
            allowed = ', '.join(sorted(self.variables))
            return (f'« {word} » n\'est pas lisible : « {letter} » n\'est pas une variable de la '
                    f'question (variables : {allowed}).')
        return f'« {word} » n\'est pas lisible : la réponse attendue ne contient pas de lettre.'

    def unexpected(self, token: _Tok) -> ParseError:
        text = token.text
        if token.kind == 'end':
            return ParseError('Expression incomplète.')
        if token.kind == 'kw':
            return ParseError(f'« {text} » est mal placé dans cet ensemble.')
        if text in _RELATIONS or text == '!':
            if text == '!':
                return ParseError('Le point d\'exclamation n\'est pas accepté.')
            return ParseError('Donne une expression, pas une égalité ni une inégalité.')
        if text == ')':
            return ParseError('Parenthèse fermante en trop.')
        if text in '[]{}':
            return ParseError('Dans un calcul, utilise des parenthèses ( ).')
        if text == ';':
            return ParseError('Le point-virgule ne sert qu\'à séparer les éléments d\'un ensemble.')
        if text in ',.':
            return ParseError('Virgule ou point mal placé : écris un décimal sans espace, comme 1,5.')
        if text == '%':
            return ParseError('Le signe % n\'est pas accepté dans un calcul : écris /100.')
        if text in '+-*/^':
            return ParseError(f'Opérateur « {text} » mal placé.')
        return ParseError(f'« {text} » est mal placé.')


def _count_nodes(node: Node) -> int:
    count, stack = 0, [node]
    while stack:
        current = stack.pop()
        count += 1
        if count > MAX_NODES:
            break
        kind = current[0]
        if kind in _BINARY:
            stack.append(current[1])
            stack.append(current[2])
        elif kind == 'neg':
            stack.append(current[1])
        elif kind == 'call':
            stack.append(current[2])
    return count


def _check_size(node: Node) -> None:
    if _count_nodes(node) > MAX_NODES:
        raise ParseError(f'Expression trop longue : {MAX_NODES} éléments au plus.')


def _parse_tokens(text: str, variables: Sequence[str]) -> tuple[_Parser, Node]:
    if not text:
        raise ParseError('Réponse vide.')
    parser = _Parser(_tokenize(text), variables)
    node = parser.expr()
    return parser, node


def parse_expression(raw: str, variables: Sequence[str] = ()) -> tuple:
    """Parse an expression into an AST with the grammar above."""
    if isinstance(raw, str) and _LEFT_SIDE_RE.match(raw):
        raise ParseError(LEFT_SIDE_MESSAGE)
    parser, node = _parse_tokens(normalize(raw), variables)
    token = parser.peek()
    if token.kind != 'end':
        raise parser.unexpected(token)
    _check_size(node)
    return node


def parse_relation(raw: str, variables: Sequence[str] = ()) -> tuple[tuple, str, tuple]:
    """Parse 'lhs OP rhs' with OP in = != < <= > >= (used by verif only)."""
    parser, lhs = _parse_tokens(normalize(raw), variables)
    token = parser.take()
    if not (token.kind == 'op' and token.text in _RELATIONS):
        if token.kind == 'end':
            raise ParseError('Relation attendue : g = d, g != d, g < d, g <= d, g > d ou g >= d.')
        raise parser.unexpected(token)
    rhs = parser.expr()
    end = parser.peek()
    if end.kind != 'end':
        if end.kind == 'op' and end.text in _RELATIONS:
            raise ParseError('Une seule relation est acceptée.')
        raise parser.unexpected(end)
    _check_size(lhs)
    _check_size(rhs)
    return lhs, token.text, rhs


# --- Numbers and fractions ------------------------------------------------------------------------------

_NUMBER_RE = re.compile(r'([+-]?) ?([0-9]{1,3}(?: [0-9]{3})+|[0-9]+)(?:[.,]([0-9]+))?')
_SPACED_NUMBER_RE = re.compile(r'[+-]? ?[0-9][0-9 ]*(?:[.,][0-9]+)?')
_FRACTION_RE = re.compile(r'([+-]?) *([0-9]+)(?: */ *([+-]?) *([0-9]+))?')


# What follows a number: a word or a unit ('4 s', '120 satellites', '62,16 €'), read before normalize refuses
# its characters. Letters are the Latin ones (accents included), plus the signs met in units.
_UNIT_TAIL_RE = re.compile('([+\\-\u2212\u2013]?[ \u00a0\u202f\u2009]*[0-9][0-9 \u00a0\u202f\u2009]*(?:[.,][0-9]+)?)'
                           '[ \u00a0\u202f\u2009]*([A-Za-z\u00c0-\u00ff\u20ac$\u00b0\u00b5\u03bc][\\s\\S]*)')
_PLURAL_UNIT_RE = re.compile('[a-z\u00e0-\u00ff]{2,}s')      # 'objets', 'ans', not 's' or 'ns'
_EURO_WORDS = ('\u20ac', 'EUR', 'eur', 'euros', 'euro', 'Euros', 'Euro')
UNIT_MESSAGE = 'Tape le nombre seul, sans lettre ni unité.'


def _unit_spellings(unite: str) -> tuple[str, ...]:
    """The ways a student may type the expected unit: as displayed, and the usual words for euros."""
    if unite in ('EUR', 'euros'):
        return _EURO_WORDS
    if unite == 'M EUR':
        return ('M EUR', 'M\u20ac', 'M \u20ac')
    if _PLURAL_UNIT_RE.fullmatch(unite):
        return (unite, unite[:-1])                     # 'objets', 'objet'
    return (unite,)


# Plain writing of a unit: signs a keyboard has, words for the usual symbols (lower case, without a plural s).
_UNIT_SIGNS = (
    ('\u00b9', '1'), ('\u00b2', '2'), ('\u00b3', '3'), ('\u207b', '-'), ('\u2212', '-'), ('\u2013', '-'), ('**', '^'),
    ('\u00b7', '*'), ('\u22c5', '*'), ('\u00d7', '*'), ('.', '*'), ('\u00a0', ' '), ('\u202f', ' '), ('\u2009', ' '),
    ('\u03bc', '\u00b5'), ('\u2019', "'"), ('\u20ac', 'EUR'), ('$', 'USD'), (' par ', '/'),
)
_UNIT_AMOUNTS = (("millions d'euros", 'MEUR'), ("million d'euros", 'MEUR'), ('millions EUR', 'MEUR'), ('M EUR', 'MEUR'),
                 ("milliards d'euros", 'MdEUR'), ("milliard d'euros", 'MdEUR'), ('Md EUR', 'MdEUR'))
_UNIT_WORDS: Mapping[str, str] = {
    'eur': 'EUR', 'euro': 'EUR', 'usd': 'USD', 'dollar': 'USD', 'ans': 'an', 'ann\u00e9e': 'an', 'annee': 'an', 'j': 'jour',
    'heure': 'h', 'minute': 'min', 'seconde': 's', 'sec': 's', 'm\u00e8tre': 'm', 'metre': 'm', 'kilom\u00e8tre': 'km',
    'kilometre': 'km',
}
_UNIT_FACTOR_RE = re.compile("(^|[*/]) ?([A-Za-z\u00b0\u00b5\u00c0-\u00ff']+)(?: ?\\^ ?(-?[0-9])|(-?[0-9]))? ?")


_LOWER_RE = re.compile("[a-z\u00b5\u00df-\u00f6\u00f8-\u00ff']+")


def _unit_word(word: str) -> str:
    if len(word) >= 3 and _LOWER_RE.fullmatch(word[1:]):  # a word, not a symbol: 'Jours', 'objets', 'Ans'
        word = word.lower()
        if len(word) >= 4:
            word = word.removesuffix('s')
    return _UNIT_WORDS.get(word, word)


def unit_key(text: str) -> tuple[tuple[str, int], ...] | None:
    """A unit as symbols with their powers: 'm/s2', 'm/s\u00b2' and 'm.s^-2' are the same; None when unreadable."""
    for old, new in _UNIT_SIGNS:
        text = text.replace(old, new)
    text = text.strip(' ')
    for old, new in _UNIT_AMOUNTS:
        if text == old:
            text = new
    powers: dict[str, int] = {}
    at = 0
    while at < len(text):
        found = _UNIT_FACTOR_RE.match(text, at)
        if found is None or (found.group(1) == '') != (at == 0):
            return None
        power = int(found.group(3) or found.group(4) or '1')
        word = _unit_word(found.group(2))
        powers[word] = powers.get(word, 0) + (-power if found.group(1) == '/' else power)
        at = found.end()
    return tuple(sorted(item for item in powers.items() if item[1])) or None


def _is_unit(typed: str, unite: str) -> bool:
    if typed in _unit_spellings(unite):
        return True
    key = unit_key(unite)
    return key is not None and unit_key(typed) == key


def _without_unit(raw: str, unite: str | None) -> str:
    """`raw` without the expected unit typed after the number; ParseError on another word or unit."""
    if not isinstance(raw, str):
        return raw
    match = _UNIT_TAIL_RE.fullmatch(raw.strip())
    if match is None:
        return raw
    if unite and _is_unit(match.group(2).strip(), unite):
        return match.group(1)
    raise ParseError(f'Tape le nombre seul : la réponse est attendue en {_unit_name(unite)}.'
                     if unite else UNIT_MESSAGE)


def _unit_name(unite: str) -> str:
    return {'EUR': 'euros', 'M EUR': 'millions d\'euros', 'millions EUR': 'millions d\'euros',
            'Md EUR': 'milliards d\'euros', 'USD': 'dollars', '%': '%'}.get(unite, unite)


def parse_number(raw: str, *, unite: str | None = None) -> Fraction:
    """Read one signed decimal literal ('1 234,5', '-0.5'); a trailing % is dropped when unite == '%', and so
    is the expected unit typed after the number ('4 s')."""
    if isinstance(raw, str) and _TEN_POWER_RE.fullmatch(raw.strip()):
        raise ParseError(TEN_POWER_MESSAGE)
    text = normalize(_without_unit(raw, unite))
    if not text:
        raise ParseError('Réponse vide.')
    if text.endswith('%'):
        if unite != '%':
            raise ParseError('Le signe % n\'est pas attendu ici : donne le nombre seul.')
        text = text[:-1].rstrip()
        if not text:
            raise ParseError('Donne un nombre avant le signe %.')
    if ',' in text and '.' in text:
        raise ParseError('Un nombre ne peut pas contenir à la fois une virgule et un point : '
                         'écris 1234,5 ou 1234.5.')
    match = _NUMBER_RE.fullmatch(text)
    if match is None:
        if ' ' in text.lstrip('+- ') and _SPACED_NUMBER_RE.fullmatch(text):
            raise ParseError('Les espaces ne sont acceptés qu\'entre groupes de trois chiffres : '
                             'écris 1234 ou 1 234.')
        raise ParseError(FRACTION_MESSAGE if _FRACTION_RE.fullmatch(text) else 'Donne un nombre, pas un calcul (exemple : -12,5).')
    sign, whole, decimals = match.group(1), match.group(2).replace(' ', ''), match.group(3) or ''
    value = Fraction(int(whole + decimals), 10 ** len(decimals))
    return -value if sign == '-' else value


def parse_fraction(raw: str) -> tuple[int, int]:
    """Read 'p/q' or an integer as typed, without simplifying; q > 0; decimals are refused."""
    text = normalize(raw)
    if not text:
        raise ParseError('Réponse vide.')
    if ',' in text or '.' in text:
        raise ParseError('Donne une fraction p/q ou un entier, sans virgule ni point.')
    match = _FRACTION_RE.fullmatch(text)
    if match is None:
        raise ParseError('Écris une fraction sous la forme p/q (exemple : -7/19) ou un entier.')
    numerator = int(match.group(2))
    denominator = int(match.group(4)) if match.group(4) is not None else 1
    if denominator == 0:
        raise ParseError('Le dénominateur ne peut pas être nul.')
    negative = (match.group(1) == '-') != (match.group(3) == '-')
    return (-numerator if negative else numerator), denominator


PROBABILITY_MESSAGE = 'Écris ta réponse comme un nombre, une fraction ou un pourcentage : 0,47, 47/100 ou 47 %.'
_PERCENT_TEX = '\\,\\%'


def short_decimal(value: Fraction, places: int = 4) -> tuple[str, bool]:
    """LaTeX of a number with `places` decimals at most, and whether it is exact (half up otherwise)."""
    scale = 10 ** places
    if (value * scale).denominator == 1:
        return number_to_latex(value), True
    rounded = (2 * abs(value.numerator) * scale + value.denominator) // (2 * value.denominator)
    return number_to_latex(Fraction(-rounded if value < 0 else rounded, scale)), False


def parse_probability(raw: str) -> tuple[Fraction, str]:
    """(value, LaTeX as read) of '0,25', '25 %' or '1/4': the same number, written three ways."""
    text = normalize(_without_unit(raw, None))
    if not text:
        raise ParseError('Réponse vide.')
    if text.endswith('%'):
        body = text[:-1].rstrip()
        if not body or '/' in body:
            raise ParseError(PROBABILITY_MESSAGE)
        percent = parse_number(body)
        return percent / 100, f'{number_to_latex(percent)}{_PERCENT_TEX} = {number_to_latex(percent / 100)}'
    if '/' in text and ',' not in text and '.' not in text and _FRACTION_RE.fullmatch(text):
        numerator, denominator = parse_fraction(text)
        value = Fraction(numerator, denominator)
        decimal, exact = short_decimal(value)
        written = fraction_to_latex(numerator, denominator)
        sign = '=' if exact else '\\approx'
        return value, written if denominator == 1 else f'{written} {sign} {decimal}'
    if _NUMBER_RE.fullmatch(text) is None and not _SPACED_NUMBER_RE.fullmatch(text):
        raise ParseError(PROBABILITY_MESSAGE)
    value = parse_number(text)
    return value, number_to_latex(value)


# --- Exactness and evaluation ---------------------------------------------------------------------------

def _is_integer_literal(node: Node) -> bool:
    if node[0] == 'neg':
        node = node[1]
    return (node[0] == 'num' and not node[2] and node[1].denominator == 1
            and abs(node[1].numerator) <= EXACT_EXPONENT_MAX)


def is_exact(node: tuple) -> bool:
    """True if the tree has no sqrt, ln, log, exp, pi, e, and every exponent is an integer literal
    (a 'num' with denominator 1 and is_decimal False, possibly under 'neg') of absolute value <= 64."""
    stack = [node]
    while stack:
        current = stack.pop()
        kind = current[0]
        if kind == 'const':
            return False
        if kind == 'call':
            if current[1] != 'abs':
                return False
            stack.append(current[2])
        elif kind == 'pow':
            if not _is_integer_literal(current[2]):
                return False
            stack.append(current[1])
        elif kind in _BINARY:
            stack.append(current[1])
            stack.append(current[2])
        elif kind == 'neg':
            stack.append(current[1])
    return True


def free_variables(node: tuple) -> frozenset[str]:
    """Names of the 'var' nodes of a tree."""
    names: set[str] = set()
    stack = [node]
    while stack:
        current = stack.pop()
        kind = current[0]
        if kind == 'var':
            names.add(current[1])
        elif kind in _BINARY:
            stack.append(current[1])
            stack.append(current[2])
        elif kind == 'neg':
            stack.append(current[1])
        elif kind == 'call':
            stack.append(current[2])
    return frozenset(names)


_BUDGET_MESSAGE = 'Calcul trop grand pour être évalué.'


def _bits(value: int) -> int:
    return abs(value).bit_length()


def _checked(value: Fraction) -> Fraction:
    budget = rules.EVAL_BIT_BUDGET
    if _bits(value.numerator) > budget or _bits(value.denominator) > budget:
        raise EvalError(_BUDGET_MESSAGE)
    return value


def _exact_mul(a: Fraction, b: Fraction) -> Fraction:
    # Cross-reduce first (as Fraction does), then refuse before multiplying when the reduced
    # product is certain to exceed the budget (a p-bit times a q-bit integer has >= p+q-1 bits).
    g1 = math.gcd(a.numerator, b.denominator)
    g2 = math.gcd(b.numerator, a.denominator)
    n1, n2 = a.numerator // g1, b.numerator // g2
    d1, d2 = a.denominator // g2, b.denominator // g1
    budget = rules.EVAL_BIT_BUDGET
    if ((n1 and n2 and _bits(n1) + _bits(n2) - 1 > budget)
            or _bits(d1) + _bits(d2) - 1 > budget):
        raise EvalError(_BUDGET_MESSAGE)
    return _checked(Fraction(n1 * n2, d1 * d2))


def _exact_pow(base: Fraction, exponent: Fraction) -> Fraction:
    if exponent.denominator != 1:
        raise EvalError('Exposant non entier : calcul exact impossible.')
    power = exponent.numerator
    if max(_bits(base.numerator), _bits(base.denominator)) * abs(power) > rules.EVAL_BIT_BUDGET:
        raise EvalError(_BUDGET_MESSAGE)
    if base == 0 and power < 0:
        raise EvalError('Division par zéro.')
    return _checked(base ** power)


def _to_fraction(value: object) -> Fraction:
    if isinstance(value, bool):
        raise EvalError('Valeur de variable invalide.')
    if isinstance(value, Fraction):
        return _checked(value)
    if isinstance(value, int):
        return _checked(Fraction(value))
    if isinstance(value, float) and math.isfinite(value):
        return _checked(Fraction(value))
    raise EvalError('Valeur de variable invalide.')


def _eval_exact(node: Node, env: Mapping[str, Number]) -> Fraction:
    kind = node[0]
    if kind == 'num':
        return _checked(node[1])
    if kind == 'var':
        if node[1] not in env:
            raise EvalError(f'Variable sans valeur : {node[1]}.')
        return _to_fraction(env[node[1]])
    if kind == 'neg':
        return -_eval_exact(node[1], env)
    if kind in _BINARY:
        a = _eval_exact(node[1], env)
        b = _eval_exact(node[2], env)
        if kind == 'add':
            return _checked(a + b)
        if kind == 'sub':
            return _checked(a - b)
        if kind == 'mul':
            return _exact_mul(a, b)
        if kind == 'div':
            if b == 0:
                raise EvalError('Division par zéro.')
            return _exact_mul(a, 1 / b)
        return _exact_pow(a, b)
    if kind == 'call':
        if node[1] == 'abs':
            return abs(_eval_exact(node[2], env))
        raise EvalError(f'Calcul exact impossible avec {node[1]}.')
    if kind == 'const':
        raise EvalError('Calcul exact impossible avec une constante.')
    raise EvalError('Arbre invalide.')


def _finite(value: float) -> float:
    if isinstance(value, complex):
        raise EvalError('Résultat complexe : calcul hors du domaine réel.')
    if not math.isfinite(value):
        raise EvalError('Résultat non fini.')
    return value


def _eval_float(node: Node, env: Mapping[str, Number]) -> float:
    kind = node[0]
    if kind == 'num':
        return _finite(float(node[1]))
    if kind == 'var':
        if node[1] not in env:
            raise EvalError(f'Variable sans valeur : {node[1]}.')
        value = env[node[1]]
        if isinstance(value, bool) or not isinstance(value, (int, float, Fraction)):
            raise EvalError('Valeur de variable invalide.')
        return _finite(float(value))
    if kind == 'const':
        return math.pi if node[1] == 'pi' else math.e
    if kind == 'neg':
        return -_eval_float(node[1], env)
    if kind in _BINARY:
        a = _eval_float(node[1], env)
        b = _eval_float(node[2], env)
        if kind == 'add':
            return _finite(a + b)
        if kind == 'sub':
            return _finite(a - b)
        if kind == 'mul':
            return _finite(a * b)
        if kind == 'div':
            if b == 0:
                raise EvalError('Division par zéro.')
            return _finite(a / b)
        if a == 0 and b < 0:
            raise EvalError('Division par zéro.')
        return _finite(a ** b)
    if kind == 'call':
        a = _eval_float(node[2], env)
        func = node[1]
        if func == 'abs':
            return abs(a)
        if func == 'sqrt':
            if a < 0:
                raise EvalError('Racine carrée d\'un nombre négatif.')
            return math.sqrt(a)
        if func == 'ln':
            if a <= 0:
                raise EvalError('Logarithme d\'un nombre négatif ou nul.')
            return math.log(a)
        if func == 'log':
            if a <= 0:
                raise EvalError('Logarithme d\'un nombre négatif ou nul.')
            return math.log(a) / math.log(10.0)           # the same quotient in the browser
        if func == 'exp':
            return _finite(math.exp(a))
        raise EvalError(f'Fonction inconnue : {func}.')
    raise EvalError('Arbre invalide.')


def evaluate(node: tuple, env: Mapping[str, Fraction | float] | None = None, *, exact: bool) -> Fraction | float:
    """Evaluate in Fractions when exact (callers pass is_exact of both sides), else in floats; raise EvalError."""
    values: Mapping[str, Number] = env if env is not None else {}
    try:
        return _eval_exact(node, values) if exact else _eval_float(node, values)
    except EvalError:
        raise
    except OverflowError as exc:
        raise EvalError('Résultat trop grand.') from exc
    except ZeroDivisionError as exc:
        raise EvalError('Division par zéro.') from exc
    except (ArithmeticError, ValueError) as exc:
        raise EvalError('Calcul hors du domaine.') from exc
    except (TypeError, IndexError, RecursionError) as exc:      # malformed or absurdly deep tree
        raise EvalError('Calcul impossible.') from exc


# --- Equivalence ----------------------------------------------------------------------------------------

def seeded_rng(seed: str) -> random.Random:
    """random.Random(int(sha256(seed), 16)), the generator of equivalent() and of seeded orders."""
    return random.Random(int(hashlib.sha256(seed.encode('utf-8')).hexdigest(), 16))


def _same(a: Number, b: Number, exact: bool) -> bool:
    if exact:
        return a == b
    return math.isclose(float(a), float(b), rel_tol=REL_TOL, abs_tol=ABS_TOL)


def _draw(rng: random.Random, exact: bool) -> Number:
    sign = rng.choice((1, -1))
    if exact:
        return Fraction(sign * rng.choice(EXACT_NUMERATORS), rng.choice(EXACT_DENOMINATORS))
    return sign * rng.uniform(*FLOAT_RANGE)


def equivalent(a: tuple, b: tuple, variables: Sequence[str], *, seed: str) -> bool:
    """Compare two expressions at seeded points (rules below)."""
    # Values are drawn for the variables that occur in either tree (declared or not), in sorted
    # order; a declared variable that occurs nowhere changes nothing (`variables` is kept for the
    # signature of §4.1).
    names = sorted(free_variables(a) | free_variables(b))
    exact = is_exact(a) and is_exact(b)
    if not names:
        try:
            return _same(evaluate(a, exact=exact), evaluate(b, exact=exact), exact)
        except EvalError:
            return False
    rng = seeded_rng(seed)
    valid = 0
    for _ in range(rules.EQUIV_MAX_DRAWS):
        env = {name: _draw(rng, exact) for name in names}
        try:
            va = evaluate(a, env, exact=exact)
            vb = evaluate(b, env, exact=exact)
        except EvalError:
            continue
        if not _same(va, vb, exact):
            return False
        valid += 1
        if valid >= rules.EQUIV_POINTS:
            break
    return valid >= rules.EQUIV_MIN_VALID


# --- Forms ------------------------------------------------------------------------------------------------

def _unneg(node: Node) -> Node:
    while node[0] == 'neg':
        node = node[1]
    return node


def _walk(node: Node):
    stack = [node]
    while stack:
        current = stack.pop()
        yield current
        kind = current[0]
        if kind in _BINARY:
            stack.append(current[1])
            stack.append(current[2])
        elif kind == 'neg':
            stack.append(current[1])
        elif kind == 'call':
            stack.append(current[2])


def _product_factors(node: Node) -> list[tuple[Node, int]]:
    """The factors of a product, left to right, with +1 above the fraction bar and -1 below; the signs in
    front of the product are dropped (a sign inside it stays: a 'neg' factor)."""
    def split(current: Node, side: int, leading: bool) -> list[tuple[Node, int]]:
        if leading:
            current = _unneg(current)
        if current[0] == 'mul':
            return split(current[1], side, leading) + split(current[2], side, False)
        if current[0] == 'div':
            return split(current[1], side, leading) + split(current[2], -side, False)
        return [(current, side)]

    return split(node, 1, True)


def _integer_power(node: Node) -> int | None:
    """n of 'x^n' when the exponent is an integer literal, else None."""
    exponent = node[2]
    if not _is_integer_literal(exponent):
        return None
    return -exponent[1][1].numerator if exponent[0] == 'neg' else exponent[1].numerator


def _reduced_term(node: Node) -> tuple[Fraction, tuple[tuple[str, int], ...]] | None:
    """(absolute coefficient, letters with their powers) of a term written with one number at most and each
    letter once ('6x^2', '-x/3', '3ab'); None when it still holds a calculation ('3x*2x', '2^2', '6x/2')."""
    above: list[Fraction] = []
    below: list[Fraction] = []
    powers: dict[str, int] = {}
    for factor, side in _product_factors(node):
        kind = factor[0]
        if kind == 'num':
            (above if side > 0 else below).append(factor[1])
            continue
        power = 1
        if kind == 'var':
            name = factor[1]
        elif kind == 'pow' and factor[1][0] == 'var' and _integer_power(factor) is not None:
            name, power = factor[1][1], _integer_power(factor) or 0
        elif (kind == 'neg' or (kind in ('add', 'sub') and side > 0)
              or (kind == 'pow' and factor[1][0] not in ('const', 'call') and _integer_power(factor) is not None)):
            return None                                   # 3*(-x), (x+1)/2, 2^2, (3x)^2
        else:
            name = to_latex(factor)                       # sqrt(2), pi, 2^(1/2), 1/(x+1): one opaque letter
        if name in powers or power == 0:
            return None
        powers[name] = side * power
    if len(above) > 1 or len(below) > 1:
        return None
    top, bottom = (above or [Fraction(1)])[0], (below or [Fraction(1)])[0]
    if bottom == 0 or (below and top.denominator == bottom.denominator == 1
                       and math.gcd(top.numerator, bottom.numerator) > 1):
        return None                                       # 6x/2
    return top / bottom, tuple(sorted(powers.items()))


def _sum_terms(node: Node) -> list[tuple[Node, int]]:
    """The terms of a sum with their signs, parentheses after a plus sign included."""
    if node[0] == 'add':
        return _sum_terms(node[1]) + _sum_terms(node[2])
    if node[0] == 'sub':
        return _sum_terms(node[1]) + [(term, -sign) for term, sign in _sum_terms(node[2])]
    sign = 1
    while node[0] == 'neg':
        node, sign = node[1], -sign
    if node[0] in ('add', 'sub'):
        return [(term, sign * inner) for term, inner in _sum_terms(node)]
    # '-2x' is read (-2)x: the sign sits on the leftmost factor
    first = node
    while first[0] in ('mul', 'div'):
        first = first[1]
        while first[0] == 'neg':
            first, sign = first[1], -sign
    return [(node, sign)]


def _is_developed(node: Node) -> bool:
    for current in _walk(node):
        if current[0] == 'mul':
            if _unneg(current[1])[0] in ('add', 'sub') or _unneg(current[2])[0] in ('add', 'sub'):
                return False
        elif current[0] == 'pow' and _unneg(current[1])[0] in ('add', 'sub'):
            return False
        elif current[0] == 'neg' and _unneg(current[1])[0] in ('add', 'sub'):
            return False
        elif current[0] == 'sub' and _unneg(current[2])[0] in ('add', 'sub'):
            return False
    return True


def _reduced_terms(node: Node) -> dict[tuple[tuple[str, int], ...], Fraction] | None:
    """Letters -> signed coefficient of a developed and reduced sum; None when it is not one."""
    if not _is_developed(node):
        return None
    terms = _sum_terms(node)
    found: dict[tuple[tuple[str, int], ...], Fraction] = {}
    for term, sign in terms:
        reduced = _reduced_term(term)
        if reduced is None or reduced[1] in found or (reduced[0] == 0 and len(terms) > 1):
            return None
        found[reduced[1]] = sign * reduced[0]
    return found


def _rational_square(value: Fraction) -> bool:
    return value >= 0 and all(math.isqrt(part) ** 2 == part for part in (value.numerator, value.denominator))


def _is_finished_factor(node: Node) -> bool:
    """A factor that a factorisation may stop at: reduced, without a common factor, and, for a polynomial of
    degree 2 in one letter (or a homogeneous one in two letters), without a rational root."""
    if _unneg(node)[0] not in ('add', 'sub'):
        return True
    terms = _reduced_terms(_unneg(node))
    if terms is None:
        return False
    letters = sorted({name for key in terms for name, _power in key})
    if any(all(dict(key).get(name, 0) > 0 for key in terms) for name in letters):
        return False                                      # 3x^2 - 4x: x is common
    values = list(terms.values())
    if all(value.denominator == 1 for value in values) and math.gcd(*(value.numerator for value in values)) > 1:
        return False                                      # 9x - 12: 3 is common
    if not letters or len(letters) > 2:
        return True
    square = [Fraction(0)] * 3                            # coefficients of 1, u and u^2 (v^2, uv and u^2)
    for key, value in terms.items():
        power = dict(key)
        degree = power.get(letters[0], 0)
        if degree not in (0, 1, 2) or (len(letters) == 2 and degree + power.get(letters[1], 0) != 2):
            return True
        square[degree] = value
    return square[2] == 0 or not _rational_square(square[1] ** 2 - 4 * square[2] * square[0])


def is_product(node: tuple) -> bool:
    """True when the last operation is not an addition or a subtraction (§4.1, first test of `factorisee`)."""
    return _unneg(node)[0] in ('mul', 'div', 'pow', 'num', 'var', 'const', 'call')


def _is_factorised(node: Node) -> bool:
    if not is_product(node):
        return False
    stack = [node]
    while stack:
        current = stack.pop()
        if current[0] == 'neg':
            stack.append(current[1])
        elif current[0] in ('mul', 'div'):
            stack.extend(current[1:])
        elif current[0] == 'pow' and _integer_power(current) is not None:
            stack.append(current[1])
        elif not _is_finished_factor(current):
            return False
    return True


def check_form(node: tuple, forme: str) -> bool:
    """Syntactic predicate on the student's tree: libre, developpee, reduite, factorisee, sans_decimale.

    Review additions to the literal rules of §4.1 (both read a hidden product by -1 or by 1/b the
    way §4.1 reads an explicit one): `developpee` also refuses a parenthesised sum under a minus
    sign, '-(x+1)' or 'x^2 - (2x - 1)' (a product of -1 and a sum); `factorisee` also accepts a
    quotient at the root, '(x-1)(x+1)/2', which is the product 1/2 (x-1)(x+1) that §4.1 accepts.

    Second review: a calculation left undone is not the form asked for. `reduite` = developed, every term
    computed ('3x*2x' and '2^2' are not), no like terms left ('x^2 - 2x + 6x - 12' is not). `factorisee` also
    refuses a factor that can still be reduced or factorised: '1*(x^2-64)', '3(3x^2-4x)', 'x(9x-12)',
    '((2x+3)-(x-1))(3x+2)'; higher degrees and three letters or more are not examined."""
    if forme in (None, '', 'libre'):
        return True
    if forme == 'developpee':
        return _is_developed(node)
    if forme == 'reduite':
        return _reduced_terms(node) is not None
    if forme == 'factorisee':
        return _is_factorised(node)
    if forme == 'sans_decimale':
        return not any(current[0] == 'num' and current[2] for current in _walk(node))
    raise ValueError(f'forme inconnue : {forme}')


# --- LaTeX ------------------------------------------------------------------------------------------------

def _group_thousands(digits: str) -> str:
    if len(digits) < 4:
        return digits
    head = len(digits) % 3 or 3
    groups = [digits[:head]] + [digits[k:k + 3] for k in range(head, len(digits), 3)]
    return r'\,'.join(groups)


def _terminating_digits(denominator: int) -> int | None:
    twos = fives = 0
    while denominator % 2 == 0:
        denominator //= 2
        twos += 1
    while denominator % 5 == 0:
        denominator //= 5
        fives += 1
    return max(twos, fives) if denominator == 1 else None


def decimal_parts(value: Fraction) -> tuple[str, str, str] | None:
    """(sign, integer digits, decimal digits) of a terminating Fraction, else None."""
    places = _terminating_digits(value.denominator)
    if places is None:
        return None
    scaled = abs(value.numerator) * (10 ** places // value.denominator)
    text = str(scaled).rjust(places + 1, '0')
    whole, decimals = (text[:-places], text[-places:]) if places else (text, '')
    return ('-' if value < 0 else ''), whole, decimals


def fraction_to_latex(numerator: int, denominator: int) -> str:
    """LaTeX of p/q as typed: '-\\dfrac{3}{4}', or 'p' when q == 1."""
    if denominator == 1:
        return ('-' if numerator < 0 else '') + _group_thousands(str(abs(numerator)))
    sign = '-' if (numerator < 0) != (denominator < 0) else ''
    return f'{sign}\\dfrac{{{abs(numerator)}}}{{{abs(denominator)}}}'


def number_to_latex(value: Fraction | float | int) -> str:
    """French LaTeX of a number: -3, 0{,}5, 1\\,500, \\dfrac{2}{3}, +\\infty (value-set rule of §3.4)."""
    if isinstance(value, bool):
        value = int(value)
    if isinstance(value, float):
        if math.isinf(value):
            return '+\\infty' if value > 0 else '-\\infty'
        if math.isnan(value):
            return '\\text{NaN}'
        text = f'{value:.10g}'
        if 'e' in text:
            mantissa, exponent = text.split('e')
            return f'{mantissa.replace(".", "{,}")} \\times 10^{{{int(exponent)}}}'
        sign = '-' if text.startswith('-') else ''
        whole, _, decimals = text.lstrip('-').partition('.')
        return sign + _group_thousands(whole) + ('{,}' + decimals if decimals else '')
    fraction = Fraction(value)
    parts = decimal_parts(fraction)
    if parts is None:
        return fraction_to_latex(fraction.numerator, fraction.denominator)
    sign, whole, decimals = parts
    return sign + _group_thousands(whole) + ('{,}' + decimals if decimals else '')


def _paren(text: str) -> str:
    return '\\left(' + text + '\\right)'


def _leading_digit(node: Node) -> bool:
    kind = node[0]
    if kind == 'num':
        return True
    if kind in ('mul', 'pow', 'add', 'sub'):
        return _leading_digit(node[1])
    return kind == 'div'


def _num_latex(node: Node) -> str:
    text = number_to_latex(node[1])
    if node[2] and node[1].denominator == 1:
        text += '{,}0'
    return text


def to_latex(node: tuple) -> str:
    """LaTeX of the tree as read, for the 'Lu comme' preview."""
    kind = node[0]
    if kind == 'num':
        return _num_latex(node)
    if kind == 'var':
        return node[1]
    if kind == 'const':
        return '\\pi' if node[1] == 'pi' else '\\mathrm{e}'
    if kind == 'neg':
        inner = to_latex(node[1])
        return '-' + (_paren(inner) if node[1][0] in ('add', 'sub', 'neg') else inner)
    if kind == 'call':
        inner = to_latex(node[2])
        if node[1] == 'sqrt':
            return '\\sqrt{' + inner + '}'
        if node[1] == 'abs':
            return '\\left\\lvert ' + inner + ' \\right\\rvert'
        return '\\' + node[1] + _paren(inner)
    a, b = node[1], node[2]
    if kind == 'add':
        right = to_latex(b)
        return to_latex(a) + ' + ' + (_paren(right) if b[0] == 'neg' else right)
    if kind == 'sub':
        right = to_latex(b)
        return to_latex(a) + ' - ' + (_paren(right) if b[0] in ('add', 'sub', 'neg') else right)
    if kind == 'div':
        return '\\dfrac{' + to_latex(a) + '}{' + to_latex(b) + '}'
    if kind == 'mul':
        left = to_latex(a)
        if a[0] in ('add', 'sub'):
            left = _paren(left)
        right = to_latex(b)
        if b[0] in ('add', 'sub', 'neg'):
            return left + ' ' + _paren(right)
        separator = ' \\times ' if _leading_digit(b) else ' '
        return left + separator + right
    # pow
    base = to_latex(a)
    if a[0] not in ('num', 'var', 'const') and not (a[0] == 'call' and a[1] in ('sqrt', 'abs')):
        base = _paren(base)
    return base + '^{' + to_latex(b) + '}'


# --- Solution sets ---------------------------------------------------------------------------------------

_INF = float('inf')


def _const_value(node: Node) -> Number:
    try:
        return evaluate(node, exact=is_exact(node))
    except EvalError as exc:
        raise ParseError(f'Valeur non définie dans l\'ensemble : {exc.message_fr}') from exc


class _SetParser(_Parser):
    def endpoint(self) -> tuple[Number, str]:
        token = self.peek()
        if self.is_op(token, '+', '-') and self.peek(1).kind == 'kw' and self.peek(1).text == 'inf':
            self.take()
            self.take()
            return (-_INF, '-\\infty') if token.text == '-' else (_INF, '+\\infty')
        if token.kind == 'kw' and token.text == 'inf':
            self.take()
            return _INF, '+\\infty'
        if not (self.starts_atom(token) or self.is_op(token, '+', '-')):
            if token.kind == 'end':
                raise ParseError('Ensemble incomplet.')
            raise ParseError('Une borne ou une valeur est attendue ici.')
        node = self.expr()
        _check_size(node)
        return _const_value(node), to_latex(node)

    def element(self) -> tuple[Number, str]:
        value, tex = self.endpoint()
        if isinstance(value, float) and math.isinf(value):
            raise ParseError('Une valeur infinie ne peut pas être un élément : utilise un intervalle.')
        return value, tex

    def piece(self) -> list[Interval]:
        token = self.take()
        if self.is_op(token, '[', ']'):
            lo, lo_tex = self.endpoint()
            separator = self.take()
            if not self.is_op(separator, ';'):
                raise ParseError('Sépare les deux bornes d\'un intervalle par « ; ».')
            hi, hi_tex = self.endpoint()
            close = self.take()
            if not self.is_op(close, '[', ']'):
                raise ParseError('Ferme l\'intervalle avec [ ou ].')
            lo_closed, hi_closed = token.text == '[', close.text == ']'
            if (lo == -_INF and lo_closed) or (hi == _INF and hi_closed):
                raise ParseError('Une borne infinie est toujours ouverte : écris ]-inf ; 2] ou [2 ; +inf[.')
            if lo == _INF or hi == -_INF or lo > hi or (lo == hi and not (lo_closed and hi_closed)):
                raise ParseError('Intervalle vide ou bornes dans le désordre : écris la plus petite borne '
                                 'à gauche, ou vide.')
            return [Interval(lo, hi, lo_closed, hi_closed, lo_tex, hi_tex)]
        if self.is_op(token, '{'):
            points: list[Interval] = []
            if self.is_op(self.peek(), '}'):
                self.take()
                return points
            while True:
                value, tex = self.element()
                points.append(Interval(value, value, True, True, tex, tex))
                separator = self.take()
                if self.is_op(separator, '}'):
                    return points
                if not self.is_op(separator, ';'):
                    if separator.kind == 'end':
                        raise ParseError('Accolade fermante } manquante.')
                    raise ParseError('Dans un ensemble, sépare les éléments par « ; ».')
        if token.kind == 'kw' and token.text == 'R':
            return [Interval(-_INF, _INF, False, False)]
        if token.kind == 'kw' and token.text == 'vide':
            return []
        raise ParseError('Écris un ensemble : un intervalle comme [7 ; 9], des valeurs entre accolades '
                         'comme {7}, R ou vide.')


def _sort_key(interval: Interval) -> tuple:
    return (interval.lo, not interval.lo_closed)


def _merge(pieces: Sequence[Interval]) -> SolutionSet:
    merged: list[Interval] = []
    for current in sorted(pieces, key=_sort_key):
        if merged:
            last = merged[-1]
            touches = current.lo < last.hi or (current.lo == last.hi and (last.hi_closed or current.lo_closed))
            if touches:
                if current.hi > last.hi:
                    hi, hi_closed, hi_tex = current.hi, current.hi_closed, current.hi_tex
                elif current.hi == last.hi:
                    hi, hi_closed, hi_tex = last.hi, last.hi_closed or current.hi_closed, last.hi_tex
                else:
                    hi, hi_closed, hi_tex = last.hi, last.hi_closed, last.hi_tex
                lo_closed = last.lo_closed or (current.lo == last.lo and current.lo_closed)
                merged[-1] = Interval(last.lo, hi, lo_closed, hi_closed, last.lo_tex, hi_tex)
                continue
        merged.append(current)
    return SolutionSet(tuple(merged))


_SET_PIECE_RE = re.compile(r'\{[^{}]*\}|[\[\]][^\[\]{}]*[\[\]]')      # one {…} or one interval
_SET_GROUPS_RE = re.compile(r'(^|[^0-9.,])([0-9]{1,3}(?: [0-9]{3})+)(?![0-9])')
_SET_COMMA_RE = re.compile(r'([0-9]),([0-9])')


def _french_set_numbers(text: str) -> str:
    """'[1 200 ; 2,5[' -> '[1200 ; 2.5[': thousands groups and decimal commas, only inside a bracket whose
    elements are separated by « ; », where neither can be mistaken for a separator."""
    def piece(match: re.Match[str]) -> str:
        found = match.group()
        if ';' not in found:
            return found
        found = _SET_GROUPS_RE.sub(lambda number: number.group(1) + number.group(2).replace(' ', ''), found)
        return _SET_COMMA_RE.sub(r'\1.\2', found)

    return _SET_PIECE_RE.sub(piece, text)


# 'R \\ {2}', 'R privé de 2': one set without another. 'R*', 'R+', 'R-', 'R*+', 'R*-': the usual names of parts of R.
_WITHOUT_RE = re.compile('\\\\|\u2216|priv\u00e9e? (?:de|du)(?= )|prive (?:de|du)(?= )')
_REAL_PARTS_RE = re.compile(r'(^|[^A-Za-z])R ?(\*\+|\+\*|\*-|-\*|\*|\+|-)(?= *(?:[Uu]|$))')
_REAL_PARTS = {'*': ']-inf ; 0[ U ]0 ; +inf[', '+': '[0 ; +inf[', '-': ']-inf ; 0]', '*+': ']0 ; +inf[', '+*': ']0 ; +inf[',
               '*-': ']-inf ; 0[', '-*': ']-inf ; 0['}
WITHOUT_MESSAGE = 'Écris ce que tu retires une seule fois, entre accolades : R \\ {7 ; 9}.'


def _without(whole: SolutionSet, removed: SolutionSet) -> SolutionSet:
    """The elements of `whole` that are not in `removed`."""
    left = list(whole.intervals)
    for cut in removed.intervals:
        kept: list[Interval] = []
        for piece in left:
            if cut.hi < piece.lo or cut.lo > piece.hi:
                kept.append(piece)
                continue
            if piece.lo < cut.lo or (piece.lo == cut.lo and piece.lo_closed and not cut.lo_closed):
                kept.append(Interval(piece.lo, cut.lo, piece.lo_closed, not cut.lo_closed, piece.lo_tex, cut.lo_tex))
            if cut.hi < piece.hi or (cut.hi == piece.hi and piece.hi_closed and not cut.hi_closed):
                kept.append(Interval(cut.hi, piece.hi, not cut.hi_closed, piece.hi_closed, cut.hi_tex, piece.hi_tex))
        left = kept
    return _merge(left)


def parse_set(raw: str) -> SolutionSet:
    """Read ']-inf ; 2] U {5}', '{-2 ; 5}', '[1,5 ; 3[', 'vide', 'R', 'R \\ {2}', 'R*', or 'x = 3' as {3}."""
    if isinstance(raw, str) and len(raw.strip()) <= rules.MAX_ANSWER_CHARS:
        parts = _WITHOUT_RE.split(raw)
        if len(parts) > 2 or (len(parts) == 2 and not all(part.strip() for part in parts)):
            raise ParseError(WITHOUT_MESSAGE)
        if len(parts) == 2:
            removed = parts[1].strip()
            bare = removed[0] in '+-\u2212\u20130123456789'                      # 'R privé de 2'
            return _without(parse_set(parts[0]), parse_set('{' + removed + '}' if bare else removed))
    if isinstance(raw, str) and _INEQUALITY_RE.search(raw):
        raise ParseError(INEQUALITY_MESSAGE)
    if isinstance(raw, str) and _SET_WORDS_RE.search(raw):
        raise ParseError(SET_WORDS_MESSAGE)
    text = _french_set_numbers(_REAL_PARTS_RE.sub(lambda name: name.group(1) + _REAL_PARTS[name.group(2)], normalize(raw)))
    if ',' in text:
        raise ParseError(SET_COMMA_MESSAGE)
    if not text:
        raise ParseError('Réponse vide.')
    parser = _SetParser(_tokenize(text, set_mode=True), (), set_mode=True)
    first, second = parser.peek(), parser.peek(1)
    if first.kind == 'name' and len(first.text) == 1 and parser.is_op(second, '='):
        following = parser.peek(2)
        parser.take()
        parser.take()
        if not (parser.is_op(following, '[', ']', '{') or following.kind == 'kw'):
            value, tex = parser.element()          # 'x = 3' is read as {3}
            if parser.peek().kind != 'end':
                raise ParseError('Après « x = », donne une seule valeur ; pour plusieurs, écris {a ; b}.')
            return SolutionSet((Interval(value, value, True, True, tex, tex),))
    pieces = parser.piece()
    while True:
        token = parser.take()
        if token.kind == 'end':
            break
        if token.kind == 'kw' and token.text == 'U':
            pieces.extend(parser.piece())
            continue
        raise ParseError('Pour réunir deux morceaux, écris U entre eux : ]-inf ; 7] U {9}.')
    return _merge(pieces)


_LABELS_RE = re.compile('(?:[ \u00a0\u202f\u2009;,.&+/-]|[eE][tT])*[0-9]{1,2}(?:(?:[ \u00a0\u202f\u2009;,.&+/-]|[eE][tT])+[0-9]{1,2})*'
                        '(?:[ \u00a0\u202f\u2009;,.&+/-]|[eE][tT])*')


def parse_labels(raw: str, most: int = 99) -> SolutionSet:
    """The numbers of the lines chosen (forme = 'numeros'): '1 ; 4', '1, 4', '1 et 4', '1 4' and '{1 ; 4}' are one
    answer. `most` is the largest number a line can have: '14' typed for '1 ; 4' is unreadable, not wrong."""
    if not isinstance(raw, str):
        raise ParseError('Réponse illisible : du texte est attendu.')
    text = raw.strip()
    if len(text) > rules.MAX_ANSWER_CHARS:
        raise ParseError(f'Réponse trop longue : {rules.MAX_ANSWER_CHARS} caractères au plus.')
    if text.startswith('{') and text.endswith('}'):
        text = text[1:-1]
    if not _LABELS_RE.fullmatch(text):
        raise ParseError(LABELS_MESSAGE)
    labels = sorted({int(label) for label in re.findall('[0-9]+', text)})
    if labels[-1] > most:
        raise ParseError(LABELS_GLUED_MESSAGE)
    return SolutionSet(tuple(Interval(Fraction(label), Fraction(label), True, True) for label in labels))


def labels_to_latex(s: SolutionSet) -> str:
    return ' ; '.join(str(interval.lo) for interval in s.intervals)


def set_contains(s: SolutionSet, x: Fraction | float) -> bool:
    """Membership test, used by verif."""
    if isinstance(x, float) and math.isnan(x):
        return False
    for interval in s.intervals:
        above = x > interval.lo or (x == interval.lo and interval.lo_closed)
        below = x < interval.hi or (x == interval.hi and interval.hi_closed)
        if above and below:
            return True
    return False


def _same_endpoint(a: Number, b: Number) -> bool:
    if isinstance(a, Fraction) and isinstance(b, Fraction):
        return a == b
    a_inf = isinstance(a, float) and math.isinf(a)
    b_inf = isinstance(b, float) and math.isinf(b)
    if a_inf or b_inf:
        return a == b
    return math.isclose(float(a), float(b), rel_tol=REL_TOL, abs_tol=ABS_TOL)


def sets_equal(a: SolutionSet, b: SolutionSet) -> bool:
    """Equal sets: same intervals and brackets; float endpoints compared with isclose."""
    if len(a.intervals) != len(b.intervals):
        return False
    for left, right in zip(a.intervals, b.intervals):
        if left.lo_closed != right.lo_closed or left.hi_closed != right.hi_closed:
            return False
        if not (_same_endpoint(left.lo, right.lo) and _same_endpoint(left.hi, right.hi)):
            return False
    return True


def set_counts(s: SolutionSet) -> tuple[int, int]:
    """(number of isolated elements, number of intervals) of a solution set."""
    points = sum(1 for interval in s.intervals if interval.lo == interval.hi)
    return points, len(s.intervals) - points


def _endpoint_latex(value: Number, tex: str | None) -> str:
    if isinstance(value, float) and math.isinf(value):
        return '+\\infty' if value > 0 else '-\\infty'
    return tex if tex is not None else number_to_latex(value)


def set_to_latex(s: SolutionSet) -> str:
    """LaTeX of a solution set with French brackets (\\left and \\right give '] -2' its delimiter spacing)."""
    if not s.intervals:
        return '\\varnothing'
    if len(s.intervals) == 1 and s.intervals[0].lo == -_INF and s.intervals[0].hi == _INF:
        return '\\mathbb{R}'
    chunks: list[str] = []
    points: list[str] = []
    for interval in s.intervals:
        if interval.lo == interval.hi:
            points.append(_endpoint_latex(interval.lo, interval.lo_tex))
            continue
        if points:
            chunks.append('\\{' + ' ; '.join(points) + '\\}')
            points = []
        chunks.append(('\\left[' if interval.lo_closed else '\\left]') + _endpoint_latex(interval.lo, interval.lo_tex)
                      + ' ; ' + _endpoint_latex(interval.hi, interval.hi_tex)
                      + ('\\right]' if interval.hi_closed else '\\right['))
    if points:
        chunks.append('\\{' + ' ; '.join(points) + '\\}')
    return ' \\cup '.join(chunks)
