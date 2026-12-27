from __future__ import annotations

# Screen 'professeur' (SPEC §10, §9.2, §4.4, DECISIONS.md items 1 and 5): the Professeur IA is any AI
# assistant outside the app. The screen opens on a four-step session for a beginner: (1) pick a
# written chapter and a goal (cours, remediation, sources), (2) copy the brief built at once, (3) open
# Claude or ChatGPT and paste it, (4) optionally paste back the report. Everything else sits in the
# "Avancé" expander. A route in an evaluated mode (correction, soutenance, entretien) or with a cible
# shows the evaluated flow instead: pending targets, the builder, the links, the report (required
# there), the correction by a named person, and a button back to the simple session. The screen
#   - lists what awaits a correction or a defence (brief.pending_targets);
#   - builds the session brief (brief.build_brief: mode, module, chapter, target) shown in st.code
#     with a download button; the route (?mode=…&cible=…&m=…, from the planner) preselects it;
#   - imports the pasted 'qa-rapport' JSON (brief.parse_report): a tutor_report and at most one
#     rubric_graded / defense_graded of source 'ia'; nothing else, never a status;
#   - records a correction made by a named person (source 'humain', §4.4: "typed in by the student
#     on behalf of a named human corrector"), through assessment.grade_rubric / grade_oral;
#   - shows the latest tutor notes.
# Honour system (§4.4.5): a pasted grading cannot be proven to come from an AI or a person; the
# empreinte only guarantees that it grades the frozen answers it names.

import zlib

import streamlit as st

from academy.engine import assessment, brief, rules
from academy.engine.mastery import AttemptRecord
from academy.engine.model import module_of_id
from academy.store import events as ev
from academy.store.events import Event
from academy.ui import state as S
from academy.ui import texts as T
from academy.ui import widgets as W
from academy.ui.screens import courses

SCREEN = 'professeur'
SIMPLE_MODES: tuple[str, ...] = ('cours', 'remediation', 'sources')
CLAUDE_URL = 'https://claude.ai/new'
CHATGPT_URL = 'https://chatgpt.com/'


def _record(ctx: S.Ctx, attempt_id: str) -> AttemptRecord | None:
    return next((record for record in ctx.state.attempts if record.attempt_id == attempt_id), None)


def target_label(ctx: S.Ctx, target: str) -> str:
    """French label of a correction target (attempt, project or dossier)."""
    if ev.is_uuid4(target):
        record = _record(ctx, target)
        if record is None:
            return target
        return T.PROF_TARGET_ATTEMPT.format(kind=T.label(T.KIND, record.kind), aid=record.assessment_id,
                                            date=T.fmt_day(record.submitted_at or record.started_at))
    project = ctx.curriculum.projects.get(target)
    if project is not None:
        return T.PROF_TARGET_PROJECT.format(id=target, titre=project.titre)
    module = ctx.curriculum.modules.get(module_of_id(target) or '')
    if module is not None and target.endswith('.DOSSIER'):
        return T.PROF_TARGET_PROJECT.format(id=target, titre=module.titre)
    return target


def _route_nonce(ctx: S.Ctx) -> str:
    """Widget nonce of the route: a new planner route preselects its values in fresh widgets."""
    seed = '|'.join(ctx.route.get(key, '') for key in ('mode', 'm', 'c', 'p', 'cible'))
    return f'{zlib.crc32(seed.encode("utf-8")) & 0xFFFFFFFF:08x}'


# --- Simple session (steps 1 to 3) ----------------------------------------------------------------------------

def _default_chapter(ctx: S.Ctx, ids: list[str]) -> str:
    """The route's chapter; else, for a route module, the resume chapter when it is in that module,
    else the module's first unfinished chapter, else its first; else the resume chapter; else the first."""
    wanted = ctx.route.get('c', '')
    if wanted in ids:
        return wanted
    resume, _started = courses.resume_target(ctx)
    module_id = ctx.route.get('m', '')
    in_module = [chapter_id for chapter_id in ids if chapter_id.startswith(f'{module_id}.')] if module_id else []
    if in_module:
        if resume is not None and resume.id in in_module:
            return resume.id
        for chapter_id in in_module:
            found = ctx.state.chapters.get(chapter_id)
            if found is None or not (found.compris or found.valide
                                      or (found.sections_total and found.sections_read >= found.sections_total)):
                return chapter_id
        return in_module[0]
    if resume is not None and resume.id in ids:
        return resume.id
    return ids[0]


def _open_links() -> None:
    cols = st.columns(2)
    with cols[0]:
        st.link_button(T.PROF_OPEN_CLAUDE, CLAUDE_URL, width='stretch')
    with cols[1]:
        st.link_button(T.PROF_OPEN_CHATGPT, CHATGPT_URL, width='stretch')


def _session_brief(ctx: S.Ctx, mode: str, chapter) -> str:
    """The brief of the simple session, rebuilt when the choice or the state changes."""
    key = (mode, chapter.id, str(st.session_state.get('qa_state_key')))
    found = st.session_state.get('qa_session_brief')
    if isinstance(found, dict) and found.get('key') == key and found.get('text'):
        return str(found['text'])
    text = brief.build_brief(ctx.curriculum, ctx.state, mode=mode, now=ctx.now,   # type: ignore[arg-type]
                             module_id=chapter.module_id, chapter_id=chapter.id)
    st.session_state['qa_session_brief'] = {'key': key, 'text': text}
    return text


def _session(ctx: S.Ctx) -> None:
    chapters = courses.reading_order(ctx.curriculum)
    if not chapters:
        st.info(T.PROF_NO_CHAPTER)
        return
    by_id = {chapter.id: chapter for chapter in chapters}
    ids = list(by_id)
    nonce = _route_nonce(ctx)
    st.subheader(T.PROF_STEP1)
    default = _default_chapter(ctx, ids)
    chapter_id = st.selectbox(T.PROF_CHAPTER_PICK, options=ids, index=ids.index(default),
                              format_func=lambda value: f'{value} — {by_id[value].titre}',
                              key=S.widget_key(SCREEN, 'session', 'chapter', nonce))
    route_mode = ctx.route.get('mode', '')
    modes = list(SIMPLE_MODES)
    mode = st.radio(T.PROF_GOAL, options=modes, index=modes.index(route_mode) if route_mode in modes else 0,
                    format_func=lambda value: T.PROF_GOALS.get(value, value),
                    key=S.widget_key(SCREEN, 'session', 'goal', nonce))
    chapter = by_id[chapter_id]
    text = ''
    try:
        text = _session_brief(ctx, str(mode), chapter)
    except (brief.BriefLocked, brief.BriefError) as exc:
        st.warning(T.PROF_BRIEF_FAILED.format(reason=exc.message_fr))
    except Exception as exc:
        st.warning(T.PROF_BRIEF_FAILED.format(reason=exc))
    if not text:
        return
    st.subheader(T.PROF_STEP2)
    W.copy_button(text, label=T.PROF_COPY, done=T.PROF_COPY_DONE, failed=T.PROF_COPY_FAILED)
    st.caption(T.PROF_STEP2_HELP.format(n=f'{len(text):,}'.replace(',', '\u202f')))
    cols = st.columns(2)
    with cols[0]:
        name = f'brief_{mode}_{chapter.id}'.replace('.', '-')
        st.download_button(T.PROF_DOWNLOAD, data=text.encode('utf-8'), file_name=f'{name}.md', mime='text/markdown',
                           key=S.widget_key(SCREEN, 'session', 'download'))
    with st.expander(T.PROF_SHOW, expanded=False):
        st.code(text, language='markdown', wrap_lines=True)
    st.subheader(T.PROF_STEP3)
    st.markdown(f'{T.PROF_STEP3_TEXT} {T.PROF_STEP3_BY_GOAL.get(str(mode), "")}'.strip())
    _open_links()


# --- Pending -------------------------------------------------------------------------------------------------

def _pending(ctx: S.Ctx) -> None:
    st.subheader(T.PROF_PENDING)
    corrections = brief.pending_targets(ctx.state, 'correction')
    defenses = brief.pending_targets(ctx.state, 'soutenance')
    if not corrections and not defenses:
        st.caption(T.PROF_PENDING_NONE)
        return
    if corrections:
        st.markdown(T.PROF_PENDING_CORRECTION.format(targets=T.SEP.join(target_label(ctx, t) for t in corrections)))
    if defenses:
        st.markdown(T.PROF_PENDING_DEFENSE.format(targets=T.SEP.join(target_label(ctx, t) for t in defenses)))


# --- Brief ---------------------------------------------------------------------------------------------------

def _brief(ctx: S.Ctx) -> None:
    st.subheader(T.PROF_BRIEF)
    nonce = _route_nonce(ctx)
    route_mode = ctx.route.get('mode', '')
    route_module = ctx.route.get('m', '')
    cible = ctx.route.get('cible', '')
    modes = list(brief.BRIEF_MODES)
    mode = st.selectbox(T.PROF_MODE, options=modes, index=modes.index(route_mode) if route_mode in modes else 0,
                        format_func=lambda value: T.PROF_MODES.get(value, value),
                        key=S.widget_key(SCREEN, 'mode', 'brief', nonce))
    module_id: str | None = None
    chapter_id: str | None = None
    target_id: str | None = None
    can_build = True
    if mode in brief.EVALUATED_MODES:
        targets = brief.pending_targets(ctx.state, mode)
        if cible and cible not in targets and brief.target_empreinte(ctx.curriculum, ctx.state, cible) is not None:
            targets.insert(0, cible)
        if targets:
            target_id = st.selectbox(T.PROF_TARGET, options=targets, index=targets.index(cible) if cible in targets else 0,
                                     format_func=lambda value: target_label(ctx, value),
                                     key=S.widget_key(SCREEN, 'target', mode, nonce))
        else:
            st.info(T.PROF_NO_TARGET)
            can_build = False
    else:
        modules = sorted((m for m in ctx.curriculum.modules.values()
                          if ctx.curriculum.assessable(m.id) or m.id == route_module), key=lambda m: (m.mois_debut, m.id))
        titles = {module.id: module.titre for module in modules}
        options = [''] + [module.id for module in modules]
        chosen = st.selectbox(T.PROF_MODULE, options=options,
                              index=options.index(route_module) if route_module in options else 0,
                              format_func=lambda value: f'{value} — {titles.get(value, "")}' if value else T.PROF_AUTO,
                              key=S.widget_key(SCREEN, 'module', mode, nonce))
        module_id = chosen or None
        if module_id is not None:
            chapters = ctx.curriculum.modules[module_id].chapitres
            chapter_titles = {chapter.id: chapter.titre for chapter in chapters}
            chapter_options = [''] + [chapter.id for chapter in chapters]
            route_chapter = ctx.route.get('c', '')
            picked = st.selectbox(T.PROF_CHAPTER, options=chapter_options,
                                  index=chapter_options.index(route_chapter) if route_chapter in chapter_options else 0,
                                  format_func=lambda value: f'{value} — {chapter_titles.get(value, "")}' if value else T.PROF_AUTO,
                                  key=S.widget_key(SCREEN, 'chapter', module_id, nonce))
            chapter_id = picked or None
    clicked = st.button(T.PROF_BUILD, type='primary', disabled=not can_build, key=S.widget_key(SCREEN, 'build', 'brief', nonce))
    if clicked and can_build:
        text = ''
        try:
            text = brief.build_brief(ctx.curriculum, ctx.state, mode=mode, now=ctx.now, module_id=module_id,
                                     chapter_id=chapter_id, target_id=target_id)   # type: ignore[arg-type]
        except (brief.BriefLocked, brief.BriefError) as exc:
            st.warning(T.PROF_BRIEF_FAILED.format(reason=exc.message_fr))
        except Exception as exc:
            st.warning(T.PROF_BRIEF_FAILED.format(reason=exc))
        if text:
            st.session_state['qa_brief'] = {'mode': mode, 'module_id': module_id, 'chapter_id': chapter_id,
                                            'target_id': target_id, 'text': text, 'built_at': ctx.now}
    found = st.session_state.get('qa_brief')
    if isinstance(found, dict) and found.get('text'):
        built_mode = str(found.get('mode', ''))
        st.caption(T.PROF_BRIEF_READY.format(date=T.fmt_dt(found.get('built_at')),
                                             mode=T.PROF_MODES.get(built_mode, built_mode)))
        W.copy_button(str(found['text']), label=T.PROF_COPY, done=T.PROF_COPY_DONE, failed=T.PROF_COPY_FAILED)
        st.code(str(found['text']), language='markdown', wrap_lines=True)
        name = '_'.join(str(part) for part in ('brief', built_mode, found.get('module_id') or '', found.get('chapter_id') or '')
                        if part).replace('.', '-')
        st.download_button(T.PROF_DOWNLOAD, data=str(found['text']).encode('utf-8'), file_name=f'{name}.md',
                           mime='text/markdown', key=S.widget_key(SCREEN, 'download', 'brief'))


# --- Report paste-back ---------------------------------------------------------------------------------------

def _report_summary(events: list[Event]) -> str:
    parts = [T.PROF_REPORT_NOTE] if any(event.kind == 'tutor_report' for event in events) else []
    for event in events:
        if event.kind == 'rubric_graded':
            parts.append(T.PROF_REPORT_RUBRIC.format(target=event.ref_id))
        elif event.kind == 'defense_graded':
            parts.append(T.PROF_REPORT_ORAL.format(target=event.ref_id))
    return T.SEP.join(parts)


def _report(ctx: S.Ctx, *, evaluated: bool = False) -> None:
    st.subheader(T.PROF_STEP4_EVAL if evaluated else T.PROF_STEP4)
    st.caption(T.PROF_STEP4_EVAL_TEXT if evaluated else T.PROF_STEP4_TEXT)
    st.caption(T.PROF_REPORT_TEXT)
    writable = ctx.state.writable
    key = 'report:paste'
    nonce = S.pending_id(key)[:8]
    with st.form(S.widget_key(SCREEN, 'report', 'form', nonce), enter_to_submit=False):
        text = st.text_area(T.PROF_REPORT_LABEL, height=220, key=S.widget_key(SCREEN, 'report', 'text', nonce),
                            disabled=not writable)
        submitted = st.form_submit_button(T.PROF_REPORT_SUBMIT, type='primary', disabled=not writable)
    if not submitted or not writable:
        return
    if not text.strip():
        st.warning(T.PROF_REPORT_EMPTY)
        return
    built: list[Event] = []
    try:
        built = brief.parse_report(ctx.curriculum, ctx.state, text, now=ctx.now, event_id=S.pending_id(key))
    except brief.ReportError as exc:
        st.error(T.PROF_REPORT_BAD.format(reason=exc.message_fr))
    except Exception as exc:
        st.error(T.PROF_REPORT_BAD.format(reason=exc))
    if not built:
        return
    if S.commit(ctx, built, pending_keys=[key]):
        S.flash('success', T.PROF_REPORT_DONE.format(what=_report_summary(built)))
    st.rerun()


# --- Correction by a named person (source 'humain') ------------------------------------------------------------

def _human_targets(ctx: S.Ctx, kind: str) -> list[str]:
    mode = 'correction' if kind == 'rubrique' else 'soutenance'
    targets = brief.pending_targets(ctx.state, mode)
    cible = ctx.route.get('cible', '')
    if cible and cible not in targets and brief.target_empreinte(ctx.curriculum, ctx.state, cible) is not None:
        if kind == 'rubrique' or not ev.is_uuid4(cible):
            targets.insert(0, cible)
    return targets


def _grid_of(ctx: S.Ctx, target: str) -> tuple[tuple, tuple[str, ...]]:
    """(criteria, oral questions) of a project or a dossier."""
    project = ctx.curriculum.projects.get(target)
    if project is not None:
        return project.criteres, project.questions_orales
    module = ctx.curriculum.modules.get(module_of_id(target) or '')
    if module is not None and module.dossier is not None:
        return module.dossier.criteres, module.dossier.questions_orales
    return (), ()


def _rubric_fields(ctx: S.Ctx, target: str, nonce: str, disabled: bool) -> list[assessment.RubricGrade]:
    grades: list[assessment.RubricGrade] = []
    if ev.is_uuid4(target):
        record = _record(ctx, target)
        for part in record.parts if record is not None else ():
            if part.auto:
                continue
            st.markdown(f'**{T.PROF_HUMAN_PART.format(item=part.item_id, part=part.part_id)}**')
            try:
                item = ctx.curriculum.item(part.item_id)
            except KeyError:
                item = None
            content_part = next((p for p in item.parts if p.id == part.part_id), None) if item is not None else None
            if item is not None and content_part is not None:
                W.md(content_part.enonce if item.type == 'probleme' else item.enonce)
            st.caption(T.PROF_HUMAN_ANSWER)
            W.echo(part.raw if isinstance(part.raw, str) else ', '.join(str(i + 1) for i in part.raw or ()))
            if content_part is None:
                st.caption(T.CORR_ITEM_GONE)
                continue
            for index, critere in enumerate(content_part.criteres):
                ok = st.checkbox(critere.texte, disabled=disabled,
                                 key=S.widget_key(SCREEN, 'hcrit', f'{part.item_id}_{part.part_id}_{index}', nonce))
                grades.append(assessment.RubricGrade(part.item_id, part.part_id, index, bool(ok)))
        return grades
    criteres, _questions = _grid_of(ctx, target)
    st.markdown(f'**{T.PROF_HUMAN_GRID.format(target=target)}**')
    found = ctx.state.projects.get(target)
    if found is not None and found.liens:
        st.caption(T.PRJ_LINKS)
        W.echo('\n'.join(found.liens))
    for index, critere in enumerate(criteres):
        ok = st.checkbox(critere.texte, disabled=disabled, key=S.widget_key(SCREEN, 'hgrid', f'{target}_{index}', nonce))
        grades.append(assessment.RubricGrade('', '', index, bool(ok)))
    return grades


def _oral_fields(ctx: S.Ctx, target: str, nonce: str, disabled: bool) -> list[assessment.OralGrade]:
    grades: list[assessment.OralGrade] = []
    _criteres, questions = _grid_of(ctx, target)
    options = list(T.PROF_HUMAN_QUESTION_OPTIONS)
    for index, question in enumerate(questions):
        choice = st.selectbox(f'{index + 1}. {question}', options=options,
                              format_func=lambda value: T.PROF_HUMAN_QUESTION_OPTIONS.get(value, value),
                              disabled=disabled, key=S.widget_key(SCREEN, 'horal', f'{target}_{index}', nonce))
        if choice in ('oui', 'non'):
            grades.append(assessment.OralGrade(index, choice == 'oui'))
    return grades


def _human(ctx: S.Ctx) -> None:
    st.subheader(T.PROF_HUMAN)
    st.caption(T.PROF_HUMAN_TEXT)
    writable = ctx.state.writable
    route_nonce = _route_nonce(ctx)
    kinds = list(T.PROF_HUMAN_KINDS)
    default_kind = 'oral' if ctx.route.get('mode') in ('soutenance', 'entretien') else 'rubrique'
    kind = st.radio(T.PROF_HUMAN_KIND, options=kinds, index=kinds.index(default_kind), horizontal=True,
                    format_func=lambda value: T.PROF_HUMAN_KINDS.get(value, value),
                    key=S.widget_key(SCREEN, 'hkind', 'human', route_nonce))
    targets = _human_targets(ctx, kind)
    if not targets:
        st.caption(T.PROF_HUMAN_NONE)
        return
    cible = ctx.route.get('cible', '')
    target = st.selectbox(T.PROF_TARGET, options=targets, index=targets.index(cible) if cible in targets else 0,
                          format_func=lambda value: target_label(ctx, value),
                          key=S.widget_key(SCREEN, 'htarget', kind, route_nonce))
    key = f'{"rubric" if kind == "rubrique" else "oral"}:{target}'
    nonce = S.pending_id(key)[:8]
    with st.form(S.widget_key(SCREEN, 'human', kind, nonce), enter_to_submit=False):
        if kind == 'rubrique':
            rubric = _rubric_fields(ctx, target, nonce, not writable)
            oral: list[assessment.OralGrade] = []
        else:
            rubric = []
            oral = _oral_fields(ctx, target, nonce, not writable)
        correcteur = st.text_input(T.PROF_HUMAN_CORRECTOR, max_chars=200, disabled=not writable,
                                   key=S.widget_key(SCREEN, 'hname', kind, nonce))
        commentaire = st.text_area(T.PROF_HUMAN_COMMENT, height=100, disabled=not writable,
                                   max_chars=rules.STORED_ANSWER_MAX_CHARS, key=S.widget_key(SCREEN, 'hcomment', kind, nonce))
        submitted = st.form_submit_button(T.PROF_HUMAN_SUBMIT, type='primary', disabled=not writable)
    if not submitted or not writable:
        return
    if not correcteur.strip():
        st.warning(T.PROF_HUMAN_NO_NAME)
        return
    if kind == 'oral' and not oral:
        st.warning(T.PROF_HUMAN_NO_GRADE)
        return
    if kind == 'rubrique':
        empreinte = brief.target_empreinte(ctx.curriculum, ctx.state, target) or ''
        events = S.build_events(lambda: assessment.grade_rubric(
            ctx.curriculum, ctx.state, target, rubric, source='humain', empreinte=empreinte, now=ctx.now,
            event_id=S.pending_id(key), commentaire=commentaire, correcteur=correcteur.strip()))
    else:
        events = S.build_events(lambda: assessment.grade_oral(
            ctx.curriculum, ctx.state, target, oral, source='humain', now=ctx.now, event_id=S.pending_id(key),
            commentaire=commentaire, correcteur=correcteur.strip()))
    if events and S.commit(ctx, events, pending_keys=[key]):
        S.flash('success', T.PROF_HUMAN_DONE.format(target=target_label(ctx, target), name=correcteur.strip()))
    st.rerun()


# --- Notes ---------------------------------------------------------------------------------------------------

def _notes(ctx: S.Ctx) -> None:
    st.subheader(T.PROF_NOTES)
    notes = list(ctx.state.tutor_notes)[-rules.UI_TUTOR_NOTES_SHOWN:]
    if not notes:
        st.caption(T.PROF_NOTES_NONE)
        return
    for note in reversed(notes):
        where = ' '.join(str(value) for value in (note.get('module_id'), note.get('chapter_id')) if value) or '—'
        moment = note.get('date')
        st.markdown(T.PROF_NOTE_LINE.format(date=T.fmt_day(moment) if moment is not None else '—', where=where))
        resume = str(note.get('resume', '')).strip()
        if resume:
            W.echo(resume)
        notions = ', '.join(str(n) for n in note.get('notions') or ()) or '—'        # type: ignore[union-attr]
        skills = ', '.join(str(s) for s in note.get('a_retravailler') or ()) or '—'  # type: ignore[union-attr]
        st.caption(T.PROF_NOTE_DETAIL.format(notions=notions, skills=skills))


# --- Entry ---------------------------------------------------------------------------------------------------

def render(ctx: S.Ctx) -> None:
    st.header(T.PROF_TITLE)
    if ctx.route.get('p'):
        W.nav_button(T.BACK_TO.format(target=T.SCREEN_LABELS['projets']), 'projets',
                     key=S.widget_key(SCREEN, 'back', 'project'), p=ctx.route.get('p'))
    elif ctx.route.get('c'):
        W.back_button('chapitre', key=S.widget_key(SCREEN, 'back', 'chapter'), m=ctx.route.get('m'),
                      c=ctx.route.get('c'), s=ctx.route.get('s'))
    evaluated = ctx.route.get('mode', '') in brief.EVALUATED_MODES or bool(ctx.route.get('cible'))
    if evaluated:
        # Sent here for a correction, a defence or an interview: that brief and its report come first.
        st.info(T.PROF_EVAL_INFO)
        _pending(ctx)
        _brief(ctx)
        _open_links()
        _report(ctx, evaluated=True)
        _human(ctx)
        st.caption(T.PROF_INTRO)
        st.caption(T.PROF_HONOUR)
        _notes(ctx)
        W.nav_button(T.PROF_SIMPLE_LATER, SCREEN, key=S.widget_key(SCREEN, 'simple', 'session'),
                     m=ctx.route.get('m'), c=ctx.route.get('c'))
        return
    st.markdown(T.PROF_WHAT)
    _session(ctx)
    _report(ctx)
    _notes(ctx)
    with st.expander(T.PROF_ADVANCED, expanded=False):
        st.caption(T.PROF_ADVANCED_TEXT)
        st.caption(T.PROF_INTRO)
        st.caption(T.PROF_HONOUR)
        _pending(ctx)
        _brief(ctx)
        _human(ctx)
