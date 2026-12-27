from __future__ import annotations

# Screen 'cours' (DECISIONS.md item 5): the reading library and the default screen. Every written
# chapter, module by module in curriculum order, with its reading state and one button to open the
# lesson; a "resume" card on top. Nothing is required before reading a lesson: the diagnostics are
# optional (Aujourd'hui, and a collapsed card in the chapter). A module whose lessons gate is closed
# (prerequisites, read-only store aside) shows its reasons instead of the buttons.

import streamlit as st

from academy.engine import dashboard
from academy.engine.mastery import Gate
from academy.engine.model import Chapter, Curriculum, Module
from academy.ui import state as S
from academy.ui import texts as T
from academy.ui import widgets as W

SCREEN = 'cours'


def written_modules(curriculum: Curriculum) -> list[Module]:
    """Modules with at least one written lesson, in curriculum order (month, then department number)."""
    order = {dept_id: index for index, (dept_id, _t, _s, _n) in enumerate(dashboard.department_order(curriculum))}
    found = [module for module in curriculum.modules.values()
             if module.statut == 'redige' and any(chapter.lesson is not None for chapter in module.chapitres)]
    return sorted(found, key=lambda m: (m.mois_debut, order.get(m.departement or m.id.split('-', 1)[0], 99), m.id))


def reading_order(curriculum: Curriculum) -> list[Chapter]:
    """Every chapter with a written lesson, in the order of the Cours screen."""
    return [chapter for module in written_modules(curriculum) for chapter in module.chapitres
            if chapter.lesson is not None and chapter.lesson.sections]


def next_chapter(ctx: S.Ctx, chapter_id: str) -> Chapter | None:
    """The chapter after chapter_id in the reading order whose module lessons are open (the next one
    in the module, else the first open chapter of a following module); None at the end."""
    chapters = reading_order(ctx.curriculum)
    ids = [chapter.id for chapter in chapters]
    if chapter_id not in ids:
        return None
    for chapter in chapters[ids.index(chapter_id) + 1:]:
        if _open_module(ctx, ctx.curriculum.modules[chapter.module_id]):
            return chapter
    return None


def _read_counts(ctx: S.Ctx, chapter: Chapter) -> tuple[int, int]:
    found = ctx.state.chapters.get(chapter.id)
    total = len(chapter.lesson.sections) if chapter.lesson is not None else 0
    if found is None:
        return 0, total
    return min(found.sections_read, total), total


def _finished(ctx: S.Ctx, chapter: Chapter) -> bool:
    """Every section read, or the chapter proven without reading (quiz passed, or validated)."""
    found = ctx.state.chapters.get(chapter.id)
    if found is not None and (found.compris or found.valide):
        return True
    read, total = _read_counts(ctx, chapter)
    return total > 0 and read >= total


def _open_module(ctx: S.Ctx, module: Module) -> bool:
    return W.readable(ctx.state.gates.get(module.id, Gate(False, ())))


def resume_target(ctx: S.Ctx) -> tuple[Chapter | None, bool]:
    """(chapter to open, started). The chapter of the latest section read when it is not finished,
    else the next unfinished chapter after it, else the first unfinished chapter of an open module."""
    chapters = [chapter for chapter in reading_order(ctx.curriculum)
                if _open_module(ctx, ctx.curriculum.modules[chapter.module_id])]
    if not chapters:
        return None, False
    ids = [chapter.id for chapter in chapters]
    last: str | None = None
    for event in ctx.events:
        if event.kind == 'section_read' and event.ref_id:
            chapter_id = event.ref_id.rsplit('.', 1)[0]
            if chapter_id in ids:
                last = chapter_id
    start = ids.index(last) if last is not None else 0
    for chapter in chapters[start:] + chapters[:start]:
        if not _finished(ctx, chapter):
            return chapter, last is not None
    return None, True


def _status_line(ctx: S.Ctx, chapter: Chapter) -> str:
    if chapter.lesson is None or not chapter.lesson.sections:
        return T.COURSES_NO_LESSON
    found = ctx.state.chapters.get(chapter.id)
    read, total = _read_counts(ctx, chapter)
    proven = None
    if found is not None and found.valide:
        proven = T.COURSES_VALIDATED
    elif found is not None and found.compris:
        proven = T.COURSES_UNDERSTOOD
    if total and read >= total:
        return T.COURSES_READ_AND.format(etat=proven) if proven else T.COURSES_READ
    if proven:
        return proven
    if read:
        return T.COURSES_IN_PROGRESS.format(read=read, n=total)
    return T.COURSES_NOT_STARTED.format(n=total, duree=T.fmt_hours(chapter.duree_min / 60))


def _resume(ctx: S.Ctx) -> None:
    chapter, started = resume_target(ctx)
    with st.container(border=True):
        if chapter is None:
            if started:
                st.caption(T.COURSES_ALL_READ)
            else:
                st.caption(T.COURSES_ALL_CLOSED if reading_order(ctx.curriculum) else T.COURSES_NONE)
            return
        module = ctx.curriculum.modules[chapter.module_id]
        st.caption(T.COURSES_RESUME if started else T.COURSES_START)
        st.markdown(T.COURSES_RESUME_LINE.format(chapitre=chapter.id, titre=chapter.titre, module=module.titre))
        st.caption(_status_line(ctx, chapter))
        W.nav_button(T.COURSES_RESUME_GO, 'chapitre', key=S.widget_key(SCREEN, 'resume', chapter.id), primary=True,
                     m=chapter.module_id, c=chapter.id)


def _module(ctx: S.Ctx, module: Module, department: str) -> None:
    chapters = [chapter for chapter in module.chapitres]
    lus = sum(1 for chapter in chapters if _finished(ctx, chapter))
    st.subheader(T.COURSES_MODULE.format(titre=module.titre))
    st.caption(T.COURSES_MODULE_LINE.format(id=module.id, departement=department, lus=lus, total=len(chapters)))
    gate = ctx.state.gates.get(module.id, Gate(False, ()))
    if not W.readable(gate):
        st.caption(T.COURSES_LOCKED.format(reasons=T.SEP.join(gate.reasons) or T.EVAL_GATE_CLOSED))
        return
    for index, chapter in enumerate(chapters, start=1):
        cols = st.columns([6, 2], vertical_alignment='center')
        with cols[0]:
            st.markdown(T.COURSES_CHAPTER.format(k=index, titre=chapter.titre))
            st.caption(_status_line(ctx, chapter))
        with cols[1]:
            has_lesson = chapter.lesson is not None and bool(chapter.lesson.sections)
            read, total = _read_counts(ctx, chapter)
            label = T.COURSES_REREAD if total and read >= total else T.COURSES_CONTINUE if read else T.COURSES_OPEN
            W.nav_button(label, 'chapitre', key=S.widget_key(SCREEN, 'open', chapter.id), disabled=not has_lesson,
                         m=module.id, c=chapter.id)


def render(ctx: S.Ctx) -> None:
    st.header(T.COURSES_TITLE)
    st.caption(T.COURSES_INTRO)
    _resume(ctx)
    titles = {dept_id: titre for dept_id, titre, _separe, _numero in dashboard.department_order(ctx.curriculum)}
    for module in written_modules(ctx.curriculum):
        department = titles.get(module.departement or module.id.split('-', 1)[0], module.departement)
        _module(ctx, module, department)
    later = sum(1 for module in ctx.curriculum.modules.values() if module.statut == 'fiche')
    if later:
        st.divider()
        st.caption(T.COURSES_LATER.format(n=later))
