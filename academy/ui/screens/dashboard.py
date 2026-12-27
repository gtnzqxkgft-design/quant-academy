from __future__ import annotations

# Screen 'tableau' (SPEC §9.5, PROJET partie VIII "Quant Academy — Student Dashboard"): every figure
# comes from engine/dashboard.py and the reducer; nothing is computed or judged here.
#
# Rules kept visible (§9.5, §11.4, "Ne flatte pas"): three separate counts (étudié, compris,
# validé), never a blended percentage; "non évalué" is never 0 %; every status carries its
# evidence (Preuve column); self-assessment is labelled "ne compte pas"; time is an estimation.
# Each section is rendered on its own: a failing section shows a short notice and the others
# still render (no action, no rerun on this screen).

from collections.abc import Callable

import streamlit as st

from academy.engine import dashboard, localtime, mastery, rules
from academy.ui import state as S
from academy.ui import texts as T

SCREEN = 'tableau'


def _cell(text: object) -> str:
    return str(text).replace('|', '\\|').replace('\n', ' ')


def _join(values: tuple[str, ...] | list[str]) -> str:
    return ', '.join(values) if values else '—'


def _guarded(section: Callable[[S.Ctx], None], ctx: S.Ctx) -> None:
    try:
        section(ctx)
    except Exception as exc:
        st.warning(T.SECTION_FAILED.format(reason=exc))


# --- PROJET partie VIII: the five first domains --------------------------------------------------------

def _domains(ctx: S.Ctx) -> None:
    done, total = dashboard.diagnosed_domains(ctx.state)
    st.subheader(T.DASH_DOMAINS.format(done=done, total=total))
    rows = [T.DASH_DOMAINS_TABLE]
    for diagnostic_id in rules.INITIAL_DIAGNOSTICS:
        name = T.DASH_DOMAIN_NAMES.get(diagnostic_id, diagnostic_id)
        content = ctx.curriculum.diagnostics.get(diagnostic_id)
        found = ctx.state.diagnostics.get(diagnostic_id)
        if content is None:
            line = T.DASH_DOMAIN_MISSING
        elif found is not None and found.done:
            line = T.DASH_DOMAIN_DONE.format(date=T.fmt_day(found.submitted_at), answered=found.answered,
                                             total=found.total, pct=dashboard.format_pct(found.pct))
        elif found is not None and found.answered:
            line = T.DASH_DOMAIN_PARTIAL.format(answered=found.answered, total=found.total)
        else:
            line = T.DASH_DOMAIN_TODO
        modules = content.modules if content is not None else ()
        valid = sum(1 for module_id in modules if ctx.state.modules.get(module_id) is not None
                    and ctx.state.modules[module_id].statut in ('valide', 'a_consolider'))
        modules_line = T.DASH_DOMAIN_MODULES.format(valid=valid, total=len(modules)) if modules else '—'
        rows.append(f'| {_cell(name)} | {_cell(line)} | {_cell(modules_line)} |')
    st.markdown('\n'.join(rows))
    st.caption(T.DASH_DOMAINS_NOTE)


def _calendar(ctx: S.Ctx) -> None:
    st.subheader(T.DASH_CALENDAR)
    position = dashboard.calendar_position(ctx.curriculum, ctx.state, ctx.now)
    cols = st.columns(3)
    cols[0].metric(T.DASH_PLANNED, str(position.mois_prevu) if position.mois_prevu is not None else T.DASH_NOT_ENROLLED)
    cols[1].metric(T.DASH_VALIDATED_MONTH, str(position.mois_valide))
    cols[2].metric(T.DASH_LAG, str(position.retard_mois))


def _counts(ctx: S.Ctx) -> None:
    counts = dashboard.department_counts(ctx.curriculum, ctx.state)
    st.subheader(T.DASH_COUNTS)
    chapters = sum(count.chapitres for count in counts)
    cols = st.columns(3)
    cols[0].metric(T.DASH_STUDIED, str(sum(count.etudies for count in counts)))
    cols[1].metric(T.DASH_UNDERSTOOD, str(sum(count.compris for count in counts)))
    cols[2].metric(T.DASH_VALIDATED, str(sum(count.valides for count in counts)))
    st.caption(T.DASH_OF.format(n=chapters))
    st.markdown(f'**{T.DASH_DEPARTMENTS}**')
    rows = []
    for count in counts:
        titre = count.titre or count.departement
        rows.append(dict(zip(T.DASH_DEPT_COLS, (
            T.DASH_SEPARATE.format(titre=titre) if count.separe else titre, count.chapitres, count.etudies,
            count.compris, count.valides, f'{count.modules_valides}/{count.modules}'), strict=True)))
    if rows:
        st.dataframe(rows, hide_index=True, width='stretch')


def _score(row: dashboard.ProgressRow) -> str:
    if row.score is None:
        return T.NOT_EVALUATED
    source = T.label(T.DASH_SCORE_SOURCE, row.score_source) if row.score_source else ''
    return f'{dashboard.format_pct(row.score)} ({source})' if source else dashboard.format_pct(row.score)


def _progress(ctx: S.Ctx) -> None:
    st.subheader(T.DASH_PROGRESS)
    rows = dashboard.progress_table(ctx.curriculum, ctx.state, ctx.now)
    if not rows:
        st.info(T.DASH_PROGRESS_EMPTY)
        return
    table = []
    for row in rows:
        table.append(dict(zip(T.DASH_PROGRESS_COLS, (
            row.departement_titre or row.departement, row.matiere_titre or row.matiere,
            f'{row.module_id} {row.module_titre}', f'{row.chapitre_id} {row.chapitre_titre}',
            T.label(T.CHAPTER_STATUS, row.statut), _score(row), T.fmt_day(row.date_validation),
            _join(row.erreurs_recurrentes), _join(row.competences_acquises), _join(row.competences_a_retravailler),
            row.prochaine_etape, row.preuve), strict=True)))
    st.dataframe(table, hide_index=True, width='stretch')


def _skills(ctx: S.Ctx) -> None:
    st.subheader(T.DASH_SKILLS)
    skills = dashboard.skills_matrix(ctx.curriculum, ctx.state)
    if not skills:
        st.caption(T.DASH_SKILLS_EMPTY)
        return
    rows = []
    for found in skills:
        parts = f'{found.parts[0]}/{found.parts[1]}' if found.parts else '—'
        rows.append(dict(zip(T.DASH_SKILLS_COLS, (
            found.skill_id, found.module_id or '—', T.YES if found.critique else T.NO,
            T.label(T.SKILL_STATUS, found.statut), dashboard.format_pct(found.pct), parts,
            str(found.niveau_demontre) if found.niveau_demontre else '—', T.fmt_day(found.last_evidence),
            T.label(T.DASH_EVIDENCE, found.evidence)), strict=True)))
    st.dataframe(rows, hide_index=True, width='stretch')


def _exams(ctx: S.Ctx) -> None:
    st.subheader(T.DASH_EXAMS)
    records = dashboard.exam_history(ctx.state)
    if not records:
        st.caption(T.DASH_EXAMS_EMPTY)
        return
    rows = []
    for record in records:
        notes: list[str] = []
        if record.content_changed:
            notes.append(T.DASH_EXAM_NOTE_CONTENT)
        if record.awaiting_rubric and record.decision == 'en_attente':
            notes.append(T.DASH_EXAM_NOTE_AWAITING)
        if record.auto_evaluation_pct is not None:
            notes.append(f'{dashboard.format_pct(record.auto_evaluation_pct)} ({dashboard.AUTO_EVAL_LABEL})')
        rows.append(dict(zip(T.DASH_EXAMS_COLS, (
            T.fmt_day(record.submitted_at or record.started_at), record.assessment_id, T.label(T.KIND, record.kind),
            record.attempt_no, T.label(T.DECISION, record.decision),
            dashboard.format_pct(dashboard.attempt_score(record)), T.SEP.join(notes) or '—'), strict=True)))
    st.dataframe(rows, hide_index=True, width='stretch')


def _errors(ctx: S.Ctx) -> None:
    st.subheader(T.DASH_ERRORS.format(n=rules.RECURRING_ERROR_MIN, days=rules.RECURRING_ERROR_WINDOW_DAYS))
    found = dashboard.recurring_errors(ctx.state, ctx.now)
    if not found:
        st.caption(T.DASH_ERRORS_EMPTY)
        return
    for stat in found:
        family = stat.tag.split(':', 1)[0]
        st.markdown(T.DASH_ERROR_LINE.format(
            tag=stat.tag, family=ctx.curriculum.error_families.get(family, family), recent=stat.count_recent,
            days=rules.RECURRING_ERROR_WINDOW_DAYS, count=stat.count, skills=_join(list(stat.skills))))
        if stat.examples:
            # the student's own wrong answers: in a table, never interpreted as Markdown
            st.dataframe([dict(zip(T.DASH_ERROR_COLS, (
                str(example.get('item_id', '')), str(example.get('part', '')) or '—', str(example.get('reponse', '')),
                T.fmt_iso_day(example.get('date', ''))), strict=True)) for example in stat.examples], hide_index=True,
                width='stretch')


def _time(ctx: S.Ctx) -> None:
    week_start = localtime.week_start(S.today(ctx))
    st.subheader(T.DASH_TIME.format(start=T.fmt_day(week_start)))
    figures = dashboard.time_by_track(ctx.curriculum, ctx.state, week_start)
    rows = [dict(zip(T.DASH_TIME_COLS, (T.label(T.TRACK, track), T.fmt_hours(done), T.fmt_hours(target)), strict=True))
            for track, (done, target) in figures.items() if done or target]   # no physics slot in this week
    st.dataframe(rows, hide_index=True, width='stretch')
    st.caption(dashboard.TIME_LABEL)


def _exercises(ctx: S.Ctx) -> None:
    st.subheader(T.DASH_EXERCISES)
    counts = dashboard.exercise_outcomes(ctx.curriculum, ctx.state)
    rows = [dict(zip(T.DASH_EXERCISE_COLS, (dashboard.OUTCOME_LABELS.get(outcome, outcome), counts.get(outcome, 0)), strict=True))
            for outcome in mastery.OUTCOMES]
    st.dataframe(rows, hide_index=True, width='stretch')
    st.caption(T.DASH_EXERCISES_NOTE)


def _projects(ctx: S.Ctx) -> None:
    st.subheader(T.DASH_PROJECTS)
    started = [(target, found) for target, found in ctx.state.projects.items()
               if found.statut not in ('verrouille', 'ouvert')]
    if not started:
        st.caption(T.DASH_PROJECTS_EMPTY)
        return
    rows = []
    for target, found in sorted(started):
        if found.rubric_pct is not None:
            grid = f'{dashboard.format_pct(found.rubric_pct)} ({T.label(T.SOURCE, found.rubric_source)})'
        elif found.auto_evaluation_pct is not None:
            grid = f'{dashboard.format_pct(found.auto_evaluation_pct)} ({dashboard.AUTO_EVAL_LABEL})'
        else:
            grid = T.NOT_EVALUATED
        defense = (f'{dashboard.format_pct(found.defense_pct)} ({T.label(T.SOURCE, found.defense_source)})'
                   if found.defense_pct is not None else T.NOT_EVALUATED)
        if found.validated_on is not None:
            proof = T.PRJ_VALIDATED_ON.format(date=T.fmt_day(found.validated_on))
        elif found.rendu_on is not None:
            proof = T.PRJ_RENDU.format(date=T.fmt_day(found.rendu_on), empreinte=found.empreinte or '—')
        else:
            proof = T.PRJ_NO_RENDU
        controls = f'{found.controles_ok}/{found.controles_total}' if found.controles_total else '—'
        rows.append(dict(zip(T.DASH_PROJECT_COLS, (target, T.label(T.PROJECT_STATUS, found.statut), controls, grid,
                                                   defense, proof), strict=True)))
    st.dataframe(rows, hide_index=True, width='stretch')


def _notions(ctx: S.Ctx) -> None:
    st.subheader(T.DASH_NOTIONS)
    notions = mastery.notions_a_reviser(ctx.state)
    lines = [f'**{T.DASH_NOTIONS_KEYS.get(key, key)}** : {_cell(", ".join(values))}'
             for key, values in notions.items() if values]
    if lines:
        st.markdown('\n\n'.join(lines))
    else:
        st.caption(T.DASH_NOTIONS_EMPTY)
    if ctx.state.debts:
        st.markdown(f'**{T.DASH_DEBTS}**')
        st.markdown('\n'.join(f'- {mastery.describe_debt(debt)}' for debt in ctx.state.debts))


def _warnings(ctx: S.Ctx) -> None:
    if not ctx.state.warnings:
        return
    with st.expander(T.DASH_WARNINGS.format(n=len(ctx.state.warnings))):
        st.markdown('\n'.join(f'- {_cell(warning)}' for warning in ctx.state.warnings))


_SECTIONS: tuple[Callable[[S.Ctx], None], ...] = (
    _domains, _calendar, _counts, _progress, _skills, _exams, _errors, _time, _exercises, _projects, _notions,
    _warnings,
)


def render(ctx: S.Ctx) -> None:
    st.header(T.DASH_TITLE)
    st.caption(T.DASH_INTRO)
    for section in _SECTIONS:
        _guarded(section, ctx)
