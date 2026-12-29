from __future__ import annotations

# Coding Lab (SPEC §8, §3.5, §11.5): academy/lab/runner.py, academy/lab/_child.py and the command
# line academy/lab/__main__.py (also reached through `python -m academy lab …`).
#
# - every corrige.py passes its tests.py and every depart.py fails it, for the labs of the fixture
#   tree AND for whatever labs exist in the real content tree when the suite runs;
# - timeout (the child and what it started are killed), input() refused, sys.exit() in the student
#   file reported with the runner alive, accented output under -X utf8;
# - `check` prints a receipt with and without a replica (FakeSupabase), and when the store is
#   read-only or the replica unreachable;
# - the linter runs labs and python blocks through the runner with the same verdicts.
#
# Every work file lives under tmp_path (isolated_paths): nothing is written to travail/,
# academy/data/ or data/, and nothing under data/ is executed.

import ast
import re
import shutil
import subprocess
import sys
import time
from collections.abc import Iterator
from datetime import datetime, timedelta
from pathlib import Path
from types import SimpleNamespace

import pytest

from academy import paths
from academy.engine import rules
from academy.engine.content import load_curriculum
from academy.engine.model import is_id
from academy.lab import runner
from academy.lab.runner import LabError, LabResult
from academy.store import store as store_module
from academy.store.events import Event, make_receipt, parse_receipt, validate_event
from academy.store.store import open_store
from academy.tools import donnees
from fakes import FakeSupabase

REPO_ROOT = Path(__file__).resolve().parents[2]
FIXTURE_CONTENT = Path(__file__).resolve().parent / 'fixtures' / 'content'
LAB_DIR = REPO_ROOT / 'academy' / 'lab'
LAB_FILES = ('depart.py', 'tests.py', 'corrige.py')
FIXTURE_LAB = 'MATH-101.C1.L01'
FIXTURE_EXAM_LAB = 'MATH-101.X.L01'
SPY_CSV = 'date,prix\n2025-01-02,1.5\n2025-01-03,1.75\n'
RECEIPT_RE = re.compile(r'^QA2\.\S+$', re.MULTILINE)

TWO_TESTS = '''
def test_valeur(m):
    assert m.x == 1, "x doit valoir 1."

def test_affichage(sortie):
    assert "été" in sortie, "Le script doit afficher « été »."
'''


# --- Labs of the fixture tree and of the real tree ----------------------------------------------------

def _lab_dirs(root: Path) -> list[tuple[str, Path]]:
    modules = root / 'modules'
    if not modules.is_dir():
        return []
    found = []
    for directory in sorted(list(modules.glob('*/C*/L*')) + list(modules.glob('*/X/L*'))):
        lab_id = '.'.join(directory.relative_to(modules).parts)
        if directory.is_dir() and is_id('lab', lab_id):
            found.append((lab_id, directory))
    return found


LAB_CASES = [pytest.param(label, root, lab_id, directory, id=f'{label}:{lab_id}')
             for label, root in (('fixture', FIXTURE_CONTENT), ('reel', Path(paths.CONTENT_DIR)))
             for lab_id, directory in _lab_dirs(root)]


@pytest.fixture(scope='module', autouse=True)
def forget_validate_attribute() -> Iterator[None]:
    """As in test_content_lint.py: once this module is done, drop `validate` from the academy.tools
    namespace, so that a later test simulating an absent linter (sys.modules entry None) still sees
    `from academy.tools import validate` fail on Python 3.11, whatever the test order."""
    yield
    import academy.tools as tools_package
    if 'validate' in vars(tools_package):
        delattr(tools_package, 'validate')


def _data_names(directory: Path) -> list[str]:
    listing = directory / 'donnees.txt'
    if not listing.is_file():
        return []
    return [line.strip() for line in listing.read_text(encoding='utf-8').split('\n') if line.strip()]


def _run_lab_file(root: Path, lab_id: str, directory: Path, name: str, work: Path) -> LabResult:
    """Copy one file of the lab as the student's work file in `work` and run tests.py on it."""
    (work / 'donnees').mkdir(parents=True, exist_ok=True)
    for data_name in _data_names(directory):
        source = root / 'data' / data_name
        if source.is_file():
            shutil.copyfile(source, work / 'donnees' / data_name)
    student = work / f'{lab_id}.py'
    shutil.copyfile(directory / name, student)
    return runner.run_tests(student, directory / 'tests.py', cwd=work, lab_id=lab_id)


def test_both_trees_have_labs() -> None:
    labels = {case.values[0] for case in LAB_CASES}
    assert 'fixture' in labels
    assert len([case for case in LAB_CASES if case.values[0] == 'fixture']) == 2


@pytest.mark.parametrize('label, root, lab_id, directory', LAB_CASES)
def test_corrige_passes_and_depart_fails(label: str, root: Path, lab_id: str, directory: Path,
                                         tmp_path: Path) -> None:
    missing = [name for name in LAB_FILES if not (directory / name).is_file()]
    if missing:
        pytest.skip(f'{lab_id} : fichiers absents {missing} (rapportés par le linter, E040)')
    unpublished = donnees.absentes(_data_names(directory), root / 'data')
    if unpublished:
        pytest.skip(f'{lab_id} : {unpublished[0].nom} n\'est pas publié avec le dépôt (python -m academy.tools.donnees)')
    expected_total = runner.count_tests(directory / 'tests.py')
    corrige = _run_lab_file(root, lab_id, directory, 'corrige.py', tmp_path / 'corrige')
    assert not corrige.timed_out, corrige.failures
    assert corrige.total == expected_total >= 1
    assert corrige.passed == corrige.total and corrige.failures == () and corrige.ok, corrige.failures
    assert corrige.erreur == ''
    depart = _run_lab_file(root, lab_id, directory, 'depart.py', tmp_path / 'depart')
    assert not depart.timed_out, depart.failures
    assert depart.total == expected_total
    assert depart.passed < depart.total and not depart.ok
    assert len(depart.failures) == depart.total - depart.passed
    for failure in depart.failures:
        assert failure.startswith('test_') and ' : ' in failure
        assert 'Traceback' not in failure and '_child.py' not in failure


# --- Child behaviour (run_tests) --------------------------------------------------------------------------

@pytest.fixture
def lab_files(tmp_path: Path) -> SimpleNamespace:
    work = tmp_path / 'travail'
    work.mkdir()
    tests = tmp_path / 'tests.py'
    tests.write_text(TWO_TESTS, encoding='utf-8')

    def run(code: str, *, tests_code: str | None = None, timeout_s: float = rules.LAB_TIMEOUT_S) -> LabResult:
        student = work / f'{FIXTURE_LAB}.py'
        student.write_text(code, encoding='utf-8')
        tests_file = tests
        if tests_code is not None:
            tests_file = tmp_path / 'autres_tests.py'
            tests_file.write_text(tests_code, encoding='utf-8')
        return runner.run_tests(student, tests_file, cwd=work, lab_id=FIXTURE_LAB, timeout_s=timeout_s)

    return SimpleNamespace(work=work, tests=tests, run=run)


def test_passing_file(lab_files: SimpleNamespace) -> None:
    result = lab_files.run('x = 1\nprint("été")\n')
    assert (result.passed, result.total, result.failures, result.timed_out) == (2, 2, (), False)
    assert result.ok and result.erreur == '' and result.sortie == 'été\n'
    assert result.lab_id == FIXTURE_LAB
    assert re.fullmatch(r'[0-9a-f]{64}', result.source_sha256)
    assert 0 <= result.duration_s < rules.LAB_TIMEOUT_S


def test_failing_assertion_message_is_kept(lab_files: SimpleNamespace) -> None:
    result = lab_files.run('x = 2\nprint("été")\n')
    assert (result.passed, result.total) == (1, 2)
    assert result.failures == ('test_valeur : x doit valoir 1.',)


def test_timeout_kills_the_child(lab_files: SimpleNamespace) -> None:
    begin = time.monotonic()
    result = lab_files.run('x = 1\nwhile True:\n    pass\n', timeout_s=1.0)
    elapsed = time.monotonic() - begin
    assert result.timed_out and not result.ok
    assert (result.passed, result.total) == (0, 2)
    assert len(result.failures) == 2 and all('délai de 1 s dépassé' in text for text in result.failures)
    assert elapsed < 1.0 + rules.LAB_KILL_GRACE_S + 3.0


@pytest.mark.skipif(not sys.platform.startswith('linux'), reason='lecture de /proc (Linux)')
@pytest.mark.parametrize('ending', ['while True:\n    pass\n', 'x = 1\nprint("été")\n'],
                         ids=['boucle', 'fin_normale'])
def test_no_process_started_by_the_student_survives(lab_files: SimpleNamespace, ending: str) -> None:
    code = ('import subprocess, sys\n'
            'p = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"],\n'
            '                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)\n'
            'with open("pid.txt", "w", encoding="utf-8") as f:\n'
            '    f.write(str(p.pid))\n' + ending)
    result = lab_files.run(code, timeout_s=1.5)
    assert result.timed_out == ending.startswith('while')
    pid = int((lab_files.work / 'pid.txt').read_text(encoding='utf-8'))
    deadline = time.monotonic() + 5.0
    while True:
        status = Path(f'/proc/{pid}/status')
        try:
            state = next((line for line in status.read_text(encoding='utf-8').splitlines()
                          if line.startswith('State:')), '')
        except OSError:
            break                                   # gone
        if '\tZ' in state or 'zombie' in state:
            break                                   # killed, waiting to be reaped
        assert time.monotonic() < deadline, f'processus {pid} encore vivant : {state}'
        time.sleep(0.1)


def test_input_is_refused(lab_files: SimpleNamespace) -> None:
    begin = time.monotonic()
    result = lab_files.run('x = int(input("x ? "))\nprint("été")\n')
    assert time.monotonic() - begin < rules.LAB_TIMEOUT_S
    assert not result.timed_out and (result.passed, result.total) == (0, 2)
    assert 'input() est interdit' in result.erreur and '(ligne 1 de ton fichier)' in result.erreur
    assert all('input() est interdit' in text for text in result.failures)


@pytest.mark.parametrize('stop', ['import sys\nsys.exit(3)\n', 'exit()\n', 'raise SystemExit("fin")\n',
                                  'import sys\nsys.exit()\n'])
def test_sys_exit_is_reported_and_the_runner_survives(lab_files: SimpleNamespace, stop: str) -> None:
    result = lab_files.run('x = 1\nprint("été")\n' + stop)
    # The child went on after the student's SystemExit: it ran (and failed) every test, then reported.
    assert not result.timed_out and result.total == 2 and result.passed == 0
    assert 'sys.exit' in result.erreur and "s'est arrêté sans résultat" not in result.erreur
    assert all('SystemExit' in text for text in result.failures)
    assert result.sortie == 'été\n'
    assert lab_files.run('x = 1\nprint("été")\n').ok           # the next run works as usual


def test_sys_exit_inside_a_tested_function(lab_files: SimpleNamespace) -> None:
    tests = TWO_TESTS + '\ndef test_fonction(m):\n    assert m.f() == 2, "f() doit renvoyer 2."\n'
    result = lab_files.run('import sys\nx = 1\nprint("été")\ndef f():\n    sys.exit(1)\n', tests_code=tests)
    assert (result.passed, result.total) == (2, 3)
    assert result.failures[0].startswith('test_fonction : SystemExit')


def test_accented_output_under_utf8_mode(lab_files: SimpleNamespace, monkeypatch: pytest.MonkeyPatch) -> None:
    # A hostile parent environment: the child must still run in UTF-8 mode (-X utf8).
    monkeypatch.setenv('PYTHONIOENCODING', 'ascii')
    monkeypatch.setenv('PYTHONUTF8', '0')
    monkeypatch.setenv('LC_ALL', 'C')
    texte = 'Rendement : 5,00 % — été, œuvre, « ü », 10 €'
    code = (f'import sys\nmode = sys.flags.utf8_mode\nx = 1\nprint({texte!r})\n'
            'with open("sortie.txt", "w") as f:\n    f.write("été")\n')
    tests = ('def test_mode(m):\n    assert m.mode == 1, "mode UTF-8 attendu."\n\n'
             f'def test_texte(sortie):\n    assert {texte!r} in sortie, "texte accentué attendu."\n\n'
             'def test_message(m):\n    assert m.x == 2, "Le résultat doit être « 5,00 % » — été."\n')
    result = lab_files.run(code, tests_code=tests)
    assert (result.passed, result.total) == (2, 3)
    assert result.failures == ('test_message : Le résultat doit être « 5,00 % » — été.',)
    assert result.sortie == texte + '\n'
    assert (lab_files.work / 'sortie.txt').read_bytes() == 'été'.encode('utf-8')


def test_exception_in_student_file_fails_every_test(lab_files: SimpleNamespace) -> None:
    result = lab_files.run('x = 1\ny = 1 / 0\nprint("été")\n')
    assert (result.passed, result.total) == (0, 2)
    assert result.erreur == 'ZeroDivisionError : division by zero (ligne 2 de ton fichier)'
    assert result.failures == tuple(f'{name} : {result.erreur}' for name in ('test_valeur', 'test_affichage'))


def test_syntax_error_in_student_file(lab_files: SimpleNamespace) -> None:
    result = lab_files.run('x = (1\n')
    assert result.total == 2 and result.passed == 0
    assert result.erreur.startswith('SyntaxError') and 'ligne 1 de ton fichier' in result.erreur


def test_missing_name_gets_a_french_message(lab_files: SimpleNamespace) -> None:
    result = lab_files.run('y = 1\nprint("été")\n')
    assert result.failures == ("test_valeur : « x » n'est pas défini dans ton fichier (nom absent ou mal "
                               'orthographié)',)


def test_file_not_utf8(lab_files: SimpleNamespace) -> None:
    student = lab_files.work / f'{FIXTURE_LAB}.py'
    student.write_bytes('x = 1\nprint("été")\n'.encode('latin-1'))
    result = runner.run_tests(student, lab_files.tests, cwd=lab_files.work, lab_id=FIXTURE_LAB)
    assert result.total == 2 and result.passed == 0 and 'UTF-8' in result.erreur


def test_student_closing_stdout_does_not_lose_the_report(lab_files: SimpleNamespace) -> None:
    result = lab_files.run('import os, sys\nx = 1\nprint("été")\nsys.stdout.close()\nos.close(1)\n')
    assert result.ok and result.sortie == 'été\n'


def test_os_exit_counts_every_test_as_failed(lab_files: SimpleNamespace) -> None:
    result = lab_files.run('import os\nos._exit(0)\n')
    assert (result.passed, result.total, result.timed_out) == (0, 2, False)
    assert all("s'est arrêté sans résultat" in text for text in result.failures)


def test_forged_result_line_is_ignored(lab_files: SimpleNamespace) -> None:
    forged = runner.RESULT_MARK + '{"passed": 9, "total": 9, "failures": []}'
    result = lab_files.run(f'import os\nx = 2\nos.write(1, {forged!r}.encode() + b"\\n")\n')
    assert (result.passed, result.total) == (0, 2)


def test_tests_file_problems(lab_files: SimpleNamespace) -> None:
    broken = lab_files.run('x = 1\n', tests_code='def test_a(m):\n    assert m.x == (1\n')
    assert (broken.passed, broken.total) == (0, 0) and not broken.ok
    assert broken.failures[0].startswith('tests.py : SyntaxError') and 'de tests.py' in broken.failures[0]
    odd = lab_files.run('x = 1\n', tests_code='def test_a(m, autre):\n    pass\n\ndef test_b(m, *args, **kw):\n'
                                               '    assert m.x == 1\n')
    assert (odd.passed, odd.total) == (1, 2)
    assert 'paramètre inconnu « autre »' in odd.failures[0]


def test_child_works_in_the_work_directory_and_without_secrets(lab_files: SimpleNamespace,
                                                               monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv('SUPABASE_KEY', 'secret-de-test')
    (lab_files.work / 'donnees').mkdir()
    (lab_files.work / 'donnees' / 'valeur.txt').write_text('1', encoding='utf-8')
    code = ('import os\nwith open(os.path.join("donnees", "valeur.txt"), encoding="utf-8") as f:\n'
            '    x = int(f.read())\ncle = os.environ.get("SUPABASE_KEY")\nprint("été")\n')
    tests = TWO_TESTS + '\ndef test_secret(m):\n    assert m.cle is None, "secret visible."\n'
    assert lab_files.run(code, tests_code=tests).ok


def test_run_tests_errors(tmp_path: Path) -> None:
    tests = tmp_path / 'tests.py'
    tests.write_text(TWO_TESTS, encoding='utf-8')
    with pytest.raises(LabError):
        runner.run_tests(tmp_path / 'absent.py', tests, cwd=tmp_path)
    student = tmp_path / 'eleve.py'
    student.write_text('x = 1\n', encoding='utf-8')
    with pytest.raises(LabError):
        runner.run_tests(student, tmp_path / 'absent_tests.py', cwd=tmp_path)
    with pytest.raises(LabError):
        runner.run_tests(student, tests, cwd=tmp_path / 'absent')


def test_child_path_and_spec_constructor() -> None:
    assert runner.CHILD_PATH == Path(runner.__file__).with_name('_child.py') and runner.CHILD_PATH.is_file()
    result = LabResult('INFO-101.C2.L01', 1, 2, ('test_a : non',), 'a' * 64, 0.5, False)
    assert result.erreur == '' and result.sortie == '' and not result.ok
    assert LabResult('INFO-101.C2.L01', 2, 2, (), 'a' * 64, 0.5, False).ok
    assert not LabResult('INFO-101.C2.L01', 0, 0, (), 'a' * 64, 0.5, False).ok
    source = (LAB_DIR / '_child.py').read_text(encoding='utf-8')
    assert f"RESULT_MARK = {runner.RESULT_MARK!r}" in source


# --- start / check / result_event (API) ---------------------------------------------------------------

@pytest.fixture
def lab_content(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A copy of the fixture tree, with the data file its chapter lab lists, as paths.CONTENT_DIR."""
    content = tmp_path / 'contenu'
    shutil.copytree(FIXTURE_CONTENT, content)
    (content / 'data' / 'spy_2025.csv').write_text(SPY_CSV, encoding='utf-8')
    monkeypatch.setattr(paths, 'CONTENT_DIR', content)
    monkeypatch.setattr(paths, 'CONTENT_DATA_DIR', content / 'data')
    return content


@pytest.fixture
def lab_env(isolated_paths: SimpleNamespace, lab_content: Path, monkeypatch: pytest.MonkeyPatch) -> SimpleNamespace:
    monkeypatch.setattr(store_module, '_load_dotenv', lambda: None)       # never read a developer's .env
    return SimpleNamespace(content=lab_content, work=isolated_paths.work_dir, data=isolated_paths.data_dir,
                           curriculum=load_curriculum(lab_content))


def _solve(env: SimpleNamespace, lab_id: str = FIXTURE_LAB) -> Path:
    target = runner.work_file(lab_id)
    lab = env.curriculum.lab(lab_id)
    shutil.copyfile(Path(lab.directory) / 'corrige.py', target)
    return target


def test_work_file_and_ids(isolated_paths: SimpleNamespace, tmp_path: Path) -> None:
    assert runner.work_file('INFO-101.C2.L01') == isolated_paths.work_dir / 'INFO-101.C2.L01.py'
    assert runner.work_file(' info-101.x.l02 ', tmp_path) == tmp_path / 'INFO-101.X.L02.py'
    for bad in ('../x', 'INFO-101.C2', '', 'INFO-101.C2.L01/../../x', 'INFO-101.C2.L1'):
        with pytest.raises(LabError):
            runner.work_file(bad)


def test_start_copies_and_never_overwrites(lab_env: SimpleNamespace) -> None:
    path = runner.start(lab_env.curriculum, FIXTURE_LAB)
    lab = lab_env.curriculum.lab(FIXTURE_LAB)
    assert path == lab_env.work / f'{FIXTURE_LAB}.py'
    assert path.read_text(encoding='utf-8') == (Path(lab.directory) / 'depart.py').read_text(encoding='utf-8')
    assert (lab_env.work / 'donnees' / 'spy_2025.csv').read_text(encoding='utf-8') == SPY_CSV
    path.write_text('# mon travail\n', encoding='utf-8')
    report = runner.prepare(lab_env.curriculum, FIXTURE_LAB.lower())
    assert report.lab_id == FIXTURE_LAB and not report.created and report.path == path
    assert path.read_text(encoding='utf-8') == '# mon travail\n'
    assert report.data_copied == () and report.data_missing == ()


def test_start_reports_missing_data_and_unknown_labs(lab_env: SimpleNamespace) -> None:
    (lab_env.content / 'data' / 'spy_2025.csv').unlink()
    report = runner.prepare(lab_env.curriculum, FIXTURE_LAB)
    assert report.created and report.data_missing == ('spy_2025.csv',)
    with pytest.raises(LabError, match='lab inconnu'):
        runner.start(lab_env.curriculum, 'MATH-101.C9.L09')


def test_check_runs_the_work_file(lab_env: SimpleNamespace) -> None:
    with pytest.raises(LabError, match='start'):
        runner.check(lab_env.curriculum, FIXTURE_LAB)
    runner.start(lab_env.curriculum, FIXTURE_LAB)
    failing = runner.check(lab_env.curriculum, FIXTURE_LAB)
    assert failing.lab_id == FIXTURE_LAB and (failing.passed, failing.total) == (1, 2)
    _solve(lab_env)
    (lab_env.work / 'donnees' / 'spy_2025.csv').unlink()
    passing = runner.check(lab_env.curriculum, FIXTURE_LAB.lower())
    assert passing.ok and passing.lab_id == FIXTURE_LAB
    assert (lab_env.work / 'donnees' / 'spy_2025.csv').is_file()               # copied again by check


def test_check_refuses_to_run_without_the_lab_data(lab_env: SimpleNamespace,
                                                  capsys: pytest.CaptureFixture[str]) -> None:
    """A data file missing from content/data and from travail/donnees: no run, no lab_run recorded."""
    runner.start(lab_env.curriculum, FIXTURE_LAB)
    _solve(lab_env)
    (lab_env.content / 'data' / 'spy_2025.csv').unlink()
    (lab_env.work / 'donnees' / 'spy_2025.csv').unlink()
    with pytest.raises(LabError, match='données absentes du contenu : spy_2025.csv'):
        runner.check(lab_env.curriculum, FIXTURE_LAB)
    assert _lab_main(['check', FIXTURE_LAB]) == 1
    captured = capsys.readouterr()
    assert 'spy_2025.csv' in captured.err and 'Reçu' not in captured.out
    assert open_store(use_dotenv=False).load() == []
    # the copy already in travail/donnees is enough: the student's own data is kept
    (lab_env.work / 'donnees' / 'spy_2025.csv').write_text(SPY_CSV, encoding='utf-8')
    assert runner.check(lab_env.curriculum, FIXTURE_LAB).ok


def test_result_event_and_receipt(now: datetime) -> None:
    long_failures = tuple(f'test_{n} : ' + 'é' * 400 + '\x00' for n in range(30))
    result = LabResult(FIXTURE_LAB, 2, 32, long_failures, 'b' * 64, 1.23456, False)
    event = runner.result_event(result, now)
    validate_event(event)
    assert event.kind == 'lab_run' and event.ref_id == FIXTURE_LAB and event.module_id == 'MATH-101'
    payload = event.payload
    assert payload['passed'] == 2 and payload['total'] == 32 and payload['origine'] == 'local'
    assert payload['source_sha256'] == 'b' * 64 and payload['duration_s'] == 1.235
    assert len(payload['failures']) == rules.LAB_FAILURES_MAX                  # type: ignore[arg-type]
    assert all(len(text) <= rules.LAB_FAILURE_MAX_CHARS and '\x00' not in text
               for text in payload['failures'])                                # type: ignore[union-attr]
    assert runner.result_event(result, now).event_id != event.event_id
    assert parse_receipt(make_receipt(event)) == event
    recu = runner.with_origine(event, 'recu')
    assert recu.payload['origine'] == 'recu' and recu.event_id == event.event_id and recu.ts == event.ts
    validate_event(recu)
    exam = runner.result_event(LabResult('INFO-101.X.L02', 1, 1, (), 'c' * 64, 0.1, False), now, origine='recu')
    assert exam.module_id == 'INFO-101' and exam.payload['origine'] == 'recu'


def test_lab_status(now: datetime) -> None:
    def run(minute: int, passed: int, total: int, lab_id: str = FIXTURE_LAB) -> Event:
        return runner.result_event(LabResult(lab_id, passed, total, (), 'd' * 64, 0.1, False),
                                   now + timedelta(minutes=minute))

    # Given out of order: the status follows the time of the runs (ts, then event_id).
    events = [run(4, 1, 2), run(2, 1, 2), run(1, 0, 2), run(3, 2, 2), run(0, 2, 2, FIXTURE_EXAM_LAB)]
    status = runner.lab_status(events, FIXTURE_LAB)
    assert (status.runs, status.passed, status.first_pass_run) == (4, True, 3)
    assert (status.best_passed, status.best_total) == (2, 2)
    empty = runner.lab_status([], FIXTURE_LAB)
    assert (empty.runs, empty.passed, empty.first_pass_run) == (0, False, None)


# --- run_snippet (linter rule E051) -------------------------------------------------------------------

def test_run_snippet(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    data = tmp_path / 'data'
    data.mkdir()
    (data / 'cours.csv').write_text('date,prix\n2025-01-02,1.5\n', encoding='utf-8')
    monkeypatch.setattr(paths, 'CONTENT_DATA_DIR', data)
    ok, out = runner.run_snippet('print(open("cours.csv", encoding="utf-8").read().split()[1])\nprint("été")\n')
    assert ok and out == '2025-01-02,1.5\nété\n'
    assert runner.run_snippet('print("avant")\nraise ValueError("non")\n') == (False, 'avant\n')
    assert runner.run_snippet('input()\n')[0] is False
    begin = time.monotonic()
    assert runner.run_snippet('while True:\n    pass\n', timeout_s=1.0) == (False, '')
    assert time.monotonic() - begin < 1.0 + rules.LAB_KILL_GRACE_S + 3.0


# --- Command line ---------------------------------------------------------------------------------------

def _lab_main(argv: list[str]) -> int:
    from academy.lab.__main__ import main
    return main(argv)


def _receipt(out: str) -> str:
    found = RECEIPT_RE.findall(out)
    assert len(found) == 1, out
    return found[0]


def _with_replica(monkeypatch: pytest.MonkeyPatch, *, passcode: bool = True) -> FakeSupabase:
    fake = FakeSupabase()
    monkeypatch.setattr(store_module, 'create_supabase_client', lambda url, key: fake)
    monkeypatch.setenv('SUPABASE_URL', 'https://exemple.supabase.co')
    monkeypatch.setenv('SUPABASE_KEY', 'cle')
    if passcode:
        monkeypatch.setenv('QA_PASSCODE', 'code')
    return fake


def test_cli_usage(lab_env: SimpleNamespace, capsys: pytest.CaptureFixture[str]) -> None:
    assert _lab_main([]) == 2
    assert _lab_main(['inconnue']) == 2 and 'Commande inconnue' in capsys.readouterr().err
    assert _lab_main(['--help']) == 0 and 'start LAB' in capsys.readouterr().out
    assert _lab_main(['start']) == 2 and _lab_main(['check', 'a', 'b']) == 2
    assert _lab_main(['list', 'pas-un-module']) == 2


def test_cli_closed_pipe_and_ctrl_c_are_not_unexpected_errors(lab_env: SimpleNamespace,
                                                              monkeypatch: pytest.MonkeyPatch,
                                                              capsys: pytest.CaptureFixture[str]) -> None:
    """LABUI-05: `lab list | head -1` is no 'Erreur inattendue', Ctrl+C prints a French line (rc 130)."""
    import signal

    from academy.lab import __main__ as lab_cli

    def closed_pipe(_args: object) -> int:
        raise BrokenPipeError(32, 'Broken pipe')

    def ctrl_c(_args: object) -> int:
        signal.raise_signal(signal.SIGINT)
        return 0

    before = signal.getsignal(signal.SIGINT)
    monkeypatch.setitem(lab_cli.COMMANDS, 'list', closed_pipe)
    assert _lab_main(['list']) == 1
    assert 'Erreur inattendue' not in capsys.readouterr().err
    monkeypatch.setitem(lab_cli.COMMANDS, 'list', ctrl_c)
    assert _lab_main(['list']) == 130
    err = capsys.readouterr().err
    assert 'Interrompu' in err and 'Traceback' not in err and 'Erreur inattendue' not in err
    assert signal.getsignal(signal.SIGINT) is before                   # the handler is put back


def test_cli_start(lab_env: SimpleNamespace, capsys: pytest.CaptureFixture[str]) -> None:
    assert _lab_main(['start', FIXTURE_LAB.lower()]) == 0
    out = capsys.readouterr().out
    path = lab_env.work / f'{FIXTURE_LAB}.py'
    assert f'Fichier créé : {path}' in out and 'Énoncé :' in out and 'Complète le fichier' in out
    assert f'check {FIXTURE_LAB}' in out and 'spy_2025.csv' in out
    path.write_text('# mon travail\n', encoding='utf-8')
    assert _lab_main(['start', FIXTURE_LAB]) == 0
    assert "existe déjà ; il n'est pas modifié" in capsys.readouterr().out
    assert path.read_text(encoding='utf-8') == '# mon travail\n'


def test_cli_start_exam_lab_hides_the_statement(lab_env: SimpleNamespace, capsys: pytest.CaptureFixture[str]) -> None:
    assert _lab_main(['start', FIXTURE_EXAM_LAB]) == 0
    out = capsys.readouterr().out
    assert "Lab d'examen" in out and 'Énoncé :' not in out and 'Complète le fichier' not in out
    assert (lab_env.work / f'{FIXTURE_EXAM_LAB}.py').is_file()


def test_cli_start_errors(lab_env: SimpleNamespace, capsys: pytest.CaptureFixture[str]) -> None:
    assert _lab_main(['start', 'MATH-101.C9.L09']) == 1
    assert 'Lab inconnu' in capsys.readouterr().err
    assert _lab_main(['start', '../../x']) == 1
    assert 'Identifiant de lab invalide' in capsys.readouterr().err
    assert sorted(path.name for path in lab_env.work.iterdir()) == []
    (lab_env.content / 'data' / 'spy_2025.csv').unlink()
    assert _lab_main(['start', FIXTURE_LAB]) == 1
    assert 'Données absentes du contenu : spy_2025.csv' in capsys.readouterr().err
    assert (lab_env.work / f'{FIXTURE_LAB}.py').is_file()


def test_cli_check_without_replica(lab_env: SimpleNamespace, capsys: pytest.CaptureFixture[str]) -> None:
    assert _lab_main(['check', FIXTURE_LAB]) == 1
    assert 'start' in capsys.readouterr().err
    assert _lab_main(['start', FIXTURE_LAB]) == 0
    capsys.readouterr()
    assert _lab_main(['check', FIXTURE_LAB]) == 1                     # depart.py fails
    out = capsys.readouterr().out
    assert 'Résultat : 1/2 tests réussis' in out
    assert '  - test_rendement : rendement doit être un nombre décimal (float).' in out
    assert 'non infalsifiable' in out and 'Aucune réplique Supabase' in out
    assert f'stockage local ({lab_env.data / "progress.db"})' in out      # never academy/data/
    failing = parse_receipt(_receipt(out))
    _solve(lab_env)
    assert _lab_main(['check', FIXTURE_LAB]) == 0
    out = capsys.readouterr().out
    assert 'Résultat : 2/2 tests réussis' in out and 'Tous les tests passent.' in out
    passing = parse_receipt(_receipt(out))
    assert passing.payload['passed'] == passing.payload['total'] == 2
    assert passing.payload['origine'] == 'local' and passing.ref_id == FIXTURE_LAB
    assert passing.event_id != failing.event_id
    stored = open_store(use_dotenv=False).load()
    assert stored == sorted([failing, passing], key=lambda event: (event.ts, event.event_id))


def test_cli_check_with_replica(lab_env: SimpleNamespace, monkeypatch: pytest.MonkeyPatch,
                                capsys: pytest.CaptureFixture[str]) -> None:
    fake = _with_replica(monkeypatch)
    runner.start(lab_env.curriculum, FIXTURE_LAB)
    _solve(lab_env)
    assert _lab_main(['check', FIXTURE_LAB]) == 0
    out = capsys.readouterr().out
    assert 'envoyée à Supabase' in out and 'non infalsifiable' in out
    event = parse_receipt(_receipt(out))
    assert [row['event_id'] for row in fake.rows()] == [event.event_id]
    assert open_store(use_dotenv=False).load() == [event]


def test_cli_check_replica_unreachable(lab_env: SimpleNamespace, monkeypatch: pytest.MonkeyPatch,
                                       capsys: pytest.CaptureFixture[str]) -> None:
    fake = _with_replica(monkeypatch)
    fake.outage()
    runner.start(lab_env.curriculum, FIXTURE_LAB)
    assert _lab_main(['check', FIXTURE_LAB]) == 1
    out = capsys.readouterr().out
    assert 'envoi à Supabase impossible' in out and 'python -m academy sync' in out
    event = parse_receipt(_receipt(out))
    assert event.payload['origine'] == 'local' and fake.rows() == []
    local = open_store(use_dotenv=False)
    assert [item.event_id for item in local.local.unsynced(local.user_id)] == [event.event_id]


def test_cli_check_read_only_store_still_prints_the_receipt(lab_env: SimpleNamespace, monkeypatch: pytest.MonkeyPatch,
                                                           capsys: pytest.CaptureFixture[str]) -> None:
    fake = _with_replica(monkeypatch, passcode=False)
    runner.start(lab_env.curriculum, FIXTURE_LAB)
    _solve(lab_env)
    assert _lab_main(['check', FIXTURE_LAB]) == 0
    out = capsys.readouterr().out
    assert 'Exécution non enregistrée' in out and 'QA_PASSCODE' in out
    event = parse_receipt(_receipt(out))
    assert event.payload['origine'] == 'recu' and event.payload['passed'] == 2
    assert fake.rows() == [] and open_store(use_dotenv=False).load() == []


def test_cli_check_unreadable_store_still_prints_the_receipt(lab_env: SimpleNamespace, monkeypatch: pytest.MonkeyPatch,
                                                            capsys: pytest.CaptureFixture[str]) -> None:
    def broken(*args: object, **kwargs: object) -> object:
        raise store_module.StoreError('stockage local inaccessible (test)')

    monkeypatch.setattr(store_module, 'open_store', broken)
    runner.start(lab_env.curriculum, FIXTURE_LAB)
    assert _lab_main(['check', FIXTURE_LAB]) == 1
    out = capsys.readouterr().out
    assert 'Exécution non enregistrée' in out
    assert parse_receipt(_receipt(out)).payload['origine'] == 'recu'


def test_cli_check_reports_timeouts_and_student_errors(lab_env: SimpleNamespace, monkeypatch: pytest.MonkeyPatch,
                                                      capsys: pytest.CaptureFixture[str]) -> None:
    path = runner.start(lab_env.curriculum, FIXTURE_LAB)
    path.write_text('import sys\nprint("ligne été")\nsys.exit(2)\n', encoding='utf-8')
    assert _lab_main(['check', FIXTURE_LAB]) == 1
    out = capsys.readouterr().out
    assert "Ton script s'arrête sur une erreur : SystemExit" in out and '  | ligne été' in out
    assert parse_receipt(_receipt(out)).payload['passed'] == 0
    monkeypatch.setattr(rules, 'LAB_TIMEOUT_S', 1.0)                   # read by the CLI at call time
    path.write_text('while True:\n    pass\n', encoding='utf-8')
    assert _lab_main(['check', FIXTURE_LAB]) == 1
    out = capsys.readouterr().out
    assert 'Ton script a été arrêté : délai de 1 s dépassé' in out
    assert parse_receipt(_receipt(out)).payload['total'] == 2


def test_cli_list(lab_env: SimpleNamespace, capsys: pytest.CaptureFixture[str]) -> None:
    assert _lab_main(['list']) == 0
    out = capsys.readouterr().out
    assert f'{FIXTURE_LAB}  non commencé' in out and "[lab d'examen]" in out
    runner.start(lab_env.curriculum, FIXTURE_LAB)
    assert _lab_main(['list', 'math-101']) == 0
    assert 'commencé (fichier créé, aucune exécution enregistrée)' in capsys.readouterr().out
    assert _lab_main(['check', FIXTURE_LAB]) == 1
    _solve(lab_env)
    assert _lab_main(['check', FIXTURE_LAB]) == 0
    capsys.readouterr()
    assert _lab_main(['list', 'MATH-101']) == 0
    assert 'réussi (à la 2e exécution ; 2 exécution(s) en tout)' in capsys.readouterr().out
    assert _lab_main(['list', 'FIN-101']) == 1
    assert 'Aucun lab pour le module FIN-101' in capsys.readouterr().err


def test_academy_main_dispatches_lab(lab_env: SimpleNamespace, capsys: pytest.CaptureFixture[str]) -> None:
    from academy.__main__ import main
    assert main(['lab', 'start', FIXTURE_LAB]) == 0                  # returns, never raises SystemExit
    capsys.readouterr()
    assert main(['lab', 'check', FIXTURE_LAB]) == 1
    assert 'non infalsifiable' in capsys.readouterr().out
    assert main(['lab', 'list']) == 0
    assert main(['lab']) == 2


def test_module_entry_points_run_as_scripts() -> None:
    # Commands that touch neither the store nor travail/.
    for command in ([sys.executable, '-X', 'utf8', '-m', 'academy.lab', '--help'],
                    [sys.executable, '-X', 'utf8', '-m', 'academy', 'lab', '--help']):
        done = subprocess.run(command, cwd=str(REPO_ROOT), capture_output=True, text=True, encoding='utf-8',
                              timeout=60, stdin=subprocess.DEVNULL)
        assert done.returncode == 0, done.stderr
        assert 'python -m academy.lab start LAB' in done.stdout
    done = subprocess.run([sys.executable, '-X', 'utf8', '-m', 'academy.lab'], cwd=str(REPO_ROOT), capture_output=True,
                          text=True, encoding='utf-8', timeout=60, stdin=subprocess.DEVNULL)
    assert done.returncode == 2 and 'Coding Lab' in done.stderr


# --- Linter integration ---------------------------------------------------------------------------------

def test_linter_uses_the_runner(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    from academy.tools import validate
    assert validate._lab_runner() is runner
    calls: list[str] = []
    real_run_tests, real_run_snippet = runner.run_tests, runner.run_snippet

    def spy_tests(*args: object, **kwargs: object) -> LabResult:
        calls.append('run_tests')
        return real_run_tests(*args, **kwargs)                                  # type: ignore[arg-type]

    def spy_snippet(*args: object, **kwargs: object) -> tuple[bool, str]:
        calls.append('run_snippet')
        return real_run_snippet(*args, **kwargs)                                # type: ignore[arg-type]

    monkeypatch.setattr(runner, 'run_tests', spy_tests)
    monkeypatch.setattr(runner, 'run_snippet', spy_snippet)
    (tmp_path / 'donnees').mkdir()
    student = tmp_path / f'{FIXTURE_LAB}.py'
    lab_dir = FIXTURE_CONTENT / 'modules' / 'MATH-101' / 'C1' / 'L01'
    shutil.copyfile(lab_dir / 'corrige.py', student)
    outcome = validate.run_lab_tests(student, lab_dir / 'tests.py', cwd=tmp_path, lab_id=FIXTURE_LAB)
    assert (outcome.passed, outcome.total, outcome.timed_out) == (2, 2, False)
    data = tmp_path / 'data'
    data.mkdir()
    monkeypatch.setattr(paths, 'CONTENT_DATA_DIR', data)
    assert validate.run_python_block('print("été")', cwd=data) == (True, 'été\n', '')
    assert calls == ['run_tests', 'run_snippet']


def _lint_verdicts(root: Path) -> list[tuple[str, str, int]]:
    from academy.tools import validate
    return sorted((issue.code, issue.path, issue.line) for issue in validate.validate(root, execute=True))


def test_linter_verdicts_are_the_same_without_the_runner(lab_content: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    lab_dir = lab_content / 'modules' / 'MATH-101' / 'C1' / 'L01'
    shutil.copyfile(lab_dir / 'corrige.py', lab_dir / 'depart.py')       # E040: depart.py passes
    exam_dir = lab_content / 'modules' / 'MATH-101' / 'X' / 'L01'
    shutil.copyfile(exam_dir / 'depart.py', exam_dir / 'corrige.py')     # E040: corrige.py fails
    with_runner = _lint_verdicts(lab_content)
    assert ('E040', 'modules/MATH-101/C1/L01/depart.py', 0) in with_runner
    assert ('E040', 'modules/MATH-101/X/L01/corrige.py', 0) in with_runner
    import academy.lab
    monkeypatch.setitem(sys.modules, 'academy.lab.runner', None)       # type: ignore[arg-type]
    monkeypatch.delattr(academy.lab, 'runner', raising=False)
    from academy.tools import validate
    assert validate._lab_runner() is None
    assert _lint_verdicts(lab_content) == with_runner


# --- Hygiene of academy/lab (§0) --------------------------------------------------------------------------

LAB_SOURCES = sorted(LAB_DIR.glob('*.py'))


@pytest.mark.parametrize('path', LAB_SOURCES, ids=lambda path: path.name)
def test_lab_sources_follow_the_conventions(path: Path) -> None:
    text = path.read_text(encoding='utf-8')
    assert text.split('\n', 1)[0] == 'from __future__ import annotations'
    assert 'NotImplementedError' not in text and 'utcnow' not in text
    tree = ast.parse(text)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [alias.name for alias in node.names] if isinstance(node, ast.Import) else [node.module or '']
            assert not any(name.split('.')[0] in ('streamlit', 'app') for name in names), names
        if isinstance(node, ast.ExceptHandler):
            assert node.type is not None, f'{path.name}:{node.lineno}: except nu'
            caught = ast.unparse(node.type)
            assert 'BaseException' not in caught, f'{path.name}:{node.lineno}'
            if 'SystemExit' in caught:
                assert path.name in ('_child.py', 'epreuve.py', 'terminal.py') and caught == '(Exception, SystemExit)', f'{path.name}:{node.lineno}'
        if isinstance(node, ast.Call):
            func = node.func
            name = func.id if isinstance(func, ast.Name) else func.attr if isinstance(func, ast.Attribute) else ''
            assert name not in ('eval', 'exec', 'compile') or isinstance(func, ast.Attribute), f'{path.name}:{node.lineno}'
            if name in ('open', 'fdopen', 'read_text', 'write_text'):
                mode = next((arg.value for arg in node.args[1:2] if isinstance(arg, ast.Constant)), '')
                if 'b' not in str(mode):
                    assert any(keyword.arg == 'encoding' for keyword in node.keywords), f'{path.name}:{node.lineno}'


def test_child_uses_the_standard_library_only() -> None:
    tree = ast.parse((LAB_DIR / '_child.py').read_text(encoding='utf-8'))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            modules = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            modules = [node.module or '']
        else:
            continue
        for module in modules:
            top = module.split('.')[0]
            assert top == '__future__' or top in sys.stdlib_module_names, module


def test_no_praise_words_in_lab_messages() -> None:
    from academy.tools import validate
    for path in LAB_SOURCES:
        for node in ast.walk(ast.parse(path.read_text(encoding='utf-8'))):
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                assert not validate.flattery_hits(node.value), (path.name, node.value)



def test_installation_runs_a_lab_by_hand_from_travail() -> None:
    # LABUI-08: a lab reads donnees/… relative to travail/ (check runs it there); `python travail/<lab>.py`
    # from the repository root fails on every data lab while `lab check` passes
    guide = (REPO_ROOT / 'docs' / 'quant_academy' / 'INSTALLATION.md').read_text(encoding='utf-8')
    assert not re.search(r'python3? travail[/\\]', guide)
    assert re.search(r'cd travail\s*\n\s*python3? [A-Z]+-\d{3}\.C\d+\.L\d{2}\.py', guide)
