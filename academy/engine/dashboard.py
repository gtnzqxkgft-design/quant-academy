from __future__ import annotations

# Dashboard aggregates of Quant Academy (SPEC §9.5): pure functions over the reducer's state
# (engine/mastery.py). No I/O, no clock (`now` is passed in), no Streamlit.
#
# Rules enforced here (§9.5, §11.4, PROJET "Ne flatte pas") :
# - three separate counts (étudié, compris, validé), never a blended percentage;
# - a level is never claimed without evidence: `valide` comes only from the reducer (validations of
#   stored attempts), a score is None when nothing was evaluated ("non évalué" is never 0 %), and
#   every status carries its evidence (`ProgressRow.preuve`: date, attempt, score);
# - self-assessed rubric scores are labelled "auto-évalué — ne compte pas" (AUTO_EVAL_LABEL);
#   `reussi_apres_corrige` is shown as "réussi après lecture du corrigé" (OUTCOME_LABELS); time is an
#   "estimation" (TIME_LABEL);
# - the snapshot holds no key and no solution: only statuses, scores, dates, skill states, the
#   student's own wrong answers and ids.
#
# Additions to the §9.5 listing (documented in the WP-C report):
# - ProgressRow extras (with defaults, after the spec fields): departement_titre, matiere_titre,
#   module_statut, a_retravailler, preuve, score_source;
# - DepartmentCount extras: titre, numero;
# - helpers: department_order, track_of_time_entry, week_targets, week_hours, module_score,
#   attempt_score, format_pct, format_day, OUTCOME_LABELS, AUTO_EVAL_LABEL, TIME_LABEL,
#   SNAPSHOT_FORMAT, SNAPSHOT_VERSION.
#
# Interpretations:
# - progress_table covers the assessable modules (statut redige, no load error), chapters in
#   catalogue order; `score` is the evidence of the displayed status: the validating exam score
#   (min(pct_auto, pct_total)) or the counting dossier rubric for a validated chapter, else the latest
#   conforming quiz, else None.
# - department_counts counts every module of the catalogue (fiches included: the totals give the
#   scale of the curriculum); departments in their `numero` order, separate ones (REC) last.
# - time_by_track: a time_logged entry counts for 'lecture' when its activity is 'lecture', for
#   rules.PROJECT_TRACK when its activity is 'projet', else for the track of its module; entries with
#   neither are not attributed to a track. Targets: rules.V1_WEEKLY_HOURS (the first version's week,
#   no physics target) in the 12-hour mode; in the 10-hour mode, project time (quant) and reading
#   (lecture) lose WEEK_MODE_10_CUT_H each (§9.6). The 25-hour week of rules.WEEKLY_HOURS is the v2's.
# - calendar_position: the planned month counts whole calendar months since the enrolment date
#   (capped at CURRICULUM_MONTHS); the validated month is the last month m such that every
#   non-optional module ending at or before m is valide or a_consolider; the lag is
#   max(0, planned - 1 - validated) (the current month is not late yet).
# - Days and weeks are the student's local ones (engine/localtime.py, QA_TZ; SPEC §0 "Time"):
#   "today" in calendar_position and snapshot, the Monday of a week, the validation day of
#   progress_table and every date of format_day. time_log days are read as stored (`jour`).

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, replace
from datetime import date, datetime, timedelta, timezone

from academy.engine import localtime, rules
from academy.engine.mastery import (
    OUTCOMES,
    SUMMATIVE_KINDS,
    AcademyState,
    AttemptRecord,
    ErrorStat,
    SkillState,
    best_outcome,
    notions_a_reviser,
    week_mode,
)
from academy.engine.model import DEPARTMENTS, Curriculum, Module

SNAPSHOT_FORMAT = 'qa-snapshot'
SNAPSHOT_VERSION = 1
AUTO_EVAL_LABEL = 'auto-évalué — ne compte pas pour la validation'
TIME_LABEL = 'estimation'
NOT_EVALUATED = 'non évalué'
OUTCOME_LABELS: Mapping[str, str] = {
    'non_tente': 'non tenté',
    'en_cours': 'en cours',
    'echoue': 'échoué (solution lue avant une bonne réponse)',
    'reussi_apres_corrige': 'réussi après lecture du corrigé',
    'reussi_avec_aide': 'réussi avec aide',
    'reussi_sans_aide': 'réussi sans aide',
}
DECISION_LABELS: Mapping[str, str] = {
    'valide': 'validé', 'refuse': 'refusé', 'en_attente': 'correction en attente', 'non_conforme': 'non conforme',
    'annule': 'annulé', 'reussi': 'réussi', 'echoue': 'échoué', 'informatif': 'informatif',
}


# =================================================================================================
# Records (§9.5)
# =================================================================================================

@dataclass(frozen=True)
class ProgressRow:
    departement: str                       # department id ('MATH')
    matiere: str                           # matière id ('MATH.algebre')
    module_id: str
    module_titre: str
    chapitre_id: str
    chapitre_titre: str
    etudie: bool
    compris: bool
    valide: bool
    statut: str                            # chapter status: non_commence | en_cours | etudie | compris | valide
    score: float | None                    # evidence of the status (see header); None = non évalué
    date_validation: date | None
    erreurs_recurrentes: tuple[str, ...]   # recurring tags (>= 3 in 30 days) touching the chapter's skills
    competences_acquises: tuple[str, ...]  # chapter skills `validee`
    competences_a_retravailler: tuple[str, ...]
    prochaine_etape: str
    # extras
    departement_titre: str = ''
    matiere_titre: str = ''
    module_statut: str = ''
    a_retravailler: bool = False
    preuve: str = NOT_EVALUATED            # French evidence line: what, when, score
    score_source: str | None = None        # 'examen' | 'dossier' | 'quiz' | None


@dataclass(frozen=True)
class DepartmentCount:
    departement: str                       # department id
    separe: bool                           # REC: "Département séparé", listed last
    chapitres: int
    etudies: int
    compris: int
    valides: int
    modules: int
    modules_valides: int
    # extras
    titre: str = ''
    numero: int = 0


@dataclass(frozen=True)
class CalendarPosition:
    mois_prevu: int | None                 # None before the enrolment
    mois_valide: int                       # last month whose modules are all validated (0 = none)
    retard_mois: int


# =================================================================================================
# Small helpers (public: also used by the planner and the brief)
# =================================================================================================

def format_pct(value: float | None) -> str:
    """'87 %', '87,5 %'; NOT_EVALUATED for None (never '0 %' for missing evidence)."""
    if value is None:
        return NOT_EVALUATED
    text = f'{value:.1f}'.replace('.', ',')
    if text.endswith(',0'):
        text = text[:-2]
    return f'{text} %'


def format_day(moment: datetime | date | None) -> str:
    """'12/01/2026' (local day of a datetime, localtime.local_day; a naive one is read as UTC); '' for None."""
    if moment is None:
        return ''
    return localtime.format_day(moment)


def _aware(moment: datetime) -> datetime:
    if moment.tzinfo is None or moment.utcoffset() is None:
        return moment.replace(tzinfo=timezone.utc)
    return moment.astimezone(timezone.utc)


def attempt_score(record: AttemptRecord) -> float | None:
    """Score of an attempt as it counts: min(pct_auto, pct_total) when the rubric is in, else pct_auto
    for an attempt without open part; None while a rubric is awaited (the score is not known yet)."""
    if record.pct_auto is None:
        return None
    if record.awaiting_rubric:
        return None
    if record.pct_total is None:
        return record.pct_auto
    return min(record.pct_auto, record.pct_total)


def _record(state: AcademyState, attempt_id: str | None) -> AttemptRecord | None:
    if attempt_id is None:
        return None
    for record in state.attempts:
        if record.attempt_id == attempt_id:
            return record
    return None


def module_score(curriculum: Curriculum, state: AcademyState, module_id: str) -> tuple[float | None, str | None, datetime | None]:
    """(score, source, date) of the module's validation: the validating exam attempt for an examen
    module, the counting dossier rubric for a dossier module; (None, None, None) when not validated."""
    module_state = state.modules.get(module_id)
    module = curriculum.modules.get(module_id)
    if module_state is None or module is None or module_state.statut not in ('valide', 'a_consolider'):
        return None, None, None
    if module.evaluation == 'dossier':
        dossier = state.projects.get(f'{module_id}.DOSSIER')
        if dossier is None:
            return None, None, module_state.validated_on
        return dossier.rubric_pct, 'dossier', dossier.validated_on or module_state.validated_on
    record = _record(state, module_state.validating_attempt)
    if record is None:
        return None, None, module_state.validated_on
    return attempt_score(record), 'examen', module_state.validated_on


def department_order(curriculum: Curriculum) -> list[tuple[str, str, bool, int]]:
    """[(id, titre, separe, numero)] in display order: academic departments by numero, separate ones
    (REC) last. Departments missing from departements.toml are derived from the module ids."""
    found: dict[str, tuple[str, str, bool, int]] = {}
    for department in curriculum.departments.values():
        found[department.id] = (department.id, department.titre, bool(department.separe), department.numero)
    for module in curriculum.modules.values():
        dept = module.departement or module.id.split('-', 1)[0]
        if dept not in found:
            numero = DEPARTMENTS.index(dept) + 1 if dept in DEPARTMENTS else len(DEPARTMENTS) + 1
            found[dept] = (dept, dept, dept == 'REC', numero)
    return sorted(found.values(), key=lambda entry: (entry[2], entry[3], entry[0]))


def _matiere_title(curriculum: Curriculum, module: Module) -> str:
    department = curriculum.departments.get(module.departement)
    if department is not None:
        return department.matieres.get(module.matiere, module.matiere)
    return module.matiere


def _department_title(curriculum: Curriculum, dept_id: str) -> str:
    department = curriculum.departments.get(dept_id)
    return department.titre if department is not None else dept_id


def track_of_time_entry(curriculum: Curriculum, activity: str, module_id: str | None) -> str | None:
    """Track credited by one time_log entry (see the header); None when it cannot be attributed."""
    if activity == 'lecture':
        return 'lecture'
    if activity == 'projet':
        return rules.PROJECT_TRACK
    if module_id:
        try:
            return curriculum.piste(module_id)
        except KeyError:
            return None
    return None


def week_targets(mode: int) -> dict[str, float]:
    """Weekly hours per track: rules.V1_WEEKLY_HOURS (12-hour mode); the 10-hour mode removes
    WEEK_MODE_10_CUT_H of project time (quant, Friday) and of reading (lecture, Saturday) (§9.6)."""
    targets = {track: float(rules.V1_WEEKLY_HOURS.get(track, 0.0)) for track in rules.TRACKS}
    if mode != rules.V1_WEEK_MODES[0]:
        for track in (rules.PROJECT_TRACK, 'lecture'):
            targets[track] = max(0.0, targets[track] - rules.WEEK_MODE_10_CUT_H)
    return targets


def _monday(day: date) -> date:
    return localtime.week_start(day)


def week_hours(curriculum: Curriculum, state: AcademyState, week_start: date) -> dict[str, float]:
    """Hours logged per track in the 7 days from the Monday of week_start (measured and declared);
    week_start is a local day (localtime.local_day) and entries count by their stored `jour`."""
    start = _monday(week_start)
    end = start + timedelta(days=7)
    done = {track: 0.0 for track in rules.TRACKS}
    for day, activity, module_id, seconds, _source in state.time_log:
        if not start <= day < end:
            continue
        track = track_of_time_entry(curriculum, activity, module_id)
        if track in done:
            done[track] += seconds / 3600.0
    return done


def _chapter_skills(curriculum: Curriculum, chapter_id: str) -> tuple[str, ...]:
    try:
        return curriculum.chapter(chapter_id).competences
    except KeyError:
        return ()


# =================================================================================================
# §9.5 functions
# =================================================================================================

def recurring_errors(state: AcademyState, now: datetime) -> list[ErrorStat]:
    """Tags seen >= 3 times in the last 30 days, each with up to two real wrong answers."""
    moment = _aware(now)
    window = timedelta(days=rules.RECURRING_ERROR_WINDOW_DAYS)
    found: list[ErrorStat] = []
    for stat in state.errors.values():
        occurrences = stat.occurrences or (stat.last_seen,) * stat.count
        recent = sum(1 for seen in occurrences if moment - window <= _aware(seen) <= moment)
        if recent >= rules.RECURRING_ERROR_MIN:
            found.append(replace(stat, count_recent=recent, examples=tuple(stat.examples[:rules.ERROR_EXAMPLES_MAX])))
    found.sort(key=lambda stat: (-stat.count_recent, stat.tag))
    return found


def diagnosed_domains(state: AcademyState) -> tuple[int, int]:
    """(initial diagnostics done, 5); done = every item answered or marked 'je ne sais pas'."""
    done = sum(1 for diagnostic_id in rules.INITIAL_DIAGNOSTICS
               if state.diagnostics.get(diagnostic_id) is not None and state.diagnostics[diagnostic_id].done)
    return done, len(rules.INITIAL_DIAGNOSTICS)


def skills_matrix(curriculum: Curriculum, state: AcademyState, module_id: str | None = None) -> list[SkillState]:
    """Skill states with demonstrated level, parts counted and date of last evidence, in catalogue
    order. With module_id: that module's skills. Without: the skills of assessable modules plus any
    skill with evidence."""
    result: list[SkillState] = []
    for module in curriculum.modules.values():
        if module_id is not None and module.id != module_id:
            continue
        keep_all = module_id is not None or curriculum.assessable(module.id)
        for skill in module.competences:
            found = state.skills.get(skill.id)
            if found is None:
                found = SkillState(skill.id, 'non_evaluee', None, None, 0, None, module.id, skill.critique, 'aucune')
            if keep_all or found.statut != 'non_evaluee' or found.evidence != 'aucune':
                result.append(found)
    return result


def exam_history(state: AcademyState) -> list[AttemptRecord]:
    """Every summative attempt (quiz, exam, re-evaluation, cumulative), failures, non-conforming and
    cancelled ones included, newest first."""
    records = [record for record in state.attempts if record.kind in SUMMATIVE_KINDS]
    records.sort(key=lambda r: (r.submitted_at or r.started_at, r.attempt_id), reverse=True)
    return records


def time_by_track(curriculum: Curriculum, state: AcademyState, week_start: date) -> dict[str, tuple[float, float]]:
    """Hours done this week against the 3.5 / 3 / 2.5 / 2 / 1 targets, per track ({track: (done, target)});
    targets follow the weekly mode of that week (week_targets)."""
    done = week_hours(curriculum, state, week_start)
    targets = week_targets(week_mode(state, _monday(week_start)))
    return {track: (round(done[track], 2), targets[track]) for track in rules.TRACKS}


def _exercise_questions(curriculum: Curriculum, module: Module) -> list[tuple[str, list[str]]]:
    """[(question id, [item ids])] of the module's exercises, catalogue order."""
    grouped: dict[str, list[str]] = {}
    for chapter in module.chapitres:
        for item in chapter.exercices:
            if item.in_app:
                continue                 # done in the new app only
            grouped.setdefault(item.question_id, []).append(item.id)
    return list(grouped.items())


def exercise_outcomes(curriculum: Curriculum, state: AcademyState, module_id: str | None = None) -> dict[str, int]:
    """Counts by outcome over exercise questions (the displayed outcome of a question is the best over
    its items, §5.6): non_tente, en_cours, echoue, reussi_apres_corrige, reussi_avec_aide,
    reussi_sans_aide. Assessable modules, or the given module."""
    counts = {outcome: 0 for outcome in OUTCOMES}
    for module in curriculum.modules.values():
        if module_id is not None and module.id != module_id:
            continue
        if module_id is None and not curriculum.assessable(module.id):
            continue
        for _question, item_ids in _exercise_questions(curriculum, module):
            outcomes = [state.exercises[i].outcome for i in item_ids if i in state.exercises]
            counts[best_outcome(outcomes)] += 1
    return counts


def calendar_position(curriculum: Curriculum, state: AcademyState, now: datetime) -> CalendarPosition:
    """Planned month (from the enrolment date) against the last fully validated month."""
    validated_month = 0
    ending: dict[int, list[str]] = {}
    for module in curriculum.modules.values():
        if not module.optionnel:
            ending.setdefault(module.mois_fin, []).append(module.id)
    last_month = max([rules.CURRICULUM_MONTHS, *ending]) if ending else rules.CURRICULUM_MONTHS
    for month in range(1, last_month + 1):
        modules = ending.get(month, [])
        if all(state.modules.get(m) is not None and state.modules[m].statut in ('valide', 'a_consolider')
               for m in modules):
            if modules:
                validated_month = month
            continue
        break
    if state.enrolled_on is None:
        return CalendarPosition(None, validated_month, 0)
    today = localtime.local_day(_aware(now))
    start = state.enrolled_on
    elapsed = (today.year - start.year) * 12 + (today.month - start.month) - (1 if today.day < start.day else 0)
    planned = min(max(elapsed, 0) + 1, rules.CURRICULUM_MONTHS)
    return CalendarPosition(planned, validated_month, max(0, planned - 1 - validated_month))


def department_counts(curriculum: Curriculum, state: AcademyState) -> list[DepartmentCount]:
    """Per department (REC last, flagged separe): three separate counts, never a blended percentage."""
    result: list[DepartmentCount] = []
    for dept_id, titre, separe, numero in department_order(curriculum):
        modules = [m for m in curriculum.modules.values() if (m.departement or m.id.split('-', 1)[0]) == dept_id]
        chapters = [c for m in modules for c in m.chapitres]
        states = [state.chapters.get(c.id) for c in chapters]
        result.append(DepartmentCount(
            departement=dept_id, separe=separe, chapitres=len(chapters),
            etudies=sum(1 for s in states if s is not None and s.etudie),
            compris=sum(1 for s in states if s is not None and s.compris),
            valides=sum(1 for s in states if s is not None and s.valide),
            modules=len(modules),
            modules_valides=sum(1 for m in modules if state.modules.get(m.id) is not None
                                and state.modules[m.id].statut in ('valide', 'a_consolider')),
            titre=titre, numero=numero))
    return result


def _chapter_errors(curriculum: Curriculum, recurring: Sequence[ErrorStat], chapter_id: str) -> tuple[str, ...]:
    skills = set(_chapter_skills(curriculum, chapter_id))
    tags: list[str] = []
    for stat in recurring:
        in_chapter = bool(skills.intersection(stat.skills)) or any(
            str(example.get('item_id', '')).startswith(chapter_id + '.') for example in stat.examples)
        if in_chapter and stat.tag not in tags:
            tags.append(stat.tag)
    return tuple(tags)


def _tutor_skills(state: AcademyState) -> list[str]:
    return list(notions_a_reviser(state).get('professeur', ()))


def progress_table(curriculum: Curriculum, state: AcademyState, now: datetime) -> list[ProgressRow]:
    """One row per chapter of every assessable module: the eleven columns of master prompt §10
    (département, matière, module, chapitre, statut, score, date de validation, erreurs récurrentes,
    compétences acquises, compétences à retravailler, prochaine étape), plus the three facts."""
    from academy.engine import planner   # planner imports this module: imported here, at call time

    recurring = recurring_errors(state, now)
    tutor = _tutor_skills(state)
    rows: list[ProgressRow] = []
    for module in curriculum.modules.values():
        if not curriculum.assessable(module.id):
            continue
        module_state = state.modules.get(module.id)
        validation_score, validation_source, validation_at = module_score(curriculum, state, module.id)
        for chapter in module.chapitres:
            chapter_state = state.chapters.get(chapter.id)
            if chapter_state is None:
                continue
            skills = chapter.competences
            acquired = tuple(s for s in skills if state.skills.get(s) is not None and state.skills[s].statut == 'validee')
            rework = list(chapter_state.skills_to_rework)
            rework.extend(s for s in tutor if s in skills and s not in rework)
            score: float | None = None
            source: str | None = None
            preuve = NOT_EVALUATED
            validated_day: date | None = None
            if chapter_state.valide:
                score, source = validation_score, validation_source
                validated_day = localtime.local_day(validation_at) if validation_at is not None else None
                what = 'examen du module' if source == 'examen' else 'dossier du module'
                preuve = f'{what} validé le {format_day(validation_at)} : {format_pct(score)}'
            elif chapter_state.quiz_last_pct is not None:
                score, source = chapter_state.quiz_last_pct, 'quiz'
                quiz = [r for r in state.attempts if r.assessment_id == f'{chapter.id}.QUIZ'
                        and r.decision in ('reussi', 'echoue')]
                when = format_day(quiz[-1].submitted_at) if quiz else ''
                verdict = 'réussi' if chapter_state.compris else 'échoué'
                preuve = f'quiz du {when} {verdict} : {format_pct(score)}' if when else f'quiz {verdict} : {format_pct(score)}'
                if chapter_state.compris and module_state is not None and module_state.statut in ('valide', 'a_consolider'):
                    preuve += ' ; module validé, chapitre à retravailler : ' + (', '.join(chapter_state.skills_to_rework) or 'quiz')
            elif chapter_state.etudie:
                preuve = 'leçon lue et points de contrôle répondus : cela ne prouve aucune compréhension'
            step = planner.chapter_step(curriculum, state, chapter.id)
            if step is not None:
                next_step = step.titre
            elif chapter_state.valide:
                next_step = 'aucune : chapitre validé'
            elif chapter_state.compris:
                next_step = "chapitre compris : suite du module (exercices, puis examen ou dossier)"
            else:
                gate = state.gates.get(module.id)
                reasons = ' ; '.join(gate.reasons) if gate is not None and not gate.ok else ''
                next_step = f'leçons fermées : {reasons}' if reasons else 'aucune étape disponible pour le moment'
            rows.append(ProgressRow(
                departement=module.departement, matiere=module.matiere, module_id=module.id, module_titre=module.titre,
                chapitre_id=chapter.id, chapitre_titre=chapter.titre, etudie=chapter_state.etudie,
                compris=chapter_state.compris, valide=chapter_state.valide, statut=chapter_state.statut,
                score=score, date_validation=validated_day,
                erreurs_recurrentes=_chapter_errors(curriculum, recurring, chapter.id),
                competences_acquises=acquired, competences_a_retravailler=tuple(rework), prochaine_etape=next_step,
                departement_titre=_department_title(curriculum, module.departement),
                matiere_titre=_matiere_title(curriculum, module),
                module_statut=module_state.statut if module_state is not None else '',
                a_retravailler=chapter_state.a_retravailler, preuve=preuve, score_source=source))
    return rows


# =================================================================================================
# Snapshot (export and brief): JSON-serialisable, no key, no solution
# =================================================================================================

def _iso(moment: datetime | date | None) -> str | None:
    if moment is None:
        return None
    if isinstance(moment, datetime):
        return _aware(moment).isoformat()
    return moment.isoformat()


def _round(value: float | None) -> float | None:
    return None if value is None else round(float(value), 2)


def _attempt_entry(record: AttemptRecord) -> dict[str, object]:
    return {
        'tentative': record.attempt_id, 'evaluation': record.assessment_id, 'type': record.kind,
        'module': record.module_id, 'debut': _iso(record.started_at), 'remise': _iso(record.submitted_at),
        'cloture': record.closed_by, 'conforme': record.conforme, 'decision': record.decision,
        'decision_texte': DECISION_LABELS.get(record.decision, record.decision),
        'pct_auto': _round(record.pct_auto), 'pct_total': _round(record.pct_total),
        'pct_prerequis': _round(record.pct_prerequis), 'score': _round(attempt_score(record)),
        'correction_attendue': record.awaiting_rubric, 'correction_publiee': record.correction_released,
        'correcteur': record.rubric_source,
        'auto_evaluation_pct': _round(record.auto_evaluation_pct),
        'auto_evaluation': AUTO_EVAL_LABEL if record.auto_evaluation_pct is not None else None,
        'contenu_modifie': record.content_changed, 'regles_version': record.rules_version,
        'par_competence': {skill: [c, n] for skill, (c, n) in sorted(record.by_skill.items())},
    }


def _module_entry(curriculum: Curriculum, state: AcademyState, module: Module, now: datetime) -> dict[str, object]:
    module_state = state.modules.get(module.id)
    score, source, validated_at = module_score(curriculum, state, module.id)
    chapters = [state.chapters.get(c.id) for c in module.chapitres]
    try:
        track = curriculum.piste(module.id)
    except KeyError:
        track = ''
    entry: dict[str, object] = {
        'id': module.id, 'titre': module.titre, 'departement': module.departement, 'piste': track,
        'evaluation': module.evaluation, 'contenu': module.statut,
        'statut': module_state.statut if module_state is not None else 'fiche',
        'chapitres': len(module.chapitres),
        'chapitres_etudies': sum(1 for c in chapters if c is not None and c.etudie),
        'chapitres_compris': sum(1 for c in chapters if c is not None and c.compris),
        'chapitres_valides': sum(1 for c in chapters if c is not None and c.valide),
    }
    if module_state is not None:
        entry.update({
            'exercices_sans_aide': module_state.exercises_unaided, 'exercices': module_state.exercises_total,
            'pret': module_state.pret, 'tentatives_examen': module_state.exam_attempts,
            'echecs_depuis_validation': module_state.failures_since_valid,
            'valide_le': _iso(validated_at), 'score_validation': _round(score), 'preuve_validation': source,
            'regles_version_validation': module_state.validated_rules_version,
            'confirmations': module_state.confirmations, 'echecs_reevaluation': module_state.reeval_failures,
            'reevaluation_due': _iso(module_state.reeval_due), 'nouvelle_tentative_le': _iso(module_state.cooldown_until),
            'remediation': {skill: [done, required] for skill, (done, required) in sorted(module_state.remediation.items())},
            'banque_epuisee_pour': list(module_state.exhausted_skills),
            'temps_heures': round(module_state.time_s / 3600.0, 2), 'temps': TIME_LABEL,
        })
        if module_state.last_exam is not None:
            entry['dernier_examen'] = _attempt_entry(module_state.last_exam)
    return entry


def snapshot(curriculum: Curriculum, state: AcademyState, now: datetime) -> dict:
    """JSON-serialisable summary used by the export and by the brief (no key, no solution)."""
    moment = _aware(now)
    done, total = diagnosed_domains(state)
    position = calendar_position(curriculum, state, moment)
    week = localtime.local_day(moment)
    modules = [_module_entry(curriculum, state, module, moment) for module in curriculum.modules.values()
               if curriculum.assessable(module.id) or (state.modules.get(module.id) is not None
                                                        and state.modules[module.id].statut not in ('fiche', 'verrouille', 'disponible'))]
    rows = progress_table(curriculum, state, moment)
    skills = [
        {'id': s.skill_id, 'module': s.module_id, 'critique': s.critique, 'statut': s.statut, 'pct': _round(s.pct),
         'parties': list(s.parts) if s.parts is not None else None, 'niveau_demontre': s.niveau_demontre,
         'derniere_preuve': _iso(s.last_evidence), 'preuve': s.evidence}
        for s in skills_matrix(curriculum, state)]
    errors = [
        {'etiquette': stat.tag, 'nombre_30_jours': stat.count_recent, 'nombre_total': stat.count,
         'derniere': _iso(stat.last_seen), 'competences': list(stat.skills),
         'exemples': [{'item': str(example.get('item_id', '')), 'partie': str(example.get('part', '')),
                       'reponse': str(example.get('reponse', '')), 'date': str(example.get('date', '')),
                       'source': str(example.get('source', ''))} for example in stat.examples]}
        for stat in recurring_errors(state, moment)]
    debts = [{'type': debt.kind, 'cible': debt.target_id, 'module': debt.module_id, 'echeance': _iso(debt.due),
              'retard_jours': debt.overdue_days, 'bloquante': debt.blocking, 'banque_ok': debt.bank_ok}
             for debt in state.debts]
    projects = [{'id': p.project_id, 'type': p.kind, 'statut': p.statut, 'empreinte': p.empreinte,
                 'controles': [p.controles_ok, p.controles_total], 'grille_pct': _round(p.rubric_pct),
                 'grille_source': p.rubric_source, 'criteres_obligatoires': p.mandatory_ok,
                 'soutenance_pct': _round(p.defense_pct), 'soutenance_source': p.defense_source,
                 'auto_evaluation_pct': _round(p.auto_evaluation_pct),
                 'auto_evaluation': AUTO_EVAL_LABEL if p.auto_evaluation_pct is not None else None,
                 'rendu_le': _iso(p.rendu_on), 'valide_le': _iso(p.validated_on), 'motifs': list(p.reasons)}
                for p in state.projects.values() if p.statut != 'verrouille']
    diagnostics = [{'id': d.diagnostic_id, 'fait': d.done, 'repondus': d.answered, 'total': d.total,
                    'pct': _round(d.pct), 'remis_le': _iso(d.submitted_at)}
                   for d in state.diagnostics.values()]
    times = time_by_track(curriculum, state, week)
    return {
        'format': SNAPSHOT_FORMAT, 'version': SNAPSHOT_VERSION, 'date': moment.isoformat(),
        'regles_version': rules.RULES_VERSION,
        'inscription': _iso(state.enrolled_on), 'mode_hebdo': week_mode(state, week) if state.enrolled_on else None,
        'stockage': {'complet': state.complete, 'durable': state.durable, 'ecriture': state.writable},
        'domaines_diagnostiques': [done, total],
        'calendrier': {'mois_prevu': position.mois_prevu, 'mois_valide': position.mois_valide,
                       'retard_mois': position.retard_mois},
        'temps_semaine': {track: {'fait_h': d, 'objectif_h': t} for track, (d, t) in times.items()},
        'temps': TIME_LABEL,
        'modules': modules,
        'chapitres': [
            {'id': r.chapitre_id, 'module': r.module_id, 'titre': r.chapitre_titre, 'statut': r.statut,
             'etudie': r.etudie, 'compris': r.compris, 'valide': r.valide, 'a_retravailler': r.a_retravailler,
             'score': _round(r.score), 'preuve': r.preuve, 'date_validation': _iso(r.date_validation),
             'erreurs_recurrentes': list(r.erreurs_recurrentes), 'competences_acquises': list(r.competences_acquises),
             'competences_a_retravailler': list(r.competences_a_retravailler), 'prochaine_etape': r.prochaine_etape}
            for r in rows],
        'competences': skills,
        'epreuves': [_attempt_entry(record) for record in exam_history(state)],
        'erreurs_recurrentes': errors,
        'exercices': exercise_outcomes(curriculum, state),
        'dettes': debts,
        'projets': projects,
        'diagnostics': diagnostics,
        'notions_a_reviser': {key: list(value) for key, value in notions_a_reviser(state).items()},
    }


__all__ = [
    'AUTO_EVAL_LABEL', 'CalendarPosition', 'DECISION_LABELS', 'DepartmentCount', 'NOT_EVALUATED', 'OUTCOME_LABELS',
    'ProgressRow', 'SNAPSHOT_FORMAT', 'SNAPSHOT_VERSION', 'TIME_LABEL', 'attempt_score', 'calendar_position',
    'department_counts', 'department_order', 'diagnosed_domains', 'exam_history', 'exercise_outcomes', 'format_day',
    'format_pct', 'module_score', 'progress_table', 'recurring_errors', 'skills_matrix', 'snapshot',
    'time_by_track', 'track_of_time_entry', 'week_hours', 'week_targets',
]
