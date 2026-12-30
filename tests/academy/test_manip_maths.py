from __future__ import annotations

# academy/tools/manip_maths.py: the figures « fonction », « loi » and « frequence » of the « manipuler » card. The
# card itself (types.ts, linter, documentation) is tested in test_export_web.py; the values of the app are compared
# with these by golden_web.py (app/tests/manip.parity.test.ts).

import shlex
from fractions import Fraction
from typing import Any

import pytest

from academy.tools import golden_web, manip, manip_maths

LINE = 'fonction famille=affine m=2 m_min=-4 m_max=4 m_pas=0.5 p=1 x=0 x_min=0 x_max=10 x_pas=1'
CAPITAL = 'fonction famille=exponentielle u0=1000 taux=0.05 x=0 x_min=0 x_max=30 x_pas=1 niveau=2000'
LOG = 'fonction famille=logarithme base=2 x=1 x_min=1 x_max=64 x_pas=1'
COST = 'fonction famille=cout a=80000 b=2 x=100 x_min=50 x_max=500 x_pas=10'
CALL = 'fonction famille=option k=100 prime=8 x=60 x_min=60 x_max=150 x_pas=5'
RISK = 'loi famille=binomiale n=100 p=0.05 seuil=5 seuil_min=0 seuil_max=16 seuil_pas=1'
BET = 'loi famille=finie valeurs=-10,0,25 probas=0.5,0.2,0.3 mise=0 mise_min=0 mise_max=5 mise_pas=0.5'
DIE = 'frequence famille=de favorables=6 graine=7 n=0 n_min=0 n_max=600 n_pas=10'
URN = 'frequence famille=urne boules=10 gagnantes=3 graine=11 n=0 n_min=0 n_max=1000 n_pas=20'
WHEEL = 'frequence famille=pari valeurs=-1,35 probas=36/37,1/37 graine=2 n=0 n_min=0 n_max=2000 n_pas=20'


def _compile(figure: str) -> tuple[dict[str, Any] | None, list[str]]:
    return manip.compile_manip(dict(word.split('=', 1) for word in shlex.split(f'modele={figure}')))


def _spec(figure: str) -> dict[str, Any]:
    spec, problems = _compile(figure)
    assert problems == [] and spec is not None, problems
    return spec


def test_spec_of_a_function() -> None:
    spec = _spec(f'{CAPITAL} compare=affine compare_m=50 compare_p=1000 echelle=log unite_x=ans unite_y=€ nom_a=composés '
                 'nom_y=capital masquer=antecedent lettre=n')
    assert spec == {
        'modele': 'fonction', 'famille': 'exponentielle', 'valeurs': {'u0': 1000, 'taux': 0.05, 'niveau': 2000, 'x': 0},
        'curseurs': [{'nom': 'x', 'min': 0, 'max': 30, 'pas': 1}], 'axes': {'x_min': 0, 'x_max': 30},
        'unites': {'x': 'ans', 'y': '€'}, 'masquer': ['antecedent'], 'lettre': 'n', 'noms': {'y': 'capital', 'a': 'composés'},
        'echelle': 'log', 'compare': {'famille': 'affine', 'valeurs': {'m': 50, 'p': 1000}}}
    # x_min and x_max alone are the axis: x is not a slider, and the curve has no point.
    plain = _spec('fonction famille=trinome a=1 b=0 b_min=-2 b_max=2 b_pas=1 c=0 x_min=-3 x_max=3')
    assert [slider['nom'] for slider in plain['curseurs']] == ['b'] and 'x' not in plain['valeurs']
    assert _spec(CALL)['type'] == 'call' and _spec(CALL + ' type=put trace=complet')['trace'] == 'complet'


def test_spec_of_a_law_and_of_draws() -> None:
    assert _spec(RISK)['cote'] == 'droite' and 'cote' not in _spec(RISK.replace(' seuil=5', '').replace(
        ' seuil_min=0 seuil_max=16 seuil_pas=1', ' p_min=0 p_max=1 p_pas=0.05'))
    bet = _spec('loi famille=finie valeurs=35,-1 probas=1/37,36/37 seuil=0 seuil_min=0 seuil_max=2 seuil_pas=1 cote=gauche')
    assert [issue['valeur'] for issue in bet['issues']] == [-1, 35]                       # in increasing order
    assert _spec(BET.replace('0.5,0.2,0.3', 'egales'))['issues'][0]['proba'] == pytest.approx(1 / 3)
    die = _spec(DIE)
    assert len(die['tirages']) == 600 and set(die['tirages']) == set('012345')
    assert [issue['nom'] for issue in die['issues'] if issue['favorable']] == ['6']
    assert [issue['nom'] for issue in _spec(URN + ' nom_a=rouge nom_b=noire')['issues']] == ['rouge', 'noire']
    assert _spec('frequence famille=piece n=0 n_min=0 n_max=10 n_pas=1')['issues'][0] == {
        'nom': 'pile', 'valeur': 1, 'proba': 0.5, 'favorable': True}


def test_values_not_met_yet_and_the_words_of_an_experiment() -> None:
    assert 'sans' not in _spec(LINE) and 'experience' not in _spec(DIE)
    assert _spec(LINE + ' sans=racines')['sans'] == ['racines']
    parabola = 'fonction famille=trinome a=1 b=0 b_min=-2 b_max=2 b_pas=1 c=0 x_min=-3 x_max=3'
    assert _spec(parabola + ' sans=delta,racines masquer=sommet')['sans'] == ['delta', 'racines']
    assert _spec(RISK + ' sans=esperance,ecart_type')['sans'] == ['esperance', 'ecart_type']
    series = _spec(DIE + ' experience="deux dés, puis leur somme"')
    assert series['experience'] == 'deux dés, puis leur somme' and series['tirages'] == _spec(DIE)['tirages']


def test_a_curve_can_speak_the_words_of_its_story() -> None:
    """« racine » and « f(x) = » are the words of a maths chapter: a chapter of accounts names the zero and drops the
    expression."""
    spec = _spec(LINE + ' nom_zero="résultat nul à" sans=formule masquer=racines')
    assert spec['noms']['zero'] == 'résultat nul à' and spec['sans'] == ['formule'] and spec['masquer'] == ['racines']
    assert _spec(CAPITAL + ' sans=formule')['sans'] == ['formule']


def test_draws_are_the_same_every_time_and_depend_on_the_seed() -> None:
    chances = [Fraction(1, 6)] * 6
    assert manip_maths.draws(chances, 7, 12) == manip_maths.draws(chances, 7, 600)[:12] == '103032030200'
    assert manip_maths.draws(chances, 8, 12) != manip_maths.draws(chances, 7, 12)
    assert set(manip_maths.draws([Fraction(1, 12)] * 12, 1, 2000)) == set('0123456789ab')


@pytest.mark.parametrize('figure, words', [
    ('fonction', 'famille absente'),
    ('fonction famille=cubique x_min=0 x_max=1', 'famille inconnue'),
    ('loi famille=affine', 'famille inconnue pour modele=loi'),
    (LINE.replace(' x_min=0 x_max=10 x_pas=1', ''), 'x_min et x_max absents'),
    (LINE.replace(' x_max=10', ''), 'x_max absent'),
    (LINE.replace(' p=1', ''), 'valeur de départ « p » absente (modele=fonction famille=affine'),
    (LINE.replace(' x=0', ''), 'ajoute x='),
    (LINE.replace('m_max=4', 'm_max=4.2'), 'nombre entier de crans'),
    (LINE.replace(' x=0', ' x=0.5'), 'entre deux crans'),
    (LINE.replace(' x_pas=1', '').replace(' x=0', ' x=12'), 'hors de l\'axe'),
    (LINE + ' k=3', 'attribut « k » inconnu pour modele=fonction famille=affine'),
    (LINE + ' y_min=0', 'vont ensemble'),
    (LINE + ' y_min=5 y_max=9', 'à l\'ouverture'),
    (LINE + ' masquer=sommet', 'grandeur inconnue'),
    (LINE + ' masquer=antecedent', 'sans « niveau »'),
    (LINE + ' masquer=image_b', 'pas de seconde courbe'),
    (LINE + ' compare=affine compare_m=1', 'ajoute compare_p=…'),
    (LINE + ' compare=cubique', 'compare=cubique : famille inconnue'),
    (LINE + ' compare=affine compare_m=1 compare_p=0 compare_k=3', 'attribut « compare_k » inconnu'),
    (LINE + ' compare=logarithme', 'compare_k=… ou compare_base=…'),
    (LINE + ' echelle=log', 'pour famille=exponentielle seulement'),
    (LINE + ' echelle=lineaire', 'valeurs admises log'),
    (LINE + ' lettre=m', 'autre que'),
    (LINE + ' lettre=f', 'autre que'),
    (LINE + ' nom_x="une grandeur au nom trop long"', '22 caractères'),
    (LINE + ' nom_a="intérêts composés" nom_b="intérêts simples"', '28 caractères au plus à eux deux'),
    (LINE + ' unite_y="milliers d euros"', '8 caractères'),
    (CAPITAL.replace('0.05', '-1'), 'plus grand que -1'),
    (CAPITAL.replace('0.05', '5.5'), '5 % s\'écrit 0.05'),
    (CAPITAL.replace('taux=0.05', 'taux=5%'), 'nombre attendu'),
    (CAPITAL.replace('1000', '-1000') + ' echelle=log', 'positifs'),
    (CAPITAL + ' echelle=log compare=affine compare_m=-50 compare_p=1000', 'rester positive'),
    (COST.replace('x_min=50', 'x_min=0'), 'que pour x > 0'),
    (COST.replace('b=2', 'b=0'), 'deux nombres positifs'),
    (COST.replace(' b=2', ''), 'b'),
    (LOG + ' k=2', 'l\'un des deux'),
    (LOG.replace(' base=2', ''), 'l\'un des deux'),
    (LOG.replace('base=2', 'base=1'), 'plus grande que 1'),
    (LOG.replace('x=1 x_min=1', 'x=0 x_min=0'), 'que pour x > 0'),
    (LOG.replace('x=1 x_min=1', 'x=1 x_min=-1'), 'que pour x > 0'),
    (CALL.replace('x=60 x_min=60', 'x=-10 x_min=-10'), 'un cours n\'est pas négatif'),
    (CALL + ' type=forward', 'valeurs admises call, put'),
    (CALL.replace('prime=8', 'prime=-8'), 'une prime positive'),
    (RISK.replace('n=100', 'n=250'), 'nombre entier de 1 à 100'),
    (RISK.replace('n=100', 'n=2.5'), 'nombre entier'),
    (RISK.replace('p=0.05', 'p=5'), 'une probabilité est entre 0 et 1'),
    (RISK.replace('seuil_pas=1', 'seuil_pas=0.5'), 'seuil_pas=0.5 : nombre entier'),
    (RISK + ' cote=haut', 'valeurs admises droite'),
    (RISK + ' y_max=2', 'entre 0 et 1'),
    (BET + ' cote=droite', 'cote sans seuil'),
    (BET + ' masquer=cumul', 'pas de seuil'),
    (BET.replace('0.5,0.2,0.3', '0.5,0.2,0.4'), 'leur somme est 11/10'),
    (BET.replace('0.5,0.2,0.3', '0.5,0.5'), '2 probabilité(s) pour 3 valeurs'),
    (BET.replace('-10,0,25', '-10,0,0'), 'deux fois'),
    (BET.replace('-10,0,25', '-10;0;25'), 'illisible'),
    (BET.replace(' valeurs=-10,0,25', ''), '« valeurs » absent'),
    (BET.replace(' mise=0 mise_min=0 mise_max=5 mise_pas=0.5', ''), 'aucun curseur'),
    (DIE.replace('n=0 n_min=0 n_max=600 n_pas=10', 'n=10'), 'aucun curseur'),
    (DIE.replace('n_max=600', 'n_max=6000').replace('n_pas=10', 'n_pas=100'), 'nombre entier de 0 à 2000'),
    (DIE.replace('favorables=6', 'favorables=7'), 'des faces entre 1 et 6'),
    (DIE.replace('favorables=6', 'favorables=1,2,3,4,5,6'), 'pas toutes'),
    (DIE.replace('graine=7', 'graine=-1'), 'nombre entier de 0'),
    (DIE.replace('graine=7', 'graine=4'), 'essaie graine='),
    (URN.replace('gagnantes=3', 'gagnantes=10'), 'moins que boules'),
    (URN.replace(' boules=10', ''), '« boules » absent'),
    ('frequence famille=piece p=1 n=0 n_min=0 n_max=10 n_pas=1', 'bornes exclues'),
    (WHEEL + ' masquer=frequence', 'grandeur inconnue'),
    (LINE + ' sans=sommet', 'seuls racines, formule s\'enlèvent'),
    (LINE + ' sans=', 'sans est vide'),
    (LINE + ' sans=racines masquer=racines', 'choisis l\'un des deux'),
    (CAPITAL + ' sans=racines', 'seuls formule s\'enlèvent'),
    (CAPITAL + ' nom_zero=départ', 'attribut « nom_zero » inconnu'),
    (LINE + ' nom_zero="la trésorerie passe par zéro"', 'nom_zero'),
    (WHEEL + ' sans=esperance', 'attribut « sans » inconnu'),
    (DIE + ' experience="une expérience au nom bien trop long pour la figure"', 'de 1 à 40 caractères'),
    (LINE + ' experience=jeu', 'attribut « experience » inconnu'),
])
def test_each_mistake_is_explained(figure: str, words: str) -> None:
    spec, problems = _compile(figure)
    assert spec is None and any(words in problem for problem in problems), problems


def test_values_shown() -> None:
    assert manip_maths.shown(_spec(CAPITAL), {'u0': 1000, 'taux': 0.05, 'x': 15})['image'] == pytest.approx(2078.928179)
    assert manip_maths.shown(_spec(LOG), {'base': 2, 'x': 32})['image'] == pytest.approx(5)
    risk = manip_maths.shown(_spec(RISK), {'n': 100, 'p': 0.05, 'seuil': 10})
    assert risk == {'esperance': 5.0, 'ecart_type': pytest.approx(2.179449), 'cumul': pytest.approx(0.028188, abs=1e-6)}
    assert manip_maths.shown(_spec(BET), {'mise': 2.5})['esperance'] == 0
    assert manip_maths.shown(_spec(WHEEL), {'n': 0}) == {'total': 0}


def test_the_report_of_an_author(capsys: pytest.CaptureFixture[str]) -> None:
    assert manip.main(shlex.split(f'modele={CALL} ref=K01 titre=Call')) == 0
    assert 'x = 105 : f(x) = -3' in capsys.readouterr().out
    assert manip.main(shlex.split(f'modele={RISK}')) == 0
    assert 'espérance 5, écart-type 2.17945' in capsys.readouterr().out
    assert manip.main(shlex.split(f'modele={DIE}')) == 0
    assert 'n = 600 : effectif 98, fréquence 0.1633' in capsys.readouterr().out
    assert manip.main(shlex.split(f'modele={RISK.replace("p=0.05", "p=5")}')) == 1
    assert 'entre 0 et 1' in capsys.readouterr().out
    assert manip.main(shlex.split('modele=acceleration v0=0 a=2 a_min=0 a_max=4 a_pas=1 t_max=4')) == 0


def test_every_family_has_a_parity_case() -> None:
    seen = {(case['spec']['modele'], case['spec']['famille']) for case in golden_web.golden_manip() if 'famille' in case['spec']}
    assert seen == {(modele, famille) for modele, all_ in manip_maths.FAMILIES.items() for famille in all_}
