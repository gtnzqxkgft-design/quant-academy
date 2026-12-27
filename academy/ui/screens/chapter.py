from __future__ import annotations

# Screen 'chapitre' (SPEC §9.2, §3.3): one section per screen with "J'ai étudié cette section"
# (section_read), checkpoints and navigation; at the end, links to the exercises, the quiz and the
# next chapter. The lesson shows at once (DECISIONS.md item 5): the chapter diagnostic is an optional,
# collapsed card above the first section until it is taken. A link opens the Professeur IA on this
# chapter. Nothing of the lesson is shown while the module gate is closed, except when the only reason
# is a read-only store (the lesson shows, every action is disabled).

import streamlit as st

from academy.engine import dashboard, rules
from academy.engine.mastery import Gate
from academy.store import events as ev
from academy.ui import state as S
from academy.ui import texts as T
from academy.ui import widgets as W
from academy.ui.screens import courses

SCREEN = 'chapitre'


def _section_index(sections: tuple, wanted: str, read: set[str]) -> int:
    if wanted:
        for index, section in enumerate(sections):
            if section.id == wanted or section.id.endswith(f'.{wanted}'):
                return index
    for index, section in enumerate(sections):
        if section.id not in read:
            return index
    return 0


def _diagnostic_card(ctx: S.Ctx, chapter, index: int) -> None:
    """The optional chapter diagnostic: its result once taken, else a collapsed card above the first
    section. It never holds the lesson back."""
    if not chapter.diagnostic:
        return
    target = f'{chapter.id}.DIAG'
    taken = any(record.assessment_id == target for record in ctx.state.attempts)
    if taken:
        found = ctx.state.chapters.get(chapter.id)
        if found is not None and found.diagnostic_pct is not None:
            st.caption(T.CHAPTER_DIAG_DONE.format(pct=dashboard.format_pct(found.diagnostic_pct)))
        return
    if index != 0:
        return
    with st.expander(T.CHAPTER_DIAG_TITLE, expanded=False):
        st.caption(T.CHAPTER_DIAG_TEXT.format(n=len({item.question_id for item in chapter.diagnostic}),
                                              m=rules.CHAPTER_DIAGNOSTIC_DURATION_MIN))
        gate = ctx.state.gates.get(target, Gate(False, ()))
        W.gate_box(gate)
        W.nav_button(T.CHAPTER_DIAG_GO, 'evaluation', key=S.widget_key(SCREEN, 'diag', chapter.id),
                     disabled=not gate.ok, m=chapter.module_id, c=chapter.id, e=target)


def _end(ctx: S.Ctx, chapter) -> None:
    with st.container(border=True):
        st.markdown(f'**{T.CHAPTER_END}**')
        st.markdown(T.CHAPTER_END_TEXT)
        cols = st.columns(2)
        with cols[0]:
            W.nav_button(T.CHAPTER_TO_EXERCISES, 'exercices', key=S.widget_key(SCREEN, 'toex', chapter.id),
                         disabled=not chapter.exercices, m=chapter.module_id, c=chapter.id)
        with cols[1]:
            W.nav_button(T.CHAPTER_TO_QUIZ, 'evaluation', key=S.widget_key(SCREEN, 'toquiz', chapter.id),
                         disabled=chapter.quiz is None, m=chapter.module_id, c=chapter.id, e=f'{chapter.id}.QUIZ')
        following = courses.next_chapter(ctx, chapter.id)
        if following is not None:
            label = T.CHAPTER_NEXT_CHAPTER if following.module_id == chapter.module_id else T.CHAPTER_NEXT_MODULE
            W.nav_button(label.format(titre=f'{following.id} — {following.titre}'), 'chapitre',
                         key=S.widget_key(SCREEN, 'nextch', chapter.id), primary=True,
                         m=following.module_id, c=following.id)
        else:
            W.nav_button(T.CHAPTER_BACK_COURSES, 'cours', key=S.widget_key(SCREEN, 'tocourses', chapter.id))


def _ask(chapter, section) -> None:
    """Link to the Professeur IA set on this chapter (mode cours); the section rides along so that
    the professor's "Retour : Leçon" comes back to it."""
    W.nav_button(T.CHAPTER_ASK, 'professeur', key=S.widget_key(SCREEN, 'ask', chapter.id),
                 mode='cours', m=chapter.module_id, c=chapter.id, s=section.id.split('.')[-1])
    st.caption(T.CHAPTER_ASK_HELP)


def _mark_read(ctx: S.Ctx, chapter, section, already: bool, following: str | None) -> None:
    """'J'ai étudié cette section' (section_read, deterministic id); then the next section is shown."""
    if already:
        st.caption(T.CHAPTER_ALREADY_READ)
        return
    disabled = not ctx.state.writable
    clicked = st.button(T.CHAPTER_READ, key=S.widget_key(SCREEN, 'read', section.id), type='primary',
                        disabled=disabled)
    if not clicked or disabled:
        return
    events = S.build_events(lambda: ev.new_event('section_read', payload={}, now=ctx.now,
                                                 event_id=ev.section_read_event_id(section.id),
                                                 module_id=chapter.module_id, ref_id=section.id))
    if events and S.commit(ctx, events):
        S.flash('success', T.CHAPTER_READ_DONE)
        S.go(SCREEN, m=chapter.module_id, c=chapter.id, s=following or section.id.split('.')[-1])
    st.rerun()


def render(ctx: S.Ctx) -> None:
    chapter_id = ctx.route.get('c', '')
    try:
        chapter = ctx.curriculum.chapter(chapter_id)
    except KeyError:
        W.back_button('cours', key=S.widget_key(SCREEN, 'back', 'none'))
        st.header(T.SCREEN_LABELS[SCREEN])
        st.warning(T.CHAPTER_UNKNOWN.format(id=chapter_id or '—'))
        return
    st.header(f'{chapter.id} — {chapter.titre}')
    gate = ctx.state.gates.get(chapter.module_id, Gate(False, ()))
    W.gate_box(gate)
    if not W.readable(gate):
        return
    lesson = chapter.lesson
    if lesson is None or not lesson.sections:
        st.info(T.CHAPTER_NO_LESSON)
        _end(ctx, chapter)
        return
    found = ctx.state.chapters.get(chapter.id)
    if found is not None:
        st.caption(T.CHAPTER_FACTS.format(etudie=T.YES if found.etudie else T.NO,
                                          compris=T.YES if found.compris else T.NO,
                                          valide=T.YES if found.valide else T.NO, read=found.sections_read,
                                          sections=found.sections_total, cp=found.checkpoints_ok,
                                          cp_total=found.checkpoints_total))
    read = W.sections_read(ctx, chapter.id)
    sections = lesson.sections
    index = _section_index(sections, ctx.route.get('s', ''), read)
    section = sections[index]
    _diagnostic_card(ctx, chapter, index)
    st.caption(T.CHAPTER_SECTION.format(k=index + 1, n=len(sections)))
    st.subheader(section.titre)
    W.lesson_section(ctx, chapter, section)
    st.divider()
    following = sections[index + 1].id.split('.')[-1] if index + 1 < len(sections) else None
    _mark_read(ctx, chapter, section, section.id in read, following)
    cols = st.columns(2)
    with cols[0]:
        if index > 0:
            W.nav_button(T.CHAPTER_PREV, SCREEN, key=S.widget_key(SCREEN, 'prev', section.id),
                         m=chapter.module_id, c=chapter.id, s=sections[index - 1].id.split('.')[-1])
    with cols[1]:
        if index + 1 < len(sections):
            W.nav_button(T.CHAPTER_NEXT, SCREEN, key=S.widget_key(SCREEN, 'next', section.id),
                         m=chapter.module_id, c=chapter.id, s=sections[index + 1].id.split('.')[-1])
    if index + 1 == len(sections):
        _end(ctx, chapter)
    st.divider()
    _ask(chapter, section)
