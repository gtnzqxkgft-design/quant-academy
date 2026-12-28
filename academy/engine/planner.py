from __future__ import annotations

# Planner of Quant Academy (SPEC §9.6, PROJET §6): what to do now, one session, one week. Pure
# functions over the reducer's state (engine/mastery.py); `now` is injected; no I/O, no Streamlit.
#
# next_action priority (§9.6), first match wins:
#   (1) resume the open attempt (everything else is locked anyway);
#       then two blockers that make every other step impossible: the store is read-only
#       ('lecture_seule'), or the enrolment is missing ('inscription');
#   (2) pending correction steps: an attempt `en_attente` (rubric to obtain through the brief,
#       mode correction), a project or dossier `rendu` without its counting rubric (correction) or
#       its defence (soutenance / entretien), untagged wrong answers of the latest summative attempt
#       submitted less than ERROR_TAGGING_WINDOW_H ago ('classer_erreurs');
#   (3) debts: blocking ones first, then the others by due date (re-evaluation, cumulative, special
#       exam), when their gate is open;
#   (4) remediation after a refused exam (fresh exercises of the listed skills);
#   (5) a module exam whose gate is open and whose module is `pret` (the direct exam, allowed once
#       without `pret`, is never suggested), or a dossier whose gate is open on a day of its track;
#       the initial and chapter diagnostics are optional and never suggested (DECISIONS.md item 5:
#       the student reads the lessons first and skips what they already know);
#   (6) the next step on today's track: first unread section,
#       checkpoints, exercises until the chapter's unaided share reaches READY_EXERCISE_SHARE, the
#       quiz; then module exercises until `pret`, the exam or the dossier. When the next module of
#       the track is a fiche: "Le module suivant (<id>) n'est pas encore rédigé" and the action
#       becomes revision (RAPPEL, exercises never attempted in chapters already studied, due
#       re-evaluations), the project of the month, or reading;
#   (7) when today's track has nothing left (or today's minutes are already logged): the track with
#       the largest weekly deficit (dashboard.time_by_track).
#
# Week (PROJET §6): Monday maths, Tuesday python, Wednesday finance, Thursday probability and
# statistics (maths exercises and consolidation while no PROB module is open), Friday quant and the
# project of the month (PRJ-M01..M05, then EXA-S1, by month), Saturday maths exercises, exams,
# revisions and reading in English, Sunday rest. Segments of a session: rules.SESSION_SEGMENTS_MIN.
# The 10-hour mode (mastery.week_mode, or plan_week(mode=10)) removes WEEK_MODE_10_CUT_H from the
# Friday 'projet' segment and from the Saturday 'lecture' segment; exercise minutes never change.
#
# Additions to the §9.6 listing (documented in the WP-C report):
# - Action extras (defaults): piste (track), cible (target id), segment (session segment);
# - SessionPlan.piste is a track, or 'mixte' for Saturday;
# - routes use the §9.2 keys (qa, m, c, s, e, x, p) and, for the professor screen, 'mode' and 'cible';
# - public helpers: chapter_step (used by dashboard.progress_table), day_minutes, day_segments,
#   reading_action, DAYS, DAY_TRACKS, ACTION_KINDS.
#
# Interpretations:
# - "Today" is the student's local day (engine/localtime.py, QA_TZ; SPEC §0 "Time", review M10): at
#   00:30 in Paris the planner shows the new day's plan even though it is still yesterday in UTC.
#   The time already logged today is read from the stored `jour` of time_logged (local as well).
#   Windows and delays (ERROR_TAGGING_WINDOW_H, cooldowns) stay UTC time spans.
# - ChapterState holds the number of sections read, not which ones: the next section is
#   sections[sections_read] (the lesson screen reads them in order).
# - A dossier is long work: it is the next action on the days of its track only, not every day.
# - A module whose lessons are closed, or that is waiting (cooldown, nothing answerable), stops the
#   track with its reason instead of jumping to a later module (which would depend on it).

import math
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field, replace
from datetime import date, datetime, timedelta, timezone

from academy.engine import dashboard, localtime, rules
from academy.engine.mastery import (
    MSG_INCOMPLETE,
    MSG_NOT_DURABLE,
    MSG_READ_ONLY,
    SUMMATIVE_KINDS,
    AcademyState,
    Debt,
    ExerciseState,
    describe_debt,
    remediation_items,
    week_mode,
)
from academy.engine.model import Chapter, Curriculum, Item, Module, Reference

DAYS: tuple[str, ...] = localtime.DAY_NAMES   # 'lundi' .. 'dimanche'
DAY_TRACKS: tuple[str | None, ...] = ('maths', 'python', 'finance', 'maths', 'quant', 'mixte', None)
DAY_TEMPLATES: tuple[str | None, ...] = ('cours', 'cours', 'cours', 'cours', 'projet', 'mixte', None)
MODE_10_CUTS: Mapping[int, str] = {4: 'projet', 5: 'lecture'}   # weekday -> segment shortened in mode 10
PROBABILITY_DEPARTMENTS: tuple[str, ...] = ('PROB',)

ACTION_KINDS: tuple[str, ...] = (
    'reprendre_epreuve', 'lecture_seule', 'inscription', 'correction', 'soutenance', 'classer_erreurs',
    'reevaluation', 'cumulatif', 'examen_special', 'remediation', 'examen', 'dossier', 'sauvegarde',
    'diagnostic', 'diagnostic_chapitre', 'objectifs', 'lecon', 'points_de_controle', 'exercices', 'quiz',
    'rappel', 'projet', 'lecture', 'revision', 'cloture', 'attente', 'repos',
)

_EPS = rules.PCT_TOLERANCE
_READ_CLOSE = '« Clore la session »'


# =================================================================================================
# Records (§9.6)
# =================================================================================================

@dataclass(frozen=True)
class Action:
    kind: str                              # ACTION_KINDS
    titre: str
    detail: str
    route: Mapping[str, str]               # st.query_params of the screen (§9.2)
    duree_min: int
    # extras
    piste: str | None = None               # track of the action
    cible: str | None = None               # assessment, item, project or attempt id it concerns
    segment: str | None = None             # session segment it fills (session_plan, plan_week)


@dataclass(frozen=True)
class SessionPlan:
    jour: str                              # 'lundi' .. 'samedi'
    piste: str                             # track of the day, 'mixte' on Saturday
    duree_min: int
    actions: tuple[Action, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class _Stop:
    """A track cannot advance now: its next module is a fiche, locked or waiting (text says why)."""
    target: str
    text: str
    fiche: bool


# =================================================================================================
# Small helpers
# =================================================================================================

def _aware(moment: datetime) -> datetime:
    if moment.tzinfo is None or moment.utcoffset() is None:
        return moment.replace(tzinfo=timezone.utc)
    return moment.astimezone(timezone.utc)


def _route(qa: str, **params: str | None) -> dict[str, str]:
    route = {'qa': qa}
    for key, value in params.items():
        if value:
            route[key] = value
    return route


def _gate_ok(state: AcademyState, key: str) -> bool:
    gate = state.gates.get(key)
    return gate is not None and gate.ok


def _gate_reasons(state: AcademyState, key: str) -> str:
    gate = state.gates.get(key)
    if gate is None:
        return f'{key} : inconnu'
    return ' ; '.join(gate.reasons)


def _piste(curriculum: Curriculum, module_id: str | None) -> str | None:
    if not module_id:
        return None
    try:
        return curriculum.piste(module_id)
    except KeyError:
        return None


def _validated(state: AcademyState, module_id: str) -> bool:
    module_state = state.modules.get(module_id)
    return module_state is not None and module_state.statut in ('valide', 'a_consolider')


def _track_modules(curriculum: Curriculum, track: str, departments: Sequence[str] | None = None) -> list[Module]:
    """Non-optional modules of a track in calendar order (start month, end month, catalogue order)."""
    order = {module_id: index for index, module_id in enumerate(curriculum.modules)}
    found = [m for m in curriculum.modules.values()
             if not m.optionnel and _piste(curriculum, m.id) == track
             and (departments is None or m.departement in departments)]
    return sorted(found, key=lambda m: (m.mois_debut, m.mois_fin, order[m.id]))


def _taken(state: AcademyState, assessment_id: str) -> bool:
    return any(r.assessment_id == assessment_id and r.decision != 'annule' for r in state.attempts)


def _needed(total: int) -> int:
    """Unaided questions required for the READY_EXERCISE_SHARE of `total` questions."""
    return max(0, math.ceil(rules.READY_EXERCISE_SHARE * total - _EPS))


def _groups(items: Sequence[Item]) -> list[tuple[str, list[Item]]]:
    grouped: dict[str, list[Item]] = {}
    for item in items:
        if item.in_app:
            continue                 # done in the new app only
        grouped.setdefault(item.question_id, []).append(item)
    return list(grouped.items())


def _pick_exercise(state: AcademyState, items: Sequence[Item], *, fresh_only: bool = False
                   ) -> tuple[Item | None, int, int]:
    """(item to work on, questions reussi_sans_aide, questions) among exercise items: an open cycle
    first, then a question never tried, then the least recently tried; never a question already
    reussi_sans_aide; only items whose `can_answer` is true. fresh_only: never-tried items only."""
    unaided = 0
    best: tuple[tuple[int, float, int], Item] | None = None
    groups = _groups(items)
    for position, (_question, group) in enumerate(groups):
        states: list[ExerciseState | None] = [state.exercises.get(item.id) for item in group]
        if any(s is not None and s.outcome == 'reussi_sans_aide' for s in states):
            unaided += 1
            continue
        for offset, (item, exercise) in enumerate(zip(group, states)):
            if exercise is None or not exercise.can_answer or not exercise.known:
                continue
            if fresh_only and exercise.outcome != 'non_tente':
                continue
            bucket = 0 if exercise.cycle_open else 1 if exercise.outcome == 'non_tente' else 2
            last = exercise.last_try_at.timestamp() if exercise.last_try_at is not None else 0.0
            key = (bucket, last, position * 1000 + offset)
            if best is None or key < best[0]:
                best = (key, item)
    return (best[1] if best is not None else None), unaided, len(groups)


def _module_items(module: Module) -> list[Item]:
    return [item for chapter in module.chapitres for item in chapter.exercices]


def _fmt_day(moment: datetime | None) -> str:
    return dashboard.format_day(moment)


# =================================================================================================
# Chapter and module steps
# =================================================================================================

def _exercise_action(module: Module, chapter_id: str | None, item: Item, titre: str, detail: str,
                     track: str | None, kind: str = 'exercices') -> Action:
    return Action(kind, titre, detail, _route('exercices', m=module.id, c=chapter_id or item.chapter_id, x=item.id),
                  rules.PLANNER_ACTION_MIN['exercices'], track, item.id)


_EXERCISE_HOWTO = ("Sur papier d'abord, puis saisis ta réponse ; les indices puis la solution ne s'ouvrent "
                   "qu'après tes essais (§5.6).")


def _lesson_step(module: Module, chapter: Chapter, sections_read: int, track: str | None) -> Action | None:
    """The first unread section of a chapter, or None when every section is read."""
    lesson = chapter.lesson
    if lesson is None or not lesson.sections or sections_read >= len(lesson.sections):
        return None
    section = lesson.sections[min(sections_read, len(lesson.sections) - 1)]
    minutes = max(rules.PLANNER_ROUND_MIN, round(chapter.duree_min / len(lesson.sections)))
    return Action('lecon', f'Leçon {chapter.id}, section « {section.titre} »',
                  f'Section {sections_read + 1} sur {len(lesson.sections)}. Fais les exemples et '
                  'les démonstrations avant d\'ouvrir leur solution, puis réponds aux points de contrôle.',
                  _route('chapitre', m=module.id, c=chapter.id, s=section.id), minutes, track, section.id)


def chapter_step(curriculum: Curriculum, state: AcademyState, chapter_id: str) -> Action | None:
    """Next step of a chapter that is not yet compris: first unread section, checkpoints, exercises
    until the unaided share, quiz (the optional chapter diagnostic is never a step). None when the
    chapter is compris, its lessons are closed, or nothing can be done on it now."""
    try:
        chapter = curriculum.chapter(chapter_id)
    except KeyError:
        return None
    chapter_state = state.chapters.get(chapter_id)
    module = curriculum.modules.get(chapter.module_id)
    if chapter_state is None or module is None or chapter_state.compris or chapter_state.valide:
        return None
    if not _gate_ok(state, module.id):
        return None
    track = _piste(curriculum, module.id)
    found = _lesson_step(module, chapter, chapter_state.sections_read, track)
    if found is not None:
        return found
    if chapter_state.checkpoints_ok < chapter_state.checkpoints_total:
        left = chapter_state.checkpoints_total - chapter_state.checkpoints_ok
        return Action('points_de_controle', f'Points de contrôle du chapitre {chapter.id}',
                      f'{left} point(s) de contrôle sans réponse : le chapitre est « étudié » quand chaque section '
                      'est lue et chaque point de contrôle a une réponse (cela ne prouve pas la compréhension).',
                      _route('chapitre', m=module.id, c=chapter.id), rules.PLANNER_ACTION_MIN['points_de_controle'],
                      track, chapter.id)
    item, unaided, total = _pick_exercise(state, chapter.exercices)
    needed = _needed(total)
    if item is not None and unaided < needed:
        return _exercise_action(module, chapter.id, item,
                                f'Exercices du chapitre {chapter.id} : {unaided}/{total} réussis sans aide',
                                f'Objectif avant le quiz : {needed} questions réussies sans aide. {_EXERCISE_HOWTO}',
                                track)
    if chapter.quiz is not None:
        quiz = f'{chapter.id}.QUIZ'
        if _gate_ok(state, quiz):
            return Action('quiz', f'Quiz du chapitre {chapter.id} ({chapter.quiz.duree_min} min)',
                          f'Sans cours, sans corrigé, sans IA ; {rules.QUIZ_PASS_PCT:.0f} % requis pour que le '
                          'chapitre soit « compris ».',
                          _route('evaluation', m=module.id, c=chapter.id, e=quiz), chapter.quiz.duree_min, track, quiz)
        if item is not None:
            return _exercise_action(module, chapter.id, item,
                                    f'Exercices du chapitre {chapter.id} : {unaided}/{total} réussis sans aide',
                                    f'Quiz fermé pour le moment : {_gate_reasons(state, quiz)}. {_EXERCISE_HOWTO}',
                                    track)
    return None


def _exam_action(curriculum: Curriculum, state: AcademyState, module: Module) -> Action:
    exam = f'{module.id}.EXAM'
    minutes = module.examen.duree_min if module.examen is not None else 0
    return Action('examen', f'Examen du module {module.id} ({minutes} min)',
                  f'Le module est prêt : chaque chapitre compris et au moins {rules.READY_EXERCISE_SHARE:.0%} des '
                  'exercices réussis sans aide. '.replace('%', ' %')
                  + f'Seuils : {rules.MODULE_PASS_PCT:.0f} % au total et {rules.PREREQ_PASS_PCT:.0f} % sur les '
                    'prérequis critiques ; sans cours, sans corrigé, sans IA.',
                  _route('evaluation', m=module.id, e=exam), minutes, _piste(curriculum, module.id), exam)


def _dossier_action(curriculum: Curriculum, state: AcademyState, module: Module) -> Action:
    target = f'{module.id}.DOSSIER'
    project = state.projects.get(target)
    statut = project.statut if project is not None else 'ouvert'
    detail = 'Rédige le dossier selon les consignes, puis indique tes liens et « rendu ».'
    if statut == 'a_reprendre' and project is not None and project.reasons:
        detail = 'Dossier à reprendre : ' + ' ; '.join(project.reasons) + '.'
    return Action('dossier', f'Dossier du module {module.id}', detail, _route('projets', m=module.id, p=target),
                  rules.PLANNER_ACTION_MIN['projet'], _piste(curriculum, module.id), target)


def _module_step(curriculum: Curriculum, state: AcademyState, module: Module) -> Action | None:
    for chapter in module.chapitres:
        step = chapter_step(curriculum, state, chapter.id)
        if step is not None:
            return step
    if not _gate_ok(state, module.id):
        return None
    module_state = state.modules.get(module.id)
    track = _piste(curriculum, module.id)
    if module.evaluation == 'examen':
        exam = f'{module.id}.EXAM'
        if module_state is not None and module_state.pret and _gate_ok(state, exam):
            return _exam_action(curriculum, state, module)
        item, unaided, total = _pick_exercise(state, _module_items(module))
        if item is None:
            return None
        if module_state is None or not module_state.pret:
            return _exercise_action(module, None, item,
                                    f'Exercices du module {module.id} : {unaided}/{total} réussis sans aide',
                                    f'Objectif avant l\'examen : {_needed(total)} questions réussies sans aide et chaque '
                                    f'chapitre compris. {_EXERCISE_HOWTO}', track)
        return _exercise_action(module, None, item, f'Consolidation du module {module.id}',
                                f'Examen fermé pour le moment : {_gate_reasons(state, exam)}. {_EXERCISE_HOWTO}',
                                track, kind='revision')
    target = f'{module.id}.DOSSIER'
    project = state.projects.get(target)
    if _gate_ok(state, target) and project is not None and project.statut in ('ouvert', 'en_cours', 'a_reprendre'):
        return _dossier_action(curriculum, state, module)
    return None


def _track_step(curriculum: Curriculum, state: AcademyState, track: str,
                departments: Sequence[str] | None = None) -> Action | _Stop | None:
    """Next step of a track, or why it stops (fiche, locked, waiting); None when every module of the
    track is validated (or the track has no module)."""
    for module in _track_modules(curriculum, track, departments):
        if _validated(state, module.id):
            continue
        if module.statut != 'redige':
            return _Stop(module.id, f"Le module suivant ({module.id}) n'est pas encore rédigé", True)
        if not curriculum.assessable(module.id):
            return _Stop(module.id, f'Le module suivant ({module.id}) est en cours de correction', True)
        step = _module_step(curriculum, state, module)
        if step is not None:
            return step
        if not _gate_ok(state, module.id):
            return _Stop(module.id, f'{module.id} fermé : {_gate_reasons(state, module.id)}', False)
        return _Stop(module.id, f'{module.id} : {_waiting_text(curriculum, state, module)}', False)
    return None


def _waiting_text(curriculum: Curriculum, state: AcademyState, module: Module) -> str:
    """Why an open module offers nothing now (cooldown, exhausted exercises, correction pending)."""
    reasons: list[str] = []
    for chapter in module.chapitres:
        chapter_state = state.chapters.get(chapter.id)
        if chapter_state is not None and not chapter_state.compris and chapter.quiz is not None:
            text = _gate_reasons(state, f'{chapter.id}.QUIZ')
            if text:
                reasons.append(f'quiz {chapter.id} : {text}')
    key = f'{module.id}.EXAM' if module.evaluation == 'examen' else f'{module.id}.DOSSIER'
    if not reasons and not _gate_ok(state, key):
        reasons.append(_gate_reasons(state, key))
    return ' ; '.join(reasons) if reasons else 'rien de disponible pour le moment'


# =================================================================================================
# Revision, project, reading (fallbacks of §9.6)
# =================================================================================================

def _rappel_action(state: AcademyState, prefix: str = '') -> Action | None:
    if not _gate_ok(state, 'RAPPEL'):
        return None
    detail = (f'{prefix} : ' if prefix else '') + ('Questions de quiz déjà corrigées de chapitres compris depuis au '
                                                   f'moins {rules.RAPPEL_MIN_AGE_DAYS} jours ; informatif.')
    return Action('rappel', f'Rappel ({rules.RAPPEL_DURATION_MIN} min)', detail, _route('evaluation', e='RAPPEL'),
                  rules.RAPPEL_DURATION_MIN, None, 'RAPPEL')


def _fresh_exercise(curriculum: Curriculum, state: AcademyState, tracks: Sequence[str]) -> Action | None:
    """Revision: an exercise never attempted in a chapter already studied (every section read), in
    modules of the given tracks first, then any module. New material is never offered as revision."""
    ordered: list[Module] = []
    for track in tracks:
        ordered.extend(_track_modules(curriculum, track))
    ordered.extend(m for m in curriculum.modules.values() if m not in ordered)
    for module in ordered:
        if module.statut != 'redige' or not _gate_ok(state, module.id):
            continue
        studied = [item for chapter in module.chapitres
                   if (chapter_state := state.chapters.get(chapter.id)) is not None
                   and (chapter_state.etudie or chapter_state.compris or chapter_state.valide)
                   for item in chapter.exercices]
        item, _unaided, _total = _pick_exercise(state, studied, fresh_only=True)
        if item is not None:
            return _exercise_action(module, None, item, f'Révision : exercice jamais tenté ({item.id})',
                                    _EXERCISE_HOWTO, _piste(curriculum, module.id), kind='revision')
    return None


def _reeval_action(curriculum: Curriculum, state: AcademyState) -> Action | None:
    for module in curriculum.modules.values():
        key = f'{module.id}.REEVAL'
        if _gate_ok(state, key):
            return Action('reevaluation', f'Réévaluation du module {module.id} ({rules.REEVAL_DURATION_MIN} min)',
                          'Réévaluation due : six questions, ' f'{rules.REEVAL_PASS_PCT:.0f} % requis pour confirmer la '
                          'validation.', _route('evaluation', m=module.id, e=key), rules.REEVAL_DURATION_MIN,
                          _piste(curriculum, module.id), key)
    return None


def _project_step(curriculum: Curriculum, state: AcademyState) -> Action | _Stop | None:
    """The project of the month: the first project (by month) not validated nor waiting for its
    correction; its fiche or its closed gate stops the search."""
    order = {project_id: index for index, project_id in enumerate(curriculum.projects)}
    for project in sorted(curriculum.projects.values(), key=lambda p: (p.mois_debut, p.mois_fin, order[p.id])):
        project_state = state.projects.get(project.id)
        if project_state is not None and project_state.statut in ('valide', 'rendu'):
            continue
        if project.statut != 'redige':
            return _Stop(project.id, f"Le projet suivant ({project.id}) n'est pas encore rédigé", True)
        if not _gate_ok(state, project.id):
            return _Stop(project.id, f'{project.id} fermé : {_gate_reasons(state, project.id)}', False)
        detail = project.description.strip().split('\n\n', 1)[0].strip() or project.titre   # first paragraph
        if project_state is not None and project_state.statut == 'a_reprendre' and project_state.reasons:
            detail = 'Projet à reprendre : ' + ' ; '.join(project_state.reasons) + '.'
        what = 'Examen pratique' if project.type == 'examen_pratique' else 'Projet'
        return Action('projet', f'{what} {project.id} : {project.titre}', detail, _route('projets', p=project.id),
                      rules.PLANNER_ACTION_MIN['projet'], rules.PROJECT_TRACK, project.id)
    return None


def _current_chapter(curriculum: Curriculum, state: AcademyState) -> Chapter | None:
    """The chapter in progress: first chapter not compris of the first open module, finance track
    first (reading in financial English), then maths, python, quant; else the latest compris one."""
    latest: Chapter | None = None
    for track in ('finance', 'maths', 'python', 'quant'):
        for module in _track_modules(curriculum, track):
            if module.statut != 'redige' or not _gate_ok(state, module.id):
                continue
            for chapter in module.chapitres:
                chapter_state = state.chapters.get(chapter.id)
                if chapter_state is None:
                    continue
                if not chapter_state.compris:
                    return chapter
                latest = chapter
    return latest


def _english_reference(curriculum: Curriculum, chapter: Chapter) -> tuple[Reference, str] | None:
    """First verified reference cited by the chapter, not marked as French in its `couvre` line."""
    found: list[tuple[Reference, str]] = []
    if chapter.lesson is not None:
        for citation in chapter.lesson.citations:
            reference = curriculum.references.get(citation.ref_id or '')
            if reference is not None and reference.verifie_le:
                found.append((reference, citation.couvre))
    for reference, couvre in found:
        if 'français' not in couvre.lower() and 'francais' not in couvre.lower():
            return reference, couvre
    return found[0] if found else None


def reading_action(curriculum: Curriculum, state: AcademyState) -> Action:
    """Reading in English (lecture track): the step of the lecture module when it is written and open;
    while it is a fiche, "Lecture en anglais : la source vérifiée citée par le chapitre en cours"."""
    note = ''
    step = _track_step(curriculum, state, 'lecture')
    if isinstance(step, Action):
        return step
    if isinstance(step, _Stop):
        note = step.text + '. '
    chapter = _current_chapter(curriculum, state)
    titre = 'Lecture en anglais : la source vérifiée citée par le chapitre en cours'
    close = f'Déclare tes minutes de lecture avec {_READ_CLOSE}.'
    if chapter is None:
        return Action('lecture', titre, note + 'Aucun chapitre en cours : lis une référence vérifiée de la '
                      f'bibliothèque (Cursus, fiche du module). {close}', _route('cursus'),
                      rules.PLANNER_ACTION_MIN['lecture'], 'lecture')
    found = _english_reference(curriculum, chapter)
    if found is None:
        detail = (f'{note}Le chapitre {chapter.id} ne cite aucune source vérifiée : choisis une référence vérifiée '
                  f'de la fiche du module {chapter.module_id}. {close}')
        return Action('lecture', titre, detail, _route('module', m=chapter.module_id), rules.PLANNER_ACTION_MIN['lecture'],
                      'lecture', chapter.id)
    reference, couvre = found
    where = f' ({reference.url})' if reference.url else ''
    verified = str(reference.verifie_le)[:10]
    try:
        verified = dashboard.format_day(date.fromisoformat(verified))
    except ValueError:
        pass
    subject = couvre.strip().rstrip('.').strip()
    detail = (f'{note}Chapitre {chapter.id} : {reference.titre} — {reference.institution}{where}, vérifiée le '
              f'{verified}.' + (f' Sujet : {subject}.' if subject else '') + f' {close}')
    return Action('lecture', titre, detail, _route('chapitre', m=chapter.module_id, c=chapter.id),
                  rules.PLANNER_ACTION_MIN['lecture'], 'lecture', reference.id)


def _fallback(curriculum: Curriculum, state: AcademyState, track: str, stop: _Stop, *,
              skip_rappel: bool = False) -> Action:
    """Revision (RAPPEL, exercises never attempted, due re-evaluations), the project of the month, or
    reading; the text starts with why the track stops (§9.6)."""
    prefix = stop.text
    if not skip_rappel:
        found = _rappel_action(state, prefix)
        if found is not None:
            return replace(found, piste=track)
    for candidate in (_fresh_exercise(curriculum, state, (track,)), _reeval_action(curriculum, state)):
        if candidate is not None:
            return replace(candidate, detail=f'{prefix} : révision. {candidate.detail}')
    project = _project_step(curriculum, state)
    if isinstance(project, Action) and track != rules.PROJECT_TRACK:
        return replace(project, detail=f'{prefix} : projet du mois. {project.detail}')
    reading = reading_action(curriculum, state)
    return replace(reading, detail=f'{prefix}. {reading.detail}')


# =================================================================================================
# Urgent steps (1) to (5)
# =================================================================================================

def _open_attempt_action(state: AcademyState) -> Action | None:
    attempt = state.open_attempt
    if attempt is None:
        return None
    remaining = max(0, math.ceil(attempt.remaining_s / 60.0))
    if attempt.expired:
        titre = f'Remettre la copie de {attempt.assessment_id}'
        detail = ('Le délai est dépassé : remets la copie ; seules les réponses enregistrées à temps sont notées. '
                  "Le reste de l'académie est fermé jusqu'à la remise.")
    else:
        titre = f"Reprendre l'épreuve en cours : {attempt.assessment_id}"
        detail = (f"Temps restant : {remaining} min. Le reste de l'académie est fermé jusqu'à la remise de la copie.")
    return Action('reprendre_epreuve', titre, detail, _route('evaluation', m=attempt.module_id, e=attempt.assessment_id),
                  remaining, None, attempt.attempt_id)


def _correction_actions(curriculum: Curriculum, state: AcademyState, moment: datetime) -> list[Action]:
    found: list[Action] = []
    for record in state.attempts:
        if record.decision != 'en_attente':
            continue
        found.append(Action(
            'correction', f'Obtenir la correction de {record.assessment_id} (copie du {_fmt_day(record.submitted_at)})',
            'Exporte le brief en mode « correction », colle-le dans ton assistant IA, puis colle ici son rapport '
            'JSON. Ton auto-évaluation ne compte pas : la décision attend une correction IA ou humaine.',
            _route('professeur', m=record.module_id, mode='correction', cible=record.attempt_id),
            rules.PLANNER_ACTION_MIN['correction'], _piste(curriculum, record.module_id), record.attempt_id))
    for target, project in state.projects.items():
        if project.statut != 'rendu':
            continue
        module_id = project.module_id
        if project.rubric_pct is None:
            found.append(Action(
                'correction', f'Obtenir la correction du rendu {target}',
                'Exporte le brief en mode « correction » (grille binaire, un verdict par critère), puis colle le '
                'rapport JSON.', _route('professeur', m=module_id, p=target, mode='correction', cible=target),
                rules.PLANNER_ACTION_MIN['correction'], _project_track(curriculum, target), target))
        elif project.defense_pct is None or project.defense_questions < project.defense_required:
            mode = _defense_mode(curriculum, target)
            what = 'Entretien' if mode == 'entretien' else 'Soutenance'
            found.append(Action(
                'soutenance', f'{what} du rendu {target}',
                f'Exporte le brief en mode « {mode} » : questions orales une par une, puis une note par question.',
                _route('professeur', m=module_id, p=target, mode=mode, cible=target),
                rules.PLANNER_ACTION_MIN['soutenance'], _project_track(curriculum, target), target))
    tagging = _tagging_action(curriculum, state, moment)
    if tagging is not None:
        found.append(tagging)
    return found


def _project_track(curriculum: Curriculum, target: str) -> str | None:
    if target.endswith('.DOSSIER'):
        return _piste(curriculum, target[:-len('.DOSSIER')])
    return rules.PROJECT_TRACK


def _defense_mode(curriculum: Curriculum, target: str) -> str:
    if target.endswith('.DOSSIER'):
        module = curriculum.modules.get(target[:-len('.DOSSIER')])
        if module is not None and module.dossier is not None and module.dossier.format_oral == 'entretien':
            return 'entretien'
    return 'soutenance'


def _tagging_action(curriculum: Curriculum, state: AcademyState, moment: datetime) -> Action | None:
    summative = [r for r in state.attempts if r.kind in SUMMATIVE_KINDS and r.decision != 'annule'
                 and r.submitted_at is not None]
    if not summative:
        return None
    record = summative[-1]
    if record.submitted_at is None or moment - record.submitted_at > timedelta(hours=rules.ERROR_TAGGING_WINDOW_H):
        return None
    untagged = [p for p in record.parts if p.auto and p.item_known and p.status == 'incorrect' and not p.error_tag]
    if not untagged:
        return None
    return Action('classer_erreurs', f'Classer tes erreurs de {record.assessment_id}',
                  f'{len(untagged)} réponse(s) fausse(s) sans étiquette : indique la famille de chaque erreur (calcul, '
                  'signe, méthode, notion…) ; les erreurs récurrentes guident tes révisions.',
                  _route('evaluation', m=record.module_id, e=record.assessment_id),
                  rules.PLANNER_ACTION_MIN['classer_erreurs'], _piste(curriculum, record.module_id), record.attempt_id)


def _debt_action(curriculum: Curriculum, state: AcademyState, debt: Debt) -> Action | None:
    text = describe_debt(debt)
    if debt.blocking:
        text += " ; dette bloquante : les examens et les dossiers restent fermés jusqu'à ce qu'elle soit réglée"
    if debt.kind == 'reevaluation':
        if not _gate_ok(state, debt.target_id):
            return None
        return Action('reevaluation', f'Réévaluation du module {debt.module_id} ({rules.REEVAL_DURATION_MIN} min)',
                      text[0].upper() + text[1:] + '.', _route('evaluation', m=debt.module_id, e=debt.target_id),
                      rules.REEVAL_DURATION_MIN, _piste(curriculum, debt.module_id), debt.target_id)
    if debt.kind == 'cumulatif':
        if not _gate_ok(state, debt.target_id):
            return None
        return Action('cumulatif', f'Examen cumulatif {debt.target_id} ({rules.CUMULATIVE_DURATION_MIN} min)',
                      text[0].upper() + text[1:] + '.', _route('evaluation', e=debt.target_id),
                      rules.CUMULATIVE_DURATION_MIN, None, debt.target_id)
    entry = next((e for e in curriculum.calendar if e.id == debt.target_id), None)
    for project_id in (entry.projets if entry is not None else ()):
        project_state = state.projects.get(project_id)
        if project_state is not None and project_state.statut in ('valide', 'rendu'):
            continue
        if not _gate_ok(state, project_id):
            continue
        return Action('examen_special', f'Examen spécial {debt.target_id} : {project_id}',
                      text[0].upper() + text[1:] + '.', _route('projets', p=project_id),
                      rules.PLANNER_ACTION_MIN['projet'], rules.PROJECT_TRACK, project_id)
    return None


def _remediation_action(curriculum: Curriculum, state: AcademyState) -> Action | None:
    for module in curriculum.modules.values():
        module_state = state.modules.get(module.id)
        if module_state is None or module_state.remediation_complete or not module_state.remediation:
            continue
        if module_state.statut in ('valide', 'a_consolider'):
            continue
        fresh = remediation_items(curriculum, state, module.id)
        for skill_id, item_ids in fresh.items():
            done, required = module_state.remediation.get(skill_id, (0, 0))
            for item_id in item_ids:
                exercise = state.exercises.get(item_id)
                if exercise is None or not exercise.can_answer:
                    continue
                try:
                    item = curriculum.item(item_id)
                except KeyError:
                    continue
                return _exercise_action(
                    module, item.chapter_id, item,
                    f'Remédiation {module.id} : {skill_id} ({done}/{required})',
                    f"Après l'examen refusé : {required} exercices nouveaux de cette compétence réussis sans aide "
                    f"avant une nouvelle tentative. {_EXERCISE_HOWTO}", _piste(curriculum, module.id), kind='remediation')
    return None


def _store_text(state: AcademyState) -> str | None:
    if not state.complete:
        return MSG_INCOMPLETE
    if not state.durable:
        return MSG_NOT_DURABLE
    return None


def _exam_or_dossier(curriculum: Curriculum, state: AcademyState, today_track: str | None) -> Action | None:
    for module in curriculum.modules.values():
        if module.statut != 'redige' or _validated(state, module.id):
            continue
        module_state = state.modules.get(module.id)
        if module.evaluation == 'examen':
            if module_state is None or not module_state.pret:
                continue
            if _gate_ok(state, f'{module.id}.EXAM'):
                return _exam_action(curriculum, state, module)
            store = _store_text(state)
            if store is not None:
                return Action('sauvegarde', f"Rendre le stockage sûr avant l'examen de {module.id}",
                              f"{module.id} est prêt pour l'examen, mais : {store}.", _route('sauvegarde'),
                              rules.PLANNER_ACTION_MIN['inscription'], None, f'{module.id}.EXAM')
        else:
            target = f'{module.id}.DOSSIER'
            project = state.projects.get(target)
            track = _piste(curriculum, module.id)
            if today_track is not None and track != today_track and not (today_track == 'mixte' and track == 'lecture'):
                continue
            if project is not None and project.statut in ('ouvert', 'en_cours', 'a_reprendre') and _gate_ok(state, target):
                return _dossier_action(curriculum, state, module)
    return None


def _blocking(curriculum: Curriculum, state: AcademyState) -> Action | None:
    """(1) and the two blockers: open attempt, read-only store, missing enrolment."""
    found = _open_attempt_action(state)
    if found is not None:
        return found
    if not state.writable:
        return Action('lecture_seule', "Configurer le code d'accès",
                      f'{MSG_READ_ONLY[0].upper()}{MSG_READ_ONLY[1:]} : rien ne peut être enregistré (voir Sauvegarde).',
                      _route('sauvegarde'), rules.PLANNER_ACTION_MIN['inscription'])
    if state.enrolled_on is None:
        return Action('inscription', "T'inscrire : date de début et rythme (12 h ou 10 h)",
                      'La date de début fixe le calendrier (mois prévu, examens cumulatifs) ; le rythme peut changer '
                      'chaque semaine.', _route('aujourdhui'), rules.PLANNER_ACTION_MIN['inscription'])
    return None


def _urgent(curriculum: Curriculum, state: AcademyState, moment: datetime, today_track: str | None) -> Action | None:
    """Steps (2) to (5)."""
    corrections = _correction_actions(curriculum, state, moment)
    if corrections:
        return corrections[0]
    debts = sorted(state.debts, key=lambda d: (not d.blocking, d.due, d.target_id))
    for debt in debts:
        found = _debt_action(curriculum, state, debt)
        if found is not None:
            return found
    for candidate in (_remediation_action(curriculum, state), _exam_or_dossier(curriculum, state, today_track)):
        if candidate is not None:
            return candidate
    return None


# =================================================================================================
# Day steps (6) and deficit (7)
# =================================================================================================

def _maths_exercise(curriculum: Curriculum, state: AcademyState, detail_prefix: str = '') -> Action | None:
    """Maths exercises for consolidation (Thursday until PROB opens, Saturday): the module in progress
    first (chapters studied first), then any open maths module not validated."""
    for module in _track_modules(curriculum, 'maths'):
        if module.statut != 'redige' or not _gate_ok(state, module.id):
            continue
        studied = [c for c in module.chapitres if state.chapters.get(c.id) is not None and state.chapters[c.id].etudie]
        for chapters in (studied, list(module.chapitres)):
            items = [item for chapter in chapters for item in chapter.exercices]
            item, unaided, total = _pick_exercise(state, items)
            if item is not None:
                titre = f'Exercices de mathématiques ({module.id}) : {unaided}/{total} réussis sans aide'
                detail = (detail_prefix + ' ' if detail_prefix else '') + _EXERCISE_HOWTO
                return _exercise_action(module, item.chapter_id, item, titre, detail, 'maths')
    return None


def _day_step(curriculum: Curriculum, state: AcademyState, weekday: int) -> Action | _Stop | None:
    """Step (6) for a weekday (0 = Monday)."""
    track = DAY_TRACKS[weekday]
    if track is None:
        return None
    if weekday == 3:   # Thursday: probability and statistics
        found = _track_step(curriculum, state, 'maths', PROBABILITY_DEPARTMENTS)
        if isinstance(found, Action):
            return found
        prefix = (found.text + ' : exercices de mathématiques et consolidation.') if isinstance(found, _Stop) else ''
        exercise = _maths_exercise(curriculum, state, prefix)
        if exercise is not None:
            return exercise
        return _track_step(curriculum, state, 'maths')
    if track == 'quant':   # Friday: the project of the month, then the quant track
        project = _project_step(curriculum, state)
        if isinstance(project, Action):
            return project
        found = _track_step(curriculum, state, 'quant')
        if isinstance(found, Action):
            return found
        return project if project is not None else found
    if track == 'mixte':   # Saturday: recall, maths exercises, reading
        return _rappel_action(state) or _maths_exercise(curriculum, state) or reading_action(curriculum, state)
    return _track_step(curriculum, state, track)


def day_minutes(state: AcademyState, day: date) -> int:
    """Planned minutes of a (local) day: SESSION_MINUTES, minus WEEK_MODE_10_CUT_H on Friday and
    Saturday in the 10-hour mode, 0 on Sunday."""
    return sum(minutes for _name, minutes in day_segments(day.weekday(), week_mode(state, day)))


def day_segments(weekday: int, mode: int) -> tuple[tuple[str, int], ...]:
    """Segments (name, minutes) of a weekday's session in the given weekly mode."""
    template = DAY_TEMPLATES[weekday]
    if template is None:
        return ()
    segments = list(rules.SESSION_SEGMENTS_MIN[template])
    if mode != rules.V1_WEEK_MODES[0] and weekday in MODE_10_CUTS:
        cut_name = MODE_10_CUTS[weekday]
        segments = [(name, max(0, minutes - rules.WEEK_MODE_10_CUT_H * 60) if name == cut_name else minutes)
                    for name, minutes in segments]
    return tuple((name, minutes) for name, minutes in segments if minutes > 0)


def _logged_today(curriculum: Curriculum, state: AcademyState, day: date, track: str | None) -> int:
    seconds = 0
    for entry_day, activity, module_id, secs, _source in state.time_log:
        if entry_day != day:
            continue
        entry_track = dashboard.track_of_time_entry(curriculum, activity, module_id)
        if track == 'mixte' or entry_track == track:
            seconds += secs
    return seconds // 60


def _track_action(curriculum: Curriculum, state: AcademyState, track: str) -> Action | None:
    if track == 'lecture':
        return reading_action(curriculum, state)
    if track == rules.PROJECT_TRACK:
        project = _project_step(curriculum, state)
        if isinstance(project, Action):
            return project
    found = _track_step(curriculum, state, track)
    return found if isinstance(found, Action) else None


def _hours(value: float) -> str:
    return f'{value:.1f} h'.replace('.', ',')


def _deficit_action(curriculum: Curriculum, state: AcademyState, day: date) -> Action | None:
    times = dashboard.time_by_track(curriculum, state, day)
    order = sorted(rules.TRACKS, key=lambda t: (-(times[t][1] - times[t][0]), rules.TRACKS.index(t)))
    for track in order:
        done, target = times[track]
        if target - done <= _EPS:
            continue
        found = _track_action(curriculum, state, track)
        if found is not None:
            note = (f'Piste en retard cette semaine : {track}, {_hours(done)} sur {_hours(target)} '
                    f'({dashboard.TIME_LABEL}). ')
            return replace(found, detail=note + found.detail)
    return None


# =================================================================================================
# Public API (§9.6)
# =================================================================================================

def next_action(curriculum: Curriculum, state: AcademyState, now: datetime) -> Action:
    """The single thing to do now (priority list of the header)."""
    moment = _aware(now)
    day = localtime.local_day(moment)
    weekday = day.weekday()
    found = _blocking(curriculum, state)
    if found is not None:
        return found
    found = _urgent(curriculum, state, moment, DAY_TRACKS[weekday])
    if found is not None:
        return found
    if DAY_TRACKS[weekday] is None:
        return Action('repos', 'Repos', 'Dimanche : repos, ou lecture facultative en anglais. Une séance manquée ne '
                      'fait rien échouer : la file reprend lundi.', _route('aujourdhui'), 0)
    planned = day_minutes(state, day)
    stop: _Stop | None = None
    if _logged_today(curriculum, state, day, DAY_TRACKS[weekday]) < planned:
        step = _day_step(curriculum, state, weekday)
        if isinstance(step, Action):
            return step
        if isinstance(step, _Stop):
            stop = step
    deficit = _deficit_action(curriculum, state, day)
    if stop is not None and stop.fiche:
        track = DAY_TRACKS[weekday] or 'maths'
        return _fallback(curriculum, state, track if track != 'mixte' else 'maths', stop)
    if deficit is not None:
        return deficit
    if stop is not None:
        track = DAY_TRACKS[weekday] or 'maths'
        return _fallback(curriculum, state, track if track != 'mixte' else 'maths', stop)
    if _logged_today(curriculum, state, day, DAY_TRACKS[weekday]) >= planned:
        return Action('repos', 'Séance du jour faite', 'Le temps prévu pour aujourd\'hui est enregistré '
                      f'({dashboard.TIME_LABEL}) et aucune piste n\'est en retard cette semaine.', _route('aujourdhui'), 0)
    return Action('attente', 'Rien à faire pour le moment', 'Aucune étape ouverte : vois les raisons dans Cursus.',
                  _route('cursus'), 0)


def _scale(segments: Sequence[tuple[str, int]], minutes: int) -> list[tuple[str, int]]:
    total = sum(m for _n, m in segments)
    if total <= 0 or minutes <= 0:
        return []
    step = rules.PLANNER_ROUND_MIN
    scaled = [(name, max(step, int(round(m * minutes / total / step)) * step)) for name, m in segments]
    drift = minutes - sum(m for _n, m in scaled)
    if scaled and drift:
        index = max(range(len(scaled)), key=lambda i: scaled[i][1])
        scaled[index] = (scaled[index][0], max(0, scaled[index][1] + drift))
    return [(name, m) for name, m in scaled if m > 0]


def _current_course_chapter(curriculum: Curriculum, state: AcademyState, track: str,
                            departments: Sequence[str] | None) -> tuple[Module, Chapter] | None:
    for module in _track_modules(curriculum, track, departments):
        if _validated(state, module.id) or module.statut != 'redige' or not _gate_ok(state, module.id):
            if not _validated(state, module.id):
                return None
            continue
        for chapter in module.chapitres:
            chapter_state = state.chapters.get(chapter.id)
            if chapter_state is not None and not chapter_state.compris:
                return module, chapter
        return None
    return None


def _segment_action(curriculum: Curriculum, state: AcademyState, weekday: int, name: str,
                    stop: _Stop | None) -> Action | None:
    track = DAY_TRACKS[weekday] or 'maths'
    course_track = 'maths' if track == 'mixte' else track
    departments: Sequence[str] | None = None
    if weekday == 3:   # Thursday: probability and statistics, else maths exercises and consolidation
        probability = _track_step(curriculum, state, 'maths', PROBABILITY_DEPARTMENTS)
        if isinstance(probability, Action):
            departments = PROBABILITY_DEPARTMENTS
        elif name in ('objectifs', 'lecon', 'exercices'):
            prefix = (probability.text + ' : exercices de mathématiques et consolidation.'
                      if isinstance(probability, _Stop) else '')
            exercise = _maths_exercise(curriculum, state, prefix)
            if exercise is not None:
                return exercise
    if name == 'rappel':
        return _rappel_action(state)
    if name == 'lecture':
        return reading_action(curriculum, state)
    if name == 'projet':
        project = _project_step(curriculum, state)
        if isinstance(project, Action):
            return project
        quant = _track_step(curriculum, state, 'quant')
        if isinstance(quant, Action):
            return quant
        found = project if isinstance(project, _Stop) else quant
        if not isinstance(found, _Stop):
            found = stop or _Stop('quant', 'Aucun projet ni module quant à travailler pour le moment', True)
        return _fallback(curriculum, state, 'quant', found, skip_rappel=True)
    if stop is not None and name in ('objectifs', 'lecon', 'exercices'):
        if weekday == 3 or track == 'mixte':
            exercise = _maths_exercise(curriculum, state, stop.text + ' : exercices de mathématiques et consolidation.')
            if exercise is not None:
                return exercise
        return _fallback(curriculum, state, course_track, stop, skip_rappel=True)
    current = _current_course_chapter(curriculum, state, course_track, departments)
    if name == 'objectifs':
        if current is None:
            return None
        module, chapter = current
        objectives = ' ; '.join(chapter.objectifs[:4])
        return Action('objectifs', f'Objectifs du chapitre {chapter.id} : {chapter.titre}',
                      f'Relis les objectifs avant de commencer : {objectives}.' if objectives else
                      'Relis les objectifs du chapitre avant de commencer.',
                      _route('chapitre', m=module.id, c=chapter.id), rules.PLANNER_ROUND_MIN, course_track, chapter.id)
    if name == 'lecon':
        if current is None:
            return None
        module, _chapter = current
        for chapter in module.chapitres:
            step = chapter_step(curriculum, state, chapter.id)
            if step is not None and step.kind in ('lecon', 'points_de_controle'):
                return step
        return None
    if name == 'exercices':
        if track == 'mixte':
            return _maths_exercise(curriculum, state) or _fresh_exercise(curriculum, state, ('maths',))
        if current is None:
            found = _track_step(curriculum, state, course_track, departments)
            return found if isinstance(found, Action) and found.kind in ('exercices', 'revision', 'remediation') else None
        module, chapter = current
        item, unaided, total = _pick_exercise(state, chapter.exercices)
        if item is not None:
            return _exercise_action(module, chapter.id, item,
                                    f'Exercices du chapitre {chapter.id} : {unaided}/{total} réussis sans aide',
                                    f'Objectif avant le quiz : {_needed(total)} questions réussies sans aide. '
                                    f'{_EXERCISE_HOWTO}', course_track)
        item, unaided, total = _pick_exercise(state, _module_items(module))
        if item is not None:
            return _exercise_action(module, None, item,
                                    f'Exercices du module {module.id} : {unaided}/{total} réussis sans aide',
                                    _EXERCISE_HOWTO, course_track)
        return None
    if name == 'cloture':
        if current is not None:
            step = chapter_step(curriculum, state, current[1].id)
            if step is not None and step.kind == 'quiz':
                return step
        return Action('cloture', 'Revue des erreurs et clôture',
                      'Relis tes erreurs du jour et classe-les, puis déclare le temps passé hors écran avec '
                      f'{_READ_CLOSE}.', _route('aujourdhui'), rules.PLANNER_ACTION_MIN['cloture'], course_track)
    return None


def _action_key(action: Action) -> tuple[str, str]:
    return action.kind, str(action.cible or action.titre)


def _session(curriculum: Curriculum, state: AcademyState, weekday: int,
             segments: Sequence[tuple[str, int]]) -> list[Action]:
    """Resolve the segments of a day against the state; unresolved minutes carry to the next segment
    (or to the last action); the same action in two segments is merged."""
    track = DAY_TRACKS[weekday]
    stop: _Stop | None = None
    if track is not None and track != 'mixte':
        step = _day_step(curriculum, state, weekday)
        if isinstance(step, _Stop):
            stop = step
        elif step is None:
            stop = _Stop(track, f'Aucun module de la piste {track} à travailler pour le moment', True)
    actions: list[Action] = []
    carry = 0
    for name, minutes in segments:
        minutes += carry
        carry = 0
        if minutes <= 0:
            continue
        found = _segment_action(curriculum, state, weekday, name, stop)
        if found is None:
            carry = minutes
            continue
        found = replace(found, duree_min=minutes, segment=name)
        if actions and _action_key(actions[-1]) == _action_key(found):
            actions[-1] = replace(actions[-1], duree_min=actions[-1].duree_min + minutes)
        else:
            actions.append(found)
    if carry:
        if actions:
            actions[-1] = replace(actions[-1], duree_min=actions[-1].duree_min + carry)
        else:
            actions.append(Action('attente', 'Rien à faire sur cette piste pour le moment',
                                  stop.text if stop is not None else 'Aucune étape ouverte : vois les raisons dans Cursus.',
                                  _route('cursus'), carry, track if track != 'mixte' else None, segment='libre'))
    return actions


def session_plan(curriculum: Curriculum, state: AcademyState, now: datetime, *,
                 minutes: int = rules.SESSION_MINUTES) -> list[Action]:
    """Ordered actions for one session of the given length on today's track: the urgent step first
    (steps 1 to 5), then the day's segments (rules.SESSION_SEGMENTS_MIN, 10-hour cut applied) scaled
    to the remaining minutes."""
    moment = _aware(now)
    day = localtime.local_day(moment)
    weekday = day.weekday()
    blocking = _blocking(curriculum, state)
    if blocking is not None:
        return [blocking]
    head: list[Action] = []
    urgent = _urgent(curriculum, state, moment, DAY_TRACKS[weekday])
    if urgent is not None:
        head.append(urgent)
    remaining = max(0, minutes - sum(a.duree_min for a in head))
    segments = day_segments(weekday, week_mode(state, day))
    if not segments:
        return head or [Action('repos', 'Repos', 'Dimanche : repos, ou lecture facultative en anglais.',
                               _route('aujourdhui'), 0)]
    body = _session(curriculum, state, weekday, _scale(segments, remaining))
    keys = {_action_key(a) for a in head}
    return head + [a for a in body if _action_key(a) not in keys]


def plan_week(curriculum: Curriculum, state: AcademyState, week_start: date, *, mode: int = 12) -> list[SessionPlan]:
    """Monday to Saturday from PROJET §6; mode 10 shortens Friday and Saturday by one hour each
    (project and reading time; never the exercises)."""
    if mode not in rules.V1_WEEK_MODES:
        raise ValueError(f'mode hebdomadaire inconnu : {mode!r} (12 ou 10)')
    plans: list[SessionPlan] = []
    for weekday in range(6):
        segments = day_segments(weekday, mode)
        actions = _session(curriculum, state, weekday, segments)
        plans.append(SessionPlan(DAYS[weekday], DAY_TRACKS[weekday] or '', sum(m for _n, m in segments), tuple(actions)))
    return plans


__all__ = [
    'ACTION_KINDS', 'Action', 'DAYS', 'DAY_TRACKS', 'SessionPlan', 'chapter_step', 'day_minutes', 'day_segments',
    'next_action', 'plan_week', 'reading_action', 'session_plan',
]
