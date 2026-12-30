from __future__ import annotations

# Coding Lab runner (SPEC §8): start, check, run_tests, run_snippet.
#
# Code is executed in exactly two places, both outside the Streamlit app (SPEC §0): this package
# (the student's local command line) and academy/tools (linter rules E040 and E051, through this
# module). Student code always runs in a child Python process (`-X utf8`, stdin closed, a timeout,
# its own process group on POSIX so that a killed run leaves nothing behind); the child is
# academy/lab/_child.py, which reports one JSON line.
#
# Public API (§8 signatures, plus additions documented below):
#   LabResult, CHILD_PATH, work_file, start, run_tests, check, result_event, run_snippet;
#   additions: LabError, LabResult.erreur/.sortie/.ok, StartReport, prepare, copy_data, count_tests,
#   with_origine, LabStatus, lab_status, RESULT_MARK, DATA_SUBDIR, unpublished_help.
# Paths come from academy.paths at call time (never from the current directory). Never imports
# Streamlit; never runs anything under data/.

import ast
import hashlib
import json
import os
import shutil
import signal
import subprocess
import sys
import time
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, replace
from datetime import datetime
from pathlib import Path
from typing import Literal

from academy import paths
from academy.engine import rules
from academy.engine.model import Curriculum, Lab, is_id, module_of_id
from academy.store.events import Event, new_event, new_event_id
from academy.tools import donnees

CHILD_PATH: Path = Path(__file__).with_name('_child.py')
RESULT_MARK = 'QA-LAB-RESULTAT '          # must equal _child.RESULT_MARK
DATA_SUBDIR = 'donnees'                    # travail/donnees/ (§3.5)
# Never handed to student code: the child needs none of the academy's secrets.
_HIDDEN_ENV = ('SUPABASE_URL', 'SUPABASE_KEY', 'QA_PASSCODE')


class LabError(Exception):
    """A lab command cannot run (unknown lab, missing work file, bad id); carries a French .message."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


@dataclass(frozen=True)
class LabResult:
    lab_id: str
    passed: int
    total: int
    failures: tuple[str, ...]
    source_sha256: str
    duration_s: float
    timed_out: bool
    # Additions (defaults keep the §8 constructor valid): the exception that stopped the student
    # file ('' when it ran to the end) and the start of its standard output, for `lab check`.
    erreur: str = ''
    sortie: str = ''

    @property
    def ok(self) -> bool:
        """True for a passing run: passed == total > 0 (§8)."""
        return self.total > 0 and self.passed == self.total and not self.timed_out


@dataclass(frozen=True)
class StartReport:
    lab_id: str                    # canonical id
    path: Path                     # the student's work file
    created: bool                  # False: the file existed and was left untouched
    data_copied: tuple[str, ...]   # names copied (or refreshed) into <workdir>/donnees/
    data_missing: tuple[str, ...]  # names listed in donnees.txt but absent from content/data/


@dataclass(frozen=True)
class LabStatus:
    lab_id: str
    runs: int                      # lab_run events of this lab
    passed: bool                   # at least one run with passed == total > 0
    first_pass_run: int | None     # 1-based rank of the first passing run
    best_passed: int
    best_total: int


# --- Ids and paths --------------------------------------------------------------------------------

def _clean_id(lab_id: str) -> str:
    """Canonical lab id ('info-101.c2.l01' accepted); LabError for anything that is not a lab id
    (the id becomes a file name: nothing like '../x' may get through)."""
    text = lab_id.strip().upper() if isinstance(lab_id, str) else ''
    if not is_id('lab', text):
        raise LabError(f'identifiant de lab invalide : {lab_id!r} (exemple : INFO-101.C2.L01 ou INFO-101.X.L01)')
    return text


def work_file(lab_id: str, workdir: Path | None = None) -> Path:
    """Path of the student's file for a lab: <workdir>/<lab_id>.py (default paths.WORK_DIR)."""
    base = Path(workdir) if workdir is not None else Path(paths.WORK_DIR)
    return base / f'{_clean_id(lab_id)}.py'


def _lab(curriculum: Curriculum, lab_id: str) -> Lab:
    try:
        return curriculum.lab(lab_id)
    except KeyError:
        raise LabError(f'lab inconnu : {lab_id} (liste des labs : python -m academy.lab list)') from None


def _data_source_dir(curriculum: Curriculum) -> Path:
    return Path(curriculum.root) / 'data'


def copy_data(curriculum: Curriculum, lab: Lab, workdir: Path, *,
              refresh: bool = True) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Copy the files of donnees.txt from content/data/ to <workdir>/donnees/.

    An absent copy is created; with `refresh`, a copy whose bytes differ from content/data/ is
    replaced (data files are reference copies, not student work). Return (copied, missing)."""
    source_dir = _data_source_dir(curriculum)
    target_dir = Path(workdir) / DATA_SUBDIR
    copied: list[str] = []
    missing: list[str] = []
    for name in lab.donnees:
        source = source_dir / name
        # Plain file names only (the loader already refuses others): nothing is read or written
        # outside content/data/ and <workdir>/donnees/.
        if Path(name).name != name or name in ('', '.', '..') or not source.is_file():
            missing.append(name)
            continue
        target = target_dir / name
        if target.is_file() and (not refresh or target.read_bytes() == source.read_bytes()):
            continue
        target_dir.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        copied.append(name)
    return tuple(copied), tuple(missing)


def unpublished_help(curriculum: Curriculum, names: Iterable[str]) -> dict[str, str]:
    """{file name: French text, why it is missing and what to type} for the missing files that the project may not
    redistribute (data/non_publiees.toml). Any other missing file is a content defect and is not in the result."""
    try:
        found = donnees.absentes(names, _data_source_dir(curriculum))
    except donnees.DonneesError:
        return {}
    return {donnee.nom: donnees.explication(donnee) for donnee in found}


def prepare(curriculum: Curriculum, lab_id: str, workdir: Path | None = None) -> StartReport:
    """`start` with a report: create the work file from depart.py unless it exists (never
    overwritten, exclusive creation), then copy the data files."""
    lab_id = _clean_id(lab_id)
    lab = _lab(curriculum, lab_id)
    base = Path(workdir) if workdir is not None else Path(paths.WORK_DIR)
    target = work_file(lab_id, base)
    depart = Path(lab.directory) / 'depart.py'
    if not depart.is_file():
        raise LabError(f'contenu incomplet : depart.py absent pour le lab {lab_id}')
    created = False
    try:
        base.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            text = depart.read_text(encoding='utf-8')
            try:
                with open(target, 'x', encoding='utf-8', newline='') as handle:
                    handle.write(text)
                created = True
            except FileExistsError:
                created = False
        copied, missing = copy_data(curriculum, lab, base, refresh=True)
    except OSError as exc:
        raise LabError(f'écriture impossible dans {base} : {exc.strerror or exc}') from None
    return StartReport(lab_id=lab_id, path=target, created=created, data_copied=copied, data_missing=missing)


def start(curriculum: Curriculum, lab_id: str, workdir: Path | None = None) -> Path:
    """Copy depart.py to the work file unless it exists, copy the donnees files; return the path."""
    return prepare(curriculum, lab_id, workdir).path


# --- Child processes ------------------------------------------------------------------------------

def _child_env() -> dict[str, str]:
    env = {name: value for name, value in os.environ.items() if name not in _HIDDEN_ENV}
    env['PYTHONDONTWRITEBYTECODE'] = '1'      # never leave __pycache__ in content/ or travail/
    env['PYTHONIOENCODING'] = 'utf-8'
    env['PYTHONUTF8'] = '1'
    env['OPENBLAS_NUM_THREADS'] = '1'         # one core per program: several checks run side by side
    env['MPLBACKEND'] = 'Agg'                 # a plt.show() must not wait for a window
    return env


@dataclass(frozen=True)
class _Completed:
    stdout: str
    stderr: str
    returncode: int | None
    timed_out: bool
    duration_s: float


def _kill(process: subprocess.Popen[bytes]) -> None:
    """Kill the child and, on POSIX, its whole process group (processes it may have started)."""
    if os.name == 'posix':
        try:
            os.killpg(process.pid, signal.SIGKILL)
            return
        except Exception:
            pass
    try:
        process.kill()
    except Exception:
        pass


def _run_child(command: Sequence[str], *, cwd: Path, timeout_s: float) -> _Completed:
    """Run a Python child with stdin closed and a timeout; decode its output as UTF-8.

    The child gets its own session on POSIX, so that the terminal's Ctrl+C reaches only this
    process, which then kills the child (finally clause)."""
    options: dict[str, object] = {}
    if os.name == 'posix':
        options['start_new_session'] = True
    begin = time.monotonic()
    process = subprocess.Popen(list(command), cwd=str(cwd), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE, env=_child_env(), **options)   # type: ignore[call-overload]
    timed_out = False
    out, err = b'', b''
    try:
        try:
            out, err = process.communicate(timeout=timeout_s)
        except subprocess.TimeoutExpired:
            timed_out = True
            _kill(process)
            try:
                out, err = process.communicate(timeout=rules.LAB_KILL_GRACE_S)
            except subprocess.TimeoutExpired:
                out, err = b'', b''
    finally:
        if process.poll() is None:
            _kill(process)
            try:
                process.wait(timeout=rules.LAB_KILL_GRACE_S)
            except Exception:
                pass
        elif os.name == 'posix':
            # The child is done: processes it started in the background (its session) go too.
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except Exception:
                pass
        for stream in (process.stdout, process.stderr):
            if stream is not None:
                try:
                    stream.close()
                except Exception:
                    pass
    duration = time.monotonic() - begin
    return _Completed(stdout=(out or b'').decode('utf-8', 'replace'), stderr=(err or b'').decode('utf-8', 'replace'),
                      returncode=process.returncode, timed_out=timed_out, duration_s=duration)


def _clean_text(text: str, limit: int) -> str:
    """Event-safe text: no NUL, no lone surrogate, at most `limit` characters."""
    text = text.replace('\x00', '').encode('utf-8', 'replace').decode('utf-8')
    return text if len(text) <= limit else text[:limit - 1] + '…'


def _test_names(tests_file: Path) -> list[str]:
    try:
        tree = ast.parse(Path(tests_file).read_text(encoding='utf-8'))
    except Exception:
        return []
    return [node.name for node in tree.body
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith('test_')]


def count_tests(tests_file: Path) -> int:
    """Number of top-level `def test_…` in tests.py, read with ast (nothing executed)."""
    return len(_test_names(tests_file))


def _parse_report(stdout: str) -> dict[str, object] | None:
    for line in reversed(stdout.splitlines()):
        if line.startswith(RESULT_MARK):
            try:
                data = json.loads(line[len(RESULT_MARK):])
            except ValueError:
                return None
            return data if isinstance(data, dict) else None
    return None


def _seconds(value: float) -> str:
    return f'{value:g}'.replace('.', ',')


def _last_line(text: str) -> str:
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    return lines[-1] if lines else ''


def run_tests(student_file: Path, tests_file: Path, *, cwd: Path, lab_id: str = '',
              timeout_s: float = rules.LAB_TIMEOUT_S) -> LabResult:
    """Run [sys.executable, '-X', 'utf8', CHILD_PATH, student_file, tests_file] with cwd, encoding='utf-8'; parse the JSON line.

    Never raises for a student problem (timeout, crash, sys.exit, input): it is reported in
    `failures`. When no report comes back (timeout, os._exit, crash of the interpreter), every
    test of tests.py counts as failed (total = count_tests)."""
    student_file, tests_file = Path(student_file), Path(tests_file)
    try:
        source_sha256 = hashlib.sha256(student_file.read_bytes()).hexdigest()
    except OSError as exc:
        raise LabError(f'fichier introuvable ou illisible : {student_file} ({exc.strerror or exc})') from None
    if not Path(tests_file).is_file():
        raise LabError(f'fichier de tests introuvable : {tests_file}')
    if not Path(cwd).is_dir():
        raise LabError(f'dossier de travail introuvable : {cwd}')
    command = [sys.executable, '-X', 'utf8', str(CHILD_PATH), str(student_file.resolve()), str(tests_file.resolve())]
    try:
        done = _run_child(command, cwd=Path(cwd), timeout_s=timeout_s)
    except OSError as exc:
        raise LabError(f'lancement de Python impossible ({sys.executable}) : {exc}') from None
    limit = rules.LAB_FAILURE_MAX_CHARS
    report = None if done.timed_out else _parse_report(done.stdout)
    if report is None:
        names = _test_names(tests_file)
        if done.timed_out:
            reason = (f'délai de {_seconds(timeout_s)} s dépassé : le script ne se termine pas '
                      '(boucle sans fin ou calcul trop long)')
        else:
            detail = _last_line(done.stderr) or f'code de sortie {done.returncode}'
            reason = f"le processus de test s'est arrêté sans résultat ({_clean_text(detail, limit // 2)})"
        failures = tuple(_clean_text(f'{name} : {reason}', limit) for name in names) or (_clean_text(reason, limit),)
        return LabResult(lab_id=lab_id, passed=0, total=len(names), failures=failures[:rules.LAB_FAILURES_MAX],
                         source_sha256=source_sha256, duration_s=round(done.duration_s, 3),
                         timed_out=done.timed_out, erreur=_clean_text(reason, limit), sortie='')
    raw_failures = report.get('failures')
    failure_list = [str(text) for text in raw_failures] if isinstance(raw_failures, list) else []
    try:
        passed, total = int(report.get('passed', 0)), int(report.get('total', 0))   # type: ignore[arg-type]
    except (TypeError, ValueError):
        passed, total = 0, 0
    passed, total = max(0, min(passed, total)), max(0, total)
    erreur = report.get('erreur')
    sortie = report.get('sortie')
    return LabResult(
        lab_id=lab_id, passed=passed, total=total,
        failures=tuple(_clean_text(text, limit) for text in failure_list[:rules.LAB_FAILURES_MAX]),
        source_sha256=source_sha256, duration_s=round(done.duration_s, 3), timed_out=False,
        erreur=_clean_text(erreur, limit) if isinstance(erreur, str) else '',
        sortie=_clean_text(sortie, rules.LAB_OUTPUT_MAX_CHARS) if isinstance(sortie, str) else '')


def check(curriculum: Curriculum, lab_id: str, workdir: Path | None = None, *,
          timeout_s: float = rules.LAB_TIMEOUT_S) -> LabResult:
    """Run the tests of a lab against the student's work file (cwd = workdir).

    LabError when the lab is unknown, the work file does not exist (run `start` first) or a data
    file is missing from content/data/ and from <workdir>/donnees/ (a content defect: nothing runs).
    Data files deleted from <workdir>/donnees/ are copied again (never overwritten here)."""
    lab_id = _clean_id(lab_id)
    lab = _lab(curriculum, lab_id)
    base = Path(workdir) if workdir is not None else Path(paths.WORK_DIR)
    student = work_file(lab_id, base)
    if not student.is_file():
        raise LabError(f'ton fichier {student} n\'existe pas : lance d\'abord python -m academy.lab start {lab_id}')
    tests = Path(lab.directory) / 'tests.py'
    if not tests.is_file():
        raise LabError(f'contenu incomplet : tests.py absent pour le lab {lab_id}')
    try:
        _copied, missing = copy_data(curriculum, lab, base, refresh=False)
    except OSError as exc:
        raise LabError(f'copie des données impossible dans {base / DATA_SUBDIR} : {exc.strerror or exc}') from None
    absent = [name for name in missing if not (base / DATA_SUBDIR / name).is_file()]
    known = unpublished_help(curriculum, absent)
    if absent and len(known) == len(absent):
        raise LabError('\n'.join([*known.values(), f'Puis relance : python -m academy.lab check {lab_id}. '
                                                   'Rien n\'a été exécuté ni enregistré.']))
    if absent:
        # A content defect, not the student's: nothing is run, so no failing run is recorded.
        raise LabError(f"données absentes du contenu : {', '.join(absent)} (content/data/) ; le lab ne peut pas "
                       'fonctionner, rien n\'est exécuté ni enregistré : signale-le (python -m academy lint)')
    return run_tests(student, tests, cwd=base, lab_id=lab_id, timeout_s=timeout_s)


def result_event(result: LabResult, now: datetime, *, origine: Literal['local', 'recu'] = 'local') -> Event:
    """Build the lab_run event of a result with a fresh uuid4."""
    lab_id = _clean_id(result.lab_id)
    payload = {
        'passed': int(result.passed),
        'total': int(result.total),
        'failures': [_clean_text(text, rules.LAB_FAILURE_MAX_CHARS)
                     for text in result.failures[:rules.LAB_FAILURES_MAX]],
        'source_sha256': result.source_sha256,
        'duration_s': round(max(0.0, float(result.duration_s)), 3),
        'origine': origine,
    }
    return new_event('lab_run', payload=payload, now=now, event_id=new_event_id(),
                     module_id=module_of_id(lab_id), ref_id=lab_id)


def with_origine(event: Event, origine: Literal['local', 'recu']) -> Event:
    """The same lab_run event (same id and ts) with another `origine` (CLI: 'recu' when the run
    could not be stored and exists only in the receipt)."""
    payload = dict(event.payload)
    payload['origine'] = origine
    return replace(event, payload=payload)


def run_snippet(code: str, *, timeout_s: float = rules.SNIPPET_TIMEOUT_S) -> tuple[bool, str]:
    """Run a lesson `python` block in a child process with cwd = paths.CONTENT_DATA_DIR; return (succeeded, stdout). Linter rule E051 only.

    succeeded is False on a non-zero exit code or a timeout; input() fails at once (stdin closed)."""
    command = [sys.executable, '-X', 'utf8', '-c', code]
    try:
        done = _run_child(command, cwd=Path(paths.CONTENT_DATA_DIR), timeout_s=timeout_s)
    except OSError:
        return False, ''
    # Newlines normalised as in text mode (a Windows child prints '\r\n'), for the comparison with ```sortie.
    return (not done.timed_out and done.returncode == 0), done.stdout.replace('\r\n', '\n')


# --- Status of the labs (CLI `list`) --------------------------------------------------------------

def lab_status(events: Iterable[Event], lab_id: str) -> LabStatus:
    """Runs of one lab read from lab_run events, in store order (ts, event_id)."""
    runs = sorted((event for event in events if event.kind == 'lab_run' and event.ref_id == lab_id),
                  key=lambda event: (event.ts, event.event_id))
    first_pass: int | None = None
    best_passed, best_total = 0, 0
    for rank, event in enumerate(runs, 1):
        passed = int(event.payload.get('passed', 0))      # type: ignore[call-overload]
        total = int(event.payload.get('total', 0))        # type: ignore[call-overload]
        if total > 0 and passed == total and first_pass is None:
            first_pass = rank
        if rank == 1 or passed > best_passed:
            best_passed, best_total = passed, total
    return LabStatus(lab_id=lab_id, runs=len(runs), passed=first_pass is not None, first_pass_run=first_pass,
                     best_passed=best_passed, best_total=best_total)


__all__ = [
    'CHILD_PATH', 'DATA_SUBDIR', 'LabError', 'LabResult', 'LabStatus', 'RESULT_MARK', 'StartReport', 'check',
    'copy_data', 'count_tests', 'lab_status', 'prepare', 'result_event', 'run_snippet', 'run_tests', 'start',
    'unpublished_help', 'with_origine', 'work_file',
]
