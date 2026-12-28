from __future__ import annotations

# The assessment engine of Quant Academy (SPEC §5): deterministic paper draws, the attempt lifecycle
# (start, save, submit), rubric and defence gradings, exercise gating (§5.6), lesson checkpoints and
# project updates. Every function is pure: it reads the reducer's state (engine/mastery.reduce), the
# curriculum and an injected `now`, returns the event(s) to append, and raises GateError (French
# reasons) when the action is not allowed. Nothing here reads the clock, draws a random number at
# render time, writes anything or imports streamlit. The only reading is content.content_hash (the
# source files of an assessment, under curriculum.root) when a paper is drawn.
#
# --- Gates ---
# The reducer computes every gate (state.gates, with the lock of §5.4 and the store conditions of
# §6.3 / DECISIONS.md item 4); this module never re-derives mastery. It adds only the checks that
# the reducer cannot know: the item asked for (usage 'exercice', §5.7), the request itself (hint
# index, solution rule at `now`, deadline at `now`, criteria, empreinte, controls), and the bank of
# the paper being drawn. Gate keys: '<module>' (lessons, exercises, checkpoints), '<chap>.DIAG',
# '<chap>.QUIZ', '<mod>.EXAM', '<mod>.REEVAL', '<mod>.DOSSIER', 'CUM-Tkk', 'RAPPEL', 'DIAG-*',
# project ids.
#
# --- Draw (§5.2; nothing random: every tie is broken by sha256 of the seed parts plus the item id) ---
# * Summative papers (quiz, exam, re-evaluation, cumulative) never contain a `corrige` item; the
#   draw never adds a hard constraint beyond the bank checks of the gates (mastery.quiz_paper_possible,
#   exam_bank_gaps, reeval_possible, cumulative_possible), so an open gate always gets a paper.
# * Exam slot: eligible items, lowest `seen`, then a variant other than the one of the latest earlier
#   paper that contained this slot (any assessment: exam, re-evaluation or cumulative), then the
#   permutation seeded with user | assessment | slot | attempt_no.
# * Quiz: one item per chapter skill first, then lowest `seen`; at most QUIZ_MAX_QCM qcm/qcm_multi
#   and at least QUIZ_MIN_LEVEL2 items of level >= 2, enforced by an exact feasibility test at every
#   step (the greedy draw cannot dead-end when quiz_paper_possible is true).
# * Re-evaluation: 6 of the 10 question slots, by tiers: slots tagged with a skill whose latest
#   evidence is under REEVAL_PRIORITY_PCT, then slots tagged with an own critical skill, then the
#   others; seeded order inside a tier; a slot without an eligible item is skipped.
# * Cumulative: question slots round-robin over the modules of the scope (catalogue order), each
#   module's slots in seeded order and cycling (a slot can serve a second eligible item, as the gate
#   counts items, not slots); 12 questions from the recent group and 8 from the older one (20 from the
#   scope when there is no older module); 2 problems from the recent group. When a group cannot fill
#   its share the other one completes it (the gate only checks the whole scope). Question 3 points,
#   problem 20 points; the paper is "banque épuisée" only when 20 + 2 cannot be filled.
# * RAPPEL: quiz items already `corrige` of chapters compris >= 7 days ago (mastery.rappel_candidates),
#   lowest `seen` first, seeded tie-break; up to RAPPEL_QUESTIONS items.
# * Diagnostics: every item, authored order.
#
# --- Lifecycle (§5.3) ---
# start_attempt checks the gate (GateError), draws the paper, builds attempt_started (event_id =
# attempt_id). save_answers keeps only the (item, part) values that changed. submit_attempt grades the
# drafts saved in time, freezes raw answers, statuses, keys (key_text) and error tags, scales points to
# the paper (cumulative questions are worth 3), and closes as 'delai' after deadline + 120 s (values
# received late go to `tardif`, not graded). Points of a part on a paper = part.points x paper points /
# item points, so store.verify_submission (which compares awarded as a share) accepts the copy.
#
# --- Interpretations and deviations (each also listed in the WP-C report) ---
# 1. The shared types Gate, PaperItem, Paper, OpenAttempt, ExerciseState and assessment_kind live in
#    engine/mastery.py (mastery was written first); they are imported and re-exported here, so
#    `from academy.engine.assessment import Gate` works. This module therefore imports mastery at run
#    time (§5.7 has it the other way round); mastery does not import this module (no cycle).
#    GateError, RubricGrade and OralGrade are defined here.
# 2. submit_attempt has an extra keyword `lab_runs` (LabRun records known when the copy is handed in,
#    used to grade `code` parts; the reducer re-derives them anyway). `late_answers` given before
#    deadline + 120 s are on time: they are graded (merged over the drafts), not stored as tardif.
# 3. closed_by is normalised: 'rendu' after deadline + 120 s becomes 'delai'; any closing becomes
#    'annule' when an item of the paper no longer exists; 'annule' is refused otherwise (it would let a
#    student cancel a failing copy); 'delai' is refused before the deadline.
# 4. start_attempt records `direct` = True for an exam taken while the module is not `pret` (that is
#    what the direct exam is); direct=True is refused for another kind or when the direct exam was
#    already used.
# 5. answer_exercise returns no event for a submission that is not a try because a part is empty or
#    unreadable, and its GradeResult then holds only those parts (status 'vide' or 'invalide', 0 point):
#    the verdict of the other parts is not revealed; an identical resubmission IS returned as an event
#    (AcademyState does not expose the previous try) and the reducer ignores it (semantic deduplication
#    of §6.8).
# 6. Empreinte of an attempt (§4.4) = first 12 hex of the sha256 of the canonical JSON of
#    [{'item_id', 'part', 'raw'} for every ouverte part of the copy, in paper order]
#    (attempt_empreinte). Empreinte of a rendu = the same hash of {'cible', 'date', 'controles',
#    'liens', 'note'}: every rendu gets a new empreinte (rendu_empreinte). brief.py must use the same
#    objects (or call these helpers) for its `correction` mode.
# 7. grade_rubric requires, for each graded part, every criterion exactly once (partial gradings of a
#    part would be read as failures); projects and dossiers need every criterion of their grid.
#    grade_oral needs at least DEFENSE_MIN_QUESTIONS distinct questions for a project and every
#    question of dossier.toml for a dossier (the reducer keeps one defence, the latest of the strongest
#    source, so a partial defence would replace a full one). 'humain' needs the corrector's name.
# 8. update_project refuses any update once the project or dossier is `valide` (a later rendu would
#    withdraw the validation), and a 'rendu' without any link or note.
# 9. Size limits (an event is capped at MAX_EVENT_BYTES = 64 kB): an answer longer than
#    rules.STORED_ANSWER_MAX_CHARS characters, or a copy whose typed answers exceed
#    rules.PAPER_ANSWERS_MAX_BYTES, is refused by save_answers (and by an on-time submission); late
#    values are cut to rules.TARDIF_KEPT_CHARS, then dropped, when they would make attempt_submitted
#    too large, and unreadable late values are left out: a copy can always be handed in.
# 10. save_answers, submit_attempt and the gradings also require a writable store (MSG_READ_ONLY);
#    submit_attempt does not re-check the gate (the reducer re-checks it at attempt_started).

import hashlib
import json
import re
from collections.abc import Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from types import MappingProxyType
from typing import Literal

from academy.engine import content as content_module
from academy.engine import grading, localtime, mastery, rules
from academy.engine.grading import GradeResult, LabRun, PartResult
from academy.engine.mastery import (
    AcademyState,
    AttemptRecord,
    ExerciseState,
    Gate,
    OpenAttempt,
    Paper,
    PaperItem,
    ProjectState,
    assessment_kind,
)
from academy.engine.model import (
    Answers,
    Chapter,
    Curriculum,
    ExamSlot,
    Item,
    Module,
    Part,
    RawAnswer,
    is_id,
    module_of_id,
    normalize_raw,
)
from academy.store import events as ev
from academy.store.events import Event

# Kinds that have a paper (attempt_started / attempt_submitted), §5.1.
PAPER_KINDS: tuple[str, ...] = mastery.ATTEMPT_KINDS
CLOSED_BY: tuple[str, ...] = ('rendu', 'abandon', 'delai', 'annule')
RUBRIC_SOURCES: tuple[str, ...] = ('auto_evaluation', 'ia', 'humain')
DEFENSE_SOURCES: tuple[str, ...] = ('ia', 'humain')
PROJECT_UPDATE_STATUSES: tuple[str, ...] = ('en_cours', 'rendu')

# French messages (facts only, §11.4).
MSG_NO_ATTEMPT = 'aucune épreuve en cours'
MSG_LOCKED = mastery.MSG_LOCKED
MSG_READ_ONLY = mastery.MSG_READ_ONLY
MSG_NOT_A_TRY = grading.NOT_A_TRY_MESSAGE

_GRACE = timedelta(seconds=rules.DEADLINE_GRACE_S)
_PART_ID = re.compile(r'^[a-z]?\Z')
_NO_ANSWERS: Mapping[tuple[str, str], RawAnswer | None] = MappingProxyType({})


class GateError(Exception):
    """An action was requested while its gate is closed; .reasons holds French sentences."""

    def __init__(self, reasons: str | Iterable[str]) -> None:
        if isinstance(reasons, str):
            found = (reasons,) if reasons else ()
        else:
            found = tuple(str(reason) for reason in reasons if str(reason))
        self.reasons: tuple[str, ...] = found or ('action impossible pour le moment',)
        self.message = ' ; '.join(self.reasons)
        super().__init__(self.message)


@dataclass(frozen=True)
class RubricGrade:
    item_id: str                           # '' for a project or a dossier
    part_id: str                           # '' for a project or a dossier
    critere: int                           # 0-based index in the part's (or the grid's) criteria
    ok: bool


@dataclass(frozen=True)
class OralGrade:
    question: int                          # 0-based index in questions_orales
    ok: bool


# =================================================================================================
# Small helpers
# =================================================================================================

def _aware(moment: datetime) -> datetime:
    if moment.tzinfo is None or moment.utcoffset() is None:
        return moment.replace(tzinfo=timezone.utc)
    return moment.astimezone(timezone.utc)


def _fmt_dt(moment: datetime) -> str:
    """Shown in the student's zone (engine/localtime.py); deadlines and delays stay UTC instants."""
    return localtime.format_datetime(moment)


def _rank(*parts: object) -> str:
    """Seeded tie-break: sha256 of the joined parts (the last part is the item or slot id)."""
    return hashlib.sha256('|'.join(str(part) for part in parts).encode('utf-8')).hexdigest()


def _bank(what: str) -> str:
    return f'banque épuisée : {what} — contenu à compléter'


def _item_or_none(curriculum: Curriculum, item_id: str) -> Item | None:
    try:
        return curriculum.item(item_id)
    except KeyError:
        return None


def _skills_of(item: Item) -> tuple[str, ...]:
    found: list[str] = []
    for skill_id in item.competences + tuple(s for part in item.parts for s in part.competences):
        if skill_id not in found:
            found.append(skill_id)
    return tuple(found)


def _variant_of(curriculum: Curriculum, item_id: str) -> str:
    """The authored question (exam variant) of an item: 'M.X.Q07/a2' -> 'M.X.Q07/a'."""
    item = _item_or_none(curriculum, item_id)
    if item is not None:
        return item.question_id
    base, _, suffix = item_id.partition('/')
    if suffix[:1].isalpha():
        return f'{base}/{suffix[0]}'
    return base


def _seen(state: AcademyState, item_id: str) -> int:
    return mastery.item_state(state, item_id).seen


def _attempt_no(state: AcademyState, assessment_id: str) -> int:
    count = sum(1 for record in state.attempts if record.assessment_id == assessment_id)
    if state.open_attempt is not None and state.open_attempt.assessment_id == assessment_id:
        count += 1
    return count + 1


def _papers(state: AcademyState) -> list[tuple[datetime, tuple[PaperItem, ...]]]:
    papers = [(record.started_at, record.paper) for record in state.attempts]
    if state.open_attempt is not None:
        papers.append((state.open_attempt.started_at, state.open_attempt.paper.items))
    return papers


def _last_variants(curriculum: Curriculum, state: AcademyState) -> dict[str, str]:
    """Exam slot -> variant served in the latest earlier paper that contained the slot."""
    latest: dict[str, tuple[datetime, str]] = {}
    for started, paper in _papers(state):
        for entry in paper:
            if not is_id('exam_slot', entry.slot_id):
                continue
            known = latest.get(entry.slot_id)
            if known is None or started > known[0]:
                latest[entry.slot_id] = (started, _variant_of(curriculum, entry.item_id))
    return {slot_id: variant for slot_id, (_moment, variant) in latest.items()}


def _check_text(text: str, where: str, *, limit: int = rules.STORED_ANSWER_MAX_CHARS) -> str:
    """A text that may be stored in an event: no NUL, valid UTF-8, at most `limit` characters."""
    if not isinstance(text, str):
        raise GateError(f'{where} : texte attendu')
    if '\x00' in text:
        raise GateError(f'{where} : caractère interdit')
    try:
        text.encode('utf-8')
    except UnicodeEncodeError:
        raise GateError(f'{where} : caractère illisible') from None
    if len(text) > limit:
        raise GateError(f'{where} : réponse trop longue ({len(text)} caractères, {limit} au plus)')
    return text


def _check_raw(value: object, where: str) -> RawAnswer | None:
    """normalize_raw with a French GateError (and the checks of the stored text)."""
    try:
        raw = normalize_raw(value)
    except ValueError as exc:
        raise GateError(f'{where} : {exc}') from None
    if isinstance(raw, str):
        _check_text(raw, where)
    return raw


def _json_raw(raw: RawAnswer | None) -> object:
    return list(raw) if isinstance(raw, tuple) else raw


def answers_empreinte(answers: object) -> str:
    """First 12 hex characters of the sha256 of the canonical JSON of `answers` (§4.4; same
    algorithm as brief.empreinte: ensure_ascii=False, sort_keys=True, separators=(',', ':'))."""
    text = json.dumps(answers, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False,
                      default=lambda value: list(value) if isinstance(value, tuple) else str(value))
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:rules.EMPREINTE_HEX_CHARS]


def open_answers(record: AttemptRecord) -> list[dict[str, object]]:
    """The frozen `ouverte` answers of a submitted copy, in paper order: [{'item_id', 'part', 'raw'}]
    (what the `correction` brief shows and what its empreinte covers)."""
    return [{'item_id': part.item_id, 'part': part.part_id, 'raw': _json_raw(part.raw)}
            for part in record.parts if not part.auto]


def attempt_empreinte(record: AttemptRecord) -> str:
    """Empreinte of the frozen ouverte answers of a submitted attempt (deviation 6 of the header)."""
    return answers_empreinte(open_answers(record))


def rendu_empreinte(target_id: str, now: datetime, controles: Mapping[str, object], liens: Sequence[str],
                    note: str) -> str:
    """Empreinte of a project or dossier rendu: every rendu gets its own (its time is hashed)."""
    return answers_empreinte({'cible': target_id, 'date': ev.utc_ts(_aware(now)),
                              'controles': {str(k): _json_raw(v) for k, v in sorted(controles.items())},   # type: ignore[arg-type]
                              'liens': [str(link) for link in liens], 'note': str(note)})


def option_order(attempt_id: str, item_id: str, n: int) -> tuple[int, ...]:
    """QCM option order of an item in a paper (§5.2: shuffled at render with attempt_id | item_id)."""
    return grading.choice_order(n, f'{attempt_id}|{item_id}')


def _locked(state: AcademyState) -> None:
    if state.open_attempt is not None:
        raise GateError(MSG_LOCKED)


def _gate(state: AcademyState, key: str) -> Gate:
    gate = state.gates.get(key)
    if gate is None:
        return Gate(False, (f'identifiant inconnu : {key}',))
    return gate


# =================================================================================================
# Gate and draw
# =================================================================================================

def can_open(state: AcademyState, assessment_id: str) -> Gate:
    """Return the gate computed by the reducer for this assessment (state.gates)."""
    gate = state.gates.get(assessment_id)
    if gate is not None:
        return gate
    try:
        kind = assessment_kind(assessment_id)
    except ValueError:
        return Gate(False, (f'évaluation inconnue : {assessment_id}',))
    if kind == 'cumulatif':
        if state.enrolled_on is None:
            return Gate(False, ("inscription non enregistrée : la date des examens cumulatifs n'est pas connue",))
        k = mastery.cumulative_index(assessment_id)
        due = mastery.cumulative_due(state.enrolled_on, k)
        return Gate(False, (f'examen cumulatif pas encore dû (prévu le {localtime.format_day(due)})',))
    return Gate(False, (f'évaluation absente du contenu : {assessment_id}',))


def _exam_slot_pick(curriculum: Curriculum, state: AcademyState, slot: ExamSlot, *, seed: tuple[object, ...],
                    previous_variant: str | None, taken: set[str], taken_variants: set[str]) -> Item | None:
    """Best eligible item of an exam slot not yet on this paper (§5.2)."""
    candidates = [item for item in slot.items if mastery.is_eligible(state, item.id) and item.id not in taken]
    if not candidates:
        return None
    return min(candidates, key=lambda item: (
        _seen(state, item.id), item.question_id in taken_variants,
        previous_variant is not None and item.question_id == previous_variant, _rank(*seed, item.id)))


def _slot_skills(slot: ExamSlot) -> frozenset[str]:
    found = set(slot.competences)
    for item in slot.items:
        found.update(_skills_of(item))
    return frozenset(found)


def _exam_module(curriculum: Curriculum, module_id: str) -> Module:
    module = curriculum.modules.get(module_id)
    if module is None:
        raise GateError(f'module inconnu : {module_id}')
    if module.evaluation != 'examen':
        raise GateError(f"{module_id} est évalué sur dossier : pas d'examen")
    if module.statut == 'fiche':
        raise GateError(f'module non encore rédigé : {module_id}')
    if module.examen is None or not module.examen.slots:
        raise GateError(_bank(f'examen de {module_id}'))
    return module


def _draw_exam(curriculum: Curriculum, state: AcademyState, assessment_id: str, attempt_no: int,
               user_id: str) -> tuple[tuple[PaperItem, ...], int, str | None, tuple[str, ...]]:
    module = _exam_module(curriculum, assessment_id[:-len('.EXAM')])
    assert module.examen is not None
    previous = _last_variants(curriculum, state)
    paper: list[PaperItem] = []
    gaps: list[str] = []
    taken: set[str] = set()
    for slot in module.examen.slots:
        item = _exam_slot_pick(curriculum, state, slot, seed=(user_id, assessment_id, slot.id, attempt_no),
                               previous_variant=previous.get(slot.id), taken=taken, taken_variants=set())
        if item is None:
            gaps.append(_bank(slot.id))
            continue
        taken.add(item.id)
        paper.append(PaperItem(slot.id, item.id, float(slot.points)))
    if gaps:
        raise GateError(gaps)
    return tuple(paper), module.examen.duree_min or rules.EXAM_DEFAULT_DURATION_MIN, module.id, ()


def _draw_reeval(curriculum: Curriculum, state: AcademyState, assessment_id: str, attempt_no: int,
                 user_id: str) -> tuple[tuple[PaperItem, ...], int, str | None, tuple[str, ...]]:
    module = _exam_module(curriculum, assessment_id[:-len('.REEVAL')])
    assert module.examen is not None
    slots = [slot for slot in module.examen.slots if mastery.is_question_slot(slot.id)]
    priority = mastery.reeval_priority_skills(curriculum, state, module.id)
    weak = {skill_id for skill_id in priority
            if (skill := state.skills.get(skill_id)) is not None and skill.pct is not None
            and skill.pct < rules.REEVAL_PRIORITY_PCT}

    def tier(slot: ExamSlot) -> int:
        # §5.2: slots tagged with a priority skill first (weak evidence before critical only), then the rest.
        skills = _slot_skills(slot)
        if skills & weak:
            return 0
        if skills & priority:
            return 1
        return 2

    ordered = sorted(slots, key=lambda slot: (tier(slot), _rank(user_id, assessment_id, attempt_no, slot.id)))
    previous = _last_variants(curriculum, state)
    chosen: dict[str, PaperItem] = {}
    for slot in ordered:
        if len(chosen) >= rules.REEVAL_QUESTIONS:
            break
        item = _exam_slot_pick(curriculum, state, slot, seed=(user_id, assessment_id, slot.id, attempt_no),
                               previous_variant=previous.get(slot.id), taken=set(), taken_variants=set())
        if item is not None:
            chosen[slot.id] = PaperItem(slot.id, item.id, float(slot.points))
    if len(chosen) < rules.REEVAL_QUESTIONS:
        raise GateError(_bank(f'réévaluation de {module.id}'))
    paper = tuple(chosen[slot.id] for slot in module.examen.slots if slot.id in chosen)
    return paper, rules.REEVAL_DURATION_MIN, module.id, ()


def _quiz_feasible(chosen: Sequence[Item], rest: Sequence[Item], n: int) -> bool:
    """Exact test: `chosen` can be completed to n items from `rest` with at most QUIZ_MAX_QCM qcm and
    at least QUIZ_MIN_LEVEL2 items of level >= 2 (mastery.quiz_paper_possible is the case chosen = [])."""
    missing = n - len(chosen)
    qcm_chosen = sum(1 for item in chosen if item.type in grading.CHOICE_TYPES)
    level2_chosen = sum(1 for item in chosen if item.niveau >= 2)
    if missing < 0 or qcm_chosen > rules.QUIZ_MAX_QCM:
        return False
    qcm = [item for item in rest if item.type in grading.CHOICE_TYPES]
    other = [item for item in rest if item.type not in grading.CHOICE_TYPES]
    qcm_l2 = sum(1 for item in qcm if item.niveau >= 2)
    other_l2 = sum(1 for item in other if item.niveau >= 2)
    for n_qcm in range(0, min(rules.QUIZ_MAX_QCM - qcm_chosen, len(qcm)) + 1):
        n_other = missing - n_qcm
        if n_other < 0 or n_other > len(other):
            continue
        if level2_chosen + min(n_other, other_l2) + min(n_qcm, qcm_l2) >= rules.QUIZ_MIN_LEVEL2:
            return True
    return False


def _one_per_question(items: Iterable[Item]) -> list[Item]:
    """The first item of every authored question (the value sets of a question share its type and level)."""
    first: dict[str, Item] = {}
    for item in items:
        first.setdefault(item.question_id, item)
    return list(first.values())


def draw_quiz_items(chapter: Chapter, state: AcademyState, *, seed: tuple[object, ...],
                    sans_code: bool = True) -> tuple[Item, ...]:
    """The quiz draw of §5.2 on the eligible pool of a chapter (empty tuple when the constraints
    cannot be met). Exposed for tests and for the linter's C140 check.

    sans_code: the programs written in the app (V2.md §4.1) leave the pool before anything is sorted, so that a
    draw without them does not depend on them. The new app passes False when its Python engine is on the device.

    A question comes once in a paper, whatever its number of value sets, as long as the eligible pool allows
    it; otherwise its value sets fill the places that the other questions leave empty."""
    if chapter.quiz is None:
        return ()
    n = chapter.quiz.n_questions or rules.QUIZ_QUESTIONS
    pool = [item for item in chapter.quiz.pool if not (sans_code and item.in_app)]
    position = {item.id: index for index, item in enumerate(pool)}
    ordered = sorted((item for item in pool if mastery.is_eligible(state, item.id)),
                     key=lambda item: (_seen(state, item.id), _rank(*seed, item.id)))
    if not _quiz_feasible([], ordered, n):
        return ()
    distinct = _quiz_feasible([], _one_per_question(ordered), n)       # a paper of n different questions exists
    chosen: list[Item] = []

    def take(candidate: Item) -> bool:
        picked = [*chosen, candidate]
        if distinct:
            questions = {item.question_id for item in picked}
            rest = _one_per_question(item for item in ordered if item.question_id not in questions)
        else:
            ids = {item.id for item in picked}
            rest = [item for item in ordered if item.id not in ids]
        if _quiz_feasible(picked, rest, n):
            chosen.append(candidate)
            return True
        return False

    def candidates() -> Iterator[Item]:
        """New questions first, then, if a paper of different questions does not exist, other value sets."""
        for repeat in (False,) if distinct else (False, True):
            for item in ordered:
                if (any(item.id == other.id for other in chosen)
                        or any(item.question_id == other.question_id for other in chosen) is not repeat):
                    continue
                yield item

    for skill_id in chapter.competences:                      # one item per chapter skill first
        if len(chosen) >= n:
            break
        if any(skill_id in _skills_of(item) for item in chosen):
            continue
        for candidate in candidates():
            if skill_id in _skills_of(candidate) and take(candidate):
                break
    for candidate in candidates():                             # then lowest seen
        if len(chosen) >= n:
            break
        take(candidate)
    if len(chosen) < n:                                        # unreachable when feasible (kept as a guard)
        return ()
    return tuple(sorted(chosen, key=lambda item: position[item.id]))


def _draw_quiz(curriculum: Curriculum, state: AcademyState, assessment_id: str, attempt_no: int,
               user_id: str) -> tuple[tuple[PaperItem, ...], int, str | None, tuple[str, ...]]:
    chapter_id = assessment_id[:-len('.QUIZ')]
    try:
        chapter = curriculum.chapter(chapter_id)
    except KeyError:
        raise GateError(f'chapitre inconnu : {chapter_id}') from None
    if chapter.quiz is None:
        raise GateError(f'quiz absent du contenu : {chapter_id}')
    items = draw_quiz_items(chapter, state, seed=(user_id, assessment_id, attempt_no))
    if not items:
        raise GateError(_bank(f'quiz {chapter_id}'))
    return (tuple(PaperItem(chapter.id, item.id, float(item.points)) for item in items),
            chapter.quiz.duree_min, chapter.module_id, ())


def _draw_chapter_diagnostic(curriculum: Curriculum, state: AcademyState, assessment_id: str, attempt_no: int,
                             user_id: str) -> tuple[tuple[PaperItem, ...], int, str | None, tuple[str, ...]]:
    chapter_id = assessment_id[:-len('.DIAG')]
    try:
        chapter = curriculum.chapter(chapter_id)
    except KeyError:
        raise GateError(f'chapitre inconnu : {chapter_id}') from None
    if not chapter.diagnostic:
        raise GateError(f'diagnostic absent du contenu : {chapter_id}')
    return (tuple(PaperItem(chapter.id, item.id, float(item.points)) for item in chapter.diagnostic),
            rules.CHAPTER_DIAGNOSTIC_DURATION_MIN, chapter.module_id, ())


def _draw_initial_diagnostic(curriculum: Curriculum, state: AcademyState, assessment_id: str, attempt_no: int,
                             user_id: str) -> tuple[tuple[PaperItem, ...], int, str | None, tuple[str, ...]]:
    diagnostic = curriculum.diagnostics.get(assessment_id)
    if diagnostic is None or not diagnostic.items:
        raise GateError(f'diagnostic initial absent du contenu : {assessment_id}')
    return (tuple(PaperItem('', item.id, float(item.points)) for item in diagnostic.items),
            diagnostic.duree_min, None, ())


def _draw_rappel(curriculum: Curriculum, state: AcademyState, assessment_id: str, attempt_no: int,
                 user_id: str) -> tuple[tuple[PaperItem, ...], int, str | None, tuple[str, ...]]:
    moment = state.now if state.now is not None else datetime.max.replace(tzinfo=timezone.utc)
    candidates = mastery.rappel_candidates(curriculum, state, moment)
    ordered = sorted(candidates, key=lambda item: (_seen(state, item.id), _rank(user_id, assessment_id, attempt_no, item.id)))
    chosen = ordered[:rules.RAPPEL_QUESTIONS]
    if not chosen:
        raise GateError(f'rappel impossible : aucun item de quiz corrigé dans un chapitre compris depuis au moins '
                        f'{rules.RAPPEL_MIN_AGE_DAYS} jours')
    return (tuple(PaperItem(item.chapter_id or '', item.id, float(item.points)) for item in chosen),
            rules.RAPPEL_DURATION_MIN, None, ())


def _draw_cumulative(curriculum: Curriculum, state: AcademyState, assessment_id: str, attempt_no: int,
                     user_id: str) -> tuple[tuple[PaperItem, ...], int, str | None, tuple[str, ...]]:
    recent, older = mastery.cumulative_groups(curriculum, state, assessment_id)
    scope = tuple(recent) + tuple(older)
    if not scope:
        raise GateError(_bank(assessment_id))
    previous = _last_variants(curriculum, state)
    taken: set[str] = set()
    taken_variants: set[str] = set()

    def slots_of(module_id: str, questions: bool) -> list[ExamSlot]:
        module = curriculum.modules.get(module_id)
        if module is None or module.examen is None:
            return []
        slots = [slot for slot in module.examen.slots if mastery.is_question_slot(slot.id) == questions]
        return sorted(slots, key=lambda slot: _rank(user_id, assessment_id, attempt_no, slot.id))

    def round_robin(modules: Sequence[str], questions: bool, count: int) -> list[tuple[ExamSlot, Item]]:
        chosen: list[tuple[ExamSlot, Item]] = []
        slots = {module_id: slots_of(module_id, questions) for module_id in modules}
        cursor = {module_id: 0 for module_id in modules}
        active = [module_id for module_id in modules if slots[module_id]]
        while len(chosen) < count and active:
            for module_id in list(active):
                if len(chosen) >= count:
                    break
                own = slots[module_id]
                found: tuple[ExamSlot, Item] | None = None
                for step in range(len(own)):
                    slot = own[(cursor[module_id] + step) % len(own)]
                    item = _exam_slot_pick(curriculum, state, slot, seed=(user_id, assessment_id, slot.id, attempt_no),
                                           previous_variant=previous.get(slot.id), taken=taken,
                                           taken_variants=taken_variants)
                    if item is not None:
                        cursor[module_id] = (cursor[module_id] + step + 1) % len(own)
                        found = (slot, item)
                        break
                if found is None:
                    active.remove(module_id)
                    continue
                chosen.append(found)
                taken.add(found[1].id)
                taken_variants.add(found[1].question_id)
        return chosen

    total = rules.CUMULATIVE_QUESTIONS
    recent_share = rules.CUMULATIVE_RECENT_QUESTIONS if older else total
    questions = round_robin(recent, True, recent_share)
    questions += round_robin(older, True, total - len(questions))
    if len(questions) < total:                                 # a group could not fill its share
        questions += round_robin(recent, True, total - len(questions))
    problems = round_robin(recent, False, rules.CUMULATIVE_PROBLEMS)
    if len(problems) < rules.CUMULATIVE_PROBLEMS:
        problems += round_robin(older, False, rules.CUMULATIVE_PROBLEMS - len(problems))
    if len(questions) < total or len(problems) < rules.CUMULATIVE_PROBLEMS:
        raise GateError(_bank(assessment_id))
    paper = tuple(PaperItem(slot.id, item.id, float(rules.CUMULATIVE_QUESTION_POINTS)) for slot, item in questions)
    paper += tuple(PaperItem(slot.id, item.id, float(rules.CUMULATIVE_PROBLEM_POINTS)) for slot, item in problems)
    return paper, rules.CUMULATIVE_DURATION_MIN, None, scope


_DRAWS = {
    'examen': _draw_exam, 'reevaluation': _draw_reeval, 'quiz': _draw_quiz,
    'diagnostic_chapitre': _draw_chapter_diagnostic, 'diagnostic_initial': _draw_initial_diagnostic,
    'rappel': _draw_rappel, 'cumulatif': _draw_cumulative,
}


def paper_content_hash(curriculum: Curriculum, assessment_id: str, items: Sequence[PaperItem]) -> str:
    """content.content_hash of the assessment (its source files under curriculum.root); for a
    curriculum built in memory (no source file), a hash of the paper's items as loaded."""
    root = str(curriculum.root)
    if root not in ('', '.'):
        try:
            return content_module.content_hash(curriculum, assessment_id)
        except Exception:
            pass
    digest = hashlib.sha256(assessment_id.encode('utf-8'))
    for entry in items:
        digest.update(b'\0' + entry.item_id.encode('utf-8') + b'\0')
        digest.update(repr(_item_or_none(curriculum, entry.item_id)).encode('utf-8'))
    return digest.hexdigest()[:rules.CONTENT_HASH_HEX_CHARS]


def draw_paper(curriculum: Curriculum, state: AcademyState, assessment_id: str, *,
               user_id: str = 'default') -> Paper:
    """Build the next paper with the deterministic rules of §5.2; raise GateError if the bank is exhausted."""
    try:
        kind = assessment_kind(assessment_id)
    except ValueError:
        raise GateError(f'évaluation inconnue : {assessment_id}') from None
    draw = _DRAWS.get(kind)
    if draw is None:
        raise GateError(f"{assessment_id} n'a pas de copie : c'est un projet ou un dossier")
    attempt_no = _attempt_no(state, assessment_id)
    items, duree_min, module_id, scope = draw(curriculum, state, assessment_id, attempt_no, user_id)
    return Paper(assessment_id=assessment_id, kind=kind, module_id=module_id, attempt_no=attempt_no,
                 items=items, duree_min=int(duree_min), content_hash=paper_content_hash(curriculum, assessment_id, items),
                 scope=scope)


# =================================================================================================
# Attempt lifecycle (§5.3)
# =================================================================================================

def start_attempt(curriculum: Curriculum, state: AcademyState, assessment_id: str, now: datetime, *,
                  attempt_id: str, direct: bool = False) -> Event:
    """Check the gate, draw the paper and build attempt_started (event_id = attempt_id); raise GateError."""
    moment = _aware(now)
    try:
        kind = assessment_kind(assessment_id)
    except ValueError:
        raise GateError(f'évaluation inconnue : {assessment_id}') from None
    if kind not in PAPER_KINDS:
        raise GateError(f"{assessment_id} n'a pas de copie : c'est un projet ou un dossier")
    if not ev.is_uuid4(attempt_id):
        raise GateError("identifiant de tentative invalide : rafraîchis la page")
    gate = can_open(state, assessment_id)
    if not gate.ok:
        raise GateError(gate.reasons)
    is_direct = False
    if kind == 'examen':
        module_state = state.modules.get(assessment_id[:-len('.EXAM')])
        available = module_state is not None and module_state.direct_exam_available
        if direct and not available:
            raise GateError("examen direct déjà utilisé : l'examen demande maintenant que le module soit prêt")
        is_direct = bool(direct) or (available and module_state is not None and not module_state.pret)
    elif direct:
        raise GateError("l'examen direct ne concerne que l'examen d'un module")
    paper = draw_paper(curriculum, state, assessment_id)
    deadline = moment + timedelta(minutes=paper.duree_min)
    payload = {
        'kind': kind, 'attempt_no': paper.attempt_no, 'direct': is_direct, 'started_at': ev.utc_ts(moment),
        'deadline': ev.utc_ts(deadline), 'duree_min': paper.duree_min, 'content_hash': paper.content_hash,
        'rules_version': rules.RULES_VERSION, 'scope': list(paper.scope),
        'paper': [{'slot_id': entry.slot_id, 'item_id': entry.item_id, 'points': entry.points} for entry in paper.items],
    }
    return ev.new_event('attempt_started', payload=payload, now=moment, event_id=attempt_id,
                        module_id=module_of_id(assessment_id), ref_id=assessment_id)


def _open_attempt(state: AcademyState) -> OpenAttempt:
    attempt = state.open_attempt
    if attempt is None:
        raise GateError(MSG_NO_ATTEMPT)
    return attempt


def _paper_answers(attempt: OpenAttempt, answers: Mapping[tuple[str, str], object], *,
                   strict: bool = True) -> dict[tuple[str, str], RawAnswer | None]:
    """Answers restricted to the items of the paper and to valid part ids, normalised. An answer that
    cannot be stored raises GateError (strict) or is left out (not strict: late values, which are kept
    for the record only, must never prevent the copy from being handed in)."""
    on_paper = {entry.item_id for entry in attempt.paper.items}
    found: dict[tuple[str, str], RawAnswer | None] = {}
    for key, value in answers.items():
        if not isinstance(key, tuple) or len(key) != 2:
            continue
        item_id, part_id = str(key[0]), str(key[1])
        if item_id not in on_paper or _PART_ID.match(part_id) is None:
            continue
        try:
            found[(item_id, part_id)] = _check_raw(value, f'{item_id} {part_id}'.strip())
        except GateError:
            if strict:
                raise
    return found


def save_answers(state: AcademyState, answers: Mapping[tuple[str, str], RawAnswer | None], now: datetime, *,
                 event_id: str) -> Event:
    """Build one answer_saved for the open attempt; raise GateError after deadline + grace or with no open attempt."""
    moment = _aware(now)
    attempt = _open_attempt(state)
    limit = attempt.deadline + _GRACE
    if moment > limit:
        raise GateError(f'délai dépassé : les réponses ne sont plus enregistrées depuis le {_fmt_dt(limit)} '
                        '(rends la copie)')
    if not state.writable:
        raise GateError(MSG_READ_ONLY)
    given = _paper_answers(attempt, answers)
    _check_paper_size({**attempt.drafts, **given})
    changed = [
        {'item_id': item_id, 'part': part_id, 'raw': _json_raw(raw)}
        for (item_id, part_id), raw in given.items()
        if attempt.drafts.get((item_id, part_id), '') != raw]
    return ev.new_event('answer_saved', payload={'answers': changed}, now=moment, event_id=event_id,
                        module_id=attempt.module_id, ref_id=attempt.attempt_id)


def _check_paper_size(drafts: Mapping[tuple[str, str], RawAnswer | None]) -> None:
    """The answers of a copy must fit in one attempt_submitted event (64 kB with the frozen keys)."""
    size = sum(len(raw.encode('utf-8')) for raw in drafts.values() if isinstance(raw, str))
    if size > rules.PAPER_ANSWERS_MAX_BYTES:
        raise GateError(f'copie trop longue : {size} octets de réponses, {rules.PAPER_ANSWERS_MAX_BYTES} au plus '
                        '(raccourcis tes réponses rédigées)')


def _row_points(part: Part, item: Item, paper_points: float) -> float:
    total = sum(max(0.0, float(p.points)) for p in item.parts)
    if total <= 0:
        return paper_points / max(1, len(item.parts))
    return float(part.points) * paper_points / total


def submit_attempt(curriculum: Curriculum, state: AcademyState, now: datetime, *,
                   closed_by: Literal['rendu', 'abandon', 'delai', 'annule'], sans_aide: bool,
                   late_answers: Mapping[tuple[str, str], RawAnswer | None] = _NO_ANSWERS,
                   lab_runs: Sequence[LabRun] = ()) -> Event:
    """Grade the saved drafts of the open attempt and build attempt_submitted with frozen keys and figures.

    `late_answers`: values of the paper received with this submission. On time (now <= deadline +
    120 s) they are graded over the drafts; later they are stored under `tardif` and not graded, and
    'rendu' becomes 'delai'. `lab_runs` (extra): the lab_run records known now, for `code` parts.
    An attempt whose paper holds an item that no longer exists closes as 'annule'."""
    moment = _aware(now)
    attempt = _open_attempt(state)
    if closed_by not in CLOSED_BY:
        raise GateError(f'clôture inconnue : {closed_by!r}')
    if not state.writable:
        raise GateError(MSG_READ_ONLY)
    limit = attempt.deadline + _GRACE
    expired = moment > limit
    items = [(entry, _item_or_none(curriculum, entry.item_id)) for entry in attempt.paper.items]
    missing = [entry.item_id for entry, item in items if item is None]
    closing: str = closed_by
    if missing:
        closing = 'annule'
    elif closed_by == 'annule':
        raise GateError("annulation impossible : tous les items de la copie existent encore dans le contenu")
    elif closed_by == 'delai' and moment <= attempt.deadline:
        raise GateError(f"la copie ne peut être close pour délai qu'après l'échéance ({_fmt_dt(attempt.deadline)})")
    elif closed_by == 'rendu' and expired:
        closing = 'delai'

    late = _paper_answers(attempt, late_answers, strict=not expired)
    graded: dict[tuple[str, str], RawAnswer | None] = dict(attempt.drafts)
    tardif: list[dict[str, object]] = []
    if expired:
        tardif = [{'item_id': item_id, 'part': part_id, 'raw': _json_raw(raw)}
                  for (item_id, part_id), raw in late.items() if attempt.drafts.get((item_id, part_id), '') != raw]
    else:
        graded.update(late)
        _check_paper_size(graded)

    window = (attempt.started_at, limit)
    rows: list[dict[str, object]] = []
    for entry, item in items:
        if item is None:
            continue
        given = {part.id: graded.get((item.id, part.id), '') for part in item.parts}
        result = grading.grade(item, given, lab_runs=tuple(lab_runs), window=window)
        by_part = {part_result.part_id: part_result for part_result in result.parts}
        for part in item.parts:
            outcome = by_part[part.id]
            points = _row_points(part, item, entry.points)
            awarded = min(points, outcome.awarded * points / part.points) if part.points > 0 else 0.0
            raw = None if part.type == 'code' else given.get(part.id, '')
            rows.append({
                'item_id': item.id, 'slot_id': entry.slot_id or None, 'part': part.id, 'type': part.type,
                'niveau': min(4, max(1, int(part.niveau))),
                'competences': list(part.competences or item.competences),
                'points': points, 'auto': outcome.auto, 'raw': _json_raw(raw), 'status': outcome.status,
                'awarded': max(0.0, awarded), 'error_tag': outcome.error_tag, 'cle': grading.key_text(part)})
    payload = {
        'assessment_id': attempt.assessment_id, 'kind': attempt.kind, 'attempt_no': attempt.paper.attempt_no,
        'closed_by': closing, 'sans_aide': bool(sans_aide),
        'duration_s': max(0.0, (moment - attempt.started_at).total_seconds()),
        'rules_version': attempt.rules_version, 'content_hash': attempt.paper.content_hash,
        'parts': rows, 'tardif': tardif,
    }

    def build(body: Mapping[str, object]) -> Event:
        return ev.new_event('attempt_submitted', payload=body, now=moment,
                            event_id=ev.submission_event_id(attempt.attempt_id),
                            module_id=module_of_id(attempt.assessment_id), ref_id=attempt.attempt_id)

    # When the late values (stored, never graded) make the event exceed MAX_EVENT_BYTES, keep their start
    # only, then none, so that the copy can always be handed in.
    short = [{**entry, 'raw': entry['raw'][:rules.TARDIF_KEPT_CHARS] if isinstance(entry['raw'], str)
              else entry['raw']} for entry in tardif]
    attempts = [payload] + ([{**payload, 'tardif': short}, {**payload, 'tardif': []}] if tardif else [])
    problem = ''
    for body in attempts:
        try:
            return build(body)
        except ev.EventError as exc:
            problem = str(exc)
    raise GateError(f'copie impossible à enregistrer : {problem}')


def public_paper(curriculum: Curriculum, paper: Paper) -> tuple[tuple[PaperItem, Item | None], ...]:
    """What the paper screen may render: each entry with the public view of its item (no key, no
    solution, no hint), or None when the item no longer exists (the copy will close as 'annule')."""
    found: list[tuple[PaperItem, Item | None]] = []
    for entry in paper.items:
        item = _item_or_none(curriculum, entry.item_id)
        found.append((entry, grading.public_view(item) if item is not None else None))
    return tuple(found)


def paper_gaps(curriculum: Curriculum, attempt: OpenAttempt,
               answers: Mapping[tuple[str, str], RawAnswer | None] = _NO_ANSWERS) -> tuple[tuple[str, str, str], ...]:
    """Typed parts of the paper that are empty or unreadable, as (item_id, part_id, status), for the
    confirmation panel of §5.3 (`answers` overrides the saved drafts)."""
    values: dict[tuple[str, str], RawAnswer | None] = dict(attempt.drafts)
    for key, value in answers.items():
        try:
            values[(str(key[0]), str(key[1]))] = normalize_raw(value)
        except (ValueError, IndexError, TypeError):
            values[(str(key[0]), str(key[1]))] = ''
    found: list[tuple[str, str, str]] = []
    for entry in attempt.paper.items:
        item = _item_or_none(curriculum, entry.item_id)
        if item is None:
            continue
        given = {part.id: values.get((item.id, part.id), '') for part in item.parts}
        result = grading.grade(item, given)
        statuses = {part.part_id: part.status for part in result.parts}
        for part_id in grading.incomplete_parts(item, result):
            found.append((item.id, part_id, statuses[part_id]))
    return tuple(found)


# =================================================================================================
# Rubrics and defences (§4.4, §6.7)
# =================================================================================================

def _project_grid(curriculum: Curriculum, target_id: str) -> tuple[tuple, tuple[str, ...], bool]:
    """(criteria, oral questions, is_dossier) of a project or a dossier; GateError when unknown."""
    if target_id.endswith('.DOSSIER'):
        module = curriculum.modules.get(module_of_id(target_id) or '')
        if module is None or module.dossier is None:
            raise GateError(f'dossier inconnu : {target_id}')
        return module.dossier.criteres, module.dossier.questions_orales, True
    project = curriculum.projects.get(target_id)
    if project is None:
        raise GateError(f'projet inconnu : {target_id}')
    return project.criteres, project.questions_orales, False


def _graded_project(state: AcademyState, target_id: str) -> ProjectState:
    project = state.projects.get(target_id)
    if project is None:
        raise GateError(f'projet ou dossier inconnu : {target_id}')
    if project.empreinte is None or project.statut not in ('rendu', 'valide', 'a_reprendre'):
        raise GateError(f"{target_id} n'a pas de rendu à corriger (statut : {project.statut})")
    return project


def _common_grading_checks(state: AcademyState, source: str, sources: Sequence[str], commentaire: str,
                           correcteur: str) -> None:
    _locked(state)
    if not state.writable:
        raise GateError(MSG_READ_ONLY)
    if source not in sources:
        raise GateError(f'source de correction inconnue : {source!r}')
    _check_text(commentaire, 'commentaire')
    _check_text(correcteur, 'correcteur', limit=200)
    if source == 'humain' and not correcteur.strip():
        raise GateError('correction humaine : indique le nom du correcteur')


def _summative_store(curriculum: Curriculum, state: AcademyState, target_id: str) -> None:
    """A dossier or a practical exam validates something (DECISIONS 4): its gradings need a complete and
    durable store, like an exam, or a validation could be lost at the next restart."""
    project = curriculum.projects.get(target_id)
    if not (is_id('dossier', target_id) or (project is not None and project.type == 'examen_pratique')):
        return
    if not state.complete:
        raise GateError(mastery.MSG_INCOMPLETE)
    if not state.durable:
        raise GateError(mastery.MSG_NOT_DURABLE)


def grade_rubric(curriculum: Curriculum, state: AcademyState, target_id: str, grades: Sequence[RubricGrade], *,
                 source: Literal['auto_evaluation', 'ia', 'humain'], empreinte: str, now: datetime,
                 event_id: str, commentaire: str = '', correcteur: str = '') -> Event:
    """Build rubric_graded for an attempt, a project or a dossier after checking criteria and empreinte."""
    moment = _aware(now)
    _common_grading_checks(state, source, RUBRIC_SOURCES, commentaire, correcteur)
    if not grades:
        raise GateError('aucun critère noté')
    module_id: str | None
    if ev.is_uuid4(target_id):
        record = next((r for r in state.attempts if r.attempt_id == target_id), None)
        if record is None:
            raise GateError(f'copie inconnue ou pas encore rendue : {target_id}')
        if record.decision == 'annule':
            raise GateError('copie annulée : rien à corriger')
        criteria: dict[tuple[str, str], int] = {}
        for part in record.parts:
            if part.auto:
                continue
            item = _item_or_none(curriculum, part.item_id)
            content_part = next((p for p in item.parts if p.id == part.part_id), None) if item is not None else None
            if content_part is None or not content_part.criteres:
                raise GateError(f'critères introuvables dans le contenu actuel : {part.item_id} {part.part_id}'.strip())
            criteria[(part.item_id, part.part_id)] = len(content_part.criteres)
        if not criteria:
            raise GateError("cette copie n'a aucune réponse rédigée à corriger")
        expected = attempt_empreinte(record)
        module_id = record.module_id
    else:
        grid, _questions, _dossier = _project_grid(curriculum, target_id)
        _summative_store(curriculum, state, target_id)
        project = _graded_project(state, target_id)
        if not grid:
            raise GateError(f"{target_id} n'a pas de grille de correction")
        criteria = {('', ''): len(grid)}
        expected = project.empreinte or ''
        module_id = module_of_id(target_id)
    if empreinte != expected:
        raise GateError(f'empreinte {empreinte!r} différente de celle de la copie à corriger ({expected})')
    seen: dict[tuple[str, str], set[int]] = {}
    for grade in grades:
        key = (grade.item_id, grade.part_id)
        if key not in criteria:
            raise GateError(f'partie sans critère à noter : {grade.item_id} {grade.part_id}'.strip())
        if isinstance(grade.critere, bool) or not isinstance(grade.critere, int) \
                or not 0 <= grade.critere < criteria[key]:
            raise GateError(f'critère hors grille : {grade.critere} ({criteria[key]} critères)')
        if grade.critere in seen.setdefault(key, set()):
            raise GateError(f'critère {grade.critere} noté deux fois')
        seen[key].add(grade.critere)
    for key, indexes in seen.items():
        if len(indexes) != criteria[key]:
            where = f'{key[0]} {key[1]}'.strip() or target_id
            raise GateError(f'chaque critère doit être noté : {len(indexes)} sur {criteria[key]} pour {where}')
    payload = {'source': source, 'empreinte': empreinte, 'commentaire': commentaire, 'correcteur': correcteur,
               'grades': [{'item_id': g.item_id, 'part': g.part_id, 'critere': g.critere, 'ok': bool(g.ok)}
                          for g in grades]}
    return ev.new_event('rubric_graded', payload=payload, now=moment, event_id=event_id, module_id=module_id,
                        ref_id=target_id)


def grade_oral(curriculum: Curriculum, state: AcademyState, target_id: str, grades: Sequence[OralGrade], *,
               source: Literal['ia', 'humain'], now: datetime, event_id: str,
               commentaire: str = '', correcteur: str = '') -> Event:
    """Build defense_graded for a project or a dossier that is 'rendu'."""
    moment = _aware(now)
    _common_grading_checks(state, source, DEFENSE_SOURCES, commentaire, correcteur)
    _grid, questions, dossier = _project_grid(curriculum, target_id)
    _summative_store(curriculum, state, target_id)
    project = _graded_project(state, target_id)
    if not questions:
        raise GateError(f"{target_id} n'a pas de questions orales")
    indexes: set[int] = set()
    for grade in grades:
        if isinstance(grade.question, bool) or not isinstance(grade.question, int) \
                or not 0 <= grade.question < len(questions):
            raise GateError(f'question hors liste : {grade.question} ({len(questions)} questions)')
        if grade.question in indexes:
            raise GateError(f'question {grade.question} notée deux fois')
        indexes.add(grade.question)
    required = len(questions) if dossier else min(rules.DEFENSE_MIN_QUESTIONS, len(questions))
    if len(indexes) < required:
        raise GateError(f'soutenance incomplète : {len(indexes)} question(s) notée(s), {required} requises')
    payload = {'source': source, 'empreinte': project.empreinte, 'commentaire': commentaire,
               'correcteur': correcteur, 'grades': [{'question': g.question, 'ok': bool(g.ok)} for g in grades]}
    return ev.new_event('defense_graded', payload=payload, now=moment, event_id=event_id,
                        module_id=module_of_id(target_id), ref_id=target_id)


# =================================================================================================
# Exercises (§5.6), checkpoints, projects
# =================================================================================================

def _exercise(curriculum: Curriculum, state: AcademyState, item_id: str) -> tuple[Item, ExerciseState]:
    """The exercise item and its state, or GateError: unknown item, not an exercise (exam, quiz and
    diagnostic items are refused, §5.7), lessons of its module closed, lock, read-only store."""
    item = _item_or_none(curriculum, item_id)
    if item is None:
        raise GateError(f'exercice inconnu : {item_id}')
    if item.usage != 'exercice':
        raise GateError(f"{item_id} n'est pas un exercice : ni solution ni correction avant la fin de son évaluation")
    _locked(state)
    gate = _gate(state, item.module_id or '')
    if not gate.ok:
        raise GateError(gate.reasons)
    exercise = state.exercises.get(item_id)
    if exercise is None:
        raise GateError(f'exercice indisponible : {item_id}')
    return item, exercise


def serve_exercise(curriculum: Curriculum, state: AcademyState, question_id: str) -> str:
    """Item id to serve when an exercise question is opened (§5.6): the item with an open cycle, else
    the first item never attempted, else the least recently attempted one that can be answered."""
    items = [item for item in curriculum.items_of_question(question_id) if item.usage == 'exercice']
    if not items:
        raise GateError(f'exercice inconnu : {question_id}')
    states = [(position, item, state.exercises.get(item.id)) for position, item in enumerate(items)]
    for _position, item, exercise in states:
        if exercise is not None and exercise.cycle_open:
            return item.id
    for _position, item, exercise in states:
        if exercise is None or (exercise.cycle == 0 and exercise.first_try_at is None):
            return item.id
    floor = datetime.min.replace(tzinfo=timezone.utc)
    answerable = [entry for entry in states if entry[2] is not None and entry[2].retry_at is None] or states
    return min(answerable, key=lambda entry: ((entry[2].last_try_at if entry[2] else None) or floor, entry[0]))[1].id


def answer_exercise(curriculum: Curriculum, state: AcademyState, item_id: str, answers: Answers,
                    now: datetime, *, event_id: str) -> tuple[GradeResult, Event | None]:
    """Grade an exercise answer; the event is None when the submission is not a try (§5.6); GateError if not allowed."""
    moment = _aware(now)
    item, exercise = _exercise(curriculum, state, item_id)
    if item.in_app:
        raise GateError('Cet exercice se fait dans la nouvelle version.')
    if item.type == 'code':
        lab = next((part.lab for part in item.parts if part.lab), '')
        raise GateError(f'exercice de code : lance « python -m academy.lab check {lab} » sur ton ordinateur ; '
                        'chaque exécution compte comme un essai')
    if exercise.retry_at is not None and moment < exercise.retry_at:
        raise GateError(f'nouvel essai possible à partir du {_fmt_dt(exercise.retry_at)} '
                        '(la solution a été affichée)')
    if not exercise.can_answer and exercise.retry_at is None:
        raise GateError(f'exercice indisponible : {item_id}')
    given: dict[str, RawAnswer | None] = {}
    shown: dict[str, object] = {}                # what the grader sees: an unreadable value is graded 'invalide'
    readable = True
    for part in item.parts:
        value = answers.get(part.id, '') if isinstance(answers, Mapping) else ''
        try:
            raw = normalize_raw(value)
        except ValueError:
            readable = False
            raw = ''
        if raw is None:                       # "je ne sais pas" exists only in initial diagnostics
            raw = ''
        if isinstance(raw, str):
            _check_text(raw, 'réponse')
        given[part.id] = raw
        shown[part.id] = raw if raw != '' or value is None else value
    result = grading.grade(item, shown)   # type: ignore[arg-type]
    if not readable or not grading.is_try(item, result, given) or result.status not in ('correct', 'incorrect'):
        return _not_a_try(result), None
    payload = {'answers': {part.id: _json_raw(given[part.id]) for part in item.parts},
               'status': result.status, 'awarded': result.awarded, 'points': result.points,
               'error_tags': [part.error_tag for part in result.parts if part.error_tag]}
    event = ev.new_event('exercise_answered', payload=payload, now=moment, event_id=event_id,
                         module_id=item.module_id, ref_id=item.id)
    return result, event


def _not_a_try(result: GradeResult) -> GradeResult:
    """§5.6: a submission that is not a try tells only why: its empty or unreadable parts, with their
    reading message. The verdict, the points and the feedback of the other parts stay hidden (they
    would let the student test one part at a time without spending a try)."""
    parts = tuple(part for part in result.parts if part.status in ('vide', 'invalide'))
    status: grading.Status = 'invalide' if any(part.status == 'invalide' for part in parts) else 'vide'
    return GradeResult(result.item_id, status, 0.0, result.points, parts)


def reveal_hint(curriculum: Curriculum, state: AcademyState, item_id: str, index: int, now: datetime, *,
                event_id: str) -> Event:
    """Build hint_revealed for hint `index`, or raise GateError."""
    moment = _aware(now)
    item, exercise = _exercise(curriculum, state, item_id)
    total = len(item.indices)
    if isinstance(index, bool) or not isinstance(index, int) or not 0 <= index < total:
        raise GateError(f'indice inexistant : {index + 1 if isinstance(index, int) else index} ({total} indice(s))')
    if not exercise.cycle_open or exercise.tries < 1:
        raise GateError('indice disponible après un premier essai')
    if index < exercise.hints_revealed:
        raise GateError(f'indice {index + 1} déjà affiché')
    if index > exercise.hints_revealed:
        raise GateError(f"affiche d'abord l'indice {exercise.hints_revealed + 1}")
    return ev.new_event('hint_revealed', payload={'index': index}, now=moment, event_id=event_id,
                        module_id=item.module_id, ref_id=item.id)


def solution_reason(exercise: ExerciseState, now: datetime, *, abandon: bool = False) -> tuple[str | None, tuple[str, ...]]:
    """(raison, ()) when §5.6 allows the solution now, else (None, French reasons)."""
    moment = _aware(now)
    hints_ok = exercise.hints_revealed >= exercise.hints_total
    if abandon:
        if not exercise.cycle_open:
            return None, ('aucun essai en cours à abandonner',)
        reasons: list[str] = []
        if exercise.wrong_tries < rules.ABANDON_MIN_TRIES:
            reasons.append(f'abandon possible après {rules.ABANDON_MIN_TRIES} essai faux au moins')
        if not hints_ok:
            reasons.append(f'abandon possible une fois tous les indices affichés '
                           f'({exercise.hints_revealed}/{exercise.hints_total})')
        started = exercise.cycle_started_at
        elapsed = (moment - started).total_seconds() if started is not None else 0.0
        if elapsed < rules.ABANDON_MIN_S:
            reasons.append(f'abandon possible {rules.ABANDON_MIN_S // 60} minutes après le premier essai '
                           f'({int(elapsed // 60)} min écoulée(s))')
        return (None, tuple(reasons)) if reasons else ('abandon', ())
    if exercise.cycle_open:
        if exercise.wrong_tries >= rules.SOLUTION_MIN_WRONG and hints_ok:
            return 'erreurs', ()
        return None, (f'solution disponible après une réponse correcte, ou après {rules.SOLUTION_MIN_WRONG} essais '
                      f'faux et tous les indices ({exercise.wrong_tries} essai(s) faux, '
                      f'{exercise.hints_revealed}/{exercise.hints_total} indice(s))',)
    if any(outcome in mastery.SUCCESS_OUTCOMES for _n, _s, outcome in exercise.cycles):
        return 'reussi', ()
    if exercise.solution_revealed:
        return 'erreurs', ()
    return None, ('solution disponible après une réponse correcte, ou après '
                  f'{rules.SOLUTION_MIN_WRONG} essais faux et tous les indices',)


def reveal_solution(curriculum: Curriculum, state: AcademyState, item_id: str, now: datetime, *,
                    event_id: str, abandon: bool = False) -> Event:
    """Build solution_revealed, or raise GateError when §5.6 does not allow it yet."""
    moment = _aware(now)
    item, exercise = _exercise(curriculum, state, item_id)
    raison, reasons = solution_reason(exercise, moment, abandon=abandon)
    if raison is None:
        raise GateError(reasons)
    return ev.new_event('solution_revealed', payload={'raison': raison}, now=moment, event_id=event_id,
                        module_id=item.module_id, ref_id=item.id)


def answer_checkpoint(curriculum: Curriculum, state: AcademyState, checkpoint_id: str, raw: str,
                      now: datetime, *, event_id: str) -> tuple[PartResult, Event | None]:
    """Grade a lesson checkpoint; the event is None for empty or unreadable input; GateError if lessons are closed."""
    moment = _aware(now)
    try:
        checkpoint = curriculum.checkpoint(checkpoint_id)
    except KeyError:
        raise GateError(f'point de contrôle inconnu : {checkpoint_id}') from None
    _locked(state)
    module_id = module_of_id(checkpoint_id) or ''
    gate = _gate(state, module_id)
    if not gate.ok:
        raise GateError(gate.reasons)
    text = raw if isinstance(raw, str) else ''
    result = grading.grade_part(checkpoint.part, text, seed=grading.part_seed(checkpoint_id, checkpoint.part.id))
    if result.status not in ('correct', 'incorrect'):
        return result, None
    _check_text(text, 'réponse')
    event = ev.new_event('checkpoint_answered', payload={'raw': text, 'status': result.status}, now=moment,
                         event_id=event_id, module_id=module_id, ref_id=checkpoint_id)
    return result, event


def update_project(curriculum: Curriculum, state: AcademyState, target_id: str, now: datetime, *,
                   statut: Literal['en_cours', 'rendu'], controles: Mapping[str, RawAnswer],
                   liens: Sequence[str], note: str, event_id: str) -> Event:
    """Build project_updated for a project or a dossier; GateError if it is not open."""
    moment = _aware(now)
    if statut not in PROJECT_UPDATE_STATUSES:
        raise GateError(f'statut de projet inconnu : {statut!r}')
    grid_owner = _project_grid(curriculum, target_id)
    dossier = grid_owner[2]
    _locked(state)
    gate = _gate(state, target_id)
    if not gate.ok:
        raise GateError(gate.reasons)
    current = state.projects.get(target_id)
    if current is not None and current.statut == 'valide':
        raise GateError(f'{target_id} est validé : plus de modification')
    allowed = set() if dossier else {part.id for part in curriculum.projects[target_id].controles}
    checked: dict[str, RawAnswer] = {}
    for control_id, value in controles.items():
        if control_id not in allowed:
            raise GateError(f'contrôle inconnu : {control_id}')
        raw = _check_raw(value, f'contrôle {control_id}')
        if raw is None:
            raise GateError(f'contrôle {control_id} : réponse absente')
        checked[control_id] = raw
    _check_text(note, 'note')
    links = [_check_text(str(link).strip(), 'lien', limit=2000) for link in liens if str(link).strip()]
    if statut == 'rendu' and not links and not note.strip():
        raise GateError('rendu impossible : indique au moins un lien vers ton livrable ou une note')
    payload: dict[str, object] = {'statut': statut, 'liens': links, 'note': note,
                                  'controles': {key: _json_raw(value) for key, value in sorted(checked.items())}}
    if statut == 'rendu':
        payload['empreinte'] = rendu_empreinte(target_id, moment, checked, links, note)
    return ev.new_event('project_updated', payload=payload, now=moment, event_id=event_id,
                        module_id=module_of_id(target_id), ref_id=target_id)


__all__ = [
    'CLOSED_BY', 'DEFENSE_SOURCES', 'ExerciseState', 'Gate', 'GateError', 'MSG_LOCKED', 'MSG_NO_ATTEMPT',
    'MSG_NOT_A_TRY', 'MSG_READ_ONLY', 'OpenAttempt', 'OralGrade', 'PAPER_KINDS', 'PROJECT_UPDATE_STATUSES', 'Paper',
    'PaperItem', 'RUBRIC_SOURCES', 'RubricGrade', 'answer_checkpoint', 'answer_exercise', 'answers_empreinte',
    'assessment_kind', 'attempt_empreinte', 'can_open', 'draw_paper', 'draw_quiz_items', 'grade_oral',
    'grade_rubric', 'open_answers', 'option_order', 'paper_content_hash', 'paper_gaps', 'public_paper',
    'rendu_empreinte', 'reveal_hint', 'reveal_solution', 'save_answers', 'serve_exercise', 'solution_reason',
    'start_attempt', 'submit_attempt', 'update_project',
]
