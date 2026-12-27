from __future__ import annotations

# Answers made of several expressions (academy/engine/mathobjects.py and their graders): a vector, a matrix, the equation of
# a line, a limit, a set without some values. The browser port is compared case by case by golden_web (group CORRECTEUR).

import re
import tomllib

import pytest

from academy import paths
from academy.engine import content
from academy.engine import grading as g
from academy.engine import mathobjects as mo
from academy.engine import mathparse as mp
from academy.engine.model import Part, Trap, Verif
from test_export_web import CH, tree  # noqa: F401
from test_outils_web import _order_errors, _questions


def part(kind: str, reponse: str, **fields) -> Part:
    return Part(id='', type=kind, enonce='Énoncé.', points=1.0, niveau=1, competences=(), reponse=reponse,
                **{'variables': content._default_variables(kind, fields.get('forme')), **fields})


def verdict(question: Part, raw: str) -> tuple[str, str | None]:
    result = g.grade_part(question, raw, seed='graine')
    return result.status, result.error_tag


VECTOR, DIRECTION = part('vecteur', '(2 ; -1)'), part('vecteur', '(2 ; -1)', forme='colineaire')
MATRIX = part('matrice', '1 ; 2 | 3 ; 4')
LINE, REDUCED = part('droite', 'y = 2x - 3'), part('droite', 'y = 2x - 3', forme='reduite')
INFINITE, FINITE = part('expression', '+inf', forme='limite'), part('expression', '1/2', forme='limite')
NONE = part('expression', 'pas de limite', forme='limite')
WITHOUT = part('ensemble', 'R \\ {2}')


@pytest.mark.parametrize('question, answers', [
    (VECTOR, ('(2 ; -1)', '2;-1', '(2, -1)', '2,-1', '[2 ; -1]', 'u = (2 ; -1)', 'AB=(2;-1)', '(4/2 ; -1,0)', '(2 ; −1)')),
    (DIRECTION, ('(2 ; -1)', '(-4 ; 2)', '(1 ; -1/2)', '(sqrt(2) ; -sqrt(2)/2)')),
    (MATRIX, ('1 ; 2 | 3 ; 4', '(1 ; 2 | 3 ; 4)', '[[1, 2], [3, 4]]', '[[1,2],[3,4]]', '1 ; 2\n3 ; 4', 'A = 1;2|3;4', '2/2 ; 2 | 3 ; 2^2')),
    (LINE, ('y = 2x - 3', '2x - y = 3', '4x - 2y - 6 = 0', 'd : y = 2(x - 1) - 1', 'y + 1 = 2(x - 1)', '2x - 3 = y')),
    (REDUCED, ('y = 2x - 3', 'y = -3 + 2x', '2x - 3 = y')),
    (INFINITE, ('+inf', 'inf', '+∞', '∞', '+oo', 'plus l\'infini', 'Plus l’infini')),
    (FINITE, ('1/2', '0,5', '2/4')),
    (NONE, ('pas de limite', 'aucune', 'n\'existe pas', 'N’existe pas')),
    (WITHOUT, ('R \\ {2}', 'R privé de 2', 'ℝ∖{2}', ']-inf ; 2[ U ]2 ; +inf[')),
    (part('ensemble', 'R*'), ('R*', 'ℝ*', 'R \\ {0}', 'R*- U R*+')),
    (part('ensemble', '[0 ; +inf['), ('R+', '[0 ; +inf[')),
], ids=lambda value: value.type if isinstance(value, Part) else '')
def test_right_answers(question, answers):
    assert [verdict(question, answer) for answer in answers] == [('correct', None)] * len(answers)
    assert g.check_key(question) == []


@pytest.mark.parametrize('question, raw, tag', [
    (VECTOR, '(-1 ; 2)', None),
    (VECTOR, '(2 ; -1 ; 0)', g.TAG_VECTOR_SIZE),
    (DIRECTION, '(1 ; 2)', None),
    (DIRECTION, '(0 ; 0)', g.TAG_ZERO_VECTOR),
    (part('vecteur', '(1/3 ; racine(2))'), '(1/3 ; 1,41)', g.TAG_EXACT),
    (part('vecteur', '(racine(2) ; 2)', tolerance='0,001'), '(1,41 ; 2)', g.TAG_ROUNDING),
    (MATRIX, '1 ; 3 | 2 ; 4', None),
    (MATRIX, '1 ; 2 ; 3 | 4 ; 5 ; 6', g.TAG_MATRIX_SIZE),
    (LINE, 'y = 2x + 3', None),
    (LINE, 'y = x^2', g.TAG_NOT_A_LINE),
    (LINE, '3 = 3', g.TAG_NOT_A_LINE),
    (REDUCED, '2x - y = 3', g.TAG_LINE_FORM),
    (REDUCED, 'y = 2(x - 1) - 1', g.TAG_LINE_FORM),
    (INFINITE, '-inf', None),
    (INFINITE, '3', None),
    (NONE, '+inf', None),
    (part('expression', 'ln(2)', forme='limite'), '0,69', g.TAG_EXACT),
    (part('expression', 'ln(2)', forme='limite'), 'log(2)', g.TAG_LOG),
    (WITHOUT, 'R', None),
])
def test_wrong_answers(question, raw, tag):
    assert verdict(question, raw) == ('incorrect', tag)
    feedback = g.grade_part(question, raw, seed='graine').feedback
    assert (feedback is None) == (tag is None)
    assert feedback is None or question.reponse not in feedback


@pytest.mark.parametrize('question, raw, words', [
    (VECTOR, '2', 'point-virgule'),
    (VECTOR, '(2 -1)', 'point-virgule'),
    (VECTOR, '{2 ; -1}', 'accolades'),
    (VECTOR, '(2 ; )', 'manque une coordonnée'),
    (VECTOR, '(1,5,2)', 'point-virgule'),                     # where does a number end?
    (VECTOR, '(2 ; -1', 'Parenthèse fermante'),
    (VECTOR, ' ; '.join('1234567'), 'au plus'),
    (MATRIX, '1 2 | 3 4', 'ligne par ligne'),
    (MATRIX, '1 ; 2 ; 3 ; 4', 'ligne par ligne'),
    (MATRIX, '1 ; 2 | 3', 'même nombre'),
    (MATRIX, '1 ; | 3 ; 4', 'ligne 1, colonne 2'),
    (MATRIX, '1;2|3;4|5;6|7;8', 'au plus'),
    (LINE, '2x - 3', 'signe ='),
    (LINE, 'y > 2x', 'inégalité'),
    (LINE, 'y = 2z', 'variable'),
    (INFINITE, '±∞', 'Caractère'),
    (WITHOUT, 'R \\', 'accolades'),
    (WITHOUT, 'R \\ {1} \\ {2}', 'une seule fois'),
])
def test_unreadable_answers_say_how_to_write(question, raw, words):
    result = g.grade_part(question, raw, seed='graine')
    assert result.status == 'invalide' and words in (result.feedback or ''), result


@pytest.mark.parametrize('question, text', [
    (VECTOR, '$\\left(2 ; -1\\right)$'),
    (DIRECTION, '$\\left(2 ; -1\\right)$ (ou tout autre vecteur non nul de même direction)'),
    (part('vecteur', '(0,33 ; 0,67)', tolerance='0,01'), '$\\left(0{,}33 ; 0{,}67\\right)$ (chaque nombre à $0{,}01$ près)'),
    (MATRIX, '$\\begin{pmatrix} 1 & 2 \\\\ 3 & 4 \\end{pmatrix}$'),
    (REDUCED, '$y = 2 x - 3$ (équation réduite)'),
    (INFINITE, '$+\\infty$'),
    (NONE, '$\\text{pas de limite}$'),
])
def test_key_text(question, text):
    assert g.key_text(question) == text
    assert g.preview(question, question.reponse).latex in text


@pytest.mark.parametrize('question, words', [
    (part('vecteur', '1,5'), '« ; »'),
    (part('matrice', '1,5 | 2,5'), '« ; »'),
    (part('vecteur', '(0 ; 0)', forme='colineaire'), 'direction'),
    (part('vecteur', '(1 ; 2)', forme='colineaire', tolerance='0,1'), 'tolerance'),
    (part('vecteur', '(a ; 2)', variables=('a',), tolerance='0,1'), 'sans lettre'),
    (part('droite', 'y = x^2'), 'droite'),
    (part('droite', '2x - y = 3', forme='reduite'), 'y = mx + p'),
    (part('expression', '+inf', forme='limite', tolerance='0,1'), 'infinie'),
    (part('matrice', '1 ; 2 | 3'), 'même nombre'),
])
def test_a_key_that_cannot_work_is_refused(question, words):
    problems = g.check_key(question)
    assert len(problems) == 1 and words in problems[0], problems


def test_traps_and_verif():
    trapped = part('vecteur', '(2 ; -1)', pieges=(Trap('(-1 ; 2)', 'notion:ordre', 'Laquelle vient en premier ?'),))
    assert g.check_traps(trapped) == []
    assert verdict(trapped, '-1 ; 2') == ('incorrect', 'notion:ordre')
    assert g.check_traps(part('droite', 'y = 2x', pieges=(Trap('2x - y = 0', 'notion:essai', None),))) == ['piège « 2x - y = 0 » noté correct']
    for question, calcul, wrong in ((VECTOR, '(3 - 1 ; 2 - 3)', '(1 ; 2)'), (MATRIX, '2 - 1 ; 2 | 3*1 ; 2*2', '1 ; 2 | 3 ; 5'),
                                    (LINE, 'y - 1 = 2(x - 2)', 'y = 2x'), (FINITE, '3/6', '1/3'),
                                    (WITHOUT, ']-inf ; 2[ U ]2 ; +inf[', ']-inf ; 2]')):
        for value, ok in ((calcul, True), (wrong, False)):
            checked = part(question.type, question.reponse, forme=question.forme, verif=Verif('calcul', value))
            assert g.check_verif(checked).ok is ok, (question.reponse, value)
    assert not g.check_verif(VECTOR).ok                        # these keys need a verif, like every maths key


def test_equation_of_a_plane_and_other_letters():
    plane = part('droite', 'x + 2y - z = 4', variables=('x', 'y', 'z'))
    assert verdict(plane, 'z = x + 2y - 4') == ('correct', None)
    assert verdict(plane, 'x + 2y + z = 4') == ('incorrect', None)
    assert verdict(part('droite', 's = 3t + 1', variables=('t', 's')), 's - 1 = 3t') == ('correct', None)


def test_line_coefficients():
    assert mo.parse_line('2x - y = 3').coefficients == (2, -1, -3)
    assert mo.parse_line('y = x*y').coefficients is None
    assert mo.lines_equal(mo.parse_line('y = x/e'), mo.parse_line('e*y = x'))


def test_set_without_values():
    text = lambda raw: mp.set_to_latex(mp.parse_set(raw))
    assert text('[0 ; 5] \\ ]1 ; 2]') == '\\left[0 ; 1\\right] \\cup \\left]2 ; 5\\right]'
    assert text('{1 ; 2 ; 3} \\ {2}') == '\\{1 ; 3\\}'
    assert text('R \\ vide') == '\\mathbb{R}'
    assert text('R- U {3}') == '\\left]-\\infty ; 0\\right] \\cup \\{3\\}'


def test_every_student_input_gets_a_verdict():
    for question in (VECTOR, DIRECTION, MATRIX, LINE, REDUCED, INFINITE, FINITE, NONE, WITHOUT):
        for raw in ('', '?', ';', '|', '()', '[[', ']]', '=', ':', '\\', '1' * 201, '(' * 60, '1;' * 60, 'é', '\n', '9^9^9 ; 1', '1/0 ; 1', '[[1,2],3]'):
            assert g.grade_part(question, raw, seed='graine').status in ('invalide', 'incorrect', 'vide'), (question.type, raw)


def test_fields_of_the_new_types():
    assert content._default_variables('droite') == ('x', 'y') and content._default_variables('vecteur') == ()
    assert content._default_variables('expression', 'limite') == () and content._default_variables('expression') == ('x',)
    for kind in g.OBJECT_TYPES:
        assert kind in content.ANSWER_FIELDS and kind in content.CHECKPOINT_TYPES and g.verif_required(part(kind, 'x'))
    assert set(g.TOLERANCE_TYPES) == {kind for kind, fields in content.ANSWER_FIELDS.items() if 'tolerance' in fields}


# --- What the documentation gives to copy -----------------------------------------------------------------------

DOCS = paths.ROOT / 'docs' / 'quant_academy'


def _documented() -> list[tuple[dict, list[str], list[str], list[str]]]:
    """The rows of the table of V2.md §4: the fields of the key, then the answers right, wrong and unreadable."""
    rows = []
    for line in (DOCS / 'V2.md').read_text(encoding='utf-8').split('\n'):
        cells = [cell.strip().replace('\\|', '|') for cell in re.split(r'(?<!\\)\|', line)[1:-1]]
        if len(cells) == 5 and cells[1].startswith("`type = '"):
            examples = [re.findall(r'`([^`]+)`', cell) for cell in cells[1:]]
            rows.append((tomllib.loads('\n'.join(examples[0])), *examples[1:]))
    return rows


def test_every_example_of_the_documentation_gets_its_verdict() -> None:
    rows = _documented()
    assert len(rows) == 14
    assert {(fields['type'], fields.get('forme')) for fields, *_ in rows} >= {
        ('vecteur', None), ('vecteur', 'colineaire'), ('matrice', None), ('droite', None), ('droite', 'reduite'), ('ensemble', None),
        ('expression', None), ('expression', 'limite'), ('expression', 'factorisee')}
    for fields, right, wrong, unreadable in rows:
        question = part(fields.pop('type'), **{name: tuple(value) if isinstance(value, list) else value for name, value in fields.items()})
        assert g.check_key(question) == []
        for status, answers in (('correct', right), ('incorrect', wrong), ('invalide', unreadable)):
            assert answers and [(answer, verdict(question, answer)[0]) for answer in answers] == [(answer, status) for answer in answers]


def test_the_questions_of_the_authoring_guide_are_valid(tree, tmp_path) -> None:  # noqa: F811
    """AUTHORING.md §6.10: one complete question for each new form, read and checked by the linter."""
    text = (DOCS / 'AUTHORING.md').read_text(encoding='utf-8')
    block = next(found for found in re.findall(r'^```toml\n(.*?)^```$', text, flags=re.M | re.S) if "type = 'matrice'" in found)
    records = tomllib.loads(block)['question']
    assert [(record['type'], record.get('forme')) for record in records] == [
        ('vecteur', None), ('matrice', None), ('droite', 'reduite'), ('expression', 'limite'), ('ensemble', None)]
    for k, one in enumerate(block.split('[[question]]')[1:]):
        toml = re.sub(r"^id = '.*'$", f"id = '{CH}.K07'", '\n[[question]]' + one, flags=re.M)
        toml = re.sub(r"^competences = .*$", "competences = ['MATH-101:fractions']", toml, flags=re.M)
        assert _order_errors(tree, tmp_path / str(k), toml) == [], one


def test_no_example_shown_by_the_app_is_the_answer_of_a_question() -> None:
    """The examples under an empty field (MathInput.tsx) and in the messages (mathobjects.py), like test_outils_web.py."""
    texts = [(paths.ROOT / 'app' / 'src' / 'ui' / 'MathInput.tsx').read_text(encoding='utf-8'),
             '\n'.join(getattr(mo, name) for name in dir(mo) if name.endswith('_MESSAGE'))]
    shown = {'vecteur': r'\(-?\d+ ; -?\d+\)', 'matrice': r'-?\d+ ; -?\d+ \| -?\d+ ; -?\d+', 'droite': r'y = -?\d+x [+-] \d+'}
    examples = {kind: {found for text in texts for found in re.findall(rf'(?:exemple|comme|:) ({pattern})', text)} for kind, pattern in shown.items()}
    assert examples == {'vecteur': {'(7 ; -9)'}, 'matrice': {'7 ; -9 | 8 ; 6'}, 'droite': {'y = 7x - 9'}}
    given = [item.id for _, item in _questions() for one in item.parts for example in examples.get(one.type, ())
             if g.grade_part(one, example, seed=item.id).status == 'correct']
    assert given == []
