from __future__ import annotations

# The student's calendar (SPEC §0 "Time", review M10): which local DAY and which ISO WEEK a moment
# belongs to, and how a moment is shown to the student.
#
# - Instants stay UTC. Every event `ts`, deadline, cooldown, retry delay, re-evaluation delay, debt
#   age and cumulative due time is a UTC instant or a UTC time span. No mastery decision (status,
#   gate, validation, debt) depends on this module or on its setting: changing QA_TZ, or losing the
#   time-zone database, never changes a decision and never withdraws a validation.
# - The calendar is local: today's day and weekday for the planner (day plan, week template), the
#   `jour` of a time_logged written by the app, the ISO week of week_mode_set and of the week
#   totals, the dates and times shown on screen, in the brief and in the export snapshot.
#
# The zone is the setting QA_TZ (an IANA name such as Europe/Paris; default DEFAULT_ZONE), read with
# the other settings (store.read_settings) and applied by the entry points (ui/state.get_ctx,
# `python -m academy`) with configure(). The engine never reads the environment: until configure()
# is called, current() is the default zone. zoneinfo needs a time-zone database: the operating
# system's (Linux, macOS) or the `tzdata` package (Windows has none of its own; pandas installs
# tzdata there). When the zone cannot be loaded, the calendar falls back to UTC and Zone.warning
# says so (shown by `python -m academy doctor` and as a warning line at the top of the app).
#
# Standard library only.

import zoneinfo
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone, tzinfo

DEFAULT_ZONE = 'Europe/Paris'
SETTING = 'QA_TZ'
UTC_NAME = 'UTC'
# Names read as UTC without the time-zone database (zoneinfo itself would need it on Windows).
_UTC_ALIASES = frozenset({'UTC', 'ETC/UTC', 'UCT', 'ETC/UCT', 'UNIVERSAL', 'ETC/UNIVERSAL', 'ZULU', 'ETC/ZULU'})
DAY_NAMES: tuple[str, ...] = ('lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi', 'dimanche')


@dataclass(frozen=True)
class Zone:
    requested: str              # QA_TZ as given (stripped), or DEFAULT_ZONE when absent
    name: str                   # zone in use: the requested one, or 'UTC' after a fallback
    tz: tzinfo
    warning: str = ''           # French; '' when the requested zone is in use

    @property
    def fallback(self) -> bool:
        """True when the requested zone could not be loaded (the calendar runs in UTC)."""
        return bool(self.warning)

    @property
    def is_utc(self) -> bool:
        return self.name == UTC_NAME


def load_zone(name: object = None, *, loader: Callable[[str], tzinfo] | None = None) -> Zone:
    """The zone named `name` (None or blank: DEFAULT_ZONE). Never raises: a zone that cannot be loaded
    (no time-zone database, unknown or malformed name) gives UTC with a French warning. `loader`
    replaces zoneinfo.ZoneInfo (tests)."""
    requested = str(name).strip() if name is not None else ''
    requested = requested or DEFAULT_ZONE
    if requested.upper() in _UTC_ALIASES:
        return Zone(requested, UTC_NAME, timezone.utc)
    load = loader if loader is not None else zoneinfo.ZoneInfo
    try:
        tz = load(requested)
    except Exception as exc:
        if not isinstance(exc, zoneinfo.ZoneInfoNotFoundError):
            why = f'nom invalide (exemple : {DEFAULT_ZONE})'
        elif not _database_present():
            why = 'base des fuseaux horaires absente de cette machine (sous Windows : python -m pip install tzdata)'
        else:
            why = f'nom inconnu (exemple : {DEFAULT_ZONE})'
        warning = (f'fuseau horaire « {requested} » inutilisable, {why} ; les jours et les semaines (planning, '
                   'temps enregistré, totaux de la semaine, dates affichées) sont comptés en UTC')
        return Zone(requested, UTC_NAME, timezone.utc, warning)
    return Zone(requested, requested, tz)


def _database_present() -> bool:
    """A time-zone database is reachable (the system's or the tzdata package); True when unknown."""
    try:
        return bool(zoneinfo.available_timezones())
    except Exception:
        return True


_CURRENT: Zone | None = None


def configure(name: object = None) -> Zone:
    """Use the zone named by QA_TZ (None or blank: DEFAULT_ZONE) from now on in this process; return it."""
    global _CURRENT
    zone = load_zone(name)
    _CURRENT = zone
    return zone


def current() -> Zone:
    """The zone in use: the last configure(), else DEFAULT_ZONE (loaded once)."""
    global _CURRENT
    if _CURRENT is None:
        _CURRENT = load_zone(None)
    return _CURRENT


def _zone(zone: Zone | None) -> Zone:
    return zone if zone is not None else current()


def to_local(moment: datetime, zone: Zone | None = None) -> datetime:
    """`moment` as an aware datetime of the local zone (a naive datetime is read as UTC)."""
    if moment.tzinfo is None or moment.utcoffset() is None:
        moment = moment.replace(tzinfo=timezone.utc)
    try:
        return moment.astimezone(_zone(zone).tz)
    except OverflowError:                 # datetime.min / datetime.max sentinels: left in UTC
        return moment.astimezone(timezone.utc)


def local_day(moment: datetime | date, zone: Zone | None = None) -> date:
    """Calendar day of `moment` for the student; a date (not a datetime) is returned unchanged."""
    if isinstance(moment, datetime):
        return to_local(moment, zone).date()
    return moment


def week_start(day: date) -> date:
    """Monday of the ISO week holding `day`."""
    return day - timedelta(days=day.weekday())


def iso_week(day: date) -> str:
    """'YYYY-Www' of the ISO week holding `day` (the key of week_mode_set)."""
    year, week, _ = day.isocalendar()
    return f'{year:04d}-W{week:02d}'


def parse_day(value: object, zone: Zone | None = None) -> date | None:
    """Local day of an ISO text: 'YYYY-MM-DD' as written, or a timestamp ('…T…', offset or 'Z'; naive
    = UTC) converted to the local zone; None when it is neither."""
    text = str(value or '').strip()
    if not text:
        return None
    try:
        if len(text) == 10:
            return date.fromisoformat(text)
        if text.endswith('Z'):
            text = text[:-1] + '+00:00'
        return local_day(datetime.fromisoformat(text), zone)
    except ValueError:
        return None


def _suffix(zone: Zone) -> str:
    return ' UTC' if zone.is_utc else ''


def format_day(moment: datetime | date, zone: Zone | None = None) -> str:
    """'dd/mm/yyyy' of the local day of `moment`."""
    return f'{local_day(moment, zone):%d/%m/%Y}'


def format_time(moment: datetime, zone: Zone | None = None) -> str:
    """'HH:MM' in the local zone ('HH:MM UTC' when the calendar runs in UTC)."""
    found = _zone(zone)
    return f'{to_local(moment, found):%H:%M}{_suffix(found)}'


def format_datetime(moment: datetime, zone: Zone | None = None) -> str:
    """'dd/mm/yyyy à HH:MM' in the local zone ('… UTC' when the calendar runs in UTC)."""
    found = _zone(zone)
    local = to_local(moment, found)
    return f'{local:%d/%m/%Y} à {local:%H:%M}{_suffix(found)}'


__all__ = [
    'DAY_NAMES', 'DEFAULT_ZONE', 'SETTING', 'UTC_NAME', 'Zone', 'configure', 'current', 'format_datetime',
    'format_day', 'format_time', 'iso_week', 'load_zone', 'local_day', 'parse_day', 'to_local', 'week_start',
]
