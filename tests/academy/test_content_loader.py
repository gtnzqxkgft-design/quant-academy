from __future__ import annotations

# Tests of academy.engine.content beyond the lesson grammar and value sets: the strict load of the
# fixture tree (tests/academy/fixtures/content), the Curriculum accessors on loaded content,
# load_toml (E001, E002, E005), the tolerant non-strict load (faulty module -> fiche), content_hash,
# content_mtime, public_lab_files, and the real tree academy/content/ (never raises when non-strict).

import hashlib
import os
import shutil
from pathlib import Path

import pytest

from academy import paths
from academy.engine import content, rules
from academy.engine.content import ContentError, load_curriculum, load_toml

FIXTURE = Path(__file__).resolve().parent / 'fixtures' / 'content'


@pytest.fixture(scope='module')
def curriculum():
    return load_curriculum(FIXTURE, strict=True)


@pytest.fixture
def tree(tmp_path: Path) -> Path:
    """A writable copy of the fixture tree."""
    root = tmp_path / 'content'
    shutil.copytree(FIXTURE, root)
    return root


def edit(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding='utf-8')
    assert old in text, f'{old!r} absent de {path}'
    path.write_text(text.replace(old, new, 1), encoding='utf-8')


def errors_of(root: Path) -> tuple[ContentError, ...]:
    return content.load_with_errors(root)[1]


# --- Strict load of the fixture ------------------------------------------------------------------------

def test_fixture_loads_strictly(curriculum) -> None:
    assert curriculum.load_errors == ()
    assert Path(curriculum.root) == FIXTURE
    assert list(curriculum.departments) == ['MATH', 'PRO']
    assert list(curriculum.modules) == ['MATH-101', 'MATH-102', 'PRO-101']
    assert list(curriculum.projects) == ['PRJ-M01']
    assert list(curriculum.diagnostics) == ['DIAG-MATH']
    assert set(curriculum.references) == {'openstax-college-algebra', 'strang-linear-algebra'}
    assert set(curriculum.facts) == {'spy_cagr_2015_2025_pct', 'spy_2025_nb_rendements'}
    assert 'inegalite' in curriculum.error_families
    assert [entry.id for entry in curriculum.calendar] == ['CUM-T01', 'EXA-S1', 'JAL-M18']
    assert curriculum.calendar[1].projets == ('PRJ-M01',)


def test_module_fiche_fields(curriculum) -> None:
    math = curriculum.module('MATH-101')
    assert (math.statut, math.evaluation, math.semestre, math.heures) == ('redige', 'examen', 1, 15)
    assert math.projet_id == 'PRJ-M01' and math.master_recoupe == 'aucun'
    assert [skill.id for skill in math.competences][:2] == ['MATH-101:puissances', 'MATH-101:fractions']
    fiche = curriculum.module('MATH-102')
    assert fiche.statut == 'fiche' and fiche.examen is None
    assert fiche.prerequis == ('MATH-101',)
    assert [chapter.id for chapter in fiche.chapitres] == ['MATH-102.C1', 'MATH-102.C2']
    assert all(chapter.lesson is None and chapter.duree_min == 0 for chapter in fiche.chapitres)
    pro = curriculum.module('PRO-101')
    assert pro.chapitres[0].sans_propriete.startswith('Module de langue')
    assert pro.chapitres[0].lesson is None and pro.examen is None


def test_chapter_content(curriculum) -> None:
    chapter = curriculum.chapter('MATH-101.C1')
    assert chapter.lesson is not None
    assert [section.id for section in chapter.lesson.sections] == ['MATH-101.C1.S1', 'MATH-101.C1.S2']
    assert [item.id for item in chapter.diagnostic][:1] == ['MATH-101.C1.D01']
    assert chapter.exercices[0].id == 'MATH-101.C1.E01/1'
    assert (chapter.quiz.duree_min, chapter.quiz.n_questions) == (20, 8)
    assert [lab.id for lab in chapter.labs] == ['MATH-101.C1.L01']
    assert all(item.usage == 'quiz' for item in chapter.quiz.pool)
    assert all(item.usage == 'exercice' for item in chapter.exercices)
    assert all(item.source_file == 'modules/MATH-101/C1/exercices.toml' for item in chapter.exercices)


def test_checkpoint_accessor_and_skills(curriculum) -> None:
    checkpoint = curriculum.checkpoint('MATH-101.C1.P1')
    assert checkpoint.section_id == 'MATH-101.C1.S1'
    assert checkpoint.part.competences == curriculum.chapter('MATH-101.C1').competences
    assert checkpoint.part.points == rules.CHECKPOINT_POINTS
    texte = curriculum.checkpoint('MATH-101.C1.P2')
    assert texte.part.type == 'texte' and 'capitalisation' in texte.part.acceptees
    with pytest.raises(KeyError):
        curriculum.checkpoint('MATH-101.C1.P9')


def test_item_lookup_and_points(curriculum) -> None:
    diagnostic = curriculum.item('MATH-101.C1.D01')
    assert diagnostic.usage == 'diagnostic' and diagnostic.renvoi and diagnostic.competences == ()
    assert diagnostic.parts[0].verif.kind == 'calcul'
    problem = curriculum.item('MATH-101.C1.E05')
    assert [(part.id, part.points) for part in problem.parts] == [('a', 1.0), ('b', 1.0)]
    assert problem.points == 2.0
    criteria = problem.parts[1].criteres
    assert len(criteria) == 2 and all(critere.points == 0.5 for critere in criteria)
    exam_problem = curriculum.item('MATH-101.X.P1/a')
    assert exam_problem.usage == 'examen' and exam_problem.slot_id == 'MATH-101.X.P1'
    assert exam_problem.points == 20.0
    assert [(part.id, part.points) for part in exam_problem.parts] == [('a', 6.0), ('b', 6.0), ('c', 8.0)]
    assert curriculum.item('MATH-101.X.Q02/a').calculatrice is True
    assert curriculum.item('MATH-101.X.Q01/b').calculatrice is False
    assert curriculum.item('MATH-101.X.Q02/a').parts[0].lab == 'MATH-101.X.L01'
    initial = curriculum.item('DIAG-MATH.Q02/1')
    assert initial.usage == 'diagnostic_initial' and initial.module_id is None
    assert initial.enonce == 'Calcule $12^2$.'
    with pytest.raises(KeyError):
        curriculum.item('MATH-101.C1.E01')       # a value-set question is only its expanded items


def test_exam_and_dossier_specs(curriculum) -> None:
    exam = curriculum.module('MATH-101').examen
    assert exam.duree_min == 120
    assert [slot.id for slot in exam.slots] == ['MATH-101.X.Q01', 'MATH-101.X.Q02', 'MATH-101.X.P1']
    assert [lab.id for lab in exam.labs] == ['MATH-101.X.L01']
    dossier = curriculum.module('PRO-101').dossier
    assert dossier.format_oral == 'soutenance'
    assert len(dossier.criteres) == 4 and len(dossier.questions_orales) == 5
    assert dossier.criteres[3].cle == 'documentation'


def test_project_and_blind_keys(curriculum) -> None:
    project = curriculum.projects['PRJ-M01']
    assert project.statut == 'redige'
    assert [part.id for part in project.controles] == ['a', 'b']
    assert project.controles[0].verif.kind == 'fait'
    assert project.controles[0].points == rules.PROJECT_CONTROL_POINTS
    assert [critere.cle for critere in project.criteres] == [None, 'documentation', 'reproductible']
    assert project.donnees == ('spy_2025.csv',) and project.depart == ('depart.ipynb',)
    assert set(curriculum.blind_keys) == {'MATH-101.C1.D03', 'MATH-101.C1.Q01', 'MATH-101.C1.Q03', 'DIAG-MATH.Q03'}
    assert curriculum.blind_keys['DIAG-MATH.Q03'].choix == (0, 1)
    assert curriculum.blind_keys['MATH-101.C1.Q03'].texte == 'capitalisation'


def test_curriculum_accessors(curriculum) -> None:
    assert curriculum.skill('MATH-101:puissances').critique is True
    assert curriculum.lab('MATH-101.C1.L01').donnees == ('spy_2025.csv',)
    assert curriculum.lab('MATH-101.X.L01').enonce
    assert curriculum.own_critical_skills('MATH-101') == {'MATH-101:puissances', 'MATH-101:fractions'}
    assert curriculum.critical_prerequisites('MATH-102') == {'MATH-101:puissances', 'MATH-101:fractions'}
    assert curriculum.chapters_of_skill('MATH-101:fractions') == ('MATH-101.C1',)
    assert curriculum.prerequisite_closure('MATH-102') == {'MATH-101'}
    assert curriculum.piste('MATH-101') == 'maths' and curriculum.piste('PRO-101') == 'lecture'
    assert curriculum.assessable('MATH-101')
    assert not curriculum.assessable('MATH-102') and not curriculum.assessable('PRO-101')   # fiche, brouillon
    assert [item.id for item in curriculum.items_of_question('MATH-101.C1.Q02')] == [
        'MATH-101.C1.Q02/1', 'MATH-101.C1.Q02/2', 'MATH-101.C1.Q02/3']
    with pytest.raises(KeyError):
        curriculum.module('MATH-999')


def test_facts_and_references(curriculum) -> None:
    fact = curriculum.facts['spy_2025_nb_rendements']
    assert fact.valeur == 250.0 and isinstance(fact.valeur, float)       # integer valeur accepted (C12)
    assert curriculum.references['strang-linear-algebra'].verifie_le == ''
    assert curriculum.references['openstax-college-algebra'].verifie_le


# --- load_toml -----------------------------------------------------------------------------------------

def write(tmp_path: Path, data: bytes, name: str = 'f.toml') -> Path:
    path = tmp_path / name
    path.write_bytes(data)
    return path


def test_load_toml_reads_single_quoted_strings(tmp_path: Path) -> None:
    path = write(tmp_path, "a = '''$a \\neq 0$'''\nb = 'x'\n".encode('utf-8'))
    assert load_toml(path) == {'a': '$a \\neq 0$', 'b': 'x'}


def test_load_toml_e002_escape_in_double_quotes(tmp_path: Path) -> None:
    path = write(tmp_path, b'titre = "ok"\nenonce = "$a \\neq 0$"\n')
    with pytest.raises(ContentError) as caught:
        load_toml(path)
    assert caught.value.code == 'E002'
    assert caught.value.line == 2
    assert 'apostrophes simples' in caught.value.message


@pytest.mark.parametrize(('data', 'line'), [
    # Review: '\f' loads as U+000C, so the loaded value starts with a control character and its
    # prefix is nowhere in the file; the line used to be reported as 0 (unknown).
    (b"titre = 'ok'\n\nformule = \"\\frac{1}{2}\"\n", 3),
    (b"titre = 'ok'\nchoix = ['x', \"\\u00e9t\\u00e9\"]\n", 2),
    (b"titre = 'ok'\n[[questions]]\nenonce = 'a'\nindice = \"\\\\(x\\\\)\"\n", 4),
    (b"titre = 'ok'\nenonce = '''\nligne\n'''\nsolution = \"\"\"\nvoir \\times 2 et encore\n\"\"\"\n", 6),
])
def test_load_toml_e002_line_of_a_value_starting_with_an_escape(tmp_path: Path, data: bytes, line: int) -> None:
    with pytest.raises(ContentError) as caught:
        load_toml(write(tmp_path, data))
    assert (caught.value.code, caught.value.line) == ('E002', line)


def test_load_toml_e002_control_character(tmp_path: Path) -> None:
    path = write(tmp_path, b'enonce = "a\\tb"\n')
    with pytest.raises(ContentError) as caught:
        load_toml(path)
    assert caught.value.code == 'E002' and 'U+0009' in caught.value.message


def test_load_toml_e001_syntax(tmp_path: Path) -> None:
    path = write(tmp_path, b"a = 'x'\nb = \n")
    with pytest.raises(ContentError) as caught:
        load_toml(path)
    assert caught.value.code == 'E001' and caught.value.line == 2


@pytest.mark.parametrize(('data', 'line'), [
    (b"\xef\xbb\xbfa = 'x'\n", 1),
    (b"a = 'x'\r\nb = 'y'\r\n", 1),
    (b"a = 'x'\nb = '\ty'\n", 2),
])
def test_load_toml_e005(tmp_path: Path, data: bytes, line: int) -> None:
    with pytest.raises(ContentError) as caught:
        load_toml(write(tmp_path, data))
    assert (caught.value.code, caught.value.line) == ('E005', line)


def test_load_toml_missing_file(tmp_path: Path) -> None:
    with pytest.raises(ContentError) as caught:
        load_toml(tmp_path / 'absent.toml')
    assert caught.value.code == 'E001'


# --- Tolerant (non-strict) load --------------------------------------------------------------------------

def test_broken_lesson_turns_the_module_into_a_fiche(tree: Path) -> None:
    edit(tree / 'modules/MATH-101/C1/lecon.md', ':::attention', '### Titre interdit\n\n:::attention')
    with pytest.raises(ContentError) as caught:
        load_curriculum(tree, strict=True)
    assert caught.value.path == 'modules/MATH-101/C1/lecon.md' and caught.value.code == 'E020'
    loaded = load_curriculum(tree)
    module = loaded.module('MATH-101')
    assert module.statut == 'fiche'
    assert module.examen is None
    assert all(chapter.lesson is None and chapter.exercices == () and chapter.quiz is None
               for chapter in module.chapitres)
    assert [chapter.id for chapter in module.chapitres] == ['MATH-101.C1']
    assert not loaded.assessable('MATH-101')
    assert not any(key.startswith('MATH-101.') for key in loaded.blind_keys)
    assert 'DIAG-MATH.Q03' in loaded.blind_keys
    (error,) = loaded.load_errors
    assert error.startswith(f'modules/MATH-101/C1/lecon.md:{caught.value.line}: [E020] ')
    with pytest.raises(KeyError):
        loaded.item('MATH-101.C1.E02')
    assert loaded.module('PRO-101').statut == 'brouillon'


def test_bad_module_field_uses_a_default_and_downgrades(tree: Path) -> None:
    edit(tree / 'modules/MATH-101/module.toml', "niveau = 'fondamental'", "niveau = 'expert'")
    with pytest.raises(ContentError):
        load_curriculum(tree, strict=True)
    loaded = load_curriculum(tree)
    assert loaded.module('MATH-101').statut == 'fiche'
    assert any(error.startswith('modules/MATH-101/module.toml:') for error in loaded.load_errors)


def test_unreadable_module_toml_leaves_the_module_out(tree: Path) -> None:
    edit(tree / 'modules/MATH-101/module.toml', "heures = 15", "heures = = 15")
    loaded = load_curriculum(tree)
    assert 'MATH-101' not in loaded.modules
    assert list(loaded.modules) == ['MATH-102', 'PRO-101']
    assert any(error.startswith('modules/MATH-101/module.toml:') and '[E001]' in error
               for error in loaded.load_errors)
    assert not loaded.assessable('MATH-101')


def test_crlf_file_is_e005_and_downgrades(tree: Path) -> None:
    path = tree / 'modules/MATH-101/C1/quiz.toml'
    path.write_bytes(path.read_bytes().replace(b'\n', b'\r\n'))
    loaded, errors = content.load_with_errors(tree)
    assert [error.code for error in errors] == ['E005']
    assert errors[0].path == 'modules/MATH-101/C1/quiz.toml'
    assert loaded.module('MATH-101').statut == 'fiche'


def test_broken_project_becomes_a_fiche(tree: Path) -> None:
    edit(tree / 'projets/PRJ-M01.toml', "type = 'mini_projet'", "type = 'atelier'")
    loaded = load_curriculum(tree)
    project = loaded.projects['PRJ-M01']
    assert project.statut == 'fiche' and project.controles == () and project.criteres == ()
    assert any(error.startswith('projets/PRJ-M01.toml:') for error in loaded.load_errors)


def test_broken_initial_diagnostic_is_left_out(tree: Path) -> None:
    edit(tree / 'diagnostics/DIAG-MATH.toml', 'domaine = 1', 'domaine = 9')
    loaded = load_curriculum(tree)
    assert loaded.diagnostics == {}
    assert any(error.startswith('diagnostics/DIAG-MATH.toml:') for error in loaded.load_errors)


def test_missing_registry_and_bad_registry_entry(tree: Path) -> None:
    (tree / 'references.toml').unlink()
    edit(tree / 'erreurs.toml', "id = 'signe'", "id = 'Signe!'")
    loaded = load_curriculum(tree)
    assert loaded.references == {}
    assert 'signe' not in loaded.error_families and 'calcul' in loaded.error_families
    assert any(error.startswith('references.toml:') and 'absent' in error for error in loaded.load_errors)
    assert any(error.startswith('erreurs.toml:') for error in loaded.load_errors)
    assert loaded.module('MATH-101').statut == 'redige'


def test_unknown_calendar_table_is_recorded_and_entries_kept(tree: Path) -> None:
    path = tree / 'calendrier.toml'
    path.write_text(path.read_text(encoding='utf-8') + "\n[[semestre]]\nnumero = 1\n", encoding='utf-8')
    loaded, errors = content.load_with_errors(tree)
    assert [entry.id for entry in loaded.calendar] == ['CUM-T01', 'EXA-S1', 'JAL-M18']
    (error,) = errors
    assert (error.code, error.path) == ('E003', 'calendrier.toml')
    assert '« semestre »' in error.message and error.line > 0


def test_bad_module_folder_names_and_missing_fiche(tree: Path) -> None:
    (tree / 'modules' / 'brouillons').mkdir()
    (tree / 'modules' / 'INFO-101').mkdir()
    loaded, errors = content.load_with_errors(tree)
    assert {(error.code, error.path) for error in errors} == {
        ('E010', 'modules/brouillons/'), ('E003', 'modules/INFO-101/module.toml')}
    assert list(loaded.modules) == ['MATH-101', 'MATH-102', 'PRO-101']


def test_bad_lab_data_listing_is_e040(tree: Path) -> None:
    edit(tree / 'modules/MATH-101/C1/L01/donnees.txt', 'spy_2025.csv', '../secret.csv')
    with pytest.raises(ContentError) as caught:
        load_curriculum(tree, strict=True)
    assert (caught.value.code, caught.value.path, caught.value.line) == (
        'E040', 'modules/MATH-101/C1/L01/donnees.txt', 1)


def test_missing_content_root_never_raises(tmp_path: Path) -> None:
    loaded = load_curriculum(tmp_path / 'absent')
    assert loaded.modules == {} and len(loaded.load_errors) == 1
    with pytest.raises(ContentError):
        load_curriculum(tmp_path / 'absent', strict=True)


def test_empty_content_root(tmp_content_dir: Path) -> None:
    loaded = load_curriculum(tmp_content_dir)
    assert loaded.modules == {}
    assert {error.split(':', 1)[0] for error in loaded.load_errors} == {
        'departements.toml', 'erreurs.toml', 'references.toml', 'data/faits.toml', 'calendrier.toml'}


def test_load_errors_match_structured_errors(tree: Path) -> None:
    edit(tree / 'modules/MATH-101/C1/lecon.md', ':::attention', ':::inconnu')
    loaded, errors = content.load_with_errors(tree)
    assert loaded.load_errors == tuple(str(error) for error in errors)


# --- content_hash, content_mtime, public_lab_files ------------------------------------------------------

ASSESSMENTS = ['MATH-101.C1.DIAG', 'MATH-101.C1.QUIZ', 'MATH-101.EXAM', 'MATH-101.REEVAL', 'PRO-101.DOSSIER',
               'DIAG-MATH', 'PRJ-M01', 'CUM-T01', 'RAPPEL']


@pytest.mark.parametrize('assessment_id', ASSESSMENTS)
def test_content_hash_format(curriculum, assessment_id: str) -> None:
    digest = content.content_hash(curriculum, assessment_id)
    assert len(digest) == rules.CONTENT_HASH_HEX_CHARS == 16
    assert all(char in '0123456789abcdef' for char in digest)


def test_content_hash_of_one_file_is_the_file_sha256(curriculum) -> None:
    path = FIXTURE / 'modules/MATH-101/C1/quiz.toml'
    assert content.content_hash(curriculum, 'MATH-101.C1.QUIZ') == hashlib.sha256(path.read_bytes()).hexdigest()[:16]
    project = FIXTURE / 'projets/PRJ-M01.toml'
    assert content.content_hash(curriculum, 'PRJ-M01') == hashlib.sha256(project.read_bytes()).hexdigest()[:16]


def test_content_hash_exam_includes_labs_and_reevaluation_matches(curriculum) -> None:
    exam = content.content_hash(curriculum, 'MATH-101.EXAM')
    assert content.content_hash(curriculum, 'MATH-101.REEVAL') == exam
    single = hashlib.sha256((FIXTURE / 'modules/MATH-101/examen.toml').read_bytes()).hexdigest()[:16]
    assert exam != single


@pytest.mark.parametrize('assessment_id', ['MATH-102.C1.QUIZ', 'MATH-102.EXAM', 'MATH-101.DOSSIER', 'DIAG-FIN',
                                           'PRJ-M09', 'inconnu', 'MATH-101.C1'])
def test_content_hash_unknown(curriculum, assessment_id: str) -> None:
    with pytest.raises(KeyError):
        content.content_hash(curriculum, assessment_id)


def test_content_hash_follows_the_files_under_root(tree: Path) -> None:
    loaded = load_curriculum(tree, strict=True)
    before = {assessment_id: content.content_hash(loaded, assessment_id) for assessment_id in ASSESSMENTS}
    edit(tree / 'modules/MATH-101/X/L01/tests.py', 'def test_affichage', 'def test_affichage_2')
    after = {assessment_id: content.content_hash(loaded, assessment_id) for assessment_id in ASSESSMENTS}
    changed = {assessment_id for assessment_id in ASSESSMENTS if before[assessment_id] != after[assessment_id]}
    assert changed == {'MATH-101.EXAM', 'MATH-101.REEVAL', 'CUM-T01'}
    edit(tree / 'modules/MATH-101/C1/quiz.toml', 'duree_min = 20', 'duree_min = 25')
    assert content.content_hash(loaded, 'MATH-101.C1.QUIZ') != before['MATH-101.C1.QUIZ']
    assert content.content_hash(loaded, 'RAPPEL') != before['RAPPEL']


def test_content_mtime(tree: Path, tmp_path: Path) -> None:
    assert content.content_mtime(tmp_path / 'absent') == 0.0
    first = content.content_mtime(tree)
    assert first > 0
    target = tree / 'modules/MATH-101/C1/quiz.toml'
    os.utime(target, (first + 100, first + 100))
    assert content.content_mtime(tree) == pytest.approx(first + 100)


def test_content_mtime_default_root() -> None:
    # The real tree may be edited while the suite runs: only the order of the two readings is stable.
    first = content.content_mtime()
    assert content.content_mtime(paths.CONTENT_DIR) >= first
    assert first > 0 if Path(paths.CONTENT_DIR).is_dir() else first == 0.0


def test_public_lab_files(curriculum) -> None:
    lab = curriculum.lab('MATH-101.C1.L01')
    files = content.public_lab_files(lab)
    assert set(files) == {'enonce.md', 'depart.py'}
    assert files['depart.py'] == (FIXTURE / 'modules/MATH-101/C1/L01/depart.py').read_text(encoding='utf-8')
    assert files['enonce.md'] == lab.enonce
    assert 'corrige' not in ''.join(files) and 'tests' not in ''.join(files)


def test_public_lab_files_missing_depart(tree: Path) -> None:
    (tree / 'modules/MATH-101/C1/L01/depart.py').unlink()
    lab = load_curriculum(tree, strict=True).lab('MATH-101.C1.L01')
    assert content.public_lab_files(lab)['depart.py'] == ''


# --- The real tree ---------------------------------------------------------------------------------------

def test_real_tree_non_strict_never_raises() -> None:
    loaded, errors = content.load_with_errors()
    assert Path(loaded.root) == Path(paths.CONTENT_DIR)
    assert loaded.load_errors == tuple(str(error) for error in errors)
    for error in errors:
        assert not os.path.isabs(error.path), error
        assert '\\' not in error.path
    for module_id, module in loaded.modules.items():
        faulty = any(f'modules/{module_id}/' in error for error in loaded.load_errors)
        if faulty:
            assert module.statut == 'fiche' and not loaded.assessable(module_id)
        if module.statut == 'fiche':
            assert all(chapter.lesson is None and chapter.exercices == () for chapter in module.chapitres)
        assert loaded.assessable(module_id) == (module.statut == 'redige' and not faulty)


def test_real_tree_load_curriculum_default_is_non_strict() -> None:
    loaded = load_curriculum()
    assert Path(loaded.root) == Path(paths.CONTENT_DIR)
    assert isinstance(loaded.load_errors, tuple)
    assert all(isinstance(error, str) and error for error in loaded.load_errors)
