from __future__ import annotations

# Test doubles of the Quant Academy suite (SPEC §11.5).
#
# FakeSupabase stands for a supabase 2.x client against the table of academy/store/schema.sql. It
# implements only
#   client.table(t).select('*').eq(c, v).gt(c, v).order(c).range(a, b).execute()
#   client.table(t).upsert(rows, on_conflict='event_id', ignore_duplicates=True).execute()
# (filters in any order after select, each optional), assigns `seq` (identity, never reused; a
# skipped duplicate consumes a value too, as in PostgreSQL),
# caps a page at 1000 rows (PostgREST max-rows), round-trips every row through JSON as HTTP would,
# returns the inserted rows only (ON CONFLICT DO NOTHING ... RETURNING *), and raises on any other
# call (insert, update, delete, in_, limit, single, rpc, count=…, a different on_conflict…).
#
# Failure injection for the contract tests:
#   fake.fail_next(exc, ops=('select', 'upsert'), times=1)   one-shot errors at execute()
#   fake.outage(exc=None) / fake.restore()                   every call fails until restored
#   fake.drop_table() / fake.create_table()                  PGRST205 "table absente"
#   api_error('42501')                                       a postgrest.APIError with that code
# Remote data written by "another device" can be added with fake.seed(rows, seq=…) (explicit seq
# simulates an identity value committed out of order).

import copy
import json
from collections.abc import Iterable, Mapping, Sequence
from typing import Any

try:                                     # the real error class when postgrest is installed
    from postgrest import APIError as _APIError
except Exception:                        # stdlib-only interpreter (Python 3.11 smoke runs)
    class _APIError(Exception):          # type: ignore[no-redef]
        def __init__(self, error: Mapping[str, Any]) -> None:
            self._raw_error = dict(error)
            self.message = error.get('message')
            self.code = error.get('code')
            self.hint = error.get('hint')
            self.details = error.get('details')
            super().__init__(str(self.message))

APIError = _APIError

PAGE_CAP = 1000
COLUMNS = ('seq', 'event_id', 'user_id', 'ts', 'kind', 'module_id', 'ref_id', 'schema_v', 'payload')
DEFAULTS: Mapping[str, Any] = {'user_id': 'default', 'module_id': None, 'ref_id': None, 'schema_v': 2,
                               'payload': '{}'}
NOT_NULL = ('event_id', 'user_id', 'ts', 'kind', 'schema_v', 'payload')
TEXT_COLUMNS = ('event_id', 'user_id', 'ts', 'kind', 'module_id', 'ref_id', 'payload')


def api_error(code: str, message: str = 'erreur simulée') -> Exception:
    """A postgrest.APIError (or a stand-in with the same attributes) carrying `code`."""
    return APIError({'code': code, 'message': message, 'hint': None, 'details': None})


class FakeUnsupported(NotImplementedError):
    """A call the real replica code must never make."""


class FakeResponse:
    def __init__(self, data: list[dict[str, Any]]) -> None:
        self.data = data
        self.count = None

    def __repr__(self) -> str:
        return f'FakeResponse({len(self.data)} rows)'


def _roundtrip(value: Any) -> Any:
    return json.loads(json.dumps(value, ensure_ascii=False))


class _Query:
    _ALLOWED = ('select', 'upsert', 'eq', 'gt', 'order', 'range', 'execute')

    def __init__(self, client: FakeSupabase, table: str) -> None:
        self._client = client
        self._table = table
        self._op: str | None = None
        self._rows: list[dict[str, Any]] = []
        self._filters: list[tuple[str, str, Any]] = []
        self._order: str | None = None
        self._desc = False
        self._range: tuple[int, int] | None = None

    def __getattr__(self, name: str) -> Any:
        if name.startswith('__'):
            raise AttributeError(name)
        raise FakeUnsupported(f'FakeSupabase : appel non pris en charge : .{name}()')

    # builders -----------------------------------------------------------------------------------
    def select(self, *columns: str, **kwargs: Any) -> _Query:
        if self._op is not None:
            raise FakeUnsupported('FakeSupabase : select() après une autre opération')
        if kwargs:
            raise FakeUnsupported(f'FakeSupabase : select() avec {sorted(kwargs)} non pris en charge')
        if columns != ('*',):
            raise FakeUnsupported(f"FakeSupabase : seul select('*') est pris en charge, reçu {columns!r}")
        self._op = 'select'
        return self

    def upsert(self, json_rows: Any, *, on_conflict: str = '', ignore_duplicates: bool = False,
               **kwargs: Any) -> _Query:
        if self._op is not None:
            raise FakeUnsupported('FakeSupabase : upsert() après une autre opération')
        if kwargs:
            raise FakeUnsupported(f'FakeSupabase : upsert() avec {sorted(kwargs)} non pris en charge')
        if on_conflict != 'event_id' or ignore_duplicates is not True:
            raise FakeUnsupported("FakeSupabase : upsert exige on_conflict='event_id', ignore_duplicates=True")
        rows = json_rows if isinstance(json_rows, list) else [json_rows]
        self._rows = _roundtrip(rows)              # serialised like an HTTP body
        self._op = 'upsert'
        return self

    def _filter(self, kind: str, column: str, value: Any) -> _Query:
        if self._op != 'select':
            raise FakeUnsupported(f'FakeSupabase : {kind}() hors d\'une lecture')
        if column not in COLUMNS:
            raise FakeUnsupported(f'FakeSupabase : colonne inconnue {column!r}')
        self._filters.append((kind, column, value))
        return self

    def eq(self, column: str, value: Any) -> _Query:
        return self._filter('eq', column, value)

    def gt(self, column: str, value: Any) -> _Query:
        return self._filter('gt', column, value)

    def order(self, column: str, *, desc: bool = False, **kwargs: Any) -> _Query:
        if self._op != 'select' or kwargs:
            raise FakeUnsupported('FakeSupabase : order() non pris en charge ici')
        self._order = column
        self._desc = desc
        return self

    def range(self, start: int, end: int, **kwargs: Any) -> _Query:
        if self._op != 'select' or kwargs:
            raise FakeUnsupported('FakeSupabase : range() non pris en charge ici')
        self._range = (int(start), int(end))
        return self

    # execution ----------------------------------------------------------------------------------
    def execute(self) -> FakeResponse:
        if self._op is None:
            raise FakeUnsupported('FakeSupabase : execute() sans opération')
        self._client._before_execute(self._op, self._table, self)
        if self._op == 'upsert':
            return FakeResponse(_roundtrip(self._client._upsert(self._table, self._rows)))
        return FakeResponse(_roundtrip(self._client._select(self._table, self)))


class FakeSupabase:
    """In-memory stand-in for a supabase client (see the module comment)."""

    def __init__(self, *, tables: Iterable[str] = ('academy_events',), page_cap: int = PAGE_CAP) -> None:
        self._tables: dict[str, list[dict[str, Any]]] = {name: [] for name in tables}
        self._seq: dict[str, int] = {name: 0 for name in self._tables}
        self.page_cap = page_cap
        self.calls: list[tuple[str, str]] = []        # (op, table) of every execute(), failed ones included
        self._one_shot: list[tuple[Exception | None, tuple[str, ...]]] = []
        self._outage: Exception | None = None

    def __getattr__(self, name: str) -> Any:
        if name.startswith('__'):
            raise AttributeError(name)
        raise FakeUnsupported(f'FakeSupabase : appel non pris en charge : client.{name}')

    # the only entry point -------------------------------------------------------------------------
    def table(self, name: str) -> _Query:
        return _Query(self, name)

    # failure injection ----------------------------------------------------------------------------
    def fail_next(self, exc: Exception, *, ops: Sequence[str] = ('select', 'upsert'), times: int = 1,
                  after: int = 0) -> None:
        """Raise `exc` at the next `times` executions of an op in `ops`, after `after` successful ones."""
        for _ in range(after):
            self._one_shot.append((None, tuple(ops)))
        for _ in range(times):
            self._one_shot.append((exc, tuple(ops)))

    def outage(self, exc: Exception | None = None) -> None:
        self._outage = exc if exc is not None else ConnectionError('connexion refusée (panne simulée)')

    def restore(self) -> None:
        self._outage = None
        self._one_shot.clear()

    def drop_table(self, name: str = 'academy_events') -> None:
        self._tables.pop(name, None)

    def create_table(self, name: str = 'academy_events') -> None:
        self._tables.setdefault(name, [])
        self._seq.setdefault(name, 0)

    # inspection and seeding -----------------------------------------------------------------------
    def rows(self, name: str = 'academy_events') -> list[dict[str, Any]]:
        return copy.deepcopy(self._tables.get(name, []))

    def count(self, name: str = 'academy_events', *, user_id: str | None = None) -> int:
        return sum(1 for row in self._tables.get(name, []) if user_id is None or row['user_id'] == user_id)

    def calls_of(self, op: str) -> int:
        return sum(1 for done, _table in self.calls if done == op)

    def seed(self, rows: Iterable[Mapping[str, Any]], *, name: str = 'academy_events', seq: int | None = None) -> None:
        """Insert rows directly (another device, or an identity committed out of order with `seq`)."""
        for offset, row in enumerate(rows):
            data = self._complete(_roundtrip(dict(row)))
            if any(stored['event_id'] == data['event_id'] for stored in self._tables[name]):
                continue
            if seq is None:
                self._seq[name] += 1
                data['seq'] = self._seq[name]
            else:
                data['seq'] = seq + offset
                self._seq[name] = max(self._seq[name], data['seq'])
            self._tables[name].append(data)

    # internals ------------------------------------------------------------------------------------
    def _before_execute(self, op: str, table: str, query: _Query) -> None:
        self.calls.append((op, table))
        if self._outage is not None:
            raise self._outage
        for position, (exc, ops) in enumerate(self._one_shot):
            if op in ops:
                del self._one_shot[position]
                if exc is not None:
                    raise exc
                break
        if table not in self._tables:
            raise api_error('PGRST205', f"Could not find the table 'public.{table}' in the schema cache")

    @staticmethod
    def _complete(row: dict[str, Any]) -> dict[str, Any]:
        for column in row:
            if column not in COLUMNS:
                raise api_error('PGRST204', f"Could not find the '{column}' column of 'academy_events'")
        data = {column: row.get(column, DEFAULTS.get(column)) for column in COLUMNS if column != 'seq'}
        for column in NOT_NULL:
            if data[column] is None:
                raise api_error('23502', f'null value in column "{column}" violates not-null constraint')
        for column in TEXT_COLUMNS:
            if data[column] is not None and not isinstance(data[column], str):
                raise api_error('22P02', f'column "{column}" is text, received {type(data[column]).__name__}')
        if isinstance(data['schema_v'], bool) or not isinstance(data['schema_v'], int):
            raise api_error('22P02', 'column "schema_v" is integer')
        return data

    def _upsert(self, table: str, rows: list[Any]) -> list[dict[str, Any]]:
        store = self._tables[table]
        known = {row['event_id'] for row in store}
        prepared: list[dict[str, Any]] = []
        for row in rows:
            if not isinstance(row, dict):
                raise api_error('PGRST102', 'Invalid body')
            if 'seq' in row:
                raise api_error('428C9', 'cannot insert a non-DEFAULT value into column "seq"')
            prepared.append(self._complete(row))       # the whole statement fails before any insert
        inserted: list[dict[str, Any]] = []
        for data in prepared:
            # PostgreSQL draws the identity value before it detects the conflict, so a skipped
            # duplicate still consumes one (checked on PostgreSQL 16): seq has gaps.
            self._seq[table] += 1
            if data['event_id'] in known:
                continue                                # ON CONFLICT (event_id) DO NOTHING
            data = {'seq': self._seq[table], **data}
            store.append(data)
            known.add(data['event_id'])
            inserted.append(data)
        return inserted

    def _select(self, table: str, query: _Query) -> list[dict[str, Any]]:
        rows = list(self._tables[table])
        for kind, column, value in query._filters:
            if kind == 'eq':
                rows = [row for row in rows if row[column] is not None and str(row[column]) == str(value)]
            else:
                rows = [row for row in rows if row[column] is not None and float(row[column]) > float(value)]
        if query._order is not None:
            rows.sort(key=lambda row: (row[query._order] is None, row[query._order]),
                      reverse=query._desc)
        start, end = query._range if query._range is not None else (0, len(rows) - 1)
        size = max(0, min(end - start + 1, self.page_cap))
        return [dict(row) for row in rows[start:start + size]]


__all__ = ['APIError', 'FakeResponse', 'FakeSupabase', 'FakeUnsupported', 'PAGE_CAP', 'api_error']
