from __future__ import annotations

# Tests of the reading helpers of the Cours screen (academy/ui/screens/courses.py, DECISIONS.md item 5)
# on the synthetic catalogue of mastery_kit.py: MATH-101 (C1, C2), MATH-102 (C1, prerequisite
# MATH-101), MATH-103 (fiche), PRO-101 (C1). A chapter is done when every section is read or when it
# is proven without reading (quiz passed, or validated); the resume card and the "next chapter" button
# never lead to a module whose lessons are closed.

from datetime import datetime

from mastery_kit import T0, Log, enrolled, hours

from academy.engine import mastery
from academy.ui import state as S
from academy.ui.screens import courses


def ctx_of(log: Log, at: datetime) -> S.Ctx:
    state = mastery.reduce(log.events, log.c, at)
    return S.Ctx(curriculum=log.c, store=None, state=state, now=at, embedded=False, route={},  # type: ignore[arg-type]
                 events=tuple(log.events))


def sections(log: Log, chapter_id: str) -> list[str]:
    return [section.id for section in log.c.chapter(chapter_id).lesson.sections]


def test_reading_order_skips_fiches_and_follows_the_month_then_the_department() -> None:
    log = enrolled()
    ids = [chapter.id for chapter in courses.reading_order(log.c)]
    assert ids[:3] == ['MATH-101.C1', 'MATH-101.C2', 'MATH-102.C1']
    assert 'PRO-101.C1' in ids and not any(chapter_id.startswith('MATH-103') for chapter_id in ids)


def test_resume_starts_at_the_first_open_chapter_then_follows_the_latest_section_read() -> None:
    log = enrolled()
    chapter, started = courses.resume_target(ctx_of(log, T0 + hours(1)))
    assert chapter is not None and chapter.id == 'MATH-101.C1' and not started
    log.read(sections(log, 'MATH-101.C2')[0], T0 + hours(2))
    chapter, started = courses.resume_target(ctx_of(log, T0 + hours(3)))
    assert chapter is not None and chapter.id == 'MATH-101.C2' and started


def test_a_quiz_passed_without_reading_counts_as_done() -> None:
    log = enrolled()
    log.pass_quiz('MATH-101.C1', T0 + hours(1))
    ctx = ctx_of(log, T0 + hours(2))
    chapter = log.c.chapter('MATH-101.C1')
    assert ctx.state.chapters['MATH-101.C1'].sections_read == 0
    assert courses._finished(ctx, chapter)
    assert courses._status_line(ctx, chapter) == 'quiz réussi'
    resumed, _started = courses.resume_target(ctx)
    assert resumed is not None and resumed.id == 'MATH-101.C2'


def test_next_chapter_never_leads_to_a_closed_module() -> None:
    log = enrolled()
    ctx = ctx_of(log, T0 + hours(1))
    assert not ctx.state.gates['MATH-102'].ok                     # MATH-101 not compris yet
    following = courses.next_chapter(ctx, 'MATH-101.C1')
    assert following is not None and following.id == 'MATH-101.C2'
    following = courses.next_chapter(ctx, 'MATH-101.C2')
    assert following is not None and following.module_id == 'PRO-101'
    log.pass_quiz('MATH-101.C1', T0 + hours(2))                   # one attempt at a time
    log.pass_quiz('MATH-101.C2', T0 + hours(2.5))
    ctx = ctx_of(log, T0 + hours(3))
    assert ctx.state.gates['MATH-102'].ok
    following = courses.next_chapter(ctx, 'MATH-101.C2')
    assert following is not None and following.id == 'MATH-102.C1'
    assert courses.next_chapter(ctx, 'NOPE-999.C1') is None
