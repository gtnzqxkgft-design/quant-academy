from __future__ import annotations

# Child process of the Coding Lab (SPEC §8):
#
#     python -X utf8 _child.py STUDENT_FILE TESTS_FILE      (cwd = the work directory, stdin closed)
#
# Standard library only: it never imports academy or Streamlit. Started by academy/lab/runner.py,
# which reads the last line of standard output that starts with RESULT_MARK.
#
# 1. reads the student source (UTF-8);
# 2. patches builtins.input to raise;
# 3. executes the student file with runpy.run_path(run_name='__main__') while capturing standard
#    output, inside `except (Exception, SystemExit)`: a student sys.exit() must not kill the runner.
#    This file is the only place of the code base allowed to catch SystemExit (SPEC §0);
# 4. wraps the resulting globals in a types.SimpleNamespace;
# 5. calls each test_* function of tests.py, in file order, with the parameters it declares among
#    m (the namespace), sortie (the captured output) and source (the student source);
# 6. prints one line: RESULT_MARK + JSON {"passed": n, "total": n, "failures": ["test_x : message"],
#    "erreur": str | null, "sortie": str} (ASCII-only JSON, so no console encoding can break it).
#
# An exception in the student file makes every test fail with the exception's last line (type and
# message, plus the line number in the student file; never a traceback of the runner). A missing
# name read through m, input() and sys.exit() get a French sentence instead. The captured output
# survives a student sys.stdout.close(); the report goes through a private duplicate of the
# standard output descriptor, and os._exit() ends the process right after it.

import builtins
import contextlib
import inspect
import io
import json
import os
import runpy
import sys
import traceback
import types

RESULT_MARK = 'QA-LAB-RESULTAT '
PARAMETERS = ('m', 'sortie', 'source')

# Bound before the student code runs, so that a script that rebinds these names in the shared
# modules cannot break the report.
_dumps = json.dumps
_signature = inspect.signature
_isfunction = inspect.isfunction
_namespace = types.SimpleNamespace
_string_io = io.StringIO
_redirect = contextlib.redirect_stdout
_run_path = runpy.run_path
_walk_tb = traceback.walk_tb
_EMPTY = inspect.Parameter.empty
_VAR_POSITIONAL = inspect.Parameter.VAR_POSITIONAL
_VAR_KEYWORD = inspect.Parameter.VAR_KEYWORD


class InputInterdit(RuntimeError):
    """input() called by a lab file (labs never read the keyboard, SPEC §3.5)."""


INPUT_MESSAGE = "input() est interdit dans un lab : écris les valeurs directement dans le fichier"


def _input_interdit(*args: object, **kwargs: object) -> str:
    raise InputInterdit(INPUT_MESSAGE)


class _Capture(io.StringIO):
    """Captured standard output that survives a student `sys.stdout.close()`."""

    def close(self) -> None:
        pass


def _same_file(first: str | None, second: str) -> bool:
    if not first:
        return False
    try:
        return os.path.normcase(os.path.abspath(first)) == os.path.normcase(os.path.abspath(second))
    except Exception:
        return False


def _text(exc: BaseException) -> str:
    try:
        lines = str(exc).strip().splitlines()
    except Exception:
        lines = ['message illisible']
    return lines[-1].strip() if lines else ''


def _student_line(exc: BaseException, student: str) -> int | None:
    line = None
    try:
        for frame, number in _walk_tb(exc.__traceback__):
            if _same_file(frame.f_code.co_filename, student):
                line = number
    except Exception:
        return None
    return line


def describe(exc: BaseException, student: str, module: object = None, *, where: str = 'de ton fichier') -> str:
    """One French line for an exception: type, last line of the message, line in `student`
    (`where` names that file: the student's file, or tests.py)."""
    if isinstance(exc, SystemExit):
        code = '' if exc.code is None else repr(exc.code)
        return (f"SystemExit : le script s'arrête avec sys.exit({code}) ; un fichier de lab ne doit pas "
                "arrêter Python")
    if isinstance(exc, InputInterdit):
        line = _student_line(exc, student)
        return INPUT_MESSAGE + (f' (ligne {line} {where})' if line is not None else '')
    if isinstance(exc, SyntaxError) and _same_file(exc.filename, student):
        return f'{type(exc).__name__} : {exc.msg} (ligne {exc.lineno} {where})'
    if (module is not None and isinstance(exc, AttributeError) and getattr(exc, 'obj', None) is module
            and getattr(exc, 'name', None)):
        return f"« {exc.name} » n'est pas défini dans ton fichier (nom absent ou mal orthographié)"
    message = _text(exc)
    text = type(exc).__name__ + (f' : {message}' if message else '')
    line = _student_line(exc, student)
    if line is not None:
        text += f' (ligne {line} {where})'
    return text


def _channel() -> io.TextIOBase:
    """A private copy of standard output: the student code may close or replace sys.stdout."""
    try:
        return os.fdopen(os.dup(sys.stdout.fileno()), 'w', encoding='utf-8')
    except Exception:
        return sys.__stdout__


def run(student: str, tests: str) -> dict[str, object]:
    """Execute the student file, then the tests; return the report (never raises)."""
    erreur: str | None = None
    source = ''
    try:
        with open(student, encoding='utf-8') as handle:
            source = handle.read()
    except Exception as exc:
        erreur = f'fichier illisible (il doit être enregistré en UTF-8) : {describe(exc, student)}'
    builtins.input = _input_interdit
    sys.argv = [student]
    sys.path[0] = os.path.dirname(os.path.abspath(student))
    capture = _Capture()
    globals_: dict[str, object] = {}
    if erreur is None:
        try:
            with _redirect(capture):
                globals_ = _run_path(student, run_name='__main__')
        except (Exception, SystemExit) as exc:   # the only SystemExit catch of the code base (§0)
            erreur = describe(exc, student)
    module = _namespace(**{name: value for name, value in globals_.items() if not name.startswith('__')})
    sortie = capture.getvalue()
    values = {'m': module, 'sortie': sortie, 'source': source}
    report: dict[str, object] = {'passed': 0, 'total': 0, 'failures': [], 'erreur': erreur, 'sortie': sortie}
    failures: list[str] = []
    try:
        with _redirect(_string_io()):
            definitions = _run_path(tests, run_name='tests_du_lab')
        functions = [(name, value) for name, value in definitions.items()
                     if name.startswith('test_') and _isfunction(value)]
    except (Exception, SystemExit) as exc:
        functions = []
        failures.append(f'tests.py : {describe(exc, tests, where="de tests.py")}')
    passed = 0
    for name, function in functions:
        if erreur is not None:
            failures.append(f'{name} : {erreur}')
            continue
        try:
            arguments: dict[str, object] = {}
            for parameter in _signature(function).parameters.values():
                if parameter.kind in (_VAR_POSITIONAL, _VAR_KEYWORD):
                    continue
                if parameter.name in values:
                    arguments[parameter.name] = values[parameter.name]
                elif parameter.default is _EMPTY:
                    raise TypeError(f'paramètre inconnu « {parameter.name} » (attendus : {", ".join(PARAMETERS)})')
            with _redirect(_string_io()):
                function(**arguments)
            passed += 1
        except AssertionError as exc:
            try:
                message = str(exc).strip()
            except Exception:
                message = ''
            failures.append(f'{name} : {message or "échec"}')
        except (Exception, SystemExit) as exc:
            failures.append(f'{name} : {describe(exc, student, module)}')
    report['passed'] = passed
    report['total'] = len(functions)
    report['failures'] = failures
    return report


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        sys.stderr.write('usage : python -X utf8 _child.py FICHIER_ELEVE FICHIER_TESTS\n')
        return 2
    channel = _channel()
    report = run(argv[1], argv[2])
    # Whatever the student code left in the standard buffers goes out BEFORE the report, and
    # nothing can follow it (os._exit: no atexit handler, no late flush): the runner reads the last
    # line that starts with RESULT_MARK. The leading newline keeps an unterminated stray write from
    # gluing onto the mark.
    for stream in (sys.stdout, sys.__stdout__, sys.stderr, sys.__stderr__):
        try:
            stream.flush()
        except Exception:
            pass
    channel.write('\n' + RESULT_MARK + _dumps(report, ensure_ascii=True) + '\n')
    channel.flush()
    os._exit(0)


if __name__ == '__main__':
    sys.exit(main(sys.argv))
