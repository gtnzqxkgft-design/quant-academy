from __future__ import annotations

# Contract of academy/store/events.py (SPEC §7.1): every kind validates its payload and rejects a
# bad one; id rules (uuid4 vs deterministic); fixed-width ts and microsecond batch order; NUL
# refused; 64 kB cap; canonical JSON round trip with accents and LaTeX; receipts.

import base64
import copy
import hashlib
import json
import math
import random
import uuid
from datetime import datetime, timedelta, timezone

import pytest

from academy.engine import rules
from academy.engine.model import normalize_raw
from academy.store import events as ev
from academy.store.events import Event, EventError

FIXED_NOW = datetime(2026, 12, 15, 9, 0, 0, tzinfo=timezone.utc)   # same instant as conftest.FIXED_NOW


def fixed_uuid4(n: int) -> str:
    """Deterministic valid uuid4 string (same rule as the make_id fixture of conftest)."""
    return str(uuid.UUID(int=n, version=4))


ATTEMPT_ID = fixed_uuid4(100)
SHA64 = hashlib.sha256(b'print("x")').hexdigest()
LATEX_TEXT = ('Écart-type : $\\sigma = \\sqrt{\\dfrac{1}{n-1}\\sum (x_i - \\bar{x})^2}$, '
              "$a \\neq 0$, $14{,}72\\,\\%$ ; cœur, l’émetteur « EUR » \"guillemets\"\nligne 2\t")

SAMPLES: dict[str, dict] = {
    'enrollment_started': dict(payload={'date': '2026-12-15', 'mode_hebdo': 12}),
    'week_mode_set': dict(payload={'semaine': '2026-W51', 'mode': 10}),
    'section_read': dict(payload={}, module_id='MATH-101', ref_id='MATH-101.C2.S1'),
    'checkpoint_answered': dict(payload={'raw': '32', 'status': 'correct'},
                                module_id='MATH-101', ref_id='MATH-101.C2.P1'),
    'exercise_answered': dict(payload={'answers': {'': '9/4'}, 'status': 'incorrect', 'awarded': 0,
                                       'points': 1, 'error_tags': ['puissance:exposant_negatif_ignore']},
                              module_id='MATH-101', ref_id='MATH-101.C2.E07/1'),
    'hint_revealed': dict(payload={'index': 0}, module_id='MATH-101', ref_id='MATH-101.C2.E07/1'),
    'solution_revealed': dict(payload={'raison': 'erreurs'}, module_id='MATH-101', ref_id='MATH-101.C2.E07/1'),
    'attempt_started': dict(
        payload={'kind': 'examen', 'attempt_no': 1, 'direct': False,
                 'started_at': '2026-12-15T09:00:00.000000Z', 'deadline': '2026-12-15T11:00:00.000000Z',
                 'duree_min': 120, 'content_hash': '0123456789abcdef', 'rules_version': rules.RULES_VERSION,
                 'scope': [],
                 'paper': [{'slot_id': 'MATH-101.X.Q07', 'item_id': 'MATH-101.X.Q07/a2', 'points': 4},
                           {'slot_id': 'MATH-101.X.P3', 'item_id': 'MATH-101.X.P3/a', 'points': 20}]},
        module_id='MATH-101', ref_id='MATH-101.EXAM', event_id=ATTEMPT_ID),
    'answer_saved': dict(
        payload={'answers': [{'item_id': 'MATH-101.X.Q07/a2', 'part': '', 'raw': '[-3 ; +inf['},
                             {'item_id': 'MATH-101.X.P3/a', 'part': 'c', 'raw': 'rédigé sur papier'},
                             {'item_id': 'MATH-101.X.Q01/b', 'part': '', 'raw': [0, 2]},
                             {'item_id': 'MATH-101.X.P3/a', 'part': 'a', 'raw': None}]},
        module_id='MATH-101', ref_id=ATTEMPT_ID),
    'attempt_submitted': dict(
        payload={'assessment_id': 'MATH-101.EXAM', 'kind': 'examen', 'attempt_no': 1, 'closed_by': 'rendu',
                 'sans_aide': True, 'duration_s': 5400.5, 'rules_version': rules.RULES_VERSION,
                 'content_hash': '0123456789abcdef',
                 'parts': [{'item_id': 'MATH-101.X.Q07/a2', 'slot_id': 'MATH-101.X.Q07', 'part': '',
                            'type': 'ensemble', 'niveau': 3, 'competences': ['MATH-101:inequations'],
                            'points': 4, 'auto': True, 'raw': '[-3 ; +inf[', 'status': 'correct',
                            'awarded': 4, 'error_tag': None, 'cle': '[-3 ; +inf['},
                           {'item_id': 'MATH-101.X.P3/a', 'slot_id': 'MATH-101.X.P3', 'part': 'c',
                            'type': 'ouverte', 'niveau': 4, 'competences': ['MATH-101:calcul_litteral'],
                            'points': 8, 'auto': False, 'raw': 'rédigé sur papier', 'status': 'en_attente',
                            'awarded': 0, 'error_tag': None, 'cle': ''}],
                 'tardif': [{'item_id': 'MATH-101.X.Q07/a2', 'part': '', 'raw': '[-2 ; +inf['}]},
        module_id='MATH-101', ref_id=ATTEMPT_ID),
    'rubric_graded': dict(
        payload={'source': 'ia', 'empreinte': '3f9a0c1d2e4b',
                 'grades': [{'item_id': 'MATH-101.X.P3/a', 'part': 'c', 'critere': 0, 'ok': True},
                            {'item_id': 'MATH-101.X.P3/a', 'part': 'c', 'critere': 1, 'ok': False}],
                 'commentaire': 'Critère 2 : identité non utilisée.', 'correcteur': ''},
        module_id='MATH-101', ref_id=ATTEMPT_ID),
    'defense_graded': dict(
        payload={'source': 'humain', 'empreinte': 'abcdef012345',
                 'grades': [{'question': 0, 'ok': True}, {'question': 1, 'ok': True}, {'question': 2, 'ok': False}],
                 'commentaire': '', 'correcteur': 'Mme Durand'},
        ref_id='PRJ-M01'),
    'error_tagged': dict(payload={'item_id': 'MATH-101.X.Q07/a2', 'part': '', 'tag': 'signe:oubli'},
                         module_id='MATH-101', ref_id=ATTEMPT_ID),
    'lab_run': dict(payload={'passed': 2, 'total': 3, 'failures': ['test_message_formate : message attendu'],
                             'source_sha256': SHA64, 'duration_s': 0.42, 'origine': 'local'},
                    module_id='INFO-101', ref_id='INFO-101.C2.L01'),
    'project_updated': dict(payload={'statut': 'rendu', 'liens': ['https://github.com/eleve/prj-m01'],
                                     'controles': {'a': '250', 'b': '1.2275'}, 'note': 'Notebook rendu.',
                                     'empreinte': '0a1b2c3d4e5f'},
                            ref_id='PRJ-M01'),
    'time_logged': dict(payload={'activite': 'lecon', 'secondes': 600, 'source': 'mesure', 'jour': '2026-12-15'},
                        module_id='MATH-101'),
    'tutor_report': dict(payload={'notions': ['puissances'],
                                  'erreurs': [{'etiquette': 'puissance:exposants_additionnes', 'commentaire': LATEX_TEXT}],
                                  'a_retravailler': ['MATH-101:puissances'], 'resume': LATEX_TEXT},
                         module_id='MATH-101', ref_id='MATH-101.C2'),
    'item_disputed': dict(payload={'attempt_id': ATTEMPT_ID, 'raw': '[-3 ; +inf[', 'commentaire': 'Clé discutable.'},
                          module_id='MATH-101', ref_id='MATH-101.X.Q07/a2'),
}

# One invalid payload per kind (the rest of the payload is the valid sample).
BAD_CHANGES: dict[str, dict] = {
    'enrollment_started': {'mode_hebdo': 11},
    'week_mode_set': {'semaine': '2026-51'},
    'section_read': {'lu': True},
    'checkpoint_answered': {'status': 'bon'},
    'exercise_answered': {'answers': {'A': '1'}},
    'hint_revealed': {'index': -1},
    'solution_revealed': {'raison': 'fatigue'},
    'attempt_started': {'kind': 'dossier'},
    'answer_saved': {'answers': [{'item_id': 'MATH-101.X.Q07/a2', 'part': '', 'raw': 3}]},
    'attempt_submitted': {'closed_by': 'fini'},
    'rubric_graded': {'source': 'eleve'},
    'defense_graded': {'source': 'auto_evaluation'},
    'error_tagged': {'tag': ''},
    'lab_run': {'passed': 4},
    'project_updated': {'empreinte': None},
    'time_logged': {'secondes': -5},
    'tutor_report': {'notions': 'puissances'},
    'item_disputed': {'attempt_id': 'abc'},
}


def build(kind: str, *, payload: dict | None = None, now: datetime = FIXED_NOW, index: int = 0,
          event_id: str | None = None, **overrides: object) -> Event:
    """Build a sample event of `kind` with new_event; overrides replace module_id, ref_id, user_id."""
    sample = copy.deepcopy(SAMPLES[kind])
    body = sample['payload'] if payload is None else payload
    module_id = overrides.get('module_id', sample.get('module_id'))
    ref_id = overrides.get('ref_id', sample.get('ref_id'))
    if event_id is None:
        event_id = sample.get('event_id') or ev.expected_event_id(kind, ref_id, body) or ev.new_event_id()
    return ev.new_event(kind, payload=body, now=now, index=index, event_id=event_id,
                        module_id=module_id, ref_id=ref_id,
                        user_id=overrides.get('user_id', 'default'))   # type: ignore[arg-type]


def test_kinds_and_schemas_cover_the_spec_table():
    assert ev.KINDS == frozenset(SAMPLES) == frozenset(ev.PAYLOAD_SCHEMAS) == frozenset(BAD_CHANGES)
    assert len(ev.KINDS) == 18
    assert ev.DETERMINISTIC_KINDS == {'enrollment_started', 'section_read', 'attempt_submitted', 'tutor_report'}
    assert ev.SCHEMA_V == 2
    assert set(ev.KIND_RULES) == ev.KINDS


@pytest.mark.parametrize('kind', sorted(SAMPLES))
def test_every_kind_validates_its_sample(kind):
    event = build(kind)
    ev.validate_event(event)
    assert event.kind == kind and event.schema_v == 2 and event.user_id == 'default'
    assert event.ts == '2026-12-15T09:00:00.000000Z'


@pytest.mark.parametrize('kind', sorted(BAD_CHANGES))
def test_every_kind_rejects_a_bad_payload(kind):
    payload = copy.deepcopy(SAMPLES[kind]['payload'])
    payload.update(BAD_CHANGES[kind])
    with pytest.raises(EventError, match='payload'):
        build(kind, payload=payload)


@pytest.mark.parametrize('kind,key', [(kind, key) for kind in sorted(SAMPLES)
                                      for key in SAMPLES[kind]['payload']
                                      if '(optional)' not in ev.PAYLOAD_SCHEMAS[kind][key]])
def test_every_required_key_is_required(kind, key):
    payload = copy.deepcopy(SAMPLES[kind]['payload'])
    del payload[key]
    with pytest.raises(EventError, match='obligatoire absent'):
        build(kind, payload=payload)


@pytest.mark.parametrize('kind', sorted(SAMPLES))
def test_unknown_payload_key_is_refused(kind):
    payload = copy.deepcopy(SAMPLES[kind]['payload'])
    payload['pct_auto'] = 92.0      # attempt figures are never stored (§7.1)
    with pytest.raises(EventError, match='champ inconnu'):
        build(kind, payload=payload)


@pytest.mark.parametrize('kind,key,value', [
    ('attempt_started', 'attempt_no', True),            # bool is not an int
    ('attempt_started', 'attempt_no', 0),
    ('attempt_started', 'content_hash', '0123456789ABCDEF'),
    ('attempt_started', 'deadline', '2026-12-15 11:00:00'),
    ('attempt_started', 'scope', ['MATH-1O1']),
    ('attempt_submitted', 'duration_s', '10'),
    ('attempt_submitted', 'tardif', None),
    ('exercise_answered', 'awarded', 2),                 # more than points
    ('exercise_answered', 'error_tags', [None]),
    ('lab_run', 'source_sha256', 'abc'),
    ('lab_run', 'origine', 'distant'),
    ('time_logged', 'secondes', 600.5),
    ('time_logged', 'secondes', rules.MAX_TIME_EVENT_S + 1),
    ('time_logged', 'jour', '2026-02-30'),
    ('week_mode_set', 'semaine', '2026-W54'),
    ('enrollment_started', 'mode_hebdo', '12'),
    ('rubric_graded', 'empreinte', '3f9a0c1d2e4'),
    ('defense_graded', 'grades', [{'question': 0, 'ok': 1}]),
    ('project_updated', 'controles', {'a': None}),
    ('project_updated', 'controles', {'': '250'}),
    ('item_disputed', 'raw', {'a': 1}),
])
def test_wrong_types_and_values_are_refused(kind, key, value):
    payload = copy.deepcopy(SAMPLES[kind]['payload'])
    payload[key] = value
    with pytest.raises(EventError):
        build(kind, payload=payload)


def test_attempt_submitted_part_rows_are_checked():
    payload = copy.deepcopy(SAMPLES['attempt_submitted']['payload'])
    payload['parts'][0]['type'] = 'probleme'          # a part is never a probleme
    with pytest.raises(EventError, match=r'parts\[0\]\.type'):
        build('attempt_submitted', payload=payload)
    payload = copy.deepcopy(SAMPLES['attempt_submitted']['payload'])
    payload['parts'][0]['awarded'] = 5
    with pytest.raises(EventError, match='awarded'):
        build('attempt_submitted', payload=payload)
    payload = copy.deepcopy(SAMPLES['attempt_submitted']['payload'])
    payload['parts'][0]['niveau'] = 5
    with pytest.raises(EventError):
        build('attempt_submitted', payload=payload)


def test_payload_consistency_rules():
    payload = copy.deepcopy(SAMPLES['attempt_started']['payload'])
    payload['deadline'] = '2026-12-15T08:59:59.999999Z'
    with pytest.raises(EventError, match='deadline'):
        build('attempt_started', payload=payload)
    payload = copy.deepcopy(SAMPLES['attempt_started']['payload'])
    payload['kind'] = 'quiz'                           # ref_id is MATH-101.EXAM
    with pytest.raises(EventError, match='ref_id'):
        build('attempt_started', payload=payload)
    payload = copy.deepcopy(SAMPLES['attempt_submitted']['payload'])
    payload['assessment_id'] = 'MATH-101.C2.QUIZ'      # kind is examen
    with pytest.raises(EventError, match='assessment_id'):
        build('attempt_submitted', payload=payload)
    payload = copy.deepcopy(SAMPLES['project_updated']['payload'])
    del payload['empreinte']                           # required for 'rendu' only
    with pytest.raises(EventError, match='empreinte'):
        build('project_updated', payload=payload)
    payload['statut'] = 'en_cours'
    assert build('project_updated', payload=payload).payload['statut'] == 'en_cours'


@pytest.mark.parametrize('assessment_id,kind,module_id', [
    ('DIAG-MATH', 'diagnostic_initial', None),
    ('MATH-101.C2.DIAG', 'diagnostic_chapitre', 'MATH-101'),
    ('MATH-101.C2.QUIZ', 'quiz', 'MATH-101'),
    ('MATH-101.EXAM', 'examen', 'MATH-101'),
    ('MATH-101.REEVAL', 'reevaluation', 'MATH-101'),
    ('CUM-T01', 'cumulatif', None),
    ('RAPPEL', 'rappel', None),
])
def test_every_attempt_kind_and_its_module(assessment_id, kind, module_id, make_id):
    payload = copy.deepcopy(SAMPLES['attempt_started']['payload'])
    payload['kind'] = kind
    attempt_id = make_id()
    started = build('attempt_started', payload=payload, ref_id=assessment_id, module_id=module_id,
                    event_id=attempt_id)
    assert started.event_id == attempt_id
    submitted_payload = copy.deepcopy(SAMPLES['attempt_submitted']['payload'])
    submitted_payload.update(assessment_id=assessment_id, kind=kind)
    submitted = build('attempt_submitted', payload=submitted_payload, ref_id=attempt_id, module_id=module_id)
    assert submitted.event_id == ev.submission_event_id(attempt_id)
    wrong_module = 'FIN-101' if module_id else 'MATH-101'
    with pytest.raises(EventError, match='module_id'):
        build('attempt_started', payload=payload, ref_id=assessment_id, module_id=wrong_module, event_id=attempt_id)
    with pytest.raises(EventError, match='module_id'):
        build('attempt_submitted', payload=submitted_payload, ref_id=attempt_id, module_id=wrong_module)


def test_module_and_ref_rules():
    with pytest.raises(EventError, match='module_id'):
        build('section_read', module_id='FIN-101')                 # ref is MATH-101.C2.S1
    with pytest.raises(EventError, match='module_id'):
        build('section_read', module_id=None)
    with pytest.raises(EventError, match='ref_id'):
        build('section_read', ref_id=None)
    with pytest.raises(EventError, match='ref_id'):
        build('hint_revealed', ref_id='MATH-101.X.Q07/a2')          # exam items have no hints
    with pytest.raises(EventError, match='ref_id'):
        build('exercise_answered', ref_id='MATH-101.C2.Q03')        # a quiz item is not an exercise
    with pytest.raises(EventError, match='ref_id'):
        build('lab_run', ref_id='INFO-101.C2.E12')
    with pytest.raises(EventError, match='module_id'):
        build('enrollment_started', module_id='MATH-101')
    with pytest.raises(EventError, match='ref_id'):
        build('time_logged', ref_id='MATH-101.C2')
    with pytest.raises(EventError, match='module_id'):
        build('defense_graded', module_id='FIN-101')               # a project has no module
    with pytest.raises(EventError, match='module_id'):
        build('time_logged', module_id='MATH-1O1')
    with pytest.raises(EventError, match='ref_id'):
        build('answer_saved', ref_id='MATH-101.EXAM')              # the attempt id, not the assessment
    # accepted forms
    assert build('lab_run', ref_id='INFO-101.X.L01').ref_id == 'INFO-101.X.L01'
    assert build('rubric_graded', ref_id='PRO-101.DOSSIER', module_id='PRO-101').module_id == 'PRO-101'
    assert build('rubric_graded', ref_id='PRJ-M01', module_id=None).module_id is None
    assert build('defense_graded', ref_id='REC-501.DOSSIER', module_id='REC-501').ref_id == 'REC-501.DOSSIER'
    assert build('time_logged', module_id=None).module_id is None
    assert build('tutor_report', ref_id=None, module_id=None).ref_id is None
    assert build('tutor_report', ref_id=None, module_id='FIN-101').module_id == 'FIN-101'
    assert build('item_disputed', ref_id='DIAG-MATH.Q01', module_id=None).module_id is None
    assert build('item_disputed', ref_id='MATH-101.C2.E07/1', module_id='MATH-101').ref_id == 'MATH-101.C2.E07/1'
    assert build('error_tagged', module_id=None).module_id is None


# --- ids ---------------------------------------------------------------------------------------------------

def test_deterministic_ids_are_frozen():
    # These values are stored in real logs: the namespace and the parts must never change.
    assert ev.deterministic_id('enrol') == '3fd5aa41-30b9-5bc5-a35f-903fa358112b'
    assert ev.enrollment_event_id() == ev.deterministic_id('enrol')
    assert ev.section_read_event_id('MATH-101.C2.S1') == 'd261e279-d712-5236-8743-9de87daf80f4'
    assert ev.section_read_event_id('MATH-101.C2.S1') == ev.deterministic_id('section_read', 'MATH-101.C2.S1')
    assert ev.submission_event_id(ATTEMPT_ID) == 'f4bc90ec-3a11-525e-ab8e-c019eaa693e1'
    assert ev.submission_event_id(ATTEMPT_ID) == ev.deterministic_id(ATTEMPT_ID, 'submitted')
    payload = SAMPLES['tutor_report']['payload']
    assert ev.tutor_report_event_id(payload) == ev.deterministic_id('tutor_report', ev.payload_sha(payload))
    assert ev.deterministic_id('a', 'b') != ev.deterministic_id('b', 'a')
    assert uuid.UUID(ev.deterministic_id('enrol')).version == 5
    with pytest.raises(EventError):
        ev.deterministic_id()


def test_expected_event_id():
    for kind in sorted(ev.KINDS):
        sample = SAMPLES[kind]
        expected = ev.expected_event_id(kind, sample.get('ref_id'), sample['payload'])
        assert (expected is not None) == (kind in ev.DETERMINISTIC_KINDS)


@pytest.mark.parametrize('kind', sorted(ev.DETERMINISTIC_KINDS))
def test_deterministic_kinds_refuse_a_random_id(kind):
    with pytest.raises(EventError, match='event_id'):
        build(kind, event_id=ev.new_event_id())


@pytest.mark.parametrize('kind', sorted(ev.KINDS - ev.DETERMINISTIC_KINDS))
def test_random_kinds_need_a_canonical_uuid4(kind):
    assert build(kind, event_id=ev.new_event_id()).kind == kind
    bad_ids = [
        str(uuid.uuid4()).upper(),                          # not canonical
        uuid.uuid4().hex,                                   # no hyphens
        str(uuid.uuid1()),                                  # wrong version
        ev.deterministic_id(kind, SAMPLES[kind].get('ref_id')),   # counter-like det. id (defect C1)
        'ev-1', '',
    ]
    for bad in bad_ids:
        with pytest.raises(EventError, match='event_id'):
            build(kind, event_id=bad)


def test_new_event_id_and_fixed_uuid4_are_uuid4():
    ids = {ev.new_event_id() for _ in range(100)}
    assert len(ids) == 100 and all(ev.is_uuid4(value) for value in ids)
    assert ev.is_uuid4(fixed_uuid4(1)) and ev.is_uuid4(ATTEMPT_ID)
    assert not ev.is_uuid4(None) and not ev.is_uuid4(42)


def test_section_read_is_idempotent_by_id():
    first = build('section_read', now=FIXED_NOW)
    again = build('section_read', now=FIXED_NOW + timedelta(days=3))
    assert first.event_id == again.event_id                     # the store inserts once
    other = build('section_read', ref_id='MATH-101.C2.S2')
    assert other.event_id != first.event_id


def test_tutor_report_id_follows_the_payload():
    payload = copy.deepcopy(SAMPLES['tutor_report']['payload'])
    first = build('tutor_report', payload=payload)
    reordered = dict(reversed(list(payload.items())))
    assert build('tutor_report', payload=reordered).event_id == first.event_id
    payload['resume'] = 'autre résumé'
    assert build('tutor_report', payload=payload).event_id != first.event_id


# --- ts and ordering --------------------------------------------------------------------------------------------

def test_utc_ts_fixed_width_and_conversion():
    assert ev.utc_ts(FIXED_NOW) == '2026-12-15T09:00:00.000000Z'
    paris = datetime(2026, 12, 15, 10, 0, tzinfo=timezone(timedelta(hours=1)))
    assert ev.utc_ts(paris) == '2026-12-15T09:00:00.000000Z'
    assert ev.utc_ts(datetime(5, 1, 2, 3, 4, 5, 6, tzinfo=timezone.utc)) == '0005-01-02T03:04:05.000006Z'
    assert ev.utc_ts(FIXED_NOW, 7) == '2026-12-15T09:00:00.000007Z'
    end_of_second = datetime(2026, 12, 31, 23, 59, 59, 999999, tzinfo=timezone.utc)
    assert ev.utc_ts(end_of_second, 1) == '2027-01-01T00:00:00.000000Z'
    for value in (FIXED_NOW, end_of_second, paris):
        assert len(ev.utc_ts(value)) == 27
        assert ev.parse_ts(ev.utc_ts(value)) == value
    assert ev.parse_ts('2026-12-15T09:00:00.000007Z').tzinfo is timezone.utc


@pytest.mark.parametrize('bad', [datetime(2026, 12, 15, 9, 0), '2026-12-15', None])
def test_utc_ts_refuses_naive_or_non_datetime(bad):
    with pytest.raises(EventError):
        ev.utc_ts(bad)
    with pytest.raises(EventError):
        build('time_logged', now=bad)


@pytest.mark.parametrize('index', [-1, True, 1.5])
def test_utc_ts_refuses_bad_index(index):
    with pytest.raises(EventError):
        ev.utc_ts(FIXED_NOW, index)


@pytest.mark.parametrize('ts', ['2026-12-15T09:00:00Z', '2026-12-15T09:00:00.000000+00:00',
                                '2026-12-15 09:00:00.000000Z', '2026-13-15T09:00:00.000000Z',
                                '2026-12-15T09:00:00.000000Z\n'])
def test_bad_ts_is_refused(ts):
    with pytest.raises(EventError):
        ev.parse_ts(ts)
    with pytest.raises(EventError, match='ts'):
        ev.validate_event(Event(**{**ev.event_to_dict(build('lab_run')), 'ts': ts}))


def test_batch_order_is_creation_order_whatever_the_ids():
    rng = random.Random(7)
    start = datetime(2026, 12, 15, 9, 0, 59, 999998, tzinfo=timezone.utc)   # crosses a second boundary
    built = []
    for index in range(6):
        event_id = str(uuid.UUID(int=rng.getrandbits(128), version=4))
        built.append(build('time_logged', now=start, index=index, event_id=event_id))
    assert [event.ts for event in built] == sorted(event.ts for event in built)
    assert len({event.ts for event in built}) == 6
    shuffled = built[:]
    rng.shuffle(shuffled)
    assert sorted(shuffled, key=ev.order_key) == built


def test_stamp_batch():
    first = build('lab_run', event_id=fixed_uuid4(9))      # the larger id
    second = build('time_logged', event_id=fixed_uuid4(1))
    later = FIXED_NOW + timedelta(minutes=5)
    stamped = ev.stamp_batch([first, second], later)
    assert [event.ts for event in stamped] == ['2026-12-15T09:05:00.000000Z', '2026-12-15T09:05:00.000001Z']
    assert [event.event_id for event in stamped] == [first.event_id, second.event_id]
    assert sorted(stamped, key=ev.order_key) == list(stamped)
    for event in stamped:
        ev.validate_event(event)


# --- strings, size, JSON ----------------------------------------------------------------------------------------

@pytest.mark.parametrize('where', ['value', 'key', 'nested', 'ref_id', 'user_id'])
def test_nul_character_is_refused(where):
    payload = copy.deepcopy(SAMPLES['tutor_report']['payload'])
    overrides: dict = {}
    if where == 'value':
        payload['resume'] = 'avant\x00après'
    elif where == 'key':
        payload['res\x00ume'] = payload.pop('resume')
    elif where == 'nested':
        payload['notions'] = ['ok', 'a\x00b']
    elif where == 'ref_id':
        overrides['ref_id'] = 'MATH-101.C2\x00'
    else:
        overrides['user_id'] = 'default\x00'
    with pytest.raises(EventError, match='NUL'):
        build('tutor_report', payload=payload, **overrides)


def test_nul_in_a_hand_built_event_is_refused():
    event = build('lab_run')
    forged = Event(**{**ev.event_to_dict(event), 'payload': {**event.payload, 'failures': ['x\x00']}})
    with pytest.raises(EventError, match='NUL'):
        ev.validate_event(forged)


def test_lone_surrogate_is_refused():
    payload = copy.deepcopy(SAMPLES['tutor_report']['payload'])
    payload['resume'] = 'a\ud800b'
    with pytest.raises(EventError, match='UTF-8'):
        build('tutor_report', payload=payload, event_id=ev.new_event_id())


def test_size_cap():
    payload = copy.deepcopy(SAMPLES['tutor_report']['payload'])
    payload['resume'] = 'é' * 20000                    # 40 kB in UTF-8: accepted
    assert build('tutor_report', payload=payload).payload['resume'] == 'é' * 20000
    payload['resume'] = 'é' * (rules.MAX_EVENT_BYTES // 2)
    with pytest.raises(EventError, match='volumineux'):
        build('tutor_report', payload=payload)


@pytest.mark.parametrize('value', [math.nan, math.inf, -math.inf])
def test_non_finite_numbers_are_refused(value):
    payload = copy.deepcopy(SAMPLES['lab_run']['payload'])
    payload['duration_s'] = value
    with pytest.raises(EventError):
        build('lab_run', payload=payload)


@pytest.mark.parametrize('kind, key, value', [
    ('lab_run', 'duration_s', 10 ** 400),                   # STORE-06: no float, isfinite overflows
    ('lab_run', 'duration_s', -(10 ** 30)),
    ('lab_run', 'passed', 10 ** 400),
    ('exercise_answered', 'points', 10 ** 400),
], ids=['duree-10e400', 'duree-moins-10e30', 'passed-10e400', 'points-10e400'])
def test_huge_integers_are_an_event_error(kind, key, value):
    payload = copy.deepcopy(SAMPLES[kind]['payload'])
    payload[key] = value
    with pytest.raises(EventError, match='trop grand'):
        build(kind, payload=payload)
    row = ev.event_to_row(build(kind))
    row['payload'] = json.dumps({**SAMPLES[kind]['payload'], key: value})
    with pytest.raises(EventError):
        ev.event_from_row(row, validate=True)
    largest = copy.deepcopy(SAMPLES['lab_run']['payload'])
    largest['duration_s'] = ev.MAX_SAFE_INT
    build('lab_run', payload=largest)                          # the largest exact integer is still a number


@pytest.mark.parametrize('kind, key, value', [
    ('enrollment_started', 'date', '9999-12-31'),          # STORE-07: the reducer overflows near year 9999
    ('enrollment_started', 'date', '0001-01-01'),
    ('time_logged', 'jour', '9999-12-31'),
    ('week_mode_set', 'semaine', '9999-W52'),
    ('attempt_started', 'deadline', '9999-12-31T23:59:59.000000Z'),
    ('attempt_started', 'started_at', '0001-01-01T00:00:00.000000Z'),
])
def test_dates_far_outside_the_course_are_refused(kind, key, value):
    payload = copy.deepcopy(SAMPLES[kind]['payload'])
    payload[key] = value
    with pytest.raises(EventError):
        build(kind, payload=payload)
    with pytest.raises(EventError, match='ts'):
        ev.validate_event(Event(**{**ev.event_to_dict(build('lab_run')), 'ts': '9999-12-31T23:59:59.000000Z'}))
    assert ev.parse_ts('2099-12-31T23:59:59.999999Z').year == ev.YEAR_MAX


def test_non_json_values_are_refused():
    payload = copy.deepcopy(SAMPLES['tutor_report']['payload'])
    payload['notions'] = {'a', 'b'}
    with pytest.raises(EventError):
        build('tutor_report', payload=payload, event_id=ev.new_event_id())
    with pytest.raises(EventError):
        ev.new_event('time_logged', payload=['not', 'a', 'mapping'], now=FIXED_NOW,  # type: ignore[arg-type]
                     event_id=ev.new_event_id())


def test_unknown_kind_and_schema_version_are_refused():
    with pytest.raises(EventError, match='inconnu'):
        ev.new_event('exam_validated', payload={}, now=FIXED_NOW, event_id=ev.new_event_id())
    event = build('lab_run')
    with pytest.raises(EventError, match='schema_v'):
        ev.validate_event(Event(**{**ev.event_to_dict(event), 'schema_v': 1}))
    with pytest.raises(EventError, match='schema_v'):
        ev.validate_event(Event(**{**ev.event_to_dict(event), 'schema_v': True}))
    with pytest.raises(EventError):
        ev.validate_event({'kind': 'lab_run'})      # type: ignore[arg-type]


def test_payload_json_is_canonical():
    assert ev.payload_json({'b': 1, 'a': [1, 2], 'é': 'ü'}) == '{"a":[1,2],"b":1,"é":"ü"}'
    assert ev.payload_json({'t': (0, 2)}) == '{"t":[0,2]}'
    assert ev.payload_sha({'b': 1, 'a': 2}) == ev.payload_sha({'a': 2, 'b': 1})
    assert ev.payload_sha({}) == hashlib.sha256(b'{}').hexdigest()
    with pytest.raises(ValueError):
        ev.payload_json({'x': math.nan})


def test_payload_is_canonicalised_to_json_types():
    payload = copy.deepcopy(SAMPLES['answer_saved']['payload'])
    payload['answers'][2]['raw'] = (0, 2)             # a RawAnswer tuple from the engine
    event = build('answer_saved', payload=payload)
    assert event.payload['answers'][2]['raw'] == [0, 2]
    assert normalize_raw(event.payload['answers'][2]['raw']) == (0, 2)
    assert event == ev.event_from_row(json.loads(json.dumps(ev.event_to_row(event))))


@pytest.mark.parametrize('kind', sorted(SAMPLES))
def test_json_round_trip_every_kind(kind):
    event = build(kind)
    row = ev.event_to_row(event)
    assert set(row) == {'event_id', 'user_id', 'ts', 'kind', 'module_id', 'ref_id', 'schema_v', 'payload'}
    assert isinstance(row['payload'], str) and row['payload'] == ev.payload_json(event.payload)
    stored = json.loads(json.dumps(row, ensure_ascii=False))         # what a backend gives back
    stored.update(seq=42, synced=1)                                   # extra columns are ignored
    assert ev.event_from_row(stored) == event
    exported = ev.event_to_dict(event, include_user=False)
    assert set(exported) == {'event_id', 'ts', 'kind', 'module_id', 'ref_id', 'schema_v', 'payload'}
    back = ev.event_from_dict(json.loads(json.dumps(exported)), user_id='default')
    assert back == event
    assert ev.payload_sha(back.payload) == ev.payload_sha(event.payload)


def test_round_trip_with_accents_and_latex():
    payload = {'attempt_id': None, 'raw': LATEX_TEXT, 'commentaire': LATEX_TEXT + ' « sous-jacent »'}
    event = build('item_disputed', payload=payload)
    row = ev.event_to_row(event)
    assert 'Écart-type' in row['payload'] and 'cœur' in row['payload'] and 'l’émetteur' in row['payload']
    assert '\\u00c9' not in row['payload']                            # ensure_ascii=False
    assert '\\\\dfrac' in row['payload']                              # one JSON-escaped backslash
    for text in (json.dumps(row), json.dumps(row, ensure_ascii=False)):
        back = ev.event_from_row(json.loads(text))
        assert back == event
        assert back.payload['raw'] == LATEX_TEXT
        assert '\\neq' in back.payload['raw'] and '\n' in back.payload['raw']
    assert ev.event_from_row({**row, 'payload': row['payload'].encode('utf-8')}) == event


def test_event_from_dict_errors():
    row = ev.event_to_row(build('lab_run'))
    with pytest.raises(EventError, match='absent'):
        ev.event_from_dict({k: v for k, v in row.items() if k != 'kind'})
    with pytest.raises(EventError, match='JSON'):
        ev.event_from_dict({**row, 'payload': '{pas du json'})
    with pytest.raises(EventError, match='objet'):
        ev.event_from_dict({**row, 'payload': '[1, 2]'})
    lenient = ev.event_from_dict({**row, 'payload': '{"inconnu": 1}'}, validate=False)
    assert lenient.payload == {'inconnu': 1}
    with pytest.raises(EventError):
        ev.validate_event(lenient)
    without_user = {k: v for k, v in row.items() if k != 'user_id'}
    assert ev.event_from_dict(without_user).user_id == 'default'
    assert ev.event_from_dict(without_user, user_id='autre').user_id == 'autre'


# --- receipts --------------------------------------------------------------------------------------------------------

def test_receipt_round_trip():
    event = build('lab_run')
    receipt = ev.make_receipt(event)
    prefix, body, check = receipt.split('.')
    assert prefix == 'QA2' and len(check) == 12 and '=' not in body
    raw = base64.urlsafe_b64decode(body + '=' * (-len(body) % 4))
    assert raw.decode('utf-8') == ev.event_json(event)
    assert check == hashlib.sha256(raw).hexdigest()[:12]
    assert ev.parse_receipt(receipt) == event
    # copied from a terminal: label, wrapped lines, trailing text
    wrapped = '\n'.join(receipt[i:i + 60] for i in range(0, len(receipt), 60))
    pasted = f'Reçu (non infalsifiable) :\n  {wrapped}  \n(colle-le dans l’écran Lab)'
    assert ev.parse_receipt(pasted) == event


def test_receipt_is_checksummed():
    event = build('lab_run')
    receipt = ev.make_receipt(event)
    prefix, body, check = receipt.split('.')
    position = len(body) // 2
    flipped = body[:position] + ('A' if body[position] != 'A' else 'B') + body[position + 1:]
    with pytest.raises(EventError):
        ev.parse_receipt(f'{prefix}.{flipped}.{check}')
    with pytest.raises(EventError):
        ev.parse_receipt(receipt[:len(receipt) // 2])
    with pytest.raises(EventError):
        ev.parse_receipt('QA1.' + receipt[4:])
    with pytest.raises(EventError):
        ev.parse_receipt('')
    with pytest.raises(EventError):
        ev.parse_receipt(None)        # type: ignore[arg-type]


def test_receipt_carries_only_lab_runs():
    with pytest.raises(EventError, match='lab_run'):
        ev.make_receipt(build('attempt_submitted'))
    # a well-formed receipt around another kind is refused too
    raw = ev.event_json(build('attempt_submitted')).encode('utf-8')
    body = base64.urlsafe_b64encode(raw).decode('ascii').rstrip('=')
    forged = f'QA2.{body}.{hashlib.sha256(raw).hexdigest()[:12]}'
    with pytest.raises(EventError, match='lab'):
        ev.parse_receipt(forged)


def test_receipt_content_is_validated():
    event = build('lab_run')
    data = ev.event_to_dict(event)
    data['payload'] = {**data['payload'], 'passed': 5}          # passed > total
    raw = json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')
    body = base64.urlsafe_b64encode(raw).decode('ascii').rstrip('=')
    with pytest.raises(EventError, match='passed'):
        ev.parse_receipt(f'QA2.{body}.{hashlib.sha256(raw).hexdigest()[:12]}')


def test_receipt_pasted_twice_is_the_same_event():
    event = build('lab_run')
    first = ev.parse_receipt(ev.make_receipt(event))
    second = ev.parse_receipt(ev.make_receipt(event))
    assert first == second == event
    assert ev.payload_sha(first.payload) == ev.payload_sha(event.payload)   # no conflict with the pushed copy


# --- Adversarial review: hostile nesting never escapes as anything but EventError ----------------------

def _receipt_of(raw: bytes) -> str:
    body = base64.urlsafe_b64encode(raw).decode('ascii').rstrip('=')
    return f'QA2.{body}.{hashlib.sha256(raw).hexdigest()[:12]}'


@pytest.mark.parametrize('depth', [60, 200_000])
def test_deeply_nested_receipt_is_an_event_error(depth):
    # A checksummed receipt whose JSON nests too deep: json.loads raises RecursionError (any depth on
    # Python 3.11, very deep on 3.13); the contract of parse_receipt is EventError only.
    raw = ('{"kind":"lab_run","payload":' + '[' * depth + ']' * depth + '}').encode('utf-8')
    with pytest.raises(EventError):
        ev.parse_receipt(_receipt_of(raw))


@pytest.mark.parametrize('depth', [60, 900])
def test_deeply_nested_payload_is_an_event_error(depth):
    # Built from JSON text (a table row, an import file): a nesting that json accepts must still be
    # refused with EventError, never RecursionError, even when the caller's stack is already deep
    # (Streamlit reruns run inside many frames).
    data = {'event_id': ev.tutor_report_event_id({}), 'ts': ev.utc_ts(FIXED_NOW), 'kind': 'tutor_report',
            'module_id': None, 'ref_id': None, 'schema_v': 2,
            'payload': '{"notions":' + '[' * depth + ']' * depth + ',"erreurs":[],"a_retravailler":[],"resume":""}'}

    def nested_call(levels: int) -> None:
        if levels:
            nested_call(levels - 1)
        else:
            ev.event_from_dict(data)

    with pytest.raises(EventError):
        nested_call(400)
