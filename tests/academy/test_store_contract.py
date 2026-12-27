from __future__ import annotations

# Contract of the progress store (SPEC §7.2–§7.5, §11.5): one suite run on SqliteLog and on
# SupabaseReplica(FakeSupabase()) (duplicates, accents and LaTeX round trip, NUL refused, pagination
# beyond 1000, batch ts order), then the ProgressStore behaviour on both configurations: incremental
# pull with overlap, injected PGRST205 / 42501 / connection error, outage then resync, conflicts on
# sync and on import, read-only store, durable flag, export-import-export equality, open_store
# settings and the command line. Nothing here touches academy/data, data/ or the network.

import json
import sqlite3
import uuid
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path

import pytest

from academy.engine import rules
from academy.store import events as ev
from academy.store.backends import (
    PROBE_EVENT_ID,
    SqliteLog,
    StoreError,
    SupabaseReplica,
    UnavailableClient,
    classify_error,
    open_local_log,
)
from academy.store.events import Event
from academy.store.store import (
    EXPORT_FORMAT,
    READ_ONLY_MESSAGE,
    ProgressStore,
    check_passcode,
    events_sha256,
    open_store,
    parse_export,
    read_settings,
)
from fakes import FakeSupabase, FakeUnsupported, api_error

FIXED_NOW = datetime(2026, 12, 15, 9, 0, 0, tzinfo=timezone.utc)
LATEX_TEXT = ('Écart-type : $\\sigma = \\sqrt{\\dfrac{1}{n-1}\\sum (x_i - \\bar{x})^2}$, '
              "$a \\neq 0$, $14{,}72\\,\\%$ ; cœur, l’émetteur « EUR » \"guillemets\"\nligne 2\t"
              ' 東京 \U0001d4b3 \\\\ fin')


def uid(n: int) -> str:
    return str(uuid.UUID(int=n, version=4))


# --- Event factories ---------------------------------------------------------------------------------

def time_event(n: int, *, now: datetime = FIXED_NOW, index: int = 0, seconds: int = 60) -> Event:
    return ev.new_event('time_logged', payload={'activite': 'lecon', 'secondes': seconds, 'source': 'mesure',
                                                'jour': '2026-12-15'},
                        now=now, index=index, event_id=uid(n), module_id='MATH-101')


def section_event(section: str = 'MATH-101.C2.S1', *, now: datetime = FIXED_NOW, index: int = 0) -> Event:
    return ev.new_event('section_read', payload={}, now=now, index=index,
                        event_id=ev.section_read_event_id(section), module_id=section.split('.')[0],
                        ref_id=section)


def enrol_event(day: str, *, now: datetime = FIXED_NOW, mode: int = 12) -> Event:
    return ev.new_event('enrollment_started', payload={'date': day, 'mode_hebdo': mode}, now=now,
                        event_id=ev.enrollment_event_id())


def report_event(text: str = LATEX_TEXT, *, now: datetime = FIXED_NOW) -> Event:
    payload = {'notions': ['puissances', text], 'a_retravailler': ['MATH-101:puissances'],
               'erreurs': [{'etiquette': 'puissance:exposants_additionnes', 'commentaire': text}],
               'resume': text}
    return ev.new_event('tutor_report', payload=payload, now=now, event_id=ev.tutor_report_event_id(payload),
                        module_id='MATH-101', ref_id='MATH-101.C2')


def dispute_event(n: int, text: str = LATEX_TEXT, *, now: datetime = FIXED_NOW) -> Event:
    return ev.new_event('item_disputed', payload={'attempt_id': None, 'raw': text, 'commentaire': text},
                        now=now, event_id=uid(n), module_id='MATH-101', ref_id='MATH-101.C2.E07/1')


def attempt_started(attempt: str, *, now: datetime = FIXED_NOW) -> Event:
    payload = {'kind': 'quiz', 'attempt_no': 1, 'direct': False, 'started_at': ev.utc_ts(now),
               'deadline': ev.utc_ts(now.replace(hour=10)), 'duree_min': 60,
               'content_hash': '0123456789abcdef', 'rules_version': rules.RULES_VERSION, 'scope': [],
               'paper': [{'slot_id': '', 'item_id': 'MATH-101.C2.Q01', 'points': 1}]}
    return ev.new_event('attempt_started', payload=payload, now=now, event_id=attempt,
                        module_id='MATH-101', ref_id='MATH-101.C2.QUIZ')


def attempt_submitted(attempt: str, *, status: str = 'correct', awarded: float = 1, duration: float = 600.0,
                      now: datetime = FIXED_NOW, index: int = 1) -> Event:
    payload = {'assessment_id': 'MATH-101.C2.QUIZ', 'kind': 'quiz', 'attempt_no': 1, 'closed_by': 'rendu',
               'sans_aide': True, 'duration_s': duration, 'rules_version': rules.RULES_VERSION,
               'content_hash': '0123456789abcdef',
               'parts': [{'item_id': 'MATH-101.C2.Q01', 'slot_id': None, 'part': '', 'type': 'nombre',
                          'niveau': 1, 'competences': ['MATH-101:puissances'], 'points': 1, 'auto': True,
                          'raw': '32', 'status': status, 'awarded': awarded, 'error_tag': None, 'cle': '32'}],
               'tardif': []}
    return ev.new_event('attempt_submitted', payload=payload, now=now, index=index,
                        event_id=ev.submission_event_id(attempt), module_id='MATH-101', ref_id=attempt)


def with_nul(event: Event) -> Event:
    payload = dict(event.payload)
    payload['commentaire'] = 'avant\x00après'
    return Event(event.event_id, event.user_id, event.ts, event.kind, event.module_id, event.ref_id,
                 event.schema_v, payload)


def accept_all(curriculum: object, event: Event) -> str | None:
    return None


class Clock:
    """Injected monotonic clock of ProgressStore (breaker and sync interval)."""

    def __init__(self) -> None:
        self.t = 1000.0

    def __call__(self) -> float:
        return self.t

    def advance(self, seconds: float) -> None:
        self.t += seconds


# --- The two backends behind one interface ---------------------------------------------------------

class LocalBackend:
    name = 'sqlite'

    def __init__(self, tmp_path: Path) -> None:
        self.log = SqliteLog(tmp_path / 'progress.db')

    def write(self, events: Sequence[Event]) -> int:
        return self.log.append(events)[0]

    def read(self) -> list[Event]:
        return self.log.load()


class RemoteBackend:
    name = 'supabase'

    def __init__(self) -> None:
        self.fake = FakeSupabase()
        self.replica = SupabaseReplica(self.fake)

    def write(self, events: Sequence[Event]) -> int:
        before = self.fake.count()
        self.replica.push(events)
        return self.fake.count() - before

    def read(self) -> list[Event]:
        return self.replica.pull()[0]


@pytest.fixture(params=['sqlite', 'supabase'])
def backend(request: pytest.FixtureRequest, tmp_path: Path) -> LocalBackend | RemoteBackend:
    return LocalBackend(tmp_path) if request.param == 'sqlite' else RemoteBackend()


# --- Contract suite: identical behaviour of both backends ------------------------------------------

def test_round_trip_accents_and_latex(backend: LocalBackend | RemoteBackend) -> None:
    written = [report_event(), dispute_event(1), section_event(), enrol_event('2026-12-15')]
    assert backend.write(written) == len(written)
    read = backend.read()
    assert sorted(read, key=ev.order_key) == sorted(written, key=ev.order_key)
    by_id = {event.event_id: event for event in read}
    for event in written:
        assert ev.event_to_row(by_id[event.event_id]) == ev.event_to_row(event)    # identical bytes
        assert ev.payload_sha(by_id[event.event_id].payload) == ev.payload_sha(event.payload)
    assert by_id[written[0].event_id].payload['resume'] == LATEX_TEXT


def test_both_backends_store_identical_rows(tmp_path: Path) -> None:
    local, remote = LocalBackend(tmp_path), RemoteBackend()
    events = [report_event(), dispute_event(2), time_event(3)]
    local.write(events)
    remote.write(events)
    rows_local = sorted((ev.event_to_row(e) for e in local.read()), key=lambda r: str(r['event_id']))
    rows_remote = sorted((ev.event_to_row(e) for e in remote.read()), key=lambda r: str(r['event_id']))
    assert rows_local == rows_remote
    raw_payloads = {row['event_id']: row['payload'] for row in remote.fake.rows()}
    with sqlite3.connect(str(local.log.path)) as conn:
        stored = dict(conn.execute('SELECT event_id, payload FROM academy_events').fetchall())
    assert stored == {key: value for key, value in raw_payloads.items() if key in stored}


def test_duplicates_inserted_once(backend: LocalBackend | RemoteBackend) -> None:
    events = [time_event(1), time_event(2), section_event()]
    assert backend.write(events) == 3
    assert backend.write(events) == 0
    assert backend.write([events[0], events[0]]) == 0
    # A re-read section (same det. id, later ts) is the same fact: inserted once.
    assert backend.write([section_event(now=FIXED_NOW.replace(hour=12))]) == 0
    assert len(backend.read()) == 3


def test_nul_character_refused(backend: LocalBackend | RemoteBackend) -> None:
    bad = with_nul(dispute_event(5))
    with pytest.raises(StoreError) as info:
        backend.write([time_event(1), bad])
    assert 'NUL' in info.value.message
    assert backend.read() == []                  # nothing of the batch was written


def test_pagination_beyond_1000(backend: LocalBackend | RemoteBackend) -> None:
    events = [time_event(n, index=n) for n in range(1, 2346)]
    assert backend.write(events) == 2345
    read = backend.read()
    assert len(read) == 2345 and len({event.event_id for event in read}) == 2345
    if isinstance(backend, RemoteBackend):
        assert backend.fake.calls_of('upsert') == 5                 # chunks of 500
        assert backend.fake.calls_of('select') == 3                 # pages of 1000, 1000, 345


def test_batch_ts_order_is_creation_order(backend: LocalBackend | RemoteBackend) -> None:
    # Five events built with the same `now`: ts differ by 1 µs, so (ts, event_id) order is creation
    # order even though the ids sort the other way.
    ids = [uid(n) for n in (50, 40, 30, 20, 10)]
    events = [ev.new_event('time_logged', payload={'activite': 'lab', 'secondes': 5, 'source': 'mesure',
                                                   'jour': '2026-12-15'},
                           now=FIXED_NOW, index=i, event_id=ids[i]) for i in range(5)]
    assert sorted(ids) != ids
    backend.write(list(reversed(events)))
    read = backend.read()
    assert [event.event_id for event in sorted(read, key=ev.order_key)] == ids
    if isinstance(backend, LocalBackend):
        assert [event.event_id for event in read] == ids            # load() is already ordered


# --- SqliteLog specifics -------------------------------------------------------------------------------

def test_sqlite_schema_and_location(tmp_path: Path) -> None:
    log = SqliteLog(tmp_path / 'sous' / 'progress.db')
    with sqlite3.connect(str(log.path)) as conn:
        tables = {row[0] for row in conn.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
        columns = [row[1] for row in conn.execute('PRAGMA table_info(academy_events)')]
    assert {'academy_events', 'academy_conflicts', 'academy_meta'} <= tables
    assert columns == ['event_id', 'user_id', 'ts', 'kind', 'module_id', 'ref_id', 'schema_v', 'payload', 'synced']
    log.set_meta('last_seq', '42')
    assert log.get_meta('last_seq') == '42' and log.get_meta('absent') is None
    SqliteLog(log.path)                                            # re-opening is harmless


def test_supabase_schema_keeps_the_table_append_only_and_private() -> None:
    # STORE-04: a Supabase project grants every privilege on new public tables to anon, authenticated
    # and service_role by default; `grant select, insert` alone revokes nothing. The public key (anon)
    # must open nothing: anyone who has it would read the progress and fill the table.
    from academy import paths
    lines = [line.split('--')[0] for line in paths.SQL_PATH.read_text(encoding='utf-8').lower().splitlines()]
    orders = [' '.join(order.split()) for order in ' '.join(lines).split(';')]
    assert 'alter table public.academy_events enable row level security' in orders
    rights = [order for order in orders if order.startswith(('grant', 'revoke'))]
    assert rights == ['revoke all on public.academy_events from anon, authenticated, service_role',
                      'grant select, insert on public.academy_events to service_role']
    assert not any('policy' in order or 'disable' in order for order in orders)


def test_sqlite_unsynced_and_mark_synced(tmp_path: Path) -> None:
    log = SqliteLog(tmp_path / 'progress.db')
    log.append([time_event(1), time_event(2)])
    log.append([time_event(3)], synced=True)
    assert {e.event_id for e in log.unsynced()} == {uid(1), uid(2)}
    log.mark_synced([uid(1)])
    assert [e.event_id for e in log.unsynced()] == [uid(2)]
    log.append([time_event(2)], synced=True)                        # the replica holds it: flagged synced
    assert log.unsynced() == [] and log.unsynced_count() == 0 and log.count() == 3


def test_sqlite_append_reports_conflicts_without_writing(tmp_path: Path) -> None:
    log = SqliteLog(tmp_path / 'progress.db')
    first = enrol_event('2026-12-15')
    second = enrol_event('2026-12-20')
    inserted, conflicting = log.append([first, second])
    assert inserted == 1 and conflicting == (second,)
    assert log.load()[0].payload['date'] == '2026-12-15'             # the first stored row wins


def test_sqlite_replace_keeps_local_row_in_conflicts(tmp_path: Path) -> None:
    log = SqliteLog(tmp_path / 'progress.db')
    local = enrol_event('2026-12-20')
    remote = enrol_event('2026-12-15', now=FIXED_NOW.replace(hour=8))
    log.append([local])
    log.replace(remote, origin='sync')
    assert log.load() == [remote] and log.unsynced() == []
    assert log.conflict_count() == 1
    conflict = log.conflicts()[0]
    assert (conflict.event_id, conflict.kind, conflict.origin, conflict.kept) == (
        local.event_id, 'enrollment_started', 'sync', 'remote')
    with sqlite3.connect(str(log.path)) as conn:
        other = json.loads(conn.execute('SELECT other_row FROM academy_conflicts').fetchone()[0])
    assert other['payload'] == {'date': '2026-12-20', 'mode_hebdo': 12}
    log.record_conflict(remote, local, origin='import', kept_side='local')
    log.record_conflict(remote, local, origin='import', kept_side='local')   # stored once
    assert log.conflict_count() == 2


def test_sqlite_unreadable_row_is_skipped_not_fatal(tmp_path: Path) -> None:
    log = SqliteLog(tmp_path / 'progress.db')
    log.append([time_event(1)])
    with sqlite3.connect(str(log.path)) as conn:
        conn.execute("INSERT INTO academy_events (event_id, ts, kind, payload) VALUES "
                     "('abimee', '2026-12-15T09:00:00.000000Z', 'time_logged', '{pas du json')")
    assert [e.event_id for e in log.load()] == [uid(1)]
    assert log.unreadable == ('abimee',)
    # STORE-11: the other reads (a push reads unsynced, a conflict check reads get) keep the warning
    log.append([time_event(2)])
    assert [e.event_id for e in log.unsynced()] == [uid(1), uid(2)] and log.get([uid(2)])
    assert log.unreadable == ('abimee',)
    store = ProgressStore(log, None, passcode_set=True, local_durable=True)
    assert 'ligne(s) locale(s) illisible(s)' in store.status().last_error


def test_sqlite_failure_is_a_store_error(tmp_path: Path) -> None:
    blocker = tmp_path / 'fichier'
    blocker.write_text('x', encoding='utf-8')
    with pytest.raises(StoreError):
        SqliteLog(blocker / 'progress.db')


def test_local_log_falls_back_to_temporary_dir(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    blocker = tmp_path / 'fichier'
    blocker.write_text('x', encoding='utf-8')
    monkeypatch.setattr('tempfile.tempdir', str(tmp_path / 'tmp'))
    (tmp_path / 'tmp').mkdir()
    log = open_local_log(blocker / 'data')
    assert log.temporary is True
    assert log.path == tmp_path / 'tmp' / 'quant_academy' / 'progress.db'
    normal = open_local_log(tmp_path / 'data')
    assert normal.temporary is False and normal.path == tmp_path / 'data' / 'progress.db'


# --- SupabaseReplica specifics -------------------------------------------------------------------------

def test_probe_statuses_never_raise() -> None:
    fake = FakeSupabase()
    replica = SupabaseReplica(fake)
    assert replica.probe() == 'ok'
    assert replica.probe() == 'ok'                                  # the sentinel row is upserted once
    assert [row['event_id'] for row in fake.rows()] == [PROBE_EVENT_ID]
    cases = [(api_error('PGRST205'), 'table_absente'), (api_error('42P01'), 'table_absente'),
             (api_error('42501'), 'acces_refuse'), (ConnectionError('refusé'), 'injoignable'),
             (TimeoutError('délai'), 'injoignable'), (api_error('PGRST301'), 'injoignable'),
             (RuntimeError('imprévu'), 'injoignable')]
    for exc, expected in cases:
        fake.fail_next(exc)
        assert replica.probe() == expected
        assert replica.last_error
    fake.drop_table()
    assert replica.probe() == 'table_absente'
    assert SupabaseReplica(UnavailableClient(ValueError('URL invalide'))).probe() == 'injoignable'


def test_probe_row_never_pulled() -> None:
    fake = FakeSupabase()
    replica = SupabaseReplica(fake)
    replica.probe()
    replica.push([time_event(1)])
    events, highest = replica.pull()
    assert [e.event_id for e in events] == [uid(1)] and highest == 2


def test_replica_errors_raise_store_error_with_status() -> None:
    fake = FakeSupabase()
    replica = SupabaseReplica(fake)
    for exc, status in [(api_error('PGRST205'), 'table_absente'), (api_error('42501'), 'acces_refuse'),
                        (ConnectionError('x'), 'injoignable')]:
        for call in (lambda: replica.push([time_event(1)]), lambda: replica.pull(),
                     lambda: replica.fetch([uid(1)])):
            fake.fail_next(exc)
            with pytest.raises(StoreError) as info:
                call()
            assert info.value.status == status and classify_error(info.value) == status


def test_push_partial_failure_counts_confirmed_chunks() -> None:
    fake = FakeSupabase()
    replica = SupabaseReplica(fake)
    fake.fail_next(ConnectionError('coupure'), ops=('upsert',), after=1)
    with pytest.raises(StoreError) as info:
        replica.push([time_event(n) for n in range(1, 1201)])
    assert info.value.partial == 500 and fake.count() == 500


def test_pull_incremental_and_rejected_rows() -> None:
    fake = FakeSupabase()
    replica = SupabaseReplica(fake)
    replica.push([time_event(n) for n in range(1, 6)])
    events, highest = replica.pull(after_seq=3)
    assert [e.event_id for e in events] == [uid(4), uid(5)] and highest == 5
    assert replica.pull(after_seq=5) == ([], 5)
    fake.seed([{'event_id': 'ligne-etrangere', 'ts': ev.utc_ts(FIXED_NOW), 'kind': 'inconnu', 'payload': '{}'}])
    events, highest = replica.pull()
    assert len(events) == 5 and highest == 6 and replica.rejected == ('ligne-etrangere',)


def test_remote_rows_that_fail_validation_leave_the_store_incomplete(tmp_path: Path) -> None:
    # STORE-05: rows written by a newer version are skipped; the history shown is knowingly partial,
    # so the summative conditions (complete) must not hold, and the reason must stay visible
    fake = FakeSupabase()
    store = make_store(tmp_path, fake=fake)
    newer = ev.event_to_row(time_event(1))
    newer['schema_v'] = ev.SCHEMA_V + 1
    fake.seed([newer, ev.event_to_row(time_event(2))])
    report = store.sync()
    status = store.status()
    assert report.pulled == 1 and status.pulled and status.remote == 'ok'
    assert not status.complete and 'ligne(s) distante(s) illisible(s)' in status.last_error
    store.sync(force=True)                                           # an incremental pull keeps it
    assert not store.status().complete and 'illisible' in store.status().last_error
    fake.drop_table()                                                # the newer rows are gone (project rebuilt)
    fake.create_table()
    fake.seed([ev.event_to_row(time_event(2))])
    store.sync(force=True, full=True)                                # a clean full pull clears it
    assert store.status().complete


def test_a_huge_number_in_a_remote_row_is_a_rejected_row_not_a_failed_sync(tmp_path: Path) -> None:
    # STORE-06: math.isfinite(10**400) raised OverflowError: every sync stopped for good
    fake = FakeSupabase()
    store = make_store(tmp_path, fake=fake)
    payload = {'passed': 1, 'total': 1, 'failures': [], 'source_sha256': '0' * 64, 'duration_s': 0.5,
               'origine': 'local'}
    run = ev.new_event('lab_run', payload=payload, now=FIXED_NOW, event_id=uid(1), module_id='MATH-101',
                       ref_id='MATH-101.C1.L01')
    row = ev.event_to_row(run)
    row['payload'] = json.dumps({**payload, 'duration_s': 10 ** 400})
    fake.seed([row, ev.event_to_row(time_event(2))])
    report = store.sync()
    assert report.pulled == 1 and store.remote.rejected == (uid(1),)
    assert store.status().remote == 'ok' and store.status().pulled      # (incomplete: STORE-05)


@pytest.mark.parametrize('cap', [300, 500, 1000])
def test_full_pull_reads_everything_when_the_server_caps_pages(cap: int) -> None:
    # STORE-08: a project whose PostgREST "Max rows" is below 1000 serves short pages
    fake = FakeSupabase(page_cap=cap)
    replica = SupabaseReplica(fake)
    replica.push([time_event(n, index=n) for n in range(1, 1201)])
    events, highest = replica.pull()
    assert len(events) == 1200 and highest == 1200
    assert [e.event_id for e in replica.pull(after_seq=100)[0]] == [uid(n) for n in range(101, 1201)]


def test_fake_refuses_other_calls() -> None:
    fake = FakeSupabase()
    table = fake.table('academy_events')
    with pytest.raises(FakeUnsupported):
        table.insert({'event_id': 'x'})
    with pytest.raises(FakeUnsupported):
        fake.table('academy_events').upsert([{'event_id': 'x'}]).execute()          # no ignore_duplicates
    with pytest.raises(FakeUnsupported):
        fake.table('academy_events').select('*').in_('event_id', ['x'])
    with pytest.raises(FakeUnsupported):
        fake.table('academy_events').select('*').limit(3)
    with pytest.raises(FakeUnsupported):
        fake.rpc('f')
    with pytest.raises(Exception) as info:
        fake.table('academy_events').upsert([{'event_id': 'x', 'seq': 3, 'ts': 't', 'kind': 'k'}],
                                             on_conflict='event_id', ignore_duplicates=True).execute()
    assert getattr(info.value, 'code', None) == '428C9'


# --- ProgressStore -------------------------------------------------------------------------------------

def make_store(tmp_path: Path, *, fake: FakeSupabase | None = None, name: str = 'a', passcode: bool = True,
               durable: bool = False, clock: Callable[[], float] | None = None) -> ProgressStore:
    log = SqliteLog(tmp_path / name / 'progress.db')
    remote = SupabaseReplica(fake) if fake is not None else None
    return ProgressStore(log, remote, passcode_set=passcode, local_durable=durable,
                         clock=clock if clock is not None else Clock())


@pytest.fixture(params=['local', 'replica'])
def store_config(request: pytest.FixtureRequest) -> str:
    return request.param


def test_store_append_load_on_both_configurations(tmp_path: Path, store_config: str) -> None:
    fake = FakeSupabase() if store_config == 'replica' else None
    store = make_store(tmp_path, fake=fake)
    store.sync()
    batch = [section_event(index=0), time_event(1, index=1), report_event()]
    result = store.append(batch)
    assert (result.inserted, result.duplicates, result.conflicts, result.unsynced) == (3, 0, (), 0)
    again = store.append(batch[:2])
    assert (again.inserted, again.duplicates) == (0, 2)
    assert sorted(store.load(), key=ev.order_key) == store.load()
    assert {e.event_id for e in store.load()} == {e.event_id for e in batch}
    if fake is not None:
        assert fake.count(user_id='default') == 3
    with pytest.raises(StoreError):
        store.append([with_nul(dispute_event(9))])
    other_user = Event(uid(77), 'autre', ev.utc_ts(FIXED_NOW), 'time_logged', None, None, 2,
                       dict(time_event(77).payload))
    with pytest.raises(StoreError):
        store.append([other_user])
    assert len(store.load()) == 3


def test_status_makes_no_network_call(tmp_path: Path) -> None:
    fake = FakeSupabase()
    store = make_store(tmp_path, fake=fake)
    before = len(fake.calls)
    status = store.status()
    store.version()
    store.load()
    assert len(fake.calls) == before
    assert status.remote == 'injoignable' and not status.pulled and not status.complete and not status.durable


def test_incremental_pull_with_overlap(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    fake = FakeSupabase()
    clock = Clock()
    store = make_store(tmp_path, fake=fake, clock=clock)
    other = make_store(tmp_path, fake=fake, name='b')
    rows = rules.SYNC_OVERLAP_ROWS + 100
    other.append([time_event(n, index=n) for n in range(1, rows + 1)])    # seq 1..rows
    asked: list[int | None] = []
    original = store.remote.pull

    def spy(user_id: str = 'default', *, after_seq: int | None = None) -> tuple[list[Event], int]:
        asked.append(after_seq)
        return original(user_id, after_seq=after_seq)

    monkeypatch.setattr(store.remote, 'pull', spy)
    first = store.sync()
    assert asked == [None] and first.pulled == rows and first.status.complete
    highest = store.local.get_meta('last_seq')
    other.append([time_event(1001)])
    report = store.sync(force=True)
    assert asked[-1] == int(highest) - rules.SYNC_OVERLAP_ROWS
    assert report.pulled == 1
    # An identity value committed out of order, inside the overlap window: caught incrementally.
    last = int(store.local.get_meta('last_seq'))
    fake.seed([ev.event_to_row(time_event(2001))], seq=last - 50)
    assert store.sync(force=True).pulled == 1
    # STORE-09: the first row of a whole push statement that committed after a later row is still caught
    fake.seed([ev.event_to_row(time_event(2501))], seq=last - rules.PUSH_CHUNK_ROWS + 1)
    assert store.sync(force=True).pulled == 1
    # Outside the overlap window: only a full pull sees it.
    fake.seed([ev.event_to_row(time_event(3001))], seq=last - rules.SYNC_OVERLAP_ROWS - 50)
    assert store.sync(force=True).pulled == 0
    assert store.sync(force=True, full=True).pulled == 1
    assert asked[-1] is None
    assert store.local.count() == fake.count(user_id='default') == rows + 4


def test_sync_interval_and_first_full_pull(tmp_path: Path) -> None:
    fake = FakeSupabase()
    clock = Clock()
    store = make_store(tmp_path, fake=fake, clock=clock)
    store.sync()
    calls = len(fake.calls)
    store.sync()                                                    # within 10 minutes: skipped
    assert len(fake.calls) == calls
    store.sync(force=True)                                          # forced: runs
    assert len(fake.calls) > calls
    calls = len(fake.calls)
    clock.advance(rules.SYNC_INTERVAL_S + 1)
    store.sync()
    assert len(fake.calls) > calls


@pytest.mark.parametrize('exc, expected', [
    (api_error('PGRST205'), 'table_absente'),
    (api_error('42501'), 'acces_refuse'),
    (ConnectionError('connexion refusée'), 'injoignable'),
])
def test_injected_errors_never_crash(tmp_path: Path, exc: Exception, expected: str) -> None:
    fake = FakeSupabase()
    store = make_store(tmp_path, fake=fake)
    fake.outage(exc)
    report = store.sync(force=True)
    assert report.status.remote == expected
    assert not report.status.complete and not report.status.durable and report.status.last_error
    result = store.append([time_event(1)])                         # learning writes stay possible
    assert result.inserted == 1 and result.unsynced == 1
    assert store.status().unsynced == 1 and len(store.load()) == 1


def test_missing_table_then_created(tmp_path: Path) -> None:
    fake = FakeSupabase(tables=())
    store = make_store(tmp_path, fake=fake)
    assert store.sync(force=True).status.remote == 'table_absente'
    fake.create_table()
    report = store.sync(force=True)
    assert report.status.remote == 'ok' and report.status.complete


def test_outage_then_resync(tmp_path: Path) -> None:
    fake = FakeSupabase()
    clock = Clock()
    store = make_store(tmp_path, fake=fake, clock=clock)
    assert store.sync().status.remote == 'ok'
    fake.outage()
    first = store.append([time_event(1)])                           # push fails, breaker opens
    assert first.unsynced == 1 and store.status().remote == 'injoignable' and store.breaker_open
    calls = len(fake.calls)
    store.append([time_event(2), time_event(3)])                    # no remote call while the breaker is open
    store.sync()
    store.sync(full=True)
    assert len(fake.calls) == calls
    assert store.status().unsynced == 3
    assert store.status().complete                                  # the full pull of this process still counts
    clock.advance(rules.REMOTE_BREAKER_S + 1)
    store.sync()                                                    # breaker elapsed: tries, still down
    assert len(fake.calls) == calls + 1 and store.status().unsynced == 3
    fake.restore()
    report = store.sync(force=True)
    assert report.status.remote == 'ok' and report.pushed == 3 and report.status.unsynced == 0
    assert fake.count(user_id='default') == 3


def test_push_partial_failure_keeps_rest_unsynced(tmp_path: Path) -> None:
    fake = FakeSupabase()
    store = make_store(tmp_path, fake=fake)
    store.sync()
    fake.outage()
    store.append([time_event(n, index=n) for n in range(1, 1201)])
    fake.restore()
    fake.fail_next(ConnectionError('coupure'), ops=('upsert',), after=2)   # probe upsert, chunk 1, then fail
    report = store.sync(force=True)
    assert report.status.remote == 'injoignable'
    assert store.status().unsynced == 700
    assert store.sync(force=True).status.unsynced == 0


def test_conflict_on_push_remote_wins(tmp_path: Path) -> None:
    fake = FakeSupabase()
    device_a = make_store(tmp_path, fake=fake, name='a')
    device_b = make_store(tmp_path, fake=fake, name='b')
    device_a.append([enrol_event('2026-12-15')])
    result = device_b.append([enrol_event('2026-12-20', now=FIXED_NOW.replace(hour=11))])
    assert len(result.conflicts) == 1
    conflict = result.conflicts[0]
    assert (conflict.origin, conflict.kept, conflict.kind) == ('sync', 'remote', 'enrollment_started')
    assert device_b.load()[0].payload['date'] == '2026-12-15'
    assert device_b.status().conflicts == 1 and device_b.conflicts()[0].event_id == conflict.event_id


def test_conflict_on_pull_remote_wins(tmp_path: Path) -> None:
    fake = FakeSupabase()
    device_a = make_store(tmp_path, fake=fake, name='a')
    device_b = make_store(tmp_path, fake=fake, name='b')
    attempt = uid(500)
    device_a.append([attempt_started(attempt), attempt_submitted(attempt, duration=600.0)])
    fake.outage()
    device_b.append([attempt_started(attempt)])
    device_b.append([attempt_submitted(attempt, duration=601.5)])   # same attempt sent from device B
    fake.restore()
    version = device_b.version()
    report = device_b.sync(force=True)
    assert [(c.kind, c.origin, c.kept) for c in report.conflicts] == [('attempt_submitted', 'sync', 'remote')]
    submitted = [e for e in device_b.load() if e.kind == 'attempt_submitted']
    assert submitted[0].payload['duration_s'] == 600.0
    assert device_b.version() == version + 1                        # conflicts move the cache key
    assert device_b.status().unsynced == 0
    assert device_b.sync(force=True).conflicts == ()                # detected once


def test_conflict_on_import_local_wins(tmp_path: Path) -> None:
    source = make_store(tmp_path, name='source')
    attempt = uid(600)
    source.append([enrol_event('2026-12-20'), attempt_started(attempt), attempt_submitted(attempt, duration=99.0)])
    data = source.export_json()
    target = make_store(tmp_path, name='cible')
    target.append([enrol_event('2026-12-15'), attempt_started(attempt), attempt_submitted(attempt)])
    report = target.import_json(data, curriculum=None, verify=accept_all)   # type: ignore[arg-type]
    assert {(c.kind, c.origin, c.kept) for c in report.conflicts} == {
        ('enrollment_started', 'import', 'local'), ('attempt_submitted', 'import', 'local')}
    assert (report.added, report.already_present, report.rejected) == (0, 1, ())
    kept = {e.kind: e for e in target.load()}
    assert kept['enrollment_started'].payload['date'] == '2026-12-15'
    assert kept['attempt_submitted'].payload['duration_s'] == 600.0
    assert target.status().conflicts == 2
    target.import_json(data, curriculum=None, verify=accept_all)          # type: ignore[arg-type]
    assert target.status().conflicts == 2                                # same conflict stored once


def test_read_only_store_refuses_append(tmp_path: Path) -> None:
    fake = FakeSupabase()
    store = make_store(tmp_path, fake=fake, passcode=False)
    assert store.status().writable is False
    with pytest.raises(StoreError) as info:
        store.append([time_event(1)])
    assert info.value.message == READ_ONLY_MESSAGE
    with pytest.raises(StoreError):
        store.import_json(make_store(tmp_path, name='x').export_json(), curriculum=None)   # type: ignore[arg-type]
    assert store.load() == [] and fake.count(user_id='default') == 0
    assert store.sync(force=True).status.remote == 'ok'             # reading stays possible
    assert make_store(tmp_path, name='sans_replique', passcode=False).status().writable is True


def test_durable_flag(tmp_path: Path) -> None:
    assert make_store(tmp_path, name='a').status().durable is False
    assert make_store(tmp_path, name='b', durable=True).status().durable is True
    temporary = ProgressStore(SqliteLog(tmp_path / 't' / 'progress.db', temporary=True), local_durable=True)
    assert temporary.status().durable is False and temporary.status().temporary is True
    fake = FakeSupabase()
    replica = make_store(tmp_path, fake=fake, name='c')
    assert replica.status().durable is False                         # configured, never pulled
    assert replica.sync().status.durable is True
    down = FakeSupabase()
    down.outage()
    paused = make_store(tmp_path, fake=down, name='d', durable=True)
    status = paused.sync().status
    assert (status.complete, status.durable) == (False, True)         # owner declared the disk durable


def test_version_counts_events_and_conflicts(tmp_path: Path) -> None:
    store = make_store(tmp_path)
    assert store.version() == 0
    store.append([time_event(1), time_event(2)])
    assert store.version() == 2
    store.local.record_conflict(time_event(1), time_event(1, seconds=5), origin='import', kept_side='local')
    assert store.version() == 3


def test_local_status_without_replica(tmp_path: Path) -> None:
    store = make_store(tmp_path)
    store.append([time_event(1)])
    status = store.status()
    assert (status.remote, status.complete, status.writable, status.unsynced) == ('non_configure', True, True, 0)
    assert store.sync(force=True, full=True).pulled == 0


# --- Export / import -----------------------------------------------------------------------------------

def rich_events() -> list[Event]:
    attempt = uid(900)
    return [enrol_event('2026-12-15'), section_event(index=1), report_event(), dispute_event(901),
            time_event(902, index=2), attempt_started(attempt), attempt_submitted(attempt)]


def test_export_format(tmp_path: Path) -> None:
    store = make_store(tmp_path)
    store.append(rich_events())
    document = json.loads(store.export_json({'jour': date(2026, 12, 15), 'paire': (1, 2)}, now=FIXED_NOW))
    assert list(document) == ['format', 'format_version', 'exported_at', 'user_id', 'event_count',
                              'events_sha256', 'events', 'snapshot']
    assert document['format'] == EXPORT_FORMAT and document['format_version'] == 2
    assert document['exported_at'] == '2026-12-15T09:00:00.000000Z'
    assert document['event_count'] == 7 and document['events_sha256'] == events_sha256(document['events'])
    assert set(document['events'][0]) == {'event_id', 'ts', 'kind', 'module_id', 'ref_id', 'schema_v', 'payload'}
    assert document['snapshot'] == {'jour': '2026-12-15', 'paire': [1, 2]}
    assert parse_export(store.export_json()) == document['events']


def test_export_import_export_equality(tmp_path: Path, store_config: str) -> None:
    fake = FakeSupabase() if store_config == 'replica' else None
    source = make_store(tmp_path, name='source')
    source.append(rich_events())
    first = source.export_json(now=FIXED_NOW)
    target = make_store(tmp_path, fake=fake, name='cible')
    target.sync()
    report = target.import_json(first, curriculum=None, verify=accept_all)   # type: ignore[arg-type]
    assert (report.added, report.already_present, report.conflicts, report.rejected) == (7, 0, (), ())
    assert target.export_json(now=FIXED_NOW) == first
    again = target.import_json(first, curriculum=None, verify=accept_all)    # type: ignore[arg-type]
    assert (again.added, again.already_present) == (0, 7)
    if fake is not None:
        assert fake.count(user_id='default') == 7 and target.status().unsynced == 0


def test_import_is_a_union(tmp_path: Path) -> None:
    source = make_store(tmp_path, name='source')
    source.append([time_event(1)])
    target = make_store(tmp_path, name='cible')
    target.append([time_event(2)])
    target.import_json(source.export_json(), curriculum=None)       # type: ignore[arg-type]
    assert {e.event_id for e in target.load()} == {uid(1), uid(2)}


def _document(store: ProgressStore) -> dict:
    return json.loads(store.export_json())


def _encode(document: dict, *, rehash: bool = True) -> bytes:
    if rehash:
        document['events_sha256'] = events_sha256(document['events'])
        document['event_count'] = len(document['events'])
    return json.dumps(document, ensure_ascii=False).encode('utf-8')


def test_import_file_checks(tmp_path: Path) -> None:
    source = make_store(tmp_path, name='source')
    source.append([time_event(1), report_event()])
    target = make_store(tmp_path, name='cible')
    bad_files = []
    document = _document(source)
    document['format'] = 'autre'
    bad_files.append(_encode(document))
    document = _document(source)
    document['format_version'] = 1
    bad_files.append(_encode(document))
    document = _document(source)
    document['events'][0]['payload']['secondes'] = 6000                 # edited without the hash
    bad_files.append(_encode(document, rehash=False))
    document = _document(source)
    document['event_count'] = 5
    bad_files.append(_encode(document, rehash=False))
    bad_files.extend([b'{pas du json', b'\xff\xfe', b'[]'])
    for data in bad_files:
        with pytest.raises(StoreError):
            target.import_json(data, curriculum=None)              # type: ignore[arg-type]
    assert target.load() == []


def test_import_rejects_invalid_events_and_keeps_the_rest(tmp_path: Path) -> None:
    source = make_store(tmp_path, name='source')
    source.append([time_event(1), time_event(2)])
    document = _document(source)
    document['events'][1]['payload']['secondes'] = -1
    target = make_store(tmp_path, name='cible')
    report = target.import_json(_encode(document), curriculum=None)  # type: ignore[arg-type]
    assert report.added == 1 and len(report.rejected) == 1 and uid(2) in report.rejected[0]


def test_import_integrity_rules(tmp_path: Path) -> None:
    attempt_ok, attempt_orphan, attempt_edited, attempt_stored = uid(701), uid(702), uid(703), uid(704)
    source = make_store(tmp_path, name='source')
    source.append([attempt_started(attempt_ok), attempt_submitted(attempt_ok),
                   attempt_started(attempt_edited), attempt_submitted(attempt_edited),
                   attempt_submitted(attempt_stored)])
    source.append([ev.new_event('attempt_submitted', payload=dict(attempt_submitted(attempt_orphan).payload),
                                now=FIXED_NOW, event_id=ev.submission_event_id(attempt_orphan),
                                module_id='MATH-101', ref_id=attempt_orphan)])
    target = make_store(tmp_path, name='cible')
    target.append([attempt_started(attempt_stored)])                 # its start is already stored
    seen: list[str] = []

    def verify(curriculum: object, event: Event) -> str | None:
        seen.append(str(event.ref_id))
        return f'copie modifiée : {event.ref_id}' if event.ref_id == attempt_edited else None

    report = target.import_json(source.export_json(), curriculum=None, verify=verify)   # type: ignore[arg-type]
    assert sorted(seen) == sorted([attempt_ok, attempt_edited, attempt_stored])
    assert any(attempt_orphan in reason for reason in report.rejected)
    assert f'copie modifiée : {attempt_edited}' in report.rejected
    stored = {(e.kind, e.ref_id) for e in target.load()}
    assert ('attempt_submitted', attempt_ok) in stored and ('attempt_submitted', attempt_stored) in stored
    assert ('attempt_submitted', attempt_edited) not in stored and ('attempt_submitted', attempt_orphan) not in stored
    # An identical submission already stored is not verified again; a failing check rejects.
    seen.clear()

    def broken(curriculum: object, event: Event) -> str | None:
        raise RuntimeError('grading absent')

    again = target.import_json(source.export_json(), curriculum=None, verify=broken)   # type: ignore[arg-type]
    assert any(reason.startswith('vérification impossible') and attempt_edited in reason for reason in again.rejected)
    assert not any(attempt_ok in reason for reason in again.rejected)


# --- open_store, settings, passcode ---------------------------------------------------------------------

def test_open_store_without_settings(isolated_paths: object, tmp_data_dir: Path) -> None:
    store = open_store(use_dotenv=False)
    status = store.status()
    assert store.remote is None and status.local_path == str(tmp_data_dir / 'progress.db')
    assert (status.remote, status.writable, status.durable, status.complete) == ('non_configure', True, False, True)


def test_open_store_settings(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    made: list[tuple[str, str]] = []
    fake = FakeSupabase()

    def factory(url: str, key: str) -> FakeSupabase:
        made.append((url, key))
        return fake

    monkeypatch.setenv('QA_LOCAL_DURABLE', '1')
    local = open_store(data_dir=tmp_path / 'l', use_dotenv=False, client_factory=factory)
    assert local.remote is None and local.status().durable is True and made == []
    secrets = {'SUPABASE_URL': ' https://exemple.supabase.co ', 'SUPABASE_KEY': 'cle', 'QA_PASSCODE': ''}
    read_only = open_store(secrets, data_dir=tmp_path / 'r', use_dotenv=False, client_factory=factory)
    assert made == [('https://exemple.supabase.co', 'cle')]
    assert read_only.remote is not None and read_only.status().writable is False
    assert len(fake.calls) == 0                                         # no network call in open_store
    monkeypatch.setenv('QA_PASSCODE', 'académie')
    writable = open_store(secrets, data_dir=tmp_path / 'w', use_dotenv=False, client_factory=factory)
    assert writable.status().writable is True
    assert writable.sync().status.remote == 'ok'
    assert read_settings({'QA_LOCAL_DURABLE': 1}, use_dotenv=False)['QA_LOCAL_DURABLE'] == '1'
    assert read_settings({'QA_PASSCODE': 'secret'}, use_dotenv=False)['QA_PASSCODE'] == 'secret'


def test_open_store_with_broken_client(tmp_path: Path) -> None:
    def factory(url: str, key: str) -> object:
        raise ValueError('Invalid URL')

    store = open_store({'SUPABASE_URL': 'pas-une-url', 'SUPABASE_KEY': 'k', 'QA_PASSCODE': 'p'},
                       data_dir=tmp_path, use_dotenv=False, client_factory=factory)
    assert isinstance(store.remote.client, UnavailableClient)
    assert 'Invalid URL' in store.status().last_error
    report = store.sync(force=True)
    assert report.status.remote == 'injoignable' and not report.status.complete
    assert store.append([time_event(1)]).unsynced == 1


def test_real_supabase_client_is_built_without_network(tmp_path: Path) -> None:
    pytest.importorskip('supabase')
    store = open_store({'SUPABASE_URL': 'https://exemple.invalid', 'SUPABASE_KEY': 'cle-factice'},
                       data_dir=tmp_path, use_dotenv=False)
    assert store.remote is not None and not isinstance(store.remote.client, UnavailableClient)
    assert store.status().writable is False


def test_check_passcode_nfc_bytes() -> None:
    import unicodedata
    secret = unicodedata.normalize('NFC', 'académie')
    typed = unicodedata.normalize('NFD', 'académie')
    assert typed != secret and check_passcode(typed, secret) is True
    assert check_passcode('academie', secret) is False
    assert check_passcode('', '') is False and check_passcode(None, secret) is False


# --- Command line --------------------------------------------------------------------------------------

@dataclass
class CliEnv:
    data_dir: Path


@pytest.fixture
def cli(isolated_paths: object, tmp_data_dir: Path, monkeypatch: pytest.MonkeyPatch) -> CliEnv:
    from academy.store import store as store_module
    monkeypatch.setattr(store_module, '_load_dotenv', lambda: None)       # never read a developer's .env
    return CliEnv(tmp_data_dir)


def test_cli_usage_and_unknown(cli: CliEnv, capsys: pytest.CaptureFixture[str]) -> None:
    from academy.__main__ import main
    assert main([]) == 2
    assert main(['inconnue']) == 2
    assert 'commande inconnue' in capsys.readouterr().err
    assert main(['--help']) == 0
    assert main(['export']) == 2 and main(['sync', 'x']) == 2


def test_cli_sync_without_replica(cli: CliEnv, capsys: pytest.CaptureFixture[str]) -> None:
    from academy.__main__ import main
    assert main(['sync']) == 0
    assert 'Aucune réplique' in capsys.readouterr().out


def test_cli_sync_with_replica(cli: CliEnv, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    from academy.__main__ import main
    from academy.store import store as store_module
    fake = FakeSupabase()
    monkeypatch.setattr(store_module, 'create_supabase_client', lambda url, key: fake)
    monkeypatch.setenv('SUPABASE_URL', 'https://exemple.supabase.co')
    monkeypatch.setenv('SUPABASE_KEY', 'cle')
    assert main(['sync']) == 0
    assert 'accessible' in capsys.readouterr().out
    fake.outage()
    assert main(['sync']) == 1
    assert 'injoignable' in capsys.readouterr().out


def test_cli_export_then_import(cli: CliEnv, tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                capsys: pytest.CaptureFixture[str]) -> None:
    import academy.__main__ as cli_module
    from academy.store import store as store_module
    store = open_store(use_dotenv=False)
    store.append([time_event(1), report_event()])
    target = tmp_path / 'export.json'
    assert cli_module.main(['export', str(target)]) == 0
    assert '2 événement(s) exporté(s)' in capsys.readouterr().out
    assert json.loads(target.read_text(encoding='utf-8'))['event_count'] == 2
    other_dir = tmp_path / 'autre'
    monkeypatch.setattr('academy.paths.DATA_DIR', other_dir)
    monkeypatch.setattr(cli_module, '_load_curriculum', lambda: object())
    monkeypatch.setattr(store_module, 'verify_submission', accept_all)
    assert cli_module.main(['import', str(target)]) == 0
    assert 'Événements ajoutés : 2' in capsys.readouterr().out
    assert len(open_store(use_dotenv=False).load()) == 2
    assert cli_module.main(['import', str(tmp_path / 'absent.json')]) == 1


def test_cli_import_without_content_loader(cli: CliEnv, tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                           capsys: pytest.CaptureFixture[str]) -> None:
    import sys
    from academy.__main__ import main
    target = tmp_path / 'export.json'
    target.write_bytes(open_store(use_dotenv=False).export_json())
    monkeypatch.setitem(sys.modules, 'academy.engine.content', None)
    assert main(['import', str(target)]) == 1
    assert 'Chargeur de contenu indisponible' in capsys.readouterr().err


def test_cli_lint_and_lab_absent(cli: CliEnv, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    import importlib.util
    import sys
    import academy.tools
    from academy.__main__ import main
    # The package keeps an attribute once another test has imported the linter: hide it too.
    monkeypatch.delattr(academy.tools, 'validate', raising=False)
    monkeypatch.setitem(sys.modules, 'academy.tools.validate', None)
    assert main(['lint']) == 1
    assert 'Linter indisponible' in capsys.readouterr().err
    monkeypatch.setattr(importlib.util, 'find_spec', lambda name, *a, **k: None)
    assert main(['lab', 'list']) == 1
    assert 'Coding Lab indisponible' in capsys.readouterr().err


def test_cli_lint_dispatches_to_validate_main(cli: CliEnv, monkeypatch: pytest.MonkeyPatch) -> None:
    import sys
    import types
    from academy.__main__ import main
    received: list[list[str]] = []
    module = types.ModuleType('academy.tools.validate')
    module.main = lambda argv: received.append(list(argv)) or 1           # type: ignore[attr-defined]
    monkeypatch.setitem(sys.modules, 'academy.tools.validate', module)
    import academy.tools
    monkeypatch.setattr(academy.tools, 'validate', module, raising=False)
    assert main(['lint', '--module', 'MATH-101']) == 1
    assert received == [['--module', 'MATH-101']]


def test_cli_doctor(cli: CliEnv, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    from academy.__main__ import main
    from academy.store import store as store_module
    code = main(['doctor'])
    out = capsys.readouterr().out
    assert code in (0, 1)
    for heading in ('Python', 'Dépendances', 'Contenu', 'Stockage', 'Durabilité', 'Bilan'):
        assert heading in out
    assert 'non configurée' in out and 'stockage non durable' in out
    fake = FakeSupabase()
    other = SupabaseReplica(fake)
    other.push([time_event(1)])
    monkeypatch.setattr(store_module, 'create_supabase_client', lambda url, key: fake)
    monkeypatch.setenv('SUPABASE_URL', 'https://exemple.supabase.co')
    monkeypatch.setenv('SUPABASE_KEY', 'cle-secrete-xyz')
    main(['doctor'])
    out = capsys.readouterr().out
    assert 'accessible' in out and '1 événement(s) distants' in out and 'cle-secrete-xyz' not in out
    assert 'lecture seule' in out
    fake.drop_table()
    assert main(['doctor']) == 1
    assert 'schema.sql' in capsys.readouterr().out


# --- The real supabase/postgrest client against an in-process PostgREST stand-in ---------------------

def _postgrest_client(fake: FakeSupabase) -> object:
    """A real supabase client whose HTTP layer is an httpx.MockTransport answering like PostgREST
    from the FakeSupabase tables (checks the exact call chain, the Prefer header and APIError codes)."""
    httpx = pytest.importorskip('httpx')
    supabase = pytest.importorskip('supabase')
    from supabase.lib.client_options import SyncClientOptions

    http_status = {'PGRST205': 404, '42501': 401}

    def handler(request: 'httpx.Request') -> 'httpx.Response':
        table = request.url.path.rsplit('/', 1)[-1]
        params = request.url.params
        try:
            if request.method == 'POST':
                assert params.get('on_conflict') == 'event_id'
                assert 'resolution=ignore-duplicates' in request.headers.get('prefer', '')
                rows = json.loads(request.content.decode('utf-8'))
                data = fake.table(table).upsert(rows, on_conflict='event_id', ignore_duplicates=True).execute().data
                return httpx.Response(201, json=data)
            assert request.method == 'GET'
            query = fake.table(table).select(params.get('select'))
            for name, value in params.multi_items():
                if name in ('select', 'order', 'offset', 'limit'):
                    continue
                operator, _, argument = value.partition('.')
                query = getattr(query, operator)(name, argument)
            if 'order' in params:
                query = query.order(params['order'].split('.')[0])
            offset = int(params.get('offset', '0'))
            query = query.range(offset, offset + int(params.get('limit', '1000')) - 1)
            return httpx.Response(200, json=query.execute().data)
        except (ConnectionError, TimeoutError) as exc:
            raise httpx.ConnectError(str(exc), request=request) from exc
        except Exception as exc:
            code = getattr(exc, 'code', None)
            if not isinstance(code, str):
                raise
            return httpx.Response(http_status.get(code, 400),
                                  json={'code': code, 'message': str(getattr(exc, 'message', exc)),
                                        'hint': None, 'details': None})

    http_client = httpx.Client(transport=httpx.MockTransport(handler))
    try:
        options = SyncClientOptions(httpx_client=http_client, postgrest_client_timeout=5)
    except TypeError:
        pytest.skip('this supabase version has no httpx_client option')
    return supabase.create_client('https://exemple.supabase.co', 'cle-factice', options=options)


def test_real_client_call_chain_and_error_codes() -> None:
    fake = FakeSupabase()
    replica = SupabaseReplica(_postgrest_client(fake))
    assert replica.probe() == 'ok'
    events = [time_event(n, index=n) for n in range(1, 1501)] + [report_event()]
    assert replica.push(events) == 1501
    assert replica.push(events[:10]) == 10 and fake.count(user_id='default') == 1501
    pulled, highest = replica.pull()
    assert len(pulled) == 1501 and highest == 1502
    assert {e.event_id: e for e in pulled}[events[-1].event_id] == events[-1]
    assert [e.event_id for e in replica.pull(after_seq=1500)[0]] == [uid(1500), events[-1].event_id]
    assert replica.fetch([uid(7)]) == [events[6]]
    fake.fail_next(api_error('42501', 'permission denied for table academy_events'))
    assert replica.probe() == 'acces_refuse'
    fake.fail_next(ConnectionError('refusé'))
    assert replica.probe() == 'injoignable'
    fake.drop_table()
    assert replica.probe() == 'table_absente'
    with pytest.raises(StoreError) as info:
        replica.push([time_event(9999)])
    assert info.value.status == 'table_absente'


# --- Adversarial review (each test below failed before the fix it documents) -------------------------

def test_check_passcode_never_raises_on_lone_surrogates() -> None:
    # A secret read from a mis-encoded environment (os.environ keeps undecodable bytes as lone
    # surrogates) or an odd typed value must give False, never UnicodeEncodeError (§7.5, C9).
    assert check_passcode('\ud800', 'secret') is False
    assert check_passcode('acad\udce9mie', 'académie') is False
    assert check_passcode('académie', 'acad\udce9mie') is False
    assert check_passcode('\udce9', '\udce9') is True


@pytest.mark.parametrize('temporary', [True, False])
def test_durable_false_while_the_replica_refuses_writes(tmp_path: Path, temporary: bool) -> None:
    # Replica configured, local disk not declared durable (Streamlit Cloud): after a full pull the
    # store is durable only while the replica accepts the writes. When pushes fail, new events live
    # on the local disk alone, which a restart erases: durable must be False until a sync succeeds
    # (C9: writable ephemeral storage must not look durable).
    fake = FakeSupabase()
    clock = Clock()
    store = ProgressStore(SqliteLog(tmp_path / 'cloud' / 'progress.db', temporary=temporary),
                          SupabaseReplica(fake), passcode_set=True, clock=clock)
    assert store.sync().status.durable is True
    fake.outage()
    result = store.append([time_event(1)])
    status = store.status()
    assert result.unsynced == 1 and status.remote == 'injoignable'
    assert status.complete is True                                  # the full pull of this process still counts
    assert status.durable is False
    assert store.sync(force=True).status.durable is False           # still down
    fake.restore()
    report = store.sync(force=True)
    assert report.status.durable is True and report.status.unsynced == 0
    # A store whose owner declared the local disk durable stays durable through an outage.
    declared = ProgressStore(SqliteLog(tmp_path / 'pc' / 'progress.db'), SupabaseReplica(FakeSupabase()),
                             passcode_set=True, local_durable=True, clock=clock)
    declared.remote.client.outage()                                 # type: ignore[union-attr]
    declared.append([time_event(2)])
    assert declared.status().durable is True


def test_corrupted_local_database_is_an_error_not_an_empty_log(tmp_path: Path,
                                                               monkeypatch: pytest.MonkeyPatch) -> None:
    # academy/data/progress.db exists but cannot be read (corrupted, or a lock held too long): the
    # directory is writable, so falling back to an empty temporary log would show empty progress and
    # split the history (§7: a failed read is never shown as empty progress). It must raise.
    temp_root = tmp_path / 'tmp'
    temp_root.mkdir()
    monkeypatch.setattr('tempfile.tempdir', str(temp_root))
    data_dir = tmp_path / 'data'
    data_dir.mkdir()
    (data_dir / 'progress.db').write_bytes(b'ceci n est pas une base SQLite ' * 200)
    with pytest.raises(StoreError) as info:
        open_local_log(data_dir)
    assert 'progress.db' in info.value.message
    with pytest.raises(StoreError):
        open_store(data_dir=data_dir, use_dotenv=False)
    assert not (temp_root / 'quant_academy').exists()               # no empty stand-in was created
    assert (data_dir / 'progress.db').read_bytes().startswith(b'ceci n est pas')   # left untouched


def test_a_read_only_directory_holding_the_log_is_an_error_not_an_empty_log(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # STORE-10: data/ holds the real progress.db but cannot be written (mode 555; root ignores modes,
    # so the check is patched): an empty temporary log would show empty progress. It must raise.
    from academy.store import backends
    temp_root = tmp_path / 'tmp'
    temp_root.mkdir()
    monkeypatch.setattr('tempfile.tempdir', str(temp_root))
    data_dir = tmp_path / 'data'
    SqliteLog(data_dir / 'progress.db').append([time_event(1)])
    monkeypatch.setattr(backends, '_unwritable_reason', lambda directory: 'permission refusée')
    with pytest.raises(StoreError) as info:
        open_local_log(data_dir)
    assert 'progress.db' in info.value.message and 'permission refusée' in info.value.message
    assert not (temp_root / 'quant_academy').exists()               # no empty stand-in was created
    # a read-only directory without any log still falls back to the temporary log
    log = open_local_log(tmp_path / 'vide')
    assert log.temporary and log.path == temp_root / 'quant_academy' / 'progress.db'


def test_an_invalid_local_row_does_not_block_the_push_of_the_others(tmp_path: Path) -> None:
    # One stored row that no longer validates (written by another version, edited by hand) made every
    # push raise, so nothing written afterwards ever reached the replica.
    fake = FakeSupabase()
    store = make_store(tmp_path, fake=fake)
    store.sync()
    fake.outage()
    store.append([time_event(1)])
    fake.restore()
    with sqlite3.connect(str(store.local.path)) as conn:
        conn.execute("INSERT INTO academy_events (event_id, user_id, ts, kind, payload) VALUES "
                     "('ligne-abimee', 'default', '2026-12-15T08:00:00.000000Z', 'time_logged', "
                     "'{\"activite\":\"inconnue\"}')")
    report = store.sync(force=True)
    assert report.status.remote == 'ok'
    assert fake.count(user_id='default') == 1                        # the valid event reached the replica
    store.append([time_event(2)])
    assert fake.count(user_id='default') == 2
    status = store.status()
    assert status.unsynced == 1 and 'ligne-abimee' in status.last_error


def test_full_pull_repushes_local_events_missing_from_the_replica(tmp_path: Path) -> None:
    # The replica lost rows that this device had confirmed (project recreated after a long pause,
    # table re-created from schema.sql, restore from an older backup). They were flagged synced and
    # never sent again, so the other devices (the Cloud app) never saw them. A full pull is a
    # confirmation of presence: what the replica no longer holds becomes unsynced and is pushed.
    fake = FakeSupabase()
    laptop = make_store(tmp_path, fake=fake, name='laptop')
    laptop.sync()
    laptop.append([time_event(n, index=n) for n in range(1, 6)] + [enrol_event('2026-12-15')])
    assert fake.count(user_id='default') == 6 and laptop.status().unsynced == 0
    fake.drop_table()
    fake.create_table()                                              # the replica is empty again
    report = laptop.sync(force=True, full=True)
    assert report.status.remote == 'ok' and report.status.unsynced == 0
    assert fake.count(user_id='default') == 6
    cloud = make_store(tmp_path, fake=fake, name='cloud')
    assert cloud.sync().status.complete and len(cloud.load()) == 6
    # An incremental sync does not re-flag anything (it sees only recent rows).
    pushed_before = fake.calls_of('upsert')
    laptop.sync(force=True)
    assert fake.calls_of('upsert') == pushed_before + 1              # the probe only


@pytest.mark.parametrize('depth', [60, 200_000])
def test_deeply_nested_import_file_is_a_store_error(tmp_path: Path, depth: int) -> None:
    # json.loads raises RecursionError on deep nesting (any depth on Python 3.11, very deep on 3.13);
    # import_json must refuse the file with StoreError or list the event in `rejected`, never raise
    # RecursionError into the UI.
    store = make_store(tmp_path)
    nested = '[' * depth + ']' * depth
    text = ('{"format":"quant-academy-progress","format_version":2,"event_count":1,'
            '"events_sha256":"0","events":[' + nested + ']}')
    with pytest.raises(StoreError):
        store.import_json(text.encode('utf-8'), curriculum=None, verify=accept_all)   # type: ignore[arg-type]
    with pytest.raises(StoreError):
        parse_export(text)
    assert store.load() == []


def test_cli_export_counts_the_exported_events(cli: CliEnv, tmp_path: Path,
                                               capsys: pytest.CaptureFixture[str]) -> None:
    # The message must report what the file holds (event_count), not the raw row count of the log,
    # which includes unreadable rows that the export leaves out.
    from academy.__main__ import main
    store = open_store(use_dotenv=False)
    store.append([time_event(1)])
    with sqlite3.connect(str(store.local.path)) as conn:
        conn.execute("INSERT INTO academy_events (event_id, ts, kind, payload) VALUES "
                     "('abimee', '2026-12-15T09:00:00.000000Z', 'time_logged', '{pas du json')")
    target = tmp_path / 'export.json'
    assert main(['export', str(target)]) == 0
    document = json.loads(target.read_text(encoding='utf-8'))
    assert document['event_count'] == 1
    out = capsys.readouterr().out
    assert '1 événement(s) exporté(s)' in out and 'illisible' in out


def test_import_reports_the_conflicts_found_by_its_push(tmp_path: Path) -> None:
    # An imported det. event that the replica already holds with another payload is replaced by the
    # remote row during the push that follows the import (§7.3). That conflict must be in the
    # ImportReport too ("every conflict appears in SyncReport.conflicts / ImportReport.conflicts").
    fake = FakeSupabase()
    other_device = make_store(tmp_path, fake=fake, name='autre')
    other_device.append([enrol_event('2026-12-15')])
    source = make_store(tmp_path, name='source')
    source.append([enrol_event('2026-12-20')])
    target = make_store(tmp_path, fake=fake, name='cible')           # not yet synced: the import goes first
    report = target.import_json(source.export_json(), curriculum=None, verify=accept_all)   # type: ignore[arg-type]
    assert report.added == 1
    assert [(c.kind, c.origin, c.kept) for c in report.conflicts] == [('enrollment_started', 'sync', 'remote')]
    assert target.load()[0].payload['date'] == '2026-12-15'          # the replica's row won


def test_fake_identity_has_gaps_like_postgresql() -> None:
    # Checked on PostgreSQL 16 with schema.sql: INSERT … ON CONFLICT (event_id) DO NOTHING consumes an
    # identity value for the skipped row. Nothing in the store may assume consecutive seq values.
    fake = FakeSupabase()
    replica = SupabaseReplica(fake)
    replica.push([time_event(1)])
    replica.push([time_event(1)])                                    # skipped, consumes seq 2
    replica.push([time_event(2)])
    assert [row['seq'] for row in fake.rows()] == [1, 3]
    assert replica.pull() == ([time_event(1), time_event(2)], 3)


def test_read_only_store_does_not_push_back_rows_missing_from_the_replica(tmp_path: Path) -> None:
    # A read-only deployment (replica without QA_PASSCODE) holds only what it pulled; when the owner
    # deletes rows in Supabase by hand (§7.5 administrator procedure), it must not write them back.
    fake = FakeSupabase()
    writer = make_store(tmp_path, fake=fake, name='w')
    writer.append([time_event(1), time_event(2)])
    reader = make_store(tmp_path, fake=fake, name='r', passcode=False)
    assert reader.sync().status.complete and len(reader.load()) == 2
    fake.drop_table()
    fake.create_table()
    report = reader.sync(force=True, full=True)
    assert report.status.remote == 'ok' and report.pushed == 0 and fake.count(user_id='default') == 0
    assert report.status.unsynced == 0
