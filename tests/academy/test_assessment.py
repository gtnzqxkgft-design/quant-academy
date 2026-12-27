from __future__ import annotations

# Tests of engine/assessment.py (SPEC §5): deterministic draws, bank exhaustion, quiz constraints,
# RAPPEL, the attempt lifecycle (lock, deadline, late answers, annule), exercise gating (§5.6: hints,
# solution, abandon, code tries from lab_run), checkpoints, rubrics, defences and projects. The
# scenarios use the synthetic catalogue of mastery_kit (no file) and, for the content hash and the
# import check, the fixture content tree. Every state comes from engine/mastery.reduce.

import dataclasses
import itertools
import random
import re
from datetime import datetime, timedelta
from pathlib import Path

import pytest

import mastery_kit as kit
from academy.engine import assessment as asm
from academy.engine import content, grading, mastery, rules
from academy.engine.grading import LabRun
from academy.engine.mastery import ItemState
from academy.engine.model import QuizSpec
from academy.store import events as ev
from academy.store import store as store_module
from mastery_kit import EMPREINTE, T0, build_curriculum, day, enrolled, hours, uid

FIXTURE_CONTENT = Path(__file__).resolve().parent / 'fixtures' / 'content'
ENGINE_SOURCE = Path(__file__).resolve().parents[2] / 'academy' / 'engine' / 'assessment.py'
_IDS = itertools.count(500000)


def nid() -> str:
    return uid(next(_IDS))


def reduce(log: kit.Log, at: datetime, **kw: object) -> mastery.AcademyState:
    return mastery.reduce(log.events, log.c, at, **kw)   # type: ignore[arg-type]


def mark_corrige(state: mastery.AcademyState, item_ids: object) -> mastery.AcademyState:
    items = dict(state.items)
    for item_id in item_ids:   # type: ignore[attr-defined]
        items[item_id] = ItemState(item_id, 1, True, None)
    return dataclasses.replace(state, items=items)


def set_seen(state: mastery.AcademyState, seen: dict[str, int]) -> mastery.AcademyState:
    items = dict(state.items)
    for item_id, count in seen.items():
        items[item_id] = ItemState(item_id, count, False, None)
    return dataclasses.replace(state, items=items)


def full_answers(curriculum, paper, *, wrong: object = (), text: str = 'Mon raisonnement rédigé.'):
    """Every typed part of the paper answered with its key ('7' for the items in `wrong`)."""
    wrong = set(wrong)   # type: ignore[arg-type]
    answers = {}
    for entry in paper.items:
        item = curriculum.item(entry.item_id)
        for part in item.parts:
            if part.type == 'code':
                continue
            if part.type == 'ouverte':
                answers[(item.id, part.id)] = text
            elif item.id in wrong:
                answers[(item.id, part.id)] = '7'
            else:
                key = grading.key_answer(part)
                answers[(item.id, part.id)] = key if key is not None else '1'
    return answers


def engine_attempt(log: kit.Log, assessment_id: str, at: datetime, *, wrong: object = (), minutes: int = 10,
                   lab_runs: tuple = (), sans_aide: bool = True, closed_by: str = 'rendu'):
    """start_attempt -> save_answers -> submit_attempt through the engine; returns (attempt_id, submitted event)."""
    state = reduce(log, at)
    attempt_id = nid()
    log.events.append(asm.start_attempt(log.c, state, assessment_id, at, attempt_id=attempt_id))
    state = reduce(log, at + timedelta(minutes=1))
    paper = state.open_attempt.paper
    log.events.append(asm.save_answers(state, full_answers(log.c, paper, wrong=wrong), at + timedelta(minutes=1),
                                       event_id=nid()))
    state = reduce(log, at + timedelta(minutes=minutes))
    submitted = asm.submit_attempt(log.c, state, at + timedelta(minutes=minutes), closed_by=closed_by,
                                   sans_aide=sans_aide, lab_runs=lab_runs)
    log.events.append(submitted)
    return attempt_id, submitted


def rubric_all(log: kit.Log, attempt_id: str, at: datetime, ok: bool = True) -> None:
    state = reduce(log, at)
    record = next(r for r in state.attempts if r.attempt_id == attempt_id)
    grades = []
    for part in record.parts:
        if part.auto:
            continue
        criteria = next(p for p in log.c.item(part.item_id).parts if p.id == part.part_id).criteres
        grades.extend(asm.RubricGrade(part.item_id, part.part_id, k, ok) for k in range(len(criteria)))
    log.events.append(asm.grade_rubric(log.c, state, attempt_id, grades, source='ia',
                                       empreinte=asm.attempt_empreinte(record), now=at, event_id=nid()))


def fixture_curriculum():
    return content.load_curriculum(FIXTURE_CONTENT, strict=True)


# =================================================================================================
# GateError, shared types, hygiene
# =================================================================================================

def test_gate_error_reasons_and_message():
    single = asm.GateError('banque épuisée : quiz')
    assert single.reasons == ('banque épuisée : quiz',)
    assert str(single) == single.message == 'banque épuisée : quiz'
    several = asm.GateError(['a', 'b', ''])
    assert several.reasons == ('a', 'b')
    assert several.message == 'a ; b'
    assert asm.GateError([]).reasons and asm.GateError('').reasons


def test_shared_types_are_the_mastery_ones():
    # mastery owns the §5.7 types (it was written first); assessment re-exports them, never redefines them.
    for name in ('Gate', 'PaperItem', 'Paper', 'OpenAttempt', 'ExerciseState', 'assessment_kind'):
        assert getattr(asm, name) is getattr(mastery, name)
        assert name in asm.__all__
    assert asm.assessment_kind('MATH-101.C1.QUIZ') == 'quiz'
    assert asm.RubricGrade('i', '', 0, True).critere == 0
    assert asm.OralGrade(1, False).question == 1


def test_source_hygiene():
    source = ENGINE_SOURCE.read_text(encoding='utf-8')
    assert source.splitlines()[0] == 'from __future__ import annotations'
    for forbidden in ('import random', 'import secrets', 'uuid.uuid4', 'new_event_id(', 'datetime.now', 'utcnow',
                      'time.time', 'import streamlit', 'NotImplementedError', 'BaseException', 'except:', 'subprocess',
                      'importlib', 'runpy'):
        assert forbidden not in source, forbidden
    for builtin in ('eval', 'exec', 'compile', 'open'):          # builtins only (reeval, can_open are fine)
        assert re.search(rf'(?<![\w.]){builtin}\(', source) is None, builtin


def test_no_praise_words_in_messages():
    source = ENGINE_SOURCE.read_text(encoding='utf-8').lower()
    for word in ('bravo', 'félicitations', 'excellent', 'parfait', 'génial', 'impressionnant', 'brillant', 'super '):
        assert word not in source


# =================================================================================================
# can_open
# =================================================================================================

def test_can_open_returns_the_reducer_gate():
    log = enrolled()
    state = reduce(log, T0 + day(1))
    assert asm.can_open(state, 'MATH-101.C1.QUIZ') == state.gates['MATH-101.C1.QUIZ']
    assert asm.can_open(state, 'MATH-102.EXAM') == state.gates['MATH-102.EXAM']
    assert not asm.can_open(state, 'MATH-102.EXAM').ok


def test_can_open_unknown_and_not_due():
    log = enrolled()
    state = reduce(log, T0 + day(1))
    assert not asm.can_open(state, 'nimporte').ok
    assert 'évaluation inconnue' in asm.can_open(state, 'nimporte').reasons[0]
    later = asm.can_open(state, 'CUM-T09')
    assert not later.ok and 'pas encore dû' in later.reasons[0]
    empty = mastery.reduce([], build_curriculum(), T0)
    gate = asm.can_open(empty, 'CUM-T01')
    assert not gate.ok


# =================================================================================================
# Draw: determinism and the §5.2 rules
# =================================================================================================

@pytest.mark.parametrize('assessment_id', ['MATH-101.C1.QUIZ', 'MATH-101.EXAM', 'MATH-101.REEVAL',
                                           'MATH-101.C2.DIAG', 'DIAG-MATH'])
def test_draw_is_deterministic(assessment_id):
    log = enrolled()
    first = asm.draw_paper(log.c, reduce(log, T0 + day(1)), assessment_id)
    again = asm.draw_paper(log.c, reduce(log, T0 + day(3)), assessment_id)
    other_curriculum = asm.draw_paper(build_curriculum(), reduce(enrolled(), T0 + day(1)), assessment_id)
    assert first == again == other_curriculum
    assert first.attempt_no == 1
    assert len({entry.item_id for entry in first.items}) == len(first.items)
    assert len(first.content_hash) == rules.CONTENT_HASH_HEX_CHARS


def test_draw_depends_on_user_and_attempt_no():
    log = enrolled()
    state = reduce(log, T0 + day(1))
    papers = {user: asm.draw_paper(log.c, state, 'MATH-101.EXAM', user_id=user).items for user in ('a', 'b', 'c')}
    assert len(set(papers.values())) > 1
    # one exam attempt later: attempt_no 2 and items never seen first
    attempt = log.start('MATH-101.EXAM', T0 + day(1))
    log.submit(attempt, T0 + day(1) + hours(1), wrong=[i for _s, i, _p in log.papers[attempt][1]])
    state = reduce(log, T0 + day(2))
    second = asm.draw_paper(log.c, state, 'MATH-101.EXAM')
    assert second.attempt_no == 2
    served = {item_id for _s, item_id, _p in log.papers[attempt][1]}
    assert not served & {entry.item_id for entry in second.items}


def test_exam_paper_shape_and_points():
    log = enrolled()
    paper = asm.draw_paper(log.c, reduce(log, T0 + day(1)), 'MATH-101.EXAM')
    slots = log.c.modules['MATH-101'].examen.slots
    assert [entry.slot_id for entry in paper.items] == [slot.id for slot in slots]
    assert all(log.c.item(entry.item_id).slot_id == entry.slot_id for entry in paper.items)
    assert sum(entry.points for entry in paper.items) == 100
    assert paper.duree_min == 120 and paper.kind == 'examen' and paper.module_id == 'MATH-101'


def test_exam_slot_prefers_lowest_seen():
    log = enrolled()
    state = reduce(log, T0 + day(1))
    slot = log.c.modules['MATH-101'].examen.slots[0]
    seen = {item.id: 3 for item in slot.items}
    seen[slot.items[3].id] = 1
    paper = asm.draw_paper(log.c, set_seen(state, seen), 'MATH-101.EXAM')
    assert paper.items[0].item_id == slot.items[3].id


def test_exam_variant_differs_from_previous_paper():
    # Fixture slot X.Q01: items a1, a2 (variant a), b, c. After any first paper, the second paper
    # serves an item of another variant (an unseen item of another variant always exists).
    curriculum = fixture_curriculum()
    for user in ('u1', 'u2', 'u3', 'u4', 'u5', 'u6'):
        log = kit.Log(curriculum)
        log.enrol()
        state = reduce(log, T0 + day(1))
        first = asm.draw_paper(curriculum, state, 'MATH-101.EXAM', user_id=user)
        attempt = log.start('MATH-101.EXAM', T0 + day(1),
                            paper=[(e.slot_id, e.item_id, e.points) for e in first.items], duree_min=120)
        log.submit(attempt, T0 + day(1) + hours(1), blank=[e.item_id for e in first.items])
        state = reduce(log, T0 + day(4))
        second = asm.draw_paper(curriculum, state, 'MATH-101.EXAM', user_id=user)
        before = curriculum.item(first.items[0].item_id).question_id
        after = curriculum.item(second.items[0].item_id).question_id
        assert before != after, (user, first.items[0], second.items[0])


def test_reeval_paper_six_question_slots_in_slot_order():
    log = enrolled()
    paper = asm.draw_paper(log.c, reduce(log, T0 + day(1)), 'MATH-101.REEVAL')
    assert len(paper.items) == rules.REEVAL_QUESTIONS
    order = [slot.id for slot in log.c.modules['MATH-101'].examen.slots]
    assert all(mastery.is_question_slot(entry.slot_id) for entry in paper.items)
    assert [entry.slot_id for entry in paper.items] == sorted((e.slot_id for e in paper.items), key=order.index)
    assert paper.duree_min == rules.REEVAL_DURATION_MIN and paper.kind == 'reevaluation'


def test_reeval_draws_weak_skills_first_and_never_corrige():
    log = enrolled()
    attempt = log.validate('MATH-101', T0 + day(1))
    # second exam scenario: skill c (Q09, Q10) failed in the validating exam
    log2 = enrolled()
    moment = log2.make_ready('MATH-101', T0 + day(1))
    attempt2 = log2.take('MATH-101.EXAM', moment, minutes=60, wrong=['MATH-101.X.Q09/a', 'MATH-101.X.Q10/a'])
    state2 = reduce(log2, T0 + day(30))
    assert state2.modules['MATH-101'].statut in ('valide', 'a_consolider')
    assert state2.skills[kit.C].pct is not None and state2.skills[kit.C].pct < rules.REEVAL_PRIORITY_PCT
    paper = asm.draw_paper(log2.c, state2, 'MATH-101.REEVAL')
    slots = {entry.slot_id for entry in paper.items}
    assert {'MATH-101.X.Q09', 'MATH-101.X.Q10'} <= slots
    exam_items = {item_id for _s, item_id, _p in log2.papers[attempt2][1]}
    assert not exam_items & {entry.item_id for entry in paper.items}
    assert all(not mastery.item_state(state2, entry.item_id).corrige for entry in paper.items)
    state = reduce(log, T0 + day(30))
    plain = asm.draw_paper(log.c, state, 'MATH-101.REEVAL')
    assert not {item_id for _s, item_id, _p in log.papers[attempt][1]} & {e.item_id for e in plain.items}


def test_chapter_and_initial_diagnostic_papers():
    log = enrolled()
    state = reduce(log, T0 + day(1))
    diag = asm.draw_paper(log.c, state, 'MATH-101.C1.DIAG')
    chapter = log.c.chapter('MATH-101.C1')
    assert [e.item_id for e in diag.items] == [item.id for item in chapter.diagnostic]
    assert {e.slot_id for e in diag.items} == {'MATH-101.C1'}
    assert diag.duree_min == rules.CHAPTER_DIAGNOSTIC_DURATION_MIN
    initial = asm.draw_paper(log.c, state, 'DIAG-MATH')
    assert [e.item_id for e in initial.items] == ['DIAG-MATH.Q01', 'DIAG-MATH.Q02']
    assert initial.duree_min == 20 and initial.module_id is None


def test_draw_refuses_projects_and_unknown_ids():
    log = enrolled()
    state = reduce(log, T0 + day(1))
    for target in ('PRJ-M01', 'PRO-101.DOSSIER', 'pas-un-id', 'MATH-109.EXAM', 'MATH-101.C9.QUIZ',
                   'PRO-101.EXAM', 'MATH-103.EXAM', 'PRO-101.REEVAL'):
        with pytest.raises(asm.GateError):
            asm.draw_paper(log.c, state, target)


def test_content_hash_of_the_fixture_tree_and_fallback():
    curriculum = fixture_curriculum()
    log = kit.Log(curriculum)
    log.enrol()
    state = reduce(log, T0 + day(1))
    paper = asm.draw_paper(curriculum, state, 'MATH-101.EXAM')
    assert paper.content_hash == content.content_hash(curriculum, 'MATH-101.EXAM')
    # synthetic curriculum (no file): a hash of the drawn items as loaded, stable
    synthetic = enrolled()
    first = asm.draw_paper(synthetic.c, reduce(synthetic, T0 + day(1)), 'MATH-101.EXAM')
    assert first.content_hash == asm.paper_content_hash(synthetic.c, 'MATH-101.EXAM', first.items)
    int(first.content_hash, 16)


# =================================================================================================
# Summative papers never contain a corrige item; "banque épuisée"
# =================================================================================================

def test_passed_quiz_items_become_corrige_and_are_never_served_again():
    log = enrolled()
    attempt_id, submitted = engine_attempt(log, 'MATH-101.C1.QUIZ', T0 + hours(2))
    state = reduce(log, T0 + day(1))
    record = state.attempts[-1]
    assert record.attempt_id == attempt_id and record.decision == 'reussi' and record.correction_released
    served = {entry.item_id for entry in record.paper}
    assert all(mastery.item_state(state, item_id).corrige for item_id in served)
    second = asm.draw_paper(log.c, state, 'MATH-101.C1.QUIZ')
    assert second.attempt_no == 2
    assert not served & {entry.item_id for entry in second.items}


def test_failed_attempt_items_stay_eligible_but_seen():
    log = enrolled()
    engine_attempt(log, 'MATH-101.C1.QUIZ', T0 + hours(2),
                   wrong=[item.id for item in log.c.chapter('MATH-101.C1').quiz.pool])
    state = reduce(log, T0 + day(3))
    record = state.attempts[-1]
    assert record.decision == 'echoue' and not record.correction_released
    assert all(not mastery.item_state(state, e.item_id).corrige and mastery.item_state(state, e.item_id).seen == 1
               for e in record.paper)


def test_random_corrige_sets_never_reach_a_summative_paper_and_match_the_gates():
    log = enrolled()
    base = reduce(log, T0 + day(1))
    curriculum = log.c
    exam_items = [item.id for slot in curriculum.modules['MATH-101'].examen.slots for item in slot.items]
    quiz_items = [item.id for item in curriculum.chapter('MATH-101.C1').quiz.pool]
    rng = random.Random(20261215)
    for _round in range(60):
        share = rng.random()
        corrige = [item_id for item_id in exam_items + quiz_items if rng.random() < share]
        state = mark_corrige(base, corrige)
        checks = (
            ('MATH-101.EXAM', not mastery.exam_bank_gaps(curriculum, state, 'MATH-101')),
            ('MATH-101.REEVAL', mastery.reeval_possible(curriculum, state, 'MATH-101')),
            ('MATH-101.C1.QUIZ', mastery.quiz_possible(curriculum, state, 'MATH-101.C1')),
        )
        for assessment_id, possible in checks:
            try:
                paper = asm.draw_paper(curriculum, state, assessment_id)
            except asm.GateError as exc:
                assert not possible, (assessment_id, exc.reasons)
                assert all('banque épuisée' in reason for reason in exc.reasons)
                continue
            assert possible, assessment_id
            assert not set(corrige) & {entry.item_id for entry in paper.items}


def test_exam_bank_exhausted_names_the_slot():
    log = enrolled()
    state = reduce(log, T0 + day(1))
    slot = log.c.modules['MATH-101'].examen.slots[2]
    exhausted = mark_corrige(state, [item.id for item in slot.items])
    with pytest.raises(asm.GateError) as info:
        asm.draw_paper(log.c, exhausted, 'MATH-101.EXAM')
    assert info.value.reasons == (f'banque épuisée : {slot.id} — contenu à compléter',)


def test_quiz_bank_exhausted():
    log = enrolled()
    state = reduce(log, T0 + day(1))
    pool = log.c.chapter('MATH-101.C1').quiz.pool
    exhausted = mark_corrige(state, [item.id for item in pool[:13]])     # 7 eligible < 8
    with pytest.raises(asm.GateError, match='banque épuisée : quiz MATH-101.C1 — contenu à compléter'):
        asm.draw_paper(log.c, exhausted, 'MATH-101.C1.QUIZ')
    # fixture tree: a pool of 6 items for n_questions = 8
    curriculum = fixture_curriculum()
    flog = kit.Log(curriculum)
    flog.enrol()
    fstate = reduce(flog, T0 + day(1))
    with pytest.raises(asm.GateError, match='banque épuisée'):
        asm.draw_paper(curriculum, fstate, 'MATH-101.C1.QUIZ')
    with pytest.raises(asm.GateError, match='banque épuisée'):
        asm.start_attempt(curriculum, fstate, 'MATH-101.C1.QUIZ', T0 + day(1), attempt_id=nid())


def test_reeval_bank_exhausted():
    log = enrolled()
    state = reduce(log, T0 + day(1))
    slots = [slot for slot in log.c.modules['MATH-101'].examen.slots if mastery.is_question_slot(slot.id)]
    exhausted = mark_corrige(state, [item.id for slot in slots[:5] for item in slot.items])
    with pytest.raises(asm.GateError, match='banque épuisée : réévaluation de MATH-101'):
        asm.draw_paper(log.c, exhausted, 'MATH-101.REEVAL')
    almost = mark_corrige(state, [item.id for slot in slots[:4] for item in slot.items])
    paper = asm.draw_paper(log.c, almost, 'MATH-101.REEVAL')
    assert {e.slot_id for e in paper.items} == {slot.id for slot in slots[4:]}


# =================================================================================================
# Quiz constraints (§5.2)
# =================================================================================================

def _quiz_chapter(pool):
    chapter = build_curriculum().chapter('MATH-101.C1')
    return dataclasses.replace(chapter, quiz=QuizSpec(20, rules.QUIZ_QUESTIONS, tuple(pool)))


def _quiz_item(k: int, type_: str, niveau: int, skill: str):
    item_id = f'MATH-101.C1.Q{k:02d}'
    if type_ == 'qcm':
        from academy.engine.model import Choice
        part = kit._part('qcm', 1.0, niveau, (skill,), reponse=None, choix=(Choice('oui', True), Choice('non')))
        return kit._item(item_id, 'quiz', 'qcm', niveau, (skill,), (part,))
    return kit._item(item_id, 'quiz', 'nombre', niveau, (skill,), (kit._part('nombre', 1.0, niveau, (skill,)),))


def _check_quiz(items):
    assert len(items) == rules.QUIZ_QUESTIONS
    assert len({item.id for item in items}) == len(items)
    assert sum(1 for item in items if item.type in grading.CHOICE_TYPES) <= rules.QUIZ_MAX_QCM
    assert sum(1 for item in items if item.niveau >= 2) >= rules.QUIZ_MIN_LEVEL2


def test_quiz_at_most_three_qcm_and_three_level_two():
    # 10 qcm of level 2 come first by `seen`, 6 nombre of level 1: the draw still keeps <= 3 qcm.
    pool = [_quiz_item(k, 'qcm', 2, kit.A) for k in range(1, 11)] + [_quiz_item(k, 'nombre', 1, kit.C)
                                                                    for k in range(11, 17)]
    state = mastery.reduce([], build_curriculum(), T0)
    state = set_seen(state, {item.id: 1 for item in pool if item.type == 'nombre'})
    items = asm.draw_quiz_items(_quiz_chapter(pool), state, seed=('u', 'q', 1))
    _check_quiz(items)
    assert sum(1 for item in items if item.type == 'qcm') == 3
    # level >= 2 required: 2 nombre of level 2 and many of level 1, qcm of level 1
    pool2 = ([_quiz_item(k, 'nombre', 1, kit.A) for k in range(1, 11)] + [_quiz_item(k, 'nombre', 2, kit.C)
                                                                         for k in (11, 12)]
             + [_quiz_item(k, 'qcm', 2, kit.C) for k in (13,)])
    items2 = asm.draw_quiz_items(_quiz_chapter(pool2), mastery.reduce([], build_curriculum(), T0), seed=('u', 'q', 1))
    _check_quiz(items2)
    assert {'MATH-101.C1.Q11', 'MATH-101.C1.Q12', 'MATH-101.C1.Q13'} <= {item.id for item in items2}


def test_quiz_one_item_per_chapter_skill_first():
    # skill c has a single item, seen many times: it is still drawn (one item per chapter skill first)
    pool = [_quiz_item(k, 'nombre', 2, kit.A) for k in range(1, 15)] + [_quiz_item(15, 'nombre', 2, kit.C)]
    state = set_seen(mastery.reduce([], build_curriculum(), T0), {'MATH-101.C1.Q15': 9})
    items = asm.draw_quiz_items(_quiz_chapter(pool), state, seed=('u', 'q', 1))
    _check_quiz(items)
    assert 'MATH-101.C1.Q15' in {item.id for item in items}


def test_quiz_lowest_seen_then_seeded():
    pool = [_quiz_item(k, 'nombre', 2, kit.A if k % 2 else kit.C) for k in range(1, 21)]
    seen = {item.id: (0 if k < 10 else 2) for k, item in enumerate(pool)}
    state = set_seen(mastery.reduce([], build_curriculum(), T0), seen)
    items = asm.draw_quiz_items(_quiz_chapter(pool), state, seed=('u', 'q', 1))
    assert all(seen[item.id] == 0 for item in items)
    _check_quiz(items)
    others = {asm.draw_quiz_items(_quiz_chapter(pool), state, seed=(user, 'q', 1)) for user in 'vwxyz'}
    assert len(others | {items}) > 1                       # the seed breaks the ties between equal `seen`
    for other in others:
        _check_quiz(other)
        assert all(seen[item.id] == 0 for item in other)


def test_quiz_random_pools_match_quiz_paper_possible():
    rng = random.Random(7)
    base = mastery.reduce([], build_curriculum(), T0)
    for _round in range(300):
        size = rng.randint(4, 16)
        pool = [_quiz_item(k, rng.choice(('qcm', 'nombre')), rng.randint(1, 3), rng.choice((kit.A, kit.C)))
                for k in range(1, size + 1)]
        if _round % 2:                                         # value sets of fewer questions
            pool = [item for k in range(1, 3 + size // 3) for item in _value_sets(
                k, rng.randint(1, 4), rng.choice(('qcm', 'nombre')), rng.randint(1, 3), rng.choice((kit.A, kit.C)))]
        corrige = [item.id for item in pool if rng.random() < 0.2]
        state = mark_corrige(set_seen(base, {item.id: rng.randint(0, 3) for item in pool}), corrige)
        eligible = [item for item in pool if item.id not in corrige]
        items = asm.draw_quiz_items(_quiz_chapter(pool), state, seed=('u', 'q', _round))
        if mastery.quiz_paper_possible(eligible, rules.QUIZ_QUESTIONS):
            _check_quiz(items)
            assert not set(corrige) & {item.id for item in items}
        else:
            assert items == ()


def _value_sets(k: int, count: int, type_: str, niveau: int, skill: str):
    base = _quiz_item(k, type_, niveau, skill)
    return [dataclasses.replace(base, id=f'{base.id}/{jeu}', jeu=jeu) for jeu in range(1, count + 1)]


def test_quiz_asks_a_question_once_while_the_pool_allows_it():
    # 9 questions of 4 value sets each: 36 items, and never two sets of one question in a paper
    pool = [item for k in range(1, 10) for item in _value_sets(k, 4, 'qcm' if k <= 3 else 'nombre',
                                                               2 if k % 2 else 1, kit.A if k % 3 else kit.C)]
    state = mastery.reduce([], build_curriculum(), T0)
    # the sets of questions 1 to 8 were all seen, those of question 9 never: `seen` does not bring its sets twice
    state = set_seen(state, {item.id: 2 for item in pool if not item.id.startswith('MATH-101.C1.Q09')})
    for attempt in range(1, 40):
        items = asm.draw_quiz_items(_quiz_chapter(pool), state, seed=('u', 'q', attempt))
        _check_quiz(items)
        assert len({item.question_id for item in items}) == rules.QUIZ_QUESTIONS


def test_quiz_repeats_a_question_only_to_fill_the_paper():
    # 6 different questions only: all of them are asked, and two places go to other value sets
    pool = [item for k in range(1, 7) for item in _value_sets(k, 3, 'nombre', 2, kit.A if k % 2 else kit.C)]
    state = mastery.reduce([], build_curriculum(), T0)
    for attempt in range(1, 20):
        items = asm.draw_quiz_items(_quiz_chapter(pool), state, seed=('u', 'q', attempt))
        _check_quiz(items)
        assert len({item.question_id for item in items}) == 6
    # 9 questions, but the only ones of level 2 are two value sets of one question and one qcm: the level rule wins
    pool = ([item for k in range(1, 8) for item in _value_sets(k, 1, 'nombre', 1, kit.A)]
            + _value_sets(8, 2, 'nombre', 2, kit.C) + _value_sets(9, 1, 'qcm', 2, kit.C))
    _check_quiz(asm.draw_quiz_items(_quiz_chapter(pool), state, seed=('u', 'q', 1)))


# =================================================================================================
# RAPPEL
# =================================================================================================

def test_rappel_uses_only_corrige_quiz_items_of_chapters_compris_for_seven_days():
    log = enrolled()
    log.study('MATH-101.C1', T0 + hours(1))
    engine_attempt(log, 'MATH-101.C1.QUIZ', T0 + hours(2))
    early = reduce(log, T0 + day(5))
    assert not early.gates['RAPPEL'].ok
    with pytest.raises(asm.GateError, match='rappel impossible'):
        asm.draw_paper(log.c, early, 'RAPPEL')
    with pytest.raises(asm.GateError):
        asm.start_attempt(log.c, early, 'RAPPEL', T0 + day(5), attempt_id=nid())
    state = reduce(log, T0 + day(8))
    assert state.gates['RAPPEL'].ok
    paper = asm.draw_paper(log.c, state, 'RAPPEL')
    assert len(paper.items) == rules.RAPPEL_QUESTIONS
    assert paper.duree_min == rules.RAPPEL_DURATION_MIN and paper.module_id is None
    pool_ids = {item.id for item in log.c.chapter('MATH-101.C1').quiz.pool}
    for entry in paper.items:
        assert entry.item_id in pool_ids
        assert mastery.item_state(state, entry.item_id).corrige
        assert entry.slot_id == 'MATH-101.C1'
    assert paper == asm.draw_paper(log.c, reduce(log, T0 + day(9)), 'RAPPEL')
    started = asm.start_attempt(log.c, state, 'RAPPEL', T0 + day(8), attempt_id=nid())
    assert started.module_id is None and started.ref_id == 'RAPPEL'


def test_rappel_prefers_least_seen_corrige_items():
    log = enrolled()
    log.study('MATH-101.C1', T0 + hours(1))
    engine_attempt(log, 'MATH-101.C1.QUIZ', T0 + hours(2))
    state = reduce(log, T0 + day(8))
    candidates = mastery.rappel_candidates(log.c, state, T0 + day(8))
    heavy = {item.id: ItemState(item.id, 5, True, None) for item in candidates[:4]}
    state = dataclasses.replace(state, items={**state.items, **heavy})
    paper = asm.draw_paper(log.c, state, 'RAPPEL')
    drawn = {e.item_id for e in paper.items}
    assert len(candidates) == 8 and len(drawn) == rules.RAPPEL_QUESTIONS
    assert {item.id for item in candidates[4:]} <= drawn and len(set(heavy) & drawn) == 1


# =================================================================================================
# Cumulative exams
# =================================================================================================

def _two_validated_modules():
    log = enrolled()
    first = log.validate('MATH-101', T0 + day(1))
    second = log.validate('MATH-102', T0 + day(3))
    return log, (first, second)


def test_cumulative_paper_composition():
    log, attempts = _two_validated_modules()
    state = reduce(log, T0 + day(92))
    assert state.gates['CUM-T01'].ok
    paper = asm.draw_paper(log.c, state, 'CUM-T01')
    questions = [e for e in paper.items if mastery.is_question_slot(e.slot_id)]
    problems = [e for e in paper.items if not mastery.is_question_slot(e.slot_id)]
    assert len(questions) == rules.CUMULATIVE_QUESTIONS and len(problems) == rules.CUMULATIVE_PROBLEMS
    assert all(e.points == rules.CUMULATIVE_QUESTION_POINTS for e in questions)
    assert all(e.points == rules.CUMULATIVE_PROBLEM_POINTS for e in problems)
    assert paper.scope == ('MATH-101', 'MATH-102') and paper.module_id is None
    assert paper.duree_min == rules.CUMULATIVE_DURATION_MIN
    by_module = [sum(1 for e in questions if e.item_id.startswith(m)) for m in paper.scope]
    assert by_module == [10, 10]                                   # round-robin
    served = {item_id for attempt in attempts for _s, item_id, _p in log.papers[attempt][1]}
    assert not served & {e.item_id for e in paper.items}
    assert all(not mastery.item_state(state, e.item_id).corrige for e in paper.items)
    assert len({e.item_id for e in paper.items}) == len(paper.items)
    assert paper == asm.draw_paper(log.c, reduce(log, T0 + day(93)), 'CUM-T01')


def test_cumulative_recent_and_older_groups():
    log, _attempts = _two_validated_modules()
    state = reduce(log, T0 + day(200))
    boundary = mastery.cumulative_due(state.enrolled_on, 1)
    modules = dict(state.modules)
    modules['MATH-102'] = dataclasses.replace(modules['MATH-102'], validated_on=boundary + day(5))
    state = dataclasses.replace(state, modules=modules)
    assert mastery.cumulative_groups(log.c, state, 'CUM-T02') == (('MATH-102',), ('MATH-101',))
    paper = asm.draw_paper(log.c, state, 'CUM-T02')
    questions = [e for e in paper.items if mastery.is_question_slot(e.slot_id)]
    problems = [e for e in paper.items if not mastery.is_question_slot(e.slot_id)]
    assert sum(1 for e in questions if e.item_id.startswith('MATH-102')) == rules.CUMULATIVE_RECENT_QUESTIONS
    assert sum(1 for e in questions if e.item_id.startswith('MATH-101')) == 8
    assert all(e.item_id.startswith('MATH-102') for e in problems)
    # the older group nearly exhausted: the recent group completes the 20 questions
    older = [item.id for slot in log.c.modules['MATH-101'].examen.slots if mastery.is_question_slot(slot.id)
             for item in slot.items]
    thin = mark_corrige(state, older[3:])
    paper2 = asm.draw_paper(log.c, thin, 'CUM-T02')
    questions2 = [e for e in paper2.items if mastery.is_question_slot(e.slot_id)]
    assert len(questions2) == 20
    assert sum(1 for e in questions2 if e.item_id.startswith('MATH-101')) == len(
        [i for i in older[:3] if not mastery.item_state(state, i).corrige])
    # recent problems exhausted: the older module provides them
    recent_problems = [item.id for slot in log.c.modules['MATH-102'].examen.slots
                       if not mastery.is_question_slot(slot.id) for item in slot.items]
    paper3 = asm.draw_paper(log.c, mark_corrige(state, recent_problems), 'CUM-T02')
    assert all(e.item_id.startswith('MATH-101') for e in paper3.items if not mastery.is_question_slot(e.slot_id))


def test_cumulative_bank_exhausted_matches_cumulative_possible():
    log, _attempts = _two_validated_modules()
    base = reduce(log, T0 + day(92))
    every = [item.id for m in ('MATH-101', 'MATH-102') for slot in log.c.modules[m].examen.slots
             for item in slot.items]
    rng = random.Random(3)
    outcomes = set()
    for _round in range(40):
        keep = rng.randint(5, 40)
        eligible = set(rng.sample(every, keep))
        state = mark_corrige(base, [item_id for item_id in every if item_id not in eligible])
        possible = mastery.cumulative_possible(log.c, state)
        outcomes.add(possible)
        try:
            paper = asm.draw_paper(log.c, state, 'CUM-T01')
        except asm.GateError as exc:
            assert not possible
            assert exc.reasons == ('banque épuisée : CUM-T01 — contenu à compléter',)
            continue
        assert possible
        assert {e.item_id for e in paper.items} <= eligible
    assert outcomes == {True, False}


# =================================================================================================
# start_attempt
# =================================================================================================

def test_start_attempt_builds_a_valid_event():
    log = enrolled()
    state = reduce(log, T0 + day(1))
    attempt_id = nid()
    event = asm.start_attempt(log.c, state, 'MATH-101.C1.QUIZ', T0 + day(1), attempt_id=attempt_id)
    paper = asm.draw_paper(log.c, state, 'MATH-101.C1.QUIZ')
    assert event.event_id == attempt_id and event.kind == 'attempt_started'
    assert event.ref_id == 'MATH-101.C1.QUIZ' and event.module_id == 'MATH-101'
    payload = event.payload
    assert payload['paper'] == [{'slot_id': e.slot_id, 'item_id': e.item_id, 'points': e.points} for e in paper.items]
    assert ev.parse_ts(payload['deadline']) - ev.parse_ts(payload['started_at']) == timedelta(minutes=20)
    assert payload['rules_version'] == rules.RULES_VERSION and payload['direct'] is False
    log.events.append(event)
    after = reduce(log, T0 + day(1) + hours(0.1))
    assert after.open_attempt is not None and after.open_attempt.paper.items == paper.items
    assert after.open_attempt.gate_ok


def test_start_attempt_refuses_closed_gates_and_bad_ids():
    log = enrolled()
    state = reduce(log, T0 + day(1))
    with pytest.raises(asm.GateError) as info:
        asm.start_attempt(log.c, state, 'MATH-102.EXAM', T0 + day(1), attempt_id=nid())
    assert info.value.reasons == state.gates['MATH-102.EXAM'].reasons
    for target in ('PRJ-M01', 'PRO-101.DOSSIER', 'inconnu'):
        with pytest.raises(asm.GateError):
            asm.start_attempt(log.c, state, target, T0 + day(1), attempt_id=nid())
    with pytest.raises(asm.GateError, match='identifiant de tentative'):
        asm.start_attempt(log.c, state, 'MATH-101.C1.QUIZ', T0 + day(1), attempt_id='pas-un-uuid')


def test_start_attempt_store_conditions():
    log = enrolled()
    not_durable = reduce(log, T0 + day(1), durable=False)
    with pytest.raises(asm.GateError) as info:
        asm.start_attempt(log.c, not_durable, 'MATH-101.C1.QUIZ', T0 + day(1), attempt_id=nid())
    assert mastery.MSG_NOT_DURABLE in info.value.reasons
    with pytest.raises(asm.GateError):
        asm.start_attempt(log.c, reduce(log, T0 + day(1), complete=False), 'MATH-101.EXAM', T0 + day(1),
                          attempt_id=nid())
    # a chapter diagnostic is not summative: durable storage is not required
    event = asm.start_attempt(log.c, not_durable, 'MATH-101.C1.DIAG', T0 + day(1), attempt_id=nid())
    assert event.payload['kind'] == 'diagnostic_chapitre'
    read_only = reduce(log, T0 + day(1), writable=False)
    with pytest.raises(asm.GateError, match='lecture seule'):
        asm.start_attempt(log.c, read_only, 'MATH-101.C1.DIAG', T0 + day(1), attempt_id=nid())


def test_direct_exam_flag():
    log = enrolled()
    state = reduce(log, T0 + day(1))
    assert not state.modules['MATH-101'].pret and state.modules['MATH-101'].direct_exam_available
    event = asm.start_attempt(log.c, state, 'MATH-101.EXAM', T0 + day(1), attempt_id=nid())
    assert event.payload['direct'] is True                     # the module is not pret: this is the direct exam
    with pytest.raises(asm.GateError, match='examen direct'):
        asm.start_attempt(log.c, state, 'MATH-101.C1.QUIZ', T0 + day(1), attempt_id=nid(), direct=True)
    ready = enrolled()
    moment = ready.make_ready('MATH-101', T0 + day(1))
    state = reduce(ready, moment)
    assert state.modules['MATH-101'].pret
    assert asm.start_attempt(ready.c, state, 'MATH-101.EXAM', moment, attempt_id=nid()).payload['direct'] is False
    assert asm.start_attempt(ready.c, state, 'MATH-101.EXAM', moment, attempt_id=nid(),
                             direct=True).payload['direct'] is True
    # once an exam was taken, the direct exam is no longer available
    taken = ready.take('MATH-101.EXAM', moment, minutes=60)
    later = reduce(ready, moment + day(30))
    assert taken and not later.modules['MATH-101'].direct_exam_available
    with pytest.raises(asm.GateError):
        asm.start_attempt(ready.c, later, 'MATH-101.EXAM', moment + day(30), attempt_id=nid(), direct=True)


# =================================================================================================
# The lock (§5.4)
# =================================================================================================

def test_lock_refuses_everything_else_while_an_attempt_is_open():
    log = enrolled()
    log.start('MATH-101.C1.QUIZ', T0 + day(1), duree_min=20)
    log.project('PRJ-M01', T0 + hours(5))
    state = reduce(log, T0 + day(1) + hours(0.1))
    moment = T0 + day(1) + hours(0.1)
    assert state.open_attempt is not None
    calls = [
        lambda: asm.answer_exercise(log.c, state, 'MATH-101.C1.E01', {'': '1'}, moment, event_id=nid()),
        lambda: asm.reveal_hint(log.c, state, 'MATH-101.C1.E01', 0, moment, event_id=nid()),
        lambda: asm.reveal_solution(log.c, state, 'MATH-101.C1.E01', moment, event_id=nid()),
        lambda: asm.answer_checkpoint(log.c, state, 'MATH-101.C1.P1', '2', moment, event_id=nid()),
        lambda: asm.update_project(log.c, state, 'PRJ-M01', moment, statut='en_cours', controles={}, liens=[],
                                   note='', event_id=nid()),
        lambda: asm.grade_oral(log.c, state, 'PRJ-M01', [asm.OralGrade(k, True) for k in range(3)], source='ia',
                               now=moment, event_id=nid()),
        lambda: asm.grade_rubric(log.c, state, 'PRJ-M01', [asm.RubricGrade('', '', k, True) for k in range(3)],
                                 source='ia', empreinte=EMPREINTE, now=moment, event_id=nid()),
    ]
    for call in calls:
        with pytest.raises(asm.GateError) as info:
            call()
        assert mastery.MSG_LOCKED in info.value.reasons
    for target in ('MATH-101.C2.QUIZ', 'MATH-101.C1.QUIZ', 'MATH-101.EXAM', 'MATH-101.C1.DIAG'):
        with pytest.raises(asm.GateError) as info:
            asm.start_attempt(log.c, state, target, moment, attempt_id=nid())
        assert mastery.MSG_ATTEMPT_OPEN in info.value.reasons


# =================================================================================================
# save_answers, submit_attempt: deadline, late answers, annule
# =================================================================================================

def _open_quiz(log: kit.Log, at: datetime):
    state = reduce(log, at)
    attempt_id = nid()
    log.events.append(asm.start_attempt(log.c, state, 'MATH-101.C1.QUIZ', at, attempt_id=attempt_id))
    return attempt_id


def test_save_answers_keeps_changed_values_on_the_paper_only():
    log = enrolled()
    start = T0 + day(1)
    attempt_id = _open_quiz(log, start)
    state = reduce(log, start + timedelta(minutes=1))
    paper = state.open_attempt.paper
    first, second = paper.items[0].item_id, paper.items[1].item_id
    event = asm.save_answers(state, {(first, ''): '1', (second, ''): '', ('MATH-101.C2.Q01', ''): '1',
                                     (first, 'Z'): '1'}, start + timedelta(minutes=1), event_id=nid())
    assert event.ref_id == attempt_id and event.module_id == 'MATH-101'
    assert event.payload['answers'] == [{'item_id': first, 'part': '', 'raw': '1'}]
    log.events.append(event)
    state = reduce(log, start + timedelta(minutes=2))
    unchanged = asm.save_answers(state, {(first, ''): '1'}, start + timedelta(minutes=2), event_id=nid())
    assert unchanged.payload['answers'] == []
    changed = asm.save_answers(state, {(first, ''): '2', (second, ''): [0, 2]}, start + timedelta(minutes=2),
                               event_id=nid())
    assert changed.payload['answers'] == [{'item_id': first, 'part': '', 'raw': '2'},
                                          {'item_id': second, 'part': '', 'raw': [0, 2]}]
    for bad in ({(first, ''): {'x': 1}}, {(first, ''): 'a\x00b'}, {(first, ''): 'x' * (rules.STORED_ANSWER_MAX_CHARS + 1)},
                {(first, ''): [True]}):
        with pytest.raises(asm.GateError):
            asm.save_answers(state, bad, start + timedelta(minutes=2), event_id=nid())


def test_save_answers_without_attempt_or_after_the_deadline():
    log = enrolled()
    with pytest.raises(asm.GateError, match='aucune épreuve en cours'):
        asm.save_answers(reduce(log, T0 + day(1)), {}, T0 + day(1), event_id=nid())
    start = T0 + day(1)
    _open_quiz(log, start)
    deadline = start + timedelta(minutes=20)
    state = reduce(log, deadline)
    item_id = state.open_attempt.paper.items[0].item_id
    ok = asm.save_answers(state, {(item_id, ''): '1'}, deadline + timedelta(seconds=rules.DEADLINE_GRACE_S),
                          event_id=nid())
    assert ok.payload['answers']
    with pytest.raises(asm.GateError, match='délai dépassé'):
        asm.save_answers(state, {(item_id, ''): '1'}, deadline + timedelta(seconds=rules.DEADLINE_GRACE_S + 1),
                         event_id=nid())
    with pytest.raises(asm.GateError, match='lecture seule'):
        asm.save_answers(reduce(log, deadline, writable=False), {(item_id, ''): '1'}, deadline, event_id=nid())


def test_submit_grades_the_drafts_and_freezes_the_copy():
    log = enrolled()
    start = T0 + day(1)
    attempt_id = _open_quiz(log, start)
    state = reduce(log, start + timedelta(minutes=1))
    items = [e.item_id for e in state.open_attempt.paper.items]
    answers = {(item_id, ''): '1' for item_id in items[:6]}
    answers[(items[6], '')] = '7'                       # wrong; items[7] left empty
    log.events.append(asm.save_answers(state, answers, start + timedelta(minutes=1), event_id=nid()))
    state = reduce(log, start + timedelta(minutes=5))
    event = asm.submit_attempt(log.c, state, start + timedelta(minutes=5), closed_by='rendu', sans_aide=True)
    assert event.event_id == ev.submission_event_id(attempt_id) and event.ref_id == attempt_id
    payload = event.payload
    assert payload['closed_by'] == 'rendu' and payload['tardif'] == [] and payload['duration_s'] == 300
    statuses = [row['status'] for row in payload['parts']]
    assert statuses == ['correct'] * 6 + ['incorrect', 'vide']
    assert [row['raw'] for row in payload['parts']] == ['1'] * 6 + ['7', '']
    assert all(row['cle'] for row in payload['parts'])
    assert all(row['competences'] for row in payload['parts'])
    assert sum(row['awarded'] for row in payload['parts']) == 6
    log.events.append(event)
    after = reduce(log, start + timedelta(minutes=6))
    record = after.attempts[-1]
    assert after.open_attempt is None
    assert record.decision == 'echoue' and record.pct_auto == pytest.approx(75.0) and record.conforme


def test_submit_on_time_grades_the_late_answers_given_with_it():
    log = enrolled()
    start = T0 + day(1)
    _open_quiz(log, start)
    state = reduce(log, start + timedelta(minutes=3))
    late = {(e.item_id, ''): '1' for e in state.open_attempt.paper.items}
    event = asm.submit_attempt(log.c, state, start + timedelta(minutes=3), closed_by='rendu', sans_aide=True,
                               late_answers=late)
    assert event.payload['tardif'] == []
    assert all(row['status'] == 'correct' for row in event.payload['parts'])
    log.events.append(event)
    assert reduce(log, start + timedelta(minutes=4)).attempts[-1].decision == 'reussi'


def test_submit_after_the_deadline_closes_as_delai_and_stores_late_values():
    log = enrolled()
    start = T0 + day(1)
    _open_quiz(log, start)
    state = reduce(log, start + timedelta(minutes=1))
    items = [e.item_id for e in state.open_attempt.paper.items]
    log.events.append(asm.save_answers(state, {(items[0], ''): '1', (items[1], ''): '1'},
                                       start + timedelta(minutes=1), event_id=nid()))
    late_time = start + timedelta(minutes=20, seconds=rules.DEADLINE_GRACE_S + 30)
    state = reduce(log, late_time)
    assert state.open_attempt.expired
    late = {(items[0], ''): '1', (items[2], ''): '1', (items[3], ''): '9'}
    event = asm.submit_attempt(log.c, state, late_time, closed_by='rendu', sans_aide=True, late_answers=late)
    payload = event.payload
    assert payload['closed_by'] == 'delai'
    assert payload['tardif'] == [{'item_id': items[2], 'part': '', 'raw': '1'},
                                 {'item_id': items[3], 'part': '', 'raw': '9'}]
    assert [row['status'] for row in payload['parts']] == ['correct', 'correct'] + ['vide'] * 6
    log.events.append(event)
    record = reduce(log, late_time + timedelta(minutes=1)).attempts[-1]
    assert record.closed_by == 'delai' and record.conforme and record.late_answers == 2
    assert record.decision == 'echoue'


def test_copy_size_limits_and_late_values_never_block_the_submission():
    log = enrolled()
    start = T0 + day(1)
    state = reduce(log, start)
    log.events.append(asm.start_attempt(log.c, state, 'MATH-101.EXAM', start, attempt_id=nid()))
    state = reduce(log, start + timedelta(minutes=1))
    parts = [(e.item_id, part.id) for e in state.open_attempt.paper.items for part in log.c.item(e.item_id).parts]
    big = '€' * rules.STORED_ANSWER_MAX_CHARS                  # 18 000 bytes
    with pytest.raises(asm.GateError, match='copie trop longue'):
        asm.save_answers(state, {key: big for key in parts[:3]}, start + timedelta(minutes=1), event_id=nid())
    log.events.append(asm.save_answers(state, {key: big for key in parts[:2]}, start + timedelta(minutes=1),
                                       event_id=nid()))
    on_time = reduce(log, start + timedelta(minutes=2))
    with pytest.raises(asm.GateError, match='copie trop longue'):
        asm.submit_attempt(log.c, on_time, start + timedelta(minutes=2), closed_by='rendu', sans_aide=True,
                           late_answers={parts[2]: big})
    with pytest.raises(asm.GateError):
        asm.submit_attempt(log.c, on_time, start + timedelta(minutes=2), closed_by='rendu', sans_aide=True,
                           late_answers={parts[2]: {'pas': 'lisible'}})
    late_time = start + timedelta(minutes=120, seconds=rules.DEADLINE_GRACE_S + 1)
    expired = reduce(log, late_time)
    late = {parts[2]: big, parts[3]: big, parts[4]: big, parts[5]: {'pas': 'lisible'}}
    event = asm.submit_attempt(log.c, expired, late_time, closed_by='rendu', sans_aide=True, late_answers=late)
    assert event.payload['closed_by'] == 'delai'
    assert [entry['raw'] for entry in event.payload['tardif']] == ['€' * rules.TARDIF_KEPT_CHARS] * 3
    assert len(ev.event_json(event).encode('utf-8')) <= rules.MAX_EVENT_BYTES


def test_delai_and_annule_rules():
    log = enrolled()
    start = T0 + day(1)
    _open_quiz(log, start)
    state = reduce(log, start + timedelta(minutes=5))
    with pytest.raises(asm.GateError, match='délai'):
        asm.submit_attempt(log.c, state, start + timedelta(minutes=5), closed_by='delai', sans_aide=True)
    with pytest.raises(asm.GateError, match='annulation impossible'):
        asm.submit_attempt(log.c, state, start + timedelta(minutes=5), closed_by='annule', sans_aide=True)
    with pytest.raises(asm.GateError):
        asm.submit_attempt(log.c, state, start + timedelta(minutes=5), closed_by='ferme', sans_aide=True)  # type: ignore[arg-type]
    between = start + timedelta(minutes=21)                     # after the deadline, within the grace
    late_state = reduce(log, between)
    assert asm.submit_attempt(log.c, late_state, between, closed_by='delai', sans_aide=True).payload['closed_by'] == 'delai'
    abandon = asm.submit_attempt(log.c, state, start + timedelta(minutes=5), closed_by='abandon', sans_aide=True)
    assert abandon.payload['closed_by'] == 'abandon'
    log.events.append(abandon)
    record = reduce(log, start + timedelta(minutes=6)).attempts[-1]
    assert record.decision == 'non_conforme' and not record.conforme
    with pytest.raises(asm.GateError, match='aucune épreuve en cours'):
        asm.submit_attempt(log.c, reduce(log, start + timedelta(minutes=6)), start + timedelta(minutes=6),
                           closed_by='rendu', sans_aide=True)


def test_item_removed_from_the_content_closes_the_copy_as_annule():
    log = enrolled()
    start = T0 + day(1)
    _open_quiz(log, start)
    state = reduce(log, start + timedelta(minutes=2))
    removed = state.open_attempt.paper.items[3].item_id
    chapter = log.c.chapter('MATH-101.C1')
    new_chapter = dataclasses.replace(chapter, quiz=dataclasses.replace(
        chapter.quiz, pool=tuple(item for item in chapter.quiz.pool if item.id != removed)))
    module = log.c.modules['MATH-101']
    new_module = dataclasses.replace(module, chapitres=(new_chapter,) + module.chapitres[1:])
    changed = dataclasses.replace(log.c, modules={**log.c.modules, 'MATH-101': new_module})
    changed_state = mastery.reduce(log.events, changed, start + timedelta(minutes=2))
    event = asm.submit_attempt(changed, changed_state, start + timedelta(minutes=2), closed_by='rendu', sans_aide=True)
    assert event.payload['closed_by'] == 'annule'
    assert removed not in {row['item_id'] for row in event.payload['parts']}
    public = asm.public_paper(changed, changed_state.open_attempt.paper)
    assert [item is None for _entry, item in public].count(True) == 1


def test_sans_aide_false_is_non_conforme():
    log = enrolled()
    _attempt, event = engine_attempt(log, 'MATH-101.C1.QUIZ', T0 + day(1), sans_aide=False)
    assert event.payload['sans_aide'] is False
    assert reduce(log, T0 + day(2)).attempts[-1].decision == 'non_conforme'


def test_exam_pipeline_with_rubric_validates_the_module():
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    attempt_id, submitted = engine_attempt(log, 'MATH-101.EXAM', moment, minutes=60)
    rows = submitted.payload['parts']
    assert len(rows) == 16 and sum(row['points'] for row in rows) == pytest.approx(100.0)
    assert [row['status'] for row in rows].count('en_attente') == 1
    state = reduce(log, moment + hours(2))
    record = state.attempts[-1]
    assert record.decision == 'en_attente' and record.awaiting_rubric and not record.correction_released
    rubric_all(log, attempt_id, moment + hours(3))
    state = reduce(log, moment + hours(4))
    record = state.attempts[-1]
    assert record.decision == 'valide' and record.correction_released
    assert state.modules['MATH-101'].statut == 'valide'
    assert all(mastery.item_state(state, e.item_id).corrige for e in record.paper)


def test_cumulative_points_are_scaled_on_the_copy():
    log, _attempts = _two_validated_modules()
    _attempt, event = engine_attempt(log, 'CUM-T01', T0 + day(92), minutes=60)
    rows = event.payload['parts']
    by_item: dict[str, float] = {}
    for row in rows:
        by_item[row['item_id']] = by_item.get(row['item_id'], 0.0) + row['points']
    questions = [p for i, p in by_item.items() if '.X.Q' in i]
    problems = [p for i, p in by_item.items() if '.X.P' in i]
    assert questions == [pytest.approx(3.0)] * 20 and problems == [pytest.approx(20.0)] * 2
    assert all(row['awarded'] <= row['points'] + 1e-9 for row in rows)


def test_fixture_exam_copy_passes_the_import_check():
    curriculum = fixture_curriculum()
    log = kit.Log(curriculum)
    log.enrol()
    start = T0 + day(1)
    state = reduce(log, start)
    assert state.gates['MATH-101.EXAM'].ok
    log.lab('MATH-101.X.L01', start + timedelta(minutes=30), 3, 3)
    runs = (LabRun(log.events[-1].event_id, 'MATH-101.X.L01', 3, 3, start + timedelta(minutes=30), 'a' * 64),)
    attempt_id, submitted = engine_attempt(log, 'MATH-101.EXAM', start, minutes=60, lab_runs=runs)
    payload = submitted.payload
    assert payload['content_hash'] == content.content_hash(curriculum, 'MATH-101.EXAM')
    statuses = {(row['item_id'], row['part']): row['status'] for row in payload['parts']}
    assert statuses[('MATH-101.X.Q02/a', '')] == 'correct'
    assert [row['raw'] for row in payload['parts'] if row['type'] == 'code'] == [None]
    assert statuses[('MATH-101.X.P1/a', 'c')] == 'en_attente'
    assert all(status in ('correct', 'en_attente') for status in statuses.values())
    assert store_module.verify_submission(curriculum, submitted) is None
    forged_rows = [dict(row) for row in payload['parts']]
    forged_rows[0]['status'] = 'incorrect'
    forged_rows[0]['awarded'] = 0.0
    forged = ev.new_event('attempt_submitted', payload={**payload, 'parts': forged_rows},
                          now=start + timedelta(minutes=60), event_id=submitted.event_id,
                          module_id=submitted.module_id, ref_id=attempt_id)
    assert store_module.verify_submission(curriculum, forged) == f'copie modifiée : {attempt_id}'
    state = reduce(log, start + hours(2))
    assert state.attempts[-1].pct_auto == pytest.approx(100.0)
    rubric_all(log, attempt_id, start + hours(3))
    assert reduce(log, start + hours(4)).attempts[-1].decision == 'valide'


def test_code_part_without_run_is_vide():
    curriculum = fixture_curriculum()
    log = kit.Log(curriculum)
    log.enrol()
    _attempt, submitted = engine_attempt(log, 'MATH-101.EXAM', T0 + day(1), minutes=30)
    code_rows = [row for row in submitted.payload['parts'] if row['type'] == 'code']
    assert [row['status'] for row in code_rows] == ['vide']
    # a run outside the window does not count either
    early = (LabRun(nid(), 'MATH-101.X.L01', 3, 3, T0, 'a' * 64),)
    log2 = kit.Log(curriculum)
    log2.enrol()
    _attempt2, submitted2 = engine_attempt(log2, 'MATH-101.EXAM', T0 + day(1), minutes=30, lab_runs=early)
    assert [row['status'] for row in submitted2.payload['parts'] if row['type'] == 'code'] == ['vide']


def test_paper_gaps_and_public_paper():
    curriculum = fixture_curriculum()
    log = kit.Log(curriculum)
    log.enrol()
    start = T0 + day(1)
    log.events.append(asm.start_attempt(curriculum, reduce(log, start), 'MATH-101.EXAM', start, attempt_id=nid()))
    state = reduce(log, start + timedelta(minutes=1))
    attempt = state.open_attempt
    gaps = asm.paper_gaps(curriculum, attempt)
    q01 = attempt.paper.items[0].item_id
    assert (q01, '', 'vide') in gaps and ('MATH-101.X.P1/a', 'a', 'vide') in gaps
    assert not any(item_id == 'MATH-101.X.Q02/a' for item_id, _p, _s in gaps)          # code part
    assert not any(part == 'c' for _i, part, _s in gaps)                               # ouverte part
    gaps2 = asm.paper_gaps(curriculum, attempt, {(q01, ''): 'n importe quoi ['})
    assert (q01, '', 'invalide') in gaps2
    for entry, item in asm.public_paper(curriculum, attempt.paper):
        assert item is not None and item.solution == '' and item.indices == ()
        assert all(part.reponse is None and not part.criteres and part.solution == '' for part in item.parts)
    order = asm.option_order(attempt.attempt_id, q01, 4)
    assert sorted(order) == [0, 1, 2, 3] and order == asm.option_order(attempt.attempt_id, q01, 4)


# =================================================================================================
# Rubrics and defences
# =================================================================================================

def _exam_awaiting_rubric():
    log = enrolled()
    moment = log.make_ready('MATH-101', T0 + day(1))
    attempt_id, _event = engine_attempt(log, 'MATH-101.EXAM', moment, minutes=60)
    state = reduce(log, moment + hours(2))
    record = next(r for r in state.attempts if r.attempt_id == attempt_id)
    return log, state, record, moment + hours(2)


def test_attempt_empreinte_covers_the_open_answers():
    _log, _state, record, _moment = _exam_awaiting_rubric()
    opened = asm.open_answers(record)
    assert opened == [{'item_id': p.item_id, 'part': p.part_id, 'raw': 'Mon raisonnement rédigé.'}
                      for p in record.parts if not p.auto]
    empreinte = asm.attempt_empreinte(record)
    assert len(empreinte) == rules.EMPREINTE_HEX_CHARS and int(empreinte, 16) >= 0
    assert empreinte == asm.answers_empreinte(opened)
    assert asm.answers_empreinte([{'raw': 'a', 'item_id': 'x'}]) == asm.answers_empreinte([{'item_id': 'x', 'raw': 'a'}])


def test_grade_rubric_checks_criteria_and_empreinte():
    log, state, record, moment = _exam_awaiting_rubric()
    open_part = next(p for p in record.parts if not p.auto)
    good = [asm.RubricGrade(open_part.item_id, open_part.part_id, k, True) for k in range(2)]
    empreinte = asm.attempt_empreinte(record)
    event = asm.grade_rubric(log.c, state, record.attempt_id, good, source='ia', empreinte=empreinte, now=moment,
                             event_id=nid(), commentaire='Raisonnement complet.')
    assert event.kind == 'rubric_graded' and event.ref_id == record.attempt_id
    assert event.payload['grades'] == [{'item_id': open_part.item_id, 'part': open_part.part_id, 'critere': k,
                                        'ok': True} for k in range(2)]
    bad_cases = [
        (good, 'ia', '0' * 12, '', 'empreinte'),
        (good[:1], 'ia', empreinte, '', 'chaque critère'),
        (good + good[:1], 'ia', empreinte, '', 'deux fois'),
        ([asm.RubricGrade(open_part.item_id, open_part.part_id, 2, True)] + good, 'ia', empreinte, '', 'hors grille'),
        ([asm.RubricGrade(record.parts[0].item_id, record.parts[0].part_id, 0, True)], 'ia', empreinte, '',
         'sans critère'),
        ([], 'ia', empreinte, '', 'aucun critère'),
        (good, 'humain', empreinte, '', 'correcteur'),
        (good, 'robot', empreinte, '', 'source'),
    ]
    for grades, source, emp, correcteur, message in bad_cases:
        with pytest.raises(asm.GateError, match=message):
            asm.grade_rubric(log.c, state, record.attempt_id, grades, source=source,   # type: ignore[arg-type]
                             empreinte=emp, now=moment, event_id=nid(), correcteur=correcteur)
    human = asm.grade_rubric(log.c, state, record.attempt_id, good, source='humain', empreinte=empreinte, now=moment,
                             event_id=nid(), correcteur='Mme Durand')
    assert human.payload['correcteur'] == 'Mme Durand'
    with pytest.raises(asm.GateError, match='copie inconnue'):
        asm.grade_rubric(log.c, state, nid(), good, source='ia', empreinte=empreinte, now=moment, event_id=nid())
    with pytest.raises(asm.GateError, match='lecture seule'):
        asm.grade_rubric(log.c, reduce(log, moment, writable=False), record.attempt_id, good, source='ia',
                         empreinte=empreinte, now=moment, event_id=nid())
    log.events.append(event)
    assert reduce(log, moment + hours(1)).attempts[-1].decision == 'valide'


def test_grade_rubric_refuses_a_copy_without_open_answers():
    log = enrolled()
    attempt_id, _event = engine_attempt(log, 'MATH-101.C1.QUIZ', T0 + day(1))
    state = reduce(log, T0 + day(2))
    with pytest.raises(asm.GateError, match='aucune réponse rédigée'):
        asm.grade_rubric(log.c, state, attempt_id, [asm.RubricGrade('MATH-101.C1.Q01', '', 0, True)], source='ia',
                         empreinte=EMPREINTE, now=T0 + day(2), event_id=nid())


def test_project_rendu_rubric_and_defence():
    log = enrolled()
    moment = T0 + day(2)
    state = reduce(log, moment)
    assert state.gates['PRJ-M01'].ok
    with pytest.raises(asm.GateError, match='rendu impossible'):
        asm.update_project(log.c, state, 'PRJ-M01', moment, statut='rendu', controles={'a': '250'}, liens=[' '],
                           note='', event_id=nid())
    with pytest.raises(asm.GateError, match='contrôle inconnu'):
        asm.update_project(log.c, state, 'PRJ-M01', moment, statut='rendu', controles={'z': '1'},
                           liens=['https://exemple.org/depot'], note='', event_id=nid())
    with pytest.raises(asm.GateError, match='statut'):
        asm.update_project(log.c, state, 'PRJ-M01', moment, statut='valide', controles={},   # type: ignore[arg-type]
                           liens=[], note='', event_id=nid())
    draft = asm.update_project(log.c, state, 'PRJ-M01', moment, statut='en_cours', controles={}, liens=[],
                               note='Début.', event_id=nid())
    assert 'empreinte' not in draft.payload
    rendu = asm.update_project(log.c, state, 'PRJ-M01', moment, statut='rendu', controles={'a': '250'},
                               liens=['https://exemple.org/depot'], note='', event_id=nid())
    assert rendu.module_id is None and rendu.ref_id == 'PRJ-M01'
    empreinte = rendu.payload['empreinte']
    assert len(empreinte) == rules.EMPREINTE_HEX_CHARS
    again = asm.update_project(log.c, state, 'PRJ-M01', moment + hours(1), statut='rendu', controles={'a': '250'},
                               liens=['https://exemple.org/depot'], note='', event_id=nid())
    assert again.payload['empreinte'] != empreinte                      # every rendu has its own empreinte
    # grading before any rendu is refused
    with pytest.raises(asm.GateError, match="pas de rendu"):
        asm.grade_oral(log.c, state, 'PRJ-M01', [asm.OralGrade(k, True) for k in range(3)], source='ia', now=moment,
                       event_id=nid())
    log.events.extend([draft, rendu])
    state = reduce(log, moment + hours(2))
    project = state.projects['PRJ-M01']
    assert project.statut == 'rendu' and project.empreinte == empreinte
    grades = [asm.RubricGrade('', '', k, True) for k in range(3)]
    with pytest.raises(asm.GateError, match='chaque critère'):
        asm.grade_rubric(log.c, state, 'PRJ-M01', grades[:2], source='ia', empreinte=empreinte, now=moment + hours(2),
                         event_id=nid())
    with pytest.raises(asm.GateError, match='empreinte'):
        asm.grade_rubric(log.c, state, 'PRJ-M01', grades, source='ia', empreinte='1' * 12, now=moment + hours(2),
                         event_id=nid())
    rubric = asm.grade_rubric(log.c, state, 'PRJ-M01', grades, source='ia', empreinte=empreinte,
                              now=moment + hours(2), event_id=nid())
    with pytest.raises(asm.GateError, match='soutenance incomplète'):
        asm.grade_oral(log.c, state, 'PRJ-M01', [asm.OralGrade(0, True), asm.OralGrade(1, True)], source='ia',
                       now=moment + hours(2), event_id=nid())
    with pytest.raises(asm.GateError, match='deux fois'):
        asm.grade_oral(log.c, state, 'PRJ-M01', [asm.OralGrade(0, True)] * 3, source='ia', now=moment + hours(2),
                       event_id=nid())
    with pytest.raises(asm.GateError, match='hors liste'):
        asm.grade_oral(log.c, state, 'PRJ-M01', [asm.OralGrade(k, True) for k in range(4)], source='ia',
                       now=moment + hours(2), event_id=nid())
    with pytest.raises(asm.GateError, match='source'):
        asm.grade_oral(log.c, state, 'PRJ-M01', [asm.OralGrade(k, True) for k in range(3)],
                       source='auto_evaluation', now=moment + hours(2), event_id=nid())   # type: ignore[arg-type]
    oral = asm.grade_oral(log.c, state, 'PRJ-M01', [asm.OralGrade(k, True) for k in range(3)], source='ia',
                          now=moment + hours(2), event_id=nid())
    assert oral.payload['empreinte'] == empreinte
    log.events.extend([rubric, oral])
    state = reduce(log, moment + hours(3))
    assert state.projects['PRJ-M01'].statut == 'valide', state.projects['PRJ-M01'].reasons
    with pytest.raises(asm.GateError, match='validé'):
        asm.update_project(log.c, state, 'PRJ-M01', moment + hours(3), statut='rendu', controles={'a': '250'},
                           liens=['https://exemple.org/depot'], note='', event_id=nid())


def test_dossier_defence_needs_every_question():
    log = enrolled()
    log.project('PRO-101.DOSSIER', T0 + day(1))
    state = reduce(log, T0 + day(2))
    assert state.projects['PRO-101.DOSSIER'].empreinte == EMPREINTE
    with pytest.raises(asm.GateError, match='soutenance incomplète'):
        asm.grade_oral(log.c, state, 'PRO-101.DOSSIER', [asm.OralGrade(k, True) for k in range(3)], source='ia',
                       now=T0 + day(2), event_id=nid())
    event = asm.grade_oral(log.c, state, 'PRO-101.DOSSIER', [asm.OralGrade(k, k != 2) for k in range(5)],
                           source='humain', now=T0 + day(2), event_id=nid(), correcteur='Jury')
    assert event.module_id == 'PRO-101' and event.payload['empreinte'] == EMPREINTE
    rubric = asm.grade_rubric(log.c, state, 'PRO-101.DOSSIER', [asm.RubricGrade('', '', k, True) for k in range(4)],
                              source='ia', empreinte=EMPREINTE, now=T0 + day(2), event_id=nid())
    assert rubric.module_id == 'PRO-101'
    with pytest.raises(asm.GateError, match='contrôle inconnu'):
        asm.update_project(log.c, state, 'PRO-101.DOSSIER', T0 + day(2), statut='rendu', controles={'a': '1'},
                           liens=['x'], note='', event_id=nid())
    for target in ('PRJ-09', 'MATH-101.DOSSIER'):
        with pytest.raises(asm.GateError):
            asm.grade_oral(log.c, state, target, [asm.OralGrade(0, True)], source='ia', now=T0 + day(2),
                           event_id=nid())


def test_dossier_and_practical_exam_need_a_complete_durable_store():
    # M7 (DECISIONS 4): a dossier validates its module and EXA-S1/EXA-A1 are exams: closed, like an
    # exam, on a store that is not complete and durable
    curriculum = build_curriculum()
    project = curriculum.projects['PRJ-M01']
    practical = dataclasses.replace(project, id='EXA-S1', type='examen_pratique')
    curriculum = dataclasses.replace(curriculum, projects={'PRJ-M01': project, 'EXA-S1': practical})
    log = kit.Log(curriculum)
    log.enrol()
    log.validate('MATH-101', T0 + day(1))
    log.project('PRO-101.DOSSIER', T0 + day(3))
    log.project('EXA-S1', T0 + day(3))
    log.project('PRJ-M01', T0 + day(3))
    for flags, message in (({'durable': False}, mastery.MSG_NOT_DURABLE), ({'complete': False}, mastery.MSG_INCOMPLETE)):
        state = reduce(log, T0 + day(4), **flags)
        for target in ('PRO-101.DOSSIER', 'EXA-S1'):
            assert not state.gates[target].ok and message in state.gates[target].reasons
            with pytest.raises(asm.GateError, match=re.escape(message.split(' :')[0])):
                asm.grade_rubric(curriculum, state, target, [asm.RubricGrade('', '', k, True) for k in range(4 if target.endswith('DOSSIER') else 3)],
                                 source='ia', empreinte=EMPREINTE, now=T0 + day(4), event_id=nid())
            with pytest.raises(asm.GateError, match=re.escape(message.split(' :')[0])):
                asm.grade_oral(curriculum, state, target, [asm.OralGrade(k, True) for k in range(5 if target.endswith('DOSSIER') else 3)],
                               source='ia', now=T0 + day(4), event_id=nid())
            with pytest.raises(asm.GateError):
                asm.update_project(curriculum, state, target, T0 + day(4), statut='rendu', controles={},
                                   liens=['https://exemple.org/depot'], note='', event_id=nid())
        # a mini-project is built while studying: only `writable` is needed
        assert state.gates['PRJ-M01'].ok
        asm.grade_rubric(curriculum, state, 'PRJ-M01', [asm.RubricGrade('', '', k, True) for k in range(3)],
                         source='ia', empreinte=EMPREINTE, now=T0 + day(4), event_id=nid())
    state = reduce(log, T0 + day(4))
    assert state.gates['PRO-101.DOSSIER'].ok and state.gates['EXA-S1'].ok
    asm.grade_oral(curriculum, state, 'EXA-S1', [asm.OralGrade(k, True) for k in range(3)], source='ia',
                   now=T0 + day(4), event_id=nid())


# =================================================================================================
# Exercises (§5.6)
# =================================================================================================

def _exercise_state(log: kit.Log, at: datetime, item_id: str) -> mastery.ExerciseState:
    return reduce(log, at).exercises[item_id]


def test_answer_exercise_refuses_exam_quiz_and_diagnostic_items():
    log = enrolled()
    state = reduce(log, T0 + day(1))
    for item_id in ('MATH-101.X.Q07/a', 'MATH-101.C1.Q03', 'MATH-101.C1.D01', 'DIAG-MATH.Q01', 'MATH-101.C1.E99'):
        with pytest.raises(asm.GateError):
            asm.answer_exercise(log.c, state, item_id, {'': '1'}, T0 + day(1), event_id=nid())
        with pytest.raises(asm.GateError):
            asm.reveal_solution(log.c, state, item_id, T0 + day(1), event_id=nid())
        with pytest.raises(asm.GateError):
            asm.reveal_hint(log.c, state, item_id, 0, T0 + day(1), event_id=nid())
    with pytest.raises(asm.GateError, match="n'est pas un exercice"):
        asm.reveal_solution(log.c, state, 'MATH-101.X.Q07/a', T0 + day(1), event_id=nid())


def test_exercises_of_a_closed_module_are_refused():
    log = enrolled()
    state = reduce(log, T0 + day(1))
    assert not state.gates['MATH-102'].ok
    with pytest.raises(asm.GateError) as info:
        asm.answer_exercise(log.c, state, 'MATH-102.C1.E01', {'': '1'}, T0 + day(1), event_id=nid())
    assert info.value.reasons == state.gates['MATH-102'].reasons
    with pytest.raises(asm.GateError):
        asm.answer_checkpoint(log.c, state, 'MATH-102.C1.P1', '2', T0 + day(1), event_id=nid())
    with pytest.raises(asm.GateError, match='lecture seule'):
        asm.answer_exercise(log.c, reduce(log, T0 + day(1), writable=False), 'MATH-101.C1.E01', {'': '1'},
                            T0 + day(1), event_id=nid())


def test_answer_exercise_tries_and_events():
    log = enrolled()
    moment = T0 + day(1)
    state = reduce(log, moment)
    result, event = asm.answer_exercise(log.c, state, 'MATH-101.C1.E01', {'': ''}, moment, event_id=nid())
    assert event is None and result.status == 'vide'
    result, event = asm.answer_exercise(log.c, state, 'MATH-101.C1.E01', {'': None}, moment, event_id=nid())
    assert event is None
    result, event = asm.answer_exercise(log.c, state, 'MATH-101.C1.E01', {'': [True]}, moment, event_id=nid())
    assert event is None and result.status == 'invalide'
    result, event = asm.answer_exercise(log.c, state, 'MATH-101.C1.E01', {'': '7'}, moment, event_id=nid())
    assert result.status == 'incorrect' and event is not None
    assert event.kind == 'exercise_answered' and event.module_id == 'MATH-101' and event.ref_id == 'MATH-101.C1.E01'
    assert event.payload == {'answers': {'': '7'}, 'status': 'incorrect', 'awarded': 0.0, 'points': 1.0,
                             'error_tags': []}
    log.events.append(event)
    es = _exercise_state(log, moment + timedelta(minutes=1), 'MATH-101.C1.E01')
    assert es.cycle_open and es.tries == 1 and es.wrong_tries == 1
    # an identical resubmission is returned (the state does not keep the previous try); the reducer ignores it
    _result, same = asm.answer_exercise(log.c, reduce(log, moment + timedelta(minutes=1)), 'MATH-101.C1.E01',
                                        {'': '7'}, moment + timedelta(minutes=1), event_id=nid())
    log.events.append(same)
    assert _exercise_state(log, moment + timedelta(minutes=2), 'MATH-101.C1.E01').tries == 1
    with pytest.raises(asm.GateError, match='réponse'):
        asm.answer_exercise(log.c, state, 'MATH-101.C1.E01', {'': 'a\x00'}, moment, event_id=nid())
    qcm, qcm_event = asm.answer_exercise(log.c, state, 'MATH-101.C1.E05', {'': [0]}, moment, event_id=nid())
    assert qcm.status == 'correct' and qcm_event.payload['answers'] == {'': [0]}


def _with_two_part_problem(curriculum):
    """The catalogue with MATH-101.C1.E01 turned into a probleme with two typed parts a and b (key 1)."""
    module = curriculum.modules['MATH-101']
    chapter = module.chapitres[0]
    old = chapter.exercices[0]
    parts = tuple(kit._part('nombre', 1.0, 1, old.competences, pid=pid) for pid in ('a', 'b'))
    problem = dataclasses.replace(old, type='probleme', points=2.0, parts=parts)
    changed = dataclasses.replace(chapter, exercices=(problem,) + chapter.exercices[1:])
    module = dataclasses.replace(module, chapitres=(changed,) + module.chapitres[1:])
    return dataclasses.replace(curriculum, modules={**curriculum.modules, 'MATH-101': module})


def test_a_submission_that_is_not_a_try_reveals_no_verdict():
    # ASM-2: part a filled, part b empty: no try, and nothing tells whether a is right
    log = enrolled(_with_two_part_problem(build_curriculum()))
    moment = T0 + day(1)
    state = reduce(log, moment)
    seen = []
    for a_value in ('1', '5'):                                 # the key, then a wrong value
        for b_value in ('', '1 +'):                           # empty, then unreadable
            result, event = asm.answer_exercise(log.c, state, 'MATH-101.C1.E01', {'a': a_value, 'b': b_value},
                                                moment, event_id=nid())
            assert event is None
            assert [part.part_id for part in result.parts] == ['b'] and result.awarded == 0.0
            assert result.status == ('vide' if b_value == '' else 'invalide')
            seen.append((result.status, result.parts))
    assert seen[0] == seen[2] and seen[1] == seen[3]          # same answer whatever a is worth
    assert seen[1][1][0].feedback                             # the reading message of b is kept
    result, event = asm.answer_exercise(log.c, state, 'MATH-101.C1.E01', {'a': '1', 'b': '5'}, moment,
                                        event_id=nid())
    assert event is not None and result.status == 'incorrect'
    assert [(part.part_id, part.status) for part in result.parts] == [('a', 'correct'), ('b', 'incorrect')]


def test_hints_in_order_after_a_try():
    log = enrolled()
    moment = T0 + day(1)
    item_id = 'MATH-101.C1.E01'
    with pytest.raises(asm.GateError, match='premier essai'):
        asm.reveal_hint(log.c, reduce(log, moment), item_id, 0, moment, event_id=nid())
    log.exercise(item_id, moment, status='incorrect')
    state = reduce(log, moment + timedelta(minutes=1))
    with pytest.raises(asm.GateError, match="affiche d'abord"):
        asm.reveal_hint(log.c, state, item_id, 1, moment, event_id=nid())
    for bad in (2, -1):
        with pytest.raises(asm.GateError, match='indice inexistant'):
            asm.reveal_hint(log.c, state, item_id, bad, moment, event_id=nid())
    hint = asm.reveal_hint(log.c, state, item_id, 0, moment + timedelta(minutes=1), event_id=nid())
    assert hint.payload == {'index': 0} and hint.ref_id == item_id
    log.events.append(hint)
    state = reduce(log, moment + timedelta(minutes=2))
    with pytest.raises(asm.GateError, match='déjà affiché'):
        asm.reveal_hint(log.c, state, item_id, 0, moment + timedelta(minutes=2), event_id=nid())
    assert asm.reveal_hint(log.c, state, item_id, 1, moment + timedelta(minutes=2), event_id=nid()).payload == {'index': 1}


def test_solution_rules():
    log = enrolled()
    moment = T0 + day(1)
    item_id = 'MATH-101.C1.E02'
    with pytest.raises(asm.GateError, match='solution disponible'):
        asm.reveal_solution(log.c, reduce(log, moment), item_id, moment, event_id=nid())
    log.exercise(item_id, moment, status='incorrect')
    log.hint(item_id, 0, moment + timedelta(minutes=1))
    log.hint(item_id, 1, moment + timedelta(minutes=1))
    state = reduce(log, moment + timedelta(minutes=2))
    with pytest.raises(asm.GateError, match='2 essais faux'):
        asm.reveal_solution(log.c, state, item_id, moment + timedelta(minutes=2), event_id=nid())
    log.exercise(item_id, moment + timedelta(minutes=3), status='incorrect')
    state = reduce(log, moment + timedelta(minutes=4))
    event = asm.reveal_solution(log.c, state, item_id, moment + timedelta(minutes=4), event_id=nid())
    assert event.payload == {'raison': 'erreurs'}
    # two wrong tries but a hint missing: refused
    log2 = enrolled()
    log2.exercise(item_id, moment, status='incorrect')
    log2.exercise(item_id, moment + timedelta(minutes=1), status='incorrect')
    log2.hint(item_id, 0, moment + timedelta(minutes=2))
    with pytest.raises(asm.GateError):
        asm.reveal_solution(log2.c, reduce(log2, moment + timedelta(minutes=3)), item_id,
                            moment + timedelta(minutes=3), event_id=nid())
    # after a correct answer the solution is available ('reussi')
    log3 = enrolled()
    log3.exercise(item_id, moment, status='correct')
    state3 = reduce(log3, moment + timedelta(minutes=1))
    assert asm.reveal_solution(log3.c, state3, item_id, moment + timedelta(minutes=1),
                               event_id=nid()).payload == {'raison': 'reussi'}
    with pytest.raises(asm.GateError, match='aucun essai en cours'):
        asm.reveal_solution(log3.c, state3, item_id, moment + timedelta(minutes=1), event_id=nid(), abandon=True)


def test_abandon_rule():
    log = enrolled()
    start = T0 + day(1)
    item_id = 'MATH-101.C1.E03'
    log.exercise(item_id, start, status='incorrect')
    state = reduce(log, start + timedelta(minutes=1))
    with pytest.raises(asm.GateError, match='indices'):
        asm.reveal_solution(log.c, state, item_id, start + timedelta(minutes=6), event_id=nid(), abandon=True)
    log.hint(item_id, 0, start + timedelta(minutes=1))
    log.hint(item_id, 1, start + timedelta(minutes=2))
    state = reduce(log, start + timedelta(minutes=3))
    with pytest.raises(asm.GateError, match='5 minutes'):
        asm.reveal_solution(log.c, state, item_id, start + timedelta(seconds=rules.ABANDON_MIN_S - 1), event_id=nid(),
                            abandon=True)
    with pytest.raises(asm.GateError):                               # one wrong try: the normal rule refuses
        asm.reveal_solution(log.c, state, item_id, start + timedelta(minutes=6), event_id=nid())
    event = asm.reveal_solution(log.c, state, item_id, start + timedelta(seconds=rules.ABANDON_MIN_S),
                                event_id=nid(), abandon=True)
    assert event.payload == {'raison': 'abandon'}
    log.events.append(event)
    es = _exercise_state(log, start + timedelta(minutes=6), item_id)
    assert es.outcome == 'echoue' and es.retry_at is not None
    later = reduce(log, start + timedelta(minutes=10))
    with pytest.raises(asm.GateError, match='nouvel essai possible'):
        asm.answer_exercise(log.c, later, item_id, {'': '1'}, start + timedelta(minutes=10), event_id=nid())
    retry = start + timedelta(seconds=rules.ABANDON_MIN_S) + hours(rules.EXERCISE_RETRY_AFTER_FAIL_H)
    result, event = asm.answer_exercise(log.c, reduce(log, retry), item_id, {'': '1'}, retry, event_id=nid())
    assert result.status == 'correct' and event is not None
    log.events.append(event)
    assert _exercise_state(log, retry + timedelta(minutes=1), item_id).outcome == 'reussi_apres_corrige'
    # no try at all: no abandon
    fresh = enrolled()
    with pytest.raises(asm.GateError):
        asm.reveal_solution(fresh.c, reduce(fresh, start), 'MATH-101.C1.E04', start, event_id=nid(), abandon=True)


def test_code_exercise_tries_come_from_lab_runs():
    log = enrolled()
    start = T0 + day(1)
    item_id = 'MATH-101.C1.E06'
    lab_id = 'MATH-101.C1.L01'
    with pytest.raises(asm.GateError, match='academy.lab check MATH-101.C1.L01'):
        asm.answer_exercise(log.c, reduce(log, start), item_id, {'': 'print(1)'}, start, event_id=nid())
    with pytest.raises(asm.GateError, match='premier essai'):
        asm.reveal_hint(log.c, reduce(log, start), item_id, 0, start, event_id=nid())
    log.lab(lab_id, start, 1, 3)
    state = reduce(log, start + timedelta(minutes=1))
    es = state.exercises[item_id]
    assert es.cycle_open and es.tries == 1 and es.wrong_tries == 1
    log.events.append(asm.reveal_hint(log.c, state, item_id, 0, start + timedelta(minutes=1), event_id=nid()))
    state = reduce(log, start + timedelta(minutes=2))
    log.events.append(asm.reveal_hint(log.c, state, item_id, 1, start + timedelta(minutes=2), event_id=nid()))
    state = reduce(log, start + timedelta(minutes=3))
    with pytest.raises(asm.GateError):
        asm.reveal_solution(log.c, state, item_id, start + timedelta(minutes=3), event_id=nid())
    log.lab(lab_id, start + timedelta(minutes=4), 2, 3)
    state = reduce(log, start + timedelta(minutes=5))
    assert state.exercises[item_id].tries == 2
    assert asm.reveal_solution(log.c, state, item_id, start + timedelta(minutes=5),
                               event_id=nid()).payload == {'raison': 'erreurs'}
    # a passing run closes the cycle: the solution is then available as 'reussi'
    log2 = enrolled()
    log2.lab(lab_id, start, 3, 3)
    state2 = reduce(log2, start + timedelta(minutes=1))
    assert state2.exercises[item_id].outcome == 'reussi_sans_aide'
    assert asm.reveal_solution(log2.c, state2, item_id, start + timedelta(minutes=1),
                               event_id=nid()).payload == {'raison': 'reussi'}


def test_serve_exercise_open_cycle_then_never_tried_then_least_recent():
    curriculum = fixture_curriculum()
    log = kit.Log(curriculum)
    log.enrol()
    start = T0 + day(1)
    question = 'MATH-101.C1.E01'
    assert asm.serve_exercise(curriculum, reduce(log, start), question) == 'MATH-101.C1.E01/1'
    wrong = asm.answer_exercise(curriculum, reduce(log, start), 'MATH-101.C1.E01/1', {'': '1/2'}, start,
                                event_id=nid())[1]
    log.events.append(wrong)
    assert asm.serve_exercise(curriculum, reduce(log, start + hours(1)), question) == 'MATH-101.C1.E01/1'
    log.events.append(asm.answer_exercise(curriculum, reduce(log, start + hours(1)), 'MATH-101.C1.E01/1', {'': '9/4'},
                                          start + hours(1), event_id=nid())[1])
    assert asm.serve_exercise(curriculum, reduce(log, start + hours(2)), question) == 'MATH-101.C1.E01/2'
    log.events.append(asm.answer_exercise(curriculum, reduce(log, start + hours(2)), 'MATH-101.C1.E01/2',
                                          {'': '25/9'}, start + hours(2), event_id=nid())[1])
    assert asm.serve_exercise(curriculum, reduce(log, start + hours(3)), question) == 'MATH-101.C1.E01/1'
    with pytest.raises(asm.GateError):
        asm.serve_exercise(curriculum, reduce(log, start), 'MATH-101.X.Q01/a')


# =================================================================================================
# Checkpoints
# =================================================================================================

def test_answer_checkpoint():
    log = enrolled()
    moment = T0 + day(1)
    state = reduce(log, moment)
    for raw in ('', '   ', 'deux ['):
        result, event = asm.answer_checkpoint(log.c, state, 'MATH-101.C1.P1', raw, moment, event_id=nid())
        assert event is None and result.status in ('vide', 'invalide')
    result, event = asm.answer_checkpoint(log.c, state, 'MATH-101.C1.P1', '2', moment, event_id=nid())
    assert result.status == 'correct'
    assert event.payload == {'raw': '2', 'status': 'correct'} and event.module_id == 'MATH-101'
    result, event = asm.answer_checkpoint(log.c, state, 'MATH-101.C1.P1', '3', moment, event_id=nid())
    assert result.status == 'incorrect' and event.payload['status'] == 'incorrect'
    with pytest.raises(asm.GateError, match='point de contrôle inconnu'):
        asm.answer_checkpoint(log.c, state, 'MATH-101.C1.P9', '2', moment, event_id=nid())
    log.events.append(event)
    assert reduce(log, moment + hours(1)).chapters['MATH-101.C1'].checkpoints_ok == 1


def test_fixture_checkpoint_texte_and_nombre():
    curriculum = fixture_curriculum()
    log = kit.Log(curriculum)
    log.enrol()
    state = reduce(log, T0 + day(1))
    result, event = asm.answer_checkpoint(curriculum, state, 'MATH-101.C1.P1', '32', T0 + day(1), event_id=nid())
    assert result.status == 'correct' and event is not None
