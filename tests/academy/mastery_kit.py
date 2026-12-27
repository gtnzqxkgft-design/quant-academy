from __future__ import annotations

# Test kit of engine/mastery.py: a synthetic curriculum built directly from the model dataclasses
# (no file, so the scenarios do not depend on the content being authored) and an event-log builder
# that produces valid events (events.new_event validates every one of them).
#
# Synthetic catalogue:
#   MATH-101  examen, redige, no prerequisite. Skills a* (critique), b* (critique), c, d.
#             C1 (skills a, c) and C2 (skills b, d): 2 sections, 1 checkpoint, 6 exercises
#             (E01-E04 nombre, E05 qcm, E06 code on lab C1.L01 in C1), quiz pool of 20 items.
#             Exam: Q01-Q10 (4 points, 5 variants a-e each; Q01-Q04 skill a, Q05-Q08 skill b,
#             Q09-Q10 skill c), P1 and P2 (parts a, b: 10 + 10, skill d), P3 (part a nombre 12,
#             part b ouverte 8 with 2 criteria of 1 point, skill d). 15 auto parts, 100 points.
#   MATH-102  examen, redige, prerequis MATH-101, prerequis_critiques MATH-101:a. Skills e* , f.
#             C1 (skills e, f). Exam: Q01-Q05 tagged (MATH-101:a, MATH-102:f), Q06-Q09 MATH-102:e,
#             Q10 MATH-102:f, P1-P3 skill f (P3 b ouverte).
#   MATH-103  fiche (prerequis MATH-102).
#   PRO-101   dossier, redige. Skill g. C1 (skill g). Dossier: 4 criteria (0 = documentation),
#             5 oral questions.
#   PRJ-M01   mini_projet on MATH-101: control a (nombre 250), 3 criteria (0 documentation,
#             1 reproductible), 3 oral questions.
#   EXA-S1    calendar examen_special made of PRJ-M01.
#   DIAG-MATH initial diagnostic, 2 items.

import itertools
import uuid
from collections.abc import Iterable, Mapping, Sequence
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from academy.engine import grading, rules
from academy.engine.model import (
    CalendarEntry,
    Chapter,
    Checkpoint,
    Critere,
    Curriculum,
    DossierSpec,
    ExamSlot,
    ExamSpec,
    InitialDiagnostic,
    Item,
    Lab,
    Lesson,
    Module,
    Part,
    Project,
    QuizSpec,
    Section,
    Skill,
)
from academy.store import events as ev
from academy.store.events import Event

T0 = datetime(2026, 1, 5, 8, 0, 0, tzinfo=timezone.utc)   # enrolment day (a Monday)
VARIANTS = 'abcde'                                          # exam items per slot
HASH = '0123456789abcdef'
EMPREINTE = 'abcdef012345'
EMPREINTE2 = '543210fedcba'


def uid(n: int) -> str:
    return str(uuid.UUID(int=n, version=4))


# ---------------------------------------------------------------------------------------------------
# Synthetic curriculum
# ---------------------------------------------------------------------------------------------------

def _part(type_: str, points: float, niveau: int, competences: Sequence[str], *, pid: str = '',
          reponse: str | None = '1', criteres: Sequence[Critere] = (), lab: str | None = None,
          choix: Sequence[object] = ()) -> Part:
    return Part(id=pid, type=type_, enonce='Énoncé.', points=points, niveau=niveau,   # type: ignore[arg-type]
                competences=tuple(competences), reponse=reponse, criteres=tuple(criteres), lab=lab,
                choix=tuple(choix))   # type: ignore[arg-type]


def _item(item_id: str, usage: str, type_: str, niveau: int, competences: Sequence[str],
          parts: Sequence[Part], *, points: float = 1.0, slot_id: str | None = None,
          indices: Sequence[str] = ()) -> Item:
    from academy.engine.model import chapter_of_id, module_of_id
    question_id = item_id
    if usage == 'examen':
        question_id = item_id[:-1] if item_id[-1].isdigit() else item_id
    elif '/' in item_id:
        question_id = item_id.split('/')[0]
    return Item(id=item_id, question_id=question_id, jeu=None, slot_id=slot_id, module_id=module_of_id(item_id),
                chapter_id=chapter_of_id(item_id), usage=usage, type=type_, niveau=niveau,   # type: ignore[arg-type]
                competences=tuple(competences), points=points, enonce='Énoncé.', parts=tuple(parts),
                indices=tuple(indices))


def _simple(item_id: str, usage: str, niveau: int, competences: Sequence[str], *, points: float = 1.0,
            slot_id: str | None = None, indices: Sequence[str] = ()) -> Item:
    return _item(item_id, usage, 'nombre', niveau, competences,
                 (_part('nombre', points, niveau, competences),), points=points, slot_id=slot_id, indices=indices)


def _chapter(module_id: str, number: int, skills: Sequence[str], *, code_lab: bool = False,
             quiz_size: int = 20) -> Chapter:
    cid = f'{module_id}.C{number}'
    sections = (Section(f'{cid}.S1', 'Section 1', ()), Section(f'{cid}.S2', 'Section 2', ()))
    checkpoint = Checkpoint(f'{cid}.P1', cid, f'{cid}.S1', _part('nombre', 1.0, 1, (), reponse='2'))
    lesson = Lesson(cid, sections, (checkpoint,), ())
    hints = ('Indice 1.', 'Indice 2.')
    exercises = [_simple(f'{cid}.E0{k}', 'exercice', 1 + (k % 2), (skills[(k - 1) % len(skills)],), indices=hints)
                 for k in range(1, 5)]
    from academy.engine.model import Choice
    qcm_part = _part('qcm', 1.0, 1, (skills[0],), reponse=None,
                     choix=(Choice('oui', True), Choice('non'), Choice('peut-être')))
    exercises.append(_item(f'{cid}.E05', 'exercice', 'qcm', 1, (skills[0],), (qcm_part,), indices=hints))
    labs: tuple[Lab, ...] = ()
    if code_lab:
        lab_id = f'{cid}.L01'
        exercises.append(_item(f'{cid}.E06', 'exercice', 'code', 2, (skills[0],),
                               (_part('code', 1.0, 2, (skills[0],), reponse=None, lab=lab_id),), indices=hints))
        labs = (Lab(lab_id, Path('.'), 'Énoncé.', ()),)
    pool = tuple(_simple(f'{cid}.Q{k:02d}', 'quiz', 2, (skills[(k - 1) % len(skills)],))
                 for k in range(1, quiz_size + 1))
    diagnostic = (_simple(f'{cid}.D01', 'diagnostic', 1, (skills[0],)),
                  _simple(f'{cid}.D02', 'diagnostic', 1, (skills[-1],)))
    return Chapter(id=cid, module_id=module_id, titre=f'Chapitre {number}', duree_min=60, objectifs=('o1', 'o2'),
                   competences=tuple(skills), lesson=lesson, diagnostic=diagnostic, exercices=tuple(exercises),
                   quiz=QuizSpec(20, rules.QUIZ_QUESTIONS, pool), labs=labs)


def _exam(module_id: str, question_skills: Sequence[Sequence[str]], problem_skill: str) -> ExamSpec:
    slots: list[ExamSlot] = []
    for k, skills in enumerate(question_skills, start=1):
        slot_id = f'{module_id}.X.Q{k:02d}'
        items = tuple(_simple(f'{slot_id}/{variant}', 'examen', 1 + (k % 3), skills, points=4.0, slot_id=slot_id)
                      for variant in VARIANTS)
        slots.append(ExamSlot(slot_id, 'nombre', 1 + (k % 3), 4.0, tuple(skills), False, items))
    criteria = (Critere('Raisonnement juste.', 1.0), Critere('Conclusion rédigée.', 1.0))
    for k in (1, 2, 3):
        slot_id = f'{module_id}.X.P{k}'
        items = []
        for variant in VARIANTS:
            if k < 3:
                parts = (_part('nombre', 10.0, 3, (problem_skill,), pid='a'),
                         _part('nombre', 10.0, 3, (problem_skill,), pid='b'))
            else:
                parts = (_part('nombre', 12.0, 4, (problem_skill,), pid='a'),
                         _part('ouverte', 8.0, 4, (problem_skill,), pid='b', reponse=None, criteres=criteria))
            items.append(_item(f'{slot_id}/{variant}', 'examen', 'probleme', 3 if k < 3 else 4, (problem_skill,),
                               parts, points=20.0, slot_id=slot_id))
        slots.append(ExamSlot(slot_id, 'probleme', 3 if k < 3 else 4, 20.0, (problem_skill,), False, tuple(items)))
    return ExamSpec(module_id, 120, tuple(slots), ())


def _module(module_id: str, *, statut: str = 'redige', evaluation: str = 'examen', prerequis: Sequence[str] = (),
            prerequis_critiques: Sequence[str] = (), skills: Sequence[tuple[str, bool]] = (),
            chapters: Sequence[Chapter] = (), examen: ExamSpec | None = None,
            dossier: DossierSpec | None = None) -> Module:
    return Module(
        id=module_id, titre=f'Module {module_id}', departement=module_id.split('-')[0], matiere='MATH.algebre',
        niveau='fondamental', semestre=1, mois_debut=1, mois_fin=1, heures=15, statut=statut,   # type: ignore[arg-type]
        evaluation=evaluation, optionnel=False, prerequis=tuple(prerequis),   # type: ignore[arg-type]
        prerequis_critiques=tuple(prerequis_critiques), objectifs=('o1', 'o2', 'o3'), theorie=('t1', 't2'),
        demonstrations=(), projet_titre='', projet_id=None, references=(), master_recoupe=None, master_note=None,
        competences=tuple(Skill(skill_id, skill_id, critique, module_id) for skill_id, critique in skills),
        chapitres=tuple(chapters), examen=examen, dossier=dossier)


A, B, C, D = 'MATH-101:a', 'MATH-101:b', 'MATH-101:c', 'MATH-101:d'
E, F = 'MATH-102:e', 'MATH-102:f'
G = 'PRO-101:g'


def build_curriculum(*, special: bool = False) -> Curriculum:
    """The synthetic catalogue; special=True adds the calendar entry EXA-S1 (examen_special of PRJ-M01),
    left out by default so that the special-exam debt does not interfere with the other scenarios."""
    math101 = _module(
        'MATH-101', skills=((A, True), (B, True), (C, False), (D, False)),
        chapters=(_chapter('MATH-101', 1, (A, C), code_lab=True), _chapter('MATH-101', 2, (B, D))),
        examen=_exam('MATH-101', [(A,)] * 4 + [(B,)] * 4 + [(C,)] * 2, D))
    math102 = _module(
        'MATH-102', prerequis=('MATH-101',), prerequis_critiques=(A,), skills=((E, True), (F, False)),
        chapters=(_chapter('MATH-102', 1, (E, F)),),
        examen=_exam('MATH-102', [(A, F)] * 5 + [(E,)] * 4 + [(F,)], F))
    math103 = _module('MATH-103', statut='fiche', prerequis=('MATH-102',), skills=(('MATH-103:h', True),))
    dossier = DossierSpec('PRO-101', 'Consignes.', ('rapport',),
                          (Critere('Documentation complète.', 2.0, 'documentation'), Critere('Analyse.', 3.0),
                           Critere('Recommandation.', 3.0), Critere('Forme.', 2.0)),
                          'soutenance', tuple(f'Question {k} ?' for k in range(1, 6)))
    pro101 = _module('PRO-101', evaluation='dossier', skills=((G, False),),
                     chapters=(_chapter('PRO-101', 1, (G,)),), dossier=dossier)
    project = Project(
        id='PRJ-M01', titre='Rendements', type='mini_projet', mois_debut=1, mois_fin=1, heures=6,
        modules=('MATH-101',), description='Projet.', livrables=('notebook',), donnees=(), depart=(),
        controles=(_part('nombre', 1.0, 2, (), pid='a', reponse='250'),),
        criteres=(Critere('Documentation.', 1.0, 'documentation'), Critere('Reproductible.', 1.0, 'reproductible'),
                  Critere('Analyse.', 1.0)),
        questions_orales=('Q1 ?', 'Q2 ?', 'Q3 ?'), statut='redige')
    diagnostic = InitialDiagnostic('DIAG-MATH', 'Diagnostic', 1, 20, ('MATH-101',),
                                   (_simple('DIAG-MATH.Q01', 'diagnostic_initial', 1, (A,)),
                                    _simple('DIAG-MATH.Q02', 'diagnostic_initial', 1, (B,))))
    calendar = (CalendarEntry('EXA-S1', 'examen_special', 6, 'Examen spécial', 'Projets.', ('PRJ-M01',)),)
    return Curriculum(
        root=Path('.'), departments={}, modules={m.id: m for m in (math101, math102, math103, pro101)},
        projects={'PRJ-M01': project}, diagnostics={'DIAG-MATH': diagnostic}, references={}, facts={},
        error_families={}, calendar=calendar if special else (), blind_keys={}, load_errors=())


# ---------------------------------------------------------------------------------------------------
# Event log builder
# ---------------------------------------------------------------------------------------------------

def _assessment_kind(assessment_id: str) -> str:
    from academy.engine.mastery import assessment_kind
    return assessment_kind(assessment_id)


class Log:
    """Builds a valid event log; every helper returns the event(s) it appended."""

    def __init__(self, curriculum: Curriculum, *, first_id: int = 1000) -> None:
        self.c = curriculum
        self.events: list[Event] = []
        self._ids = itertools.count(first_id)
        self.papers: dict[str, tuple[str, tuple[tuple[str, str, float], ...], datetime, datetime, str]] = {}

    def _add(self, event: Event) -> Event:
        self.events.append(event)
        return event

    def new_id(self) -> str:
        return uid(next(self._ids))

    # -- learning --------------------------------------------------------------------------------
    def enrol(self, at: datetime = T0, mode: int = 12) -> Event:
        return self._add(ev.new_event('enrollment_started', payload={'date': at.date().isoformat(), 'mode_hebdo': mode},
                                      now=at, event_id=ev.enrollment_event_id()))

    def week_mode(self, at: datetime, week: str, mode: int) -> Event:
        return self._add(ev.new_event('week_mode_set', payload={'semaine': week, 'mode': mode}, now=at,
                                      event_id=self.new_id()))

    def read(self, section_id: str, at: datetime) -> Event:
        return self._add(ev.new_event('section_read', payload={}, now=at, event_id=ev.section_read_event_id(section_id),
                                      module_id=section_id.split('.')[0], ref_id=section_id))

    def checkpoint(self, checkpoint_id: str, at: datetime, status: str = 'correct') -> Event:
        return self._add(ev.new_event('checkpoint_answered', payload={'raw': '2', 'status': status}, now=at,
                                      event_id=self.new_id(), module_id=checkpoint_id.split('.')[0],
                                      ref_id=checkpoint_id))

    def study(self, chapter_id: str, at: datetime) -> list[Event]:
        chapter = self.c.chapter(chapter_id)
        found = [self.read(section.id, at + timedelta(minutes=k)) for k, section in enumerate(chapter.lesson.sections)]
        found.extend(self.checkpoint(cp.id, at + timedelta(minutes=10 + k)) for k, cp in enumerate(chapter.lesson.checkpoints))
        return found

    def exercise(self, item_id: str, at: datetime, status: str = 'correct', answer: str | None = None,
                 tags: Sequence[str] = ()) -> Event:
        item = self.c.item(item_id) if self._known(item_id) else None
        raw: object = answer if answer is not None else ('1' if status == 'correct' else f'x{next(self._ids)}')
        if item is not None and item.type in grading.CHOICE_TYPES:
            raw = [0] if status == 'correct' else [next(self._ids) % 2 + 1]
        payload = {'answers': {'': raw}, 'status': status, 'awarded': 1.0 if status == 'correct' else 0.0,
                   'points': 1.0, 'error_tags': list(tags)}
        return self._add(ev.new_event('exercise_answered', payload=payload, now=at, event_id=self.new_id(),
                                      module_id=item_id.split('.')[0], ref_id=item_id))

    def _known(self, item_id: str) -> bool:
        try:
            self.c.item(item_id)
            return True
        except KeyError:
            return False

    def hint(self, item_id: str, index: int, at: datetime) -> Event:
        return self._add(ev.new_event('hint_revealed', payload={'index': index}, now=at, event_id=self.new_id(),
                                      module_id=item_id.split('.')[0], ref_id=item_id))

    def solution(self, item_id: str, at: datetime, raison: str = 'erreurs') -> Event:
        return self._add(ev.new_event('solution_revealed', payload={'raison': raison}, now=at, event_id=self.new_id(),
                                      module_id=item_id.split('.')[0], ref_id=item_id))

    def lab(self, lab_id: str, at: datetime, passed: int, total: int = 3) -> Event:
        payload = {'passed': passed, 'total': total, 'failures': [] if passed == total else ['échec'],
                   'source_sha256': 'a' * 64, 'duration_s': 0.5, 'origine': 'local'}
        return self._add(ev.new_event('lab_run', payload=payload, now=at, event_id=self.new_id(),
                                      module_id=lab_id.split('.')[0], ref_id=lab_id))

    def unaided(self, item_ids: Iterable[str], at: datetime) -> None:
        """Every item finished reussi_sans_aide (one correct try each, 1 minute apart)."""
        for k, item_id in enumerate(item_ids):
            if self._known(item_id) and self.c.item(item_id).type == 'code':
                lab_id = self.c.item(item_id).parts[0].lab or ''
                self.lab(lab_id, at + timedelta(minutes=k), 3, 3)
            else:
                self.exercise(item_id, at + timedelta(minutes=k))

    def time(self, at: datetime, seconds: int, module_id: str | None, activite: str = 'lecon') -> Event:
        return self._add(ev.new_event('time_logged', payload={'activite': activite, 'secondes': seconds,
                                                              'source': 'mesure', 'jour': at.date().isoformat()},
                                      now=at, event_id=self.new_id(), module_id=module_id))

    # -- attempts --------------------------------------------------------------------------------
    def default_paper(self, assessment_id: str) -> tuple[tuple[str, str, float], ...]:
        """(slot_id, item_id, points): the first never-served item of each slot / the first items of a pool."""
        kind = _assessment_kind(assessment_id)
        served = {item_id for _a, paper, *_rest in self.papers.values() for _s, item_id, _p in paper}
        if kind == 'examen':
            module = self.c.modules[assessment_id[:-5]]
            assert module.examen is not None
            paper = []
            for slot in module.examen.slots:
                fresh = [item for item in slot.items if item.id not in served] or list(slot.items)
                paper.append((slot.id, fresh[0].id, slot.points))
            return tuple(paper)
        if kind == 'reevaluation':
            module = self.c.modules[assessment_id[:-7]]
            assert module.examen is not None
            paper = []
            for slot in module.examen.slots[:rules.REEVAL_QUESTIONS]:
                fresh = [item for item in slot.items if item.id not in served] or list(slot.items)
                paper.append((slot.id, fresh[0].id, slot.points))
            return tuple(paper)
        if kind == 'quiz':
            chapter = self.c.chapter(assessment_id[:-5])
            assert chapter.quiz is not None
            fresh = [item for item in chapter.quiz.pool if item.id not in served] or list(chapter.quiz.pool)
            return tuple((chapter.id, item.id, 1.0) for item in fresh[:rules.QUIZ_QUESTIONS])
        if kind == 'diagnostic_chapitre':
            chapter = self.c.chapter(assessment_id[:-5])
            return tuple((chapter.id, item.id, 1.0) for item in chapter.diagnostic)
        if kind == 'diagnostic_initial':
            return tuple(('', item.id, 1.0) for item in self.c.diagnostics[assessment_id].items)
        raise AssertionError(f'pas de copie par défaut pour {assessment_id}')

    def start(self, assessment_id: str, at: datetime, *, paper: Sequence[tuple[str, str, float]] | None = None,
              attempt_no: int = 1, direct: bool = False, duree_min: int = 60, scope: Sequence[str] = (),
              content_hash: str = HASH) -> str:
        kind = _assessment_kind(assessment_id)
        drawn = tuple(paper) if paper is not None else self.default_paper(assessment_id)
        attempt_id = self.new_id()
        deadline = at + timedelta(minutes=duree_min)
        payload = {'kind': kind, 'attempt_no': attempt_no, 'direct': direct, 'started_at': ev.utc_ts(at),
                   'deadline': ev.utc_ts(deadline), 'duree_min': duree_min, 'content_hash': content_hash,
                   'rules_version': rules.RULES_VERSION, 'scope': list(scope),
                   'paper': [{'slot_id': s, 'item_id': i, 'points': p} for s, i, p in drawn]}
        from academy.engine.model import module_of_id
        self._add(ev.new_event('attempt_started', payload=payload, now=at, event_id=attempt_id,
                               module_id=module_of_id(assessment_id), ref_id=assessment_id))
        self.papers[attempt_id] = (assessment_id, drawn, at, deadline, content_hash)
        return attempt_id

    def rows(self, attempt_id: str, *, wrong: Iterable[str] = (), blank: Iterable[str] = (),
             statuses: Mapping[str, str] | None = None, tags: Mapping[str, str] | None = None) -> list[dict[str, object]]:
        """Part rows of a submission. wrong / blank / statuses are keyed by 'item_id' (every part) or
        'item_id#part'. Correct answers get full points; ouverte parts are en_attente."""
        _assessment, paper, *_ = self.papers[attempt_id]
        wrong, blank = set(wrong), set(blank)
        statuses = dict(statuses or {})
        tags = dict(tags or {})
        rows: list[dict[str, object]] = []
        for slot_id, item_id, points in paper:
            item = self.c.item(item_id) if self._known(item_id) else None
            parts = item.parts if item is not None else (_part('nombre', points, 1, ()),)
            item_points = sum(p.points for p in parts) or 1.0
            for part in parts:
                key = f'{item_id}#{part.id}'
                share = points * part.points / item_points
                if part.type == 'ouverte':
                    status = 'en_attente'
                elif key in statuses or item_id in statuses:
                    status = statuses.get(key, statuses.get(item_id, 'correct'))
                elif key in blank or item_id in blank:
                    status = 'vide'
                elif key in wrong or item_id in wrong:
                    status = 'incorrect'
                else:
                    status = 'correct'
                raw = None if status == 'vide' else ('1' if status == 'correct' else '7')
                if part.type in grading.CHOICE_TYPES and raw is not None:
                    raw = [0]
                if part.type == 'code' or part.type == 'ouverte':
                    raw = 'texte libre' if part.type == 'ouverte' else None
                rows.append({'item_id': item_id, 'slot_id': slot_id or None, 'part': part.id, 'type': part.type,
                             'niveau': part.niveau, 'competences': list(part.competences), 'points': share,
                             'auto': part.type != 'ouverte', 'raw': raw, 'status': status,
                             'awarded': share if status == 'correct' else 0.0,
                             'error_tag': tags.get(key, tags.get(item_id)), 'cle': '1'})
        return rows

    def submit(self, attempt_id: str, at: datetime, *, wrong: Iterable[str] = (), blank: Iterable[str] = (),
               statuses: Mapping[str, str] | None = None, closed_by: str = 'rendu', sans_aide: bool = True,
               tags: Mapping[str, str] | None = None, rows: list[dict[str, object]] | None = None,
               tardif: Sequence[Mapping[str, object]] = (), rules_version: int = rules.RULES_VERSION,
               assessment_id: str | None = None) -> Event:
        started_id, _paper, started, _deadline, content_hash = self.papers[attempt_id]
        assessment_id = assessment_id or started_id
        payload = {'assessment_id': assessment_id, 'kind': _assessment_kind(assessment_id), 'attempt_no': 1,
                   'closed_by': closed_by, 'sans_aide': sans_aide, 'duration_s': (at - started).total_seconds(),
                   'rules_version': rules_version, 'content_hash': content_hash,
                   'parts': rows if rows is not None else self.rows(attempt_id, wrong=wrong, blank=blank,
                                                                    statuses=statuses, tags=tags),
                   'tardif': list(tardif)}
        from academy.engine.model import module_of_id
        return self._add(ev.new_event('attempt_submitted', payload=payload, now=at,
                                      event_id=ev.submission_event_id(attempt_id),
                                      module_id=module_of_id(assessment_id), ref_id=attempt_id))

    def save(self, attempt_id: str, at: datetime, answers: Mapping[tuple[str, str], object]) -> Event:
        payload = {'answers': [{'item_id': i, 'part': p, 'raw': raw} for (i, p), raw in answers.items()]}
        return self._add(ev.new_event('answer_saved', payload=payload, now=at, event_id=self.new_id(), ref_id=attempt_id))

    def rubric(self, target: str, at: datetime, grades: Sequence[tuple[str, str, int, bool]], *,
               source: str = 'ia', empreinte: str = EMPREINTE) -> Event:
        from academy.engine.model import module_of_id
        payload = {'source': source, 'empreinte': empreinte, 'commentaire': '', 'correcteur': '',
                   'grades': [{'item_id': i, 'part': p, 'critere': k, 'ok': ok} for i, p, k, ok in grades]}
        return self._add(ev.new_event('rubric_graded', payload=payload, now=at, event_id=self.new_id(),
                                      module_id=None if ev.is_uuid4(target) else module_of_id(target), ref_id=target))

    def open_rubric(self, attempt_id: str, at: datetime, ok: bool | Sequence[bool] = True, *,
                    source: str = 'ia') -> Event:
        """Grade every ouverte part of the attempt's paper (all criteria ok / not ok, or per criterion)."""
        _assessment, paper, *_ = self.papers[attempt_id]
        grades = []
        for _slot, item_id, _points in paper:
            for part in self.c.item(item_id).parts if self._known(item_id) else ():
                if part.type == 'ouverte':
                    for k in range(len(part.criteres)):
                        value = ok if isinstance(ok, bool) else ok[k]
                        grades.append((item_id, part.id, k, value))
        return self.rubric(attempt_id, at, grades, source=source)

    def defense(self, target: str, at: datetime, oks: Sequence[bool], *, source: str = 'ia',
                empreinte: str = EMPREINTE) -> Event:
        from academy.engine.model import module_of_id
        payload = {'source': source, 'empreinte': empreinte, 'commentaire': '', 'correcteur': '',
                   'grades': [{'question': k, 'ok': ok} for k, ok in enumerate(oks)]}
        return self._add(ev.new_event('defense_graded', payload=payload, now=at, event_id=self.new_id(),
                                      module_id=module_of_id(target), ref_id=target))

    def project(self, target: str, at: datetime, statut: str = 'rendu', controles: Mapping[str, object] | None = None,
                empreinte: str | None = EMPREINTE) -> Event:
        from academy.engine.model import module_of_id
        payload: dict[str, object] = {'statut': statut, 'liens': ['https://exemple.org/depot'],
                                      'controles': dict(controles or {}), 'note': ''}
        if empreinte is not None:
            payload['empreinte'] = empreinte
        return self._add(ev.new_event('project_updated', payload=payload, now=at, event_id=self.new_id(),
                                      module_id=module_of_id(target), ref_id=target))

    def error_tag(self, attempt_id: str, at: datetime, item_id: str, tag: str, part: str = '') -> Event:
        return self._add(ev.new_event('error_tagged', payload={'item_id': item_id, 'part': part, 'tag': tag}, now=at,
                                      event_id=self.new_id(), ref_id=attempt_id))

    def tutor(self, at: datetime, chapter_id: str | None, a_retravailler: Sequence[str]) -> Event:
        payload = {'notions': ['notion'], 'erreurs': [{'etiquette': 'calcul:signe', 'commentaire': 'signe'}],
                   'a_retravailler': list(a_retravailler), 'resume': 'Résumé.'}
        from academy.engine.model import module_of_id
        return self._add(ev.new_event('tutor_report', payload=payload, now=at, event_id=ev.tutor_report_event_id(payload),
                                      module_id=module_of_id(chapter_id) if chapter_id else None, ref_id=chapter_id))

    # -- composite steps -------------------------------------------------------------------------
    def take(self, assessment_id: str, at: datetime, *, wrong: Iterable[str] = (), minutes: int = 30,
             rubric: bool | Sequence[bool] | None = True, rubric_source: str = 'ia', **submit: object) -> str:
        """Start, submit `minutes` later and (exams) grade the ouverte parts `minutes` later again."""
        attempt_id = self.start(assessment_id, at)
        self.submit(attempt_id, at + timedelta(minutes=minutes), wrong=wrong, **submit)   # type: ignore[arg-type]
        has_open = any(part.type == 'ouverte' for _s, item_id, _p in self.papers[attempt_id][1]
                       if self._known(item_id) for part in self.c.item(item_id).parts)
        if rubric is not None and has_open:
            self.open_rubric(attempt_id, at + timedelta(minutes=2 * minutes), rubric, source=rubric_source)
        return attempt_id

    def pass_quiz(self, chapter_id: str, at: datetime, wrong: int = 0) -> str:
        """A conforming quiz with `wrong` wrong items (0 or 1 pass: 8/8, 7/8)."""
        attempt_id = self.start(f'{chapter_id}.QUIZ', at, duree_min=20)
        paper = self.papers[attempt_id][1]
        self.submit(attempt_id, at + timedelta(minutes=15), wrong=[item_id for _s, item_id, _p in paper[:wrong]])
        return attempt_id

    def make_ready(self, module_id: str, at: datetime) -> datetime:
        """Study every chapter, pass every quiz, finish every exercise reussi_sans_aide; returns the time after."""
        moment = at
        for chapter in self.c.modules[module_id].chapitres:
            self.study(chapter.id, moment)
            self.unaided([item.id for item in chapter.exercices], moment + timedelta(minutes=30))
            self.pass_quiz(chapter.id, moment + timedelta(hours=1))
            moment += timedelta(hours=2)
        return moment

    def validate(self, module_id: str, at: datetime) -> str:
        """make_ready, then a perfect exam with a full ia rubric; returns the exam attempt id."""
        moment = self.make_ready(module_id, at)
        return self.take(f'{module_id}.EXAM', moment, minutes=60)


def first_paper_items(log: Log, attempt_id: str) -> list[str]:
    return [item_id for _s, item_id, _p in log.papers[attempt_id][1]]


def enrolled(curriculum: Curriculum | None = None) -> Log:
    log = Log(curriculum or build_curriculum())
    log.enrol()
    return log


def day(n: float) -> timedelta:
    return timedelta(days=n)


def hours(n: float) -> timedelta:
    return timedelta(hours=n)


__all__ = ['A', 'B', 'C', 'D', 'E', 'EMPREINTE', 'EMPREINTE2', 'F', 'G', 'HASH', 'Log', 'T0', 'build_curriculum',
           'day', 'enrolled', 'first_paper_items', 'hours', 'uid', 'date']
