from __future__ import annotations

# Screen 'lab' (SPEC §8, §9.2): the Coding Lab seen from the app. The server never runs student
# code: the screen shows the statement and the starter file, the two commands to run on the
# student's machine, the status read from lab_run events (number of runs before the first pass),
# a field to paste a receipt (events.parse_receipt), and corrige.py only when §5.6 allows it.
#
# Routes: ?qa=lab (every module), &m=<module> (its chapter and exam labs), &c=<chapter> (its labs),
# &l=<lab id> (one lab). Exam labs show their runs only: their statement is on the exam paper and
# their corrige is never shown here.
#
# corrige.py rule (§5.6, §8): for a lab with a linked `code` exercise, the exercise decides (the
# solution was revealed and no new cycle is open; "Voir le corrigé" records solution_revealed
# through assessment.reveal_solution when solution_reason allows it). For a lab without a linked
# exercise: after a recorded pass, or after rules.LAB_SOLUTION_MIN_FAILS failing runs.
# academy.lab is never imported here (its runner starts child processes, SPEC §0).

from collections.abc import Sequence
from dataclasses import dataclass

import streamlit as st

from academy.engine import assessment, content, dashboard, rules
from academy.engine.mastery import Gate
from academy.engine.model import Item, Lab, Module, chapter_of_id, is_id, module_of_id
from academy.store import events as ev
from academy.store.events import Event, EventError
from academy.ui import state as S
from academy.ui import texts as T
from academy.ui import widgets as W

SCREEN = 'lab'


@dataclass(frozen=True)
class RunSummary:
    runs: int                    # lab_run events of the lab
    first_pass: int | None       # 1-based rank of the first run with passed == total > 0
    failing: int                 # runs that did not pass
    best_passed: int
    best_total: int


def _as_int(value: object) -> int:
    try:
        return int(value)   # type: ignore[call-overload]
    except Exception:
        return 0


def lab_events(events: Sequence[Event], lab_id: str) -> list[Event]:
    """The lab_run events of one lab, oldest first."""
    found = [event for event in events if event.kind == 'lab_run' and event.ref_id == lab_id]
    found.sort(key=lambda event: (event.ts, event.event_id))
    return found


def run_summary(runs: Sequence[Event]) -> RunSummary:
    """Counts of the runs of one lab (pure: read from the events, never from the runner)."""
    first_pass: int | None = None
    failing = 0
    best = (-1.0, 0, 0)
    for rank, event in enumerate(runs, start=1):
        passed, total = _as_int(event.payload.get('passed')), _as_int(event.payload.get('total'))
        if total > 0 and passed == total:
            if first_pass is None:
                first_pass = rank
        else:
            failing += 1
        share = passed / total if total > 0 else 0.0
        if (share, passed) > (best[0], best[1]):
            best = (share, passed, total)
    return RunSummary(runs=len(runs), first_pass=first_pass, failing=failing, best_passed=best[1],
                      best_total=best[2])


def status_text(summary: RunSummary) -> str:
    if summary.runs == 0:
        return T.LAB_STATUS_NONE
    if summary.first_pass is not None:
        return T.LAB_STATUS_PASSED.format(k=T.fmt_ordinal(summary.first_pass), n=summary.runs)
    return T.LAB_STATUS_RUNS.format(n=summary.runs, passed=summary.best_passed, total=summary.best_total)


def _module_labs(module: Module) -> list[tuple[Lab, str | None]]:
    """(lab, chapter id) of a module: chapter labs in order, then exam labs (chapter None)."""
    found: list[tuple[Lab, str | None]] = [(lab, chapter.id) for chapter in module.chapitres for lab in chapter.labs]
    if module.examen is not None:
        found.extend((lab, None) for lab in module.examen.labs)
    return found


def _linked_items(ctx: S.Ctx, lab: Lab) -> list[Item]:
    """Exercise items with a `code` part pointing to this lab."""
    module = ctx.curriculum.modules.get(module_of_id(lab.id) or '')
    if module is None:
        return []
    return [item for chapter in module.chapitres for item in chapter.exercices
            if item.usage == 'exercice' and any(part.type == 'code' and part.lab == lab.id for part in item.parts)]


# --- List ------------------------------------------------------------------------------------------------

def _row(ctx: S.Ctx, lab: Lab, chapter_id: str | None) -> None:
    summary = run_summary(lab_events(ctx.events, lab.id))
    cols = st.columns([6, 2])
    with cols[0]:
        if chapter_id is None:
            st.markdown(T.LAB_EXAM_LINE.format(id=lab.id))
        else:
            st.markdown(T.LAB_LINE.format(id=lab.id, chapitre=chapter_id))
        st.caption(T.LAB_STATUS.format(status=status_text(summary)))
    with cols[1]:
        W.nav_button(T.LAB_OPEN, SCREEN, key=S.widget_key(SCREEN, 'open', lab.id), m=module_of_id(lab.id),
                     c=chapter_id, l=lab.id)


def _list(ctx: S.Ctx) -> None:
    chapter_id = ctx.route.get('c', '')
    module_id = ctx.route.get('m', '')
    groups: list[tuple[str, list[tuple[Lab, str | None]]]] = []
    if chapter_id:
        try:
            chapter = ctx.curriculum.chapter(chapter_id)
        except KeyError:
            st.warning(T.LAB_UNKNOWN.format(id=chapter_id))
            return
        groups.append((T.LAB_SCOPE_CHAPTER.format(id=chapter.id, titre=chapter.titre),
                       [(lab, chapter.id) for lab in chapter.labs]))
    elif module_id:
        module = ctx.curriculum.modules.get(module_id)
        if module is None:
            st.warning(T.LAB_UNKNOWN.format(id=module_id))
            return
        groups.append((T.LAB_SCOPE_MODULE.format(id=module.id, titre=module.titre), _module_labs(module)))
    else:
        st.subheader(T.LAB_SCOPE_ALL)
        modules = sorted(ctx.curriculum.modules.values(), key=lambda m: (m.mois_debut, m.id))
        for module in modules:
            labs = _module_labs(module)
            if labs:
                groups.append((T.LAB_MODULE_HEADER.format(id=module.id, titre=module.titre), labs))
    if not any(labs for _title, labs in groups):
        if groups:
            st.subheader(groups[0][0])
        st.info(T.LAB_NONE)
        return
    for title, labs in groups:
        if not labs:
            continue
        if chapter_id or module_id:
            st.subheader(title)
        else:
            st.markdown(f'**{title}**')
        for lab, owner in labs:
            _row(ctx, lab, owner)


# --- One lab ---------------------------------------------------------------------------------------------

def _runs(ctx: S.Ctx, runs: list[Event]) -> None:
    st.markdown(f'**{T.LAB_RUNS}**')
    summary = run_summary(runs)
    st.caption(T.LAB_STATUS.format(status=status_text(summary)))
    if not runs:
        return
    shown = list(reversed(runs))[:rules.UI_LAB_RUNS_SHOWN]
    rows = []
    for event in shown:
        try:
            moment = T.fmt_dt(ev.parse_ts(event.ts))
        except Exception:
            moment = event.ts
        rows.append({T.LAB_RUN_COLS[0]: moment,
                     T.LAB_RUN_COLS[1]: f"{_as_int(event.payload.get('passed'))}/{_as_int(event.payload.get('total'))}",
                     T.LAB_RUN_COLS[2]: T.label(T.LAB_ORIGIN, str(event.payload.get('origine', '')))})
    st.dataframe(rows, hide_index=True, width='stretch')
    if len(runs) > len(shown):
        st.caption(T.LAB_RUNS_MORE.format(n=len(shown), total=len(runs)))
    latest = runs[-1]
    failures = [str(text) for text in latest.payload.get('failures') or () if str(text).strip()]   # type: ignore[union-attr]
    if failures:
        st.caption(T.LAB_LAST_FAILURES)
        W.echo('\n'.join(failures))


def _show_corrige(lab: Lab) -> None:
    try:
        text = (lab.directory / 'corrige.py').read_text(encoding='utf-8')
    except OSError:
        st.caption(T.LAB_CORRIGE_MISSING)
        return
    st.code(text, language='python')


def _corrige(ctx: S.Ctx, lab: Lab, summary: RunSummary) -> None:
    st.markdown(f'**{T.LAB_CORRIGE}**')
    items = _linked_items(ctx, lab)
    if not items:
        if summary.first_pass is not None:
            st.caption(T.LAB_CORRIGE_AFTER_PASS)
            _show_corrige(lab)
        elif summary.failing >= rules.LAB_SOLUTION_MIN_FAILS:
            st.caption(T.LAB_CORRIGE_AFTER_FAILS.format(n=rules.LAB_SOLUTION_MIN_FAILS))
            _show_corrige(lab)
        else:
            st.caption(T.LAB_CORRIGE_RULE.format(n=rules.LAB_SOLUTION_MIN_FAILS))
        return
    states = [(item, ctx.state.exercises.get(item.id)) for item in items]
    for item, exercise in states:
        if exercise is not None:
            st.caption(T.LAB_EXERCISE_STATE.format(id=item.id,
                                                  outcome=dashboard.OUTCOME_LABELS.get(exercise.outcome, exercise.outcome),
                                                  hints=exercise.hints_revealed, total=exercise.hints_total))
    if any(exercise is not None and exercise.solution_revealed and not exercise.cycle_open for _i, exercise in states):
        _show_corrige(lab)
        return
    if any(exercise is not None and exercise.solution_revealed and exercise.cycle_open for _i, exercise in states):
        st.caption(T.LAB_CORRIGE_RETRY)
    revealable: Item | None = None
    reasons: tuple[str, ...] = ()
    for item, exercise in states:
        if exercise is None:
            continue
        raison, why = assessment.solution_reason(exercise, ctx.now)
        if raison is not None and exercise.can_reveal_solution:
            revealable = item
            break
        reasons = reasons or why
    if revealable is not None:
        item_id = revealable.id
        clicked = st.button(T.LAB_CORRIGE_SHOW, key=S.widget_key(SCREEN, 'corrige', item_id,
                                                                 len(ctx.state.exercises[item_id].cycles)),
                            disabled=not ctx.state.writable)
        if clicked and ctx.state.writable:
            events = S.build_events(lambda: assessment.reveal_solution(
                ctx.curriculum, ctx.state, item_id, ctx.now, event_id=S.pending_id(f'sol:{item_id}')))
            if events:
                S.commit(ctx, events, pending_keys=[f'sol:{item_id}'])
            st.rerun()
    else:
        st.caption(T.LAB_CORRIGE_WHY.format(reason=T.SEP.join(reasons) if reasons
                                            else T.LAB_CORRIGE_RULE.format(n=rules.LAB_SOLUTION_MIN_FAILS)))
    for item, _exercise in states:
        W.nav_button(T.LAB_EXERCISE, 'exercices', key=S.widget_key(SCREEN, 'exercise', item.id),
                     m=item.module_id, c=item.chapter_id, x=item.id)


def _detail(ctx: S.Ctx, lab_id: str) -> None:
    try:
        lab = ctx.curriculum.lab(lab_id)
    except KeyError:
        st.warning(T.LAB_UNKNOWN.format(id=lab_id))
        return
    st.subheader(lab.id)
    runs = lab_events(ctx.events, lab.id)
    if is_id('exam_lab', lab.id):
        st.info(T.LAB_EXAM_NOTE)
        _runs(ctx, runs)
        return
    module_id = module_of_id(lab.id) or ''
    gate = ctx.state.gates.get(module_id, Gate(False, ()))
    W.gate_box(gate)
    if not W.readable(gate):
        _runs(ctx, runs)
        return
    files = content.public_lab_files(lab)
    with st.container(border=True):
        st.markdown(f'**{T.LAB_STATEMENT}**')
        W.md(files.get('enonce.md', '') or lab.enonce)
    st.markdown(T.LAB_COMMANDS)
    st.code(f'python -m academy lab start {lab.id}\npython -m academy lab check {lab.id}', language='bash')
    if lab.donnees:
        st.caption(T.LAB_DATA.format(files=', '.join(lab.donnees)))
    if files.get('depart.py'):
        with st.expander(T.LAB_DEPART):
            st.code(files['depart.py'], language='python')
    _runs(ctx, runs)
    _corrige(ctx, lab, run_summary(runs))


# --- Receipt (§8) ------------------------------------------------------------------------------------------

def _receipt(ctx: S.Ctx) -> None:
    st.subheader(T.LAB_RECEIPT_TITLE)
    st.caption(T.LAB_RECEIPT_TEXT)
    writable = ctx.state.writable
    nonce = str(S.feedback_get('lab:receipt_nonce', '0'))
    with st.form(S.widget_key(SCREEN, 'receipt', 'form', nonce), enter_to_submit=False):
        text = st.text_area(T.LAB_RECEIPT_LABEL, key=S.widget_key(SCREEN, 'receipt', 'text', nonce), height=100,
                            disabled=not writable)
        submitted = st.form_submit_button(T.LAB_RECEIPT_SUBMIT, type='primary', disabled=not writable)
    if not submitted or not writable:
        return
    if not text.strip():
        st.warning(T.LAB_RECEIPT_EMPTY)
        return
    try:
        event = ev.parse_receipt(text)
    except EventError as exc:
        event = None
        st.error(T.LAB_RECEIPT_BAD.format(reason=exc.message))
    if event is None:
        return
    if any(known.event_id == event.event_id for known in ctx.events):
        st.info(T.LAB_RECEIPT_KNOWN)
        return
    lab_id = str(event.ref_id)
    try:
        ctx.curriculum.lab(lab_id)
        known_lab = True
    except KeyError:
        known_lab = False
    if S.commit(ctx, [event], restamp=False):      # the ts of a receipt is a fact (§8)
        try:
            day = T.fmt_dt(ev.parse_ts(event.ts))
        except Exception:
            day = event.ts
        if known_lab:
            S.flash('success', T.LAB_RECEIPT_DONE.format(lab=lab_id, passed=_as_int(event.payload.get('passed')),
                                                         total=_as_int(event.payload.get('total')), date=day))
        else:
            S.flash('warning', T.LAB_RECEIPT_UNKNOWN_LAB.format(lab=lab_id))
        S.feedback_set('lab:receipt_nonce', S.new_nonce())
    st.rerun()


# --- Entry -------------------------------------------------------------------------------------------------

def render(ctx: S.Ctx) -> None:
    lab_id = ctx.route.get('l', '')
    chapter_id = ctx.route.get('c') or (chapter_of_id(lab_id) if lab_id else None)
    module_id = ctx.route.get('m') or (module_of_id(lab_id) if lab_id else None)
    if lab_id:
        W.back_button(SCREEN, key=S.widget_key(SCREEN, 'back', 'list'), m=module_id, c=chapter_id)
    elif chapter_id:
        W.back_button('exercices', key=S.widget_key(SCREEN, 'back', 'exercises'), m=module_id, c=chapter_id)
    elif module_id:
        W.back_button('module', key=S.widget_key(SCREEN, 'back', 'module'), m=module_id)
    else:
        W.back_button('cursus', key=S.widget_key(SCREEN, 'back', 'cursus'))
    st.header(T.LAB_TITLE)
    st.caption(T.LAB_INTRO)
    if lab_id:
        _detail(ctx, lab_id)
    else:
        _list(ctx)
    _receipt(ctx)
