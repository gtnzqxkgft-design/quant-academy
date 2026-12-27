from __future__ import annotations

# engine/mastery.py: the scenarios of SPEC §11.5 (with an injected `now`, never the clock) and the
# edge cases of §5-§6. Most scenarios use the synthetic catalogue of mastery_kit.py; the last block
# runs on the fixture content tree (tests/academy/fixtures/content).

import random
from dataclasses import MISSING, fields, replace
from datetime import timedelta
from pathlib import Path

import pytest

from academy.engine import mastery, rules
from academy.engine.mastery import reduce
from academy.store import events as ev
from mastery_kit import (
    A,
    B,
    C,
    D,
    E,
    EMPREINTE,
    EMPREINTE2,
    G,
    T0,
    Log,
    build_curriculum,
    day,
    enrolled,
    first_paper_items,
    hours,
    uid,
)

FIXTURE_CONTENT = Path(__file__).resolve().parent / 'fixtures' / 'content'


def state_at(log: Log, moment, **kwargs):
    return reduce(log.events, log.c, moment, **kwargs)


def last(state, assessment_id: str):
    found = [record for record in state.attempts if record.assessment_id == assessment_id]
    assert found, f'aucune tentative pour {assessment_id}'
    return found[-1]


def has_reason(gate, fragment: str) -> bool:
    return any(fragment in reason for reason in gate.reasons)


def exam_wrong(*slots: str, module: str = 'MATH-101') -> list[str]:
    """Item ids of the default first paper (variant a) for slot suffixes such as 'Q01', 'P1'."""
    return [f'{module}.X.{slot}/a' for slot in slots]


def validated_log(*, special: bool = False):
    """MATH-101 made ready from T0 + 1 day, then validated by a perfect exam; returns (log, V)."""
    log = enrolled(build_curriculum(special=special))
    attempt_id = log.validate('MATH-101', T0 + day(1))
    validated_on = state_at(log, T0 + day(2)).modules['MATH-101'].validated_on
    assert validated_on is not None
    assert last(state_at(log, T0 + day(2)), 'MATH-101.EXAM').attempt_id == attempt_id
    return log, validated_on


# =================================================================================================
# Public surface (§6.8): every dataclass has the spec fields in the spec order
# =================================================================================================

SPEC_FIELDS = {
    'PartRecord': 'item_id part_id slot_id type points niveau competences auto status awarded error_tag raw key',
    'AttemptRecord': ('attempt_id assessment_id kind module_id attempt_no started_at deadline submitted_at closed_by '
                      'sans_aide gate_ok conforme rules_version content_hash parts pct_auto pct_total pct_prerequis '
                      'floor floor_ok awaiting_rubric rubric_source decision correction_released by_skill by_level '
                      'by_module error_tags'),
    'ItemState': 'item_id seen corrige last_paper',
    'ChapterState': ('chapter_id etudie compris valide a_retravailler statut sections_read sections_total '
                     'checkpoints_ok checkpoints_total quiz_last_pct quiz_attempts quiz_failures quiz_retry_at '
                     'diagnostic_pct'),
    'SkillState': 'skill_id statut pct parts niveau_demontre last_evidence',
    'ModuleState': ('module_id evaluation statut lessons_open chapters_compris chapters_total exercises_unaided '
                    'exercises_total exam_attempts failures_since_valid direct_exam_available last_exam validated_on '
                    'validated_rules_version confirmations reeval_failures reeval_due cooldown_until remediation time_s'),
    'Debt': 'kind target_id module_id due overdue_days blocking',
    'ErrorStat': 'tag count last_seen skills examples',
    'ProjectState': ('project_id statut opened_on controles_ok controles_total empreinte rubric_pct rubric_source '
                     'mandatory_ok defense_pct defense_source liens'),
    'DiagnosticState': 'diagnostic_id done answered total pct by_module by_skill',
    'AcademyState': ('complete durable writable enrolled_on modules chapters skills exercises items attempts '
                     'open_attempt gates debts errors projects diagnostics time_log tutor_notes warnings'),
    'Gate': 'ok reasons',
    'PaperItem': 'slot_id item_id points',
    'Paper': 'assessment_id kind module_id attempt_no items duree_min content_hash scope',
    'OpenAttempt': 'attempt_id assessment_id kind module_id started_at deadline expired last_saved paper drafts',
    'ExerciseState': ('item_id question_id cycle tries hints_revealed solution_revealed cycle_open outcome can_answer '
                      'can_reveal_hint can_reveal_solution can_abandon retry_at'),
}


@pytest.mark.parametrize('name', sorted(SPEC_FIELDS))
def test_dataclasses_start_with_the_spec_fields(name):
    expected = SPEC_FIELDS[name].split()
    actual = [f.name for f in fields(getattr(mastery, name))]
    assert actual[:len(expected)] == expected
    # every extra field has a default, so the spec constructor call still works
    extras = [f for f in fields(getattr(mastery, name))][len(expected):]
    assert all(f.default is not MISSING or f.default_factory is not MISSING for f in extras)


def test_reduce_signature_and_empty_log():
    c = build_curriculum()
    state = reduce([], c, T0)
    assert state.enrolled_on is None and state.attempts == () and state.open_attempt is None
    assert state.modules['MATH-101'].statut == 'disponible'
    assert state.modules['MATH-102'].statut == 'verrouille'
    assert state.modules['MATH-103'].statut == 'fiche'
    assert state.gates['MATH-101'].ok and not state.gates['MATH-102'].ok
    assert has_reason(state.gates['MATH-102'], 'prérequis à travailler : MATH-101')
    assert has_reason(state.gates['MATH-103'], 'module non encore rédigé')
    assert state.warnings == ()


def test_assessment_kind_table():
    assert mastery.assessment_kind('MATH-101.C1.QUIZ') == 'quiz'
    assert mastery.assessment_kind('MATH-101.C1.DIAG') == 'diagnostic_chapitre'
    assert mastery.assessment_kind('MATH-101.EXAM') == 'examen'
    assert mastery.assessment_kind('MATH-101.REEVAL') == 'reevaluation'
    assert mastery.assessment_kind('PRO-101.DOSSIER') == 'dossier'
    assert mastery.assessment_kind('CUM-T03') == 'cumulatif'
    assert mastery.assessment_kind('RAPPEL') == 'rappel'
    assert mastery.assessment_kind('DIAG-MATH') == 'diagnostic_initial'
    assert mastery.assessment_kind('PRJ-M01') == 'projet'
    assert mastery.assessment_kind('EXA-S1') == 'projet'
    with pytest.raises(ValueError):
        mastery.assessment_kind('MATH-101')


# =================================================================================================
# §11.5 scenarios
# =================================================================================================

def test_reading_alone_never_gives_compris():
    log = enrolled()
    log.study('MATH-101.C1', T0 + hours(1))
    log.time(T0 + hours(2), 1800, 'MATH-101')
    state = state_at(log, T0 + day(30))
    chapter = state.chapters['MATH-101.C1']
    assert chapter.etudie and not chapter.compris and not chapter.valide
    assert chapter.statut == 'etudie'
    assert (chapter.sections_read, chapter.sections_total, chapter.checkpoints_ok) == (2, 2, 1)
    module = state.modules['MATH-101']
    assert module.statut == 'en_cours' and module.chapters_compris == 0 and module.time_s == 1800
    assert all(skill.statut == 'non_evaluee' for skill in state.skills.values())


def test_compris_without_reading_and_quiz_threshold():
    log = enrolled()
    log.pass_quiz('MATH-101.C1', T0 + hours(1), wrong=1)       # 7/8 = 87.5 %
    log.pass_quiz('MATH-101.C2', T0 + hours(2), wrong=2)       # 6/8 = 75 %
    state = state_at(log, T0 + day(1))
    assert state.chapters['MATH-101.C1'].compris and not state.chapters['MATH-101.C1'].etudie
    assert state.chapters['MATH-101.C1'].statut == 'compris'
    assert not state.chapters['MATH-101.C2'].compris
    assert last(state, 'MATH-101.C1.QUIZ').decision == 'reussi'
    assert last(state, 'MATH-101.C2.QUIZ').decision == 'echoue'
    # quizzes never give skill evidence beyond 'en_acquisition'
    assert state.skills[A].statut == 'en_acquisition' and state.skills[A].evidence == 'formative'


def test_84_percent_fails():
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    # Q09 and Q10 wrong (8 auto points) and the ouverte part graded 0/2: 84 / 100
    log.take('MATH-101.EXAM', moment, wrong=exam_wrong('Q09', 'Q10'), rubric=False)
    record = last(state_at(log, moment + day(1)), 'MATH-101.EXAM')
    assert record.pct_auto == pytest.approx(84 / 92 * 100)
    assert record.pct_total == pytest.approx(84.0)
    assert record.floor_ok and record.decision == 'refuse' and not record.correction_released


def test_auto_share_under_85_refused_at_once_without_waiting_for_the_rubric():
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    attempt_id = log.start('MATH-101.EXAM', moment)
    log.submit(attempt_id, moment + hours(1), wrong=exam_wrong('Q09', 'Q10', 'P1'))   # 92 - 28 = 64 auto points
    state = state_at(log, moment + hours(2))
    record = last(state, 'MATH-101.EXAM')
    assert record.awaiting_rubric and record.pct_auto == pytest.approx(64 / 92 * 100)
    assert record.decision == 'refuse'
    assert state.modules['MATH-101'].statut == 'refuse'


def test_92_percent_with_one_critical_skill_at_2_of_4_fails():
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    log.take('MATH-101.EXAM', moment, wrong=exam_wrong('Q01', 'Q02'))
    record = last(state_at(log, moment + day(1)), 'MATH-101.EXAM')
    assert record.pct_total == pytest.approx(92.0)
    assert record.pct_auto == pytest.approx(84 / 92 * 100)
    assert record.floor[A] == (2, 4) and record.floor[B] == (4, 4)
    assert not record.floor_ok and record.decision == 'refuse'


def test_critical_skill_at_3_of_4_passes():
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    log.take('MATH-101.EXAM', moment, wrong=exam_wrong('Q01'))
    record = last(state_at(log, moment + day(1)), 'MATH-101.EXAM')
    assert record.floor[A] == (3, 4) and record.floor_ok
    assert record.decision == 'valide'


def test_prerequisites_at_3_of_5_fail():
    log, validated_on = validated_log()
    start = validated_on + day(1)
    log.take('MATH-102.EXAM', start, wrong=exam_wrong('Q01', 'Q02', module='MATH-102'))
    state = state_at(log, start + day(1))
    record = last(state, 'MATH-102.EXAM')
    assert record.gate_ok and record.conforme and record.direct is False
    assert record.pct_prerequis == pytest.approx(60.0)
    assert record.pct_auto >= 85 and record.pct_total >= 85
    assert record.floor_ok and record.floor[E] == (4, 4)
    assert record.decision == 'refuse'
    assert state.modules['MATH-102'].statut == 'refuse'


def kit_hash() -> str:
    from mastery_kit import HASH
    return HASH


def _without_exam_tags(skill: str, replacement: str, module_id: str):
    """The synthetic catalogue with every exam question tagged `skill` in `module_id` retagged
    `replacement` (content that breaks C150: the exam carries no evidence on `skill`)."""
    from mastery_kit import _exam
    curriculum = build_curriculum()
    module = curriculum.modules[module_id]
    slots = [tuple(replacement if s == skill else s for s in slot.competences) for slot in module.examen.slots
             if slot.type != 'probleme']
    problem_skill = module.examen.slots[-1].competences[0]
    modules = dict(curriculum.modules)
    modules[module_id] = replace(module, examen=_exam(module_id, slots, problem_skill))
    return replace(curriculum, modules=modules)


def test_a_critical_skill_absent_from_the_paper_is_not_a_passed_floor():
    # 0 part out of 0 is no evidence: the floor of an own critical skill needs parts (§6.3).
    log = enrolled(_without_exam_tags(A, C, 'MATH-101'))
    moment = log.make_ready('MATH-101', T0 + day(1))
    log.take('MATH-101.EXAM', moment)
    record = last(state_at(log, moment + day(1)), 'MATH-101.EXAM')
    assert record.pct_auto == pytest.approx(100.0) and record.pct_total == pytest.approx(100.0)
    assert record.floor[A] == (0, 0) and record.floor[B] == (4, 4)
    assert not record.floor_ok and record.decision == 'refuse'
    assert state_at(log, moment + day(1)).modules['MATH-101'].statut != 'valide'


def test_critical_prerequisites_absent_from_the_paper_are_not_passed():
    # pct_prerequis is None only when the module has no critical prerequisite (§6.3).
    log = enrolled(_without_exam_tags(A, 'MATH-102:f', 'MATH-102'))
    log.validate('MATH-101', T0 + day(1))
    validated_on = state_at(log, T0 + day(2)).modules['MATH-101'].validated_on
    start = validated_on + day(1)
    log.take('MATH-102.EXAM', start)
    record = last(state_at(log, start + day(1)), 'MATH-102.EXAM')
    assert record.pct_auto == pytest.approx(100.0) and record.floor_ok
    assert record.pct_prerequis == pytest.approx(0.0)
    assert record.decision == 'refuse'


def test_paper_parts_missing_from_the_submission_count_as_blank():
    # A hand-edited copy that drops the rows of the failed items (the import re-grades the rows it
    # holds, not the ones it lacks) must not score on the remaining rows only.
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    attempt_id = log.start('MATH-101.EXAM', moment)
    dropped = set(exam_wrong('Q09', 'Q10', 'P1'))
    rows = [row for row in log.rows(attempt_id) if row['item_id'] not in dropped]
    log.submit(attempt_id, moment + hours(1), rows=rows)
    log.open_rubric(attempt_id, moment + hours(2))
    state = state_at(log, moment + day(1))
    record = last(state, 'MATH-101.EXAM')
    blank = [p for p in record.parts if p.item_id in dropped]
    assert sorted((p.item_id, p.part_id) for p in blank) == [
        ('MATH-101.X.P1/a', 'a'), ('MATH-101.X.P1/a', 'b'), ('MATH-101.X.Q09/a', ''), ('MATH-101.X.Q10/a', '')]
    assert all(p.status == 'vide' and p.awarded == 0.0 for p in blank)
    assert record.pct_auto == pytest.approx(64 / 92 * 100)
    assert record.decision == 'refuse' and state.modules['MATH-101'].statut != 'valide'
    assert any('absente(s) de la copie' in warning for warning in state.warnings)


def test_a_part_missing_from_the_submission_counts_only_on_unchanged_content():
    # Part-level gaps are filled only when the content is known to be the attempt's (content_hashes):
    # a later content edit (an added part) never regrades a frozen copy.
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    attempt_id = log.start('MATH-101.EXAM', moment)
    dropped = {('MATH-101.X.P1/a', 'a'), ('MATH-101.X.P2/a', 'a')}
    rows = [row for row in log.rows(attempt_id) if (row['item_id'], row['part']) not in dropped]
    log.submit(attempt_id, moment + hours(1), rows=rows)
    log.open_rubric(attempt_id, moment + hours(2))
    same = last(state_at(log, moment + day(1), content_hashes={'MATH-101.EXAM': kit_hash()}), 'MATH-101.EXAM')
    assert {(p.item_id, p.part_id) for p in same.parts if p.status == 'vide'} == dropped
    assert same.pct_auto == pytest.approx(72 / 92 * 100) and same.decision == 'refuse'
    edited = last(state_at(log, moment + day(1), content_hashes={'MATH-101.EXAM': 'fedcba9876543210'}), 'MATH-101.EXAM')
    assert edited.pct_auto == pytest.approx(100.0) and edited.decision == 'valide'
    assert last(state_at(log, moment + day(1)), 'MATH-101.EXAM').decision == 'valide'


def test_prerequisite_skill_evidence_from_a_later_exam_counts():
    log, validated_on = validated_log()
    start = validated_on + day(1)
    log.take('MATH-102.EXAM', start, wrong=exam_wrong('Q01', 'Q02', module='MATH-102'))
    state = state_at(log, start + day(1))
    skill = state.skills[A]
    assert skill.parts == (3, 5) and skill.statut == 'regression'


def test_auto_evaluation_never_clears_awaiting_rubric():
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    attempt_id = log.take('MATH-101.EXAM', moment, rubric=True, rubric_source='auto_evaluation')
    state = state_at(log, moment + day(1))
    record = last(state, 'MATH-101.EXAM')
    assert record.attempt_id == attempt_id
    assert record.awaiting_rubric and record.pct_total is None and record.rubric_source is None
    assert record.decision == 'en_attente' and not record.correction_released
    assert record.auto_evaluation_pct == pytest.approx(100.0)
    module = state.modules['MATH-101']
    assert module.statut == 'correction_en_attente' and module.validated_on is None
    assert has_reason(state.gates['MATH-101.EXAM'], 'correction en attente')
    # an ia rubric then decides
    log.open_rubric(attempt_id, moment + day(2), True, source='ia')
    state = state_at(log, moment + day(3))
    assert last(state, 'MATH-101.EXAM').decision == 'valide'
    assert state.modules['MATH-101'].validated_on == moment + day(2)


def test_a_rubric_cannot_rescue():
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    # 18 auto points lost (Q09, Q10, part a of P1): 74 / 92 = 80.4 %; the full rubric gives 82 / 100
    log.take('MATH-101.EXAM', moment, wrong=exam_wrong('Q09', 'Q10') + ['MATH-101.X.P1/a#a'], rubric=True)
    record = last(state_at(log, moment + day(1)), 'MATH-101.EXAM')
    assert record.pct_auto == pytest.approx(74 / 92 * 100) and record.pct_total == pytest.approx(82.0)
    assert record.decision == 'refuse'


def test_a_weak_rubric_lowers_the_result():
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    attempt_id = log.take('MATH-101.EXAM', moment, wrong=exam_wrong('Q09', 'Q10'), rubric=[True, False])
    record = last(state_at(log, moment + day(1)), 'MATH-101.EXAM')
    assert record.pct_total == pytest.approx(88.0) and record.decision == 'valide'
    # a later humain grading wins over the ia one, even when it is older than a later ia one
    log.open_rubric(attempt_id, moment + day(2), False, source='humain')
    log.open_rubric(attempt_id, moment + day(3), True, source='ia')
    record = last(state_at(log, moment + day(4)), 'MATH-101.EXAM')
    assert record.rubric_source == 'humain' and record.pct_total == pytest.approx(84.0)
    assert record.decision == 'refuse'


@pytest.mark.parametrize('submit', [
    {'sans_aide': False}, {'closed_by': 'abandon'}, {'closed_by': 'annule'}])
def test_non_conforming_never_validates(submit):
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    attempt_id = log.take('MATH-101.EXAM', moment, **submit)
    state = state_at(log, moment + day(1))
    record = last(state, 'MATH-101.EXAM')
    assert record.pct_auto == pytest.approx(100.0) and record.pct_total == pytest.approx(100.0)
    assert not record.conforme and not record.correction_released
    assert record.decision == ('annule' if submit.get('closed_by') == 'annule' else 'non_conforme')
    assert state.modules['MATH-101'].validated_on is None
    assert state.modules['MATH-101'].statut != 'valide'
    assert all(not state.items[item_id].corrige for item_id in first_paper_items(log, attempt_id))
    assert state.skills[A].evidence != 'sommative'
    if submit.get('closed_by') == 'annule':
        assert state.modules['MATH-101'].exam_attempts == 0 and state.modules['MATH-101'].direct_exam_available
    else:
        assert state.modules['MATH-101'].failures_since_valid == 1


def test_delai_is_conforming():
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    log.take('MATH-101.EXAM', moment, closed_by='delai', minutes=61)
    assert last(state_at(log, moment + day(1)), 'MATH-101.EXAM').decision == 'valide'


def test_an_attempt_started_behind_a_closed_gate_is_non_conforming():
    log = enrolled()
    # MATH-102's exam while MATH-101 is not validated: the gate was closed at start
    log.take('MATH-102.EXAM', T0 + day(1))
    state = state_at(log, T0 + day(2))
    record = last(state, 'MATH-102.EXAM')
    assert record.pct_auto == pytest.approx(100.0)
    assert not record.gate_ok and not record.conforme and record.decision == 'non_conforme'
    assert any('prérequis non validé : MATH-101' in reason for reason in record.gate_reasons)
    assert state.modules['MATH-102'].validated_on is None


def test_a_quiz_started_during_its_cooldown_is_non_conforming():
    log = enrolled()
    log.pass_quiz('MATH-101.C1', T0 + hours(1), wrong=3)
    log.pass_quiz('MATH-101.C1', T0 + hours(5), wrong=0)        # 24 h cooldown not over
    state = state_at(log, T0 + day(3))
    record = last(state, 'MATH-101.C1.QUIZ')
    assert record.decision == 'non_conforme'
    assert any('nouvelle tentative du quiz' in reason for reason in record.gate_reasons)
    assert not state.chapters['MATH-101.C1'].compris


def test_attempt_started_while_another_is_open_is_non_conforming():
    log = enrolled()
    log.start('MATH-101.C1.QUIZ', T0 + hours(1), duree_min=20)           # never submitted
    log.pass_quiz('MATH-101.C2', T0 + hours(2))
    state = state_at(log, T0 + hours(3))
    record = last(state, 'MATH-101.C2.QUIZ')
    assert record.decision == 'non_conforme' and mastery.MSG_ATTEMPT_OPEN in record.gate_reasons
    assert state.open_attempt is not None and state.open_attempt.assessment_id == 'MATH-101.C1.QUIZ'


def test_reevaluation_chain_failures():
    log, validated_on = validated_log()
    state = state_at(log, validated_on + day(1))
    assert state.modules['MATH-101'].reeval_due == validated_on + day(21)
    assert not state.gates['MATH-101.REEVAL'].ok

    first = validated_on + day(21) + hours(1)
    assert state_at(log, first).gates['MATH-101.REEVAL'].ok
    reeval_slots = [f'MATH-101.X.Q0{k}/b' for k in (1, 2)]
    log.take('MATH-101.REEVAL', first, wrong=reeval_slots, minutes=15)    # 4/6 = 66.7 %
    state = state_at(log, first + hours(1))
    module = state.modules['MATH-101']
    assert last(state, 'MATH-101.REEVAL').decision == 'echoue'
    assert module.statut == 'valide' and module.reeval_failures == 1
    assert module.reeval_due == first + timedelta(minutes=15) + hours(72)
    assert not state.gates['MATH-101.REEVAL'].ok

    second = module.reeval_due + hours(1)
    log.take('MATH-101.REEVAL', second, wrong=[f'MATH-101.X.Q0{k}/c' for k in (1, 2)], minutes=15)
    state = state_at(log, second + hours(1))
    module = state.modules['MATH-101']
    assert module.statut == 'a_consolider' and module.reeval_failures == 2
    assert has_reason(state.gates['MATH-102.EXAM'], 'prérequis à consolider : MATH-101')
    assert state.gates['MATH-102'].ok              # lessons accept a_consolider
    assert not state.gates['MATH-101.EXAM'].ok     # still validated: no full exam

    third = module.reeval_due + hours(1)
    log.take('MATH-101.REEVAL', third, wrong=[f'MATH-101.X.Q0{k}/d' for k in (1, 2)], minutes=15)
    state = state_at(log, third + hours(1))
    module = state.modules['MATH-101']
    assert module.statut == 'suspendu' and module.reeval_due is None
    assert has_reason(state.gates['MATH-101.REEVAL'], 'suspendu')
    assert has_reason(state.gates['MATH-102.EXAM'], 'prérequis suspendu : MATH-101')
    assert state.gates['MATH-101.EXAM'].ok, state.gates['MATH-101.EXAM'].reasons
    assert module.ever_validated and module.validated_on is not None
    assert state.gates['MATH-102'].ok              # chapters of MATH-101 are still compris

    # a new validating exam restarts the schedule
    retake = third + day(1)
    log.take('MATH-101.EXAM', retake, minutes=60)
    state = state_at(log, retake + day(1))
    module = state.modules['MATH-101']
    assert module.statut == 'valide' and module.reeval_failures == 0 and module.confirmations == 0
    assert module.reeval_due == retake + hours(2) + day(21)


def test_reevaluation_passes_schedule_and_confirmations():
    log, validated_on = validated_log()
    first = validated_on + day(21) + hours(1)
    log.take('MATH-101.REEVAL', first, wrong=['MATH-101.X.Q01/b'], minutes=15)          # 5/6: pass
    state = state_at(log, first + hours(1))
    module = state.modules['MATH-101']
    assert last(state, 'MATH-101.REEVAL').decision == 'reussi'
    assert module.confirmations == 1 and module.reeval_failures == 0
    assert module.reeval_due == validated_on + day(63)                     # max(V + 63 d, t + 21 d)

    second = validated_on + day(63) + hours(1)
    log.take('MATH-101.REEVAL', second, minutes=15)
    module = state_at(log, second + hours(1)).modules['MATH-101']
    assert module.confirmations == 2 and module.reeval_due is None
    assert has_reason(state_at(log, second + hours(1)).gates['MATH-101.REEVAL'], 'aucune réévaluation prévue')


def test_a_late_first_reevaluation_pushes_the_second():
    log, validated_on = validated_log()
    late = validated_on + day(50)
    log.take('MATH-101.REEVAL', late, minutes=15)
    module = state_at(log, late + hours(1)).modules['MATH-101']
    assert module.reeval_due == late + timedelta(minutes=15) + day(21)


def test_a_pass_after_one_failure_resets_the_failures():
    log, validated_on = validated_log()
    first = validated_on + day(21) + hours(1)
    log.take('MATH-101.REEVAL', first, wrong=['MATH-101.X.Q01/b', 'MATH-101.X.Q02/b'], minutes=15)
    second = first + hours(80)
    log.take('MATH-101.REEVAL', second, minutes=15)
    module = state_at(log, second + hours(1)).modules['MATH-101']
    assert module.statut == 'valide' and module.reeval_failures == 0 and module.confirmations == 1
    assert module.reeval_due == max(validated_on + day(63), second + timedelta(minutes=15) + day(21))


def _cumulative_paper(log: Log, state):
    questions = [item.id for slot in log.c.modules['MATH-101'].examen.slots[:10] for item in slot.items
                 if mastery.is_eligible(state, item.id)][:rules.CUMULATIVE_QUESTIONS]
    problems = [item.id for slot in log.c.modules['MATH-101'].examen.slots[10:12] for item in slot.items
                if mastery.is_eligible(state, item.id)][:rules.CUMULATIVE_PROBLEMS]
    assert len(questions) == 20 and len(problems) == 2
    return ([(item_id.split('/')[0], item_id, 3.0) for item_id in questions]
            + [(item_id.split('/')[0], item_id, 20.0) for item_id in problems])


def test_cumulative_weak_module_makes_a_reevaluation_due():
    log, validated_on = validated_log()
    log.take('MATH-101.REEVAL', validated_on + day(21) + hours(1), minutes=15)
    log.take('MATH-101.REEVAL', validated_on + day(63) + hours(1), minutes=15)
    due = mastery.cumulative_due(T0.date(), 1)
    before = state_at(log, due + hours(1))
    assert before.modules['MATH-101'].reeval_due is None and before.modules['MATH-101'].confirmations == 2
    assert [d.target_id for d in before.debts] == ['CUM-T01']
    assert before.gates['CUM-T01'].ok, before.gates['CUM-T01'].reasons

    paper = _cumulative_paper(log, before)
    attempt_id = log.start('CUM-T01', due + hours(2), paper=paper, duree_min=90, scope=['MATH-101'])
    wrong = [item_id for _s, item_id, _p in paper[:12]]                    # 10 of 24 parts right
    log.submit(attempt_id, due + hours(3), wrong=wrong)
    state = state_at(log, due + hours(4))
    record = last(state, 'CUM-T01')
    assert record.conforme and record.decision == 'echoue'
    correct, total = record.by_module['MATH-101']
    assert total >= 2 and 100 * correct / total < 60
    module = state.modules['MATH-101']
    assert module.reeval_due == due + hours(3) + hours(72)
    assert state.gates['MATH-101.REEVAL'].ok is False
    assert state_at(log, due + hours(76)).gates['MATH-101.REEVAL'].ok
    # the failed cumulative stays due, retake after 168 h
    assert has_reason(state.gates['CUM-T01'], 'nouvelle tentative possible')
    assert state_at(log, due + hours(3) + hours(168)).gates['CUM-T01'].ok


def test_a_cumulative_awaiting_its_rubric_closes_its_gate():
    # M8: a paper left ungraded must not let the student draw a new one at once (168 h retry, §5.5)
    log, validated_on = validated_log()
    log.take('MATH-101.REEVAL', validated_on + day(21) + hours(1), minutes=15)
    log.take('MATH-101.REEVAL', validated_on + day(63) + hours(1), minutes=15)
    due = mastery.cumulative_due(T0.date(), 1)
    before = state_at(log, due + hours(1))
    paper = _cumulative_paper(log, before)[:21]
    open_item = next(item.id for item in log.c.modules['MATH-101'].examen.slots[12].items
                     if mastery.is_eligible(before, item.id))
    paper.append((open_item.split('/')[0], open_item, 20.0))
    attempt_id = log.start('CUM-T01', due + hours(2), paper=paper, duree_min=90, scope=['MATH-101'])
    log.submit(attempt_id, due + hours(3))
    state = state_at(log, due + hours(5))
    assert last(state, 'CUM-T01').decision == 'en_attente'
    assert not state.gates['CUM-T01'].ok and has_reason(state.gates['CUM-T01'], 'correction en attente')
    log.open_rubric(attempt_id, due + hours(6), True)
    state = state_at(log, due + hours(7))
    assert last(state, 'CUM-T01').decision == 'reussi' and has_reason(state.gates['CUM-T01'], 'déjà réussi')


def test_cumulative_skipped_when_nothing_was_validated():
    log = enrolled()
    log.study('MATH-101.C1', T0 + day(1))
    due = mastery.cumulative_due(T0.date(), 1)
    state = state_at(log, due + day(30))
    assert state.debts == ()
    assert has_reason(state.gates['CUM-T01'], 'aucun module validé')
    assert has_reason(state.gates['CUM-T02'], 'pas encore dû')


def test_cumulative_debt_blocks_after_14_days_and_a_pass_settles_it():
    log, validated_on = validated_log()
    log.take('MATH-101.REEVAL', validated_on + day(21) + hours(1), minutes=15)
    log.take('MATH-101.REEVAL', validated_on + day(63) + hours(1), minutes=15)
    due = mastery.cumulative_due(T0.date(), 1)
    state = state_at(log, due + day(14) + hours(1))
    debt = next(d for d in state.debts if d.target_id == 'CUM-T01')
    assert debt.kind == 'cumulatif' and debt.overdue_days == 14 and debt.blocking
    assert has_reason(state.gates['MATH-102.EXAM'], 'dette bloquante : examen cumulatif CUM-T01')
    assert state.gates['MATH-102'].ok and state.gates['MATH-102.C1.QUIZ'].ok
    paper = _cumulative_paper(log, state)
    attempt_id = log.start('CUM-T01', due + day(15), paper=paper, duree_min=90, scope=['MATH-101'])
    log.submit(attempt_id, due + day(15) + hours(1))
    state = state_at(log, due + day(16))
    assert last(state, 'CUM-T01').decision == 'reussi'
    assert state.debts == ()
    assert has_reason(state.gates['CUM-T01'], 'déjà réussi')


def test_debts_block_exams_and_not_lessons():
    log, validated_on = validated_log()
    log.make_ready('PRO-101', validated_on + hours(2))
    not_yet = state_at(log, validated_on + day(21 + 14))
    debt = next(d for d in not_yet.debts if d.target_id == 'MATH-101.REEVAL')
    assert debt.overdue_days == 14 and not debt.blocking
    assert not_yet.gates['MATH-102.EXAM'].ok

    state = state_at(log, validated_on + day(21 + 14) + hours(1))
    debt = next(d for d in state.debts if d.target_id == 'MATH-101.REEVAL')
    assert debt.blocking and debt.module_id == 'MATH-101' and debt.kind == 'reevaluation'
    assert has_reason(state.gates['MATH-102.EXAM'], 'dette bloquante : réévaluation de MATH-101')
    assert has_reason(state.gates['PRO-101.DOSSIER'], 'dette bloquante')
    for key in ('MATH-102', 'MATH-102.C1.DIAG', 'MATH-102.C1.QUIZ', 'MATH-101.REEVAL', 'PRJ-M01', 'MATH-101'):
        assert state.gates[key].ok, (key, state.gates[key].reasons)
    # paying the debt reopens the exam
    log.take('MATH-101.REEVAL', validated_on + day(36), minutes=15)
    state = state_at(log, validated_on + day(37))
    assert state.debts == () and state.gates['MATH-102.EXAM'].ok
    # time alone never withdraws a validation
    assert state_at(log, validated_on + day(400)).modules['MATH-101'].statut == 'valide'


def test_special_exam_debt():
    log, validated_on = validated_log(special=True)
    state = state_at(log, validated_on + day(30))
    special = next(d for d in state.debts if d.target_id == 'EXA-S1')
    assert special.kind == 'examen_special' and not special.blocking
    state = state_at(log, validated_on + day(30) + hours(1))
    assert next(d for d in state.debts if d.target_id == 'EXA-S1').blocking
    assert has_reason(state.gates['MATH-102.EXAM'], 'examen spécial EXA-S1')
    moment = validated_on + day(31)
    log.project('PRJ-M01', moment, controles={'a': '250'})
    log.rubric('PRJ-M01', moment + hours(1), [('', '', k, True) for k in range(3)])
    log.defense('PRJ-M01', moment + hours(2), [True, True, True])
    state = state_at(log, moment + day(1))
    assert state.projects['PRJ-M01'].statut == 'valide'
    assert [d.target_id for d in state.debts] == ['MATH-101.REEVAL']


def test_reussi_apres_corrige_counts_nowhere():
    log = enrolled()
    item = 'MATH-101.C1.E01'
    t = T0 + hours(1)
    log.exercise(item, t, 'incorrect')
    log.exercise(item, t + timedelta(minutes=1), 'incorrect')
    log.hint(item, 0, t + timedelta(minutes=2))
    log.hint(item, 1, t + timedelta(minutes=3))
    state = state_at(log, t + timedelta(minutes=4))
    assert state.exercises[item].can_reveal_solution and state.exercises[item].outcome == 'en_cours'
    log.solution(item, t + timedelta(minutes=5))
    state = state_at(log, t + hours(1))
    exercise = state.exercises[item]
    assert exercise.outcome == 'echoue' and not exercise.can_answer
    assert exercise.retry_at == t + timedelta(minutes=5) + hours(72)
    # a try during the 72 h wait is ignored
    log.exercise(item, t + hours(2), 'correct')
    assert state_at(log, t + hours(3)).exercises[item].outcome == 'echoue'
    # after the wait: correct, but after the solution
    log.exercise(item, t + hours(80), 'correct')
    state = state_at(log, t + hours(81))
    exercise = state.exercises[item]
    assert exercise.outcome == 'reussi_apres_corrige'
    assert state.modules['MATH-101'].exercises_unaided == 0
    assert mastery.SUCCESS_OUTCOMES >= {'reussi_apres_corrige'}


def test_reussi_apres_corrige_does_not_count_for_remediation():
    log = enrolled()
    t = T0 + day(1)
    log.take('MATH-101.EXAM', t, wrong=exam_wrong('Q01', 'Q02', 'Q09', 'Q10'), minutes=60)   # direct exam
    failed = state_at(log, t + hours(3))
    assert last(failed, 'MATH-101.EXAM').decision == 'refuse'
    assert failed.modules['MATH-101'].remediation == {A: (0, 3), C: (0, 2)}      # C: E02 and E04 are fresh
    for k, item in enumerate(('MATH-101.C1.E02', 'MATH-101.C1.E04')):
        base = t + hours(4) + hours(k)
        log.exercise(item, base, 'incorrect')
        log.exercise(item, base + timedelta(minutes=1), 'incorrect')
        log.hint(item, 0, base + timedelta(minutes=2))
        log.hint(item, 1, base + timedelta(minutes=3))
        log.solution(item, base + timedelta(minutes=4))
        log.exercise(item, base + hours(73), 'correct')
    state = state_at(log, t + day(5))
    # neither item counts (reussi_apres_corrige), and neither can still end reussi_sans_aide: n = 0,
    # the requirement on C is waived like an exhausted bank (§5.5), never a permanent block
    assert state.modules['MATH-101'].remediation[C] == (0, 0) and C in state.modules['MATH-101'].exhausted_skills
    assert state.exercises['MATH-101.C1.E02'].outcome == 'reussi_apres_corrige'
    assert has_reason(state.gates['MATH-101.EXAM'], 'remédiation incomplète : MATH-101:a')
    assert not has_reason(state.gates['MATH-101.EXAM'], 'remédiation incomplète : MATH-101:c')


def test_a_chapter_is_valide_only_with_all_its_skills_validee():
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    log.take('MATH-101.EXAM', moment, wrong=exam_wrong('Q09', 'Q10'), minutes=60)
    state = state_at(log, moment + day(1))
    assert last(state, 'MATH-101.EXAM').decision == 'valide'
    assert state.modules['MATH-101'].statut == 'valide'
    assert state.skills[C].statut == 'en_acquisition' and state.skills[C].parts == (0, 2)
    c1, c2 = state.chapters['MATH-101.C1'], state.chapters['MATH-101.C2']
    assert not c1.valide and c1.statut == 'compris' and c1.a_retravailler and C in c1.skills_to_rework
    assert c2.valide and c2.statut == 'valide' and not c2.a_retravailler
    assert C in mastery.reeval_priority_skills(log.c, state, 'MATH-101')
    assert mastery.notions_a_reviser(state)['competences'] == (C,)
    assert 'MATH-101.C1' in mastery.notions_a_reviser(state)['chapitres']


def test_dossier_validation_needs_a_counting_defence():
    log = enrolled()
    ready = log.make_ready('PRO-101', T0 + day(1))
    state = state_at(log, ready)
    assert state.gates['PRO-101.DOSSIER'].ok and state.projects['PRO-101.DOSSIER'].statut == 'ouvert'
    log.project('PRO-101.DOSSIER', ready + hours(1))
    log.rubric('PRO-101.DOSSIER', ready + hours(2), [('', '', k, True) for k in range(4)])
    state = state_at(log, ready + hours(3))
    dossier = state.projects['PRO-101.DOSSIER']
    assert dossier.statut == 'rendu' and dossier.rubric_pct == pytest.approx(100.0) and dossier.mandatory_ok
    assert state.modules['PRO-101'].statut == 'correction_en_attente'
    assert state.skills[G].statut != 'validee'
    # a defence of 3 questions does not cover the dossier's 5 questions
    log.defense('PRO-101.DOSSIER', ready + hours(4), [True, True, True])
    state = state_at(log, ready + hours(5))
    assert state.projects['PRO-101.DOSSIER'].statut == 'rendu'
    assert state.projects['PRO-101.DOSSIER'].defense_required == 5
    log.defense('PRO-101.DOSSIER', ready + hours(6), [True, True, True, True, False])
    state = state_at(log, ready + hours(7))
    dossier = state.projects['PRO-101.DOSSIER']
    assert dossier.statut == 'valide' and dossier.defense_pct == pytest.approx(80.0)
    assert state.modules['PRO-101'].statut == 'valide'
    assert state.modules['PRO-101'].validated_on == ready + hours(6)
    assert state.skills[G].statut == 'validee' and state.chapters['PRO-101.C1'].valide


def test_dossier_auto_evaluation_never_counts_and_mandatory_criterion():
    log = enrolled()
    ready = log.make_ready('PRO-101', T0 + day(1))
    log.project('PRO-101.DOSSIER', ready + hours(1))
    log.rubric('PRO-101.DOSSIER', ready + hours(2), [('', '', k, True) for k in range(4)], source='auto_evaluation')
    log.defense('PRO-101.DOSSIER', ready + hours(3), [True] * 5)
    state = state_at(log, ready + hours(4))
    dossier = state.projects['PRO-101.DOSSIER']
    assert dossier.statut == 'rendu' and dossier.rubric_pct is None and dossier.auto_evaluation_pct == 100.0
    # 80 % of the points but documentation missing: a_reprendre
    log.rubric('PRO-101.DOSSIER', ready + hours(5), [('', '', 0, False)] + [('', '', k, True) for k in (1, 2, 3)])
    state = state_at(log, ready + hours(6))
    dossier = state.projects['PRO-101.DOSSIER']
    assert dossier.rubric_pct == pytest.approx(80.0) and dossier.mandatory_ok is False
    assert dossier.statut == 'a_reprendre' and state.modules['PRO-101'].statut != 'valide'
    # a new rendu (new empreinte) is graded again; gradings of the old empreinte are ignored with a warning
    log.project('PRO-101.DOSSIER', ready + hours(7), empreinte=EMPREINTE2)
    log.rubric('PRO-101.DOSSIER', ready + hours(8), [('', '', k, True) for k in range(4)], empreinte=EMPREINTE)
    state = state_at(log, ready + hours(9))
    assert state.projects['PRO-101.DOSSIER'].statut == 'rendu'
    assert any('autre empreinte' in warning for warning in state.warnings)
    log.rubric('PRO-101.DOSSIER', ready + hours(10), [('', '', k, True) for k in range(4)], empreinte=EMPREINTE2)
    log.defense('PRO-101.DOSSIER', ready + hours(11), [True] * 5, empreinte=EMPREINTE2)
    assert state_at(log, ready + hours(12)).projects['PRO-101.DOSSIER'].statut == 'valide'


def test_project_validation_needs_a_counting_defence():
    log = enrolled()
    assert state_at(log, T0 + hours(1)).projects['PRJ-M01'].statut == 'ouvert'
    t = T0 + day(1)
    log.project('PRJ-M01', t, statut='en_cours', controles={'a': '249'}, empreinte=None)
    state = state_at(log, t + hours(1))
    project = state.projects['PRJ-M01']
    assert project.statut == 'en_cours' and project.controles == {'a': 'incorrect'} and project.controles_ok == 0
    log.project('PRJ-M01', t + hours(2), controles={'a': '250'})
    log.rubric('PRJ-M01', t + hours(3), [('', '', k, True) for k in range(3)])
    state = state_at(log, t + hours(4))
    assert state.projects['PRJ-M01'].statut == 'rendu' and state.projects['PRJ-M01'].controles_ok == 1
    log.defense('PRJ-M01', t + hours(5), [True, True, True])
    state = state_at(log, t + hours(6))
    project = state.projects['PRJ-M01']
    assert project.statut == 'valide' and project.defense_source == 'ia' and project.validated_on == t + hours(5)
    # a failed defence below 80 % gives a_reprendre
    log.project('PRJ-M01', t + hours(7), controles={'a': '250'}, empreinte=EMPREINTE2)
    log.rubric('PRJ-M01', t + hours(8), [('', '', k, True) for k in range(3)], empreinte=EMPREINTE2)
    log.defense('PRJ-M01', t + hours(9), [True, False, True], empreinte=EMPREINTE2)
    assert state_at(log, t + hours(10)).projects['PRJ-M01'].statut == 'a_reprendre'


def test_project_reproductible_criterion_is_mandatory_and_wrong_controls_fail():
    log = enrolled()
    t = T0 + day(1)
    log.project('PRJ-M01', t, controles={'a': '250'})
    log.rubric('PRJ-M01', t + hours(1), [('', '', 0, True), ('', '', 1, False), ('', '', 2, True)], source='humain')
    log.defense('PRJ-M01', t + hours(2), [True, True, True])
    project = state_at(log, t + hours(3)).projects['PRJ-M01']
    assert project.mandatory_ok is False and project.statut == 'a_reprendre'
    log.project('PRJ-M01', t + hours(4), controles={'a': '25'}, empreinte=EMPREINTE2)
    log.rubric('PRJ-M01', t + hours(5), [('', '', k, True) for k in range(3)], empreinte=EMPREINTE2)
    log.defense('PRJ-M01', t + hours(6), [True, True, True], empreinte=EMPREINTE2)
    project = state_at(log, t + hours(7)).projects['PRJ-M01']
    assert project.statut == 'a_reprendre' and any('contrôles incorrects' in r for r in project.reasons)


def test_unknown_ids_are_tolerated():
    log = enrolled()
    t = T0 + hours(1)
    log.read('MATH-109.C1.S1', t)
    log.checkpoint('MATH-109.C1.P1', t)
    log.exercise('MATH-109.C1.E01', t, 'correct')
    log.hint('MATH-109.C1.E01', 0, t + hours(1))
    log.solution('MATH-109.C1.E01', t + hours(1))
    log.exercise('MATH-101.C1.E09', t, 'incorrect')           # known module, unknown item
    log.read('MATH-101.C1.S9', t)
    log.lab('MATH-109.C1.L01', t, 3, 3)
    log.project('PRJ-05', t)
    log.rubric('PRJ-05', t, [('', '', 0, True)])
    log.defense('PRJ-05', t, [True])
    log.tutor(t, 'MATH-109.C1', ['MATH-109:x'])
    log.error_tag(uid(999_999), t, 'MATH-109.C1.Q01', 'calcul:signe')
    log.save(uid(999_998), t, {('MATH-109.C1.Q01', ''): '3'})
    # a quiz of MATH-101 whose paper holds an item that no longer exists
    paper = [('MATH-101.C1', f'MATH-101.C1.Q{k:02d}', 1.0) for k in range(1, 8)] + [('MATH-101.C1', 'MATH-101.C1.Q99', 1.0)]
    attempt_id = log.start('MATH-101.C1.QUIZ', t + hours(2), paper=paper, duree_min=20)
    log.submit(attempt_id, t + hours(3))
    state = state_at(log, t + day(1))
    assert state.warnings
    assert any('MATH-109.C1.E01' in w for w in state.warnings)
    assert any('MATH-101.C1.S9' in w for w in state.warnings)
    assert any('MATH-101.C1.E09' in w for w in state.warnings)
    assert any('PRJ-05' in w for w in state.warnings)
    record = last(state, 'MATH-101.C1.QUIZ')
    assert record.pct_auto == pytest.approx(100.0) and record.content_changed
    assert [p.item_known for p in record.parts].count(False) == 1
    assert state.chapters['MATH-101.C1'].compris
    assert 'MATH-109.C1.E01' not in state.exercises
    assert state.exercises['MATH-101.C1.E09'].known is False
    assert not state.exercises['MATH-101.C1.E09'].can_answer
    assert state.chapters['MATH-101.C1'].statut == 'compris' and state.modules['MATH-101'].exercises_unaided == 0
    assert 'MATH-109:x' not in state.skills and 'PRJ-05' not in state.projects
    assert mastery.notions_a_reviser(state)['professeur'] == ('MATH-109:x',)


def test_unknown_module_attempt_and_submission_without_start():
    log = enrolled()
    t = T0 + hours(1)
    attempt_id = log.start('MATH-109.C1.QUIZ', t, paper=[('MATH-109.C1', 'MATH-109.C1.Q01', 1.0)], duree_min=10)
    log.submit(attempt_id, t + hours(1))
    orphan = log.start('MATH-101.C1.QUIZ', t + hours(2), duree_min=10)
    submission = log.submit(orphan, t + hours(3))
    start_event = next(e for e in log.events if e.event_id == orphan)
    events = [e for e in log.events if e is not start_event]
    state = reduce(events, log.c, t + day(1))
    record = last(state, 'MATH-109.C1.QUIZ')
    assert not record.gate_ok and record.decision == 'non_conforme'
    assert all(r.attempt_id != orphan for r in state.attempts)
    assert any("copie sans début d'épreuve" in w for w in state.warnings)
    assert submission.ref_id == orphan


def test_a_cooldown_ends_with_the_clock_alone():
    log = enrolled()
    t = T0 + hours(1)
    log.pass_quiz('MATH-101.C1', t, wrong=2)
    failed_at = t + timedelta(minutes=15)
    early = state_at(log, failed_at + hours(24) - timedelta(seconds=1))
    assert has_reason(early.gates['MATH-101.C1.QUIZ'], 'nouvelle tentative du quiz')
    assert early.chapters['MATH-101.C1'].quiz_retry_at == failed_at + hours(24)
    on_time = state_at(log, failed_at + hours(24))
    assert on_time.gates['MATH-101.C1.QUIZ'].ok and on_time.chapters['MATH-101.C1'].quiz_retry_at is None
    # a second consecutive failure: 72 h
    second = failed_at + hours(25)
    log.pass_quiz('MATH-101.C1', second, wrong=2)
    second_failed = second + timedelta(minutes=15)
    assert not state_at(log, second_failed + hours(71)).gates['MATH-101.C1.QUIZ'].ok
    assert state_at(log, second_failed + hours(72)).gates['MATH-101.C1.QUIZ'].ok
    assert state_at(log, second_failed + hours(72)).chapters['MATH-101.C1'].quiz_failures == 2


def test_exam_cooldowns_48_then_168_hours_and_remediation():
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    log.take('MATH-101.EXAM', moment, wrong=exam_wrong('Q09', 'Q10'), rubric=False, minutes=60)   # 84 %: refuse
    submitted = moment + hours(1)
    state = state_at(log, submitted + hours(47))
    module = state.modules['MATH-101']
    assert module.statut == 'refuse' and module.cooldown_until == submitted + hours(48)
    # C was under 75 % but every exercise of C was tried before: the bank is exhausted, waived
    assert module.remediation == {C: (0, 0)} and module.exhausted_skills == (C,)
    assert module.remediation_complete
    assert not state.gates['MATH-101.EXAM'].ok
    state = state_at(log, submitted + hours(48))
    assert state.gates['MATH-101.EXAM'].ok and state.modules['MATH-101'].statut == 'pret'
    second = submitted + hours(49)
    log.take('MATH-101.EXAM', second, wrong=['MATH-101.X.Q01/b', 'MATH-101.X.Q02/b', 'MATH-101.X.Q03/b'],
             rubric=True, minutes=60)
    second_submitted = second + hours(1)
    state = state_at(log, second_submitted + hours(167))
    module = state.modules['MATH-101']
    assert module.failures_since_valid == 2 and module.cooldown_until == second_submitted + hours(168)
    assert module.remediation[A] == (0, 0)
    assert state_at(log, second_submitted + hours(168)).gates['MATH-101.EXAM'].ok


def test_remediation_with_fresh_items_and_direct_exam():
    log = enrolled()
    state = state_at(log, T0 + hours(1))
    assert state.modules['MATH-101'].direct_exam_available and state.gates['MATH-101.EXAM'].ok
    t = T0 + day(1)
    log.take('MATH-101.EXAM', t, wrong=exam_wrong('Q01', 'Q02', 'Q03'), minutes=60)
    state = state_at(log, t + hours(3))
    module = state.modules['MATH-101']
    record = last(state, 'MATH-101.EXAM')
    assert record.direct is False and record.decision == 'refuse'
    assert not module.direct_exam_available
    # skill A has E01, E03, E05 (qcm), E06 (code): 4 fresh items, 3 required
    assert module.remediation == {A: (0, 3)}
    assert set(mastery.remediation_items(log.c, state, 'MATH-101')[A]) == {
        'MATH-101.C1.E01', 'MATH-101.C1.E03', 'MATH-101.C1.E05', 'MATH-101.C1.E06'}
    after = t + hours(60)
    gate = state_at(log, after).gates['MATH-101.EXAM']
    assert has_reason(gate, 'remédiation incomplète : MATH-101:a (0/3')
    assert has_reason(gate, 'module pas encore prêt')
    # a qcm needs one try, a code item a passing lab run
    log.exercise('MATH-101.C1.E05', after, 'incorrect')
    log.exercise('MATH-101.C1.E05', after + timedelta(minutes=1), 'correct')    # 2 tries: avec aide
    log.unaided(['MATH-101.C1.E01', 'MATH-101.C1.E06'], after + timedelta(minutes=2))
    state = state_at(log, after + hours(1))
    assert state.exercises['MATH-101.C1.E05'].outcome == 'reussi_avec_aide'
    assert state.modules['MATH-101'].remediation == {A: (2, 3)}
    log.unaided(['MATH-101.C1.E03'], after + hours(2))
    ready = log.make_ready('MATH-101', after + hours(3))
    state = state_at(log, ready)
    assert state.modules['MATH-101'].remediation == {A: (3, 3)}
    assert state.gates['MATH-101.EXAM'].ok, state.gates['MATH-101.EXAM'].reasons


def test_a_fresh_item_whose_solution_was_shown_never_blocks_the_retake():
    # M3: skill C under 75 % with two fresh items (E02, E04); E02's solution is revealed, so it can
    # only end reussi_apres_corrige: n counts the items that can still be done, never a dead one
    log = enrolled()
    t = T0 + day(1)
    log.take('MATH-101.EXAM', t, wrong=exam_wrong('Q09', 'Q10') + ['MATH-101.X.P1/a#a'], minutes=60)   # refuse
    state = state_at(log, t + hours(3))
    assert last(state, 'MATH-101.EXAM').decision == 'refuse'
    assert state.modules['MATH-101'].remediation == {C: (0, 2)}
    after = t + hours(3)
    log.exercise('MATH-101.C1.E02', after, 'incorrect')
    log.exercise('MATH-101.C1.E02', after + timedelta(minutes=1), 'incorrect')
    log.hint('MATH-101.C1.E02', 0, after + timedelta(minutes=2))
    log.hint('MATH-101.C1.E02', 1, after + timedelta(minutes=3))
    log.solution('MATH-101.C1.E02', after + timedelta(minutes=4))
    before_e04 = list(log.events)
    log.unaided(['MATH-101.C1.E04'], after + timedelta(minutes=5))
    log.exercise('MATH-101.C1.E02', after + day(4), 'correct')                          # reussi_apres_corrige
    ready = log.make_ready('MATH-101', after + day(5))
    for later in (day(10), day(100)):
        state = state_at(log, ready + later)
        assert state.exercises['MATH-101.C1.E02'].outcome == 'reussi_apres_corrige'
        assert state.modules['MATH-101'].remediation == {C: (1, 1)}
        assert mastery.remediation_items(log.c, state, 'MATH-101') == {}
        assert state.gates['MATH-101.EXAM'].ok, state.gates['MATH-101.EXAM'].reasons
    # while E04 is not done yet, it is the only item offered
    early = reduce(before_e04, log.c, after + timedelta(minutes=5))
    assert early.modules['MATH-101'].remediation == {C: (0, 1)}
    assert mastery.remediation_items(log.c, early, 'MATH-101') == {C: ('MATH-101.C1.E04',)}


def test_pret_needs_60_percent_of_exercise_questions():
    log = enrolled()
    for chapter in ('MATH-101.C1', 'MATH-101.C2'):
        log.pass_quiz(chapter, T0 + hours(1 if chapter.endswith('1') else 2))
    items = [item.id for chapter in log.c.modules['MATH-101'].chapitres for item in chapter.exercices]
    assert len(items) == 11
    log.unaided(items[:6], T0 + hours(3))
    state = state_at(log, T0 + hours(5))
    assert state.modules['MATH-101'].exercises_unaided == 6 and not state.modules['MATH-101'].pret
    log.unaided(items[6:7], T0 + hours(6))
    state = state_at(log, T0 + hours(7))
    assert state.modules['MATH-101'].exercises_unaided == 7 and state.modules['MATH-101'].pret
    assert state.modules['MATH-101'].statut == 'pret'


# =================================================================================================
# Exercises (§5.6)
# =================================================================================================

def test_exercise_cycle_rules():
    log = enrolled()
    item = 'MATH-101.C2.E01'
    t = T0 + hours(1)
    state = state_at(log, t)
    exercise = state.exercises[item]
    assert exercise.outcome == 'non_tente' and exercise.can_answer and not exercise.can_reveal_hint
    assert not exercise.can_reveal_solution
    log.exercise(item, t, 'incorrect', answer='3')
    log.exercise(item, t + timedelta(seconds=20), 'incorrect', answer='3')   # identical: not a try
    log.exercise(item, t + timedelta(seconds=40), 'vide', answer='')         # empty: not a try
    state = state_at(log, t + timedelta(seconds=50))
    exercise = state.exercises[item]
    assert exercise.tries == 1 and exercise.cycle_open and exercise.can_reveal_hint
    assert not exercise.can_abandon and not exercise.can_reveal_solution
    log.hint(item, 1, t + timedelta(minutes=1))         # hint 2 before hint 1: ignored
    log.hint(item, 0, t + timedelta(minutes=2))
    log.hint(item, 0, t + timedelta(minutes=2, seconds=30))   # twice: recorded once
    state = state_at(log, t + timedelta(minutes=2, seconds=40))
    assert state.exercises[item].hints_revealed == 1
    assert any('révélé avant' in w for w in state.warnings)
    log.hint(item, 1, t + timedelta(minutes=3))
    state = state_at(log, t + timedelta(minutes=4))
    exercise = state.exercises[item]
    assert exercise.hints_revealed == 2 and not exercise.can_reveal_hint
    assert not exercise.can_reveal_solution                 # one wrong try only
    assert not exercise.can_abandon                          # 4 minutes since the cycle opened
    assert state_at(log, t + timedelta(seconds=rules.ABANDON_MIN_S)).exercises[item].can_abandon
    log.exercise(item, t + timedelta(minutes=10), 'correct')
    state = state_at(log, t + timedelta(minutes=11))
    exercise = state.exercises[item]
    assert exercise.outcome == 'reussi_avec_aide' and not exercise.cycle_open and exercise.can_reveal_solution
    # a later cycle without help upgrades the displayed outcome
    log.exercise(item, t + day(1), 'correct')
    state = state_at(log, t + day(2))
    assert state.exercises[item].outcome == 'reussi_sans_aide' and state.exercises[item].cycle == 2


def test_exercise_more_than_three_tries_is_with_help():
    log = enrolled()
    item = 'MATH-101.C2.E02'
    t = T0 + hours(1)
    for k in range(3):
        log.exercise(item, t + timedelta(minutes=k), 'incorrect', answer=str(10 + k))
    log.exercise(item, t + timedelta(minutes=4), 'correct')
    assert state_at(log, t + hours(1)).exercises[item].outcome == 'reussi_avec_aide'
    item2 = 'MATH-101.C2.E03'
    for k in range(2):
        log.exercise(item2, t + timedelta(minutes=k), 'incorrect', answer=str(20 + k))
    log.exercise(item2, t + timedelta(minutes=4), 'correct')
    assert state_at(log, t + hours(1)).exercises[item2].outcome == 'reussi_sans_aide'


def test_code_exercise_tries_come_from_lab_runs():
    log = enrolled()
    t = T0 + hours(1)
    log.lab('MATH-101.C1.L01', t, 1, 3)
    log.lab('MATH-101.C1.L01', t + timedelta(minutes=1), 2, 3)
    log.exercise('MATH-101.C1.E06', t + timedelta(minutes=2), 'correct')      # typed answer: ignored
    state = state_at(log, t + timedelta(minutes=3))
    exercise = state.exercises['MATH-101.C1.E06']
    assert exercise.tries == 2 and exercise.cycle_open
    log.lab('MATH-101.C1.L01', t + timedelta(minutes=4), 3, 3)
    assert state_at(log, t + hours(1)).exercises['MATH-101.C1.E06'].outcome == 'reussi_sans_aide'


def test_learning_events_behind_closed_lessons_are_ignored_for_statuses_but_time_counts():
    log = enrolled()
    t = T0 + hours(1)
    log.study('MATH-102.C1', t)
    log.exercise('MATH-102.C1.E01', t, 'correct')
    log.time(t, 600, 'MATH-102')
    state = state_at(log, t + hours(1))
    assert state.chapters['MATH-102.C1'].sections_read == 0
    assert state.exercises['MATH-102.C1.E01'].outcome == 'non_tente'
    assert state.modules['MATH-102'].statut == 'verrouille' and state.modules['MATH-102'].time_s == 600
    assert not state.exercises['MATH-102.C1.E01'].can_answer


# =================================================================================================
# Attempts: lock, drafts, items, determinism
# =================================================================================================

def test_open_attempt_locks_everything_and_drafts_respect_the_deadline():
    log = enrolled()
    t = T0 + hours(1)
    attempt_id = log.start('MATH-101.C1.QUIZ', t, duree_min=20)
    item = first_paper_items(log, attempt_id)[0]
    log.save(attempt_id, t + timedelta(minutes=5), {(item, ''): '1'})
    log.save(attempt_id, t + timedelta(minutes=22), {(item, ''): '2'})       # within the 120 s grace
    log.save(attempt_id, t + timedelta(minutes=23), {(item, ''): '3'})       # too late: ignored
    state = state_at(log, t + timedelta(minutes=10))
    assert state.open_attempt is not None and not state.open_attempt.expired
    assert state.open_attempt.drafts == {(item, ''): '2'}
    assert state.open_attempt.last_saved == t + timedelta(minutes=22)
    assert state.open_attempt.paper.items[0].item_id == item and state.open_attempt.paper.content_hash
    assert all(not gate.ok for gate in state.gates.values())
    assert mastery.MSG_LOCKED in state.gates['MATH-101'].reasons
    assert mastery.MSG_ATTEMPT_OPEN in state.gates['MATH-101.C2.QUIZ'].reasons
    assert not state.exercises['MATH-101.C1.E01'].can_answer
    assert state_at(log, t + timedelta(minutes=22)).open_attempt.expired is False
    assert state_at(log, t + timedelta(minutes=22)).open_attempt.remaining_s == -120
    assert state_at(log, t + timedelta(minutes=22, seconds=1)).open_attempt.expired
    log.submit(attempt_id, t + timedelta(minutes=25), closed_by='delai')
    state = state_at(log, t + hours(1))
    assert state.open_attempt is None and state.gates['MATH-101'].ok


def test_a_hand_in_stamped_before_its_start_still_closes_the_attempt():
    # STORE-01: device B's clock is 45 min slow; its hand-in is stamped before the start made on
    # device A. The attempt must close (a second close would have the same deterministic id).
    log = enrolled()
    t = T0 + day(1)
    attempt_id = log.start('MATH-101.C1.QUIZ', t, duree_min=20)
    log.save(attempt_id, t - timedelta(minutes=30), {(first_paper_items(log, attempt_id)[0], ''): '1'})
    submitted = log.submit(attempt_id, t + timedelta(minutes=20))
    log.events[-1] = replace(submitted, ts=ev.utc_ts(t - timedelta(minutes=25)))      # device B's clock
    for events in (log.events, list(reversed(log.events))):
        state = reduce(events, log.c, t + day(2))
        assert state.open_attempt is None
        record = last(state, 'MATH-101.C1.QUIZ')
        assert record.decision == 'reussi' and record.submitted_at == t
        assert state.chapters['MATH-101.C1'].compris
        assert not any("sans début d'épreuve" in warning for warning in state.warnings)


def test_only_the_first_submission_counts():
    log = enrolled()
    t = T0 + hours(1)
    attempt_id = log.start('MATH-101.C1.QUIZ', t, duree_min=20)
    first = log.submit(attempt_id, t + timedelta(minutes=10), wrong=first_paper_items(log, attempt_id)[:3])
    # a second submission event can only exist with another id (same id = same event): forged copy
    second = ev.Event(event_id=uid(424242), user_id='default', ts=ev.utc_ts(t + timedelta(minutes=11)),
                      kind='attempt_submitted', module_id='MATH-101', ref_id=attempt_id, schema_v=ev.SCHEMA_V,
                      payload=dict(first.payload, parts=log.rows(attempt_id)))
    log.events.append(second)
    state = state_at(log, t + hours(1))
    assert last(state, 'MATH-101.C1.QUIZ').decision == 'echoue'
    assert any('seconde remise' in w for w in state.warnings)


def test_passing_releases_the_correction_and_items_become_corrige():
    log = enrolled()
    failed = log.pass_quiz('MATH-101.C1', T0 + hours(1), wrong=2)
    state = state_at(log, T0 + day(1))
    assert all(state.items[i].seen == 1 and not state.items[i].corrige for i in first_paper_items(log, failed))
    passed = log.pass_quiz('MATH-101.C1', T0 + day(2))
    state = state_at(log, T0 + day(3))
    record = last(state, 'MATH-101.C1.QUIZ')
    assert record.correction_released and record.attempt_id == passed
    assert all(state.items[i].corrige for i in first_paper_items(log, passed))
    assert not mastery.is_eligible(state, first_paper_items(log, passed)[0])
    assert mastery.item_state(state, 'MATH-101.C1.Q20').seen == 0


def test_corrige_never_goes_back_when_a_later_rubric_lowers_the_decision():
    # M5 / ASM-1: the ia rubric made the exam valide and released the keys; a humain grading then
    # refuses the ouverte part. The keys were shown: the items stay corrige, never drawn again.
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    attempt_id = log.start('MATH-101.EXAM', moment)
    log.submit(attempt_id, moment + hours(1), wrong=exam_wrong('Q09', 'Q10'))         # 84/92 auto
    log.open_rubric(attempt_id, moment + hours(2), True, source='ia')
    state = state_at(log, moment + hours(3))
    record = last(state, 'MATH-101.EXAM')
    assert record.decision == 'valide' and record.correction_released
    assert mastery.item_state(state, 'MATH-101.X.Q01/a').corrige
    log.open_rubric(attempt_id, moment + hours(4), False, source='humain')
    state = state_at(log, moment + hours(5))
    record = last(state, 'MATH-101.EXAM')
    assert record.decision == 'refuse' and record.correction_released
    paper = first_paper_items(log, attempt_id)
    assert all(mastery.item_state(state, item).corrige and not mastery.is_eligible(state, item) for item in paper)


def test_a_confirming_regrade_never_moves_the_validation_time():
    # M4: the same verdict graded again later (here by a named person) keeps V, so the delayed
    # re-evaluation and its debt are not postponed
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    attempt_id = log.take('MATH-101.EXAM', moment, wrong=exam_wrong('Q09', 'Q10'), minutes=60)   # 92 % with the rubric
    validated = state_at(log, moment + day(1)).modules['MATH-101'].validated_on
    assert validated == moment + hours(2)
    log.open_rubric(attempt_id, validated + day(34), True, source='humain')
    state = state_at(log, validated + day(36))
    module = state.modules['MATH-101']
    assert module.validated_on == validated and module.reeval_due == validated + day(21)
    assert any(debt.target_id == 'MATH-101.REEVAL' and debt.blocking for debt in state.debts)
    # a refusal followed by a new validation is a new V (the latest time the decision became final)
    log.open_rubric(attempt_id, validated + day(40), False, source='humain')       # 84 %: refuse
    assert state_at(log, validated + day(40) + hours(1)).modules['MATH-101'].validated_on is None
    log.open_rubric(attempt_id, validated + day(41), True, source='humain')
    assert state_at(log, validated + day(42)).modules['MATH-101'].validated_on == validated + day(41)


def test_quiz_bank_exhaustion_closes_the_gate():
    log = enrolled()
    log.pass_quiz('MATH-101.C1', T0 + hours(1))
    log.pass_quiz('MATH-101.C1', T0 + hours(2))           # a second pass, other items
    state = state_at(log, T0 + day(1))
    # 20 - 16 corrige = 4 eligible items: cannot fill 8 questions
    assert not mastery.quiz_possible(log.c, state, 'MATH-101.C1')
    assert has_reason(state.gates['MATH-101.C1.QUIZ'], 'banque épuisée : quiz MATH-101.C1')


def test_rappel_gate_needs_corrige_items_of_chapters_compris_7_days_ago():
    log = enrolled()
    passed = log.pass_quiz('MATH-101.C1', T0 + hours(1))
    compris_at = T0 + hours(1) + timedelta(minutes=15)
    assert not state_at(log, compris_at + day(7) - hours(1)).gates['RAPPEL'].ok
    state = state_at(log, compris_at + day(7))
    assert state.gates['RAPPEL'].ok
    candidates = mastery.rappel_candidates(log.c, state, compris_at + day(7))
    assert {item.id for item in candidates} == set(first_paper_items(log, passed))


def test_store_conditions_close_summative_gates_only():
    log = enrolled()
    state = state_at(log, T0 + hours(1), complete=False, durable=False)
    assert mastery.MSG_INCOMPLETE in state.gates['MATH-101.EXAM'].reasons
    assert mastery.MSG_NOT_DURABLE in state.gates['MATH-101.C1.QUIZ'].reasons
    assert state.gates['MATH-101'].ok and state.gates['MATH-101.C1.DIAG'].ok and state.gates['DIAG-MATH'].ok
    assert state.gates['PRJ-M01'].ok
    read_only = state_at(log, T0 + hours(1), writable=False)
    assert all(mastery.MSG_READ_ONLY in gate.reasons for gate in read_only.gates.values())
    assert not read_only.exercises['MATH-101.C1.E01'].can_answer
    assert (read_only.complete, read_only.durable, read_only.writable) == (True, True, False)


def test_code_exam_part_is_re_evaluated_from_lab_runs():
    c = build_curriculum()
    from dataclasses import replace as dc_replace

    from academy.engine.model import ExamSlot, Lab
    module = c.modules['MATH-101']
    slot = module.examen.slots[9]
    code_items = tuple(dc_replace(item, type='code', parts=(dc_replace(item.parts[0], type='code', lab='MATH-101.X.L01'),))
                       for item in slot.items)
    slots = module.examen.slots[:9] + (ExamSlot(slot.id, 'code', slot.niveau, slot.points, slot.competences, False,
                                                code_items),) + module.examen.slots[10:]
    examen = dc_replace(module.examen, slots=slots, labs=(Lab('MATH-101.X.L01', Path('.'), 'Énoncé.', ()),))
    modules = dict(c.modules)
    modules['MATH-101'] = dc_replace(module, examen=examen)
    c = dc_replace(c, modules=modules)
    log = Log(c)
    log.enrol()
    moment = log.make_ready('MATH-101', T0 + day(1))
    attempt_id = log.start('MATH-101.EXAM', moment)
    log.submit(attempt_id, moment + hours(1), statuses={'MATH-101.X.Q10/a': 'vide'})
    log.open_rubric(attempt_id, moment + hours(2), True)
    record = last(state_at(log, moment + hours(3)), 'MATH-101.EXAM')
    code_part = next(p for p in record.parts if p.type == 'code')
    assert code_part.status == 'vide' and record.pct_auto == pytest.approx(88 / 92 * 100)
    # a passing run inside the window (even recorded after the submission) makes it correct
    log.lab('MATH-101.X.L01', moment + timedelta(minutes=30), 3, 3)
    record = last(state_at(log, moment + hours(3)), 'MATH-101.EXAM')
    code_part = next(p for p in record.parts if p.type == 'code')
    assert code_part.status == 'correct' and code_part.frozen_status == 'vide'
    assert record.pct_auto == pytest.approx(100.0) and record.decision == 'valide'


def test_a_frozen_correct_code_part_without_a_run_is_not_trusted():
    c = build_curriculum()
    from dataclasses import replace as dc_replace
    module = c.modules['MATH-101']
    slot = module.examen.slots[9]
    from academy.engine.model import ExamSlot
    code_items = tuple(dc_replace(item, type='code', parts=(dc_replace(item.parts[0], type='code', lab='MATH-101.X.L01'),))
                       for item in slot.items)
    slots = module.examen.slots[:9] + (ExamSlot(slot.id, 'code', slot.niveau, slot.points, slot.competences, False,
                                                code_items),) + module.examen.slots[10:]
    modules = dict(c.modules)
    modules['MATH-101'] = dc_replace(module, examen=dc_replace(module.examen, slots=slots))
    log = Log(dc_replace(c, modules=modules))
    log.enrol()
    moment = log.make_ready('MATH-101', T0 + day(1))
    attempt_id = log.start('MATH-101.EXAM', moment)
    log.submit(attempt_id, moment + hours(1))
    log.lab('MATH-101.X.L01', moment + hours(3), 3, 3)          # after deadline + grace: outside the window
    state = state_at(log, moment + hours(4))
    code_part = next(p for p in last(state, 'MATH-101.EXAM').parts if p.type == 'code')
    assert code_part.frozen_status == 'correct' and code_part.status == 'incorrect' and code_part.awarded == 0
    assert any('sans exécution de lab réussie' in w for w in state.warnings)


def _with_extra_exercises(curriculum, n: int):
    """The catalogue with `n` exercise questions added to MATH-101.C2 (routine authoring, AUTHORING §6)."""
    from mastery_kit import _simple
    module = curriculum.modules['MATH-101']
    chapter = module.chapitres[1]
    extra = tuple(_simple(f'MATH-101.C2.E{7 + k:02d}', 'exercice', 2, (B,)) for k in range(n))
    changed = replace(module, chapitres=(module.chapitres[0], replace(chapter, exercices=chapter.exercices + extra)))
    return replace(curriculum, modules={**curriculum.modules, 'MATH-101': changed})


def _retake_at_the_ready_threshold(log: Log):
    """A refused direct exam, then remediation and `pret` at exactly 7/11 exercise questions, then a
    validating retake; returns the time after the retake."""
    log.take('MATH-101.EXAM', T0 + day(1), wrong=['MATH-101.X.P1/a'])           # D under 75 %: refuse
    t = T0 + day(4)
    log.unaided(['MATH-101.C2.E02', 'MATH-101.C2.E04', 'MATH-101.C1.E01', 'MATH-101.C1.E02', 'MATH-101.C1.E03',
                 'MATH-101.C1.E04', 'MATH-101.C2.E01'], t)
    for chapter in ('MATH-101.C1', 'MATH-101.C2'):
        log.study(chapter, t)
    log.pass_quiz('MATH-101.C1', t + hours(1))
    log.pass_quiz('MATH-101.C2', t + hours(2))
    log.take('MATH-101.EXAM', t + hours(3))
    return t + day(2)


def test_content_added_later_never_withdraws_a_past_validation():
    # M1: the gate of a past attempt is re-checked from the event history, not from today's item bank
    log = enrolled()
    now = _retake_at_the_ready_threshold(log)
    before = state_at(log, now)
    assert before.modules['MATH-101'].statut == 'valide'
    assert (before.modules['MATH-101'].exercises_unaided, before.modules['MATH-101'].exercises_total) == (7, 11)
    log.take('MATH-102.EXAM', T0 + day(10) - hours(6))                         # direct, validates MATH-102
    for extra in (1, 8):
        changed = _with_extra_exercises(log.c, extra)
        state = reduce(log.events, changed, now + day(4))
        record = last(state, 'MATH-101.EXAM')
        assert record.gate_ok and record.decision == 'valide', record.gate_reasons
        assert state.modules['MATH-101'].statut == 'valide' and state.modules['MATH-101'].failures_since_valid == 0
        assert state.modules['MATH-101'].validated_on == before.modules['MATH-101'].validated_on
        # no cascade on the dependent module
        assert last(state, 'MATH-102.EXAM').decision == 'valide' and state.modules['MATH-102'].statut == 'valide'


def test_a_special_exam_authored_later_never_withdraws_a_past_validation():
    log, validated = validated_log()
    log.take('MATH-102.EXAM', validated + day(32))           # direct, 32 days after MATH-101
    project = log.c.projects['PRJ-M01']
    fiche = build_curriculum(special=True)
    fiche = replace(fiche, projects={'PRJ-M01': replace(project, statut='fiche')})
    authored = build_curriculum(special=True)
    for curriculum in (fiche, authored):
        state = reduce(log.events, curriculum, validated + day(33))
        record = last(state, 'MATH-102.EXAM')
        assert record.gate_ok and record.decision == 'valide', record.gate_reasons
    # today's gate still names the debt
    state = reduce(log.events, authored, validated + day(33))
    assert any(debt.target_id == 'EXA-S1' and debt.blocking for debt in state.debts)


def test_a_rules_change_never_withdraws_a_past_validation(monkeypatch):
    # M2: the retake respected the 48 h cooldown of its rules version; v3 raises it to 72 h
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    log.take('MATH-101.EXAM', moment, wrong=exam_wrong('Q09', 'Q10'), rubric=False, minutes=60)   # refuse
    retake = moment + hours(1) + hours(60)
    log.take('MATH-101.EXAM', retake, minutes=60)
    now = retake + day(1)
    assert last(state_at(log, now), 'MATH-101.EXAM').decision == 'valide'
    monkeypatch.setattr(rules, 'RULES_VERSION', rules.RULES_VERSION + 1)
    monkeypatch.setattr(rules, 'EXAM_COOLDOWN_H', (72, 168))
    monkeypatch.setattr(rules, 'READY_EXERCISE_SHARE', 0.95)
    state = state_at(log, now)
    record = last(state, 'MATH-101.EXAM')
    assert record.gate_ok and record.decision == 'valide', record.gate_reasons
    assert state.modules['MATH-101'].statut == 'valide'
    # an attempt made under the current version is still re-checked with the current numbers
    log.pass_quiz('MATH-101.C1', now, wrong=3)
    log.pass_quiz('MATH-101.C1', now + hours(2))                         # 24 h cooldown not over
    assert last(state_at(log, now + day(1)), 'MATH-101.C1.QUIZ').decision == 'non_conforme'


def test_past_rules_version_keeps_a_valide_decision(monkeypatch):
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    attempt_id = log.start('MATH-101.EXAM', moment)
    log.submit(attempt_id, moment + hours(1), wrong=exam_wrong('Q01', 'Q02'), rules_version=1)
    log.open_rubric(attempt_id, moment + hours(2), True)
    assert last(state_at(log, moment + hours(3)), 'MATH-101.EXAM').decision == 'refuse'
    monkeypatch.setitem(rules.PAST_EXAM_THRESHOLDS, 1, (85.0, 80.0, 50.0))
    record = last(state_at(log, moment + hours(3)), 'MATH-101.EXAM')
    assert record.rules_version == 1 and record.decision == 'valide'


def test_events_are_deduplicated_and_order_independent():
    log, validated_on = validated_log()
    log.take('MATH-101.REEVAL', validated_on + day(21) + hours(1), wrong=['MATH-101.X.Q01/b', 'MATH-101.X.Q02/b'])
    log.exercise('MATH-101.C1.E01', validated_on + day(2), 'incorrect', tags=['calcul:signe'])
    moment = validated_on + day(40)
    reference = state_at(log, moment)
    shuffled = list(log.events) + list(log.events[:10])
    random.Random(7).shuffle(shuffled)
    again = reduce(shuffled, log.c, moment)
    assert again == reference
    assert reduce(log.events, log.c, moment) == reference


def test_error_stats_and_recurring_errors():
    log = enrolled()
    t = T0 + hours(1)
    for k, item in enumerate(('MATH-101.C1.E01', 'MATH-101.C1.E03', 'MATH-101.C2.E01')):
        log.exercise(item, t + day(k), 'incorrect', answer=f'-{k}', tags=['calcul:signe'])
    attempt_id = log.start('MATH-101.C1.QUIZ', t + day(3), duree_min=20)
    paper = first_paper_items(log, attempt_id)
    log.submit(attempt_id, t + day(3) + hours(1), wrong=paper[:2], tags={paper[0]: 'calcul:priorite'})
    log.error_tag(attempt_id, t + day(3) + hours(2), paper[1], 'calcul:signe')
    state = state_at(log, t + day(4))
    signe = state.errors['calcul:signe']
    assert signe.count == 4 and signe.count_recent == 4 and len(signe.examples) == rules.ERROR_EXAMPLES_MAX
    assert signe.examples[0]['source'] == 'quiz' and signe.examples[0]['item_id'] == paper[1]
    assert A in signe.skills and C in signe.skills
    assert state.errors['calcul:priorite'].count == 1
    assert mastery.notions_a_reviser(state)['erreurs'] == ('calcul:signe',)
    later = state_at(log, t + day(40))
    assert later.errors['calcul:signe'].count_recent == 0
    assert mastery.notions_a_reviser(later)['erreurs'] == ()


def test_diagnostics_time_tutor_and_week_modes():
    log = enrolled()
    t = T0 + hours(1)
    attempt_id = log.start('DIAG-MATH', t, duree_min=20)
    log.submit(attempt_id, t + hours(1), wrong=['DIAG-MATH.Q02'])
    diag = log.start('MATH-101.C1.DIAG', t + hours(2), duree_min=10)
    log.submit(diag, t + hours(3), blank=['MATH-101.C1.D02'])
    log.time(t, 1200, 'MATH-101')
    log.time(t, 300, None, activite='lecture')
    log.tutor(t + hours(4), 'MATH-101.C1', [A])
    log.week_mode(t, '2026-W03', 10)
    state = state_at(log, t + day(1))
    diagnostic = state.diagnostics['DIAG-MATH']
    assert diagnostic.done and diagnostic.answered == 2 and diagnostic.pct == pytest.approx(50.0)
    assert diagnostic.by_skill == {A: (1, 1), B: (0, 1)} and diagnostic.by_module == {'MATH-101': 50.0}
    assert last(state, 'DIAG-MATH').decision == 'informatif'
    assert state.chapters['MATH-101.C1'].diagnostic_pct == pytest.approx(50.0)
    assert state.modules['MATH-101'].time_s == 1200 and len(state.time_log) == 2
    assert state.tutor_notes[0]['a_retravailler'] == (A,)
    assert mastery.notions_a_reviser(state)['professeur'] == (A,)
    assert mastery.week_mode(state, T0.date() + day(7)) == 10
    assert mastery.week_mode(state, T0.date()) == 12
    assert state.enrolled_on == T0.date() and state.mode_hebdo == 12
    assert all(not skill.statut == 'validee' for skill in state.skills.values())


def test_content_hashes_flag_changed_content():
    log = enrolled()
    log.pass_quiz('MATH-101.C1', T0 + hours(1))
    state = state_at(log, T0 + day(1), content_hashes={'MATH-101.C1.QUIZ': 'ffffffffffffffff'})
    record = last(state, 'MATH-101.C1.QUIZ')
    assert record.content_changed and record.decision == 'reussi'
    state = state_at(log, T0 + day(1), content_hashes={'MATH-101.C1.QUIZ': '0123456789abcdef'})
    assert not last(state, 'MATH-101.C1.QUIZ').content_changed


def test_malformed_events_become_warnings():
    log = enrolled()
    broken = ev.Event(event_id=uid(77), user_id='default', ts='pas une date', kind='section_read',
                      module_id='MATH-101', ref_id='MATH-101.C1.S1', schema_v=ev.SCHEMA_V, payload={})
    odd = ev.Event(event_id=uid(78), user_id='default', ts=ev.utc_ts(T0 + hours(1)), kind='attempt_started',
                   module_id='MATH-101', ref_id='MATH-101.C1.QUIZ', schema_v=ev.SCHEMA_V, payload={'kind': 'quiz'})
    state = reduce(log.events + [broken, odd, 'pas un événement'], log.c, T0 + day(1))   # type: ignore[list-item]
    assert len(state.warnings) == 3 and state.open_attempt is None


def test_no_praise_words_in_messages():
    import academy.engine.mastery as module
    source = Path(module.__file__).read_text(encoding='utf-8').lower()
    for word in ('bravo', 'félicitations', 'excellent', 'parfait', 'génial', 'impressionnant', 'brillant'):
        assert word not in source


def test_public_bank_helpers_agree_with_the_gates():
    log, validated_on = validated_log()
    state = state_at(log, validated_on + day(22))
    validating = last(state, 'MATH-101.EXAM')
    served = {entry.item_id for entry in validating.paper}
    assert all(state.items[item_id].corrige for item_id in served)
    slot = log.c.modules['MATH-101'].examen.slots[0]
    candidates = mastery.slot_candidates(slot, state)
    assert [item.id for item in candidates] == [f'{slot.id}/{v}' for v in 'bcde']
    assert mastery.eligible_items(slot.items, state) == candidates
    assert mastery.exam_bank_gaps(log.c, state, 'MATH-101') == ()
    assert mastery.reeval_possible(log.c, state, 'MATH-101') == state.gates['MATH-101.REEVAL'].ok
    assert mastery.cumulative_scope(log.c, state) == ('MATH-101',)
    assert mastery.cumulative_possible(log.c, state)
    assert mastery.quiz_possible(log.c, state, 'MATH-102.C1')
    assert mastery.is_question_slot('MATH-101.X.Q10') and not mastery.is_question_slot('MATH-101.X.P1')
    assert mastery.cumulative_id(3) == 'CUM-T03' and mastery.cumulative_index('CUM-T03') == 3
    recent, older = mastery.cumulative_groups(log.c, state, 'CUM-T01')
    assert recent == ('MATH-101',) and older == ()
    debt = state.debts[0]
    assert mastery.describe_debt(debt).startswith('réévaluation de MATH-101 due depuis le ')
    assert mastery.best_outcome(['echoue', 'reussi_avec_aide', 'en_cours']) == 'reussi_avec_aide'
    assert mastery.best_outcome([]) == 'non_tente'


def test_quiz_paper_constraints():
    c = build_curriculum()
    pool = list(c.chapter('MATH-101.C1').quiz.pool)
    assert mastery.quiz_paper_possible(pool)
    assert not mastery.quiz_paper_possible(pool[:7])
    level1 = [replace(item, niveau=1) for item in pool]
    assert not mastery.quiz_paper_possible(level1)
    assert mastery.quiz_paper_possible(level1[:5] + pool[:3])


# =================================================================================================
# The fixture content tree
# =================================================================================================

@pytest.fixture(scope='module')
def fixture_curriculum():
    from academy.engine.content import load_curriculum
    return load_curriculum(FIXTURE_CONTENT, strict=True)


def test_fixture_tree_empty_state(fixture_curriculum, now):
    state = reduce([], fixture_curriculum, now)
    assert state.modules['MATH-101'].statut == 'disponible'
    assert state.modules['MATH-102'].statut == 'fiche' and state.modules['PRO-101'].statut == 'fiche'
    # the fixture quiz pool holds 6 items for 8 questions: "banque épuisée"
    assert has_reason(state.gates['MATH-101.C1.QUIZ'], 'banque épuisée : quiz MATH-101.C1')
    assert state.gates['MATH-101.EXAM'].ok and state.gates['DIAG-MATH'].ok
    assert state.projects['PRJ-M01'].statut == 'ouvert'
    assert state.exercises['MATH-101.C1.E05'].outcome == 'non_tente'


def test_fixture_tree_reading_and_lab_exam(fixture_curriculum, now):
    log = Log(fixture_curriculum)
    log.enrol(now - day(10))
    log.study('MATH-101.C1', now - day(9))
    state = reduce(log.events, fixture_curriculum, now)
    assert state.chapters['MATH-101.C1'].etudie and not state.chapters['MATH-101.C1'].compris
    attempt_id = log.start('MATH-101.EXAM', now - day(5), duree_min=120)
    paper = first_paper_items(log, attempt_id)
    code_item = next(i for i in paper if fixture_curriculum.item(i).type == 'code')
    log.submit(attempt_id, now - day(5) + hours(1), statuses={code_item: 'vide'})
    record = last(reduce(log.events, fixture_curriculum, now), 'MATH-101.EXAM')
    assert record.awaiting_rubric and record.decision in ('refuse', 'en_attente')
    log.lab('MATH-101.X.L01', now - day(5) + timedelta(minutes=30), 2, 2)
    record = last(reduce(log.events, fixture_curriculum, now), 'MATH-101.EXAM')
    assert next(p for p in record.parts if p.item_id == code_item).status == 'correct'
    assert record.pct_auto == pytest.approx(100.0) and record.decision == 'en_attente'


def test_fixture_tree_project_and_special_exam(fixture_curriculum, now):
    log = Log(fixture_curriculum)
    log.enrol(now - day(60))
    log.project('PRJ-M01', now - day(5), controles={'a': '250', 'b': 'écart-type empirique'})
    state = reduce(log.events, fixture_curriculum, now)
    project = state.projects['PRJ-M01']
    assert project.statut == 'rendu' and project.controles_total == 2 and project.controles['a'] == 'correct'
    assert all(d.target_id != 'EXA-S1' for d in state.debts)        # MATH-101 is not validated
