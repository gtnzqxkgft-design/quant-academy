from __future__ import annotations

# Tests of engine/planner.py (SPEC §9.6, PROJET §6) on the synthetic catalogue of mastery_kit.py and
# on the fixture content tree: priority order of next_action, chapter steps, fiche fallbacks, the
# reading fallback, the 12-hour and 10-hour weeks (the 10-hour mode never cuts mathematics
# exercises), session plans.

import re
from dataclasses import replace
from datetime import timedelta
from pathlib import Path

import pytest
from mastery_kit import T0, Log, build_curriculum, day, enrolled, hours

from academy.engine import mastery, planner, rules
from academy.engine.model import Citation, Reference

FIXTURE_CONTENT = Path(__file__).resolve().parent / 'fixtures' / 'content'
EXERCISE_KINDS = ('exercices', 'revision', 'remediation')
PRAISE = re.compile(r'(?<!\w)(bravo|félicitations?|excellent\w*|parfait\w*|génial\w*|super|impressionnant\w*|'
                    r'brillant\w*)(?!\w)', re.IGNORECASE)
MONDAY = T0                     # 2026-01-05 08:00 UTC
TUESDAY, THURSDAY, FRIDAY, SATURDAY, SUNDAY = (T0 + day(k) for k in (1, 3, 4, 5, 6))


def reduce(log: Log, at, **flags):
    return mastery.reduce(log.events, log.c, at, **flags)


def diagnosed(log: Log | None = None) -> Log:
    """Enrolled, initial diagnostic DIAG-MATH done (the kit has no other initial diagnostic)."""
    log = log or enrolled()
    log.take('DIAG-MATH', T0 + timedelta(minutes=5), minutes=10)
    return log


def assert_clean(action: planner.Action) -> None:
    assert action.kind in planner.ACTION_KINDS
    for text in (action.titre, action.detail):
        assert not PRAISE.search(text), text
    assert action.route.get('qa') in ('aujourdhui', 'cursus', 'module', 'chapitre', 'exercices', 'evaluation', 'lab',
                                      'projets', 'tableau', 'professeur', 'sauvegarde')


# =================================================================================================
# Priority order of next_action (§9.6)
# =================================================================================================

def test_open_attempt_comes_first_and_locks_the_session():
    log = diagnosed()
    moment = log.make_ready('MATH-101', T0 + hours(1))
    log.project('PRJ-M01', moment, 'rendu', controles={'a': '250'})       # a correction is pending too
    attempt_id = log.start('MATH-101.EXAM', moment + hours(1), duree_min=120)
    now = moment + hours(1.5)
    state = reduce(log, now)
    action = planner.next_action(log.c, state, now)
    assert action.kind == 'reprendre_epreuve'
    assert action.route == {'qa': 'evaluation', 'm': 'MATH-101', 'e': 'MATH-101.EXAM'}
    assert action.cible == attempt_id and action.duree_min == 90
    assert planner.session_plan(log.c, state, now) == [action]
    late = moment + hours(4)
    expired = planner.next_action(log.c, reduce(log, late), late)
    assert expired.kind == 'reprendre_epreuve' and expired.titre.startswith('Remettre la copie')


def test_read_only_store_and_missing_enrolment_block_everything():
    log = diagnosed()
    action = planner.next_action(log.c, reduce(log, MONDAY + hours(1), writable=False), MONDAY + hours(1))
    assert action.kind == 'lecture_seule' and action.route == {'qa': 'sauvegarde'}
    assert "lecture seule" in action.detail.lower()
    bare = Log(build_curriculum())
    action = planner.next_action(bare.c, reduce(bare, MONDAY), MONDAY)
    assert action.kind == 'inscription'


def test_correction_comes_before_a_due_reevaluation_then_the_debt():
    log = diagnosed()
    log.validate('MATH-101', T0 + hours(1))
    moment = log.make_ready('MATH-102', T0 + day(2))
    attempt_id = log.start('MATH-102.EXAM', moment, duree_min=120)
    log.submit(attempt_id, moment + hours(1))                            # P3 b ouverte: en_attente
    now = T0 + day(23)
    state = reduce(log, now)
    assert any(debt.target_id == 'MATH-101.REEVAL' for debt in state.debts)
    action = planner.next_action(log.c, state, now)
    assert action.kind == 'correction' and action.cible == attempt_id
    assert action.route == {'qa': 'professeur', 'm': 'MATH-102', 'mode': 'correction', 'cible': attempt_id}
    log.open_rubric(attempt_id, now - hours(1))
    state = reduce(log, now)
    assert state.modules['MATH-102'].statut == 'valide'
    action = planner.next_action(log.c, state, now)
    assert action.kind == 'reevaluation'
    assert action.route == {'qa': 'evaluation', 'm': 'MATH-101', 'e': 'MATH-101.REEVAL'}
    assert action.detail.startswith('Réévaluation de MATH-101 due depuis le') and action.duree_min == rules.REEVAL_DURATION_MIN


def test_project_rendu_asks_for_correction_then_defence():
    log = diagnosed()
    log.project('PRJ-M01', MONDAY + hours(1), 'rendu', controles={'a': '250'})
    now = MONDAY + hours(2)
    action = planner.next_action(log.c, reduce(log, now), now)
    assert action.kind == 'correction' and action.cible == 'PRJ-M01'
    assert action.route['mode'] == 'correction' and action.route['cible'] == 'PRJ-M01'
    log.rubric('PRJ-M01', now, [('', '', k, True) for k in range(3)])
    action = planner.next_action(log.c, reduce(log, now + hours(1)), now + hours(1))
    assert action.kind == 'soutenance' and action.route['mode'] == 'soutenance'
    log.defense('PRJ-M01', now + hours(1), [True, True, True])
    state = reduce(log, now + hours(2))
    assert state.projects['PRJ-M01'].statut == 'valide'
    assert planner.next_action(log.c, state, now + hours(2)).cible != 'PRJ-M01'


def test_untagged_wrong_answers_of_a_recent_attempt_come_before_the_track_step():
    log = diagnosed()
    log.study('MATH-101.C1', MONDAY + hours(1))
    attempt_id = log.pass_quiz('MATH-101.C1', MONDAY + hours(2), wrong=3)   # 5/8: failed
    now = MONDAY + hours(3)
    state = reduce(log, now)
    assert state.chapters['MATH-101.C1'].compris is False
    action = planner.next_action(log.c, state, now)
    assert action.kind == 'classer_erreurs' and action.cible == attempt_id
    assert '3 réponse(s) fausse(s)' in action.detail
    later = MONDAY + hours(2) + timedelta(hours=rules.ERROR_TAGGING_WINDOW_H + 1)
    assert planner.next_action(log.c, reduce(log, later), later).kind != 'classer_erreurs'
    record = next(r for r in state.attempts if r.attempt_id == attempt_id)
    for part in record.parts:
        if part.status == 'incorrect':
            log.error_tag(attempt_id, now, part.item_id, 'calcul:report', part.part_id)
    assert planner.next_action(log.c, reduce(log, now + hours(1)), now + hours(1)).kind != 'classer_erreurs'


def _ready_with_fresh_exercises(log: Log, at) -> None:
    """Both chapters compris, 8 of 11 questions unaided, C1.E03, E05 and E06 (skill a) never tried."""
    log.study('MATH-101.C1', at)
    log.study('MATH-101.C2', at)
    log.unaided(['MATH-101.C1.E01', 'MATH-101.C1.E02', 'MATH-101.C1.E04'] +
                [f'MATH-101.C2.E0{k}' for k in range(1, 6)], at + hours(1))
    log.pass_quiz('MATH-101.C1', at + hours(2))
    log.pass_quiz('MATH-101.C2', at + hours(3))


def test_remediation_after_a_refused_exam_comes_before_the_track_step():
    log = diagnosed()
    _ready_with_fresh_exercises(log, MONDAY + hours(1))
    exam = log.start('MATH-101.EXAM', MONDAY + hours(5), duree_min=120)
    paper = log.papers[exam][1]
    log.submit(exam, MONDAY + hours(6), wrong=[item for slot, item, _p in paper if slot.endswith(('Q01', 'Q02', 'Q03'))])
    log.open_rubric(exam, MONDAY + hours(7))
    now = MONDAY + hours(8)
    state = reduce(log, now)
    module = state.modules['MATH-101']
    assert module.last_exam is not None and module.last_exam.decision == 'refuse'
    assert not module.remediation_complete
    assert planner.next_action(log.c, state, now).kind == 'classer_erreurs'     # (2) before (4)
    for part in module.last_exam.parts:
        if part.status == 'incorrect':
            log.error_tag(exam, now, part.item_id, 'calcul:report', part.part_id)
    state = reduce(log, now)
    action = planner.next_action(log.c, state, now)
    assert action.kind == 'remediation'
    fresh = mastery.remediation_items(log.c, state, 'MATH-101')
    assert any(action.cible in ids for ids in fresh.values())
    assert action.route['qa'] == 'exercices' and action.route['x'] == action.cible


def test_ready_module_exam_comes_before_the_track_step():
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + hours(1))
    state = reduce(log, moment)
    assert state.modules['MATH-101'].pret
    action = planner.next_action(log.c, state, TUESDAY + hours(1))
    assert action.kind == 'examen' and action.route == {'qa': 'evaluation', 'm': 'MATH-101', 'e': 'MATH-101.EXAM'}
    assert action.duree_min == 120
    unsafe = planner.next_action(log.c, reduce(log, moment, durable=False), moment)
    assert unsafe.kind == 'sauvegarde' and mastery.MSG_NOT_DURABLE in unsafe.detail


def test_diagnostics_are_optional_and_never_suggested():
    """DECISIONS.md item 5: the lesson comes first, with or without the initial diagnostics."""
    first_section = None
    for log in (enrolled(), diagnosed()):
        state = reduce(log, MONDAY + hours(1))
        action = planner.next_action(log.c, state, MONDAY + hours(1))
        first_section = log.c.chapter('MATH-101.C1').lesson.sections[0].id
        assert action.kind == 'lecon' and action.cible == first_section
        assert planner.chapter_step(log.c, state, 'MATH-101.C1').kind == 'lecon'
        kinds = {a.kind for a in planner.session_plan(log.c, state, MONDAY + hours(1))}
        kinds |= {a.kind for plan in planner.plan_week(log.c, state, MONDAY.date()) for a in plan.actions}
        assert not kinds & {'diagnostic', 'diagnostic_chapitre'}, kinds
    assert first_section is not None


def test_direct_exam_is_never_suggested():
    log = diagnosed()
    now = MONDAY + hours(1)
    state = reduce(log, now)
    assert state.gates['MATH-101.EXAM'].ok          # the direct exam is allowed once
    assert planner.next_action(log.c, state, now).kind != 'examen'
    assert all(a.kind != 'examen' for a in planner.session_plan(log.c, state, now))
    for plan in planner.plan_week(log.c, state, MONDAY.date()):
        assert all(a.kind != 'examen' for a in plan.actions)


def test_chapter_steps_in_order():
    log = diagnosed()
    moment = MONDAY + hours(1)

    def step() -> planner.Action:
        nonlocal moment
        moment += timedelta(minutes=20)
        action = planner.next_action(log.c, reduce(log, moment), moment)
        assert_clean(action)
        return action

    action = step()                                  # no chapter diagnostic step (DECISIONS.md item 5)
    assert action.kind == 'lecon' and action.route['s'] == 'MATH-101.C1.S1'
    log.take('MATH-101.C1.DIAG', moment, minutes=5)  # taking it anyway changes nothing to the order
    action = step()
    assert action.kind == 'lecon' and action.route['s'] == 'MATH-101.C1.S1'
    log.read('MATH-101.C1.S1', moment)
    assert step().route['s'] == 'MATH-101.C1.S2'
    log.read('MATH-101.C1.S2', moment)
    assert step().kind == 'points_de_controle'
    log.checkpoint('MATH-101.C1.P1', moment)
    action = step()
    assert action.kind == 'exercices' and action.cible == 'MATH-101.C1.E01'
    assert action.route == {'qa': 'exercices', 'm': 'MATH-101', 'c': 'MATH-101.C1', 'x': 'MATH-101.C1.E01'}
    log.exercise('MATH-101.C1.E01', moment, status='incorrect')
    assert step().cible == 'MATH-101.C1.E01'                  # open cycle first
    log.exercise('MATH-101.C1.E01', moment + timedelta(minutes=5))     # second try, no hint: unaided
    log.unaided(['MATH-101.C1.E02', 'MATH-101.C1.E03'], moment + timedelta(minutes=6))
    action = step()
    assert action.kind == 'exercices' and '3/6' in action.titre and action.cible == 'MATH-101.C1.E04'
    log.unaided(['MATH-101.C1.E04'], moment)
    action = step()
    assert action.kind == 'quiz' and action.cible == 'MATH-101.C1.QUIZ'
    log.pass_quiz('MATH-101.C1', moment)
    moment += timedelta(minutes=20)
    assert step().cible == 'MATH-101.C2.S1'                                    # next chapter: its lesson
    state = reduce(log, moment)
    assert planner.chapter_step(log.c, state, 'MATH-101.C1') is None          # compris
    assert planner.chapter_step(log.c, state, 'MATH-102.C1') is None          # lessons closed
    assert planner.chapter_step(log.c, state, 'MATH-999.C1') is None          # unknown


def test_dossier_is_suggested_on_its_track_day_only():
    log = diagnosed()
    log.study('PRO-101.C1', MONDAY + hours(1))
    log.pass_quiz('PRO-101.C1', MONDAY + hours(2))
    state = reduce(log, SATURDAY + hours(1))
    assert state.gates['PRO-101.DOSSIER'].ok
    action = planner.next_action(log.c, state, SATURDAY + hours(1))
    assert action.kind == 'dossier' and action.route == {'qa': 'projets', 'm': 'PRO-101', 'p': 'PRO-101.DOSSIER'}
    monday = planner.next_action(log.c, reduce(log, MONDAY + day(7)), MONDAY + day(7))
    assert monday.kind != 'dossier' and monday.piste == 'maths'


# =================================================================================================
# Day of the week, deficit, Sunday
# =================================================================================================

def test_each_day_follows_the_week_template():
    log = diagnosed()
    log.take('MATH-101.C1.DIAG', MONDAY + hours(1), minutes=5)
    log.study('MATH-101.C1', MONDAY + hours(2))
    monday = planner.next_action(log.c, reduce(log, MONDAY + hours(3)), MONDAY + hours(3))
    assert monday.piste == 'maths'
    thursday = planner.next_action(log.c, reduce(log, THURSDAY + hours(3)), THURSDAY + hours(3))
    assert thursday.kind == 'exercices' and thursday.piste == 'maths'     # no PROB module: maths exercises
    friday = planner.next_action(log.c, reduce(log, FRIDAY + hours(3)), FRIDAY + hours(3))
    assert friday.kind == 'projet' and friday.cible == 'PRJ-M01' and friday.piste == rules.PROJECT_TRACK
    saturday = planner.next_action(log.c, reduce(log, SATURDAY + hours(3)), SATURDAY + hours(3))
    assert saturday.kind == 'exercices' and saturday.piste == 'maths'
    sunday = planner.next_action(log.c, reduce(log, SUNDAY + hours(3)), SUNDAY + hours(3))
    assert sunday.kind == 'repos' and sunday.duree_min == 0


def test_empty_track_day_goes_to_the_largest_weekly_deficit():
    log = diagnosed()
    action = planner.next_action(log.c, reduce(log, TUESDAY + hours(1)), TUESDAY + hours(1))   # no python module
    assert action.piste == 'maths'
    assert action.detail.startswith('Piste en retard cette semaine : maths, 0,0 h sur 3,5 h')


def test_logged_minutes_of_the_day_move_to_the_deficit_track():
    log = diagnosed()
    log.time(MONDAY + hours(1), 7200, 'MATH-101', 'lecon')
    now = MONDAY + hours(3)
    action = planner.next_action(log.c, reduce(log, now), now)
    assert action.kind == 'projet'
    assert action.detail.startswith('Piste en retard cette semaine : quant')


# =================================================================================================
# Fallbacks (§9.6): fiche, reading
# =================================================================================================

def test_fiche_fallback_text_when_the_next_module_is_a_fiche():
    log = diagnosed()
    log.validate('MATH-101', T0 + hours(1))
    log.validate('MATH-102', T0 + day(1))
    now = MONDAY + day(7) + hours(10)                                 # Monday, quizzes compris 7 days ago
    state = reduce(log, now)
    assert state.modules['MATH-103'].statut == 'fiche'
    action = planner.next_action(log.c, state, now)
    assert action.detail.startswith("Le module suivant (MATH-103) n'est pas encore rédigé")
    assert action.kind == 'rappel'
    monday = planner.plan_week(log.c, state, now.date())[0]
    revision = [a for a in monday.actions if a.segment in ('objectifs', 'lecon', 'exercices')]
    assert revision and all(a.detail.startswith("Le module suivant (MATH-103) n'est pas encore rédigé : ")
                            for a in revision)
    # every exercise of the studied chapters was tried; PRO-101 was never studied: no new material as revision
    assert revision[0].kind == 'projet' and revision[0].cible == 'PRJ-M01'
    assert "n'est pas encore rédigé : projet du mois." in revision[0].detail
    assert sum(a.duree_min for a in monday.actions) == 120
    log.study('PRO-101.C1', now)
    later = now + hours(1)
    monday = planner.plan_week(log.c, reduce(log, later), later.date())[0]
    revision = [a for a in monday.actions if a.segment in ('objectifs', 'lecon', 'exercices')]
    assert revision[0].kind == 'revision' and revision[0].cible.startswith('PRO-101.C1.E')   # studied, never tried
    assert revision[0].detail.startswith("Le module suivant (MATH-103) n'est pas encore rédigé : révision. ")


def _reading_curriculum():
    """Kit catalogue with PRO-101 as a fiche and three citations in MATH-101.C1: an unverified one, a
    verified French one, a verified English one."""
    curriculum = build_curriculum()
    references = {
        'ref-non-verifiee': Reference('ref-non-verifiee', 'livre', 'Livre non vérifié', '', 'Auteur', '', '', ''),
        'ref-francais': Reference('ref-francais', 'livre', 'Finance d entreprise', 'Éditeur', '', 'https://fr.example',
                                  '2026-12-01', ''),
        'ref-anglais': Reference('ref-anglais', 'livre', 'Principles of Finance', 'OpenStax', '', 'https://en.example',
                                 '2026-12-02', ''),
    }
    math101 = curriculum.modules['MATH-101']
    chapter = math101.chapitres[0]
    lesson = replace(chapter.lesson, citations=(
        Citation('ref-non-verifiee', 'tout le chapitre'), Citation('ref-francais', 'le chapitre, en français'),
        Citation('ref-anglais', 'les intérêts composés, chapitre 7'), Citation(None, 'aucune : rien de plus')))
    math101 = replace(math101, chapitres=(replace(chapter, lesson=lesson),) + math101.chapitres[1:])
    modules = dict(curriculum.modules)
    modules['MATH-101'] = math101
    modules['PRO-101'] = replace(modules['PRO-101'], statut='fiche')
    return replace(curriculum, modules=modules, references=references)


def test_reading_fallback_names_the_verified_english_source_of_the_current_chapter():
    log = diagnosed(Log(_reading_curriculum()))
    log.enrol()
    state = reduce(log, SATURDAY + hours(1))
    action = planner.reading_action(log.c, state)
    assert action.kind == 'lecture' and action.piste == 'lecture'
    assert action.titre == 'Lecture en anglais : la source vérifiée citée par le chapitre en cours'
    assert action.detail.startswith("Le module suivant (PRO-101) n'est pas encore rédigé.")
    assert 'Principles of Finance' in action.detail and 'les intérêts composés, chapitre 7' in action.detail
    assert 'Finance d entreprise' not in action.detail and 'Livre non vérifié' not in action.detail
    assert '« Clore la session »' in action.detail
    assert action.route == {'qa': 'chapitre', 'm': 'MATH-101', 'c': 'MATH-101.C1'} and action.cible == 'ref-anglais'
    saturday = planner.plan_week(log.c, state, SATURDAY.date())[5]
    assert any(a.kind == 'lecture' and a.segment == 'lecture' for a in saturday.actions)


def test_reading_fallback_on_the_fixture_tree():
    from academy.engine.content import load_curriculum
    curriculum = load_curriculum(FIXTURE_CONTENT, strict=True)
    log = Log(curriculum)
    log.enrol()
    action = planner.reading_action(curriculum, reduce(log, SATURDAY))
    assert action.titre == 'Lecture en anglais : la source vérifiée citée par le chapitre en cours'
    assert "Le module suivant (PRO-101) n'est pas encore rédigé" in action.detail
    assert 'College Algebra 2e' in action.detail and 'vérifiée le 15/12/2026' in action.detail
    assert 'Introduction to Linear Algebra' not in action.detail          # not verified


# =================================================================================================
# 12-hour and 10-hour weeks
# =================================================================================================

def test_session_segments_sum_to_the_session_length():
    for template, segments in rules.SESSION_SEGMENTS_MIN.items():
        assert sum(m for _n, m in segments) == rules.SESSION_MINUTES, template


@pytest.mark.parametrize('weekday', range(7))
def test_ten_hour_mode_never_cuts_exercises(weekday):
    twelve = dict(planner.day_segments(weekday, 12))
    ten = dict(planner.day_segments(weekday, 10))
    assert twelve.get('exercices') == ten.get('exercices')
    assert twelve.get('rappel') == ten.get('rappel')
    cut = rules.WEEK_MODE_10_CUT_H * 60
    expected = cut if weekday in (4, 5) else 0
    assert sum(twelve.values()) - sum(ten.values()) == expected
    if weekday == 4:
        assert twelve['projet'] - ten['projet'] == cut
    if weekday == 5:
        assert 'lecture' in twelve and 'lecture' not in ten


def test_week_totals_are_twelve_and_ten_hours():
    totals = {mode: sum(sum(m for _n, m in planner.day_segments(d, mode)) for d in range(7)) for mode in (12, 10)}
    assert totals == {12: 720, 10: 600}


def _mid_module_log() -> Log:
    log = diagnosed()
    log.take('MATH-101.C1.DIAG', MONDAY + hours(1), minutes=5)
    log.study('MATH-101.C1', MONDAY + hours(2))
    return log


def test_plan_week_ten_hour_mode_keeps_mathematics_exercises():
    log = _mid_module_log()
    state = reduce(log, MONDAY + hours(3))
    twelve = planner.plan_week(log.c, state, MONDAY.date() + timedelta(days=2), mode=12)
    ten = planner.plan_week(log.c, state, MONDAY.date(), mode=10)
    assert [p.jour for p in twelve] == ['lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi']
    assert [p.piste for p in twelve] == ['maths', 'python', 'finance', 'maths', 'quant', 'mixte']
    assert sum(p.duree_min for p in twelve) == 720 and sum(p.duree_min for p in ten) == 600
    for plan_12, plan_10 in zip(twelve, ten):
        assert sum(a.duree_min for a in plan_12.actions) == plan_12.duree_min
        assert sum(a.duree_min for a in plan_10.actions) == plan_10.duree_min

        def maths_exercise(plan: planner.SessionPlan) -> int:
            return sum(a.duree_min for a in plan.actions if a.kind in EXERCISE_KINDS and a.piste == 'maths')
        assert maths_exercise(plan_12) == maths_exercise(plan_10), plan_12.jour
    saturday_10 = ten[5]
    assert saturday_10.duree_min == 60
    assert any(a.kind in EXERCISE_KINDS and a.piste == 'maths' for a in saturday_10.actions)
    assert all(a.segment != 'lecture' for a in saturday_10.actions)
    friday = {mode: sum(a.duree_min for a in plan[4].actions if a.kind == 'projet') for mode, plan in ((12, twelve), (10, ten))}
    assert friday[12] - friday[10] == 60
    with pytest.raises(ValueError):
        planner.plan_week(log.c, state, MONDAY.date(), mode=11)


def test_first_monday_plan_starts_with_the_objectives_then_the_lesson():
    log = diagnosed()
    state = reduce(log, MONDAY + hours(1))
    monday = planner.plan_week(log.c, state, MONDAY.date())[0]
    assert [(a.kind, a.segment) for a in monday.actions][:2] == [('objectifs', 'objectifs'), ('lecon', 'lecon')]
    assert monday.actions[0].cible == 'MATH-101.C1'
    assert monday.actions[1].cible == log.c.chapter('MATH-101.C1').lesson.sections[0].id
    assert monday.actions[1].duree_min == 45 and sum(a.duree_min for a in monday.actions) == 120


def test_session_plan_follows_the_weekly_mode_of_the_day():
    log = _mid_module_log()
    log.week_mode(MONDAY + hours(3), '2026-W02', 10)
    state = reduce(log, SATURDAY + hours(1))
    assert planner.day_minutes(state, SATURDAY.date()) == 60
    assert planner.day_minutes(state, FRIDAY.date()) == 60
    assert planner.day_minutes(state, THURSDAY.date()) == 120
    assert planner.day_minutes(state, SUNDAY.date()) == 0
    plan = planner.session_plan(log.c, state, SATURDAY + hours(1), minutes=planner.day_minutes(state, SATURDAY.date()))
    assert sum(a.duree_min for a in plan) == 60
    assert any(a.kind in EXERCISE_KINDS and a.piste == 'maths' for a in plan)
    assert all(a.kind != 'lecture' for a in plan)


def test_session_plan_fills_the_requested_minutes_with_the_day_segments():
    log = _mid_module_log()
    now = MONDAY + hours(3)
    state = reduce(log, now)
    for minutes in (120, 90):
        plan = planner.session_plan(log.c, state, now, minutes=minutes)
        assert sum(a.duree_min for a in plan) == minutes
        assert [a.segment for a in plan][-1] == 'cloture'
        assert any(a.kind == 'exercices' for a in plan)
        for action in plan:
            assert_clean(action)


def test_session_plan_puts_the_urgent_step_first():
    log = diagnosed()
    log.study('MATH-101.C1', MONDAY + hours(1))
    log.pass_quiz('MATH-101.C1', MONDAY + hours(2), wrong=3)
    now = MONDAY + hours(3)
    plan = planner.session_plan(log.c, reduce(log, now), now)
    assert plan[0].kind == 'classer_erreurs'
    assert sum(a.duree_min for a in plan) == rules.SESSION_MINUTES


def test_sunday_session_is_rest():
    log = diagnosed()
    plan = planner.session_plan(log.c, reduce(log, SUNDAY + hours(1)), SUNDAY + hours(1))
    assert [a.kind for a in plan] == ['repos']
