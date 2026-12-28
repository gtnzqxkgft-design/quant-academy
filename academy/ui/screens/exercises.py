from __future__ import annotations

# Screen 'exercices' (SPEC §9.2, §5.6): the list of a chapter's (or module's) exercises by level with
# their outcomes; one exercise item: statement, form, "Lu comme", `retour`, hints, then the solution
# and the abandon, each gated by the engine (assessment.solution_reason, ExerciseState flags).
# Only items whose usage is 'exercice' are ever rendered here (a crafted URL to an exam, quiz or
# diagnostic item shows nothing of it).

from collections.abc import Sequence

import streamlit as st

from academy.engine import assessment, dashboard, mastery, rules
from academy.engine.mastery import Gate
from academy.engine.model import Item
from academy.ui import state as S
from academy.ui import texts as T
from academy.ui import widgets as W

SCREEN = 'exercices'
_ALL = '__tous__'


def _scope(ctx: S.Ctx) -> tuple[str, str, list[Item]]:
    """(module id, title line, exercise items) of the route: a chapter when c is given, else a module."""
    chapter_id = ctx.route.get('c', '')
    module_id = ctx.route.get('m', '')
    if chapter_id:
        try:
            chapter = ctx.curriculum.chapter(chapter_id)
        except KeyError:
            return module_id, '', []
        return chapter.module_id, T.EX_SCOPE_CHAPTER.format(id=chapter.id, titre=chapter.titre), list(chapter.exercices)
    module = ctx.curriculum.modules.get(module_id)
    if module is None:
        return module_id, '', []
    items = [item for chapter in module.chapitres for item in chapter.exercices]
    return module.id, T.EX_SCOPE_MODULE.format(id=module.id, titre=module.titre), items


def _questions(items: Sequence[Item]) -> list[tuple[str, list[Item]]]:
    grouped: dict[str, list[Item]] = {}
    for item in items:
        if item.usage == 'exercice':
            grouped.setdefault(item.question_id, []).append(item)
    return list(grouped.items())


def _outcome(ctx: S.Ctx, items: Sequence[Item]) -> str:
    return mastery.best_outcome(ctx.state.exercises[item.id].outcome for item in items if item.id in ctx.state.exercises)


def _list(ctx: S.Ctx, module_id: str, title: str, items: list[Item]) -> None:
    st.subheader(title or T.EX_TITLE)
    questions = _questions(items)
    if not questions:
        st.info(T.EX_NONE)
        return
    filters = st.session_state.setdefault('qa_ex_filter', {})
    skills = sorted({skill for _qid, group in questions for item in group for skill in item.competences})
    cols = st.columns(3)
    niveau = cols[0].selectbox(T.EX_FILTER_LEVEL, options=[_ALL, 1, 2, 3, 4],
                               format_func=lambda v: T.EX_FILTER_ALL if v == _ALL else T.LEVEL.get(v, str(v)),
                               key=S.widget_key(SCREEN, 'flt', 'niveau'))
    competence = cols[1].selectbox(T.EX_FILTER_SKILL, options=[_ALL] + skills,
                                   format_func=lambda v: T.EX_FILTER_ALL if v == _ALL else v,
                                   key=S.widget_key(SCREEN, 'flt', 'competence'))
    statut = cols[2].selectbox(T.EX_FILTER_STATUS, options=[_ALL] + list(mastery.OUTCOMES),
                               format_func=lambda v: T.EX_FILTER_ALL if v == _ALL else dashboard.OUTCOME_LABELS.get(v, v),
                               key=S.widget_key(SCREEN, 'flt', 'statut'))
    filters.update({'niveau': niveau, 'competence': competence, 'statut': statut})
    counts: dict[str, int] = {}
    for _qid, group in questions:
        outcome = _outcome(ctx, group)
        counts[outcome] = counts.get(outcome, 0) + 1
    st.caption(T.EX_OUTCOMES.format(counts=', '.join(f'{dashboard.OUTCOME_LABELS.get(k, k)} {v}'
                                                       for k, v in sorted(counts.items(), key=lambda kv: mastery.outcome_rank(kv[0])))))
    for level in (1, 2, 3, 4):
        if niveau != _ALL and niveau != level:
            continue
        shown = [(qid, group) for qid, group in questions if group[0].niveau == level]
        if competence != _ALL:
            shown = [(qid, group) for qid, group in shown if competence in group[0].competences]
        if statut != _ALL:
            shown = [(qid, group) for qid, group in shown if _outcome(ctx, group) == statut]
        if not shown:
            continue
        st.markdown(f'**{T.LEVEL.get(level, level)}**')
        for question_id, group in shown:
            outcome = _outcome(ctx, group)
            try:
                served = assessment.serve_exercise(ctx.curriculum, ctx.state, question_id)
            except assessment.GateError:
                served = group[0].id
            row = st.columns([6, 2])
            with row[0]:
                st.markdown(T.EX_LIST_LINE.format(id=question_id, type=group[0].type,
                                                  outcome=dashboard.OUTCOME_LABELS.get(outcome, outcome)))
            with row[1]:
                W.nav_button(T.OPEN_SCREEN, SCREEN, key=S.widget_key(SCREEN, 'open', question_id),
                             m=module_id, c=ctx.route.get('c'), x=served)


def _feedback(item: Item, found: object) -> None:
    if not isinstance(found, dict):
        return
    if found.get('not_a_try'):
        st.warning(T.EX_NOT_A_TRY)
    status = found.get('status')
    if status == 'correct':
        st.success(T.EX_CORRECT)
    elif status == 'incorrect':
        st.error(T.EX_INCORRECT)
    for part_id, part_status, message in found.get('parts', ()):
        if item.type == 'probleme':
            st.caption(T.EX_PART_FEEDBACK.format(part=part_id, status=T.label(T.PART_STATUS, part_status)))
        if message:
            st.info(message)


def _answer(ctx: S.Ctx, item: Item, answers: dict) -> None:
    holder: dict[str, object] = {}

    def build() -> list:
        result, event = assessment.answer_exercise(ctx.curriculum, ctx.state, item.id, answers, ctx.now,
                                                   event_id=S.pending_id(f'ex:{item.id}'))
        holder['result'] = result
        holder['event'] = event
        return [event] if event is not None else []

    events = S.build_events(build)
    result = holder.get('result')
    if result is not None:
        parts = [(part.part_id, part.status, part.feedback or '') for part in result.parts]
        S.feedback_set(f'ex:{item.id}', {'status': result.status if holder.get('event') is not None else None,
                                         'not_a_try': holder.get('event') is None, 'parts': parts})
    if events:
        S.commit(ctx, events, pending_keys=[f'ex:{item.id}'])


def _item(ctx: S.Ctx, module_id: str) -> None:
    item_id = ctx.route.get('x', '')
    try:
        item = ctx.curriculum.item(item_id)
    except KeyError:
        st.warning(T.EX_UNKNOWN.format(id=item_id or '—'))
        return
    if item.usage != 'exercice':
        st.warning(T.EX_NOT_EXERCISE.format(id=item_id))
        return
    gate = ctx.state.gates.get(item.module_id or '', Gate(False, ()))
    W.gate_box(gate)
    if not W.readable(gate):
        return
    exercise = ctx.state.exercises.get(item.id)
    if exercise is None:
        st.warning(T.EX_UNKNOWN.format(id=item_id))
        return
    st.subheader(T.EX_HEADER.format(id=item.id, level=T.LEVEL.get(item.niveau, item.niveau)))
    st.caption(', '.join(item.competences))
    st.caption(T.EX_STATE.format(outcome=dashboard.OUTCOME_LABELS.get(exercise.outcome, exercise.outcome),
                                 tries=exercise.tries, hints=exercise.hints_revealed, hints_total=exercise.hints_total))
    nonce = f'{len(exercise.cycles)}'
    if item.in_app:
        W.md(item.enonce)
        st.info(T.EX_CODE_APP)
        return
    if item.type == 'code':
        W.md(item.enonce)
        lab = next((part.lab for part in item.parts if part.lab), '')
        st.info(T.EX_CODE.format(lab=lab))
        W.nav_button(T.EX_CODE_LAB, 'lab', key=S.widget_key(SCREEN, 'lab', item.id), m=item.module_id, c=item.chapter_id)
    else:
        if exercise.retry_at is not None and exercise.retry_at > ctx.now:
            st.info(T.EX_RETRY_AT.format(date=T.fmt_dt(exercise.retry_at)))
        disabled = not ctx.state.writable or not exercise.can_answer
        drafts = {part.id: S.draft_get(S.draft_key(f'ex{nonce}', item.id, part.id), '') for part in item.parts}
        answers = W.question_form(ctx, item, key=S.widget_key(SCREEN, 'q', item.id, nonce), drafts=drafts,
                                  submit_label=T.EX_SUBMIT, shuffle_seed=f'{item.id}|', disabled=disabled)
        _feedback(item, S.feedback_get(f'ex:{item.id}'))
        if answers is not None:
            for part_id, raw in answers.items():
                S.draft_set(S.draft_key(f'ex{nonce}', item.id, part_id), raw)
            _answer(ctx, item, dict(answers))
            st.rerun()
    _hints(ctx, item, exercise)
    _solution(ctx, item, exercise)


def _hints(ctx: S.Ctx, item: Item, exercise: mastery.ExerciseState) -> None:
    if not item.indices:
        return
    shown = min(exercise.hints_revealed, len(item.indices)) if exercise.cycle_open or exercise.tries else 0
    for index in range(shown):
        with st.container(border=True):
            st.markdown(f'**{T.EX_HINT.format(k=index + 1)}**')
            W.md(item.indices[index])
    if shown >= len(item.indices):
        return
    if not exercise.can_reveal_hint:
        st.caption(T.EX_HINT_LOCKED)
        return
    clicked = st.button(T.EX_HINT_SHOW.format(k=shown + 1), key=S.widget_key(SCREEN, 'hint', item.id, shown),
                        disabled=not ctx.state.writable)
    if not clicked:
        return
    events = S.build_events(lambda: assessment.reveal_hint(ctx.curriculum, ctx.state, item.id, shown, ctx.now,
                                                           event_id=S.pending_id(f'hint:{item.id}')))
    if events:
        S.commit(ctx, events, pending_keys=[f'hint:{item.id}'])
    st.rerun()


def _show_solution(item: Item) -> None:
    with st.container(border=True):
        st.markdown(f'**{T.EX_SOLUTION}**')
        W.md(item.solution)
        for part in item.parts:
            if part.solution and part.solution != item.solution:     # an atomic item's part repeats it
                if item.type == 'probleme':
                    st.markdown(f'**{part.id})**')
                W.md(part.solution)


def _solution(ctx: S.Ctx, item: Item, exercise: mastery.ExerciseState) -> None:
    if exercise.solution_revealed and not exercise.cycle_open:
        _show_solution(item)
        if exercise.retry_at is not None and exercise.retry_at > ctx.now:
            st.caption(T.EX_RETRY_AT.format(date=T.fmt_dt(exercise.retry_at)))
        return
    raison, reasons = assessment.solution_reason(exercise, ctx.now)
    writable = ctx.state.writable
    if raison is not None and exercise.can_reveal_solution:
        if st.button(T.EX_SOLUTION_SHOW, key=S.widget_key(SCREEN, 'sol', item.id, len(exercise.cycles)),
                     disabled=not writable):
            events = S.build_events(lambda: assessment.reveal_solution(
                ctx.curriculum, ctx.state, item.id, ctx.now, event_id=S.pending_id(f'sol:{item.id}')))
            if events:
                S.commit(ctx, events, pending_keys=[f'sol:{item.id}'])
            st.rerun()
    elif exercise.tries:
        st.caption(T.EX_SOLUTION_WHY.format(reason=T.SEP.join(reasons)))
    if not exercise.cycle_open:
        return
    confirm_key = f'abandon_ex:{item.id}'
    abandon_ok, abandon_reasons = assessment.solution_reason(exercise, ctx.now, abandon=True)
    if S.confirm_get() == confirm_key and abandon_ok is not None and exercise.can_abandon:
        st.warning(T.EX_ABANDON_CONFIRM.format(h=rules.EXERCISE_RETRY_AFTER_FAIL_H))
        cols = st.columns(2)
        confirmed = cols[0].button(T.CONFIRM, key=S.widget_key(SCREEN, 'abandon_ok', item.id), type='primary',
                                   disabled=not writable)
        cancelled = cols[1].button(T.CANCEL, key=S.widget_key(SCREEN, 'abandon_no', item.id))
        if cancelled:
            S.confirm_set(None)
            st.rerun()
        if confirmed:
            events = S.build_events(lambda: assessment.reveal_solution(
                ctx.curriculum, ctx.state, item.id, ctx.now, event_id=S.pending_id(f'sol:{item.id}'), abandon=True))
            if events:
                S.commit(ctx, events, pending_keys=[f'sol:{item.id}'])
            S.confirm_set(None)
            st.rerun()
        return
    if abandon_ok is not None and exercise.can_abandon:
        if st.button(T.EX_ABANDON, key=S.widget_key(SCREEN, 'abandon', item.id), disabled=not writable):
            S.confirm_set(confirm_key)
            st.rerun()
    elif exercise.wrong_tries:
        st.caption(T.EX_ABANDON_WHY.format(reason=T.SEP.join(abandon_reasons)))


def render(ctx: S.Ctx) -> None:
    module_id, title, items = _scope(ctx)
    if ctx.route.get('x'):
        W.back_button(SCREEN, key=S.widget_key(SCREEN, 'back', 'list'), m=module_id or None, c=ctx.route.get('c'))
        st.header(T.EX_TITLE)
        _item(ctx, module_id)
        return
    if ctx.route.get('c'):
        W.back_button('chapitre', key=S.widget_key(SCREEN, 'back', 'chapter'), m=module_id or None, c=ctx.route.get('c'))
    else:
        W.back_button('module', key=S.widget_key(SCREEN, 'back', 'module'), m=module_id or None)
    st.header(T.EX_TITLE)
    gate = ctx.state.gates.get(module_id, Gate(False, ())) if module_id else Gate(False, ())
    if not title:
        st.warning(T.EX_NONE)
        return
    if not W.readable(gate):
        st.subheader(title)
        W.gate_box(gate)
        return
    W.gate_box(gate)
    _list(ctx, module_id, title, items)
