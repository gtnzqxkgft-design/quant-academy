from __future__ import annotations

# Session state, context and actions of the Quant Academy UI (SPEC §9.3).
#
# =================================================================================================
# API FOR SCREEN AUTHORS (every screen module: `def render(ctx: Ctx) -> None`, see screens/__init__.py)
# =================================================================================================
#
# Context of one rerun ------------------------------------------------------------------------------
#   Ctx                      curriculum, store, state (AcademyState), now (aware UTC, read once per
#                            rerun), embedded, route (dict of the query parameters), status (StoreStatus
#                            of this rerun), events (the event log the state was reduced from).
#   today(ctx)               the student's calendar day of ctx.now (zone QA_TZ, engine/localtime.py,
#                            configured by get_ctx): use it, never ctx.now.date() (a UTC day).
#   get_ctx(embedded)        built by render_academy; screens receive it, never build it.
#   lab_runs(ctx)            LabRun records of every lab_run event (for submit_attempt and lab screens).
#
# Routes (§9.2) ----------------------------------------------------------------------------------------
#   ROUTE_KEYS               query parameters owned by the academy: qa, m, c, s, e, x, p, plus the
#                            extras a (attempt id to display), mode and cible (professeur, from the planner)
#                            and l (lab id shown by the lab screen).
#   SCREEN_NAMES, TOP_SCREENS, AREA_OF_SCREEN, area_of(screen, route)
#   read_route()             the current route from st.query_params (unknown qa -> DEFAULT_SCREEN, 'cours').
#   set_route(screen, **p)   write the route (query params + qa_route) WITHOUT rerunning: use it in
#                            on_click / on_change callbacks (Streamlit reruns after a callback anyway).
#   go(screen, **p)          set_route then st.rerun(). Call it at top level of a screen, never inside
#                            a try block (st.rerun raises a control-flow exception).
#
# Actions ------------------------------------------------------------------------------------------------
#   pending_id(key)          event id (uuid4) reserved for the next event of an action; keys are
#                            '<action>:<target>' (ex:<item>, hint:<item>, sol:<item>, start:<assessment>,
#                            save:<attempt>, rubric:<target>, report:<nonce>, ...). Mint it while
#                            rendering the button or form of the action, use it in the handler.
#   build_events(fn)         run fn() (which builds events with the engine) and turn GateError /
#                            EventError / StoreError / ValueError into a flash; returns the events or None.
#   commit(ctx, events, pending_keys=...)
#                            append, renew the pending ids used, flush the time buffer, drop the cached
#                            state; False (with a flash) on StoreError / GateError / EventError.
#   Typical handler (outside any try):
#       events = build_events(lambda: [assessment.reveal_hint(ctx.curriculum, ctx.state, item_id, k,
#                                      ctx.now, event_id=pending_id(f'hint:{item_id}'))])
#       if events is not None and commit(ctx, events, pending_keys=[f'hint:{item_id}']):
#           go('exercices', m=..., x=item_id)
#
# Messages and drafts ----------------------------------------------------------------------------------------
#   flash(level, text) / show_flash()       one-shot message shown after the next rerun
#                                           (level: 'success' | 'info' | 'warning' | 'error').
#   feedback_set(key, value) / feedback_get(key)   per-screen feedback kept across reruns (qa_feedback).
#   draft_key(nonce, item_id, part_id), draft_get(key, default), draft_set(key, value)   (qa_drafts)
#   confirm_get() / confirm_set(value | None)        the pending confirmation (qa_confirm)
#   widget_key(screen, name, ident, nonce='0')       'qa_w_<screen>_<name>_<id>_<nonce>'
#
# Time ----------------------------------------------------------------------------------------------------------------
#   tick(ctx, activite, module_id)   called by render_academy once per rerun with the activity of the
#                                    routed screen (ACTIVITY_OF_SCREEN); screens do not call it.
#   time_today(ctx)                  seconds logged today (local day, all sources) from ctx.state.time_log.
#
# Session-state keys (all prefixed qa_): those of §9.3, plus the extras qa_events (event log of
# the cached state), qa_status (StoreStatus of the cached state), qa_feedback (dict), qa_hashes.
#
# Extra (deviation, documented): the environment variable QA_DATA_DIR, when set, replaces
# paths.DATA_DIR as the directory of the local log (used to run a scratch server without touching
# the real progress file).

import os
import time
import uuid
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path

import streamlit as st

from academy import paths
from academy.engine import content, localtime, mastery, rules
from academy.engine.assessment import GateError
from academy.engine.grading import LabRun
from academy.engine.model import Curriculum, RawAnswer
from academy.store import events as ev
from academy.store.backends import StoreError
from academy.store.events import Event, EventError
from academy.store.store import SETTING_NAMES, ProgressStore, StoreStatus, open_store, read_settings
from academy.ui import texts

ROUTE_KEYS: tuple[str, ...] = ('qa', 'm', 'c', 's', 'e', 'x', 'p', 'a', 'mode', 'cible', 'l')
SCREEN_NAMES: tuple[str, ...] = ('cours', 'aujourdhui', 'cursus', 'module', 'chapitre', 'exercices', 'evaluation',
                                 'lab', 'projets', 'tableau', 'professeur', 'sauvegarde')
TOP_SCREENS: tuple[str, ...] = ('cours', 'aujourdhui', 'cursus', 'tableau', 'professeur', 'sauvegarde')
# The reading library opens first: a lesson needs nothing before it (DECISIONS.md item 5).
DEFAULT_SCREEN = 'cours'
# Top-navigation area highlighted for each screen (lessons and their exercises belong to Cours, the
# other drill-down screens to Cursus).
AREA_OF_SCREEN: Mapping[str, str] = {
    'cours': 'cours', 'aujourdhui': 'aujourdhui', 'cursus': 'cursus', 'module': 'cursus', 'chapitre': 'cours',
    'exercices': 'cours', 'evaluation': 'cursus', 'lab': 'cursus', 'projets': 'cursus',
    'tableau': 'tableau', 'professeur': 'professeur', 'sauvegarde': 'sauvegarde',
}


def area_of(screen: str, route: Mapping[str, str]) -> str:
    """Top-navigation area of a screen for this route: a quiz, a chapter diagnostic or exercises of a
    chapter (route 'c') belong to Cours, like the lesson they come from; module-level exercises and
    papers belong to Cursus."""
    if screen in ('evaluation', 'exercices'):
        return 'cours' if route.get('c') else 'cursus'
    return AREA_OF_SCREEN.get(screen, DEFAULT_SCREEN)


# Activity credited by tick() for the time spent on a screen (None: not credited).
ACTIVITY_OF_SCREEN: Mapping[str, str | None] = {
    'cours': None, 'aujourdhui': None, 'cursus': None, 'module': None, 'chapitre': 'lecon', 'exercices': 'exercices',
    'evaluation': 'evaluation', 'lab': 'lab', 'projets': 'projet', 'tableau': None,
    'professeur': 'revision', 'sauvegarde': None,
}
FLASH_LEVELS: tuple[str, ...] = ('success', 'info', 'warning', 'error')
DATA_DIR_ENV = 'QA_DATA_DIR'


class StartupError(Exception):
    """The academy cannot start (content or local store unreadable); .message is French."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


@dataclass
class Ctx:
    curriculum: Curriculum
    store: ProgressStore
    state: mastery.AcademyState
    now: datetime
    embedded: bool
    route: dict[str, str]
    status: StoreStatus | None = None          # extra: store status of this rerun
    events: tuple[Event, ...] = ()             # extra: the log the state was reduced from


# --- Secrets and resources -------------------------------------------------------------------------

def read_secrets() -> dict[str, str]:
    """SUPABASE_URL, SUPABASE_KEY, QA_PASSCODE, QA_LOCAL_DURABLE, QA_TZ (store.SETTING_NAMES) from
    st.secrets, else os.environ (and <ROOT>/.env); catches Exception only (no secrets file is the
    normal local case)."""
    found: dict[str, object] = {}
    try:
        secrets = st.secrets
        for name in SETTING_NAMES:
            try:
                value = secrets.get(name)
            except Exception:
                value = None
            if value is not None:
                found[name] = value             # raw: read_settings turns a TOML true into '1'
    except Exception:
        found = {}
    return read_settings(found)


def data_dir() -> Path:
    """Directory of the local log: $QA_DATA_DIR when set, else paths.DATA_DIR (read at call time)."""
    override = os.environ.get(DATA_DIR_ENV, '').strip()
    return Path(override) if override else Path(paths.DATA_DIR)


# Streamlit unloads every module of the repository when one of its .py files changes (a git pull
# while the app runs, a redeploy that updates the files in place). The cached curriculum and store
# would then hold instances of the OLD classes, which the reloaded reducer does not recognise: the
# state silently read as empty ("M'inscrire" again, every result "non tenté"). The identity of the
# classes in use is part of both cache keys, so a reload builds both again.
_CODE: tuple[int, ...] = (id(Curriculum), id(ProgressStore), id(Event))


@st.cache_resource(show_spinner=False, max_entries=4)
def _curriculum(root: str, mtime: float, code: tuple[int, ...]) -> Curriculum:
    """The curriculum of `root`, reloaded when content.content_mtime or the code changes."""
    del mtime, code   # cache key only
    return content.load_curriculum(Path(root))


@st.cache_resource(show_spinner=False, max_entries=8)
def _store(directory: str, settings: tuple[tuple[str, str], ...], code: tuple[int, ...]) -> ProgressStore:
    """One store per (data directory, settings, loaded code) for the whole process."""
    del code   # cache key only
    return open_store(dict(settings), data_dir=Path(directory), use_dotenv=False)


def load_curriculum() -> Curriculum:
    """The cached curriculum (StartupError when the content cannot be loaded)."""
    root = Path(paths.CONTENT_DIR)
    try:
        mtime = content.content_mtime(root)
        return _curriculum(str(root), mtime, _CODE)
    except Exception as exc:
        raise StartupError(f'contenu illisible : {exc}') from exc


def load_store(settings: Mapping[str, str]) -> ProgressStore:
    """The cached store for these settings (StartupError when no local log can be opened)."""
    try:
        return _store(str(data_dir()), tuple(sorted(settings.items())), _CODE)
    except StoreError as exc:
        raise StartupError(texts.STORE_OPEN_FAILED.format(error=exc.message)) from exc
    except Exception as exc:
        raise StartupError(texts.STORE_OPEN_FAILED.format(error=exc)) from exc


# --- Routes ------------------------------------------------------------------------------------------

def _clean_route(raw: Mapping[str, object]) -> dict[str, str]:
    route: dict[str, str] = {}
    for key in ROUTE_KEYS:
        value = raw.get(key)
        if isinstance(value, (list, tuple)):
            value = value[-1] if value else None
        if isinstance(value, str) and value.strip():
            route[key] = value.strip()
    if route.get('qa') not in SCREEN_NAMES:
        return {'qa': DEFAULT_SCREEN}
    return route


def read_route() -> dict[str, str]:
    """Current route from st.query_params; an unknown or missing qa falls back to DEFAULT_SCREEN ('cours')."""
    try:
        raw = {key: st.query_params.get_all(key) for key in ROUTE_KEYS if key in st.query_params}
    except Exception:
        raw = {}
    route = _clean_route(raw)
    st.session_state['qa_route'] = dict(route)
    return route


def set_route(screen: str, **params: str | None) -> None:
    """Write the route into the query parameters and qa_route (no rerun: safe in callbacks)."""
    route = _clean_route({'qa': screen, **{k: v for k, v in params.items() if v}})
    try:
        for key in ROUTE_KEYS:
            if key in st.query_params and key not in route:
                del st.query_params[key]
        for key, value in route.items():
            if st.query_params.get(key) != value:
                st.query_params[key] = value
    except Exception:
        pass
    st.session_state['qa_route'] = dict(route)
    confirm_set(None)


def go(screen: str, **params: str | None) -> None:
    """Set the route and the query parameters, then st.rerun() (never call it inside a try)."""
    set_route(screen, **params)
    st.rerun()


# --- Pending ids, flash, drafts, feedback ------------------------------------------------------------

def _pending() -> dict[str, str]:
    return st.session_state.setdefault('qa_pending', {})


def pending_id(key: str) -> str:
    """Return the event id reserved for an action, minting a uuid4 if none."""
    pending = _pending()
    if key not in pending:
        pending[key] = ev.new_event_id()
    return pending[key]


def renew_pending(keys: Sequence[str]) -> None:
    """Forget the ids of these actions (the next pending_id mints fresh ones)."""
    pending = _pending()
    for key in keys:
        pending.pop(key, None)


def flash(level: str, text: str) -> None:
    """One-shot message shown at the top of the next rerun."""
    st.session_state['qa_flash'] = (level if level in FLASH_LEVELS else 'info', str(text))


def show_flash() -> None:
    """Display and clear the pending flash message."""
    found = st.session_state.pop('qa_flash', None)
    if not found:
        return
    level, text = found
    {'success': st.success, 'info': st.info, 'warning': st.warning, 'error': st.error}.get(level, st.info)(text)


def feedback_set(key: str, value: object) -> None:
    st.session_state.setdefault('qa_feedback', {})[key] = value


def feedback_get(key: str, default: object = None) -> object:
    return st.session_state.setdefault('qa_feedback', {}).get(key, default)


def feedback_pop(key: str, default: object = None) -> object:
    return st.session_state.setdefault('qa_feedback', {}).pop(key, default)


def draft_key(nonce: str, item_id: str, part_id: str) -> str:
    """'<exercise cycle or attempt>|<item>|<part>' (§9.3 qa_drafts)."""
    return f'{nonce}|{item_id}|{part_id}'


def draft_get(key: str, default: RawAnswer | None = None) -> RawAnswer | None:
    value = st.session_state.setdefault('qa_drafts', {}).get(key, default)
    if isinstance(value, list):
        return tuple(int(x) for x in value)
    return value


def draft_set(key: str, value: RawAnswer | None) -> None:
    stored: object = list(value) if isinstance(value, tuple) else value
    st.session_state.setdefault('qa_drafts', {})[key] = stored


def confirm_get() -> str | None:
    value = st.session_state.get('qa_confirm')
    return value if isinstance(value, str) else None


def confirm_set(value: str | None) -> None:
    st.session_state['qa_confirm'] = value


def widget_key(screen: str, name: str, ident: str, nonce: object = '0') -> str:
    """Widget key 'qa_w_<screen>_<name>_<id>_<nonce>' (a new nonce gives an empty widget)."""
    return f'qa_w_{screen}_{name}_{ident}_{nonce}'


# --- Context -------------------------------------------------------------------------------------------

def _minute(moment: datetime) -> str:
    return moment.strftime('%Y-%m-%dT%H:%M')


def _content_hashes(curriculum: Curriculum, events: Sequence[Event]) -> dict[str, str]:
    """assessment id -> current content hash, for the assessments that have an attempt in the log."""
    found: dict[str, str] = {}
    for event in events:
        if event.kind != 'attempt_started' or not event.ref_id or event.ref_id in found:
            continue
        try:
            found[event.ref_id] = content.content_hash(curriculum, event.ref_id)
        except Exception:
            continue
    return found


def _periodic_sync(store: ProgressStore) -> None:
    if store.remote is None:
        return
    store.sync()     # never raises; the store applies its own interval and breaker
    st.session_state['qa_last_sync'] = time.time()


def get_ctx(embedded: bool) -> Ctx:
    """Build the context of this rerun: resources, one 'now', periodic sync, state cached on qa_state_key.
    Raises StartupError when the content or the local store cannot be opened."""
    now = datetime.now(timezone.utc)
    st.session_state['qa_now'] = now
    route = read_route()
    curriculum = load_curriculum()
    settings = read_secrets()
    localtime.configure(settings.get(localtime.SETTING))      # the student's calendar (review M10)
    store = load_store({name: value for name, value in settings.items() if name != localtime.SETTING})
    _periodic_sync(store)
    try:
        status = store.status()
        version = store.version()
    except Exception as exc:
        raise StartupError(texts.STORE_OPEN_FAILED.format(error=exc)) from exc
    try:
        mtime = content.content_mtime(Path(paths.CONTENT_DIR))
    except Exception:
        mtime = 0.0
    key = (version, status.complete, status.durable, status.writable, mtime, _minute(now),
           str(curriculum.root), id(store))
    cached = st.session_state.get('qa_state')
    if st.session_state.get('qa_state_key') != key or cached is None:
        try:
            events = tuple(store.load())
        except Exception as exc:
            raise StartupError(texts.STORE_OPEN_FAILED.format(error=exc)) from exc
        state = mastery.reduce(events, curriculum, now, complete=status.complete, durable=status.durable,
                               writable=status.writable, content_hashes=_content_hashes(curriculum, events))
        st.session_state['qa_state'] = state
        st.session_state['qa_events'] = events
        st.session_state['qa_state_key'] = key
        cached = state
    st.session_state['qa_status'] = status
    return Ctx(curriculum=curriculum, store=store, state=cached, now=now, embedded=embedded, route=route,
               status=status, events=tuple(st.session_state.get('qa_events', ())))


def today(ctx: Ctx) -> date:
    """The student's calendar day of ctx.now (localtime.local_day; zone QA_TZ)."""
    return localtime.local_day(ctx.now)


def drop_state() -> None:
    """Forget the cached state (the next get_ctx reduces the log again)."""
    st.session_state.pop('qa_state_key', None)
    st.session_state.pop('qa_state', None)


def lab_runs(ctx: Ctx) -> tuple[LabRun, ...]:
    """LabRun records of the lab_run events of the log (malformed ones skipped)."""
    runs: list[LabRun] = []
    for event in ctx.events:
        if event.kind != 'lab_run' or not event.ref_id:
            continue
        try:
            runs.append(LabRun(event_id=event.event_id, lab_id=event.ref_id,
                               passed=int(event.payload.get('passed', 0)), total=int(event.payload.get('total', 0)),
                               ts=ev.parse_ts(event.ts), source_sha256=str(event.payload.get('source_sha256', ''))))
        except Exception:
            continue
    return tuple(runs)


# --- Actions -------------------------------------------------------------------------------------------

def build_events(builder: Callable[[], Sequence[Event] | Event | None]) -> list[Event] | None:
    """Run an engine builder; GateError, EventError, StoreError and ValueError become a flash (None)."""
    try:
        built = builder()
    except GateError as exc:
        flash('warning', texts.ACTION_FAILED.format(reason=exc.message))
        return None
    except (EventError, StoreError, ValueError) as exc:
        flash('error', texts.ACTION_FAILED.format(reason=getattr(exc, 'message', None) or exc))
        return None
    if built is None:
        return []
    if isinstance(built, Event):
        return [built]
    return [event for event in built if event is not None]


def commit(ctx: Ctx, events: Sequence[Event], *, pending_keys: Sequence[str] = (), restamp: bool = True) -> bool:
    """Append events, renew the pending ids used, flush the time buffer, drop the cached state;
    on StoreError or GateError (or EventError) set a flash and return False.

    The batch is re-stamped now + i microseconds (creation order = reducer order); pass
    restamp=False for events whose ts is a fact (a lab_run read from a receipt)."""
    batch = [event for event in events if event is not None]
    if batch:
        try:
            result = ctx.store.append(ev.stamp_batch(batch, ctx.now) if restamp else tuple(batch))
        except StoreError as exc:
            flash('error', texts.ACTION_FAILED.format(reason=exc.message))
            return False
        except (GateError, EventError) as exc:
            flash('error', texts.ACTION_FAILED.format(reason=getattr(exc, 'message', None) or exc))
            return False
        if result.conflicts:
            flash('warning', texts.BANNER_CONFLICTS.format(n=len(result.conflicts)))
    renew_pending(pending_keys)
    flush_time(ctx, force=True)
    drop_state()
    return True


# --- Time (§9.3 tick) ----------------------------------------------------------------------------------

def _clock() -> dict:
    clock = st.session_state.get('qa_clock')
    if not isinstance(clock, dict):
        clock = {'last_ts': None, 'activite': None, 'module_id': None, 'buffer_s': 0.0,
                 'last_flush': time.time(), 'buffers': {}}
        st.session_state['qa_clock'] = clock
    clock.setdefault('buffers', {})
    return clock


def tick(ctx: Ctx, activite: str | None, module_id: str | None) -> None:
    """Credit min(gap since last tick, 600 s) to the current activity; flush one time_logged per 300 s.

    The gap since the previous tick is credited to the activity of the previous tick (what the student
    was doing during the gap); a screen without activity (None) credits nothing afterwards. Buckets
    are kept per (activity, module) in qa_clock['buffers']; buffer_s is their sum."""
    clock = _clock()
    now_s = time.time()
    previous = clock.get('activite')
    if clock.get('last_ts') is not None and previous:
        gap = max(0.0, min(now_s - float(clock['last_ts']), float(rules.TIME_GAP_CAP_S)))
        bucket = f"{previous}|{clock.get('module_id') or ''}"
        clock['buffers'][bucket] = clock['buffers'].get(bucket, 0.0) + gap
    clock['last_ts'] = now_s
    clock['activite'] = activite
    clock['module_id'] = module_id
    clock['buffer_s'] = float(sum(clock['buffers'].values()))
    if now_s - float(clock.get('last_flush') or 0.0) >= rules.TIME_FLUSH_S:
        flush_time(ctx)


def flush_time(ctx: Ctx, *, force: bool = False) -> None:
    """Write the buffered seconds as time_logged events (source 'mesure'); buckets under one second
    stay buffered; nothing is written on a read-only store (the buffer is dropped)."""
    clock = _clock()
    now_s = time.time()
    if not force and now_s - float(clock.get('last_flush') or 0.0) < rules.TIME_FLUSH_S:
        return
    clock['last_flush'] = now_s
    buffers: dict[str, float] = clock['buffers']
    if not buffers:
        return
    if not ctx.store.writable:
        buffers.clear()
        clock['buffer_s'] = 0.0
        return
    day = today(ctx).isoformat()        # the student's local day, the one the planner shows (review M10)
    built: list[Event] = []
    kept: dict[str, float] = {}
    for bucket, seconds in buffers.items():
        activite, _sep, module_id = bucket.partition('|')
        whole = int(min(seconds, rules.MAX_TIME_EVENT_S))
        if whole < 1:
            kept[bucket] = seconds
            continue
        try:
            built.append(ev.new_event('time_logged', now=ctx.now, event_id=ev.new_event_id(),
                                      module_id=module_id or None, ref_id=None,
                                      payload={'activite': activite, 'secondes': whole, 'source': 'mesure',
                                               'jour': day}))
        except EventError:
            continue
    if built:
        try:
            ctx.store.append(ev.stamp_batch(built, datetime.now(timezone.utc)))
        except Exception as exc:
            st.session_state['qa_time_error'] = texts.TIME_FLUSH_FAILED.format(reason=getattr(exc, 'message', exc))
            return
        drop_state()
    clock['buffers'] = kept
    clock['buffer_s'] = float(sum(kept.values()))


def declared_time_event(ctx: Ctx, activite: str, minutes: int, module_id: str | None) -> Event:
    """time_logged with source 'declare' for off-screen minutes ('Clore la session')."""
    seconds = max(0, min(int(minutes) * 60, rules.MAX_TIME_EVENT_S))
    return ev.new_event('time_logged', now=ctx.now, event_id=pending_id('close:session'), module_id=module_id or None,
                        ref_id=None, payload={'activite': activite, 'secondes': seconds, 'source': 'declare',
                                              'jour': today(ctx).isoformat()})


def time_today(ctx: Ctx, day: date | None = None) -> int:
    """Seconds logged on `day` (default: today, the student's local day) in the reduced state, all sources."""
    target = day or today(ctx)
    total = 0
    for entry in ctx.state.time_log:
        try:
            if entry[0] == target:
                total += int(entry[3])
        except Exception:
            continue
    return total


def new_nonce() -> str:
    """A short random nonce for widget keys of one-off forms."""
    return uuid.uuid4().hex[:8]
