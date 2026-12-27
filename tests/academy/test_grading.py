from __future__ import annotations

# Tests of academy/engine/grading.py (SPEC §4.2, §4.3, §5.6, §11.2): one table per question type
# (key, typing variants, each trap, the percent rule, forms, texte folding), the item status rule,
# the exercise "not a try" rule, preview notes, public view, key text, and the linter helpers
# (E030 to E033). Non-ASCII characters are written with chr().

from datetime import datetime, timedelta, timezone

import pytest

from academy.engine import grading as g
from academy.engine import mathparse as mp
from academy.engine.model import Choice, Critere, Fact, Item, Part, Trap, Verif

NBSP, RSQUO, OE_LOWER, OE_UPPER = chr(0xA0), chr(0x2019), chr(0x153), chr(0x152)
AE_LOWER, MINUS, SQUARE, INFINITY = chr(0xE6), chr(0x2212), chr(0xB2), chr(0x221E)
T0 = datetime(2026, 12, 15, 9, 0, tzinfo=timezone.utc)


def make_part(type_: str, *, id: str = '', points: float = 1.0, **fields) -> Part:
    return Part(id=id, type=type_, enonce='Énoncé.', points=points, niveau=1,
                competences=('MATH-101:puissances',), **fields)


def make_item(parts: tuple[Part, ...], *, usage: str = 'exercice', item_id: str = 'MATH-101.C2.E07/1',
              type_: str | None = None) -> Item:
    kind = type_ or (parts[0].type if len(parts) == 1 and parts[0].id == '' else 'probleme')
    return Item(id=item_id, question_id=item_id.split('/')[0], jeu=None, slot_id=None, module_id='MATH-101',
                chapter_id='MATH-101.C2', usage=usage, type=kind, niveau=2, competences=('MATH-101:puissances',),
                points=sum(p.points for p in parts), enonce='Contexte.', parts=parts, solution='Corrigé.',
                indices=('Indice 1',))


def check(part: Part, raw, status: str, tag: str | None = None, *, feedback: str | None = None) -> g.PartResult:
    result = g.grade_part(part, raw, seed='MATH-101.C2.E07/1')
    assert result.status == status, (raw, result)
    assert result.error_tag == tag, (raw, result)
    assert result.awarded == (part.points if status == 'correct' else 0.0)
    assert result.points == part.points
    if feedback is not None:
        assert result.feedback is not None and feedback in result.feedback, (raw, result)
    return result


# --- qcm ------------------------------------------------------------------------------------------------

QCM = make_part('qcm', choix=(
    Choice('$a^6$', correct=True),
    Choice('$a^5$', erreur='puissance:exposants_additionnes', retour='Que fait-on des exposants ?'),
    Choice('$a^9$', erreur='puissance:exposant_eleve_au_carre'),
    Choice('$2a^3$'),
))


@pytest.mark.parametrize('raw, status, tag', [
    ((0,), 'correct', None),
    ([0], 'correct', None),                                  # JSON list
    ((1,), 'incorrect', 'puissance:exposants_additionnes'),
    ((2,), 'incorrect', 'puissance:exposant_eleve_au_carre'),
    ((3,), 'incorrect', None),
    ((0, 0), 'correct', None),
    ((), 'vide', None),
    ('', 'vide', None),
    (None, 'ne_sait_pas', None),
    ((0, 1), 'invalide', None),
    ((9,), 'invalide', None),
    ((-1,), 'invalide', None),
    ('0', 'invalide', None),
    ((True,), 'invalide', None),
])
def test_qcm(raw, status: str, tag: str | None) -> None:
    check(QCM, raw, status, tag)


def test_qcm_retour_is_the_feedback() -> None:
    assert g.grade_part(QCM, (1,), seed='s').feedback == 'Que fait-on des exposants ?'


QCM_MULTI = make_part('qcm_multi', choix=(Choice('a', True), Choice('b'), Choice('c', True), Choice('d')))


@pytest.mark.parametrize('raw, status', [
    ((0, 2), 'correct'), ((2, 0), 'correct'), ((0, 0, 2), 'correct'), ((0,), 'incorrect'),
    ((0, 1, 2), 'incorrect'), ((1, 3), 'incorrect'), ((), 'vide'), ((7,), 'invalide'), ('0,2', 'invalide'),
])
def test_qcm_multi_all_or_nothing(raw, status: str) -> None:
    check(QCM_MULTI, raw, status)


# --- nombre ---------------------------------------------------------------------------------------------

PERCENT = make_part('nombre', reponse='14.72', tolerance='0.005', unite='%', pieges=(
    Trap('4.79', 'methode:rendements_additionnes', 'Des variations successives s\'additionnent-elles ?'),
))


@pytest.mark.parametrize('raw, status, tag', [
    ('14.72', 'correct', None),
    ('14,72', 'correct', None),
    ('14,72 %', 'correct', None),
    ('14,72%', 'correct', None),
    (' 14,72 ', 'correct', None),
    ('14.724', 'correct', None),
    ('14,715', 'correct', None),
    ('+14.72', 'correct', None),
    ('14.73', 'incorrect', None),
    ('14,7', 'incorrect', None),
    ('0.1472', 'incorrect', 'unite:pourcentage_decimal'),
    ('0,1472', 'incorrect', 'unite:pourcentage_decimal'),
    ('0,14724', 'incorrect', 'unite:pourcentage_decimal'),
    ('4.79', 'incorrect', 'methode:rendements_additionnes'),
    ('4,79 %', 'incorrect', 'methode:rendements_additionnes'),
    ('1 472', 'incorrect', None),
    ('', 'vide', None),
    ('   ', 'vide', None),
    (None, 'ne_sait_pas', None),
    ('14,72 ' + chr(0x20AC), 'invalide', None),
    ('1/2', 'invalide', None),
    ('1,234.5', 'invalide', None),
    ('14.72.1', 'invalide', None),
    ((1,), 'invalide', None),
])
def test_nombre_percent_key(raw, status: str, tag: str | None) -> None:
    check(PERCENT, raw, status, tag)


def test_nombre_messages_and_preview() -> None:
    assert 'donne un nombre, pas un calcul' in check(PERCENT, '1/2', 'invalide').feedback.casefold()
    result = check(PERCENT, '0,1472', 'incorrect', 'unite:pourcentage_decimal')
    assert result.lu_comme == r'0{,}1472\,\%' and '14' not in result.feedback
    assert check(PERCENT, '4.79', 'incorrect', 'methode:rendements_additionnes').feedback.endswith('?')


PLAIN = make_part('nombre', reponse='1234.5')


@pytest.mark.parametrize('raw, status', [
    ('1 234,5', 'correct'), ('1234,5', 'correct'), ('1 234.5', 'correct'), ('1' + NBSP + '234,5', 'correct'),
    ('1234.50', 'correct'), ('1234.51', 'incorrect'), ('12 34,5', 'invalide'), ('1234.5 %', 'invalide'),
    ('1234,5' + MINUS, 'invalide'), (MINUS + '1234,5', 'incorrect'),
])
def test_nombre_exact_key(raw: str, status: str) -> None:
    check(PLAIN, raw, status)


PROBABILITY = make_part('nombre', reponse='0,25', forme='probabilite')


@pytest.mark.parametrize('raw, status, tag', [
    ('25 %', 'correct', None), ('25%', 'correct', None), ('0,25', 'correct', None), ('0.25', 'correct', None),
    ('1/4', 'correct', None), ('2/8', 'correct', None),
    ('25', 'incorrect', 'unite:signe_pourcentage_oublie'),
    ('1,25', 'incorrect', 'notion:probabilite_hors_bornes'), ('-0,25', 'incorrect', 'notion:probabilite_hors_bornes'),
    ('0,75', 'incorrect', None), ('75 %', 'incorrect', None),
    ('un quart', 'invalide', None), ('0,1+0,15', 'invalide', None), ('0,25 €', 'invalide', None),
])
def test_probability_in_its_three_writings(raw: str, status: str, tag: str | None) -> None:
    result = check(PROBABILITY, raw, status, tag)
    if tag:
        assert '?' in result.feedback and '0,25' not in result.feedback and '1/4' not in result.feedback


def test_probability_traps_come_before_the_built_in_feedback() -> None:
    part = make_part('nombre', reponse='1/6', tolerance='0,005', forme='probabilite',
                     pieges=(Trap('5/6', 'notion:contraire', 'Quel événement ?'), Trap('6', 'notion:cotes', 'Une cote ?')))
    check(part, '17 %', 'correct')
    check(part, '83,3 %', 'incorrect', 'notion:contraire')
    check(part, '6', 'incorrect', 'notion:cotes')
    check(part, '16,7', 'incorrect', 'unite:signe_pourcentage_oublie')
    assert g.check_key(part) == [] and g.check_traps(part) == []
    assert g.key_text(part) == '$\\dfrac{1}{6} \\approx 0{,}1667$ (à $0{,}005$ près)'
    assert g.preview(part, '17 %').latex == '17\\,\\% = 0{,}17'


def test_probability_key_problems() -> None:
    assert 'entre 0 et 1' in g.check_key(make_part('nombre', reponse='25', forme='probabilite'))[0]
    assert 'retire' in g.check_key(make_part('nombre', reponse='0,25', unite='%', forme='probabilite'))[0]


def test_a_plain_number_between_0_and_1_keeps_its_verdicts() -> None:
    # « Écris 25 % sous forme décimale » : the forme is opt-in, so that '25 %' is not the answer of this question
    part = make_part('nombre', reponse='0,25')
    for raw in ('25 %', '1/4'):
        check(part, raw, 'invalide')
    check(part, '25', 'incorrect')


def test_nombre_percent_rule_on_a_small_key() -> None:
    part = make_part('nombre', reponse='0.08', tolerance='0.005', unite='%')
    check(part, '0.08', 'correct')
    check(part, '0.0008', 'incorrect', 'unite:pourcentage_decimal')
    check(part, '0', 'incorrect')
    no_unit = make_part('nombre', reponse='0.08', tolerance='0.005')
    check(no_unit, '0.0008', 'incorrect')                 # the percent rule needs unite = '%'


# --- fraction -------------------------------------------------------------------------------------------

FRACTION = make_part('fraction', reponse='9/4', forme='irreductible', pieges=(
    Trap('4/9', 'puissance:exposant_negatif_ignore', 'Quel est le rôle du signe - dans l\'exposant ?'),
))


@pytest.mark.parametrize('raw, status, tag', [
    ('9/4', 'correct', None),
    (' 9 / 4 ', 'correct', None),
    ('-9/-4', 'correct', None),
    ('18/8', 'incorrect', 'forme:fraction_non_simplifiee'),
    ('-18/-8', 'incorrect', 'forme:fraction_non_simplifiee'),
    ('4/9', 'incorrect', 'puissance:exposant_negatif_ignore'),
    ('8/18', 'incorrect', 'puissance:exposant_negatif_ignore'),
    ('-9/4', 'incorrect', None),
    ('2', 'incorrect', None),
    ('2.25', 'invalide', None),
    ('9/0', 'invalide', None),
    ('2 1/4', 'invalide', None),
    ('', 'vide', None),
])
def test_fraction(raw: str, status: str, tag: str | None) -> None:
    check(FRACTION, raw, status, tag)


def test_fraction_forms() -> None:
    free = make_part('fraction', reponse='9/4', forme='libre')
    check(free, '18/8', 'correct')
    integer = make_part('fraction', reponse='4')
    check(integer, '4', 'correct')
    check(integer, '8/2', 'incorrect', 'forme:fraction_non_simplifiee')
    check(integer, '4/1', 'correct')
    zero = make_part('fraction', reponse='0')
    check(zero, '0', 'correct')
    check(zero, '0/5', 'incorrect', 'forme:fraction_non_simplifiee')
    assert check(FRACTION, '18/8', 'incorrect', 'forme:fraction_non_simplifiee').lu_comme == r'\dfrac{18}{8}'


# --- expression ---------------------------------------------------------------------------------------------

@pytest.mark.parametrize('raw, status', [
    ('2(x+1)', 'correct'), ('2*x + 2', 'correct'), ('x*2+2', 'correct'), ('2x+2', 'correct'),
    ('2 + 2x', 'correct'), ('(x+1)*2', 'correct'), ('4x/2 + 2', 'correct'), ('2x+3', 'incorrect'),
    ('2y+2', 'invalide'), ('x2+2', 'invalide'), ('', 'vide'), ('2x+', 'invalide'),
])
def test_expression_free_form(raw: str, status: str) -> None:
    check(make_part('expression', reponse='2x+2'), raw, status)


DEVELOPED = make_part('expression', reponse='x^2+2x+1', forme='developpee', pieges=(
    Trap('x^2+1', 'calcul:double_produit_oublie', 'Combien de termes donne le développement de (a+b)^2 ?'),
))


@pytest.mark.parametrize('raw, status, tag', [
    ('x' + SQUARE + '+2x+1', 'correct', None),
    ('1+2x+x^2', 'correct', None),
    ('x*x + 2*x + 1', 'correct', None),
    ('(x+1)^2', 'incorrect', 'forme:developpee_attendue'),
    ('(x+1)(x+1)', 'incorrect', 'forme:developpee_attendue'),
    ('x^2+1', 'incorrect', 'calcul:double_produit_oublie'),
    ('1 + x^2', 'incorrect', 'calcul:double_produit_oublie'),
    ('x^2+2x', 'incorrect', None),
])
def test_expression_developed_form(raw: str, status: str, tag: str | None) -> None:
    check(DEVELOPED, raw, status, tag)


@pytest.mark.parametrize('raw, status, tag', [
    ('(x+1)(x-1)', 'correct', None),
    ('(x-1)(x+1)', 'correct', None),
    ('-(1-x)(x+1)', 'correct', None),
    ('x^2-1', 'incorrect', 'forme:factorisee_attendue'),
    ('(x-1)(x-1)', 'incorrect', None),
])
def test_expression_factored_form(raw: str, status: str, tag: str | None) -> None:
    check(make_part('expression', reponse='(x-1)(x+1)', forme='factorisee'), raw, status, tag)


@pytest.mark.parametrize('raw, status, tag', [
    ('x^2 + 4x - 12', 'correct', None),
    ('x^2 - 2x + 6x - 12', 'incorrect', 'forme:reduite_attendue'),
    ('x*x + 4x - 12', 'incorrect', 'forme:reduite_attendue'),
    ('(x-2)(x+6)', 'incorrect', 'forme:developpee_attendue'),
    ('x^2 + 8x - 12', 'incorrect', None),
])
def test_expression_reduced_form(raw: str, status: str, tag: str | None) -> None:
    result = check(make_part('expression', reponse='x^2+4x-12', forme='reduite'), raw, status, tag)
    assert (tag is None) == (result.feedback is None)


@pytest.mark.parametrize('raw, status, tag', [
    ('3x(3x-4)', 'correct', None),
    ('(3x-4)*3x', 'correct', None),
    ('3(3x^2-4x)', 'incorrect', 'forme:factorisation_incomplete'),
    ('1*(9x^2-12x)', 'incorrect', 'forme:factorisation_incomplete'),
    ('9x^2-12x', 'incorrect', 'forme:factorisee_attendue'),
])
def test_expression_factored_form_is_finished(raw: str, status: str, tag: str | None) -> None:
    result = check(make_part('expression', reponse='3x(3x-4)', forme='factorisee'), raw, status, tag)
    assert (tag is None) == (result.feedback is None)


@pytest.mark.parametrize('raw, status, tag', [
    ('(x-1)(x+1)/2', 'correct', None),          # review: was 'forme:factorisee_attendue' (a quotient root)
    ('1/2(x-1)(x+1)', 'correct', None),
    ('-(1-x)(x+1)/2', 'correct', None),
    ('x^2/2 - 1/2', 'incorrect', 'forme:factorisee_attendue'),
])
def test_expression_factored_form_over_a_constant(raw: str, status: str, tag: str | None) -> None:
    check(make_part('expression', reponse='1/2(x-1)(x+1)', forme='factorisee'), raw, status, tag)


@pytest.mark.parametrize('raw, status, tag', [
    ('x^2 - 2x + 1', 'correct', None),
    ('x^2 - (2x - 1)', 'incorrect', 'forme:developpee_attendue'),   # review: was graded correct
    ('-(-x^2 + 2x - 1)', 'incorrect', 'forme:developpee_attendue'),  # review: was graded correct
    ('x^2 + (1 - 2x)', 'correct', None),
])
def test_expression_developed_form_refuses_a_bracket_under_a_minus(raw: str, status: str, tag: str | None) -> None:
    check(make_part('expression', reponse='x^2-2x+1', forme='developpee'), raw, status, tag)


@pytest.mark.parametrize('raw, status, tag', [
    ('x/2', 'correct', None), ('1/2 x', 'correct', None), ('0.5x', 'incorrect', 'forme:sans_decimale_attendue'),
    ('0,5x', 'incorrect', 'forme:sans_decimale_attendue'),
])
def test_expression_without_decimals(raw: str, status: str, tag: str | None) -> None:
    check(make_part('expression', reponse='x/2', forme='sans_decimale'), raw, status, tag)


def test_expression_abs_and_variables() -> None:
    part = make_part('expression', reponse='abs(x)')
    check(part, 'x', 'incorrect')
    check(part, 'sqrt(x^2)', 'correct')
    two = make_part('expression', reponse='(1+t)^n', variables=('t', 'n'))
    check(two, '(1+t)^(n-1)(1+t)', 'correct')
    check(two, '1+nt', 'incorrect')
    check(two, 'x', 'invalide')
    assert check(part, 'sqrt(x^2)', 'correct').lu_comme == r'\sqrt{x^{2}}'


def test_expression_feedback_never_contains_the_key() -> None:
    result = check(DEVELOPED, '(x+1)^2', 'incorrect', 'forme:developpee_attendue')
    assert 'x^2+2x+1' not in result.feedback and '2x' not in result.feedback


# --- ensemble -------------------------------------------------------------------------------------------

INTERVAL = make_part('ensemble', reponse='[-2 ; +inf[', pieges=(Trap(']-inf ; -2]', 'inegalite:sens_non_inverse'),))


@pytest.mark.parametrize('raw, status, tag', [
    ('[-2 ; +inf[', 'correct', None),
    ('[-2;inf[', 'correct', None),
    ('[-2 ; ' + INFINITY + '[', 'correct', None),
    ('[' + MINUS + '2 ; +inf[', 'correct', None),
    ('S = [-2 ; +inf[', 'correct', None),
    ('[-2 ; 0] U [0 ; +inf[', 'correct', None),
    (']-inf ; -2]', 'incorrect', 'inegalite:sens_non_inverse'),
    (']-' + INFINITY + ' ; -2]', 'incorrect', 'inegalite:sens_non_inverse'),
    (']-2 ; +inf[', 'incorrect', None),
    ('[-2 ; +inf]', 'invalide', None),
    ('x >= -2', 'invalide', None),
    ('{1,2}', 'invalide', None),
    ('', 'vide', None),
])
def test_ensemble_interval(raw: str, status: str, tag: str | None) -> None:
    check(INTERVAL, raw, status, tag)


def test_ensemble_comma_message() -> None:
    assert check(INTERVAL, '{1,2}', 'invalide').feedback == mp.SET_COMMA_MESSAGE


@pytest.mark.parametrize('raw, status', [
    ('{-2 ; 5}', 'correct'), ('{5 ; -2}', 'correct'), ('{-2 ; 5 ; 5}', 'correct'), ('{-2} U {5}', 'correct'),
    ('x = 5', 'incorrect'), ('[-2 ; 5]', 'incorrect'), ('{-2 ; 5 ; 6}', 'incorrect'), ('vide', 'incorrect'),
])
def test_ensemble_finite(raw: str, status: str) -> None:
    check(make_part('ensemble', reponse='{-2 ; 5}'), raw, status)


def test_ensemble_single_value_and_irrational_endpoints() -> None:
    part = make_part('ensemble', reponse='{1.5}')
    check(part, 'x = 1.5', 'correct')
    check(part, '{3/2}', 'correct')
    check(part, '{1,5}', 'invalide')
    root = make_part('ensemble', reponse='[-sqrt(2) ; sqrt(2)]')
    check(root, '[-' + chr(0x221A) + '2 ; ' + chr(0x221A) + '2]', 'correct')
    check(root, '[-1.4142135623730951 ; 1.4142135623730951]', 'correct')
    check(root, '[-1.4142 ; 1.4142]', 'incorrect')


LINES = make_part('ensemble', forme='numeros', reponse='{1 ; 3 ; 5}', pieges=(Trap('{1 ; 3}', 'enonce:phrase_oubliee'),))


@pytest.mark.parametrize('raw, status, tag', [
    ('1 ; 3 ; 5', 'correct', None), ('5, 3, 1', 'correct', None), ('1,3,5', 'correct', None), ('1 3 5', 'correct', None),
    ('1, 3 et 5', 'correct', None), ('{1 ; 3 ; 5}', 'correct', None), ('1 et 3', 'incorrect', 'enonce:phrase_oubliee'),
    ('1 ; 2 ; 3 ; 5', 'incorrect', None), ('135', 'invalide', None), ('les 1, 3 et 5', 'invalide', None), ('', 'vide', None),
])
def test_ensemble_of_line_numbers_is_typed_without_any_notation(raw: str, status: str, tag: str | None) -> None:
    check(LINES, raw, status, tag)
    assert g.parse_key(LINES) is not None and '{' not in g.key_text(LINES)


# --- texte ------------------------------------------------------------------------------------------------

@pytest.mark.parametrize('acceptee, raw, status', [
    ("l'émetteur", 'l' + RSQUO + 'émetteur', 'correct'),
    ("l'émetteur", 'L EMETTEUR', 'correct'),
    ("l'émetteur", 'lemetteur', 'correct'),
    ("l'émetteur", "  l'Émetteur. ", 'correct'),
    ("l'émetteur", "l'émetteurs", 'incorrect'),
    ('coeur', 'c' + OE_LOWER + 'ur', 'correct'),
    ('c' + OE_LOWER + 'ur de marché', 'COEUR DE MARCHE', 'correct'),
    ('coeur', 'C' + OE_UPPER + 'UR', 'correct'),
    ('ex aequo', 'ex ' + AE_LOWER + 'quo', 'correct'),              # the ae ligature folds to ae
    ('ex aequo', 'ex-' + 'ae' + 'quo', 'correct'),
    ('sous-jacent', 'sous jacent', 'correct'),
    ('sous-jacent', 'sous' + NBSP + 'jacent', 'correct'),
    ('sous-jacent', 'sousjacent', 'correct'),
    ('sous-jacent', 'Sous-Jacent', 'correct'),
    ('sous-jacent', 'sous-jacents', 'incorrect'),
    ('sous-jacent', '', 'vide'),
    ('sous-jacent', None, 'ne_sait_pas'),
    ('sous-jacent', (0,), 'invalide'),
    ('sous-jacent', 'x' * 201, 'invalide'),
])
def test_texte_folding(acceptee: str, raw, status: str) -> None:
    check(make_part('texte', acceptees=(acceptee,)), raw, status)


def test_texte_fold_function() -> None:
    assert g.fold('l' + RSQUO + 'Émetteur') == g.fold("l'émetteur") == 'lemetteur'
    assert g.fold('C' + OE_UPPER + 'UR') == 'coeur'
    assert g.fold(AE_LOWER) == 'ae'
    assert g.fold('sous' + NBSP + '-' + NBSP + 'jacent') == 'sousjacent'
    assert g.fold('x' + SQUARE) == 'x2'


def test_texte_several_accepted_and_traps() -> None:
    part = make_part('texte', acceptees=("carnet d'ordres", 'carnet des ordres'),
                     pieges=(Trap('carnet', 'vocabulaire:terme_incomplet', 'Carnet de quoi ?'),))
    check(part, 'Carnet des ordres', 'correct')
    check(part, "carnet d'ordres", 'correct')
    check(part, 'CARNET', 'incorrect', 'vocabulaire:terme_incomplet', feedback='Carnet de quoi ?')
    check(part, 'livre', 'incorrect')


@pytest.mark.parametrize('raw, status', [
    ('14.72', 'correct'), (' 14.72 ', 'correct'), ('14,72', 'incorrect'), ('1472', 'incorrect'),
    ('14.720', 'incorrect'), ('', 'vide'),
])
def test_texte_strict_program_output(raw: str, status: str) -> None:
    check(make_part('texte', acceptees=('14.72',), strict=True), raw, status)


def test_texte_without_strict_folds_punctuation_away() -> None:
    check(make_part('texte', acceptees=('14.72',)), '1472', 'correct')     # why `strict` exists


# --- code -------------------------------------------------------------------------------------------------

CODE = make_part('code', lab='INFO-101.C2.L01')


def run(passed: int, total: int, minutes: float = 0, lab: str = 'INFO-101.C2.L01') -> g.LabRun:
    return g.LabRun(event_id=f'r{passed}{total}{minutes}', lab_id=lab, passed=passed, total=total,
                    ts=T0 + timedelta(minutes=minutes), source_sha256='0' * 64)


def test_code_part_from_lab_runs() -> None:
    window = (T0, T0 + timedelta(minutes=122))
    assert g.grade_part(CODE, None, seed='s').status == 'vide'
    assert g.grade_part(CODE, '', seed='s', lab_runs=[run(3, 3, lab='INFO-101.C2.L02')]).status == 'vide'
    failing = g.grade_part(CODE, '', seed='s', lab_runs=[run(1, 3), run(2, 3)])
    assert failing.status == 'incorrect' and '2/3' in failing.feedback
    assert g.grade_part(CODE, '', seed='s', lab_runs=[run(1, 3), run(3, 3)]).status == 'correct'
    assert g.grade_part(CODE, '', seed='s', lab_runs=[run(0, 0)]).status == 'incorrect'
    inside = g.grade_part(CODE, '', seed='s', lab_runs=[run(3, 3, minutes=122)], window=window)
    assert inside.status == 'correct' and inside.awarded == 1.0
    assert g.grade_part(CODE, '', seed='s', lab_runs=[run(3, 3, minutes=122.1)], window=window).status == 'vide'
    assert g.grade_part(CODE, '', seed='s', lab_runs=[run(3, 3, minutes=-1)], window=window).status == 'vide'
    naive = g.LabRun('n', 'INFO-101.C2.L01', 3, 3, datetime(2026, 12, 15, 9, 30), 'x')
    assert g.grade_part(CODE, '', seed='s', lab_runs=[naive], window=window).status == 'vide'


# --- ouverte ----------------------------------------------------------------------------------------------

OPEN = make_part('ouverte', id='c', points=8.0, criteres=(Critere('Le produit est écrit.'), Critere('La conclusion est écrite.')))


@pytest.mark.parametrize('raw', ['Ma démonstration…', '', None, 'rédigé sur papier'])
def test_ouverte_is_never_auto_graded(raw) -> None:
    result = g.grade_part(OPEN, raw, seed='s')
    assert (result.status, result.awarded, result.auto, result.points) == ('en_attente', 0.0, False, 8.0)


# --- probleme, item status ----------------------------------------------------------------------------------

PROBLEM_PARTS = (
    make_part('nombre', id='a', points=6.0, reponse='0.08', tolerance='0.005', unite='%'),
    make_part('nombre', id='b', points=6.0, reponse='24.13', tolerance='0.005', unite='%'),
    OPEN,
)


def test_problem_in_an_exam_awaits_the_rubric() -> None:
    item = make_item(PROBLEM_PARTS, usage='examen', item_id='MATH-101.X.P3/a1')
    result = g.grade(item, {'a': '0,08', 'b': '24', 'c': 'rédigé sur papier'})
    assert result.status == 'en_attente'
    assert (result.awarded, result.points) == (6.0, 20.0)
    assert [p.status for p in result.parts] == ['correct', 'incorrect', 'en_attente']


def test_problem_in_an_exercise_leaves_open_parts_out() -> None:
    item = make_item(PROBLEM_PARTS, usage='exercice')
    result = g.grade(item, {'a': '0,08', 'b': '24,13'})
    assert result.status == 'correct' and (result.awarded, result.points) == (12.0, 12.0)
    assert g.grade(item, {'a': '0,08', 'b': '24'}).status == 'incorrect'


def test_missing_answer_is_empty() -> None:
    item = make_item((PROBLEM_PARTS[0], PROBLEM_PARTS[1]), usage='examen', item_id='MATH-101.X.P1/a')
    result = g.grade(item, {})
    assert result.status == 'vide' and result.awarded == 0.0
    assert g.grade(item, {'a': None, 'b': None}).status == 'ne_sait_pas'
    assert g.grade(item, {'a': None}).status == 'ne_sait_pas'
    assert g.grade(item, {'a': '0,08'}).status == 'incorrect'


def _pr(status: str, auto: bool = True) -> g.PartResult:
    return g.PartResult('a', status, 1.0 if status == 'correct' else 0.0, 1.0, auto)


@pytest.mark.parametrize('statuses, exercise, expected', [
    ([('invalide', True), ('correct', True)], False, 'invalide'),
    ([('correct', True), ('en_attente', False)], False, 'en_attente'),
    ([('correct', True), ('en_attente', False)], True, 'correct'),
    ([('invalide', True), ('en_attente', False)], False, 'invalide'),
    ([('correct', True), ('correct', True)], False, 'correct'),
    ([('vide', True), ('vide', True)], False, 'vide'),
    ([('ne_sait_pas', True), ('vide', True)], False, 'ne_sait_pas'),
    ([('ne_sait_pas', True)], False, 'ne_sait_pas'),
    ([('correct', True), ('vide', True)], False, 'incorrect'),
    ([('incorrect', True), ('correct', True)], False, 'incorrect'),
    ([('incorrect', True), ('ne_sait_pas', True)], False, 'incorrect'),
])
def test_item_status_rule(statuses, exercise: bool, expected: str) -> None:
    assert g.combine_status([_pr(s, a) for s, a in statuses], exercise=exercise) == expected


def test_grade_is_deterministic_and_uses_the_part_seed() -> None:
    item = make_item((make_part('expression', reponse='x^3 - x'),), item_id='MATH-101.C2.E09/3')
    assert g.part_seed('MATH-101.C2.E09/3', '') == 'MATH-101.C2.E09/3'
    assert g.part_seed('MATH-101.X.P3/a1', 'b') == 'MATH-101.X.P3/a1b'
    first = g.grade(item, {'': 'x(x-1)(x+1)'})
    assert first == g.grade(item, {'': 'x(x-1)(x+1)'}) and first.status == 'correct'


# --- exercises: an empty part is not a try (§5.6) ---------------------------------------------------------

EXERCISE = make_item((
    make_part('fraction', id='a', reponse='9/4'),
    make_part('nombre', id='b', reponse='2.25'),
    make_part('ouverte', id='c', criteres=(Critere('a'), Critere('b'))),
), usage='exercice', item_id='MATH-101.C2.E10')


@pytest.mark.parametrize('answers, is_try, incomplete', [
    ({'a': '9/4', 'b': ''}, False, ('b',)),
    ({'a': '9/4'}, False, ('b',)),
    ({'a': '', 'b': ''}, False, ('a', 'b')),
    ({'a': '9/4', 'b': '2,25.1'}, False, ('b',)),
    ({'a': '2.25', 'b': '2,25'}, False, ('a',)),            # a decimal in a fraction field is unreadable
    ({'a': '9/4', 'b': '2,25'}, True, ()),                  # the empty ouverte part never blocks
    ({'a': '4/9', 'b': '3'}, True, ()),                     # wrong but complete: a try
])
def test_empty_or_unreadable_part_is_not_a_try(answers, is_try: bool, incomplete: tuple) -> None:
    result = g.grade(EXERCISE, answers)
    assert g.incomplete_parts(EXERCISE, result) == incomplete
    assert g.is_try(EXERCISE, result, answers) is is_try


def test_identical_submission_is_not_a_new_try() -> None:
    answers = {'a': '4/9', 'b': '3'}
    result = g.grade(EXERCISE, answers)
    assert not g.is_try(EXERCISE, result, answers, previous={'a': ' 4/9 ', 'b': '3'})
    assert g.is_try(EXERCISE, result, answers, previous={'a': '4/9', 'b': '2'})
    assert g.NOT_A_TRY_MESSAGE == 'Réponds à toutes les parties avant de valider.'


def test_atomic_exercise_and_code_exercise_tries() -> None:
    atomic = make_item((FRACTION,), item_id='MATH-101.C2.E07/1')
    assert not g.is_try(atomic, g.grade(atomic, {'': ''}), {'': ''})
    assert g.is_try(atomic, g.grade(atomic, {'': '4/9'}), {'': '4/9'})
    qcm = make_item((QCM,), item_id='MATH-101.C2.E01')
    assert not g.is_try(qcm, g.grade(qcm, {'': ()}), {'': ()})
    assert not g.is_try(qcm, g.grade(qcm, {'': (1,)}), {'': (1,)}, previous={'': (1,)})
    code = make_item((CODE,), item_id='INFO-101.C2.E12')
    assert not g.is_try(code, g.grade(code, {}), {})        # code tries come from lab_run events


# --- preview -------------------------------------------------------------------------------------------------

@pytest.mark.parametrize('part, raw, latex, note', [
    (PERCENT, '14,72', r'14{,}72\,\%', ''),
    (PLAIN, '1 234,5', r'1\,234{,}5', ''),
    (FRACTION, '6/8', r'\dfrac{6}{8}', ''),
    (DEVELOPED, '2(x+1)', r'2 \left(x + 1\right)', ''),
    (INTERVAL, '{1.5 ; 3}', r'\{1{,}5 ; 3\}', '2 éléments'),
    (INTERVAL, '{3}', r'\{3\}', '1 élément'),
    (INTERVAL, ']-inf ; 2] U {5}', r'\left]-\infty ; 2\right] \cup \{5\}', '1 élément, 1 intervalle'),
    (INTERVAL, '[1 ; 2] U [3 ; 4]', r'\left[1 ; 2\right] \cup \left[3 ; 4\right]', '2 intervalles'),
    (INTERVAL, 'vide', r'\varnothing', 'ensemble vide'),
    (INTERVAL, 'R', r'\mathbb{R}', '1 intervalle'),
    (INTERVAL, '', '', ''),
    (QCM, '0', '', ''),
    (make_part('texte', acceptees=('a',)), 'abc', '', ''),
])
def test_preview(part: Part, raw: str, latex: str, note: str) -> None:
    assert g.preview(part, raw) == g.Preview(latex, note)


@pytest.mark.parametrize('part, raw', [(INTERVAL, '{1,2}'), (PERCENT, '1/2'), (FRACTION, '0.5'), (DEVELOPED, 'x2')])
def test_preview_raises_parse_error(part: Part, raw: str) -> None:
    with pytest.raises(mp.ParseError):
        g.preview(part, raw)


# --- public view, key text, choice order --------------------------------------------------------------------

def test_public_view_strips_every_key() -> None:
    item = make_item((
        make_part('qcm', id='a', choix=QCM.choix, solution='sol a'),
        make_part('nombre', id='b', reponse='14.72', tolerance='0.005', unite='%', pieges=PERCENT.pieges,
                  verif=Verif('calcul', '14.72'), solution='sol b'),
        make_part('texte', id='c', acceptees=('x',), strict=True),
        OPEN,
    ), usage='examen', item_id='MATH-101.X.P2/b')
    view = g.public_view(item)
    assert view.solution == '' and view.indices == () and view.enonce == item.enonce
    for part in view.parts:
        assert part.reponse is None and part.acceptees == () and part.pieges == () and part.verif is None
        assert part.solution == '' and part.criteres == ()
        assert all(not c.correct and c.erreur is None and c.retour is None for c in part.choix)
    assert [c.texte for c in view.parts[0].choix] == [c.texte for c in QCM.choix]     # authored order
    assert (view.parts[1].unite, view.parts[1].tolerance) == ('%', '0.005')
    assert item.parts[1].reponse == '14.72' and item.solution == 'Corrigé.'            # original untouched


@pytest.mark.parametrize('part, text', [
    (QCM, '$a^6$'),
    (QCM_MULTI, 'a ; c'),
    (PERCENT, r'$14{,}72\,\%$ (à $0{,}005$ près)'),
    (PLAIN, r'$1\,234{,}5$'),
    (make_part('nombre', reponse='12', unite='ans'), '$12$ ans'),
    (FRACTION, r'$\dfrac{9}{4}$'),
    (DEVELOPED, r'$x^{2} + 2 x + 1$ (forme développée)'),
    (make_part('expression', reponse='x^2+4x-12', forme='reduite'),
     r'$x^{2} + 4 x - 12$ (forme développée et réduite)'),
    (make_part('expression', reponse='3x(3x-4)', forme='factorisee'),
     r'$3 x \left(3 x - 4\right)$ (forme factorisée)'),
    (make_part('expression', reponse='x/2', forme='sans_decimale'), r'$\dfrac{x}{2}$ (sans nombre décimal)'),
    (INTERVAL, r'$\left[-2 ; +\infty\right[$'),
    (make_part('texte', acceptees=('sous-jacent', 'actif sous-jacent')), 'sous-jacent ou actif sous-jacent'),
    (CODE, 'Lab INFO-101.C2.L01 : tous les tests réussis.'),
    (OPEN, '- Le produit est écrit.\n- La conclusion est écrite.'),
    (make_part('nombre', reponse='abc'), 'abc'),
])
def test_key_text(part: Part, text: str) -> None:
    assert g.key_text(part) == text


def test_choice_order_is_a_seeded_permutation() -> None:
    order = g.choice_order(4, 'attempt|MATH-101.C2.Q03')
    assert sorted(order) == [0, 1, 2, 3] and order == g.choice_order(4, 'attempt|MATH-101.C2.Q03')
    assert len({g.choice_order(6, f'a|{k}') for k in range(30)}) > 1
    assert g.choice_order(0, 'x') == ()


# --- content defects never raise ---------------------------------------------------------------------------

@pytest.mark.parametrize('part', [
    make_part('nombre', reponse='quatorze'),
    make_part('nombre', reponse='1', tolerance='x'),
    make_part('fraction', reponse='0.5'),
    make_part('fraction', reponse='1/2', forme='developpee'),
    make_part('expression', reponse='2x+', variables=('x',)),
    make_part('expression', reponse='2x', forme='jolie'),
    make_part('ensemble', reponse='{1,2}'),
    make_part('texte', acceptees=()),
    make_part('nombre', reponse=None),
])
def test_content_defect_is_invalid_not_an_exception(part: Part) -> None:
    result = g.grade_part(part, '1', seed='s')
    assert result.status == 'invalide' and result.feedback == g.CONTENT_DEFECT_MESSAGE


# --- linter helpers ------------------------------------------------------------------------------------------

def test_parse_key() -> None:
    assert g.parse_key(PERCENT) == mp.parse_number('14.72')
    assert g.parse_key(FRACTION) == (9, 4)
    assert g.parse_key(QCM) == (0,)
    assert g.parse_key(CODE) is None and g.parse_key(OPEN) is None
    for bad in (make_part('nombre', reponse='1/2'), make_part('nombre', reponse=''), make_part('texte', acceptees=()),
                make_part('texte', acceptees=('...',)), make_part('ensemble', reponse='{1,2}'),
                make_part('nombre', reponse='1', tolerance='1/2')):
        with pytest.raises(mp.ParseError):
            g.parse_key(bad)


def test_check_key() -> None:
    for good in (QCM, QCM_MULTI, PERCENT, PLAIN, FRACTION, DEVELOPED, INTERVAL, CODE, OPEN,
                 make_part('texte', acceptees=("carnet d'ordres", 'carnet des ordres'))):
        assert g.check_key(good, seed='s') == [], good
    assert 'illisible' in g.check_key(make_part('fraction', reponse='0.5'))[0]
    assert 'fraction_non_simplifiee' in g.check_key(make_part('fraction', reponse='18/8'))[0]
    assert g.check_key(make_part('fraction', reponse='18/8', forme='libre')) == []
    assert 'developpee_attendue' in g.check_key(make_part('expression', reponse='(x+1)^2', forme='developpee'))[0]
    two_correct = make_part('qcm', choix=(Choice('a', True), Choice('b', True), Choice('c')))
    assert any('exactement une' in problem for problem in g.check_key(two_correct))
    none_correct = make_part('qcm_multi', choix=(Choice('a'), Choice('b'), Choice('c')))
    assert g.check_key(none_correct)
    assert g.key_answer(QCM) == (0,) and g.key_answer(PERCENT) == '14.72' and g.key_answer(CODE) is None


def test_check_key_refuses_a_negative_tolerance() -> None:
    # Review: tolerance = '-1' was silently read as 1 (abs) and the linter reported nothing.
    problems = g.check_key(make_part('nombre', reponse='14', tolerance='-1'))
    assert problems and 'tolérance négative' in problems[0] and problems[0].startswith('clé illisible')
    assert g.check_key(make_part('nombre', reponse='14', tolerance='0.5')) == []
    assert g.check_key(make_part('nombre', reponse='14', tolerance='0,5')) == []


def test_trap_tolerance_recognises_every_rounding() -> None:
    # 2/6 instead of 6/2: 0,3, 0,33 and 0,333 are the same error; 0,4 is another number.
    part = make_part('nombre', reponse='3', pieges=(Trap('0.33', 'calcul:quotient_inverse', 'x', tolerance='0.04'),
                                                    Trap('0.35', 'methode:autre', 'y')))
    for raw in ('0,3', '0,33', '0,333', '0.3333'):
        result = g.grade_part(part, raw, seed='s')
        assert (result.status, result.error_tag, result.feedback) == ('incorrect', 'calcul:quotient_inverse', 'x'), raw
    assert g.grade_part(part, '0,35', seed='s').error_tag == 'methode:autre'          # an exact piege is read first
    assert g.grade_part(part, '0,4', seed='s').error_tag is None
    assert g.grade_part(part, '3', seed='s').status == 'correct'
    without = make_part('nombre', reponse='3', pieges=(Trap('0.33', 'calcul:quotient_inverse'),))
    assert g.grade_part(without, '0,3', seed='s').error_tag is None


def test_check_traps() -> None:
    assert g.check_traps(PERCENT) == [] and g.check_traps(FRACTION) == [] and g.check_traps(DEVELOPED) == []
    part = make_part('nombre', reponse='0.08', tolerance='0.005', unite='%', pieges=(
        Trap('0.08', 'a:correct'), Trap('0.0008', 'a:pourcent'), Trap('x', 'a:illisible'),
        Trap('5', 'a:cinq'), Trap('5.0', 'a:double')))
    problems = g.check_traps(part)
    assert any('0.08' in p and 'noté correct' in p for p in problems)
    assert any('0.0008' in p and 'jamais reconnu' in p for p in problems)
    assert any('« x » illisible' in p for p in problems)
    assert any('5.0' in p and 'double' in p for p in problems)
    assert len(problems) == 4
    # A piege's own tolerance: of use, away from the key, for a number only.
    def tolerance_problems(own: str, **fields) -> list[str]:
        return g.check_traps(make_part('nombre', reponse='3', pieges=(Trap('0.33', 'calcul:inverse', tolerance=own),),
                                       **fields))
    assert tolerance_problems('0.04') == []
    assert any('sans effet' in p for p in tolerance_problems('0.04', tolerance='0.05'))
    assert any('atteint la bonne réponse' in p for p in tolerance_problems('2.7'))
    assert any('illisible' in p for p in tolerance_problems('peu'))
    text_trap = make_part('fraction', reponse='1/2', pieges=(Trap('2', 'calcul:inverse', tolerance='0.1'),))
    assert any('type nombre' in p for p in g.check_traps(text_trap))
    expr_part = make_part('expression', reponse='2x+2', pieges=(Trap('2x+1', 'a:b'), Trap('1+2x', 'a:c')))
    assert any('double' in p for p in g.check_traps(expr_part))
    text_part = make_part('texte', acceptees=('coeur',), pieges=(Trap('c' + OE_LOWER + 'ur', 'a:b'),))
    assert any('noté correct' in p for p in g.check_traps(text_part))


@pytest.mark.parametrize('part, ok', [
    # calcul
    (make_part('fraction', reponse='9/4', verif=Verif('calcul', '(2/3)^(-2)')), True),
    (make_part('fraction', reponse='4/9', verif=Verif('calcul', '(2/3)^(-2)')), False),
    (make_part('fraction', reponse='4', verif=Verif('calcul', '2^(-3) / 2^(-5)')), True),
    (make_part('nombre', reponse='0.975', verif=Verif('calcul', '1 + (-2.5)/100')), True),
    (make_part('nombre', reponse='0.08', tolerance='0.005', unite='%',
               verif=Verif('calcul', '((1 - 0.1944)*(1 + 0.2423) - 1)*100')), True),
    (make_part('nombre', reponse='24.13', tolerance='0.005', unite='%',
               verif=Verif('calcul', '(1/(1 - 0.1944) - 1)*100')), True),
    (make_part('nombre', reponse='4.79', tolerance='0.005', unite='%',
               verif=Verif('calcul', '((1 - 0.1944)*(1 + 0.2423) - 1)*100')), False),
    (make_part('nombre', reponse='1.41421356237', verif=Verif('calcul', 'sqrt(2)')), True),
    (make_part('nombre', reponse='1.4142', verif=Verif('calcul', 'sqrt(2)')), False),
    (make_part('expression', reponse='x^2+2x+1', verif=Verif('calcul', '(x+1)^2')), True),
    (make_part('expression', reponse='x^2+1', verif=Verif('calcul', '(x+1)^2')), False),
    (make_part('ensemble', reponse='{3}', verif=Verif('calcul', '6/2')), True),
    (make_part('nombre', reponse='1', verif=Verif('calcul', '1/0')), False),
    (make_part('nombre', reponse='1', verif=Verif('calcul', '1+')), False),
    # equation
    (make_part('ensemble', reponse='{-2 ; 5}', verif=Verif('equation', 'x^2 - 3x - 10 = 0')), True),
    (make_part('ensemble', reponse='{-2}', verif=Verif('equation', 'x^2 - 3x - 10 = 0')), False),
    (make_part('ensemble', reponse='{-2 ; 4}', verif=Verif('equation', 'x^2 - 3x - 10 = 0')), False),
    (make_part('fraction', reponse='3/2', verif=Verif('equation', '2x - 3 = 0')), True),
    (make_part('nombre', reponse='1.5', verif=Verif('equation', '2t - 3 = 0', inconnue='t')), True),
    (make_part('nombre', reponse='1.4142', tolerance='0.0001', verif=Verif('equation', 'x*abs(x) = 2')), True),
    (make_part('nombre', reponse='1.4142', verif=Verif('equation', 'x*abs(x) = 2')), False),
    (make_part('ensemble', reponse='{-sqrt(2) ; sqrt(2)}', verif=Verif('equation', 'x^2 = 2')), True),
    (make_part('ensemble', reponse='R', verif=Verif('equation', '2(x+1) = 2x + 2')), True),
    (make_part('ensemble', reponse='vide', verif=Verif('equation', 'x + 1 = x')), True),
    (make_part('ensemble', reponse='{1}', verif=Verif('equation', 'x <= 1')), False),
    # inequation (the examples of §3.4)
    (make_part('ensemble', reponse='[-2 ; +inf[', verif=Verif('inequation', '3 - 2*x <= 7')), True),
    (make_part('ensemble', reponse='[-3 ; +inf[', verif=Verif('inequation', '5 - 4*x <= 17')), True),
    (make_part('ensemble', reponse=']-inf ; -2[', verif=Verif('inequation', '5 - 3*x > 11')), True),
    (make_part('ensemble', reponse=']-inf ; -4]', verif=Verif('inequation', '4 - x/2 >= 6')), True),
    (make_part('ensemble', reponse=']-inf ; -2]', verif=Verif('inequation', '2*(x - 1) >= 5*x + 4')), True),
    (make_part('ensemble', reponse=']-inf ; -2]', verif=Verif('inequation', '3 - 2*x <= 7')), False),
    (make_part('ensemble', reponse=']-2 ; +inf[', verif=Verif('inequation', '3 - 2*x <= 7')), False),
    (make_part('ensemble', reponse=']-inf ; 1/3[', verif=Verif('inequation', '3x < 1')), True),
    (make_part('ensemble', reponse=']-inf ; 0.33[', verif=Verif('inequation', '3x < 1')), False),
    (make_part('ensemble', reponse=']0 ; +inf[', verif=Verif('inequation', '1/x > 0')), True),
    (make_part('ensemble', reponse='[-2 ; +inf[', verif=Verif('inequation', '3 - 2*x = 7')), False),
    # fait, manuel, missing
    (make_part('nombre', reponse='250', verif=Verif('fait', 'spy_2025_nb_rendements')), True),
    (make_part('nombre', reponse='1.2275', tolerance='0.005', unite='%', verif=Verif('fait', 'spy_2025_ecart_type_pct')), True),
    (make_part('nombre', reponse='251', verif=Verif('fait', 'spy_2025_nb_rendements')), False),
    (make_part('nombre', reponse='250', verif=Verif('fait', 'inconnu')), False),
    (make_part('texte', acceptees=('a',), verif=Verif('manuel', 'lecture du graphique')), True),
    (make_part('nombre', reponse='2', verif=Verif('manuel', '')), False),
    (make_part('nombre', reponse='2'), False),
    (make_part('expression', reponse='x'), False),
    (make_part('texte', acceptees=('a',)), True),
    (make_part('qcm', choix=QCM.choix), True),
])
def test_check_verif(part: Part, ok: bool) -> None:
    facts = {
        'spy_2025_nb_rendements': Fact('spy_2025_nb_rendements', 250.0, 0.0, ('250',), ('spy_2025.csv',), 'n'),
        'spy_2025_ecart_type_pct': Fact('spy_2025_ecart_type_pct', 1.2279, 0.0005, ('1,23',), ('spy_2025.csv',), 's'),
    }
    outcome = g.check_verif(part, facts=facts, seed='MATH-101.C2.E07/1')
    assert outcome.ok is ok, outcome
    assert (outcome.message == '') is ok


def test_check_verif_messages_print_the_computed_value() -> None:
    outcome = g.check_verif(make_part('fraction', reponse='4/9', verif=Verif('calcul', '(2/3)^(-2)')))
    assert outcome.computed == '9/4' and '9/4' in outcome.message and '4/9' in outcome.message
    outcome = g.check_verif(make_part('nombre', reponse='1', verif=Verif('calcul', '1 + (-2.5)/100')))
    assert outcome.computed == '0.975'
    outcome = g.check_verif(make_part('ensemble', reponse='{-2}', verif=Verif('equation', 'x^2 - 3x - 10 = 0')))
    assert '5' in outcome.message and '-2 ; 5' in outcome.computed
    outcome = g.check_verif(make_part('ensemble', reponse=']-inf ; -2]', verif=Verif('inequation', '3 - 2*x <= 7')))
    assert 'x = ' in outcome.message
    assert g.verif_required(PERCENT) and not g.verif_required(QCM)


# --- Logarithms and exponentials (MATH-102) -----------------------------------------------------------------

DOUBLING = 'ln(2)/ln(1,05)'


def test_expression_with_a_tolerance_accepts_the_value_and_the_expression() -> None:
    part = make_part('expression', reponse=DOUBLING, tolerance='0,05')
    for raw in ('ln(2)/ln(1,05)', 'ln(2)/ln(1.05)', 'log(2)/log(1,05)', '14,2', '14.21', 'ln(2)/0,0488'):
        check(part, raw, 'correct')
    for raw in ('14', 'ln(2)*ln(1,05)', '2/1,05'):
        check(part, raw, 'incorrect')
    # Close, but too rough: the question asks for a rounded value, so the message is about the rounding.
    near = check(part, '14,3', 'incorrect', 'calcul:arrondi_trop_large').feedback
    assert 'arrondi' in near and 'valeur exacte' not in near
    assert g.check_key(part) == []
    assert g.key_text(part).endswith('(environ $14{,}2067$, à $0{,}05$ près)')
    trapped = make_part('expression', reponse=DOUBLING, tolerance='0,05', pieges=(Trap('1/0,05', 'methode:lineaire', None),))
    check(trapped, '20', 'incorrect', 'methode:lineaire')
    check(trapped, '20,01', 'incorrect', 'methode:lineaire')
    assert 'sans lettre' in g.check_key(make_part('expression', reponse='2x', tolerance='0,1'))[0]


def test_expression_without_tolerance_wants_the_exact_value_and_says_so() -> None:
    part = make_part('expression', reponse=DOUBLING)
    check(part, 'log(2)/log(1,05)', 'correct')
    for raw in ('14,2', '14,21'):
        assert 'valeur exacte' in check(part, raw, 'incorrect', 'forme:valeur_exacte_attendue').feedback
    check(part, '14', 'incorrect')                        # an integer is a guess, not a rounded value
    check(part, '20,5', 'incorrect')
    check(make_part('expression', reponse='1/3'), '0,33', 'incorrect')


def test_expression_ln_typed_for_log_gets_its_own_feedback() -> None:
    assert 'népérien' in check(make_part('expression', reponse='ln(2)'), 'log(2)', 'incorrect', 'notion:ln_ou_log').feedback
    check(make_part('expression', reponse='x*log(x)'), 'xln(x)', 'incorrect', 'notion:ln_ou_log')
    check(make_part('expression', reponse='ln(2)'), 'log(3)', 'incorrect')
