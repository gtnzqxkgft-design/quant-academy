from __future__ import annotations

# The models of calculus and linear algebra of the « manipuler » card (docs/quant_academy/V2.md §3.3):
#
# - secante: the curve of any function, a point a and a gap h (never 0): the rate of change between a and a + h, the
#   tangent at a, and, with `approximation=oui`, the affine approximation and its error;
# - limite: a sequence (`u=`) or a function (`f=`, `en=inf` or `en=2`), a band of half-width epsilon around the limit, and
#   the rank N (or delta) from which no plotted term leaves it;
# - combinaison: two vectors of the plane, two coefficients, a target to reach (or out of reach when they are aligned);
# - matrice: a 2 × 2 matrix, the image of the grid and of the unit square, its signed area.
#
# A function is written by the author as a calculation, `f="(x^2 - 1)/(x - 1)"`: the grammar of the answers (mathparse.py),
# with sin and cos. It is parsed here, and the card carries its LaTeX and a list of operations in postfix order, `x 2 ^ 1 -`,
# which the figure runs (engine/manip/formule.ts): both languages compute the same numbers. Shared rules (sliders,
# numbers written with a dot, messages) are those of manip.py; a slider may also be a list of positions (`h_crans=…`).

import math
import re
from collections.abc import Callable, Iterable, Mapping
from dataclasses import replace
from fractions import Fraction
from typing import Any

from academy.engine import mathparse as mp
from academy.tools.manip import AXIS_NAME_MAX, Model, Reader, UNIT_MAX, number_of, text_of

MAX_CRANS = 41                  # positions of a slider given as a list
MAX_TERMS = 200                 # terms of a sequence that a phone still shows apart
SMALLEST_STEP = Fraction(1, 10000)       # |h|: under it, the rounding of the machine shows in the rate
SAMPLES = 400                   # points of a curve where the exit of a band is looked for
THIN_BAND = 0.012               # share of the vertical axis under which a band cannot be seen
_NUMBER_RE = re.compile(r'-?[0-9]+(?:\.[0-9]+)?\Z')
_NAME_RE = re.compile(r'[a-zA-Zα-ωΑ-Ω]{1,2}[₀-₉]?\Z')
_LETTER_RE = re.compile(r'[a-z]\Z')

_CURVE_AXES = ('x_min', 'x_max', 'y_min', 'y_max')
MODELS: Mapping[str, Model] = {
    'secante': Model(
        required=('a', 'h'), optional=(), time=False, axes=_CURVE_AXES, needed=('x_min', 'x_max'), order=('a', 'h'),
        computed=('image', 'image_h', 'taux', 'derivee', 'approximation', 'erreur'),
        units=('unite_x', 'unite_y', 'unite_taux'), texts=('lettre', 'nom_x', 'nom_y'), options=('f', 'approximation', 'sans')),
    'suite': Model(
        required=('limite', 'epsilon', 'rang'), optional=(), time=False, axes=('y_min', 'y_max'),
        order=('limite', 'epsilon', 'rang'), computed=('terme', 'ecart', 'sortie'), units=('unite_y',), texts=('nom_y',),
        options=('u', 'n_min', 'n_max', 'bande', 'sans_limite', 'sans')),
    'limite_inf': Model(
        required=('limite', 'epsilon', 'rang'), optional=(), time=False, axes=_CURVE_AXES, needed=('x_min', 'x_max'),
        order=('limite', 'epsilon', 'rang'), computed=('terme', 'ecart', 'sortie'), units=('unite_x', 'unite_y'),
        texts=('lettre', 'nom_x', 'nom_y'), options=('f', 'en', 'bande', 'sans_limite', 'sans')),
    'limite_point': Model(
        required=('limite', 'epsilon', 'delta'), optional=(), time=False, axes=_CURVE_AXES, needed=('x_min', 'x_max'),
        order=('limite', 'epsilon', 'delta'), computed=('sortie',), units=('unite_x', 'unite_y'),
        texts=('lettre', 'nom_x', 'nom_y'), options=('f', 'en', 'cote', 'bande', 'sans_limite', 'sans')),
    'combinaison': Model(
        required=('ux', 'uy', 'vx', 'vy', 'wx', 'wy', 'a', 'b'), optional=(), time=False, axes=_CURVE_AXES,
        order=('ux', 'uy', 'vx', 'vy', 'wx', 'wy', 'a', 'b'), computed=('resultat', 'ecart'), units=(), texts=('nom_a', 'nom_b'),
        options=('maillage', 'inatteignable')),
    'matrice': Model(
        required=('a', 'b', 'c', 'd'), optional=(), pair=('vx', 'vy'), time=False, axes=_CURVE_AXES,
        order=('a', 'b', 'c', 'd', 'vx', 'vy'), computed=('image_1', 'image_2', 'image_v', 'aire'), units=(), texts=(),
        options=('sans',)),
}
NAMES = ('secante', 'limite', 'combinaison', 'matrice')
_REMOVABLE = {'secante': ('derivee', 'image', 'formule'), 'limite': ('formule',), 'matrice': ('aire',)}


# --- A function written by the author ---------------------------------------------------------------------------------

class _FormulaParser(mp._Parser):
    """The grammar of the answers, with the sine and the cosine of an angle in radians."""

    def name(self, token: mp._Tok) -> tuple:
        return self.call(token.text) if token.text in ('sin', 'cos') else super().name(token)


def parse_formula(text: str, letter: str) -> tuple:
    parser = _FormulaParser(mp._tokenize(mp.normalize(text)), (letter,))
    node = parser.expr()
    if parser.peek().kind != 'end':
        raise parser.unexpected(parser.peek())
    mp._check_size(node)
    return node


_SIGNS = {'add': '+', 'sub': '-', 'mul': '*', 'div': '/', 'pow': '^'}


def program(node: tuple) -> str:
    """The operations of a calculation in postfix order, separated by spaces; the variable is always written x."""
    kind = node[0]
    if kind == 'num':
        return repr(number_of(node[1]))
    if kind in ('var', 'const'):
        return 'x' if kind == 'var' else node[1]
    if kind == 'neg':
        return f'{program(node[1])} neg'
    if kind == 'call':
        return f'{program(node[2])} {node[1]}'
    return f'{program(node[1])} {program(node[2])} {_SIGNS[kind]}'


_BINARY: Mapping[str, Callable[[float, float], float]] = {
    '+': lambda a, b: a + b, '-': lambda a, b: a - b, '*': lambda a, b: a * b, '/': lambda a, b: a / b, '^': lambda a, b: a ** b}
_UNARY: Mapping[str, Callable[[float], float]] = {
    'neg': lambda a: -a, 'abs': abs, 'sqrt': math.sqrt, 'ln': math.log, 'log': lambda a: math.log(a) / math.log(10.0),
    'exp': math.exp, 'sin': math.sin, 'cos': math.cos}


def run(calcul: str, x: float) -> float:
    """The value of a program at x, NaN where it does not exist. engine/manip/formule.ts does the same."""
    stack: list[float] = []
    for word in calcul.split(' '):
        try:
            if word in _BINARY:
                right = stack.pop()
                value = _BINARY[word](stack.pop(), right)
            elif word in _UNARY:
                value = _UNARY[word](stack.pop())
            else:
                value = x if word == 'x' else math.pi if word == 'pi' else math.e if word == 'e' else float(word)
        except (ArithmeticError, ValueError):
            return math.nan
        if isinstance(value, complex) or not math.isfinite(value):
            return math.nan
        stack.append(value)
    return stack[0]


_ZERO, _ONE = ('num', Fraction(0), False), ('num', Fraction(1), False)


def _number(node: tuple) -> Fraction | None:
    return node[1] if node[0] == 'num' else None


def _add(a: tuple, b: tuple) -> tuple:
    return b if _number(a) == 0 else a if _number(b) == 0 else ('add', a, b)


def _mul(a: tuple, b: tuple) -> tuple:
    if 0 in (_number(a), _number(b)):
        return _ZERO
    return b if _number(a) == 1 else a if _number(b) == 1 else ('mul', a, b)


def derive(node: tuple) -> tuple:
    """The derivative of a calculation, by the usual rules. Its value does not exist where a rule fails (|x| at 0)."""
    kind = node[0]
    if not mp.free_variables(node):
        return _ZERO
    if kind == 'var':
        return _ONE
    if kind == 'neg':
        return ('neg', derive(node[1]))
    if kind == 'call':
        u, rate = node[2], derive(node[2])
        outer = {'sqrt': ('div', ('num', Fraction(1, 2), False), node), 'ln': ('div', _ONE, u), 'exp': node, 'abs': ('div', u, node),
                 'log': ('div', _ONE, ('mul', u, ('call', 'ln', ('num', Fraction(10), False)))), 'sin': ('call', 'cos', u),
                 'cos': ('neg', ('call', 'sin', u))}[node[1]]
        return _mul(rate, outer)
    u, v = node[1], node[2]
    if kind == 'pow':
        if not mp.free_variables(v):                       # (u^n)' = n u' u^(n-1), n a number
            lower = ('num', _number(v) - 1, False) if _number(v) is not None else ('sub', v, _ONE)
            return _mul(_mul(v, derive(u)), u if _number(lower) == 1 else ('pow', u, lower))
        if not mp.free_variables(u):                       # (k^v)' = v' ln(k) k^v
            return _mul(_mul(derive(v), _ONE if u == ('const', 'e') else ('call', 'ln', u)), node)
        return ('mul', node, _add(_mul(derive(v), ('call', 'ln', u)), _mul(v, ('div', derive(u), u))))
    if kind == 'mul':
        return _add(_mul(derive(u), v), _mul(u, derive(v)))
    if kind == 'div':
        if not mp.free_variables(v):
            return ('div', derive(u), v)
        return ('div', ('sub', _mul(derive(u), v), _mul(u, derive(v))), ('pow', v, ('num', Fraction(2), False)))
    return _add(derive(u), derive(v) if kind == 'add' else ('neg', derive(v)) if derive(v) != _ZERO else _ZERO)


# --- Reading a block ---------------------------------------------------------------------------------------------------

def compile_analyse(modele: str, attrs: Mapping[str, str]) -> tuple[dict[str, Any] | None, list[str]]:
    if modele == 'limite':
        given = [key for key in ('u', 'f') if key in attrs]
        if len(given) != 1:
            return None, ['modele=limite : donne une suite, u="1 + 1/n", ou une fonction, f="1/x" (l\'une des deux)']
        if given == ['f'] and 'en' not in attrs:
            return None, ['modele=limite avec f : ajoute en=inf (limite en +∞) ou en=2 (limite en ce point)']
        name = 'suite' if given == ['u'] else 'limite_inf' if attrs['en'] == 'inf' else 'limite_point'
        return _LimitReader(modele, MODELS[name], attrs).run()
    reader = {'secante': _SecantReader, 'combinaison': _CombinationReader, 'matrice': _MatrixReader}[modele]
    return reader(modele, MODELS[modele], attrs).run()


Slider = tuple[Fraction, ...]                      # every position of a slider, in order


def _nan(value: float) -> bool:
    return value != value


class _AnalysisReader(Reader):
    """What the four models share: sliders given as lists, a function, names, flags."""

    def __init__(self, modele: str, model: Model, attrs: Mapping[str, str]) -> None:
        super().__init__(modele, model, attrs)
        self.steps: dict[str, Slider] = {}
        self.listed: set[str] = set()

    def allowed(self) -> tuple[str, ...]:
        names = super().allowed()
        return tuple(key for name in names for key in ((name, f'{name[:-4]}_crans') if name.endswith('_pas') else (name,)))

    def sliders(self, values: Mapping[str, Fraction], axes: Mapping[str, Fraction]
                ) -> dict[str, tuple[Fraction, Fraction, Fraction]]:
        lists = {name: self.attrs[f'{name}_crans'] for name in self.model.order if f'{name}_crans' in self.attrs}
        for name, raw in lists.items():
            if any(f'{name}_{end}' in self.attrs for end in ('min', 'max', 'pas')):
                self.fail(f'curseur {name} : {name}_crans donne toutes les positions, enlève {name}_min, {name}_max et {name}_pas')
                continue
            words = raw.split(',')
            if not all(_NUMBER_RE.match(word) for word in words):
                self.fail(f'{name}_crans={raw} : des nombres avec un point, séparés par des virgules, sans espace')
                continue
            steps = tuple(Fraction(word) for word in words)
            if list(steps) != sorted(set(steps)):
                self.fail(f'{name}_crans={raw} : les positions sont rangées dans l\'ordre croissant, sans répétition')
            elif not 2 <= len(steps) <= MAX_CRANS:
                self.fail(f'{name}_crans : {len(steps)} position(s), de 2 à {MAX_CRANS} attendues')
            elif name in values and values[name] not in steps:
                self.fail(f'valeur de départ {name}={text_of(values[name])} : ce n\'est pas l\'une des positions de {name}_crans')
            else:
                self.steps[name] = steps
                self.listed.add(name)
        self.waiting = bool(lists)
        for name, (low, high, step) in super().sliders(values, axes).items():
            self.steps[name] = tuple(low + k * step for k in range(int((high - low) / step) + 1))
        if len(self.steps) > 4:
            self.fail(f'{len(self.steps)} curseurs : 4 au plus')
        return {}

    def positions(self, name: str, values: Mapping[str, Fraction]) -> Slider:
        return self.steps.get(name) or (values[name],)

    def some(self, name: str, values: Mapping[str, Fraction], most: int = 41) -> Slider:
        """The positions of a quantity, or `most` of them evenly chosen, both ends included."""
        every = self.positions(name, values)
        if len(every) <= most:
            return every
        return tuple(dict.fromkeys(every[round(k * (len(every) - 1) / (most - 1))] for k in range(most)))

    def spec(self, values: Mapping[str, Fraction], axes: Mapping[str, Fraction], **more: Any) -> dict[str, Any]:
        """The ManipSpec of types.ts: the fields of every model, then those of this one."""
        sliders = [{'nom': name, 'min': number_of(steps[0]), 'max': number_of(steps[-1]),
                    'pas': 0 if name in self.listed else number_of(steps[1] - steps[0]),
                    **({'crans': [number_of(step) for step in steps]} if name in self.listed else {})}
                   for name in self.model.order if (steps := self.steps.get(name))]
        base = {'modele': self.modele, 'valeurs': {name: number_of(value) for name, value in values.items()}, 'curseurs': sliders,
                'axes': {name: number_of(value) for name, value in axes.items()}, 'unites': self.units(),
                'masquer': self.hidden(values), 'lettre': self.letter(), 'noms': self.all_names()}
        return base | {key: value for key, value in more.items() if value is not None} | self.removed(base['masquer'])

    def removed(self, hidden: list[str]) -> dict[str, list[str]]:
        """`sans=derivee`: these values and their signs are never on the figure, even after the answer."""
        if 'sans' not in self.attrs or 'sans' not in self.model.options:
            return {}
        admitted = _REMOVABLE[self.modele]
        names = [name.strip() for name in self.attrs['sans'].split(',') if name.strip()]
        if not names:
            self.fail('sans est vide')
        for name in names:
            if name not in admitted:
                self.fail(f'sans={name} : seuls {", ".join(admitted)} s\'enlèvent de cette figure')
            elif name in hidden:
                self.fail(f'sans={name} : déjà dans masquer, choisis l\'un des deux')
        return {'sans': names}

    def units(self) -> dict[str, str]:
        out = {}
        for key in self.model.units:
            unit = self.attrs.get(key, '')
            if len(unit) > UNIT_MAX:
                self.fail(f'{key}={unit} : {UNIT_MAX} caractères au plus')
            out[key.removeprefix('unite_')] = unit
        return out

    def letter(self) -> str:
        letter, taken = self.attrs.get('lettre', 'x'), 'aefh' if self.modele == 'secante' else 'ef'
        if 'lettre' in self.model.texts and (not _LETTER_RE.match(letter) or letter in taken):
            self.fail(f'lettre={letter} : une seule minuscule, autre que {", ".join(taken)} (la lettre de la variable)')
        return letter

    def all_names(self) -> dict[str, str]:
        out = {}
        for key in self.model.texts:
            if key == 'lettre' or key not in self.attrs:
                continue
            name = self.attrs[key].strip()
            if not name or len(name) > AXIS_NAME_MAX:
                self.fail(f'{key}={name} : de 1 à {AXIS_NAME_MAX} caractères')
            out[key.removeprefix('nom_')] = name
        return out

    def yes(self, key: str) -> bool:
        raw = self.attrs.get(key)
        if raw not in (None, 'oui'):
            self.fail(f'{key}={raw} : seule valeur admise, oui')
        return raw == 'oui'

    def choice(self, key: str, admitted: tuple[str, ...]) -> str | None:
        raw = self.attrs.get(key)
        if raw is not None and raw not in admitted:
            self.fail(f'{key}={raw} : valeurs admises {", ".join(admitted)}')
        return raw

    def formula(self, key: str, letter: str) -> tuple | None:
        raw = self.attrs.get(key, '')
        if not raw:
            self.fail(f'« {key} » absent ({self.named()}) : la fonction s\'écrit {key}="{letter}^2 - 1"')
            return None
        if not _LETTER_RE.match(letter):
            return None                                               # already reported
        try:
            return parse_formula(raw, letter)
        except mp.ParseError as error:
            self.fail(f'{key}="{raw}" : {error.message_fr}')
            return None

    def check_range(self, calcul: str, axes: Mapping[str, Fraction], around: Iterable[float], skip: float | None = None) -> None:
        """Without y_min and y_max, the vertical axis holds the whole curve: not when it climbs to the sky."""
        low, high = float(axes['x_min']), float(axes['x_max'])
        found = [run(calcul, low + (high - low) * k / 200) for k in range(201)]
        curve = sorted(value for value in found if not _nan(value))
        if not curve:
            self.fail(f'la fonction n\'existe nulle part entre x_min={text_of(axes["x_min"])} et x_max={text_of(axes["x_max"])}')
        elif 'y_min' not in axes:
            middle = curve[int(len(curve) * 0.95)] - curve[int(len(curve) * 0.05)]
            if curve[-1] - curve[0] > 6 * middle > 0:
                self.fail(f'la courbe va de {curve[0]:.4g} à {curve[-1]:.4g} et presque tout le reste serait plat : donne y_min et y_max')
        else:
            for value in around:
                if not float(axes['y_min']) <= value <= float(axes['y_max']):
                    self.fail(f'à l\'ouverture, un point est en {value:.4g}, hors de l\'axe (y_min={text_of(axes["y_min"])}, '
                              f'y_max={text_of(axes["y_max"])})')
                    return


# --- secante -----------------------------------------------------------------------------------------------------------

class _SecantReader(_AnalysisReader):
    def run(self) -> tuple[dict[str, Any] | None, list[str]]:
        self.check_names()
        letter = self.letter()
        node = self.formula('f', letter) if not self.problems else None
        values, axes = self.values(), self.axes()
        self.sliders(values, axes)
        self.check_steps(values)
        more = self.yes('approximation')
        spec = self.spec(values, axes, approximation=True if more else None)
        unit = spec['unites']
        if not unit['taux'] and unit['x'] and unit['y']:
            unit['taux'] = f'{unit["y"]}/{unit["x"]}'
        without = spec.get('sans', [])
        if more and 'derivee' in without:
            self.fail('sans=derivee avec approximation=oui : l\'approximation affine se fait avec le nombre dérivé')
        for name in ('approximation', 'erreur'):
            if name in spec['masquer'] and not more:
                self.fail(f'masquer={name} : ajoute approximation=oui, sans quoi la figure ne montre pas cette valeur')
        if node is None or self.problems:
            return None, self.problems
        spec['fonction'] = {'formule_md': f'$f({letter}) = {mp.to_latex(node)}$', 'calcul': program(node), 'derivee': program(derive(node))}
        self.check_points(spec['fonction'], values, axes)
        return (None, self.problems) if self.problems else (spec, [])

    def check_steps(self, values: Mapping[str, Fraction]) -> None:
        if 'h' not in values:
            return
        steps = self.positions('h', values)
        if 'h' not in self.steps:
            self.fail('h est l\'écart que l\'étudiant réduit : ajoute h_crans=-1,-0.1,-0.01,0.01,0.1,1 (ou h_min, h_max et h_pas)')
        elif 0 in steps:
            self.fail('h=0 est une position du curseur, où le taux d\'accroissement n\'existe pas (0 divisé par 0) : donne les '
                      'positions une à une avec h_crans, sans 0')
        elif min(abs(step) for step in steps) < SMALLEST_STEP:
            self.fail('h : 0.0001 au plus près de zéro, en dessous les arrondis de la machine se voient')

    def check_points(self, function: Mapping[str, str], values: Mapping[str, Fraction], axes: Mapping[str, Fraction]) -> None:
        calcul, derivee = function['calcul'], function['derivee']
        steps = self.positions('h', values)
        for a in self.some('a', values, 101):
            for h in ((steps[0], steps[-1]) if a != values['a'] else steps):
                if not axes['x_min'] <= a + h <= axes['x_max'] or not axes['x_min'] <= a <= axes['x_max']:
                    self.fail(f'avec a={text_of(a)} et h={text_of(h)}, le point a + h = {text_of(a + h)} sort de l\'axe '
                              f'({text_of(axes["x_min"])} à {text_of(axes["x_max"])})')
                    return
                if _nan(run(calcul, float(a))) or _nan(run(calcul, float(a + h))):
                    self.fail(f'avec a={text_of(a)} et h={text_of(h)}, la fonction n\'existe pas en a ou en a + h')
                    return
            if _nan(run(derivee, float(a))) and _smooth(calcul, float(a)):
                self.fail(f'en a={text_of(a)}, la fonction semble dérivable, mais son expression ne permet pas de calculer le nombre '
                          'dérivé : écris-la autrement')
                return
        a, h = float(values['a']), float(values['h'])
        self.check_range(calcul, axes, (run(calcul, a), run(calcul, a + h)))


def _smooth(calcul: str, a: float) -> bool:
    """Do the rates on both sides of a agree? Then the function has a derivative there."""
    left, right = ((run(calcul, a + h) - run(calcul, a)) / h for h in (-1e-6, 1e-6))
    return abs(left - right) < 1e-3 * max(1.0, abs(left))


# --- limite ------------------------------------------------------------------------------------------------------------

def _sides(cote: str | None) -> tuple[int, ...]:
    return {'droite': (1,), 'gauche': (-1,), None: (1, -1)}[cote]


def _leaves(gap: float, epsilon: float, opened: bool, size: float) -> bool:
    """Is a value at this distance of the limit out of the band? Its edges belong to it, except for an open band."""
    tiny = 1e-9 * max(1.0, size)
    return gap >= epsilon - tiny if opened else gap > epsilon + tiny


def exit_of(spec: Mapping[str, Any], values: Mapping[str, float]) -> float | None:
    """Where the sequence or the function leaves the band: the first n >= N (the first x >= N at infinity), or, near a
    point, the x at most delta away whose image is the farthest from the limit. None: it stays in the band."""
    calcul, limit, epsilon = spec['fonction']['calcul'], values['limite'], values['epsilon']
    opened = spec.get('bande') == 'ouverte'

    def out(x: float) -> bool:
        value = run(calcul, x)
        return not _nan(value) and _leaves(abs(value - limit), epsilon, opened, abs(limit))

    if spec.get('suite'):
        return next((n for n in range(int(values['rang']), int(spec['axes']['n_max']) + 1) if out(n)), None)
    if spec['en'] == 'inf':
        start, end = values['rang'], spec['axes']['x_max']
        return next((x for k in range(SAMPLES + 1) if out(x := start + (end - start) * k / SAMPLES)), None)
    best, farthest = None, 0.0
    half = SAMPLES // 2
    for k in range(1, half + (0 if opened else 1)):
        for side in _sides(spec.get('cote')):
            x = spec['en'] + side * values['delta'] * k / half
            if out(x) and (gap := abs(run(calcul, x) - limit)) > farthest + 1e-9:
                best, farthest = x, gap
    return best


class _LimitReader(_AnalysisReader):
    def run(self) -> tuple[dict[str, Any] | None, list[str]]:
        self.check_names()
        self.sequence = 'u' in self.attrs
        letter = 'n' if self.sequence else self.letter()
        node = self.formula('u' if self.sequence else 'f', letter) if not self.problems else None
        values, axes = self.values(), self.axes()
        self.sliders(values, axes)
        place = self.place(axes)
        band, side, endless = self.choice('bande', ('ouverte', 'fermee')), self.choice('cote', ('droite', 'gauche')), self.yes('sans_limite')
        spec = self.spec(values, axes, suite=True if self.sequence else None, en=place, cote=side,
                         bande='ouverte' if band == 'ouverte' else None)
        spec['lettre'] = letter
        if node is None or self.problems:
            return None, self.problems
        name = f'u_{{{letter}}}' if self.sequence else f'f({letter})'
        spec['fonction'] = {'formule_md': f'${name} = {mp.to_latex(node)}$', 'calcul': program(node)}
        self.check_sliders(values, axes, spec)
        if not self.problems:
            self.check_band(spec, values, axes)
        if not self.problems:
            self.check_reach(spec, values, endless)
        return (None, self.problems) if self.problems else (spec, [])

    def place(self, axes: dict[str, Fraction]) -> int | float | str | None:
        """Where the limit is taken; for a sequence, the bounds of n are added to the axes."""
        if self.sequence:
            low = self.number('n_min') if 'n_min' in self.attrs else Fraction(1)
            high = self.number('n_max')
            if 'n_max' not in self.attrs:
                self.fail('n_max absent : c\'est le dernier terme tracé')
            if low is None or high is None:
                return None
            if low.denominator != 1 or high.denominator != 1 or low < 0 or not low + 5 <= high <= low + MAX_TERMS:
                self.fail(f'n_min={text_of(low)}, n_max={text_of(high)} : des entiers, de 5 à {MAX_TERMS} termes tracés')
            axes['n_min'], axes['n_max'] = low, high
            return None
        if self.attrs['en'] == 'inf':
            return 'inf'
        at = self.number('en')
        if at is not None and 'x_min' in axes and not axes['x_min'] <= at <= axes['x_max']:
            self.fail(f'en={text_of(at)} : hors de l\'axe ({text_of(axes["x_min"])} à {text_of(axes["x_max"])})')
        return None if at is None else number_of(at)

    def check_sliders(self, values: Mapping[str, Fraction], axes: Mapping[str, Fraction], spec: Mapping[str, Any]) -> None:
        last = self.model.order[-1]
        steps = self.positions(last, values)
        if last not in self.steps:
            self.fail(f'{last} est ce que l\'étudiant cherche : ajoute {last}_min, {last}_max et {last}_pas (ou {last}_crans)')
        for name in ('epsilon', 'delta'):
            if name in values and self.positions(name, values)[0] <= 0:
                self.fail(f'{name} : une largeur est un nombre positif')
        if self.sequence:
            if any(step.denominator != 1 for step in steps):
                self.fail('rang : le rang d\'une suite est un entier')
            elif steps[0] < axes['n_min'] or steps[-1] > axes['n_max']:
                self.fail(f'rang va de {text_of(steps[0])} à {text_of(steps[-1])} : entre n_min={text_of(axes["n_min"])} et '
                          f'n_max={text_of(axes["n_max"])}')
            elif any(_nan(run(spec['fonction']['calcul'], n)) for n in range(int(axes['n_min']), int(axes['n_max']) + 1)):
                self.fail('un des termes tracés n\'existe pas : change n_min')
        elif last == 'rang' and not (axes['x_min'] <= steps[0] and steps[-1] < axes['x_max']):
            self.fail(f'rang va de {text_of(steps[0])} à {text_of(steps[-1])} : dans l\'axe, avant x_max={text_of(axes["x_max"])}')
        elif last == 'delta' and any(not axes['x_min'] <= Fraction(str(spec['en'])) + side * steps[-1] <= axes['x_max']
                                     for side in _sides(spec.get('cote'))):
            self.fail(f'delta va jusqu\'à {text_of(steps[-1])} : les x à cette distance de {spec["en"]} sortent de l\'axe')

    def check_band(self, spec: Mapping[str, Any], values: Mapping[str, Fraction], axes: Mapping[str, Fraction]) -> None:
        calcul, widths = spec['fonction']['calcul'], self.positions('epsilon', values)
        around = [float(value + sign * widths[-1]) for value in self.positions('limite', values) for sign in (-1, 1)]
        if self.sequence:
            shown = [run(calcul, n) for n in range(int(axes['n_min']), int(axes['n_max']) + 1)]
        else:
            self.check_range(calcul, axes, ())
            low, high = float(axes['x_min']), float(axes['x_max'])
            shown = [value for k in range(201) if not _nan(value := run(calcul, low + (high - low) * k / 200))]
        if self.problems:
            return
        bottom, top = (float(axes['y_min']), float(axes['y_max'])) if 'y_min' in axes else (min(*shown, *around), max(*shown, *around))
        limit = float(values['limite'])
        if not bottom <= limit <= top:
            self.fail(f'limite={text_of(values["limite"])} : hors de l\'axe vertical ({bottom:.4g} à {top:.4g})')
        elif 2 * float(widths[0]) < THIN_BAND * (top - bottom):
            self.fail(f'epsilon={text_of(widths[0])} : la bande serait trop fine pour être vue sur un axe de {bottom:.4g} à {top:.4g} ; '
                      'agrandis epsilon ou resserre y_min et y_max')

    def check_reach(self, spec: Mapping[str, Any], values: Mapping[str, Fraction], endless: bool) -> None:
        """For each band, is there a position that keeps everything in it? The figure must not lie to the student."""
        last = self.model.order[-1]
        best = float(self.positions(last, values)[0 if last == 'delta' else -1])
        what = {'rang': 'rang', 'delta': 'delta'}[last]
        blocked = {}
        for limit in self.some('limite', values):
            blocked[limit] = next((epsilon for epsilon in self.some('epsilon', values)
                                   if exit_of(spec, {'limite': float(limit), 'epsilon': float(epsilon), last: best}) is not None), None)
        kept = [limit for limit, epsilon in blocked.items() if epsilon is None]
        if endless and kept:
            self.fail(f'sans_limite=oui, mais pour limite={text_of(kept[0])} le curseur {what} garde tout dans chaque bande')
        elif not endless and not kept:
            limit = values['limite'] if values['limite'] in blocked else next(iter(blocked))
            self.fail(f'pour limite={text_of(limit)} et epsilon={text_of(blocked[limit])}, aucune position du curseur {what} ne garde '
                      f'tout dans la bande : change les bornes de {what}, ou écris sans_limite=oui si c\'est ce que l\'étudiant doit voir')


# --- combinaison ---------------------------------------------------------------------------------------------------------

class _CombinationReader(_AnalysisReader):
    def run(self) -> tuple[dict[str, Any] | None, list[str]]:
        self.check_names()
        values, axes = self.values(), self.axes()
        self.sliders(values, axes)
        for name in self.steps:
            if name not in ('a', 'b'):
                self.fail(f'curseur {name} : dans cette figure, seuls les coefficients a et b se règlent')
        for key in ('nom_a', 'nom_b'):
            if key in self.attrs and not _NAME_RE.match(self.attrs[key]):
                self.fail(f'{key}={self.attrs[key]} : une ou deux lettres (a, λ, x₁)')
        away = self.yes('inatteignable')
        spec = self.spec(values, axes, maillage=True if self.yes('maillage') else None, inatteignable=True if away else None)
        if not self.problems:
            self.check_target(values, away)
        return (None, self.problems) if self.problems else (spec, [])

    def check_target(self, values: Mapping[str, Fraction], away: bool) -> None:
        ux, uy, vx, vy, wx, wy = (values[name] for name in ('ux', 'uy', 'vx', 'vy', 'wx', 'wy'))
        if ux == uy == 0 or vx == vy == 0:
            self.fail('u et v : deux vecteurs non nuls')
            return
        if ux * wy == uy * wx and wx == wy == 0:
            self.fail('la cible (wx ; wy) est l\'origine : elle s\'atteint sans rien régler')
            return
        det = ux * vy - uy * vx
        found = solutions(values, self.positions('a', values), self.positions('b', values))
        if det and away:
            self.fail('inatteignable=oui, mais u et v ne sont pas alignés : toute cible s\'atteint')
        elif det and not found:
            a, b = (wx * vy - wy * vx) / det, (ux * wy - uy * wx) / det
            self.fail(f'la cible s\'atteint avec a = {a} et b = {b}, qui ne sont pas des positions des curseurs')
        elif not det and found and away:
            self.fail(f'inatteignable=oui, mais la cible s\'atteint, par exemple avec a = {found[0][0]} et b = {found[0][1]}')
        elif not det and not found and not away:
            self.fail('u et v sont alignés et les curseurs n\'atteignent pas la cible : ajoute inatteignable=oui si c\'est ce que '
                      'l\'étudiant doit constater')
        elif away and ux * wy == uy * wx:
            self.fail('inatteignable=oui, mais la cible est sur la droite de u et v : elle s\'atteint avec d\'autres coefficients')
        elif (values['a'], values['b']) in found:
            self.fail('à l\'ouverture, la cible est déjà atteinte : change a ou b')


def solutions(values: Mapping[str, Fraction], firsts: Slider, seconds: Slider) -> list[tuple[Fraction, Fraction]]:
    """The positions (a, b) of the sliders where a·u + b·v is the target."""
    ux, uy, vx, vy, wx, wy = (values[name] for name in ('ux', 'uy', 'vx', 'vy', 'wx', 'wy'))
    out, reached = [], set(seconds)
    for a in firsts:
        left = (wx - a * ux, wy - a * uy)
        b = left[0] / vx if vx else left[1] / vy
        if b in reached and (b * vx, b * vy) == left:
            out.append((a, b))
    return out


# --- matrice ---------------------------------------------------------------------------------------------------------------

class _MatrixReader(_AnalysisReader):
    def run(self) -> tuple[dict[str, Any] | None, list[str]]:
        self.check_names()
        values, axes = self.values(), self.axes()
        self.sliders(values, axes)
        spec = self.spec(values, axes)
        if 'image_v' in spec['masquer'] and 'vx' not in values:
            self.fail('masquer=image_v : cette figure n\'a pas de vecteur v (vx et vy)')
        if not self.problems and 'x_min' in axes:
            for name, (x, y) in images(values).items():
                self.inside(axes, 'x', x, f'l\'image de {name}')
                self.inside(axes, 'y', y, f'l\'image de {name}')
        return (None, self.problems) if self.problems else (spec, [])


def images(values: Mapping[str, Any]) -> dict[str, tuple[Any, Any]]:
    """The images of (1 ; 0), of (0 ; 1), and of v when there is one: the columns of the matrix come first."""
    out = {'e₁': (values['a'], values['c']), 'e₂': (values['b'], values['d'])}
    if 'vx' in values:
        x, y = values['vx'], values['vy']
        out['v'] = (values['a'] * x + values['b'] * y, values['c'] * x + values['d'] * y)
    return out


# --- What a figure shows, for the author and for the parity test ----------------------------------------------------------

def _number_or_none(value: float) -> float | None:
    return None if _nan(value) else value


def shown(spec: Mapping[str, Any], values: Mapping[str, Any]) -> dict[str, float | None]:
    """The values that a figure computes for some settings. engine/manip/analyse.ts computes the same ones."""
    if spec['modele'] == 'secante':
        calcul, a, h = spec['fonction']['calcul'], values['a'], values['h']
        start, end, slope = run(calcul, a), run(calcul, a + h), run(spec['fonction']['derivee'], a)
        line = start + slope * h
        return {'image': start, 'image_h': end, 'taux': (end - start) / h, 'derivee': _number_or_none(slope),
                'approximation': _number_or_none(line), 'erreur': _number_or_none(end - line)}
    if spec['modele'] == 'limite':
        out = {'sortie': exit_of(spec, values)}
        if 'rang' in values:
            term = run(spec['fonction']['calcul'], values['rang'])
            out |= {'terme': _number_or_none(term), 'ecart': _number_or_none(abs(term - values['limite']))}
        return out
    if spec['modele'] == 'combinaison':
        x, y = (values['a'] * values[f'u{axis}'] + values['b'] * values[f'v{axis}'] for axis in 'xy')
        return {'x': x, 'y': y, 'ecart': math.hypot(x - values['wx'], y - values['wy'])}
    out = {'aire': values['a'] * values['d'] - values['b'] * values['c']}
    for name, (x, y) in images(values).items():
        out |= {f'{name}x': x, f'{name}y': y}
    return out


def settings(spec: Mapping[str, Any], name: str) -> list[float]:
    """Every position of a slider, as the figure writes them, or the fixed value."""
    slider = next((s for s in spec['curseurs'] if s['nom'] == name), None)
    if slider is None:
        return [spec['valeurs'][name]]
    if 'crans' in slider:
        return list(slider['crans'])
    low, step = Fraction(str(slider['min'])), Fraction(str(slider['pas']))
    return [number_of(low + k * step) for k in range(round((slider['max'] - slider['min']) / slider['pas']) + 1)]


def report(spec: Mapping[str, Any]) -> list[str]:
    """What the figure writes along its main slider, for the author; the others are at their opening values."""
    values = spec['valeurs']
    if spec['modele'] == 'secante':
        lines = [f'{spec["fonction"]["formule_md"]}']
        for h in settings(spec, 'h'):
            seen = shown(spec, {**values, 'h': h})
            slope = seen['derivee']
            lines.append(f'a = {values["a"]:g}, h = {h:g} : taux {seen["taux"]:.8g}' + (
                ', pas de nombre dérivé' if slope is None else f', nombre dérivé {slope:.8g}, erreur de l\'approximation {seen["erreur"]:.4g}'))
        return lines
    if spec['modele'] == 'limite':
        last = spec['curseurs'][-1]['nom']
        lines = [f'{spec["fonction"]["formule_md"]}']
        for epsilon in settings(spec, 'epsilon'):
            kept = [at for at in settings(spec, last) if exit_of(spec, {**values, 'epsilon': epsilon, last: at}) is None]
            what = 'aucune position ne convient' if not kept else (
                f'{last} = {min(kept):g} est la première position qui convient' if last == 'rang'
                else f'delta = {max(kept):g} est la plus grande position qui convient')
            lines.append(f'epsilon = {epsilon:g} : {what}')
        return lines
    if spec['modele'] == 'combinaison':
        exact = {name: Fraction(str(value)) for name, value in values.items()}
        found = solutions(exact, *(tuple(Fraction(str(at)) for at in settings(spec, name)) for name in 'ab'))
        return [f'cible atteinte avec a = {a}, b = {b}' for a, b in found[:12]] or ['aucune position n\'atteint la cible']
    lines = [f'image de {name} : ({x:g} ; {y:g})' for name, (x, y) in images(values).items()]
    return [*lines, f'aire signée : {shown(spec, values)["aire"]:g}']
