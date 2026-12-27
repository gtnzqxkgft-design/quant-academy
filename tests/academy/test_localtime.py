from __future__ import annotations

# The student's local calendar (review M10, SPEC §0 "Time", engine/localtime.py, setting QA_TZ):
#
# - a timestamp at 23:30 UTC on a winter Sunday is Monday 00:30 in Paris: the planner shows Monday's
#   plan, the time logged that night lands on Monday and in Monday's week, week totals and the weekly
#   mode follow the local ISO week, dates and times are shown in the local zone;
# - the day boundary moves with daylight saving time (23:00 UTC in winter, 22:00 UTC in summer; the
#   transition Sundays last 23 and 25 hours);
# - no decision depends on the zone: the same log reduced under Paris, UTC or any other zone gives
#   the same statuses, gates, debts and attempts (the cumulative schedule stays anchored at the
#   enrolment day 00:00 UTC, debts age in elapsed 24-hour days);
# - when the zone cannot be loaded (time-zone database missing, as on Windows without tzdata, or an
#   unknown name) the calendar falls back to UTC with a visible warning: `doctor` and the app say so.

import json
import sys
import zoneinfo
from collections.abc import Iterator
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest
from mastery_kit import T0, Log, enrolled, hours

from academy import paths
from academy.engine import brief, dashboard, localtime, mastery, planner, rules
from academy.store import events as ev
from academy.store.store import SETTING_NAMES, open_store, read_settings

FIXTURE_CONTENT = Path(__file__).resolve().parent / 'fixtures' / 'content'
UTC = timezone.utc
# 2026-01-11 is a Sunday (T0 = Monday 2026-01-05 08:00 UTC, the kit's enrolment day).
SUNDAY_NIGHT = datetime(2026, 1, 11, 23, 30, tzinfo=UTC)          # Monday 12/01 00:30 in Paris (UTC+1)
MONDAY_MORNING = datetime(2026, 1, 12, 8, 0, tzinfo=UTC)


def paris() -> localtime.Zone:
    zone = localtime.load_zone('Europe/Paris')
    assert not zone.fallback, zone.warning
    return zone


def use_zone(monkeypatch: pytest.MonkeyPatch, name: str) -> localtime.Zone:
    """Make `name` the zone of the process for one test (the conftest resets it afterwards)."""
    zone = localtime.load_zone(name)
    monkeypatch.setattr(localtime, '_CURRENT', zone)
    return zone


def diagnosed() -> Log:
    log = enrolled()
    log.take('DIAG-MATH', T0 + timedelta(minutes=5), minutes=10)
    return log


def time_event(at: datetime, jour: str, seconds: int, module_id: str | None = 'MATH-101') -> ev.Event:
    return ev.new_event('time_logged', payload={'activite': 'lecon', 'secondes': seconds, 'source': 'declare',
                                                'jour': jour}, now=at, event_id=ev.new_event_id(), module_id=module_id)


# =================================================================================================
# The setting and the helpers
# =================================================================================================

def test_default_zone_is_paris_and_qa_tz_is_read_with_the_other_settings(monkeypatch: pytest.MonkeyPatch) -> None:
    assert localtime.DEFAULT_ZONE == 'Europe/Paris' and localtime.SETTING == 'QA_TZ'
    assert localtime.current().name == 'Europe/Paris' and not localtime.current().fallback
    assert 'QA_TZ' in SETTING_NAMES
    assert read_settings({'QA_TZ': ' America/New_York '}, use_dotenv=False)['QA_TZ'] == 'America/New_York'
    monkeypatch.setenv('QA_TZ', 'Asia/Tokyo')
    assert read_settings(None, use_dotenv=False)['QA_TZ'] == 'Asia/Tokyo'
    assert read_settings({'QA_TZ': 'UTC'}, use_dotenv=False)['QA_TZ'] == 'UTC'       # secrets first
    zone = localtime.configure('Asia/Tokyo')
    assert localtime.current() is zone and zone.name == 'Asia/Tokyo'
    assert localtime.configure('').name == 'Europe/Paris'                             # blank = default
    assert localtime.configure(None).name == 'Europe/Paris'


def test_streamlit_secrets_carry_qa_tz(monkeypatch: pytest.MonkeyPatch) -> None:
    pytest.importorskip('streamlit')
    from academy.store import store
    from academy.ui import state

    monkeypatch.setattr(store, '_load_dotenv', lambda: None)
    monkeypatch.setattr(state, 'st', SimpleNamespace(secrets={'QA_TZ': 'Europe/Berlin'}))
    assert state.read_secrets()['QA_TZ'] == 'Europe/Berlin'


def test_sunday_2330_utc_in_winter_is_monday_0030_in_paris() -> None:
    zone = paris()
    assert SUNDAY_NIGHT.weekday() == 6
    local = localtime.to_local(SUNDAY_NIGHT, zone)
    assert (local.year, local.month, local.day, local.hour, local.minute) == (2026, 1, 12, 0, 30)
    assert localtime.local_day(SUNDAY_NIGHT, zone) == date(2026, 1, 12)
    assert localtime.local_day(SUNDAY_NIGHT, zone).weekday() == 0
    assert localtime.week_start(localtime.local_day(SUNDAY_NIGHT, zone)) == date(2026, 1, 12)
    assert localtime.iso_week(localtime.local_day(SUNDAY_NIGHT, zone)) == '2026-W03'
    assert localtime.format_day(SUNDAY_NIGHT, zone) == '12/01/2026'
    assert localtime.format_datetime(SUNDAY_NIGHT, zone) == '12/01/2026 à 00:30'
    assert localtime.format_time(SUNDAY_NIGHT, zone) == '00:30'
    utc = localtime.load_zone('UTC')
    assert localtime.local_day(SUNDAY_NIGHT, utc) == date(2026, 1, 11)
    assert localtime.iso_week(localtime.local_day(SUNDAY_NIGHT, utc)) == '2026-W02'
    assert localtime.format_datetime(SUNDAY_NIGHT, utc) == '11/01/2026 à 23:30 UTC'
    # a date is a calendar day already; a naive datetime is read as UTC
    assert localtime.local_day(date(2026, 1, 11), zone) == date(2026, 1, 11)
    assert localtime.local_day(SUNDAY_NIGHT.replace(tzinfo=None), zone) == date(2026, 1, 12)


@pytest.mark.parametrize('moment, shown, weekday', [
    # spring forward, Sunday 29 March 2026: 02:00 CET -> 03:00 CEST at 01:00 UTC
    (datetime(2026, 3, 28, 22, 59, tzinfo=UTC), '28/03/2026 à 23:59', 5),
    (datetime(2026, 3, 28, 23, 0, tzinfo=UTC), '29/03/2026 à 00:00', 6),
    (datetime(2026, 3, 29, 0, 59, tzinfo=UTC), '29/03/2026 à 01:59', 6),
    (datetime(2026, 3, 29, 1, 0, tzinfo=UTC), '29/03/2026 à 03:00', 6),
    (datetime(2026, 3, 29, 21, 59, tzinfo=UTC), '29/03/2026 à 23:59', 6),
    (datetime(2026, 3, 29, 22, 0, tzinfo=UTC), '30/03/2026 à 00:00', 0),     # summer: the day starts at 22:00 UTC
    # fall back, Sunday 25 October 2026: 03:00 CEST -> 02:00 CET at 01:00 UTC
    (datetime(2026, 10, 24, 21, 59, tzinfo=UTC), '24/10/2026 à 23:59', 5),
    (datetime(2026, 10, 24, 22, 0, tzinfo=UTC), '25/10/2026 à 00:00', 6),
    (datetime(2026, 10, 25, 0, 59, tzinfo=UTC), '25/10/2026 à 02:59', 6),
    (datetime(2026, 10, 25, 1, 0, tzinfo=UTC), '25/10/2026 à 02:00', 6),     # the repeated hour
    (datetime(2026, 10, 25, 22, 59, tzinfo=UTC), '25/10/2026 à 23:59', 6),
    (datetime(2026, 10, 25, 23, 0, tzinfo=UTC), '26/10/2026 à 00:00', 0),    # winter: the day starts at 23:00 UTC
])
def test_daylight_saving_transitions_move_the_day_boundary(moment: datetime, shown: str, weekday: int) -> None:
    zone = paris()
    assert localtime.format_datetime(moment, zone) == shown
    assert localtime.local_day(moment, zone).weekday() == weekday


def test_transition_sundays_last_23_and_25_hours() -> None:
    zone = paris()

    def hours_of(day: date) -> int:
        start = datetime(day.year, day.month, day.day, tzinfo=UTC) - timedelta(hours=4)
        return sum(1 for k in range(32) if localtime.local_day(start + timedelta(hours=k), zone) == day)

    assert hours_of(date(2026, 3, 29)) == 23
    assert hours_of(date(2026, 10, 25)) == 25
    assert hours_of(date(2026, 1, 11)) == 24


def test_iso_texts_are_read_as_local_days() -> None:
    zone = paris()
    assert localtime.parse_day('2026-01-11', zone) == date(2026, 1, 11)                    # a day stays a day
    assert localtime.parse_day('2026-01-11T23:30:00+00:00', zone) == date(2026, 1, 12)
    assert localtime.parse_day('2026-01-11T23:30:00.000000Z', zone) == date(2026, 1, 12)
    assert localtime.parse_day('2026-01-11T23:30:00', zone) == date(2026, 1, 12)          # naive = UTC
    assert localtime.parse_day('', zone) is None and localtime.parse_day('hier', zone) is None
    assert brief._day('2026-01-11T23:30:00+00:00') == '12/01/2026'                        # brief (snapshot dates)


def test_sentinel_datetimes_do_not_overflow() -> None:
    zone = paris()
    assert localtime.to_local(datetime.max.replace(tzinfo=UTC), zone).year == 9999
    assert localtime.to_local(datetime.min.replace(tzinfo=UTC), zone).year == 1


# =================================================================================================
# Planner, week totals, weekly mode, calendar, displays
# =================================================================================================

def test_planner_shows_monday_at_0030_in_paris(monkeypatch: pytest.MonkeyPatch) -> None:
    log = diagnosed()
    use_zone(monkeypatch, 'Europe/Paris')
    night = planner.next_action(log.c, mastery.reduce(log.events, log.c, SUNDAY_NIGHT), SUNDAY_NIGHT)
    morning = planner.next_action(log.c, mastery.reduce(log.events, log.c, MONDAY_MORNING), MONDAY_MORNING)
    assert night.kind != 'repos'
    assert (night.kind, night.titre, night.piste) == (morning.kind, morning.titre, morning.piste)
    plan = planner.session_plan(log.c, mastery.reduce(log.events, log.c, SUNDAY_NIGHT), SUNDAY_NIGHT)
    assert [a.kind for a in plan] != ['repos']
    assert sum(a.duree_min for a in plan) == rules.SESSION_MINUTES
    # the same instant read in UTC is still Sunday: rest
    use_zone(monkeypatch, 'UTC')
    sunday = planner.next_action(log.c, mastery.reduce(log.events, log.c, SUNDAY_NIGHT), SUNDAY_NIGHT)
    assert sunday.kind == 'repos'


@pytest.mark.parametrize('moment, rest', [
    (datetime(2026, 3, 28, 22, 30, tzinfo=UTC), False),    # Saturday 23:30 CET
    (datetime(2026, 3, 28, 23, 30, tzinfo=UTC), True),     # Sunday 00:30 CET
    (datetime(2026, 3, 29, 21, 30, tzinfo=UTC), True),     # Sunday 23:30 CEST
    (datetime(2026, 3, 29, 22, 30, tzinfo=UTC), False),    # Monday 00:30 CEST
    (datetime(2026, 10, 24, 21, 30, tzinfo=UTC), False),   # Saturday 23:30 CEST
    (datetime(2026, 10, 24, 22, 30, tzinfo=UTC), True),    # Sunday 00:30 CEST
    (datetime(2026, 10, 25, 22, 30, tzinfo=UTC), True),    # Sunday 23:30 CET
    (datetime(2026, 10, 25, 23, 30, tzinfo=UTC), False),   # Monday 00:30 CET
])
def test_planner_follows_the_paris_day_across_daylight_saving(monkeypatch: pytest.MonkeyPatch, moment: datetime,
                                                                rest: bool) -> None:
    log = diagnosed()
    use_zone(monkeypatch, 'Europe/Paris')
    action = planner.next_action(log.c, mastery.reduce(log.events, log.c, moment), moment)
    assert (action.kind == 'repos') is rest, action


def test_week_totals_and_weekly_mode_follow_the_local_week(monkeypatch: pytest.MonkeyPatch) -> None:
    log = diagnosed()
    log.week_mode(T0 + hours(1), '2026-W03', 10)                         # the week of Monday 12/01
    # one hour logged at 23:00 UTC on Sunday 11/01: Monday 12/01 00:00 in Paris, as the app now writes it
    log.events.append(time_event(datetime(2026, 1, 11, 23, 0, tzinfo=UTC), '2026-01-12', 3600))
    log.events.append(time_event(datetime(2026, 1, 11, 20, 0, tzinfo=UTC), '2026-01-11', 1800))   # Sunday evening
    use_zone(monkeypatch, 'Europe/Paris')
    state = mastery.reduce(log.events, log.c, SUNDAY_NIGHT)
    snap = dashboard.snapshot(log.c, state, SUNDAY_NIGHT)
    assert snap['temps_semaine']['maths']['fait_h'] == 1.0               # week of Monday 12/01
    assert snap['mode_hebdo'] == 10
    assert snap['temps_semaine'][rules.PROJECT_TRACK]['objectif_h'] == (
        dashboard.week_targets(10)[rules.PROJECT_TRACK])
    monday = date(2026, 1, 12)
    assert planner.day_minutes(state, localtime.local_day(SUNDAY_NIGHT)) == planner.day_minutes(state, monday)
    # read in UTC, the same instant is in the week of Monday 05/01 (12-hour mode, Sunday's half hour)
    use_zone(monkeypatch, 'UTC')
    state = mastery.reduce(log.events, log.c, SUNDAY_NIGHT)
    snap = dashboard.snapshot(log.c, state, SUNDAY_NIGHT)
    assert snap['temps_semaine']['maths']['fait_h'] == 0.5
    assert snap['mode_hebdo'] == 12


def test_calendar_position_counts_months_from_the_local_day(monkeypatch: pytest.MonkeyPatch) -> None:
    log = enrolled()                                                     # enrolment 05/01/2026
    moment = datetime(2026, 2, 4, 23, 30, tzinfo=UTC)                    # 05/02 00:30 in Paris
    use_zone(monkeypatch, 'Europe/Paris')
    state = mastery.reduce(log.events, log.c, moment)
    assert dashboard.calendar_position(log.c, state, moment).mois_prevu == 2
    use_zone(monkeypatch, 'UTC')
    assert dashboard.calendar_position(log.c, state, moment).mois_prevu == 1


def test_dates_and_times_are_shown_in_the_local_zone() -> None:
    from academy.ui import texts as T

    assert dashboard.format_day(SUNDAY_NIGHT) == '12/01/2026'
    assert T.fmt_day(SUNDAY_NIGHT) == '12/01/2026' and T.fmt_day(None) == '—'
    assert T.fmt_dt(SUNDAY_NIGHT) == '12/01/2026 à 00:30'
    assert T.fmt_time(SUNDAY_NIGHT) == '00:30'
    assert T.fmt_iso_day('2026-01-11T23:30:00+00:00') == '12/01/2026' and T.fmt_iso_day('') == '—'
    debt = mastery.Debt('cumulatif', 'CUM-T01', None, SUNDAY_NIGHT, 3, False)
    assert 'depuis le 12/01/2026' in mastery.describe_debt(debt)


def test_report_dates_are_checked_against_the_local_day(monkeypatch: pytest.MonkeyPatch) -> None:
    log = enrolled()
    report = {'format': brief.REPORT_FORMAT, 'version': brief.REPORT_VERSION, 'date': '2026-01-13', 'module': None,
              'chapitre': None, 'notions_travaillees': ['puissances'], 'erreurs_observees': [],
              'a_retravailler': [], 'resume': 'Séance.'}
    use_zone(monkeypatch, 'Europe/Paris')                                # today is Monday 12/01: 13/01 is tomorrow
    state = mastery.reduce(log.events, log.c, SUNDAY_NIGHT)
    found = brief.parse_report(log.c, state, json.dumps(report), now=SUNDAY_NIGHT, event_id=ev.new_event_id())
    assert [e.kind for e in found] == ['tutor_report']
    use_zone(monkeypatch, 'UTC')                                         # today is Sunday 11/01: 13/01 is too late
    with pytest.raises(brief.ReportError, match="postérieure à aujourd'hui"):
        brief.parse_report(log.c, state, json.dumps(report), now=SUNDAY_NIGHT, event_id=ev.new_event_id())


# =================================================================================================
# No decision depends on the zone
# =================================================================================================

def _decisions(state: mastery.AcademyState) -> tuple[object, ...]:
    return (
        {m: (s.statut, s.validated_on, s.reeval_due, s.cooldown_until, s.confirmations, s.reeval_failures)
         for m, s in state.modules.items()},
        {key: gate.ok for key, gate in state.gates.items()},
        tuple((d.kind, d.target_id, d.due, d.overdue_days, d.blocking) for d in state.debts),
        tuple((r.attempt_id, r.decision, r.conforme, r.gate_ok) for r in state.attempts),
        {c: (s.etudie, s.compris, s.valide) for c, s in state.chapters.items()},
        tuple(state.time_log),
    )


def test_decisions_are_the_same_in_every_zone(monkeypatch: pytest.MonkeyPatch) -> None:
    log = diagnosed()
    log.validate('MATH-101', T0 + hours(1))
    validated = mastery.reduce(log.events, log.c, T0 + timedelta(days=2)).modules['MATH-101'].validated_on
    assert validated is not None
    reeval_due = validated + timedelta(days=rules.REEVAL_OFFSETS_DAYS[0])
    cumulative_due = mastery.cumulative_due(date(2026, 1, 5), 1)
    assert cumulative_due == datetime(2026, 4, 6, 0, 0, tzinfo=UTC)     # 00:00 UTC whatever the zone
    moments = [reeval_due + timedelta(minutes=k) for k in (-30, 30)]
    moments += [cumulative_due + timedelta(minutes=k) for k in (-150, -30, 30)]   # -150: 23:30 CEST the day before
    moments += [reeval_due + timedelta(days=rules.OVERDUE_BLOCK_DAYS, minutes=k) for k in (-30, 30)]
    for moment in moments:
        found = []
        for name in ('Europe/Paris', 'UTC', 'America/New_York', 'Pacific/Kiritimati'):
            use_zone(monkeypatch, name)
            found.append(_decisions(mastery.reduce(log.events, log.c, moment)))
        assert all(item == found[0] for item in found[1:]), moment
    # 30 minutes before the due instant the cumulative is not due, though it is already 06/04 in Paris
    use_zone(monkeypatch, 'Europe/Paris')
    before = mastery.reduce(log.events, log.c, cumulative_due - timedelta(minutes=30))
    assert localtime.local_day(cumulative_due - timedelta(minutes=30)) == date(2026, 4, 6)
    assert all(d.target_id != 'CUM-T01' for d in before.debts)
    after = mastery.reduce(log.events, log.c, cumulative_due + timedelta(minutes=30))
    assert any(d.target_id == 'CUM-T01' for d in after.debts)


# =================================================================================================
# Time logged by the app: `jour` is the local day
# =================================================================================================

@pytest.fixture
def fake_session(monkeypatch: pytest.MonkeyPatch) -> object:
    pytest.importorskip('streamlit')
    from academy.ui import state
    monkeypatch.setattr(state, 'st', SimpleNamespace(session_state={}, secrets={}))
    return state


def _ctx(state_module: object, tmp_data_dir: Path, log: Log, now: datetime) -> object:
    store = open_store(data_dir=tmp_data_dir, use_dotenv=False)
    reduced = mastery.reduce(log.events, log.c, now)
    return state_module.Ctx(curriculum=log.c, store=store, state=reduced, now=now,   # type: ignore[attr-defined]
                            embedded=False, route={})


def test_time_logged_after_local_midnight_lands_on_the_local_day(fake_session: object, tmp_data_dir: Path,
                                                                   monkeypatch: pytest.MonkeyPatch) -> None:
    state = fake_session
    log = diagnosed()
    log.events.append(time_event(datetime(2026, 1, 11, 23, 10, tzinfo=UTC), '2026-01-12', 600))
    use_zone(monkeypatch, 'Europe/Paris')
    ctx = _ctx(state, tmp_data_dir, log, SUNDAY_NIGHT)
    assert state.today(ctx) == date(2026, 1, 12)                                      # type: ignore[attr-defined]
    declared = state.declared_time_event(ctx, 'lecon', 30, 'MATH-101')                # type: ignore[attr-defined]
    assert declared.payload['jour'] == '2026-01-12'
    assert state.time_today(ctx) == 600                                               # type: ignore[attr-defined]
    state._clock()['buffers'] = {'exercices|MATH-101': 90.0}                          # type: ignore[attr-defined]
    state.flush_time(ctx, force=True)                                                 # type: ignore[attr-defined]
    measured = [e for e in ctx.store.load() if e.kind == 'time_logged']               # type: ignore[attr-defined]
    assert [(e.payload['jour'], e.payload['secondes'], e.payload['source']) for e in measured] == [
        ('2026-01-12', 90, 'mesure')]
    # in UTC the same instant is still Sunday
    use_zone(monkeypatch, 'UTC')
    assert state.today(ctx) == date(2026, 1, 11)                                      # type: ignore[attr-defined]
    declared = state.declared_time_event(ctx, 'lecon', 30, None)                     # type: ignore[attr-defined]
    assert declared.payload['jour'] == '2026-01-11'
    assert state.time_today(ctx) == 0                                                 # type: ignore[attr-defined]


# =================================================================================================
# Fallback to UTC
# =================================================================================================

@pytest.fixture
def no_tz_database(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    """This machine without any time-zone database: no system files, no tzdata package (Windows)."""
    # The tzdata package is installed with pandas: an earlier test may have imported tzdata.zoneinfo,
    # through which zoneinfo would still find the zones; every tzdata module is hidden, not only the top.
    for name in [name for name in sys.modules if name == 'tzdata' or name.startswith('tzdata.')]:
        monkeypatch.delitem(sys.modules, name)
    monkeypatch.setitem(sys.modules, 'tzdata', None)
    zoneinfo.reset_tzpath(to=[])
    zoneinfo.ZoneInfo.clear_cache()
    try:
        yield
    finally:
        zoneinfo.reset_tzpath()
        zoneinfo.ZoneInfo.clear_cache()


def test_missing_time_zone_database_falls_back_to_utc_with_a_warning(no_tz_database: None,
                                                                      monkeypatch: pytest.MonkeyPatch) -> None:
    with pytest.raises(zoneinfo.ZoneInfoNotFoundError):
        zoneinfo.ZoneInfo('Europe/Paris')
    zone = localtime.configure(None)
    assert zone.requested == 'Europe/Paris' and zone.name == 'UTC' and zone.fallback
    assert 'tzdata' in zone.warning and 'UTC' in zone.warning
    assert localtime.local_day(SUNDAY_NIGHT) == date(2026, 1, 11)
    assert localtime.format_datetime(SUNDAY_NIGHT) == '11/01/2026 à 23:30 UTC'
    log = diagnosed()
    action = planner.next_action(log.c, mastery.reduce(log.events, log.c, SUNDAY_NIGHT), SUNDAY_NIGHT)
    assert action.kind == 'repos'                                       # the UTC day: still Sunday
    utc = localtime.load_zone('UTC')                                    # UTC itself needs no database
    assert utc.name == 'UTC' and not utc.fallback


@pytest.mark.parametrize('name, why', [
    ('Mars/Olympus', 'nom inconnu'),
    ('Paris', 'nom inconnu'),
    ('../etc/passwd', 'nom invalide'),
])
def test_unknown_or_invalid_zone_falls_back_to_utc(name: str, why: str) -> None:
    zone = localtime.load_zone(name)
    assert zone.name == 'UTC' and zone.fallback and zone.tz is UTC
    assert f'« {name} »' in zone.warning and why in zone.warning


def test_an_injected_loader_failure_falls_back_too() -> None:
    def broken(name: str) -> object:
        raise zoneinfo.ZoneInfoNotFoundError(name)
    zone = localtime.load_zone('Europe/Paris', loader=broken)           # type: ignore[arg-type]
    assert zone.name == 'UTC' and zone.fallback


@pytest.fixture
def cli(isolated_paths: object, monkeypatch: pytest.MonkeyPatch) -> object:
    import academy.__main__ as cli_module
    from academy.store import store as store_module
    monkeypatch.setattr(store_module, '_load_dotenv', lambda: None)
    monkeypatch.setattr(paths, 'CONTENT_DIR', FIXTURE_CONTENT)
    monkeypatch.setattr(cli_module, '_secrets_files', lambda: [])
    monkeypatch.setattr(cli_module, 'DEPENDENCIES', ())
    monkeypatch.delenv('QA_DATA_DIR', raising=False)
    return cli_module


def _doctor(cli: object, capsys: pytest.CaptureFixture[str]) -> tuple[int, str]:
    code = cli.main(['doctor'])                                         # type: ignore[attr-defined]
    return code, capsys.readouterr().out


def test_doctor_reports_the_zone(cli: object, capsys: pytest.CaptureFixture[str]) -> None:
    code, out = _doctor(cli, capsys)
    assert code == 0
    assert 'Fuseau horaire' in out
    assert '[OK] fuseau horaire Europe/Paris (valeur par défaut, QA_TZ absent)' in out
    assert 'jour du planning : ' in out and 'restent en UTC' in out


def test_doctor_warns_when_the_zone_is_unknown(cli: object, monkeypatch: pytest.MonkeyPatch,
                                               capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setenv('QA_TZ', 'Mars/Olympus')
    code, out = _doctor(cli, capsys)
    assert code == 0                                                    # a warning, not an error
    assert '[ATTENTION] fuseau horaire « Mars/Olympus » inutilisable, nom inconnu' in out
    assert 'fuseau demandé : Mars/Olympus (défini par QA_TZ)' in out
    assert ' UTC (les délais' in out                                    # the planner's day, in UTC


def test_doctor_warns_when_the_time_zone_database_is_missing(cli: object, no_tz_database: None,
                                                             capsys: pytest.CaptureFixture[str]) -> None:
    code, out = _doctor(cli, capsys)
    assert code == 0
    assert '[ATTENTION] fuseau horaire « Europe/Paris » inutilisable, base des fuseaux horaires absente' in out
    assert 'python -m pip install tzdata' in out


# =================================================================================================
# The app: 'aujourdhui' and 'tableau' at 00:30 in Paris, and the fallback warning
# =================================================================================================

@pytest.fixture
def ui_env(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Path:
    pytest.importorskip('streamlit.testing.v1')
    from academy.store import store
    from academy.ui import state

    data = tmp_path / 'data'
    data.mkdir()
    monkeypatch.setattr(paths, 'DATA_DIR', data)
    monkeypatch.setattr(paths, 'CONTENT_DIR', FIXTURE_CONTENT)
    monkeypatch.setattr(store, '_load_dotenv', lambda: None)
    monkeypatch.delenv('QA_DATA_DIR', raising=False)

    class Frozen(datetime):
        @classmethod
        def now(cls, tz=None):                                          # type: ignore[override]
            return SUNDAY_NIGHT.astimezone(tz) if tz is not None else SUNDAY_NIGHT.replace(tzinfo=None)

    monkeypatch.setattr(state, 'datetime', Frozen)                      # get_ctx reads the clock here
    enrolment = ev.new_event('enrollment_started', payload={'date': '2026-01-05', 'mode_hebdo': 12}, now=T0,
                             event_id=ev.enrollment_event_id())
    open_store(data_dir=data, use_dotenv=False).append([enrolment])
    return data


def _app(**route: str) -> object:
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_file(str(Path(paths.ROOT) / 'quant_academy.py'), default_timeout=60)
    for key, value in route.items():
        app.query_params[key] = value
    app.run()
    assert not app.exception, [str(e.value) for e in app.exception]
    return app


def _app_texts(**route: str) -> str:
    app = _app(**route)
    parts: list[str] = []
    for kind in ('markdown', 'caption', 'subheader', 'warning'):
        parts.extend(str(element.value) for element in getattr(app, kind))
    return '\n'.join(parts)


def test_today_and_dashboard_screens_show_the_local_week(ui_env: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    texts = _app_texts(qa='aujourdhui')
    assert 'Semaine du 12/01/2026' in texts                             # Monday 12/01 00:30 in Paris
    assert 'Inscrit depuis le 05/01/2026' in texts
    assert 'inutilisable' not in texts
    assert 'Temps de la semaine du 12/01/2026' in _app_texts(qa='tableau')
    monkeypatch.setenv('QA_TZ', 'UTC')
    assert 'Semaine du 05/01/2026' in _app_texts(qa='aujourdhui')       # still Sunday 11/01 in UTC


def test_the_app_shows_the_utc_fallback(ui_env: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv('QA_TZ', 'Mars/Olympus')
    app = _app(qa='aujourdhui')
    warnings = [str(w.value) for w in app.warning]                      # type: ignore[attr-defined]
    assert any('fuseau horaire « Mars/Olympus » inutilisable' in w and 'UTC' in w for w in warnings), warnings
    assert any('Semaine du 05/01/2026' in str(m.value) for m in app.subheader)   # type: ignore[attr-defined]
