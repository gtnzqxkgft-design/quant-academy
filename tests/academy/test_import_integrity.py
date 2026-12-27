from __future__ import annotations

# Integrity of imported progress (SPEC §7.4, §11.5): the real store (SqliteLog on a tmp dir), the real
# verification path (store.verify_submission, which lazily imports content.content_hash and
# grading.grade) and the reducer on the imported log. Content: a tmp copy of the fixture tree, so
# that "changed content" can be produced by editing a file.

import json
import shutil
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from academy.engine import content, grading, mastery, rules
from academy.engine.model import Curriculum
from academy.store import events as ev
from academy.store.backends import SqliteLog
from academy.store.store import ProgressStore, events_sha256, verify_submission

FIXTURE_CONTENT = Path(__file__).resolve().parent / 'fixtures' / 'content'
NOW = datetime(2026, 12, 15, 9, 0, 0, tzinfo=timezone.utc)
QUIZ = 'MATH-101.C1.QUIZ'
EXAM = 'MATH-101.EXAM'


def uid(n: int) -> str:
    import uuid
    return str(uuid.UUID(int=n, version=4))


@pytest.fixture
def content_root(tmp_path: Path) -> Path:
    root = tmp_path / 'content'
    shutil.copytree(FIXTURE_CONTENT, root)
    return root


@pytest.fixture
def curriculum(content_root: Path) -> Curriculum:
    return content.load_curriculum(content_root, strict=True)


def new_store(tmp_path: Path, name: str) -> ProgressStore:
    return ProgressStore(SqliteLog(tmp_path / name / 'progress.db'), local_durable=True)


def _wrong_answer(part) -> object:
    if part.type in grading.CHOICE_TYPES:
        good = set(grading.key_answer(part) or ())
        return tuple(index for index in range(len(part.choix)) if index not in good)[:1]
    if part.type == 'texte':
        return 'réponse fausse'
    return '999'


def genuine_attempt(curriculum: Curriculum, assessment_id: str, start: datetime, *, attempt_id: str,
                    wrong: frozenset[str] = frozenset(), lab_runs=()) -> tuple[ev.Event, ev.Event]:
    """An attempt_started and its attempt_submitted graded by the real graders (what
    assessment.submit_attempt freezes): key answers, except the item ids in `wrong`."""
    kind = mastery.assessment_kind(assessment_id)
    if kind == 'quiz':
        chapter = curriculum.chapter(assessment_id[:-5])
        paper = [(chapter.id, item.id, 1.0) for item in chapter.quiz.pool]
    else:
        module = curriculum.modules[assessment_id[:-5]]
        paper = [(slot.id, slot.items[0].id, slot.points) for slot in module.examen.slots]
    content_hash = content.content_hash(curriculum, assessment_id)
    deadline = start + timedelta(minutes=60)
    started = ev.new_event('attempt_started', now=start, event_id=attempt_id, module_id='MATH-101',
                           ref_id=assessment_id, payload={
                               'kind': kind, 'attempt_no': 1, 'direct': False, 'started_at': ev.utc_ts(start),
                               'deadline': ev.utc_ts(deadline), 'duree_min': 60, 'content_hash': content_hash,
                               'rules_version': rules.RULES_VERSION, 'scope': [],
                               'paper': [{'slot_id': s, 'item_id': i, 'points': p} for s, i, p in paper]})
    rows = []
    for slot_id, item_id, points in paper:
        item = curriculum.item(item_id)
        answers = {part.id: (_wrong_answer(part) if item_id in wrong else grading.key_answer(part))
                   for part in item.parts}
        result = grading.grade(item, answers, lab_runs=lab_runs, window=(start, deadline))
        scale = points / item.points if item.points else 1.0
        for part, graded in zip(item.parts, result.parts):
            raw = answers[part.id]
            rows.append({'item_id': item_id, 'slot_id': slot_id, 'part': part.id, 'type': part.type,
                         'niveau': part.niveau, 'competences': list(part.competences),
                         'points': graded.points * scale, 'auto': graded.auto,
                         'raw': list(raw) if isinstance(raw, tuple) else raw, 'status': graded.status,
                         'awarded': graded.awarded * scale, 'error_tag': graded.error_tag,
                         'cle': grading.key_text(part)})
    submitted_at = start + timedelta(minutes=30)
    submitted = ev.new_event('attempt_submitted', now=submitted_at, event_id=ev.submission_event_id(attempt_id),
                             module_id='MATH-101', ref_id=attempt_id, payload={
                                 'assessment_id': assessment_id, 'kind': kind, 'attempt_no': 1, 'closed_by': 'rendu',
                                 'sans_aide': True, 'duration_s': 1800.0, 'rules_version': rules.RULES_VERSION,
                                 'content_hash': content_hash, 'parts': rows, 'tardif': []})
    return started, submitted


def enrolment(at: datetime) -> ev.Event:
    return ev.new_event('enrollment_started', payload={'date': at.date().isoformat(), 'mode_hebdo': 12}, now=at,
                        event_id=ev.enrollment_event_id())


def resign(document: dict) -> bytes:
    """Recompute event_count and events_sha256 after an edit, like a careful forger would."""
    document['event_count'] = len(document['events'])
    document['events_sha256'] = events_sha256(document['events'])
    return json.dumps(document, ensure_ascii=False).encode('utf-8')


def held_back(attempt_id: str, count: int) -> str:
    return f'épreuve {attempt_id} non importée ({count} événement(s)) : sa copie est refusée'


def exported(store: ProgressStore) -> dict:
    return json.loads(store.export_json(now=NOW).decode('utf-8'))


def submission_dict(document: dict, attempt_id: str) -> dict:
    return next(e for e in document['events'] if e['kind'] == 'attempt_submitted' and e['ref_id'] == attempt_id)


@pytest.fixture
def source(tmp_path: Path, curriculum: Curriculum):
    """Store A holding an enrolment and one genuine quiz attempt (Q02/1 answered wrong)."""
    store = new_store(tmp_path, 'a')
    attempt_id = uid(501)
    started, submitted = genuine_attempt(curriculum, QUIZ, NOW - timedelta(days=2), attempt_id=attempt_id,
                                         wrong=frozenset({'MATH-101.C1.Q02/1'}))
    store.append([enrolment(NOW - timedelta(days=10)), started, submitted])
    return store, attempt_id, submitted


def test_the_genuine_copy_is_graded_as_frozen(curriculum, source):
    _store, attempt_id, submitted = source
    statuses = {(row['item_id'], row['part']): row['status'] for row in submitted.payload['parts']}
    assert statuses[('MATH-101.C1.Q02/1', '')] == 'incorrect'
    assert sum(1 for status in statuses.values() if status == 'correct') == len(statuses) - 1
    assert verify_submission(curriculum, submitted) is None


def test_genuine_export_is_imported_and_reduced(tmp_path, curriculum, source):
    store, attempt_id, _submitted = source
    target = new_store(tmp_path, 'b')
    report = target.import_json(store.export_json(now=NOW), curriculum)
    assert report.rejected == () and report.added == 3
    state = mastery.reduce(target.load(), curriculum, NOW)
    record = state.attempts[0]
    assert record.attempt_id == attempt_id and record.assessment_id == QUIZ
    assert record.pct_auto == pytest.approx(100 * 5 / 6)
    assert not record.content_changed
    # importing the same file again adds nothing and verifies nothing again
    again = target.import_json(store.export_json(now=NOW), curriculum,
                               verify=lambda c, e: (_ for _ in ()).throw(AssertionError('re-verified')))
    assert again.added == 0 and again.rejected == () and again.already_present == 3


def test_attempt_submitted_without_its_start_is_rejected(tmp_path, curriculum, source):
    store, attempt_id, _submitted = source
    document = exported(store)
    document['events'] = [e for e in document['events'] if e['kind'] != 'attempt_started']
    target = new_store(tmp_path, 'b')
    report = target.import_json(resign(document), curriculum)
    assert report.rejected == (f'copie sans début d’épreuve enregistré : {attempt_id}',)
    assert report.added == 1                                    # the enrolment
    assert mastery.reduce(target.load(), curriculum, NOW).attempts == ()


def test_a_start_already_stored_is_enough(tmp_path, curriculum, source):
    store, attempt_id, _submitted = source
    document = exported(store)
    start = next(e for e in document['events'] if e['kind'] == 'attempt_started')
    document['events'] = [e for e in document['events'] if e['kind'] != 'attempt_started']
    target = new_store(tmp_path, 'b')
    target.append([ev.event_from_dict(start, user_id='default', validate=True)])
    report = target.import_json(resign(document), curriculum)
    assert report.rejected == () and report.added == 2
    assert mastery.reduce(target.load(), curriculum, NOW).attempts[0].attempt_id == attempt_id


def test_an_edited_status_is_rejected(tmp_path, curriculum, source):
    store, attempt_id, _submitted = source
    document = exported(store)
    row = next(r for r in submission_dict(document, attempt_id)['payload']['parts'] if r['status'] == 'incorrect')
    row['status'] = 'correct'
    row['awarded'] = row['points']
    target = new_store(tmp_path, 'b')
    report = target.import_json(resign(document), curriculum)
    assert report.rejected == (f'copie modifiée : {attempt_id}', held_back(attempt_id, 1))
    assert report.added == 1                                    # the enrolment: the attempt stays out whole
    state = mastery.reduce(target.load(), curriculum, NOW)
    assert state.open_attempt is None and state.attempts == ()


def test_an_edited_score_is_rejected(tmp_path, curriculum, source):
    store, attempt_id, _submitted = source
    document = exported(store)
    row = next(r for r in submission_dict(document, attempt_id)['payload']['parts'] if r['status'] == 'incorrect')
    row['awarded'] = row['points']                               # status left 'incorrect'
    target = new_store(tmp_path, 'b')
    report = target.import_json(resign(document), curriculum)
    assert report.rejected == (f'copie modifiée : {attempt_id}', held_back(attempt_id, 1))
    assert mastery.reduce(target.load(), curriculum, NOW).attempts == ()


def test_an_edited_answer_is_rejected(tmp_path, curriculum, source):
    store, attempt_id, _submitted = source
    document = exported(store)
    row = next(r for r in submission_dict(document, attempt_id)['payload']['parts'] if r['status'] == 'correct')
    row['raw'] = '999' if row['type'] != 'qcm' else [9]
    report = new_store(tmp_path, 'b').import_json(resign(document), curriculum)
    assert report.rejected == (f'copie modifiée : {attempt_id}', held_back(attempt_id, 1))


def test_an_edited_file_without_resigning_is_refused_whole(tmp_path, curriculum, source):
    from academy.store.store import StoreError
    store, attempt_id, _submitted = source
    document = exported(store)
    row = next(r for r in submission_dict(document, attempt_id)['payload']['parts'] if r['status'] == 'incorrect')
    row['status'] = 'correct'
    with pytest.raises(StoreError):
        new_store(tmp_path, 'b').import_json(json.dumps(document, ensure_ascii=False).encode('utf-8'), curriculum)


def test_changed_content_is_accepted_and_flagged(tmp_path, content_root, curriculum, source):
    store, attempt_id, _submitted = source
    data = store.export_json(now=NOW)
    original = content.content_hash(curriculum, QUIZ)
    quiz_file = content_root / 'modules' / 'MATH-101' / 'C1' / 'quiz.toml'
    quiz_file.write_text(quiz_file.read_text(encoding='utf-8') + '\n# variante corrigée\n', encoding='utf-8')
    changed = content.load_curriculum(content_root, strict=True)
    current = content.content_hash(changed, QUIZ)
    assert current != original
    # the copy can no longer be re-graded against the content it was taken on: accepted as is...
    target = new_store(tmp_path, 'b')
    report = target.import_json(data, changed)
    assert report.rejected == () and report.added == 3
    # ...and the reducer flags it ("évaluée sur un contenu antérieur")
    state = mastery.reduce(target.load(), changed, NOW, content_hashes={QUIZ: current})
    record = state.attempts[0]
    assert record.content_changed and record.pct_auto == pytest.approx(100 * 5 / 6)
    assert not mastery.reduce(target.load(), changed, NOW,
                              content_hashes={QUIZ: record.content_hash}).attempts[0].content_changed


def test_removed_assessment_is_accepted_and_flagged_without_hashes(tmp_path, content_root, curriculum, source):
    store, attempt_id, _submitted = source
    data = store.export_json(now=NOW)
    (content_root / 'modules' / 'MATH-101' / 'C1' / 'quiz.toml').unlink()
    reduced = content.load_curriculum(content_root, strict=False)
    with pytest.raises(KeyError):
        content.content_hash(reduced, QUIZ)
    target = new_store(tmp_path, 'b')
    report = target.import_json(data, reduced)
    assert report.rejected == () and report.added == 3
    state = mastery.reduce(target.load(), reduced, NOW)
    record = state.attempts[0]
    assert record.content_changed and not any(part.item_known for part in record.parts)
    assert record.pct_auto == pytest.approx(100 * 5 / 6)
    assert state.warnings


def test_a_verifier_failure_rejects_the_copy(tmp_path, curriculum, source):
    store, attempt_id, _submitted = source

    def broken(curriculum_, event):
        raise RuntimeError('panne')

    target = new_store(tmp_path, 'b')
    report = target.import_json(store.export_json(now=NOW), curriculum, verify=broken)
    assert len(report.rejected) == 2 and report.rejected[0].startswith(f'vérification impossible : {attempt_id}')
    assert report.rejected[1] == held_back(attempt_id, 1)
    assert mastery.reduce(target.load(), curriculum, NOW).open_attempt is None


def test_a_refused_copy_takes_its_whole_attempt_with_it(tmp_path, curriculum, source):
    # STORE-03: a genuine copy refused at restore (here: a stricter grader since the export) must not
    # leave its start behind as an open attempt whose only exit records a failure
    store, attempt_id, _submitted = source
    tag = ev.new_event('error_tagged', payload={'item_id': 'MATH-101.C1.Q02/1', 'part': '', 'tag': 'calcul:signe'},
                       now=NOW - timedelta(days=1), event_id=uid(777), ref_id=attempt_id)
    store.append([tag])
    target = new_store(tmp_path, 'b')
    report = target.import_json(store.export_json(now=NOW), curriculum,
                                verify=lambda c, e: f'copie modifiée : {e.ref_id}')
    assert report.rejected == (f'copie modifiée : {attempt_id}', held_back(attempt_id, 2))
    assert report.added == 1
    assert {event.kind for event in target.load()} == {'enrollment_started'}
    state = mastery.reduce(target.load(), curriculum, NOW)
    assert state.open_attempt is None and mastery.MSG_LOCKED not in state.gates['MATH-101'].reasons


def test_exam_code_part_is_not_regraded_by_the_import_but_by_the_reducer(tmp_path, curriculum):
    """A forged 'correct' on a code part passes the import (code parts are not re-graded there, §7.4)
    but the reducer re-derives it from the lab_run events of the window (§8)."""
    store = new_store(tmp_path, 'a')
    attempt_id = uid(601)
    start = NOW - timedelta(days=3)
    started, submitted = genuine_attempt(curriculum, EXAM, start, attempt_id=attempt_id)
    document_payload = json.loads(ev.payload_json(submitted.payload))
    code_row = next(r for r in document_payload['parts'] if r['type'] == 'code')
    assert code_row['status'] == 'vide'
    store.append([enrolment(NOW - timedelta(days=10)), started, submitted])
    document = exported(store)
    row = next(r for r in submission_dict(document, attempt_id)['payload']['parts'] if r['type'] == 'code')
    row['status'] = 'correct'
    row['awarded'] = row['points']
    target = new_store(tmp_path, 'b')
    report = target.import_json(resign(document), curriculum)
    assert report.rejected == ()
    state = mastery.reduce(target.load(), curriculum, NOW)
    part = next(p for p in state.attempts[0].parts if p.type == 'code')
    assert part.frozen_status == 'correct' and part.status == 'incorrect' and part.awarded == 0
    assert any('sans exécution de lab réussie' in warning for warning in state.warnings)
    # a passing run inside the window makes it correct for real
    run = ev.new_event('lab_run', now=start + timedelta(minutes=10), event_id=uid(602), module_id='MATH-101',
                       ref_id='MATH-101.X.L01', payload={'passed': 2, 'total': 2, 'failures': [],
                                                        'source_sha256': 'b' * 64, 'duration_s': 0.3,
                                                        'origine': 'local'})
    target.append([run])
    part = next(p for p in mastery.reduce(target.load(), curriculum, NOW).attempts[0].parts if p.type == 'code')
    assert part.status == 'correct'


def test_exam_rows_regraded_on_the_fixture_exam(curriculum):
    started, submitted = genuine_attempt(curriculum, EXAM, NOW - timedelta(days=1), attempt_id=uid(701),
                                         wrong=frozenset({'MATH-101.X.Q01/a1'}))
    assert verify_submission(curriculum, submitted) is None
    rows = submitted.payload['parts']
    tampered = dict(submitted.payload, parts=[dict(r, status='correct', awarded=r['points'])
                                              if r['item_id'] == 'MATH-101.X.Q01/a1' else r for r in rows])
    forged = replace(submitted, payload=tampered)
    assert verify_submission(curriculum, forged) == f'copie modifiée : {uid(701)}'


def _forgeries(curriculum: Curriculum, submitted: ev.Event, wrong_item: str) -> dict[str, ev.Event]:
    """ASM-3: copies whose result was edited without editing the answers, field by field."""
    rows = [dict(row) for row in submitted.payload['parts']]

    def with_rows(new_rows: list[dict]) -> ev.Event:
        return replace(submitted, payload=dict(submitted.payload, parts=new_rows))

    def passed(row: dict) -> dict:
        return dict(row, status='correct', awarded=row['points'])

    first = next(row for row in rows if row['item_id'] == wrong_item)
    slot = next(slot for module in curriculum.modules.values() if module.examen for slot in module.examen.slots
                if any(item.id == wrong_item for item in slot.items))
    other = next(item for item in slot.items if item.id != wrong_item)           # a variant off the paper
    off_paper = dict(first, item_id=other.id, raw=grading.key_answer(other.parts[0]), status='correct',
                     awarded=first['points'])
    correct = [row for row in rows if row['status'] == 'correct']
    return {
        'auto false': with_rows([dict(passed(r), auto=False) if r['item_id'] == wrong_item else r for r in rows]),
        'type code': with_rows([dict(passed(r), type='code') if r['item_id'] == wrong_item else r for r in rows]),
        'points x50': with_rows([dict(r, points=r['points'] * 50, awarded=r['awarded'] * 50)
                                 if r['status'] == 'correct' else r for r in rows]),
        'duplicated rows': with_rows(rows + correct * 20),
        'off the paper': with_rows(rows + [off_paper]),
        'competences': with_rows([dict(r, competences=['MATH-101:autre']) if r['item_id'] == wrong_item else r
                                  for r in rows]),
        'niveau': with_rows([dict(r, niveau=1 if r['niveau'] != 1 else 2) if r['item_id'] == wrong_item else r
                             for r in rows]),
        'missing part': with_rows([r for r in rows if r['item_id'] != wrong_item]),
    }


def test_a_result_edited_without_its_answers_is_rejected_whatever_field_hides_it(tmp_path, curriculum):
    attempt_id = uid(801)
    wrong_item = 'MATH-101.X.Q01/a1'
    started, submitted = genuine_attempt(curriculum, EXAM, NOW - timedelta(days=1), attempt_id=attempt_id,
                                         wrong=frozenset({wrong_item}))
    paper = started.payload['paper']
    assert verify_submission(curriculum, submitted, paper=paper) is None
    for name, forged in _forgeries(curriculum, submitted, wrong_item).items():
        assert verify_submission(curriculum, forged, paper=paper) == f'copie modifiée : {attempt_id}', name
    # the whole path: export, edit, re-sign, import into an empty store
    for name in ('points x50', 'off the paper', 'auto false'):
        store = new_store(tmp_path, f'a-{name}')
        store.append([enrolment(NOW - timedelta(days=10)), started, submitted])
        document = exported(store)
        forged = _forgeries(curriculum, submitted, wrong_item)[name]
        submission_dict(document, attempt_id)['payload'] = json.loads(ev.payload_json(forged.payload))
        target = new_store(tmp_path, f'b-{name}')
        report = target.import_json(resign(document), curriculum)
        assert f'copie modifiée : {attempt_id}' in report.rejected, (name, report.rejected)
        assert not any(event.kind == 'attempt_submitted' for event in target.load()), name
