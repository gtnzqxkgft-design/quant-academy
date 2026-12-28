from __future__ import annotations

# Grading of Quant Academy (SPEC §4.2, §4.3, §4.4): one grader per question type, the item status
# rule, the "Lu comme" preview, the public view of an item, the human-readable key, and the key
# checks that the linter runs (E030 to E033, procedure of §11.2). Pure functions, standard library
# only; nothing here ever executes student input.
#
# Conventions fixed here (documented in the WP-B report):
# - `window` of grade_part/grade is the inclusive (start, end) of the lab runs that count; the
#   caller includes the grace (assessment: (started_at, deadline + rules.DEADLINE_GRACE_S));
#   None means every run counts (the caller has already filtered the runs of the open cycle).
# - A raw answer None is 'ne_sait_pas' wherever it comes from; a part missing from `answers` is
#   'vide'. A code part without any run in the window is 'vide', with failing runs 'incorrect'.
# - An `ouverte` part is always 'en_attente' (the answer may be "rédigé sur papier").
# - A content defect (key that does not parse, unknown forme) never raises: the part is
#   'invalide' with a message that names the content, so that the student loses nothing.
# - A program written in the app (code without lab, V2.md §4.1) is run by academy/lab/epreuve.py, never here:
#   its `verdict` is given to grade_part, and without one the part is 'en_attente', never wrong.
# - GradeResult.points is the sum of the counted parts' points (an exercise leaves its `ouverte`
#   parts out, like its status).

import itertools
import math
import re
import unicodedata
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, replace
from datetime import datetime
from fractions import Fraction
from typing import Literal

from academy.engine import mathobjects as mo
from academy.engine import mathparse as mp
from academy.engine import rules
from academy.engine.model import Answers, Choice, Fact, Item, Part, Programme, RawAnswer, Trap, normalize_raw

Status = Literal['correct', 'incorrect', 'invalide', 'vide', 'en_attente', 'ne_sait_pas']
STATUSES: tuple[str, ...] = ('correct', 'incorrect', 'invalide', 'vide', 'en_attente', 'ne_sait_pas')
OBJECT_TYPES: tuple[str, ...] = ('vecteur', 'matrice', 'droite')               # several expressions: mathobjects.py
MATH_TYPES: tuple[str, ...] = ('nombre', 'fraction', 'expression', 'ensemble', *OBJECT_TYPES)
TOLERANCE_TYPES: tuple[str, ...] = ('nombre', 'expression', 'vecteur', 'matrice')
VERIF_REQUIRED_TYPES: frozenset[str] = frozenset(MATH_TYPES)     # §11.2: verif required for these keys
CHOICE_TYPES: tuple[str, ...] = ('qcm', 'qcm_multi')
ORDER_TYPE = 'ordre'               # elements to put in order: part.choix, written in the right order

# Built-in error tags of §4.2 (families 'unite' and 'forme' of erreurs.toml).
TAG_PERCENT = 'unite:pourcentage_decimal'
TAG_FRACTION_REDUCIBLE = 'forme:fraction_non_simplifiee'
TAG_PERCENT_SIGN = 'unite:signe_pourcentage_oublie'
TAG_NOT_PROBABILITY = 'notion:probabilite_hors_bornes'
TAG_LOG = 'notion:ln_ou_log'
TAG_EXACT = 'forme:valeur_exacte_attendue'
TAG_ROUNDING = 'calcul:arrondi_trop_large'
TAG_VECTOR_SIZE = 'forme:nombre_de_coordonnees'
TAG_ZERO_VECTOR = 'notion:vecteur_nul'
TAG_MATRIX_SIZE = 'forme:taille_matrice'
TAG_NOT_A_LINE = 'forme:equation_de_droite'
TAG_LINE_FORM = 'forme:equation_reduite_attendue'
APPROXIMATE = 0.01                 # relative gap under which a decimal is a rounded value of the key

NOT_A_TRY_MESSAGE = 'Réponds à toutes les parties avant de valider.'
DECIMAL_COMMA_MESSAGE = 'Python écrit les décimales avec un point.'
CONTENT_DEFECT_MESSAGE = 'Clé de la question illisible : contenu à corriger, cette partie n\'est pas notée.'

# Nudges of the built-in errors: a question back, never the key, no praise (§5.6, §11.4).
_FEEDBACK = {
    TAG_PERCENT: 'La réponse est attendue en % : relis l\'unité demandée.',
    TAG_FRACTION_REDUCIBLE: 'Ta fraction peut-elle encore être simplifiée ?',
    TAG_PERCENT_SIGN: 'Un pourcentage s\'écrit avec son signe % : sans lui, ton nombre est cent fois plus grand. Comment '
                      'l\'écrire entre 0 et 1 ?',
    TAG_NOT_PROBABILITY: 'Une probabilité est toujours comprise entre 0 et 1 : à quelle étape ton calcul en sort-il ?',
    TAG_LOG: 'ln est le logarithme népérien, log le logarithme décimal : lequel demande la question ?',
    TAG_EXACT: 'C\'est une valeur approchée : comment écrire la valeur exacte, sans arrondir ?',
    TAG_ROUNDING: 'Tu es proche, mais ton arrondi n\'est pas assez précis : relis la précision demandée.',
    'forme:developpee_attendue': 'La forme demandée est développée : reste-t-il un produit à développer ?',
    'forme:reduite_attendue': 'Ton expression est égale à la réponse, mais elle n\'est pas réduite : reste-t-il un '
                              'produit à calculer, ou des termes semblables à regrouper ?',
    'forme:factorisee_attendue': 'La forme demandée est factorisée : peux-tu écrire ton résultat comme un produit ?',
    'forme:factorisation_incomplete': 'Ton produit est égal à l\'expression, mais il n\'est pas terminé : quel facteur '
                                      'peux-tu encore réduire ou factoriser ?',
    'forme:sans_decimale_attendue': 'La forme demandée n\'utilise pas de nombre décimal : comment l\'écrire avec des fractions ?',
    TAG_VECTOR_SIZE: 'Compte tes coordonnées : combien en faut-il ici ?',
    TAG_ZERO_VECTOR: 'Le vecteur nul n\'a pas de direction : lequel, non nul, convient ?',
    TAG_MATRIX_SIZE: 'Relis la taille de ta matrice : combien de lignes et combien de colonnes faut-il ici ?',
    TAG_NOT_A_LINE: 'Ton équation n\'est pas celle d\'une droite : quelles puissances de x et de y peut-elle contenir ?',
    TAG_LINE_FORM: 'C\'est bien la droite demandée, mais son équation n\'est pas réduite : peux-tu isoler une lettre d\'un seul '
                   'côté et regrouper le reste ?',
}
# The form asked for, in words, after the key (key_text).
_FORM_LABELS = {
    'developpee': 'forme développée',
    'reduite': 'forme développée et réduite',
    'factorisee': 'forme factorisée',
    'sans_decimale': 'sans nombre décimal',
}
FORMES_EXPRESSION = ('libre', *_FORM_LABELS)
LIMITE = 'limite'                                                # the form of an `expression`: a number, + or - infinity, none
COLINEAIRE = 'colineaire'                                        # the form of a `vecteur`: any vector of this direction
REDUITE = 'reduite'                                              # the form of a `droite`: y = mx + p, or x = k
_OBJECT_FORMS = {'vecteur': (COLINEAIRE,), 'matrice': (), 'droite': (REDUITE,)}
_OBJECT_LABELS = {COLINEAIRE: 'ou tout autre vecteur non nul de même direction', REDUITE: 'équation réduite'}
NUMEROS = 'numeros'                                              # the form of an `ensemble` made of line numbers
CODE = 'code'                                                    # the form of an `ordre` made of lines of code
SORTIE = 'sortie'                                                # the form of a `texte`: what the program shown prints
PROBABILITE = 'probabilite'                                      # the form of a `nombre` read as a probability


@dataclass(frozen=True)
class LabRun:
    event_id: str
    lab_id: str
    passed: int
    total: int
    ts: datetime
    source_sha256: str


@dataclass(frozen=True)
class PartResult:
    part_id: str
    status: Status
    awarded: float
    points: float
    auto: bool                         # False for 'ouverte'
    error_tag: str | None = None
    feedback: str | None = None        # a nudge; never contains the key
    lu_comme: str | None = None        # LaTeX of the answer as parsed


@dataclass(frozen=True)
class GradeResult:
    item_id: str
    status: Status                     # worst-of rule below
    awarded: float
    points: float
    parts: tuple[PartResult, ...]


@dataclass(frozen=True)
class Preview:
    latex: str
    note: str                          # '2 éléments', '1 intervalle', '' otherwise


@dataclass(frozen=True)
class VerifOutcome:
    """Result of the verif procedure of §11.2 for one part (rule E033)."""
    ok: bool
    computed: str = ''                 # the value computed by verif, for the E033 message
    message: str = ''                  # French, '' when ok


class _ContentDefect(Exception):
    """The content of a part (key, tolerance, forme) cannot be read."""


# --- Small helpers -----------------------------------------------------------------------------------

def part_seed(item_id: str, part_id: str) -> str:
    """Seed of `equivalent` for one part: the item id plus the part id (§4.3)."""
    return item_id + part_id


def fold(text: str) -> str:
    """Folding of `texte` answers (§4.2): casefold, œ→oe, æ→ae, NFKD, keep letters and digits only."""
    folded = text.casefold().replace(chr(0x0153), 'oe').replace(chr(0x00E6), 'ae')   # oe, ae ligatures
    folded = unicodedata.normalize('NFKD', folded)
    return ''.join(char for char in folded if char.isalnum())


def _strict_form(text: str) -> str:
    return unicodedata.normalize('NFC', text.strip())


_OUTPUT_SIGNS = str.maketrans({'\u2018': "'", '\u2019': "'", '\u201c': '"', '\u201d': '"', '\u00ab': '"', '\u00bb': '"',
                               '\u00a0': ' ', '\u202f': ' ', '\u2212': '-', '\u2013': '-', '\t': ' '})


def output_form(text: str) -> str:
    """The form under which a predicted output and the real one are compared (V2.md §4.1): the spaces around
    , [ ] ( ) { } and the kind of quotes do not count; capitals, lines and 3 against 3.0 do."""
    text = unicodedata.normalize('NFC', text).translate(_OUTPUT_SIGNS)
    lines = text.replace('\r\n', '\n').replace('\r', '\n').replace('"', "'").split('\n')
    lines = [re.sub(r' ?([,\[\](){}]) ?', r'\1', re.sub(r' +', ' ', line)).strip(' ') for line in lines]
    return '\n'.join(lines).strip('\n')


def choice_order(n: int, seed: str) -> tuple[int, ...]:
    """Deterministic permutation of n QCM options (§5.2: seed = attempt_id | item_id)."""
    order = list(range(max(0, n)))
    mp.seeded_rng(seed).shuffle(order)
    return tuple(order)


def start_order(n: int, seed: str) -> tuple[int, ...]:
    """The order in which the n elements of an `ordre` part are first shown: choice_order, turned by one place when it
    is the right order. The start is never right (n >= 2), and the same seed always gives the same start."""
    order = choice_order(n, seed)
    return order if order != tuple(range(len(order))) else order[1:] + order[:1]


def display_order(part: Part, seed: str) -> tuple[int, ...]:
    """The order in which the options (qcm, qcm_multi) or the elements (ordre) of a part are shown; () for the others."""
    if part.type in CHOICE_TYPES:
        return choice_order(len(part.choix), seed)
    return start_order(len(part.choix), seed) if part.type == ORDER_TYPE else ()


def _is_empty(raw: RawAnswer) -> bool:
    return (isinstance(raw, str) and not raw.strip()) or (isinstance(raw, tuple) and not raw)


def _content(reader: Callable[[], object]) -> object:
    try:
        return reader()
    except mp.ParseError as exc:
        raise _ContentDefect(exc.message_fr) from exc
    except ValueError as exc:
        raise _ContentDefect(str(exc)) from exc


def _tolerance(part: Part) -> Fraction:
    value = _content(lambda: mp.parse_number(part.tolerance or '0'))
    assert isinstance(value, Fraction)
    return abs(value)


def _unit_latex(unite: str | None) -> str:
    return '\\,\\%' if unite == '%' else ''


def _number_latex(value: Fraction, unite: str | None) -> str:
    return mp.number_to_latex(value) + _unit_latex(unite)


def _plain_number(value: Fraction | float) -> str:
    """Plain decimal text of a value for linter messages: '9/4', '0.975', '1.41421356237'."""
    if isinstance(value, Fraction):
        if value.denominator == 1:
            return str(value.numerator)
        parts = mp.decimal_parts(value)
        if parts is not None:
            sign, whole, decimals = parts
            return f'{sign}{whole}.{decimals}'
        return f'{value.numerator}/{value.denominator} (≈ {float(value):.12g})'
    return f'{value:.12g}'


# --- Graders -----------------------------------------------------------------------------------------

def _result(part: Part, status: Status, *, error_tag: str | None = None, feedback: str | None = None,
            lu_comme: str | None = None) -> PartResult:
    points = float(part.points)
    awarded = points if status == 'correct' else 0.0
    return PartResult(part.id, status, awarded, points, part.type != 'ouverte', error_tag, feedback, lu_comme)


def _wrong(part: Part, lu_comme: str | None, tag: str | None, feedback: str | None) -> PartResult:
    return _result(part, 'incorrect', error_tag=tag, feedback=feedback, lu_comme=lu_comme)


def _trap_result(part: Part, lu_comme: str | None, matches: Callable[[object], bool],
                 reader: Callable[[str], object]) -> PartResult:
    for trap in part.pieges:
        try:
            value = reader(trap.reponse)
        except (mp.ParseError, ValueError):
            continue                 # a broken trap is a content defect (E032), never the student's
        if matches(value):
            return _wrong(part, lu_comme, trap.erreur, trap.retour)
    return _wrong(part, lu_comme, None, None)


def _grade_qcm(part: Part, raw: RawAnswer) -> PartResult:
    if not isinstance(raw, tuple):
        return _result(part, 'invalide', feedback='Choisis une option dans la liste.')
    chosen = set(raw)
    if any(index >= len(part.choix) for index in chosen):
        return _result(part, 'invalide', feedback='Option inconnue : choisis dans la liste.')
    if part.type == 'qcm':
        if len(chosen) != 1:
            return _result(part, 'invalide', feedback='Choisis une seule réponse.')
        choice = part.choix[chosen.pop()]
        if choice.correct:
            return _result(part, 'correct')
        return _wrong(part, None, choice.erreur, choice.retour)
    expected = {index for index, choice in enumerate(part.choix) if choice.correct}
    if chosen == expected:
        return _result(part, 'correct')
    return _wrong(part, None, None, None)


_ORDER_TRAP_RE = re.compile(r'([1-9]) avant ([1-9])')


def _order_trap(part: Part, text: str) -> tuple[int, int]:
    """'3 avant 1' (ranks in the right order, from 1): the student puts element 3 before element 1."""
    found = _ORDER_TRAP_RE.fullmatch(text.strip())
    if found is None:
        raise mp.ParseError('écris deux rangs du bon ordre, par exemple « 3 avant 1 »')
    first, second = int(found[1]), int(found[2])
    if max(first, second) > len(part.choix):
        raise mp.ParseError(f'le rang {max(first, second)} n\'existe pas : la question a {len(part.choix)} éléments')
    if first <= second:
        raise mp.ParseError(f'« {text.strip()} » n\'est pas une erreur : le premier rang est le plus grand des deux')
    return first - 1, second - 1


def right_orders(part: Part) -> tuple[tuple[int, ...], ...]:
    """The right orders of an « ordre » part: the authored one, then those of `acceptees` ('1,0,2,3': indexes of the
    elements), for lines of code that can be swapped. Raise ParseError for one that cannot be read."""
    written = tuple(range(len(part.choix)))
    found = [written]
    for text in part.acceptees:
        order = tuple(int(index) for index in text.split(',')) if re.fullmatch('[0-9](?:,[0-9])*', text) else ()
        if tuple(sorted(order)) != written:
            raise mp.ParseError(f'ordre « {text} » illisible : écris les numéros des {len(written)} lignes, à partir de 0, '
                                f'séparés par des virgules, par exemple « {",".join(map(str, written))} »')
        found.append(order)
    return tuple(found)


def _order_trap_hit(pair: tuple[int, int], order: Sequence[int]) -> bool:
    return order.index(pair[0]) < order.index(pair[1])


def _grade_ordre(part: Part, raw: RawAnswer) -> PartResult:
    expected = tuple(range(len(part.choix)))
    if not isinstance(raw, tuple) or tuple(sorted(raw)) != expected:
        return _result(part, 'invalide', feedback='Réponse illisible : chaque élément a une place, une seule.')
    right = _content(lambda: right_orders(part))
    if raw in right:                                                                   # type: ignore[operator]
        return _result(part, 'correct')
    trapped = _trap_result(part, None, lambda pair: _order_trap_hit(pair, raw),        # type: ignore[arg-type]
                           lambda text: _order_trap(part, text))
    if trapped.error_tag is not None:
        return trapped
    placed = max(sum(1 for mine, element in zip(raw, order) if mine == element)
                 for order in right)                                                   # type: ignore[attr-defined]
    if placed == 0:
        note = 'Aucun élément n\'est encore à sa place.'
    elif placed == 1:
        note = f'Un seul élément sur {len(expected)} est à sa place.'
    else:
        note = f'{placed} éléments sur {len(expected)} sont à leur place.'
    return _wrong(part, None, None, note)


def _read_nombre(part: Part, raw: str) -> tuple[Fraction, str]:
    """(value, LaTeX as read) of a number typed for this part; a probability is read in its three writings."""
    if part.forme == PROBABILITE:
        return mp.parse_probability(raw)
    value = mp.parse_number(raw, unite=part.unite)
    return value, _number_latex(value, part.unite)


def _grade_nombre(part: Part, raw: str) -> PartResult:
    if part.forme not in (None, '', PROBABILITE):
        raise _ContentDefect(f'forme inconnue pour un nombre : {part.forme}')
    key = _content(lambda: _read_nombre(part, part.reponse or '')[0])
    tolerance = _tolerance(part)
    value, lu_comme = _read_nombre(part, raw)
    if abs(value - key) <= tolerance:
        return _result(part, 'correct', lu_comme=lu_comme)
    if part.unite == '%' and abs(100 * value - key) <= tolerance:
        return _wrong(part, lu_comme, TAG_PERCENT, _FEEDBACK[TAG_PERCENT])
    trapped = _trap_result(part, lu_comme, lambda trap: abs(value - trap) <= tolerance,
                           lambda text: _read_nombre(part, text)[0])
    if trapped.error_tag is None:
        trapped = _near_trap(part, value, lu_comme)
    if trapped.error_tag is None and part.forme == PROBABILITE:
        if abs(value - 100 * key) <= 100 * tolerance:
            return _wrong(part, lu_comme, TAG_PERCENT_SIGN, _FEEDBACK[TAG_PERCENT_SIGN])
        if not 0 <= value <= 1:
            return _wrong(part, lu_comme, TAG_NOT_PROBABILITY, _FEEDBACK[TAG_NOT_PROBABILITY])
    return trapped


def _near_trap(part: Part, value: Fraction, lu_comme: str | None) -> PartResult:
    """The first piege whose own `tolerance` holds the answer: 0,3, 0,33 and 0,333 are the same error. Read after
    the exact pieges, so that a wide one never hides a precise one."""
    for trap in part.pieges:
        if trap.tolerance is None:
            continue
        try:
            reach = abs(mp.parse_number(trap.tolerance))
            found = abs(value - _read_nombre(part, trap.reponse)[0]) <= reach
        except (mp.ParseError, ValueError):
            continue                 # a content defect (E032), as above
        if found:
            return _wrong(part, lu_comme, trap.erreur, trap.retour)
    return _wrong(part, lu_comme, None, None)


def _grade_fraction(part: Part, raw: str) -> PartResult:
    key_p, key_q = _content(lambda: mp.parse_fraction(part.reponse or ''))
    if part.forme not in (None, '', 'irreductible', 'libre'):
        raise _ContentDefect(f'forme inconnue pour une fraction : {part.forme}')
    p, q = mp.parse_fraction(raw)
    value = Fraction(p, q)
    lu_comme = mp.fraction_to_latex(p, q)
    if value == Fraction(key_p, key_q):
        if part.forme == 'libre' or math.gcd(p, q) == 1:
            return _result(part, 'correct', lu_comme=lu_comme)
        return _wrong(part, lu_comme, TAG_FRACTION_REDUCIBLE, _FEEDBACK[TAG_FRACTION_REDUCIBLE])
    return _trap_result(part, lu_comme, lambda trap: trap == value,
                        lambda text: Fraction(*mp.parse_fraction(text)))


def _form_tag(node: tuple, forme: str) -> str:
    """The form error of an answer equal to the key: the first step still missing."""
    if forme == 'reduite' and not mp.check_form(node, 'developpee'):
        return 'forme:developpee_attendue'
    if forme == 'factorisee' and mp.is_product(node):
        return 'forme:factorisation_incomplete'
    return f'forme:{forme}_attendue'


def _same_value(a: tuple, b: tuple, reach: Fraction) -> bool:
    """Two expressions without a letter whose values differ by `reach` at most ('ln(2)/ln(1,05)' and '14,2')."""
    if not reach or mp.free_variables(a) or mp.free_variables(b):
        return False
    try:
        return abs(mp.evaluate(a, exact=False) - mp.evaluate(b, exact=False)) <= float(reach)
    except mp.EvalError:
        return False


def _other_log(node: tuple) -> tuple:
    """The same tree with ln and log exchanged."""
    swapped = {'ln': 'log', 'log': 'ln'}
    if node[0] == 'call':
        return ('call', swapped.get(node[1], node[1]), _other_log(node[2]))
    if node[0] in ('num', 'var', 'const'):
        return node
    return (node[0], *(_other_log(child) for child in node[1:]))


def _is_rounded(node: tuple, key: tuple) -> bool:
    """A decimal typed where the key is not one: 0,69 for ln(2)."""
    number = node[1] if node[0] == 'neg' else node
    if number[0] != 'num' or not number[2] or mp.is_exact(key) or mp.free_variables(key):
        return False
    try:
        exact = mp.evaluate(key, exact=False)
        return abs(mp.evaluate(node, exact=False) - exact) <= APPROXIMATE * abs(exact)
    except mp.EvalError:
        return False


def _grade_expression(part: Part, raw: str, seed: str) -> PartResult:
    variables = tuple(part.variables)
    key = _content(lambda: mp.parse_expression(part.reponse or '', variables))
    forme = part.forme or 'libre'
    if forme not in FORMES_EXPRESSION:
        raise _ContentDefect(f'forme inconnue pour une expression : {forme}')
    tolerance = _tolerance(part)
    node = mp.parse_expression(raw, variables)
    lu_comme = mp.to_latex(node)

    def same(other: tuple) -> bool:
        return mp.equivalent(node, other, variables, seed=seed) or _same_value(node, other, tolerance)

    if same(key):
        if mp.check_form(node, forme):
            return _result(part, 'correct', lu_comme=lu_comme)
        tag = _form_tag(node, forme)
        return _wrong(part, lu_comme, tag, _FEEDBACK.get(tag))
    trapped = _trap_result(part, lu_comme, same, lambda text: mp.parse_expression(text, variables))
    if trapped.error_tag is not None:
        return trapped
    tag = _usual_error(node, key, variables, tolerance, seed)
    return trapped if tag is None else _wrong(part, lu_comme, tag, _FEEDBACK[tag])


def _usual_error(node: tuple, key: tuple, variables: tuple[str, ...], tolerance: Fraction, seed: str) -> str | None:
    """The tag of a rounded value of the key, or of ln typed for log; None otherwise."""
    if _is_rounded(node, key):
        return TAG_ROUNDING if tolerance else TAG_EXACT      # a tolerance: the question asks for a rounded value
    other = _other_log(node)
    if other != node and mp.equivalent(other, key, variables, seed=seed):
        return TAG_LOG
    return None


# A vector, a matrix, a line, a limit (mathobjects.py): read, compared with the key, then with the pieges.

def _is_object(part: Part) -> bool:
    return part.type in OBJECT_TYPES or (part.type == 'expression' and part.forme == LIMITE)


def _object_variables(part: Part) -> tuple[str, ...]:
    """The letters an answer may use; the equation of a line has at least x and y."""
    variables = tuple(part.variables)
    return mo.LINE_VARIABLES if part.type == 'droite' and len(variables) < 2 else variables


def _read_object(part: Part, raw: str) -> tuple[object, str]:
    """(value, LaTeX as read) of a vector, a matrix, the equation of a line or a limit."""
    variables = _object_variables(part)
    if part.type == 'vecteur':
        vector = mo.parse_vector(raw, variables)
        return vector, mo.vector_to_latex(vector)
    if part.type == 'matrice':
        matrix = mo.parse_matrix(raw, variables)
        return matrix, mo.matrix_to_latex(matrix)
    if part.type == 'droite':
        line = mo.parse_line(raw, variables)
        return line, mo.line_to_latex(line)
    limit = mo.parse_limit(raw, variables)
    return limit, mo.limit_to_latex(limit)


def _same_cells(part: Part, a: Sequence[tuple], b: Sequence[tuple], seed: str) -> bool:
    variables, tolerance = _object_variables(part), _tolerance(part)
    return len(a) == len(b) and all(mp.equivalent(x, y, variables, seed=seed) or _same_value(x, y, tolerance)
                                    for x, y in zip(a, b))


def _cells(value: object) -> tuple[tuple, ...]:
    """The expressions of a matrix, row after row."""
    return tuple(cell for row in value for cell in row)                                 # type: ignore[attr-defined]


def _same_object(part: Part, a: object, b: object, seed: str) -> bool:
    if part.type == 'vecteur':
        if part.forme == COLINEAIRE:
            return mo.collinear(a, b, _object_variables(part), seed)                    # type: ignore[arg-type]
        return _same_cells(part, a, b, seed)                                            # type: ignore[arg-type]
    if part.type == 'matrice':
        return len(a) == len(b) and _same_cells(part, _cells(a), _cells(b), seed)       # type: ignore[arg-type]
    if part.type == 'droite':
        return mo.lines_equal(a, b)                                                     # type: ignore[arg-type]
    if isinstance(a, str) or isinstance(b, str):
        return a == b                                                                   # an infinity, no limit
    return _same_cells(part, (a,), (b,), seed)                                          # type: ignore[arg-type]


def _object_error(part: Part, value: object, key: object, seed: str) -> str | None:
    """The tag of an error that the reading alone shows: a size, a power of x, a rounded value."""
    variables, tolerance = _object_variables(part), _tolerance(part)
    if part.type == 'droite':
        return TAG_NOT_A_LINE if value.coefficients is None else None                   # type: ignore[attr-defined]
    if part.type == 'expression':
        if isinstance(value, str) or isinstance(key, str):
            return None
        return _usual_error(value, key, variables, tolerance, seed)                     # type: ignore[arg-type]
    if part.type == 'vecteur':
        if len(value) != len(key):                                                      # type: ignore[arg-type]
            return TAG_VECTOR_SIZE
        if part.forme == COLINEAIRE:
            return TAG_ZERO_VECTOR if mo.is_zero_vector(value, variables, seed) else None  # type: ignore[arg-type]
        typed, expected = value, key
    else:
        if (len(value), len(value[0])) != (len(key), len(key[0])):                      # type: ignore[arg-type, index]
            return TAG_MATRIX_SIZE
        typed, expected = _cells(value), _cells(key)
    rounded = False
    for x, y in zip(typed, expected):                                                   # type: ignore[call-overload]
        if not _same_cells(part, (x,), (y,), seed):
            if not _is_rounded(x, y):
                return None
            rounded = True
    return (TAG_ROUNDING if tolerance else TAG_EXACT) if rounded else None


def _grade_object(part: Part, raw: str, seed: str) -> PartResult:
    if part.type != 'expression' and part.forme not in (None, '', *_OBJECT_FORMS[part.type]):
        raise _ContentDefect(f'forme inconnue pour le type {part.type} : {part.forme}')
    key = _content(lambda: _read_object(part, part.reponse or ''))[0]                   # type: ignore[index]
    _tolerance(part)                                                                    # an unreadable one is a content defect
    value, lu_comme = _read_object(part, raw)
    if _same_object(part, value, key, seed):
        if part.type == 'droite' and part.forme == REDUITE and not mo.is_reduced_line(value):  # type: ignore[arg-type]
            return _wrong(part, lu_comme, TAG_LINE_FORM, _FEEDBACK[TAG_LINE_FORM])
        return _result(part, 'correct', lu_comme=lu_comme)
    trapped = _trap_result(part, lu_comme, lambda trap: _same_object(part, value, trap, seed),
                           lambda text: _read_object(part, text)[0])
    if trapped.error_tag is not None:
        return trapped
    tag = _object_error(part, value, key, seed)
    return trapped if tag is None else _wrong(part, lu_comme, tag, _FEEDBACK[tag])


def _read_ensemble(part: Part, raw: str) -> tuple[mp.SolutionSet, str]:
    """(set, LaTeX as read) of an answer: a solution set, or the numbers of the lines chosen (forme = 'numeros')."""
    if part.forme != NUMEROS:
        solution = mp.parse_set(raw)
        return solution, mp.set_to_latex(solution)
    most = 9
    try:
        mp.parse_labels(part.reponse or '', most)
    except mp.ParseError:
        most = 99
    labels = mp.parse_labels(raw, most)
    return labels, mp.labels_to_latex(labels)


def _grade_ensemble(part: Part, raw: str) -> PartResult:
    if part.forme not in (None, '', NUMEROS):
        raise _ContentDefect(f'forme inconnue pour un ensemble : {part.forme}')
    key = _content(lambda: _read_ensemble(part, part.reponse or ''))[0]
    solution, lu_comme = _read_ensemble(part, raw)
    if mp.sets_equal(solution, key):
        return _result(part, 'correct', lu_comme=lu_comme)
    return _trap_result(part, lu_comme, lambda trap: mp.sets_equal(solution, trap), lambda text: _read_ensemble(part, text)[0])


def _texte_form(part: Part, text: str) -> str:
    """What two answers of a `texte` part have in common when they are the same answer."""
    if part.forme == SORTIE:
        return output_form(text)
    return _strict_form(text) if part.strict else fold(text)


def _texte_matches(part: Part, answer: str, candidate: str) -> bool:
    return _texte_form(part, answer) == _texte_form(part, candidate)


def _grade_texte(part: Part, raw: str) -> PartResult:
    if not part.acceptees:
        raise _ContentDefect('aucune réponse acceptée')
    if len(raw.strip()) > rules.MAX_ANSWER_CHARS:
        return _result(part, 'invalide', feedback=f'Réponse trop longue : {rules.MAX_ANSWER_CHARS} caractères au plus.')
    if any(_texte_matches(part, raw, accepted) for accepted in part.acceptees):
        return _result(part, 'correct')
    for trap in part.pieges:
        if _texte_matches(part, raw, trap.reponse):
            return _wrong(part, None, trap.erreur, trap.retour)
    if part.forme == SORTIE:
        typed = re.sub(r'(?<=[0-9]),(?=[0-9])', '.', raw)
        if any(_texte_matches(part, typed, accepted) for accepted in part.acceptees):
            return _result(part, 'invalide', feedback=DECIMAL_COMMA_MESSAGE)
    return _wrong(part, None, None, None)


def _in_window(ts: datetime, window: tuple[datetime, datetime] | None) -> bool:
    if window is None:
        return True
    try:
        return window[0] <= ts <= window[1]
    except Exception:     # naive vs aware datetimes: the run cannot be placed, so it does not count
        return False


def _grade_code(part: Part, lab_runs: Sequence[LabRun], window: tuple[datetime, datetime] | None) -> PartResult:
    runs = []
    for run in lab_runs:
        try:
            if run.lab_id == part.lab and _in_window(run.ts, window):
                runs.append((int(run.passed), int(run.total)))
        except Exception:     # a malformed run record counts for nothing
            continue
    if any(total > 0 and passed == total for passed, total in runs):
        return _result(part, 'correct')
    if not runs:
        return _result(part, 'vide', feedback='Aucune exécution de ce lab n\'est enregistrée.')
    passed, total = max(runs, key=lambda run: (run[0] / run[1]) if run[1] else 0.0)
    return _wrong(part, None, None, f'Meilleure exécution : {passed}/{total} tests réussis.')


def _grade_programme(part: Part, verdict: Mapping[str, object] | None) -> PartResult:
    """A program from the verdict of academy/lab/epreuve.py (V2.md §4.1): only « juste » and « faux » count as a try.
    The feedback is the question of the typical mistake recognised, else that of the first failed test."""
    programme = part.programme
    assert programme is not None
    if verdict is None:
        return _result(part, 'en_attente')
    state = verdict.get('etat')
    if state == 'juste':
        return _result(part, 'correct')
    if state != 'faux':
        rule = verdict.get('regle') if state == 'consigne' else None
        return _result(part, 'invalide', feedback=programme.interdit[rule].message if isinstance(rule, int) else None)
    trap, test = verdict.get('piege'), verdict.get('rate')
    if isinstance(trap, int):
        return _wrong(part, None, programme.pieges[trap].erreur, programme.pieges[trap].retour)
    return _wrong(part, None, None, programme.tests[test].message if isinstance(test, int) else None)


def grade_part(part: Part, raw: RawAnswer | None, *, seed: str, lab_runs: Sequence[LabRun] = (),
               window: tuple[datetime, datetime] | None = None,
               verdict: Mapping[str, object] | None = None) -> PartResult:
    """Grade one atomic part with the rules of §4.2; never raises on student input. `verdict`: what epreuve.verifier
    said of a program written in the app; without it such a part waits ('en_attente')."""
    if part.type == 'ouverte':
        return _result(part, 'en_attente')
    if part.type == 'code' and part.programme is not None:
        try:
            return _grade_programme(part, verdict)
        except Exception:     # a verdict that does not match the question: nothing is held against the student
            return _result(part, 'invalide', feedback=CONTENT_DEFECT_MESSAGE)
    if part.type == 'code':
        return _grade_code(part, lab_runs, window)
    try:
        answer = normalize_raw(raw)
    except ValueError:
        return _result(part, 'invalide', feedback='Réponse illisible.')
    if answer is None:
        return _result(part, 'ne_sait_pas')
    if _is_empty(answer):
        return _result(part, 'vide')
    try:
        if part.type in CHOICE_TYPES:
            return _grade_qcm(part, answer)
        if part.type == ORDER_TYPE:
            return _grade_ordre(part, answer)
        if not isinstance(answer, str):
            return _result(part, 'invalide', feedback='Réponse illisible : du texte est attendu.')
        if part.type == 'nombre':
            return _grade_nombre(part, answer)
        if part.type == 'fraction':
            return _grade_fraction(part, answer)
        if _is_object(part):
            return _grade_object(part, answer, seed)
        if part.type == 'expression':
            return _grade_expression(part, answer, seed)
        if part.type == 'ensemble':
            return _grade_ensemble(part, answer)
        if part.type == 'texte':
            return _grade_texte(part, answer)
        return _result(part, 'invalide', feedback=CONTENT_DEFECT_MESSAGE)
    except mp.ParseError as exc:
        return _result(part, 'invalide', feedback=exc.message_fr)
    except _ContentDefect:
        return _result(part, 'invalide', feedback=CONTENT_DEFECT_MESSAGE)
    except Exception:     # last resort: student input must never raise (§4.3)
        return _result(part, 'invalide', feedback='Réponse illisible.')


def combine_status(results: Sequence[PartResult], *, exercise: bool = False) -> Status:
    """Item status from its parts (§4.3); an exercise leaves its `ouverte` parts out."""
    considered = [result for result in results if result.auto or not exercise]
    if any(result.status == 'invalide' for result in considered):
        return 'invalide'
    if any(result.status == 'en_attente' for result in considered):
        return 'en_attente'
    auto = [result for result in considered if result.auto]
    if not auto:
        return 'vide'
    if all(result.status == 'correct' for result in auto):
        return 'correct'
    if all(result.status == 'vide' for result in auto):
        return 'vide'
    if all(result.status in ('ne_sait_pas', 'vide') for result in auto):
        return 'ne_sait_pas'
    return 'incorrect'


def grade(item: Item, answers: Answers, *, lab_runs: Sequence[LabRun] = (),
          window: tuple[datetime, datetime] | None = None,
          verdict: Mapping[str, object] | None = None) -> GradeResult:
    """Grade every part of an item; answers are keyed by part id ('' for an atomic item). `verdict` is the one of
    the program of a `code` item written in the app."""
    given: Mapping[str, RawAnswer | None] = answers if isinstance(answers, Mapping) else {}
    results = tuple(
        grade_part(part, given.get(part.id, ''), seed=part_seed(item.id, part.id),
                   lab_runs=lab_runs, window=window, verdict=verdict)
        for part in item.parts)
    exercise = item.usage == 'exercice'
    counted = [result for result in results if result.auto or not exercise]
    return GradeResult(item.id, combine_status(results, exercise=exercise),
                       sum(result.awarded for result in counted),
                       sum(result.points for result in counted), results)


# --- Exercise submissions (§5.6) ------------------------------------------------------------------------

def incomplete_parts(item: Item, result: GradeResult) -> tuple[str, ...]:
    """Ids of the typed auto-graded parts that are 'vide' or 'invalide' (code and ouverte left out).

    Used by the exercise rule (§5.6: such a submission is not a try) and by the confirmation panel
    of a paper (§5.3: empty and unreadable parts listed)."""
    typed = {part.id for part in item.parts if part.type not in ('code', 'ouverte')}
    return tuple(part.part_id for part in result.parts
                 if part.part_id in typed and part.status in ('vide', 'invalide'))


def _canonical_answer(raw: RawAnswer | None, part: Part) -> object:
    if isinstance(raw, str):
        return raw.strip()
    if part.type == ORDER_TYPE and isinstance(raw, (list, tuple)):
        return tuple(raw)                 # the order is the answer
    if isinstance(raw, (list, tuple)):
        return tuple(sorted(set(raw))) if all(isinstance(x, int) for x in raw) else tuple(raw)
    return raw


def same_answers(item: Item, a: Answers, b: Answers) -> bool:
    """True when two submissions of an item are identical (answers compared after trimming)."""
    for part in item.parts:
        if part.type == 'ouverte' or (part.type == 'code' and part.programme is None):
            continue
        if _canonical_answer(a.get(part.id, ''), part) != _canonical_answer(b.get(part.id, ''), part):
            return False
    return True


def is_try(item: Item, result: GradeResult, answers: Answers, previous: Answers | None = None) -> bool:
    """§5.6: a submission is a try when every auto-graded typed part is non-empty and readable and
    it differs from the previous try of the cycle. A lab gets its tries from lab_run events; a program written in
    the app is a try when it runs and was found right or wrong."""
    if item.type == 'code' and (item.parts[0].programme is None or result.status not in ('correct', 'incorrect')):
        return False
    if incomplete_parts(item, result):
        return False
    return previous is None or not same_answers(item, answers, previous)


# --- Preview, public view, key text ----------------------------------------------------------------------

def _set_note(solution: mp.SolutionSet) -> str:
    points, intervals = mp.set_counts(solution)
    words = []
    if points:
        words.append(f'{points} élément' + ('s' if points > 1 else ''))
    if intervals:
        words.append(f'{intervals} intervalle' + ('s' if intervals > 1 else ''))
    return ', '.join(words) if words else 'ensemble vide'


def preview(part: Part, raw: str) -> Preview:
    """Return the 'Lu comme' LaTeX of a typed answer and its note, or raise ParseError."""
    if not isinstance(raw, str) or not raw.strip():
        return Preview('', '')
    if part.type == 'nombre':
        return Preview(_read_nombre(part, raw)[1], '')
    if part.type == 'fraction':
        return Preview(mp.fraction_to_latex(*mp.parse_fraction(raw)), '')
    if _is_object(part):
        return Preview(_read_object(part, raw)[1], '')
    if part.type == 'expression':
        return Preview(mp.to_latex(mp.parse_expression(raw, tuple(part.variables))), '')
    if part.type == 'ensemble':
        solution, latex = _read_ensemble(part, raw)
        return Preview(latex, '' if part.forme == NUMEROS else _set_note(solution))
    return Preview('', '')


def _public_program(programme: Programme | None) -> Programme | None:
    if programme is None:
        return None
    return replace(programme, corrige='', pieges=(), tests=tuple(test for test in programme.tests if not test.cache))


def public_view(item: Item) -> Item:
    """Copy of an item without reponse, acceptees, pieges, verif, solution, indices, criteres,
    and with choix stripped of correct/erreur/retour (what the UI may render before a correction). A program
    keeps its start, its rules and its visible tests."""
    parts = tuple(
        replace(part, reponse=None, acceptees=(), pieges=(), verif=None, solution='', criteres=(),
                programme=_public_program(part.programme),
                choix=tuple(Choice(texte=choice.texte) for choice in part.choix))
        for part in item.parts)
    return replace(item, parts=parts, solution='', indices=())


def _value_note(part: Part) -> str:
    """' (environ $14{,}2067$, à $0{,}05$ près)' for an expression that accepts a rounded value."""
    tolerance = abs(mp.parse_number(part.tolerance or '0'))
    if not tolerance:
        return ''
    try:
        value = mp.evaluate(mp.parse_expression(part.reponse or '', tuple(part.variables)), exact=False)
    except mp.EvalError:
        return ''
    return f' (environ ${mp.short_decimal(Fraction(value))[0]}$, à ${mp.number_to_latex(tolerance)}$ près)'


def _object_key_text(part: Part) -> str:
    value, latex = _read_object(part, part.reponse or '')
    text = f'${latex}$'
    if part.forme in _OBJECT_LABELS:
        text += f' ({_OBJECT_LABELS[part.forme]})'
    if part.type == 'expression':
        return text if isinstance(value, str) else text + _value_note(part)
    tolerance = abs(mp.parse_number(part.tolerance or '0')) if part.type in TOLERANCE_TYPES else Fraction(0)
    return text + (f' (chaque nombre à ${mp.number_to_latex(tolerance)}$ près)' if tolerance else '')


def key_text(part: Part) -> str:
    """Human-readable key of a part, frozen in attempt_submitted, shown only when the correction is released (§5.3)."""
    try:
        if part.type in CHOICE_TYPES:
            texts = [choice.texte for choice in part.choix if choice.correct]
            return ' ; '.join(texts) if texts else '(aucune option correcte)'
        if part.type == ORDER_TYPE:
            return ' ; '.join(f'{rank}. {choice.texte}' for rank, choice in enumerate(part.choix, 1))
        if part.type == 'nombre':
            text = f'${_read_nombre(part, part.reponse or "")[1]}$'
            if part.unite and part.unite != '%':
                text += f' {part.unite}'
            tolerance = abs(mp.parse_number(part.tolerance or '0'))
            if tolerance:
                text += f' (à ${mp.number_to_latex(tolerance)}$ près)'
            return text
        if part.type == 'fraction':
            return f'${mp.fraction_to_latex(*mp.parse_fraction(part.reponse or ""))}$'
        if _is_object(part):
            return _object_key_text(part)
        if part.type == 'expression':
            text = f'${mp.to_latex(mp.parse_expression(part.reponse or "", tuple(part.variables)))}$'
            if part.forme and part.forme != 'libre':
                text += f' ({_FORM_LABELS.get(part.forme, part.forme)})'
            return text + _value_note(part)
        if part.type == 'ensemble':
            return f'${_read_ensemble(part, part.reponse or "")[1]}$'
        if part.type == 'texte':
            return ' ou '.join(part.acceptees)
        if part.type == 'code' and part.programme is not None:
            return f'```python\n{part.programme.corrige}```'
        if part.type == 'code':
            return f'Lab {part.lab} : tous les tests réussis.'
        if part.type == 'ouverte':
            return '\n'.join(f'- {critere.texte}' for critere in part.criteres)
    except mp.ParseError:
        pass
    return part.reponse or ''


# --- Key checks for the linter (E030, E031, E032, E033) ----------------------------------------------------

def parse_key(part: Part) -> object:
    """E030: read the key of a part with the parser of its type; raise ParseError (French message).

    Returns the parsed key: Fraction (nombre), (p, q) (fraction), AST (expression), SolutionSet
    (ensemble), the value of mathobjects.py (vecteur, matrice, droite, a limit), the accepted strings (texte),
    the correct option indexes (qcm, qcm_multi), the element indexes in the right order (ordre), None (code, ouverte)."""
    if part.type in CHOICE_TYPES:
        return tuple(index for index, choice in enumerate(part.choix) if choice.correct)
    if part.type == ORDER_TYPE:
        if len(part.choix) < 2:
            raise mp.ParseError('il faut au moins deux éléments à ranger (elements)')
        right_orders(part)
        return tuple(range(len(part.choix)))
    if part.type in ('code', 'ouverte'):
        return None
    if part.type == 'texte':
        if not part.acceptees:
            raise mp.ParseError('aucune réponse acceptée (acceptees est vide)')
        for accepted in part.acceptees:
            if not _texte_form(part, accepted):
                raise mp.ParseError(f'réponse acceptée vide après normalisation : « {accepted} »')
        return tuple(part.acceptees)
    if part.reponse is None or not part.reponse.strip():
        raise mp.ParseError('clé manquante (reponse)')
    if part.type in TOLERANCE_TYPES and mp.parse_number(part.tolerance or '0') < 0:
        raise mp.ParseError(f'tolérance négative « {part.tolerance} » : une tolérance est un écart absolu, '
                            'positif ou nul')
    if part.type == 'nombre':
        value = _read_nombre(part, part.reponse)[0]
        if part.forme == PROBABILITE:
            if part.unite:
                raise mp.ParseError('forme probabilite : une probabilité n\'a pas d\'unité, retire « unite »')
            if not 0 <= value <= 1:
                raise mp.ParseError(f'forme probabilite : « {part.reponse} » n\'est pas entre 0 et 1')
        return value
    if part.type == 'fraction':
        return mp.parse_fraction(part.reponse)
    if _is_object(part):
        return _parse_object_key(part)
    if part.type == 'expression':
        key = mp.parse_expression(part.reponse, tuple(part.variables))
        if mp.parse_number(part.tolerance or '0') and mp.free_variables(key):
            raise mp.ParseError('« tolerance » ne sert que pour une expression sans lettre, dont la valeur est un nombre')
        return key
    if part.type == 'ensemble':
        return _read_ensemble(part, part.reponse)[0]
    raise mp.ParseError(f'type de question inconnu : {part.type}')


def _parse_object_key(part: Part) -> object:
    """The key of a vector, a matrix, a line or a limit; ParseError where the student could not tell what is asked."""
    text = part.reponse or ''
    if part.type in ('vecteur', 'matrice') and any(',' in row and ';' not in row for row in text.split('|')):
        raise mp.ParseError('sépare les nombres de la clé par « ; » : la virgule seule est aussi celle des décimaux')
    value = _read_object(part, text)[0]
    tolerance = mp.parse_number(part.tolerance or '0') if part.type in TOLERANCE_TYPES else Fraction(0)
    if part.type == 'droite':
        if value.coefficients is None:                                                  # type: ignore[attr-defined]
            raise mp.ParseError(f'« {text} » n\'est pas l\'équation d\'une droite')
        if part.forme == REDUITE and not mo.is_reduced_line(value):                     # type: ignore[arg-type]
            raise mp.ParseError(f'forme reduite : écris la clé « {text} » comme y = mx + p, ou x = k')
        return value
    if part.type == 'expression':
        cells: tuple = () if isinstance(value, str) else (value,)
        if tolerance and not cells:
            raise mp.ParseError('« tolerance » ne sert pas pour une limite infinie ou absente')
    elif part.type == 'vecteur':
        cells = value                                                                   # type: ignore[assignment]
        if part.forme == COLINEAIRE:
            if tolerance:
                raise mp.ParseError('forme colineaire : retire « tolerance », la direction se compare exactement')
            if mo.is_zero_vector(cells, _object_variables(part), ''):
                raise mp.ParseError('forme colineaire : le vecteur nul n\'a pas de direction')
    else:
        cells = _cells(value)
    if tolerance and any(mp.free_variables(cell) for cell in cells):
        raise mp.ParseError('« tolerance » ne sert que pour des expressions sans lettre, dont la valeur est un nombre')
    return value


def key_answer(part: Part) -> RawAnswer | None:
    """The key of a part typed as a student answer (E031); None for code and ouverte."""
    if part.type in CHOICE_TYPES:
        return tuple(index for index, choice in enumerate(part.choix) if choice.correct)
    if part.type == ORDER_TYPE:
        return tuple(range(len(part.choix)))
    if part.type == 'texte':
        return part.acceptees[0] if part.acceptees else None
    if part.type in MATH_TYPES:
        return part.reponse
    return None


def check_key(part: Part, *, seed: str = '') -> list[str]:
    """E030 and E031 for one part: French problems, [] when the key parses and gets full credit."""
    try:
        parse_key(part)
    except mp.ParseError as exc:
        return [f'clé illisible : {exc.message_fr}']
    if part.type in ('code', 'ouverte'):
        return []
    problems: list[str] = []
    if part.type == 'qcm' and len(parse_key(part)) != 1:     # type: ignore[arg-type]
        problems.append('un QCM a exactement une option correcte')
    answers = list(part.acceptees) if part.type == 'texte' else [key_answer(part)]
    for answer in answers:
        result = grade_part(part, answer, seed=seed)
        if result.status != 'correct' or result.awarded != result.points:
            reason = result.error_tag or result.feedback or result.status
            shown = answer if isinstance(answer, str) else list(answer or ())
            problems.append(f'la clé « {shown} » tapée comme réponse n\'obtient pas tous les points ({reason})')
    return problems


def _trap_value(part: Part, text: str) -> object:
    if part.type == 'nombre':
        return _read_nombre(part, text)[0]
    if part.type == 'fraction':
        return Fraction(*mp.parse_fraction(text))
    if _is_object(part):
        return _read_object(part, text)[0]
    if part.type == 'expression':
        return mp.parse_expression(text, tuple(part.variables))
    if part.type == 'ensemble':
        return _read_ensemble(part, text)[0]
    if part.type == 'texte':
        value = _texte_form(part, text)
        if not value:
            raise mp.ParseError('piège vide après normalisation')
        return value
    if part.type == ORDER_TYPE:
        return _order_trap(part, text)
    raise mp.ParseError(f'pas de piège pour le type {part.type}')


def _same_trap(part: Part, a: object, b: object, seed: str) -> bool:
    if _is_object(part):
        return _same_object(part, a, b, seed)
    if part.type == 'expression':
        return mp.equivalent(a, b, tuple(part.variables), seed=seed)    # type: ignore[arg-type]
    if part.type == 'ensemble':
        return mp.sets_equal(a, b)                                      # type: ignore[arg-type]
    return a == b


def _trap_tolerance_problems(part: Part, trap: Trap, value: object) -> list[str]:
    if trap.tolerance is None:
        return []
    name = f'piège « {trap.reponse} »'
    if part.type != 'nombre':
        return [f'{name} : « tolerance » n\'existe que pour le type nombre']
    try:
        reach = mp.parse_number(trap.tolerance)
        key = _read_nombre(part, part.reponse or '')[0]
    except mp.ParseError as exc:
        return [f'{name} : tolérance « {trap.tolerance} » illisible : {exc.message_fr}']
    if reach <= _tolerance(part):
        return [f'{name} : tolérance {trap.tolerance} sans effet (celle de la question est {part.tolerance or "0"})']
    if abs(value - key) <= reach + _tolerance(part):                    # type: ignore[operator]
        return [f'{name} : sa tolérance {trap.tolerance} atteint la bonne réponse']
    return []


def _readable_orders(part: Part) -> tuple[tuple[int, ...], ...]:
    try:
        return right_orders(part)
    except mp.ParseError:                 # E030 says so
        return ()


def _order_trap_hidden(part: Part, value: object, earlier: Sequence[tuple[str, object]]) -> bool:
    """True when every order that falls in this trap falls in one written before it."""
    return not any(_order_trap_hit(value, order)                                       # type: ignore[arg-type]
                   and not any(_order_trap_hit(pair, order) for _, pair in earlier)    # type: ignore[arg-type]
                   for order in itertools.permutations(range(len(part.choix))))


def check_traps(part: Part, *, seed: str = '') -> list[str]:
    """E032 for one part: a piege that does not parse, is graded correct, duplicates another piege,
    or is never recognised because another rule matches it first; a `tolerance` of a piege that is of no use or
    that reaches the key."""
    problems: list[str] = []
    values: list[tuple[str, object]] = []
    for trap in part.pieges:
        try:
            value = _trap_value(part, trap.reponse)
        except mp.ParseError as exc:
            problems.append(f'piège « {trap.reponse} » illisible : {exc.message_fr}')
            continue
        duplicate = next((earlier for earlier, earlier_value in values
                          if _same_trap(part, value, earlier_value, seed)), None)
        values.append((trap.reponse, value))
        if duplicate is not None:
            problems.append(f'piège « {trap.reponse} » en double de « {duplicate} »')
            continue
        problems += _trap_tolerance_problems(part, trap, value)
        if part.type == ORDER_TYPE:
            if len(part.choix) <= rules.ORDER_MAX_ELEMENTS and _order_trap_hidden(part, value, values[:-1]):
                problems.append(f'piège « {trap.reponse} » jamais reconnu : les pièges écrits avant lui passent toujours '
                                'en premier')
            elif part.acceptees and any(_order_trap_hit(value, order) for order in _readable_orders(part)):  # type: ignore[arg-type]
                problems.append(f'piège « {trap.reponse} » : un ordre juste place déjà ces deux lignes ainsi, ce n\'est '
                                'pas une erreur')
            continue
        result = grade_part(part, trap.reponse, seed=seed)
        if result.status == 'correct':
            problems.append(f'piège « {trap.reponse} » noté correct')
        elif result.status == 'incorrect' and result.error_tag != trap.erreur:
            problems.append(f'piège « {trap.reponse} » jamais reconnu : la réponse est classée '
                            f'{result.error_tag or "sans étiquette"}')
    return problems


# --- verif (E033, procedure of §11.2) ----------------------------------------------------------------------

_GRID: tuple[Fraction, ...] = tuple(Fraction(k, 2) for k in range(-100, 101))   # -50, -49.5, …, 50
_RELATION_OPS = ('=', '!=', '<', '<=', '>', '>=')


def _holds(lhs: tuple, op: str, rhs: tuple, var: str, x: Fraction | float) -> bool | None:
    """Truth of `lhs op rhs` at x; None where a side is undefined."""
    exact = isinstance(x, Fraction) and mp.is_exact(lhs) and mp.is_exact(rhs)
    try:
        left = mp.evaluate(lhs, {var: x}, exact=exact)
        right = mp.evaluate(rhs, {var: x}, exact=exact)
    except mp.EvalError:
        return None
    if exact:
        equal, less = left == right, left < right
    else:
        left, right = float(left), float(right)
        equal = math.isclose(left, right, rel_tol=mp.REL_TOL, abs_tol=mp.ABS_TOL)
        less = left < right and not equal
    greater = not equal and not less
    return {'=': equal, '!=': not equal, '<': less, '<=': less or equal,
            '>': greater, '>=': greater or equal}[op]


def _difference(lhs: tuple, rhs: tuple, var: str, x: Fraction) -> float | None:
    try:
        return float(mp.evaluate(lhs, {var: x}, exact=False)) - float(mp.evaluate(rhs, {var: x}, exact=False))
    except mp.EvalError:
        return None


def _fail(computed: str, message: str) -> VerifOutcome:
    return VerifOutcome(False, computed, message)


def _numeric_key(part: Part) -> tuple[Fraction, Fraction]:
    """(key value, tolerance) of a nombre or fraction part."""
    if part.type == 'nombre':
        return _read_nombre(part, part.reponse or '')[0], abs(mp.parse_number(part.tolerance or '0'))
    return Fraction(*mp.parse_fraction(part.reponse or '')), Fraction(0)


def _shown_points(points: Sequence[Fraction | float]) -> str:
    shown = ' ; '.join(_plain_number(point) for point in points[:6])
    return shown + (' ; …' if len(points) > 6 else '') if points else 'aucune'


def _verif_calcul(part: Part, verif_value: str, seed: str) -> VerifOutcome:
    if _is_object(part):                                 # written like the key, each number as a calculation
        value, latex = _read_object(part, verif_value)
        if _same_object(part, value, _read_object(part, part.reponse or '')[0], seed):
            return VerifOutcome(True, latex)
        return _fail(latex, f'verif calcul ({verif_value}) ne donne pas la clé {part.reponse}.')
    if part.type == 'expression':
        variables = tuple(part.variables)
        computed = mp.parse_expression(verif_value, variables)
        key = mp.parse_expression(part.reponse or '', variables)
        if mp.equivalent(computed, key, variables, seed=seed):
            return VerifOutcome(True, mp.to_latex(computed))
        return _fail(mp.to_latex(computed), f'verif calcul ({verif_value}) n\'est pas équivalent à la clé '
                                            f'{part.reponse}.')
    if part.type == 'ensemble' and any(sign in verif_value for sign in '{}[]\\'):       # the same set, written another way
        found, latex = _read_ensemble(part, verif_value)
        if mp.sets_equal(_read_ensemble(part, part.reponse or '')[0], found):
            return VerifOutcome(True, latex)
        return _fail(latex, f'verif calcul ({verif_value}) ne donne pas la clé {part.reponse}.')
    node = mp.parse_expression(verif_value)
    exact = mp.is_exact(node)
    try:
        value = mp.evaluate(node, exact=exact)
    except mp.EvalError as exc:
        return _fail('', f'verif calcul ne s\'évalue pas : {exc.message_fr}')
    computed = _plain_number(value)
    if part.type == 'fraction' and isinstance(value, Fraction):
        computed = f'{value.numerator}/{value.denominator}' if value.denominator != 1 else str(value.numerator)
    if part.type in ('nombre', 'fraction'):
        key, tolerance = _numeric_key(part)
        if isinstance(value, Fraction):
            ok = abs(value - key) <= tolerance
        else:
            ok = (abs(value - float(key)) <= float(tolerance)
                  or math.isclose(value, float(key), rel_tol=mp.REL_TOL, abs_tol=mp.ABS_TOL))
        if ok:
            return VerifOutcome(True, computed)
        precision = f' à {_plain_number(tolerance)} près' if tolerance else ''
        return _fail(computed, f'verif calcul donne {computed} ; la clé vaut {part.reponse}{precision}.')
    if part.type == 'ensemble':
        key_set = mp.parse_set(part.reponse or '')
        point = mp.SolutionSet((mp.Interval(value, value, True, True),))
        if mp.sets_equal(key_set, point):
            return VerifOutcome(True, computed)
        return _fail(computed, f'verif calcul donne {computed} ; la clé est {part.reponse}.')
    return _fail(computed, f'verif calcul ne s\'applique pas au type {part.type} : utilise manuel.')


def _verif_equation(part: Part, verif_value: str, var: str) -> VerifOutcome:
    lhs, op, rhs = mp.parse_relation(verif_value, (var,))
    if op != '=':
        return _fail('', f'verif equation attend une égalité « g = d », pas « {op} ».')
    grid_solutions = [x for x in _GRID if _holds(lhs, op, rhs, var, x)]
    computed = 'solutions sur la grille : ' + _shown_points(grid_solutions)
    problems: list[str] = []
    if part.type in ('nombre', 'fraction'):
        key, tolerance = _numeric_key(part)
        satisfied = _holds(lhs, op, rhs, var, key)
        if not satisfied and tolerance:
            low = _difference(lhs, rhs, var, key - tolerance)
            high = _difference(lhs, rhs, var, key + tolerance)
            satisfied = low is not None and high is not None and low * high <= 0
        if not satisfied:
            problems.append(f'la clé {part.reponse} ne vérifie pas l\'équation')
        extra = [x for x in grid_solutions if abs(x - key) > tolerance]
    elif part.type == 'ensemble':
        key_set = mp.parse_set(part.reponse or '')
        for interval in key_set.intervals:
            if interval.lo == interval.hi and not _holds(lhs, op, rhs, var, interval.lo):
                problems.append(f'l\'élément {_plain_number(interval.lo)} de la clé ne vérifie pas l\'équation')
        for x in _GRID:
            if mp.set_contains(key_set, x) and _holds(lhs, op, rhs, var, x) is False:
                problems.append(f'{_plain_number(x)} est dans la clé mais ne vérifie pas l\'équation')
                break
        extra = [x for x in grid_solutions if not mp.set_contains(key_set, x)]
    else:
        return _fail('', f'verif equation ne s\'applique pas au type {part.type}.')
    if extra:
        problems.append('solutions hors de la clé : ' + _shown_points(extra))
    if problems:
        return _fail(computed, 'verif equation : ' + ' ; '.join(problems) + '.')
    return VerifOutcome(True, computed)


def _verif_inequation(part: Part, verif_value: str, var: str) -> VerifOutcome:
    lhs, op, rhs = mp.parse_relation(verif_value, (var,))
    if op == '=':
        return _fail('', 'verif inequation attend <, <=, >, >= ou !=, pas « = » (utilise equation).')
    if part.type != 'ensemble':
        return _fail('', f'verif inequation ne s\'applique pas au type {part.type}.')
    key_set = mp.parse_set(part.reponse or '')
    endpoints = sorted({value for interval in key_set.intervals for value in (interval.lo, interval.hi)
                        if not (isinstance(value, float) and math.isinf(value))})
    midpoints = [(a + b) / 2 for a, b in zip(endpoints, endpoints[1:])]
    mismatches: list[str] = []
    for x in list(_GRID) + list(endpoints) + midpoints:
        holds = _holds(lhs, op, rhs, var, x)
        if holds is None or holds == mp.set_contains(key_set, x):
            continue
        where = 'vraie hors de la clé' if holds else 'fausse dans la clé'
        mismatches.append(f'x = {_plain_number(x)} : relation {where}')
        if len(mismatches) >= 3:
            break
    if mismatches:
        return _fail('; '.join(mismatches), 'verif inequation : ' + ' ; '.join(mismatches) + '.')
    return VerifOutcome(True, 'clé confirmée sur la grille')


def _verif_fait(part: Part, fact_id: str, facts: Mapping[str, Fact] | None) -> VerifOutcome:
    fact = (facts or {}).get(fact_id)
    if fact is None:
        return _fail('', f'verif fait : fait inconnu « {fact_id} ».')
    if part.type not in ('nombre', 'fraction'):
        return _fail('', f'verif fait ne s\'applique pas au type {part.type}.')
    key, tolerance = _numeric_key(part)
    allowed = max(float(tolerance), float(fact.tolerance))
    computed = f'{fact.valeur:.12g}'
    if abs(float(key) - float(fact.valeur)) <= allowed + 1e-12:
        return VerifOutcome(True, computed)
    return _fail(computed, f'verif fait : {fact_id} vaut {computed} ; la clé vaut {part.reponse} '
                           f'(tolérance {allowed:.12g}).')


def verif_required(part: Part) -> bool:
    """§11.2: a verif is required for every key read by the maths parsers (MATH_TYPES)."""
    return part.type in VERIF_REQUIRED_TYPES


def check_verif(part: Part, *, facts: Mapping[str, Fact] | None = None, seed: str = '') -> VerifOutcome:
    """E033 for one part (lesson points are exempt; the caller decides): run the verif procedure of
    §11.2 against the key; the outcome carries the computed value for the message."""
    verif = part.verif
    if verif is None:
        if verif_required(part):
            return _fail('', 'verif manquante : calcul, equation, inequation, fait ou manuel.')
        return VerifOutcome(True)
    try:
        if verif.kind == 'manuel':
            if not verif.value.strip():
                return _fail('', 'verif manuel sans raison.')
            return VerifOutcome(True)
        if verif.kind == 'fait':
            return _verif_fait(part, verif.value, facts)
        if verif.kind == 'calcul':
            return _verif_calcul(part, verif.value, seed)
        var = verif.inconnue or 'x'
        if verif.kind == 'equation':
            return _verif_equation(part, verif.value, var)
        if verif.kind == 'inequation':
            return _verif_inequation(part, verif.value, var)
        return _fail('', f'verif de type inconnu : {verif.kind}.')
    except mp.ParseError as exc:
        return _fail('', f'verif {verif.kind} illisible, ou clé illisible : {exc.message_fr}')
