from __future__ import annotations

# academy/tools/manip_analyse.py: the figures « secante », « limite », « combinaison » and « matrice » of the
# « manipuler » card. The card itself (types.ts, linter, documentation) is tested in test_export_web.py; the values of the
# app are compared with these by golden_web.py (app/tests/manip.parity.test.ts).

import json
import math
import re
import shlex
import sys
from fractions import Fraction
from typing import Any

import pytest

from academy import paths
from academy.tools import golden_web, manip, manip_analyse
from test_export_web import check_object

STEPS = 'h=1 h_crans=-1,-0.1,-0.001,0.001,0.1,1'
SECANT = f'secante f="x^2" a=1 {STEPS} x_min=-1 x_max=3'
SEQUENCE = 'limite u="1 + (-1)^n/n" limite=1 epsilon=0.5 epsilon_crans=0.1,0.2,0.5 rang=1 rang_min=1 rang_max=30 rang_pas=1 n_max=40'
SWING = 'limite u="(-1)^n" limite=1 epsilon=0.5 rang=1 rang_min=1 rang_max=25 rang_pas=1 n_max=30'
HOLE = ('limite f="(x^2 - 1)/(x - 1)" en=1 limite=2 epsilon=0.5 epsilon_crans=0.2,0.5 delta=1 delta_min=0.1 delta_max=1 delta_pas=0.1 '
        'x_min=-1 x_max=3')
FAR = 'limite f="1/x" en=inf limite=0 epsilon=0.1 rang=1 rang_min=1 rang_max=20 rang_pas=1 x_min=1 x_max=30'
TARGET = 'combinaison ux=2 uy=1 vx=-1 vy=2 wx=4 wy=7 a=0 a_min=-4 a_max=4 a_pas=1 b=0 b_min=-4 b_max=4 b_pas=1'
FLAT = TARGET.replace('vx=-1 vy=2 wx=4 wy=7', 'vx=-4 vy=-2 wx=3 wy=3')
MATRIX = 'matrice a=2 b=1 c=1 d=2 d_min=-1 d_max=2 d_pas=0.5'


def _compile(figure: str) -> tuple[dict[str, Any] | None, list[str]]:
    return manip.compile_manip(dict(word.split('=', 1) for word in shlex.split(f'modele={figure}')))


def _spec(figure: str) -> dict[str, Any]:
    spec, problems = _compile(figure)
    assert problems == [] and spec is not None, problems
    return spec


# --- What the browser receives ------------------------------------------------------------------------------------

def test_spec_of_a_secant() -> None:
    spec = _spec(f'{SECANT} approximation=oui unite_x=s unite_y=m nom_y=position masquer=derivee sans=image')
    assert spec == {
        'modele': 'secante', 'valeurs': {'a': 1, 'h': 1}, 'axes': {'x_min': -1, 'x_max': 3},
        'curseurs': [{'nom': 'h', 'min': -1, 'max': 1, 'pas': 0, 'crans': [-1, -0.1, -0.001, 0.001, 0.1, 1]}],
        'unites': {'x': 's', 'y': 'm', 'taux': 'm/s'}, 'masquer': ['derivee'], 'sans': ['image'], 'lettre': 'x', 'noms': {'y': 'position'},
        'approximation': True, 'fonction': {'formule_md': '$f(x) = x^{2}$', 'calcul': 'x 2 ^', 'derivee': '2 x *'}}
    assert _spec(SECANT.replace('x^2', 't^2') + ' lettre=t')['fonction']['calcul'] == 'x 2 ^'      # the program always reads x


def test_spec_of_the_other_models() -> None:
    sequence = _spec(SEQUENCE)
    assert sequence['suite'] is True and sequence['lettre'] == 'n' and sequence['axes'] == {'n_min': 1, 'n_max': 40}
    assert [slider['nom'] for slider in sequence['curseurs']] == ['epsilon', 'rang'] and 'bande' not in sequence
    hole = _spec(f'{HOLE} bande=ouverte cote=droite')
    assert (hole['en'], hole['bande'], hole['cote']) == (1, 'ouverte', 'droite') and _spec(FAR)['en'] == 'inf'
    assert _spec(f'{TARGET} maillage=oui nom_a=λ')['noms'] == {'a': 'λ'} and _spec(f'{FLAT} inatteignable=oui')['inatteignable'] is True
    assert _spec(MATRIX)['valeurs'] == {'a': 2, 'b': 1, 'c': 1, 'd': 2}


def test_every_spec_matches_the_types_of_the_app() -> None:
    for figure in (SECANT, SEQUENCE, HOLE, FAR, TARGET, f'{FLAT} inatteignable=oui', f'{MATRIX} vx=1 vy=-1', f'{SWING} sans_limite=oui'):
        problems: list[str] = []
        check_object(json.loads(json.dumps(_spec(figure))), 'ManipSpec', figure, problems)
        assert problems == []


def test_every_model_has_a_parity_case() -> None:
    assert {case['spec']['modele'] for case in golden_web.golden_manip()} >= set(manip.ANALYSIS_MODELS)


# --- The mistakes of an author --------------------------------------------------------------------------------------

@pytest.mark.parametrize('figure, change, words', [
    (SECANT, ('f="x^2" ', ''), '« f » absent'),
    (SECANT, ('x^2', 'x^^2'), 'f="x^^2"'),
    (SECANT, ('x^2', 'z^2'), 'z'),
    (SECANT, (STEPS, 'h=1'), 'h est l\'écart que l\'étudiant réduit'),
    (SECANT, (STEPS, 'h=1 h_min=-1 h_max=1 h_pas=0.5'), 'h=0 est une position du curseur'),
    (SECANT, ('-0.001,0.001', '-0.00001,0.001'), '0.0001 au plus près de zéro'),
    (SECANT, ('0.1,1 ', '1,0.1 '), 'ordre croissant'),
    (SECANT, ('h=1 ', 'h=0.5 '), 'ce n\'est pas l\'une des positions'),
    (SECANT, ('h_crans=', 'h_pas=0.1 h_crans='), 'donne toutes les positions'),
    (SECANT, ('-0.1,', '-0.1;'), 'séparés par des virgules'),
    (SECANT, ('x_max=3', 'x_max=1.5'), 'sort de l\'axe'),
    (SECANT, ('x_min=-1 x_max=3', ''), 'x_min'),
    (SECANT, ('f="x^2" a=1', 'f="racine(x)" a=0'), 'n\'existe pas en a ou en a + h'),
    (SECANT, ('x_max=3', 'x_max=3 masquer=erreur'), 'ajoute approximation=oui'),
    (SECANT, ('x_max=3', 'x_max=3 approximation=oui sans=derivee'), 'se fait avec le nombre dérivé'),
    (SECANT, ('x_max=3', 'x_max=3 sans=taux'), 's\'enlèvent de cette figure'),
    (SECANT, ('x_max=3', 'x_max=3 approximation=non'), 'seule valeur admise, oui'),
    (SECANT, ('x_max=3', 'x_max=3 lettre=h'), 'une seule minuscule'),
    (SECANT, ('x^2', '1/(x + 1.01)^2'), 'donne y_min et y_max'),
    (SECANT, ('x_max=3', 'x_max=3 vitesse=2'), 'attribut « vitesse » inconnu'),
    (SEQUENCE, (' n_max=40', ''), 'n_max absent'),
    (SEQUENCE, ('rang_max=30', 'rang_max=60'), 'rang va de 1 à 60'),
    (SEQUENCE, ('rang=1 rang_min=1 rang_max=30 rang_pas=1', 'rang=1'), 'rang est ce que l\'étudiant cherche'),
    (SEQUENCE, ('rang_max=30', 'rang_max=5'), 'aucune position du curseur rang'),
    (SEQUENCE, ('0.1,0.2,0.5', '0.001,0.2,0.5'), 'trop fine pour être vue'),
    (SEQUENCE, ('0.1,0.2,0.5', '-0.1,0.2,0.5'), 'une largeur est un nombre positif'),
    (SEQUENCE, ('n_max=40', 'n_max=40 sans_limite=oui'), 'garde tout dans chaque bande'),
    (SEQUENCE, ('n_max=40', 'n_max=40 en=inf'), 'en'),
    (SWING, ('u="(-1)^n"', 'u="1/(n - 3)"'), 'un des termes tracés n\'existe pas'),
    (SWING, ('n_max=30', 'n_max=30'), 'écris sans_limite=oui'),
    (HOLE, ('en=1 ', ''), 'en'),
    (HOLE, ('en=1 ', 'en=9 '), 'hors de l\'axe'),
    (HOLE, ('delta_max=1 ', 'delta_max=5 '), 'sortent de l\'axe'),
    (HOLE, ('limite=2', 'limite=2.5'), 'aucune position du curseur delta'),
    (HOLE, ('x_max=3', 'x_max=3 cote=haut'), 'valeurs admises droite, gauche'),
    (FAR, ('rang_max=20', 'rang_max=30'), 'avant x_max=30'),
    (TARGET, ('ux=2 uy=1', 'ux=0 uy=0'), 'deux vecteurs non nuls'),
    (TARGET, ('wx=4 wy=7', 'wx=0 wy=0'), 'l\'origine'),
    (TARGET, ('wx=4 wy=7', 'wx=1 wy=1'), 's\'atteint avec a = 3/5 et b = 1/5'),
    (TARGET, ('b_pas=1', 'b_pas=1 inatteignable=oui'), 'ne sont pas alignés'),
    (TARGET, ('a=0 a_min=-4 a_max=4 a_pas=1 b=0', 'a=3 a_min=-4 a_max=4 a_pas=1 b=2'), 'déjà atteinte'),
    (TARGET, ('ux=2', 'ux=2 ux_min=0 ux_max=4 ux_pas=1'), 'ux'),
    (TARGET, ('b_pas=1', 'b_pas=1 nom_a=lambda'), 'une ou deux lettres'),
    (FLAT, ('b_pas=1', 'b_pas=1'), 'ajoute inatteignable=oui'),
    (FLAT, ('wx=3 wy=3', 'wx=5 wy=2.5 inatteignable=oui'), 'la cible est sur la droite'),
    (MATRIX, ('d_pas=0.5', 'd_pas=0.5 masquer=image_v'), 'n\'a pas de vecteur v'),
    (MATRIX, ('d_pas=0.5', 'd_pas=0.5 vx=1'), 'vont ensemble'),
    (MATRIX, ('d_pas=0.5', 'd_pas=0.5 x_min=-1 x_max=1'), 'l\'image de e₁'),
    (MATRIX, ('d_pas=0.5', 'd_pas=0.5 sans=aire masquer=aire'), 'choisis l\'un des deux'),
])
def test_each_mistake_is_explained(figure: str, change: tuple[str, str], words: str) -> None:
    assert figure.count(change[0]) == 1, change
    spec, problems = _compile(figure.replace(*change))
    assert spec is None and any(words in problem for problem in problems), problems
    assert all(re.search(r'[a-zà-ÿ]{3}', problem) and 'None' not in problem and 'Fraction' not in problem for problem in problems)


# --- The arithmetic -----------------------------------------------------------------------------------------------------

@pytest.mark.parametrize('formula, at', [
    ('x^3 - 2x', 1.5), ('racine(x)', 2.0), ('1/(1 + x^2)', 0.7), ('x*exp(-x)', 1.3), ('ln(x^2 + 1)', -0.4), ('2^x', 1.1), ('x^x', 1.7),
    ('sin(3x)*cos(x)', 0.6), ('abs(x - 2)', 0.5), ('log(x + 3)', 0.2), ('e^(2x)', -0.3), ('(2x + 1)/(x - 4)', 1.0), ('pi*x', 2.0),
])
def test_the_derivative_is_the_limit_of_the_rates(formula: str, at: float) -> None:
    node = manip_analyse.parse_formula(formula, 'x')
    slope = manip_analyse.run(manip_analyse.program(manip_analyse.derive(node)), at)
    calcul = manip_analyse.program(node)
    assert slope == pytest.approx((manip_analyse.run(calcul, at + 1e-6) - manip_analyse.run(calcul, at - 1e-6)) / 2e-6, abs=1e-6)


def test_a_vertical_tangent_and_a_corner_have_no_derivative() -> None:
    root = _spec('secante f="racine(x)" a=0 h=1 h_crans=0.0001,0.01,1 x_min=0 x_max=4')
    assert manip_analyse.shown(root, {'a': 0, 'h': 0.0001}) == {
        'image': 0.0, 'image_h': 0.01, 'taux': pytest.approx(100), 'derivee': None, 'approximation': None, 'erreur': None}
    corner = _spec(SECANT.replace('f="x^2" a=1', 'f="abs(x - 1)" a=1'))
    assert manip_analyse.shown(corner, {'a': 1, 'h': 1})['derivee'] is None


def test_the_first_exit_of_a_band() -> None:
    sequence = _spec(SEQUENCE)

    def out(rank: int, epsilon: float, spec: dict[str, Any] = sequence) -> float | None:
        return manip_analyse.exit_of(spec, {'limite': 1, 'epsilon': epsilon, 'rang': rank})

    assert [out(1, 0.1), out(9, 0.1), out(10, 0.1), out(2, 0.5)] == [1, 9, None, None]
    assert out(10, 0.1, _spec(f'{SEQUENCE} bande=ouverte')) == 10                    # an open band: the edge is out
    hole = _spec(HOLE)
    assert manip_analyse.exit_of(hole, {'limite': 2, 'epsilon': 0.2, 'delta': 0.2}) is None
    assert manip_analyse.exit_of(hole, {'limite': 2, 'epsilon': 0.2, 'delta': 0.3}) == pytest.approx(1.3)


def test_the_target_is_solved_exactly() -> None:
    values = {name: Fraction(value) for name, value in {'ux': '0.1', 'uy': '0.2', 'vx': '0.3', 'vy': '-0.1', 'wx': '0.5', 'wy': '0.3'}.items()}
    steps = tuple(Fraction(k, 2) for k in range(-8, 9))
    assert manip_analyse.solutions(values, steps, steps) == [(2, 1)]


def test_the_report_tells_the_author_what_to_ask() -> None:
    assert manip_analyse.report(_spec(SEQUENCE))[1:] == [
        'epsilon = 0.1 : rang = 10 est la première position qui convient', 'epsilon = 0.2 : rang = 5 est la première position qui convient',
        'epsilon = 0.5 : rang = 2 est la première position qui convient']
    assert manip_analyse.report(_spec(HOLE))[1] == 'epsilon = 0.2 : delta = 0.2 est la plus grande position qui convient'
    assert manip_analyse.report(_spec(TARGET)) == ['cible atteinte avec a = 3, b = 2']
    assert manip_analyse.report(_spec(f'{FLAT} inatteignable=oui')) == ['aucune position n\'atteint la cible']
    assert manip_analyse.report(_spec(MATRIX))[-1] == 'aire signée : 3'
    assert any('h = 0.001 : taux 2.001, nombre dérivé 2' in line for line in manip_analyse.report(_spec(SECANT)))


def test_every_number_a_figure_receives_is_finite() -> None:
    for case in golden_web.golden_manip():
        for one in case['cas']:
            for value in one['montre'].values():
                assert not isinstance(value, float) or math.isfinite(value), (case['figure'], one)


# --- The documentation ----------------------------------------------------------------------------------------------------

def test_the_documented_figures_are_those_seen_in_the_browser() -> None:
    """V2.md §3.3 shows figures of app/e2e/fixture_manipuler.py: app/e2e/manipuler.mjs opens each of them."""
    sys.path.insert(0, str(paths.ROOT / 'app' / 'e2e'))
    try:
        import fixture_manipuler
    finally:
        sys.path.pop(0)
    seen = {json.dumps(_spec(figure.removeprefix('modele=')), sort_keys=True) for _, _, figure, *_ in fixture_manipuler.ANALYSE}
    text = (paths.ROOT / 'docs' / 'quant_academy' / 'V2.md').read_text(encoding='utf-8')
    documented = [line for line in re.findall(r'^:::manipuler modele=(.*)$', text, flags=re.M) if line.split()[0] in manip.ANALYSIS_MODELS]
    assert len(documented) == 10 and {line.split()[0] for line in documented} == set(manip.ANALYSIS_MODELS)
    for line in documented:
        assert json.dumps(_spec(re.sub(r'(?:ref|kp)=\S+ ?', '', line)), sort_keys=True) in seen, line
