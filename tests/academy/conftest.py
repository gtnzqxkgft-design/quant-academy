from __future__ import annotations

# Shared fixtures of the Quant Academy test suite (python -m pytest tests/academy -q).
#
# - The repository root is put on sys.path, so `import academy` works however pytest is launched
#   (`pytest tests/academy` from anywhere, or `python -m pytest`). tests/academy has no __init__.py
#   on purpose: a package named `academy` here would shadow the real one; helper modules of this
#   folder (fakes.py) are imported by their bare name (`from fakes import FakeSupabase`).
# - `now` is a fixed aware UTC datetime; nothing in the suite reads the clock.
# - The student's zone (engine/localtime.py) is reset before every test: the default Europe/Paris
#   unless the test configures another one (QA_TZ is removed from the environment too).
# - Store and lab tests write only under tmp_path (fixtures `isolated_paths`, `tmp_*_dir`), never
#   under academy/data, travail/ or data/.

import itertools
import sys
import uuid
from collections.abc import Callable, Iterator
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
TESTS_DIR = Path(__file__).resolve().parent
for _path in (str(REPO_ROOT), str(TESTS_DIR)):
    if _path not in sys.path:
        sys.path.insert(0, _path)

FIXED_NOW = datetime(2026, 12, 15, 9, 0, 0, tzinfo=timezone.utc)

# Environment variables read by the store and the UI; removed for every test so that a developer's
# .env or shell never reaches a test (tests that need one set it with monkeypatch.setenv).
ACADEMY_ENV_VARS = ('QA_PASSCODE', 'QA_LOCAL_DURABLE', 'SUPABASE_URL', 'SUPABASE_KEY', 'QA_TZ')


def fixed_uuid4(n: int) -> str:
    """A deterministic but valid (version 4, RFC 4122 variant) uuid string, for readable tests."""
    return str(uuid.UUID(int=n, version=4))


@pytest.fixture
def now() -> datetime:
    """The fixed 'now' of the suite: 2026-12-15 09:00:00 UTC."""
    return FIXED_NOW


@pytest.fixture
def at() -> Callable[..., datetime]:
    """at(days=1, hours=2, …) -> FIXED_NOW shifted by a timedelta (negative values allowed)."""
    def shifted(**delta: float) -> datetime:
        return FIXED_NOW + timedelta(**delta)
    return shifted


@pytest.fixture
def make_id() -> Callable[..., str]:
    """make_id() -> a fresh deterministic uuid4 string (1, 2, 3, …); make_id(n) -> the n-th one."""
    counter = itertools.count(1)

    def mint(n: int | None = None) -> str:
        return fixed_uuid4(next(counter) if n is None else n)
    return mint


@pytest.fixture(autouse=True)
def _clean_academy_env(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    from academy.engine import localtime

    for name in ACADEMY_ENV_VARS:
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setattr(localtime, '_CURRENT', None)      # default zone; configure() in a test never leaks
    yield


@pytest.fixture
def tmp_data_dir(tmp_path: Path) -> Path:
    """Empty directory standing for academy/data (progress.db)."""
    path = tmp_path / 'data'
    path.mkdir()
    return path


@pytest.fixture
def tmp_work_dir(tmp_path: Path) -> Path:
    """Empty directory standing for travail/ (lab work files)."""
    path = tmp_path / 'travail'
    path.mkdir()
    return path


@pytest.fixture
def tmp_content_dir(tmp_path: Path) -> Path:
    """Empty directory standing for academy/content (fixture content trees)."""
    path = tmp_path / 'content'
    path.mkdir()
    return path


@pytest.fixture
def isolated_paths(monkeypatch: pytest.MonkeyPatch, tmp_data_dir: Path, tmp_work_dir: Path) -> SimpleNamespace:
    """Point academy.paths.DATA_DIR and WORK_DIR at temporary directories for one test.

    Effective for code that reads `paths.DATA_DIR` at call time (not `from academy.paths import DATA_DIR`)."""
    from academy import paths

    monkeypatch.setattr(paths, 'DATA_DIR', tmp_data_dir)
    monkeypatch.setattr(paths, 'WORK_DIR', tmp_work_dir)
    return SimpleNamespace(data_dir=tmp_data_dir, work_dir=tmp_work_dir)
