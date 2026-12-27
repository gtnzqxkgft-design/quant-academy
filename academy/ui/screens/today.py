from __future__ import annotations

# Screen 'aujourdhui' (SPEC §9.2): "what do I do now" first, then the week, debts and the session close.
# First visit: enrolment (date, 12 h or 10 h). The five initial diagnostics are optional and sit in a
# collapsed expander (DECISIONS.md item 5): the lessons need nothing before them.
# Today, its week and the week of week_mode_set are the student's local ones (S.today, QA_TZ).

from datetime import date

import streamlit as st

from academy.engine import dashboard, localtime, mastery, planner, rules
from academy.store import events as ev
from academy.ui import state as S
from academy.ui import texts as T
from academy.ui import widgets as W

SCREEN = 'aujourdhui'


def _cell(text: object) -> str:
    """Text safe inside a Markdown table cell."""
    return str(text).replace('|', '\\|').replace('\n', ' ')


def _next_action(ctx: S.Ctx) -> None:
    try:
        action = planner.next_action(ctx.curriculum, ctx.state, ctx.now)
    except Exception as exc:
        st.warning(T.ACTION_FAILED.format(reason=exc))
        return
    with st.container(border=True):
        st.caption(T.TODAY_NOW)
        st.markdown(f'### {action.titre}')
        if action.detail:
            st.markdown(action.detail)
        if action.duree_min:
            st.caption(T.TODAY_DURATION.format(n=action.duree_min))
        route = dict(action.route)
        screen = route.pop('qa', SCREEN)
        if screen in S.SCREEN_NAMES and screen != SCREEN:
            W.nav_button(T.TODAY_GO, screen, key=S.widget_key(SCREEN, 'go', action.kind), primary=True, **route)


def _enrolment(ctx: S.Ctx) -> None:
    st.subheader(T.ENROL_TITLE)
    st.markdown(T.ENROL_INTRO)
    disabled = not ctx.state.writable
    with st.form(S.widget_key(SCREEN, 'enrol', 'form'), enter_to_submit=False):
        start = st.date_input(T.ENROL_DATE, value=S.today(ctx), format='DD/MM/YYYY',
                              key=S.widget_key(SCREEN, 'enrol', 'date'), disabled=disabled)
        mode = st.radio(T.ENROL_MODE, options=list(rules.V1_WEEK_MODES), key=S.widget_key(SCREEN, 'enrol', 'mode'),
                        format_func=lambda m: T.TODAY_MODE_OPTIONS.get(m, str(m)), disabled=disabled)
        submitted = st.form_submit_button(T.ENROL_SUBMIT, type='primary', disabled=disabled)
    if not submitted or disabled:
        return
    day = start if isinstance(start, date) else S.today(ctx)
    events = S.build_events(lambda: ev.new_event(
        'enrollment_started', payload={'date': day.isoformat(), 'mode_hebdo': int(mode)}, now=ctx.now,
        event_id=ev.enrollment_event_id()))
    if events and S.commit(ctx, events):
        S.flash('success', T.ENROL_DONE)
    st.rerun()


def _diagnostics(ctx: S.Ctx) -> None:
    done, total = dashboard.diagnosed_domains(ctx.state)
    with st.expander(T.DIAGS_EXPANDER.format(done=done, total=total), expanded=False):
        _diagnostic_rows(ctx)


def _diagnostic_rows(ctx: S.Ctx) -> None:
    st.caption(T.DIAGS_INTRO)
    for diagnostic_id in rules.INITIAL_DIAGNOSTICS:
        diagnostic = ctx.curriculum.diagnostics.get(diagnostic_id)
        found = ctx.state.diagnostics.get(diagnostic_id)
        titre = diagnostic.titre if diagnostic is not None else diagnostic_id
        cols = st.columns([5, 2])
        with cols[0]:
            if found is not None and found.done:
                line = T.DIAG_DONE.format(date=T.fmt_day(found.submitted_at), answered=found.answered, total=found.total)
            elif found is not None and found.answered:
                line = T.DIAG_PARTIAL.format(answered=found.answered, total=found.total)
            elif diagnostic is None:
                line = T.DIAG_MISSING
            else:
                line = T.DIAG_TODO.format(n=diagnostic.duree_min)
            st.markdown(f'**{diagnostic_id}** — {titre}')
            st.caption(line)
        with cols[1]:
            gate = ctx.state.gates.get(diagnostic_id, mastery.Gate(False, ()))
            W.nav_button(T.DIAG_OPEN, 'evaluation', key=S.widget_key(SCREEN, 'diag', diagnostic_id),
                         disabled=diagnostic is None, e=diagnostic_id)
            if diagnostic is not None and not gate.ok and gate.reasons:
                st.caption(T.SEP.join(gate.reasons))


def _week(ctx: S.Ctx) -> None:
    today = S.today(ctx)
    monday = localtime.week_start(today)
    mode = mastery.week_mode(ctx.state, today)
    st.subheader(T.TODAY_WEEK.format(start=T.fmt_day(monday)))
    st.caption(T.TODAY_WEEK_MODE.format(mode=mode))
    try:
        plans = planner.plan_week(ctx.curriculum, ctx.state, monday, mode=mode)
    except Exception as exc:
        st.caption(T.ACTION_FAILED.format(reason=exc))
        plans = []
    if plans:
        rows = [T.TODAY_WEEK_TABLE]
        for plan in plans:
            first = plan.actions[0].titre if plan.actions else '—'
            rows.append(f'| {_cell(T.DAY.get(plan.jour, plan.jour))} | {_cell(T.label(T.TRACK, plan.piste or None))} '
                        f'| {_cell(T.MINUTES.format(n=plan.duree_min))} | {_cell(first)} |')
        st.markdown('\n'.join(rows))
    st.markdown(f'**{T.TODAY_TRACKS}**')
    try:
        hours = dashboard.time_by_track(ctx.curriculum, ctx.state, monday)
    except Exception:
        hours = {}
    if hours:
        rows = [T.TODAY_TRACKS_TABLE]
        for track in rules.TRACKS:
            done_h, target_h = hours.get(track, (0.0, 0.0))
            if not done_h and not target_h:
                continue                    # physics has no slot in this version's week
            rows.append(f'| {_cell(T.label(T.TRACK, track))} | {T.fmt_hours(done_h)} | {T.fmt_hours(target_h)} |')
        st.markdown('\n'.join(rows))
    seconds = S.time_today(ctx)
    st.caption(T.TODAY_TIME_TODAY.format(n=seconds // 60, label=T.ESTIMATION))


def _debts(ctx: S.Ctx) -> None:
    st.subheader(T.TODAY_DEBTS)
    if not ctx.state.debts:
        st.caption(T.TODAY_NO_DEBT)
        return
    lines = []
    for debt in ctx.state.debts:
        if not debt.bank_ok:
            flag = T.TODAY_DEBT_BANK
        elif debt.blocking:
            flag = T.TODAY_DEBT_BLOCKING
        else:
            flag = T.TODAY_DEBT_NOT_BLOCKING
        lines.append(f'- {mastery.describe_debt(debt)} — {flag}')
    st.markdown('\n'.join(lines))


def _week_mode(ctx: S.Ctx) -> None:
    today = S.today(ctx)
    week = localtime.iso_week(today)
    disabled = not ctx.state.writable
    with st.expander(T.TODAY_MODE_EXPANDER, expanded=False):
        with st.form(S.widget_key(SCREEN, 'mode', 'form'), enter_to_submit=False):
            current = mastery.week_mode(ctx.state, today)
            options = list(rules.V1_WEEK_MODES)
            mode = st.radio(T.TODAY_MODE_LABEL, options=options, index=options.index(current) if current in options else 0,
                            format_func=lambda m: T.TODAY_MODE_OPTIONS.get(m, str(m)),
                            key=S.widget_key(SCREEN, 'mode', 'radio'), disabled=disabled)
            submitted = st.form_submit_button(T.TODAY_MODE_SUBMIT, disabled=disabled)
    if not submitted or disabled:
        return
    events = S.build_events(lambda: ev.new_event(
        'week_mode_set', payload={'semaine': week, 'mode': int(mode)}, now=ctx.now,
        event_id=S.pending_id('mode:week')))
    if events and S.commit(ctx, events, pending_keys=['mode:week']):
        S.flash('success', T.TODAY_MODE_DONE)
    st.rerun()


def _close_session(ctx: S.Ctx) -> None:
    st.subheader(T.TODAY_CLOSE)
    st.caption(T.TODAY_CLOSE_HELP)
    disabled = not ctx.state.writable
    modules = [''] + [module_id for module_id in ctx.curriculum.modules if ctx.curriculum.assessable(module_id)]
    with st.form(S.widget_key(SCREEN, 'close', 'form'), enter_to_submit=False):
        cols = st.columns(3)
        activite = cols[0].selectbox(T.TODAY_CLOSE_ACTIVITY, options=list(T.ACTIVITY), format_func=lambda a: T.ACTIVITY[a],
                                     key=S.widget_key(SCREEN, 'close', 'act'), disabled=disabled)
        module_id = cols[1].selectbox(T.TODAY_CLOSE_MODULE, options=modules,
                                      format_func=lambda m: m or T.TODAY_CLOSE_NO_MODULE,
                                      key=S.widget_key(SCREEN, 'close', 'mod'), disabled=disabled)
        minutes = cols[2].number_input(T.TODAY_CLOSE_MINUTES, min_value=0, max_value=rules.MAX_TIME_EVENT_S // 60,
                                       value=0, step=5, key=S.widget_key(SCREEN, 'close', 'min'), disabled=disabled)
        submitted = st.form_submit_button(T.TODAY_CLOSE_SUBMIT, disabled=disabled)
    if not submitted or disabled:
        return
    if int(minutes or 0) <= 0:
        S.flash('warning', T.TODAY_CLOSE_ZERO)
        st.rerun()
    events = S.build_events(lambda: S.declared_time_event(ctx, str(activite), int(minutes), module_id or None))
    if events and S.commit(ctx, events, pending_keys=['close:session']):
        S.flash('success', T.TODAY_CLOSE_DONE.format(n=int(minutes)))
    st.rerun()


def render(ctx: S.Ctx) -> None:
    st.header(T.TODAY_TITLE)
    _next_action(ctx)
    if ctx.state.enrolled_on is None:
        _enrolment(ctx)
        _diagnostics(ctx)
        return
    st.caption(T.ENROL_DONE_ON.format(date=T.fmt_day(ctx.state.enrolled_on),
                                      mode=ctx.state.mode_hebdo or rules.V1_WEEK_MODES[0]))
    done, total = dashboard.diagnosed_domains(ctx.state)
    if done < total:
        _diagnostics(ctx)
    _week(ctx)
    _debts(ctx)
    _week_mode(ctx)
    _close_session(ctx)
