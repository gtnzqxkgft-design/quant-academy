from __future__ import annotations

# Shared widgets of the Quant Academy UI (SPEC §9.4).
#
# =================================================================================================
# API FOR SCREEN AUTHORS
# =================================================================================================
#   PaperAction                         what paper_form returns on submit (action, answers, receipt, sans_aide)
#   md(text)                            content Markdown with KaTeX, never HTML (unsafe_allow_html=False)
#   echo(text)                          student-typed text, shown verbatim (st.code, no Markdown)
#   lesson_section(ctx, chapter, section)
#                                       the blocks of one section with the rules of §3.3, checkpoints included
#                                       (a checkpoint answer is committed and the page reruns)
#   question_form(ctx, item, *, key, drafts, submit_label, shuffle_seed, disabled=False)
#                                       one item (public view) in ONE st.form(enter_to_submit=False); returns
#                                       {part id: raw} on submit, else None
#   paper_form(ctx, attempt, *, confirming) -> PaperAction | None
#                                       the whole paper in ONE st.form(enter_to_submit=False), §5.3 buttons
#   countdown(attempt)                  @st.fragment(run_every=rules.COUNTDOWN_REFRESH_S): remaining time
#   lu_comme(part, raw)                 'Lu comme : $…$' (+ note) or the French parse message
#   gate_box(gate)                      the reasons why something is closed (nothing when open)
#   readable(gate)                      True when the gate is open, or closed only because the store is
#                                       read-only: lessons and exercises stay visible, every action disabled
#   status_pill(statut) / pill_html(statut)   coloured label (.qa1-pill classes of assets/style.css)
#   store_banner(status)                persistent lines for incomplete, non-durable, read-only, unsynced,
#                                       conflicts (§7.4); the unsynced line has a JSON download button
#   nav_button(label, screen, *, key, primary=False, disabled=False, **params)
#                                       button that changes the route through an on_click callback
#   back_button(screen, *, key, **params)   'Retour : <screen label>'
#   sections_read(ctx, chapter_id)      set of full section ids with a section_read event
#   checkpoint_last(ctx, checkpoint_id) latest (status, raw) of a checkpoint, or None
#
# Every widget key follows state.widget_key: 'qa_w_<screen>_<name>_<id>_<nonce>'.

import html
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Literal

import streamlit as st

from academy.engine import assessment, content, grading, rules
from academy.engine.mastery import MSG_READ_ONLY, Gate, OpenAttempt
from academy.engine.mathparse import ParseError
from academy.engine.model import Item, Part, RawAnswer
from academy.store.store import StoreStatus
from academy.ui import state as S
from academy.ui import texts as T

_PREVIEWED = grading.MATH_TYPES
_TYPED = (*_PREVIEWED, 'texte')


@dataclass(frozen=True)
class PaperAction:
    action: Literal['enregistrer', 'synchroniser', 'rendre', 'confirmer', 'annuler']
    answers: Mapping[tuple[str, str], RawAnswer | None]   # every field of the paper, as submitted
    receipt: str
    sans_aide: bool


# --- Text ------------------------------------------------------------------------------------------------

def md(text: str) -> None:
    """Render content Markdown (KaTeX) without HTML."""
    if text and text.strip():
        st.markdown(text)


def echo(text: object) -> None:
    """Show student-typed text verbatim (never interpreted as Markdown or HTML)."""
    st.code(str(text), language=None, wrap_lines=True)


def pill_html(statut: str, label: str | None = None) -> str:
    colour = T.PILL_COLOURS.get(statut, 'gray')
    shown = label if label is not None else T.MODULE_STATUS.get(statut) or T.CHAPTER_STATUS.get(statut) \
        or T.DECISION.get(statut) or T.PROJECT_STATUS.get(statut) or statut
    return f'<span class="qa1-pill {colour}">{html.escape(shown)}</span>'


def status_pill(statut: str, label: str | None = None) -> None:
    """Small coloured label for a status (reuses .qa1-pill classes)."""
    st.markdown(pill_html(statut, label), unsafe_allow_html=True)


def gate_box(gate: Gate) -> None:
    """List the reasons why something is closed."""
    if gate.ok:
        return
    reasons = '\n'.join(f'- {reason}' for reason in gate.reasons) or f'- {T.EVAL_GATE_CLOSED}'
    st.warning(f'{T.CLOSED_BECAUSE}\n\n{reasons}')


def readable(gate: Gate) -> bool:
    """Open, or closed only by a read-only store (§7.4: the content shows, every action is disabled)."""
    return gate.ok or (bool(gate.reasons) and all(reason == MSG_READ_ONLY for reason in gate.reasons))


def store_banner(status: StoreStatus | None, *, export: bytes | None = None) -> None:
    """Persistent lines for incomplete, non-durable, read-only, unsynced storage and conflicts (§7.4)."""
    if status is None:
        return
    if not status.complete:
        st.error(T.BANNER_REMOTE_ROWS_REJECTED if status.pulled else T.BANNER_INCOMPLETE)
    if not status.writable:
        st.error(T.BANNER_READ_ONLY)
    if not status.durable:
        st.warning(T.BANNER_NOT_DURABLE)
    if status.unsynced > 0:
        cols = st.columns([3, 2])
        cols[0].warning(T.BANNER_UNSYNCED.format(n=status.unsynced))
        if export is not None:
            cols[1].download_button(T.BANNER_UNSYNCED_DOWNLOAD, data=export, file_name='quant_academy_progression.json',
                                    mime='application/json', key='qa_w_banner_export_0_0')
    if status.conflicts > 0:
        st.warning(T.BANNER_CONFLICTS.format(n=status.conflicts))


# --- Navigation ------------------------------------------------------------------------------------------

def nav_button(label: str, screen: str, *, key: str, primary: bool = False, disabled: bool = False,
               width: str = 'content', **params: str | None) -> None:
    """A button that changes the route (on_click callback; Streamlit reruns after it)."""
    st.button(label, key=key, type='primary' if primary else 'secondary', disabled=disabled, width=width,
              on_click=S.set_route, args=(screen,), kwargs={k: v for k, v in params.items() if v})


def back_button(screen: str, *, key: str, **params: str | None) -> None:
    """'Retour : <label of the screen>'."""
    nav_button(T.BACK_TO.format(target=T.SCREEN_LABELS.get(screen, screen)), screen, key=key, **params)


# --- Event lookups ---------------------------------------------------------------------------------------

def sections_read(ctx: S.Ctx, chapter_id: str) -> set[str]:
    prefix = f'{chapter_id}.'
    return {event.ref_id for event in ctx.events
            if event.kind == 'section_read' and event.ref_id and event.ref_id.startswith(prefix)}


def checkpoint_last(ctx: S.Ctx, checkpoint_id: str) -> tuple[str, str] | None:
    found: tuple[str, str] | None = None
    for event in ctx.events:
        if event.kind == 'checkpoint_answered' and event.ref_id == checkpoint_id:
            found = (str(event.payload.get('status', '')), str(event.payload.get('raw', '')))
    return found


def checkpoint_ever_correct(ctx: S.Ctx, checkpoint_id: str) -> bool:
    return any(event.kind == 'checkpoint_answered' and event.ref_id == checkpoint_id
               and event.payload.get('status') == 'correct' for event in ctx.events)


# --- Answers ---------------------------------------------------------------------------------------------

def lu_comme(part: Part, raw: object) -> None:
    """Show 'Lu comme : $…$' with the count note, or the French parse message."""
    if part.type not in _PREVIEWED or not isinstance(raw, str) or not raw.strip():
        return
    try:
        found = grading.preview(part, raw)
    except ParseError as exc:
        st.caption(exc.message_fr)
        return
    except Exception:
        return
    if not found.latex:
        return
    if found.note:
        st.caption(T.EVAL_LU_COMME_NOTE.format(latex=found.latex, note=found.note))
    else:
        st.caption(T.EVAL_LU_COMME.format(latex=found.latex))


def _choice_label(part: Part, index: int) -> str:
    try:
        text = part.choix[index].texte
    except IndexError:
        return str(index + 1)
    if part.type == 'ordre' and part.forme == grading.CODE:      # a line of a program keeps its indentation
        return '`' + text.replace(' ', '\u00a0') + '`'
    return text


def part_input(part: Part, *, key: str, value: RawAnswer | None, order: tuple[int, ...], disabled: bool,
               label: str) -> RawAnswer | None:
    """One answer field for a part; returns its raw value ('' or () when empty; None never)."""
    if part.type == 'qcm':
        selected = value[0] if isinstance(value, tuple) and value else None
        index = order.index(selected) if selected in order else None
        choice = st.radio(label or T.EVAL_CHOICE, options=list(order), index=index, key=key, disabled=disabled,
                          format_func=lambda i: _choice_label(part, i))
        return (int(choice),) if choice is not None else ()
    if part.type == 'qcm_multi':
        st.markdown(f'*{label or T.EVAL_CHOICES}*' if label else f'*{T.EVAL_CHOICES}*')
        chosen: list[int] = []
        current = set(value) if isinstance(value, tuple) else set()
        for position, index in enumerate(order):
            if st.checkbox(_choice_label(part, index), value=index in current, key=f'{key}_{position}',
                           disabled=disabled):
                chosen.append(index)
        return tuple(sorted(chosen))
    if part.type == 'ordre':
        current = [index for index in value if index in order] if isinstance(value, tuple) else []
        ranked = st.multiselect(label or T.EVAL_ORDER, options=list(order), default=current, key=key, disabled=disabled,
                                help=T.EVAL_ORDER, format_func=lambda i: _choice_label(part, i))
        return tuple(int(index) for index in ranked)
    if part.affiche is not None:                 # what this program prints, one or several lines
        st.code(part.affiche, language='python')
        return st.text_area(label or T.EVAL_ANSWER, value=value if isinstance(value, str) else '', key=key,
                            disabled=disabled, max_chars=rules.STORED_ANSWER_MAX_CHARS)
    if part.type == 'ouverte':
        text = st.text_area(label or T.EVAL_ANSWER_OPEN, value=value if isinstance(value, str) else '', key=key,
                            disabled=disabled, height=220, help=T.EVAL_ANSWER_OPEN_HELP,
                            max_chars=rules.STORED_ANSWER_MAX_CHARS)
        return text
    help_text = T.EVAL_UNIT.format(unite=part.unite) if part.unite else None
    text = st.text_input(label or T.EVAL_ANSWER, value=value if isinstance(value, str) else '', key=key,
                         disabled=disabled, placeholder=T.PLACEHOLDERS.get(part.type, ''), help=help_text,
                         max_chars=rules.STORED_ANSWER_MAX_CHARS)
    return text


def _part_label(item: Item, part: Part) -> str:
    return T.EVAL_PART.format(part=part.id) if item.type == 'probleme' else ''


def question_form(ctx: S.Ctx, item: Item, *, key: str, drafts: Mapping[str, RawAnswer], submit_label: str,
                  shuffle_seed: str, disabled: bool = False) -> Mapping[str, RawAnswer] | None:
    """Render one exercise item (public view) in its own st.form(enter_to_submit=False); return the
    answers by part on submit. Choice options are shuffled with choice_order(n, shuffle_seed + part id)."""
    public = grading.public_view(item)
    answers: dict[str, RawAnswer] = {}
    with st.form(key, enter_to_submit=False, clear_on_submit=False):
        md(public.enonce)
        for part in public.parts:
            if public.type == 'probleme':
                md(f'**{part.id})** {part.enonce}')
            if part.type == 'code':
                st.info(T.EX_CODE.format(lab=part.lab) if part.lab else T.EX_CODE_APP)
                continue
            if part.type == 'ouverte':
                st.caption(T.EX_OPEN_PART)
            order = grading.display_order(part, f'{shuffle_seed}{part.id}')
            label = T.EVAL_PART.format(part=part.id) + ' — ' + T.EVAL_ANSWER if public.type == 'probleme' else T.EVAL_ANSWER
            value = part_input(part, key=f'{key}_{part.id or "0"}', value=drafts.get(part.id), order=order,
                               disabled=disabled, label=label)
            answers[part.id] = value
            lu_comme(part, drafts.get(part.id))
        submitted = st.form_submit_button(submit_label, type='primary', disabled=disabled)
    if submitted and not disabled:
        return answers
    return None


# --- Lessons ---------------------------------------------------------------------------------------------

def _box(title: str, body: str, *, caption: str = '') -> None:
    with st.container(border=True):
        st.markdown(f'**{title}**')
        md(body)
        if caption:
            st.caption(caption)


def _titled(kind: str, attrs: Mapping[str, str]) -> str:
    base = T.BLOCK_TITLES.get(kind, kind)
    titre = attrs.get('titre', '').strip()
    return f'{base} — {titre}' if titre else base


def _reference_title(ctx: S.Ctx, ref_id: str) -> str:
    reference = ctx.curriculum.references.get(ref_id)
    return reference.titre if reference is not None else ref_id


def references_block(ctx: S.Ctx, chapter_id: str, citations: tuple) -> None:
    """Citations with the registry entry and their status (§3.3)."""
    st.markdown(f"**{T.BLOCK_TITLES['references']}**")
    lines: list[str] = []
    verified = 0
    none_reason = ''
    legal = False
    for citation in citations:
        if citation.ref_id is None:
            none_reason = citation.couvre
            continue
        reference = ctx.curriculum.references.get(citation.ref_id)
        if reference is None:
            lines.append(T.REFS_UNKNOWN.format(id=citation.ref_id, couvre=citation.couvre))
            continue
        if reference.verifie_le:
            verified += 1
            statut = T.MODULE_REF_VERIFIED.format(date=reference.verifie_le)
        else:
            statut = T.MODULE_REF_UNVERIFIED
        auteurs = f' ({reference.auteurs})' if reference.auteurs else ''
        lines.append(T.REFS_LINE.format(id=reference.id, titre=reference.titre, auteurs=auteurs, statut=statut,
                                        couvre=citation.couvre))
    if none_reason:
        st.markdown(T.REFS_NONE.format(raison=none_reason))
    if lines:
        if not verified:
            st.markdown(T.REFS_NONE_VERIFIED)
        st.markdown('\n'.join(f'- {line}' for line in lines))
    module_id = chapter_id.split('.', 1)[0]
    module = ctx.curriculum.modules.get(module_id)
    if module is not None and module.matiere == 'HF.juridique_operationnel':
        legal = True
    if legal:
        st.caption(T.REFS_LAW)


def _checkpoint(ctx: S.Ctx, chapter_id: str, attrs: Mapping[str, str], body: str) -> None:
    point_id = f"{chapter_id}.{attrs.get('id', '')}"
    try:
        checkpoint = ctx.curriculum.checkpoint(point_id)
    except KeyError:
        return
    with st.container(border=True):
        st.markdown(f"**{T.BLOCK_TITLES['point']}**")
        md(body)
        last = checkpoint_last(ctx, point_id)
        feedback = S.feedback_pop(f'cp:{point_id}')
        if checkpoint_ever_correct(ctx, point_id):
            st.success(T.CHECKPOINT_CORRECT)
            if last is not None:
                echo(last[1])
            return
        if isinstance(feedback, str) and feedback:
            st.warning(feedback)
        elif last is not None and last[0] == 'incorrect':
            st.warning(T.CHECKPOINT_WRONG)
        key = S.widget_key('chapitre', 'point', point_id, S.pending_id(f'cp:{point_id}')[:8])
        disabled = not ctx.state.writable or ctx.state.open_attempt is not None
        with st.form(key, enter_to_submit=False):
            help_text = T.EVAL_UNIT.format(unite=checkpoint.part.unite) if checkpoint.part.unite else None
            raw = st.text_input(T.CHECKPOINT_ANSWER, key=f'{key}_in', disabled=disabled,
                                placeholder=T.PLACEHOLDERS.get(checkpoint.part.type, ''), help=help_text,
                                max_chars=rules.STORED_ANSWER_MAX_CHARS)
            submitted = st.form_submit_button(T.CHECKPOINT_SUBMIT, disabled=disabled)
        if last is not None and last[0] == 'incorrect':
            lu_comme(checkpoint.part, last[1])
    if not submitted or disabled:
        return
    holder: dict[str, object] = {}

    def build() -> list:
        result, event = assessment.answer_checkpoint(ctx.curriculum, ctx.state, point_id, raw, ctx.now,
                                                     event_id=S.pending_id(f'cp:{point_id}'))
        holder['result'] = result
        return [event] if event is not None else []

    built = S.build_events(build)
    if built is None:
        st.rerun()
    if not built:
        result = holder.get('result')
        message = getattr(result, 'feedback', None) or T.CHECKPOINT_EMPTY
        S.feedback_set(f'cp:{point_id}', message)
        st.rerun()
    S.commit(ctx, built, pending_keys=[f'cp:{point_id}'])
    st.rerun()


def lesson_section(ctx: S.Ctx, chapter, section) -> None:
    """Render the blocks of a section with the rules of §3.3, checkpoints included."""
    lesson = chapter.lesson
    for block in section.blocks:
        kind, attrs, body = block.type, block.attrs, block.body
        if kind == 'texte':
            md(body)
        elif kind == 'presentation':
            md(body)
        elif kind == 'objectifs':
            st.markdown(f"**{T.BLOCK_TITLES['objectifs']}**")
            md(body)
        elif kind == 'definition':
            _box(_titled('definition', attrs), body)
        elif kind == 'propriete':
            caption = ''
            if attrs.get('admis'):
                caption = T.BLOCK_ADMIS.format(ref=_reference_title(ctx, attrs['admis']))
            _box(_titled('propriete', attrs), body, caption=caption)
        elif kind == 'demonstration':
            with st.expander(T.BLOCK_DEMONSTRATION, expanded=False):
                md(body)
        elif kind == 'exemple':
            try:
                statement, solution = content.split_example(body)
            except Exception:
                statement, solution = '', body
            with st.container(border=True):
                st.markdown(f"**{_titled('exemple', attrs)}**")
                md(statement)
                with st.expander(T.BLOCK_SOLUTION, expanded=False):
                    md(solution)
        elif kind == 'finance':
            _box(T.BLOCK_TITLES['finance'], body)
        elif kind == 'python':
            try:
                code, sortie = content.split_python_block(body)
            except Exception:
                code, sortie = body, None
            with st.container(border=True):
                st.markdown(f"**{T.BLOCK_TITLES['python']}**")
                st.code(code, language='python')
                if sortie is not None:
                    st.caption(T.BLOCK_PYTHON_OUTPUT)
                    st.code(sortie, language=None)
        elif kind == 'methode':
            _box(_titled('methode', attrs), body)
        elif kind == 'attention':
            _box(T.BLOCK_TITLES['attention'], body)
        elif kind == 'resume':
            _box(T.BLOCK_TITLES['resume'], body)
        elif kind == 'point':
            _checkpoint(ctx, chapter.id, attrs, body)
        elif kind == 'references':
            references_block(ctx, chapter.id, lesson.citations if lesson is not None else ())
        else:
            md(body)


# --- Papers (§5.3) ---------------------------------------------------------------------------------------

def _paper_value(attempt: OpenAttempt, item_id: str, part_id: str) -> RawAnswer | None:
    key = S.draft_key(attempt.attempt_id, item_id, part_id)
    found = S.draft_get(key, default='\x00missing')
    if found != '\x00missing':
        return found
    return attempt.drafts.get((item_id, part_id), '')


def paper_has_code(ctx: S.Ctx, attempt: OpenAttempt) -> bool:
    for _entry, item in assessment.public_paper(ctx.curriculum, attempt.paper):
        if item is not None and any(part.type == 'code' for part in item.parts):
            return True
    return False


def _exam_lab(ctx: S.Ctx, attempt: OpenAttempt, lab_id: str) -> None:
    """Statement of an exam lab and its status on this paper (§8: the statement of an exam lab
    belongs to the paper; the lab screen and the command line do not show it)."""
    try:
        lab = ctx.curriculum.lab(lab_id)
    except KeyError:
        st.warning(T.EVAL_LAB_MISSING.format(lab=lab_id))
        return
    statement = content.public_lab_files(lab).get('enonce.md', '') or lab.enonce
    if statement.strip():
        with st.expander(T.EVAL_LAB_STATEMENT.format(lab=lab_id), expanded=True):
            md(statement)
    end = attempt.deadline.timestamp() + rules.DEADLINE_GRACE_S
    runs = sorted((run for run in S.lab_runs(ctx) if run.lab_id == lab_id
                   and attempt.started_at.timestamp() <= run.ts.timestamp() <= end), key=lambda run: run.ts)
    if not runs:
        st.caption(T.EVAL_LAB_NO_RUN)
        return
    last = runs[-1]
    st.caption(T.EVAL_LAB_RUNS.format(n=len(runs), passed=last.passed, total=last.total, time=T.fmt_time(last.ts)))
    if any(run.total > 0 and run.passed == run.total for run in runs):
        st.caption(T.EVAL_LAB_PASSED)


def paper_form(ctx: S.Ctx, attempt: OpenAttempt, *, confirming: bool) -> PaperAction | None:
    """Render the whole paper in ONE st.form(enter_to_submit=False) with the submit buttons of §5.3,
    'Lu comme' under each saved field, the receipt field when the paper has a code part, and, when
    confirming, the empty-part list, the declaration checkbox and 'Confirmer la remise' / 'Annuler'."""
    public = assessment.public_paper(ctx.curriculum, attempt.paper)
    dont_know_allowed = attempt.kind == 'diagnostic_initial'
    has_code = any(item is not None and any(part.type == 'code' for part in item.parts) for _e, item in public)
    answers: dict[tuple[str, str], RawAnswer | None] = {}
    nonce = attempt.attempt_id
    writable = ctx.state.writable
    with st.form(S.widget_key('evaluation', 'paper', attempt.assessment_id, nonce), enter_to_submit=False,
                 clear_on_submit=False):
        for number, (entry, item) in enumerate(public, start=1):
            st.markdown(f'#### {T.EVAL_QUESTION.format(k=number, points=T.fmt_points(entry.points))}')
            if item is None:
                st.warning(T.EVAL_QUESTION_GONE.format(k=number))
                continue
            if item.calculatrice is True:
                st.caption(T.EVAL_CALCULATOR_ON)
            elif item.calculatrice is False:
                st.caption(T.EVAL_CALCULATOR_OFF)
            md(item.enonce)
            for part in item.parts:
                if item.type == 'probleme':
                    md(f'**{part.id})** {part.enonce}')
                field_key = S.widget_key('evaluation', 'f', f'{item.id}_{part.id or "0"}', nonce)
                if part.type == 'code':
                    st.info(T.EVAL_CODE_PART.format(lab=part.lab) if part.lab else T.EX_CODE_APP)
                    if part.lab:
                        _exam_lab(ctx, attempt, part.lab)
                    continue
                saved = attempt.drafts.get((item.id, part.id), '')
                value = _paper_value(attempt, item.id, part.id)
                order = grading.start_order(len(part.choix), f'{attempt.attempt_id}|{item.id}') if part.type == 'ordre' \
                    else assessment.option_order(attempt.attempt_id, item.id, len(part.choix))
                label = (T.EVAL_PART.format(part=part.id) + ' — ' + T.EVAL_ANSWER) if item.type == 'probleme' \
                    else (T.EVAL_ANSWER_OPEN if part.type == 'ouverte' else T.EVAL_ANSWER)
                raw = part_input(part, key=field_key, value=value if value is not None else '', order=order,
                                 disabled=False, label=label)
                if dont_know_allowed:
                    if st.checkbox(T.EVAL_DONT_KNOW, value=value is None, key=f'{field_key}_nsp'):
                        raw = None
                answers[(item.id, part.id)] = raw
                lu_comme(part, saved)
        receipt = ''
        if has_code:
            receipt = st.text_area(T.EVAL_RECEIPT, key=S.widget_key('evaluation', 'receipt', attempt.assessment_id, nonce),
                                   help=T.EVAL_RECEIPT_HELP, height=100)
        sans_aide = False
        pressed: str | None = None
        st.divider()
        if confirming:
            st.markdown(f'### {T.EVAL_CONFIRM_TITLE}')
            gaps = assessment.paper_gaps(ctx.curriculum, attempt)
            if gaps:
                st.markdown(T.EVAL_GAPS)
                st.markdown('\n'.join(
                    f"- {T.EVAL_GAP_LINE.format(item=item_id, part=part_id, status=T.label(T.PART_STATUS, status))}"
                    for item_id, part_id, status in gaps))
            else:
                st.markdown(T.EVAL_NO_GAP)
            sans_aide = st.checkbox(T.EVAL_DECLARATION, key=S.widget_key('evaluation', 'decl', attempt.assessment_id, nonce))
            st.caption(T.EVAL_DECLARATION_MISSING)
            cols = st.columns(2)
            with cols[0]:
                if st.form_submit_button(T.EVAL_CONFIRM_HAND_IN, type='primary', disabled=not writable):
                    pressed = 'confirmer'
            with cols[1]:
                if st.form_submit_button(T.CANCEL, disabled=not writable):
                    pressed = 'annuler'
        else:
            cols = st.columns(3 if has_code else 2)
            with cols[0]:
                if st.form_submit_button(T.EVAL_SAVE, disabled=not writable or attempt.expired):
                    pressed = 'enregistrer'
            if has_code:
                with cols[1]:
                    if st.form_submit_button(T.EVAL_SAVE_SYNC, disabled=not writable or attempt.expired):
                        pressed = 'synchroniser'
            with cols[-1]:
                if st.form_submit_button(T.EVAL_HAND_IN, type='primary', disabled=not writable):
                    pressed = 'rendre'
    if pressed is None:
        return None
    for (item_id, part_id), raw in answers.items():
        S.draft_set(S.draft_key(attempt.attempt_id, item_id, part_id), raw)
    return PaperAction(action=pressed, answers=answers, receipt=receipt or '', sans_aide=bool(sans_aide))   # type: ignore[arg-type]


@st.fragment(run_every=rules.COUNTDOWN_REFRESH_S)
def countdown(attempt: OpenAttempt) -> None:
    """Remaining time and age of the last save; never touches the form."""
    now = datetime.now(timezone.utc)
    remaining = (attempt.deadline - now).total_seconds()
    grace_end = attempt.deadline.timestamp() + rules.DEADLINE_GRACE_S
    cols = st.columns(2)
    with cols[0]:
        if remaining > 0:
            minutes = int(remaining // 60) + (1 if remaining % 60 else 0)
            st.markdown(f'**{T.COUNTDOWN_LEFT.format(n=minutes)}**')
            st.caption(T.COUNTDOWN_DEADLINE.format(time=T.fmt_time(attempt.deadline)))
        elif now.timestamp() <= grace_end:
            seconds = int(grace_end - now.timestamp())
            st.warning(T.COUNTDOWN_GRACE.format(n=seconds, time=T.fmt_time(attempt.deadline)))
        else:
            st.error(T.COUNTDOWN_OVER.format(time=T.fmt_time(attempt.deadline)))
    with cols[1]:
        if attempt.last_saved is not None:
            age = max(0, int((now - attempt.last_saved).total_seconds() // 60))
            st.caption(T.COUNTDOWN_SAVED.format(n=age))
        else:
            st.caption(T.COUNTDOWN_NEVER)


# --- Clipboard ---------------------------------------------------------------------------------------------

_COPY_HTML = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
body{margin:0;font-family:"Source Sans Pro","Source Sans 3",sans-serif;background:transparent;}
button{background:#00C896;color:#0F0F11;border:0;border-radius:8px;padding:9px 16px;font-size:15px;
font-weight:600;cursor:pointer;}
button:focus-visible{outline:2px solid #FFFFFF;outline-offset:2px;}
span{color:#C9C9CF;font-size:14px;margin-left:12px;}
</style></head><body><button id="copy" type="button">__LABEL__</button><span id="msg" role="status"></span>
<script>
const text = __TEXT__;
const msg = document.getElementById('msg');
function fallback() {
  const area = document.createElement('textarea');
  area.value = text; area.setAttribute('readonly', ''); area.style.position = 'fixed'; area.style.opacity = '0';
  document.body.appendChild(area); area.select();
  let ok = false;
  try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
  document.body.removeChild(area);
  return ok;
}
document.getElementById('copy').addEventListener('click', async () => {
  let ok = false;
  try { await navigator.clipboard.writeText(text); ok = true; } catch (e) { ok = fallback(); }
  msg.textContent = ok ? __DONE__ : __FAILED__;
});
</script></body></html>"""


def copy_button(text: str, *, label: str, done: str, failed: str, height: int = 46) -> None:
    """A button that copies text to the clipboard (an iframe with a script: Streamlit has no native
    copy button outside st.code). The text is embedded as JSON with '<' escaped, so it cannot close
    the script element; the labels are escaped as HTML."""
    import json

    def js(value: str) -> str:
        return json.dumps(value, ensure_ascii=False).replace('<', '\\u003c').replace('>', '\\u003e')

    page = (_COPY_HTML.replace('__LABEL__', html.escape(label)).replace('__DONE__', js(done))
            .replace('__FAILED__', js(failed)).replace('__TEXT__', js(text)))
    frame = getattr(st, 'iframe', None)
    if frame is not None:
        frame(page, height=height)
        return
    from streamlit.components.v1 import html as components_html
    components_html(page, height=height)
