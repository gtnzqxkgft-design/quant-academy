from __future__ import annotations

# Scripted walk-through of SPEC §11.6, run on SQLite and on the fake replica:
#
#   enrol -> diagnostics -> lesson -> exercises -> quiz failed (no key shown) -> quiz passed
#   -> exam refused (skill report, no key) -> remediation on fresh items -> retake with other items
#   -> en_attente -> pasted 'ia' rubric -> valide (correction released)
#   -> export -> import into an empty store -> identical dashboard.
#
# Only public engine and store APIs are used (assessment, brief, dashboard, mastery, planner,
# grading.key_answer for the student's answers, lab.runner for the code parts, events.new_event
# for the events the UI builds itself), with an injected clock.
#
# Content: the fixture tree tests/academy/fixtures/content with the overlay
# tests/academy/fixtures/walkthrough copied over it in tmp_path. The overlay replaces three files
# and adds one lab, because the plain fixture tree cannot carry the scenario:
#   - C1/quiz.toml: + MATH-101.C1.Q05 (3 value sets), 9 items, so that two quizzes of 8 can be drawn;
#   - C1/exercices.toml: + MATH-101.C1.E06 (inequations, 3 value sets), left untouched before the
#     exam so that the remediation has fresh items;
#   - examen.toml: a second variant of the code question (lab MATH-101.X.L02) and of the problem,
#     so that the retake gets other items in every slot.

import itertools
import json
import re
import shutil
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from academy.engine import assessment, brief, content, dashboard, grading, mastery, planner
from academy.engine.grading import LabRun
from academy.lab import runner
from academy.store import events as ev
from academy.store.backends import SqliteLog, SupabaseReplica
from academy.store.store import ProgressStore
from fakes import FakeSupabase

FIXTURES = Path(__file__).resolve().parent / 'fixtures'
START = datetime(2026, 12, 14, 8, 0, tzinfo=timezone.utc)      # a Monday
MODULE = 'MATH-101'
CHAPTER = 'MATH-101.C1'
QUIZ = 'MATH-101.C1.QUIZ'
EXAM = 'MATH-101.EXAM'
WEAK_SKILL = 'MATH-101:inequations'
OPEN_TEXT = ("Je développe le produit : (1 + t/100)(1 - t/100) = 1 - t^2/10^4, qui est inférieur à 1 car t "
             "n'est pas nul ; la perte vaut t^2/100 %.")
KEY_FIELDS = {'key', 'cle', 'reponse', 'solution', 'corrige', 'acceptees'}


def walkthrough_tree(tmp_path: Path) -> Path:
    root = tmp_path / 'content'
    shutil.copytree(FIXTURES / 'content', root)
    shutil.copytree(FIXTURES / 'walkthrough', root, dirs_exist_ok=True)
    # the data file the lab MATH-101.C1.L01 lists (donnees.txt): `check` refuses to run without it
    (root / 'data' / 'spy_2025.csv').write_text('date,close\n2025-01-02,100.0\n', encoding='utf-8')
    return root


def make_store(backend: str, path: Path) -> tuple[ProgressStore, FakeSupabase | None]:
    if backend == 'sqlite':
        return ProgressStore(SqliteLog(path), local_durable=True), None
    fake = FakeSupabase()
    return ProgressStore(SqliteLog(path), SupabaseReplica(fake), passcode_set=True), fake


def wrong_answer(part) -> object:
    """An answer that parses and is wrong, for every typed part kind of the fixture tree."""
    if part.type in grading.CHOICE_TYPES:
        return (next(index for index, choice in enumerate(part.choix) if not choice.correct),)
    return {'texte': 'réponse fausse', 'ensemble': ']-inf ; 1000[', 'expression': 'x + 1000'}.get(part.type, '123456')


def field_names(value: object) -> set[str]:
    if isinstance(value, dict):
        names = set(value)
        for inner in value.values():
            names |= field_names(inner)
        return names
    if isinstance(value, (list, tuple)):
        return set().union(*(field_names(inner) for inner in value)) if value else set()
    return set()


class Walk:
    """The student: a store, the curriculum, an injected clock."""

    def __init__(self, curriculum, store: ProgressStore, workdir: Path) -> None:
        self.c = curriculum
        self.store = store
        self.workdir = workdir
        self.now = START
        self._ids = itertools.count(1)

    def new_id(self) -> str:
        return str(uuid.UUID(int=next(self._ids), version=4))

    def tick(self, **delta: float) -> None:
        self.now += timedelta(**delta)

    def state(self) -> mastery.AcademyState:
        status = self.store.status()
        return mastery.reduce(self.store.load(), self.c, self.now, complete=status.complete,
                              durable=status.durable, writable=status.writable)

    def add(self, *events) -> None:
        result = self.store.append(events)
        assert result.inserted == len(events) and not result.conflicts

    def next_kind(self) -> str:
        return planner.next_action(self.c, self.state(), self.now).kind

    def run_lab(self, lab_id: str, *, correct: bool) -> LabRun:
        """python -m academy.lab start / check through the runner API; the passing version copies corrige.py."""
        report = runner.prepare(self.c, lab_id, self.workdir)
        if correct:
            solution = Path(self.c.lab(lab_id).directory) / 'corrige.py'
            report.path.write_text(solution.read_text(encoding='utf-8'), encoding='utf-8')
        result = runner.check(self.c, lab_id, self.workdir)
        assert result.ok is correct, result.failures
        event = runner.result_event(result, self.now)
        self.add(event)
        return LabRun(event.event_id, lab_id, result.passed, result.total, self.now, result.source_sha256)

    def answer_exercise(self, item_id: str) -> None:
        item = self.c.item(item_id)
        answers = {part.id: OPEN_TEXT if part.type == 'ouverte' else grading.key_answer(part) for part in item.parts}
        result, event = assessment.answer_exercise(self.c, self.state(), item_id, answers, self.now,
                                                   event_id=self.new_id())
        assert result.status == 'correct' and event is not None
        self.add(event)
        self.tick(minutes=3)

    def take(self, assessment_id: str, *, wrong: frozenset[str] = frozenset()) -> mastery.AttemptRecord:
        """start_attempt -> save_answers (keys, or wrong answers for the items in `wrong`) -> submit_attempt."""
        state = self.state()
        assert state.gates[assessment_id].ok, state.gates[assessment_id].reasons
        attempt_id = self.new_id()
        self.add(assessment.start_attempt(self.c, state, assessment_id, self.now, attempt_id=attempt_id))
        self.tick(minutes=1)
        state = self.state()
        assert state.open_attempt is not None and state.open_attempt.attempt_id == attempt_id
        answers: dict[tuple[str, str], object] = {}
        runs: list[LabRun] = []
        for entry in state.open_attempt.paper.items:
            item = self.c.item(entry.item_id)
            for part in item.parts:
                if part.type == 'code':
                    runs.append(self.run_lab(part.lab, correct=item.id not in wrong))
                elif part.type == 'ouverte':
                    answers[(item.id, part.id)] = OPEN_TEXT
                else:
                    answers[(item.id, part.id)] = wrong_answer(part) if item.id in wrong else grading.key_answer(part)
        self.add(assessment.save_answers(state, answers, self.now, event_id=self.new_id()))
        self.tick(minutes=10)
        self.add(assessment.submit_attempt(self.c, self.state(), self.now, closed_by='rendu', sans_aide=True,
                                           lab_runs=tuple(runs)))
        self.tick(minutes=1)
        return self.record(attempt_id)

    def record(self, attempt_id: str) -> mastery.AttemptRecord:
        return next(r for r in self.state().attempts if r.attempt_id == attempt_id)

    def assert_no_key_shown(self, record: mastery.AttemptRecord) -> None:
        """A failed or refused paper: correction withheld, items never corrected (they may come back),
        and neither the dashboard snapshot nor a brief carries a key or a solution."""
        state = self.state()
        assert not record.correction_released
        assert not any(state.items[entry.item_id].corrige for entry in record.paper)
        snapshot = dashboard.snapshot(self.c, state, self.now)
        assert not field_names(snapshot) & KEY_FIELDS
        text = json.dumps(snapshot, ensure_ascii=False) + brief.build_brief(
            self.c, state, mode='remediation', now=self.now, chapter_id=CHAPTER)
        for entry in record.paper:
            item = self.c.item(entry.item_id)
            for solution in (item.solution, *(part.solution for part in item.parts)):
                if solution and len(solution.strip()) > 20:
                    assert solution.strip() not in text, entry.item_id


def paste_ia_report(walk: Walk, attempt_id: str) -> None:
    """The correction brief, its JSON template filled as an assistant would (every criterion met),
    pasted back through brief.parse_report."""
    text = brief.build_brief(walk.c, walk.state(), mode='correction', now=walk.now, target_id=attempt_id)
    template = re.findall(r'~~~~json\n(.*?)\n~~~~', text, re.DOTALL)[-1]
    report = json.loads(template)
    assert report['evaluation']['cible'] == attempt_id
    report['notions_travaillees'] = ['variations successives', 'identités remarquables']
    report['erreurs_observees'] = [{'etiquette': 'inegalite:sens_non_inverse',
                                    'commentaire': "Sens de l'inégalité non inversé au premier examen."}]
    report['a_retravailler'] = [WEAK_SKILL]
    report['resume'] = 'Démonstration complète et perte exprimée.'
    report['evaluation']['commentaire'] = 'Chaque critère est rempli.'
    for criterion in report['evaluation']['criteres']:
        criterion['ok'] = True
    pasted = 'Voici mon rapport.\n```json\n' + json.dumps(report, ensure_ascii=False, indent=2) + '\n```\n'
    events = brief.parse_report(walk.c, walk.state(), pasted, now=walk.now, event_id=walk.new_id())
    assert [event.kind for event in events] == ['tutor_report', 'rubric_graded']
    assert events[1].payload['source'] == 'ia' and events[1].ref_id == attempt_id
    walk.add(*events)
    walk.tick(minutes=1)


def dashboard_view(curriculum, state: mastery.AcademyState, now: datetime) -> tuple[object, ...]:
    return (dashboard.snapshot(curriculum, state, now), dashboard.progress_table(curriculum, state, now),
            dashboard.exam_history(state), dashboard.skills_matrix(curriculum, state, MODULE),
            planner.next_action(curriculum, state, now))


@pytest.mark.parametrize('backend', ['sqlite', 'replica'])
def test_walkthrough(tmp_path: Path, backend: str) -> None:
    curriculum = content.load_curriculum(walkthrough_tree(tmp_path), strict=True)
    store, fake = make_store(backend, tmp_path / 'progress.db')
    walk = Walk(curriculum, store, tmp_path / 'travail')

    # -- enrol ---------------------------------------------------------------------------------------
    walk.add(ev.new_event('enrollment_started', payload={'date': START.date().isoformat(), 'mode_hebdo': 12},
                          now=walk.now, event_id=ev.enrollment_event_id()))
    walk.tick(minutes=1)
    if fake is not None:
        # Replica configured but never pulled: incomplete, so every summative gate stays closed.
        state = walk.state()
        assert not state.complete and not state.gates[EXAM].ok and not state.gates[QUIZ].ok
        assert store.sync(force=True).status.pulled
    state = walk.state()
    assert state.enrolled_on == START.date() and state.complete and state.durable and state.writable
    assert walk.next_kind() == 'lecon'          # the lesson first: diagnostics are optional (DECISIONS.md item 5)

    # -- diagnostics (optional, informative) ---------------------------------------------------------
    record = walk.take('DIAG-MATH')
    assert record.decision == 'informatif' and walk.state().diagnostics['DIAG-MATH'].done
    assert walk.next_kind() == 'lecon'
    record = walk.take(f'{CHAPTER}.DIAG')
    assert record.decision == 'informatif' and walk.state().chapters[CHAPTER].diagnostic_pct == pytest.approx(100.0)
    assert walk.next_kind() == 'lecon'

    # -- lesson: every section read, every checkpoint answered ---------------------------------------
    chapter = curriculum.chapter(CHAPTER)
    for section in chapter.lesson.sections:
        walk.add(ev.new_event('section_read', payload={}, now=walk.now, event_id=ev.section_read_event_id(section.id),
                              module_id=MODULE, ref_id=section.id))
        walk.tick(minutes=20)
    for checkpoint in chapter.lesson.checkpoints:
        key = grading.key_answer(checkpoint.part)
        assert isinstance(key, str)
        result, event = assessment.answer_checkpoint(curriculum, walk.state(), checkpoint.id, key, walk.now,
                                                     event_id=walk.new_id())
        assert result.status == 'correct' and event is not None
        walk.add(event)
        walk.tick(minutes=1)
    chapter_state = walk.state().chapters[CHAPTER]
    assert chapter_state.etudie and not chapter_state.compris
    assert walk.next_kind() == 'exercices'

    # -- exercises: everything but E06 (kept fresh); the code exercise through its lab ---------------
    fresh = [item.id for item in chapter.exercices if item.question_id == f'{CHAPTER}.E06']
    assert len(fresh) == 3
    for item in chapter.exercices:
        if item.id in fresh:
            continue
        if item.type == 'code':
            walk.run_lab(item.parts[0].lab, correct=True)
            walk.tick(minutes=5)
        else:
            walk.answer_exercise(item.id)
    state = walk.state()
    assert all(state.exercises[item.id].outcome == 'reussi_sans_aide' for item in chapter.exercices
               if item.id not in fresh)
    assert not state.modules[MODULE].pret                     # the quiz is still to pass
    assert walk.next_kind() == 'quiz'

    # -- quiz failed: no key shown -------------------------------------------------------------------
    drawn = assessment.draw_paper(curriculum, state, QUIZ)
    failed = walk.take(QUIZ, wrong=frozenset(entry.item_id for entry in drawn.items[:3]))
    assert failed.decision == 'echoue' and failed.pct_auto == pytest.approx(62.5)
    walk.assert_no_key_shown(failed)
    state = walk.state()
    assert not state.gates[QUIZ].ok and not state.chapters[CHAPTER].compris

    # -- quiz passed after the cooldown: correction released, items corrected -------------------------
    walk.tick(hours=25)
    passed = walk.take(QUIZ)
    assert passed.decision == 'reussi' and passed.correction_released
    state = walk.state()
    assert all(state.items[entry.item_id].corrige for entry in passed.paper)
    assert state.chapters[CHAPTER].compris and state.modules[MODULE].pret
    assert walk.next_kind() == 'examen'

    # -- exam refused: skill report, no key ----------------------------------------------------------
    paper = assessment.draw_paper(curriculum, state, EXAM)
    weak = frozenset(entry.item_id for entry in paper.items if entry.slot_id == 'MATH-101.X.Q01')
    refused = walk.take(EXAM, wrong=weak)
    assert refused.decision == 'refuse' and refused.pct_auto == pytest.approx(80.0)
    assert refused.by_skill[WEAK_SKILL] == (0, 1) and refused.floor_ok
    walk.assert_no_key_shown(refused)
    state = walk.state()
    module_state = state.modules[MODULE]
    assert module_state.statut == 'refuse' and module_state.validated_on is None
    assert module_state.remediation == {WEAK_SKILL: (0, 3)} and not module_state.remediation_complete
    assert any('remédiation incomplète' in reason for reason in state.gates[EXAM].reasons)
    assert dashboard.exam_history(state)[0].attempt_id == refused.attempt_id
    # the wrong answer gets its error family (UI event), then the planner sends to the remediation
    (wrong_part,) = [part for part in refused.parts if part.status == 'incorrect']
    walk.add(ev.new_event('error_tagged', payload={'item_id': wrong_part.item_id, 'part': wrong_part.part_id,
                                                   'tag': 'inegalite:sens_non_inverse'},
                          now=walk.now, event_id=walk.new_id(), ref_id=refused.attempt_id))
    walk.tick(minutes=1)
    action = planner.next_action(curriculum, walk.state(), walk.now)
    assert action.kind == 'remediation' and action.cible in fresh

    # -- remediation on fresh items ------------------------------------------------------------------
    assert mastery.remediation_items(curriculum, walk.state(), MODULE) == {WEAK_SKILL: tuple(fresh)}
    for item_id in fresh:
        walk.answer_exercise(item_id)
    state = walk.state()
    assert state.modules[MODULE].remediation == {WEAK_SKILL: (3, 3)} and state.modules[MODULE].remediation_complete
    cooldown = state.modules[MODULE].cooldown_until
    assert cooldown == refused.submitted_at + timedelta(hours=48)
    assert not state.gates[EXAM].ok                            # 48 h after the first refusal

    # -- retake with other items: en_attente on the ouverte part --------------------------------------
    walk.now = cooldown + timedelta(minutes=1)
    assert walk.state().gates[EXAM].ok and walk.next_kind() == 'examen'
    retake = walk.take(EXAM)
    assert {entry.slot_id for entry in retake.paper} == {entry.slot_id for entry in refused.paper}
    assert not {entry.item_id for entry in retake.paper} & {entry.item_id for entry in refused.paper}
    assert retake.decision == 'en_attente' and retake.awaiting_rubric and retake.pct_auto == pytest.approx(100.0)
    assert not retake.correction_released
    state = walk.state()
    assert state.modules[MODULE].statut != 'valide'
    assert brief.pending_targets(state) == [retake.attempt_id]
    action = planner.next_action(curriculum, state, walk.now)
    assert action.kind == 'correction' and action.cible == retake.attempt_id

    # -- pasted ia rubric: valide, correction released -----------------------------------------------
    paste_ia_report(walk, retake.attempt_id)
    validated = walk.record(retake.attempt_id)
    assert validated.decision == 'valide' and validated.correction_released and validated.rubric_source == 'ia'
    assert validated.pct_total == pytest.approx(100.0)
    state = walk.state()
    assert state.modules[MODULE].statut == 'valide' and state.modules[MODULE].validated_on is not None
    assert all(state.items[entry.item_id].corrige for entry in validated.paper)
    assert not mastery.is_eligible(state, validated.paper[0].item_id)        # never served again
    assert brief.pending_targets(state) == []

    # -- export, import into an empty store, identical dashboard -------------------------------------
    view = dashboard_view(curriculum, state, walk.now)
    exported = store.export_json(view[0], now=walk.now)
    empty, empty_fake = make_store(backend, tmp_path / 'restored.db')
    if empty_fake is not None:
        assert empty.sync(force=True).status.pulled
    report = empty.import_json(exported, curriculum)
    assert report.rejected == () and report.conflicts == () and report.added == len(store.load())
    status = empty.status()
    assert status.complete and status.durable and status.unsynced == 0
    restored = mastery.reduce(empty.load(), curriculum, walk.now, complete=status.complete, durable=status.durable,
                              writable=status.writable)
    assert dashboard_view(curriculum, restored, walk.now) == view
    assert restored == state
    if fake is not None and empty_fake is not None:
        user = store.user_id                                    # the probe row belongs to user '_probe'
        assert empty_fake.count(user_id=user) == fake.count(user_id=user) == len(store.load())
