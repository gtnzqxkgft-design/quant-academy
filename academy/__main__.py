from __future__ import annotations

# Command line of Quant Academy (SPEC §1). Every command prints French and returns a non-zero code
# on failure (1: failure, 2: usage error).
#
#   python -m academy lint [--module ID]        content linter (academy.tools.validate.main)
#   python -m academy doctor                    Python, dependencies, content, store (forced probe),
#                                               durability, row counts
#   python -m academy export FICHIER.json       progress export (§7.4), after a forced full sync
#   python -m academy import FICHIER.json       union import (§7.4), after a forced full sync
#   python -m academy sync                      forced full pull and push
#   python -m academy lab …                     = python -m academy.lab … (start, check, list)
#
# lint, lab and the content loader are other packages' files: they are imported only by the
# command that needs them, with a French message when they are absent. Never imports streamlit.
#
# Integration review: `export` never replaces an existing file (exporting from a device that holds
# fewer events would otherwise overwrite a more complete backup) and writes through a temporary
# sibling (an interrupted export leaves no truncated file); file errors are described in French;
# `doctor` also prints the academy and rules versions, warns when a setting is defined in
# .streamlit/secrets.toml (read by the app) but not in .env (read by the command line) or differs
# between the two, warns about QA_DATA_DIR (honoured by the app only), and ends with the store
# conditions of the summative assessments (complete, durable, writable: SPEC §6.3, §7.4); a closed
# output pipe (`… | head`) ends the command without a traceback (run()).
#
# Review M10: the student's time zone (QA_TZ, engine/localtime.py) is applied before the export
# snapshot is built (its "today" and its dates are local days), and `doctor` reports it, with a
# warning when it falls back to UTC (time-zone database missing, or unknown name).

import importlib.util
import json
import os
import platform
import sys
import tomllib
from collections.abc import Callable, Sequence
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path

PROG = 'python -m academy'
USAGE = f"""Quant Academy — ligne de commande

  {PROG} lint [--module ID]       vérifie le contenu (linter)
  {PROG} doctor                   diagnostic : Python, dépendances, contenu, stockage
  {PROG} export FICHIER.json      exporte ta progression
  {PROG} import FICHIER.json      importe une progression exportée (union, ne supprime rien)
  {PROG} sync                     synchronisation complète avec Supabase (lecture puis envoi)
  {PROG} lab start|check|list …   Coding Lab (identique à python -m academy.lab …)"""

# (distribution, use, required): checked by `doctor` through importlib.metadata (nothing imported).
DEPENDENCIES: tuple[tuple[str, str, bool], ...] = (
    ('streamlit', "l'application", True),
    ('pandas', "l'application et les données figées", True),
    ('supabase', 'la réplique Supabase', True),
    ('postgrest', 'la réplique Supabase', True),
    ('python-dotenv', 'le fichier .env', True),
    ('pytest', 'les tests', False),
    ('sympy', "l'oracle des tests", False),
    ('notebook', 'les notebooks de projet (machine de l’étudiant)', False),
)

REMOTE_LABELS = {
    'non_configure': 'non configuré',
    'ok': 'accessible',
    'table_absente': 'table academy_events absente',
    'acces_refuse': 'accès refusé',
    'injoignable': 'injoignable',
}
REMOTE_ADVICE = {
    'table_absente': 'colle academy/store/schema.sql dans Supabase > SQL Editor > Run (réexécutable).',
    'acces_refuse': 'SUPABASE_KEY doit être la clé secrète du projet (« secret » ou « service_role »), pas la clé '
                    'publique ; pour remettre les droits, réexécute academy/store/schema.sql.',
    'injoignable': 'projet Supabase en pause, URL ou clé SUPABASE_KEY erronée, ou réseau indisponible : '
                   'vérifie les secrets, réessaie plus tard ou réactive le projet dans Supabase.',
}


def _out(text: str = '') -> None:
    print(text)


def _err(text: str) -> None:
    print(text, file=sys.stderr)


def _configure_output() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, 'reconfigure', None)
        if callable(reconfigure):
            try:
                reconfigure(errors='replace')
            except Exception:
                pass


# --- Lazy access to the other packages -----------------------------------------------------------

def _open_store() -> object | None:
    """open_store() with a French message on failure (None)."""
    try:
        from academy.store.store import open_store
        return open_store()
    except Exception as exc:
        _err(f'Stockage indisponible : {_describe(exc)}')
        return None


def _describe(exc: Exception) -> str:
    message = getattr(exc, 'message', None)
    if isinstance(message, str) and message:
        return message
    return f'{type(exc).__name__} : {exc}'


def _file_error(exc: OSError) -> str:
    """French description of a file error (the operating system's message is English)."""
    if isinstance(exc, FileNotFoundError):
        return 'fichier ou dossier introuvable'
    if isinstance(exc, IsADirectoryError):
        return "c'est un dossier, pas un fichier"
    if isinstance(exc, NotADirectoryError):
        return "un élément du chemin n'est pas un dossier"
    if isinstance(exc, PermissionError):
        return 'permission refusée'
    if isinstance(exc, FileExistsError):
        return 'le fichier existe déjà'
    return f'{type(exc).__name__} : {exc}'


def _load_curriculum() -> object | None:
    """content.load_curriculum(strict=False), or None with a French message."""
    try:
        from academy.engine.content import load_curriculum
    except ImportError as exc:
        _err(f"Chargeur de contenu indisponible (academy/engine/content.py) : {exc}")
        return None
    try:
        return load_curriculum(strict=False)
    except Exception as exc:
        _err(f'Contenu illisible : {_describe(exc)}')
        return None


def _configure_zone() -> object | None:
    """localtime.configure(QA_TZ from .env / the environment); the Zone, or None when unavailable."""
    try:
        from academy.engine import localtime
        from academy.store.store import read_settings
        return localtime.configure(read_settings(None).get(localtime.SETTING))
    except Exception:
        return None


def _snapshot(store: object, curriculum: object | None) -> dict[str, object] | None:
    """dashboard.snapshot of the current state when the engine is available and no attempt is open
    (§5.4: no content-bearing export during an assessment); None otherwise."""
    if curriculum is None:
        return None
    _configure_zone()
    try:
        from academy.engine import dashboard, mastery
        status = store.status()                                   # type: ignore[attr-defined]
        now = datetime.now(timezone.utc)
        state = mastery.reduce(store.load(), curriculum, now,     # type: ignore[attr-defined]
                               complete=status.complete, durable=status.durable, writable=status.writable)
        if getattr(state, 'open_attempt', None) is not None:
            return None
        snapshot = dashboard.snapshot(curriculum, state, now)
    except Exception:
        return None
    return snapshot if isinstance(snapshot, dict) else None


def _print_sync(report: object) -> None:
    status = report.status                                        # type: ignore[attr-defined]
    _out(f'Stockage distant : {REMOTE_LABELS.get(status.remote, status.remote)}')
    if status.remote == 'ok':
        _out(f'  événements reçus : {report.pulled}, envoyés : {report.pushed}')   # type: ignore[attr-defined]
    for conflict in report.conflicts:                             # type: ignore[attr-defined]
        _out(f'  conflit {conflict.event_id} : {conflict.detail}')
    if status.last_error:
        _out(f'  dernier message : {status.last_error}')
    advice = REMOTE_ADVICE.get(status.remote)
    if advice:
        _out(f'  {advice}')


# --- Commands --------------------------------------------------------------------------------------

def cmd_lint(args: Sequence[str]) -> int:
    try:
        from academy.tools import validate
    except ImportError as exc:
        _err(f"Linter indisponible : impossible d'importer academy.tools.validate ({exc}).")
        return 1
    run = getattr(validate, 'main', None)
    if not callable(run):
        _err('Linter indisponible : academy.tools.validate ne définit pas main(argv).')
        return 1
    return int(run(list(args)) or 0)


def cmd_lab(args: Sequence[str]) -> int:
    try:
        spec = importlib.util.find_spec('academy.lab.__main__')
    except ImportError:
        spec = None
    if spec is None:
        _err('Coding Lab indisponible : academy/lab/__main__.py est absent.')
        return 1
    # Same commands as `python -m academy.lab …`, called in-process so that main() returns the
    # lab's exit code (re-running the module with runpy raised SystemExit out of main()).
    try:
        from academy.lab.__main__ import main as lab_main
    except ImportError as exc:
        _err(f'Coding Lab indisponible : {exc}')
        return 1
    return int(lab_main(list(args)) or 0)


def cmd_sync(args: Sequence[str]) -> int:
    if args:
        _err(f'usage : {PROG} sync')
        return 2
    store = _open_store()
    if store is None:
        return 1
    if store.remote is None:                                      # type: ignore[attr-defined]
        _out('Aucune réplique Supabase configurée (SUPABASE_URL et SUPABASE_KEY absents) : rien à synchroniser.')
        _out(f'Stockage local : {store.status().local_path}')    # type: ignore[attr-defined]
        return 0
    report = store.sync(force=True, full=True)                    # type: ignore[attr-defined]
    _print_sync(report)
    status = report.status
    _out(f'Événements locaux non synchronisés : {status.unsynced} ; conflits enregistrés : {status.conflicts}')
    return 0 if status.remote == 'ok' else 1


def cmd_export(args: Sequence[str]) -> int:
    if len(args) != 1:
        _err(f'usage : {PROG} export FICHIER.json')
        return 2
    target = Path(args[0])
    if target.exists():
        _err(f"Le fichier {target} existe déjà : rien n'a été écrit (un export ne remplace jamais un "
             f'fichier). Choisis un autre nom, par exemple {target.stem}-AAAA-MM-JJ{target.suffix or ".json"}.')
        return 1
    store = _open_store()
    if store is None:
        return 1
    if store.remote is not None:                                  # type: ignore[attr-defined]
        _print_sync(store.sync(force=True, full=True))            # type: ignore[attr-defined]
    status = store.status()                                       # type: ignore[attr-defined]
    if not status.complete:
        _out("ATTENTION : stockage distant injoignable ou lignes distantes illisibles ; l'export ne contient "
             "que les événements locaux.")
    curriculum = None
    try:
        from academy.engine.content import load_curriculum
        curriculum = load_curriculum(strict=False)
    except Exception:
        curriculum = None
    try:
        data = store.export_json(_snapshot(store, curriculum))    # type: ignore[attr-defined]
        count = json.loads(data.decode('utf-8'))['event_count']
    except Exception as exc:
        _err(f'Export impossible : {_describe(exc)}')
        return 1
    skipped = tuple(getattr(store.local, 'unreadable', ()) or ())   # type: ignore[attr-defined]
    try:
        _write_new_file(target, data)
    except OSError as exc:
        _err(f'Écriture impossible ({target}) : {_file_error(exc)}')
        return 1
    _out(f'{count} événement(s) exporté(s) dans {target}')
    if skipped:
        _out(f'ATTENTION : {len(skipped)} ligne(s) locale(s) illisible(s) non exportée(s) (ex. {skipped[0]}).')
    return 0


def _write_new_file(target: Path, data: bytes) -> None:
    """Write `data` to `target` through a temporary file of the same folder, then rename it: an
    interrupted export never leaves a truncated file. OSError when the folder is not writable."""
    temporary = target.with_name(f'.{target.name}.{os.getpid()}.tmp')
    try:
        temporary.write_bytes(data)
        os.replace(temporary, target)
    except OSError:
        try:
            temporary.unlink()
        except OSError:
            pass
        raise


def cmd_import(args: Sequence[str]) -> int:
    if len(args) != 1:
        _err(f'usage : {PROG} import FICHIER.json')
        return 2
    source = Path(args[0])
    try:
        data = source.read_bytes()
    except OSError as exc:
        _err(f'Lecture impossible ({source}) : {_file_error(exc)}')
        return 1
    curriculum = _load_curriculum()
    if curriculum is None:
        return 1
    store = _open_store()
    if store is None:
        return 1
    if store.remote is not None:                                  # type: ignore[attr-defined]
        _print_sync(store.sync(force=True, full=True))            # type: ignore[attr-defined]
    try:
        report = store.import_json(data, curriculum)              # type: ignore[attr-defined]
    except Exception as exc:
        _err(f'Import refusé : {_describe(exc)}')
        return 1
    _out(f'Événements ajoutés : {report.added} ; déjà présents : {report.already_present}')
    for conflict in report.conflicts:
        _out(f'  conflit {conflict.event_id} : {conflict.detail}')
    if report.rejected:
        _out(f'Événements refusés : {len(report.rejected)}')
        for reason in report.rejected:
            _out(f'  {reason}')
    status = store.status()                                       # type: ignore[attr-defined]
    if store.remote is not None and status.unsynced:              # type: ignore[attr-defined]
        _out(f'Événements locaux non synchronisés : {status.unsynced} (relance : {PROG} sync)')
    _out("L'import ne prouve pas l'origine des événements (système de l'honneur).")
    return 1 if report.rejected else 0


class _Doctor:
    def __init__(self) -> None:
        self.errors = 0
        self.warnings = 0

    def ok(self, text: str) -> None:
        _out(f'  [OK] {text}')

    def warn(self, text: str) -> None:
        self.warnings += 1
        _out(f'  [ATTENTION] {text}')

    def error(self, text: str) -> None:
        self.errors += 1
        _out(f'  [ERREUR] {text}')

    def info(self, text: str) -> None:
        _out(f'       {text}')


def cmd_doctor(args: Sequence[str]) -> int:
    if args:
        _err(f'usage : {PROG} doctor')
        return 2
    doc = _Doctor()
    _out('Quant Academy — diagnostic')

    _out('Python')
    version = sys.version_info
    text = f'Python {platform.python_version()} ({sys.executable})'
    if (3, 11) <= (version.major, version.minor) <= (3, 14):
        doc.ok(text)
    else:
        doc.error(f'{text} : versions prises en charge 3.11 à 3.14')
    try:
        from academy import __version__
        from academy.engine import rules
        doc.ok(f'Quant Academy {__version__} (règles version {rules.RULES_VERSION})')
    except Exception as exc:
        doc.error(f'paquet academy illisible : {_describe(exc)}')

    _out('Dépendances')
    for dist, use, required in DEPENDENCIES:
        try:
            doc.ok(f'{dist} {metadata.version(dist)}')
        except metadata.PackageNotFoundError:
            message = f'{dist} absent (nécessaire pour {use})'
            if required:
                doc.error(message)
            else:
                doc.warn(message)

    _out('Contenu')
    try:
        from academy.engine.content import load_curriculum
    except ImportError as exc:
        load_curriculum = None
        doc.warn(f'chargeur de contenu absent (academy/engine/content.py) : {exc}')
    if load_curriculum is not None:
        try:
            curriculum = load_curriculum(strict=False)
        except Exception as exc:
            doc.error(f'contenu illisible : {_describe(exc)}')
        else:
            _doctor_content(doc, curriculum)

    _out('Stockage')
    _doctor_store(doc)

    _out('Fuseau horaire')
    _doctor_zone(doc)

    _out('')
    if doc.errors:
        _out(f'Bilan : {doc.errors} erreur(s), {doc.warnings} avertissement(s).')
        return 1
    _out(f'Bilan : aucune erreur, {doc.warnings} avertissement(s).')
    return 0


def _doctor_content(doc: _Doctor, curriculum: object) -> None:
    modules = getattr(curriculum, 'modules', {}) or {}
    by_status: dict[str, int] = {}
    for module in modules.values():
        statut = str(getattr(module, 'statut', '?'))
        by_status[statut] = by_status.get(statut, 0) + 1
    detail = ', '.join(f'{name} {count}' for name, count in sorted(by_status.items()))
    doc.ok(f'{len(getattr(curriculum, "departments", {}) or {})} départements, {len(modules)} modules ({detail})')
    doc.ok(f'{len(getattr(curriculum, "projects", {}) or {})} projets, '
           f'{len(getattr(curriculum, "diagnostics", {}) or {})} diagnostics initiaux, '
           f'{len(getattr(curriculum, "references", {}) or {})} références')
    errors = tuple(getattr(curriculum, 'load_errors', ()) or ())
    if errors:
        doc.warn(f'{len(errors)} problème(s) de chargement (modules concernés traités comme des fiches) :')
        for line in errors[:5]:
            doc.info(str(line))
        if len(errors) > 5:
            doc.info(f'… lance {PROG} lint pour la liste complète')


def _doctor_store(doc: _Doctor) -> None:
    try:
        from academy.store.store import open_store, read_settings
        store = open_store()                                      # loads <ROOT>/.env first
        settings = read_settings(None, use_dotenv=False)
    except Exception as exc:
        doc.error(f'stockage local impossible : {_describe(exc)}')
        return
    status = store.status()
    local_line = f'stockage local : {status.local_path}'
    if status.temporary:
        doc.warn(f'{local_line} (dossier temporaire : academy/data/ non accessible en écriture)')
    else:
        doc.ok(local_line)
    try:
        local_count = store.local.count(store.user_id)
        doc.ok(f'{local_count} événement(s) locaux ; {store.local.conflict_count()} conflit(s) enregistré(s)')
    except Exception as exc:
        doc.error(f'lecture du stockage local impossible : {_describe(exc)}')
        return
    probe = 'non_configure'
    pulled = store.remote is None
    if store.remote is None:
        doc.ok('réplique Supabase : non configurée (SUPABASE_URL et SUPABASE_KEY absents)')
    else:
        doc.info('SUPABASE_URL et SUPABASE_KEY définis (valeurs non affichées)')
        probe = store.remote.probe()
        if probe == 'ok':
            doc.ok('réplique Supabase : accessible (sonde écrite et relue)')
            try:
                remote_events, highest = store.remote.pull(store.user_id)
            except Exception as exc:
                doc.error(f'lecture distante impossible : {_describe(exc)}')
            else:
                pulled = True
                remote_ids = {event.event_id for event in remote_events}
                local_ids = store.local.event_ids(store.user_id)
                doc.ok(f'{len(remote_events)} événement(s) distants (seq max {highest}) ; '
                       f'{len(local_ids - remote_ids)} local(aux) absent(s) du distant ; '
                       f'{len(remote_ids - local_ids)} distant(s) absent(s) en local')
                if store.remote.rejected:
                    doc.warn(f'{len(store.remote.rejected)} ligne(s) distante(s) illisible(s)')
                unsynced = store.local.unsynced_count(store.user_id)
                if unsynced:
                    doc.warn(f'{unsynced} événement(s) local(aux) non synchronisé(s) : lance {PROG} sync')
        else:
            doc.error(f'réplique Supabase : {REMOTE_LABELS.get(probe, probe)} ({store.remote.last_error})')
            advice = REMOTE_ADVICE.get(probe)
            if advice:
                doc.info(advice)
    if settings.get('QA_PASSCODE'):
        doc.ok('QA_PASSCODE défini (valeur non affichée)')
    elif store.remote is not None:
        doc.warn('QA_PASSCODE absent avec une réplique configurée : application en lecture seule')
    else:
        doc.info('QA_PASSCODE absent (application sans code d’accès)')
    _doctor_settings_sources(doc, settings)

    _out('Durabilité')
    doc.info(f"QA_LOCAL_DURABLE {'= 1' if store.local_durable else 'absent ou différent de 1'}")
    durable = probe == 'ok' or (store.local_durable and not store.local.temporary)
    if probe == 'ok':
        doc.ok('stockage durable : réplique Supabase accessible')
    elif store.local_durable and not store.local.temporary:
        doc.ok('stockage durable : disque local déclaré durable (QA_LOCAL_DURABLE=1)')
    if not durable:
        doc.warn('stockage non durable : la progression peut disparaître au prochain redémarrage ; '
                 'les évaluations restent fermées (configure Supabase + QA_PASSCODE, ou '
                 'QA_LOCAL_DURABLE=1 sur ton ordinateur).')

    _out('Évaluations')
    writable = store.remote is None or bool(settings.get('QA_PASSCODE'))
    reasons = []
    if not pulled:
        reasons.append('stockage distant non lu (progression peut-être incomplète)')
    if not durable:
        reasons.append('stockage non durable')
    if not writable:
        reasons.append('lecture seule (QA_PASSCODE absent)')
    if reasons:
        doc.warn('quiz, examens et réévaluations fermés par le stockage : ' + ' ; '.join(reasons)
                 + ". Cours et exercices restent ouverts.")
    else:
        doc.ok('stockage complet, durable et accessible en écriture : quiz, examens et réévaluations '
               'peuvent ouvrir (selon ta progression)')


def _doctor_zone(doc: _Doctor) -> None:
    """The student's zone (QA_TZ, default Europe/Paris) and the local date and time it gives now; a
    warning when it falls back to UTC (review M10)."""
    try:
        from academy.engine import localtime
        from academy.store.store import read_settings
        requested = read_settings(None).get(localtime.SETTING, '')
        zone = localtime.configure(requested)
    except Exception as exc:
        doc.warn(f'fuseau horaire illisible : {_describe(exc)}')
        return
    now = datetime.now(timezone.utc)
    origin = f'défini par {localtime.SETTING}' if requested else f'valeur par défaut, {localtime.SETTING} absent'
    if zone.warning:
        doc.warn(zone.warning)
        doc.info(f'fuseau demandé : {zone.requested} ({origin}) ; corrige {localtime.SETTING} dans .env et dans '
                 'les secrets, ou installe tzdata (python -m pip install tzdata)')
    else:
        doc.ok(f'fuseau horaire {zone.name} ({origin})')
    day = localtime.local_day(now, zone)
    doc.info(f'jour du planning : {localtime.DAY_NAMES[day.weekday()]} {localtime.format_datetime(now, zone)} '
             '(les délais, échéances et horodatages restent en UTC)')


# Settings read by the app from Streamlit secrets files (st.secrets) before the environment; the
# command line reads only the environment and <ROOT>/.env.
def _secrets_files() -> list[Path]:
    from academy import paths
    candidates = [Path(paths.ROOT) / '.streamlit' / 'secrets.toml']
    try:
        candidates.append(Path.home() / '.streamlit' / 'secrets.toml')
    except Exception:
        pass
    return [path for path in candidates if path.is_file()]


def _doctor_settings_sources(doc: _Doctor, settings: dict[str, str]) -> None:
    """Warn when the app (Streamlit secrets first) and the command line (.env) would not use the
    same settings; never prints a value."""
    from academy.store.store import SETTING_NAMES
    for path in _secrets_files():
        try:
            secrets = tomllib.loads(path.read_text(encoding='utf-8'))
        except Exception as exc:
            doc.warn(f'{path} illisible ({type(exc).__name__}) : Streamlit ne pourra pas lire ses secrets')
            continue
        missing, different = [], []
        for name in SETTING_NAMES:
            value = secrets.get(name)
            text = str(value).strip() if value is not None else ''
            if not text:
                continue
            if name not in settings:
                missing.append(name)
            elif settings[name] != text:
                different.append(name)
        if missing:
            doc.warn(f"{', '.join(missing)} défini(s) dans {path} mais pas dans .env : l'application les "
                     'utilise, la ligne de commande (lab, export, import, sync, doctor) non. Recopie-les dans '
                     '.env (même nom, même valeur).')
        if different:
            doc.warn(f"{', '.join(different)} : valeur différente dans {path} et dans .env (valeurs non "
                     "affichées) ; l'application prend celle de secrets.toml. Mets la même valeur aux deux endroits.")
    if os.environ.get('QA_DATA_DIR', '').strip():
        doc.warn("QA_DATA_DIR est défini : l'application range sa progression dans ce dossier, la ligne de "
                 'commande (lab, export, import, sync, doctor) dans academy/data/. Retire QA_DATA_DIR pour étudier.')


COMMANDS: dict[str, Callable[[Sequence[str]], int]] = {
    'lint': cmd_lint,
    'doctor': cmd_doctor,
    'export': cmd_export,
    'import': cmd_import,
    'sync': cmd_sync,
    'lab': cmd_lab,
}


def main(argv: Sequence[str] | None = None) -> int:
    """Dispatch `python -m academy <command> …`; return the exit code."""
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
        _err(f'commande inconnue : {args[0]!r}\n\n{USAGE}')
        return 2
    return command(args[1:])


def run() -> int:
    """main() for the console: a reader that stops early (`… | head`, `… | less` then q) ends the
    command quietly instead of a traceback."""
    try:
        code = main()
        sys.stdout.flush()
    except BrokenPipeError:
        try:
            devnull = os.open(os.devnull, os.O_WRONLY)
            os.dup2(devnull, sys.stdout.fileno())                # the final flush must not fail again
        except Exception:
            pass
        return 1
    return code


if __name__ == '__main__':
    sys.exit(run())
