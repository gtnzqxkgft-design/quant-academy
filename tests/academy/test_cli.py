from __future__ import annotations

# Command line `python -m academy` (academy/__main__.py): the behaviour added by the integration
# review. The contract tests of export, import, sync and doctor live in test_store_contract.py.
#
# - `export` never replaces an existing file and leaves no temporary file behind;
# - file errors are described in French;
# - `doctor` prints the academy and rules versions, warns when the app (Streamlit secrets first)
#   and the command line (.env) would not use the same settings (never printing a value), warns
#   about QA_DATA_DIR, and ends with the store conditions of the summative assessments.
#
# Every test runs on the fixture content tree with academy/data and travail/ under tmp_path, no
# .env and no Streamlit secrets file.

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from academy import paths
from academy.store import events as ev

FIXTURE_CONTENT = Path(__file__).resolve().parent / 'fixtures' / 'content'
FIXED_EVENT_ID = '7f1c2d3e-4b5a-4c6d-8e7f-9a0b1c2d3e4f'


@pytest.fixture
def cli(isolated_paths: object, monkeypatch: pytest.MonkeyPatch) -> object:
    import academy.__main__ as cli_module
    from academy.store import store as store_module
    monkeypatch.setattr(store_module, '_load_dotenv', lambda: None)       # never read a developer's .env
    monkeypatch.setattr(paths, 'CONTENT_DIR', FIXTURE_CONTENT)
    monkeypatch.setattr(cli_module, '_secrets_files', lambda: [])        # nor his Streamlit secrets
    monkeypatch.setattr(cli_module, 'DEPENDENCIES', ())                   # exit codes independent of installed packages
    monkeypatch.delenv('QA_DATA_DIR', raising=False)
    return cli_module


def _time_event() -> ev.Event:
    from datetime import datetime, timezone
    return ev.new_event('time_logged', payload={'activite': 'lecon', 'secondes': 60, 'source': 'declare',
                                                'jour': '2026-12-15'},
                        now=datetime(2026, 12, 15, 9, 0, tzinfo=timezone.utc), event_id=FIXED_EVENT_ID,
                        module_id='MATH-101')


def _store_with_one_event() -> None:
    from academy.store.store import open_store
    open_store(use_dotenv=False).append([_time_event()])


# --- export ------------------------------------------------------------------------------------------

def test_export_writes_a_new_file_and_no_temporary_file(cli: object, tmp_path: Path,
                                                        capsys: pytest.CaptureFixture[str]) -> None:
    _store_with_one_event()
    folder = tmp_path / 'sauvegardes'
    folder.mkdir()
    target = folder / 'sauvegarde.json'
    assert cli.main(['export', str(target)]) == 0                               # type: ignore[attr-defined]
    assert '1 événement(s) exporté(s)' in capsys.readouterr().out
    document = json.loads(target.read_text(encoding='utf-8'))
    assert document['format'] == 'quant-academy-progress' and document['event_count'] == 1
    assert [path.name for path in folder.iterdir()] == ['sauvegarde.json']


def test_export_never_replaces_an_existing_file(cli: object, tmp_path: Path,
                                                capsys: pytest.CaptureFixture[str]) -> None:
    # A device holding fewer events must not overwrite a more complete backup.
    target = tmp_path / 'sauvegarde.json'
    target.write_text('ancienne sauvegarde', encoding='utf-8')
    _store_with_one_event()
    assert cli.main(['export', str(target)]) == 1                               # type: ignore[attr-defined]
    err = capsys.readouterr().err
    assert 'existe déjà' in err and "rien n'a été écrit" in err and 'sauvegarde-AAAA-MM-JJ.json' in err
    assert target.read_text(encoding='utf-8') == 'ancienne sauvegarde'
    assert sorted(path.name for path in tmp_path.iterdir()) == ['data', 'sauvegarde.json', 'travail']


def test_export_into_a_missing_folder_fails_in_french(cli: object, tmp_path: Path,
                                                      capsys: pytest.CaptureFixture[str]) -> None:
    target = tmp_path / 'absent' / 'sauvegarde.json'
    assert cli.main(['export', str(target)]) == 1                               # type: ignore[attr-defined]
    err = capsys.readouterr().err
    assert 'Écriture impossible' in err and 'fichier ou dossier introuvable' in err and 'Errno' not in err
    assert not (tmp_path / 'absent').exists()


def test_import_of_a_missing_file_fails_in_french(cli: object, tmp_path: Path,
                                                  capsys: pytest.CaptureFixture[str]) -> None:
    assert cli.main(['import', str(tmp_path / 'absent.json')]) == 1             # type: ignore[attr-defined]
    err = capsys.readouterr().err
    assert 'Lecture impossible' in err and 'fichier ou dossier introuvable' in err and 'Errno' not in err
    assert cli.main(['import', str(tmp_path)]) == 1                              # type: ignore[attr-defined]
    assert "c'est un dossier" in capsys.readouterr().err


def test_export_then_import_into_an_empty_store(cli: object, tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                                capsys: pytest.CaptureFixture[str]) -> None:
    _store_with_one_event()
    target = tmp_path / 'sauvegarde.json'
    assert cli.main(['export', str(target)]) == 0                               # type: ignore[attr-defined]
    monkeypatch.setattr(paths, 'DATA_DIR', tmp_path / 'autre_appareil')
    assert cli.main(['import', str(target)]) == 0                               # type: ignore[attr-defined]
    assert 'Événements ajoutés : 1 ; déjà présents : 0' in capsys.readouterr().out
    assert cli.main(['import', str(target)]) == 0                               # type: ignore[attr-defined]
    assert 'Événements ajoutés : 0 ; déjà présents : 1' in capsys.readouterr().out
    again = tmp_path / 'sauvegarde-2.json'
    assert cli.main(['export', str(again)]) == 0                                # type: ignore[attr-defined]
    first = json.loads(target.read_text(encoding='utf-8'))
    second = json.loads(again.read_text(encoding='utf-8'))
    assert first['events'] == second['events'] and first['events_sha256'] == second['events_sha256']


# --- doctor ------------------------------------------------------------------------------------------

def _doctor(cli: object, capsys: pytest.CaptureFixture[str]) -> tuple[int, str]:
    code = cli.main(['doctor'])                                                 # type: ignore[attr-defined]
    return code, capsys.readouterr().out


def test_doctor_prints_versions_and_closes_assessments_without_durable_storage(
        cli: object, capsys: pytest.CaptureFixture[str]) -> None:
    from academy import __version__
    from academy.engine import rules
    code, out = _doctor(cli, capsys)
    assert code == 0
    assert f'Quant Academy {__version__} (règles version {rules.RULES_VERSION})' in out
    assert 'Évaluations' in out
    assert 'quiz, examens et réévaluations fermés par le stockage : stockage non durable' in out
    assert 'Cours et exercices restent ouverts' in out


def test_doctor_opens_assessments_with_a_durable_local_disk(cli: object, monkeypatch: pytest.MonkeyPatch,
                                                            capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setenv('QA_LOCAL_DURABLE', '1')
    code, out = _doctor(cli, capsys)
    assert code == 0
    assert 'stockage durable : disque local déclaré durable (QA_LOCAL_DURABLE=1)' in out
    assert 'stockage complet, durable et accessible en écriture' in out
    assert 'fermés par le stockage' not in out


def test_doctor_with_a_replica_and_no_passcode_reports_read_only(cli: object, monkeypatch: pytest.MonkeyPatch,
                                                                 capsys: pytest.CaptureFixture[str]) -> None:
    from fakes import FakeSupabase

    from academy.store import store as store_module
    fake = FakeSupabase()
    monkeypatch.setattr(store_module, 'create_supabase_client', lambda url, key: fake)
    monkeypatch.setenv('SUPABASE_URL', 'https://exemple.supabase.co')
    monkeypatch.setenv('SUPABASE_KEY', 'cle-secrete-xyz')
    code, out = _doctor(cli, capsys)
    assert code == 0 and 'cle-secrete-xyz' not in out
    assert 'fermés par le stockage : lecture seule (QA_PASSCODE absent)' in out
    monkeypatch.setenv('QA_PASSCODE', 'code-acces-42')                    # ASCII: any locale holds it
    code, out = _doctor(cli, capsys)
    assert code == 0 and 'code-acces-42' not in out
    assert 'stockage complet, durable et accessible en écriture' in out
    fake.outage()
    code, out = _doctor(cli, capsys)
    assert code == 1
    assert 'stockage distant non lu (progression peut-être incomplète) ; stockage non durable' in out


def test_doctor_warns_when_streamlit_secrets_and_env_differ(cli: object, tmp_path: Path,
                                                            monkeypatch: pytest.MonkeyPatch,
                                                            capsys: pytest.CaptureFixture[str]) -> None:
    secrets = tmp_path / 'secrets.toml'
    secrets.write_text("QA_PASSCODE = 'secret-de-streamlit'\nQA_LOCAL_DURABLE = '1'\nAUTRE = 'x'\n", encoding='utf-8')
    monkeypatch.setattr(cli, '_secrets_files', lambda: [secrets])
    monkeypatch.setenv('QA_LOCAL_DURABLE', '0')
    code, out = _doctor(cli, capsys)
    assert code == 0
    assert 'secret-de-streamlit' not in out
    assert f'QA_PASSCODE défini(s) dans {secrets} mais pas dans .env' in out
    assert f'QA_LOCAL_DURABLE : valeur différente dans {secrets} et dans .env' in out
    assert 'AUTRE' not in out
    monkeypatch.setenv('QA_PASSCODE', 'secret-de-streamlit')
    monkeypatch.setenv('QA_LOCAL_DURABLE', '1')
    code, out = _doctor(cli, capsys)
    assert 'secrets.toml mais pas dans .env' not in out and 'valeur différente' not in out


def test_doctor_reports_an_unreadable_secrets_file(cli: object, tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                                   capsys: pytest.CaptureFixture[str]) -> None:
    secrets = tmp_path / 'secrets.toml'
    secrets.write_text('QA_PASSCODE = sans guillemets\n', encoding='utf-8')
    monkeypatch.setattr(cli, '_secrets_files', lambda: [secrets])
    code, out = _doctor(cli, capsys)
    assert code == 0 and f'{secrets} illisible' in out and 'sans guillemets' not in out


def test_doctor_warns_about_qa_data_dir(cli: object, tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                        capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setenv('QA_DATA_DIR', str(tmp_path / 'ailleurs'))
    code, out = _doctor(cli, capsys)
    assert code == 0 and 'QA_DATA_DIR est défini' in out
    assert not (tmp_path / 'ailleurs').exists()


def test_secrets_files_are_the_project_and_home_streamlit_secrets() -> None:
    import academy.__main__ as cli_module
    for path in cli_module._secrets_files():
        assert path.name == 'secrets.toml' and path.parent.name == '.streamlit'


def test_a_closed_output_pipe_ends_without_a_traceback() -> None:
    # `python -m academy doctor | head` : the reader stops early; the command must not print a
    # BrokenPipeError traceback (it writes nothing anywhere for --help).
    root = Path(__file__).resolve().parents[2]
    for unbuffered in ('1', ''):
        env = {key: value for key, value in os.environ.items() if key != 'PYTHONUNBUFFERED'}
        if unbuffered:
            env['PYTHONUNBUFFERED'] = unbuffered
        process = subprocess.Popen([sys.executable, '-X', 'utf8', '-m', 'academy', '--help'], cwd=root, env=env,
                                   stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        assert process.stdout is not None
        process.stdout.close()
        _, err = process.communicate(timeout=120)
        assert b'Traceback' not in err and b'BrokenPipeError' not in err, err.decode('utf-8', 'replace')
        assert process.returncode in (0, 1)
