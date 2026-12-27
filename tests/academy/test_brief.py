from __future__ import annotations

# Tests of engine/brief.py (SPEC §10): the session brief in every mode (sections, no key, no solution,
# no unattempted item, criteria but no model solution in correction mode, locked during an attempt),
# the empreinte, and the import of the "qa-rapport" JSON (validation, empreinte mismatch, events).
# The scenarios run on a "marked" copy of the synthetic catalogue of mastery_kit.py, where every
# statement, key, solution and hint carries a recognisable marker, and on the fixture content tree.

import json
import re
from dataclasses import replace
from datetime import timedelta
from pathlib import Path

import pytest
from mastery_kit import T0, Log, build_curriculum, hours, uid

from academy.engine import assessment, brief, dashboard, mastery, rules
from academy.engine.model import Curriculum, Item, Part
from academy.store import events as ev

FIXTURE_CONTENT = Path(__file__).resolve().parent / 'fixtures' / 'content'
FAMILIES = {'calcul': 'Erreur de calcul', 'signe': 'Erreur de signe'}
SECRET_MARKERS = ('CLE[', 'PSOL[', 'SOLUTION[', 'INDICE[', 'CLEFIGEE[')
PROJECT_KEY = re.compile(r'(?<![0-9a-f])250(?![0-9a-f])')
ENONCE = re.compile(r'ENONCE\[([^\]]+)\]')
PRAISE = re.compile(r'(?<!\w)(bravo|félicitations?|excellent\w*|parfait\w*|génial\w*|super|impressionnant\w*|'
                    r'brillant\w*)(?!\w)', re.IGNORECASE)
PROMPT = '# Prompt maître de test\n\n## Partie\nTexte du prompt, `code` et ~~~ tildes.\n'


# =================================================================================================
# Marked catalogue and a world with every kind of target
# =================================================================================================

def _mark_part(part: Part, owner: str, *, key: bool = True) -> Part:
    changes: dict[str, object] = {'solution': f'PSOL[{owner}#{part.id}]'}
    if key and part.type not in ('qcm', 'qcm_multi', 'ordre', 'code', 'ouverte'):
        changes['reponse'] = f'CLE[{owner}#{part.id}]'
    return replace(part, **changes)   # type: ignore[arg-type]


def _mark_item(item: Item) -> Item:
    return replace(item, enonce=f'ENONCE[{item.id}]', solution=f'SOLUTION[{item.id}]',
                   indices=tuple(f'INDICE[{item.id}]{k}' for k in range(len(item.indices))),
                   parts=tuple(_mark_part(part, item.id) for part in item.parts))


def marked_curriculum(*, oral: str = 'soutenance') -> Curriculum:
    """The kit catalogue where every statement, key, solution and hint is marked (project controls keep
    their key 250, needed by the reducer, and checked separately)."""
    curriculum = build_curriculum()
    modules = {}
    for module_id, module in curriculum.modules.items():
        chapters = []
        for chapter in module.chapitres:
            lesson = chapter.lesson
            if lesson is not None:
                lesson = replace(lesson, checkpoints=tuple(replace(cp, part=_mark_part(cp.part, cp.id))
                                                           for cp in lesson.checkpoints))
            quiz = chapter.quiz
            if quiz is not None:
                quiz = replace(quiz, pool=tuple(_mark_item(item) for item in quiz.pool))
            chapters.append(replace(chapter, lesson=lesson, quiz=quiz,
                                    diagnostic=tuple(_mark_item(i) for i in chapter.diagnostic),
                                    exercices=tuple(_mark_item(i) for i in chapter.exercices)))
        examen = module.examen
        if examen is not None:
            examen = replace(examen, slots=tuple(replace(slot, items=tuple(_mark_item(i) for i in slot.items))
                                                  for slot in examen.slots))
        dossier = module.dossier
        if dossier is not None:
            dossier = replace(dossier, format_oral=oral)
        modules[module_id] = replace(module, chapitres=tuple(chapters), examen=examen, dossier=dossier)
    diagnostics = {k: replace(d, items=tuple(_mark_item(i) for i in d.items)) for k, d in curriculum.diagnostics.items()}
    projects = {k: replace(p, controles=tuple(_mark_part(c, k, key=False) for c in p.controles))
                for k, p in curriculum.projects.items()}
    return replace(curriculum, modules=modules, diagnostics=diagnostics, projects=projects, error_families=FAMILIES)


def _submit_marked(log: Log, attempt_id: str, at, **rows_kw) -> None:
    rows = log.rows(attempt_id, **rows_kw)
    for row in rows:
        row['cle'] = f"CLEFIGEE[{row['item_id']}]"
        if row['type'] == 'ouverte':
            row['raw'] = 'Ma démonstration rédigée, étape par étape.'
    log.submit(attempt_id, at, rows=rows)


class World:
    """Enrolled student with: recurring exercise errors, a passed quiz (keys released), an exam
    attempt awaiting its rubric, a project rendu and a dossier rendu."""

    def __init__(self, *, oral: str = 'soutenance') -> None:
        self.c = marked_curriculum(oral=oral)
        log = Log(self.c)
        log.enrol()
        log.take('DIAG-MATH', T0 + timedelta(minutes=5), minutes=10)
        log.study('MATH-101.C1', T0 + hours(1))
        for k, item_id in enumerate(('MATH-101.C1.E01', 'MATH-101.C1.E02', 'MATH-101.C1.E03')):
            log.exercise(item_id, T0 + hours(2) + timedelta(minutes=k), status='incorrect', answer=f'REPONSE{k}',
                         tags=['calcul:report'])
        quiz = log.start('MATH-101.C1.QUIZ', T0 + hours(3), duree_min=20)
        _submit_marked(log, quiz, T0 + hours(3) + timedelta(minutes=15))
        self.quiz = quiz
        exam = log.start('MATH-101.EXAM', T0 + hours(4), duree_min=120)
        wrong = [item for slot, item, _p in log.papers[exam][1] if slot.endswith('Q01')]
        _submit_marked(log, exam, T0 + hours(5), wrong=wrong, tags={wrong[0]: 'signe:moins'})
        self.exam = exam
        log.project('PRJ-M01', T0 + hours(6), 'rendu', controles={'a': '250'})
        log.study('PRO-101.C1', T0 + hours(7))
        log.pass_quiz('PRO-101.C1', T0 + hours(8))
        log.project('PRO-101.DOSSIER', T0 + hours(9), 'rendu', empreinte='0123456789ab')
        self.log = log
        self.now = T0 + hours(10)

    def state(self, **flags) -> mastery.AcademyState:
        return mastery.reduce(self.log.events, self.c, self.now, **flags)

    def attempted(self) -> set[str]:
        state = self.state()
        found = {item_id for item_id, e in state.exercises.items() if e.cycle > 0}
        found.update(entry.item_id for record in state.attempts for entry in record.paper)
        return found


@pytest.fixture(scope='module')
def world() -> World:
    return World()


def all_briefs(world: World) -> dict[str, str]:
    c, state, now = world.c, world.state(), world.now
    calls = {
        'cours': dict(mode='cours', chapter_id='MATH-101.C1'),
        'cours_defaut': dict(mode='cours'),
        'remediation': dict(mode='remediation', module_id='MATH-101'),
        'sources': dict(mode='sources', module_id='MATH-101'),
        'correction': dict(mode='correction'),
        'correction_projet': dict(mode='correction', target_id='PRJ-M01'),
        'correction_dossier': dict(mode='correction', target_id='PRO-101.DOSSIER'),
        'soutenance_projet': dict(mode='soutenance', target_id='PRJ-M01'),
        'soutenance_dossier': dict(mode='soutenance', target_id='PRO-101.DOSSIER'),
        'entretien': dict(mode='entretien', target_id='PRO-101.DOSSIER'),
    }
    return {name: brief.build_brief(c, state, now=now, master_prompt=PROMPT, **kwargs)   # type: ignore[arg-type]
            for name, kwargs in calls.items()}


# =================================================================================================
# Brief
# =================================================================================================

def test_world_has_every_target(world):
    state = world.state()
    record = next(r for r in state.attempts if r.attempt_id == world.exam)
    assert record.decision == 'en_attente' and record.awaiting_rubric
    quiz = next(r for r in state.attempts if r.attempt_id == world.quiz)
    assert quiz.correction_released                      # released keys: still never in a brief
    assert state.projects['PRJ-M01'].statut == 'rendu'
    assert state.projects['PRO-101.DOSSIER'].statut == 'rendu'
    assert [e.tag for e in dashboard.recurring_errors(state, world.now)] == ['calcul:report']
    assert brief.pending_targets(state) == [world.exam, 'PRJ-M01', 'PRO-101.DOSSIER']
    assert brief.pending_targets(state, 'entretien') == ['PRO-101.DOSSIER']


def test_every_mode_has_the_nine_sections_in_order(world):
    for name, text in all_briefs(world).items():
        positions = [text.find(f'\n## {title}\n') for title in brief.SECTION_TITLES]
        assert all(p > 0 for p in positions), name
        assert positions == sorted(positions), name
        assert PROMPT.rstrip() in text, name                       # verbatim
        assert '"format": "qa-rapport"' in text and '"version": 2' in text, name


def test_no_key_solution_or_unattempted_item_in_any_mode(world):
    attempted = world.attempted()
    for name, text in all_briefs(world).items():
        for marker in SECRET_MARKERS:
            assert marker not in text, (name, marker)
        assert not PROJECT_KEY.search(text), name
        shown = set(ENONCE.findall(text))
        assert shown <= attempted, (name, shown - attempted)
        assert not PRAISE.search(text.replace(PROMPT, '')), name
        assert 'corrige.py' not in text, name


def test_snapshot_holds_no_key_and_no_solution(world):
    text = json.dumps(dashboard.snapshot(world.c, world.state(), world.now), ensure_ascii=False)
    for marker in SECRET_MARKERS + ('ENONCE[',):
        assert marker not in text, marker


def test_recurring_errors_section_shows_real_wrong_answers_with_statements(world):
    text = all_briefs(world)['remediation']
    section = text.split('\n## 6. Erreurs récurrentes\n', 1)[1].split('\n## 7.', 1)[0]
    assert 'calcul:report — 3 fois en 30 jours' in section
    assert section.count("Réponse de l'étudiant") == rules.ERROR_EXAMPLES_MAX
    assert 'ENONCE[MATH-101.C1.E03]' in section and 'REPONSE2' in section      # newest first
    assert 'signe:moins' not in section                                         # seen once: not recurring


def test_a_qcm_example_shows_the_chosen_option_and_never_the_file_order():
    # ASM-4: the options were listed in the file's order (key first in 92 % of the bank);
    # ASM-5: the answer was printed 'options 3' (1-based) under options numbered from 0
    from academy.engine import grading
    curriculum = build_curriculum()
    log = Log(curriculum)
    log.enrol()
    qcm_items = ('MATH-101.C1.E05', 'MATH-101.C1.E05', 'MATH-101.C2.E05')          # two different tries on C1.E05
    for k, item_id in enumerate(qcm_items):
        log.exercise(item_id, T0 + hours(2) + timedelta(minutes=k), status='incorrect', tags=['calcul:qcm'])
    now = T0 + hours(3)
    state = mastery.reduce(log.events, curriculum, now)
    text = brief.build_brief(curriculum, state, now=now, master_prompt=PROMPT, mode='remediation',
                             module_id='MATH-101')
    section = text.split('\n## 6. Erreurs récurrentes\n', 1)[1].split('\n## 7.', 1)[0]
    assert 'calcul:qcm' in section and 'options ' not in section.replace('Options (', '')
    assert section.count('option choisie : ') == rules.ERROR_EXAMPLES_MAX
    for event in log.events:
        if event.kind == 'exercise_answered' and event.ref_id in section:
            item = curriculum.item(event.ref_id)
            choices = item.parts[0].choix
            [chosen] = event.payload['answers']['']
            assert f'option choisie : {choices[chosen].texte}' in section
            order = grading.choice_order(len(choices), f'{item.id}|{item.parts[0].id}')
            shown = 'Options (ordre mélangé) : ' + ' ; '.join(choices[index].texte for index in order)
            assert shown in section
    assert 'Options : ' not in section and '0) ' not in section


def test_correction_mode_holds_frozen_answers_and_criteria_not_the_solution(world):
    state = world.state()
    record = next(r for r in state.attempts if r.attempt_id == world.exam)
    text = all_briefs(world)['correction']
    section = text.split('\n## 8. À évaluer\n', 1)[1].split('\n## 9.', 1)[0]
    assert f'- Cible : {world.exam}' in section
    assert f'- Empreinte : {brief.attempt_empreinte(record)}' in section
    assert 'Ma démonstration rédigée, étape par étape.' in section
    assert '0. Raisonnement juste. (1 point)' in section and '1. Conclusion rédigée. (1 point)' in section
    open_items = {p.item_id for p in record.parts if not p.auto}
    assert set(ENONCE.findall(section)) == open_items                           # only the ouverte parts
    assert 'PSOL[' not in section and 'SOLUTION[' not in section and 'CLEFIGEE[' not in section
    assert 'Mode correction.' in text and 'corrigé modèle' in text


def test_correction_mode_on_the_fixture_tree():
    from academy.engine.content import load_curriculum
    curriculum = load_curriculum(FIXTURE_CONTENT, strict=True)
    log = Log(curriculum)
    log.enrol()
    attempt_id = log.start('MATH-101.EXAM', T0 + hours(1), duree_min=120)
    rows = log.rows(attempt_id)
    for row in rows:
        if row['type'] == 'ouverte':
            row['raw'] = 'Je développe le produit puis je conclus.'
    log.submit(attempt_id, T0 + hours(2), rows=rows)
    now = T0 + hours(3)
    state = mastery.reduce(log.events, curriculum, now)
    text = brief.build_brief(curriculum, state, mode='correction', now=now, target_id=attempt_id, master_prompt=PROMPT)
    item = curriculum.item('MATH-101.X.P1/a')
    part_c = next(p for p in item.parts if p.id == 'c')
    for index, critere in enumerate(part_c.criteres):
        assert f'{index}. {critere.texte}' in text
    assert 'Je développe le produit puis je conclus.' in text
    assert part_c.solution.strip()[:40] not in text and 'La perte vaut' not in text
    for part in item.parts:
        if part.reponse:
            assert part.reponse not in text
    assert item.solution not in text


def test_brief_is_locked_during_an_attempt(world):
    log = World().log
    log.start('MATH-101.C2.QUIZ', T0 + hours(9.5), duree_min=20)
    state = mastery.reduce(log.events, log.c, T0 + hours(9.6))
    assert state.open_attempt is not None
    for mode in brief.BRIEF_MODES:
        with pytest.raises(brief.BriefLocked) as caught:
            brief.build_brief(log.c, state, mode=mode, now=T0 + hours(9.6), module_id='MATH-101', master_prompt=PROMPT)
        assert caught.value.message_fr == brief.MSG_BRIEF_LOCKED
    with pytest.raises(brief.ReportError) as caught:
        brief.parse_report(log.c, state, json.dumps(_report(world)), now=T0 + hours(9.6), event_id=uid(5000))
    assert caught.value.message_fr == mastery.MSG_LOCKED


def test_mode_wording_for_committee_and_interview():
    comite = World(oral='comite')
    text = brief.build_brief(comite.c, comite.state(), mode='soutenance', now=comite.now, target_id='PRO-101.DOSSIER',
                             master_prompt=PROMPT)
    assert "comité d'investissement" in text
    interview = World(oral='entretien')
    text = brief.build_brief(interview.c, interview.state(), mode='entretien', now=interview.now, master_prompt=PROMPT)
    assert 'entretien de recrutement' in text and '- Cible : PRO-101.DOSSIER' in text
    assert '0. Question 1 ?' in text and '4. Question 5 ?' in text


@pytest.mark.parametrize('kwargs, message', [
    (dict(mode='bavardage'), 'mode de brief inconnu'),
    (dict(mode='cours', module_id='MATH-999'), 'module inconnu'),
    (dict(mode='cours', chapter_id='MATH-101.C9'), 'chapitre inconnu'),
    (dict(mode='cours', module_id='MATH-102', chapter_id='MATH-101.C1'), "n'appartient pas"),
    (dict(mode='cours', target_id='PRJ-M01'), 'ne porte sur aucune cible'),
    (dict(mode='entretien', target_id='PRJ-M01'), "dossier d'un module"),
    (dict(mode='soutenance', target_id='PRJ-M02'), 'cible inconnue'),
    (dict(mode='correction', target_id=uid(4242)), 'copie inconnue'),
])
def test_brief_arguments_are_checked(world, kwargs, message):
    with pytest.raises(brief.BriefError) as caught:
        brief.build_brief(world.c, world.state(), now=world.now, master_prompt=PROMPT, **kwargs)
    assert message in caught.value.message_fr


def test_brief_needs_a_pending_target():
    log = Log(marked_curriculum())
    log.enrol()
    state = mastery.reduce(log.events, log.c, T0 + hours(1))
    with pytest.raises(brief.BriefError, match='aucune copie ni aucun rendu'):
        brief.build_brief(log.c, state, mode='correction', now=T0 + hours(1), master_prompt=PROMPT)
    with pytest.raises(brief.BriefError, match="n'a pas de rendu"):
        brief.build_brief(log.c, state, mode='soutenance', now=T0 + hours(1), target_id='PRJ-M01', master_prompt=PROMPT)


def test_master_prompt_is_read_from_the_prompt_file(world):
    from academy import paths
    first_line = paths.PROMPT_PATH.read_text(encoding='utf-8').splitlines()[0]
    text = brief.build_brief(world.c, world.state(), mode='cours', now=world.now, chapter_id='MATH-101.C1')
    assert first_line in text


# =================================================================================================
# Empreinte
# =================================================================================================

def test_empreinte_is_canonical_and_matches_the_assessment_engine(world):
    samples = [{'b': 1, 'a': [1, 2]}, [{'item_id': 'X', 'part': 'b', 'raw': 'é'}], 'texte', None, {'n': 1.5}]
    for sample in samples:
        value = brief.empreinte(sample)
        assert re.fullmatch(r'[0-9a-f]{12}', value)
        assert value == assessment.answers_empreinte(sample)
    assert brief.empreinte({'b': 1, 'a': (1, 2)}) == brief.empreinte({'a': [1, 2], 'b': 1})
    assert brief.empreinte({'a': 'x'}) != brief.empreinte({'a': 'y'})
    with pytest.raises(ValueError):
        brief.empreinte({'a': float('nan')})
    record = next(r for r in world.state().attempts if r.attempt_id == world.exam)
    assert brief.attempt_empreinte(record) == assessment.attempt_empreinte(record)
    assert brief.attempt_answers(record) == assessment.open_answers(record)


def test_project_empreinte_comes_from_the_latest_rendu():
    curriculum = marked_curriculum()
    log = Log(curriculum)
    log.enrol()
    now = T0 + hours(1)
    event = assessment.update_project(curriculum, mastery.reduce(log.events, curriculum, now), 'PRJ-M01', now,
                                      statut='rendu', controles={'a': '250'}, liens=['https://exemple.org/x'], note='',
                                      event_id=uid(7000))
    log.events.append(event)
    state = mastery.reduce(log.events, curriculum, now + hours(1))
    assert brief.target_empreinte(curriculum, state, 'PRJ-M01') == event.payload['empreinte']
    assert brief.target_empreinte(curriculum, state, uid(4242)) is None


# =================================================================================================
# Report import
# =================================================================================================

def _report(world: World, **changes: object) -> dict[str, object]:
    record = next(r for r in world.state().attempts if r.attempt_id == world.exam)
    report: dict[str, object] = {
        'format': 'qa-rapport', 'version': 2, 'date': world.now.date().isoformat(), 'module': 'MATH-101',
        'chapitre': 'MATH-101.C1', 'notions_travaillees': ['puissances'],
        'erreurs_observees': [{'etiquette': 'calcul:report', 'commentaire': 'retenue oubliée'}],
        'a_retravailler': ['MATH-101:a'], 'resume': 'Séance sur les puissances.',
        'evaluation': {'cible': world.exam, 'empreinte': brief.attempt_empreinte(record), 'type': 'rubrique',
                       'commentaire': 'Démonstration complète.',
                       'criteres': [{'item': p.item_id, 'partie': p.part_id, 'critere': k, 'ok': True}
                                    for p in record.parts if not p.auto for k in range(2)]}}
    report.update(changes)
    return report


def test_valid_report_gives_a_tutor_report_and_an_ia_rubric(world):
    state = world.state()
    text = 'Voici le rapport :\n```json\n' + json.dumps(_report(world), ensure_ascii=False) + '\n```\nFin.'
    found = brief.parse_report(world.c, state, text, now=world.now, event_id=uid(5001))
    assert [e.kind for e in found] == ['tutor_report', 'rubric_graded']
    tutor, rubric = found
    assert tutor.event_id == ev.tutor_report_event_id(tutor.payload)
    assert tutor.ref_id == 'MATH-101.C1' and tutor.module_id == 'MATH-101'
    assert tutor.payload['a_retravailler'] == ['MATH-101:a']
    assert rubric.event_id == uid(5001) and rubric.ref_id == world.exam
    assert rubric.payload['source'] == 'ia' and rubric.payload['empreinte'] == _report(world)['evaluation']['empreinte']
    assert tutor.ts < rubric.ts
    again = brief.parse_report(world.c, state, json.dumps(_report(world)), now=world.now, event_id=uid(5002))
    assert again[0].event_id == tutor.event_id                 # same report, same note (deduplicated)
    after = mastery.reduce(world.log.events + found, world.c, world.now + hours(1))
    assert after.modules['MATH-101'].last_exam.decision == 'valide'
    assert after.tutor_notes and tuple(after.tutor_notes[-1]['a_retravailler']) == ('MATH-101:a',)
    with pytest.raises(brief.ReportError, match='déjà une correction comptée'):
        brief.parse_report(world.c, after, json.dumps(_report(world)), now=world.now + hours(1), event_id=uid(5003))


def test_report_without_evaluation_is_a_note_only(world):
    report = _report(world)
    del report['evaluation']
    found = brief.parse_report(world.c, world.state(), json.dumps(report), now=world.now, event_id=uid(5004))
    assert [e.kind for e in found] == ['tutor_report']
    report.update(module=None, chapitre=None)
    found = brief.parse_report(world.c, world.state(), json.dumps(report), now=world.now, event_id=uid(5005))
    assert found[0].module_id is None and found[0].ref_id is None


def _set(path: str, value: object):
    def mutate(report: dict) -> None:
        target = report
        keys = path.split('.')
        for key in keys[:-1]:
            target = target[int(key)] if key.isdigit() else target[key]
        last = keys[-1]
        if value is _DELETE:
            del target[last]
        elif last.isdigit():
            target[int(last)] = value
        else:
            target[last] = value
    return mutate


_DELETE = object()


def _duplicate(report: dict) -> None:
    report['evaluation']['criteres'][1]['critere'] = 0


def _incomplete(report: dict) -> None:
    report['evaluation']['criteres'] = report['evaluation']['criteres'][:1]


@pytest.mark.parametrize('mutate, message', [
    (_set('format', 'qa-autre'), 'format inconnu'),
    (_set('version', 1), 'version de rapport'),
    (_set('version', True), 'version de rapport'),
    (_set('date', 'hier'), 'date invalide'),
    (_set('date', '2030-01-01'), "postérieure à aujourd'hui"),
    (_set('module', 'MATH-999'), 'module inconnu'),
    (_set('chapitre', 'MATH-101.C9'), 'chapitre inconnu'),
    (_set('chapitre', 'MATH-102.C1'), "n'appartient pas au module"),
    (_set('erreurs_observees.0.etiquette', 'Calcul'), 'étiquette invalide'),
    (_set('erreurs_observees.0.etiquette', 'inconnue:detail'), "famille d'erreur inconnue"),
    (_set('erreurs_observees.0.gravite', 'forte'), 'champ inconnu'),
    (_set('a_retravailler', ['MATH-101:zz']), 'compétence inconnue'),
    (_set('notions_travaillees', 'puissances'), 'liste de textes'),
    (_set('note', 20), 'champ inconnu'),
    (_set('resume', _DELETE), 'champ obligatoire absent'),
    (_set('evaluation.type', 'note'), "type d'évaluation inconnu"),
    (_set('evaluation.empreinte', 'ffffffffffff'), 'empreinte différente'),
    (_set('evaluation.cible', uid(4242)), 'copie inconnue'),
    (_set('evaluation.cible', 'PRJ-M02'), 'cible inconnue'),
    (_set('evaluation.criteres.0.critere', 5), 'critère hors grille'),
    (_set('evaluation.criteres.0.ok', 'true ou false'), 'true ou false'),
    (_set('evaluation.criteres.0.critere', '0'), 'entier'),
    (_duplicate, 'noté deux fois'),
    (_incomplete, 'chaque critère doit être noté'),
])
def test_invalid_reports_are_rejected_with_a_french_message(world, mutate, message):
    report = _report(world)
    mutate(report)
    with pytest.raises(brief.ReportError) as caught:
        brief.parse_report(world.c, world.state(), json.dumps(report), now=world.now, event_id=uid(5010))
    assert message in caught.value.message_fr
    assert str(caught.value) == caught.value.message_fr


def test_empreinte_mismatch_names_both_values(world):
    report = _report(world)
    expected = report['evaluation']['empreinte']   # type: ignore[index]
    report['evaluation']['empreinte'] = '000000000000'   # type: ignore[index]
    with pytest.raises(brief.ReportError) as caught:
        brief.parse_report(world.c, world.state(), json.dumps(report), now=world.now, event_id=uid(5011))
    assert f'attendue {expected}' in caught.value.message_fr and "'000000000000'" in caught.value.message_fr


@pytest.mark.parametrize('text, message', [
    ('', 'rapport vide'),
    ('Pas de JSON ici.', 'aucun objet JSON'),
    ('[1, 2]', 'aucun objet JSON'),
    ('{"format": NaN}', 'aucun objet JSON'),
    ('{' * 5000 + '}' * 5000, 'aucun objet JSON'),
    ('x' * (rules.REPORT_MAX_BYTES + 1), 'rapport trop long'),
])
def test_unreadable_reports_are_rejected(world, text, message):
    with pytest.raises(brief.ReportError, match=message):
        brief.parse_report(world.c, world.state(), text, now=world.now, event_id=uid(5012))


def test_read_only_store_refuses_a_report(world):
    with pytest.raises(brief.ReportError) as caught:
        brief.parse_report(world.c, world.state(writable=False), json.dumps(_report(world)), now=world.now,
                           event_id=uid(5013))
    assert caught.value.message_fr == mastery.MSG_READ_ONLY


def test_project_correction_then_defence_through_reports():
    world = World()
    state = world.state()
    stamp = state.projects['PRJ-M01'].empreinte
    rubric = _report(world, evaluation={'cible': 'PRJ-M01', 'empreinte': stamp, 'type': 'rubrique', 'commentaire': '',
                                        'criteres': [{'item': '', 'partie': None, 'critere': k, 'ok': True}
                                                     for k in range(3)]})
    found = brief.parse_report(world.c, state, json.dumps(rubric), now=world.now, event_id=uid(6001))
    assert found[1].kind == 'rubric_graded' and found[1].ref_id == 'PRJ-M01' and found[1].module_id is None
    world.log.events.extend(found)
    world.now += hours(1)
    state = world.state()
    assert state.projects['PRJ-M01'].rubric_pct == 100.0
    oral = {'cible': 'PRJ-M01', 'empreinte': stamp, 'type': 'oral', 'commentaire': 'Soutenance.',
            'questions': [{'question': 0, 'ok': True}, {'question': 1, 'ok': True}]}
    with pytest.raises(brief.ReportError, match='soutenance incomplète'):
        brief.parse_report(world.c, state, json.dumps(_report(world, evaluation=oral)), now=world.now, event_id=uid(6002))
    oral['questions'].append({'question': 2, 'ok': True})
    found = brief.parse_report(world.c, state, json.dumps(_report(world, evaluation=oral)), now=world.now,
                               event_id=uid(6003))
    assert [e.kind for e in found] == ['tutor_report', 'defense_graded'] and found[1].payload['source'] == 'ia'
    world.log.events.extend(found)
    world.now += hours(1)
    state = world.state()
    assert state.projects['PRJ-M01'].statut == 'valide'
    with pytest.raises(brief.ReportError, match="n'attend pas de correction"):
        brief.parse_report(world.c, state, json.dumps(_report(world, evaluation=oral)), now=world.now, event_id=uid(6004))


def test_oral_report_rules(world):
    state = world.state()
    on_attempt = _report(world)
    on_attempt['evaluation'] = dict(on_attempt['evaluation'], type='oral', questions=[{'question': 0, 'ok': True}])
    del on_attempt['evaluation']['criteres']
    with pytest.raises(brief.ReportError, match='pas sur une copie'):
        brief.parse_report(world.c, state, json.dumps(on_attempt), now=world.now, event_id=uid(6010))
    dossier = {'cible': 'PRO-101.DOSSIER', 'empreinte': '0123456789ab', 'type': 'oral', 'commentaire': '',
               'questions': [{'question': k, 'ok': True} for k in range(4)]}
    with pytest.raises(brief.ReportError, match='soutenance incomplète'):
        brief.parse_report(world.c, state, json.dumps(_report(world, evaluation=dossier)), now=world.now,
                           event_id=uid(6011))
    dossier['questions'].append({'question': 4, 'ok': False})
    found = brief.parse_report(world.c, state, json.dumps(_report(world, evaluation=dossier)), now=world.now,
                               event_id=uid(6012))
    assert found[1].kind == 'defense_graded' and found[1].ref_id == 'PRO-101.DOSSIER'
    dossier['questions'].append({'question': 9, 'ok': True})
    with pytest.raises(brief.ReportError, match='question hors liste'):
        brief.parse_report(world.c, state, json.dumps(_report(world, evaluation=dossier)), now=world.now,
                           event_id=uid(6013))


def test_report_never_creates_an_attempt_a_status_or_a_validation(world):
    found = brief.parse_report(world.c, world.state(), json.dumps(_report(world)), now=world.now, event_id=uid(6020))
    assert {e.kind for e in found} <= {'tutor_report', 'rubric_graded', 'defense_graded'}
    assert all(e.kind != 'rubric_graded' or e.payload['source'] == 'ia' for e in found)


def test_filled_template_of_the_correction_brief_imports(world):
    text = all_briefs(world)['correction']
    template = text.split('\n## 9. Format de retour\n', 1)[1]
    raw = template[template.index('{'):template.rindex('}') + 1]
    raw = raw.replace('"true ou false"', 'true').replace('"…"', '"x"').replace('famille:detail', 'calcul:x')
    found = brief.parse_report(world.c, world.state(), '```json\n' + raw + '\n```', now=world.now, event_id=uid(6030))
    assert [e.kind for e in found] == ['tutor_report', 'rubric_graded']
    unfilled = template[template.index('{'):template.rindex('}') + 1].replace('famille:detail', 'calcul:x')
    with pytest.raises(brief.ReportError, match='true ou false'):
        brief.parse_report(world.c, world.state(), unfilled, now=world.now, event_id=uid(6031))


def test_report_date_may_be_today_or_earlier(world):
    for offset in (0, -3):
        report = _report(world, date=(world.now.date() + timedelta(days=offset)).isoformat())
        assert brief.parse_report(world.c, world.state(), json.dumps(report), now=world.now, event_id=uid(6040))
