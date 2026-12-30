from __future__ import annotations

# The models of functions and probabilities of the « manipuler » card (docs/quant_academy/V2.md §3.3):
#
# - fonction: the curve of a family (affine, trinome, exponentielle, logarithme, option, cout), its parameters and x on
#   sliders, with an optional second curve that never moves (`compare`), a level (`niveau`), a logarithmic vertical
#   axis (`echelle=log`);
# - loi: a bar chart, famille=binomiale (n, p) or finie (values and probabilities), with a tail from `seuil`;
# - frequence: an experiment repeated n times (piece, de, urne, pari). The draws are made here, from `graine`, and
#   written in the card: the figure reads them, so that both languages show the same series.
#
# Shared rules (sliders, numbers written with a dot, messages) are those of manip.py.

import math
import random
import re
from collections.abc import Mapping
from dataclasses import dataclass, replace
from fractions import Fraction
from typing import Any

from academy.tools.manip import AXIS_NAME_MAX, Model, Reader, number_of, text_of

MAX_TRIALS = 100                # loi binomiale: 101 bars are still apart on a phone
MAX_ISSUES = 12                 # values of a finite law, faces of a die
MAX_DRAWS = 2000                # frequence: one character of the card per draw
SEED_MAX = 999999
EXPERIENCE_MAX = 40
# Values written without being asked, that `sans` takes off a figure: the student has not met them yet.
_REMOVABLE = ('racines', 'sommet', 'delta', 'esperance', 'ecart_type')

_ALL_NAMES = ('nom_x', 'nom_y', 'nom_a', 'nom_b', 'lettre')
_CURVE = Model(required=(), optional=(), computed=('image',), time=False, axes=('x_min', 'x_max', 'y_min', 'y_max'),
               needed=('x_min', 'x_max'), shared=('x_min', 'x_max'), units=('unite_x', 'unite_y'), texts=_ALL_NAMES,
               options=('echelle', 'trace', 'compare'))
_COMPUTED_WITH = {'antecedent': 'niveau', 'image': 'x', 'image_b': 'x'}      # a value that needs a quantity


def _curve(required: tuple[str, ...], *computed: str, order: tuple[str, ...] = (),
           options: tuple[str, ...] = ()) -> Model:
    names = (*_ALL_NAMES, 'nom_zero') if 'racines' in computed else _ALL_NAMES
    return replace(_CURVE, required=required, texts=names, order=(*(order or required), 'niveau', 'x'),
                   computed=('image', *computed, 'antecedent', 'image_b', 'compare'), options=(*options, *_CURVE.options))


FAMILIES: Mapping[str, Mapping[str, Model]] = {
    'fonction': {
        'affine': _curve(('m', 'p'), 'racines'),
        'trinome': _curve(('a', 'b', 'c'), 'racines', 'sommet', 'delta'),
        'exponentielle': _curve(('u0', 'taux')),
        'logarithme': _curve((), order=('k', 'base')),
        'option': _curve(('k', 'prime'), 'seuil', options=('type',)),
        'cout': _curve(('a', 'b')),
    },
    'loi': {
        'binomiale': Model(required=('n', 'p'), optional=(), computed=('esperance', 'ecart_type', 'cumul'), time=False,
                           units=(), texts=('nom_x',), order=('n', 'p', 'seuil'), options=('cote', 'y_max')),
        'finie': Model(required=(), optional=(('mise', '0'),), computed=('esperance', 'ecart_type', 'cumul'),
                       time=False, units=('unite_x',), texts=('nom_x',), order=('mise', 'seuil'),
                       options=('valeurs', 'probas', 'cote', 'y_max')),
    },
    'frequence': {
        'piece': Model(required=('n',), optional=(), computed=('effectif', 'frequence', 'probabilite'), time=False,
                       axes=('y_min', 'y_max'), units=(), texts=('nom_a', 'nom_b'), order=('n',),
                       options=('p', 'graine', 'experience')),
        'de': Model(required=('n',), optional=(), computed=('effectif', 'frequence', 'probabilite'), time=False,
                    axes=('y_min', 'y_max'), units=(), texts=('nom_a',), order=('n',),
                    options=('faces', 'favorables', 'graine', 'experience')),
        'urne': Model(required=('n',), optional=(), computed=('effectif', 'frequence', 'probabilite'), time=False,
                      axes=('y_min', 'y_max'), units=(), texts=('nom_a', 'nom_b'), order=('n',),
                      options=('boules', 'gagnantes', 'graine', 'experience')),
        'pari': Model(required=('n',), optional=(), computed=('total', 'moyenne', 'esperance'), time=False,
                      axes=('y_min', 'y_max'), units=('unite_x',), texts=(), order=('n',),
                      options=('valeurs', 'probas', 'graine', 'experience')),
    },
}
_LETTERS = {'affine': 'mp', 'trinome': 'abc', 'exponentielle': 'u', 'logarithme': 'k', 'option': 'k', 'cout': 'ab'}
_FRACTION_RE = re.compile(r'[0-9]+(?:\.[0-9]+)?\Z|[0-9]+/[1-9][0-9]*\Z')
_LETTER_RE = re.compile(r'[a-z]\Z')


def compile_maths(modele: str, attrs: Mapping[str, str]) -> tuple[dict[str, Any] | None, list[str]]:
    families = FAMILIES[modele]
    famille = attrs.get('famille')
    if famille not in families:
        start = 'famille absente' if famille is None else f'famille={famille} : famille inconnue'
        return None, [f'{start} pour modele={modele} (admises : {", ".join(families)})']
    reader = {'fonction': _FunctionReader, 'loi': _LawReader, 'frequence': _DrawReader}[modele]
    return reader(modele, famille, attrs).run()


@dataclass(frozen=True)
class Curve:
    """A function of one of the six families, for its values only."""
    famille: str
    values: Mapping[str, Fraction]
    kind: str = 'call'

    def at(self, x: Fraction) -> float:
        """f(x), or NaN out of the domain. The app computes the same thing (engine/manip/maths.ts)."""
        v = self.values
        if self.famille == 'affine':
            return float(v['m'] * x + v['p'])
        if self.famille == 'trinome':
            return float(v['a'] * x * x + v['b'] * x + v['c'])
        if self.famille == 'exponentielle':
            return float(v['u0']) * float(1 + v['taux']) ** float(x)
        if self.famille == 'option':
            return float(max(x - v['k'] if self.kind == 'call' else v['k'] - x, Fraction(0)) - v['prime'])
        if x <= 0:
            return math.nan
        if self.famille == 'cout':
            return float(v['a'] / x + v['b'] * x)
        return math.log(x) * float(v['k']) if 'k' in v else math.log(x) / math.log(v['base'])


class _MathsReader(Reader):
    def __init__(self, modele: str, famille: str, attrs: Mapping[str, str]) -> None:
        super().__init__(modele, FAMILIES[modele][famille], attrs)
        self.famille = famille

    def named(self) -> str:
        return f'modele={self.modele} famille={self.famille}'

    def check_names(self) -> None:
        allowed = ('famille', 'sans') if self.removable() else ('famille',)
        self.model = replace(self.model, options=(*allowed, *self.model.options))
        super().check_names()

    def spec(self, values: Mapping[str, Fraction], sliders: Mapping[str, tuple[Fraction, Fraction, Fraction]],
             axes: Mapping[str, Fraction], **more: Any) -> dict[str, Any]:
        """The ManipSpec of types.ts: the fields of every model, then those of this one."""
        base = {'modele': self.modele, 'famille': self.famille,
                'valeurs': {name: number_of(value) for name, value in values.items()},
                'curseurs': [{'nom': name, 'min': number_of(low), 'max': number_of(high), 'pas': number_of(step)}
                             for name, (low, high, step) in sliders.items()],
                'axes': {name: number_of(value) for name, value in axes.items()}, 'unites': self.plain_units(),
                'masquer': self.hidden(values), 'lettre': self.letter(), 'noms': self.all_names()}
        more['sans'] = self.removed(base['masquer'])
        return base | {key: value for key, value in more.items() if value is not None}

    def removable(self) -> tuple[str, ...]:
        names = tuple(name for name in _REMOVABLE if name in self.model.computed and self.modele != 'frequence')
        return (*names, 'formule') if self.modele == 'fonction' else names

    def removed(self, hidden: list[str]) -> list[str] | None:
        """`sans=racines,delta`: these values and their signs are never on the figure, even after the answer."""
        if 'sans' not in self.attrs or not self.removable():
            return None
        names = [name.strip() for name in self.attrs['sans'].split(',') if name.strip()]
        if not names:
            self.fail('sans est vide')
        for name in names:
            if name not in self.removable():
                self.fail(f'sans={name} : seuls {", ".join(self.removable())} s\'enlèvent de cette figure')
            elif name in hidden:
                self.fail(f'sans={name} : déjà dans masquer, choisis l\'un des deux')
        return names

    def plain_units(self) -> dict[str, str]:
        out = {}
        for key in self.model.units:
            unit = self.attrs.get(key, '')
            if len(unit) > 8:
                self.fail(f'{key}={unit} : 8 caractères au plus')
            out[key[-1]] = unit
        return out

    def hidden(self, values: Mapping[str, Fraction]) -> list[str]:
        names = super().hidden(values)
        for name in names:
            need = _COMPUTED_WITH.get(name)
            if need and need not in values:
                self.fail(f'masquer={name} : la figure ne montre pas cette valeur sans « {need} »')
            elif name in ('image_b', 'compare') and 'compare' not in self.attrs:
                self.fail(f'masquer={name} : il n\'y a pas de seconde courbe (compare=…)')
            elif name in ('cumul', 'seuil') and self.modele == 'loi' and 'seuil' not in values:
                self.fail(f'masquer={name} : la figure n\'a pas de seuil')
        return names

    def letter(self) -> str:
        letter = self.attrs.get('lettre', 'x')
        if 'lettre' in self.attrs and (not _LETTER_RE.match(letter) or letter in 'efg' + _LETTERS.get(self.famille, '')):
            taken = ', '.join(sorted(set('efg' + _LETTERS.get(self.famille, ''))))
            self.fail(f'lettre={letter} : une seule minuscule, autre que {taken} (la lettre de la variable)')
        return letter

    def all_names(self) -> dict[str, str]:
        out = {}
        for key in self.model.texts:
            if key == 'lettre' or key not in self.attrs:
                continue
            name, most = self.attrs[key].strip(), AXIS_NAME_MAX if key in ('nom_x', 'nom_y') else 18
            if not name or len(name) > most:
                self.fail(f'{key}={name} : de 1 à {most} caractères')
            out[key.removeprefix('nom_')] = name
        if self.modele == 'fonction' and len(out.get('a', '')) + len(out.get('b', '')) > 28:
            self.fail('nom_a et nom_b : 28 caractères au plus à eux deux (ils sont côte à côte sur un téléphone)')
        return out

    def choice(self, key: str, allowed: tuple[str, ...], default: str | None = None) -> str | None:
        raw = self.attrs.get(key, default)
        if raw is not None and raw not in allowed:
            self.fail(f'{key}={raw} : valeurs admises {", ".join(allowed)}')
        return raw

    def whole(self, name: str, value: Fraction, low: int, high: int) -> bool:
        if value.denominator != 1 or not low <= value <= high:
            self.fail(f'{name}={text_of(value)} : nombre entier de {low} à {high} attendu')
            return False
        return True

    def whole_slider(self, name: str, values: Mapping[str, Fraction],
                     sliders: Mapping[str, tuple[Fraction, Fraction, Fraction]], low: int, high: int) -> None:
        """A quantity that counts: its start, its bounds and its step are whole numbers."""
        if name in sliders:
            bottom, top, step = sliders[name]
            if self.whole(f'{name}_min', bottom, low, high) and self.whole(f'{name}_max', top, low, high):
                self.whole(f'{name}_pas', step, 1, high)
        elif name in values:
            self.whole(name, values[name], low, high)

    def law(self) -> tuple[list[Fraction], list[Fraction]]:
        """`valeurs` and `probas` of a finite law, sorted by value."""
        values = [self.item('valeurs', text, signed=True) for text in self.listed('valeurs')]
        raw = self.attrs.get('probas', '')
        chances = [Fraction(1, len(values))] * len(values) if raw == 'egales' and values else [
            self.item('probas', text) for text in self.listed('probas')]
        if self.problems:
            return [], []
        if not 2 <= len(values) <= MAX_ISSUES:
            self.fail(f'valeurs : {len(values)} valeur(s), de 2 à {MAX_ISSUES} attendues')
        elif len(set(values)) < len(values):
            self.fail('valeurs : la même valeur est donnée deux fois, additionne ses probabilités')
        elif len(chances) != len(values):
            self.fail(f'probas : {len(chances)} probabilité(s) pour {len(values)} valeurs')
        elif sum(chances) != 1:
            self.fail(f'probas : leur somme est {sum(chances)}, pas 1 (une fraction s\'écrit 1/6, l\'équiprobabilité '
                      'egales)')
        else:
            pairs = sorted(zip(values, chances))
            return [value for value, _ in pairs], [chance for _, chance in pairs]
        return [], []

    def listed(self, key: str) -> list[str]:
        raw = self.attrs.get(key, '')
        if not raw:
            self.fail(f'« {key} » absent ({self.named()}) : des nombres séparés par des virgules, sans espace')
        return raw.split(',') if raw else []

    def item(self, key: str, text: str, signed: bool = False) -> Fraction:
        body = text.removeprefix('-') if signed else text
        if not _FRACTION_RE.match(body) or (signed and '/' in body):
            self.fail(f'{key} : « {text} » illisible (nombres avec un point, séparés par des virgules, sans espace'
                      + ('' if signed else ' ; une probabilité peut être une fraction, 1/6') + ')')
            return Fraction(0)
        return Fraction(text)


class _FunctionReader(_MathsReader):
    def run(self) -> tuple[dict[str, Any] | None, list[str]]:
        attrs, model = self.attrs, self.model
        kind = self.choice('type', ('call', 'put'), 'call') if self.famille == 'option' else None
        scale = self.choice('echelle', ('log',))
        trace = self.choice('trace', ('complet',))
        other, extra = self.compared()
        self.model = replace(model, options=(*model.options, *extra))
        self.check_names()
        if self.famille == 'logarithme' and ('k' in attrs) == ('base' in attrs):
            self.fail('famille=logarithme : donne k (pour k·ln x) ou base (pour le logarithme de cette base), '
                      'l\'un des deux')
        values, axes = self.values(), self.axes()
        sliders = self.sliders(values, axes)
        second = None if other is None else {
            'famille': other.famille, 'valeurs': {name: number_of(value) for name, value in other.values.items()},
            **({'type': other.kind} if other.famille == 'option' else {})}
        spec = self.spec(values, sliders, axes, type=kind, echelle=scale, trace=trace, compare=second)
        if not self.problems:
            self.check_domain(values, axes, sliders, scale, other)
        if not self.problems:
            self.check_opening(Curve(self.famille, values, kind or 'call'), values, axes)
        return (None, self.problems) if self.problems else (spec, [])

    def compared(self) -> tuple[Curve | None, tuple[str, ...]]:
        """(second curve, its attributes): compare=affine compare_m=50 compare_p=1000."""
        famille = self.attrs.get('compare')
        if famille is None:
            return None, ()
        if famille not in FAMILIES['fonction']:
            self.fail(f'compare={famille} : famille inconnue (admises : {", ".join(FAMILIES["fonction"])})')
            return None, ()
        names = FAMILIES['fonction'][famille].order[:-2]
        given = {name: self.number(f'compare_{name}') for name in names if f'compare_{name}' in self.attrs}
        wanted = [name for name in names if name not in given] if famille != 'logarithme' or len(given) != 1 else []
        if wanted:
            self.fail(f'compare={famille} : ajoute {" et ".join(f"compare_{name}=…" for name in wanted)}'
                      if famille != 'logarithme' else 'compare=logarithme : ajoute compare_k=… ou compare_base=…')
        kind = self.choice('compare_type', ('call', 'put'), 'call') if famille == 'option' else 'call'
        keys = tuple(f'compare_{name}' for name in names) + (('compare_type',) if famille == 'option' else ())
        if wanted or None in given.values():
            return None, keys
        curve = Curve(famille, given, kind or 'call')                      # type: ignore[arg-type]
        self.check_parameters(famille, 'compare_', {name: (value, value) for name, value in curve.values.items()})
        return curve, keys

    def check_parameters(self, famille: str, before: str, reach: Mapping[str, tuple[Fraction, Fraction]]) -> None:
        """What a family needs, for the lowest and highest settings of its parameters."""
        if famille == 'exponentielle' and reach['taux'][0] <= -1:
            self.fail(f'{before}taux={text_of(reach["taux"][0])} : un taux est plus grand que -1 (5 % s\'écrit 0.05)')
        if famille == 'exponentielle' and reach['taux'][1] > 5:
            self.fail(f'{before}taux={text_of(reach["taux"][1])} : 5 % s\'écrit 0.05')
        if famille == 'logarithme' and 'base' in reach and reach['base'][0] <= 1:
            self.fail(f'{before}base={text_of(reach["base"][0])} : une base est plus grande que 1')
        if famille == 'cout' and (reach['a'][0] <= 0 or reach['b'][0] <= 0):
            self.fail(f'{before}a et {before}b : deux nombres positifs, pour a/x + b·x')
        if famille == 'option' and (reach['k'][0] <= 0 or reach['prime'][0] < 0):
            self.fail(f'{before}k et {before}prime : un prix d\'exercice positif, une prime positive ou nulle')

    def check_domain(self, values: Mapping[str, Fraction], axes: Mapping[str, Fraction],
                     sliders: Mapping[str, tuple[Fraction, Fraction, Fraction]], scale: str | None,
                     other: Curve | None) -> None:
        reach = {name: sliders[name][:2] if name in sliders else (value, value) for name, value in values.items()}
        self.check_parameters(self.famille, '', reach)
        start = reach['x'][0] if 'x' in reach else None
        families = {self.famille, other.famille if other else self.famille}
        if 'cout' in families and axes['x_min'] <= 0:
            self.fail(f'x_min={text_of(axes["x_min"])} : a/x n\'existe que pour x > 0 (x_min=10 par exemple)')
        elif families & {'logarithme', 'option'} and axes['x_min'] < 0:
            self.fail(f'x_min={text_of(axes["x_min"])} : '
                      + ('un logarithme n\'existe que pour x > 0' if 'logarithme' in families else 'un cours n\'est pas négatif'))
        elif self.famille == 'logarithme' and start is not None and start <= 0:
            self.fail(f'x={text_of(start)} : un logarithme n\'existe que pour x > 0 (x_min=1 par exemple)')
        if 'x' in values and not axes['x_min'] <= values['x'] <= axes['x_max']:
            self.fail(f'x={text_of(values["x"])} hors de l\'axe ({text_of(axes["x_min"])} à {text_of(axes["x_max"])})')
        if scale == 'log' and not self.problems:
            if self.famille != 'exponentielle':
                self.fail('echelle=log : pour famille=exponentielle seulement, dont les valeurs restent positives')
            elif reach['u0'][0] <= 0 or reach.get('niveau', (Fraction(1),))[0] <= 0 or axes.get('y_min', Fraction(1)) <= 0:
                self.fail('echelle=log : u0, niveau et y_min doivent être positifs')
            elif other and not all(other.at(axes[bound]) > 0 for bound in ('x_min', 'x_max')):
                self.fail('echelle=log : la seconde courbe doit rester positive')

    def check_opening(self, curve: Curve, values: Mapping[str, Fraction], axes: Mapping[str, Fraction]) -> None:
        if 'x' in values and 'y_min' in axes:
            y = curve.at(values['x'])
            if not axes['y_min'] <= y <= axes['y_max']:
                self.fail(f'à l\'ouverture, le point est en y = {y:g}, hors de l\'axe (y_min={text_of(axes["y_min"])}, '
                          f'y_max={text_of(axes["y_max"])})')


class _LawReader(_MathsReader):
    def run(self) -> tuple[dict[str, Any] | None, list[str]]:
        self.check_names()
        side = self.choice('cote', ('droite', 'gauche', 'egal'), 'droite' if 'seuil' in self.attrs else None)
        if 'cote' in self.attrs and 'seuil' not in self.attrs:
            self.fail('cote sans seuil : ajoute seuil=…')
        issues = None
        if self.famille == 'finie':
            outcomes, chances = self.law()
            issues = [{'valeur': number_of(value), 'proba': float(chance)} for value, chance in zip(outcomes, chances)]
        values = self.values()
        sliders = self.sliders(values, {})
        if self.famille == 'binomiale' and not self.problems:
            self.whole_slider('n', values, sliders, 1, MAX_TRIALS)
            self.whole_slider('seuil', values, sliders, 0, MAX_TRIALS)
            low, high = sliders['p'][:2] if 'p' in sliders else (values['p'], values['p'])
            if low < 0 or high > 1:
                self.fail(f'p va de {text_of(low)} à {text_of(high)} : une probabilité est entre 0 et 1')
        top = self.number('y_max') if 'y_max' in self.attrs else None
        if top is not None and not 0 < top <= 1:
            self.fail(f'y_max={text_of(top)} : le haut de l\'axe des probabilités, entre 0 et 1')
        spec = self.spec(values, sliders, {} if top is None else {'y_max': top}, cote=side, issues=issues)
        return (None, self.problems) if self.problems else (spec, [])


class _DrawReader(_MathsReader):
    def run(self) -> tuple[dict[str, Any] | None, list[str]]:
        self.check_names()
        issues = self.issues()
        values, axes = self.values(), self.axes()
        sliders = self.sliders(values, axes)
        seed = self.integer('graine', 1, 0, SEED_MAX)
        if not self.problems:
            self.whole_slider('n', values, sliders, 0, MAX_DRAWS)
        if not self.problems and 'n' not in sliders:
            self.fail('le nombre de répétitions n est le curseur de cette figure : ajoute n_min, n_max et n_pas')
        if self.problems or seed is None:
            return None, self.problems
        chances, weights = [chance for _, _, chance, _ in issues], self.weights(issues)
        count = int(sliders['n'][1])
        series = draws(chances, seed, count)
        if not _typical(series, chances, weights):
            other = next((k for k in range(1, 200) if _typical(draws(chances, k, count), chances, weights)), None)
            self.fail(f'graine={seed} : après {count} répétitions, le résultat est encore loin de la valeur théorique (plus de '
                      '2 écarts-types), l\'étudiant conclurait à tort' + (f' ; essaie graine={other}' if other else ''))
        experience = self.attrs['experience'].strip() if 'experience' in self.attrs else None
        if experience is not None and not 0 < len(experience) <= EXPERIENCE_MAX:
            self.fail(f'experience={experience} : de 1 à {EXPERIENCE_MAX} caractères')
        spec = self.spec(values, sliders, axes, tirages=series, experience=experience, issues=[
            {'nom': name, 'valeur': number_of(value), 'proba': float(chance), 'favorable': good}
            for name, value, chance, good in issues])
        return (None, self.problems) if self.problems else (spec, [])

    def weights(self, issues: list[tuple[str, Fraction, Fraction, bool]]) -> list[Fraction]:
        """What one draw adds: the gain of a bet, or 1 for a favourable outcome."""
        return [value if self.famille == 'pari' else Fraction(good) for _, value, _, good in issues]

    def integer(self, key: str, default: int | None, low: int, high: int) -> int | None:
        if key not in self.attrs and default is not None:
            return default
        if key not in self.attrs:
            self.fail(f'« {key} » absent ({self.named()})')
            return None
        value = self.number(key)
        return int(value) if value is not None and self.whole(key, value, low, high) else None

    def issues(self) -> list[tuple[str, Fraction, Fraction, bool]]:
        """(name, value, probability, favourable?) of every outcome. The figure counts the favourable ones, or adds
        up the values of a bet."""
        if self.famille == 'pari':
            outcomes, chances = self.law()
            return [(text_of(value), value, chance, True) for value, chance in zip(outcomes, chances)]
        if self.famille == 'de':
            faces = self.integer('faces', 6, 2, MAX_ISSUES)
            good = {self.item('favorables', text) for text in self.listed('favorables')}
            if faces is None or self.problems:
                return []
            wrong = sorted(value for value in good if value.denominator != 1 or not 1 <= value <= faces)
            if wrong or len(good) == faces:
                self.fail(f'favorables={self.attrs["favorables"]} : des faces entre 1 et {faces}, pas toutes')
            return [(str(k), Fraction(k), Fraction(1, faces), Fraction(k) in good) for k in range(1, faces + 1)]
        if self.famille == 'urne':
            total, good = self.integer('boules', None, 2, 1000), self.integer('gagnantes', None, 1, 999)
            if total is None or good is None:
                return []
            if good >= total:
                self.fail(f'gagnantes={good} : moins que boules={total}')
            chance, names = Fraction(good, total), ('gagnante', 'autre')
        else:
            chance, names = self.number('p') if 'p' in self.attrs else Fraction(1, 2), ('pile', 'face')
            if chance is None:
                return []
            if not 0 < chance < 1:
                self.fail(f'p={text_of(chance)} : entre 0 et 1, bornes exclues')
        first, second = (self.attrs.get(key, default) for key, default in zip(('nom_a', 'nom_b'), names))
        return [(first, Fraction(1), chance, True), (second, Fraction(0), 1 - chance, False)]


def _typical(series: str, chances: list[Fraction], weights: list[Fraction]) -> bool:
    """Does the series end within 2 standard deviations of its limit?"""
    mean = sum(weight * chance for weight, chance in zip(weights, chances))
    spread = math.sqrt(sum((weight - mean) ** 2 * chance for weight, chance in zip(weights, chances)))
    total = sum(weights[int(char, 12)] for char in series)
    return not series or abs(float(total / len(series) - mean)) <= 2 * spread / math.sqrt(len(series))


def draws(chances: list[Fraction], seed: int, count: int) -> str:
    """`count` independent draws, one character each: the index of the outcome in base 12."""
    rng = random.Random(seed)
    limits, total = [], Fraction(0)
    for chance in chances:
        total += chance
        limits.append(total)
    out = []
    for _ in range(count):
        shot = Fraction(rng.random())
        out.append('0123456789ab'[next(k for k, limit in enumerate(limits) if shot < limit)])
    return ''.join(out)


# --- What a figure shows, for the author ---------------------------------------------------------------------

def binomial(n: int, p: Fraction) -> list[Fraction]:
    return [math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]


def _positions(spec: Mapping[str, Any], name: str, most: int = 41) -> list[float]:
    """The positions of a slider (every one, or evenly chosen), or its fixed value."""
    slider = next((s for s in spec['curseurs'] if s['nom'] == name), None)
    if slider is None:
        return [spec['valeurs'][name]] if name in spec['valeurs'] else []
    count = round((slider['max'] - slider['min']) / slider['pas'])
    jump = max(1, math.ceil(count / (most - 1)))
    return [round(slider['min'] + k * slider['pas'], 10) for k in range(0, count + 1, jump)]


def _law(spec: Mapping[str, Any], values: Mapping[str, Any]) -> list[tuple[Fraction, Fraction]]:
    """(value, probability) of every outcome of a `loi` figure."""
    exact = {name: Fraction(str(value)) for name, value in values.items()}
    if spec['famille'] == 'binomiale':
        return [(Fraction(k), chance) for k, chance in enumerate(binomial(int(exact['n']), exact['p']))]
    return [(Fraction(str(issue['valeur'])) - exact['mise'], Fraction(issue['proba']).limit_denominator(10 ** 6))
            for issue in spec['issues']]


def shown(spec: Mapping[str, Any], values: Mapping[str, Any]) -> dict[str, float | None]:
    """The values that a figure computes for some settings. engine/manip/maths.ts computes the same ones: the parity
    is checked by golden_web.py and app/tests/grading.parity.test.ts."""
    if spec['modele'] == 'fonction':
        curve = Curve(spec['famille'], {name: Fraction(str(value)) for name, value in values.items()},
                      spec.get('type', 'call'))
        y = curve.at(Fraction(str(values['x']))) if 'x' in values else math.nan
        return {'image': None if math.isnan(y) else y}
    if spec['modele'] == 'loi':
        law = _law(spec, values)
        mean = sum(value * chance for value, chance in law)
        out = {'esperance': float(mean),
               'ecart_type': math.sqrt(sum((value - mean) ** 2 * chance for value, chance in law))}
        if 'seuil' in values:
            start = Fraction(str(values['seuil']))
            side = {'droite': lambda v: v >= start, 'gauche': lambda v: v <= start, 'egal': lambda v: v == start}[spec['cote']]
            out['cumul'] = float(sum(chance for value, chance in law if side(value)))
        return out
    drawn = [spec['issues'][int(char, 12)] for char in spec['tirages'][:int(values['n'])]]
    if spec['famille'] == 'pari':
        return {'total': float(sum(Fraction(str(issue['valeur'])) for issue in drawn))}
    return {'total': float(sum(issue['favorable'] for issue in drawn))}


def report(spec: Mapping[str, Any]) -> list[str]:
    """What the figure writes along its x or its n, for the author; the other sliders are at their opening values."""
    values = spec['valeurs']
    if spec['modele'] == 'frequence':
        lines = []
        for n in _positions(spec, 'n'):
            total = shown(spec, {'n': n})['total'] or 0
            words = ('total', 'gain moyen') if spec['famille'] == 'pari' else ('effectif', 'fréquence')
            lines.append(f'n = {n:g} : {words[0]} {total:g}' + (f', {words[1]} {total / n:.4f}' if n else ''))
        return lines
    if spec['modele'] == 'fonction':
        lines = [f'x = {x:g} : f(x) = {y:.6g}' for x in _positions(spec, 'x')
                 if (y := shown(spec, {**values, 'x': x})['image']) is not None]
        return lines or ['pas de x sur cette figure']
    if spec['modele'] != 'loi':
        return ['les attributs sont justes']
    law = _law(spec, values)
    numbers = shown(spec, values)
    return [f'espérance {numbers["esperance"]:.6g}, écart-type {numbers["ecart_type"]:.6g}'] + [
        f'{float(value):g} : P(X = {float(value):g}) = {float(chance):.6f}, P(X <= {float(value):g}) = '
        f'{float(sum(c for v, c in law if v <= value)):.6f}, P(X >= {float(value):g}) = '
        f'{float(sum(c for v, c in law if v >= value)):.6f}' for value, chance in law]
