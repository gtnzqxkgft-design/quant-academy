from __future__ import annotations

# Storage backends of the progress store (SPEC §7.2, §7.3): the local SQLite log, always present,
# and the optional Supabase replica. Both hold the same rows (`ts` and `payload` as text, payload =
# events.payload_json), so they return identical bytes.
#
# - SqliteLog: one short-lived connection per call (contextlib.closing), explicit transactions
#   (BEGIN IMMEDIATE … COMMIT). Every sqlite3/OS failure becomes a StoreError: a failed read is
#   never shown as empty progress.
# - SupabaseReplica: wraps a supabase client and uses only select/eq/gt/order/range and
#   upsert(ignore_duplicates). It never updates or deletes a remote row. probe() never raises;
#   push/pull/fetch raise StoreError carrying the RemoteStatus of the failure (`.status`).
#
# Standard library only (the supabase client is passed in); never imports streamlit.

import json
import os
import sqlite3
import tempfile
from collections.abc import Iterator, Mapping, Sequence
from contextlib import closing, contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal

from academy import paths
from academy.engine import rules
from academy.store.events import (
    Event,
    EventError,
    event_from_row,
    event_to_dict,
    event_to_row,
    utc_ts,
    validate_event,
)

RemoteStatus = Literal['ok', 'table_absente', 'acces_refuse', 'injoignable']
REMOTE_STATUSES: tuple[str, ...] = ('ok', 'table_absente', 'acces_refuse', 'injoignable')
CONFLICT_ORIGINS: tuple[str, ...] = ('sync', 'import')
CONFLICT_SIDES: tuple[str, ...] = ('remote', 'local')

DB_FILENAME = 'progress.db'
TEMP_DIRNAME = 'quant_academy'
EVENTS_TABLE = 'academy_events'

# Error codes of postgrest.APIError mapped by probe() and by every remote failure (§7.3).
TABLE_MISSING_CODES = frozenset({'PGRST205', '42P01'})
ACCESS_DENIED_CODES = frozenset({'42501'})

# The fixed sentinel row of probe(): user '_probe' is never pulled (pulls filter on the user).
PROBE_EVENT_ID = '_probe'
PROBE_ROW: Mapping[str, object] = {
    'event_id': PROBE_EVENT_ID, 'user_id': '_probe', 'ts': '2026-01-01T00:00:00.000000Z',
    'kind': 'probe', 'module_id': None, 'ref_id': None, 'schema_v': 2, 'payload': '{}',
}

_ERROR_TEXT_MAX = 300

# SQLite schema (§7.2, verbatim).
SQLITE_SCHEMA = """
CREATE TABLE IF NOT EXISTS academy_events (
  event_id  TEXT PRIMARY KEY,
  user_id   TEXT NOT NULL DEFAULT 'default',
  ts        TEXT NOT NULL,
  kind      TEXT NOT NULL,
  module_id TEXT,
  ref_id    TEXT,
  schema_v  INTEGER NOT NULL DEFAULT 2,
  payload   TEXT NOT NULL DEFAULT '{}',
  synced    INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS academy_events_user_ts ON academy_events (user_id, ts, event_id);
CREATE TABLE IF NOT EXISTS academy_conflicts (
  event_id     TEXT NOT NULL,
  detected_at  TEXT NOT NULL,
  origin       TEXT NOT NULL,
  kept         TEXT NOT NULL,
  other_row    TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS academy_meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);
"""

_COLUMNS = ('event_id', 'user_id', 'ts', 'kind', 'module_id', 'ref_id', 'schema_v', 'payload')
_SELECT_COLUMNS = ', '.join(_COLUMNS)
_SQL_CHUNK = 500        # ids per IN (...) clause, well under SQLite's variable limit


class StoreError(Exception):
    """A storage operation failed; the UI must show it, never treat it as empty progress.

    `.message` is French. `.status` is the RemoteStatus of a remote failure (None for a local one).
    `.partial` counts the rows a push confirmed before failing (chunks already sent)."""

    def __init__(self, message: str, *, status: RemoteStatus | None = None, partial: int = 0) -> None:
        super().__init__(message)
        self.message = message
        self.status = status
        self.partial = partial


@dataclass(frozen=True)
class Conflict:
    event_id: str
    kind: str
    origin: Literal['sync', 'import']
    kept: Literal['remote', 'local']
    detail: str


# --- Helpers -------------------------------------------------------------------------------------

def _now_ts() -> str:
    return utc_ts(datetime.now(timezone.utc))


def _canonical(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)


def _same_payload_text(stored: object, candidate: str) -> bool:
    """True when two payload texts hold the same canonical JSON (byte-equal in practice)."""
    if stored == candidate:
        return True
    if not isinstance(stored, str):
        return False
    try:
        return _canonical(json.loads(stored)) == _canonical(json.loads(candidate))
    except (TypeError, ValueError, RecursionError):
        return False


def _short(text: str) -> str:
    text = ' '.join(str(text).split())
    return text if len(text) <= _ERROR_TEXT_MAX else text[:_ERROR_TEXT_MAX - 1] + '…'


def classify_error(exc: Exception) -> RemoteStatus:
    """Map a remote failure to a RemoteStatus (§7.3): APIError code PGRST205/42P01 -> table_absente,
    42501 -> acces_refuse, anything else -> injoignable. Duck-typed on `.code` (postgrest.APIError
    and test fakes); a StoreError keeps the status it carries."""
    if isinstance(exc, StoreError) and exc.status is not None:
        return exc.status
    code = getattr(exc, 'code', None)
    if isinstance(code, str):
        if code in TABLE_MISSING_CODES:
            return 'table_absente'
        if code in ACCESS_DENIED_CODES:
            return 'acces_refuse'
    return 'injoignable'


def describe_error(exc: Exception) -> str:
    """Short French-friendly description of an exception (never contains a key)."""
    if isinstance(exc, StoreError):
        return exc.message
    code = getattr(exc, 'code', None)
    message = getattr(exc, 'message', None)
    if isinstance(code, str) and code:
        return _short(f'{code} : {message or exc}')
    text = str(exc) or repr(exc)
    return _short(f'{type(exc).__name__} : {text}')


def conflict_detail(kind: str, ref_id: object, kept: str, origin: str, other_ts: object) -> str:
    """French one-line description of a conflict, shown on the Sauvegarde screen."""
    side = 'distante' if kept == 'remote' else 'locale'
    other = 'locale' if kept == 'remote' else ('importée' if origin == 'import' else 'distante')
    where = 'synchronisation' if origin == 'sync' else 'import'
    target = f' ({ref_id})' if ref_id else ''
    return (f'{kind}{target} : même identifiant, contenu différent ({where}) ; '
            f'version {side} conservée, version {other} du {other_ts} mise de côté')


def _validate_all(events: Sequence[Event]) -> None:
    for event in events:
        try:
            validate_event(event)
        except EventError as exc:
            ident = getattr(event, 'event_id', '?')
            raise StoreError(f'événement refusé ({ident}) : {exc.message}') from exc


# --- Local SQLite log ------------------------------------------------------------------------------

class SqliteLog:
    """The local append-only log (academy/data/progress.db, §7.2)."""

    temporary: bool
    unreadable: tuple[str, ...] = ()     # ids of rows skipped by the last load() (payload JSON unreadable);
                                         # other reads (unsynced, get) never reset it (review STORE-11)

    def __init__(self, path: Path, *, temporary: bool = False) -> None:
        """Create the file and schema if needed; one short-lived connection per call (contextlib.closing)."""
        self.path = Path(path)
        self.temporary = temporary
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with closing(self._connect()) as conn:
                conn.executescript(SQLITE_SCHEMA)
        except (sqlite3.Error, OSError) as exc:
            raise StoreError(f'stockage local inaccessible ({self.path}) : {describe_error(exc)}') from exc

    def __repr__(self) -> str:
        return f'SqliteLog({str(self.path)!r}, temporary={self.temporary})'

    # connection and transaction ------------------------------------------------------------------

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.path), timeout=30.0, isolation_level=None)
        conn.row_factory = sqlite3.Row
        return conn

    @contextmanager
    def _transaction(self) -> Iterator[sqlite3.Connection]:
        # Explicit transaction in autocommit mode. If an interrupt escapes, closing the
        # connection without COMMIT rolls the transaction back.
        with closing(self._connect()) as conn:
            conn.execute('BEGIN IMMEDIATE')
            try:
                yield conn
            except Exception:
                try:
                    conn.execute('ROLLBACK')
                except sqlite3.Error:
                    pass
                raise
            conn.execute('COMMIT')

    def _read(self, sql: str, params: Sequence[object] = ()) -> list[sqlite3.Row]:
        try:
            with closing(self._connect()) as conn:
                return conn.execute(sql, tuple(params)).fetchall()
        except (sqlite3.Error, OSError) as exc:
            raise StoreError(f'lecture du stockage local impossible : {describe_error(exc)}') from exc

    @staticmethod
    def _row_to_event(row: sqlite3.Row) -> Event:
        return event_from_row({key: row[key] for key in _COLUMNS}, validate=False)

    def _events(self, rows: Sequence[sqlite3.Row], *, whole_log: bool = False) -> list[Event]:
        events: list[Event] = []
        unreadable: list[str] = []
        for row in rows:
            try:
                events.append(self._row_to_event(row))
            except EventError:
                unreadable.append(str(row['event_id']))
        if whole_log:                       # only a read of the whole log says what is unreadable
            self.unreadable = tuple(unreadable)
        return events

    # writes --------------------------------------------------------------------------------------

    def append(self, events: Sequence[Event], *, synced: bool = False) -> tuple[int, tuple[Event, ...]]:
        """Insert in one transaction; return (inserted, events whose id exists with another payload).

        Every event is validated first (EventError -> StoreError, nothing written). An id already
        present with the same payload is a duplicate (ignored; with synced=True the stored row is
        flagged synced, since the replica holds it). The first stored row always wins here; the
        caller decides what to do with the conflicting events (§7.3)."""
        events = tuple(events)
        _validate_all(events)
        inserted = 0
        conflicting: list[Event] = []
        flag = 1 if synced else 0
        try:
            with self._transaction() as conn:
                for event in events:
                    row = event_to_row(event)
                    cursor = conn.execute(
                        'INSERT OR IGNORE INTO academy_events (event_id, user_id, ts, kind, module_id, '
                        'ref_id, schema_v, payload, synced) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)',
                        (row['event_id'], row['user_id'], row['ts'], row['kind'], row['module_id'],
                         row['ref_id'], row['schema_v'], row['payload'], flag))
                    if cursor.rowcount == 1:
                        inserted += 1
                        continue
                    stored = conn.execute('SELECT payload, synced FROM academy_events WHERE event_id = ?',
                                          (event.event_id,)).fetchone()
                    if stored is None:          # cannot happen with INSERT OR IGNORE on the key
                        continue
                    if not _same_payload_text(stored['payload'], str(row['payload'])):
                        conflicting.append(event)
                    elif synced and not stored['synced']:
                        conn.execute('UPDATE academy_events SET synced = 1 WHERE event_id = ?', (event.event_id,))
        except (sqlite3.Error, OSError) as exc:
            raise StoreError(f'écriture dans le stockage local impossible : {describe_error(exc)}') from exc
        return inserted, tuple(conflicting)

    def replace(self, event: Event, *, origin: str) -> None:
        """Replace a local row by the remote one, saving the local row in academy_conflicts."""
        _validate_all((event,))
        if origin not in CONFLICT_ORIGINS:
            raise StoreError(f'origine de conflit inconnue : {origin!r}')
        row = event_to_row(event)
        flag = 1 if origin == 'sync' else 0
        try:
            with self._transaction() as conn:
                local = conn.execute(f'SELECT {_SELECT_COLUMNS} FROM academy_events WHERE event_id = ?',
                                     (event.event_id,)).fetchone()
                if local is None:
                    conn.execute(
                        'INSERT INTO academy_events (event_id, user_id, ts, kind, module_id, ref_id, '
                        'schema_v, payload, synced) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)',
                        (row['event_id'], row['user_id'], row['ts'], row['kind'], row['module_id'],
                         row['ref_id'], row['schema_v'], row['payload'], flag))
                    return
                if _same_payload_text(local['payload'], str(row['payload'])):
                    if flag:
                        conn.execute('UPDATE academy_events SET synced = 1 WHERE event_id = ?', (event.event_id,))
                    return
                self._insert_conflict(conn, event.event_id, origin, 'remote', _row_json(local))
                conn.execute(
                    'UPDATE academy_events SET user_id = ?, ts = ?, kind = ?, module_id = ?, ref_id = ?, '
                    'schema_v = ?, payload = ?, synced = ? WHERE event_id = ?',
                    (row['user_id'], row['ts'], row['kind'], row['module_id'], row['ref_id'],
                     row['schema_v'], row['payload'], flag, row['event_id']))
        except (sqlite3.Error, OSError) as exc:
            raise StoreError(f'écriture dans le stockage local impossible : {describe_error(exc)}') from exc

    def record_conflict(self, kept: Event, other: Event, *, origin: str, kept_side: str) -> None:
        """Save the row that was not kept in academy_conflicts (an identical record is stored once)."""
        if origin not in CONFLICT_ORIGINS:
            raise StoreError(f'origine de conflit inconnue : {origin!r}')
        if kept_side not in CONFLICT_SIDES:
            raise StoreError(f'côté conservé inconnu : {kept_side!r}')
        if kept.event_id != other.event_id:
            raise StoreError('conflit entre deux identifiants différents')
        other_row = _canonical(event_to_dict(other, include_user=True))
        try:
            with self._transaction() as conn:
                self._insert_conflict(conn, other.event_id, origin, kept_side, other_row)
        except (sqlite3.Error, OSError) as exc:
            raise StoreError(f'écriture dans le stockage local impossible : {describe_error(exc)}') from exc

    @staticmethod
    def _insert_conflict(conn: sqlite3.Connection, event_id: str, origin: str, kept: str, other_row: str) -> None:
        exists = conn.execute(
            'SELECT 1 FROM academy_conflicts WHERE event_id = ? AND origin = ? AND kept = ? AND other_row = ?',
            (event_id, origin, kept, other_row)).fetchone()
        if exists is None:
            conn.execute('INSERT INTO academy_conflicts (event_id, detected_at, origin, kept, other_row) '
                         'VALUES (?, ?, ?, ?, ?)', (event_id, _now_ts(), origin, kept, other_row))

    def mark_synced(self, event_ids: Sequence[str]) -> None:
        """Flag events as present on the replica."""
        self._set_synced(event_ids, 1)

    def mark_unsynced(self, event_ids: Sequence[str]) -> None:
        """Flag events as absent from the replica (a full pull did not return them): pushed again."""
        self._set_synced(event_ids, 0)

    def _set_synced(self, event_ids: Sequence[str], flag: int) -> None:
        ids = list(dict.fromkeys(event_ids))
        if not ids:
            return
        try:
            with self._transaction() as conn:
                for start in range(0, len(ids), _SQL_CHUNK):
                    chunk = ids[start:start + _SQL_CHUNK]
                    marks = ', '.join('?' * len(chunk))
                    conn.execute(f'UPDATE academy_events SET synced = ? WHERE event_id IN ({marks})',
                                 [flag, *chunk])
        except (sqlite3.Error, OSError) as exc:
            raise StoreError(f'écriture dans le stockage local impossible : {describe_error(exc)}') from exc

    def set_meta(self, key: str, value: str) -> None:
        """Write academy_meta."""
        try:
            with self._transaction() as conn:
                conn.execute('INSERT INTO academy_meta (key, value) VALUES (?, ?) '
                             'ON CONFLICT(key) DO UPDATE SET value = excluded.value', (key, str(value)))
        except (sqlite3.Error, OSError) as exc:
            raise StoreError(f'écriture dans le stockage local impossible : {describe_error(exc)}') from exc

    # reads ---------------------------------------------------------------------------------------

    def load(self, user_id: str = 'default') -> list[Event]:
        """Return all events of a user ordered by (ts, event_id)."""
        rows = self._read(f'SELECT {_SELECT_COLUMNS} FROM academy_events WHERE user_id = ? '
                          'ORDER BY ts, event_id', (user_id,))
        return self._events(rows, whole_log=True)

    def unsynced(self, user_id: str = 'default') -> list[Event]:
        """Return the events not yet confirmed by the replica."""
        rows = self._read(f'SELECT {_SELECT_COLUMNS} FROM academy_events WHERE user_id = ? AND synced = 0 '
                          'ORDER BY ts, event_id', (user_id,))
        return self._events(rows)

    def count(self, user_id: str = 'default') -> int:
        """Number of events of a user."""
        return int(self._read('SELECT COUNT(*) FROM academy_events WHERE user_id = ?', (user_id,))[0][0])

    def unsynced_count(self, user_id: str = 'default') -> int:
        """Number of events of a user not yet confirmed by the replica."""
        return int(self._read('SELECT COUNT(*) FROM academy_events WHERE user_id = ? AND synced = 0',
                              (user_id,))[0][0])

    def conflict_count(self) -> int:
        """Number of rows in academy_conflicts."""
        return int(self._read('SELECT COUNT(*) FROM academy_conflicts')[0][0])

    def conflicts(self) -> list[Conflict]:
        """Every recorded conflict, oldest first (Sauvegarde screen)."""
        rows = self._read('SELECT event_id, detected_at, origin, kept, other_row FROM academy_conflicts '
                          'ORDER BY detected_at, rowid')
        result: list[Conflict] = []
        for row in rows:
            try:
                other = json.loads(row['other_row'])
            except (TypeError, ValueError, RecursionError):
                other = {}
            if not isinstance(other, Mapping):
                other = {}
            kind = str(other.get('kind', '?'))
            origin = row['origin'] if row['origin'] in CONFLICT_ORIGINS else 'sync'
            kept = row['kept'] if row['kept'] in CONFLICT_SIDES else 'remote'
            result.append(Conflict(
                event_id=row['event_id'], kind=kind, origin=origin, kept=kept,   # type: ignore[arg-type]
                detail=conflict_detail(kind, other.get('ref_id'), kept, origin, other.get('ts', '?'))))
        return result

    def get(self, event_ids: Sequence[str]) -> dict[str, Event]:
        """Stored events by id (ids not stored are absent from the result)."""
        ids = list(dict.fromkeys(event_ids))
        found: dict[str, Event] = {}
        for start in range(0, len(ids), _SQL_CHUNK):
            chunk = ids[start:start + _SQL_CHUNK]
            marks = ', '.join('?' * len(chunk))
            rows = self._read(f'SELECT {_SELECT_COLUMNS} FROM academy_events WHERE event_id IN ({marks})', chunk)
            for event in self._events(rows):
                found[event.event_id] = event
        return found

    def event_ids(self, user_id: str = 'default', *, kind: str | None = None) -> set[str]:
        """Ids of the stored events of a user (of one kind when given)."""
        if kind is None:
            rows = self._read('SELECT event_id FROM academy_events WHERE user_id = ?', (user_id,))
        else:
            rows = self._read('SELECT event_id FROM academy_events WHERE user_id = ? AND kind = ?', (user_id, kind))
        return {str(row[0]) for row in rows}

    def get_meta(self, key: str) -> str | None:
        """Read academy_meta."""
        rows = self._read('SELECT value FROM academy_meta WHERE key = ?', (key,))
        return None if not rows else str(rows[0][0])


def _row_json(row: sqlite3.Row) -> str:
    data: dict[str, object] = {key: row[key] for key in _COLUMNS}
    try:
        data['payload'] = json.loads(str(data['payload']))
        return _canonical(data)
    except (TypeError, ValueError, RecursionError):
        data['payload'] = str(row['payload'])          # kept verbatim when it is not readable JSON
        return _canonical(data)


def _unwritable_reason(directory: Path) -> str:
    """'' when files can be created in `directory` (created if needed), else the reason. A real file
    is created and removed: os.access answers True to root on a read-only mount."""
    try:
        directory.mkdir(parents=True, exist_ok=True)
        handle, name = tempfile.mkstemp(prefix='.qa-ecriture-', dir=str(directory))
    except OSError as exc:
        return describe_error(exc)
    try:
        os.close(handle)
    finally:
        try:
            os.unlink(name)
        except OSError:
            pass
    return ''


def _holds_a_log(directory: Path) -> bool:
    try:
        return (directory / DB_FILENAME).is_file()
    except OSError:
        return False


def open_local_log(data_dir: Path | None = None) -> SqliteLog:
    """The local log at <data_dir or paths.DATA_DIR>/progress.db; if that directory is not writable,
    tempfile.gettempdir()/quant_academy/progress.db with temporary=True (§7.3). StoreError if both fail.

    The temporary fallback is used only for a directory where nothing can be written and that holds
    no progress.db. When the directory is writable but its progress.db cannot be opened (corrupted
    file, lock held too long), or when it is not writable but holds a progress.db, StoreError is
    raised: an empty stand-in would show empty progress and split the history (§7)."""
    directory = Path(data_dir) if data_dir is not None else Path(paths.DATA_DIR)
    reason = _unwritable_reason(directory)
    if reason and _holds_a_log(directory):
        raise StoreError(f'le dossier {directory} contient ta progression ({DB_FILENAME}) mais n\'est pas '
                         f'accessible en écriture ({reason}) : rends-le accessible en écriture puis relance '
                         '(rien n\'est écrit ailleurs, pour ne pas séparer ton historique)')
    if not reason:
        db_path = directory / DB_FILENAME
        try:
            return SqliteLog(db_path)
        except StoreError as exc:
            raise StoreError(f'{exc.message} ; la progression enregistrée dans ce fichier n\'a pas été '
                             'modifiée : déplace-le ou répare-le, puis relance (rien ne sera écrit ailleurs)') from exc
    temp_dir = Path(tempfile.gettempdir()) / TEMP_DIRNAME
    try:
        return SqliteLog(temp_dir / DB_FILENAME, temporary=True)
    except StoreError as exc:
        raise StoreError(f'aucun stockage local possible : dossier {directory} non accessible en écriture '
                         f'({reason}) ; {exc.message}') from exc


# --- Supabase replica --------------------------------------------------------------------------------

def _rows(response: object) -> list[Mapping[str, object]]:
    data = getattr(response, 'data', None)
    if data is None and isinstance(response, Mapping):
        data = response.get('data')
    if data is None:
        return []
    if isinstance(data, Mapping):
        data = [data]
    if not isinstance(data, list) or not all(isinstance(row, Mapping) for row in data):
        raise StoreError('réponse inattendue du stockage distant', status='injoignable')
    return data


def _seq_of(row: Mapping[str, object]) -> int | None:
    value = row.get('seq')
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, str) and value.strip().lstrip('-').isdigit():
        return int(value)
    return None


class SupabaseReplica:
    """Optional remote replica of the log (table public.academy_events, §7.2)."""

    def __init__(self, client: object, table: str = 'academy_events') -> None:
        """Wrap a supabase client; uses only select/eq/gt/order/range and upsert(ignore_duplicates)."""
        self.client = client
        self.table = table
        self.last_error = ''                 # description of the last failure of probe()
        self.rejected: tuple[str, ...] = ()  # remote rows skipped by the last pull/fetch (invalid)

    def __repr__(self) -> str:
        return f'SupabaseReplica(table={self.table!r})'

    def _table(self) -> object:
        return self.client.table(self.table)   # type: ignore[attr-defined]

    def _fail(self, what: str, exc: Exception, *, partial: int = 0) -> StoreError:
        status = classify_error(exc)
        return StoreError(f'stockage distant ({what}) : {describe_error(exc)}', status=status, partial=partial)

    def probe(self) -> RemoteStatus:
        """Upsert a fixed sentinel row (user '_probe') and read it back; map errors to a status."""
        try:
            self._table().upsert([dict(PROBE_ROW)], on_conflict='event_id',   # type: ignore[attr-defined]
                                 ignore_duplicates=True).execute()
            response = (self._table().select('*').eq('event_id', PROBE_EVENT_ID)   # type: ignore[attr-defined]
                        .order('seq').range(0, 0).execute())
            rows = _rows(response)
        except Exception as exc:
            self.last_error = f'sonde : {describe_error(exc)}'
            return classify_error(exc)
        if not rows:
            # Insert accepted (or ignored) but the row cannot be read back: row level security or
            # missing select grant.
            self.last_error = 'sonde : ligne témoin illisible (droits de lecture ou RLS)'
            return 'acces_refuse'
        self.last_error = ''
        return 'ok'

    def push(self, events: Sequence[Event]) -> int:
        """Upsert in chunks of 500 with on_conflict='event_id', ignore_duplicates=True; raise StoreError.

        Returns the number of rows sent and accepted (new or already present). On failure the
        StoreError's `.partial` counts the rows of the chunks confirmed before it."""
        events = tuple(events)
        _validate_all(events)
        rows: list[dict[str, object]] = []
        seen: set[str] = set()
        for event in events:                            # first occurrence of each id, original order
            if event.event_id not in seen:
                seen.add(event.event_id)
                rows.append(event_to_row(event))
        sent = 0
        for start in range(0, len(rows), rules.PUSH_CHUNK_ROWS):
            chunk = rows[start:start + rules.PUSH_CHUNK_ROWS]
            try:
                self._table().upsert(chunk, on_conflict='event_id',   # type: ignore[attr-defined]
                                     ignore_duplicates=True).execute()
            except Exception as exc:
                raise self._fail('envoi', exc, partial=sent) from exc
            sent += len(chunk)
        return sent

    def pull(self, user_id: str = 'default', *, after_seq: int | None = None) -> tuple[list[Event], int]:
        """Read events of a user with seq > after_seq (all when None) in pages of 1000 ordered by seq,
        until an empty page or a page shorter than an earlier one (a server capping pages below 1000
        is read to the end); return them with the highest seq seen; raise StoreError.

        Rows that fail validation (another version, manual edit) are skipped and their ids kept in
        `.rejected`; their seq still counts. With no row, the highest seq is after_seq (0 for None)."""
        page = rules.PULL_PAGE_ROWS
        events: list[Event] = []
        rejected: list[str] = []
        seen: set[str] = set()
        highest = after_seq if after_seq is not None else 0
        offset = 0
        longest = 0                     # longest page served so far
        while True:
            try:
                query = self._table().select('*').eq('user_id', user_id)   # type: ignore[attr-defined]
                if after_seq is not None:
                    query = query.gt('seq', after_seq)
                rows = _rows(query.order('seq').range(offset, offset + page - 1).execute())
            except Exception as exc:
                raise self._fail('lecture', exc) from exc
            new_ids = 0
            for row in rows:
                seq = _seq_of(row)
                if seq is not None and seq > highest:
                    highest = seq
                ident = str(row.get('event_id'))
                if ident in seen:
                    continue
                seen.add(ident)
                new_ids += 1
                try:
                    events.append(event_from_row(row, validate=True))
                except Exception:           # EventError, or anything an odd row raises: skipped
                    rejected.append(ident)
            # The project's PostgREST "Max rows" may be below `page`: a short page ends the read only
            # once a longer page was served (else the next request, empty, ends it).
            if not rows or new_ids == 0 or len(rows) < min(page, longest):
                break
            longest = max(longest, len(rows))
            offset += len(rows)
        self.rejected = tuple(rejected)
        return events, highest

    def fetch(self, event_ids: Sequence[str]) -> list[Event]:
        """Read given rows back (conflict check after a push); raise StoreError."""
        events: list[Event] = []
        rejected: list[str] = []
        for ident in dict.fromkeys(event_ids):
            try:
                response = (self._table().select('*').eq('event_id', ident)   # type: ignore[attr-defined]
                            .order('seq').range(0, 0).execute())
                rows = _rows(response)
            except Exception as exc:
                raise self._fail('relecture', exc) from exc
            for row in rows:
                try:
                    events.append(event_from_row(row, validate=True))
                except Exception:           # EventError, or anything an odd row raises: skipped
                    rejected.append(str(row.get('event_id')))
        self.rejected = tuple(rejected)
        return events


class UnavailableClient:
    """Stand-in for a Supabase client that could not be created (bad URL, missing package): every
    call raises the original error, so the replica reports 'injoignable' instead of disappearing
    (a configured replica keeps the store read-only without passcode and incomplete)."""

    def __init__(self, error: Exception) -> None:
        self.error = error

    def table(self, name: str) -> object:
        raise self.error


__all__ = [
    'CONFLICT_ORIGINS', 'CONFLICT_SIDES', 'Conflict', 'PROBE_EVENT_ID', 'PROBE_ROW', 'REMOTE_STATUSES',
    'RemoteStatus', 'SQLITE_SCHEMA', 'SqliteLog', 'StoreError', 'SupabaseReplica', 'UnavailableClient',
    'classify_error', 'conflict_detail', 'describe_error', 'open_local_log',
]
