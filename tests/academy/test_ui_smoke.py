from __future__ import annotations

# Smoke tests of the Streamlit UI (SPEC §11.5 test_ui_smoke.py): AppTest on quant_academy.py.
#
# - every screen renders without exception with an empty store, on the fixture tree and on the
#   real content tree (read only; the real tree is in flux, so its checks stay structural);
# - a fixture store: enrolment, lesson section, checkpoint, exercise, a whole diagnostic paper;
# - Coding Lab: receipt pasted (new, already known, refused, unknown lab), runs before the first
#   pass, corrige.py only when §5.6 allows it, exam labs without statement nor corrige;
# - projects: controls and deliverable in one form, rendu, oral questions after the rendu, brief
#   of the Professeur IA, pasted qa-rapport (correction then defence) up to `valide`; a correction
#   by a named person (source humain) needs the name;
# - dashboard: the three separate counts, "non évalué" never "0 %", every section renders;
# - sauvegarde: export then import into another store (union), refused file, no reset button;
# - the lock hides every other screen; a paper is ONE form with its submit buttons and no key;
# - a non-durable store closes the summative actions, a read-only store disables every action;
# - the passcode gate; texts.py has no praise word and no emoji;
# - static hygiene of academy/ui (SPEC §0), academy.lab never imported by the UI.
# The store always lives under tmp_path (paths.DATA_DIR patched; AppTest runs in this process).
# app.py is a host application that shows this UI in one of its pages. A repository without it skips its
# two tests; the one that opens it is slow and needs network access: it runs only with QA_APP_SMOKE=1.

import ast
import json
import os
import re
from collections.abc import Iterator, Mapping
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

st_testing = pytest.importorskip('streamlit.testing.v1')
AppTest = st_testing.AppTest

REPO_ROOT = Path(__file__).resolve().parents[2]
ENTRY = REPO_ROOT / 'quant_academy.py'
FIXTURE_CONTENT = Path(__file__).resolve().parent / 'fixtures' / 'content'
UI_DIR = REPO_ROOT / 'academy' / 'ui'
OWNED = ('cours', 'aujourdhui', 'cursus', 'module', 'chapitre', 'exercices', 'evaluation')
OTHERS = ('lab', 'projets', 'tableau', 'professeur', 'sauvegarde')
TIMEOUT = 60


@pytest.fixture
def ui_env(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Iterator[Path]:
    """Store under tmp_path, fixture content, no .env, no QA_DATA_DIR."""
    from academy import paths
    from academy.store import store

    data = tmp_path / 'data'
    data.mkdir()
    monkeypatch.setattr(paths, 'DATA_DIR', data)
    monkeypatch.setattr(paths, 'CONTENT_DIR', FIXTURE_CONTENT)
    monkeypatch.setattr(store, '_load_dotenv', lambda: None)
    monkeypatch.delenv('QA_DATA_DIR', raising=False)
    yield data


def _app(**params: str) -> AppTest:
    app = AppTest.from_file(str(ENTRY), default_timeout=TIMEOUT)
    for key, value in params.items():
        app.query_params[key] = value
    app.run()
    return app


def _errors(app: AppTest) -> list[str]:
    return [str(element.value) for element in app.exception]


def _click(app: AppTest, label: str, nth: int = 0) -> AppTest:
    found = [button for button in app.button if button.label == label]
    assert found, (label, [button.label for button in app.button])
    found[nth].click()
    app.run()
    assert not _errors(app), _errors(app)
    return app


def _texts(app: AppTest) -> str:
    parts: list[str] = []
    for kind in ('markdown', 'caption', 'info', 'warning', 'error', 'success', 'header', 'subheader', 'code'):
        parts.extend(str(element.value) for element in getattr(app, kind))
    return '\n'.join(parts)


def _labels(app: AppTest) -> list[str]:
    return [button.label for button in app.button]


ROUTES = [
    {'qa': 'cours'},
    {'qa': 'aujourdhui'},
    {'qa': 'cursus'},
    {'qa': 'module', 'm': 'MATH-101'},
    {'qa': 'module', 'm': 'MATH-102'},
    {'qa': 'module', 'm': 'PRO-101'},
    {'qa': 'module', 'm': 'NOPE-999'},
    {'qa': 'chapitre', 'm': 'MATH-101', 'c': 'MATH-101.C1'},
    {'qa': 'chapitre', 'm': 'MATH-101', 'c': 'MATH-101.C1', 's': 'S2'},
    {'qa': 'chapitre', 'c': 'MATH-999.C1'},
    {'qa': 'exercices', 'm': 'MATH-101', 'c': 'MATH-101.C1'},
    {'qa': 'exercices', 'm': 'MATH-101'},
    {'qa': 'exercices', 'm': 'MATH-101', 'x': 'MATH-101.C1.E01/1'},
    {'qa': 'exercices', 'm': 'MATH-101', 'x': 'MATH-101.C1.E04'},
    {'qa': 'exercices', 'm': 'MATH-101', 'x': 'MATH-101.C1.E05'},
    {'qa': 'evaluation', 'e': 'MATH-101.EXAM'},
    {'qa': 'evaluation', 'e': 'MATH-101.C1.QUIZ'},
    {'qa': 'evaluation', 'e': 'MATH-101.C1.DIAG'},
    {'qa': 'evaluation', 'e': 'MATH-101.REEVAL'},
    {'qa': 'evaluation', 'e': 'DIAG-MATH'},
    {'qa': 'evaluation', 'e': 'PRJ-M01'},
    {'qa': 'evaluation', 'e': 'nonsense'},
    {'qa': 'evaluation'},
    {'qa': 'lab'}, {'qa': 'projets'}, {'qa': 'tableau'}, {'qa': 'professeur'}, {'qa': 'sauvegarde'},
    {'qa': 'lab', 'm': 'MATH-101'},
    {'qa': 'lab', 'c': 'MATH-101.C1'},
    {'qa': 'lab', 'm': 'MATH-101', 'c': 'MATH-101.C1', 'l': 'MATH-101.C1.L01'},
    {'qa': 'lab', 'l': 'MATH-101.X.L01'},
    {'qa': 'lab', 'l': 'MATH-101.C9.L01'},
    {'qa': 'lab', 'c': 'MATH-999.C1'},
    {'qa': 'lab', 'm': 'NOPE-999'},
    {'qa': 'projets', 'm': 'MATH-101'},
    {'qa': 'projets', 'p': 'PRJ-M01'},
    {'qa': 'projets', 'm': 'PRO-101', 'p': 'PRO-101.DOSSIER'},
    {'qa': 'projets', 'p': 'MATH-101.DOSSIER'},
    {'qa': 'projets', 'p': 'PRJ-99'},
    {'qa': 'professeur', 'mode': 'correction'},
    {'qa': 'professeur', 'mode': 'soutenance', 'cible': 'PRJ-M01', 'p': 'PRJ-M01'},
    {'qa': 'professeur', 'mode': 'cours', 'm': 'MATH-101', 'c': 'MATH-101.C1'},
    {'qa': 'professeur', 'mode': 'inconnu', 'm': 'NOPE-999'},
    {'qa': 'bogus'},
]


@pytest.mark.parametrize('route', ROUTES, ids=lambda r: '-'.join(r.values()))
def test_every_screen_renders_with_an_empty_store(ui_env: Path, route: dict[str, str]) -> None:
    app = _app(**route)
    assert not _errors(app), _errors(app)
    assert app.header or app.subheader
    assert app.get('segmented_control'), 'top navigation missing'


def test_unknown_route_falls_back_to_the_courses(ui_env: Path) -> None:
    app = _app(qa='nowhere', m='x')
    assert [header.value for header in app.header] == ['Cours']


def test_registry_has_the_twelve_screens() -> None:
    from academy.ui.screens import SCREENS
    from academy.ui.state import SCREEN_NAMES

    assert set(SCREENS) == set(SCREEN_NAMES) == set(OWNED) | set(OTHERS)
    for name in SCREEN_NAMES:
        assert not getattr(SCREENS[name], 'placeholder', False), name


def test_owned_screens_render_on_the_real_content_tree(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    from academy import paths
    from academy.store import store
    from academy.ui import state

    data = tmp_path / 'data'
    data.mkdir()
    monkeypatch.setattr(paths, 'DATA_DIR', data)
    monkeypatch.setattr(store, '_load_dotenv', lambda: None)
    monkeypatch.delenv('QA_DATA_DIR', raising=False)
    # The app's own cached loader, before the clock starts: TIMEOUT bounds the screens, and reading the whole
    # catalogue takes longer with each new course (40 s for 1 025 chapters).
    curriculum = state.load_curriculum()
    routes = [{'qa': 'cours'}, {'qa': 'aujourdhui'}, {'qa': 'cursus'}, {'qa': 'professeur'}]
    module = next((m for m in curriculum.modules.values()
                   if any(chapter.lesson is not None for chapter in m.chapitres)), None)
    if module is not None:
        chapter = next(chapter for chapter in module.chapitres if chapter.lesson is not None)
        routes += [{'qa': 'module', 'm': module.id}, {'qa': 'chapitre', 'm': module.id, 'c': chapter.id},
                   {'qa': 'exercices', 'm': module.id, 'c': chapter.id}]
        if chapter.exercices:
            routes.append({'qa': 'exercices', 'm': module.id, 'x': chapter.exercices[0].id})
        routes.append({'qa': 'evaluation', 'e': f'{module.id}.EXAM'})
        if chapter.quiz is not None:
            routes.append({'qa': 'evaluation', 'e': f'{chapter.id}.QUIZ'})
    for diagnostic_id in curriculum.diagnostics:
        routes.append({'qa': 'evaluation', 'e': diagnostic_id})
        break
    for route in routes:
        app = _app(**route)
        assert not _errors(app), (route, _errors(app))
    # the simple Professeur IA session follows the route's module (a module page sends only m)
    finance = curriculum.modules.get('FIN-101')
    if finance is not None and any(chapter.lesson is not None for chapter in finance.chapitres):
        app = _app(qa='professeur', m='FIN-101')
        assert not _errors(app), _errors(app)
        assert _selectbox(app, 'Chapitre').value.startswith('FIN-101.')


def test_fixture_store_lesson_checkpoint_and_exercise(ui_env: Path) -> None:
    app = _app(qa='aujourdhui')
    _click(app, "M'inscrire")
    assert 'Inscription enregistrée.' in [element.value for element in app.success]
    app.query_params['qa'] = 'chapitre'
    app.query_params['m'] = 'MATH-101'
    app.query_params['c'] = 'MATH-101.C1'
    app.run()
    # the lesson shows at once; the chapter diagnostic is an optional, collapsed card (DECISIONS.md item 5)
    assert 'Point de contrôle' in _texts(app)
    assert 'Passer le diagnostic' in _labels(app)
    assert [e.label for e in app.expander if e.label.startswith('Facultatif')]
    app.text_input[0].input('31')
    _click(app, 'Vérifier')
    assert 'Relis le passage au-dessus, puis réessaie.' in [w.value for w in app.warning]
    app.text_input[0].input('32')
    _click(app, 'Vérifier')
    assert 'Correct.' in [s.value for s in app.success]
    _click(app, "J'ai étudié cette section")
    assert app.query_params['s'] == ['S2'] or app.query_params['s'] == 'S2'
    # exercise: wrong answer, hint after the first try, never the solution
    app.query_params['qa'] = 'exercices'
    app.query_params['x'] = 'MATH-101.C1.E01/1'
    app.run()
    assert not _errors(app)
    assert "Afficher l'indice 1" not in _labels(app)
    app.text_input[0].input('7')
    _click(app, 'Valider ma réponse')
    assert 'Incorrect.' in [e.value for e in app.error]
    assert "Afficher l'indice 1" in _labels(app)
    assert 'Voir la solution' not in _labels(app)
    assert '9/4' not in _texts(app)


def test_crafted_url_to_an_exam_item_shows_nothing(ui_env: Path) -> None:
    from academy.engine import content

    curriculum = content.load_curriculum(FIXTURE_CONTENT)
    exam_item = curriculum.modules['MATH-101'].examen.slots[0].items[0]
    app = _app(qa='exercices', m='MATH-101', x=exam_item.id)
    assert not _errors(app)
    assert not app.get('form')
    assert exam_item.enonce not in _texts(app)


def test_diagnostic_paper_round_trip(ui_env: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv('QA_LOCAL_DURABLE', '1')
    app = _app(qa='aujourdhui')
    _click(app, "M'inscrire")
    app.query_params['qa'] = 'evaluation'
    app.query_params['e'] = 'DIAG-MATH'
    app.run()
    _click(app, "Commencer l'épreuve")
    _click(app, 'Confirmer le début')
    assert len(app.get('form')) == 1
    assert {'Enregistrer', 'Rendre la copie', "Abandonner l'épreuve"} <= set(_labels(app))
    assert 'Je ne sais pas' in [box.label for box in app.checkbox]
    app.text_input[0].input('5/6')
    _click(app, 'Enregistrer')
    assert any(c.value.startswith('Lu comme') for c in app.caption)
    _click(app, 'Rendre la copie')
    assert 'Confirmer la remise' in _labels(app)
    declaration = [box for box in app.checkbox if box.label.startswith('Je déclare')]
    declaration[0].check()
    _click(app, 'Confirmer la remise')
    assert 'Copie rendue.' in [s.value for s in app.success]
    assert 'Bilan par compétence' in [h.value for h in app.subheader]
    assert 'Clé' not in _texts(app)


def test_the_lock_hides_every_other_screen(ui_env: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv('QA_LOCAL_DURABLE', '1')
    app = _app(qa='aujourdhui')
    _click(app, "M'inscrire")
    app.query_params['qa'] = 'evaluation'
    app.query_params['e'] = 'MATH-101.EXAM'
    app.run()
    _click(app, "Commencer l'épreuve")
    _click(app, 'Confirmer le début')
    for route in ({'qa': 'cursus'}, {'qa': 'chapitre', 'm': 'MATH-101', 'c': 'MATH-101.C1'},
                  {'qa': 'exercices', 'm': 'MATH-101', 'x': 'MATH-101.C1.E01/1'}, {'qa': 'professeur'},
                  {'qa': 'lab', 'l': 'MATH-101.C1.L01'}, {'qa': 'projets', 'p': 'PRJ-M01'}, {'qa': 'tableau'},
                  {'qa': 'sauvegarde'}, {'qa': 'professeur', 'mode': 'correction'}):
        for key in ('qa', 'm', 'c', 'x', 'e', 'l', 'p', 'mode'):
            if key in app.query_params:
                del app.query_params[key]
        for key, value in route.items():
            app.query_params[key] = value
        app.run()
        assert not _errors(app)
        assert [h.value for h in app.header] == ['Examen de module — MATH-101.EXAM'], route
        assert not app.get('segmented_control')
        assert len(app.get('form')) == 1
        assert 'Valider ma réponse' not in _labels(app)
        assert "J'ai étudié cette section" not in _labels(app)
        assert not {'Enregistrer le reçu', 'Construire le brief', 'Importer le rapport', 'Rendre pour correction',
                    'Importer le fichier', 'Synchroniser'} & set(_labels(app)), route
        assert not app.get('download_button'), route
    labels = _labels(app)
    assert {'Enregistrer', 'Enregistrer et synchroniser', 'Rendre la copie'} <= set(labels)   # code part
    assert 'Reçu du lab (facultatif)' in [area.label for area in app.text_area]
    text = _texts(app)
    assert 'Clé' not in text and 'Solution' not in text and 'Voir la résolution' not in text
    _click(app, "Abandonner l'épreuve")
    _click(app, 'Confirmer')
    assert app.get('segmented_control')
    assert 'non conforme' in _texts(app)


def test_non_durable_store_closes_summative_actions(ui_env: Path) -> None:
    app = _app(qa='evaluation', e='MATH-101.EXAM')
    assert any('Stockage non durable' in w.value and 'évaluations restent fermées' in w.value for w in app.warning)
    start = [button for button in app.button if button.label == "Commencer l'épreuve"]
    assert start and start[0].disabled
    lesson = _app(qa='chapitre', m='MATH-101', c='MATH-101.C1', s='S1')
    assert not _errors(lesson)
    assert "J'ai étudié cette section" in _labels(lesson)      # lessons stay open


def test_read_only_store_disables_every_action(ui_env: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    from academy.store import store

    def no_client(url: str, key: str) -> object:
        raise RuntimeError('pas de réseau dans les tests')

    monkeypatch.setattr(store, 'create_supabase_client', no_client)
    monkeypatch.setenv('SUPABASE_URL', 'https://example.invalid')
    monkeypatch.setenv('SUPABASE_KEY', 'cle-de-test')
    app = _app(qa='aujourdhui')
    assert not _errors(app)
    assert any('Lecture seule' in e.value for e in app.error)
    enrol = [button for button in app.button if button.label == "M'inscrire"]
    assert enrol and enrol[0].disabled
    lesson = _app(qa='chapitre', m='MATH-101', c='MATH-101.C1', s='S1')
    assert not _errors(lesson)
    read = [button for button in lesson.button if button.label == "J'ai étudié cette section"]
    assert read and read[0].disabled
    # the five other screens: content visible, every action disabled
    expected = {('lab', 'MATH-101.C1.L01'): ('Enregistrer le reçu',),
                ('projets', 'PRJ-M01'): ('Enregistrer (en cours)', 'Rendre pour correction'),
                ('professeur', ''): ('Importer le rapport',),
                ('sauvegarde', ''): ('Importer le fichier',)}
    for (screen, ident), labels in expected.items():
        params = {'qa': screen}
        if screen == 'lab':
            params['l'] = ident
        elif ident:
            params['p'] = ident
        other = _app(**params)
        assert not _errors(other), (screen, _errors(other))
        for label in labels:
            found = [button for button in other.button if button.label == label]
            assert found and all(button.disabled for button in found), (screen, label)
        assert all(area.disabled for area in other.text_area), screen
    projects = _app(qa='projets', p='PRJ-M01')
    assert 'Rendements historiques' in ' '.join(h.value for h in projects.header)       # content still shown
    board = _app(qa='tableau')
    assert not _errors(board) and not [w for w in board.warning if 'Section indisponible' in w.value]


def test_passcode_gate(ui_env: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv('QA_PASSCODE', 'académie')
    app = _app(qa='aujourdhui')
    assert not app.get('segmented_control')
    assert [t.label for t in app.text_input] == ["Code d'accès de l'académie"]
    app.text_input[0].input('faux')
    _click(app, 'Entrer')
    assert 'Code incorrect.' in [e.value for e in app.error]
    app.text_input[0].input('académie')
    _click(app, 'Entrer')
    assert app.get('segmented_control')
    assert [h.value for h in app.header] == ["Aujourd'hui"]


def test_texts_have_no_praise_word_and_no_emoji() -> None:
    from academy.tools.validate import flattery_hits
    from academy.ui import texts

    found: list[str] = []
    for name, value in vars(texts).items():
        values: list[str] = []
        if isinstance(value, str):
            values = [value]
        elif isinstance(value, Mapping):
            values = [v for v in value.values() if isinstance(v, str)]
        for text in values:
            if flattery_hits(text):
                found.append(f'{name}: {text}')
            if any(ord(char) >= 0x2600 and char not in '—–’«»…·' for char in text):
                found.append(f'{name} (emoji?): {text}')
    assert not found, found


_FORBIDDEN_CALLS = {'eval', 'exec', 'compile', '__import__'}
_FORBIDDEN_MODULES = {'subprocess', 'runpy', 'importlib'}


def _ui_files() -> list[Path]:
    return sorted(UI_DIR.rglob('*.py'))


@pytest.mark.parametrize('path', _ui_files(), ids=lambda p: str(p.relative_to(UI_DIR)))
def test_ui_source_hygiene(path: Path) -> None:
    source = path.read_text(encoding='utf-8')
    assert source.split('\n', 1)[0] == 'from __future__ import annotations', path
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in _FORBIDDEN_CALLS, (path, node.lineno)
        if isinstance(node, ast.Import):
            assert not {alias.name.split('.')[0] for alias in node.names} & _FORBIDDEN_MODULES, (path, node.lineno)
        if isinstance(node, ast.ImportFrom) and node.module:
            assert node.module.split('.')[0] not in _FORBIDDEN_MODULES, (path, node.lineno)
        if isinstance(node, ast.ExceptHandler):
            assert node.type is not None, (path, node.lineno)
            assert not (isinstance(node.type, ast.Name) and node.type.id == 'BaseException'), (path, node.lineno)
        if isinstance(node, ast.Attribute):
            assert node.attr != 'utcnow', (path, node.lineno)
        if isinstance(node, ast.Try):
            for inner in node.body:
                for call in ast.walk(inner):
                    if isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute):
                        assert call.func.attr not in ('rerun', 'go', 'stop'), (path, call.lineno)
        if isinstance(node, ast.Call):
            name = node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, 'id', '')
            if name in ('open', 'read_text', 'write_text'):
                assert any(keyword.arg == 'encoding' for keyword in node.keywords), (path, node.lineno)


def test_ui_modules_define_each_name_once() -> None:
    # a second top-level def silently replaces the first one (found once in assessment.py)
    for path in sorted(UI_DIR.rglob('*.py')):
        tree = ast.parse(path.read_text(encoding='utf-8'))
        names = [node.name for node in tree.body
                 if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))]
        assert len(names) == len(set(names)), (path, sorted({name for name in names if names.count(name) > 1}))


def test_streamlit_is_imported_only_in_the_ui_package() -> None:
    content_dir = REPO_ROOT / 'academy' / 'content'      # lab files there are student snippets, not modules
    for path in sorted((REPO_ROOT / 'academy').rglob('*.py')):
        if UI_DIR in path.parents or content_dir in path.parents:
            continue
        tree = ast.parse(path.read_text(encoding='utf-8'))
        for node in ast.walk(tree):
            names: list[str] = []
            if isinstance(node, ast.Import):
                names = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                names = [node.module]
            assert not any(name.split('.')[0] == 'streamlit' for name in names), path


NO_HOST = pytest.mark.skipif(not (REPO_ROOT / 'app.py').is_file(), reason="app.py absent (dépôt sans l'application hôte)")


@NO_HOST
@pytest.mark.skipif(os.environ.get('QA_APP_SMOKE') != '1', reason='slow, needs network access: set QA_APP_SMOKE=1')
def test_app_py_quant_academy_entry(ui_env: Path) -> None:
    app = AppTest.from_file(str(REPO_ROOT / 'app.py'), default_timeout=180)
    app.run()
    radio = app.sidebar.radio[0]
    assert radio.options[-3:] == ['📚 Lexique', 'Académie', 'Quant Academy']
    radio.set_value('Quant Academy').run()
    assert not _errors(app), _errors(app)
    assert [h.value for h in app.header] == ["Aujourd'hui"]
    for route, header in (({'qa': 'lab'}, 'Coding Lab'), ({'qa': 'projets'}, 'Projets'),
                          ({'qa': 'tableau'}, 'Tableau de bord'), ({'qa': 'professeur'}, 'Professeur IA'),
                          ({'qa': 'sauvegarde'}, 'Sauvegarde')):
        for key, value in route.items():
            app.query_params[key] = value
        app.run()
        assert not _errors(app), (route, _errors(app))
        assert header in [h.value for h in app.header], route
    app.query_params['qa'] = 'aujourdhui'
    app.sidebar.radio[0].set_value('Académie').run()      # fresh handle: the old one runs the old tree
    assert not _errors(app), _errors(app)


# =================================================================================================
# Screens lab, projets, tableau, professeur, sauvegarde (work package E2)
# =================================================================================================

LAB = 'MATH-101.C1.L01'
CORRIGE_LINE = 'rendement = prix_vente / prix_achat - 1'     # fixture corrige.py


def _goto(app: AppTest, **route: str) -> AppTest:
    for key in ('qa', 'm', 'c', 's', 'e', 'x', 'p', 'a', 'mode', 'cible', 'l'):
        if key in app.query_params:
            del app.query_params[key]
    for key, value in route.items():
        app.query_params[key] = value
    app.run()
    assert not _errors(app), _errors(app)
    return app


def _receipt(lab_id: str, passed: int, total: int, minutes_ago: int, failures: tuple[str, ...] = ()) -> str:
    from academy.engine.model import module_of_id
    from academy.store import events as ev

    event = ev.new_event('lab_run', payload={'passed': passed, 'total': total, 'failures': list(failures),
                                             'source_sha256': 'a' * 64, 'duration_s': 0.2, 'origine': 'local'},
                         now=datetime.now(timezone.utc) - timedelta(minutes=minutes_ago), event_id=ev.new_event_id(),
                         module_id=module_of_id(lab_id), ref_id=lab_id)
    return 'Reçu (non infalsifiable) :\n' + ev.make_receipt(event) + '\n'


def _paste_receipt(app: AppTest, text: str) -> AppTest:
    area = [a for a in app.text_area if a.label == 'Reçu (ligne qui commence par QA2.)']
    assert area, [a.label for a in app.text_area]
    area[0].input(text)
    return _click(app, 'Enregistrer le reçu')


def _codes(app: AppTest) -> str:
    return '\n'.join(str(code.value) for code in app.code)


def test_lab_receipts_runs_and_corrige(ui_env: Path) -> None:
    app = _app(qa='lab', m='MATH-101', c='MATH-101.C1', l=LAB)
    assert f'python -m academy lab start {LAB}' in _codes(app)
    assert 'Statut : aucune exécution enregistrée' in [c.value for c in app.caption]
    assert CORRIGE_LINE not in _codes(app)
    assert 'Voir le corrigé' not in _labels(app)
    assert "Ouvrir l'exercice lié" in _labels(app)
    # a failing run pasted from its receipt
    failing = _receipt(LAB, 0, 2, 20, ('rendement attendu : 0.05',))
    _paste_receipt(app, failing)
    assert any(s.value.startswith(f'Reçu enregistré : {LAB}, 0/2 test(s)') for s in app.success), app.success
    assert 'Statut : 1 exécution(s), meilleur résultat 0/2 test(s), aucune réussie' in [c.value for c in app.caption]
    assert len(app.dataframe) == 1 and len(app.dataframe[0].value) == 1
    assert 'rendement attendu : 0.05' in _codes(app)
    assert CORRIGE_LINE not in _codes(app)
    # the same receipt again: nothing added
    _paste_receipt(app, failing)
    assert 'Ce reçu est déjà enregistré : rien à ajouter.' in [i.value for i in app.info]
    assert len(app.dataframe[0].value) == 1
    # a tampered receipt and an empty field are refused
    _paste_receipt(app, failing.replace('QA2.', 'QA2.x'))
    assert any(e.value.startswith('Reçu refusé :') for e in app.error)
    _paste_receipt(app, '   ')
    assert 'Colle un reçu avant de valider.' in [w.value for w in app.warning]
    # a passing run: status "réussi à la 2e exécution", the corrige needs one click (solution_revealed)
    _paste_receipt(app, _receipt(LAB, 2, 2, 10))
    assert 'Statut : réussi à la 2e exécution (2 exécution(s) en tout)' in [c.value for c in app.caption]
    assert CORRIGE_LINE not in _codes(app)
    _click(app, 'Voir le corrigé')
    assert CORRIGE_LINE in _codes(app)
    # the exercise screen agrees: the code exercise is solved and its solution was shown
    _goto(app, qa='exercices', m='MATH-101', x='MATH-101.C1.E04')
    assert any(c.value.startswith('Résultat : réussi sans aide') for c in app.caption), [c.value for c in app.caption]
    # a receipt of a lab absent from the content is stored and flagged
    _goto(app, qa='lab')
    _paste_receipt(app, _receipt('MATH-101.C9.L01', 1, 1, 5))
    assert any('MATH-101.C9.L01 est absent du contenu actuel' in w.value for w in app.warning)


def test_secrets_toml_boolean_is_read_as_1(monkeypatch: pytest.MonkeyPatch) -> None:
    """STORE-12: `QA_LOCAL_DURABLE = true` in secrets.toml means '1', as read_settings says."""
    from types import SimpleNamespace

    from academy.store import store
    from academy.ui import state

    monkeypatch.setattr(store, '_load_dotenv', lambda: None)
    monkeypatch.delenv('QA_LOCAL_DURABLE', raising=False)
    monkeypatch.setattr(state, 'st', SimpleNamespace(secrets={'QA_LOCAL_DURABLE': True, 'QA_PASSCODE': 'code'}))
    found = state.read_secrets()
    assert found['QA_LOCAL_DURABLE'] == '1' and found['QA_PASSCODE'] == 'code'


def test_lab_status_spells_the_first_rank_as_1re() -> None:
    """« réussi à la 1re exécution », never « à la 1e » (feminine ordinal of exécution)."""
    from academy.ui import texts as T
    from academy.ui.screens.lab import RunSummary, status_text

    assert [T.fmt_ordinal(rank) for rank in (1, 2, 3, 11)] == ['1re', '2e', '3e', '11e']
    first = RunSummary(runs=1, first_pass=1, failing=0, best_passed=2, best_total=2)
    assert status_text(first) == 'réussi à la 1re exécution (1 exécution(s) en tout)'
    later = RunSummary(runs=4, first_pass=3, failing=3, best_passed=2, best_total=2)
    assert status_text(later) == 'réussi à la 3e exécution (4 exécution(s) en tout)'


def test_lab_without_linked_exercise_shows_corrige_after_two_failures(ui_env: Path, tmp_path: Path,
                                                                      monkeypatch: pytest.MonkeyPatch) -> None:
    import shutil

    from academy import paths

    content = tmp_path / 'content'
    shutil.copytree(FIXTURE_CONTENT, content)
    # unlink the code exercise from the lab (the exercise points to another lab id)
    exercises = content / 'modules' / 'MATH-101' / 'C1' / 'exercices.toml'
    text = exercises.read_text(encoding='utf-8')
    assert f"lab = '{LAB}'" in text
    exercises.write_text(text.replace(f"lab = '{LAB}'", "lab = 'MATH-101.C1.L02'"), encoding='utf-8')
    monkeypatch.setattr(paths, 'CONTENT_DIR', content)
    app = _app(qa='lab', l=LAB)
    assert "Ouvrir l'exercice lié" not in _labels(app)
    assert 'Corrigé disponible après une exécution réussie ou après 2 exécutions en échec.' in \
        [c.value for c in app.caption]
    _paste_receipt(app, _receipt(LAB, 0, 2, 30))
    assert CORRIGE_LINE not in _codes(app)
    _paste_receipt(app, _receipt(LAB, 1, 2, 20))
    assert 'Affiché après 2 exécutions en échec.' in [c.value for c in app.caption]
    assert CORRIGE_LINE in _codes(app)


def test_exam_lab_shows_runs_only(ui_env: Path) -> None:
    app = _app(qa='lab', l='MATH-101.X.L01')
    assert any("Lab d'examen" in i.value for i in app.info)
    assert 'Énoncé' not in [m.value.strip('*') for m in app.markdown]
    assert not [code for code in app.code if 'def ' in str(code.value)]
    assert 'Voir le corrigé' not in _labels(app)


def _hand_in_prj_m01(app: AppTest) -> AppTest:
    _goto(app, qa='projets', p='PRJ-M01')
    assert "Les questions de soutenance apparaissent après le rendu." in [c.value for c in app.caption]
    inputs = [t for t in app.text_input if t.label == 'Ta réponse']
    assert len(inputs) == 2
    inputs[0].input('250')
    inputs[1].input('écart-type empirique')
    links = [a for a in app.text_area if a.label == 'Liens vers ton livrable (un par ligne)']
    links[0].input('https://example.invalid/PRJ-M01.ipynb')
    _click(app, 'Enregistrer (en cours)')
    assert 'Projet enregistré.' in [s.value for s in app.success]
    assert [t.value for t in app.text_input if t.label == 'Ta réponse'] == ['250', 'écart-type empirique']
    assert 'Contrôle a : correct' in [c.value for c in app.caption]
    _click(app, 'Rendre pour correction')
    assert any(s.value.startswith('Rendu enregistré') for s in app.success)
    text = _texts(app)
    assert "Pourquoi la somme des rendements journaliers" in text          # oral questions after the rendu
    assert 'Grille : correction attendue' in text
    return app


def _template(brief_text: str) -> dict:
    found = re.findall(r'~{4,}json\n(.*?)\n~{4,}', brief_text, flags=re.DOTALL)
    assert found, brief_text[-400:]
    report = json.loads(found[-1])
    report.update({'notions_travaillees': ['rendements journaliers'], 'erreurs_observees': [], 'a_retravailler': [],
                   'resume': 'Séance de correction du mini-projet.'})
    evaluation = report['evaluation']
    evaluation['commentaire'] = 'Grille lue critère par critère.'
    for entry in evaluation.get('criteres', []) + evaluation.get('questions', []):
        entry['ok'] = True
    return report


def _selectbox(app: AppTest, label: str):
    found = [box for box in app.selectbox if box.label == label]
    assert found, (label, [box.label for box in app.selectbox])
    return found[0]


def _brief_codes(app: AppTest) -> list[str]:
    return [str(code.value) for code in app.code if str(code.value).startswith('# Brief de séance')]


def _build_brief(app: AppTest) -> str:
    mode = _selectbox(app, 'Mode').value
    _click(app, 'Construire le brief')
    codes = [code for code in _brief_codes(app) if f'— mode {mode} —' in code.splitlines()[0]]
    assert codes, _texts(app)[:500]                     # the builder's brief, in the selected mode
    assert app.get('download_button')
    return codes[-1]


def _paste_report(app: AppTest, report: dict) -> AppTest:
    area = [a for a in app.text_area if a.label == 'Rapport JSON']
    area[0].input('Voici le rapport :\n```json\n' + json.dumps(report, ensure_ascii=False) + '\n```\n')
    return _click(app, 'Importer le rapport')


def test_project_rendu_brief_and_reports_up_to_validation(ui_env: Path) -> None:
    app = _app(qa='aujourdhui')
    _hand_in_prj_m01(app)
    _click(app, 'Préparer la correction (Professeur IA)')
    assert [h.value for h in app.header] == ['Professeur IA']
    assert _selectbox(app, 'Mode').value == 'correction'
    assert any(i.value.startswith('Correction ou soutenance attendue') for i in app.info)   # correction flow first
    assert any(m.value.startswith('Correction attendue : PRJ-M01') for m in app.markdown)
    brief_text = _build_brief(app)
    assert 'cible PRJ-M01' in brief_text and 'https://example.invalid/PRJ-M01.ipynb' in brief_text
    _paste_report(app, {'format': 'qa-rapport'})
    assert any(e.value.startswith('Rapport refusé :') for e in app.error)
    _paste_report(app, _template(brief_text))
    done = [s.value for s in app.success]
    assert any('correction de PRJ-M01 enregistrée (source : Professeur IA)' in v for v in done), done
    # the defence
    _goto(app, qa='projets', p='PRJ-M01')
    assert 'Grille : 100 % (Professeur IA) ; critères obligatoires : oui.' in _texts(app)
    _click(app, 'Préparer la soutenance (Professeur IA)')
    assert _selectbox(app, 'Mode').value == 'soutenance'
    brief_text = _build_brief(app)
    _paste_report(app, _template(brief_text))
    assert any('soutenance de PRJ-M01 enregistrée' in s.value for s in app.success)
    assert any(c.value.startswith('Notions : rendements journaliers') for c in app.caption)   # latest tutor note
    _goto(app, qa='projets', p='PRJ-M01')
    text = _texts(app)
    assert 'Validé le' in text and 'Soutenance : 100 % (Professeur IA), 3 question(s) notée(s)' in text
    assert all(button.disabled for button in app.button if button.label in ('Enregistrer (en cours)',
                                                                            'Rendre pour correction'))
    board = _goto(app, qa='tableau')
    frames = [frame.value for frame in board.dataframe]
    projects = [frame for frame in frames if 'Soutenance' in frame.columns]
    assert projects and list(projects[0]['Statut']) == ['validé']


def test_professor_route_for_a_correction_shows_the_correction_flow_first(ui_env: Path) -> None:
    app = _app(qa='professeur', mode='correction')
    assert not _errors(app), _errors(app)
    subheaders = [h.value for h in app.subheader]
    assert '1. Choisis le chapitre et ce que tu veux faire' not in subheaders     # no cours session here
    assert 'Colle le rapport de correction' in subheaders
    assert subheaders.index('Construire un brief') < subheaders.index('Colle le rapport de correction')
    assert any(i.value.startswith('Correction ou soutenance attendue') for i in app.info)
    _click(app, 'Séance de cours avec le professeur')
    assert '1. Choisis le chapitre et ce que tu veux faire' in [h.value for h in app.subheader]


def test_professor_simple_session_follows_the_route(ui_env: Path) -> None:
    app = _app(qa='professeur', m='MATH-101', c='MATH-101.C1', s='S2', mode='cours')
    assert not _errors(app), _errors(app)
    assert _selectbox(app, 'Chapitre').value == 'MATH-101.C1'
    assert any(c.value.startswith('# Brief de séance Quant Academy — mode cours — MATH-101 — MATH-101.C1')
               for c in app.code)
    _click(app, 'Retour : Leçon')
    assert app.query_params['qa'] in ('chapitre', ['chapitre'])
    assert app.query_params['s'] in ('S2', ['S2'])                                # back to the same section


def test_correction_by_a_named_person(ui_env: Path) -> None:
    app = _app(qa='aujourdhui')
    _hand_in_prj_m01(app)
    _goto(app, qa='professeur')
    assert 'Grille de PRJ-M01' in _texts(app)
    for box in app.checkbox:
        box.check()
    _click(app, 'Enregistrer la correction')
    assert 'Indique le nom de la personne qui corrige.' in [w.value for w in app.warning]
    names = [t for t in app.text_input if t.label == 'Nom de la personne qui corrige']
    names[0].input('Claire Martin')
    _click(app, 'Enregistrer la correction')
    assert any('source : personne nommée, Claire Martin' in s.value for s in app.success), app.success
    # the oral, graded question by question
    kind = [r for r in app.radio if r.label == 'Type de correction'][0]
    kind.set_value('oral')
    app.run()
    questions = [box for box in app.selectbox if box.label[:2] in ('1.', '2.', '3.')]
    assert len(questions) == 3
    names = [t for t in app.text_input if t.label == 'Nom de la personne qui corrige']
    names[0].input('Claire Martin')
    _click(app, 'Enregistrer la correction')
    assert 'Aucune question notée.' in [w.value for w in app.warning]
    for box in [box for box in app.selectbox if box.label[:2] in ('1.', '2.', '3.')]:
        box.set_value('oui')
    names = [t for t in app.text_input if t.label == 'Nom de la personne qui corrige']
    names[0].input('Claire Martin')
    _click(app, 'Enregistrer la correction')
    assert any('Claire Martin' in s.value for s in app.success)
    _goto(app, qa='projets', p='PRJ-M01')
    assert 'Soutenance : 100 % (personne nommée)' in _texts(app)


def test_named_person_grades_the_written_part_of_an_exam(ui_env: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv('QA_LOCAL_DURABLE', '1')
    app = _app(qa='aujourdhui')
    _click(app, "M'inscrire")
    _goto(app, qa='evaluation', e='MATH-101.EXAM')
    _click(app, "Commencer l'épreuve")
    _click(app, 'Confirmer le début')
    written = [area for area in app.text_area if area.label != 'Reçu du lab (facultatif)']
    assert written, [area.label for area in app.text_area]
    written[0].input('(1 - t/100)(1 + t/100) = 1 - t^2/10^4 < 1 : la perte vaut t^2/100 %.')
    _click(app, 'Rendre la copie')
    [box for box in app.checkbox if box.label.startswith('Je déclare')][0].check()
    _click(app, 'Confirmer la remise')
    # the auto-graded parts were left empty: the exam is already refused, so the written part is not
    # listed as pending (brief.pending_targets); the route of the correction screen names it (cible)
    assert [i.value for i in app.info if i.value.startswith('Correction en attente')]
    _click(app, 'Préparer la correction (Professeur IA)')
    assert [h.value for h in app.header] == ['Professeur IA']
    cible = app.query_params['cible']
    attempt_id = cible[-1] if isinstance(cible, list) else cible
    assert _selectbox(app, 'Mode').value == 'correction'
    target = _selectbox(app, 'Cible')
    assert 'Examen de module MATH-101.EXAM' in str(target.value) or \
        target.format_func(target.value).startswith('Examen de module MATH-101.EXAM')
    assert any('la perte vaut t^2/100' in str(code.value) for code in app.code)      # frozen answer, verbatim
    criteria = [box for box in app.checkbox]
    assert len(criteria) == 4
    for box in criteria:
        box.check()
    [t for t in app.text_input if t.label == 'Nom de la personne qui corrige'][0].input('Paul Durand')
    _click(app, 'Enregistrer la correction')
    assert any('source : personne nommée, Paul Durand' in s.value for s in app.success), [s.value for s in app.success]
    _goto(app, qa='evaluation', m='MATH-101', e='MATH-101.EXAM', a=attempt_id)
    assert not [i.value for i in app.info if i.value.startswith('Correction en attente')]


def test_dashboard_keeps_the_three_counts_apart(ui_env: Path) -> None:
    app = _app(qa='aujourdhui')
    _click(app, "M'inscrire")
    _goto(app, qa='chapitre', m='MATH-101', c='MATH-101.C1')
    app.text_input[0].input('32')
    _click(app, 'Vérifier')
    _click(app, "J'ai étudié cette section")
    _goto(app, qa='tableau')
    assert not [w.value for w in app.warning if 'Section indisponible' in w.value]
    assert 'Quant Academy — Student Dashboard : 0/5 premiers domaines diagnostiqués' in [s.value for s in app.subheader]
    assert [m.label for m in app.metric][-3:] == ['Étudiés', 'Compris', 'Validés']
    assert [m.value for m in app.metric][-3:] == ['0', '0', '0']
    progress = [frame.value for frame in app.dataframe if 'Prochaine étape' in frame.value.columns][0]
    assert set(progress['Score']) == {'non évalué'}
    cells = [str(value).strip() for frame in app.dataframe for value in frame.value.to_numpy().ravel()]
    assert '0 %' not in cells
    assert set(progress['Statut']) == {'en cours'}                 # one section read: nothing is proven
    assert 'estimation' in [c.value for c in app.caption]


def test_backup_export_import_and_no_reset(ui_env: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    from academy import paths
    from academy.store.store import open_store

    app = _app(qa='aujourdhui')
    _click(app, "M'inscrire")
    _goto(app, qa='sauvegarde')
    labels = _labels(app)
    assert not [label for label in labels if re.search(r'zéro|réinitialis|effacer|supprimer', label, re.I)]
    assert 'Pas de remise à zéro' in _texts(app)
    sync = [b for b in app.button if b.label == 'Synchroniser']
    assert sync and sync[0].disabled                                           # no replica configured
    assert 'create table if not exists' in _codes(app).lower() and 'academy_events' in _codes(app)
    assert [d.label for d in app.get('download_button')] == ['Télécharger la progression (JSON)']
    data = open_store({}, data_dir=ui_env, use_dotenv=False).export_json(now=datetime.now(timezone.utc))
    # another device: an empty store elsewhere
    other = tmp_path / 'other'
    other.mkdir()
    monkeypatch.setattr(paths, 'DATA_DIR', other)
    fresh = _app(qa='sauvegarde')
    _click(fresh, 'Importer le fichier')
    assert "Choisis un fichier avant d'importer." in [w.value for w in fresh.warning]
    fresh.get('file_uploader')[0].set_value(('mauvais.json', b'{"format": "autre"}', 'application/json'))
    _click(fresh, 'Importer le fichier')
    assert any(e.value.startswith('Import refusé :') for e in fresh.error)
    fresh.get('file_uploader')[0].set_value(('progression.json', data, 'application/json'))
    _click(fresh, 'Importer le fichier')
    assert any(s.value.startswith('Import terminé : 1 ajouté(s), 0 déjà présent(s)') for s in fresh.success), \
        [s.value for s in fresh.success]
    _goto(fresh, qa='aujourdhui')
    assert "M'inscrire" not in _labels(fresh)                                   # the enrolment came with the file


def test_every_screen_renders_with_a_fixture_store(ui_env: Path) -> None:
    app = _app(qa='aujourdhui')
    _click(app, "M'inscrire")
    _goto(app, qa='chapitre', m='MATH-101', c='MATH-101.C1')
    app.text_input[0].input('32')
    _click(app, 'Vérifier')
    _click(app, "J'ai étudié cette section")
    _goto(app, qa='exercices', m='MATH-101', x='MATH-101.C1.E01/1')
    app.text_input[0].input('7')
    _click(app, 'Valider ma réponse')
    _goto(app, qa='lab', l=LAB)
    _paste_receipt(app, _receipt(LAB, 0, 2, 15, ('rendement attendu : 0.05',)))
    _hand_in_prj_m01(app)
    for route in ROUTES:
        _goto(app, **route)
        assert app.header or app.subheader, route
        assert not [w.value for w in app.warning if 'Section indisponible' in w.value], route


def test_my_screens_render_on_the_real_content_tree(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    from academy import paths
    from academy.store import store
    from academy.ui import state

    data = tmp_path / 'data'
    data.mkdir()
    monkeypatch.setattr(paths, 'DATA_DIR', data)
    monkeypatch.setattr(store, '_load_dotenv', lambda: None)
    monkeypatch.delenv('QA_DATA_DIR', raising=False)
    # The app's own cached loader, before the clock starts: TIMEOUT bounds the screens, and reading the whole
    # catalogue takes longer with each new course (40 s for 1 025 chapters).
    curriculum = state.load_curriculum()
    routes: list[dict[str, str]] = [{'qa': 'lab'}, {'qa': 'projets'}, {'qa': 'tableau'}, {'qa': 'professeur'},
                                    {'qa': 'sauvegarde'}]
    labs = [lab for module in curriculum.modules.values() for chapter in module.chapitres for lab in chapter.labs]
    if labs:
        routes.append({'qa': 'lab', 'l': labs[0].id})
    for project_id in list(curriculum.projects)[:3]:
        routes.append({'qa': 'projets', 'p': project_id})
    dossier = next((m.id for m in curriculum.modules.values() if m.evaluation == 'dossier'), None)
    if dossier is not None:
        routes.append({'qa': 'projets', 'p': f'{dossier}.DOSSIER'})
    for route in routes:
        app = _app(**route)
        assert not _errors(app), (route, _errors(app))
        assert not [w.value for w in app.warning if 'Section indisponible' in w.value], route


def test_ui_never_imports_the_lab_runner() -> None:
    # academy.lab.runner starts child processes: the app reads lab_run events and receipts only (§8)
    for path in sorted(UI_DIR.rglob('*.py')):
        tree = ast.parse(path.read_text(encoding='utf-8'))
        for node in ast.walk(tree):
            names: list[str] = []
            if isinstance(node, ast.Import):
                names = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                names = [node.module] + [f'{node.module}.{alias.name}' for alias in node.names]
            assert not any(name == 'academy.lab' or name.startswith('academy.lab.') for name in names), path


# =================================================================================================
# Defects found by the browser review (review-ui-e2e): each test failed before its fix.
# =================================================================================================

def _answer_paper_right(app: AppTest, root: Path) -> None:
    """Type the right answer of every part of the open paper (fixture items: no code part)."""
    from academy.engine import content

    curriculum = content.load_curriculum(root)
    attempt = app.session_state['qa_state'].open_attempt
    assert attempt is not None
    for entry in attempt.paper.items:
        item = curriculum.item(entry.item_id)
        for part in item.parts:
            key = f'qa_w_evaluation_f_{item.id}_{part.id or "0"}_{attempt.attempt_id}'
            if part.type == 'qcm':
                app.radio(key=key).set_value(next(i for i, choice in enumerate(part.choix) if choice.correct))
            else:
                app.text_input(key=key).input(part.reponse if part.reponse is not None else part.acceptees[0])


def test_a_solution_is_shown_once(ui_env: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # The loader copies the solution of an atomic item into its single part: the exercise screen and
    # a released correction showed it twice (two blocks, two "Solution" expanders).
    import shutil

    from academy import paths
    from academy.engine import content

    root = tmp_path / 'content'
    shutil.copytree(FIXTURE_CONTENT, root)
    quiz = root / 'modules' / 'MATH-101' / 'C1' / 'quiz.toml'          # the fixture bank is too small for 8
    text = quiz.read_text(encoding='utf-8')
    assert 'n_questions = 8' in text
    quiz.write_text(text.replace('n_questions = 8', 'n_questions = 4'), encoding='utf-8')
    monkeypatch.setattr(paths, 'CONTENT_DIR', root)
    curriculum = content.load_curriculum(root)
    monkeypatch.setenv('QA_LOCAL_DURABLE', '1')
    app = _app(qa='aujourdhui')
    _click(app, "M'inscrire")
    _goto(app, qa='exercices', m='MATH-101', x='MATH-101.C1.E01/1')
    app.text_input[0].input('9/4')
    _click(app, 'Valider ma réponse')
    assert 'Correct.' in [s.value for s in app.success]
    _click(app, 'Voir la solution')
    solution = curriculum.item('MATH-101.C1.E01/1').solution
    assert [m.value for m in app.markdown].count(solution) == 1
    # chapter quiz, every answer right: the correction is released, one solution per item
    _goto(app, qa='evaluation', m='MATH-101', c='MATH-101.C1', e='MATH-101.C1.QUIZ')
    _click(app, "Commencer l'épreuve")
    _click(app, 'Confirmer le début')
    attempt = app.session_state['qa_state'].open_attempt
    _answer_paper_right(app, root)
    _click(app, 'Rendre la copie')
    [box for box in app.checkbox if box.label.startswith('Je déclare')][0].check()
    _click(app, 'Confirmer la remise')
    assert 'Copie rendue.' in [s.value for s in app.success]
    item_ids = [entry.item_id for entry in attempt.paper.items]
    with_solution = [curriculum.item(item_id).solution for item_id in item_ids if curriculum.item(item_id).solution]
    assert with_solution
    assert len([e for e in app.expander if e.label == 'Solution']) == len(with_solution)
    shown = [m.value for m in app.markdown]
    for text in set(with_solution):
        assert shown.count(text) == with_solution.count(text), text


def test_read_only_store_keeps_lessons_reachable_from_the_module(ui_env: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # The chapter and exercise screens show their content on a read-only store (W.readable), but the
    # module page disabled its "Leçon" and "Exercices" buttons on gate.ok: no way to reach them.
    from academy.store import store

    def no_client(url: str, key: str) -> object:
        raise RuntimeError('pas de réseau dans les tests')

    monkeypatch.setenv('QA_LOCAL_DURABLE', '1')
    app = _app(qa='aujourdhui')
    _click(app, "M'inscrire")                                    # enrolled while writable
    monkeypatch.setattr(store, 'create_supabase_client', no_client)
    monkeypatch.setenv('SUPABASE_URL', 'https://example.invalid')
    monkeypatch.setenv('SUPABASE_KEY', 'cle-de-test')
    module = _app(qa='module', m='MATH-101')
    assert not _errors(module)
    assert any('Lecture seule' in e.value for e in module.error)
    for label in ('Leçon', 'Exercices'):
        found = [button for button in module.button if button.label == label]
        assert found and not any(button.disabled for button in found), label
    _click(module, 'Leçon')
    assert module.query_params['qa'] in ('chapitre', ['chapitre'])
    assert "J'ai étudié cette section" in _labels(module)
    assert all(b.disabled for b in module.button if b.label == "J'ai étudié cette section")


def test_backup_status_cells_are_not_cut(ui_env: Path) -> None:
    # The store flags were an st.dataframe: a long path or reason was cut with an ellipsis.
    app = _app(qa='sauvegarde')
    assert not _errors(app)
    tables = app.get('table')
    assert len(tables) == 1
    assert str(ui_env) in str(tables[0].value.to_string())       # whole path, in a wrapping table
    assert not [frame for frame in app.dataframe if 'Indicateur' in list(frame.value.columns)]


def test_month_spans_never_read_1_a_1() -> None:
    from academy.ui import texts as T

    assert T.fmt_months(1, 1) == '1'
    assert T.fmt_months(1, 12) == '1 à 12'
    for template in (T.CURSUS_MODULE_LINE, T.MODULE_FIELDS, T.PRJ_LINE, T.PRJ_FIELDS):
        assert '{mois}' in template and '{debut}' not in template, template


def test_cursus_and_projects_show_single_months(ui_env: Path) -> None:
    for route in ({'qa': 'cursus'}, {'qa': 'projets'}, {'qa': 'projets', 'p': 'PRJ-M01'}, {'qa': 'module', 'm': 'MATH-101'}):
        app = _app(**route)
        assert not _errors(app), route
        text = _texts(app)
        assert not re.search(r'\b(\d+) à \1\b', text), (route, re.findall(r'.{30}\b(\d+) à \1\b', text))


def test_state_survives_a_code_reload(ui_env: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # Streamlit unloads every module of the repository when one of its .py files changes (git pull,
    # in-place redeploy). The cached curriculum and store held instances of the old classes and the
    # reloaded reducer ignored them: the app forgot the enrolment and offered "M'inscrire" again.
    import sys

    monkeypatch.setenv('QA_LOCAL_DURABLE', '1')
    monkeypatch.setenv('QA_DATA_DIR', str(ui_env))
    app = _app(qa='aujourdhui')
    _click(app, "M'inscrire")
    assert "M'inscrire" not in _labels(app)
    saved = {name: module for name, module in sys.modules.items() if name == 'academy' or name.startswith('academy.')}
    try:
        for name in saved:                                       # what Streamlit's file watcher does
            del sys.modules[name]
        from academy import paths
        from academy.store import store

        paths.CONTENT_DIR = FIXTURE_CONTENT                      # fresh modules: patch them again
        paths.DATA_DIR = ui_env
        store._load_dotenv = lambda: None
        again = _app(qa='aujourdhui')
        assert not _errors(again), _errors(again)
        assert "M'inscrire" not in _labels(again)
        assert [h.value for h in again.header] == ["Aujourd'hui"]
    finally:
        for name in [n for n in sys.modules if n == 'academy' or n.startswith('academy.')]:
            del sys.modules[name]
        sys.modules.update(saved)


def test_exam_paper_shows_the_exam_lab_statement_and_status(ui_env: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # SPEC §8: during the attempt the paper shows the exam lab's status. The statement of an exam lab
    # is shown nowhere else (the lab screen shows its runs only, `lab start` defers to the paper),
    # but the paper only said "lance python -m academy.lab check …".
    monkeypatch.setenv('QA_LOCAL_DURABLE', '1')
    app = _app(qa='aujourdhui')
    _click(app, "M'inscrire")
    _goto(app, qa='evaluation', m='MATH-101', e='MATH-101.EXAM')
    _click(app, "Commencer l'épreuve")
    _click(app, 'Confirmer le début')
    assert len(app.get('form')) == 1
    assert 'Énoncé du lab MATH-101.X.L01' in [e.label for e in app.expander]
    assert any('Complète le fichier pour calculer `rendement`' in m.value for m in app.markdown)
    assert any(c.value.startswith('Aucune exécution de ce lab connue') for c in app.caption)
    assert CORRIGE_LINE not in _codes(app) + _texts(app)                         # never the corrige
    area = [a for a in app.text_area if a.label == 'Reçu du lab (facultatif)']
    area[0].input(_receipt('MATH-101.X.L01', 2, 2, 0))
    _click(app, 'Enregistrer')                       # "Enregistrer" used to drop a pasted receipt silently
    assert 'Reçu du lab enregistré.' in [s.value for s in app.success]
    assert [h.value for h in app.header] == ['Examen de module — MATH-101.EXAM']
    status = [c.value for c in app.caption if 'exécution(s) connue(s)' in c.value]
    assert status and '2/2 tests passés' in status[0], [c.value for c in app.caption]
    assert any(c.value.startswith('Une exécution de cette période passe tous les tests') for c in app.caption)
    _click(app, 'Enregistrer')                       # the field keeps the receipt: no second event
    assert 'Ce reçu est déjà enregistré : rien à ajouter.' in [i.value for i in app.info]
    assert [e.kind for e in app.session_state['qa_events']].count('lab_run') == 1


def test_a_refused_receipt_at_hand_in_keeps_the_copy_open(ui_env: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # LABUI-03: on "Confirmer la remise" a truncated receipt was dropped behind "Copie rendue." and
    # the code part was graded 'vide'; the refusal also read "Reçu illisible : reçu illisible : …"
    monkeypatch.setenv('QA_LOCAL_DURABLE', '1')
    app = _app(qa='aujourdhui')
    _click(app, "M'inscrire")
    _goto(app, qa='evaluation', m='MATH-101', e='MATH-101.EXAM')
    _click(app, "Commencer l'épreuve")
    _click(app, 'Confirmer le début')
    area = [a for a in app.text_area if a.label == 'Reçu du lab (facultatif)']
    good = _receipt('MATH-101.X.L01', 2, 2, 0)
    area[0].input(good[:-30])
    _click(app, 'Rendre la copie')
    _click(app, 'Confirmer la remise')
    errors = [e.value for e in app.error]
    assert any("La copie n'est pas rendue" in e and e.startswith('Reçu refusé : ') for e in errors), errors
    assert not any(e.lower().count('reçu illisible') > 1 for e in errors)
    assert 'Copie rendue.' not in [s.value for s in app.success]
    kinds = [e.kind for e in app.session_state['qa_events']]
    assert 'attempt_submitted' not in kinds and 'lab_run' not in kinds
    assert [h.value for h in app.header] == ['Examen de module — MATH-101.EXAM'] and len(app.get('form')) == 1
    # the corrected receipt: stored, then the copy is handed in
    [a for a in app.text_area if a.label == 'Reçu du lab (facultatif)'][0].input(good)
    if 'Confirmer la remise' not in _labels(app):
        _click(app, 'Rendre la copie')
    _click(app, 'Confirmer la remise')
    assert 'Copie rendue.' in [s.value for s in app.success]
    kinds = [e.kind for e in app.session_state['qa_events']]
    assert kinds.count('lab_run') == 1 and kinds.count('attempt_submitted') == 1


def test_drill_down_screens_lead_back_to_their_area(ui_env: Path) -> None:
    # LABUI-06: on a drill-down screen "Cursus" is shown selected and choosing it fires no change
    app = _app(qa='aujourdhui')
    _click(app, "M'inscrire")
    _goto(app, qa='cursus')
    cursus_header = [h.value for h in app.header]
    assert "Retour à l'écran Cursus" not in _labels(app)            # top-level screens need no such button
    for route in ({'qa': 'lab', 'm': 'MATH-101', 'c': 'MATH-101.C1', 'l': LAB}, {'qa': 'module', 'm': 'MATH-101'}):
        _goto(app, **route)
        assert [h.value for h in app.header] != cursus_header
        _click(app, "Retour à l'écran Cursus")
        assert [h.value for h in app.header] == cursus_header and app.query_params['qa'] == 'cursus'
    # lessons and their exercises belong to Cours (DECISIONS.md item 5)
    for route in ({'qa': 'chapitre', 'm': 'MATH-101', 'c': 'MATH-101.C1'},
                  {'qa': 'exercices', 'm': 'MATH-101', 'c': 'MATH-101.C1'},
                  {'qa': 'evaluation', 'm': 'MATH-101', 'c': 'MATH-101.C1', 'e': 'MATH-101.C1.QUIZ'}):
        _goto(app, **route)
        assert [h.value for h in app.header] != ['Cours']
        _click(app, "Retour à l'écran Cours")
        assert [h.value for h in app.header] == ['Cours'] and app.query_params['qa'] == 'cours'


@NO_HOST
def test_app_py_has_the_two_spec_hunks_and_untouched_nav_icons() -> None:
    # SPEC §9.1: app.py gets "Quant Academy" as the LAST radio entry and one dispatch branch; NAV_ICONS
    # stays untouched. The icons are mapped by index, so the 16 icons keep their 16 pages, and the
    # entries after them (Lexique, Académie, Quant Academy) have none.
    source = (REPO_ROOT / 'app.py').read_text(encoding='utf-8')
    start = source.index('const NAV_ICONS = [')
    body = source[start:source.index('\n  ];', start)]
    entries = [line.strip() for line in body.splitlines()[1:] if line.strip() and not line.strip().startswith('//')]
    assert all(entry.startswith("'<") for entry in entries), entries             # no null placeholder
    options: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == 'radio'
                and isinstance(node.func.value, ast.Attribute) and node.func.value.attr == 'sidebar'):
            options = [element.value for element in node.args[1].elts]            # type: ignore[attr-defined]
    assert options[-3:] == ['📚 Lexique', 'Académie', 'Quant Academy']
    assert len(entries) == options.index('📚 Lexique') == 16
    assert 'if (i >= NAV_ICONS.length) return;' in source
    assert source.rstrip().endswith('elif page == "Quant Academy":\n    from academy.ui import render_academy\n'
                                    '    render_academy(embedded=True)')
