from __future__ import annotations

# Screen 'module' (SPEC §9.2): the fiche, chapters with their three facts, exam or dossier card with
# the gate reasons, every attempt, the link to the brief (Professeur IA).

import streamlit as st

from academy.engine import dashboard, rules
from academy.engine.mastery import Gate
from academy.engine.model import Module
from academy.ui import state as S
from academy.ui import texts as T
from academy.ui import widgets as W

SCREEN = 'module'


def _cell(text: object) -> str:
    return str(text).replace('|', '\\|').replace('\n', ' ')


def _bullets(items: tuple[str, ...] | list[str]) -> str:
    return '\n'.join(f'- {item}' for item in items)


def _fiche(ctx: S.Ctx, module: Module) -> None:
    curriculum = ctx.curriculum
    department = curriculum.departments.get(module.departement)
    matiere = department.matieres.get(module.matiere, module.matiere) if department is not None else module.matiere
    st.markdown(T.MODULE_FIELDS.format(departement=department.titre if department is not None else module.departement,
                                       matiere=matiere, niveau=T.label(T.NIVEAU_MODULE, module.niveau),
                                       semestre=module.semestre, mois=T.fmt_months(module.mois_debut, module.mois_fin),
                                       heures=module.heures))
    with st.expander(T.MODULE_FICHE, expanded=module.statut == 'fiche'):
        st.markdown(f'**{T.MODULE_PREREQ}**')
        if module.prerequis:
            lines = []
            for prereq in module.prerequis:
                found = ctx.state.modules.get(prereq)
                other = curriculum.modules.get(prereq)
                titre = other.titre if other is not None else ''
                statut = T.label(T.MODULE_STATUS, found.statut) if found is not None else '—'
                lines.append(f'{prereq} {titre} — {statut}')
            st.markdown(_bullets(lines))
        else:
            st.caption(T.MODULE_PREREQ_NONE)
        if module.prerequis_critiques:
            st.markdown(f'**{T.MODULE_PREREQ_CRIT}**')
            st.markdown(_bullets(list(module.prerequis_critiques)))
        if module.objectifs:
            st.markdown(f'**{T.MODULE_OBJECTIVES}**')
            st.markdown(_bullets(list(module.objectifs)))
        if module.theorie:
            st.markdown(f'**{T.MODULE_THEORY}**')
            st.markdown(_bullets(list(module.theorie)))
        if module.demonstrations:
            st.markdown(f'**{T.MODULE_PROOFS}**')
            st.markdown(_bullets(list(module.demonstrations)))
        st.markdown(T.MODULE_EXERCISES_RULE.format(n=rules.EXERCISES_PER_MODULE))
        if module.evaluation == 'dossier':
            st.markdown(T.MODULE_DOSSIER_RULE.format(pct=f'{rules.DOSSIER_PASS_PCT:g}'))
        else:
            questions = sum(rules.EXAM_QUESTION_LEVELS.values())
            problems = sum(rules.EXAM_PROBLEM_LEVELS.values())
            points = sum(slot.points for slot in module.examen.slots) if module.examen is not None else 100
            st.markdown(T.MODULE_EXAM_RULE.format(q=questions, p=problems, pts=T.fmt_points(points), **T.RULE_NUMBERS))
        if module.projet_titre:
            st.markdown(T.MODULE_PROJECT.format(titre=module.projet_titre))
        if module.references:
            st.markdown(f'**{T.MODULE_REFERENCES}**')
            lines = []
            for ref_id in module.references:
                reference = curriculum.references.get(ref_id)
                if reference is None:
                    lines.append(f'[{ref_id}] — {T.MODULE_REF_UNVERIFIED}')
                    continue
                statut = (T.MODULE_REF_VERIFIED.format(date=reference.verifie_le) if reference.verifie_le
                          else T.MODULE_REF_UNVERIFIED)
                lines.append(f'[{ref_id}] {reference.titre} — {statut}')
            st.markdown(_bullets(lines))
        if module.master_note:
            st.caption(module.master_note)
        _skills(ctx, module)


def _skills(ctx: S.Ctx, module: Module) -> None:
    st.markdown(f'**{T.MODULE_SKILLS}**')
    rows = [T.MODULE_SKILLS_TABLE]
    by_id = {skill.id: skill for skill in module.competences}
    for found in dashboard.skills_matrix(ctx.curriculum, ctx.state, module.id):
        skill = by_id.get(found.skill_id)
        titre = skill.titre if skill is not None else found.skill_id
        critique = f' ({T.MODULE_SKILL_CRITICAL})' if found.critique else ''
        if found.statut == 'non_evaluee' or found.pct is None:
            preuve = T.NOT_EVALUATED
        else:
            parts = f' ({found.parts[0]}/{found.parts[1]})' if found.parts else ''
            preuve = f'{dashboard.format_pct(found.pct)}{parts}, {found.evidence}, {T.fmt_day(found.last_evidence)}'
        rows.append(f'| {_cell(titre)}{critique} | {_cell(T.label(T.SKILL_STATUS, found.statut))} | {_cell(preuve)} |')
    if len(rows) > 1:
        st.markdown('\n'.join(rows))


def _chapters(ctx: S.Ctx, module: Module, lessons_open: bool) -> None:
    if not module.chapitres:
        return
    st.subheader(T.MODULE_CHAPTERS)
    for chapter in module.chapitres:
        found = ctx.state.chapters.get(chapter.id)
        with st.container(border=True):
            cols = st.columns([5, 2])
            with cols[0]:
                st.markdown(f'**{chapter.id.split(".")[-1]} — {chapter.titre}**')
            with cols[1]:
                W.status_pill(found.statut if found is not None else 'non_commence',
                              T.label(T.CHAPTER_STATUS, found.statut if found is not None else 'non_commence'))
            if found is not None:
                st.caption(T.MODULE_CHAPTER_FACTS.format(
                    etudie=T.YES if found.etudie else T.NO, compris=T.YES if found.compris else T.NO,
                    valide=T.YES if found.valide else T.NO, read=found.sections_read, sections=found.sections_total,
                    cp=found.checkpoints_ok, cp_total=found.checkpoints_total,
                    quiz=dashboard.format_pct(found.quiz_last_pct)))
                if found.a_retravailler and found.skills_to_rework:
                    st.caption(T.MODULE_CHAPTER_REWORK.format(skills=', '.join(found.skills_to_rework)))
                if found.quiz_retry_at is not None and found.quiz_retry_at > ctx.now:
                    st.caption(T.MODULE_COOLDOWN.format(date=T.fmt_dt(found.quiz_retry_at)))
            buttons = st.columns(3)
            with buttons[0]:
                W.nav_button(T.MODULE_LESSON, 'chapitre', key=S.widget_key(SCREEN, 'lesson', chapter.id),
                             disabled=not lessons_open or chapter.lesson is None, m=module.id, c=chapter.id)
            with buttons[1]:
                W.nav_button(T.MODULE_EXERCISES, 'exercices', key=S.widget_key(SCREEN, 'ex', chapter.id),
                             disabled=not lessons_open or not chapter.exercices, m=module.id, c=chapter.id)
            with buttons[2]:
                W.nav_button(T.MODULE_QUIZ, 'evaluation', key=S.widget_key(SCREEN, 'quiz', chapter.id),
                             disabled=chapter.quiz is None, m=module.id, c=chapter.id, e=f'{chapter.id}.QUIZ')


def _exam_card(ctx: S.Ctx, module: Module) -> None:
    module_state = ctx.state.modules.get(module.id)
    if module.evaluation == 'dossier':
        target = f'{module.id}.DOSSIER'
        with st.container(border=True):
            st.markdown(f'**{T.MODULE_DOSSIER}**')
            W.gate_box(ctx.state.gates.get(target, Gate(False, ())))
            W.nav_button(T.MODULE_DOSSIER_OPEN, 'projets', key=S.widget_key(SCREEN, 'dossier', module.id), p=target)
        return
    target = f'{module.id}.EXAM'
    with st.container(border=True):
        st.markdown(f'**{T.MODULE_EXAM}**')
        W.gate_box(ctx.state.gates.get(target, Gate(False, ())))
        if module_state is not None:
            if module_state.direct_exam_available and not module_state.pret and module_state.statut != 'fiche':
                st.caption(T.MODULE_EXAM_DIRECT)
            if module_state.cooldown_until is not None and module_state.cooldown_until > ctx.now:
                st.caption(T.MODULE_COOLDOWN.format(date=T.fmt_dt(module_state.cooldown_until)))
            if module_state.remediation:
                st.markdown(f'**{T.MODULE_REMEDIATION}**')
                st.markdown('\n'.join(f'- {T.MODULE_REMEDIATION_LINE.format(skill=skill, done=done, required=required)}'
                                      for skill, (done, required) in module_state.remediation.items()))
            for skill in module_state.exhausted_skills:
                st.caption(T.MODULE_REMEDIATION_EXHAUSTED.format(skill=skill))
            if module_state.validated_rules_version is not None and \
                    module_state.validated_rules_version != rules.RULES_VERSION:
                st.caption(T.MODULE_VALIDATED_RULES.format(n=module_state.validated_rules_version))
        W.nav_button(T.MODULE_EXAM_OPEN, 'evaluation', key=S.widget_key(SCREEN, 'exam', module.id),
                     disabled=module.examen is None, m=module.id, e=target)
    if module_state is not None and (module_state.reeval_due is not None or module_state.confirmations):
        with st.container(border=True):
            st.markdown(f'**{T.MODULE_REEVAL}**')
            if module_state.reeval_due is not None:
                st.caption(T.MODULE_REEVAL_DUE.format(date=T.fmt_day(module_state.reeval_due)))
            st.caption(T.MODULE_REEVAL_CONFIRMED.format(n=module_state.confirmations, f=module_state.reeval_failures))
            W.gate_box(ctx.state.gates.get(f'{module.id}.REEVAL', Gate(False, ())))
            W.nav_button(T.MODULE_EXAM_OPEN, 'evaluation', key=S.widget_key(SCREEN, 'reeval', module.id),
                         m=module.id, e=f'{module.id}.REEVAL')


def _attempts(ctx: S.Ctx, module: Module) -> None:
    st.subheader(T.MODULE_ATTEMPTS)
    records = [record for record in ctx.state.attempts if record.module_id == module.id]
    if not records:
        st.caption(T.MODULE_NO_ATTEMPT)
        return
    records.sort(key=lambda r: (r.submitted_at or r.started_at, r.attempt_id), reverse=True)
    for record in records:
        cols = st.columns([6, 2])
        score = dashboard.format_pct(dashboard.attempt_score(record))
        with cols[0]:
            st.markdown(T.MODULE_ATTEMPT_LINE.format(date=T.fmt_day(record.submitted_at or record.started_at),
                                                     kind=T.label(T.KIND, record.kind), aid=record.assessment_id,
                                                     decision=T.label(T.DECISION, record.decision), score=score))
        with cols[1]:
            W.nav_button(T.EVAL_SHOW_ATTEMPT, 'evaluation', key=S.widget_key(SCREEN, 'attempt', record.attempt_id),
                         m=module.id, e=record.assessment_id, a=record.attempt_id)


def render(ctx: S.Ctx) -> None:
    module_id = ctx.route.get('m', '')
    module = ctx.curriculum.modules.get(module_id)
    W.back_button('cursus', key=S.widget_key(SCREEN, 'back', module_id or 'none'))
    if module is None:
        st.header(T.SCREEN_LABELS[SCREEN])
        st.warning(T.MODULE_UNKNOWN.format(id=module_id or '—'))
        return
    module_state = ctx.state.modules.get(module.id)
    st.header(f'{module.id} — {module.titre}')
    W.status_pill(module_state.statut if module_state is not None else 'fiche')
    if module.statut == 'fiche' or not ctx.curriculum.assessable(module.id):
        st.info(T.MODULE_FICHE_ONLY)
    gate = ctx.state.gates.get(module.id, Gate(False, ()))
    W.gate_box(gate)
    _fiche(ctx, module)
    _chapters(ctx, module, W.readable(gate))      # read-only store: lessons and exercises stay readable
    if module.statut != 'fiche':
        _exam_card(ctx, module)
        _attempts(ctx, module)
    W.nav_button(T.MODULE_BRIEF, 'professeur', key=S.widget_key(SCREEN, 'brief', module.id), m=module.id)
