from __future__ import annotations

# The progress store (SPEC §7.4): local-first, the SQLite log is always the source of every read;
# the Supabase replica is optional and never crashes the app (every remote call is guarded and its
# failure is recorded in StoreStatus). Union merge, no update or delete, no reset (§7.5).
#
# - append(): validate, insert locally (StoreError if that fails or the store is read-only), then
#   try to push every unsynced event (guarded, respects the breaker).
# - sync(): probe, pull (full at the first sync of the process or when full=True, else incremental
#   from last_seq - SYNC_OVERLAP_ROWS), insert locally (remote wins a conflict), push unsynced, read
#   back the pushed det. rows whose payload can differ (remote kept an older row -> remote wins).
#   At most every SYNC_INTERVAL_S unless forced or full; after a remote failure no remote call is
#   made for REMOTE_BREAKER_S unless forced.
# - export_json()/import_json(): the export format of §7.4; import is a union (local wins a
#   conflict), with the two integrity rules (attempt_started present; re-grading when the content
#   hash is unchanged, through an injectable `verify` callable whose default lazily imports
#   engine.content and engine.grading).
# - open_store(): settings from `secrets`, then os.environ (after loading <ROOT>/.env); no network.
#
# Review fixes (deviations from the letter of §7.4, each with a test in test_store_contract.py):
# `durable` through the replica also needs the replica to accept writes right now (remote == 'ok');
# a full pull flags local events that the replica no longer holds as unsynced (pushed again); an
# unsynced row that no longer validates is skipped by the push instead of blocking it.
#
# Standard library only at import time (supabase, dotenv, content and grading are imported lazily).

import hashlib
import hmac
import json
import math
import os
import threading
import time
import unicodedata
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, fields, is_dataclass
from datetime import date, datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Literal

from academy import paths
from academy.engine import rules
from academy.engine.model import Curriculum, normalize_raw
from academy.store.backends import (
    Conflict,
    SqliteLog,
    StoreError,
    SupabaseReplica,
    UnavailableClient,
    conflict_detail,
    describe_error,
    open_local_log,
)
from academy.store.events import (
    DEFAULT_USER,
    Event,
    EventError,
    event_from_dict,
    event_to_dict,
    payload_sha,
    utc_ts,
    validate_event,
)

EXPORT_FORMAT = 'quant-academy-progress'
EXPORT_FORMAT_VERSION = 2
READ_ONLY_MESSAGE = 'lecture seule : définis QA_PASSCODE dans les secrets'
NOT_CONTACTED_MESSAGE = 'stockage distant pas encore contacté dans ce processus'
# QA_TZ is the student's time zone (engine/localtime.py): read here with the other settings, applied
# by the entry points; open_store ignores it.
SETTING_NAMES: tuple[str, ...] = ('SUPABASE_URL', 'SUPABASE_KEY', 'QA_PASSCODE', 'QA_LOCAL_DURABLE', 'QA_TZ')
LAST_SEQ_KEY = 'last_seq'
# HTTP timeout of the Supabase client (the library default is 120 s). Not a pedagogical rule;
# candidate for engine/rules.py.
REMOTE_TIMEOUT_S = 10.0
# Det. kinds whose payload can differ between two devices (§7.3): their pushed rows are read back.
# section_read has an empty payload and tutor_report an id derived from its payload.
CONFLICT_PRONE_KINDS = frozenset({'enrollment_started', 'attempt_submitted'})
# Part types left out of the import re-grading: 'ouverte' is not auto-graded and 'code' depends on
# the lab_run events known at grading time (the reducer re-evaluates it from every lab_run, §8).
NOT_REGRADED_TYPES = frozenset({'code', 'ouverte'})

RemoteState = Literal['non_configure', 'ok', 'table_absente', 'acces_refuse', 'injoignable']


@dataclass(frozen=True)
class StoreStatus:
    remote: RemoteState
    pulled: bool                 # a full pull succeeded in this process
    complete: bool               # remote == 'non_configure' or (pulled and no remote row rejected)
    durable: bool                # (remote configured, pulled and remote == 'ok') or (QA_LOCAL_DURABLE == '1' and not temporary)
    writable: bool               # False when a replica is configured and QA_PASSCODE is not set
    temporary: bool
    unsynced: int
    conflicts: int               # rows in academy_conflicts
    local_path: str
    last_error: str


@dataclass(frozen=True)
class AppendResult:
    inserted: int
    duplicates: int
    conflicts: tuple[Conflict, ...]
    unsynced: int


@dataclass(frozen=True)
class SyncReport:
    pulled: int
    pushed: int
    conflicts: tuple[Conflict, ...]
    status: StoreStatus


@dataclass(frozen=True)
class ImportReport:
    added: int
    already_present: int
    conflicts: tuple[Conflict, ...]
    rejected: tuple[str, ...]


VerifySubmission = Callable[[Curriculum, Event], 'str | None']


# --- Small helpers -----------------------------------------------------------------------------------

def _canonical(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)


def events_sha256(events: Sequence[Mapping[str, object]]) -> str:
    """sha256 hex of the canonical JSON of the `events` list of an export (§7.4)."""
    return hashlib.sha256(_canonical(list(events)).encode('utf-8')).hexdigest()


def _jsonable(value: object) -> object:
    """Plain JSON form of a snapshot (dataclasses, mappings, tuples, sets, dates, enums)."""
    if value is None or isinstance(value, (str, bool, int)):
        return value
    if isinstance(value, float):
        return value if math.isfinite(value) else None
    if isinstance(value, Enum):
        return _jsonable(value.value)
    if isinstance(value, (datetime, date)):
        if isinstance(value, datetime) and value.tzinfo is not None:
            return utc_ts(value)
        return value.isoformat()
    if isinstance(value, Path):
        return str(value)
    if is_dataclass(value) and not isinstance(value, type):
        return {f.name: _jsonable(getattr(value, f.name)) for f in fields(value)}
    if isinstance(value, Mapping):
        return {str(key): _jsonable(element) for key, element in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(element) for element in value]
    if isinstance(value, (set, frozenset)):
        return sorted((_jsonable(element) for element in value), key=repr)
    return str(value)


def _chunks(items: Sequence[Event], size: int) -> list[Sequence[Event]]:
    return [items[start:start + size] for start in range(0, len(items), size)]


def _setting_text(value: object) -> str:
    if value is True:
        return '1'
    if value is False:
        return '0'
    return str(value).strip()


def check_passcode(typed: object, secret: object) -> bool:
    """Compare a typed passcode with the secret as NFC-normalised UTF-8 bytes with
    hmac.compare_digest (§7.5: comparing str raises TypeError on a non-ASCII passcode).

    Never raises: lone surrogates (undecodable bytes of a mis-encoded environment variable) are
    encoded with 'surrogatepass', so they compare as bytes instead of raising UnicodeEncodeError."""
    if not isinstance(typed, str) or not isinstance(secret, str) or not secret:
        return False
    return hmac.compare_digest(unicodedata.normalize('NFC', typed).encode('utf-8', 'surrogatepass'),
                               unicodedata.normalize('NFC', secret).encode('utf-8', 'surrogatepass'))


# --- Integrity check of imported submissions (§7.4) ------------------------------------------------

def _share(awarded: object, points: object) -> float:
    awarded_f = float(awarded)          # type: ignore[arg-type]
    points_f = float(points)            # type: ignore[arg-type]
    if points_f == 0:
        return 0.0 if awarded_f == 0 else math.inf
    return awarded_f / points_f


def verify_submission(curriculum: Curriculum, event: Event,
                      paper: Sequence[Mapping[str, object]] | None = None) -> str | None:
    """Default integrity check of an imported attempt_submitted (§7.4): None when accepted, else the
    French rejection reason.

    When the payload's content_hash equals content.content_hash(curriculum, assessment_id), the rows
    are checked against the CONTENT, never against their own fields (review ASM-3): one row per part
    of each item, no duplicate; type, auto, niveau and competences as the content part has them;
    with `paper` (the attempt_started paper, which import_json passes), exactly the items of the
    paper and the points of each row as submit_attempt computes them from the paper's points (the
    hash being unchanged, every item of the paper exists). Every part whose
    content type is not 'code' or 'ouverte' is re-graded from its raw answer with the graders of
    engine/grading.py (grading.grade on the item, which builds the equivalence seed); a difference of
    status, or of awarded as a share of the part's points (a cumulative paper scales the points),
    rejects the event with "copie modifiée : <attempt id>". An assessment that no longer exists or
    whose hash changed is accepted as is (the reducer marks it). Lazy imports; any other failure
    propagates (import_json then rejects with "vérification impossible")."""
    from academy.engine import assessment as assessment_module
    from academy.engine import content as content_module
    from academy.engine import grading

    payload = event.payload
    attempt_id = event.ref_id
    assessment_id = str(payload.get('assessment_id', ''))
    gone: tuple[type[Exception], ...] = (KeyError, FileNotFoundError)
    content_error = getattr(content_module, 'ContentError', None)
    if isinstance(content_error, type) and issubclass(content_error, Exception):
        gone = gone + (content_error,)
    try:
        current = content_module.content_hash(curriculum, assessment_id)
    except gone:
        return None
    if current != payload.get('content_hash'):
        return None
    modified = f'copie modifiée : {attempt_id}'
    rows_by_item: dict[str, dict[str, Mapping[str, object]]] = {}
    for row in payload.get('parts', ()):       # type: ignore[union-attr]
        if not isinstance(row, Mapping):
            return modified
        parts = rows_by_item.setdefault(str(row.get('item_id')), {})
        part_id = str(row.get('part', ''))
        if part_id in parts:
            return modified                   # a duplicated row would count twice
        parts[part_id] = row
    paper_points: dict[str, float] | None = None
    if paper is not None:
        paper_points = {str(entry.get('item_id')): float(entry.get('points', 0))   # type: ignore[arg-type]
                        for entry in paper if isinstance(entry, Mapping)}
        if set(rows_by_item) != set(paper_points):
            return modified                   # an item that was not on the paper, or one left out
    for item_id, rows in rows_by_item.items():
        try:
            item = curriculum.item(item_id)
        except KeyError:
            return modified
        if set(rows) != {part.id for part in item.parts}:
            return modified
        answers: dict[str, object] = {}
        for part in item.parts:
            row = rows[part.id]
            if (row.get('type') != part.type or row.get('auto') is not (part.type != 'ouverte')
                    or row.get('niveau') != min(4, max(1, int(part.niveau)))
                    or list(row.get('competences') or ()) != list(part.competences or item.competences)):   # type: ignore[call-overload]
                return modified
            if paper_points is not None:
                expected = assessment_module._row_points(part, item, paper_points[item_id])
                if abs(float(row.get('points', 0)) - expected) > 1e-6:   # type: ignore[arg-type]
                    return modified
            if part.type not in NOT_REGRADED_TYPES:
                answers[part.id] = normalize_raw(row.get('raw'))
        if not answers:
            continue
        result = grading.grade(item, answers)   # type: ignore[arg-type]
        by_part = {part.part_id: part for part in result.parts}
        for part_id in answers:
            row = rows[part_id]
            got = by_part.get(part_id)
            if got is None or got.status != row.get('status'):
                return modified
            if abs(_share(row.get('awarded', 0), row.get('points', 0)) - _share(got.awarded, got.points)) > 1e-6:
                return modified
    return None


# --- The store ---------------------------------------------------------------------------------------

class ProgressStore:
    """Local-first progress store: a SqliteLog plus an optional SupabaseReplica."""

    def __init__(self, local: SqliteLog, remote: SupabaseReplica | None = None, user_id: str = 'default', *,
                 passcode_set: bool = False, local_durable: bool = False,
                 clock: Callable[[], float] = time.monotonic) -> None:
        """Local-first store: every read comes from the local log.

        `clock` (monotonic seconds) drives the sync interval and the breaker; tests inject it."""
        self.local = local
        self.remote = remote
        self.user_id = user_id or DEFAULT_USER
        self.passcode_set = bool(passcode_set)
        self.local_durable = bool(local_durable)
        self._clock = clock
        self._lock = threading.RLock()
        self._pulled = False
        self._remote_status: RemoteState = 'non_configure' if remote is None else 'injoignable'
        self._last_error = '' if remote is None else NOT_CONTACTED_MESSAGE
        self._last_sync: float | None = None
        self._breaker_until: float | None = None
        self._unpushable: tuple[str, ...] = ()    # unsynced local rows that no longer validate
        self._remote_rejected: tuple[str, ...] = ()  # remote rows of the user that fail validation (STORE-05)

    def __repr__(self) -> str:
        return f'ProgressStore(local={self.local!r}, remote={self.remote!r}, user_id={self.user_id!r})'

    # flags ------------------------------------------------------------------------------------------

    @property
    def writable(self) -> bool:
        """False when a replica is configured and QA_PASSCODE is not set (§7.5)."""
        return self.remote is None or self.passcode_set

    @property
    def breaker_open(self) -> bool:
        """True while remote calls are suspended after a failure (forced syncs still run)."""
        return self._breaker_until is not None and self._clock() < self._breaker_until

    def _record_failure(self, exc: Exception) -> None:
        if isinstance(exc, StoreError) and exc.status is None:
            self._last_error = exc.message           # local failure: the replica is not to blame
            return
        status = exc.status if isinstance(exc, StoreError) and exc.status else 'injoignable'
        self._remote_status = status                 # type: ignore[assignment]
        self._last_error = describe_error(exc)
        self._breaker_until = self._clock() + rules.REMOTE_BREAKER_S

    def _unsynced(self) -> int:
        return 0 if self.remote is None else self.local.unsynced_count(self.user_id)

    # writes -----------------------------------------------------------------------------------------

    def append(self, events: Sequence[Event]) -> AppendResult:
        """Validate, insert locally (StoreError if that fails or the store is read-only), then try to push."""
        with self._lock:
            if not self.writable:
                raise StoreError(READ_ONLY_MESSAGE)
            events = tuple(events)
            for event in events:
                if not isinstance(event, Event):
                    raise StoreError(f'événement refusé : Event attendu, reçu {type(event).__name__}')
                try:
                    validate_event(event)
                except EventError as exc:
                    raise StoreError(f'événement refusé ({event.event_id}) : {exc.message}') from exc
                if event.user_id != self.user_id:
                    raise StoreError(f'événement refusé ({event.event_id}) : utilisateur {event.user_id!r} '
                                     f'(attendu {self.user_id!r})')
            inserted, _conflicting = self.local.append(events)
            # A known id with another payload (a second submission of the same attempt, a second
            # enrolment) is a duplicate: the first stored row wins, as in the reducer (§6.8).
            duplicates = len(events) - inserted
            conflicts = self._try_push()
            return AppendResult(inserted=inserted, duplicates=duplicates, conflicts=conflicts,
                                unsynced=self._unsynced())

    def _try_push(self) -> tuple[Conflict, ...]:
        """Push unsynced events unless no replica, breaker open; never raises."""
        if self.remote is None or self.breaker_open:
            return ()
        try:
            pushed, conflicts = self._push_pending()
        except Exception as exc:
            self._record_failure(exc)
            return ()
        if pushed and self._remote_status != 'ok':
            # A confirmed push proves the replica reachable (completeness still needs a full pull).
            self._remote_status = 'ok'
            self._last_error = ''
        return tuple(conflicts)

    def _push_pending(self) -> tuple[int, list[Conflict]]:
        """Push every unsynced event, mark it synced, read back the conflict-prone det. rows.

        A stored row that no longer validates (another version, a manual edit) is left unsynced and
        reported in the status; it never blocks the push of the other events."""
        assert self.remote is not None
        pending: list[Event] = []
        unpushable: list[str] = []
        for event in self.local.unsynced(self.user_id):
            try:
                validate_event(event)
            except EventError:
                unpushable.append(event.event_id)
                continue
            pending.append(event)
        self._unpushable = tuple(unpushable)
        if not pending:
            return 0, []
        try:
            pushed = self.remote.push(pending)
        except StoreError as exc:
            if exc.partial:
                self.local.mark_synced([event.event_id for event in pending[:exc.partial]])
            raise
        self.local.mark_synced([event.event_id for event in pending])
        conflicts: list[Conflict] = []
        check = [event for event in pending if event.kind in CONFLICT_PRONE_KINDS]
        if check:
            remote_rows = {event.event_id: event for event in self.remote.fetch([e.event_id for e in check])}
            for local_event in check:
                remote_event = remote_rows.get(local_event.event_id)
                if remote_event is None or payload_sha(remote_event.payload) == payload_sha(local_event.payload):
                    continue
                self.local.replace(remote_event, origin='sync')
                conflicts.append(Conflict(
                    event_id=local_event.event_id, kind=local_event.kind, origin='sync', kept='remote',
                    detail=conflict_detail(local_event.kind, local_event.ref_id, 'remote', 'sync', local_event.ts)))
        return pushed, conflicts

    def _pull(self, *, full: bool) -> tuple[int, list[Conflict]]:
        assert self.remote is not None
        stored = self.local.get_meta(LAST_SEQ_KEY)
        last_seq = int(stored) if stored is not None and stored.strip().lstrip('-').isdigit() else None
        after = None if full or last_seq is None else max(0, last_seq - rules.SYNC_OVERLAP_ROWS)
        events, highest = self.remote.pull(self.user_id, after_seq=after)
        rejected = tuple(self.remote.rejected)
        inserted, conflicting = self.local.append(events, synced=True)
        conflicts: list[Conflict] = []
        if conflicting:
            local_rows = self.local.get([event.event_id for event in conflicting])
            for remote_event in conflicting:
                local_event = local_rows.get(remote_event.event_id)
                self.local.replace(remote_event, origin='sync')
                other_ts = local_event.ts if local_event is not None else '?'
                conflicts.append(Conflict(
                    event_id=remote_event.event_id, kind=remote_event.kind, origin='sync', kept='remote',
                    detail=conflict_detail(remote_event.kind, remote_event.ref_id, 'remote', 'sync', other_ts)))
        if after is None and self.writable:
            # A full pull confirms presence: a local event that the replica no longer holds (project
            # re-created, table emptied, older backup restored) is flagged unsynced and pushed again,
            # so every device converges to the union (§7: union merge, nothing deleted). A read-only
            # store writes nothing back.
            present = {event.event_id for event in events} | set(rejected)
            missing = self.local.event_ids(self.user_id) - present
            if missing:
                self.local.mark_unsynced(sorted(missing))
        new_last = highest if after is None else max(last_seq or 0, highest)
        self.local.set_meta(LAST_SEQ_KEY, str(new_last))
        if after is None:
            self._pulled = True
            self._remote_rejected = rejected          # a full pull says which rows are unreadable
        else:
            self._remote_rejected = tuple(dict.fromkeys(self._remote_rejected + rejected))
        if rejected:
            self._last_error = (f'{len(rejected)} ligne(s) distante(s) illisible(s) ignorée(s) '
                                f'(ex. {rejected[0]})')
        return inserted + len(conflicting), conflicts

    def sync(self, *, force: bool = False, full: bool = False) -> SyncReport:
        """Probe, pull (full at the first sync of the process or when full=True, else incremental),
        insert locally, push unsynced; respects the 10-minute breaker unless force.

        Never raises: failures are recorded in the status (remote, last_error). Without force, a
        sync less than SYNC_INTERVAL_S after the previous one is skipped once a full pull succeeded
        (unless full=True)."""
        with self._lock:
            if self.remote is None:
                return SyncReport(pulled=0, pushed=0, conflicts=(), status=self.status())
            now = self._clock()
            if not force:
                if self.breaker_open:
                    return SyncReport(pulled=0, pushed=0, conflicts=(), status=self.status())
                if (self._pulled and not full and self._last_sync is not None
                        and now - self._last_sync < rules.SYNC_INTERVAL_S):
                    return SyncReport(pulled=0, pushed=0, conflicts=(), status=self.status())
            self._last_sync = now
            pulled = pushed = 0
            conflicts: list[Conflict] = []
            try:
                probe = self.remote.probe()
            except Exception as exc:                    # probe() never raises; belt and braces
                self._record_failure(exc)
                return SyncReport(pulled=0, pushed=0, conflicts=(), status=self.status())
            if probe != 'ok':
                self._remote_status = probe
                self._last_error = self.remote.last_error or probe
                self._breaker_until = self._clock() + rules.REMOTE_BREAKER_S
                return SyncReport(pulled=0, pushed=0, conflicts=(), status=self.status())
            self._remote_status = 'ok'
            self._last_error = ''
            self._breaker_until = None
            try:
                pulled, pull_conflicts = self._pull(full=full or not self._pulled)
                conflicts.extend(pull_conflicts)
                pushed, push_conflicts = self._push_pending()
                conflicts.extend(push_conflicts)
            except Exception as exc:
                self._record_failure(exc)
            return SyncReport(pulled=pulled, pushed=pushed, conflicts=tuple(conflicts), status=self.status())

    # reads ------------------------------------------------------------------------------------------

    def load(self) -> list[Event]:
        """All local events ordered by (ts, event_id)."""
        return self.local.load(self.user_id)

    def version(self) -> int:
        """Local event count plus conflict count; part of the cache key of the derived state (§9.3)."""
        return self.local.count(self.user_id) + self.local.conflict_count()

    def conflicts(self) -> list[Conflict]:
        """Every recorded conflict (Sauvegarde screen)."""
        return self.local.conflicts()

    def status(self) -> StoreStatus:
        """Current status without any network call."""
        configured = self.remote is not None
        try:
            unsynced = self._unsynced()
            conflicts = self.local.conflict_count()
            local_error = ''
        except StoreError as exc:
            unsynced, conflicts, local_error = 0, 0, exc.message
        messages = [local_error, self._last_error]
        unreadable = tuple(getattr(self.local, 'unreadable', ()) or ())
        if unreadable:
            messages.append(f'{len(unreadable)} ligne(s) locale(s) illisible(s) ignorée(s) (ex. {unreadable[0]})')
        if self._unpushable:
            messages.append(f'{len(self._unpushable)} événement(s) local(aux) invalide(s) non envoyé(s) '
                            f'(ex. {self._unpushable[0]})')
        if self._remote_rejected:
            messages.append(f'{len(self._remote_rejected)} ligne(s) distante(s) illisible(s) ignorée(s) '
                            f'(ex. {self._remote_rejected[0]}) : progression incomplète, évaluations fermées')
        # The replica makes the store durable only while it accepts the writes: after a failed push
        # or probe, new events live on the local disk alone (ephemeral on Streamlit Cloud), C9.
        replica_durable = configured and self._pulled and self._remote_status == 'ok'
        return StoreStatus(
            remote='non_configure' if not configured else self._remote_status,
            pulled=self._pulled,
            # Rows of the user that the replica holds but this version cannot read (newer schema,
            # hand edit) leave the history knowingly partial: not complete (DECISIONS 4, STORE-05).
            complete=(not configured) or (self._pulled and not self._remote_rejected),
            durable=replica_durable or (self.local_durable and not self.local.temporary),
            writable=self.writable,
            temporary=self.local.temporary,
            unsynced=unsynced,
            conflicts=conflicts,
            local_path=str(self.local.path),
            last_error=' ; '.join(message for message in messages if message),
        )

    # export / import --------------------------------------------------------------------------------

    def export_json(self, snapshot: Mapping[str, object] | None = None, *, now: datetime | None = None) -> bytes:
        """Serialise all events in the export format below."""
        events = [event_to_dict(event, include_user=False) for event in self.load()]
        moment = now if now is not None else datetime.now(timezone.utc)
        document = {
            'format': EXPORT_FORMAT,
            'format_version': EXPORT_FORMAT_VERSION,
            'exported_at': utc_ts(moment),
            'user_id': self.user_id,
            'event_count': len(events),
            'events_sha256': events_sha256(events),
            'events': events,
            'snapshot': _jsonable(snapshot) if snapshot is not None else {},
        }
        return json.dumps(document, ensure_ascii=False, separators=(',', ':'), allow_nan=False).encode('utf-8')

    def import_json(self, data: bytes, curriculum: Curriculum, *,
                    verify: VerifySubmission | None = None) -> ImportReport:
        """Validate and append events from an export (union, never deletes), with the integrity checks below.

        File-level problems (not JSON, wrong format or version, events_sha256 or event_count
        mismatch) raise StoreError and import nothing; so does a read-only store. Event-level
        problems are listed in `rejected`. `verify` replaces the default re-grading check
        (verify_submission)."""
        with self._lock:
            if not self.writable:
                raise StoreError(READ_ONLY_MESSAGE)
            raw_events = parse_export(data)
            rejected: list[str] = []
            valid: list[Event] = []
            for position, item in enumerate(raw_events, start=1):
                ident = item.get('event_id') if isinstance(item, Mapping) else None
                try:
                    if not isinstance(item, Mapping):
                        raise EventError('objet attendu')
                    fields_ = {key: value for key, value in item.items() if key != 'user_id'}
                    valid.append(event_from_dict(fields_, user_id=self.user_id, validate=True))
                except EventError as exc:
                    rejected.append(f'événement n° {position} ({ident}) : {exc.message}')
                except Exception as exc:    # anything else an odd event raises: rejected, not fatal
                    rejected.append(f'événement n° {position} ({ident}) : {describe_error(exc)}')
            started = {event.event_id for event in valid if event.kind == 'attempt_started'}
            stored_started = self.local.event_ids(self.user_id, kind='attempt_started')
            submissions = [event for event in valid if event.kind == 'attempt_submitted']
            stored_submissions = self.local.get([event.event_id for event in submissions]) if submissions else {}
            papers: dict[str, object] = {event.event_id: event.payload.get('paper') for event in valid
                                         if event.kind == 'attempt_started'}
            stored_ids = [event.ref_id for event in submissions if event.ref_id in stored_started]
            if stored_ids:                    # the stored start wins over the file's (local wins on import)
                papers.update({ident: event.payload.get('paper')
                               for ident, event in self.local.get(stored_ids).items()})

            def check(curriculum_: Curriculum, event_: Event) -> str | None:
                if verify is not None:
                    return verify(curriculum_, event_)
                paper = papers.get(str(event_.ref_id))
                return verify_submission(curriculum_, event_,
                                         paper=paper if isinstance(paper, (list, tuple)) else None)

            accepted: list[Event] = []
            refused_attempts: set[str] = set()
            for event in valid:
                if event.kind == 'attempt_submitted':
                    attempt_id = event.ref_id
                    if attempt_id not in started and attempt_id not in stored_started:
                        rejected.append(f'copie sans début d’épreuve enregistré : {attempt_id}')
                        continue
                    stored = stored_submissions.get(event.event_id)
                    already_same = stored is not None and payload_sha(stored.payload) == payload_sha(event.payload)
                    if not already_same:
                        try:
                            reason = check(curriculum, event)
                        except Exception as exc:
                            rejected.append(f'vérification impossible : {attempt_id} ({describe_error(exc)})')
                            refused_attempts.add(str(attempt_id))
                            continue
                        if reason:
                            rejected.append(str(reason))
                            refused_attempts.add(str(attempt_id))
                            continue
                accepted.append(event)
            if refused_attempts:
                # A refused copy takes its whole attempt with it (start, drafts, gradings, tags): its
                # start alone would leave an open attempt whose only exit records a failure (§7.4).
                held: dict[str, int] = {}
                kept_events: list[Event] = []
                for event in accepted:
                    owner = _attempt_of(event)
                    if owner in refused_attempts:
                        held[owner] = held.get(owner, 0) + 1
                        continue
                    kept_events.append(event)
                accepted = kept_events
                for attempt_id, count in sorted(held.items()):
                    rejected.append(f'épreuve {attempt_id} non importée ({count} événement(s)) : sa copie est refusée')
            added = already_present = 0
            conflicts: list[Conflict] = []
            for chunk in _chunks(accepted, rules.IMPORT_CHUNK_ROWS):
                inserted, conflicting = self.local.append(chunk)
                added += inserted
                already_present += len(chunk) - inserted - len(conflicting)
                if not conflicting:
                    continue
                kept_rows = self.local.get([event.event_id for event in conflicting])
                for other in conflicting:
                    kept = kept_rows.get(other.event_id)
                    if kept is None:
                        continue
                    self.local.record_conflict(kept, other, origin='import', kept_side='local')
                    conflicts.append(Conflict(
                        event_id=other.event_id, kind=other.kind, origin='import', kept='local',
                        detail=conflict_detail(other.kind, other.ref_id, 'local', 'import', other.ts)))
            if added:
                # The push may find that the replica holds another version of an imported det. event
                # (remote wins, §7.3): that conflict belongs to this report as well.
                conflicts.extend(self._try_push())
            return ImportReport(added=added, already_present=already_present, conflicts=tuple(conflicts),
                                rejected=tuple(rejected))


def _attempt_of(event: Event) -> str | None:
    """The attempt an event belongs to: its own id (attempt_started), its ref_id (answer_saved,
    attempt_submitted, rubric_graded, error_tagged on an attempt) or payload.attempt_id (item_disputed)."""
    if event.kind == 'attempt_started':
        return event.event_id
    if event.kind in ('answer_saved', 'attempt_submitted', 'rubric_graded', 'error_tagged'):
        return event.ref_id
    if event.kind == 'item_disputed':
        attempt_id = event.payload.get('attempt_id')
        return attempt_id if isinstance(attempt_id, str) else None
    return None


def parse_export(data: bytes | str) -> list[object]:
    """Check an export file (format, version, event count, events_sha256) and return its raw
    `events` list; raise StoreError with a French message."""
    if isinstance(data, str):
        text = data
    else:
        try:
            text = bytes(data).decode('utf-8-sig')
        except UnicodeDecodeError:
            raise StoreError('fichier illisible : encodage UTF-8 attendu') from None
    try:
        document = json.loads(text)
    except (ValueError, RecursionError):
        raise StoreError('fichier illisible : JSON invalide ou trop imbriqué') from None
    if not isinstance(document, Mapping) or document.get('format') != EXPORT_FORMAT:
        raise StoreError("ce fichier n'est pas un export de progression Quant Academy "
                         f"(format attendu : {EXPORT_FORMAT})")
    version = document.get('format_version')
    if isinstance(version, bool) or version != EXPORT_FORMAT_VERSION:
        raise StoreError(f'version de format non prise en charge : {version!r} (attendue : {EXPORT_FORMAT_VERSION})')
    events = document.get('events')
    if not isinstance(events, list):
        raise StoreError('fichier incomplet : liste « events » absente')
    count = document.get('event_count')
    if count is not None and (isinstance(count, bool) or count != len(events)):
        raise StoreError(f'fichier incomplet : {len(events)} événements pour event_count = {count!r}')
    try:
        computed = events_sha256(events)
    except (TypeError, ValueError, RecursionError):
        raise StoreError('fichier illisible : valeurs non canoniques dans « events »') from None
    if document.get('events_sha256') != computed:
        raise StoreError('fichier modifié ou incomplet : la somme de contrôle des événements ne correspond pas')
    return events


# --- Construction --------------------------------------------------------------------------------

def _load_dotenv() -> None:
    try:
        from dotenv import load_dotenv
    except Exception:
        return
    try:
        load_dotenv(Path(paths.ROOT) / '.env', override=False, encoding='utf-8')
    except Exception:
        return


def read_settings(secrets: Mapping[str, object] | None = None, *, use_dotenv: bool = True) -> dict[str, str]:
    """SUPABASE_URL, SUPABASE_KEY, QA_PASSCODE, QA_LOCAL_DURABLE, QA_TZ from `secrets`, else os.environ
    (after loading <ROOT>/.env when use_dotenv); values stripped; empty values left out."""
    if use_dotenv:
        _load_dotenv()
    values: dict[str, str] = {}
    for name in SETTING_NAMES:
        value: object = None
        if secrets is not None:
            try:
                value = secrets.get(name)
            except Exception:
                value = None
        text = _setting_text(value) if value is not None else ''
        if not text:
            text = _setting_text(os.environ.get(name, ''))
        if text:
            values[name] = text
    return values


def create_supabase_client(url: str, key: str) -> object:
    """A supabase client with a REMOTE_TIMEOUT_S HTTP timeout (lazy import; no network call)."""
    from supabase import create_client

    options_class: object = None
    try:
        from supabase.lib.client_options import SyncClientOptions as options_class
    except Exception:
        try:
            from supabase.lib.client_options import ClientOptions as options_class
        except Exception:
            options_class = None
    if options_class is not None:
        try:
            options = options_class(postgrest_client_timeout=REMOTE_TIMEOUT_S)   # type: ignore[operator]
        except Exception:
            options = None
        if options is not None:
            return create_client(url, key, options=options)
    return create_client(url, key)


def open_store(secrets: Mapping[str, str] | None = None, *, data_dir: Path | None = None,
               use_dotenv: bool = True,
               client_factory: Callable[[str, str], object] | None = None) -> ProgressStore:
    """Build the store: resolve the local path, create a Supabase client when SUPABASE_URL and
    SUPABASE_KEY are present in `secrets` or os.environ (after dotenv.load_dotenv()), read
    QA_PASSCODE and QA_LOCAL_DURABLE; no network call.

    `data_dir` replaces paths.DATA_DIR, `client_factory(url, key)` replaces create_supabase_client
    (tests). A client that cannot be created leaves a replica that reports 'injoignable' (the
    store stays read-only without passcode and incomplete). StoreError only when no local log at
    all can be opened."""
    settings = read_settings(secrets, use_dotenv=use_dotenv)
    local = open_local_log(data_dir)
    remote: SupabaseReplica | None = None
    client_error = ''
    url, key = settings.get('SUPABASE_URL', ''), settings.get('SUPABASE_KEY', '')
    if url and key:
        factory = client_factory if client_factory is not None else create_supabase_client
        try:
            client = factory(url, key)
        except Exception as exc:
            client = UnavailableClient(exc)
            client_error = f'client Supabase non créé : {describe_error(exc)}'
        remote = SupabaseReplica(client)
    store = ProgressStore(local, remote, DEFAULT_USER,
                          passcode_set=bool(settings.get('QA_PASSCODE')),
                          local_durable=settings.get('QA_LOCAL_DURABLE') == '1')
    if client_error:
        store._last_error = client_error
    return store


__all__ = [
    'AppendResult', 'CONFLICT_PRONE_KINDS', 'EXPORT_FORMAT', 'EXPORT_FORMAT_VERSION', 'ImportReport',
    'NOT_REGRADED_TYPES', 'ProgressStore', 'READ_ONLY_MESSAGE', 'REMOTE_TIMEOUT_S', 'SETTING_NAMES',
    'StoreError', 'StoreStatus', 'SyncReport', 'VerifySubmission', 'check_passcode',
    'create_supabase_client', 'events_sha256', 'open_store', 'parse_export', 'read_settings',
    'verify_submission',
]
