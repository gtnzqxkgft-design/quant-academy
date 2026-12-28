from __future__ import annotations

# Tests of value sets (SPEC §3.4, rule E038, item ids of §2.1): expansion, ids, French rendering of
# values in text fields, machine fields substituted as written, and every E038 case.

import copy
from pathlib import Path

import pytest

from academy.engine import content
from academy.engine.content import ContentError, expand_value_sets, parse_toml, value_to_latex

FIXTURE = Path(__file__).resolve().parent / 'fixtures' / 'content'

# The exercise record E07 of SPEC §3.4, verbatim.
E07 = r"""[[question]]
id = 'MATH-101.C2.E07'
type = 'fraction'
niveau = 2
competences = ['MATH-101:puissances', 'MATH-101:fractions']
enonce = '''Calcule $\left(\dfrac{<<p>>}{<<q>>}\right)^{-2}$. Réponds par une fraction irréductible.'''
reponse = '<<r>>'
forme = 'irreductible'
verif = { calcul = '(<<p>>/<<q>>)^(-2)' }
indices = [
  '''Que devient $a^{-n}$ quand $a \neq 0$ ?''',
  '''$a^{-n} = \dfrac{1}{a^n}$ : commence par écrire l'inverse de la fraction.''',
]
solution = '''$\left(\dfrac{<<p>>}{<<q>>}\right)^{-2} = \left(\dfrac{<<q>>}{<<p>>}\right)^{2} = <<r>>$.'''

[[question.piege]]
reponse = '<<w>>'
erreur = 'puissance:exposant_negatif_ignore'
retour = '''Tu as calculé le carré de la fraction de départ. Quel est le rôle du signe $-$ dans l'exposant ?'''

[[question.jeu]]
valeurs = { p = '2', q = '3', r = '9/4', w = '4/9' }

[[question.jeu]]
valeurs = { p = '3', q = '5', r = '25/9', w = '9/25' }
"""

# The exam variant Q07/a of SPEC §3.4, verbatim.
Q07A = r"""[[question]]
id = 'MATH-101.X.Q07'
type = 'ensemble'
niveau = 3
points = 4
competences = ['MATH-101:inequations']

[[question.variante]]
v = 'a'
enonce = '''Résous dans $\mathbb{R}$ : $<<a>> - <<b>>x \leq <<c>>$. Donne l'ensemble des solutions sous forme d'intervalle.'''
reponse = '[<<s>> ; +inf['
verif = { inequation = '<<a>> - <<b>>*x <= <<c>>', inconnue = 'x' }
solution = '''$-<<b>>x \leq <<d>>$. On divise par $-<<b>>$, qui est négatif : le sens change, $x \geq <<s>>$. $S = [<<s>> ; +\infty[$.'''
[[question.variante.piege]]
reponse = ']-inf ; <<s>>]'
erreur = 'inegalite:sens_non_inverse'
[[question.variante.jeu]]
valeurs = { a = '3', b = '2', c = '7', d = '4', s = '-2' }
[[question.variante.jeu]]
valeurs = { a = '5', b = '4', c = '17', d = '12', s = '-3' }
"""


def e07() -> dict:
    return parse_toml(E07, 'exercices.toml')['question'][0]


def simple(enonce: str = 'Calcule $<<a>> + 1$.', reponse: str = '<<r>>', jeux: list | None = None) -> dict:
    return {
        'id': 'MATH-101.C1.E01', 'type': 'nombre', 'niveau': 1, 'competences': ['MATH-101:puissances'],
        'enonce': enonce, 'reponse': reponse,
        'jeu': [{'valeurs': {'a': '2', 'r': '3'}}] if jeux is None else jeux,
    }


def e038(question: dict, question_id: str = 'MATH-101.C1.E01') -> ContentError:
    with pytest.raises(ContentError) as caught:
        expand_value_sets(question, question_id)
    return caught.value


# --- French rendering of values ------------------------------------------------------------------------

@pytest.mark.parametrize(('value', 'latex'), [
    ('0', '0'),
    ('-3', '-3'),
    ('7', '7'),
    ('999', '999'),
    ('1000', '1\\,000'),
    ('1500', '1\\,500'),
    ('-25000', '-25\\,000'),
    ('1234567', '1\\,234\\,567'),
    ('0.5', '0{,}5'),
    ('-0.25', '-0{,}25'),
    ('12.75', '12{,}75'),
    ('1500.25', '1\\,500{,}25'),
    ('2/3', '\\dfrac{2}{3}'),
    ('-9/4', '-\\dfrac{9}{4}'),
    ('1500/7', '\\dfrac{1\\,500}{7}'),
    ('0012', '0012'),
])
def test_value_to_latex(value: str, latex: str) -> None:
    assert value_to_latex(value) == latex


@pytest.mark.parametrize('value', ['', '1,5', '1e3', '+3', '.5', '5.', '1/2/3', '1.5/2', 'x', ' 3', '3 ', '--3'])
def test_value_to_latex_rejects(value: str) -> None:
    with pytest.raises(ValueError):
        value_to_latex(value)


def test_placeholders_and_math_spans() -> None:
    assert content.placeholders('$<<a>> + <<b>>$ puis <<a>>') == ['a', 'b', 'a']
    text = 'Soit $x$, puis $$y$$ et \\$ pas maths `$code$` fin $z'
    spans = [text[start:stop] for start, stop in content.math_spans(text)]
    assert spans == ['x', 'y']


# --- Expansion --------------------------------------------------------------------------------------------

def test_spec_e07_expansion_ids_and_rendering() -> None:
    expanded = expand_value_sets(e07(), 'MATH-101.C2.E07')
    assert [(item_id, jeu) for item_id, jeu, _ in expanded] == [('MATH-101.C2.E07/1', 1), ('MATH-101.C2.E07/2', 2)]
    _, _, first = expanded[0]
    assert 'jeu' not in first
    assert first['enonce'] == ('Calcule $\\left(\\dfrac{2}{3}\\right)^{-2}$. Réponds par une fraction '
                               'irréductible.')
    assert first['solution'] == ('$\\left(\\dfrac{2}{3}\\right)^{-2} = \\left(\\dfrac{3}{2}\\right)^{2} = '
                                 '\\dfrac{9}{4}$.')
    # Machine fields keep the machine string as written.
    assert first['reponse'] == '9/4'
    assert first['verif'] == {'calcul': '(2/3)^(-2)'}
    assert first['piege'][0]['reponse'] == '4/9'
    assert first['piege'][0]['erreur'] == 'puissance:exposant_negatif_ignore'
    # Fields without placeholder are untouched.
    assert first['indices'] == e07()['indices']
    assert first['forme'] == 'irreductible' and first['niveau'] == 2
    _, _, second = expanded[1]
    assert second['reponse'] == '25/9' and second['verif'] == {'calcul': '(3/5)^(-2)'}
    assert '\\dfrac{25}{9}' in second['solution']


def test_spec_exam_variant_expansion_ids() -> None:
    variant = parse_toml(Q07A, 'examen.toml')['question'][0]['variante'][0]
    expanded = expand_value_sets(variant, 'MATH-101.X.Q07/a')
    assert [item_id for item_id, _, _ in expanded] == ['MATH-101.X.Q07/a1', 'MATH-101.X.Q07/a2']
    _, _, first = expanded[0]
    assert first['enonce'].startswith('Résous dans $\\mathbb{R}$ : $3 - 2x \\leq 7$.')
    assert first['reponse'] == '[-2 ; +inf['
    assert first['verif'] == {'inequation': '3 - 2*x <= 7', 'inconnue': 'x'}
    assert first['piege'][0]['reponse'] == ']-inf ; -2]'
    assert first['solution'] == ('$-2x \\leq 4$. On divise par $-2$, qui est négatif : le sens change, '
                                 '$x \\geq -2$. $S = [-2 ; +\\infty[$.')
    assert expanded[1][2]['enonce'].startswith('Résous dans $\\mathbb{R}$ : $5 - 4x \\leq 17$.')


def test_no_value_set_gives_one_record_without_suffix() -> None:
    question = {'id': 'MATH-101.C1.E02', 'type': 'nombre', 'enonce': 'Calcule $2^3$.', 'reponse': '8'}
    ((item_id, jeu, record),) = expand_value_sets(question, 'MATH-101.C1.E02')
    assert (item_id, jeu) == ('MATH-101.C1.E02', None)
    assert record == question and record is not question


def test_expansion_does_not_mutate_the_input() -> None:
    question = e07()
    before = copy.deepcopy(question)
    expanded = expand_value_sets(question, 'MATH-101.C2.E07')
    expanded[0][2]['piege'][0]['reponse'] = 'changé'
    assert question == before


def test_large_and_decimal_values_render_in_french() -> None:
    question = simple('Un capital de $<<c>>$ euros placé à $<<t>>\\,\\%$ donne $<<r>>$.', '<<r>>',
                      [{'valeurs': {'c': '1500', 't': '2.5', 'r': '1537.5'}}])
    ((item_id, jeu, record),) = expand_value_sets(question, 'MATH-101.C1.E01')
    assert (item_id, jeu) == ('MATH-101.C1.E01/1', 1)
    assert record['enonce'] == 'Un capital de $1\\,500$ euros placé à $2{,}5\\,\\%$ donne $1\\,537{,}5$.'
    assert record['reponse'] == '1537.5'


def test_placeholders_in_choices_parts_and_lists() -> None:
    question = {
        'id': 'MATH-101.C1.E05', 'type': 'probleme', 'niveau': 2, 'competences': ['MATH-101:puissances'],
        'enonce': 'Un placement de $<<c>>$ euros.',
        'partie': [
            {'id': 'a', 'type': 'nombre', 'enonce': 'Valeur après un an à $<<t>>\\,\\%$ ?', 'reponse': '<<v>>',
             'verif': {'calcul': '<<c>>*(1+<<t>>/100)'}, 'solution': '$<<v>>$'},
            {'id': 'b', 'type': 'qcm', 'enonce': 'Lequel ?',
             'choix': [{'texte': '$<<v>>$', 'correct': True}, {'texte': '$<<c>>$'}]},
        ],
        'indices': ['Pense à $<<t>>\\,\\%$.'],
        'jeu': [{'valeurs': {'c': '2000', 't': '3', 'v': '2060'}}, {'valeurs': {'c': '100', 't': '0.5', 'v': '100.5'}}],
    }
    (_, _, first), (_, _, second) = expand_value_sets(question, 'MATH-101.C1.E05')
    assert first['partie'][0]['reponse'] == '2060'
    assert first['partie'][0]['verif'] == {'calcul': '2000*(1+3/100)'}
    assert first['partie'][0]['solution'] == '$2\\,060$'
    assert first['partie'][1]['choix'][0] == {'texte': '$2\\,060$', 'correct': True}
    assert first['indices'] == ['Pense à $3\\,\\%$.']
    assert second['partie'][0]['enonce'] == 'Valeur après un an à $0{,}5\\,\\%$ ?'
    assert second['partie'][0]['reponse'] == '100.5'


def test_nine_value_sets_allowed() -> None:
    jeux = [{'valeurs': {'a': str(n), 'r': str(n + 1)}} for n in range(9)]
    expanded = expand_value_sets(simple(jeux=jeux), 'MATH-101.C1.E01')
    assert [item_id for item_id, _, _ in expanded][-1] == 'MATH-101.C1.E01/9'


def test_negative_value_after_operator_word_is_allowed() -> None:
    # Only the sign patterns are refused; a negative value elsewhere reads correctly.
    # Review: this test used to accept 'Calcule $<<a>>^2$' with a = '-3' and key 9, which shows
    # « -3² » (that is -9); a negative value before '^' is now E038 (next tests), so the bracketed
    # form is the one allowed here.
    question = simple('Calcule $(<<a>>)^2$ et $(<<a>>) + 1$ et $x^{<<a>>}$.', '<<r>>',
                      [{'valeurs': {'a': '-3', 'r': '9'}}])
    ((_, _, record),) = expand_value_sets(question, 'MATH-101.C1.E01')
    assert record['enonce'] == 'Calcule $(-3)^2$ et $(-3) + 1$ et $x^{-3}$.'


@pytest.mark.parametrize(('enonce', 'value', 'fragment'), [
    ('Calcule $<<a>>^2$.', '-3', 'juste avant « ^ »'),
    ('Calcule $<<a>> ^{2}$.', '-0.5', 'juste avant « ^ »'),
    ('Calcule $<<a>>^{-1}$.', '-2/3', 'juste avant « ^ »'),
    ('Calcule $x^<<a>>$.', '12', 'juste après « ^ »'),
    ('Calcule $x^<<a>>$.', '-2', 'juste après « ^ »'),
    ('Calcule $x^ <<a>>$.', '0.5', 'juste après « ^ »'),
    ('Calcule $x^<<a>>$.', '2/3', 'juste après « ^ »'),
    ('Calcule $u_<<a>>$.', '10', 'juste après « _ »'),
])
def test_value_that_misreads_around_a_power_is_e038(enonce: str, value: str, fragment: str) -> None:
    # Review addition: x^<<n>> with n = '12' shows x¹2 (only the first character is raised), and
    # <<a>>^2 with a = '-3' shows -3², read -(3²). Both make a correct answer look wrong.
    question = simple(enonce, '<<r>>', [{'valeurs': {'a': '2', 'r': '4'}}, {'valeurs': {'a': value, 'r': '4'}}])
    error = e038(question)
    assert error.code == 'E038'
    assert error.message.startswith('MATH-101.C1.E01/2 : ')
    assert fragment in error.message and '<<a>>' in error.message


@pytest.mark.parametrize('enonce', [
    'Calcule $x^<<a>>$ et $u_<<a>>$.',               # one character: raised whole
    'Calcule $x^{<<a>>}$ et $\\left(<<a>>\\right)^2$.',
    'Calcule $-<<a>>^2$.',                              # a written minus before a positive value
])
def test_value_around_a_power_that_reads_correctly(enonce: str) -> None:
    question = simple(enonce, '<<r>>', [{'valeurs': {'a': '7', 'r': '4'}}])
    ((_, _, record),) = expand_value_sets(question, 'MATH-101.C1.E01')
    assert '<<' not in record['enonce']
    # machine fields are not concerned: '<<a>>^2' in verif is written as the author means it
    question = simple('Calcule $(<<a>>)^2$.', '<<r>>', [{'valeurs': {'a': '-3', 'r': '9'}}])
    question['verif'] = {'calcul': '(<<a>>)^2'}
    ((_, _, record),) = expand_value_sets(question, 'MATH-101.C1.E01')
    assert record['verif'] == {'calcul': '(-3)^2'}


# --- E038 -------------------------------------------------------------------------------------------------

def test_more_than_nine_value_sets() -> None:
    jeux = [{'valeurs': {'a': str(n), 'r': str(n + 1)}} for n in range(10)]
    error = e038(simple(jeux=jeux))
    assert error.code == 'E038' and '10 jeux' in error.message and 'au plus 9' in error.message


def test_placeholder_without_value_set() -> None:
    error = e038(simple(jeux=[]))
    assert error.code == 'E038' and 'sans jeu de valeurs' in error.message


def test_placeholder_outside_math_in_text_field() -> None:
    error = e038(simple('Calcule <<a>> + 1.'))
    assert error.code == 'E038' and 'hors des maths' in error.message and '« enonce »' in error.message


def test_placeholder_in_code_span_is_outside_math() -> None:
    error = e038(simple('Calcule `$<<a>>$` + 1.'))
    assert error.code == 'E038' and 'hors des maths' in error.message


def test_placeholder_outside_math_in_trap_feedback() -> None:
    question = simple()
    question['piege'] = [{'reponse': '<<a>>', 'erreur': 'calcul:oubli', 'retour': 'Tu as écrit <<a>>.'}]
    error = e038(question)
    assert error.code == 'E038' and 'piege[1].retour' in error.message


def test_placeholder_in_machine_field_needs_no_dollars() -> None:
    question = simple()
    question['verif'] = {'calcul': '<<a>> + 1'}
    ((_, _, record),) = expand_value_sets(question, 'MATH-101.C1.E01')
    assert record['verif'] == {'calcul': '2 + 1'}


def test_unknown_placeholder() -> None:
    error = e038(simple('Calcule $<<b>> + 1$.'))
    assert error.code == 'E038' and '<<b>>' in error.message and 'sans valeur' in error.message


def test_unused_value() -> None:
    error = e038(simple(jeux=[{'valeurs': {'a': '2', 'r': '3', 'z': '0'}}]))
    assert error.code == 'E038' and '« z »' in error.message and 'utilisée nulle part' in error.message


def test_value_sets_with_different_names() -> None:
    error = e038(simple(jeux=[{'valeurs': {'a': '2', 'r': '3'}}, {'valeurs': {'a': '2', 's': '3'}}]))
    assert error.code == 'E038' and 'jeu 2' in error.message and 'différents' in error.message


@pytest.mark.parametrize('value', ['1,5', '1e3', 'x', '', '+2', '1/0', '2/3/4', ' 2', '0x10'])
def test_value_that_is_not_a_number(value: str) -> None:
    error = e038(simple(jeux=[{'valeurs': {'a': value, 'r': '3'}}]))
    assert error.code == 'E038' and "n'est ni un entier" in error.message


@pytest.mark.parametrize('value', [2, 0.5, True])
def test_value_that_is_not_a_string(value: object) -> None:
    error = e038(simple(jeux=[{'valeurs': {'a': value, 'r': '3'}}]))
    assert error.code == 'E038' and 'entre apostrophes' in error.message


def test_empty_value_set_and_bad_shapes() -> None:
    assert e038(simple(jeux=[{'valeurs': {}}])).code == 'E038'
    assert e038(simple(jeux=[{'valeurs': 'a=2'}])).code == 'E038'
    assert e038(simple(jeux=[{}])).code == 'E038'
    assert e038(simple(jeux=[{'valeurs': {'a': '2', 'r': '3'}, 'poids': 2}])).code == 'E003'
    bad = simple()
    bad['jeu'] = {'valeurs': {'a': '2'}}
    assert e038(bad).code == 'E003'


@pytest.mark.parametrize(('enonce', 'values', 'pattern'), [
    ('Calcule $5 + <<a>>$.', {'a': '-3'}, '+ -'),
    ('Calcule $5 - <<a>>$.', {'a': '-3'}, '- -'),
    ('Calcule $<<b>> - <<a>>$.', {'a': '-3', 'b': '1'}, '- -'),
    ('Calcule $2 \\times <<a>>$.', {'a': '-3'}, '\\times -'),
    ('Calcule $2 \\times <<a>>$.', {'a': '-1/2'}, '\\times -'),
    ('On a $x = +<<a>>$.', {'a': '3'}, '= +'),       # a hand-written '+' glued to any value
    ('Calcule $<<b>> + <<a>>$.', {'b': '5', 'a': '-0.5'}, '+ -'),
])
def test_sign_patterns_after_substitution(enonce: str, values: dict, pattern: str) -> None:
    question = {'id': 'MATH-101.C1.E01', 'type': 'nombre', 'enonce': enonce, 'reponse': '0',
                'verif': {'calcul': ' + '.join(f'<<{name}>>' for name in values)},
                'jeu': [{'valeurs': {'a': '1', 'b': '1'} if 'b' in values else {'a': '1'}}, {'valeurs': values}]}
    error = e038(question)
    assert error.code == 'E038'
    assert f'« {pattern} »' in error.message
    expected = 'MATH-101.C1.E01/1 : ' if pattern == '= +' else 'MATH-101.C1.E01/2 : '
    assert error.message.startswith(expected)


def test_sign_pattern_written_by_the_author_is_not_e038() -> None:
    # The sign rule applies to inserted values only; a hand-written '- -' is the linter's business.
    question = simple('Calcule $<<a>> - -1$.')
    ((_, _, record),) = expand_value_sets(question, 'MATH-101.C1.E01')
    assert record['enonce'] == 'Calcule $2 - -1$.'


def test_sign_pattern_in_machine_field_is_allowed() -> None:
    question = simple('Calcule $5 - (<<a>>)$.', '<<r>>', [{'valeurs': {'a': '-3', 'r': '8'}}])
    question['verif'] = {'calcul': '5 - <<a>>'}
    ((_, _, record),) = expand_value_sets(question, 'MATH-101.C1.E01')
    assert record['verif'] == {'calcul': '5 - -3'}


# --- Value sets through the loader ---------------------------------------------------------------------

def test_fixture_items_of_a_value_set_question() -> None:
    curriculum = content.load_curriculum(FIXTURE, strict=True)
    items = curriculum.items_of_question('MATH-101.C1.E01')
    assert [item.id for item in items] == ['MATH-101.C1.E01/1', 'MATH-101.C1.E01/2']
    assert [item.jeu for item in items] == [1, 2]
    assert all(item.question_id == 'MATH-101.C1.E01' for item in items)
    assert all('<<' not in item.enonce and '<<' not in item.solution for item in items)
    assert all('<<' not in (trap.reponse or '') for item in items for part in item.parts for trap in part.pieges)
    single = curriculum.item('MATH-101.C1.E02')
    assert single.jeu is None and single.question_id == 'MATH-101.C1.E02'


def test_fixture_exam_variant_items() -> None:
    curriculum = content.load_curriculum(FIXTURE, strict=True)
    items = curriculum.items_of_question('MATH-101.X.Q01/a')
    assert [item.id for item in items] == ['MATH-101.X.Q01/a1', 'MATH-101.X.Q01/a2']
    assert {item.slot_id for item in items} == {'MATH-101.X.Q01'}
    assert curriculum.item('MATH-101.X.Q01/b').jeu is None


def test_loader_reports_e038_with_file_and_line(tmp_path: Path) -> None:
    import shutil

    root = tmp_path / 'content'
    shutil.copytree(FIXTURE, root)
    path = root / 'modules' / 'MATH-101' / 'C1' / 'exercices.toml'
    text = path.read_text(encoding='utf-8')
    assert "valeurs = { p = '2'" in text
    path.write_text(text.replace("valeurs = { p = '2'", "valeurs = { p = '2,5'", 1), encoding='utf-8')
    with pytest.raises(ContentError) as caught:
        content.load_curriculum(root, strict=True)
    assert caught.value.code == 'E038'
    assert caught.value.path == 'modules/MATH-101/C1/exercices.toml'
    assert caught.value.line > 0
    curriculum = content.load_curriculum(root, strict=False)
    assert curriculum.module('MATH-101').statut == 'fiche'
    assert any(error.startswith('modules/MATH-101/C1/exercices.toml:') and '[E038]' in error
               for error in curriculum.load_errors)
    assert not curriculum.assessable('MATH-101')


def test_a_value_inside_code_is_written_as_in_a_program() -> None:
    question = simple('Que rend `prix(<<a>>)` ? Et $<<a>> + 1$ ?', jeux=[{'valeurs': {'a': '1200.5', 'r': '3'}}])
    assert expand_value_sets(question, 'MATH-101.C1.E01')[0][2]['enonce'] == 'Que rend `prix(1200.5)` ? Et $1\\,200{,}5 + 1$ ?'
