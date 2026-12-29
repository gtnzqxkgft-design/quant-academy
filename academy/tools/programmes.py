from __future__ import annotations

# Programs of the course (docs/quant_academy/V2.md §4.1): what the author wrote is run, and refused when the result
# is not the one written next to it. Three kinds of question: `code` without lab (E057), `ordre` with forme = 'code'
# and `texte` with forme = 'sortie' (E058); W009 is a warning about a question that teaches less than it could.
#
# Everything is run by academy/lab/epreuve.py, the file the app itself uses, in ONE child process per call of
# check() (one per chapter), in an empty folder, without the environment's secrets, for
# rules.PROGRAM_CHECK_TIMEOUT_S at most. Nothing is run when the text of a question is already refused (an import
# outside the list, for example). Results are kept for the life of the process: the exporter reads from them what
# each wrong program gives (`donne`), which is how the app recognises a typical mistake.
#
# Public API: check(items), exported(programme), run_jobs(jobs), spec(programme), output_shown.

import ast
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from academy.engine import grading, rules
from academy.engine.model import Item, Part, Programme

EPREUVE_PATH = Path(__file__).resolve().parents[1] / 'lab' / 'epreuve.py'
EXAMPLES_PATH = Path(__file__).with_name('programmes_exemples.json')      # programs of students and their verdicts
RECORDED_PATH = Path(__file__).with_name('programmes_enregistres.json')   # results of the programs with NumPy or pandas (recorded)
FILE_NAME_RE = re.compile(r'[a-z0-9][a-z0-9_-]{0,30}\.(?:csv|txt|json)\Z')
_TOLERANCE_RE = re.compile(r'[0-9]+(?:\.[0-9]+)?(?:e-?[0-9]+)?\Z')
_IMPORT_RE = re.compile(r'^[ ]*(?:from|import)[ ]+([A-Za-z_][\w.]*)', re.MULTILINE)
_NUMBER_RE = re.compile(r'[0-9][0-9_]*(?:\.[0-9]+)?')
_HIDDEN_ENV = ('SUPABASE_URL', 'SUPABASE_KEY', 'QA_PASSCODE')              # as in academy/lab/runner.py
_SHOWN_CHARS = 120                                                         # of an output quoted in a message

# The child: reads the jobs on its standard input, writes one JSON line per finished job, so that a job that never
# ends is named and the others are not lost. A program's own prints never reach this output (epreuve redirects them).
_CHILD = r'''
import importlib.util, json, os, shutil, sys
if os.environ.get('QA_SANS_NUMPY') == 'oui':          # as on the site's builder: an import of these two fails
    sys.modules.update(numpy=None, pandas=None)
spec = importlib.util.spec_from_file_location('epreuve', sys.argv[1])
epreuve = importlib.util.module_from_spec(spec)
spec.loader.exec_module(epreuve)
try:
    import resource
    resource.setrlimit(resource.RLIMIT_AS, (int(sys.argv[2]), int(sys.argv[2])))
except Exception:
    pass

def programme(job):
    given = job['spec']
    donne, problemes = epreuve.preparer(given)
    if problemes:
        return {'problemes': problemes, 'donne': donne, 'pieges': []}
    vus = {**given, 'pieges': [{'donne': d} for d in donne]}
    return {'problemes': [], 'donne': donne, 'pieges': [epreuve.verifier(p['programme'], vus).get('piege') for p in given['pieges']]}

FAIRE = {
    'programme': programme,
    'ordres': lambda job: {'lancer': epreuve.lancer('\n'.join(job['lignes'])), 'ordres': epreuve.ordres(job['lignes'])},
    'lancer': lambda job: epreuve.lancer(job['source'], job.get('spec')),
    'verifier': lambda job: epreuve.verifier(job['source'], job['spec']),
}
sortie, dossier = sys.stdout, os.getcwd()

def vide(k=0):          # before each program and each test, as app/src/python/worker.ts does
    os.chdir(dossier)
    for nom in os.listdir(dossier):
        shutil.rmtree(nom) if os.path.isdir(nom) else os.unlink(nom)

epreuve.signal = vide
for job in json.load(sys.stdin):
    vide()
    sortie.write(json.dumps(FAIRE[job['faire']](job), ensure_ascii=False) + '\n')
    sortie.flush()
'''

_results: dict[str, Any] = {}          # job (as JSON) -> its result
_TOOLS_RE = re.compile(r'(?:\b|\\n)(?:import|from) (?:' + '|'.join(rules.PROGRAM_TOOLS) + r')\b')


class ProgramsStopped(Exception):
    """The child process stopped before the end: `done` results are known, `reason` says why in French."""

    def __init__(self, done: list[Any], reason: str) -> None:
        super().__init__(reason)
        self.done = done
        self.reason = reason


@dataclass(frozen=True)
class Finding:
    item: Item
    part: Part
    code: str              # E057, E058 or W009
    message: str           # French, with the value obtained

    def __str__(self) -> str:
        part = f', partie {self.part.id}' if self.part.id else ''
        return f'[{self.code}] item {self.item.id}{part} : {self.message}'


# --- The child process ----------------------------------------------------------------------------------

def _with_tools(key: str) -> bool:
    """`key` is JSON: in it, a new line is the two characters \\n, stuck to the word that follows."""
    return _TOOLS_RE.search(key) is not None


def tools_here() -> bool:
    """Whether NumPy and pandas are installed on this machine (QA_SANS_NUMPY=oui: do as if they were not, like the site's builder)."""
    return os.environ.get('QA_SANS_NUMPY') != 'oui' and all(importlib.util.find_spec(name) is not None for name in rules.PROGRAM_TOOLS)


def _recorded_name(key: str) -> str:
    return hashlib.sha256(EPREUVE_PATH.read_bytes() + key.encode()).hexdigest()[:24]


def recorded() -> dict[str, Any]:
    """What the programs with NumPy or pandas gave on the machine of the author: the site is built on a machine that has
    neither. The name of a result depends on the program and on epreuve.py: a change of either asks for a new record."""
    return json.loads(RECORDED_PATH.read_text(encoding='utf-8')) if RECORDED_PATH.exists() else {}


def record() -> int:
    """Writes the results of this process for the programs with NumPy or pandas (export_web --enregistrer). Their number."""
    found = {_recorded_name(key): result for key, result in _results.items() if _with_tools(key)}
    RECORDED_PATH.write_text(json.dumps(dict(sorted(found.items())), ensure_ascii=False, indent=0) + '\n', encoding='utf-8')
    return len(found)


def _run_child(jobs: Sequence[Mapping[str, Any]], timeout_s: float) -> list[Any]:
    env = {name: value for name, value in os.environ.items() if name not in _HIDDEN_ENV and not name.startswith('PYTHON')}
    env['OPENBLAS_NUM_THREADS'] = '1'
    memory = rules.PROGRAM_TOOLS_MEMORY_BYTES if _with_tools(json.dumps(jobs)) else rules.PROGRAM_CHECK_MEMORY_BYTES
    command = [sys.executable, '-X', 'utf8', '-I', '-c', _CHILD, str(EPREUVE_PATH), str(memory)]
    with tempfile.TemporaryDirectory(prefix='qa-programmes-', ignore_cleanup_errors=True) as folder:
        try:
            done = subprocess.run(command, cwd=folder, input=json.dumps(jobs), capture_output=True, text=True, encoding='utf-8',
                                  errors='replace', timeout=timeout_s, env=env)
            output, reason = done.stdout, ''
            if done.returncode != 0:
                last = (done.stderr.strip().splitlines() or ['sans message'])[-1]
                reason = f'le contrôle s\'est arrêté sur cette question : {last}'
        except subprocess.TimeoutExpired as exc:
            raw = exc.stdout or b''
            output = raw.decode('utf-8', 'replace') if isinstance(raw, bytes) else raw
            reason = f'le contrôle a duré plus de {timeout_s:g} s et s\'est arrêté sur cette question'
    results = [json.loads(line) for line in output.split('\n')[:-1]]            # an unfinished last line is dropped
    if len(results) < len(jobs):
        raise ProgramsStopped(results, reason or 'le contrôle s\'est arrêté sur cette question')
    return results


def run_jobs(jobs: Sequence[Mapping[str, Any]], *, timeout_s: float = rules.PROGRAM_CHECK_TIMEOUT_S) -> list[Any]:
    """The result of every job, in order, from one child process; a job already done in this process is not run
    again. A job is {'faire': 'programme' | 'ordres' | 'lancer' | 'verifier', …} (see _CHILD). Raise ProgramsStopped."""
    keys = [json.dumps(job, ensure_ascii=False, sort_keys=True) for job in jobs]
    todo = {key: job for key, job in zip(keys, jobs) if key not in _results}
    if any(map(_with_tools, todo)) and not tools_here():
        known_results = recorded()
        for key in [key for key in todo if _with_tools(key)]:
            result = known_results.get(_recorded_name(key))
            if result is None:
                raise RuntimeError('un programme avec NumPy ou pandas n\'a pas de résultat enregistré : lance '
                                   '« python3 -m academy.tools.export_web --out DOSSIER --enregistrer » là où ils sont installés')
            _results[key] = result
            del todo[key]
    if todo:
        try:
            _results.update(zip(todo, _run_child(list(todo.values()), timeout_s)))
        except ProgramsStopped as stopped:
            _results.update(zip(todo, stopped.done))
            known = []
            for key in keys:
                if key not in _results:
                    break
                known.append(_results[key])
            raise ProgramsStopped(known, stopped.reason) from None
    return [_results[key] for key in keys]


# --- What the corrector and the app receive ----------------------------------------------------------------

def spec(programme: Programme) -> dict[str, Any]:
    """The program as epreuve.verifier reads it (type Programme of app/src/content/types.ts), each typical mistake
    with its own wrong program, which only the author's side uses."""
    return {
        'depart': programme.depart, 'corrige': programme.corrige, 'limite_s': programme.limite_s,
        'fichiers': dict(programme.fichiers),
        'interdit': [{'mot': rule.mot, 'message_md': rule.message} for rule in programme.interdit],
        'tests': [{'appel': test.appel, 'sortie': test.sortie, 'attendu': test.attendu, 'tolerance': test.tolerance,
                   'avec': test.avec, 'cache': test.cache, 'message_md': test.message} for test in programme.tests],
        'pieges': [{'erreur': trap.erreur, 'retour_md': trap.retour, 'programme': trap.programme} for trap in programme.pieges],
    }


def _job(part: Part) -> dict[str, Any]:
    if part.programme is not None:
        return {'faire': 'programme', 'spec': spec(part.programme)}
    if part.type == grading.ORDER_TYPE:
        return {'faire': 'ordres', 'lignes': [choice.texte for choice in part.choix]}
    return {'faire': 'lancer', 'source': (part.affiche or '') + '\n'}


def exported(programme: Programme) -> dict[str, Any]:
    """The program as the app receives it: `donne` (what each wrong program gives, one result per test) in place of
    the wrong programs, which stay with the author."""
    out = spec(programme)
    result = run_jobs([{'faire': 'programme', 'spec': out}])[0]
    out['pieges'] = [{'erreur': trap['erreur'], 'retour_md': trap['retour_md'], 'donne': donne}
                     for trap, donne in zip(out['pieges'], result['donne'])]
    return out


# --- What the text of a question already says ----------------------------------------------------------------

def concerned(part: Part) -> bool:
    """A part whose content is a program that check() reads and runs."""
    return part.programme is not None or part.affiche is not None or (
        part.type == grading.ORDER_TYPE and part.forme == grading.CODE)


def _imports(source: str) -> list[str]:
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError):          # a start to correct may be wrong on purpose
        return [name.split('.')[0] for name in _IMPORT_RE.findall(source)]
    found = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            found += [alias.name.split('.')[0] for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            found.append((node.module or '').split('.')[0])
    return found


def _module_problems(name: str, source: str, *, seeded: bool = True) -> list[str]:
    found = _imports(source)
    out = [f'{name} : module « {module} » absent de l\'app (modules permis : {", ".join(rules.PROGRAM_MODULES)})'
           for module in dict.fromkeys(found) if module not in rules.PROGRAM_MODULES]
    if seeded and 'random' in found and not re.search(r'\bseed\(\s*[^)\s]|\bRandom\(\s*[^)\s]', source):
        out.append(f'{name} : « random » sans « random.seed(…) » donne un résultat différent à chaque lancer')
    return out


def _length_problem(name: str, source: str) -> list[str]:
    lines = source.rstrip('\n').count('\n') + 1
    return [f'{name} : {lines} lignes, {rules.PROGRAM_MAX_LINES} au plus'] if lines > rules.PROGRAM_MAX_LINES else []


def _expression(text: str) -> str:
    """'' when `text` is a Python expression, else why not."""
    try:
        compile(text, '<appel>', 'eval', dont_inherit=True)
    except (SyntaxError, ValueError) as exc:
        return str(getattr(exc, 'msg', exc))
    return ''


def _is_value(text: str) -> bool:
    try:
        ast.literal_eval(text)
    except (ValueError, SyntaxError, TypeError, MemoryError, RecursionError):
        return False
    return True


def _only_assigns(text: str) -> bool:
    """« avec » is made of assignments `nom = valeur` and of nothing else."""
    try:
        body = ast.parse(text).body
    except (SyntaxError, ValueError):
        return False
    return bool(body) and all(isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name)
                              for node in body)


def _test_problems(programme: Programme) -> list[str]:
    out = []
    count = len(programme.tests)
    if not rules.PROGRAM_TESTS_MIN <= count <= rules.PROGRAM_TESTS_MAX:
        out.append(f'{count} test(s) [[….test]] : de {rules.PROGRAM_TESTS_MIN} à {rules.PROGRAM_TESTS_MAX}')
    for number, test in enumerate(programme.tests, 1):
        name = f'test n° {number}'
        if (test.appel is not None) is test.sortie:
            out.append(f'{name} : {"« appel » et « sortie » ensemble" if test.sortie else "ni « appel » ni « sortie = true »"} ; '
                       'un test contrôle une chose')
        elif test.appel is not None:
            problem = _expression(test.appel)
            if problem:
                out.append(f'{name} : appel « {test.appel} » illisible ({problem})')
            if not _is_value(test.attendu):
                out.append(f'{name} : attendu « {test.attendu} » n\'est pas une valeur Python ; un texte garde ses '
                           f'guillemets : attendu = "\'{test.attendu}\'"')
        if not test.message.strip():
            out.append(f'{name} : « message » vide ; écris une question courte, sans la réponse')
        if not _TOLERANCE_RE.match(test.tolerance):
            out.append(f'{name} : tolerance « {test.tolerance} » : un nombre positif écrit avec un point, par exemple \'0.01\'')
        if test.avec is not None and not _only_assigns(test.avec):
            out.append(f'{name} : avec « {test.avec} » : seulement des données de départ, « nom = valeur »')
    if programme.tests and programme.tests[0].cache:
        out.append('test n° 1 : caché ; le premier test se montre, sinon l\'étudiant ne sait pas ce qu\'on attend')
    return out


def _programs(part: Part) -> list[tuple[str, str]]:
    """(name in a message, source) of every program of a part, the ones the student sees first."""
    if part.programme is not None:
        own = part.programme
        return [('départ', own.depart), ('corrigé', own.corrige),
                *((f'piège « {trap.erreur} »', trap.programme) for trap in own.pieges)]
    if part.affiche is not None:
        return [('affiche', part.affiche)]
    return [('elements', '\n'.join(choice.texte for choice in part.choix))]


def _written_problems(part: Part) -> list[str]:
    """E057 or E058 that need no run. While there is one, nothing of this question is run."""
    out = []
    for name, source in _programs(part):
        out += _module_problems(name, source, seeded=name != 'départ') + _length_problem(name, source)
    programme = part.programme
    if programme is None:
        return out
    out += _test_problems(programme)
    out += [f'interdit « {rule.mot} » : « message » vide' for rule in programme.interdit if not rule.message.strip()]
    out += [f'piège « {trap.erreur} » : « retour » vide ; écris la question qui fait voir l\'erreur'
            for trap in programme.pieges if not trap.retour.strip()]
    out += [f'fichiers : nom « {name} » refusé (minuscules, chiffres, tirets, puis .csv, .txt ou .json)'
            for name, _ in programme.fichiers if not FILE_NAME_RE.match(name)]
    size = sum(len(text) for _, text in programme.fichiers)
    if size > rules.PROGRAM_FILES_MAX_CHARS:
        out.append(f'fichiers : {size} caractères en tout, {rules.PROGRAM_FILES_MAX_CHARS} au plus')
    return out


def _digits_warning(name: str, text: str) -> list[str]:
    for number in _NUMBER_RE.findall(text):
        digits = sum(char.isdigit() for char in number)
        if digits > rules.PROGRAM_MAX_DIGITS:
            return [f'{name} : « {number} » a {digits} chiffres ; arrondis le résultat dans le programme']
    return []


def _warnings(part: Part) -> list[str]:
    out = []
    for name, source in _programs(part)[:2]:                 # the student sees neither the wrong programs …
        for number, line in enumerate(source.split('\n'), 1):
            if len(line) > rules.PROGRAM_LINE_CHARS:
                out.append(f'{name}, ligne {number} : {len(line)} caractères, {rules.PROGRAM_LINE_CHARS} tiennent sur un '
                           'téléphone')
                break                                        # … nor a list of the same remark
    programme = part.programme
    if programme is None:
        return out + [warning for text in part.acceptees if part.affiche is not None
                      for warning in _digits_warning('acceptees', text)]
    called = {test.attendu for test in programme.tests if test.appel is not None}
    varied = len(called) > 1 or any(test.avec for test in programme.tests)
    numbers = {number for test in programme.tests for number in _NUMBER_RE.findall(test.attendu)}      # none: only words
    if numbers and not varied and not numbers & {rule.mot for rule in programme.interdit}:
        out.append('rien ne repère un résultat recopié à la main : ajoute un test avec « avec », un deuxième appel au '
                   'résultat différent, ou le résultat lui-même dans « interdit »')
    if len(programme.pieges) < rules.PROGRAM_TRAPS_MIN:
        out.append(f'{len(programme.pieges)} piège(s) : écris les programmes faux les plus fréquents, au moins '
                   f'{rules.PROGRAM_TRAPS_MIN}')
    for number, test in enumerate(programme.tests, 1):
        out += _digits_warning(f'test n° {number}, attendu', test.attendu)
    return out


# --- What a run says ------------------------------------------------------------------------------------------

def output_shown(text: str) -> str:
    """An output quoted in a message: its lines joined by « ⏎ », cut when it is long."""
    shown = text.rstrip('\n').replace('\n', ' ⏎ ')
    return shown if len(shown) <= _SHOWN_CHARS else shown[:_SHOWN_CHARS - 1] + '…'


def _failure(result: Mapping[str, Any]) -> str:
    """The Python error or the limit that ended a run, '' when it went to its end."""
    error, stop = result.get('erreur'), result.get('arret')
    if error:
        where = f'ligne {error["ligne"]}, ' if error['ligne'] else ''
        return f'erreur Python, {where}{error["brut"]}'
    if stop:
        where = f' (ligne {stop["ligne"]})' if stop['ligne'] else ''
        return {'tours': f'la boucle ne s\'arrête pas{where}', 'temps': f'trop long{where}',
                'sortie': f'trop de texte affiché{where}', 'memoire': f'trop de mémoire{where}'}[stop['cause']]
    return ''


def _verdict_text(verdict: Mapping[str, Any], programme: Programme) -> str:
    state = verdict['etat']
    if state == 'juste':
        return 'tous les tests passent'
    if state == 'a_completer':
        return f'il reste un « ___ » à la ligne {verdict["ligne"]}'
    if state == 'consigne':
        return f'il emploie « {programme.interdit[verdict["regle"]].mot} », que la question interdit'
    if state in ('erreur', 'arret'):
        return _failure(verdict)
    index = verdict['rate']
    test, result = programme.tests[index], verdict['tests'][index]
    where = f'test n° {index + 1}'
    if test.avec:
        where += f' (avec « {test.avec} »)'
    if result['absent']:
        return f'{where} : il n\'y a pas de « {result["absent"]} » dans le programme'
    problem = _failure(result)
    if problem:
        return f'{where} : {problem}'
    if test.appel is None:
        return f'{where} : affiche « {output_shown(result["donne"])} », pas « {output_shown(test.attendu)} »'
    return f'{where} : « {test.appel} » donne {result["donne"]}, pas {test.attendu}'


def _program_findings(programme: Programme, result: Mapping[str, Any]) -> list[str]:
    out = []
    for problem in result['problemes']:
        where, _, index = problem['ou'].partition(':')
        if where == 'corrige':
            out.append(f'le corrigé n\'est pas juste : {_verdict_text(problem["verdict"], programme)}')
        elif where == 'depart':
            out.append('le départ est déjà juste : tous les tests passent sans rien écrire')
        elif 'double' in problem:
            other = programme.pieges[problem['double']]
            out.append(f'piège « {programme.pieges[int(index)].erreur} » : il donne à chaque test la même chose que le piège '
                       f'« {other.erreur} » ; ajoute un test qui les sépare, ou retire l\'un des deux')
        else:
            out.append(f'piège « {programme.pieges[int(index)].erreur} » : ce programme doit tourner et donner un mauvais '
                       f'résultat ; ici, {_verdict_text(problem["verdict"], programme)}')
    for index, found in enumerate(result['pieges']):
        if found != index:
            other = f'celui de « {programme.pieges[found].erreur} »' if isinstance(found, int) else 'aucun'
            out.append(f'piège « {programme.pieges[index].erreur} » : il ne reçoit pas son propre retour, mais {other}')
    return out


def _order_findings(part: Part, result: Mapping[str, Any]) -> list[str]:
    run = result['lancer']
    problem = _failure(run) or ('' if run['sortie'].strip() else 'il n\'affiche rien')
    if problem:
        return [f'le programme, dans l\'ordre écrit, ne convient pas : {problem}']
    found = [','.join(map(str, order)) for order in result['ordres']]
    if len(found) > rules.ORDER_MAX_RIGHT:
        return [f'{len(found)} ordres justes, {rules.ORDER_MAX_RIGHT} au plus : ces lignes ne dépendent pas assez l\'une de '
                'l\'autre']
    if sorted(found[1:]) != sorted(part.acceptees):
        to_paste = 'acceptees = [' + ', '.join(f"'{order}'" for order in found[1:]) + ']'
        return [f'autres ordres justes : écris « {to_paste} »' if found[1:] else
                'aucun autre ordre n\'affiche la même chose : retire « acceptees »']
    return []


def _output_findings(part: Part, run: Mapping[str, Any]) -> list[str]:
    problem = _failure(run) or ('' if run['sortie'].strip() else 'il n\'affiche rien')
    if problem:
        return [f'le programme montré ne convient pas : {problem}']
    return [f'le programme affiche « {output_shown(run["sortie"])} », pas « {output_shown(text)} » (acceptees)'
            for text in part.acceptees if grading.output_form(text) != grading.output_form(run['sortie'])]


# --- The check --------------------------------------------------------------------------------------------------

def check(items: Iterable[Item], *, execute: bool = True, timeout_s: float = rules.PROGRAM_CHECK_TIMEOUT_S) -> list[Finding]:
    """E057, E058 and W009 of the programs of these items (a chapter), run together in one child process.
    execute=False keeps what the text alone says."""
    findings: list[Finding] = []
    to_run: list[tuple[Item, Part, str]] = []
    for item in items:
        for part in item.parts:
            if not concerned(part):
                continue
            code = 'E057' if part.programme is not None else 'E058'
            written = _written_problems(part)
            findings += [Finding(item, part, code, message) for message in written]
            findings += [Finding(item, part, 'W009', message) for message in _warnings(part)]
            if not written:
                to_run.append((item, part, code))
    if not execute or not to_run:
        return findings
    stopped = ''
    try:
        results = run_jobs([_job(part) for _, part, _ in to_run], timeout_s=timeout_s)
    except ProgramsStopped as stop:
        results, stopped = stop.done, stop.reason
    for (item, part, code), result in zip(to_run, results):
        if part.programme is not None:
            messages = _program_findings(part.programme, result)
        else:
            messages = (_order_findings if part.type == grading.ORDER_TYPE else _output_findings)(part, result)
        findings += [Finding(item, part, code, message) for message in messages]
    if stopped:
        item, part, code = to_run[len(results)]
        left = len(to_run) - len(results) - 1
        findings.append(Finding(item, part, code, stopped + (f' ; {left} autre(s) programme(s) non contrôlé(s)' if left else '')))
    return findings
