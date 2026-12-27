from __future__ import annotations

# The « manipuler » card (docs/quant_academy/V2.md §3.3): the student moves sliders to answer a question.
#
# `compile_manip(attrs)` reads the attributes of a `:::manipuler` block of cartes.md that belong to the figure
# (everything but ref, kp, titre, id and confiance) and returns (spec, problems): `spec` is the `ManipSpec` of
# app/src/content/types.ts (plain dict, fixed key order), `problems` a list of French sentences. cards.py turns
# them into E020 errors. The physics and the drawing are in the app (app/src/engine/manip/,
# app/src/screens/lesson/manip/): nothing is computed here but the checks and the draws of an experiment.
#
# The models of motion are here; those of functions and probabilities (fonction, loi, frequence), which also have a
# `famille`, are in manip_maths.py; those of calculus and linear algebra (secante, limite, combinaison, matrice) are in
# manip_analyse.py.
#
#     python3 -m academy.tools.manip modele=frequence famille=de favorables=6 graine=4 n=0 n_min=0 n_max=600 n_pas=10
#
# prints what the figure shows for its settings: an author checks a key with it.
#
# Rules shared by every model:
# - `g=…` is the starting value of the quantity g; `g_min`, `g_max` and `g_pas` together make it adjustable,
#   without them it is fixed. At least one quantity is adjustable.
# - the time axis goes from 0 to `t_max`; when t is adjustable, `t_max` is also the end of its slider.
# - numbers are written with a dot. All checks are exact (Fraction), so that 0.1 steps never drift.

import re
import sys
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from fractions import Fraction
from typing import Any

MAX_SLIDERS = 4                 # what a phone screen holds with the question under it
MAX_POSITIONS = 401             # positions of one slider
MAX_STEPS = 200                 # pas_a_pas: computed points at the smallest dt
NAME_MAX = 18                   # characters of nom_a, nom_b
UNIT_MAX = 8
AXIS_NAME_MAX = 22              # characters of nom_x, nom_y

_NUMBER_RE = re.compile(r'-?[0-9]+(?:\.[0-9]+)?\Z')
_LETTER_RE = re.compile(r'[a-z]\Z')


@dataclass(frozen=True)
class Model:
    required: tuple[str, ...]                    # quantities that need a starting value
    optional: tuple[tuple[str, str], ...]        # (quantity, default starting value)
    computed: tuple[str, ...]                    # values the figure computes and shows (masquer)
    axes: tuple[str, ...] = ()                   # optional axis bounds, by pairs (x_min, x_max)
    pair: tuple[str, ...] = ()                   # second mobile, second vector: all or none
    time: bool = True                            # has a time axis (t_max required)
    units: tuple[str, ...] = ('unite_x', 'unite_t', 'unite_v')
    texts: tuple[str, ...] = ()                  # lettre, nom_a, nom_b
    order: tuple[str, ...] = ()                  # order of the sliders on screen
    shared: tuple[str, ...] = ()                 # bounds of a slider that are first those of an axis
    needed: tuple[str, ...] = ()                 # required axis bounds
    options: tuple[str, ...] = ()                # other attributes (type, echelle, favorables…)


MODELS: Mapping[str, Model] = {
    'position': Model(
        required=('x0', 'v'), optional=(('t', '0'),), pair=('x0b', 'vb'), computed=('x', 'xb'), shared=('t_max',),
        axes=('x_min', 'x_max'), texts=('lettre', 'nom_a', 'nom_b'), order=('x0', 'v', 'x0b', 'vb', 't')),
    'vecteurs': Model(
        required=('ax', 'ay'), optional=(), pair=('bx', 'by'), time=False,
        computed=('norme_a', 'norme_b', 'somme', 'norme_somme'), axes=('x_min', 'x_max', 'y_min', 'y_max'),
        units=('unite_x',), texts=('nom_a', 'nom_b'), order=('ax', 'ay', 'bx', 'by')),
    'acceleration': Model(
        required=('v0', 'a'), optional=(('x0', '0'), ('t', '0')), computed=('v', 'x'), shared=('t_max',),
        axes=('v_min', 'v_max', 'x_min', 'x_max'), texts=('lettre',), order=('x0', 'v0', 'a', 't')),
    'pas_a_pas': Model(
        required=('a', 'dt'), optional=(('x0', '0'), ('v0', '0')), computed=('exact', 'calcule', 'ecart'),
        shared=('t_max',), axes=('x_min', 'x_max'), texts=('lettre',), order=('x0', 'v0', 'a', 'dt')),
}
_SECOND_ONLY = {'position': ('xb',), 'vecteurs': ('norme_b', 'somme', 'norme_somme')}   # need the second object
COMMON = ('modele', 'masquer')


FUNCTION_MODELS = ('fonction', 'loi', 'frequence')                # manip_maths.py
ANALYSIS_MODELS = ('secante', 'limite', 'combinaison', 'matrice')  # manip_analyse.py


def number_of(value: Fraction) -> int | float:
    return int(value) if value.denominator == 1 else float(value)



def text_of(value: Fraction) -> str:
    """A number as an author reads it back: 0,5 is written 0.5 in cartes.md."""
    return str(number_of(value))


def attributes_of(model: Model) -> tuple[str, ...]:
    """Every attribute of a model, in the order of the documentation."""
    out = ['modele']
    for name in model.order:
        out += [name, f'{name}_min', f'{name}_max', f'{name}_pas']
    if model.time and 't_max' not in out:
        out.append('t_max')
    return tuple(dict.fromkeys((*out, *model.axes, *model.options, *model.units, *model.texts, 'masquer')))


def allowed_attributes(modele: str) -> tuple[str, ...]:
    return attributes_of(MODELS[modele])


def compile_manip(attrs: Mapping[str, str]) -> tuple[dict[str, Any] | None, list[str]]:
    """(ManipSpec, problems) of a block; the spec is None when there is any problem."""
    modele = attrs.get('modele', '')
    if modele in FUNCTION_MODELS:
        from academy.tools import manip_maths                       # it builds on this module
        return manip_maths.compile_maths(modele, attrs)
    if modele in ANALYSIS_MODELS:
        from academy.tools import manip_analyse
        return manip_analyse.compile_analyse(modele, attrs)
    if modele not in MODELS:
        return None, [f'modele={modele} : modèle inconnu (admis : {", ".join((*MODELS, *FUNCTION_MODELS, *ANALYSIS_MODELS))})']
    return Reader(modele, MODELS[modele], attrs).run()


class Reader:
    def __init__(self, modele: str, model: Model, attrs: Mapping[str, str]) -> None:
        self.modele = modele
        self.model = model
        self.attrs = attrs
        self.problems: list[str] = []
        self.waiting = False                 # sliders are read elsewhere too (manip_analyse.py)

    def fail(self, message: str) -> None:
        self.problems.append(message)

    def number(self, key: str) -> Fraction | None:
        raw = self.attrs.get(key)
        if raw is None:
            return None
        if not _NUMBER_RE.match(raw):
            hint = ' (un point, pas de virgule)' if ',' in raw else ''
            self.fail(f'{key}={raw} : nombre attendu, par exemple -4 ou 0.5{hint}')
            return None
        return Fraction(raw)

    def named(self) -> str:
        return f'modele={self.modele}'

    def allowed(self) -> tuple[str, ...]:
        return attributes_of(self.model)

    def check_names(self) -> None:
        allowed = self.allowed()
        for key in self.attrs:
            if key not in allowed:
                self.fail(f'attribut « {key} » inconnu pour {self.named()} (admis : {", ".join(allowed)})')

    def run(self) -> tuple[dict[str, Any] | None, list[str]]:
        self.check_names()
        values = self.values()
        axes = self.axes()
        sliders = self.sliders(values, axes)
        spec = {'modele': self.modele, 'valeurs': {name: number_of(value) for name, value in values.items()},
                'curseurs': [{'nom': name, 'min': number_of(low), 'max': number_of(high), 'pas': number_of(step)}
                             for name, (low, high, step) in sliders.items()],
                'axes': {name: number_of(value) for name, value in axes.items()}, 'unites': self.units(),
                'masquer': self.hidden(values), 'lettre': self.letter(), 'noms': self.names(values)}
        if not self.problems:
            self.check_start(values, axes, sliders)
        return (None, self.problems) if self.problems else (spec, [])

    # quantities -------------------------------------------------------------------------------------------
    def values(self) -> dict[str, Fraction]:
        model, attrs = self.model, self.attrs
        given = [name for name in model.pair if name in attrs]
        if given and len(given) < len(model.pair):
            missing = next(name for name in model.pair if name not in attrs)
            self.fail(f'{given[0]} sans {missing} : {" et ".join(model.pair)} vont ensemble')
        defaults = dict(model.optional)
        out: dict[str, Fraction] = {}
        for name in model.order:
            if name in attrs:
                value = self.number(name)
                if value is not None:
                    out[name] = value
            elif name in defaults:
                out[name] = Fraction(defaults[name])
            elif name in model.required:
                self.fail(f'valeur de départ « {name} » absente ({self.named()} demande '
                          f'{", ".join(model.required)})')
            elif any(key in attrs and key not in model.shared for key in (f'{name}_min', f'{name}_max', f'{name}_pas')):
                self.fail(f'bornes de « {name} » sans valeur de départ : ajoute {name}=…')
        return out

    def axes(self) -> dict[str, Fraction]:
        out: dict[str, Fraction] = {}
        if self.model.time:
            if 't_max' not in self.attrs:
                self.fail('t_max absent : c\'est la fin de l\'axe du temps (et du curseur t s\'il y en a un)')
            value = self.number('t_max')
            if value is not None:
                if value <= 0:
                    self.fail(f't_max={self.attrs["t_max"]} : durée positive attendue')
                else:
                    out['t_max'] = value
        missing = [key for key in self.model.needed if key not in self.attrs]
        if missing:
            self.fail(f'{" et ".join(missing)} absent{"s" if len(missing) > 1 else ""} : ce sont les bornes de l\'axe '
                      'horizontal' + (' (et du curseur x s\'il y en a un)' if missing[0] in self.model.shared else ''))
        for low, high in zip(self.model.axes[::2], self.model.axes[1::2]):
            if missing and low in self.model.needed:
                continue
            if (low in self.attrs) != (high in self.attrs):
                self.fail(f'{low} et {high} (bornes d\'un axe) vont ensemble')
                continue
            bottom, top = self.number(low), self.number(high)
            if bottom is None or top is None:
                continue
            if bottom >= top:
                self.fail(f'{low}={self.attrs[low]} n\'est pas inférieur à {high}={self.attrs[high]}')
                continue
            out[low], out[high] = bottom, top
        return out

    def sliders(self, values: Mapping[str, Fraction], axes: Mapping[str, Fraction]
                ) -> dict[str, tuple[Fraction, Fraction, Fraction]]:
        out: dict[str, tuple[Fraction, Fraction, Fraction]] = {}
        attrs = self.attrs
        for name in self.model.order:
            keys = [f'{name}_min', f'{name}_max', f'{name}_pas']
            # t_max alone is the end of the time axis: it does not make t adjustable.
            written = [key for key in keys if key in attrs and key not in self.model.shared]
            if not written:
                continue
            missing = [key for key in keys if key not in attrs]
            if missing:
                self.fail(f'curseur {name} : borne manquante « {", ".join(missing)} » (un curseur a {name}_min, '
                          f'{name}_max et {name}_pas ; sans eux, {name} est fixe)')
                continue
            low, high, step = (self.number(key) for key in keys)
            if low is None or high is None or step is None:
                continue
            if step <= 0:
                self.fail(f'{name}_pas={attrs[f"{name}_pas"]} : le pas est un nombre positif')
                continue
            if low >= high:
                self.fail(f'{name}_min={attrs[f"{name}_min"]} n\'est pas inférieur à {name}_max={attrs[f"{name}_max"]}')
                continue
            if (high - low) % step != 0:
                self.fail(f'curseur {name} : le pas {text_of(step)} ne mène pas de {text_of(low)} à {text_of(high)} '
                          'en un nombre entier de crans')
                continue
            if (high - low) / step + 1 > MAX_POSITIONS:
                self.fail(f'curseur {name} : plus de {MAX_POSITIONS} positions, choisis un pas plus grand')
                continue
            if name in ('t', 'dt') and low < 0 or name == 'dt' and low == 0:
                self.fail(f'{name}_min={attrs[f"{name}_min"]} : '
                          + ('le temps commence à 0' if name == 't' else 'un pas de temps est positif'))
                continue
            start = values.get(name)
            if start is None:
                continue                                  # already reported
            if not low <= start <= high:
                self.fail(f'valeur de départ {name}={text_of(start)} hors des bornes du curseur '
                          f'({text_of(low)} à {text_of(high)})')
                continue
            if (start - low) % step != 0:
                self.fail(f'valeur de départ {name}={text_of(start)} entre deux crans du curseur '
                          f'({text_of(low)}, {text_of(low + step)}, …)')
                continue
            out[name] = (low, high, step)
        if not out and not self.problems and not self.waiting:
            self.fail('aucun curseur : donne <g>_min, <g>_max et <g>_pas à une grandeur au moins '
                      f'({", ".join(self.model.order)})')
        if len(out) > MAX_SLIDERS:
            self.fail(f'{len(out)} curseurs : {MAX_SLIDERS} au plus')
        return out

    # texts ------------------------------------------------------------------------------------------------
    def units(self) -> dict[str, str]:
        """Units by quantity; '' means no unit. The unit of a comes from those of v and t."""
        units = self.attrs
        for key in self.model.units:
            if len(units.get(key, '')) > UNIT_MAX:
                self.fail(f'{key}={units[key]} : {UNIT_MAX} caractères au plus')
        if self.modele == 'vecteurs':
            return {'x': units.get('unite_x', '')}
        x, t = units.get('unite_x', 'm'), units.get('unite_t', 's')
        v = units.get('unite_v', f'{x}/{t}')
        return {'x': x, 't': t, 'v': v, 'a': f'{x}/{t}²' if v == f'{x}/{t}' else f'{v}/{t}'}

    def hidden(self, values: Mapping[str, Fraction]) -> list[str]:
        raw = self.attrs.get('masquer', '')
        names = [name.strip() for name in raw.split(',') if name.strip()]
        if 'masquer' in self.attrs and not names:
            self.fail('masquer est vide')
        allowed = self.model.order + self.model.computed
        for name in names:
            if name not in allowed:
                self.fail(f'masquer={name} : grandeur inconnue pour {self.named()} (admises : '
                          f'{", ".join(allowed)})')
            elif (name in self.model.pair or name in _SECOND_ONLY.get(self.modele, ())) \
                    and self.model.pair[0] not in values:
                self.fail(f'masquer={name} : cette figure n\'a pas de {" ni de ".join(self.model.pair)}')
        return names

    def letter(self) -> str:
        letter = self.attrs.get('lettre', 'x')
        if not _LETTER_RE.match(letter) or letter in 'tva':
            self.fail(f'lettre={letter} : une seule minuscule, autre que t, v et a (la lettre de la position)')
        return letter

    def names(self, values: Mapping[str, Fraction]) -> dict[str, str]:
        out = {}
        for key in ('nom_a', 'nom_b'):
            if key not in self.attrs or key not in self.model.texts:
                continue
            name = self.attrs[key].strip()
            if not name or len(name) > NAME_MAX:
                self.fail(f'{key}={name} : de 1 à {NAME_MAX} caractères')
            elif key == 'nom_b' and self.model.pair[0] not in values:
                self.fail(f'nom_b sans {" ni ".join(self.model.pair)} : il n\'y a qu\'un objet')
            out[key[-1]] = name
        return out

    # the figure at the opening -----------------------------------------------------------------------------
    def check_start(self, values: Mapping[str, Fraction], axes: Mapping[str, Fraction],
                    sliders: Mapping[str, tuple[Fraction, Fraction, Fraction]]) -> None:
        t_max = axes.get('t_max')
        if self.modele == 'vecteurs':
            tips = {'a': ('ax', 'ay'), 'b': ('bx', 'by')} if 'bx' in values else {'a': ('ax', 'ay')}
            for name, (x, y) in tips.items():
                self.inside(axes, 'x', values[x], f'le vecteur {name}')
                self.inside(axes, 'y', values[y], f'le vecteur {name}')
            return
        assert t_max is not None
        t = values.get('t', t_max)
        if t > t_max or t < 0:
            self.fail(f't={text_of(t)} hors de l\'axe du temps (0 à t_max={text_of(t_max)})')
            return
        if self.modele == 'position':
            self.inside(axes, 'x', values['x0'] + values['v'] * t, 'le mobile')
            if 'x0b' in values:
                self.inside(axes, 'x', values['x0b'] + values['vb'] * t, 'le second mobile')
            return
        self.inside(axes, 'x', values['x0'] + values['v0'] * t + values['a'] * t * t / 2, 'le mobile')
        if self.modele == 'acceleration':
            self.inside(axes, 'v', values['v0'] + values['a'] * t, 'la vitesse')
            return
        low, high = sliders['dt'][:2] if 'dt' in sliders else (values['dt'], values['dt'])
        if low <= 0:
            self.fail(f'dt={text_of(low)} : un pas de temps est positif')
        elif high > t_max:
            self.fail(f'dt va jusqu\'à {text_of(high)} : plus que la durée t_max={text_of(t_max)}')
        elif t_max / low > MAX_STEPS:
            self.fail(f'dt={text_of(low)} pour une durée de {text_of(t_max)} : plus de {MAX_STEPS} pas, choisis un dt '
                      'plus grand')

    def inside(self, axes: Mapping[str, Fraction], axis: str, value: Fraction, what: str) -> None:
        if f'{axis}_min' in axes and not axes[f'{axis}_min'] <= value <= axes[f'{axis}_max']:
            self.fail(f'à l\'ouverture, {what} est en {number_of(value)}, hors de l\'axe ({axis}_min='
                      f'{text_of(axes[f"{axis}_min"])}, {axis}_max={text_of(axes[f"{axis}_max"])})')


def main(argv: Sequence[str]) -> int:
    """What the figure of a block shows, from its attributes: `modele=… famille=… …`."""
    from academy.tools import manip_analyse, manip_maths
    attrs = dict(word.split('=', 1) for word in argv if '=' in word)
    for key in ('ref', 'kp', 'titre', 'confiance', 'id'):
        attrs.pop(key, None)
    spec, problems = compile_manip(attrs)
    if spec is None:
        print('\n'.join(problems))
        return 1
    print('\n'.join((manip_analyse if spec['modele'] in ANALYSIS_MODELS else manip_maths).report(spec)))
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
