from __future__ import annotations

# Screen 'sauvegarde' (SPEC §7.4, §7.5, §9.2, DECISIONS.md item 4): the store flags with their
# consequences, "Synchroniser" (store.sync(force=True, full=True)), the JSON export (with the
# dashboard snapshot), the import (union, never deletes) with its report, the recorded conflicts,
# the setup of a durable store and of the passcode, and the Supabase SQL (expanded when the table
# is missing). There is deliberately no reset button (DECISIONS.md item 4).

import streamlit as st

from academy import paths
from academy.engine import dashboard, rules
from academy.store.backends import StoreError
from academy.store.store import ImportReport, StoreStatus
from academy.ui import state as S
from academy.ui import texts as T

SCREEN = 'sauvegarde'
_IMPORT_REPORT = 'qa_import_report'


def _yes_no(value: bool) -> str:
    return T.YES if value else T.NO


def _verbatim(text: object) -> str:
    """A table cell shown as typed: a code span (no Markdown emphasis, no formula)."""
    return '`' + str(text).replace('`', "'") + '`'


def _flags(status: StoreStatus) -> None:
    st.subheader(T.BACKUP_STATUS)
    local = _verbatim(status.local_path)
    if status.temporary:
        local = T.BACKUP_TEMPORARY.format(path=local)
    rows = [
        (T.BACKUP_FLAG_REMOTE, T.label(T.BACKUP_REMOTE, status.remote), ''),
        (T.BACKUP_FLAG_COMPLETE, _yes_no(status.complete),
         T.BACKUP_WHY_COMPLETE_OK if status.complete else T.BACKUP_WHY_COMPLETE_NO),
        (T.BACKUP_FLAG_DURABLE, _yes_no(status.durable),
         T.BACKUP_WHY_DURABLE_OK if status.durable else T.BACKUP_WHY_DURABLE_NO),
        (T.BACKUP_FLAG_WRITABLE, _yes_no(status.writable),
         T.BACKUP_WHY_WRITABLE_OK if status.writable else T.BACKUP_WHY_WRITABLE_NO),
        (T.BACKUP_FLAG_LOCAL, local, ''),
        (T.BACKUP_FLAG_UNSYNCED, str(status.unsynced), ''),
        (T.BACKUP_FLAG_CONFLICTS, str(status.conflicts), ''),
        (T.BACKUP_FLAG_ERROR, _verbatim(status.last_error) if status.last_error else T.BACKUP_NONE, ''),
    ]
    # st.table wraps long cells (a path, a reason); st.dataframe cut them with an ellipsis.
    st.table([dict(zip(T.BACKUP_FLAG_COLS, row, strict=True)) for row in rows], hide_index=True)


def _sync(ctx: S.Ctx) -> None:
    st.markdown(f'**{T.BACKUP_SYNC}**')
    configured = ctx.store.remote is not None
    st.caption(T.BACKUP_SYNC_TEXT if configured else T.BACKUP_SYNC_NONE)
    clicked = st.button(T.BACKUP_SYNC, key=S.widget_key(SCREEN, 'sync', 'store'), disabled=not configured)
    if not clicked or not configured:
        return
    report = ctx.store.sync(force=True, full=True)      # never raises (failures land in the status)
    after = report.status
    if after.remote == 'ok' and after.pulled:
        S.flash('success' if not report.conflicts else 'warning',
                T.BACKUP_SYNC_DONE.format(pulled=report.pulled, pushed=report.pushed, conflicts=len(report.conflicts)))
    else:
        S.flash('error', T.BACKUP_SYNC_FAILED.format(error=after.last_error or T.label(T.BACKUP_REMOTE, after.remote)))
    S.drop_state()
    st.rerun()


def _export(ctx: S.Ctx) -> None:
    st.subheader(T.BACKUP_EXPORT)
    st.caption(T.BACKUP_EXPORT_TEXT)
    if ctx.state.open_attempt is not None:
        st.info(T.BACKUP_EXPORT_LOCKED)
        return
    data: bytes | None = None
    try:
        snapshot = dashboard.snapshot(ctx.curriculum, ctx.state, ctx.now)
        data = ctx.store.export_json(snapshot=snapshot, now=ctx.now)
    except Exception as exc:
        st.error(T.BACKUP_EXPORT_FAILED.format(error=getattr(exc, 'message', None) or exc))
    if data is None:
        return
    st.download_button(T.BACKUP_EXPORT_BUTTON, data=data, mime='application/json',
                       file_name=f'quant_academy_progression_{S.today(ctx):%Y-%m-%d}.json',
                       key=S.widget_key(SCREEN, 'export', 'json'))
    st.caption(T.BACKUP_EXPORT_COUNT.format(n=len(ctx.events)))


def _show_import_report(report: object) -> None:
    if not isinstance(report, ImportReport):
        return
    st.markdown(f'**{T.BACKUP_IMPORT_REPORT}**')
    st.markdown(T.BACKUP_IMPORT_DONE.format(added=report.added, present=report.already_present,
                                            conflicts=len(report.conflicts), rejected=len(report.rejected)))
    if report.rejected:
        st.caption(T.BACKUP_REJECTED)
        st.code('\n'.join(report.rejected), language=None, wrap_lines=True)


def _import(ctx: S.Ctx) -> None:
    st.subheader(T.BACKUP_IMPORT)
    st.caption(T.BACKUP_IMPORT_TEXT)
    writable = ctx.state.writable
    nonce = str(S.feedback_get('backup:import_nonce', '0'))
    with st.form(S.widget_key(SCREEN, 'import', 'form', nonce), enter_to_submit=False):
        uploaded = st.file_uploader(T.BACKUP_IMPORT_FILE, type=['json'], disabled=not writable,
                                    key=S.widget_key(SCREEN, 'import', 'file', nonce))
        submitted = st.form_submit_button(T.BACKUP_IMPORT_SUBMIT, type='primary', disabled=not writable)
    if submitted and writable:
        if uploaded is None:
            st.warning(T.BACKUP_IMPORT_EMPTY)
        else:
            report: ImportReport | None = None
            try:
                report = ctx.store.import_json(uploaded.getvalue(), ctx.curriculum)
            except StoreError as exc:
                st.error(T.BACKUP_IMPORT_FAILED.format(error=exc.message))
            except Exception as exc:
                st.error(T.BACKUP_IMPORT_FAILED.format(error=exc))
            if report is not None:
                st.session_state[_IMPORT_REPORT] = report
                S.feedback_set('backup:import_nonce', S.new_nonce())
                S.drop_state()
                S.flash('success' if not report.rejected and not report.conflicts else 'warning',
                        T.BACKUP_IMPORT_DONE.format(added=report.added, present=report.already_present,
                                                    conflicts=len(report.conflicts), rejected=len(report.rejected)))
                st.rerun()
    _show_import_report(st.session_state.get(_IMPORT_REPORT))


def _conflicts(ctx: S.Ctx) -> None:
    st.subheader(T.BACKUP_CONFLICTS)
    try:
        conflicts = ctx.store.conflicts()
    except StoreError as exc:
        st.error(exc.message)
        return
    if not conflicts:
        st.caption(T.BACKUP_CONFLICTS_NONE)
        return
    st.caption(T.BACKUP_CONFLICTS_TEXT)
    shown = conflicts[-rules.UI_CONFLICTS_SHOWN:]
    st.dataframe([dict(zip(T.BACKUP_CONFLICT_COLS, (conflict.event_id, conflict.kind,
                                                    T.label(T.BACKUP_ORIGIN, conflict.origin),
                                                    T.label(T.BACKUP_KEPT, conflict.kept), conflict.detail), strict=True))
                  for conflict in reversed(shown)], hide_index=True, width='stretch')


def _setup(status: StoreStatus) -> None:
    st.subheader(T.BACKUP_SETUP)
    st.markdown(T.BACKUP_SETUP_TEXT)
    try:
        sql = paths.SQL_PATH.read_text(encoding='utf-8')
    except OSError as exc:
        st.caption(T.BACKUP_SQL_MISSING.format(error=exc))
        return
    with st.expander(T.BACKUP_SQL, expanded=status.remote == 'table_absente'):
        st.caption(T.BACKUP_SQL_TEXT)
        st.code(sql, language='sql')


def render(ctx: S.Ctx) -> None:
    st.header(T.BACKUP_TITLE)
    st.caption(T.BACKUP_INTRO)
    status = ctx.status if ctx.status is not None else ctx.store.status()
    _flags(status)
    _sync(ctx)
    _export(ctx)
    _import(ctx)
    _conflicts(ctx)
    _setup(status)
    st.caption(T.BACKUP_NO_RESET)
