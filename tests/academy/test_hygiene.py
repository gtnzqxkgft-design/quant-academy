from __future__ import annotations

# Source hygiene of the Quant Academy code base (SPEC §0, checked as listed in §11.5).
#
# §11.5 rules (one test each):
#   - streamlit is imported only inside academy/ui;
#   - no eval / exec / builtin compile / __import__ / subprocess / runpy /
#     importlib.import_module (nor any other way of running code or starting a process) in
#     academy/engine, academy/store, academy/ui;
#   - no BaseException, no bare except, and SystemExit is caught only in academy/lab/_child.py and
#     academy/lab/epreuve.py, which run the code of a student, as `except (Exception, SystemExit)`;
#   - every open / read_text / write_text in text mode passes encoding='utf-8';
#   - nothing imports the host app (`import app`);
#   - .gitattributes holds `academy/content/** text eol=lf`;
#   - the suite leaves data/ as it found it (git status and file stats; checked when this file's
#     tests run AND at the end of the session, after every other test file).
# Other §0 conventions checked here as well: the future import on line 1, no naive or deprecated
# clock call, Python 3.11 syntax and standard library, child Python processes with -X utf8, no
# read of the working directory in engine/store/lab/tools, no NotImplementedError in the code,
# lab/_child.py standard library only.
#
# Everything is read with `ast` (never by importing the files): comments, docstrings and strings
# (for instance the child program held in a string in tools/validate.py) are not code and are not
# flagged. Scope: every .py file of academy/ except academy/content/ (lab files there are student
# code, some deliberately broken), quant_academy.py, and the test files of tests/academy (encoding,
# except clauses, future import, 3.11 syntax). Content lab solutions and tests (corrige.py,
# tests.py) are only checked for Python 3.11 syntax: the student runs them on his own Python.

import ast
import builtins
import functools
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tokenize
import warnings
from collections.abc import Iterable, Iterator
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
ACADEMY_DIR = REPO_ROOT / 'academy'
CONTENT_DIR = ACADEMY_DIR / 'content'
TESTS_DIR = REPO_ROOT / 'tests' / 'academy'
FIXTURES_DIR = TESTS_DIR / 'fixtures'
DATA_DIR = REPO_ROOT / 'data'
ENTRY_POINT = REPO_ROOT / 'quant_academy.py'
CHILD_FILE = ACADEMY_DIR / 'lab' / '_child.py'
EPREUVE_FILE = ACADEMY_DIR / 'lab' / 'epreuve.py'          # runs the program of a student too, in a child process or in the app
FUTURE_LINE = 'from __future__ import annotations'


# --- File sets ---------------------------------------------------------------------------------------

def _rel(path: Path) -> str:
    try:
        return path.relative_to(REPO_ROOT).as_posix()
    except ValueError:
        return path.as_posix()                       # samples written under tmp_path by the self-tests


def _python_files(directory: Path) -> list[Path]:
    return sorted(path for path in directory.rglob('*.py') if '__pycache__' not in path.parts)


ACADEMY_FILES: list[Path] = [path for path in _python_files(ACADEMY_DIR)
                             if CONTENT_DIR not in path.parents]
CODE_FILES: list[Path] = ACADEMY_FILES + [ENTRY_POINT]
TEST_FILES: list[Path] = sorted(TESTS_DIR.glob('*.py'))
# Lab solutions and tests run on the student's own Python (depart.py may be broken on purpose).
LAB_FILES: list[Path] = sorted(path for root in (CONTENT_DIR, FIXTURES_DIR) for path in _python_files(root)
                               if path.name in ('corrige.py', 'tests.py'))


def _package(path: Path) -> str:
    """'engine', 'store', 'ui', 'lab', 'tools' for a file of that package; '' otherwise."""
    if ACADEMY_DIR not in path.parents:
        return ''
    parts = path.relative_to(ACADEMY_DIR).parts
    return parts[0] if len(parts) > 1 else ''


def _in(packages: Iterable[str], files: Iterable[Path] = ACADEMY_FILES) -> list[Path]:
    wanted = set(packages)
    return [path for path in files if _package(path) in wanted]


NO_EXECUTION_FILES = _in(('engine', 'store', 'ui'))
NO_CWD_FILES = _in(('engine', 'store', 'lab', 'tools'))
OUTSIDE_UI_FILES = [path for path in CODE_FILES if _package(path) != 'ui']
ids = _rel


@functools.lru_cache(maxsize=None)
def _source(path: Path) -> str:
    return path.read_text(encoding='utf-8')


@functools.lru_cache(maxsize=None)
def _tree(path: Path) -> ast.Module:
    return ast.parse(_source(path), filename=str(path))


def _where(path: Path, node: ast.AST) -> str:
    line = getattr(node, 'lineno', 0)
    text = _source(path).split('\n')[line - 1].strip() if line else ''
    return f'{_rel(path)}:{line}: {text}'


def _imported_modules(tree: ast.AST) -> Iterator[tuple[ast.AST, str]]:
    """(node, dotted module name) of every import, at any depth (lazy imports included);
    `from X import y` yields both X and X.y (y may be a submodule)."""
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield node, alias.name
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            yield node, node.module
            for alias in node.names:
                yield node, f'{node.module}.{alias.name}'


def _top(name: str) -> str:
    return name.split('.')[0]


def _dotted(node: ast.AST) -> str:
    """'a.b.c' for a Name/Attribute chain, '' for anything else."""
    parts: list[str] = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if isinstance(node, ast.Name):
        parts.append(node.id)
        return '.'.join(reversed(parts))
    return ''


def _call_name(call: ast.Call) -> str:
    func = call.func
    if isinstance(func, ast.Attribute):
        return func.attr
    if isinstance(func, ast.Name):
        return func.id
    return ''


def _keyword(call: ast.Call, name: str) -> ast.expr | None:
    for keyword in call.keywords:
        if keyword.arg == name:
            return keyword.value
    return None


def _constant(node: ast.AST | None) -> object:
    return node.value if isinstance(node, ast.Constant) else None


def _report(problems: list[str], rule: str) -> None:
    assert not problems, f'{rule} :\n  ' + '\n  '.join(problems)


def _lines(problems: list[str]) -> list[int]:
    """Sorted distinct line numbers of 'path:line: text' problems (self-tests of the scans)."""
    return sorted({int(match.group(1)) for problem in problems if (match := re.search(r':(\d+): ', problem))})


# --- §11.5: streamlit only in academy/ui; nothing imports the host app ----------------------------

@pytest.mark.parametrize('path', OUTSIDE_UI_FILES, ids=ids)
def test_streamlit_is_imported_only_in_the_ui_package(path: Path) -> None:
    problems = [_where(path, node) for node, name in _imported_modules(_tree(path)) if _top(name) == 'streamlit']
    _report(problems, 'streamlit importé hors de academy/ui (SPEC §0)')


@pytest.mark.parametrize('path', CODE_FILES, ids=ids)
def test_nothing_imports_the_host_app(path: Path) -> None:
    problems = [_where(path, node) for node, name in _imported_modules(_tree(path)) if _top(name) == 'app']
    _report(problems, "import de app.py (SPEC §0 : l'académie ne dépend jamais de l'application hôte)")


# --- §11.5: no code execution and no process in engine, store, ui ---------------------------------

FORBIDDEN_BUILTINS = frozenset({'eval', 'exec', 'compile', '__import__'})
# Modules that run code or start processes (subprocess, runpy: §0; the others are the same thing
# under another name; pickle and marshal execute code while loading).
FORBIDDEN_MODULES = frozenset({'subprocess', 'runpy', 'multiprocessing', 'pty', 'code', 'codeop',
                               'pickle', 'marshal', 'shelve', 'dill', 'cloudpickle'})
# importlib loaders and runpy entry points, reached through an attribute or `from … import`.
FORBIDDEN_ATTRIBUTES = frozenset({'import_module', 'exec_module', 'load_module', 'spec_from_file_location',
                                  'module_from_spec', 'run_path', 'run_module', 'load_source',
                                  'ProcessPoolExecutor'})
FORBIDDEN_OS_PROCESS = re.compile(r'(system|popen|fork|forkpty|startfile|posix_spawnp?|exec[lv]p?e?|spawn[lv]p?e?)\Z')


def _execution_problems(path: Path) -> list[str]:
    tree = _tree(path)
    problems: list[str] = []
    # names of the builtins rebound by the module itself (`from re import compile`)
    shadowed = {alias.asname or alias.name
                for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and node.module != 'builtins'
                for alias in node.names}
    for node, name in _imported_modules(tree):
        if _top(name) in FORBIDDEN_MODULES or name.split('.')[-1] in FORBIDDEN_ATTRIBUTES:
            problems.append(f'{_where(path, node)}   (module {name})')
        elif _top(name) == 'os' and FORBIDDEN_OS_PROCESS.match(name.split('.')[-1]):
            problems.append(f'{_where(path, node)}   ({name})')
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            if node.id in FORBIDDEN_BUILTINS and node.id not in shadowed:
                problems.append(f'{_where(path, node)}   (builtin {node.id})')
            elif node.id == '__builtins__':
                problems.append(f'{_where(path, node)}   (__builtins__)')
        elif isinstance(node, ast.Attribute):
            owner = _dotted(node.value)
            if node.attr in FORBIDDEN_ATTRIBUTES:
                problems.append(f'{_where(path, node)}   (.{node.attr})')
            elif owner == 'builtins' and node.attr in FORBIDDEN_BUILTINS:
                problems.append(f'{_where(path, node)}   (builtins.{node.attr})')
            elif owner == 'os' and FORBIDDEN_OS_PROCESS.match(node.attr):
                problems.append(f'{_where(path, node)}   (os.{node.attr})')
        elif isinstance(node, ast.Call) and _call_name(node) in ('getattr', 'setattr', 'hasattr'):
            if len(node.args) >= 2 and _constant(node.args[1]) in FORBIDDEN_BUILTINS | FORBIDDEN_ATTRIBUTES:
                problems.append(f'{_where(path, node)}   (getattr {_constant(node.args[1])!r})')
    return problems


@pytest.mark.parametrize('path', NO_EXECUTION_FILES, ids=ids)
def test_engine_store_ui_never_execute_code(path: Path) -> None:
    _report(_execution_problems(path),
            'exécution de code ou lancement de processus dans engine/store/ui (SPEC §0 : seuls '
            'academy/lab et academy/tools exécutent du code)')


def test_the_execution_scan_catches_each_form(tmp_path: Path) -> None:
    sample = tmp_path / 'sample.py'
    sample.write_text(
        'import subprocess\n'                      # 1
        'from runpy import run_path\n'             # 2
        'import importlib\n'
        'importlib.import_module("x")\n'           # 4
        'eval("1")\n'                              # 5
        'exec("1")\n'                              # 6
        'compile("1", "f", "exec")\n'              # 7
        '__import__("os")\n'                       # 8
        'import os\n'
        'os.system("ls")\n'                        # 10
        'getattr(builtins, "eval")\n'              # 11
        'import re\n'
        're.compile("x")\n'                        # allowed
        'f = exec\n',                              # 14
        encoding='utf-8')
    assert _lines(_execution_problems(sample)) == [1, 2, 4, 5, 6, 7, 8, 10, 11, 14]
    shadow = tmp_path / 'shadow.py'
    shadow.write_text('from re import compile\ncompile("x")\n', encoding='utf-8')
    assert _execution_problems(shadow) == []


# --- §11.5: only `except Exception`; SystemExit only in lab/_child.py, epreuve.py and terminal.py -----------

# Classes that `except Exception` does not catch: catching them swallows Streamlit's rerun and stop
# signals, KeyboardInterrupt or a pending sys.exit().
BASE_ONLY_NAMES = frozenset(
    {name for name in dir(builtins)
     if isinstance(getattr(builtins, name), type) and issubclass(getattr(builtins, name), BaseException)
     and not issubclass(getattr(builtins, name), Exception)}
    | {'BaseException', 'BaseExceptionGroup', 'SystemExit', 'KeyboardInterrupt', 'GeneratorExit',
       'CancelledError', 'ScriptControlException', 'RerunException', 'StopException'})
SYSTEM_EXIT_ALLOWED = frozenset({CHILD_FILE, EPREUVE_FILE, EPREUVE_FILE.with_name('terminal.py')})      # the three that run a learner's program


def _caught_names(node: ast.AST | None) -> list[str]:
    if node is None:
        return []
    if isinstance(node, ast.Tuple):
        return [name for element in node.elts for name in _caught_names(element)]
    dotted = _dotted(node)
    return [dotted.split('.')[-1]] if dotted else ['<expression>']


def _except_problems(path: Path) -> list[str]:
    problems: list[str] = []
    for node in ast.walk(_tree(path)):
        if isinstance(node, ast.ExceptHandler):
            if node.type is None:
                problems.append(f'{_where(path, node)}   (except nu)')
                continue
            names = _caught_names(node.type)
            bad = [name for name in names if name in BASE_ONLY_NAMES]
            if path in SYSTEM_EXIT_ALLOWED and bad == ['SystemExit'] and 'Exception' in names:
                continue
            if bad:
                problems.append(f'{_where(path, node)}   ({", ".join(bad)})')
        elif isinstance(node, ast.Call) and _call_name(node) == 'suppress':
            bad = [name for argument in node.args for name in _caught_names(argument) if name in BASE_ONLY_NAMES]
            if bad:
                problems.append(f'{_where(path, node)}   (suppress {", ".join(bad)})')
    return problems


@pytest.mark.parametrize('path', CODE_FILES + TEST_FILES, ids=ids)
def test_only_exception_is_caught(path: Path) -> None:
    _report(_except_problems(path),
            "except nu, BaseException ou SystemExit (SPEC §0 : seulement `except Exception` ; SystemExit "
            'uniquement dans academy/lab/_child.py, academy/lab/epreuve.py et academy/lab/terminal.py)')


def test_the_except_scan_catches_each_form(tmp_path: Path) -> None:
    sample = tmp_path / 'sample.py'
    sample.write_text(
        'try:\n    pass\nexcept:\n    pass\n'                                    # 3
        'try:\n    pass\nexcept BaseException:\n    pass\n'                      # 7
        'try:\n    pass\nexcept (ValueError, SystemExit):\n    pass\n'           # 11
        'try:\n    pass\nexcept (Exception, SystemExit):\n    pass\n'            # 15 (not _child.py)
        'try:\n    pass\nexcept KeyboardInterrupt:\n    pass\n'                  # 19
        'try:\n    pass\nexcept Exception:\n    pass\n'                          # allowed
        'try:\n    pass\nexcept (ValueError, KeyError):\n    pass\n'             # allowed
        'with contextlib.suppress(BaseException):\n    pass\n',                  # 29
        encoding='utf-8')
    assert _lines(_except_problems(sample)) == [3, 7, 11, 15, 19, 29]


@pytest.mark.parametrize('path', sorted(SYSTEM_EXIT_ALLOWED), ids=ids)
def test_system_exit_is_caught_in_the_lab_child_only_with_exception(path: Path) -> None:
    caught = [_caught_names(node.type) for node in ast.walk(_tree(path))
              if isinstance(node, ast.ExceptHandler) and 'SystemExit' in _caught_names(node.type)]
    assert caught, f'{_rel(path)} doit attraper (Exception, SystemExit) autour du code étudiant (SPEC §8)'
    assert all(sorted(names) == ['Exception', 'SystemExit'] for names in caught), caught


# --- §11.5: encoding='utf-8' on every text open -----------------------------------------------------

# owner.open(...) calls that are not text files (descriptors, archives, browser, databases).
NOT_FILE_OPENERS = frozenset({'os', 'tarfile', 'zipfile', 'webbrowser', 'dbm', 'shelve', 'wave',
                              'Image', 'sqlite3', 'urllib.request', 'request'})
BINARY_BY_DEFAULT = frozenset({'gzip', 'bz2', 'lzma'})
BUILTIN_LIKE_OPEN = frozenset({'io', 'codecs', 'builtins'})
TEMPFILE_OPENERS = frozenset({'NamedTemporaryFile', 'TemporaryFile', 'SpooledTemporaryFile'})
SUBPROCESS_CALLS = frozenset({'run', 'Popen', 'check_output', 'call', 'check_call'})


def _mode(call: ast.Call, position: int) -> object:
    """The mode of an open-like call: a str, None when absent, '?' when not a literal."""
    node = _keyword(call, 'mode')
    if node is None and len(call.args) > position:
        node = call.args[position]
    if node is None:
        return None
    value = _constant(node)
    return value if isinstance(value, str) else '?'


def _needs_encoding(call: ast.Call) -> bool:
    """True for a call that opens a file in text mode (or that always is text)."""
    func = call.func
    name = _call_name(call)
    owner = _dotted(func.value) if isinstance(func, ast.Attribute) else ''
    if name in ('read_text', 'write_text', 'TextIOWrapper'):
        return True
    if name == 'open':
        if isinstance(func, ast.Name) or owner in BUILTIN_LIKE_OPEN:
            mode = _mode(call, 1)
        elif owner in NOT_FILE_OPENERS:
            return False
        elif owner in BINARY_BY_DEFAULT:
            mode = _mode(call, 1)
            return isinstance(mode, str) and 't' in mode
        else:                                                    # Path.open(mode)
            mode = _mode(call, 0)
        return not (isinstance(mode, str) and 'b' in mode)
    if name == 'fdopen':
        mode = _mode(call, 1)
        return not (isinstance(mode, str) and 'b' in mode)
    if name in TEMPFILE_OPENERS:
        mode = _mode(call, 0)
        return isinstance(mode, str) and 'b' not in mode
    if name in SUBPROCESS_CALLS and owner == 'subprocess':
        return any(_constant(_keyword(call, flag)) is True for flag in ('text', 'universal_newlines'))
    return False


def _encoding_problems(path: Path) -> list[str]:
    problems = []
    for node in ast.walk(_tree(path)):
        if isinstance(node, ast.Call) and _needs_encoding(node):
            encoding = _constant(_keyword(node, 'encoding'))
            if encoding != 'utf-8':
                problems.append(f'{_where(path, node)}   (encoding={encoding!r})')
    return problems


@pytest.mark.parametrize('path', CODE_FILES + TEST_FILES, ids=ids)
def test_text_files_are_opened_as_utf8(path: Path) -> None:
    _report(_encoding_problems(path), "fichier texte ouvert sans encoding='utf-8' (SPEC §0)")


def test_the_encoding_scan_catches_each_form(tmp_path: Path) -> None:
    sample = tmp_path / 'sample.py'
    sample.write_text(
        'open("a")\n'                                         # 1
        'open("a", "w")\n'                                    # 2
        'open("a", "rb")\n'                                   # binary: allowed
        'p.read_text()\n'                                     # 4
        'p.write_text("x", encoding="latin-1")\n'             # 5
        'p.open()\n'                                          # 6
        'p.open("wb")\n'                                      # binary: allowed
        'os.open("a", os.O_RDONLY)\n'                         # descriptor: allowed
        'subprocess.run(["x"], text=True)\n'                  # 9
        'subprocess.run(["x"], capture_output=True)\n'        # bytes: allowed
        'tempfile.NamedTemporaryFile("w")\n'                  # 11
        'io.open("a", mode="r")\n'                            # 12
        'open("a", encoding="utf-8")\n'                       # allowed
        'p.read_text(encoding="utf-8")\n',                    # allowed
        encoding='utf-8')
    assert _lines(_encoding_problems(sample)) == [1, 2, 4, 5, 6, 9, 11, 12]


# --- §11.5: .gitattributes --------------------------------------------------------------------------

def test_gitattributes_holds_the_content_rule() -> None:
    path = REPO_ROOT / '.gitattributes'
    assert path.is_file(), '.gitattributes absent (SPEC §0)'
    rules = {}
    for line in path.read_text(encoding='utf-8').split('\n'):
        fields = line.split('#', 1)[0].split()
        if fields:
            rules[fields[0]] = set(fields[1:])
    assert {'text', 'eol=lf'} <= rules.get('academy/content/**', set()), (
        ".gitattributes doit contenir 'academy/content/** text eol=lf' (SPEC §0)")
    git = _git()
    if git is None:
        return
    # the rule is in force (no later line overrides it) for a content file
    sample = next(path for path in sorted(CONTENT_DIR.rglob('*.toml')))
    done = subprocess.run([git, 'check-attr', 'text', 'eol', '--', _rel(sample)], cwd=REPO_ROOT,
                          capture_output=True, text=True, encoding='utf-8', timeout=60)
    assert done.returncode == 0, done.stderr
    assert f'{_rel(sample)}: text: set' in done.stdout and f'{_rel(sample)}: eol: lf' in done.stdout, done.stdout


# --- §11.5: the suite leaves data/ unchanged ----------------------------------------------------------

@functools.lru_cache(maxsize=1)
def _git() -> str | None:
    """The git executable when the repository is a git checkout, else None."""
    git = shutil.which('git')
    if git is None or not (REPO_ROOT / '.git').exists():
        return None
    return git


def _git_status_data() -> str | None:
    git = _git()
    if git is None:
        return None
    try:
        done = subprocess.run([git, 'status', '--porcelain', '--untracked-files=all', '--', 'data/'],
                              cwd=REPO_ROOT, capture_output=True, text=True, encoding='utf-8', timeout=120)
    except Exception as exc:
        return f'<git status impossible : {exc}>'
    if done.returncode != 0:
        return f'<git status impossible : {done.stderr.strip()}>'
    return done.stdout


def _data_snapshot() -> tuple[str | None, dict[str, tuple[int, int]]]:
    """(git status of data/, {file: (size, mtime_ns)} of every file under data/, ignored ones included)."""
    files: dict[str, tuple[int, int]] = {}
    if DATA_DIR.is_dir():
        for path in sorted(DATA_DIR.rglob('*')):
            if path.is_file():
                stat = path.stat()
                files[_rel(path)] = (stat.st_size, stat.st_mtime_ns)
    return _git_status_data(), files


def _data_changes(before: tuple[str | None, dict[str, tuple[int, int]]],
                  after: tuple[str | None, dict[str, tuple[int, int]]]) -> list[str]:
    changes: list[str] = []
    if before[0] != after[0]:
        changes.append(f'git status -- data/ : avant {before[0]!r}, après {after[0]!r}')
    for name in sorted(set(before[1]) | set(after[1])):
        if name not in after[1]:
            changes.append(f'{name} supprimé')
        elif name not in before[1]:
            changes.append(f'{name} créé')
        elif before[1][name] != after[1][name]:
            changes.append(f'{name} modifié')
    return changes


# Taken when pytest imports this file, i.e. during collection, before any test of the session runs.
DATA_BASELINE = _data_snapshot()
DATA_MESSAGE = ('la suite a modifié data/ (SPEC §0 : rien ne s\'écrit jamais sous data/ ; si '
                "l'application principale tournait en même temps, relance la suite)")


@pytest.fixture(scope='session', autouse=True)
def _data_unchanged_at_the_end_of_the_session() -> Iterator[None]:
    """Session fixture: its teardown runs after the last test of the whole session, so the check
    covers the test files that run after this one (an error is then reported on the last test)."""
    yield
    changes = _data_changes(DATA_BASELINE, _data_snapshot())
    if changes:
        pytest.fail(f'{DATA_MESSAGE} :\n  ' + '\n  '.join(changes), pytrace=False)


def test_the_data_comparison_reports_each_change() -> None:
    before = ('', {'data/a.db': (10, 1), 'data/b.parquet': (5, 1)})
    after = (' M data/a.db\n?? data/c.txt\n', {'data/a.db': (10, 2), 'data/c.txt': (1, 1)})
    assert _data_changes(before, before) == []
    changes = _data_changes(before, after)
    assert changes[0].startswith('git status -- data/')
    assert changes[1:] == ['data/a.db modifié', 'data/b.parquet supprimé', 'data/c.txt créé']


def test_git_status_shows_no_change_under_data() -> None:
    if DATA_BASELINE[0]:
        warnings.warn(f'data/ était déjà modifié avant la suite : {DATA_BASELINE[0].strip()}', stacklevel=1)
    changes = _data_changes(DATA_BASELINE, _data_snapshot())
    assert not changes, f'{DATA_MESSAGE} :\n  ' + '\n  '.join(changes)


# --- §0: future import, clock, Python 3.11, -X utf8, working directory, NotImplementedError ------------

@pytest.mark.parametrize('path', ACADEMY_FILES + TEST_FILES, ids=ids)
def test_future_import_is_the_first_line(path: Path) -> None:
    # quant_academy.py is the exact 3-line file of SPEC §9.1 (docstring first) and is not listed.
    assert _source(path).split('\n', 1)[0] == FUTURE_LINE, (
        f"{_rel(path)} : la première ligne doit être '{FUTURE_LINE}' (SPEC §0)")


def _clock_problems(path: Path) -> list[str]:
    problems = []
    for node in ast.walk(_tree(path)):
        if isinstance(node, ast.Attribute) and node.attr in ('utcnow', 'utcfromtimestamp'):
            problems.append(f'{_where(path, node)}   ({node.attr} : datetime naïve)')
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            owner = _dotted(node.func.value).split('.')[-1]
            attr = node.func.attr
            if owner == 'datetime' and attr == 'now' and not node.args and _keyword(node, 'tz') is None:
                problems.append(f'{_where(path, node)}   (datetime.now() sans fuseau)')
            elif owner == 'datetime' and attr == 'fromtimestamp' and len(node.args) < 2 and _keyword(node, 'tz') is None:
                problems.append(f'{_where(path, node)}   (fromtimestamp sans fuseau)')
            elif owner in ('datetime', 'date') and attr == 'today':
                problems.append(f'{_where(path, node)}   ({owner}.today() : heure locale)')
    return problems


@pytest.mark.parametrize('path', CODE_FILES, ids=ids)
def test_timestamps_are_aware_utc(path: Path) -> None:
    _report(_clock_problems(path), 'horloge naïve ou dépréciée (SPEC §0 : datetime.now(timezone.utc))')


# (module, attribute) of the standard library that do not exist in Python 3.11.
NEWER_THAN_311 = frozenset({
    ('itertools', 'batched'), ('math', 'sumprod'), ('typing', 'override'), ('typing', 'TypeAliasType'),
    ('typing', 'ReadOnly'), ('typing', 'TypeIs'), ('typing', 'get_protocol_members'), ('typing', 'is_protocol'),
    ('warnings', 'deprecated'), ('os', 'process_cpu_count'), ('copy', 'replace'), ('random', 'binomialvariate'),
    ('base64', 'z85encode'), ('base64', 'z85decode'), ('statistics', 'kde'), ('statistics', 'kde_random'),
    ('sys', 'monitoring'), ('calendar', 'Month'), ('calendar', 'Day'),
})


def _py311_problems(path: Path) -> list[str]:
    problems = []
    for node in ast.walk(_tree(path)):
        if type(node).__name__ == 'TypeAlias' or getattr(node, 'type_params', None):
            problems.append(f'{_where(path, node)}   (syntaxe PEP 695)')
        elif isinstance(node, ast.TryStar):
            continue                                              # 3.11 has except*
        elif isinstance(node, ast.Attribute) and (_dotted(node.value), node.attr) in NEWER_THAN_311:
            problems.append(f'{_where(path, node)}   ({_dotted(node.value)}.{node.attr} : Python 3.12 ou plus)')
        elif isinstance(node, ast.ImportFrom) and node.module:
            for alias in node.names:
                if (node.module, alias.name) in NEWER_THAN_311:
                    problems.append(f'{_where(path, node)}   ({node.module}.{alias.name} : Python 3.12 ou plus)')
    return problems + _fstring_problems(path)


def _fstring_problems(path: Path) -> list[str]:
    """f-strings that only Python 3.12+ parses (PEP 701): a nested string reusing the quote of an
    enclosing f-string, a backslash or a comment in a replacement field, a line break inside a
    single-quoted f-string. Read with tokenize, which reports f-strings as tokens from 3.12 on."""
    if sys.version_info < (3, 12):
        return []                                    # the parser of this Python already refuses them
    start, middle, end = tokenize.FSTRING_START, tokenize.FSTRING_MIDDLE, tokenize.FSTRING_END  # type: ignore[attr-defined]
    problems: list[str] = []
    stack: list[str] = []                            # quote of each enclosing f-string
    lines = _source(path).split('\n')

    def flag(token: tokenize.TokenInfo, why: str) -> None:
        line = token.start[0]
        problems.append(f'{_rel(path)}:{line}: {lines[line - 1].strip()}   ({why} : Python 3.12 ou plus)')

    def quote_of(text: str) -> str:
        body = text.lstrip('rRbBfFuU')
        return body[:3] if body[:3] in ('"""', "'''") else body[:1]

    def clashes(inner: str) -> bool:
        # Python 3.11 ends an f-string at its own quote: a single-quoted f-string cannot hold that
        # quote character at all, a triple-quoted one cannot hold the same triple quote.
        return any(inner[0] == outer[0] and (len(outer) == 1 or inner == outer) for outer in stack)

    for token in tokenize.generate_tokens(io.StringIO(_source(path)).readline):
        if token.type == start:
            quote = quote_of(token.string)
            if clashes(quote):
                flag(token, 'f-string imbriquée avec les mêmes guillemets')
            stack.append(quote)
        elif token.type == end:
            if stack:
                stack.pop()
        elif stack and token.type == tokenize.STRING:
            if clashes(quote_of(token.string)):
                flag(token, 'chaîne imbriquée avec les mêmes guillemets')
            if '\\' in token.string:
                flag(token, 'barre oblique inverse dans une expression de f-string')
        elif stack and token.type == tokenize.COMMENT:
            flag(token, 'commentaire dans une f-string')
        elif stack and token.type in (tokenize.NL, tokenize.NEWLINE) and len(stack[-1]) == 1:
            flag(token, 'saut de ligne dans une f-string entre guillemets simples')
        elif token.type == middle:
            continue
    return problems


PY311_FILES = CODE_FILES + TEST_FILES + LAB_FILES


@pytest.mark.parametrize('path', PY311_FILES, ids=ids)
def test_sources_use_python_311_syntax_and_library(path: Path) -> None:
    _report(_py311_problems(path), 'incompatible avec Python 3.11 (SPEC §0 : Python 3.11 à 3.14)')


def test_the_311_scan_catches_each_form(tmp_path: Path) -> None:
    if sys.version_info < (3, 12):
        pytest.skip('cette version de Python refuse déjà ces formes à la lecture')
    sample = tmp_path / 'sample.py'
    sample.write_text(
        'x = {"a": 1}\n'
        'y = f"{x["a"]}"\n'                                   # 2
        'z = f\'{"\\n".join([])}\'\n'                       # 3: backslash in the field
        'type T = int\n'                                      # 4
        'def g[U](u: U) -> U:\n    return u\n'                # 5
        'import itertools\n'
        'itertools.batched([], 2)\n'                          # 8
        'w = f"{x[\'a\']}"\n'                                 # allowed (other quote)
        'v = f"""{x["a"]}"""\n',                            # allowed (triple quotes)
        encoding='utf-8')
    assert _lines(_py311_problems(sample)) == [2, 3, 4, 5, 8]


def _python311() -> str | None:
    if sys.version_info[:2] == (3, 11):
        return sys.executable
    found = shutil.which('python3.11')
    if found:
        return found
    candidate = Path('/usr/bin/python3.11')
    return str(candidate) if candidate.is_file() else None


PARSE_ALL = ("import ast, json, sys\n"
             "bad = []\n"
             "for name in sys.argv[1:]:\n"
             "    try:\n"
             "        ast.parse(open(name, encoding='utf-8').read(), filename=name)\n"
             "    except SyntaxError as exc:\n"
             "        bad.append(f'{name}:{exc.lineno}: {exc.msg}')\n"
             "print(json.dumps(bad))\n")


def test_every_source_parses_with_python_311() -> None:
    python = _python311()
    if python is None:
        pytest.skip('aucun interpréteur Python 3.11 trouvé (python3.11)')
    names = [str(path) for path in PY311_FILES]
    done = subprocess.run([python, '-X', 'utf8', '-I', '-c', PARSE_ALL, *names], cwd=REPO_ROOT,
                          capture_output=True, text=True, encoding='utf-8', timeout=300)
    assert done.returncode == 0, done.stderr
    bad = json.loads(done.stdout.strip().split('\n')[-1])
    _report(bad, 'fichiers illisibles par Python 3.11 (SPEC §0)')


def _child_python_problems(path: Path) -> list[str]:
    problems = []
    for node in ast.walk(_tree(path)):
        if isinstance(node, (ast.List, ast.Tuple)) and node.elts:
            first = node.elts[0]
            if _dotted(first) == 'sys.executable':
                flags = [_constant(element) for element in node.elts[1:3]]
                if flags != ['-X', 'utf8'] and flags[:1] != ['-Xutf8']:
                    problems.append(f'{_where(path, node)}   (sans -X utf8)')
            elif isinstance(_constant(first), str) and re.fullmatch(r'(py|python[0-9.]*)(\.exe)?', str(_constant(first))):
                problems.append(f'{_where(path, node)}   (utilise sys.executable avec -X utf8)')
    return problems


@pytest.mark.parametrize('path', CODE_FILES, ids=ids)
def test_child_python_processes_run_with_x_utf8(path: Path) -> None:
    _report(_child_python_problems(path), 'processus Python enfant sans -X utf8 (SPEC §0)')


def _cwd_problems(path: Path) -> list[str]:
    problems = []
    for node in ast.walk(_tree(path)):
        if isinstance(node, ast.Attribute) and node.attr in ('getcwd', 'getcwdb', 'cwd'):
            problems.append(f'{_where(path, node)}   ({node.attr})')
        elif (isinstance(node, ast.Call) and _call_name(node) in ('Path', 'PurePath')
              and len(node.args) <= 1 and not node.keywords
              and (not node.args or _constant(node.args[0]) in ('', '.', './'))):
            problems.append(f'{_where(path, node)}   (Path du dossier courant)')
    return problems


@pytest.mark.parametrize('path', NO_CWD_FILES, ids=ids)
def test_engine_store_lab_tools_never_read_the_working_directory(path: Path) -> None:
    _report(_cwd_problems(path), 'lecture du dossier courant (SPEC §0 : les chemins viennent de academy/paths.py)')


@pytest.mark.parametrize('path', CODE_FILES, ids=ids)
def test_no_not_implemented_error(path: Path) -> None:
    # SPEC §11.6: `grep -r NotImplementedError academy/` is empty (checked here on the code; lesson
    # text about Python exceptions may name it).
    assert 'NotImplementedError' not in _source(path), f'{_rel(path)} : NotImplementedError (SPEC §0, §11.6)'


def test_lab_child_uses_the_standard_library_only() -> None:
    stdlib = getattr(sys, 'stdlib_module_names', None)
    if stdlib is None:
        pytest.skip('sys.stdlib_module_names absent')
    modules = {_top(name) for node, name in _imported_modules(_tree(CHILD_FILE))
               if not (isinstance(node, ast.ImportFrom) and name != node.module)}
    assert modules <= set(stdlib) | {'__future__'}, sorted(modules - set(stdlib))
