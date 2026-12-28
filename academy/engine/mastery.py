from __future__ import annotations

# The mastery reducer of Quant Academy (SPEC §6, with the rules of §5, the events of §7.1 and the
# tutor reports of §10): reduce(events, curriculum, now) derives the WHOLE student state from the
# event log. Pure and deterministic: no I/O, no clock (`now` is injected), no randomness. Tolerant:
# unknown ids (content renamed or removed) and malformed events never raise; each problem becomes a
# French line of AcademyState.warnings.
#
# Principles enforced here (there is no event, button or import that sets a status):
# - three separate facts per chapter: `etudie` (sections read + checkpoints answered: it proves
#   nothing), `compris` (latest conforming quiz >= 80 %; reading alone never gives it), `valide`
#   (module validated AND every skill of the chapter `validee`);
# - skills are validated only by auto-graded parts of conforming summative attempts (examen,
#   reevaluation, cumulatif); exercises, quizzes and diagnostics never validate anything;
# - only rubric/defence gradings of source 'ia' or 'humain' count ('humain' > 'ia', latest within a
#   source); 'auto_evaluation' is kept for display (auto_evaluation_pct) and never counts;
# - a rubric can lower a result, never rescue it (min(pct_auto, pct_total));
# - a non-conforming attempt validates nothing; an attempt started while its gate was closed
#   (re-checked here from the events before it, store conditions excluded) is non-conforming.
#
# --- Ownership of the shared types (deviation from §5.7, read this before writing assessment.py) ---
# §5.7 puts Gate, PaperItem, Paper, OpenAttempt and ExerciseState in engine/assessment.py and lets
# mastery import assessment. assessment.py is written AFTER this module and AcademyState needs these
# types, so they are defined HERE with the exact §5.7 fields (plus extra fields with defaults, at the
# end), together with assessment_kind(). engine/assessment.py must import them from this module (and
# may re-export them); it must never redefine them. GateError is NOT defined here (assessment owns it).
# The feasibility helpers that the gates use (quiz constraints, slot eligibility, re-evaluation and
# cumulative banks, RAPPEL candidates) are public below, so that assessment.draw_paper and the gates
# can never disagree: a draw must not add hard constraints beyond them, or it could fail while the
# gate says open.
#
# --- How the reducer works ---
# 1. Events are de-duplicated by event_id (first occurrence wins), then processed in (ts, event_id)
#    order. An event that cannot be read (bad ts, missing key) is skipped with a warning.
# 2. Processing fills an accumulator of raw facts (sections read, checkpoint answers, one §5.6 cycle
#    machine per exercise item, attempts with their drafts and frozen submission, rubric and defence
#    gradings, project updates, lab runs, time, tutor notes). Two checks happen DURING processing:
#    - learning events (section_read, checkpoint_answered, exercise_answered, hint_revealed,
#      solution_revealed, chapter lab_run) whose module's lessons were closed at that moment are kept
#      for time accounting only (ignored for statuses);
#    - attempt_started: the gate of its assessment is evaluated from the events before it, at its ts
#      (store conditions excluded); a closed gate gives gate_ok = False (attempt `non_conforme`).
# 3. Everything else is derived at the end, at `now`, by a lazy "view" over the accumulator (the same
#    view type, built at the attempt's ts, gives the historical gates of step 2).
#
# --- Reading guide for consumers (assessment, dashboard, planner, brief, UI) ---
# * state.gates: Mapping[str, Gate]. Keys:
#     '<module id>'           lessons, exercises, checkpoints, labs of the module (learning actions)
#     '<chapter>.DIAG'        chapter diagnostic         '<chapter>.QUIZ'   chapter quiz
#     '<module>.EXAM'         module exam (examen modules)
#     '<module>.DOSSIER'      dossier (dossier modules): open = may be opened or is already opened
#     '<module>.REEVAL'       delayed re-evaluation (examen modules)
#     'CUM-Tkk'               cumulative exams k = 1 .. (last due) + 1 (only after enrolment)
#     'RAPPEL'                recall warm-up             'DIAG-*'  every initial diagnostic
#     '<project id>'          project_updated allowed (project open, or already started)
#   Store conditions are included: summative attempts (quiz, exam, re-evaluation, cumulative), the
#   dossiers and the practical exams (examen_pratique projects) need complete + durable + writable
#   (DECISIONS 4); every other key needs writable. While an attempt is open, every
#   key is closed (the lock of §5.4); the open attempt itself is state.open_attempt.
# * ModuleState.statut, in the order of §6.3: fiche, en_examen, suspendu, a_consolider, valide,
#   correction_en_attente, refuse, pret, en_cours, disponible, verrouille.
# * ModuleState.remediation: skill -> (done, required) for the skills under 75 % in the last failed
#   exam; required == 0 means "banque d'exercices épuisée pour <compétence>" (requirement waived);
#   those skills are also listed in ModuleState.exhausted_skills.
# * state.items holds ItemState only for items that appeared in at least one paper; use
#   item_state(state, item_id) for any id (default: seen 0, not corrige).
# * state.exercises holds an ExerciseState for every exercise item of every `redige` module, plus
#   any other exercise item that has events (unknown items included).
# * state.projects holds projects (key = project id) AND dossiers (key = '<module>.DOSSIER').
# * state.attempts holds SUBMITTED attempts only, ordered by submission; the open one (if any) is
#   state.open_attempt.
# * state.debts lists every re-evaluation, cumulative or special exam that is due now; `blocking`
#   says whether it closes new module exams and dossiers (overdue > 14 days, special exam > 30 days,
#   and its bank can fill a paper).
# * AttemptRecord.correction_released: show keys, solutions and the full correction only when True.
#   AttemptRecord.content_changed: show MSG_CONTENT_CHANGED ("évaluée sur un contenu antérieur");
#   pass reduce(..., content_hashes={assessment id: content.content_hash(...)}) to detect it exactly.
# * Public helpers (pure, on the state): assessment_kind, item_state, is_eligible, eligible_items,
#   slot_candidates, is_question_slot, quiz_paper_possible, quiz_possible, exam_bank_gaps,
#   reeval_possible, reeval_priority_skills, cumulative_id / cumulative_index / cumulative_due,
#   cumulative_scope, cumulative_groups, cumulative_possible, rappel_candidates, remediation_items,
#   best_outcome / outcome_rank, notions_a_reviser, week_mode, describe_debt.
#
# Interpretations of the spec (each also listed in the WP-C report):
# - Every non_conforme attempt counts as a failure (quiz cooldown, exam retakes, re-evaluation chain),
#   like the §5.5 exam rule; annule counts for nothing.
# - The module exam gate is also closed while the module is valide/a_consolider ("module déjà
#   validé") and while the latest exam attempt awaits its rubric; the re-evaluation and cumulative
#   gates are closed while their latest attempt awaits its rubric.
# - A code part of a submitted paper is re-derived from the lab_run events when its lab is known:
#   correct iff a run of that lab with passed == total > 0 lies in [started_at, deadline + 120 s]
#   (a frozen 'correct' without such a run is not trusted: the import does not re-grade code parts).
#   `auto` is derived from the part type ('ouverte' is the only non-auto type), never trusted alone.
# - Remediation counts fresh exercise items only (never tried before the failed attempt was
#   submitted) finished reussi_sans_aide in cycles started after it. n of §5.5 counts the fresh items
#   that are done or can still be done: a fresh item whose solution was revealed (it can only end
#   reussi_apres_corrige, counted nowhere) is left out, so required = min(3, done + viable) and the
#   retake can always reopen.
# - CUM-Tk is due at enrolment + 91·k days unless no non-optional examen module was validated in
#   (due of CUM-T(k-1), due of CUM-Tk]; passing CUM-Tj settles every CUM-Tk with k <= j.
# - Time (SPEC §0 "Time", review M10): every decision uses UTC instants and UTC time spans (the
#   enrolment day starts at 00:00 UTC for the cumulative schedule; debts age in elapsed 24-hour
#   days), so the student's zone (QA_TZ) never changes a status. Calendar days come from the events
#   (time_logged `jour`, week_mode_set `semaine`, written by the client in the local zone); dates
#   and times in French texts (gate reasons, debts) are shown in the local zone (engine/localtime.py).
# - A special exam is ignored while one of its projects is still a fiche (it could never be passed).
# - Projects and dossiers: the latest `rendu` governs; controls that are not all correct at a rendu
#   give `a_reprendre`; a defence that does not cover the required questions yet leaves `rendu`.

import math
from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass, field, replace
from datetime import date, datetime, timedelta, timezone
from typing import Literal

from academy.engine import grading, localtime, rules
from academy.engine.grading import LabRun, Status
from academy.engine.model import (
    Chapter,
    Curriculum,
    ExamSlot,
    Item,
    Module,
    Part,
    RawAnswer,
    chapter_of_id,
    is_id,
    module_of_id,
    normalize_raw,
)
from academy.store.events import Event, parse_ts

Decision = Literal['valide', 'refuse', 'en_attente', 'non_conforme', 'annule', 'reussi', 'echoue', 'informatif']
Outcome = Literal['non_tente', 'en_cours', 'echoue', 'reussi_apres_corrige', 'reussi_avec_aide', 'reussi_sans_aide']

# Exercise outcomes from worst to best (§5.6); best_outcome() uses this order.
OUTCOMES: tuple[str, ...] = ('non_tente', 'en_cours', 'echoue', 'reussi_apres_corrige', 'reussi_avec_aide',
                             'reussi_sans_aide')
SUCCESS_OUTCOMES: frozenset[str] = frozenset({'reussi_apres_corrige', 'reussi_avec_aide', 'reussi_sans_aide'})
_OUTCOME_RANK = {name: rank for rank, name in enumerate(OUTCOMES)}

ATTEMPT_KINDS: tuple[str, ...] = ('diagnostic_initial', 'diagnostic_chapitre', 'quiz', 'examen', 'reevaluation',
                                  'cumulatif', 'rappel')
SUMMATIVE_KINDS: frozenset[str] = frozenset({'quiz', 'examen', 'reevaluation', 'cumulatif'})   # store conditions
EVIDENCE_KINDS: frozenset[str] = frozenset({'examen', 'reevaluation', 'cumulatif'})           # skill evidence (§6.6)
INFORMATIVE_KINDS: frozenset[str] = frozenset({'diagnostic_initial', 'diagnostic_chapitre', 'rappel'})
FORMATIVE_EVIDENCE_KINDS: frozenset[str] = frozenset({'diagnostic_initial', 'diagnostic_chapitre', 'quiz', 'rappel'})
PASSING_DECISIONS: frozenset[str] = frozenset({'valide', 'reussi'})
FAILED_DECISIONS: frozenset[str] = frozenset({'refuse', 'echoue', 'non_conforme'})
COUNTING_SOURCES: tuple[str, ...] = ('ia', 'humain')
_SOURCE_RANK = {'ia': 1, 'humain': 2}

MODULE_STATUSES: tuple[str, ...] = ('fiche', 'en_examen', 'suspendu', 'a_consolider', 'valide',
                                    'correction_en_attente', 'refuse', 'pret', 'en_cours', 'disponible',
                                    'verrouille')
CHAPTER_STATUSES: tuple[str, ...] = ('non_commence', 'en_cours', 'etudie', 'compris', 'valide')
SKILL_STATUSES: tuple[str, ...] = ('non_evaluee', 'en_acquisition', 'validee', 'regression')
PROJECT_STATUSES: tuple[str, ...] = ('verrouille', 'ouvert', 'en_cours', 'rendu', 'valide', 'a_reprendre')

# Gate reasons shared with the UI (§6.3 wording for the store conditions).
MSG_INCOMPLETE = 'progression incomplète : stockage distant injoignable'
MSG_NOT_DURABLE = ('stockage non durable : configure Supabase, ou QA_LOCAL_DURABLE=1 sur ton ordinateur, '
                   'avant toute évaluation')
MSG_READ_ONLY = "lecture seule : code d'accès non configuré"
MSG_ATTEMPT_OPEN = "une épreuve est en cours : termine-la d'abord"
MSG_LOCKED = "une épreuve est en cours : le reste de l'académie est fermé jusqu'à la remise de la copie"
MSG_CONTENT_CHANGED = 'évaluée sur un contenu antérieur'

_GRACE = timedelta(seconds=rules.DEADLINE_GRACE_S)
_EPS = rules.PCT_TOLERANCE


# =================================================================================================
# Types shared with engine/assessment.py (§5.7) — defined here, see the header
# =================================================================================================

@dataclass(frozen=True)
class Gate:
    ok: bool
    reasons: tuple[str, ...] = ()          # French sentences, empty when ok


@dataclass(frozen=True)
class PaperItem:
    slot_id: str                           # exam slot, quiz/diagnostic chapter id or '' (free text for the draw)
    item_id: str
    points: float                          # points of the item on this paper (cumulative papers scale them)


@dataclass(frozen=True)
class Paper:
    assessment_id: str
    kind: str
    module_id: str | None
    attempt_no: int
    items: tuple[PaperItem, ...]
    duree_min: int
    content_hash: str
    scope: tuple[str, ...] = ()            # cumulative: module ids of the scope


@dataclass(frozen=True)
class OpenAttempt:
    attempt_id: str
    assessment_id: str
    kind: str
    module_id: str | None
    started_at: datetime
    deadline: datetime
    expired: bool                          # now > deadline + DEADLINE_GRACE_S: nothing typed counts any more
    last_saved: datetime | None            # ts of the latest counted answer_saved
    paper: Paper
    drafts: Mapping[tuple[str, str], RawAnswer | None]   # (item_id, part_id) -> latest draft saved in time
    # extras
    direct: bool = False                   # attempt_started.payload.direct (exam taken without the chapters)
    gate_ok: bool = True                   # gate re-checked by the reducer at start; False -> will be non_conforme
    gate_reasons: tuple[str, ...] = ()
    rules_version: int = rules.RULES_VERSION
    remaining_s: float = 0.0               # (deadline - now) in seconds; negative after the deadline
    other_open: tuple[str, ...] = ()       # ids of other attempts also open (two devices): closed afterwards


@dataclass(frozen=True)
class ExerciseState:
    item_id: str
    question_id: str
    cycle: int                             # number of the current (or latest) cycle, 0 = never tried
    tries: int                             # tries of the current (or latest) cycle
    hints_revealed: int                    # hints revealed in the current cycle (latest cycle when none is open)
    solution_revealed: bool                # the solution of this item has been shown at least once
    cycle_open: bool
    outcome: Outcome                       # best closed-cycle success, else en_cours / echoue / non_tente
    can_answer: bool                       # lessons open, no attempt open, writable, no 72 h wait after echoue
    can_reveal_hint: bool
    can_reveal_solution: bool
    can_abandon: bool
    retry_at: datetime | None              # after echoue: a new cycle may start at this time (None when free)
    # extras
    module_id: str | None = None
    chapter_id: str | None = None
    known: bool = True                     # False: the item is no longer in the content (kept, never counted)
    wrong_tries: int = 0                   # wrong tries of the current (or latest) cycle
    hints_total: int = 0                   # len(item.indices)
    cycle_started_at: datetime | None = None
    first_try_at: datetime | None = None
    last_try_at: datetime | None = None
    cycles: tuple[tuple[int, datetime, str], ...] = ()   # closed cycles: (number, started_at, outcome)


# =================================================================================================
# Reducer output (§6.8) — field order of the spec, extra fields (with defaults) at the end
# =================================================================================================

@dataclass(frozen=True)
class PartRecord:
    item_id: str
    part_id: str
    slot_id: str | None
    type: str
    points: float                          # points of the part on this paper
    niveau: int
    competences: tuple[str, ...]
    auto: bool                             # False only for 'ouverte' (derived from the type)
    status: Status                         # frozen status, except code parts re-derived from lab_run (§8)
    awarded: float                         # auto parts only; an ouverte part's points come from rubric_points
    error_tag: str | None                  # frozen tag, replaced by the latest error_tagged of the student
    raw: RawAnswer | None
    key: str                               # frozen key; show it only when the attempt's correction_released
    # extras
    frozen_status: str = ''                # status as frozen in attempt_submitted
    item_known: bool = True                # False: item absent from the current content (score kept, skills skipped)
    rubric_points: float | None = None     # ouverte part: points retained from the counting rubric
    rubric_source: str | None = None       # 'ia' | 'humain' for that rubric


@dataclass(frozen=True)
class AttemptRecord:
    attempt_id: str
    assessment_id: str
    kind: str
    module_id: str | None
    attempt_no: int
    started_at: datetime
    deadline: datetime
    submitted_at: datetime | None
    closed_by: Literal['rendu', 'abandon', 'delai', 'annule'] | None
    sans_aide: bool
    gate_ok: bool                          # the gate was open when the attempt started (re-checked here)
    conforme: bool                         # sans_aide and closed_by in (rendu, delai) and gate_ok
    rules_version: int
    content_hash: str
    parts: tuple[PartRecord, ...]
    pct_auto: float | None                 # 100 x awarded / possible over auto parts
    pct_total: float | None                # (auto awarded + retained rubric points) / all points; None while awaiting
    pct_prerequis: float | None            # exams: % of correct parts tagged with prerequis_critiques; None when none
    floor: Mapping[str, tuple[int, int]]   # exams: own critical skill -> (correct, total) auto parts
    floor_ok: bool
    awaiting_rubric: bool                  # an ouverte part has no counting (ia/humain) rubric yet
    rubric_source: Literal['ia', 'humain'] | None   # weakest source among the retained rubrics
    decision: Decision                     # examen: valide/refuse/en_attente; quiz, reevaluation, cumulatif:
                                           # reussi/echoue/en_attente; diagnostics and rappel: informatif;
                                           # any kind: non_conforme, annule
    correction_released: bool              # True only after a passing decision (§5.3): keys may be shown
    by_skill: Mapping[str, tuple[int, int]]          # correct, total auto parts
    by_level: Mapping[int, tuple[int, int]]
    by_module: Mapping[str, tuple[int, int]]         # cumulative sub-scores (module of each item)
    error_tags: tuple[str, ...]
    # extras
    decided_at: datetime | None = None     # when the decision became final (rubric time if it needed one)
    content_changed: bool = False          # "évaluée sur un contenu antérieur" (MSG_CONTENT_CHANGED)
    direct: bool = False
    scope: tuple[str, ...] = ()
    paper: tuple[PaperItem, ...] = ()
    duration_s: float = 0.0
    late_answers: int = 0                  # answers received after deadline + grace (stored, not graded)
    auto_evaluation_pct: float | None = None   # pct_total with the student's own grading: "ne compte pas"
    gate_reasons: tuple[str, ...] = ()     # why the gate was closed at start (gate_ok False)


@dataclass(frozen=True)
class ItemState:
    item_id: str
    seen: int                              # number of papers that contained the item
    corrige: bool                          # its key was released in a correction: never again in a summative paper
    last_paper: datetime | None


@dataclass(frozen=True)
class ChapterState:
    chapter_id: str
    etudie: bool                           # every section read and every checkpoint answered (graded) once
    compris: bool                          # latest conforming quiz >= QUIZ_PASS_PCT
    valide: bool                           # module valide/a_consolider (dossier: valide) and every chapter skill validee
    a_retravailler: bool
    statut: Literal['non_commence', 'en_cours', 'etudie', 'compris', 'valide']
    sections_read: int
    sections_total: int
    checkpoints_ok: int                    # checkpoints with at least one graded answer (correct or incorrect)
    checkpoints_total: int
    quiz_last_pct: float | None            # latest conforming quiz
    quiz_attempts: int                     # submitted, annule excluded
    quiz_failures: int                     # consecutive failures since the last pass
    quiz_retry_at: datetime | None         # cooldown end (None when no cooldown is running)
    diagnostic_pct: float | None
    # extras
    module_id: str = ''
    checkpoints_correct: int = 0
    compris_since: datetime | None = None  # first pass of the current run of passes
    skills_to_rework: tuple[str, ...] = ()  # chapter skills en_acquisition/regression after a summative attempt


@dataclass(frozen=True)
class SkillState:
    skill_id: str
    statut: Literal['non_evaluee', 'en_acquisition', 'validee', 'regression']
    pct: float | None                      # latest summative attempt holding >= SKILL_MIN_PARTS parts of the skill
    parts: tuple[int, int] | None          # (correct, total) of that attempt
    niveau_demontre: int                   # highest niveau of a correct part in conforming summative attempts
    last_evidence: datetime | None
    # extras
    module_id: str = ''
    critique: bool = False
    evidence: str = 'aucune'               # 'aucune' | 'formative' | 'sommative' | 'dossier'


@dataclass(frozen=True)
class ModuleState:
    module_id: str
    evaluation: str
    statut: str                            # MODULE_STATUSES
    lessons_open: bool                     # content and prerequisites only (the gate adds lock and store)
    chapters_compris: int
    chapters_total: int
    exercises_unaided: int                 # exercise questions with an item reussi_sans_aide
    exercises_total: int
    exam_attempts: int                     # submitted exam attempts, annule excluded
    failures_since_valid: int              # refuse/non_conforme exam attempts after the latest validation
    direct_exam_available: bool            # no exam attempt yet (annule excepted): one exam without 'pret'
    last_exam: AttemptRecord | None
    validated_on: datetime | None          # latest validation (check statut: it may be suspendu)
    validated_rules_version: int | None
    confirmations: int                     # passed re-evaluations since the validation (max 2)
    reeval_failures: int                   # consecutive failed re-evaluations
    reeval_due: datetime | None            # next re-evaluation (may be in the past: then it is a debt)
    cooldown_until: datetime | None        # exam retake allowed from (None when no cooldown is running)
    remediation: Mapping[str, tuple[int, int]]   # skill -> (done, required)
    time_s: int
    # extras
    pret: bool = False
    remediation_complete: bool = True
    exhausted_skills: tuple[str, ...] = ()  # remediation waived: "banque d'exercices épuisée pour <compétence>"
    lessons_open_since: datetime | None = None
    ever_validated: bool = False
    validating_attempt: str | None = None
    last_reeval: AttemptRecord | None = None


@dataclass(frozen=True)
class Debt:
    kind: Literal['reevaluation', 'cumulatif', 'examen_special']
    target_id: str                         # '<module>.REEVAL', 'CUM-Tkk' or the calendar entry id
    module_id: str | None
    due: datetime
    overdue_days: int
    blocking: bool
    # extras
    bank_ok: bool = True                   # False: content missing, the debt cannot be paid (never blocking)


@dataclass(frozen=True)
class ErrorStat:
    tag: str
    count: int                             # all occurrences
    last_seen: datetime
    skills: tuple[str, ...]
    examples: tuple[Mapping[str, str], ...]   # latest first: item_id, part, reponse, date, source
    # extras
    count_recent: int = 0                  # occurrences in the last RECURRING_ERROR_WINDOW_DAYS before now
    occurrences: tuple[datetime, ...] = ()


@dataclass(frozen=True)
class ProjectState:
    project_id: str                        # project id, or '<module>.DOSSIER' for a dossier
    statut: Literal['verrouille', 'ouvert', 'en_cours', 'rendu', 'valide', 'a_reprendre']
    opened_on: datetime | None
    controles_ok: int
    controles_total: int
    empreinte: str | None                  # of the latest rendu
    rubric_pct: float | None               # counting rubric of the latest rendu
    rubric_source: str | None
    mandatory_ok: bool | None              # documentation (and reproductible for projects) satisfied
    defense_pct: float | None
    defense_source: str | None
    liens: tuple[str, ...]
    # extras
    kind: str = 'projet'                   # project type, or 'dossier'
    module_id: str | None = None           # dossiers
    rendu_on: datetime | None = None
    validated_on: datetime | None = None
    auto_evaluation_pct: float | None = None
    defense_questions: int = 0             # questions graded in the retained defence
    defense_required: int = 0
    controles: Mapping[str, str] = field(default_factory=dict)   # control id -> status
    reasons: tuple[str, ...] = ()          # why a_reprendre / what is missing for valide
    note: str = ''


@dataclass(frozen=True)
class DiagnosticState:
    diagnostic_id: str
    done: bool                             # every item answered or marked "je ne sais pas"
    answered: int
    total: int
    pct: float | None
    by_module: Mapping[str, float]
    by_skill: Mapping[str, tuple[int, int]]
    # extras
    attempt_id: str | None = None
    submitted_at: datetime | None = None


@dataclass(frozen=True)
class AcademyState:
    complete: bool
    durable: bool
    writable: bool
    enrolled_on: date | None
    modules: Mapping[str, ModuleState]
    chapters: Mapping[str, ChapterState]
    skills: Mapping[str, SkillState]
    exercises: Mapping[str, ExerciseState]
    items: Mapping[str, ItemState]
    attempts: tuple[AttemptRecord, ...]
    open_attempt: OpenAttempt | None
    gates: Mapping[str, Gate]
    debts: tuple[Debt, ...]
    errors: Mapping[str, ErrorStat]
    projects: Mapping[str, ProjectState]
    diagnostics: Mapping[str, DiagnosticState]
    time_log: tuple[tuple[date, str, str | None, int, str], ...]   # day, activity, module, seconds, source
    tutor_notes: tuple[Mapping[str, object], ...]
    warnings: tuple[str, ...]
    # extras
    now: datetime | None = None
    mode_hebdo: int | None = None          # weekly mode of the enrolment (12 | 10)
    week_modes: Mapping[str, int] = field(default_factory=dict)   # 'YYYY-Www' -> mode (latest wins)
    disputes: tuple[Mapping[str, object], ...] = ()
    rules_version: int = rules.RULES_VERSION


# =================================================================================================
# Small public helpers
# =================================================================================================

_ASSESSMENT_PATTERNS: tuple[tuple[str, str], ...] = (
    ('diagnostic_initial', 'initial_diagnostic'), ('diagnostic_chapitre', 'chapter_diagnostic'),
    ('quiz', 'quiz'), ('examen', 'exam'), ('reevaluation', 'reevaluation'), ('dossier', 'dossier'),
    ('cumulatif', 'cumulative'), ('rappel', 'rappel'), ('projet', 'project'))


def assessment_kind(assessment_id: str) -> str:
    """Map an assessment id to its kind (table of §5.1): diagnostic_initial, diagnostic_chapitre, quiz,
    examen, reevaluation, dossier, cumulatif, rappel or projet; ValueError for anything else."""
    for kind, pattern in _ASSESSMENT_PATTERNS:
        if is_id(pattern, assessment_id):
            return kind
    raise ValueError(f"identifiant d'évaluation inconnu : {assessment_id!r}")


def outcome_rank(outcome: str) -> int:
    """Position of an exercise outcome in OUTCOMES (higher is better); -1 when unknown."""
    return _OUTCOME_RANK.get(outcome, -1)


def best_outcome(outcomes: Iterable[str]) -> str:
    """Best of several exercise outcomes (the displayed outcome of a question, §5.6); 'non_tente' if none."""
    best = 'non_tente'
    for outcome in outcomes:
        if outcome_rank(outcome) > outcome_rank(best):
            best = outcome
    return best


def item_state(state: AcademyState, item_id: str) -> ItemState:
    """ItemState of any item id: never served items get (seen 0, not corrige)."""
    found = state.items.get(item_id)
    return found if found is not None else ItemState(item_id, 0, False, None)


def is_eligible(state: AcademyState, item_id: str) -> bool:
    """§5.2: a summative paper (exam, re-evaluation, cumulative, quiz) never contains a corrige item."""
    return not item_state(state, item_id).corrige


def eligible_items(items: Iterable[Item], state: AcademyState) -> tuple[Item, ...]:
    """The items that a summative paper may still contain (not corrige), in the given order."""
    return tuple(item for item in items if is_eligible(state, item.id))


def quiz_paper_possible(eligible: Sequence[Item], n_questions: int = rules.QUIZ_QUESTIONS) -> bool:
    """True when n_questions items can be chosen among `eligible` with at most QUIZ_MAX_QCM items of type
    qcm/qcm_multi and at least QUIZ_MIN_LEVEL2 items of level >= 2 (§5.2). The draw may prefer other
    orders (one item per chapter skill, lowest seen) but must not add hard constraints."""
    qcm = [item for item in eligible if item.type in grading.CHOICE_TYPES]
    other = [item for item in eligible if item.type not in grading.CHOICE_TYPES]
    qcm_l2 = sum(1 for item in qcm if item.niveau >= 2)
    other_l2 = sum(1 for item in other if item.niveau >= 2)
    for n_qcm in range(0, min(rules.QUIZ_MAX_QCM, len(qcm)) + 1):
        n_other = n_questions - n_qcm
        if n_other < 0 or n_other > len(other):
            continue
        if min(n_other, other_l2) + min(n_qcm, qcm_l2) >= rules.QUIZ_MIN_LEVEL2:
            return True
    return False


def slot_candidates(slot: ExamSlot, state: AcademyState) -> tuple[Item, ...]:
    """Eligible items of an exam slot, lowest `seen` first, then authored order (the draw then applies
    the variant rule and the seeded tie-break of §5.2)."""
    eligible = [item for item in slot.items if is_eligible(state, item.id)]
    order = {item.id: position for position, item in enumerate(slot.items)}
    return tuple(sorted(eligible, key=lambda item: (item_state(state, item.id).seen, order[item.id])))


def is_question_slot(slot_id: str) -> bool:
    """True for an exam question slot (X.Q01..Q10), False for a problem slot (X.P1..P3)."""
    return is_id('exam_question_slot', slot_id)


def rappel_candidates(curriculum: Curriculum, state: AcademyState, now: datetime) -> tuple[Item, ...]:
    """Items a RAPPEL paper may contain (§5.2): quiz items already corrige, of chapters compris for at
    least RAPPEL_MIN_AGE_DAYS days, lowest seen first (then id). The paper takes the first
    RAPPEL_QUESTIONS of them (fewer when fewer exist); the gate is open when there is at least one."""
    moment = _aware(now)
    found: list[Item] = []
    for chapter_id, chapter_state in state.chapters.items():
        since = chapter_state.compris_since
        if not chapter_state.compris or since is None:
            continue
        if moment - since < timedelta(days=rules.RAPPEL_MIN_AGE_DAYS):
            continue
        try:
            chapter = curriculum.chapter(chapter_id)
        except KeyError:
            continue
        if chapter.quiz is None:
            continue
        found.extend(item for item in chapter.quiz.pool if item_state(state, item.id).corrige)
    return tuple(sorted(found, key=lambda item: (item_state(state, item.id).seen, item.id)))


def cumulative_index(assessment_id: str) -> int:
    """k of 'CUM-Tkk'; ValueError otherwise."""
    if not is_id('cumulative', assessment_id):
        raise ValueError(f'examen cumulatif inconnu : {assessment_id!r}')
    return int(assessment_id[5:])


def cumulative_id(k: int) -> str:
    """'CUM-Tkk' for k >= 1."""
    return f'CUM-T{k:02d}'


def cumulative_due(enrolled_on: date, k: int) -> datetime:
    """Due time of CUM-Tk: enrolment (00:00 UTC) + 91·k days (§6.5). A UTC instant on purpose, never
    the local midnight (SPEC §0 "Time", review M10): it decides gates, windows and debts, which must
    not move with the QA_TZ setting (in Paris it is 01:00 or 02:00 of the same calendar day)."""
    start = datetime(enrolled_on.year, enrolled_on.month, enrolled_on.day, tzinfo=timezone.utc)
    return start + timedelta(days=rules.CUMULATIVE_PERIOD_DAYS * k)


def cumulative_scope(curriculum: Curriculum, state: AcademyState) -> tuple[str, ...]:
    """§6.5 scope of a cumulative drawn now: non-optional examen modules currently validated
    (statut valide or a_consolider), in catalogue order."""
    return tuple(module_id for module_id, module in curriculum.modules.items()
                 if module.evaluation == 'examen' and not module.optionnel
                 and _module_validated(state.modules.get(module_id)))


def cumulative_groups(curriculum: Curriculum, state: AcademyState,
                      assessment_id: str) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """(recent, older) split of the scope for CUM-Tk (§5.2): recent = validated after the due time of
    CUM-T(k-1) (enrolment for k = 1), older = validated before. Requires an enrolment."""
    scope = cumulative_scope(curriculum, state)
    k = cumulative_index(assessment_id)
    if state.enrolled_on is None or k <= 1:
        return scope, ()
    boundary = cumulative_due(state.enrolled_on, k - 1)
    recent = tuple(m for m in scope if (state.modules[m].validated_on or boundary) > boundary)
    older = tuple(m for m in scope if m not in recent)
    return recent, older


def reeval_priority_skills(curriculum: Curriculum, state: AcademyState, module_id: str) -> frozenset[str]:
    """Skills drawn first by a re-evaluation (§5.2): own critical skills of the module and its skills
    whose latest evidence is under REEVAL_PRIORITY_PCT."""
    module = curriculum.modules.get(module_id)
    if module is None:
        return frozenset()
    found = set(curriculum.own_critical_skills(module_id))
    for skill in module.competences:
        skill_state = state.skills.get(skill.id)
        if skill_state is not None and skill_state.pct is not None and skill_state.pct < rules.REEVAL_PRIORITY_PCT:
            found.add(skill.id)
    return frozenset(found)


def remediation_items(curriculum: Curriculum, state: AcademyState, module_id: str) -> dict[str, tuple[str, ...]]:
    """For each skill of ModuleState.remediation still incomplete, the fresh exercise item ids that can
    still count (never tried before the failed attempt, no reussi_sans_aide yet, solution never
    revealed), catalogue order."""
    module_state = state.modules.get(module_id)
    last = module_state.last_exam if module_state is not None else None
    if module_state is None or last is None or last.submitted_at is None:
        return {}
    reference = last.submitted_at
    result: dict[str, tuple[str, ...]] = {}
    for skill_id, (done, required) in module_state.remediation.items():
        if done >= required:
            continue
        ids: list[str] = []
        for item in _exercise_items_of_skill(curriculum, skill_id):
            exercise = state.exercises.get(item.id)
            if exercise is not None and exercise.first_try_at is not None and exercise.first_try_at < reference:
                continue
            if exercise is not None and any(o == 'reussi_sans_aide' for _n, _s, o in exercise.cycles):
                continue
            if exercise is not None and exercise.solution_revealed:
                continue                    # can no longer end reussi_sans_aide (§5.6)
            ids.append(item.id)
        result[skill_id] = tuple(ids)
    return result


def notions_a_reviser(state: AcademyState) -> dict[str, tuple[str, ...]]:
    """"Notions à réviser" (PROJET §4, §6.6): 'competences' en_acquisition/regression after a summative
    attempt, 'chapitres' flagged a_retravailler, 'erreurs' recurring tags (>= RECURRING_ERROR_MIN in the
    last RECURRING_ERROR_WINDOW_DAYS before state.now), 'professeur' skills listed by tutor reports."""
    skills = tuple(sorted(s.skill_id for s in state.skills.values()
                          if s.evidence == 'sommative' and s.statut in ('en_acquisition', 'regression')))
    chapters = tuple(sorted(c.chapter_id for c in state.chapters.values() if c.a_retravailler))
    errors = tuple(sorted(e.tag for e in state.errors.values() if e.count_recent >= rules.RECURRING_ERROR_MIN))
    tutor: list[str] = []
    for note in state.tutor_notes:
        for skill_id in note.get('a_retravailler', ()) or ():   # type: ignore[union-attr]
            if isinstance(skill_id, str) and skill_id not in tutor:
                tutor.append(skill_id)
    return {'competences': skills, 'chapitres': chapters, 'erreurs': errors, 'professeur': tuple(tutor)}


def week_mode(state: AcademyState, day: date) -> int:
    """Weekly mode (12 or 10 hours) of the ISO week holding `day` (a LOCAL day: localtime.local_day):
    the latest week_mode_set of that week, else the enrolment's mode_hebdo, else 12."""
    mode = state.week_modes.get(localtime.iso_week(day))
    if mode is not None:
        return mode
    return state.mode_hebdo if state.mode_hebdo is not None else rules.V1_WEEK_MODES[0]


def describe_debt(debt: Debt) -> str:
    """French one-line description of a debt (used in gate reasons and by the planner)."""
    since = f'depuis le {_fmt_day(debt.due)} ({debt.overdue_days} jour{"s" if debt.overdue_days > 1 else ""})'
    if debt.kind == 'reevaluation':
        text = f'réévaluation de {debt.module_id} due {since}'
    elif debt.kind == 'cumulatif':
        text = f'examen cumulatif {debt.target_id} dû {since}'
    else:
        text = f'examen spécial {debt.target_id} dû {since}'
    if not debt.bank_ok:
        text += ' — banque épuisée, contenu à compléter'
    return text


# ---- bank feasibility (§5.2), shared by the gates and engine/assessment.draw_paper ---------------

def _quiz_bank_ok(chapter: Chapter, eligible: Callable[[str], bool]) -> bool:
    if chapter.quiz is None:
        return False
    pool = [item for item in chapter.quiz.pool if eligible(item.id) and not item.in_app]      # as the quiz draws
    return quiz_paper_possible(pool, chapter.quiz.n_questions or rules.QUIZ_QUESTIONS)


def _exam_bank_gaps(module: Module, eligible: Callable[[str], bool]) -> list[str]:
    if module.examen is None or not module.examen.slots:
        return [f'examen de {module.id}']
    return [slot.id for slot in module.examen.slots if not any(eligible(item.id) for item in slot.items)]


def _reeval_bank_ok(module: Module, eligible: Callable[[str], bool]) -> bool:
    if module.examen is None:
        return False
    usable = sum(1 for slot in module.examen.slots
                 if is_question_slot(slot.id) and any(eligible(item.id) for item in slot.items))
    return usable >= rules.REEVAL_QUESTIONS


def _cumulative_bank_ok(scope: Sequence[Module], eligible: Callable[[str], bool]) -> bool:
    # A question slot may serve several of its eligible items (the round-robin moves on to the next
    # slot when one is exhausted), so eligible items are counted, not slots.
    questions = problems = 0
    for module in scope:
        if module.examen is None:
            continue
        for slot in module.examen.slots:
            count = sum(1 for item in slot.items if eligible(item.id))
            if is_question_slot(slot.id):
                questions += count
            else:
                problems += count
    return questions >= rules.CUMULATIVE_QUESTIONS and problems >= rules.CUMULATIVE_PROBLEMS


def quiz_possible(curriculum: Curriculum, state: AcademyState, chapter_id: str) -> bool:
    """The chapter's quiz pool can still fill a paper (the 'banque épuisée' test of the quiz gate)."""
    try:
        chapter = curriculum.chapter(chapter_id)
    except KeyError:
        return False
    return _quiz_bank_ok(chapter, lambda item_id: is_eligible(state, item_id))


def exam_bank_gaps(curriculum: Curriculum, state: AcademyState, module_id: str) -> tuple[str, ...]:
    """Exam slots of the module with no eligible item left (empty tuple = the exam paper can be drawn)."""
    module = curriculum.modules.get(module_id)
    if module is None:
        return (f'examen de {module_id}',)
    return tuple(_exam_bank_gaps(module, lambda item_id: is_eligible(state, item_id)))


def reeval_possible(curriculum: Curriculum, state: AcademyState, module_id: str) -> bool:
    """At least REEVAL_QUESTIONS question slots of the module still hold an eligible item."""
    module = curriculum.modules.get(module_id)
    return module is not None and _reeval_bank_ok(module, lambda item_id: is_eligible(state, item_id))


def cumulative_possible(curriculum: Curriculum, state: AcademyState) -> bool:
    """The scope (cumulative_scope) still holds CUMULATIVE_QUESTIONS eligible question items and
    CUMULATIVE_PROBLEMS eligible problem items."""
    scope = [curriculum.modules[m] for m in cumulative_scope(curriculum, state)]
    return _cumulative_bank_ok(scope, lambda item_id: is_eligible(state, item_id))


# =================================================================================================
# Internal helpers
# =================================================================================================

def _aware(moment: datetime) -> datetime:
    if moment.tzinfo is None or moment.utcoffset() is None:
        return moment.replace(tzinfo=timezone.utc)
    return moment.astimezone(timezone.utc)


def _fmt_dt(moment: datetime) -> str:
    """Shown to the student in the local zone (engine/localtime.py); the instant itself stays UTC."""
    return localtime.format_datetime(moment)


def _fmt_day(moment: datetime) -> str:
    return localtime.format_day(moment)


def _share(correct: float, total: float) -> float | None:
    return 100.0 * correct / total if total > 0 else None


def _reached(value: float | None, threshold: float) -> bool:
    return value is not None and value >= threshold - _EPS


def _module_validated(module_state: ModuleState | None) -> bool:
    return module_state is not None and module_state.statut in ('valide', 'a_consolider')


def _question_of(item_id: str) -> str:
    base, _, suffix = item_id.partition('/')
    if suffix and suffix.isdigit():
        return base
    if suffix and len(suffix) == 2 and suffix[1].isdigit():
        return f'{base}/{suffix[0]}'
    return item_id


def _item_skills(item: Item) -> tuple[str, ...]:
    seen: list[str] = []
    for skill_id in item.competences + tuple(s for part in item.parts for s in part.competences):
        if skill_id not in seen:
            seen.append(skill_id)
    return tuple(seen)


def _exercise_items_of_skill(curriculum: Curriculum, skill_id: str) -> list[Item]:
    found: list[Item] = []
    for module in curriculum.modules.values():
        for chapter in module.chapitres:
            found.extend(item for item in chapter.exercices if skill_id in _item_skills(item) and not item.in_app)
    return found


def _part_of(item: Item | None, part_id: str) -> Part | None:
    if item is None:
        return None
    for part in item.parts:
        if part.id == part_id:
            return part
    return None


def _raw_text(raw: object) -> str:
    if raw is None:
        return 'je ne sais pas'
    if isinstance(raw, (list, tuple)):
        return 'options ' + ', '.join(str(index + 1) for index in raw) if raw else '(vide)'
    return str(raw)


def _known_item(curriculum: Curriculum, item_id: str) -> Item | None:
    try:
        return curriculum.item(item_id)
    except KeyError:
        return None


def _answer_text(item: Item | None, part_id: str, raw: object) -> str:
    """The student's answer as an error example shows it: for a choice part, the TEXT of the chosen
    option(s), never an index (the order the student saw is shuffled, §5.2, and the brief lists the
    options in another order; review ASM-4/ASM-5); otherwise _raw_text."""
    part = next((p for p in item.parts if p.id == part_id), None) if item is not None else None
    if part is not None and part.choix and isinstance(raw, (list, tuple)) and raw:
        chosen = [part.choix[index].texte for index in raw
                  if isinstance(index, int) and not isinstance(index, bool) and 0 <= index < len(part.choix)]
        if len(chosen) == len(raw):
            if part.type == 'ordre':
                return 'ordre donné : ' + ' ; '.join(chosen)
            return ('option choisie : ' if len(chosen) == 1 else 'options choisies : ') + ' ; '.join(chosen)
    return _raw_text(raw)


def _as_float(value: object, default: float = 0.0) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        return default
    return float(value)


def _as_int(value: object, default: int = 0) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        return default
    return value


# =================================================================================================
# Accumulator (raw facts gathered while the events are processed in order)
# =================================================================================================

@dataclass
class _Grading:
    ts: datetime
    event_id: str
    source: str
    empreinte: str
    grades: tuple[tuple[str, str, int, bool], ...]    # rubric: (item_id, part, critere, ok); defence: ('', '', question, ok)
    commentaire: str
    correcteur: str


@dataclass
class _Cycle:
    number: int
    started_at: datetime
    after_solution: bool                   # the item's solution had been revealed before this cycle started
    hints: int = 0
    tries: int = 0
    wrong: int = 0
    last_answers: Mapping[str, object] | None = None
    outcome: str | None = None             # None while open
    closed_at: datetime | None = None
    solution_revealed: bool = False


class _Machine:
    """The §5.6 cycle machine of one exercise item."""

    def __init__(self, item_id: str, item: Item | None) -> None:
        self.item_id = item_id
        self.item = item
        self.question_id = item.question_id if item is not None else _question_of(item_id)
        choice = item is not None and item.type in grading.CHOICE_TYPES
        self.max_tries = rules.EXERCISE_MAX_TRIES_UNAIDED_QCM if choice else rules.EXERCISE_MAX_TRIES_UNAIDED
        self.hint_total = len(item.indices) if item is not None else 0
        self.cycles: list[_Cycle] = []
        self.pending_hints = 0             # hints revealed while no cycle was open: they count for the next one
        self.solution_at: datetime | None = None
        self.retry_at: datetime | None = None
        self.try_times: list[datetime] = []

    @property
    def open_cycle(self) -> _Cycle | None:
        if self.cycles and self.cycles[-1].outcome is None:
            return self.cycles[-1]
        return None

    def _same(self, a: Mapping[str, object], b: Mapping[str, object]) -> bool:
        if self.item is not None:
            try:
                return grading.same_answers(self.item, a, b)   # type: ignore[arg-type]
            except Exception:
                pass
        return dict(a) == dict(b)

    def answer(self, ts: datetime, answers: Mapping[str, object] | None, correct: bool, *, code: bool = False) -> str | None:
        """Apply a try. Returns None when counted, else why it is not a try ('delai' or 'identique')."""
        cycle = self.open_cycle
        if cycle is None:
            if self.retry_at is not None and ts < self.retry_at:
                return 'delai'
            cycle = _Cycle(number=len(self.cycles) + 1, started_at=ts, after_solution=self.solution_at is not None,
                           hints=self.pending_hints)
            self.pending_hints = 0
            self.cycles.append(cycle)
        elif not code and answers is not None and cycle.last_answers is not None and self._same(cycle.last_answers, answers):
            return 'identique'
        cycle.tries += 1
        self.try_times.append(ts)
        if correct:
            if cycle.after_solution:
                cycle.outcome = 'reussi_apres_corrige'
            elif cycle.hints == 0 and cycle.tries <= self.max_tries:
                cycle.outcome = 'reussi_sans_aide'
            else:
                cycle.outcome = 'reussi_avec_aide'
            cycle.closed_at = ts
            self.retry_at = None
        else:
            cycle.wrong += 1
            if answers is not None:
                cycle.last_answers = dict(answers)
        return None

    def hint(self, index: int) -> str | None:
        """Apply hint_revealed; None when counted, 'doublon' (silently ignored) or 'ordre'."""
        cycle = self.open_cycle
        current = cycle.hints if cycle is not None else self.pending_hints
        if index < current:
            return 'doublon'
        if index > current:
            return 'ordre'
        if cycle is not None:
            cycle.hints += 1
        else:
            self.pending_hints += 1
        return None

    def solution(self, ts: datetime) -> str | None:
        """Apply solution_revealed; None when counted, 'doublon' or 'sans_tentative' (counted, warned)."""
        cycle = self.open_cycle
        result: str | None = None
        if cycle is not None:
            if cycle.solution_revealed:
                return 'doublon'
            cycle.solution_revealed = True
            cycle.outcome = 'echoue'
            cycle.closed_at = ts
            self.retry_at = ts + timedelta(hours=rules.EXERCISE_RETRY_AFTER_FAIL_H)
        elif self.cycles:
            last = self.cycles[-1]
            if last.solution_revealed:
                return 'doublon'
            last.solution_revealed = True
        else:
            if self.solution_at is not None:
                return 'doublon'
            result = 'sans_tentative'
        if self.solution_at is None:
            self.solution_at = ts
        return result

    def first_try(self) -> datetime | None:
        return self.try_times[0] if self.try_times else None

    def unaided_since(self, moment: datetime | None) -> bool:
        return any(c.outcome == 'reussi_sans_aide' and (moment is None or c.started_at >= moment) for c in self.cycles)


@dataclass
class _Attempt:
    attempt_id: str
    assessment_id: str
    kind: str
    module_id: str | None
    attempt_no: int
    direct: bool
    started_at: datetime
    deadline: datetime
    duree_min: int
    content_hash: str
    rules_version: int
    scope: tuple[str, ...]
    paper: tuple[PaperItem, ...]
    start_ts: datetime
    gate_ok: bool = True
    gate_reasons: tuple[str, ...] = ()
    drafts: dict[tuple[str, str], RawAnswer | None] = field(default_factory=dict)
    last_saved: datetime | None = None
    submitted: Mapping[str, object] | None = None
    submitted_at: datetime | None = None


class _Index:
    """Static indexes of the curriculum (built once per reduce)."""

    def __init__(self, curriculum: Curriculum) -> None:
        self.exercise_items: dict[str, Item] = {}
        self.exercise_by_skill: dict[str, list[str]] = {}
        self.exercise_questions: dict[str, list[str]] = {}       # module -> question ids, catalogue order
        self.code_items_by_lab: dict[str, list[str]] = {}
        self.sections: dict[str, str] = {}                       # section id -> chapter id
        self.checkpoints: dict[str, str] = {}                    # checkpoint id -> chapter id
        for module in curriculum.modules.values():
            questions: list[str] = []
            for chapter in module.chapitres:
                if chapter.lesson is not None:
                    for section in chapter.lesson.sections:
                        self.sections.setdefault(section.id, chapter.id)
                    for checkpoint in chapter.lesson.checkpoints:
                        self.checkpoints.setdefault(checkpoint.id, chapter.id)
                for item in chapter.exercices:
                    self.exercise_items.setdefault(item.id, item)
                    if item.in_app:
                        continue                 # cannot be done here: neither counted nor asked for
                    if item.question_id not in questions:
                        questions.append(item.question_id)
                    for skill_id in _item_skills(item):
                        self.exercise_by_skill.setdefault(skill_id, []).append(item.id)
                    if item.type == 'code':
                        for part in item.parts:
                            if part.lab:
                                self.code_items_by_lab.setdefault(part.lab, []).append(item.id)
            self.exercise_questions[module.id] = questions


class _Acc:
    def __init__(self, curriculum: Curriculum, content_hashes: Mapping[str, str] | None) -> None:
        self.c = curriculum
        self.idx = _Index(curriculum)
        self.content_hashes = dict(content_hashes) if content_hashes else None
        self.enrolled_on: date | None = None
        self.enrolled_at: datetime | None = None
        self.mode_hebdo: int | None = None
        self.week_modes: dict[str, int] = {}
        self.sections: dict[str, datetime] = {}
        self.checkpoints: dict[str, list[tuple[datetime, str]]] = {}
        self.machines: dict[str, _Machine] = {}
        self.attempts: dict[str, _Attempt] = {}
        self.rubrics: dict[str, list[_Grading]] = {}
        self.defenses: dict[str, list[_Grading]] = {}
        self.project_updates: dict[str, list[tuple[datetime, Mapping[str, object]]]] = {}
        self.lab_runs: dict[str, list[LabRun]] = {}
        self.error_tags: dict[tuple[str, str, str], str] = {}
        self.exercise_errors: list[tuple[datetime, str, str, str, tuple[str, ...]]] = []   # ts, tag, item, reponse, skills
        self.time_log: list[tuple[date, str, str | None, int, str]] = []
        self.tutor_notes: list[Mapping[str, object]] = []
        self.disputes: list[Mapping[str, object]] = []
        self.learning_modules: set[str] = set()
        self.learning_chapters: set[str] = set()
        self._warnings: list[str] = []
        self._warning_set: set[str] = set()
        self._items: dict[str, Item | None] = {}
        self._static: _View | None = None
        self._lessons: dict[str, bool] = {}
        # Record cache shared by every view: an AttemptRecord depends on its submission, its rubric
        # gradings, its error tags (attempt_versions) and on the exam lab runs (lab_version).
        self.attempt_versions: dict[str, int] = {}
        self.lab_version = 0
        self.record_cache: dict[str, tuple[tuple[int, int], AttemptRecord, tuple[str, ...]]] = {}

    def warn(self, text: str) -> None:
        if text not in self._warning_set:
            self._warning_set.add(text)
            self._warnings.append(text)

    def warnings(self) -> tuple[str, ...]:
        return tuple(self._warnings)

    def item(self, item_id: str) -> Item | None:
        if item_id not in self._items:
            try:
                self._items[item_id] = self.c.item(item_id)
            except KeyError:
                self._items[item_id] = None
        return self._items[item_id]

    def touch(self, attempt_id: str) -> None:
        """The record of this attempt must be rebuilt (submission, rubric, error tag)."""
        self.attempt_versions[attempt_id] = self.attempt_versions.get(attempt_id, 0) + 1

    def invalidate(self) -> None:
        """Statuses that the lessons gate depends on may have changed (attempt, rubric, defence,
        project update, exam lab run)."""
        self._static = None
        self._lessons.clear()

    def lessons_ok(self, module_id: str | None, ts: datetime) -> bool:
        """Lessons gate of a module (content + prerequisites; time-independent) when a learning event happened."""
        if module_id is None:
            return False
        if module_id not in self._lessons:
            if self._static is None:
                self._static = _View(self, ts)
            self._lessons[module_id] = not self._static.lessons(module_id)
        return self._lessons[module_id]

    def lab_passed(self, lab_id: str, start: datetime, end: datetime) -> bool:
        return any(run.total > 0 and run.passed == run.total and start <= run.ts <= end
                   for run in self.lab_runs.get(lab_id, ()))

    def open_attempts(self) -> list[_Attempt]:
        return [attempt for attempt in self.attempts.values() if attempt.submitted is None]


# =================================================================================================
# Event processing
# =================================================================================================

def _apply(acc: _Acc, event: Event, ts: datetime) -> None:
    kind = event.kind
    payload = event.payload if isinstance(event.payload, Mapping) else {}
    handler = _HANDLERS.get(kind)
    if handler is None:
        acc.warn(f"événement de type inconnu ignoré : {kind!r}")
        return
    handler(acc, event, payload, ts)


def _on_enrollment(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    if acc.enrolled_on is not None:
        return
    acc.enrolled_on = date.fromisoformat(str(payload['date']))
    acc.enrolled_at = datetime(acc.enrolled_on.year, acc.enrolled_on.month, acc.enrolled_on.day, tzinfo=timezone.utc)
    mode = payload.get('mode_hebdo')
    acc.mode_hebdo = mode if isinstance(mode, int) and not isinstance(mode, bool) else None


def _on_week_mode(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    mode = payload.get('mode')
    if isinstance(mode, int) and not isinstance(mode, bool):
        acc.week_modes[str(payload['semaine'])] = mode


def _learning_module(acc: _Acc, event: Event, subject: str | None) -> str | None:
    return event.module_id or (module_of_id(subject) if subject else None)


def _learning_open(acc: _Acc, module_id: str | None, subject: str, ts: datetime) -> bool:
    """Lessons gate of the module when a learning event happened; a closed gate is warned once per module."""
    if acc.lessons_ok(module_id, ts):
        return True
    if module_id is None or module_id not in acc.c.modules:
        acc.warn(f'identifiant inconnu dans le contenu actuel : {subject} (événement gardé, non compté)')
    else:
        acc.warn(f'activité sur {module_id} enregistrée alors que ses leçons étaient fermées : '
                 'gardée pour le temps, ignorée pour les statuts')
    return False


def _on_section(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    section_id = str(event.ref_id)
    module_id = _learning_module(acc, event, section_id)
    if not _learning_open(acc, module_id, section_id, ts):
        return
    chapter_id = acc.idx.sections.get(section_id)
    if chapter_id is None:
        acc.warn(f'section inconnue dans le contenu actuel : {section_id} (lecture gardée, non comptée)')
        return
    acc.sections.setdefault(section_id, ts)
    acc.learning_modules.add(str(module_id))
    acc.learning_chapters.add(chapter_id)


def _on_checkpoint(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    checkpoint_id = str(event.ref_id)
    module_id = _learning_module(acc, event, checkpoint_id)
    if not _learning_open(acc, module_id, checkpoint_id, ts):
        return
    chapter_id = acc.idx.checkpoints.get(checkpoint_id)
    if chapter_id is None:
        acc.warn(f'point de contrôle inconnu dans le contenu actuel : {checkpoint_id}')
        return
    acc.checkpoints.setdefault(checkpoint_id, []).append((ts, str(payload.get('status', ''))))
    acc.learning_modules.add(str(module_id))
    acc.learning_chapters.add(chapter_id)


def _machine(acc: _Acc, item_id: str) -> _Machine:
    machine = acc.machines.get(item_id)
    if machine is None:
        item = acc.item(item_id)
        if item is not None and item.usage != 'exercice':
            item = None
        if item is None:
            acc.warn(f"exercice inconnu dans le contenu actuel : {item_id} (gardé, jamais compté)")
        machine = _Machine(item_id, item)
        acc.machines[item_id] = machine
    return machine


def _exercise_context(acc: _Acc, event: Event, ts: datetime) -> tuple[str, str | None] | None:
    item_id = str(event.ref_id)
    module_id = _learning_module(acc, event, item_id)
    if not _learning_open(acc, module_id, item_id, ts):
        return None
    acc.learning_modules.add(str(module_id))
    chapter_id = chapter_of_id(item_id)
    if chapter_id is not None:
        acc.learning_chapters.add(chapter_id)
    return item_id, module_id


def _on_exercise(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    context = _exercise_context(acc, event, ts)
    if context is None:
        return
    item_id, _module_id = context
    machine = _machine(acc, item_id)
    if machine.item is not None and machine.item.type == 'code':
        acc.warn(f'réponse saisie ignorée pour un exercice de code : {item_id} (les essais viennent de lab_run)')
        return
    status = str(payload.get('status', ''))
    if status not in ('correct', 'incorrect'):
        return                              # vide, invalide, ne_sait_pas, en_attente: not a try (§4.2, §5.6)
    raw_answers = payload.get('answers')
    answers = dict(raw_answers) if isinstance(raw_answers, Mapping) else {}
    why = machine.answer(ts, answers, status == 'correct')
    if why == 'delai':
        acc.warn(f'essai sur {item_id} avant la fin du délai de {rules.EXERCISE_RETRY_AFTER_FAIL_H} h : ignoré')
        return
    if why is not None:
        return
    tags = payload.get('error_tags')
    if status != 'correct' and isinstance(tags, (list, tuple)):
        reponse = '; '.join(f'{part}: {_answer_text(machine.item, part, raw)}' if part
                            else _answer_text(machine.item, part, raw) for part, raw in sorted(answers.items()))
        skills = _item_skills(machine.item) if machine.item is not None else ()
        for tag in tags:
            if isinstance(tag, str) and tag:
                acc.exercise_errors.append((ts, tag, item_id, reponse, skills))


def _on_hint(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    context = _exercise_context(acc, event, ts)
    if context is None:
        return
    item_id, _ = context
    index = _as_int(payload.get('index'), -1)
    if index < 0:
        return
    if _machine(acc, item_id).hint(index) == 'ordre':
        acc.warn(f"indice {index + 1} de {item_id} révélé avant l'indice précédent : ignoré")


def _on_solution(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    context = _exercise_context(acc, event, ts)
    if context is None:
        return
    item_id, _ = context
    if _machine(acc, item_id).solution(ts) == 'sans_tentative':
        acc.warn(f'solution de {item_id} révélée sans aucun essai : comptée comme vue')


def _on_lab_run(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    lab_id = str(event.ref_id)
    passed, total = _as_int(payload.get('passed')), _as_int(payload.get('total'))
    run = LabRun(event_id=event.event_id, lab_id=lab_id, passed=passed, total=total, ts=ts,
                 source_sha256=str(payload.get('source_sha256', '')))
    acc.lab_runs.setdefault(lab_id, []).append(run)
    if is_id('exam_lab', lab_id):
        acc.lab_version += 1
        acc.invalidate()                    # an exam code part may become correct (§8)
        return
    module_id = event.module_id or module_of_id(lab_id)
    if not _learning_open(acc, module_id, lab_id, ts):
        return
    acc.learning_modules.add(str(module_id))
    chapter_id = chapter_of_id(lab_id)
    if chapter_id is not None:
        acc.learning_chapters.add(chapter_id)
    for item_id in acc.idx.code_items_by_lab.get(lab_id, ()):
        why = _machine(acc, item_id).answer(ts, None, total > 0 and passed == total, code=True)
        if why == 'delai':
            acc.warn(f'exécution du lab {lab_id} avant la fin du délai de {rules.EXERCISE_RETRY_AFTER_FAIL_H} h : '
                     f'non comptée pour {item_id}')


def _on_attempt_started(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    attempt_id = event.event_id
    assessment_id = str(event.ref_id)
    paper = tuple(
        PaperItem(slot_id=str(entry.get('slot_id', '')), item_id=str(entry['item_id']),
                  points=_as_float(entry.get('points')))
        for entry in payload.get('paper') or () if isinstance(entry, Mapping))   # type: ignore[union-attr]
    started_at = parse_ts(str(payload['started_at']))
    deadline = parse_ts(str(payload['deadline']))
    attempt = _Attempt(
        attempt_id=attempt_id, assessment_id=assessment_id, kind=str(payload.get('kind', '')),
        module_id=event.module_id or module_of_id(assessment_id),
        attempt_no=_as_int(payload.get('attempt_no'), 1), direct=bool(payload.get('direct')),
        started_at=started_at, deadline=deadline, duree_min=_as_int(payload.get('duree_min')),
        content_hash=str(payload.get('content_hash', '')),
        rules_version=_as_int(payload.get('rules_version'), rules.RULES_VERSION),
        scope=tuple(str(m) for m in payload.get('scope') or ()),   # type: ignore[union-attr]
        paper=paper, start_ts=ts)
    # The gate as the event history decides it (§6.8): content edited since, or rules changed since
    # (another RULES_VERSION), never turn a past attempt into a non-conforming one (§6.1).
    view = _View(acc, ts, recheck=True, same_rules=attempt.rules_version == rules.RULES_VERSION)
    reasons = view.gate_reasons(assessment_id)
    attempt.gate_ok = not reasons
    attempt.gate_reasons = reasons
    acc.attempts[attempt_id] = attempt
    if attempt.kind in ('diagnostic_chapitre', 'quiz') and attempt.module_id:
        acc.learning_modules.add(attempt.module_id)
        chapter_id = chapter_of_id(assessment_id)
        if chapter_id is not None:
            acc.learning_chapters.add(chapter_id)


def _on_answer_saved(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    attempt = acc.attempts.get(str(event.ref_id))
    if attempt is None:
        acc.warn(f"enregistrement sans début d'épreuve ignoré : tentative {event.ref_id}")
        return
    if attempt.submitted is not None or ts > attempt.deadline + _GRACE:
        return
    for entry in payload.get('answers') or ():   # type: ignore[union-attr]
        if not isinstance(entry, Mapping):
            continue
        try:
            raw = normalize_raw(entry.get('raw'))
        except ValueError:
            continue
        attempt.drafts[(str(entry.get('item_id', '')), str(entry.get('part', '')))] = raw
    attempt.last_saved = max(ts, attempt.start_ts)


def _on_attempt_submitted(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    attempt_id = str(event.ref_id)
    attempt = acc.attempts.get(attempt_id)
    if attempt is None:
        acc.warn(f"copie sans début d'épreuve ignorée : tentative {attempt_id}")
        return
    if attempt.submitted is not None:
        acc.warn(f'seconde remise ignorée pour la tentative {attempt_id} (la première compte)')
        return
    if str(payload.get('assessment_id', attempt.assessment_id)) != attempt.assessment_id:
        acc.warn(f"remise de la tentative {attempt_id} : identifiant d'évaluation différent du début (le début fait foi)")
    attempt.submitted = payload
    attempt.submitted_at = max(ts, attempt.start_ts)       # a skewed clock never hands in before the start
    if ts < attempt.start_ts:
        acc.warn(f'remise de la tentative {attempt_id} horodatée avant son début (horloges de deux appareils ?) : '
                 'datée du début')
    acc.touch(attempt_id)
    acc.invalidate()


def _grades_of(payload: Mapping[str, object], defence: bool) -> tuple[tuple[str, str, int, bool], ...]:
    found: list[tuple[str, str, int, bool]] = []
    for entry in payload.get('grades') or ():   # type: ignore[union-attr]
        if not isinstance(entry, Mapping):
            continue
        index = _as_int(entry.get('question' if defence else 'critere'), -1)
        if index < 0:
            continue
        if defence:
            found.append(('', '', index, entry.get('ok') is True))
        else:
            found.append((str(entry.get('item_id', '')), str(entry.get('part', '')), index, entry.get('ok') is True))
    return tuple(found)


def _on_rubric(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    grading_ = _Grading(ts=ts, event_id=event.event_id, source=str(payload.get('source', '')),
                        empreinte=str(payload.get('empreinte', '')), grades=_grades_of(payload, False),
                        commentaire=str(payload.get('commentaire', '')), correcteur=str(payload.get('correcteur', '')))
    acc.rubrics.setdefault(str(event.ref_id), []).append(grading_)
    acc.touch(str(event.ref_id))
    acc.invalidate()


def _on_defense(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    grading_ = _Grading(ts=ts, event_id=event.event_id, source=str(payload.get('source', '')),
                        empreinte=str(payload.get('empreinte', '')), grades=_grades_of(payload, True),
                        commentaire=str(payload.get('commentaire', '')), correcteur=str(payload.get('correcteur', '')))
    acc.defenses.setdefault(str(event.ref_id), []).append(grading_)
    acc.invalidate()


def _on_error_tagged(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    tag = payload.get('tag')
    if isinstance(tag, str) and tag:
        acc.error_tags[(str(event.ref_id), str(payload.get('item_id', '')), str(payload.get('part', '')))] = tag
        acc.touch(str(event.ref_id))


def _on_project(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    target = str(event.ref_id)
    acc.project_updates.setdefault(target, []).append((ts, payload))
    if target.endswith('.DOSSIER'):
        module_id = module_of_id(target)
        if module_id:
            acc.learning_modules.add(module_id)
    acc.invalidate()


def _on_time(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    day = date.fromisoformat(str(payload['jour']))
    acc.time_log.append((day, str(payload.get('activite', '')), event.module_id,
                         max(0, _as_int(payload.get('secondes'))), str(payload.get('source', ''))))


def _on_tutor(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    acc.tutor_notes.append({
        'event_id': event.event_id, 'date': ts, 'module_id': event.module_id, 'chapter_id': event.ref_id,
        'notions': tuple(str(n) for n in payload.get('notions') or ()),   # type: ignore[union-attr]
        'erreurs': tuple(dict(e) for e in payload.get('erreurs') or () if isinstance(e, Mapping)),   # type: ignore[union-attr]
        'a_retravailler': tuple(str(s) for s in payload.get('a_retravailler') or ()),   # type: ignore[union-attr]
        'resume': str(payload.get('resume', '')),
    })


def _on_dispute(acc: _Acc, event: Event, payload: Mapping[str, object], ts: datetime) -> None:
    acc.disputes.append({'event_id': event.event_id, 'date': ts, 'item_id': event.ref_id,
                         'module_id': event.module_id, 'attempt_id': payload.get('attempt_id'),
                         'raw': payload.get('raw'), 'commentaire': str(payload.get('commentaire', ''))})


_HANDLERS: dict[str, Callable[[_Acc, Event, Mapping[str, object], datetime], None]] = {
    'enrollment_started': _on_enrollment, 'week_mode_set': _on_week_mode, 'section_read': _on_section,
    'checkpoint_answered': _on_checkpoint, 'exercise_answered': _on_exercise, 'hint_revealed': _on_hint,
    'solution_revealed': _on_solution, 'lab_run': _on_lab_run, 'attempt_started': _on_attempt_started,
    'answer_saved': _on_answer_saved, 'attempt_submitted': _on_attempt_submitted, 'rubric_graded': _on_rubric,
    'defense_graded': _on_defense, 'error_tagged': _on_error_tagged, 'project_updated': _on_project,
    'time_logged': _on_time, 'tutor_report': _on_tutor, 'item_disputed': _on_dispute,
}


# =================================================================================================
# Derived view of the accumulator at time t
# =================================================================================================

@dataclass
class _Chain:
    """Validation and re-evaluation schedule of an examen module (§6.4)."""
    validated: bool = False
    suspended: bool = False
    validated_at: datetime | None = None
    validating: AttemptRecord | None = None
    confirmations: int = 0
    failures: int = 0
    due: datetime | None = None
    validations: list[datetime] = field(default_factory=list)


@dataclass
class _ExamInfo:
    records: list[AttemptRecord]
    last: AttemptRecord | None
    failures: int
    cooldown_until: datetime | None
    remediation: dict[str, tuple[int, int]]
    any_started: bool


@dataclass
class _Verdict:
    statut: str                            # en_cours / rendu / valide / a_reprendre / '' (no update yet)
    controles: dict[str, str]
    controles_ok: int
    controles_total: int
    empreinte: str | None
    rubric_pct: float | None
    rubric_source: str | None
    mandatory_ok: bool | None
    defense_pct: float | None
    defense_source: str | None
    defense_questions: int
    defense_required: int
    liens: tuple[str, ...]
    note: str
    rendu_on: datetime | None
    validated_on: datetime | None
    auto_evaluation_pct: float | None
    reasons: tuple[str, ...]
    started: bool


class _View:
    """Derivations at time t. Only the final view (t = now) reports warnings: the views built while the
    events are processed (gate re-checks, lessons gate) see an intermediate state."""

    def __init__(self, acc: _Acc, t: datetime, *, final: bool = False, recheck: bool = False,
                 same_rules: bool = True) -> None:
        self.acc = acc
        self.c = acc.c
        self.t = t
        self.final = final
        # Re-check of a past attempt_started (§6.8): only the part of the gate that the event history
        # decides. The conditions that depend on the content as it is today (module statut and load
        # errors, banks, the exercise share of `pret`, remediation counts, debts whose bank or project
        # may have been authored since) are not re-checked, and neither are the numbers of rules.py
        # (cooldowns, due dates, pass marks of `pret`) when the attempt was made under another
        # RULES_VERSION: the client checked them with the content and rules of that moment, and a
        # later edit or rule change never withdraws a past attempt (§6.1).
        self.recheck = recheck
        self.same_rules = same_rules
        self._records: dict[str, AttemptRecord | None] = {}
        self._sorted: list[AttemptRecord] | None = None
        self._by_assessment: dict[str, list[AttemptRecord]] | None = None
        self._chains: dict[str, _Chain] = {}
        self._quiz: dict[str, tuple[bool, datetime | None, list[AttemptRecord]]] = {}
        self._lessons: dict[str, tuple[str, ...]] = {}
        self._items: dict[str, ItemState] | None = None
        self._debts: tuple[Debt, ...] | None = None
        self._verdicts: dict[str, _Verdict] = {}
        self._exam: dict[str, _ExamInfo] = {}
        self._pret: dict[str, tuple[bool, int, int, int, int]] = {}
        self._skills: dict[str, SkillState] | None = None
        self._cumulatives: list[tuple[int, datetime, str]] | None = None

    def warn(self, text: str) -> None:
        if self.final:
            self.acc.warn(text)

    # ---- attempts ---------------------------------------------------------------------------------

    def record(self, attempt_id: str) -> AttemptRecord | None:
        if attempt_id not in self._records:
            attempt = self.acc.attempts[attempt_id]
            if attempt.submitted is None:
                self._records[attempt_id] = None
                return None
            key = (self.acc.attempt_versions.get(attempt_id, 0), self.acc.lab_version)
            cached = self.acc.record_cache.get(attempt_id)
            if cached is None or cached[0] != key:
                notes: list[str] = []
                cached = (key, self._build_record(attempt, notes), tuple(notes))
                self.acc.record_cache[attempt_id] = cached
            for note in cached[2]:
                self.warn(note)
            self._records[attempt_id] = cached[1]
        return self._records[attempt_id]

    def records(self) -> list[AttemptRecord]:
        if self._sorted is None:
            found: list[AttemptRecord] = []
            for attempt_id in self.acc.attempts:
                try:
                    record = self.record(attempt_id)
                except Exception as exc:
                    self.warn(f'tentative {attempt_id} illisible, ignorée : {exc}')
                    self._records[attempt_id] = None
                    continue
                if record is not None:
                    found.append(record)
            found.sort(key=lambda r: (r.submitted_at or r.started_at, r.started_at, r.attempt_id))
            self._sorted = found
        return self._sorted

    def records_of(self, assessment_id: str) -> list[AttemptRecord]:
        if self._by_assessment is None:
            grouped: dict[str, list[AttemptRecord]] = {}
            for record in self.records():
                grouped.setdefault(record.assessment_id, []).append(record)
            self._by_assessment = grouped
        return self._by_assessment.get(assessment_id, [])

    def _missing_rows(self, attempt: _Attempt, parts: Sequence[PartRecord]) -> list[PartRecord]:
        """Blank part records for the drawn paper's items that the submission does not hold at all (a
        hand-edited copy must not score on the rows it kept only; the import re-grades the rows it
        holds, not the missing ones). Missing parts of an item that has rows are added only when the
        content is known to be the one of the attempt (content_hashes), so that a later content edit
        never regrades a frozen copy. Parts of items still in the content get their content figures
        (points shared as in submit_attempt); an item gone from the content counts as one blank auto
        part of its paper points."""
        covered = {(p.item_id, p.part_id) for p in parts}
        covered_items = {p.item_id for p in parts}
        hashes = self.acc.content_hashes
        same_content = hashes is not None and hashes.get(attempt.assessment_id) == attempt.content_hash
        missing: list[PartRecord] = []
        for entry in attempt.paper:
            item = self.acc.item(entry.item_id)
            if entry.item_id in covered_items and (item is None or not same_content):
                continue
            if item is None:
                missing.append(PartRecord(
                    item_id=entry.item_id, part_id='', slot_id=entry.slot_id or None, type='', points=entry.points,
                    niveau=1, competences=(), auto=True, status='vide', awarded=0.0, error_tag=None, raw=None,
                    key='', frozen_status='', item_known=False))
                continue
            total = sum(max(0.0, float(p.points)) for p in item.parts)
            for part in item.parts:
                if (item.id, part.id) in covered:
                    continue
                points = (float(part.points) * entry.points / total if total > 0
                          else entry.points / max(1, len(item.parts)))
                missing.append(PartRecord(
                    item_id=item.id, part_id=part.id, slot_id=entry.slot_id or None, type=part.type, points=points,
                    niveau=min(4, max(1, int(part.niveau))), competences=tuple(part.competences or item.competences),
                    auto=part.type != 'ouverte', status='vide', awarded=0.0, error_tag=None, raw=None, key='',
                    frozen_status=''))
        return missing

    def _build_record(self, attempt: _Attempt, notes: list[str]) -> AttemptRecord:
        sub = attempt.submitted or {}
        window_end = attempt.deadline + _GRACE
        module = self.c.modules.get(attempt.module_id) if attempt.module_id else None
        parts: list[PartRecord] = []
        unknown = 0
        for row in sub.get('parts') or ():   # type: ignore[union-attr]
            if not isinstance(row, Mapping):
                continue
            part_record = _part_record(row)
            item = self.acc.item(part_record.item_id)
            content_part = _part_of(item, part_record.part_id)
            if item is None:
                unknown += 1
                part_record = replace(part_record, item_known=False)
            if part_record.type == 'code' and content_part is not None and content_part.lab:
                passed = self.acc.lab_passed(content_part.lab, attempt.started_at, window_end)
                if passed and part_record.status != 'correct':
                    part_record = replace(part_record, status='correct', awarded=part_record.points)
                elif not passed and part_record.status == 'correct':
                    notes.append(f'tentative {attempt.attempt_id} : partie de code {part_record.item_id} '
                                  "notée correcte sans exécution de lab réussie dans la fenêtre : non retenue")
                    part_record = replace(part_record, status='incorrect', awarded=0.0)
            tag = self.acc.error_tags.get((attempt.attempt_id, part_record.item_id, part_record.part_id))
            if tag is not None:
                part_record = replace(part_record, error_tag=tag)
            parts.append(part_record)
        if sub:
            missing = self._missing_rows(attempt, parts)
            if missing:
                notes.append(f'tentative {attempt.attempt_id} ({attempt.assessment_id}) : {len(missing)} partie(s) de la '
                             'copie tirée absente(s) de la copie remise : comptées vides')
                parts.extend(missing)
        if unknown:
            notes.append(f"tentative {attempt.attempt_id} ({attempt.assessment_id}) : {unknown} partie(s) d'items "
                          'absents du contenu actuel (gardées pour le score, ignorées pour les compétences et les chapitres)')

        # Rubric gradings of the ouverte parts (§4.4): humain > ia, latest within a source.
        gradings = self.acc.rubrics.get(attempt.attempt_id, [])
        self_total = 0.0
        self_complete = True
        for part_record in parts:
            if part_record.auto:
                continue
            criteria = _criteria_points(_part_of(self.acc.item(part_record.item_id), part_record.part_id))
            own = _retain(gradings, part_record.item_id, part_record.part_id, ('auto_evaluation',))
            if own is not None:
                self_total += _rubric_points(own[1], criteria, part_record.points)
            else:
                self_complete = False

        auto_parts = [p for p in parts if p.auto]
        auto_points = sum(p.points for p in auto_parts)
        auto_awarded = sum(p.awarded for p in auto_parts)
        all_points = sum(p.points for p in parts)
        pct_auto = _share(auto_awarded, auto_points)
        auto_eval_pct = (_share(auto_awarded + self_total, all_points)
                         if any(not p.auto for p in parts) and self_complete else None)

        by_skill: dict[str, tuple[int, int]] = {}
        by_level: dict[int, tuple[int, int]] = {}
        by_module: dict[str, tuple[int, int]] = {}
        for p in auto_parts:
            ok = 1 if p.status == 'correct' else 0
            for skill_id in dict.fromkeys(p.competences):
                c, n = by_skill.get(skill_id, (0, 0))
                by_skill[skill_id] = (c + ok, n + 1)
            c, n = by_level.get(p.niveau, (0, 0))
            by_level[p.niveau] = (c + ok, n + 1)
            item = self.acc.item(p.item_id)
            owner = (item.module_id if item is not None else None) or module_of_id(p.item_id)
            if owner:
                c, n = by_module.get(owner, (0, 0))
                by_module[owner] = (c + ok, n + 1)

        kind = attempt.kind
        pct_prerequis: float | None = None
        floor: dict[str, tuple[int, int]] = {}
        if kind == 'examen' and module is not None:
            prerequisites = set(module.prerequis_critiques)
            if prerequisites:
                # A module with critical prerequisites and a paper without any part on them has no
                # evidence: 0 % (None only when the module has none, §6.3).
                tagged = [p for p in auto_parts if prerequisites.intersection(p.competences)]
                pct_prerequis = _share(sum(1 for p in tagged if p.status == 'correct'), len(tagged)) or 0.0
            for skill_id in sorted(self.c.own_critical_skills(module.id)):
                tagged = [p for p in auto_parts if skill_id in p.competences]
                floor[skill_id] = (sum(1 for p in tagged if p.status == 'correct'), len(tagged))
        floor_ok = _floor_ok(floor, rules.CRITICAL_SKILL_FLOOR_PCT)

        closed_by = sub.get('closed_by')
        closed = str(closed_by) if closed_by in ('rendu', 'abandon', 'delai', 'annule') else None
        sans_aide = sub.get('sans_aide') is True
        conforme = attempt.gate_ok and sans_aide and closed in ('rendu', 'delai')
        rules_version = _as_int(sub.get('rules_version'), attempt.rules_version)

        base_parts = tuple(parts)

        def decide(counted: Sequence[_Grading]) -> tuple[list[PartRecord], list[str], float | None, bool, str]:
            """(parts with their retained rubric points, retained sources, pct_total, awaiting, decision)
            with the gradings `counted` (a prefix of the attempt's gradings, in ts order)."""
            graded: list[PartRecord] = []
            sources: list[str] = []
            for part_record in base_parts:
                if not part_record.auto:
                    criteria = _criteria_points(_part_of(self.acc.item(part_record.item_id), part_record.part_id))
                    retained = _retain(counted, part_record.item_id, part_record.part_id, COUNTING_SOURCES)
                    if retained is not None:
                        chosen, grades = retained
                        sources.append(chosen.source)
                        part_record = replace(part_record, rubric_points=_rubric_points(grades, criteria, part_record.points),
                                              rubric_source=chosen.source)
                graded.append(part_record)
            open_parts = [p for p in graded if not p.auto]
            awaiting = any(p.rubric_points is None for p in open_parts)
            pct_total = (None if awaiting else
                         _share(auto_awarded + sum(p.rubric_points or 0.0 for p in open_parts), all_points))
            if closed == 'annule':
                decision = 'annule'
            elif kind in INFORMATIVE_KINDS:
                decision = 'informatif'
            elif not conforme:
                decision = 'non_conforme'
            elif kind == 'examen':
                decision = _exam_decision(pct_auto, pct_total, pct_prerequis, floor, awaiting,
                                          (rules.MODULE_PASS_PCT, rules.PREREQ_PASS_PCT, rules.CRITICAL_SKILL_FLOOR_PCT))
                past = rules.PAST_EXAM_THRESHOLDS.get(rules_version)
                if decision == 'refuse' and past is not None and rules_version != rules.RULES_VERSION:
                    if _exam_decision(pct_auto, pct_total, pct_prerequis, floor, awaiting, past) == 'valide':
                        decision = 'valide'
            else:
                threshold = {'quiz': rules.QUIZ_PASS_PCT, 'reevaluation': rules.REEVAL_PASS_PCT,
                             'cumulatif': rules.CUMULATIVE_PASS_PCT}.get(kind)
                if threshold is None:
                    decision = 'informatif'
                elif not _reached(pct_auto, threshold):
                    decision = 'echoue'
                elif awaiting:
                    decision = 'en_attente'
                else:
                    decision = 'reussi' if _reached(min(pct_auto or 0.0, pct_total or 0.0), threshold) else 'echoue'
            return graded, sources, pct_total, awaiting, decision

        parts, sources, pct_total, awaiting, decision = decide(gradings)
        # Replay of the counting gradings in ts order (§4.4 lets a later or stronger grading change the
        # decision): the correction stays released once any of these decisions released it (its keys
        # have been shown: corrige never goes back, §5.2), and the validation time V is the moment the
        # final decision was reached for good, so a confirming regrade never moves V (§6.4).
        history: list[tuple[datetime, str]] = []
        if any(not p.auto for p in parts):
            for position, grading_ in enumerate(gradings):
                if grading_.source in COUNTING_SOURCES:
                    history.append((grading_.ts, decide(gradings[:position + 1])[4]))

        submitted_at = attempt.submitted_at
        decided_at: datetime | None = None
        if decision != 'en_attente':
            decided_at = submitted_at
            if decision in PASSING_DECISIONS and history and submitted_at is not None:
                reached = history[-1][0]
                for moment, earlier in reversed(history):
                    if earlier != decision:
                        break
                    reached = moment
                decided_at = max(submitted_at, reached)
        released = (decision in PASSING_DECISIONS or (kind == 'rappel' and decision == 'informatif')
                    or any(earlier in PASSING_DECISIONS for _moment, earlier in history))

        if self.acc.content_hashes is not None and attempt.assessment_id in self.acc.content_hashes:
            content_changed = self.acc.content_hashes[attempt.assessment_id] != attempt.content_hash
        else:
            content_changed = unknown > 0 or any(self.acc.item(entry.item_id) is None for entry in attempt.paper)

        rubric_source: str | None = None
        if sources and not awaiting:
            rubric_source = min(sources, key=lambda s: _SOURCE_RANK.get(s, 0))
        tardif = sub.get('tardif')
        return AttemptRecord(
            attempt_id=attempt.attempt_id, assessment_id=attempt.assessment_id, kind=kind,
            module_id=attempt.module_id, attempt_no=attempt.attempt_no, started_at=attempt.started_at,
            deadline=attempt.deadline, submitted_at=submitted_at,
            closed_by=closed,   # type: ignore[arg-type]
            sans_aide=sans_aide, gate_ok=attempt.gate_ok, conforme=conforme, rules_version=rules_version,
            content_hash=attempt.content_hash, parts=tuple(parts), pct_auto=pct_auto, pct_total=pct_total,
            pct_prerequis=pct_prerequis, floor=floor, floor_ok=floor_ok, awaiting_rubric=awaiting,
            rubric_source=rubric_source,   # type: ignore[arg-type]
            decision=decision,   # type: ignore[arg-type]
            correction_released=released, by_skill=by_skill, by_level=by_level, by_module=by_module,
            error_tags=tuple(p.error_tag for p in parts if p.error_tag),
            decided_at=decided_at, content_changed=content_changed, direct=attempt.direct, scope=attempt.scope,
            paper=attempt.paper, duration_s=_as_float(sub.get('duration_s')),
            late_answers=len(tardif) if isinstance(tardif, (list, tuple)) else 0,
            auto_evaluation_pct=auto_eval_pct, gate_reasons=attempt.gate_reasons)

    # ---- items (§5.2) -----------------------------------------------------------------------------

    def item_states(self) -> dict[str, ItemState]:
        if self._items is None:
            seen: dict[str, int] = {}
            last: dict[str, datetime] = {}
            corrige: set[str] = set()
            for attempt in self.acc.attempts.values():
                record = self._safe_record(attempt.attempt_id)
                released = record is not None and record.correction_released
                for entry in attempt.paper:
                    seen[entry.item_id] = seen.get(entry.item_id, 0) + 1
                    if entry.item_id not in last or attempt.started_at > last[entry.item_id]:
                        last[entry.item_id] = attempt.started_at
                    if released:
                        corrige.add(entry.item_id)
            self._items = {item_id: ItemState(item_id, count, item_id in corrige, last.get(item_id))
                           for item_id, count in seen.items()}
        return self._items

    def _safe_record(self, attempt_id: str) -> AttemptRecord | None:
        try:
            return self.record(attempt_id)
        except Exception as exc:
            self.warn(f'tentative {attempt_id} illisible, ignorée : {exc}')
            self._records[attempt_id] = None
            return None

    def eligible(self, item_id: str) -> bool:
        state = self.item_states().get(item_id)
        return state is None or not state.corrige

    # ---- chapters ---------------------------------------------------------------------------------

    def quiz_info(self, chapter_id: str) -> tuple[bool, datetime | None, list[AttemptRecord]]:
        """(compris, compris_since, quiz records annule excluded)."""
        if chapter_id not in self._quiz:
            records = [r for r in self.records_of(f'{chapter_id}.QUIZ') if r.decision != 'annule']
            conforming = [r for r in records if r.decision in ('reussi', 'echoue')]
            compris = bool(conforming) and conforming[-1].decision == 'reussi'
            since: datetime | None = None
            if compris:
                for record in reversed(conforming):
                    if record.decision != 'reussi':
                        break
                    since = record.submitted_at
            self._quiz[chapter_id] = (compris, since, records)
        return self._quiz[chapter_id]

    def compris(self, chapter_id: str) -> bool:
        return self.quiz_info(chapter_id)[0]

    def quiz_retry(self, chapter_id: str) -> tuple[int, datetime | None]:
        """(consecutive failures, end of the cooldown or None)."""
        records = self.quiz_info(chapter_id)[2]
        failures = 0
        for record in reversed(records):
            if record.decision in ('echoue', 'non_conforme'):
                failures += 1
            elif record.decision == 'reussi':
                break
        if failures == 0 or records[-1].submitted_at is None:
            return failures, None
        hours = rules.QUIZ_COOLDOWN_H[0] if failures == 1 else rules.QUIZ_COOLDOWN_H[1]
        return failures, records[-1].submitted_at + timedelta(hours=hours)

    # ---- modules: validation chain (§6.3, §6.4) ---------------------------------------------------

    def chain(self, module_id: str) -> _Chain:
        if module_id in self._chains:
            return self._chains[module_id]
        timeline: list[tuple[datetime, int, str, AttemptRecord]] = []
        for record in self.records():
            if record.kind == 'examen' and record.module_id == module_id:
                if record.decision == 'valide' and record.decided_at is not None:
                    timeline.append((record.decided_at, 0, 'valid', record))
            elif record.kind == 'reevaluation' and record.module_id == module_id and record.decided_at is not None:
                if record.decision == 'reussi':
                    timeline.append((record.decided_at, 1, 'pass', record))
                elif record.decision in ('echoue', 'non_conforme'):
                    timeline.append((record.decided_at, 1, 'fail', record))
            elif record.kind == 'cumulatif' and record.conforme and record.submitted_at is not None:
                correct, total = record.by_module.get(module_id, (0, 0))
                if total >= rules.CUMULATIVE_MODULE_MIN_PARTS and 100.0 * correct / total < rules.CUMULATIVE_MODULE_FLOOR_PCT - _EPS:
                    timeline.append((record.submitted_at, 2, 'weak', record))
        timeline.sort(key=lambda entry: (entry[0], entry[1], entry[3].attempt_id))
        chain = _Chain()
        first_offset = timedelta(days=rules.REEVAL_OFFSETS_DAYS[0])
        second_offset = timedelta(days=rules.REEVAL_OFFSETS_DAYS[1])
        for moment, _order, what, record in timeline:
            if what == 'valid':
                chain.validated, chain.suspended = True, False
                chain.validated_at, chain.validating = moment, record
                chain.confirmations, chain.failures = 0, 0
                chain.due = moment + first_offset
                chain.validations.append(moment)
            elif not chain.validated:
                continue
            elif what == 'pass':
                chain.failures = 0
                chain.confirmations = min(rules.REEVAL_MAX_CONFIRMATIONS, chain.confirmations + 1)
                if chain.confirmations < rules.REEVAL_MAX_CONFIRMATIONS:
                    chain.due = max(chain.validated_at + second_offset, moment + first_offset)   # type: ignore[operator]
                else:
                    chain.due = None
            elif what == 'fail':
                chain.failures += 1
                if chain.failures >= rules.REEVAL_FAILS_TO_SUSPEND:
                    chain.validated, chain.suspended, chain.due = False, True, None
                else:
                    chain.due = moment + timedelta(hours=rules.REEVAL_RETRY_H)
            else:   # weak cumulative sub-score: a re-evaluation becomes due within 72 h (§6.4)
                due = moment + timedelta(hours=rules.CUMULATIVE_WEAK_REEVAL_H)
                chain.due = due if chain.due is None else min(chain.due, due)
        self._chains[module_id] = chain
        return chain

    def validation(self, module_id: str) -> str | None:
        """'valide', 'a_consolider', 'suspendu' or None (never validated, or dossier not valide)."""
        module = self.c.modules.get(module_id)
        if module is None:
            return None
        if module.evaluation == 'dossier':
            return 'valide' if self.verdict(f'{module_id}.DOSSIER').statut == 'valide' else None
        chain = self.chain(module_id)
        if chain.suspended:
            return 'suspendu'
        if chain.validated:
            return 'a_consolider' if chain.failures >= rules.REEVAL_FAILS_TO_CONSOLIDATE else 'valide'
        return None

    def validated_on(self, module_id: str) -> datetime | None:
        module = self.c.modules.get(module_id)
        if module is None:
            return None
        if module.evaluation == 'dossier':
            return self.verdict(f'{module_id}.DOSSIER').validated_on
        return self.chain(module_id).validated_at

    # ---- lessons gate (§6.3; time-independent) -----------------------------------------------------

    def lessons(self, module_id: str) -> tuple[str, ...]:
        if module_id in self._lessons:
            return self._lessons[module_id]
        module = self.c.modules.get(module_id)
        reasons: list[str] = []
        if module is None:
            reasons.append(f'module inconnu : {module_id}')
        elif not self.recheck and module.statut != 'redige':
            reasons.append(f'module non encore rédigé : {module_id}')
        elif not self.recheck and not self.c.assessable(module_id):
            reasons.append(f'contenu du module en cours de correction : {module_id}')
        else:
            for prerequisite in module.prerequis:
                reason = self._prerequisite_for_lessons(prerequisite)
                if reason:
                    reasons.append(reason)
        self._lessons[module_id] = tuple(reasons)
        return self._lessons[module_id]

    def _prerequisite_for_lessons(self, prerequisite: str) -> str | None:
        module = self.c.modules.get(prerequisite)
        if module is None:
            return f'prérequis inconnu : {prerequisite}'
        if not self.recheck and not self.c.assessable(prerequisite):
            return f'prérequis non encore rédigé : {prerequisite}'
        if self.validation(prerequisite) in ('valide', 'a_consolider'):
            return None
        if module.chapitres and all(self.compris(chapter.id) for chapter in module.chapitres):
            return None
        return f'prérequis à travailler : {prerequisite} (chaque chapitre compris, ou module validé)'

    def lessons_open_since(self, module_id: str) -> datetime | None:
        if self.lessons(module_id):
            return None
        module = self.c.modules[module_id]
        moments: list[datetime] = [self.acc.enrolled_at] if self.acc.enrolled_at is not None else []
        for prerequisite in module.prerequis:
            candidates: list[datetime] = []
            if self.validation(prerequisite) in ('valide', 'a_consolider'):
                validated = self.validated_on(prerequisite)
                if validated is not None:
                    candidates.append(validated)
            chapters = self.c.modules[prerequisite].chapitres
            sinces = [self.quiz_info(chapter.id)[1] for chapter in chapters]
            if chapters and all(since is not None for since in sinces):
                candidates.append(max(since for since in sinces if since is not None))
            if candidates:
                moments.append(min(candidates))
        return max(moments) if moments else None

    # ---- exercises and 'pret' ---------------------------------------------------------------------

    def pret(self, module_id: str) -> tuple[bool, int, int, int, int]:
        """(pret, chapters compris, chapters, exercise questions unaided, exercise questions)."""
        if module_id not in self._pret:
            module = self.c.modules[module_id]
            compris = sum(1 for chapter in module.chapitres if self.compris(chapter.id))
            questions = self.acc.idx.exercise_questions.get(module_id, [])
            unaided_questions = set()
            for machine in self.acc.machines.values():
                if machine.item is not None and machine.item.module_id == module_id and machine.unaided_since(None):
                    unaided_questions.add(machine.question_id)
            unaided = sum(1 for question in questions if question in unaided_questions)
            ready = (compris == len(module.chapitres)
                     and unaided >= rules.READY_EXERCISE_SHARE * len(questions) - _EPS)
            self._pret[module_id] = (ready, compris, len(module.chapitres), unaided, len(questions))
        return self._pret[module_id]

    # ---- module exam history (§5.5) ---------------------------------------------------------------

    def exam_info(self, module_id: str) -> _ExamInfo:
        if module_id in self._exam:
            return self._exam[module_id]
        records = [r for r in self.records_of(f'{module_id}.EXAM') if r.decision != 'annule']
        any_started = any(
            attempt.assessment_id == f'{module_id}.EXAM'
            and not (attempt.submitted is not None and attempt.submitted.get('closed_by') == 'annule')
            for attempt in self.acc.attempts.values())
        chain = self.chain(module_id)
        last = records[-1] if records else None
        since = chain.validated_at
        failures = sum(1 for r in records if r.decision in ('refuse', 'non_conforme')
                       and (since is None or (r.submitted_at is not None and r.submitted_at > since)))
        cooldown: datetime | None = None
        remediation: dict[str, tuple[int, int]] = {}
        if last is not None and last.decision in ('refuse', 'non_conforme') and last.submitted_at is not None:
            hours = rules.EXAM_COOLDOWN_H[0] if failures <= 1 else rules.EXAM_COOLDOWN_H[1]
            cooldown = last.submitted_at + timedelta(hours=hours)
            remediation = self._remediation(last)
        info = _ExamInfo(records=records, last=last, failures=failures, cooldown_until=cooldown,
                         remediation=remediation, any_started=any_started)
        self._exam[module_id] = info
        return info

    def _remediation(self, failed: AttemptRecord) -> dict[str, tuple[int, int]]:
        reference = failed.submitted_at
        result: dict[str, tuple[int, int]] = {}
        for skill_id, (correct, total) in sorted(failed.by_skill.items()):
            if total <= 0 or 100.0 * correct / total >= rules.REMEDIATION_SKILL_PCT - _EPS:
                continue
            viable = 0
            done = 0
            for item_id in self.acc.idx.exercise_by_skill.get(skill_id, ()):
                machine = self.acc.machines.get(item_id)
                first = machine.first_try() if machine is not None else None
                if first is not None and reference is not None and first < reference:
                    continue
                if machine is not None and machine.unaided_since(reference):
                    done += 1
                elif machine is None or machine.solution_at is None:
                    viable += 1             # fresh and can still end reussi_sans_aide
                # a fresh item whose solution was shown can only end reussi_apres_corrige (§5.6),
                # which counts nowhere: it is not counted in n, or the retake would never reopen
            required = min(rules.REMEDIATION_ITEMS_PER_SKILL, done + viable)
            result[skill_id] = (min(done, required), required)
        return result

    # ---- banks (§5.2) -----------------------------------------------------------------------------

    def quiz_bank_ok(self, chapter: Chapter) -> bool:
        return _quiz_bank_ok(chapter, self.eligible)

    def exam_bank_gaps(self, module: Module) -> list[str]:
        return _exam_bank_gaps(module, self.eligible)

    def reeval_bank_ok(self, module_id: str) -> bool:
        module = self.c.modules.get(module_id)
        return module is not None and _reeval_bank_ok(module, self.eligible)

    def cumulative_scope(self) -> list[str]:
        return [module_id for module_id, module in self.c.modules.items()
                if module.evaluation == 'examen' and not module.optionnel
                and self.validation(module_id) in ('valide', 'a_consolider')]

    def cumulative_bank_ok(self) -> bool:
        return _cumulative_bank_ok([self.c.modules[m] for m in self.cumulative_scope()], self.eligible)

    # ---- cumulative schedule (§6.5) ---------------------------------------------------------------

    def cumulatives(self) -> list[tuple[int, datetime, str]]:
        """[(k, due, status)] for every k whose due time is <= t, plus the next one ('futur');
        status: 'saute' (no module validated in its window), 'reussi' (settled), 'du' (due now)."""
        if self._cumulatives is not None:
            return self._cumulatives
        result: list[tuple[int, datetime, str]] = []
        if self.acc.enrolled_on is not None:
            validations = sorted(
                moment for module_id, module in self.c.modules.items()
                if module.evaluation == 'examen' and not module.optionnel
                for moment in self.chain(module_id).validations)
            passed: list[int] = []
            for record in self.records():
                if record.kind == 'cumulatif' and record.decision == 'reussi':
                    try:
                        passed.append(cumulative_index(record.assessment_id))
                    except ValueError:
                        continue
            previous: datetime | None = None
            for k in range(1, rules.CUMULATIVE_MAX_INDEX + 1):
                due = cumulative_due(self.acc.enrolled_on, k)
                if due > self.t:
                    result.append((k, due, 'futur'))
                    break
                in_window = any((previous is None or moment > previous) and moment <= due for moment in validations)
                if not in_window:
                    status = 'saute'
                elif any(j >= k for j in passed):
                    status = 'reussi'
                else:
                    status = 'du'
                result.append((k, due, status))
                previous = due
        self._cumulatives = result
        return result

    def cumulative_retry(self, assessment_id: str) -> datetime | None:
        records = [r for r in self.records_of(assessment_id) if r.decision in ('echoue', 'non_conforme')]
        if not records or records[-1].submitted_at is None:
            return None
        return records[-1].submitted_at + timedelta(hours=rules.CUMULATIVE_RETRY_H)

    # ---- debts (§6.5) -----------------------------------------------------------------------------

    def debts(self) -> tuple[Debt, ...]:
        if self._debts is not None:
            return self._debts
        found: list[Debt] = []
        block_reeval = timedelta(days=rules.OVERDUE_BLOCK_DAYS)
        for module_id, module in self.c.modules.items():
            if module.evaluation != 'examen':
                continue
            chain = self.chain(module_id)
            if not chain.validated or chain.due is None or chain.due > self.t:
                continue
            bank = self.reeval_bank_ok(module_id)
            if not bank:
                self.warn(f'réévaluation de {module_id} due mais banque épuisée : contenu à compléter')
            found.append(Debt('reevaluation', f'{module_id}.REEVAL', module_id, chain.due,
                              (self.t - chain.due).days, bank and self.t - chain.due > block_reeval, bank))
        for k, due, status in self.cumulatives():
            if status != 'du':
                continue
            bank = self.cumulative_bank_ok()
            if not bank:
                self.warn(f'examen cumulatif {cumulative_id(k)} dû mais banque épuisée : contenu à compléter')
            found.append(Debt('cumulatif', cumulative_id(k), None, due, (self.t - due).days,
                              bank and self.t - due > block_reeval, bank))
        grace = timedelta(days=rules.SPECIAL_EXAM_GRACE_DAYS)
        for entry in self.c.calendar:
            if entry.kind != 'examen_special' or not entry.projets:
                continue
            projects = [self.c.projects.get(project_id) for project_id in entry.projets]
            if any(project is None or project.statut != 'redige' for project in projects):
                continue
            modules = sorted({module_id for project in projects if project is not None for module_id in project.modules})
            if not modules or any(self.validation(m) not in ('valide', 'a_consolider') for m in modules):
                continue
            moments = [self.validated_on(m) for m in modules]
            due = max(moment for moment in moments if moment is not None) if any(moments) else None
            if due is None or due > self.t:
                continue
            if all(self.verdict(project_id).statut == 'valide' for project_id in entry.projets):
                continue
            found.append(Debt('examen_special', entry.id, None, due, (self.t - due).days, self.t - due > grace, True))
        found.sort(key=lambda debt: (debt.due, debt.target_id))
        self._debts = tuple(found)
        return self._debts

    # ---- projects and dossiers (§6.7) -------------------------------------------------------------

    def verdict(self, target: str) -> _Verdict:
        if target in self._verdicts:
            return self._verdicts[target]
        dossier = target.endswith('.DOSSIER')
        criteres: tuple = ()
        questions: tuple[str, ...] = ()
        controles: tuple[Part, ...] = ()
        if dossier:
            module = self.c.modules.get(module_of_id(target) or '')
            if module is not None and module.dossier is not None:
                criteres, questions = module.dossier.criteres, module.dossier.questions_orales
            mandatory_keys: tuple[str, ...] = ('documentation',)
            rubric_pass = rules.DOSSIER_PASS_PCT
            required = max(len(questions), rules.DOSSIER_DEFENSE_MIN_QUESTIONS) if questions else rules.DOSSIER_DEFENSE_MIN_QUESTIONS
        else:
            project = self.c.projects.get(target)
            if project is not None:
                criteres, questions, controles = project.criteres, project.questions_orales, project.controles
            mandatory_keys = ('documentation', 'reproductible')
            rubric_pass = rules.PROJECT_RUBRIC_PASS_PCT
            required = min(rules.DEFENSE_MIN_QUESTIONS, len(questions)) if questions else rules.DEFENSE_MIN_QUESTIONS
        updates = self.acc.project_updates.get(target, [])
        merged: dict[str, object] = {}
        for _ts, payload in updates:
            given = payload.get('controles')
            if isinstance(given, Mapping):
                merged.update({str(k): v for k, v in given.items()})
        control_status: dict[str, str] = {}
        for part in controles:
            raw = merged.get(part.id)
            if raw is None:
                control_status[part.id] = 'vide'
                continue
            try:
                result = grading.grade_part(part, normalize_raw(raw), seed=grading.part_seed(target, part.id))
                control_status[part.id] = result.status
            except Exception:
                control_status[part.id] = 'invalide'
        controles_ok = sum(1 for status in control_status.values() if status == 'correct')
        latest = updates[-1] if updates else None
        rendus = [(ts, payload) for ts, payload in updates if payload.get('statut') == 'rendu']
        rendu = rendus[-1] if rendus else None
        empreinte = str(rendu[1].get('empreinte')) if rendu is not None and rendu[1].get('empreinte') else None
        liens = tuple(str(x) for x in (latest[1].get('liens') or ())) if latest is not None else ()   # type: ignore[union-attr]
        note = str(latest[1].get('note', '')) if latest is not None else ''

        rubric = rubric_source = None
        rubric_pct: float | None = None
        mandatory_ok: bool | None = None
        defense_pct: float | None = None
        defense_source: str | None = None
        asked = 0
        auto_eval: float | None = None
        times: list[datetime] = []
        if rendu is not None:
            rendu_ts = rendu[0]
            for kind_name, store in (('correction', self.acc.rubrics), ('soutenance', self.acc.defenses)):
                for grading_ in store.get(target, []):
                    if grading_.empreinte != empreinte and grading_.ts >= rendu_ts:
                        self.warn(f'{kind_name} de {target} pour une autre empreinte ({grading_.empreinte}) '
                                      f'que le dernier rendu ({empreinte}) : ignorée')
            matching = [g for g in self.acc.rubrics.get(target, []) if g.empreinte == empreinte]
            rubric = _strongest(matching)
            if rubric is not None:
                rubric_pct, mandatory_ok = _project_rubric(rubric.grades, criteres, mandatory_keys)
                rubric_source = rubric.source
                times.append(rubric.ts)
            own = [g for g in matching if g.source == 'auto_evaluation']
            if own:
                auto_eval = _project_rubric(own[-1].grades, criteres, mandatory_keys)[0]
            defense = _strongest([g for g in self.acc.defenses.get(target, []) if g.empreinte == empreinte])
            if defense is not None:
                verdicts: dict[int, bool] = {}
                for _i, _p, index, ok in defense.grades:
                    if not questions or index < len(questions):
                        verdicts[index] = ok
                asked = len(verdicts)
                defense_pct = _share(sum(1 for ok in verdicts.values() if ok), asked)
                defense_source = defense.source
                times.append(defense.ts)

        reasons: list[str] = []
        statut = ''
        validated_on: datetime | None = None
        if latest is not None and (rendu is None or latest[0] > rendu[0] and latest[1].get('statut') == 'en_cours'):
            statut = 'en_cours'
        elif rendu is not None:
            failed: list[str] = []
            if controles and controles_ok < len(controles):
                wrong = ', '.join(pid for pid, status in control_status.items() if status != 'correct')
                failed.append(f'contrôles incorrects : {wrong}')
            if rubric_pct is not None and not _reached(rubric_pct, rubric_pass):
                failed.append(f'grille : {rubric_pct:.0f} % obtenus, {rubric_pass:.0f} % requis')
            if mandatory_ok is False:
                failed.append('critère obligatoire non satisfait (' + ', '.join(mandatory_keys) + ')')
            complete_defense = defense_pct is not None and asked >= required
            if defense_pct is not None and not complete_defense:
                # incomplete defence: failing already when even the missing questions could not lift it to 80 %
                answered_ok = defense_pct * asked / 100.0
                best = _share(answered_ok + (required - asked), required)
                if not _reached(best, rules.DEFENSE_PASS_PCT):
                    failed.append(f'soutenance : {answered_ok:.0f} réponse(s) satisfaisante(s) sur {asked}, '
                                  f'{rules.DEFENSE_PASS_PCT:.0f} % requis')
            if complete_defense and not _reached(defense_pct, rules.DEFENSE_PASS_PCT):
                failed.append(f'soutenance : {defense_pct:.0f} % obtenus, {rules.DEFENSE_PASS_PCT:.0f} % requis')
            if failed:
                statut, reasons = 'a_reprendre', failed
            elif rubric_pct is not None and complete_defense:
                statut = 'valide'
                validated_on = max(times) if times else rendu[0]
            else:
                statut = 'rendu'
                if rubric_pct is None:
                    reasons.append('correction (ia ou humain) attendue pour ce rendu')
                if defense_pct is None:
                    reasons.append('soutenance (ia ou humain) attendue pour ce rendu')
                elif asked < required:
                    reasons.append(f'soutenance incomplète : {asked} question(s) notée(s), {required} requises')
        verdict = _Verdict(
            statut=statut, controles=control_status, controles_ok=controles_ok, controles_total=len(controles),
            empreinte=empreinte, rubric_pct=rubric_pct, rubric_source=rubric_source, mandatory_ok=mandatory_ok,
            defense_pct=defense_pct, defense_source=defense_source, defense_questions=asked,
            defense_required=required, liens=liens, note=note, rendu_on=rendu[0] if rendu is not None else None,
            validated_on=validated_on, auto_evaluation_pct=auto_eval, reasons=tuple(reasons), started=bool(updates))
        self._verdicts[target] = verdict
        return verdict

    def project_opening(self, target: str) -> tuple[str, ...]:
        """Reasons why a project or dossier cannot be opened now (empty = may be opened)."""
        if target.endswith('.DOSSIER'):
            module_id = module_of_id(target) or ''
            module = self.c.modules.get(module_id)
            if module is None:
                return (f'module inconnu : {module_id}',)
            if module.evaluation != 'dossier':
                return (f"{module_id} est évalué par un examen, pas par un dossier",)
            reasons = list(self.lessons(module_id))
            if reasons:
                return tuple(reasons)
            if module.dossier is None:
                return (f'dossier absent du contenu : {module_id}',)
            reasons.extend(self._prerequisites_validated(module))
            reasons.extend(self._blocking_debts())
            missing = [chapter.id for chapter in module.chapitres if not self.compris(chapter.id)]
            if missing:
                reasons.append('chaque chapitre doit être compris avant le dossier : ' + ', '.join(missing))
            return tuple(reasons)
        project = self.c.projects.get(target)
        if project is None:
            return (f'projet inconnu : {target}',)
        if project.statut != 'redige':
            return (f'projet non encore rédigé : {target}',)
        reasons = []
        if project.type == 'examen_pratique':
            missing = [m for m in project.modules if self.validation(m) not in ('valide', 'a_consolider')]
            if missing:
                reasons.append('modules à valider avant cet examen pratique : ' + ', '.join(missing))
        else:
            for module_id in project.modules:
                if self.lessons(module_id):
                    reasons.append(f'leçons de {module_id} non ouvertes')
        return tuple(reasons)

    def project_opened_on(self, target: str) -> datetime | None:
        if self.project_opening(target):
            return None
        if target.endswith('.DOSSIER'):
            module_id = module_of_id(target) or ''
            moments = [self.lessons_open_since(module_id)]
            moments.extend(self.quiz_info(chapter.id)[1] for chapter in self.c.modules[module_id].chapitres)
        else:
            project = self.c.projects[target]
            if project.type == 'examen_pratique':
                moments = [self.validated_on(m) for m in project.modules]
            else:
                moments = [self.lessons_open_since(m) for m in project.modules]
        known = [moment for moment in moments if moment is not None]
        return max(known) if known else None

    # ---- gates (§6.3) -----------------------------------------------------------------------------

    def _prerequisites_validated(self, module: Module) -> list[str]:
        reasons: list[str] = []
        for prerequisite in module.prerequis:
            if prerequisite not in self.c.modules:
                reasons.append(f'prérequis inconnu : {prerequisite}')
            elif not self.recheck and not self.c.assessable(prerequisite):
                reasons.append(f'prérequis non encore rédigé : {prerequisite}')
            else:
                state = self.validation(prerequisite)
                if state == 'a_consolider':
                    reasons.append(f'prérequis à consolider : {prerequisite} (deux réévaluations échouées)')
                elif state == 'suspendu':
                    reasons.append(f'prérequis suspendu : {prerequisite} (examen complet à repasser)')
                elif state != 'valide':
                    reasons.append(f'prérequis non validé : {prerequisite}')
        return reasons

    def _blocking_debts(self) -> list[str]:
        return [f'dette bloquante : {describe_debt(debt)}' for debt in self.debts() if debt.blocking]

    def gate_reasons(self, key: str) -> tuple[str, ...]:
        """Reasons why `key` is closed at time t, store conditions excluded (empty tuple = open)."""
        try:
            kind = assessment_kind(key)
        except ValueError:
            kind = 'module' if is_id('module', key) else ''
        reasons: list[str] = []
        if kind in ATTEMPT_KINDS and self.acc.open_attempts():
            reasons.append(MSG_ATTEMPT_OPEN)
        if kind == 'module':
            reasons.extend(self.lessons(key))
        elif kind == 'diagnostic_initial':
            if key not in self.c.diagnostics and not self.recheck:
                reasons.append(f'diagnostic initial absent du contenu : {key}')
        elif kind == 'diagnostic_chapitre':
            reasons.extend(self._chapter_gate(key[:-5], quiz=False))
        elif kind == 'quiz':
            reasons.extend(self._chapter_gate(key[:-5], quiz=True))
        elif kind == 'examen':
            reasons.extend(self._exam_gate(key[:-5]))
        elif kind == 'reevaluation':
            reasons.extend(self._reeval_gate(key[:-7]))
        elif kind == 'cumulatif':
            reasons.extend(self._cumulative_gate(key))
        elif kind == 'rappel':
            if not self.recheck and not self._rappel_possible():
                reasons.append(f'rappel impossible : aucun item de quiz corrigé dans un chapitre compris depuis au '
                               f'moins {rules.RAPPEL_MIN_AGE_DAYS} jours')
        elif kind in ('dossier', 'projet'):
            if not self.verdict(key).started:
                reasons.extend(self.project_opening(key))
            elif kind == 'projet' and self.c.projects.get(key) is not None and self.c.projects[key].statut != 'redige':
                reasons.append(f'projet non encore rédigé : {key}')
        else:
            reasons.append(f'identifiant inconnu : {key}')
        return tuple(reasons)

    def _chapter_gate(self, chapter_id: str, *, quiz: bool) -> list[str]:
        try:
            chapter = self.c.chapter(chapter_id)
        except KeyError:
            return [f'chapitre inconnu : {chapter_id}']
        reasons = list(self.lessons(chapter.module_id))
        if reasons:
            return reasons
        if not quiz:
            if not chapter.diagnostic and not self.recheck:
                reasons.append(f'diagnostic absent du contenu : {chapter_id}')
            return reasons
        if chapter.quiz is None and not self.recheck:
            return [f'quiz absent du contenu : {chapter_id}']
        _failures, retry = self.quiz_retry(chapter_id)
        if retry is not None and self.t < retry and self.same_rules:
            reasons.append(f'nouvelle tentative du quiz possible à partir du {_fmt_dt(retry)}')
        if not self.recheck and chapter.quiz is not None and not self.quiz_bank_ok(chapter):
            reasons.append(f'banque épuisée : quiz {chapter_id} — contenu à compléter')
        return reasons

    def _exam_gate(self, module_id: str) -> list[str]:
        module = self.c.modules.get(module_id)
        if module is None:
            return [f'module inconnu : {module_id}']
        if module.evaluation != 'examen':
            return [f'{module_id} est évalué par un dossier, pas par un examen']
        if not self.recheck:
            if module.statut != 'redige':
                return [f'module non encore rédigé : {module_id}']
            if not self.c.assessable(module_id):
                return [f'contenu du module en cours de correction : {module_id}']
        if self.validation(module_id) in ('valide', 'a_consolider'):
            return ['module déjà validé : les réévaluations prennent le relais']
        reasons = self._prerequisites_validated(module)
        if not self.recheck:
            reasons.extend(self._blocking_debts())
        info = self.exam_info(module_id)
        if info.last is not None and info.last.decision == 'en_attente':
            reasons.append(f'correction en attente pour la tentative du {_fmt_dt(info.last.started_at)} : '
                           'colle la correction avant de repasser l\'examen')
        if info.cooldown_until is not None and self.t < info.cooldown_until and self.same_rules:
            reasons.append(f"nouvelle tentative de l'examen possible à partir du {_fmt_dt(info.cooldown_until)}")
        if self.recheck:
            # Re-check of a past attempt: remediation counts, banks and the exercise share of `pret`
            # depend on the item bank as it is today; only "every chapter compris" is re-checked.
            ready, compris, chapters, _unaided, _questions = self.pret(module_id)
            if info.any_started and compris < chapters and self.same_rules:
                reasons.append(f'module pas encore prêt : {compris}/{chapters} chapitres compris')
            return reasons
        for skill_id, (done, required) in info.remediation.items():
            if done < required:
                reasons.append(f'remédiation incomplète : {skill_id} ({done}/{required} exercices nouveaux '
                               'réussis sans aide)')
        for gap in self.exam_bank_gaps(module):
            reasons.append(f'banque épuisée : {gap} — contenu à compléter')
        ready, compris, chapters, unaided, questions = self.pret(module_id)
        if info.any_started and not ready:
            reasons.append(f'module pas encore prêt : {compris}/{chapters} chapitres compris, {unaided}/{questions} '
                           f'exercices réussis sans aide ({rules.READY_EXERCISE_SHARE:.0%} requis)'.replace('%', ' %'))
        return reasons

    def _reeval_gate(self, module_id: str) -> list[str]:
        module = self.c.modules.get(module_id)
        if module is None:
            return [f'module inconnu : {module_id}']
        if module.evaluation != 'examen':
            return [f"{module_id} n'a pas de réévaluation (module à dossier)"]
        chain = self.chain(module_id)
        if chain.suspended:
            return [f'{module_id} est suspendu : repasse l\'examen complet']
        if not chain.validated:
            return [f"{module_id} n'est pas validé : aucune réévaluation"]
        if chain.due is None:
            return ['aucune réévaluation prévue : les examens cumulatifs prennent le relais']
        reasons = self._awaiting_rubric(f'{module_id}.REEVAL')
        if self.t < chain.due and self.same_rules:
            reasons.append(f'réévaluation prévue le {_fmt_dt(chain.due)}')
        if not self.recheck and not self.reeval_bank_ok(module_id):
            reasons.append(f'banque épuisée : réévaluation de {module_id} — contenu à compléter')
        return reasons

    def _cumulative_gate(self, assessment_id: str) -> list[str]:
        if self.acc.enrolled_on is None:
            return ["inscription non enregistrée : la date des examens cumulatifs n'est pas connue"]
        k = cumulative_index(assessment_id)
        entry = next((e for e in self.cumulatives() if e[0] == k), None)
        if entry is not None and entry[2] == 'reussi':
            return ['examen cumulatif déjà réussi']
        # like a module exam: no new paper while the latest one awaits its rubric (a weak paper left
        # ungraded must not skip the 168 h retry of §5.5)
        reasons = self._awaiting_rubric(assessment_id)
        if self.same_rules:
            if entry is None or entry[2] == 'futur':
                return [f'examen cumulatif pas encore dû (prévu le {_fmt_day(cumulative_due(self.acc.enrolled_on, k))})']
            if entry[2] == 'saute':
                return ["examen cumulatif non dû : aucun module validé depuis l'examen cumulatif précédent"]
            retry = self.cumulative_retry(assessment_id)
            if retry is not None and self.t < retry:
                reasons.append(f'nouvelle tentative possible à partir du {_fmt_dt(retry)}')
        if not self.recheck and not self.cumulative_bank_ok():
            reasons.append(f'banque épuisée : {assessment_id} — contenu à compléter')
        return reasons

    def _awaiting_rubric(self, assessment_id: str) -> list[str]:
        records = [r for r in self.records_of(assessment_id) if r.decision != 'annule']
        if records and records[-1].decision == 'en_attente':
            return [f'correction en attente pour la tentative du {_fmt_dt(records[-1].started_at)} : '
                    "colle la correction avant de repasser l'épreuve"]
        return []

    def _rappel_possible(self) -> bool:
        age = timedelta(days=rules.RAPPEL_MIN_AGE_DAYS)
        states = self.item_states()
        for module in self.c.modules.values():
            for chapter in module.chapitres:
                compris, since, _records = self.quiz_info(chapter.id)
                if not compris or since is None or self.t - since < age or chapter.quiz is None:
                    continue
                if any(states.get(item.id) is not None and states[item.id].corrige for item in chapter.quiz.pool):
                    return True
        return False

    # ---- skills (§6.6) ----------------------------------------------------------------------------

    def skills(self) -> dict[str, SkillState]:
        if self._skills is not None:
            return self._skills
        known = {skill.id: skill for module in self.c.modules.values() for skill in module.competences}
        evidence: dict[str, list[tuple[datetime, int, int]]] = {}
        niveau: dict[str, int] = {}
        formative: dict[str, datetime] = {}
        for record in self.records():
            moment = record.submitted_at or record.started_at
            if record.kind in EVIDENCE_KINDS and record.conforme:
                counts: dict[str, tuple[int, int]] = {}
                for part in record.parts:
                    if not part.auto or not part.item_known:
                        continue
                    ok = part.status == 'correct'
                    for skill_id in dict.fromkeys(part.competences):
                        if skill_id not in known:
                            continue
                        c, n = counts.get(skill_id, (0, 0))
                        counts[skill_id] = (c + (1 if ok else 0), n + 1)
                        if ok:
                            niveau[skill_id] = max(niveau.get(skill_id, 0), part.niveau)
                for skill_id, (c, n) in counts.items():
                    if n >= rules.SKILL_MIN_PARTS:
                        evidence.setdefault(skill_id, []).append((moment, c, n))
            elif record.kind in FORMATIVE_EVIDENCE_KINDS and record.decision != 'annule':
                for part in record.parts:
                    if part.item_known:
                        for skill_id in part.competences:
                            if skill_id in known and (skill_id not in formative or formative[skill_id] < moment):
                                formative[skill_id] = moment
        for machine in self.acc.machines.values():
            if machine.item is None or not machine.try_times:
                continue
            for skill_id in _item_skills(machine.item):
                last = machine.try_times[-1]
                if skill_id in known and (skill_id not in formative or formative[skill_id] < last):
                    formative[skill_id] = last
        result: dict[str, SkillState] = {}
        for skill_id, skill in known.items():
            module = self.c.modules.get(skill.module_id)
            if module is not None and module.evaluation == 'dossier':
                if self.validation(module.id) == 'valide':
                    result[skill_id] = SkillState(skill_id, 'validee', None, None, 0, self.validated_on(module.id),
                                                  skill.module_id, skill.critique, 'dossier')
                elif skill_id in formative:
                    result[skill_id] = SkillState(skill_id, 'en_acquisition', None, None, 0, formative[skill_id],
                                                  skill.module_id, skill.critique, 'formative')
                else:
                    result[skill_id] = SkillState(skill_id, 'non_evaluee', None, None, 0, None,
                                                  skill.module_id, skill.critique, 'aucune')
                continue
            history = evidence.get(skill_id, [])
            if history:
                moment, c, n = history[-1]
                pct = 100.0 * c / n
                was_valid = any(100.0 * hc / hn >= rules.SKILL_VALID_PCT - _EPS for _m, hc, hn in history[:-1])
                if pct >= rules.SKILL_VALID_PCT - _EPS:
                    statut = 'validee'
                elif was_valid:
                    statut = 'regression'
                else:
                    statut = 'en_acquisition'
                result[skill_id] = SkillState(skill_id, statut, pct, (c, n), niveau.get(skill_id, 0), moment,   # type: ignore[arg-type]
                                              skill.module_id, skill.critique, 'sommative')
            elif skill_id in formative:
                result[skill_id] = SkillState(skill_id, 'en_acquisition', None, None, niveau.get(skill_id, 0),
                                              formative[skill_id], skill.module_id, skill.critique, 'formative')
            else:
                result[skill_id] = SkillState(skill_id, 'non_evaluee', None, None, niveau.get(skill_id, 0), None,
                                              skill.module_id, skill.critique, 'aucune')
        self._skills = result
        return result


# ---- record helpers -------------------------------------------------------------------------------

def _part_record(row: Mapping[str, object]) -> PartRecord:
    try:
        raw = normalize_raw(row.get('raw'))
    except ValueError:
        raw = None
    part_type = str(row.get('type', ''))
    competences = row.get('competences')
    status = str(row.get('status', 'vide'))
    auto = part_type != 'ouverte'
    points = _as_float(row.get('points'))
    awarded = min(points, max(0.0, _as_float(row.get('awarded')))) if auto else 0.0
    slot = row.get('slot_id')
    tag = row.get('error_tag')
    return PartRecord(
        item_id=str(row.get('item_id', '')), part_id=str(row.get('part', '')),
        slot_id=str(slot) if isinstance(slot, str) else None, type=part_type, points=points,
        niveau=_as_int(row.get('niveau'), 1),
        competences=tuple(str(s) for s in competences) if isinstance(competences, (list, tuple)) else (),
        auto=auto, status=status,   # type: ignore[arg-type]
        awarded=awarded, error_tag=str(tag) if isinstance(tag, str) and tag else None, raw=raw,
        key=str(row.get('cle', '')), frozen_status=status)


def _criteria_points(part: Part | None) -> tuple[float, ...]:
    if part is None:
        return ()
    return tuple(max(0.0, float(critere.points)) for critere in part.criteres)


def _retain(gradings: Sequence[_Grading], item_id: str, part_id: str,
            sources: Sequence[str]) -> tuple[_Grading, list[tuple[int, bool]]] | None:
    """The retained grading of one part: strongest source, latest within it (gradings are in ts order)."""
    best: tuple[_Grading, list[tuple[int, bool]]] | None = None
    for grading_ in gradings:
        if grading_.source not in sources:
            continue
        grades = [(index, ok) for g_item, g_part, index, ok in grading_.grades if g_item == item_id and g_part == part_id]
        if not grades:
            continue
        if best is None or _SOURCE_RANK.get(grading_.source, 0) >= _SOURCE_RANK.get(best[0].source, 0):
            best = (grading_, grades)
    return best


def _rubric_points(grades: Sequence[tuple[int, bool]], criteria: Sequence[float], points: float) -> float:
    verdicts: dict[int, bool] = {}
    for index, ok in grades:
        verdicts[index] = ok
    if criteria:
        total = sum(criteria)
        ok_points = sum(criteria[i] for i, ok in verdicts.items() if ok and 0 <= i < len(criteria))
    else:
        total = float(max(verdicts) + 1) if verdicts else 0.0
        ok_points = float(sum(1 for ok in verdicts.values() if ok))
    return points * ok_points / total if total > 0 else 0.0


def _strongest(gradings: Sequence[_Grading]) -> _Grading | None:
    best: _Grading | None = None
    for grading_ in gradings:
        if grading_.source not in COUNTING_SOURCES:
            continue
        if best is None or _SOURCE_RANK[grading_.source] >= _SOURCE_RANK[best.source]:
            best = grading_
    return best


def _project_rubric(grades: Sequence[tuple[str, str, int, bool]], criteres: Sequence, mandatory_keys: Sequence[str]) -> tuple[float | None, bool | None]:
    verdicts: dict[int, bool] = {}
    for _item, _part, index, ok in grades:
        if 0 <= index < len(criteres):
            verdicts[index] = ok
    if not criteres:
        return None, None
    total = sum(max(0.0, float(c.points)) for c in criteres)
    ok_points = sum(max(0.0, float(criteres[i].points)) for i, ok in verdicts.items() if ok)
    mandatory = all(verdicts.get(i, False) for i, c in enumerate(criteres) if c.cle in mandatory_keys)
    return _share(ok_points, total), mandatory


def _floor_ok(floor: Mapping[str, tuple[int, int]], threshold: float) -> bool:
    """Every own critical skill reaches the threshold; 0 part out of 0 is no evidence and fails."""
    return all(total > 0 and 100.0 * correct / total >= threshold - _EPS for correct, total in floor.values())


def _exam_decision(pct_auto: float | None, pct_total: float | None, pct_prerequis: float | None,
                   floor: Mapping[str, tuple[int, int]], awaiting: bool,
                   thresholds: tuple[float, float, float]) -> str:
    """§6.3 decision of a conforming, not cancelled module-exam attempt."""
    pass_pct, prereq_pct, floor_pct = thresholds
    prereq_ok = pct_prerequis is None or _reached(pct_prerequis, prereq_pct)
    if not _reached(pct_auto, pass_pct) or not prereq_ok or not _floor_ok(floor, floor_pct):
        return 'refuse'
    if awaiting:
        return 'en_attente'
    if _reached(min(pct_auto or 0.0, pct_total if pct_total is not None else 0.0), pass_pct):
        return 'valide'
    return 'refuse'


# =================================================================================================
# Final assembly
# =================================================================================================

def _ordered_events(events: Sequence[Event], acc: _Acc) -> list[tuple[Event, datetime]]:
    seen: set[str] = set()
    keyed: list[tuple[tuple[str, str], Event, datetime]] = []
    for event in events:
        if not isinstance(event, Event):
            acc.warn(f'objet ignoré : événement attendu, reçu {type(event).__name__}')
            continue
        if not isinstance(event.event_id, str) or event.event_id in seen:
            continue
        seen.add(event.event_id)
        try:
            moment = parse_ts(event.ts)
        except Exception:
            acc.warn(f'événement {event.event_id} ignoré : horodatage illisible {event.ts!r}')
            continue
        keyed.append(((event.ts, event.event_id), event, moment))
    keyed.sort(key=lambda entry: entry[0])
    return [(event, moment) for _key, event, moment in keyed]


def reduce(events: Sequence[Event], curriculum: Curriculum, now: datetime, *,
           complete: bool = True, durable: bool = True, writable: bool = True,
           content_hashes: Mapping[str, str] | None = None) -> AcademyState:
    """Derive the whole student state from the event log; pure, deterministic, no I/O.

    `complete`, `durable`, `writable` come from StoreStatus (§7.4) and close gates as in §6.3.
    `content_hashes` (extra, optional): assessment id -> current content.content_hash; when given, an
    attempt whose stored content_hash differs is flagged content_changed ("évaluée sur un contenu
    antérieur"); without it, an attempt is flagged when one of its items no longer exists."""
    moment = _aware(now)
    acc = _Acc(curriculum, content_hashes)

    def apply(event: Event, ts: datetime) -> None:
        try:
            _apply(acc, event, ts)
        except Exception as exc:
            acc.warn(f'événement ignoré ({event.kind} {event.event_id}) : {type(exc).__name__} {exc}')

    # An attempt's own drafts and hand-in are attached to it whatever their ts: two devices whose
    # clocks differ can stamp the hand-in before the start, and ignoring it would leave the attempt
    # open for good (its id is deterministic, so a second close is a duplicate). They wait for their
    # attempt_started and are applied right after it.
    waiting: dict[str, list[tuple[Event, datetime]]] = {}
    started = {event.event_id for event in events if isinstance(event, Event) and event.kind == 'attempt_started'}
    for event, ts in _ordered_events(events, acc):
        attempt_id = str(event.ref_id)
        if event.kind in ('answer_saved', 'attempt_submitted') and attempt_id not in acc.attempts and attempt_id in started:
            waiting.setdefault(attempt_id, []).append((event, ts))
            continue
        apply(event, ts)
        if event.kind == 'attempt_started' and event.event_id in waiting:
            for held, held_ts in waiting.pop(event.event_id):
                apply(held, held_ts)
    for held_events in waiting.values():
        for held, held_ts in held_events:
            apply(held, held_ts)
    view = _View(acc, moment, final=True)
    return _assemble(view, complete=complete, durable=durable, writable=writable)


def _assemble(view: _View, *, complete: bool, durable: bool, writable: bool) -> AcademyState:
    acc, c, t = view.acc, view.c, view.t
    records = view.records()
    open_attempts = acc.open_attempts()
    locked = bool(open_attempts)

    # Open attempt (the earliest started one; others are listed in other_open).
    open_attempt: OpenAttempt | None = None
    if open_attempts:
        first = min(open_attempts, key=lambda a: (a.started_at, a.attempt_id))
        if len(open_attempts) > 1:
            acc.warn('plusieurs épreuves ouvertes en même temps (deux appareils ?) : la plus ancienne est affichée')
        open_attempt = OpenAttempt(
            attempt_id=first.attempt_id, assessment_id=first.assessment_id, kind=first.kind, module_id=first.module_id,
            started_at=first.started_at, deadline=first.deadline, expired=t > first.deadline + _GRACE,
            last_saved=first.last_saved,
            paper=Paper(assessment_id=first.assessment_id, kind=first.kind, module_id=first.module_id,
                        attempt_no=first.attempt_no, items=first.paper, duree_min=first.duree_min,
                        content_hash=first.content_hash, scope=first.scope),
            drafts=dict(first.drafts), direct=first.direct, gate_ok=first.gate_ok, gate_reasons=first.gate_reasons,
            rules_version=first.rules_version, remaining_s=(first.deadline - t).total_seconds(),
            other_open=tuple(a.attempt_id for a in open_attempts if a is not first))

    skills = view.skills()

    def final_gate(key: str, reasons: Sequence[str], summative: bool) -> Gate:
        found = list(reasons)
        if locked and kind_of(key) not in ATTEMPT_KINDS and MSG_LOCKED not in found:
            found.insert(0, MSG_LOCKED)
        if summative:
            if not complete:
                found.append(MSG_INCOMPLETE)
            if not durable:
                found.append(MSG_NOT_DURABLE)
        if not writable:
            found.append(MSG_READ_ONLY)
        return Gate(ok=not found, reasons=tuple(found))

    def kind_of(key: str) -> str:
        try:
            return assessment_kind(key)
        except ValueError:
            return 'module'

    # Chapters
    chapters: dict[str, ChapterState] = {}
    for module in c.modules.values():
        validation = view.validation(module.id)
        for chapter in module.chapitres:
            chapters[chapter.id] = _chapter_state(view, module, chapter, validation, skills)

    # Exercises
    exercises: dict[str, ExerciseState] = {}
    for module in c.modules.values():
        if module.statut != 'redige':
            continue
        for chapter in module.chapitres:
            for item in chapter.exercices:
                exercises[item.id] = _exercise_state(view, acc.machines.get(item.id), item.id, item, locked, writable)
    for item_id, machine in acc.machines.items():
        if item_id not in exercises:
            exercises[item_id] = _exercise_state(view, machine, item_id, machine.item, locked, writable)

    # Modules
    time_by_module: dict[str, int] = {}
    for _day, _activity, module_id, seconds, _source in acc.time_log:
        if module_id:
            time_by_module[module_id] = time_by_module.get(module_id, 0) + seconds
    modules: dict[str, ModuleState] = {}
    for module in c.modules.values():
        modules[module.id] = _module_state(view, module, time_by_module.get(module.id, 0))

    # Gates
    gates: dict[str, Gate] = {}
    for module in c.modules.values():
        gates[module.id] = final_gate(module.id, view.gate_reasons(module.id), False)
        for chapter in module.chapitres:
            gates[f'{chapter.id}.DIAG'] = final_gate(f'{chapter.id}.DIAG', view.gate_reasons(f'{chapter.id}.DIAG'), False)
            gates[f'{chapter.id}.QUIZ'] = final_gate(f'{chapter.id}.QUIZ', view.gate_reasons(f'{chapter.id}.QUIZ'), True)
        if module.evaluation == 'examen':
            gates[f'{module.id}.EXAM'] = final_gate(f'{module.id}.EXAM', view.gate_reasons(f'{module.id}.EXAM'), True)
            gates[f'{module.id}.REEVAL'] = final_gate(f'{module.id}.REEVAL', view.gate_reasons(f'{module.id}.REEVAL'), True)
        else:
            # a dossier validates its module: summative (DECISIONS 4), like an exam
            gates[f'{module.id}.DOSSIER'] = final_gate(f'{module.id}.DOSSIER', view.gate_reasons(f'{module.id}.DOSSIER'), True)
    for k, _due, _status in view.cumulatives():
        key = cumulative_id(k)
        gates[key] = final_gate(key, view.gate_reasons(key), True)
    gates['RAPPEL'] = final_gate('RAPPEL', view.gate_reasons('RAPPEL'), False)
    for diagnostic_id in c.diagnostics:
        gates[diagnostic_id] = final_gate(diagnostic_id, view.gate_reasons(diagnostic_id), False)
    for project_id, project in c.projects.items():
        # practical exams (EXA-S1, EXA-A1) are exams: summative store conditions (DECISIONS 4)
        gates[project_id] = final_gate(project_id, view.gate_reasons(project_id), project.type == 'examen_pratique')

    # Projects and dossiers
    projects: dict[str, ProjectState] = {}
    for project_id, project in c.projects.items():
        projects[project_id] = _project_state(view, project_id, project.type, None)
    for module in c.modules.values():
        if module.evaluation == 'dossier':
            target = f'{module.id}.DOSSIER'
            projects[target] = _project_state(view, target, 'dossier', module.id)
    for target in acc.project_updates:
        if target not in projects:
            acc.warn(f'projet ou dossier inconnu dans le contenu actuel : {target}')

    return AcademyState(
        complete=complete, durable=durable, writable=writable, enrolled_on=acc.enrolled_on,
        modules=modules, chapters=chapters, skills=skills, exercises=exercises, items=dict(view.item_states()),
        attempts=tuple(records), open_attempt=open_attempt, gates=gates, debts=view.debts(),
        errors=_errors(view, records), projects=projects, diagnostics=_diagnostics(view, records),
        time_log=tuple(acc.time_log), tutor_notes=tuple(acc.tutor_notes), warnings=acc.warnings(),
        now=t, mode_hebdo=acc.mode_hebdo, week_modes=dict(acc.week_modes), disputes=tuple(acc.disputes))


def _chapter_state(view: _View, module: Module, chapter: Chapter, validation: str | None,
                   skills: Mapping[str, SkillState]) -> ChapterState:
    acc = view.acc
    lesson = chapter.lesson
    sections_total = len(lesson.sections) if lesson is not None else 0
    sections_read = sum(1 for section in lesson.sections if section.id in acc.sections) if lesson is not None else 0
    checkpoints = lesson.checkpoints if lesson is not None else ()
    answered = correct = 0
    for checkpoint in checkpoints:
        statuses = [status for _ts, status in acc.checkpoints.get(checkpoint.id, [])]
        if any(status in ('correct', 'incorrect') for status in statuses):
            answered += 1
        if 'correct' in statuses:
            correct += 1
    etudie = lesson is not None and sections_total > 0 and sections_read == sections_total and answered == len(checkpoints)
    compris, since, quiz_records = view.quiz_info(chapter.id)
    conforming = [r for r in quiz_records if r.decision in ('reussi', 'echoue')]
    failures, retry = view.quiz_retry(chapter.id)
    rework = tuple(skill_id for skill_id in chapter.competences
                   if skill_id in skills and skills[skill_id].evidence == 'sommative'
                   and skills[skill_id].statut in ('en_acquisition', 'regression'))
    quiz_regressed = (bool(conforming) and conforming[-1].decision == 'echoue'
                      and any(r.decision == 'reussi' for r in conforming[:-1]))
    if module.evaluation == 'dossier':
        valide = validation == 'valide'
    else:
        valide = validation in ('valide', 'a_consolider') and all(
            skills.get(skill_id) is not None and skills[skill_id].statut == 'validee' for skill_id in chapter.competences)
    diagnostics = [r for r in view.records_of(f'{chapter.id}.DIAG') if r.decision != 'annule']
    if valide:
        statut = 'valide'
    elif compris:
        statut = 'compris'
    elif etudie:
        statut = 'etudie'
    elif chapter.id in acc.learning_chapters:
        statut = 'en_cours'
    else:
        statut = 'non_commence'
    return ChapterState(
        chapter_id=chapter.id, etudie=etudie, compris=compris, valide=valide,
        a_retravailler=bool(rework) or quiz_regressed, statut=statut,   # type: ignore[arg-type]
        sections_read=sections_read, sections_total=sections_total, checkpoints_ok=answered,
        checkpoints_total=len(checkpoints), quiz_last_pct=conforming[-1].pct_auto if conforming else None,
        quiz_attempts=len(quiz_records), quiz_failures=failures,
        quiz_retry_at=retry if retry is not None and view.t < retry else None,
        diagnostic_pct=diagnostics[-1].pct_auto if diagnostics else None, module_id=module.id,
        checkpoints_correct=correct, compris_since=since, skills_to_rework=rework)


def _exercise_state(view: _View, machine: _Machine | None, item_id: str, item: Item | None,
                    locked: bool, writable: bool) -> ExerciseState:
    module_id = (item.module_id if item is not None else None) or module_of_id(item_id)
    chapter_id = (item.chapter_id if item is not None else None) or chapter_of_id(item_id)
    question_id = item.question_id if item is not None else _question_of(item_id)
    hint_total = len(item.indices) if item is not None else 0
    base_ok = (item is not None and item.usage == 'exercice' and module_id is not None
               and not view.lessons(module_id) and not locked and writable)
    if machine is None or not machine.cycles and machine.solution_at is None and not machine.pending_hints:
        return ExerciseState(item_id, question_id, 0, 0, machine.pending_hints if machine else 0, False, False,
                             'non_tente', base_ok, False, False, False, None, module_id, chapter_id,
                             item is not None, 0, hint_total, None, None, None, ())
    cycle = machine.open_cycle
    last = machine.cycles[-1] if machine.cycles else None
    closed = [c for c in machine.cycles if c.outcome is not None]
    successes = [c.outcome for c in closed if c.outcome in SUCCESS_OUTCOMES]
    if successes:
        outcome = best_outcome(o for o in successes if o is not None)
    elif cycle is not None:
        outcome = 'en_cours'
    elif closed:
        outcome = 'echoue'
    else:
        outcome = 'non_tente'
    retry = machine.retry_at if machine.retry_at is not None and cycle is None and view.t < machine.retry_at else None
    current = cycle if cycle is not None else last
    hints = cycle.hints if cycle is not None else (machine.pending_hints or (last.hints if last is not None else 0))
    can_hint = base_ok and cycle is not None and cycle.tries >= 1 and cycle.hints < hint_total
    # Inside an open cycle only the cycle's own rule applies (revealing closes it as echoue); with no
    # open cycle the solution may be shown again after a success or once it has been revealed.
    if cycle is not None:
        can_solution = base_ok and cycle.wrong >= rules.SOLUTION_MIN_WRONG and cycle.hints >= hint_total
    else:
        can_solution = base_ok and (bool(successes) or machine.solution_at is not None)
    can_abandon = base_ok and cycle is not None and cycle.wrong >= rules.ABANDON_MIN_TRIES and cycle.hints >= hint_total \
        and (view.t - cycle.started_at).total_seconds() >= rules.ABANDON_MIN_S
    return ExerciseState(
        item_id=item_id, question_id=question_id, cycle=len(machine.cycles), tries=current.tries if current else 0,
        hints_revealed=hints, solution_revealed=machine.solution_at is not None, cycle_open=cycle is not None,
        outcome=outcome,   # type: ignore[arg-type]
        can_answer=base_ok and retry is None, can_reveal_hint=can_hint, can_reveal_solution=can_solution,
        can_abandon=can_abandon, retry_at=retry, module_id=module_id, chapter_id=chapter_id, known=item is not None,
        wrong_tries=current.wrong if current else 0, hints_total=hint_total,
        cycle_started_at=current.started_at if current else None, first_try_at=machine.first_try(),
        last_try_at=machine.try_times[-1] if machine.try_times else None,
        cycles=tuple((c.number, c.started_at, c.outcome) for c in closed if c.outcome is not None))


def _module_state(view: _View, module: Module, time_s: int) -> ModuleState:
    acc = view.acc
    module_id = module.id
    lessons_open = not view.lessons(module_id)
    ready, compris, chapters, unaided, questions = view.pret(module_id)
    open_exam = any(a.assessment_id == f'{module_id}.EXAM' for a in acc.open_attempts())
    learning = module_id in acc.learning_modules
    if module.evaluation == 'examen':
        chain = view.chain(module_id)
        info = view.exam_info(module_id)
        validation = view.validation(module_id)
        cooldown = info.cooldown_until if info.cooldown_until is not None and view.t < info.cooldown_until else None
        remediation_complete = all(done >= required for done, required in info.remediation.values())
        last = info.last
        if not view.c.assessable(module_id):
            statut = 'fiche'
        elif open_exam:
            statut = 'en_examen'
        elif validation == 'suspendu':
            statut = 'suspendu'
        elif validation == 'a_consolider':
            statut = 'a_consolider'
        elif validation == 'valide':
            statut = 'valide'
        elif last is not None and last.decision == 'en_attente':
            statut = 'correction_en_attente'
        elif last is not None and last.decision in ('refuse', 'non_conforme') and (cooldown is not None or not remediation_complete):
            statut = 'refuse'
        elif ready and lessons_open:
            statut = 'pret'
        elif learning or info.records:
            statut = 'en_cours'
        elif lessons_open:
            statut = 'disponible'
        else:
            statut = 'verrouille'
        reevals = [r for r in view.records_of(f'{module_id}.REEVAL') if r.decision != 'annule']
        return ModuleState(
            module_id=module_id, evaluation=module.evaluation, statut=statut, lessons_open=lessons_open,
            chapters_compris=compris, chapters_total=chapters, exercises_unaided=unaided, exercises_total=questions,
            exam_attempts=len(info.records), failures_since_valid=info.failures,
            direct_exam_available=view.c.assessable(module_id) and not info.any_started, last_exam=last,
            validated_on=chain.validated_at,
            validated_rules_version=chain.validating.rules_version if chain.validating is not None else None,
            confirmations=chain.confirmations if chain.validated else 0,
            reeval_failures=chain.failures if (chain.validated or chain.suspended) else 0,
            reeval_due=chain.due if chain.validated else None, cooldown_until=cooldown,
            remediation=dict(info.remediation), time_s=time_s, pret=ready, remediation_complete=remediation_complete,
            exhausted_skills=tuple(s for s, (_d, required) in info.remediation.items() if required == 0),
            lessons_open_since=view.lessons_open_since(module_id), ever_validated=bool(chain.validations),
            validating_attempt=chain.validating.attempt_id if chain.validating is not None else None,
            last_reeval=reevals[-1] if reevals else None)
    verdict = view.verdict(f'{module_id}.DOSSIER')
    if not view.c.assessable(module_id):
        statut = 'fiche'
    elif verdict.statut == 'valide':
        statut = 'valide'
    elif verdict.statut == 'rendu':
        statut = 'correction_en_attente'
    elif ready and lessons_open:
        statut = 'pret'
    elif learning:
        statut = 'en_cours'
    elif lessons_open:
        statut = 'disponible'
    else:
        statut = 'verrouille'
    return ModuleState(
        module_id=module_id, evaluation=module.evaluation, statut=statut, lessons_open=lessons_open,
        chapters_compris=compris, chapters_total=chapters, exercises_unaided=unaided, exercises_total=questions,
        exam_attempts=0, failures_since_valid=0, direct_exam_available=False, last_exam=None,
        validated_on=verdict.validated_on, validated_rules_version=None, confirmations=0, reeval_failures=0,
        reeval_due=None, cooldown_until=None, remediation={}, time_s=time_s, pret=ready,
        lessons_open_since=view.lessons_open_since(module_id), ever_validated=verdict.validated_on is not None)


def _project_state(view: _View, target: str, kind: str, module_id: str | None) -> ProjectState:
    verdict = view.verdict(target)
    if verdict.started and verdict.statut:
        statut = verdict.statut
    else:
        statut = 'verrouille' if view.project_opening(target) else 'ouvert'
    return ProjectState(
        project_id=target, statut=statut,   # type: ignore[arg-type]
        opened_on=view.project_opened_on(target), controles_ok=verdict.controles_ok,
        controles_total=verdict.controles_total, empreinte=verdict.empreinte, rubric_pct=verdict.rubric_pct,
        rubric_source=verdict.rubric_source, mandatory_ok=verdict.mandatory_ok, defense_pct=verdict.defense_pct,
        defense_source=verdict.defense_source, liens=verdict.liens, kind=kind, module_id=module_id,
        rendu_on=verdict.rendu_on, validated_on=verdict.validated_on, auto_evaluation_pct=verdict.auto_evaluation_pct,
        defense_questions=verdict.defense_questions, defense_required=verdict.defense_required,
        controles=dict(verdict.controles), reasons=verdict.reasons, note=verdict.note)


def _errors(view: _View, records: Sequence[AttemptRecord]) -> dict[str, ErrorStat]:
    occurrences: dict[str, list[tuple[datetime, Mapping[str, str], tuple[str, ...]]]] = {}
    for ts, tag, item_id, reponse, skills in view.acc.exercise_errors:
        example = {'item_id': item_id, 'part': '', 'reponse': reponse, 'date': ts.isoformat(), 'source': 'exercice'}
        occurrences.setdefault(tag, []).append((ts, example, skills))
    for record in records:
        if record.decision == 'annule':
            continue
        moment = record.submitted_at or record.started_at
        for part in record.parts:
            if part.error_tag and part.status != 'correct':
                example = {'item_id': part.item_id, 'part': part.part_id,
                           'reponse': _answer_text(_known_item(view.acc.c, part.item_id), part.part_id, part.raw),
                           'date': moment.isoformat(), 'source': record.kind}
                skills = part.competences if part.item_known else ()
                occurrences.setdefault(part.error_tag, []).append((moment, example, skills))
    window = timedelta(days=rules.RECURRING_ERROR_WINDOW_DAYS)
    result: dict[str, ErrorStat] = {}
    for tag, found in sorted(occurrences.items()):
        found.sort(key=lambda entry: entry[0])
        skills: list[str] = []
        for _ts, _example, part_skills in found:
            for skill_id in part_skills:
                if skill_id not in skills:
                    skills.append(skill_id)
        moments = tuple(entry[0] for entry in found)
        examples = tuple(entry[1] for entry in reversed(found[-rules.ERROR_EXAMPLES_MAX:]))
        recent = sum(1 for moment in moments if view.t - window <= moment <= view.t)
        result[tag] = ErrorStat(tag, len(found), moments[-1], tuple(skills), examples, recent, moments)
    return result


def _diagnostics(view: _View, records: Sequence[AttemptRecord]) -> dict[str, DiagnosticState]:
    result: dict[str, DiagnosticState] = {}
    ids = list(view.c.diagnostics)
    for record in records:
        if record.kind == 'diagnostic_initial' and record.assessment_id not in ids:
            ids.append(record.assessment_id)
    for diagnostic_id in ids:
        found = [r for r in view.records_of(diagnostic_id) if r.decision != 'annule']
        diagnostic = view.c.diagnostics.get(diagnostic_id)
        if not found:
            total = len(diagnostic.items) if diagnostic is not None else 0
            result[diagnostic_id] = DiagnosticState(diagnostic_id, False, 0, total, None, {}, {})
            continue
        record = found[-1]
        paper_items = [entry.item_id for entry in record.paper] or list(dict.fromkeys(p.item_id for p in record.parts))
        by_item: dict[str, list[str]] = {}
        for part in record.parts:
            by_item.setdefault(part.item_id, []).append(part.status)
        answered = sum(1 for item_id in paper_items
                       if by_item.get(item_id) and all(s not in ('vide', 'invalide') for s in by_item[item_id]))
        total = len(paper_items)
        by_skill: dict[str, tuple[int, int]] = {}
        by_module_counts: dict[str, tuple[int, int]] = {}
        for part in record.parts:
            if not part.auto:
                continue
            ok = 1 if part.status == 'correct' else 0
            for skill_id in dict.fromkeys(part.competences):
                c, n = by_skill.get(skill_id, (0, 0))
                by_skill[skill_id] = (c + ok, n + 1)
            for owner in dict.fromkeys(m for m in (module_of_id(s) for s in part.competences) if m):
                c, n = by_module_counts.get(owner, (0, 0))
                by_module_counts[owner] = (c + ok, n + 1)
        by_module = {owner: 100.0 * c / n for owner, (c, n) in by_module_counts.items() if n}
        result[diagnostic_id] = DiagnosticState(
            diagnostic_id, total > 0 and answered == total, answered, total, record.pct_auto, by_module, by_skill,
            record.attempt_id, record.submitted_at)
    return result


__all__ = [
    'ATTEMPT_KINDS', 'AcademyState', 'AttemptRecord', 'COUNTING_SOURCES', 'CHAPTER_STATUSES', 'ChapterState',
    'Debt', 'Decision', 'DiagnosticState', 'EVIDENCE_KINDS', 'ErrorStat', 'ExerciseState', 'FAILED_DECISIONS',
    'FORMATIVE_EVIDENCE_KINDS', 'Gate', 'INFORMATIVE_KINDS', 'ItemState', 'MODULE_STATUSES', 'MSG_ATTEMPT_OPEN',
    'MSG_CONTENT_CHANGED', 'MSG_INCOMPLETE', 'MSG_LOCKED', 'MSG_NOT_DURABLE', 'MSG_READ_ONLY', 'ModuleState',
    'OUTCOMES', 'OpenAttempt', 'Outcome', 'PASSING_DECISIONS', 'PROJECT_STATUSES', 'Paper', 'PaperItem',
    'PartRecord', 'ProjectState', 'SKILL_STATUSES', 'SUCCESS_OUTCOMES', 'SUMMATIVE_KINDS', 'SkillState',
    'assessment_kind', 'best_outcome', 'cumulative_due', 'cumulative_groups', 'cumulative_id', 'cumulative_index',
    'cumulative_possible', 'cumulative_scope', 'describe_debt', 'eligible_items', 'exam_bank_gaps', 'is_eligible',
    'is_question_slot', 'item_state', 'notions_a_reviser', 'outcome_rank', 'quiz_paper_possible', 'quiz_possible',
    'rappel_candidates', 'reduce', 'reeval_possible', 'reeval_priority_skills', 'remediation_items',
    'slot_candidates', 'week_mode',
]
