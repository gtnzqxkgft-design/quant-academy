from __future__ import annotations

# Events of the progress store (SPEC §7.1): the Event record, the kinds and their payload schemas,
# builders, validation, canonical JSON, deterministic ids and lab receipts. Pure: no I/O, no clock
# (every builder receives `now`), no UI import.
#
# Id rules (Appendix D, C1): every event id is a fresh uuid4 minted when the button is rendered
# (or by the lab CLI), except for the four kinds whose fact is unique, whose id is
# deterministic_id(...) of the parts listed in DETERMINISTIC_KINDS below; validate_event enforces
# both rules. Payloads hold no derived counter and no attempt figure (§7.1, §6.3).
#
# Indexes are 0-based: hint_revealed.index is the position in Item.indices, rubric_graded
# grades[].critere the position in the criteria list, defense_graded grades[].question the position
# in the oral questions (as in the qa-rapport example of §10). The rubric grades of a project or a
# dossier (criteria of the whole deliverable) use item_id '' and part ''.
#
# Ordering: ts is 'YYYY-MM-DDTHH:MM:SS.ffffffZ' (UTC, fixed width, so string order = time order);
# events built in one batch with the same `now` get now + index microseconds (index 0, 1, 2…), so
# the reducer's (ts, event_id) order is their creation order.

import base64
import binascii
import hashlib
import json
import math
import re
import uuid
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, replace
from datetime import date, datetime, timedelta, timezone

from academy.engine import rules
from academy.engine.model import ID_PATTERNS, PART_TYPES, module_of_id, normalize_raw

SCHEMA_V = 2
DEFAULT_USER = 'default'


@dataclass(frozen=True)
class Event:
    event_id: str            # uuid string
    user_id: str             # 'default'
    ts: str                  # UTC, fixed width: 'YYYY-MM-DDTHH:MM:SS.ffffffZ'
    kind: str
    module_id: str | None
    ref_id: str | None
    schema_v: int            # 2
    payload: Mapping[str, object]


KINDS: frozenset[str] = frozenset({
    'enrollment_started', 'week_mode_set', 'section_read', 'checkpoint_answered',
    'exercise_answered', 'hint_revealed', 'solution_revealed', 'attempt_started', 'answer_saved',
    'attempt_submitted', 'rubric_graded', 'defense_graded', 'error_tagged', 'lab_run',
    'project_updated', 'time_logged', 'tutor_report', 'item_disputed',
})

# Kinds whose event_id is deterministic (the fact itself is unique), with the parts of the id:
#   enrollment_started  deterministic_id('enrol')
#   section_read        deterministic_id('section_read', <section id>)
#   attempt_submitted   deterministic_id(<attempt id>, 'submitted')
#   tutor_report        deterministic_id('tutor_report', payload_sha(payload))
# Every other kind carries a uuid4 (attempt_started: the attempt id itself).
DETERMINISTIC_KINDS: frozenset[str] = frozenset({
    'enrollment_started', 'section_read', 'attempt_submitted', 'tutor_report'})


class EventError(ValueError):
    """An event violates the schema of its kind."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message          # French, may be shown to the student (receipts, import)


# --- Value lists shared with the engine and the UI ---------------------------------------------------

STATUSES: tuple[str, ...] = ('correct', 'incorrect', 'invalide', 'vide', 'en_attente', 'ne_sait_pas')
ATTEMPT_KINDS: tuple[str, ...] = ('diagnostic_initial', 'diagnostic_chapitre', 'quiz', 'examen',
                                  'reevaluation', 'cumulatif', 'rappel')   # §5.1 kinds that have attempts
CLOSED_BY: tuple[str, ...] = ('rendu', 'abandon', 'delai', 'annule')
SOLUTION_REASONS: tuple[str, ...] = ('reussi', 'erreurs', 'abandon')
RUBRIC_SOURCES: tuple[str, ...] = ('auto_evaluation', 'ia', 'humain')
DEFENSE_SOURCES: tuple[str, ...] = ('ia', 'humain')
LAB_ORIGINS: tuple[str, ...] = ('local', 'recu')
PROJECT_STATUSES: tuple[str, ...] = ('en_cours', 'rendu')
ACTIVITIES: tuple[str, ...] = ('lecon', 'exercices', 'evaluation', 'lab', 'projet', 'revision', 'lecture')
TIME_SOURCES: tuple[str, ...] = ('mesure', 'declare')
WEEK_MODES: tuple[int, ...] = tuple(rules.V1_WEEK_MODES)   # the Streamlit version's 12 h or 10 h week

# assessment kind -> key of model.ID_PATTERNS that its assessment id must match
ASSESSMENT_ID_KINDS: Mapping[str, str] = {
    'diagnostic_initial': 'initial_diagnostic', 'diagnostic_chapitre': 'chapter_diagnostic',
    'quiz': 'quiz', 'examen': 'exam', 'reevaluation': 'reevaluation', 'cumulatif': 'cumulative',
    'rappel': 'rappel',
}

# Fixed namespace of deterministic ids. Never change it: stored ids depend on it.
EVENT_NAMESPACE = uuid.UUID('3619af2e-d676-5872-b992-bdf406802e65')
RECEIPT_PREFIX = 'QA2'

_TS_RE = re.compile(r'^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}\.[0-9]{6}Z\Z')
_DATE_RE = re.compile(r'^[0-9]{4}-[0-9]{2}-[0-9]{2}\Z')
_WEEK_RE = re.compile(r'^([0-9]{4})-W([0-9]{2})\Z')
# Years an event may name (ts, deadline, date, jour, semaine): datetime arithmetic of the reducer
# near year 9999 overflows (review STORE-07).
YEAR_MIN, YEAR_MAX = 2020, 2099
# Largest integer a number field may hold: beyond 2**53 it has no exact float and math.isfinite
# raises OverflowError (review STORE-06).
MAX_SAFE_INT = 2 ** 53
_UUID4_RE = re.compile(r'^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}\Z')
_PART_RE = re.compile(r'^[a-z]?\Z')
_CONTROL_RE = re.compile(r'^[a-z]\Z')
_RECEIPT_RE = re.compile(r'QA2\.([A-Za-z0-9_-]+)\.([0-9a-f]{12})')


# --- Time, ids, canonical JSON --------------------------------------------------------------------------

def utc_ts(now: datetime, index: int = 0) -> str:
    """Format an aware datetime plus `index` microseconds as the fixed-width UTC string."""
    if not isinstance(now, datetime):
        raise EventError('horodatage invalide : datetime attendu')
    if now.tzinfo is None or now.utcoffset() is None:
        raise EventError('horodatage invalide : datetime sans fuseau horaire (utiliser datetime.now(timezone.utc))')
    if isinstance(index, bool) or not isinstance(index, int) or index < 0:
        raise EventError(f"index de lot invalide : {index!r} (entier positif ou nul attendu)")
    moment = (now + timedelta(microseconds=index)).astimezone(timezone.utc)
    return (f'{moment.year:04d}-{moment.month:02d}-{moment.day:02d}T{moment.hour:02d}:'
            f'{moment.minute:02d}:{moment.second:02d}.{moment.microsecond:06d}Z')


def parse_ts(ts: str) -> datetime:
    """Inverse of utc_ts: read a fixed-width UTC string into an aware datetime; raise EventError."""
    if not isinstance(ts, str) or _TS_RE.match(ts) is None:
        raise EventError(f"horodatage invalide : {ts!r} (format attendu 'AAAA-MM-JJTHH:MM:SS.ffffffZ')")
    try:
        moment = datetime.strptime(ts, '%Y-%m-%dT%H:%M:%S.%fZ').replace(tzinfo=timezone.utc)
    except ValueError as exc:
        raise EventError(f'horodatage invalide : {ts!r} ({exc})') from None
    if not YEAR_MIN <= moment.year <= YEAR_MAX:
        raise EventError(f'horodatage invalide : {ts!r} (année hors de {YEAR_MIN}–{YEAR_MAX})')
    return moment


def deterministic_id(*parts: object) -> str:
    """uuid5 of the joined parts in a fixed namespace (only for the kinds marked det. below)."""
    if not parts:
        raise EventError('identifiant déterministe : aucune composante')
    return str(uuid.uuid5(EVENT_NAMESPACE, '|'.join(str(part) for part in parts)))


def new_event_id() -> str:
    """A fresh uuid4 string (minted at render time by the UI, §9.3)."""
    return str(uuid.uuid4())


def is_uuid4(value: object) -> bool:
    """True for a canonical (lowercase, hyphenated) version-4 uuid string."""
    return isinstance(value, str) and _UUID4_RE.match(value) is not None


def _json_default(value: object) -> object:
    if isinstance(value, Mapping):
        return dict(value)
    raise TypeError(f'valeur non sérialisable en JSON : {type(value).__name__}')


def _canonical(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'),
                      allow_nan=False, default=_json_default)


def payload_json(payload: Mapping[str, object]) -> str:
    """Canonical JSON: ensure_ascii=False, sort_keys=True, separators=(',', ':').

    NaN and infinities are refused (allow_nan=False); tuples are written as lists."""
    return _canonical(payload)


def payload_sha(payload: Mapping[str, object]) -> str:
    """sha256 hex of payload_json (conflict detection)."""
    return hashlib.sha256(payload_json(payload).encode('utf-8')).hexdigest()


# --- Deterministic ids of the det. kinds -----------------------------------------------------------------

def enrollment_event_id() -> str:
    """event_id of enrollment_started."""
    return deterministic_id('enrol')


def section_read_event_id(section_id: str) -> str:
    """event_id of section_read for a section."""
    return deterministic_id('section_read', section_id)


def submission_event_id(attempt_id: str) -> str:
    """event_id of attempt_submitted for an attempt."""
    return deterministic_id(attempt_id, 'submitted')


def tutor_report_event_id(payload: Mapping[str, object]) -> str:
    """event_id of tutor_report for its payload."""
    return deterministic_id('tutor_report', payload_sha(payload))


def expected_event_id(kind: str, ref_id: str | None, payload: Mapping[str, object]) -> str | None:
    """The deterministic id required for a det. kind, or None for a uuid4 kind."""
    if kind == 'enrollment_started':
        return enrollment_event_id()
    if kind == 'section_read':
        return section_read_event_id(str(ref_id))
    if kind == 'attempt_submitted':
        return submission_event_id(str(ref_id))
    if kind == 'tutor_report':
        return tutor_report_event_id(payload)
    return None


# --- Payload schema checkers ---------------------------------------------------------------------------------

class _Spec:
    desc = 'any'

    def check(self, value: object, where: str) -> None:   # overridden by every checker below
        raise EventError(f'{where} : schéma interne sans vérification')


def _fail(where: str, problem: str) -> EventError:
    return EventError(f'{where} : {problem}')


class _Str(_Spec):
    def __init__(self, *, nonempty: bool = False, regex: re.Pattern[str] | None = None,
                 id_kind: str | None = None, desc: str | None = None) -> None:
        self.nonempty = nonempty
        self.regex = regex if regex is not None else (ID_PATTERNS[id_kind] if id_kind else None)
        self.id_kind = id_kind
        if desc is not None:
            self.desc = desc
        elif id_kind:
            self.desc = f'str ({id_kind} id)'
        else:
            self.desc = 'non-empty str' if nonempty else 'str'

    def check(self, value: object, where: str) -> None:
        if not isinstance(value, str):
            raise _fail(where, f'texte attendu, reçu {type(value).__name__}')
        if self.nonempty and not value:
            raise _fail(where, 'texte vide')
        if self.regex is not None and self.regex.match(value) is None:
            raise _fail(where, f'format invalide : {value!r}')


class _Opt(_Spec):
    def __init__(self, inner: _Spec) -> None:
        self.inner = inner
        self.desc = f'{inner.desc} or null'

    def check(self, value: object, where: str) -> None:
        if value is not None:
            self.inner.check(value, where)


class _Int(_Spec):
    def __init__(self, lo: int | None = None, hi: int | None = None) -> None:
        self.lo, self.hi = lo, hi
        bounds = []
        if lo is not None:
            bounds.append(f'>= {lo}')
        if hi is not None:
            bounds.append(f'<= {hi}')
        self.desc = 'int' + (f" ({', '.join(bounds)})" if bounds else '')

    def check(self, value: object, where: str) -> None:
        if isinstance(value, bool) or not isinstance(value, int):
            raise _fail(where, f'entier attendu, reçu {value!r}')
        if abs(value) > MAX_SAFE_INT:
            raise _fail(where, 'entier trop grand')
        if self.lo is not None and value < self.lo:
            raise _fail(where, f'{value} < {self.lo}')
        if self.hi is not None and value > self.hi:
            raise _fail(where, f'{value} > {self.hi}')


class _Num(_Spec):
    def __init__(self, lo: float | None = None) -> None:
        self.lo = lo
        self.desc = 'number' + (f' (>= {lo})' if lo is not None else '')

    def check(self, value: object, where: str) -> None:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise _fail(where, f'nombre attendu, reçu {value!r}')
        if isinstance(value, int) and abs(value) > MAX_SAFE_INT:
            raise _fail(where, 'nombre trop grand')
        if not math.isfinite(value):
            raise _fail(where, 'nombre non fini')
        if self.lo is not None and value < self.lo:
            raise _fail(where, f'{value} < {self.lo}')


class _Bool(_Spec):
    desc = 'bool'

    def check(self, value: object, where: str) -> None:
        if not isinstance(value, bool):
            raise _fail(where, f'booléen attendu, reçu {value!r}')


class _Enum(_Spec):
    def __init__(self, values: Sequence[object]) -> None:
        self.values = tuple(values)
        self.desc = 'one of ' + ', '.join(repr(v) for v in self.values)

    def check(self, value: object, where: str) -> None:
        if isinstance(value, bool) or not any(type(value) is type(v) and value == v for v in self.values):
            raise _fail(where, f"valeur {value!r} hors de la liste ({', '.join(str(v) for v in self.values)})")


class _Raw(_Spec):
    def __init__(self, *, nullable: bool = True) -> None:
        self.nullable = nullable
        self.desc = 'raw answer: str or list[int]' + (' or null' if nullable else '')

    def check(self, value: object, where: str) -> None:
        if value is None and not self.nullable:
            raise _fail(where, 'réponse absente')
        try:
            normalize_raw(value)
        except ValueError as exc:
            raise _fail(where, str(exc)) from None


class _Date(_Spec):
    desc = "date 'YYYY-MM-DD'"

    def check(self, value: object, where: str) -> None:
        if not isinstance(value, str) or _DATE_RE.match(value) is None:
            raise _fail(where, f"date 'AAAA-MM-JJ' attendue, reçu {value!r}")
        try:
            day = date.fromisoformat(value)
        except ValueError:
            raise _fail(where, f'date impossible : {value!r}') from None
        if not YEAR_MIN <= day.year <= YEAR_MAX:
            raise _fail(where, f'date hors de {YEAR_MIN}–{YEAR_MAX} : {value!r}')


class _Week(_Spec):
    desc = "ISO week 'YYYY-Www'"

    def check(self, value: object, where: str) -> None:
        match = _WEEK_RE.match(value) if isinstance(value, str) else None
        if match is None:
            raise _fail(where, f"semaine ISO 'AAAA-Wnn' attendue (ex. '2026-W51'), reçu {value!r}")
        if not YEAR_MIN <= int(match.group(1)) <= YEAR_MAX:
            raise _fail(where, f'semaine hors de {YEAR_MIN}–{YEAR_MAX} : {value!r}')
        try:
            date.fromisocalendar(int(match.group(1)), int(match.group(2)), 1)
        except ValueError:
            raise _fail(where, f'semaine impossible : {value!r}') from None


class _Ts(_Spec):
    desc = "timestamp 'YYYY-MM-DDTHH:MM:SS.ffffffZ'"

    def check(self, value: object, where: str) -> None:
        try:
            parse_ts(value)   # type: ignore[arg-type]
        except EventError as exc:
            raise _fail(where, exc.message) from None


class _Hex(_Spec):
    def __init__(self, length: int) -> None:
        self.length = length
        self.regex = re.compile(r'^[0-9a-f]{%d}\Z' % length)
        self.desc = f'{length} lowercase hex chars'

    def check(self, value: object, where: str) -> None:
        if not isinstance(value, str) or self.regex.match(value) is None:
            raise _fail(where, f'{self.length} caractères hexadécimaux minuscules attendus, reçu {value!r}')


class _Uuid4(_Spec):
    desc = 'uuid4 str'

    def check(self, value: object, where: str) -> None:
        if not is_uuid4(value):
            raise _fail(where, f'identifiant uuid4 attendu, reçu {value!r}')


class _List(_Spec):
    def __init__(self, inner: _Spec) -> None:
        self.inner = inner
        self.desc = f'list[{inner.desc}]'

    def check(self, value: object, where: str) -> None:
        if not isinstance(value, (list, tuple)):
            raise _fail(where, f'liste attendue, reçu {type(value).__name__}')
        for position, element in enumerate(value):
            self.inner.check(element, f'{where}[{position}]')


class _Dict(_Spec):
    def __init__(self, key: _Spec, value: _Spec) -> None:
        self.key, self.value = key, value
        self.desc = f'{{{key.desc}: {value.desc}}}'

    def check(self, value: object, where: str) -> None:
        if not isinstance(value, Mapping):
            raise _fail(where, f'objet attendu, reçu {type(value).__name__}')
        for key, element in value.items():
            self.key.check(key, f'{where} (clé {key!r})')
            self.value.check(element, f'{where}.{key}')


class _Obj(_Spec):
    def __init__(self, fields: Mapping[str, _Spec], optional: Mapping[str, _Spec] | None = None) -> None:
        self.fields = dict(fields)
        self.optional = dict(optional or {})
        self.desc = '{' + ', '.join(list(self.fields) + [f'{k}?' for k in self.optional]) + '}'

    def check(self, value: object, where: str) -> None:
        if not isinstance(value, Mapping):
            raise _fail(where, f'objet attendu, reçu {type(value).__name__}')
        for key in value:
            if not isinstance(key, str):
                raise _fail(where, f'clé non textuelle : {key!r}')
            if key not in self.fields and key not in self.optional:
                raise _fail(where, f'champ inconnu : {key!r}')
        for key, spec in self.fields.items():
            if key not in value:
                raise _fail(where, f'champ obligatoire absent : {key!r}')
            spec.check(value[key], f'{where}.{key}')
        for key, spec in self.optional.items():
            if key in value:
                spec.check(value[key], f'{where}.{key}')

    def describe(self) -> dict[str, str]:
        described = {key: spec.desc for key, spec in self.fields.items()}
        described.update({key: f'{spec.desc} (optional)' for key, spec in self.optional.items()})
        return described


_PART_ID = _Str(regex=_PART_RE, desc="part id: '' or 'a'..'z'")
_CONTROL_ID = _Str(regex=_CONTROL_RE, desc="control id 'a'..'z'")
_ITEM_ID = _Str(nonempty=True, desc='item id')
_TEXT = _Str()
_MODULE_ID = _Str(id_kind='module')
_ITEM_PART_RAW = _Obj({'item_id': _ITEM_ID, 'part': _PART_ID, 'raw': _Raw()})

_PAYLOADS: dict[str, _Obj] = {
    'enrollment_started': _Obj({'date': _Date(), 'mode_hebdo': _Enum(WEEK_MODES)}),
    'week_mode_set': _Obj({'semaine': _Week(), 'mode': _Enum(WEEK_MODES)}),
    'section_read': _Obj({}),
    'checkpoint_answered': _Obj({'raw': _Str(), 'status': _Enum(STATUSES)}),
    'exercise_answered': _Obj({
        'answers': _Dict(_PART_ID, _Raw()), 'status': _Enum(STATUSES), 'awarded': _Num(lo=0),
        'points': _Num(lo=0), 'error_tags': _List(_Str(nonempty=True))}),
    'hint_revealed': _Obj({'index': _Int(lo=0)}),
    'solution_revealed': _Obj({'raison': _Enum(SOLUTION_REASONS)}),
    'attempt_started': _Obj({
        'kind': _Enum(ATTEMPT_KINDS), 'attempt_no': _Int(lo=1), 'direct': _Bool(),
        'started_at': _Ts(), 'deadline': _Ts(), 'duree_min': _Int(lo=0),
        'content_hash': _Hex(rules.CONTENT_HASH_HEX_CHARS), 'rules_version': _Int(lo=1),
        'scope': _List(_MODULE_ID),
        'paper': _List(_Obj({'slot_id': _TEXT, 'item_id': _ITEM_ID, 'points': _Num(lo=0)}))}),
    'answer_saved': _Obj({'answers': _List(_ITEM_PART_RAW)}),
    'attempt_submitted': _Obj({
        'assessment_id': _Str(id_kind='assessment'), 'kind': _Enum(ATTEMPT_KINDS),
        'attempt_no': _Int(lo=1), 'closed_by': _Enum(CLOSED_BY), 'sans_aide': _Bool(),
        'duration_s': _Num(lo=0), 'rules_version': _Int(lo=1),
        'content_hash': _Hex(rules.CONTENT_HASH_HEX_CHARS),
        'parts': _List(_Obj({
            'item_id': _ITEM_ID, 'slot_id': _Opt(_TEXT), 'part': _PART_ID, 'type': _Enum(PART_TYPES),
            'niveau': _Int(lo=1, hi=4), 'competences': _List(_Str(nonempty=True)),
            'points': _Num(lo=0), 'auto': _Bool(), 'raw': _Raw(), 'status': _Enum(STATUSES),
            'awarded': _Num(lo=0), 'error_tag': _Opt(_Str(nonempty=True)), 'cle': _TEXT})),
        'tardif': _List(_ITEM_PART_RAW)}),
    'rubric_graded': _Obj({
        'source': _Enum(RUBRIC_SOURCES), 'empreinte': _Hex(rules.EMPREINTE_HEX_CHARS),
        'grades': _List(_Obj({'item_id': _TEXT, 'part': _PART_ID, 'critere': _Int(lo=0), 'ok': _Bool()})),
        'commentaire': _TEXT, 'correcteur': _TEXT}),
    'defense_graded': _Obj({
        'source': _Enum(DEFENSE_SOURCES), 'empreinte': _Hex(rules.EMPREINTE_HEX_CHARS),
        'grades': _List(_Obj({'question': _Int(lo=0), 'ok': _Bool()})),
        'commentaire': _TEXT, 'correcteur': _TEXT}),
    'error_tagged': _Obj({'item_id': _ITEM_ID, 'part': _PART_ID, 'tag': _Str(nonempty=True)}),
    'lab_run': _Obj({
        'passed': _Int(lo=0), 'total': _Int(lo=0), 'failures': _List(_TEXT),
        'source_sha256': _Hex(64), 'duration_s': _Num(lo=0), 'origine': _Enum(LAB_ORIGINS)}),
    'project_updated': _Obj(
        {'statut': _Enum(PROJECT_STATUSES), 'liens': _List(_TEXT),
         'controles': _Dict(_CONTROL_ID, _Raw(nullable=False)), 'note': _TEXT},
        optional={'empreinte': _Opt(_Hex(rules.EMPREINTE_HEX_CHARS))}),
    'time_logged': _Obj({
        'activite': _Enum(ACTIVITIES), 'secondes': _Int(lo=0, hi=rules.MAX_TIME_EVENT_S),
        'source': _Enum(TIME_SOURCES), 'jour': _Date()}),
    'tutor_report': _Obj({
        'notions': _List(_TEXT),
        'erreurs': _List(_Obj({'etiquette': _Str(nonempty=True), 'commentaire': _TEXT})),
        'a_retravailler': _List(_Str(nonempty=True)), 'resume': _TEXT}),
    'item_disputed': _Obj({'attempt_id': _Opt(_Uuid4()), 'raw': _Raw(), 'commentaire': _TEXT}),
}

# Readable view of the payload schemas: kind -> key -> description ('(optional)' marks optional keys).
PAYLOAD_SCHEMAS: Mapping[str, Mapping[str, str]] = {kind: spec.describe() for kind, spec in _PAYLOADS.items()}

# kind -> (module_id rule, accepted ref_id forms). Module rules: 'none' (always null), 'ref' (the
# module prefix of the subject id, null when the subject has none), 'free' (null or a module id).
# Ref forms: id kinds of model.ID_PATTERNS, 'uuid4' (an attempt id), or None (ref_id null allowed).
_REFS: dict[str, tuple[str, tuple[str | None, ...]]] = {
    'enrollment_started': ('none', (None,)),
    'week_mode_set': ('none', (None,)),
    'section_read': ('ref', ('section',)),
    'checkpoint_answered': ('ref', ('checkpoint',)),
    'exercise_answered': ('ref', ('exercise_item',)),
    'hint_revealed': ('ref', ('exercise_item',)),
    'solution_revealed': ('ref', ('exercise_item',)),
    'attempt_started': ('ref', ('assessment',)),
    'answer_saved': ('free', ('uuid4',)),
    'attempt_submitted': ('ref', ('uuid4',)),          # module = prefix of payload.assessment_id
    'rubric_graded': ('ref', ('uuid4', 'project', 'dossier')),
    'defense_graded': ('ref', ('project', 'dossier')),
    'error_tagged': ('free', ('uuid4',)),
    'lab_run': ('ref', ('lab',)),
    'project_updated': ('ref', ('project', 'dossier')),
    'time_logged': ('free', (None,)),
    'tutor_report': ('ref', ('chapter', None)),
    'item_disputed': ('ref', ('item',)),
}
_MODULE_REQUIRED = frozenset({'section_read', 'checkpoint_answered', 'exercise_answered',
                              'hint_revealed', 'solution_revealed', 'lab_run'})

# Human-readable summary of the id, module and ref rules (documentation for the other packages).
KIND_RULES: Mapping[str, str] = {
    kind: (f"event_id: {'deterministic' if kind in DETERMINISTIC_KINDS else 'uuid4'}; "
           f"module_id: {'required, = prefix of ref_id' if kind in _MODULE_REQUIRED else rule}; "
           f"ref_id: {' | '.join('null' if form is None else form for form in forms)}")
    for kind, (rule, forms) in _REFS.items()
}


def _check_strings(value: object, where: str, depth: int = 0) -> None:
    """No NUL character and valid UTF-8 (no lone surrogate) in any string or key; containers nested
    at most rules.MAX_PAYLOAD_DEPTH deep (a hostile nesting must give EventError, not RecursionError)."""
    if isinstance(value, str):
        if '\x00' in value:
            raise _fail(where, 'caractère NUL interdit')
        try:
            value.encode('utf-8')
        except UnicodeEncodeError:
            raise _fail(where, 'texte non encodable en UTF-8') from None
        return
    if not isinstance(value, (Mapping, list, tuple)):
        return
    if depth >= rules.MAX_PAYLOAD_DEPTH:
        raise _fail(where, f'structure trop imbriquée (plus de {rules.MAX_PAYLOAD_DEPTH} niveaux)')
    if isinstance(value, Mapping):
        for key, element in value.items():
            _check_strings(key, f'{where} (clé)', depth + 1)
            _check_strings(element, f'{where}.{key}', depth + 1)
    else:
        for position, element in enumerate(value):
            _check_strings(element, f'{where}[{position}]', depth + 1)


def _loads(text: str | bytes, what: str) -> object:
    """json.loads that reports any failure, a too deep nesting included (RecursionError), as EventError."""
    try:
        return json.loads(text)
    except (ValueError, RecursionError):
        raise EventError(f'{what} JSON illisible') from None


def _ref_matches(form: str | None, ref_id: str | None) -> bool:
    if form is None:
        return ref_id is None
    if ref_id is None:
        return False
    if form == 'uuid4':
        return is_uuid4(ref_id)
    return ID_PATTERNS[form].match(ref_id) is not None


def _check_payload_consistency(event: Event) -> None:
    payload = event.payload
    kind = event.kind
    if kind == 'exercise_answered':
        if payload['awarded'] > payload['points'] + 1e-9:   # type: ignore[operator]
            raise _fail('payload.awarded', 'supérieur à payload.points')
    elif kind == 'attempt_started':
        assessment_kind = payload['kind']
        if ID_PATTERNS[ASSESSMENT_ID_KINDS[assessment_kind]].match(event.ref_id or '') is None:   # type: ignore[index]
            raise _fail('ref_id', f'{event.ref_id!r} ne correspond pas au type {assessment_kind!r}')
        if parse_ts(payload['deadline']) < parse_ts(payload['started_at']):   # type: ignore[arg-type]
            raise _fail('payload.deadline', 'antérieure à payload.started_at')
    elif kind == 'attempt_submitted':
        assessment_kind = payload['kind']
        assessment_id = payload['assessment_id']
        if ID_PATTERNS[ASSESSMENT_ID_KINDS[assessment_kind]].match(assessment_id) is None:   # type: ignore[index,arg-type]
            raise _fail('payload.assessment_id', f'{assessment_id!r} ne correspond pas au type {assessment_kind!r}')
        for position, row in enumerate(payload['parts']):   # type: ignore[arg-type]
            if row['awarded'] > row['points'] + 1e-9:
                raise _fail(f'payload.parts[{position}].awarded', 'supérieur à points')
    elif kind == 'lab_run':
        if payload['passed'] > payload['total']:   # type: ignore[operator]
            raise _fail('payload.passed', 'supérieur à payload.total')
    elif kind == 'project_updated':
        if payload['statut'] == 'rendu' and not isinstance(payload.get('empreinte'), str):
            raise _fail('payload.empreinte', 'obligatoire pour un rendu')


def _expected_module(event: Event) -> tuple[bool, str | None]:
    """(determined, module id): the module_id an event must carry, when it is determined."""
    rule, _forms = _REFS[event.kind]
    if rule == 'none':
        return True, None
    if rule == 'free':
        return False, None
    if event.kind == 'attempt_submitted':
        return True, module_of_id(str(event.payload.get('assessment_id', '')))
    if event.ref_id is None or is_uuid4(event.ref_id):
        return False, None
    return True, module_of_id(event.ref_id)


def validate_event(event: Event) -> None:
    """Check kind, required payload keys and types, id formats, no NUL character, the 64 kB cap; raise EventError."""
    if not isinstance(event, Event):
        raise EventError(f'événement attendu, reçu {type(event).__name__}')
    if not isinstance(event.kind, str) or event.kind not in KINDS:
        raise EventError(f'type d\'événement inconnu : {event.kind!r}')
    kind = event.kind
    where = f'{kind}'
    if isinstance(event.schema_v, bool) or event.schema_v != SCHEMA_V:
        raise _fail(where, f'schema_v {event.schema_v!r} (attendu {SCHEMA_V})')
    if not isinstance(event.user_id, str) or not event.user_id:
        raise _fail(where, 'user_id vide ou non textuel')
    if not isinstance(event.event_id, str):
        raise _fail(where, 'event_id non textuel')
    for name in ('module_id', 'ref_id'):
        value = getattr(event, name)
        if value is not None and not isinstance(value, str):
            raise _fail(f'{where}.{name}', 'texte ou null attendu')
    if not isinstance(event.payload, Mapping):
        raise _fail(f'{where}.payload', 'objet attendu')
    _check_strings({'event_id': event.event_id, 'user_id': event.user_id, 'ts': event.ts,
                    'kind': kind, 'module_id': event.module_id, 'ref_id': event.ref_id,
                    'payload': event.payload}, where)
    _Ts().check(event.ts, f'{where}.ts')
    try:
        size = len(event_json(event).encode('utf-8'))
    except (TypeError, ValueError) as exc:
        raise _fail(f'{where}.payload', f'non sérialisable en JSON ({exc})') from None
    if size > rules.MAX_EVENT_BYTES:
        raise _fail(where, f'événement trop volumineux ({size} octets > {rules.MAX_EVENT_BYTES})')
    _PAYLOADS[kind].check(event.payload, f'{where}.payload')

    # ref_id and module_id
    rule, forms = _REFS[kind]
    if not any(_ref_matches(form, event.ref_id) for form in forms):
        accepted = ' | '.join('null' if form is None else form for form in forms)
        raise _fail(f'{where}.ref_id', f'{event.ref_id!r} invalide (attendu : {accepted})')
    if event.module_id is not None and ID_PATTERNS['module'].match(event.module_id) is None:
        raise _fail(f'{where}.module_id', f'identifiant de module invalide : {event.module_id!r}')
    if kind in _MODULE_REQUIRED and event.module_id is None:
        raise _fail(f'{where}.module_id', 'obligatoire pour ce type')
    determined, expected = _expected_module(event)
    if determined and event.module_id != expected:
        raise _fail(f'{where}.module_id', f'{event.module_id!r} (attendu {expected!r})')
    if rule == 'none' and event.module_id is not None:
        raise _fail(f'{where}.module_id', 'doit être null pour ce type')

    # event_id
    expected_id = expected_event_id(kind, event.ref_id, event.payload)
    if expected_id is not None:
        if event.event_id != expected_id:
            raise _fail(f'{where}.event_id', f'identifiant déterministe attendu {expected_id}, reçu {event.event_id!r}')
    elif not is_uuid4(event.event_id):
        raise _fail(f'{where}.event_id', f'uuid4 attendu, reçu {event.event_id!r}')

    _check_payload_consistency(event)


# --- Builders ---------------------------------------------------------------------------------------------

def new_event(kind: str, *, payload: Mapping[str, object], now: datetime, event_id: str, index: int = 0,
              module_id: str | None = None, ref_id: str | None = None, user_id: str = 'default') -> Event:
    """Build and validate an event; `index` orders the events built with the same `now`.

    The payload is canonicalised through its JSON form (tuples become lists), so the event equals the
    one read back from either backend. For a det. kind, pass the id of the matching *_event_id()
    helper (or expected_event_id)."""
    if not isinstance(payload, Mapping):
        raise EventError(f'{kind} : payload doit être un objet')
    _check_strings(payload, f'{kind}.payload')
    try:
        canonical = json.loads(payload_json(payload))
    except (TypeError, ValueError) as exc:
        raise EventError(f'{kind}.payload : non sérialisable en JSON ({exc})') from None
    event = Event(event_id=event_id, user_id=user_id, ts=utc_ts(now, index), kind=kind,
                  module_id=module_id, ref_id=ref_id, schema_v=SCHEMA_V, payload=canonical)
    validate_event(event)
    return event


def stamp_batch(events: Sequence[Event], now: datetime) -> tuple[Event, ...]:
    """Re-stamp events built together so that the i-th gets now + i microseconds (creation order =
    reducer order). Ids are unchanged (no deterministic id depends on ts)."""
    return tuple(replace(event, ts=utc_ts(now, position)) for position, event in enumerate(events))


def order_key(event: Event) -> tuple[str, str]:
    """Processing order of the reducer and of SqliteLog.load: (ts, event_id)."""
    return (event.ts, event.event_id)


# --- Dict, row and JSON forms ----------------------------------------------------------------------------------

def event_to_dict(event: Event, *, include_user: bool = True) -> dict[str, object]:
    """JSON object of an event (payload as an object). The export format (§7.4) omits user_id."""
    data: dict[str, object] = {'event_id': event.event_id}
    if include_user:
        data['user_id'] = event.user_id
    data.update({'ts': event.ts, 'kind': event.kind, 'module_id': event.module_id,
                 'ref_id': event.ref_id, 'schema_v': event.schema_v, 'payload': dict(event.payload)})
    return data


def event_json(event: Event) -> str:
    """Canonical JSON of the whole event (user_id included): receipts and the size cap."""
    return _canonical(event_to_dict(event, include_user=True))


def event_to_row(event: Event) -> dict[str, object]:
    """Row of the academy_events table (§7.2): payload as canonical JSON text, no seq or synced."""
    return {'event_id': event.event_id, 'user_id': event.user_id, 'ts': event.ts, 'kind': event.kind,
            'module_id': event.module_id, 'ref_id': event.ref_id, 'schema_v': event.schema_v,
            'payload': payload_json(event.payload)}


def event_from_dict(data: Mapping[str, object], *, user_id: str | None = None,
                    validate: bool = True) -> Event:
    """Event from a JSON object or a table row: payload as an object or as JSON text; extra keys
    (seq, synced) ignored; user_id from the data, else the argument, else 'default'."""
    if not isinstance(data, Mapping):
        raise EventError(f'événement : objet attendu, reçu {type(data).__name__}')
    missing = [key for key in ('event_id', 'ts', 'kind', 'payload') if key not in data]
    if missing:
        raise EventError(f"événement : champ(s) absent(s) : {', '.join(missing)}")
    payload = data['payload']
    if isinstance(payload, (str, bytes)):
        payload = _loads(payload, f"événement {data.get('event_id')!r} : payload")
    if not isinstance(payload, Mapping):
        raise EventError(f"événement {data.get('event_id')!r} : payload doit être un objet")
    schema_v = data.get('schema_v', SCHEMA_V)
    event = Event(
        event_id=data['event_id'],                                  # type: ignore[arg-type]
        user_id=data.get('user_id') or user_id or DEFAULT_USER,     # type: ignore[arg-type]
        ts=data['ts'],                                              # type: ignore[arg-type]
        kind=data['kind'],                                          # type: ignore[arg-type]
        module_id=data.get('module_id'),                            # type: ignore[arg-type]
        ref_id=data.get('ref_id'),                                  # type: ignore[arg-type]
        schema_v=schema_v,                                          # type: ignore[arg-type]
        payload=dict(payload))
    if validate:
        validate_event(event)
    return event


def event_from_row(row: Mapping[str, object], *, validate: bool = True) -> Event:
    """Event from a row of either backend (§7.2); see event_from_dict."""
    return event_from_dict(row, validate=validate)


# --- Receipts (§8) -------------------------------------------------------------------------------------------

def make_receipt(event: Event) -> str:
    """Encode a lab_run event as 'QA2.<base64url(json)>.<first 12 hex of sha256>' for copy-paste.

    The json is event_json(event); base64url without padding; the checksum is computed on the json
    bytes. A receipt is checksummed, not tamper-proof."""
    if not isinstance(event, Event) or event.kind != 'lab_run':
        raise EventError("un reçu ne peut contenir qu'une exécution de lab (lab_run)")
    validate_event(event)
    raw = event_json(event).encode('utf-8')
    body = base64.urlsafe_b64encode(raw).decode('ascii').rstrip('=')
    check = hashlib.sha256(raw).hexdigest()[:rules.RECEIPT_CHECK_HEX_CHARS]
    return f'{RECEIPT_PREFIX}.{body}.{check}'


def parse_receipt(text: str) -> Event:
    """Decode and validate a receipt; raise EventError (a receipt is checksummed, not tamper-proof).

    Whitespace (line breaks of a terminal copy) and text around the receipt are ignored."""
    if not isinstance(text, str):
        raise EventError('reçu illisible : texte attendu')
    match = _RECEIPT_RE.search(''.join(text.split()))
    if match is None:
        raise EventError("reçu illisible : colle la ligne complète qui commence par « QA2. »")
    body, check = match.group(1), match.group(2)
    try:
        raw = base64.b64decode(body + '=' * (-len(body) % 4), altchars=b'-_', validate=True)
    except (binascii.Error, ValueError):
        raise EventError('reçu illisible : encodage incorrect (reçu tronqué ?)') from None
    if hashlib.sha256(raw).hexdigest()[:rules.RECEIPT_CHECK_HEX_CHARS] != check:
        raise EventError('reçu altéré ou incomplet : la somme de contrôle ne correspond pas')
    try:
        data = json.loads(raw.decode('utf-8'))
    except (UnicodeDecodeError, ValueError, RecursionError):
        raise EventError('reçu illisible : contenu JSON incorrect') from None
    if not isinstance(data, Mapping) or data.get('kind') != 'lab_run':
        raise EventError("ce reçu ne contient pas une exécution de lab (lab_run)")
    return event_from_dict(data, validate=True)


__all__ = [
    'ACTIVITIES', 'ASSESSMENT_ID_KINDS', 'ATTEMPT_KINDS', 'CLOSED_BY', 'DEFAULT_USER',
    'DEFENSE_SOURCES', 'DETERMINISTIC_KINDS', 'EVENT_NAMESPACE', 'Event', 'EventError', 'KINDS',
    'KIND_RULES', 'LAB_ORIGINS', 'MAX_SAFE_INT', 'PAYLOAD_SCHEMAS', 'PROJECT_STATUSES',
    'RECEIPT_PREFIX', 'RUBRIC_SOURCES', 'SCHEMA_V', 'SOLUTION_REASONS', 'STATUSES', 'TIME_SOURCES',
    'WEEK_MODES', 'YEAR_MAX', 'YEAR_MIN', 'deterministic_id', 'enrollment_event_id',
    'event_from_dict', 'event_from_row', 'event_json', 'event_to_dict', 'event_to_row',
    'expected_event_id', 'is_uuid4', 'make_receipt', 'new_event', 'new_event_id', 'order_key',
    'parse_receipt', 'parse_ts', 'payload_json', 'payload_sha', 'section_read_event_id',
    'stamp_batch', 'submission_event_id', 'tutor_report_event_id', 'utc_ts', 'validate_event',
]
