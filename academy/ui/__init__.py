from __future__ import annotations

# Streamlit UI of Quant Academy (SPEC §9). Entry point: render_academy(embedded).
#   standalone:  streamlit run quant_academy.py            (render_academy(embedded=False))
#   inside another Streamlit app: one page of it            (render_academy(embedded=True))
# Package map: style.py (CSS), state.py (§9.3 context, routes, actions, time), widgets.py (§9.4),
# texts.py (every UI string), screens/ (one module per screen, registry in screens/__init__.py).


def _passcode_ok() -> bool:
    """§7.5: when QA_PASSCODE is set, ask for it once per session before rendering anything."""
    import streamlit as st

    from academy.store.store import check_passcode
    from academy.ui import state, texts

    if st.session_state.get('qa_unlocked'):
        return True
    secret = state.read_secrets().get('QA_PASSCODE', '')
    if not secret:
        return True
    st.subheader(texts.PASSCODE_TITLE)
    with st.form('qa_w_passcode_form_0_0', enter_to_submit=False):
        typed = st.text_input(texts.PASSCODE_LABEL, type='password', key='qa_w_passcode_input_0_0',
                              help=texts.PASSCODE_HELP)
        submitted = st.form_submit_button(texts.PASSCODE_SUBMIT, type='primary')
    if not submitted:
        return False
    if check_passcode(typed, secret):
        st.session_state['qa_unlocked'] = True
        st.rerun()
    st.error(texts.PASSCODE_WRONG)
    return False


def _on_nav() -> None:
    import streamlit as st

    from academy.ui import state

    value = st.session_state.get('qa_w_nav_top_0_0')
    if value in state.TOP_SCREENS:
        state.set_route(value)


def _top_nav(screen: str, route: dict[str, str]) -> None:
    import streamlit as st

    from academy.ui import state, texts

    area = state.area_of(screen, route)
    st.session_state['qa_w_nav_top_0_0'] = area
    st.segmented_control(texts.NAV_LABEL, options=list(state.TOP_SCREENS), required=True,
                         format_func=lambda name: texts.SCREEN_LABELS.get(name, name), key='qa_w_nav_top_0_0',
                         on_change=_on_nav, label_visibility='collapsed')
    if screen not in state.TOP_SCREENS and area in state.TOP_SCREENS:
        # On a drill-down screen its area is shown selected, and choosing a selected segment fires no
        # change: this button is the way back to the area's own screen (review LABUI-06).
        from academy.ui import widgets
        widgets.nav_button(texts.NAV_AREA_ROOT.format(area=texts.SCREEN_LABELS.get(area, area)), area,
                           key='qa_w_nav_area_0_0')


def render_academy(embedded: bool = False) -> None:
    """Render the whole Quant Academy UI; call st.set_page_config only when not embedded."""
    import streamlit as st

    from academy.engine import localtime
    from academy.ui import state, style, texts, widgets
    from academy.ui.screens import SCREENS

    if not embedded:
        style.inject_base()
    style.inject_overrides()
    if not _passcode_ok():
        return
    try:
        ctx = state.get_ctx(embedded)
    except state.StartupError as exc:
        st.error(exc.message)
        return
    st.markdown(f'## {texts.APP_TITLE}')
    status = ctx.status
    attempt = ctx.state.open_attempt
    export = None
    if status is not None and status.unsynced > 0 and attempt is None:
        try:
            export = ctx.store.export_json(now=ctx.now)
        except Exception:
            export = None
    widgets.store_banner(status, export=export)
    if ctx.curriculum.load_errors:
        st.caption(texts.CONTENT_LOAD_ERRORS.format(n=len(ctx.curriculum.load_errors)))
    time_error = st.session_state.pop('qa_time_error', None)
    if time_error:
        st.caption(time_error)
    zone = localtime.current()                      # configured by get_ctx from QA_TZ (review M10)
    if zone.warning:
        st.warning(texts.TZ_FALLBACK.format(warning=zone.warning))
    state.show_flash()
    if attempt is not None:
        state.tick(ctx, 'evaluation', attempt.module_id)
        SCREENS['evaluation'](ctx)
        return
    screen = ctx.route.get('qa', state.DEFAULT_SCREEN)
    _top_nav(screen, ctx.route)
    module_id = ctx.route.get('m')
    state.tick(ctx, state.ACTIVITY_OF_SCREEN.get(screen),
               module_id if module_id in ctx.curriculum.modules else None)
    SCREENS.get(screen, SCREENS[state.DEFAULT_SCREEN])(ctx)
