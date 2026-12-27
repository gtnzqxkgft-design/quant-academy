from __future__ import annotations

# Command line of the Coding Lab (SPEC §8), on the student's machine:
#
#   python -m academy.lab start LAB_ID      copies depart.py to travail/<LAB_ID>.py (never overwrites)
#                                           and the files of donnees.txt to travail/donnees/
#   python -m academy.lab check LAB_ID      runs tests.py against travail/<LAB_ID>.py in a child
#                                           process (timeout), prints the result, appends a lab_run
#                                           event to the store (pushed to Supabase when .env holds
#                                           the keys) and ALWAYS prints the receipt
#   python -m academy.lab list [MODULE]     lists the labs and their status (local store)
#
# Same commands through `python -m academy lab …` (academy/__main__.py calls main()). Exit codes:
# 0 success (for check: every test passes), 1 failure (also a closed pipe, `… | head`), 2 usage
# error, 130 Ctrl+C (French line, no traceback). All output is French. The Streamlit app never runs
# this code: it only reads lab_run events and pasted receipts.

import os
import signal
import sys
from collections.abc import Callable, Sequence
from datetime import datetime, timezone
from pathlib import Path

from academy.engine import rules
from academy.engine.model import Curriculum, Lab, is_id, module_of_id
from academy.lab import runner
from academy.lab.runner import LabError, LabResult
from academy.store.events import Event, make_receipt

PROG = 'python -m academy.lab'
USAGE = f"""Coding Lab — exercices de programmation sur ton ordinateur

  {PROG} start LAB        copie le fichier de départ dans travail/ (ne remplace jamais ton travail)
  {PROG} check LAB        lance les tests sur ton fichier, enregistre l'exécution, affiche le reçu
  {PROG} list [MODULE]    liste les labs et leur statut

LAB est un identifiant de lab, par exemple INFO-101.C2.L01 ; MODULE, par exemple INFO-101.
Équivalent : python -m academy lab start|check|list …"""

RECEIPT_LABEL = ("Reçu (non infalsifiable ; à coller dans l'application, écran Lab, si l'exécution "
                 "n'y apparaît pas) :")


def _out(text: str = '') -> None:
    print(text)


def _err(text: str) -> None:
    print(text, file=sys.stderr)


def _configure_output() -> None:
    """A console that cannot encode a character (Windows code page) prints '?' instead of failing."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, 'reconfigure', None)
        if callable(reconfigure):
            try:
                reconfigure(errors='replace')
            except Exception:
                pass


def _describe(exc: Exception) -> str:
    message = getattr(exc, 'message', None)
    if isinstance(message, str) and message:
        return message
    return f'{type(exc).__name__} : {exc}'


def _sentence(text: str) -> str:
    """A message printed on its own line starts with a capital letter."""
    return text[:1].upper() + text[1:]


def _seconds(value: float) -> str:
    return f'{value:.2f}'.replace('.', ',')


def _ordinal(rank: int) -> str:
    return '1re' if rank == 1 else f'{rank}e'


def _is_exam_lab(lab_id: str) -> bool:
    return is_id('exam_lab', lab_id)


# --- Content and store ------------------------------------------------------------------------------

def _curriculum() -> Curriculum | None:
    try:
        from academy.engine.content import load_curriculum
    except ImportError as exc:
        _err(f'Chargeur de contenu indisponible (academy/engine/content.py) : {exc}')
        return None
    try:
        return load_curriculum(strict=False)
    except Exception as exc:
        _err(f'Contenu illisible : {_describe(exc)}')
        return None


def _lab_id_argument(command: str, args: Sequence[str]) -> str | None:
    if len(args) != 1:
        _err(f'usage : {PROG} {command} LAB (par exemple {PROG} {command} INFO-101.C2.L01)')
        return None
    return args[0]


def _unknown_lab_hint(curriculum: Curriculum, lab_id: str) -> None:
    module_id = module_of_id(lab_id.strip().upper())
    if module_id is None:
        return
    marker = f'modules/{module_id}/'
    if any(marker in str(line) for line in curriculum.load_errors):
        _err(f'Le module {module_id} a des erreurs de chargement : python -m academy lint --module {module_id}')


def _lab_events() -> list[Event] | None:
    """lab_run events of the local store (no network call); None when the store cannot be read."""
    try:
        from academy.store.store import open_store
        store = open_store()
        return [event for event in store.load() if event.kind == 'lab_run']
    except Exception as exc:
        _err(f'Stockage illisible ({_describe(exc)}) : statut des labs inconnu.')
        return None


def _record(event: Event) -> tuple[bool, list[str]]:
    """Append the lab_run event to the store (and push it when a replica is configured).

    Return (stored locally, French lines to print). Never raises."""
    try:
        from academy.store.store import open_store
        store = open_store()
    except Exception as exc:
        return False, [f'Exécution non enregistrée : stockage local inaccessible ({_describe(exc)}).']
    if not store.writable:
        return False, ['Exécution non enregistrée : une réplique Supabase est configurée (SUPABASE_URL et '
                       "SUPABASE_KEY) sans QA_PASSCODE, donc le stockage est en lecture seule. Ajoute "
                       'QA_PASSCODE dans .env pour enregistrer les prochaines exécutions.']
    try:
        store.append([event])
    except Exception as exc:
        return False, [f'Exécution non enregistrée : {_describe(exc)}.']
    lines: list[str] = []
    status = store.status()
    if store.remote is None:
        lines.append(f'Exécution enregistrée dans le stockage local ({status.local_path}).')
        lines.append("Aucune réplique Supabase configurée (.env) : si tu utilises l'application sur un autre "
                     'appareil, colle-y le reçu ci-dessous.')
    else:
        try:
            pending = {item.event_id for item in store.local.unsynced(store.user_id)}
        except Exception:
            pending = {event.event_id}
        if event.event_id in pending:
            reason = status.last_error or status.remote
            lines.append(f'Exécution enregistrée localement ; envoi à Supabase impossible pour le moment '
                         f'({reason}). Colle le reçu ci-dessous dans l\'application, ou relance plus tard : '
                         'python -m academy sync')
        else:
            lines.append('Exécution enregistrée et envoyée à Supabase.')
    if status.temporary:
        lines.append(f'ATTENTION : stockage local temporaire ({status.local_path}) : academy/data/ n\'est pas '
                     'accessible en écriture ; garde le reçu.')
    return True, lines


# --- Output -----------------------------------------------------------------------------------------

def _print_result(result: LabResult, student: Path) -> None:
    _out(f'Lab {result.lab_id} — fichier testé : {student}')
    if result.ok:
        _out(f'Résultat : {result.passed}/{result.total} tests réussis (durée {_seconds(result.duration_s)} s). '
             'Tous les tests passent.')
        return
    _out(f'Résultat : {result.passed}/{result.total} tests réussis (durée {_seconds(result.duration_s)} s).')
    if result.timed_out:
        _out(f'Ton script a été arrêté : {result.erreur}')
    elif result.erreur:
        _out(f"Ton script s'arrête sur une erreur : {result.erreur}")
        _out("Aucun test ne peut réussir tant que le script ne s'exécute pas jusqu'au bout.")
    else:
        _out('Tests en échec :')
        for failure in result.failures:
            _out(f'  - {failure}')
        if result.total == 0:
            _out('  (aucun test exécuté : le fichier tests.py du lab est à signaler)')
    if result.sortie.strip():
        lines = result.sortie.rstrip('\n').split('\n')
        shown = lines[:rules.LAB_OUTPUT_SHOWN_LINES]
        _out(f'Sortie de ton script ({len(shown)} première(s) ligne(s) sur {len(lines)}) :'
             if len(lines) > len(shown) else 'Sortie de ton script :')
        for line in shown:
            _out(f'  | {line}')


# --- Commands ---------------------------------------------------------------------------------------

def cmd_start(args: Sequence[str]) -> int:
    lab_id = _lab_id_argument('start', args)
    if lab_id is None:
        return 2
    curriculum = _curriculum()
    if curriculum is None:
        return 1
    try:
        report = runner.prepare(curriculum, lab_id)
        lab = curriculum.lab(report.lab_id)
    except LabError as exc:
        _err(_sentence(exc.message))
        _unknown_lab_hint(curriculum, lab_id)
        return 1
    if report.created:
        _out(f'Fichier créé : {report.path}')
    else:
        _out(f"Ton fichier existe déjà ; il n'est pas modifié : {report.path}")
    for name in report.data_copied:
        _out(f'Données copiées : {report.path.parent / runner.DATA_SUBDIR / name}')
    if _is_exam_lab(lab.id):
        # The statement of an exam lab belongs to the exam paper (shown in the app during an
        # attempt); the command line does not print it ahead of time.
        _out("Lab d'examen : l'énoncé est dans ta copie d'examen, dans l'application.")
        _out(_exam_note())
    else:
        _print_statement(lab)
    _out(f'Ensuite : complète le fichier, puis lance {PROG} check {lab.id}')
    if report.data_missing:
        known = runner.unpublished_help(curriculum, report.data_missing)
        for name in report.data_missing:
            if name in known:
                _err(f'{known[name]}\nPuis relance : {PROG} start {lab.id}')
                continue
            _err(f'Données absentes du contenu : {name} (content/data/) ; le lab ne peut pas fonctionner, '
                 'signale-le (python -m academy lint).')
        return 1
    return 0


def _print_statement(lab: Lab) -> None:
    text = (lab.enonce or '').strip()
    if not text:
        return
    _out('')
    _out('Énoncé :')
    for line in text.split('\n'):
        _out(f'  {line}'.rstrip())
    _out('')


def _exam_note() -> str:
    return ("Lab d'examen : une exécution compte seulement pendant une copie ouverte de l'examen "
            f"(au plus {rules.DEADLINE_GRACE_S // 60} minutes après l'échéance).")


def cmd_check(args: Sequence[str]) -> int:
    lab_id = _lab_id_argument('check', args)
    if lab_id is None:
        return 2
    curriculum = _curriculum()
    if curriculum is None:
        return 1
    try:
        result = runner.check(curriculum, lab_id, timeout_s=rules.LAB_TIMEOUT_S)
    except LabError as exc:
        _err(_sentence(exc.message))
        _unknown_lab_hint(curriculum, lab_id)
        return 1
    _print_result(result, runner.work_file(result.lab_id))
    if _is_exam_lab(result.lab_id):
        _out(_exam_note())
    try:
        event = runner.result_event(result, datetime.now(timezone.utc))
    except Exception as exc:
        _err(f"Reçu impossible : {_describe(exc)}")
        return 1
    stored, lines = _record(event)
    for line in lines:
        _out(line)
    receipt_event = event if stored else runner.with_origine(event, 'recu')
    try:
        receipt = make_receipt(receipt_event)
    except Exception as exc:
        _err(f"Reçu impossible : {_describe(exc)}")
        return 1
    if not stored:
        _out("Colle le reçu ci-dessous dans l'application (écran Lab) pour enregistrer cette exécution.")
    _out(RECEIPT_LABEL)
    _out(receipt)
    return 0 if result.ok else 1


def cmd_list(args: Sequence[str]) -> int:
    if len(args) > 1:
        _err(f'usage : {PROG} list [MODULE]')
        return 2
    wanted = args[0].strip().upper() if args else None
    if wanted is not None and not is_id('module', wanted):
        _err(f'identifiant de module invalide : {args[0]!r} (exemple : INFO-101)')
        return 2
    curriculum = _curriculum()
    if curriculum is None:
        return 1
    groups: list[tuple[str, str, list[Lab]]] = []
    for module_id in sorted(curriculum.modules):
        if wanted is not None and module_id != wanted:
            continue
        module = curriculum.modules[module_id]
        labs = [lab for chapter in module.chapitres for lab in chapter.labs]
        if module.examen is not None:
            labs.extend(module.examen.labs)
        if labs:
            groups.append((module_id, module.titre, labs))
    if not groups:
        if wanted is not None:
            _err(f'Aucun lab pour le module {wanted}.')
        else:
            _err('Aucun lab dans le contenu.')
        if wanted is not None:
            _unknown_lab_hint(curriculum, wanted)
        return 1
    events = _lab_events()
    _out('Labs (statut lu dans le stockage local ; fichiers dans travail/) :' if events is not None
         else 'Labs (statut inconnu : stockage illisible) :')
    width = max(len(lab.id) for _, _, labs in groups for lab in labs)
    for module_id, titre, labs in groups:
        _out(f'{module_id} — {titre}')
        for lab in labs:
            _out(f'  {lab.id.ljust(width)}  {_status_text(lab, events)}')
    return 0


def _status_text(lab: Lab, events: list[Event] | None) -> str:
    suffix = " [lab d'examen]" if _is_exam_lab(lab.id) else ''
    started = runner.work_file(lab.id).is_file()
    if events is None:
        return ('fichier créé' if started else 'non commencé') + suffix
    status = runner.lab_status(events, lab.id)
    if status.passed:
        text = f'réussi (à la {_ordinal(status.first_pass_run or 1)} exécution ; {status.runs} exécution(s) en tout)'
    elif status.runs:
        text = (f'en cours : {status.runs} exécution(s), meilleur résultat '
                f'{status.best_passed}/{status.best_total}')
    elif started:
        text = 'commencé (fichier créé, aucune exécution enregistrée)'
    else:
        text = 'non commencé'
    return text + suffix


COMMANDS: dict[str, Callable[[Sequence[str]], int]] = {
    'start': cmd_start,
    'check': cmd_check,
    'list': cmd_list,
}


class Interrupted(Exception):
    """Ctrl+C during a command. SPEC §0 lets only academy/lab/_child.py catch a BaseException, so the
    SIGINT handler of main() raises this Exception instead of KeyboardInterrupt (French message, no
    English traceback; the child of `check` is killed by runner._run_child's finally clause)."""


def _on_ctrl_c(_signum: int, _frame: object) -> None:
    raise Interrupted()


def _catch_ctrl_c() -> object:
    try:
        return signal.signal(signal.SIGINT, _on_ctrl_c)
    except Exception:                     # not the main thread: keep the default behaviour
        return None


def _restore_ctrl_c(previous: object) -> None:
    if previous is None:
        return
    try:
        signal.signal(signal.SIGINT, previous)   # type: ignore[arg-type]
    except Exception:
        pass


def _silence_stdout() -> None:
    """Point stdout at the null device, so that the final flush at exit does not fail again."""
    try:
        with open(os.devnull, 'wb') as sink:
            os.dup2(sink.fileno(), sys.stdout.fileno())
    except Exception:
        pass


def main(argv: Sequence[str] | None = None) -> int:
    """Dispatch `python -m academy.lab <command> …`; return the exit code."""
    _configure_output()
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        _err(USAGE)
        return 2
    if args[0] in ('-h', '--help', 'aide', 'help'):
        _out(USAGE)
        return 0
    command = COMMANDS.get(args[0])
    if command is None:
        _err(f'Commande inconnue : {args[0]!r}\n\n{USAGE}')
        return 2
    previous = _catch_ctrl_c()
    try:
        return command(args[1:])
    except Interrupted:
        _err('Interrompu (Ctrl+C) : la commande s\'arrête là.')
        return 130
    except BrokenPipeError:
        _silence_stdout()                 # the reader left (`… | head`): nothing to report
        return 1
    except Exception as exc:
        _err(f'Erreur inattendue du Coding Lab ({type(exc).__name__} : {exc}) ; signale le problème avec '
             'ce message.')
        return 1
    finally:
        _restore_ctrl_c(previous)


if __name__ == '__main__':
    sys.exit(main())
