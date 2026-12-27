from __future__ import annotations

# Tests of engine/dashboard.py (SPEC §9.5, PROJET "Ne flatte pas"): the three facts are counted
# apart, a level is never claimed without evidence (validated only from validations), "non évalué"
# is never 0 %, initial diagnostics, exam history, recurring errors, time by track, calendar.

import json
from dataclasses import replace
from datetime import timedelta
from pathlib import Path

from mastery_kit import T0, Log, build_curriculum, day, enrolled, hours

from academy.engine import dashboard, mastery, rules

FIXTURE_CONTENT = Path(__file__).resolve().parent / 'fixtures' / 'content'


def reduce(log: Log, at, **flags):
    return mastery.reduce(log.events, log.c, at, **flags)


def row(rows, chapter_id):
    return next(r for r in rows if r.chapitre_id == chapter_id)


def math_count(curriculum, state):
    return next(d for d in dashboard.department_counts(curriculum, state) if d.departement == 'MATH')


def test_studied_understood_validated_are_counted_apart_and_need_evidence():
    log = enrolled()
    log.study('MATH-101.C1', T0 + hours(1))
    log.unaided([item.id for item in log.c.chapter('MATH-101.C1').exercices], T0 + hours(2))
    now = T0 + hours(3)
    state = reduce(log, now)
    first = row(dashboard.progress_table(log.c, state, now), 'MATH-101.C1')
    assert (first.etudie, first.compris, first.valide, first.statut) == (True, False, False, 'etudie')
    assert first.score is None and first.date_validation is None and first.score_source is None
    assert 'ne prouve aucune compréhension' in first.preuve
    count = math_count(log.c, state)
    assert (count.chapitres, count.etudies, count.compris, count.valides) == (3, 1, 0, 0)
    assert (count.modules, count.modules_valides, count.separe) == (3, 0, False)

    log.pass_quiz('MATH-101.C1', now)
    now += hours(1)
    state = reduce(log, now)
    first = row(dashboard.progress_table(log.c, state, now), 'MATH-101.C1')
    assert (first.compris, first.valide, first.score, first.score_source) == (True, False, 100.0, 'quiz')
    assert first.preuve.startswith('quiz du 05/01/2026 réussi : 100 %') and first.date_validation is None
    assert (math_count(log.c, state).compris, math_count(log.c, state).valides) == (1, 0)

    log.study('MATH-101.C2', now)
    log.unaided([item.id for item in log.c.chapter('MATH-101.C2').exercices], now + hours(1))
    log.pass_quiz('MATH-101.C2', now + hours(1))
    log.take('MATH-101.EXAM', now + hours(2), minutes=60, sans_aide=False)       # perfect but not conforming
    now += hours(5)
    state = reduce(log, now)
    assert state.modules['MATH-101'].statut != 'valide'
    assert not any(r.valide for r in dashboard.progress_table(log.c, state, now))
    assert math_count(log.c, state).modules_valides == 0

    exam = log.take('MATH-101.EXAM', now + day(3), minutes=60)
    now += day(4)
    state = reduce(log, now)
    assert state.modules['MATH-101'].statut == 'valide'
    first = row(dashboard.progress_table(log.c, state, now), 'MATH-101.C1')
    assert first.valide and first.score_source == 'examen' and first.score == 100.0
    assert first.date_validation == state.modules['MATH-101'].validated_on.date()
    assert first.preuve.startswith('examen du module validé le ') and first.competences_acquises == ('MATH-101:a', 'MATH-101:c')
    assert dashboard.module_score(log.c, state, 'MATH-101')[1] == 'examen'
    assert state.modules['MATH-101'].validating_attempt == exam
    assert (math_count(log.c, state).valides, math_count(log.c, state).modules_valides) == (2, 1)


def test_self_assessment_never_counts():
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + hours(1))
    attempt_id = log.take('MATH-101.EXAM', moment, minutes=60, rubric_source='auto_evaluation')
    now = moment + hours(3)
    state = reduce(log, now)
    assert state.modules['MATH-101'].statut != 'valide'
    assert not any(r.valide for r in dashboard.progress_table(log.c, state, now))
    entry = next(e for e in dashboard.snapshot(log.c, state, now)['epreuves'] if e['tentative'] == attempt_id)
    assert entry['auto_evaluation'] == dashboard.AUTO_EVAL_LABEL and entry['score'] is None
    assert entry['correction_attendue'] is True


def test_diagnosed_domains_need_every_item_answered():
    log = enrolled()
    assert dashboard.diagnosed_domains(reduce(log, T0 + hours(1))) == (0, 5)
    log.take('DIAG-MATH', T0 + hours(1), minutes=10, blank=['DIAG-MATH.Q02'])
    assert dashboard.diagnosed_domains(reduce(log, T0 + hours(2))) == (0, 5)
    log.take('DIAG-MATH', T0 + hours(2), minutes=10)
    assert dashboard.diagnosed_domains(reduce(log, T0 + hours(3))) == (1, 5)
    assert dashboard.snapshot(log.c, reduce(log, T0 + hours(3)), T0 + hours(3))['domaines_diagnostiques'] == [1, 5]


def test_exam_history_lists_every_summative_attempt_newest_first():
    log = enrolled()
    log.take('DIAG-MATH', T0 + hours(1), minutes=10)
    log.study('MATH-101.C1', T0 + hours(2))
    failed = log.pass_quiz('MATH-101.C1', T0 + hours(3), wrong=3)
    passed = log.pass_quiz('MATH-101.C1', T0 + day(2))
    direct = log.take('MATH-101.EXAM', T0 + day(3), minutes=60, sans_aide=False)
    state = reduce(log, T0 + day(4))
    history = dashboard.exam_history(state)
    assert [r.attempt_id for r in history] == [direct, passed, failed]
    assert [r.decision for r in history] == ['non_conforme', 'reussi', 'echoue']


def test_recurring_errors_window_and_examples():
    log = enrolled()
    log.study('MATH-101.C1', T0 + hours(1))
    for k in range(3):
        log.exercise(f'MATH-101.C1.E0{k + 1}', T0 + hours(2) + timedelta(minutes=k), status='incorrect',
                     answer=f'R{k}', tags=['calcul:report'])
    log.exercise('MATH-101.C1.E04', T0 + hours(3), status='incorrect', tags=['signe:moins'])
    now = T0 + day(1)
    found = dashboard.recurring_errors(reduce(log, now), now)
    assert [e.tag for e in found] == ['calcul:report']
    assert found[0].count_recent == 3 and len(found[0].examples) == rules.ERROR_EXAMPLES_MAX
    assert found[0].examples[0]['reponse'] == 'R2'
    later = T0 + hours(2) + day(rules.RECURRING_ERROR_WINDOW_DAYS) + hours(1)
    assert dashboard.recurring_errors(reduce(log, later), later) == []


def test_time_by_track_against_the_weekly_targets():
    log = enrolled()
    log.time(T0 + hours(1), 3600, 'MATH-101', 'lecon')
    log.time(T0 + hours(2), 1800, None, 'projet')
    log.time(T0 + hours(3), 1800, None, 'lecture')
    log.time(T0 + day(7), 3600, 'MATH-101', 'exercices')          # next week
    log.time(T0 + hours(4), 600, None, 'revision')                 # no module: no track
    state = reduce(log, T0 + day(2))
    times = dashboard.time_by_track(log.c, state, (T0 + day(2)).date())
    # the v1 week (rules.V1_WEEKLY_HOURS) has no physics slot: the track is listed with a zero target
    assert times == {'maths': (1.0, 3.5), 'python': (0.0, 2.5), 'finance': (0.0, 3.0), 'quant': (0.5, 2.0),
                     'lecture': (0.5, 1.0), 'physique': (0.0, 0.0)}
    log.week_mode(T0 + day(1), '2026-W02', 10)
    state = reduce(log, T0 + day(2))
    ten = dashboard.time_by_track(log.c, state, T0.date())
    assert {t: target for t, (_d, target) in ten.items()} == {
        'maths': 3.5, 'python': 2.5, 'finance': 3.0, 'quant': 1.0, 'lecture': 0.0, 'physique': 0.0}
    assert sum(target for _d, target in ten.values()) == 10.0
    assert dashboard.time_by_track(log.c, state, (T0 + day(7)).date())['maths'] == (1.0, 3.5)


def test_exercise_outcomes_by_question():
    log = enrolled()
    log.study('MATH-101.C1', T0 + hours(1))
    log.exercise('MATH-101.C1.E01', T0 + hours(2))
    log.exercise('MATH-101.C1.E02', T0 + hours(2), status='incorrect')
    log.exercise('MATH-101.C1.E02', T0 + hours(2) + timedelta(minutes=1), status='incorrect')
    log.solution('MATH-101.C1.E02', T0 + hours(2) + timedelta(minutes=2))
    log.exercise('MATH-101.C1.E02', T0 + hours(2) + timedelta(minutes=3))    # inside the 72 h wait: no try
    log.exercise('MATH-101.C1.E02', T0 + hours(2 + rules.EXERCISE_RETRY_AFTER_FAIL_H + 1))
    state = reduce(log, T0 + day(5))
    counts = dashboard.exercise_outcomes(log.c, state, 'MATH-101')
    assert set(counts) == set(mastery.OUTCOMES)
    assert counts['reussi_sans_aide'] == 1 and counts['reussi_apres_corrige'] == 1
    assert sum(counts.values()) == 11
    assert dashboard.OUTCOME_LABELS['reussi_apres_corrige'] == 'réussi après lecture du corrigé'
    every = dashboard.exercise_outcomes(log.c, state)
    per_module = [dashboard.exercise_outcomes(log.c, state, m) for m in ('MATH-101', 'MATH-102', 'PRO-101')]
    assert every == {o: sum(c[o] for c in per_module) for o in mastery.OUTCOMES}
    assert dashboard.exercise_outcomes(log.c, state, 'MATH-103') == {o: 0 for o in mastery.OUTCOMES}   # a fiche


def test_calendar_position_counts_months_from_enrolment():
    curriculum = build_curriculum()
    modules = dict(curriculum.modules)
    for module_id, month in (('MATH-102', 2), ('MATH-103', 3), ('PRO-101', 3)):
        modules[module_id] = replace(modules[module_id], mois_debut=month, mois_fin=month)
    curriculum = replace(curriculum, modules=modules)
    bare = Log(curriculum)
    assert dashboard.calendar_position(curriculum, reduce(bare, T0), T0) == dashboard.CalendarPosition(None, 0, 0)
    log = enrolled(curriculum)
    assert dashboard.calendar_position(curriculum, reduce(log, T0), T0) == dashboard.CalendarPosition(1, 0, 0)
    later = T0 + day(70)                                                     # 16 March: month 3
    assert dashboard.calendar_position(curriculum, reduce(log, later), later) == dashboard.CalendarPosition(3, 0, 2)
    log.validate('MATH-101', T0 + hours(1))
    assert dashboard.calendar_position(curriculum, reduce(log, later), later) == dashboard.CalendarPosition(3, 1, 1)
    far = T0 + day(1500)                                                     # month 50: under the cap
    assert dashboard.calendar_position(curriculum, reduce(log, far), far).mois_prevu == 50 < rules.CURRICULUM_MONTHS
    beyond = T0 + day(31 * (rules.CURRICULUM_MONTHS + 2))                    # past the last month: capped
    assert dashboard.calendar_position(curriculum, reduce(log, beyond), beyond).mois_prevu == rules.CURRICULUM_MONTHS


def test_departments_in_catalogue_order_with_rec_last_and_separate():
    curriculum = build_curriculum()
    modules = dict(curriculum.modules)
    modules['REC-301'] = replace(modules['MATH-103'], id='REC-301', departement='REC', chapitres=())
    curriculum = replace(curriculum, modules=modules)
    counts = dashboard.department_counts(curriculum, reduce(enrolled(curriculum), T0))
    assert [d.departement for d in counts] == ['MATH', 'PRO', 'REC']
    assert [d.separe for d in counts] == [False, False, True]
    from academy.engine.content import load_curriculum
    fixture = load_curriculum(FIXTURE_CONTENT, strict=True)
    log = Log(fixture)
    log.enrol()
    counts = dashboard.department_counts(fixture, reduce(log, T0))
    assert [d.departement for d in counts] == ['MATH', 'PRO']
    assert counts[0].titre == fixture.departments['MATH'].titre


def test_snapshot_is_json_serialisable_and_lists_every_skill_of_a_module():
    log = enrolled()
    log.study('MATH-101.C1', T0 + hours(1))
    now = T0 + hours(2)
    state = reduce(log, now)
    snapshot = dashboard.snapshot(log.c, state, now)
    assert json.loads(json.dumps(snapshot, ensure_ascii=False)) == snapshot
    assert snapshot['format'] == dashboard.SNAPSHOT_FORMAT and snapshot['temps'] == 'estimation'
    skills = dashboard.skills_matrix(log.c, state, 'MATH-101')
    assert [s.skill_id for s in skills] == ['MATH-101:a', 'MATH-101:b', 'MATH-101:c', 'MATH-101:d']
    assert all(s.evidence in ('aucune', 'formative') and s.statut in ('non_evaluee', 'en_acquisition') for s in skills)
    assert dashboard.format_pct(None) == 'non évalué'
    assert dashboard.format_pct(87.5) == '87,5 %' and dashboard.format_pct(100.0) == '100 %'
    row_c1 = next(r for r in snapshot['chapitres'] if r['id'] == 'MATH-101.C1')
    assert row_c1['score'] is None and row_c1['etudie'] and not row_c1['compris']
