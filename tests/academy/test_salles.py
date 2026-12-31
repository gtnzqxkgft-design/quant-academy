from __future__ import annotations

import copy
from pathlib import Path

import pytest

from academy.engine import content
from academy.tools import export_web, salles

ROOT = Path(__file__).resolve().parents[2] / 'academy/content'
IMAGES = Path(__file__).resolve().parents[2] / 'app/src/ui/salles'


@pytest.fixture(scope='module')
def curriculum():
    loaded = content.load_curriculum()
    return loaded[0] if isinstance(loaded, tuple) else loaded


@pytest.fixture(scope='module')
def lues():
    return salles.lire(ROOT)


def test_the_rooms_hold_every_written_course_of_their_subject(curriculum, lues):
    assert salles.problemes(curriculum, lues) == []
    ranges = {cours['module'] for salle in lues for rayon in salle['rayon'] for cours in rayon['cours'] if 'module' in cours}
    culture = {module.id for module in curriculum.modules.values() if module.id.startswith('CULT-')}
    assert culture <= ranges


def test_a_planned_course_never_claims_a_module_that_does_not_exist(curriculum, lues):
    for salle in salles.pour_app(curriculum, lues):
        for rayon in salle['rayons']:
            assert all(cours.get('module', 'CULT-101') in curriculum.modules for cours in rayon['cours']), rayon['id']


def test_every_room_and_every_shelf_has_its_own_picture(curriculum, lues):
    shown = salles.pour_app(curriculum, lues)
    names = [f"salle-{salle['id']}" for salle in shown] + [rayon['id'] for salle in shown for rayon in salle['rayons']]
    drawn = {f.stem: f.read_text(encoding='utf-8') for f in IMAGES.glob('*.svg')}
    assert set(names) == set(drawn)
    assert len(set(drawn.values())) == len(names)


def test_a_sign_never_starts_a_line(curriculum, lues):
    questions = [rayon['question'] for salle in salles.pour_app(curriculum, lues) for rayon in salle['rayons']]
    assert questions and all(' ?' not in question for question in questions)


@pytest.mark.parametrize('spoil, said', [
    (lambda s: s[0]['rayon'][0].update(matiere='CULT.timbres'), 'absente de departements.toml'),
    (lambda s: s[0]['rayon'].append(copy.deepcopy(s[0]['rayon'][0])), 'présent deux fois'),
    (lambda s: s[0]['rayon'][0].update(question=''), 'obligatoires'),
    (lambda s: s[0]['rayon'][0]['cours'][0].update(niveau=4), 'niveau (1 à 3)'),
    (lambda s: s[0]['rayon'][1]['cours'].pop(0), 'absent de son rayon'),
    (lambda s: s[0]['rayon'][0]['cours'][0].update(module='CULT-103'), 'rangé'),
])
def test_what_would_make_the_page_wrong_is_refused(curriculum, lues, spoil, said):
    wrong = copy.deepcopy(lues)
    spoil(wrong)
    assert any(said in problem for problem in salles.problemes(curriculum, wrong))


def test_a_subject_without_rooms_needs_nothing(curriculum, tmp_path):
    assert salles.lire(tmp_path) == []
    assert salles.problemes(curriculum, []) == [] and salles.pour_app(curriculum, []) == []
    assert export_web.salles_mod is salles
