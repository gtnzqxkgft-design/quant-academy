from __future__ import annotations

# Day-1 freeze of engine/model.py (SPEC §2.3) and engine/rules.py (§6.1): field names, order and
# defaults of every dataclass, the §6.1 numbers, the §2.1 id regexes, normalize_raw and the
# Curriculum accessors.

import dataclasses
from dataclasses import MISSING
from pathlib import Path

import pytest

from academy import paths
from academy.engine import model, rules
from academy.engine.model import (
    AUTO_TYPES, BlindKey, Block, CalendarEntry, Chapter, Checkpoint, Choice, Citation, Critere, Curriculum,
    Department, DossierSpec, ExamSlot, ExamSpec, Fact, InitialDiagnostic, Item, Lab, Lesson, Module, Part,
    Programme, ProgramRule, ProgramTest, ProgramTrap, Project, QuizSpec, Reference, Section, Skill, Trap, Verif, normalize_raw,
)

R = MISSING   # required field

SPEC_FIELDS: dict[type, list[tuple[str, object]]] = {
    Choice: [('texte', R), ('correct', False), ('erreur', None), ('retour', None)],
    Trap: [('reponse', R), ('erreur', R), ('retour', None), ('tolerance', None)],
    Verif: [('kind', R), ('value', R), ('inconnue', 'x')],
    Critere: [('texte', R), ('points', 1.0), ('cle', None)],
    Part: [('id', R), ('type', R), ('enonce', R), ('points', R), ('niveau', R), ('competences', R),
           ('reponse', None), ('tolerance', '0'), ('unite', None), ('forme', None), ('variables', ('x',)),
           ('acceptees', ()), ('strict', False), ('choix', ()), ('pieges', ()), ('criteres', ()),
           ('lab', None), ('verif', None), ('solution', ''), ('programme', None), ('affiche', None)],
    ProgramTest: [('attendu', R), ('message', R), ('appel', None), ('sortie', False), ('tolerance', '0'), ('avec', None),
                  ('cache', False)],
    ProgramRule: [('mot', R), ('message', R)],
    ProgramTrap: [('erreur', R), ('retour', R), ('programme', R)],
    Programme: [('depart', R), ('corrige', R), ('tests', ()), ('limite_s', 5), ('fichiers', ()), ('interdit', ()),
                ('pieges', ())],
    Item: [('id', R), ('question_id', R), ('jeu', R), ('slot_id', R), ('module_id', R), ('chapter_id', R),
           ('usage', R), ('type', R), ('niveau', R), ('competences', R), ('points', R), ('enonce', R),
           ('parts', R), ('calculatrice', None), ('renvoi', None), ('indices', ()), ('solution', ''),
           ('source_file', '')],
    Skill: [('id', R), ('titre', R), ('critique', R), ('module_id', R)],
    Block: [('type', R), ('attrs', R), ('body', R), ('line', R)],
    Section: [('id', R), ('titre', R), ('blocks', R)],
    Checkpoint: [('id', R), ('chapter_id', R), ('section_id', R), ('part', R)],
    Citation: [('ref_id', R), ('couvre', R)],
    Lesson: [('chapter_id', R), ('sections', R), ('checkpoints', R), ('citations', R)],
    Lab: [('id', R), ('directory', R), ('enonce', R), ('donnees', R)],
    QuizSpec: [('duree_min', R), ('n_questions', R), ('pool', R)],
    Chapter: [('id', R), ('module_id', R), ('titre', R), ('duree_min', R), ('objectifs', R), ('competences', R),
              ('lesson', R), ('diagnostic', R), ('exercices', R), ('quiz', R), ('labs', R),
              ('sans_propriete', None), ('sans_python', None)],          # the last two: §3.2 fields
    ExamSlot: [('id', R), ('type', R), ('niveau', R), ('points', R), ('competences', R), ('calculatrice', R),
               ('items', R)],
    ExamSpec: [('module_id', R), ('duree_min', R), ('slots', R), ('labs', R)],
    DossierSpec: [('module_id', R), ('consignes', R), ('livrables', R), ('criteres', R), ('format_oral', R),
                  ('questions_orales', R)],
    Module: [(name, R) for name in (
        'id', 'titre', 'departement', 'matiere', 'niveau', 'semestre', 'mois_debut', 'mois_fin', 'heures',
        'statut', 'evaluation', 'optionnel', 'prerequis', 'prerequis_critiques', 'objectifs', 'theorie',
        'demonstrations', 'projet_titre', 'projet_id', 'references', 'master_recoupe', 'master_note',
        'competences', 'chapitres', 'examen', 'dossier')] + [('relu', True)],
    Department: [(name, R) for name in ('id', 'numero', 'titre', 'objectif', 'piste', 'separe', 'matieres')],
    Reference: [(name, R) for name in ('id', 'type', 'titre', 'institution', 'auteurs', 'url', 'verifie_le', 'note')],
    Fact: [(name, R) for name in ('id', 'valeur', 'tolerance', 'affichage', 'fichiers', 'description')],
    Project: [(name, R) for name in (
        'id', 'titre', 'type', 'mois_debut', 'mois_fin', 'heures', 'modules', 'description', 'livrables',
        'donnees', 'depart', 'controles', 'criteres', 'questions_orales', 'statut')] + [('piste', 'quant')],
    InitialDiagnostic: [(name, R) for name in ('id', 'titre', 'domaine', 'duree_min', 'modules', 'items')],
    CalendarEntry: [(name, R) for name in ('id', 'kind', 'mois', 'titre', 'description', 'projets')],
    BlindKey: [(name, R) for name in ('question_id', 'choix', 'texte')] + [('partie', '')],
    Curriculum: [(name, R) for name in (
        'root', 'departments', 'modules', 'projects', 'diagnostics', 'references', 'facts', 'error_families',
        'calendar', 'blind_keys', 'load_errors')],
}


@pytest.mark.parametrize('cls', list(SPEC_FIELDS), ids=lambda cls: cls.__name__)
def test_dataclass_fields_match_the_spec(cls):
    fields = dataclasses.fields(cls)
    assert [(field.name, field.default) for field in fields] == SPEC_FIELDS[cls]
    assert all(field.default_factory is MISSING for field in fields)
    assert cls.__dataclass_params__.frozen


def test_instances_are_frozen():
    choice = Choice('$a^6$', correct=True)
    with pytest.raises(dataclasses.FrozenInstanceError):
        choice.correct = False      # type: ignore[misc]


def test_type_lists():
    assert AUTO_TYPES == ('qcm', 'qcm_multi', 'nombre', 'fraction', 'expression', 'ensemble', 'vecteur', 'matrice', 'droite', 'texte', 'ordre', 'code')
    assert set(model.QUESTION_TYPES) - set(AUTO_TYPES) == {'ouverte', 'probleme'}
    assert 'probleme' not in model.PART_TYPES and 'ouverte' in model.PART_TYPES
    assert model.USAGES == ('diagnostic', 'exercice', 'quiz', 'examen', 'diagnostic_initial')
    assert model.DEPARTMENTS == ('MATH', 'PROB', 'INFO', 'FIN', 'QUANT', 'PORT', 'HF', 'PRO', 'PHYS', 'REC', 'IA', 'LOG', 'CULT')


@pytest.mark.parametrize('value,expected', [
    (None, None), ('', ''), ('9/4', '9/4'), ([], ()), ([0], (0,)), ([2, 0], (2, 0)), ((1, 3), (1, 3)),
])
def test_normalize_raw_accepts_json_values(value, expected):
    assert normalize_raw(value) == expected


@pytest.mark.parametrize('value', [3, 1.5, True, [True], [1.0], ['1'], [-1], {'a': 1}, {1, 2}])
def test_normalize_raw_refuses_other_values(value):
    with pytest.raises(ValueError):
        normalize_raw(value)


def test_rules_numbers_of_section_6_1():
    expected = {
        'RULES_VERSION': 2, 'MODULE_PASS_PCT': 85.0, 'PREREQ_PASS_PCT': 80.0, 'PREREQ_MIN_PARTS': 5,
        'CRITICAL_SKILL_FLOOR_PCT': 75.0, 'CRITICAL_SKILL_MIN_PARTS': 4, 'SKILL_VALID_PCT': 75.0,
        'SKILL_MIN_PARTS': 2, 'EXAM_QUESTIONS': 10, 'EXAM_PROBLEMS': 3, 'EXAM_QUESTION_POINTS': 4,
        'EXAM_PROBLEM_POINTS': 20, 'EXAM_QUESTION_LEVELS': {1: 3, 2: 4, 3: 3}, 'EXAM_PROBLEM_LEVELS': {3: 2, 4: 1},
        'EXAM_MIN_VARIANTS': 3, 'EXAM_MIN_ITEMS_PER_SLOT': 6, 'EXAM_MAX_OPEN_POINTS': 20,
        'EXAM_MAX_QCM_POINTS': 20, 'EXAM_COOLDOWN_H': (48, 168), 'REMEDIATION_ITEMS_PER_SKILL': 3,
        'QUIZ_QUESTIONS': 8, 'QUIZ_PASS_PCT': 80.0, 'QUIZ_MAX_QCM': 3, 'QUIZ_MIN_LEVEL2': 3,
        'QUIZ_POOL_MIN_QUESTIONS': 12, 'QUIZ_POOL_MIN_ITEMS': 20, 'QUIZ_POOL_MIN_NON_QCM': 6,
        'QUIZ_POOL_MIN_LEVEL2_QUESTIONS': 5, 'QUIZ_COOLDOWN_H': (24, 72), 'EXERCISES_PER_MODULE': 30,
        'EXERCISE_LEVEL_MIN': {1: 6, 2: 10, 3: 8, 4: 4}, 'EXERCISES_PER_CHAPTER_MIN': 4,
        'LEVEL4_PER_CHAPTER_MIN': 1, 'EXERCISE_ITEMS_PER_SKILL_MIN': 6, 'READY_EXERCISE_SHARE': 0.60,
        'EXERCISE_MAX_TRIES_UNAIDED': 3, 'SOLUTION_MIN_WRONG': 2, 'ABANDON_MIN_TRIES': 1, 'ABANDON_MIN_S': 300,
        'EXERCISE_RETRY_AFTER_FAIL_H': 72, 'REEVAL_OFFSETS_DAYS': (21, 63), 'REEVAL_QUESTIONS': 6,
        'REEVAL_DURATION_MIN': 20, 'REEVAL_RETRY_H': 72, 'REEVAL_PASS_PCT': 80.0,
        'REEVAL_FAILS_TO_CONSOLIDATE': 2, 'REEVAL_FAILS_TO_SUSPEND': 3, 'CUMULATIVE_PERIOD_DAYS': 91,
        'CUMULATIVE_QUESTIONS': 20, 'CUMULATIVE_PROBLEMS': 2, 'CUMULATIVE_DURATION_MIN': 90,
        'CUMULATIVE_RECENT_QUESTIONS': 12, 'CUMULATIVE_QUESTION_POINTS': 3, 'CUMULATIVE_RETRY_H': 168,
        'CUMULATIVE_PASS_PCT': 80.0, 'CUMULATIVE_MODULE_FLOOR_PCT': 60.0, 'OVERDUE_BLOCK_DAYS': 14,
        'SPECIAL_EXAM_GRACE_DAYS': 30, 'PROJECT_RUBRIC_PASS_PCT': 80.0, 'DOSSIER_PASS_PCT': 80.0,
        'DEFENSE_PASS_PCT': 80.0, 'DEFENSE_MIN_QUESTIONS': 3, 'CHAPTER_DIAGNOSTIC_DURATION_MIN': 10,
        'RAPPEL_QUESTIONS': 5, 'RAPPEL_DURATION_MIN': 10, 'RAPPEL_MIN_AGE_DAYS': 7, 'DEADLINE_GRACE_S': 120,
        'COUNTDOWN_REFRESH_S': 30, 'SYNC_INTERVAL_S': 600, 'REMOTE_BREAKER_S': 600, 'SYNC_OVERLAP_ROWS': 600,
        'TIME_GAP_CAP_S': 600, 'TIME_FLUSH_S': 300,
        'WEEKLY_HOURS': {'maths': 6.5, 'physique': 7.5, 'python': 3.5, 'finance': 3.75, 'quant': 2.0, 'lecture': 1.75},
        'MONTHLY_HOURS_BUDGET': 25 * 46 / 12, 'RECURRING_ERROR_MIN': 3, 'RECURRING_ERROR_WINDOW_DAYS': 30,
        'MAX_ANSWER_CHARS': 200, 'MAX_EVENT_BYTES': 65536, 'EVAL_BIT_BUDGET': 4096, 'EQUIV_POINTS': 12,
        'EQUIV_MIN_VALID': 6, 'EQUIV_MAX_DRAWS': 60,
    }
    for name, value in expected.items():
        assert getattr(rules, name) == value, name
        assert type(getattr(rules, name)) is type(value), name


def test_rules_internal_consistency():
    assert rules.SYNC_OVERLAP_ROWS >= rules.PUSH_CHUNK_ROWS     # STORE-09: one push statement fits in the overlap
    assert sum(rules.EXAM_QUESTION_LEVELS.values()) == rules.EXAM_QUESTIONS
    assert sum(rules.EXAM_PROBLEM_LEVELS.values()) == rules.EXAM_PROBLEMS
    assert rules.EXAM_QUESTIONS * rules.EXAM_QUESTION_POINTS + rules.EXAM_PROBLEMS * rules.EXAM_PROBLEM_POINTS == 100
    assert sum(rules.EXERCISE_LEVEL_MIN.values()) <= rules.EXERCISES_PER_MODULE
    assert sum(rules.WEEKLY_HOURS.values()) == rules.REFERENCE_WEEKLY_HOURS == 25
    assert set(rules.WEEKLY_HOURS) == set(rules.TRACKS)
    assert sum(rules.V1_WEEKLY_HOURS.values()) == rules.V1_WEEK_MODES[0] == 12
    assert set(rules.V1_WEEKLY_HOURS) == set(rules.TRACKS) and rules.V1_WEEKLY_HOURS['physique'] == 0.0
    assert rules.V1_WEEK_MODES[1] == rules.V1_WEEK_MODES[0] - 2 * rules.WEEK_MODE_10_CUT_H
    assert set(rules.DEPARTMENT_TRACKS) == set(model.DEPARTMENTS)
    assert set(rules.DEPARTMENT_TRACKS.values()) <= set(rules.TRACKS)
    assert rules.REEVAL_MAX_CONFIRMATIONS == len(rules.REEVAL_OFFSETS_DAYS)
    assert len(rules.INITIAL_DIAGNOSTICS) == 5
    assert all(model.is_id('initial_diagnostic', diag) for diag in rules.INITIAL_DIAGNOSTICS)
    assert sorted(rules.PHASES) == [1, 2, 3, 4, 5, 6] and all(rules.PHASES.values())
    assert rules.DEPARTMENT_TRACKS['PHYS'] == 'physique' and rules.PROJECT_TRACK in rules.TRACKS
    assert rules.CUMULATIVE_COUNT == rules.CURRICULUM_MONTHS // 3


def test_rhythm_and_monthly_budget():
    # research report 04 §10.2: weekly hours × 46 effective weeks / 12 months
    assert rules.WEEK_MODES == (15, 20, 25, 30)
    assert (rules.WEEKLY_HOURS_MIN, rules.WEEKLY_HOURS_MAX) == (10, 30)
    assert all(rules.WEEKLY_HOURS_MIN <= mode <= rules.WEEKLY_HOURS_MAX for mode in rules.WEEK_MODES)
    assert rules.REFERENCE_WEEKLY_HOURS in rules.WEEK_MODES
    assert rules.monthly_hours_budget(15) == 57.5
    assert rules.monthly_hours_budget(30) == 115.0
    assert rules.monthly_hours_budget(rules.REFERENCE_WEEKLY_HOURS) == rules.MONTHLY_HOURS_BUDGET
    assert round(rules.MONTHLY_HOURS_BUDGET, 2) == 95.83
    assert rules.monthly_hours_budget(10) == 10 * 46 / 12
    for bad in (9.5, 0, 31, -25):
        with pytest.raises(ValueError):
            rules.monthly_hours_budget(bad)


def test_phase_of():
    assert [rules.phase_of(m) for m in ('MATH-101', 'PHYS-205', 'QUANT-408', 'HF-601')] == [1, 2, 4, 6]


def test_paths():
    assert paths.ACADEMY_DIR == Path(model.__file__).resolve().parent.parent
    assert paths.ROOT == paths.ACADEMY_DIR.parent
    assert paths.CONTENT_DIR == paths.ACADEMY_DIR / 'content'
    assert paths.CONTENT_DATA_DIR == paths.CONTENT_DIR / 'data'
    assert paths.DATA_DIR == paths.ACADEMY_DIR / 'data'
    assert paths.WORK_DIR == paths.ROOT / 'travail'
    assert paths.PROMPT_PATH.is_file()
    assert paths.SQL_PATH == paths.ACADEMY_DIR / 'store' / 'schema.sql'
    assert paths.STYLE_PATH == paths.ROOT / 'assets' / 'style.css'


def test_package_version():
    import academy
    assert academy.__version__ == '0.2.0'


# --- §2.1 identifiers ------------------------------------------------------------------------------------------

@pytest.mark.parametrize('kind,good,bad', [
    ('department', ['MATH', 'REC', 'PHYS'], ['math', 'ECO', 'MATH ', 'PHY']),
    ('matiere', ['MATH.algebre', 'HF.juridique_operationnel'], ['MATH.Algebre', 'MATH.', 'XX.algebre']),
    ('module', ['MATH-101', 'QUANT-408', 'REC-601', 'PHYS-101', 'PHYS-502'],
     ['MATH-001', 'MATH-701', 'MATH-1010', 'MATH-101\n', 'PHYS-701']),
    ('chapter', ['MATH-101.C2'], ['MATH-101.C0', 'MATH-101.C10']),
    ('section', ['MATH-101.C2.S1', 'MATH-101.C2.S12'], ['MATH-101.C2.S0', 'MATH-101.C2.S100']),
    ('block', ['MATH-101.C2.prop-produit'], ['MATH-101.C2.Prop', 'MATH-101.C2.1a']),
    ('checkpoint', ['MATH-101.C2.P1'], ['MATH-101.C2.P0', 'MATH-101.X.P1']),
    ('skill', ['MATH-101:puissances', 'INFO-101:variables_types'], ['MATH-101:Puissances', 'MATH-101.puissances']),
    ('exercise_item', ['MATH-101.C2.E07', 'MATH-101.C2.E07/2'], ['MATH-101.C2.E7', 'MATH-101.C2.E07/0', 'MATH-101.C2.E07/10']),
    ('quiz_item', ['MATH-101.C2.Q03', 'MATH-101.C2.Q03/9'], ['MATH-101.C2.E03']),
    ('diagnostic_item', ['MATH-101.C2.D01'], ['MATH-101.C2.D1']),
    ('chapter_lab', ['INFO-101.C2.L01'], ['INFO-101.C2.L1']),
    ('exam_slot', ['MATH-101.X.Q01', 'MATH-101.X.Q10', 'MATH-101.X.P3'], ['MATH-101.X.Q11', 'MATH-101.X.Q00', 'MATH-101.X.P4']),
    ('exam_variant', ['MATH-101.X.Q07/a'], ['MATH-101.X.Q07/a2', 'MATH-101.X.Q07/A']),
    ('exam_item', ['MATH-101.X.Q07/a', 'MATH-101.X.Q07/a2', 'MATH-101.X.P3/c9'], ['MATH-101.X.Q07/a0', 'MATH-101.X.Q07']),
    ('exam_lab', ['INFO-101.X.L01'], ['INFO-101.C2.L01']),
    ('lab', ['INFO-101.X.L01', 'INFO-101.C2.L01'], ['INFO-101.L01']),
    ('part', ['a', 'z'], ['', 'ab', 'A']),
    ('initial_diagnostic', ['DIAG-MATH', 'DIAG-ANAFIN'], ['DIAG-INFO']),
    ('initial_diagnostic_item', ['DIAG-MATH.Q01', 'DIAG-PY.Q12/2'], ['DIAG-MATH.Q1']),
    ('item', ['MATH-101.C2.E07/2', 'MATH-101.C2.Q03', 'MATH-101.C2.D01', 'MATH-101.X.Q07/a2', 'DIAG-FIN.Q03'],
     ['MATH-101.C2.P1', 'MATH-101.X.Q07', 'MATH-101.C2']),
    ('assessment', ['MATH-101.C2.DIAG', 'MATH-101.C2.QUIZ', 'MATH-101.EXAM', 'MATH-101.REEVAL', 'PRO-101.DOSSIER',
                    'DIAG-MATH', 'CUM-T01', 'RAPPEL'], ['MATH-101.QUIZ', 'CUM-01', 'rappel']),
    ('project', ['PRJ-01', 'PRJ-10', 'PRJ-11', 'PRJ-16', 'PRJ-19', 'PRJ-M05', 'PRJ-M06', 'EXA-S1', 'EXA-A1'],
     ['PRJ-00', 'PRJ-20', 'PRJ-M00', 'PRJ-M10', 'EXA-S3', 'EXA-P2']),
    ('calendar_entry', ['CUM-T01', 'CUM-T25', 'EXA-S1', 'EXA-S3', 'EXA-FIN', 'EXA-P2', 'EXA-P6', 'JAL-M18', 'JAL-M43'],
     ['PRJ-01', 'JAL-18', 'EXA-P7', 'EXA-P0', 'JAL-M100']),
    ('parcours', ['quant', 'physique-2'], ['Quant', '2-ans', 'quant avancé', '']),
    ('error_tag', ['puissance:exposant_negatif_ignore'], ['puissance', 'Puissance:x', 'a:b-c']),
    ('reference', ['mit-18-01', 'openstax-college-algebra'], ['MIT-18', 'mit_18']),
    ('fact', ['spy_cagr_2015_2025_pct'], ['spy-cagr']),
])
def test_id_patterns(kind, good, bad):
    for value in good:
        assert model.is_id(kind, value), (kind, value)
        assert model.ID_PATTERNS[kind].match(value)
    for value in bad:
        assert not model.is_id(kind, value), (kind, value)
        assert not model.ID_PATTERNS[kind].match(value)
        assert not model.ID_PATTERNS[kind].search(value)
    assert not model.is_id(kind, None)


@pytest.mark.parametrize('value,module_id,chapter_id', [
    ('MATH-101', 'MATH-101', None), ('MATH-101.C2.E07/2', 'MATH-101', 'MATH-101.C2'),
    ('MATH-101:puissances', 'MATH-101', None), ('MATH-101.X.Q07/a2', 'MATH-101', None),
    ('PRO-101.DOSSIER', 'PRO-101', None), ('MATH-101.C2', 'MATH-101', 'MATH-101.C2'),
    ('DIAG-MATH.Q01', None, None), ('PRJ-M01', None, None), ('CUM-T01', None, None), ('MATH-1012', None, None),
])
def test_prefix_helpers(value, module_id, chapter_id):
    assert model.module_of_id(value) == module_id
    assert model.chapter_of_id(value) == chapter_id


# --- Curriculum accessors ------------------------------------------------------------------------------------------

def _part(type_: str = 'nombre', **extra) -> Part:
    return Part(id=extra.pop('id', ''), type=type_, enonce='Calcule.', points=extra.pop('points', 1.0),
                niveau=extra.pop('niveau', 1), competences=extra.pop('competences', ('MATH-101:fractions',)),
                reponse='1', **extra)


def _item(item_id: str, usage: str, *, question_id: str | None = None, jeu: int | None = None,
          slot_id: str | None = None, skills: tuple[str, ...] = ('MATH-101:fractions',)) -> Item:
    module_id = model.module_of_id(item_id)
    return Item(id=item_id, question_id=question_id or item_id, jeu=jeu, slot_id=slot_id, module_id=module_id,
                chapter_id=model.chapter_of_id(item_id), usage=usage, type='nombre', niveau=1,
                competences=skills, points=1.0, enonce='Calcule.', parts=(_part(competences=skills),))


@pytest.fixture
def curriculum() -> Curriculum:
    lab = Lab(id='MATH-101.C1.L01', directory=Path('/tmp/lab'), enonce='Énoncé', donnees=())
    exam_lab = Lab(id='MATH-101.X.L01', directory=Path('/tmp/xlab'), enonce='Énoncé', donnees=())
    checkpoint = Checkpoint(id='MATH-101.C1.P1', chapter_id='MATH-101.C1', section_id='MATH-101.C1.S1',
                            part=_part('nombre', points=1.0, niveau=1))
    lesson = Lesson(chapter_id='MATH-101.C1',
                    sections=(Section(id='MATH-101.C1.S1', titre='Fractions',
                                      blocks=(Block(type='texte', attrs={}, body='Texte', line=3),)),),
                    checkpoints=(checkpoint,), citations=(Citation(ref_id=None, couvre='raison'),))
    c1 = Chapter(id='MATH-101.C1', module_id='MATH-101', titre='Fractions', duree_min=180,
                 objectifs=('a', 'b'), competences=('MATH-101:fractions',), lesson=lesson,
                 diagnostic=(_item('MATH-101.C1.D01', 'diagnostic'),),
                 exercices=(_item('MATH-101.C1.E01/1', 'exercice', question_id='MATH-101.C1.E01', jeu=1),
                            _item('MATH-101.C1.E01/2', 'exercice', question_id='MATH-101.C1.E01', jeu=2)),
                 quiz=QuizSpec(duree_min=20, n_questions=8, pool=(_item('MATH-101.C1.Q01', 'quiz'),)),
                 labs=(lab,))
    c2 = Chapter(id='MATH-101.C2', module_id='MATH-101', titre='Puissances', duree_min=180,
                 objectifs=('a', 'b'), competences=('MATH-101:puissances', 'MATH-101:fractions'), lesson=None,
                 diagnostic=(), exercices=(), quiz=None, labs=(), sans_python='pas de calcul')
    slot = ExamSlot(id='MATH-101.X.Q01', type='nombre', niveau=1, points=4.0, competences=('MATH-101:fractions',),
                    calculatrice=False,
                    items=(_item('MATH-101.X.Q01/a1', 'examen', question_id='MATH-101.X.Q01/a', jeu=1,
                                 slot_id='MATH-101.X.Q01'),
                           _item('MATH-101.X.Q01/b', 'examen', question_id='MATH-101.X.Q01/b',
                                 slot_id='MATH-101.X.Q01')))
    skills = (Skill('MATH-101:fractions', 'Fractions', True, 'MATH-101'),
              Skill('MATH-101:puissances', 'Puissances', True, 'MATH-101'),
              Skill('MATH-101:racines', 'Racines', False, 'MATH-101'))

    def module(module_id: str, *, statut: str = 'redige', prerequis: tuple[str, ...] = (),
               chapitres: tuple[Chapter, ...] = (), examen: ExamSpec | None = None,
               competences: tuple[Skill, ...] = (), departement: str = 'MATH') -> Module:
        return Module(id=module_id, titre=module_id, departement=departement, matiere=f'{departement}.x',
                      niveau='fondamental', semestre=int(module_id.split('-')[1][0]), mois_debut=1, mois_fin=1,
                      heures=10, statut=statut, evaluation='examen', optionnel=False, prerequis=prerequis,
                      prerequis_critiques=('MATH-101:fractions',) if prerequis else (), objectifs=(),
                      theorie=(), demonstrations=(), projet_titre='', projet_id=None, references=(),
                      master_recoupe=None, master_note=None, competences=competences, chapitres=chapitres,
                      examen=examen, dossier=None)

    modules = {
        'MATH-101': module('MATH-101', chapitres=(c1, c2), competences=skills,
                           examen=ExamSpec(module_id='MATH-101', duree_min=120, slots=(slot,), labs=(exam_lab,))),
        'MATH-102': module('MATH-102', prerequis=('MATH-101',)),
        'MATH-103': module('MATH-103', prerequis=('MATH-102', 'MATH-999'), statut='brouillon'),
        'INFO-101': module('INFO-101', departement='INFO'),
        'FIN-101': module('FIN-101', departement='FIN'),
    }
    diag = InitialDiagnostic(id='DIAG-MATH', titre='Diagnostic', domaine=1, duree_min=40, modules=('MATH-101',),
                             items=(_item('DIAG-MATH.Q01', 'diagnostic_initial'),))
    departments = {'MATH': Department(id='MATH', numero=1, titre='Mathematical Sciences', objectif='o',
                                      piste='maths', separe=False, matieres={'MATH.x': 'X'}),
                   'INFO': Department(id='INFO', numero=3, titre='Programming', objectif='o', piste='python',
                                      separe=False, matieres={})}
    return Curriculum(root=Path('/tmp/content'), departments=departments, modules=modules, projects={},
                      diagnostics={'DIAG-MATH': diag}, references={}, facts={}, error_families={'calcul': 'Calcul'},
                      calendar=(), blind_keys={'MATH-101.C1.Q01': BlindKey('MATH-101.C1.Q01', (0,), None)},
                      load_errors=('modules/FIN-101/module.toml:3: champ inconnu',))


def test_curriculum_lookups(curriculum):
    assert curriculum.module('MATH-101').id == 'MATH-101'
    assert curriculum.chapter('MATH-101.C2').sans_python == 'pas de calcul'
    for item_id, usage in [('MATH-101.C1.D01', 'diagnostic'), ('MATH-101.C1.E01/2', 'exercice'),
                           ('MATH-101.C1.Q01', 'quiz'), ('MATH-101.X.Q01/a1', 'examen'),
                           ('MATH-101.X.Q01/b', 'examen'), ('DIAG-MATH.Q01', 'diagnostic_initial')]:
        assert curriculum.item(item_id).usage == usage
    assert [i.id for i in curriculum.items_of_question('MATH-101.C1.E01')] == ['MATH-101.C1.E01/1', 'MATH-101.C1.E01/2']
    assert [i.id for i in curriculum.items_of_question('MATH-101.X.Q01/a')] == ['MATH-101.X.Q01/a1']
    assert curriculum.items_of_question('MATH-101.C9.E01') == ()
    assert curriculum.checkpoint('MATH-101.C1.P1').section_id == 'MATH-101.C1.S1'
    assert curriculum.skill('MATH-101:racines').critique is False
    assert curriculum.lab('MATH-101.C1.L01').enonce == 'Énoncé'
    assert curriculum.lab('MATH-101.X.L01').directory == Path('/tmp/xlab')
    for method, missing in [('module', 'MATH-999'), ('chapter', 'MATH-101.C9'), ('item', 'MATH-101.C1.E99'),
                            ('checkpoint', 'MATH-101.C1.P9'), ('skill', 'MATH-101:inconnue'), ('lab', 'MATH-101.C1.L09')]:
        with pytest.raises(KeyError):
            getattr(curriculum, method)(missing)


def test_curriculum_skills_and_graph(curriculum):
    assert curriculum.own_critical_skills('MATH-101') == {'MATH-101:fractions', 'MATH-101:puissances'}
    assert curriculum.critical_prerequisites('MATH-102') == {'MATH-101:fractions'}
    assert curriculum.critical_prerequisites('MATH-101') == frozenset()
    assert curriculum.chapters_of_skill('MATH-101:fractions') == ('MATH-101.C1', 'MATH-101.C2')
    assert curriculum.chapters_of_skill('MATH-101:inconnue') == ()
    assert curriculum.prerequisite_closure('MATH-103') == {'MATH-102', 'MATH-101', 'MATH-999'}
    assert curriculum.prerequisite_closure('MATH-101') == frozenset()
    with pytest.raises(KeyError):
        curriculum.own_critical_skills('MATH-999')


def test_curriculum_piste_and_assessable(curriculum):
    assert curriculum.piste('MATH-101') == 'maths'
    assert curriculum.piste('INFO-101') == 'python'
    assert curriculum.piste('FIN-101') == 'finance'          # department missing: rules.DEPARTMENT_TRACKS
    assert curriculum.piste('QUANT-301') == 'quant'          # unknown module: from its prefix
    assert curriculum.assessable('MATH-101')
    assert not curriculum.assessable('MATH-103')             # brouillon
    assert not curriculum.assessable('FIN-101')              # load error under modules/FIN-101/
    assert not curriculum.assessable('MATH-999')


def test_curriculum_repr_is_short(curriculum):
    assert repr(curriculum) == "Curriculum(root='/tmp/content', modules=5, projects=0, diagnostics=1, load_errors=1)"
