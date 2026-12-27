from __future__ import annotations

# Screen 'evaluation' (SPEC §9.2, §5.3, §5.4): before / paper (ONE form) / confirmation / correction
# or skill report / error classification / dispute / rubric status.
#
# While an attempt is open, render_academy shows only this screen (the lock), whatever the route.
# During an attempt nothing shows a key or a solution: the paper is built from
# assessment.public_paper (public views); the correction shows keys and solutions only when the
# record says correction_released.

import re
from collections.abc import Mapping

import streamlit as st

from academy.engine import assessment, dashboard, mastery, rules
from academy.engine.mastery import AttemptRecord, Gate, OpenAttempt
from academy.engine.model import Item, Part, RawAnswer, module_of_id
from academy.store import events as ev
from academy.store.events import EventError
from academy.ui import state as S
from academy.ui import texts as T
from academy.ui import widgets as W

SCREEN = 'evaluation'
_DETAIL_RE = re.compile(r'^[a-z0-9_]+\Z')
_PASS_PCT: Mapping[str, float] = {
    'examen': rules.MODULE_PASS_PCT, 'quiz': rules.QUIZ_PASS_PCT, 'reevaluation': rules.REEVAL_PASS_PCT,
    'cumulatif': rules.CUMULATIVE_PASS_PCT,
}


# --- Helpers ---------------------------------------------------------------------------------------------

def _title(kind: str, assessment_id: str) -> str:
    return f'{T.label(T.KIND, kind)} — {assessment_id}'


def _back(ctx: S.Ctx) -> None:
    module_id = ctx.route.get('m')
    chapter_id = ctx.route.get('c')
    if chapter_id:
        W.back_button('chapitre', key=S.widget_key(SCREEN, 'back', 'chapter'), m=module_id, c=chapter_id)
    elif module_id:
        W.back_button('module', key=S.widget_key(SCREEN, 'back', 'module'), m=module_id)
    else:
        W.back_button('aujourdhui', key=S.widget_key(SCREEN, 'back', 'today'))


def _changed(attempt: OpenAttempt, answers: Mapping[tuple[str, str], RawAnswer | None]) -> dict[tuple[str, str], RawAnswer | None]:
    """The submitted values that differ from the saved drafts (empty fields never saved are left out)."""
    found: dict[tuple[str, str], RawAnswer | None] = {}
    for key, raw in answers.items():
        if key in attempt.drafts:
            if attempt.drafts[key] != raw:
                found[key] = raw
        elif raw is None or raw not in ('', ()):
            found[key] = raw
    return found


def _fresh_ctx(ctx: S.Ctx) -> S.Ctx | None:
    """Force a sync (lab runs, other devices), then rebuild the context; None (with a flash) on failure."""
    if ctx.store.remote is not None:
        ctx.store.sync(force=True)
    S.drop_state()
    try:
        return S.get_ctx(ctx.embedded)
    except S.StartupError as exc:
        S.flash('error', exc.message)
        return None


def _duration(ctx: S.Ctx, assessment_id: str) -> int | None:
    try:
        return assessment.draw_paper(ctx.curriculum, ctx.state, assessment_id).duree_min
    except Exception:
        return None


def _skill_title(ctx: S.Ctx, skill_id: str) -> str:
    try:
        return f'{ctx.curriculum.skill(skill_id).titre} ({skill_id})'
    except KeyError:
        return skill_id


def _cell(text: object) -> str:
    return str(text).replace('|', '\\|').replace('\n', ' ')


# --- Before (§5.3 step 1) --------------------------------------------------------------------------------

def _covered(ctx: S.Ctx, assessment_id: str, kind: str) -> list[str]:
    if kind in ('examen', 'reevaluation'):
        module = ctx.curriculum.modules.get(assessment_id.split('.', 1)[0])
        return [skill.titre for skill in module.competences] if module is not None else []
    if kind in ('quiz', 'diagnostic_chapitre'):
        try:
            chapter = ctx.curriculum.chapter(assessment_id.rsplit('.', 1)[0])
        except KeyError:
            return []
        return [_skill_title(ctx, skill) for skill in chapter.competences]
    if kind == 'diagnostic_initial':
        diagnostic = ctx.curriculum.diagnostics.get(assessment_id)
        return list(diagnostic.modules) if diagnostic is not None else []
    return []


def _before(ctx: S.Ctx, assessment_id: str, kind: str) -> None:
    st.header(_title(kind, assessment_id))
    st.subheader(T.EVAL_BEFORE)
    minutes = _duration(ctx, assessment_id)
    lines = [T.EVAL_DURATION.format(n=minutes) if minutes is not None else T.EVAL_UNKNOWN_DURATION]
    if kind == 'examen':
        lines.append(T.EVAL_PASS_EXAM.format(**T.RULE_NUMBERS))
    elif kind in _PASS_PCT:
        lines.append(T.EVAL_PASS_SHORT.format(pct=f'{_PASS_PCT[kind]:g}'))
    else:
        lines.append(T.EVAL_INFORMATIVE)
    covered = _covered(ctx, assessment_id, kind)
    if covered:
        template = T.EVAL_SCOPE if kind == 'diagnostic_initial' else T.EVAL_SKILLS
        lines.append(template.format(skills=', '.join(covered), modules=', '.join(covered)))
    if kind in ('examen', 'reevaluation', 'cumulatif'):
        lines.append(T.EVAL_CALCULATOR_MIXED)
    st.markdown('\n'.join(f'- {line}' for line in lines))
    st.caption(T.EVAL_RULES)
    st.caption(T.EVAL_BANK_NOTE)
    gate = assessment.can_open(ctx.state, assessment_id)
    W.gate_box(gate)
    if kind == 'examen':
        module_state = ctx.state.modules.get(assessment_id[:-len('.EXAM')])
        if module_state is not None and module_state.direct_exam_available and not module_state.pret:
            st.caption(T.EVAL_DIRECT)
    _start(ctx, assessment_id, gate, minutes)
    _history(ctx, assessment_id)


def _start(ctx: S.Ctx, assessment_id: str, gate: Gate, minutes: int | None) -> None:
    pending = f'start:{assessment_id}'
    attempt_id = S.pending_id(pending)     # minted when the button is rendered (§9.3)
    disabled = not gate.ok or not ctx.state.writable
    if S.confirm_get() != pending:
        if st.button(T.EVAL_START, key=S.widget_key(SCREEN, 'start', assessment_id), type='primary', disabled=disabled):
            S.confirm_set(pending)
            st.rerun()
        return
    st.warning(T.EVAL_START_CONFIRM.format(n=minutes if minutes is not None else '?'))
    cols = st.columns(2)
    confirmed = cols[0].button(T.EVAL_START_OK, key=S.widget_key(SCREEN, 'start_ok', assessment_id), type='primary',
                               disabled=disabled)
    cancelled = cols[1].button(T.CANCEL, key=S.widget_key(SCREEN, 'start_no', assessment_id))
    if cancelled:
        S.confirm_set(None)
        st.rerun()
    if not confirmed or disabled:
        return
    S.confirm_set(None)
    fresh = _fresh_ctx(ctx)
    if fresh is None:
        st.rerun()
    events = S.build_events(lambda: assessment.start_attempt(fresh.curriculum, fresh.state, assessment_id, fresh.now,
                                                             attempt_id=attempt_id))
    if events and S.commit(fresh, events, pending_keys=[pending]):
        S.flash('info', T.EVAL_STARTED)
    st.rerun()


def _history(ctx: S.Ctx, assessment_id: str) -> None:
    records = [record for record in ctx.state.attempts if record.assessment_id == assessment_id]
    st.subheader(T.EVAL_ATTEMPTS)
    if not records:
        st.caption(T.EVAL_NO_ATTEMPT)
        return
    for record in sorted(records, key=lambda r: r.attempt_no, reverse=True):
        cols = st.columns([6, 2])
        with cols[0]:
            st.markdown(T.EVAL_ATTEMPT_LINE.format(date=T.fmt_day(record.submitted_at or record.started_at),
                                                   no=record.attempt_no, decision=T.label(T.DECISION, record.decision),
                                                   score=dashboard.format_pct(dashboard.attempt_score(record))))
        with cols[1]:
            W.nav_button(T.EVAL_SHOW_ATTEMPT, SCREEN, key=S.widget_key(SCREEN, 'show', record.attempt_id),
                         m=ctx.route.get('m'), c=ctx.route.get('c'), e=assessment_id, a=record.attempt_id)


# --- Open attempt (§5.3 steps 2 to 4, §5.4) -----------------------------------------------------------------

def _receipt(ctx: S.Ctx, text: str, *, handing_in: bool = False) -> bool:
    """Record a receipt pasted in the paper; False when it is refused or cannot be stored (the flash
    says why; on hand-in it also says that the copy was not handed in)."""
    if not text.strip():
        return True
    try:
        event = ev.parse_receipt(text)
    except EventError as exc:
        message = T.EVAL_RECEIPT_BAD.format(reason=getattr(exc, 'message', None) or exc)
        S.flash('error' if handing_in else 'warning',
                f'{message} {T.EVAL_RECEIPT_NOT_HANDED_IN}' if handing_in else message)
        return False
    if any(known.event_id == event.event_id for known in ctx.events):     # the field keeps its text
        S.flash('info', T.LAB_RECEIPT_KNOWN)
        return True
    if S.commit(ctx, [event], restamp=False):
        S.flash('success', T.EVAL_RECEIPT_ADDED)
        return True
    return False


def _save(ctx: S.Ctx, attempt: OpenAttempt, changed: Mapping[tuple[str, str], RawAnswer | None]) -> bool:
    """One answer_saved for the changed values; False (flash set) when refused."""
    if not changed:
        return True
    key = f'save:{attempt.attempt_id}'
    events = S.build_events(lambda: assessment.save_answers(ctx.state, changed, ctx.now, event_id=S.pending_id(key)))
    if events is None:
        return False
    return S.commit(ctx, events, pending_keys=[key])


def _submit(ctx: S.Ctx, attempt: OpenAttempt, closed_by: str, *, sans_aide: bool,
            answers: Mapping[tuple[str, str], RawAnswer | None]) -> None:
    fresh = _fresh_ctx(ctx)
    if fresh is None:
        st.rerun()
    current = fresh.state.open_attempt
    if current is None or current.attempt_id != attempt.attempt_id:
        S.flash('info', T.EVAL_CLOSED_ELSEWHERE)
        S.go(SCREEN, m=attempt.module_id, e=attempt.assessment_id, a=attempt.attempt_id)
    late = _changed(current, answers)
    events = S.build_events(lambda: assessment.submit_attempt(
        fresh.curriculum, fresh.state, fresh.now, closed_by=closed_by, sans_aide=sans_aide,   # type: ignore[arg-type]
        late_answers=late, lab_runs=S.lab_runs(fresh)))
    S.confirm_set(None)
    if events and S.commit(fresh, events):
        S.flash('success' if closed_by == 'rendu' else 'info',
                T.EVAL_HANDED_IN if closed_by == 'rendu' else T.EVAL_ABANDONED if closed_by == 'abandon' else T.CORR_ANNULE)
        S.go(SCREEN, m=attempt.module_id, e=attempt.assessment_id, a=attempt.attempt_id)
    st.rerun()


def _abandon(ctx: S.Ctx, attempt: OpenAttempt) -> None:
    key = f'abandon:{attempt.attempt_id}'
    writable = ctx.state.writable
    if S.confirm_get() != key:
        if st.button(T.EVAL_ABANDON, key=S.widget_key(SCREEN, 'abandon', attempt.attempt_id), disabled=not writable):
            S.confirm_set(key)
            st.rerun()
        return
    st.warning(T.EVAL_ABANDON_CONFIRM)
    cols = st.columns(2)
    confirmed = cols[0].button(T.CONFIRM, key=S.widget_key(SCREEN, 'abandon_ok', attempt.attempt_id), disabled=not writable)
    cancelled = cols[1].button(T.CANCEL, key=S.widget_key(SCREEN, 'abandon_no', attempt.attempt_id))
    if cancelled:
        S.confirm_set(None)
        st.rerun()
    if confirmed and writable:
        _submit(ctx, attempt, 'abandon', sans_aide=False, answers={})


def _open(ctx: S.Ctx, attempt: OpenAttempt) -> None:
    st.header(_title(attempt.kind, attempt.assessment_id))
    st.caption(T.EVAL_ATTEMPT_NO.format(no=attempt.paper.attempt_no) + ' ' + T.EVAL_LOCK)
    if not attempt.gate_ok:
        st.warning(T.EVAL_GATE_WAS_CLOSED.format(reasons=T.SEP.join(attempt.gate_reasons) or '—'))
    if attempt.other_open:
        st.warning(T.EVAL_OTHER_OPEN.format(ids=', '.join(attempt.other_open)))
    W.countdown(attempt)
    if attempt.expired:
        st.error(T.EVAL_EXPIRED)
    public = assessment.public_paper(ctx.curriculum, attempt.paper)
    if any(item is None for _entry, item in public):
        st.warning(T.CORR_ANNULE)
        if st.button(T.EVAL_CANCEL_COPY, key=S.widget_key(SCREEN, 'annule', attempt.attempt_id),
                     disabled=not ctx.state.writable):
            _submit(ctx, attempt, 'annule', sans_aide=False, answers={})
        return
    confirming = S.confirm_get() == f'rendre:{attempt.attempt_id}'
    action = W.paper_form(ctx, attempt, confirming=confirming)
    _abandon(ctx, attempt)
    if action is None:
        return
    changed = _changed(attempt, action.answers)
    if action.action == 'annuler':
        S.confirm_set(None)
        st.rerun()
    if action.action == 'confirmer':
        if _receipt(ctx, action.receipt, handing_in=True):
            _submit(ctx, attempt, 'rendu', sans_aide=action.sans_aide, answers=action.answers)
        # A refused receipt is never hidden behind 'Copie rendue.' (its code part would be graded
        # 'vide'): the copy stays open, its answers are saved, the confirmation stays on screen.
        if not attempt.expired:
            _save(ctx, attempt, changed)
        st.rerun()
    if action.action == 'enregistrer':
        _receipt(ctx, action.receipt)      # a pasted receipt is never ignored; its message is the one shown
    ok = True
    if not attempt.expired:
        ok = _save(ctx, attempt, changed)
    if not ok:
        st.rerun()
    if action.action == 'synchroniser':
        _receipt(ctx, action.receipt)
        if ctx.store.remote is not None:
            ctx.store.sync(force=True)
        S.drop_state()
        if S.confirm_get() is None and 'qa_flash' not in st.session_state:
            S.flash('success', T.EVAL_SYNCED)
        st.rerun()
    if action.action == 'rendre':
        S.confirm_set(f'rendre:{attempt.attempt_id}')
        st.rerun()
    if 'qa_flash' not in st.session_state:
        S.flash('success', T.EVAL_SAVED if changed else T.EVAL_NOTHING_CHANGED)
    st.rerun()


# --- Correction (§5.3 step 6) ----------------------------------------------------------------------------

def _raw_text(part: Part | None, raw: RawAnswer | None, status: str) -> str | None:
    """Readable form of a stored answer: choice texts for a choice part (Markdown), else None (echo raw)."""
    if raw is None or part is None or not part.choix or not isinstance(raw, tuple):
        return None
    texts = []
    for index in raw:
        try:
            texts.append(part.choix[int(index)].texte)
        except (IndexError, ValueError, TypeError):
            texts.append(str(index))
    bullet = '1.' if part.type == 'ordre' else '-'
    return '\n'.join(f'{bullet} {text}' for text in texts) if texts else None


def _content_part(ctx: S.Ctx, item_id: str, part_id: str) -> tuple[Item | None, Part | None]:
    try:
        item = ctx.curriculum.item(item_id)
    except KeyError:
        return None, None
    return item, next((part for part in item.parts if part.id == part_id), None)


def _non_conforme(record: AttemptRecord) -> str:
    why = []
    if not record.sans_aide:
        why.append(T.CORR_WHY_SANS_AIDE)
    if record.closed_by == 'abandon':
        why.append(T.CORR_WHY_ABANDON)
    if not record.gate_ok:
        why.append(T.CORR_WHY_GATE.format(reasons=T.SEP.join(record.gate_reasons) or '—'))
    return T.SEP.join(why) or '—'


def _figures(ctx: S.Ctx, record: AttemptRecord) -> None:
    if record.kind in mastery.INFORMATIVE_KINDS:
        st.caption(T.CORR_INFORMATIVE)
        found = ctx.state.diagnostics.get(record.assessment_id)
        if found is not None:
            st.markdown(T.DIAG_RESULT.format(answered=found.answered, total=found.total,
                                             pct=dashboard.format_pct(found.pct)))
            if found.by_module:
                st.caption(T.CORR_DIAG_BY_MODULE.format(modules=', '.join(
                    f'{module_id} {dashboard.format_pct(pct)}' for module_id, pct in found.by_module.items())))
        else:
            st.markdown(T.CORR_SCORES.format(auto=dashboard.format_pct(record.pct_auto),
                                             total=dashboard.format_pct(record.pct_total),
                                             prereq=dashboard.format_pct(record.pct_prerequis)))
        return
    st.markdown(T.CORR_SCORES.format(auto=dashboard.format_pct(record.pct_auto),
                                     total=dashboard.format_pct(record.pct_total),
                                     prereq=dashboard.format_pct(record.pct_prerequis)))
    need = _PASS_PCT.get(record.kind)
    score = dashboard.attempt_score(record)
    if need is not None and score is not None:
        st.markdown(T.CORR_THRESHOLD.format(need=f'{need:g}', got=dashboard.format_pct(score)))
    if record.floor:
        st.markdown(T.CORR_FLOOR.format(floors=', '.join(
            T.CORR_FLOOR_ITEM.format(skill=skill, correct=correct, total=total)
            for skill, (correct, total) in record.floor.items())))
    if record.rubric_source:
        st.caption(T.CORR_RUBRIC_SOURCE.format(source=record.rubric_source))
    if record.auto_evaluation_pct is not None:
        st.caption(T.CORR_AUTO_EVAL.format(pct=dashboard.format_pct(record.auto_evaluation_pct),
                                           label=dashboard.AUTO_EVAL_LABEL))


def _tables(ctx: S.Ctx, record: AttemptRecord) -> None:
    if record.by_skill:
        rows = [T.CORR_BY_SKILL] + [f'| {_cell(_skill_title(ctx, skill))} | {correct}/{total} |'
                                    for skill, (correct, total) in record.by_skill.items()]
        st.markdown('\n'.join(rows))
    if record.by_level:
        rows = [T.CORR_BY_LEVEL] + [f'| {_cell(T.LEVEL.get(level, level))} | {correct}/{total} |'
                                    for level, (correct, total) in sorted(record.by_level.items())]
        st.markdown('\n'.join(rows))
    if record.kind == 'cumulatif' and record.by_module:
        rows = [T.CORR_BY_MODULE] + [f'| {_cell(module_id)} | {correct}/{total} |'
                                     for module_id, (correct, total) in record.by_module.items()]
        st.markdown('\n'.join(rows))


def _family_title(ctx: S.Ctx, tag: str) -> str:
    family = tag.split(':', 1)[0]
    titre = ctx.curriculum.error_families.get(family)
    return f'{tag} ({titre})' if titre else tag


def _renvoi(ctx: S.Ctx, competences: tuple[str, ...]) -> str:
    found: list[str] = []
    for skill in competences:
        for chapter_id in ctx.curriculum.chapters_of_skill(skill):
            if chapter_id in found:
                continue
            found.append(chapter_id)
    labels = []
    for chapter_id in found:
        try:
            labels.append(f'{chapter_id} {ctx.curriculum.chapter(chapter_id).titre}')
        except KeyError:
            labels.append(chapter_id)
    return ', '.join(labels)


def _items(ctx: S.Ctx, record: AttemptRecord) -> None:
    released = record.correction_released
    st.caption(T.CORR_RELEASED if released else T.CORR_WITHHELD)
    order: list[str] = []
    for part in record.parts:
        if part.item_id not in order:
            order.append(part.item_id)
    for number, item_id in enumerate(order, start=1):
        parts = [part for part in record.parts if part.item_id == item_id]
        item, _unused = _content_part(ctx, item_id, '')
        with st.container(border=True):
            st.markdown(f'**{T.CORR_ITEM.format(k=number, item=item_id)}**')
            if item is None:
                st.caption(T.CORR_ITEM_GONE)
            else:
                W.md(item.enonce)
            for record_part in parts:
                content_item, content_part = _content_part(ctx, item_id, record_part.part_id)
                if content_item is not None and content_item.type == 'probleme' and content_part is not None:
                    W.md(f'**{content_part.id})** {content_part.enonce}')
                if record_part.type == 'code':
                    st.caption(T.CORR_CODE_ANSWER)
                else:
                    st.caption(T.CORR_YOUR_ANSWER)
                    if record_part.raw is None:
                        st.markdown(T.CORR_DONT_KNOW)
                    elif record_part.raw in ('', ()):
                        st.markdown(T.CORR_NO_ANSWER)
                    else:
                        choices = _raw_text(content_part, record_part.raw, record_part.status)
                        if choices is not None:
                            W.md(choices)
                        else:
                            W.echo(record_part.raw if isinstance(record_part.raw, str) else list(record_part.raw))
                points = record_part.awarded if record_part.auto else (record_part.rubric_points or 0.0)
                line = T.CORR_STATUS.format(status=T.label(T.PART_STATUS, record_part.status))
                if record_part.auto or record_part.rubric_points is not None:
                    line += ' — ' + T.CORR_POINTS.format(awarded=T.fmt_points(points), points=T.fmt_points(record_part.points))
                st.markdown(line)
                if record_part.error_tag:
                    st.caption(T.CORR_ERROR_TAG.format(tag=_family_title(ctx, record_part.error_tag)))
                if released:
                    if record_part.key:
                        W.md(T.CORR_KEY.format(key=record_part.key))
                    if (content_part is not None and content_part.solution
                            and (item is None or content_part.solution != item.solution)):   # atomic: shown once below
                        with st.expander(T.CORR_SOLUTION, expanded=False):
                            W.md(content_part.solution)
                elif record_part.status != 'correct':
                    renvoi = _renvoi(ctx, record_part.competences)
                    if renvoi:
                        st.caption(T.CORR_RENVOI.format(chapters=renvoi))
            if item is not None and item.renvoi and any(p.status != 'correct' for p in parts):
                st.caption(T.CORR_DIAG_RENVOI.format(renvoi=item.renvoi))
            if released and item is not None and item.solution:
                with st.expander(T.CORR_SOLUTION, expanded=False):
                    W.md(item.solution)


def _classify(ctx: S.Ctx, record: AttemptRecord) -> None:
    candidates = [part for part in record.parts if part.status == 'incorrect' and not part.error_tag and part.auto]
    if not candidates or not ctx.curriculum.error_families:
        return
    families = [''] + list(ctx.curriculum.error_families)
    disabled = not ctx.state.writable
    with st.expander(T.CLASSIFY_TITLE, expanded=False):
        st.caption(T.CLASSIFY_INTRO)
        with st.form(S.widget_key(SCREEN, 'classify', record.attempt_id), enter_to_submit=False):
            chosen: list[tuple[str, str, str, str]] = []
            for part in candidates:
                where = f'{part.item_id} {part.part_id}'.strip()
                cols = st.columns(2)
                family = cols[0].selectbox(T.CLASSIFY_FAMILY.format(item=part.item_id, part=part.part_id),
                                           options=families,
                                           format_func=lambda f: T.CLASSIFY_NONE if not f else
                                           f'{f} — {ctx.curriculum.error_families.get(f, "")}',
                                           key=S.widget_key(SCREEN, 'fam', f'{part.item_id}_{part.part_id}', record.attempt_id),
                                           disabled=disabled)
                detail = cols[1].text_input(T.CLASSIFY_DETAIL, key=S.widget_key(SCREEN, 'det', f'{part.item_id}_{part.part_id}',
                                                                                 record.attempt_id),
                                            disabled=disabled, max_chars=60)
                chosen.append((part.item_id, part.part_id, family, detail))
                del where
            submitted = st.form_submit_button(T.CLASSIFY_SUBMIT, disabled=disabled)
    if not submitted or disabled:
        return
    picked = [(item_id, part_id, family, detail.strip()) for item_id, part_id, family, detail in chosen if family]
    if not picked:
        S.flash('info', T.CLASSIFY_EMPTY)
        st.rerun()
    keys = [f'tag:{record.attempt_id}:{item_id}:{part_id}' for item_id, part_id, _f, _d in picked]

    def build() -> list:
        built = []
        for (item_id, part_id, family, detail), key in zip(picked, keys):
            suffix = detail if _DETAIL_RE.match(detail) else T.CLASSIFY_DEFAULT_DETAIL
            built.append(ev.new_event('error_tagged', payload={'item_id': item_id, 'part': part_id,
                                                               'tag': f'{family}:{suffix}'},
                                      now=ctx.now, event_id=S.pending_id(key), module_id=record.module_id,
                                      ref_id=record.attempt_id))
        return built

    events = S.build_events(build)
    if events and S.commit(ctx, events, pending_keys=keys):
        S.flash('success', T.CLASSIFY_DONE.format(n=len(events)))
    st.rerun()


def _dispute(ctx: S.Ctx, record: AttemptRecord) -> None:
    item_ids: list[str] = []
    for part in record.parts:
        if part.item_id not in item_ids:
            item_ids.append(part.item_id)
    if not item_ids:
        return
    disabled = not ctx.state.writable
    key = f'dispute:{record.attempt_id}'
    with st.expander(T.DISPUTE_TITLE, expanded=False):
        with st.form(S.widget_key(SCREEN, 'dispute', record.attempt_id, S.pending_id(key)[:8]), enter_to_submit=False):
            item_id = st.selectbox(T.DISPUTE_ITEM, options=item_ids, key=S.widget_key(SCREEN, 'dispute_item', record.attempt_id),
                                   disabled=disabled)
            comment = st.text_area(T.DISPUTE_COMMENT, key=S.widget_key(SCREEN, 'dispute_text', record.attempt_id,
                                                                       S.pending_id(key)[:8]),
                                   disabled=disabled, max_chars=2000)
            submitted = st.form_submit_button(T.DISPUTE_SUBMIT, disabled=disabled)
    if not submitted or disabled:
        return
    if not comment.strip():
        S.flash('warning', T.DISPUTE_EMPTY)
        st.rerun()
    parts = [part for part in record.parts if part.item_id == item_id]
    if len(parts) == 1:
        raw: RawAnswer | None = parts[0].raw
    else:
        raw = T.SEP.join(f'{part.part_id}: {_raw_plain(part.raw)}' for part in parts)
    events = S.build_events(lambda: ev.new_event(
        'item_disputed', payload={'attempt_id': record.attempt_id, 'raw': list(raw) if isinstance(raw, tuple) else raw,
                                  'commentaire': comment.strip()},
        now=ctx.now, event_id=S.pending_id(key), module_id=module_of_id(item_id), ref_id=item_id))
    if events and S.commit(ctx, events, pending_keys=[key]):
        S.flash('success', T.DISPUTE_DONE)
    st.rerun()


def _raw_plain(raw: RawAnswer | None) -> str:
    if raw is None:
        return ''
    if isinstance(raw, str):
        return raw
    return ', '.join(str(index + 1) for index in raw)


def _auto_evaluation(ctx: S.Ctx, record: AttemptRecord) -> None:
    open_parts = [part for part in record.parts if not part.auto]
    if not open_parts:
        return
    disabled = not ctx.state.writable
    key = f'rubric:{record.attempt_id}'
    with st.expander(T.AUTOEVAL_TITLE, expanded=False):
        st.caption(T.AUTOEVAL_INTRO)
        grades: list[assessment.RubricGrade] = []
        with st.form(S.widget_key(SCREEN, 'autoeval', record.attempt_id, S.pending_id(key)[:8]), enter_to_submit=False):
            for part in open_parts:
                _item, content_part = _content_part(ctx, part.item_id, part.part_id)
                st.markdown(f'**{part.item_id} {part.part_id}**')
                if content_part is None:
                    st.caption(T.CORR_ITEM_GONE)
                    continue
                for index, critere in enumerate(content_part.criteres):
                    ok = st.checkbox(critere.texte, key=S.widget_key(SCREEN, 'crit', f'{part.item_id}_{part.part_id}_{index}',
                                                                      record.attempt_id), disabled=disabled)
                    grades.append(assessment.RubricGrade(part.item_id, part.part_id, index, bool(ok)))
            submitted = st.form_submit_button(T.AUTOEVAL_SUBMIT, disabled=disabled)
    if not submitted or disabled:
        return
    events = S.build_events(lambda: assessment.grade_rubric(
        ctx.curriculum, ctx.state, record.attempt_id, grades, source='auto_evaluation',
        empreinte=assessment.attempt_empreinte(record), now=ctx.now, event_id=S.pending_id(key)))
    if events and S.commit(ctx, events, pending_keys=[key]):
        S.flash('success', T.AUTOEVAL_DONE)
    st.rerun()


def _correction(ctx: S.Ctx, record: AttemptRecord) -> None:
    st.header(_title(record.kind, record.assessment_id))
    st.subheader(T.CORR_TITLE if record.correction_released else T.CORR_REPORT_TITLE)
    st.caption(T.CORR_HEADER.format(kind=T.label(T.KIND, record.kind), aid=record.assessment_id, no=record.attempt_no,
                                    date=T.fmt_dt(record.submitted_at or record.started_at))
               + ' — ' + T.label(T.CLOSED_BY, record.closed_by))
    cols = st.columns([2, 6])
    with cols[0]:
        W.status_pill(record.decision, T.label(T.DECISION, record.decision))
    with cols[1]:
        st.markdown(T.CORR_DECISION.format(decision=T.label(T.DECISION, record.decision)))
    if record.decision == 'annule':
        st.info(T.CORR_ANNULE)
        return
    if record.decision == 'non_conforme':
        st.warning(T.CORR_NON_CONFORME.format(why=_non_conforme(record)))
    if record.content_changed:
        st.caption(T.CORR_CONTENT_CHANGED)
    if record.rules_version != rules.RULES_VERSION:
        st.caption(T.CORR_PAST_RULES.format(n=record.rules_version))
    if record.awaiting_rubric and record.conforme:
        st.info(T.CORR_AWAITING)
        W.nav_button(T.CORR_AWAITING_GO, 'professeur', key=S.widget_key(SCREEN, 'brief', record.attempt_id),
                     m=record.module_id, mode='correction', cible=record.attempt_id)
    _figures(ctx, record)
    _tables(ctx, record)
    _items(ctx, record)
    _classify(ctx, record)
    _dispute(ctx, record)
    _auto_evaluation(ctx, record)


# --- Entry ------------------------------------------------------------------------------------------------

def render(ctx: S.Ctx) -> None:
    attempt = ctx.state.open_attempt
    if attempt is not None:
        _open(ctx, attempt)
        return
    _back(ctx)
    assessment_id = ctx.route.get('e', '')
    attempt_id = ctx.route.get('a', '')
    if attempt_id:
        record = next((r for r in ctx.state.attempts if r.attempt_id == attempt_id), None)
        if record is not None:
            _correction(ctx, record)
            return
    if not assessment_id:
        st.header(T.SCREEN_LABELS[SCREEN])
        st.warning(T.EVAL_UNKNOWN.format(id='—'))
        return
    try:
        kind = mastery.assessment_kind(assessment_id)
    except ValueError:
        st.header(T.SCREEN_LABELS[SCREEN])
        st.warning(T.EVAL_UNKNOWN.format(id=assessment_id))
        return
    if kind in ('dossier', 'projet'):
        st.header(_title(kind, assessment_id))
        st.info(T.EVAL_NO_PAPER.format(id=assessment_id))
        W.nav_button(T.OPEN_SCREEN, 'projets', key=S.widget_key(SCREEN, 'project', assessment_id), p=assessment_id)
        return
    _before(ctx, assessment_id, kind)
