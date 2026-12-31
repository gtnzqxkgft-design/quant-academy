from __future__ import annotations

# Every threshold, interval and quota of Quant Academy (SPEC §6.1): the only place where numbers
# live. Changing a number that decides an assessment means changing this file and bumping
# RULES_VERSION, which is stored in every attempt_started and attempt_submitted event. A decision
# `valide` reached under an earlier version is never withdrawn by a change of rules (§6.1). The
# calendar and rhythm constants (second block: months, phases, tracks, weekly hours) decide no
# assessment: the merged curriculum (DECISIONS.md item 6) changed them without a new RULES_VERSION.
#
# The first block is §6.1 verbatim. The second block gathers the other numbers that the spec states
# elsewhere (§2.2, §3, §5, §6, §7, §8, §11.3), so that no engine, store, linter or UI module has to
# hard-code them.

RULES_VERSION = 2
# Module exam (PROJET §5)
MODULE_PASS_PCT = 85.0                  # min(pct_auto, pct_total)
PREREQ_PASS_PCT = 80.0                  # pct_prerequis: share of prerequisite parts answered correctly
PREREQ_MIN_PARTS = 5                    # auto parts tagged with prerequis_critiques in every exam (C150)
CRITICAL_SKILL_FLOOR_PCT = 75.0         # each own critical skill: share of its parts correct
CRITICAL_SKILL_MIN_PARTS = 4            # auto parts per own critical skill in every exam (C150)
SKILL_VALID_PCT = 75.0                  # skill status from summative evidence (count of parts)
SKILL_MIN_PARTS = 2                     # parts of one attempt needed to judge a skill; every own skill has >= 2 exam parts
EXAM_QUESTIONS, EXAM_PROBLEMS = 10, 3
EXAM_QUESTION_POINTS, EXAM_PROBLEM_POINTS = 4, 20
EXAM_QUESTION_LEVELS = {1: 3, 2: 4, 3: 3}
EXAM_PROBLEM_LEVELS = {3: 2, 4: 1}
EXAM_MIN_VARIANTS = 3
EXAM_MIN_ITEMS_PER_SLOT = 6             # variants x value sets
EXAM_MAX_OPEN_POINTS = 20
EXAM_MAX_QCM_POINTS = 20
EXAM_COOLDOWN_H = (48, 168)             # after the first failure, after later ones
REMEDIATION_ITEMS_PER_SKILL = 3
# Chapter quiz
QUIZ_QUESTIONS = 8
QUIZ_PASS_PCT = 80.0                    # 7 of 8
QUIZ_MAX_QCM = 3
QUIZ_MIN_LEVEL2 = 3
QUIZ_POOL_MIN_QUESTIONS, QUIZ_POOL_MIN_ITEMS = 12, 20
QUIZ_POOL_MIN_NON_QCM, QUIZ_POOL_MIN_LEVEL2_QUESTIONS = 6, 5
QUIZ_COOLDOWN_H = (24, 72)              # after the first failure, after later consecutive ones
# Exercises
EXERCISES_PER_MODULE = 30
EXERCISE_LEVEL_MIN = {1: 6, 2: 10, 3: 8, 4: 4}
EXERCISES_PER_CHAPTER_MIN = 4
LEVEL4_PER_CHAPTER_MIN = 1
EXERCISE_ITEMS_PER_SKILL_MIN = 6        # items (value sets counted) per own skill: two remediations
READY_EXERCISE_SHARE = 0.60
EXERCISE_MAX_TRIES_UNAIDED = 3          # 1 for qcm and qcm_multi
SOLUTION_MIN_WRONG = 2
ABANDON_MIN_TRIES, ABANDON_MIN_S = 1, 300
EXERCISE_RETRY_AFTER_FAIL_H = 72
# Delayed re-evaluation and cumulative exams
REEVAL_OFFSETS_DAYS = (21, 63)
REEVAL_QUESTIONS, REEVAL_DURATION_MIN, REEVAL_RETRY_H = 6, 20, 72
REEVAL_PASS_PCT = 80.0                  # 5 of 6
REEVAL_FAILS_TO_CONSOLIDATE, REEVAL_FAILS_TO_SUSPEND = 2, 3   # consecutive failures
CUMULATIVE_PERIOD_DAYS = 91
CUMULATIVE_QUESTIONS, CUMULATIVE_PROBLEMS, CUMULATIVE_DURATION_MIN = 20, 2, 90
CUMULATIVE_RECENT_QUESTIONS = 12
CUMULATIVE_QUESTION_POINTS, CUMULATIVE_RETRY_H = 3, 168
CUMULATIVE_PASS_PCT = 80.0
CUMULATIVE_MODULE_FLOOR_PCT = 60.0      # weaker module: a re-evaluation becomes due within 72 h
OVERDUE_BLOCK_DAYS = 14                 # re-evaluation or cumulative
SPECIAL_EXAM_GRACE_DAYS = 30            # special exam due and not validated
# Projects, dossiers, defences
PROJECT_RUBRIC_PASS_PCT = 80.0
DOSSIER_PASS_PCT = 80.0
DEFENSE_PASS_PCT = 80.0
DEFENSE_MIN_QUESTIONS = 3               # projects; dossiers: 5
# Formative
CHAPTER_DIAGNOSTIC_DURATION_MIN = 10
RAPPEL_QUESTIONS, RAPPEL_DURATION_MIN, RAPPEL_MIN_AGE_DAYS = 5, 10, 7
# Platform
DEADLINE_GRACE_S = 120
COUNTDOWN_REFRESH_S = 30
SYNC_INTERVAL_S, REMOTE_BREAKER_S = 600, 600
SYNC_OVERLAP_ROWS = 600                 # incremental pulls re-read the last 600 seq values (§7.3);
                                        # >= PUSH_CHUNK_ROWS: one push statement draws up to 500 seq values
TIME_GAP_CAP_S, TIME_FLUSH_S = 600, 300
WEEKLY_HOURS = {'maths': 6.5, 'physique': 7.5, 'python': 3.5, 'finance': 3.75, 'quant': 2.0,
                'lecture': 1.75}        # reference week of 25 h (REFERENCE_WEEKLY_HOURS), research report 04 §10.2
MONTHLY_HOURS_BUDGET = 25 * 46 / 12     # 95.83 h: monthly_hours_budget(REFERENCE_WEEKLY_HOURS), E017
RECURRING_ERROR_MIN, RECURRING_ERROR_WINDOW_DAYS = 3, 30
MAX_ANSWER_CHARS, MAX_EVENT_BYTES = 200, 65536
EVAL_BIT_BUDGET = 4096
EQUIV_POINTS, EQUIV_MIN_VALID, EQUIV_MAX_DRAWS = 12, 6, 60


# ---------------------------------------------------------------------------------------------
# Numbers stated elsewhere in the spec (additions to the §6.1 listing; same values as the spec text)
# ---------------------------------------------------------------------------------------------

# Calendar, rhythm and tracks (§2.2, §9.6; merged curriculum: DECISIONS.md item 6, research report 04)
# The months of the fiches (mois_debut, mois_fin) come from the reference plan: every module and
# project, REFERENCE_WEEKLY_HOURS a week, EFFECTIVE_WEEKS_PER_YEAR weeks a year, each item spread at
# a constant rate over consecutive months, prerequisites first (E014), at most MONTHLY_HOURS_BUDGET a
# month (E017). The app recomputes the months for the rhythm the student chooses.
WEEK_MODES = (15, 20, 25, 30)           # weekly objectives offered at the first opening (V2.md §8)
WEEKLY_HOURS_MIN, WEEKLY_HOURS_MAX = 10, 30   # a free weekly objective stays within these bounds
REFERENCE_WEEKLY_HOURS = 25             # rhythm of the reference plan (months of the fiches)
EFFECTIVE_WEEKS_PER_YEAR = 46           # 52 weeks minus rest weeks; light weeks are inside the 46
CURRICULUM_MONTHS = 76                  # last month of the reference plan (every module and project)
PHASES = {1: 'Décollage', 2: 'Niveau L1', 3: 'Niveau L2', 4: 'Niveau L3 et recherche',
          5: 'Spécialisation', 6: 'Projets de synthèse et carrière'}   # hundreds digit of a module id
TRACKS = ('maths', 'physique', 'python', 'finance', 'quant', 'lecture')
DEPARTMENT_TRACKS = {'MATH': 'maths', 'PROB': 'maths', 'INFO': 'python', 'FIN': 'finance',
                     'PORT': 'finance', 'HF': 'finance', 'QUANT': 'quant', 'REC': 'quant',
                     'PRO': 'lecture', 'PHYS': 'physique', 'IA': 'python', 'LOG': 'lecture',
                     'CULT': 'lecture'}
PROJECT_TRACK = 'quant'                 # track of a project file without `piste` (finance projects)
INITIAL_DIAGNOSTICS_HOURS = 2.5         # counted in month 1 by the monthly budget (E017)
INITIAL_DIAGNOSTICS = ('DIAG-MATH', 'DIAG-PY', 'DIAG-FIN', 'DIAG-PROBA', 'DIAG-ANAFIN')  # "x/5 domaines"
SESSION_MINUTES = 120                   # default length of planner.session_plan
# The first version's week (PROJET §6), still used by the Streamlit screens and engine/planner.py:
# 12 h (or 10 h when the master is busy) over the five original tracks; no physics day.
V1_WEEK_MODES = (12, 10)                # weekly hours; mode 10 shortens Friday and Saturday by 1 h each
V1_WEEKLY_HOURS = {'maths': 3.5, 'physique': 0.0, 'python': 2.5, 'finance': 3.0, 'quant': 2.0,
                   'lecture': 1.0}
WEEK_MODE_10_CUT_H = 1                  # hours removed on Friday and on Saturday in the 10-hour mode


def monthly_hours_budget(weekly_hours: float) -> float:
    """Hours available in one calendar month at `weekly_hours` a week: weekly × 46 / 12 (57.5 h at
    15 h, 95.83 h at 25 h, 115 h at 30 h). ValueError outside WEEKLY_HOURS_MIN..WEEKLY_HOURS_MAX."""
    if not WEEKLY_HOURS_MIN <= weekly_hours <= WEEKLY_HOURS_MAX:
        raise ValueError(f'objectif hebdomadaire {weekly_hours} h hors de {WEEKLY_HOURS_MIN} à {WEEKLY_HOURS_MAX} h')
    return weekly_hours * EFFECTIVE_WEEKS_PER_YEAR / 12


def phase_of(module_id: str) -> int:
    """Phase of a module: the hundreds digit of its number (MATH-204 -> 2)."""
    return int(module_id.split('-')[1][0])

# Fiche and lesson minima (§3.2, §3.3, §11.3 C101/C110/C120)
MODULE_MIN_OBJECTIVES = 3
MODULE_MIN_THEORY = 2
MODULE_MIN_DEMONSTRATIONS = 1           # MATH and PROB modules only
MODULE_MIN_SKILLS = 3
MODULE_MIN_REFERENCES = 1
CRITICAL_SKILLS_MIN, CRITICAL_SKILLS_MAX = 1, 5   # own critical skills of an examen module
CHAPTER_MIN_OBJECTIVES = 2
LESSON_MIN_SECTIONS = 2
LESSON_MIN_DEFINITIONS = 1
LESSON_MIN_PROPERTIES = 1
LESSON_MIN_EXAMPLES = 2
LESSON_MIN_FINANCE = 1
LESSON_MIN_PYTHON = 1
LESSON_MIN_CHECKPOINTS = 2
CHAPTER_DIAGNOSTIC_MIN_QUESTIONS = 3

# Question files (§3.4, §11.2)
ITEM_POINTS = 1.0                       # every non-exam item is worth 1 (a problem: 1 per part)
CHECKPOINT_POINTS, CHECKPOINT_LEVEL = 1.0, 1
QCM_MIN_CHOICES, EXAM_QCM_MIN_CHOICES = 3, 4
ORDER_MIN_ELEMENTS, ORDER_MAX_ELEMENTS = 4, 6    # elements to put in order (type ordre)
ORDER_ELEMENT_MAX_CHARS = 90             # one element stays on two lines of a phone
PROBLEM_PARTS_MIN, PROBLEM_PARTS_MAX = 2, 5
OPEN_PART_MIN_CRITERIA = 2
VALUE_SETS_MAX = 9
UNIT_MAX_CHARS = 12
EXAM_DEFAULT_DURATION_MIN = 120
INITIAL_DIAGNOSTIC_MIN_ITEMS, INITIAL_DIAGNOSTIC_MAX_ITEMS = 12, 20
QUIZ_DRAW_REPEATS = 3                   # C140: the quiz constraints can be met 3 times without reuse
INFO_TRACE_POINTS_MIN = 30              # C170: exam points from trace, prediction or debugging items

# Assessment details (§5.2, §5.5, §5.6, §6.4, §6.5)
EXERCISE_MAX_TRIES_UNAIDED_QCM = 1      # qcm and qcm_multi
REMEDIATION_SKILL_PCT = 75.0            # skills under this share in the last failed exam need remediation
REEVAL_PRIORITY_PCT = 75.0              # re-evaluation draws first the skills whose latest evidence is under it
REEVAL_MAX_CONFIRMATIONS = 2            # after two passed re-evaluations the cumulative exams take over
CUMULATIVE_PROBLEM_POINTS = 20
CUMULATIVE_MODULE_MIN_PARTS = 2         # a module sub-score is judged on >= 2 parts
CUMULATIVE_WEAK_REEVAL_H = 72           # weak module in a cumulative: re-evaluation due within 72 h
CUMULATIVE_COUNT = CURRICULUM_MONTHS // 3   # CUM-T01 .. CUM-T25, one every 3 months of the reference plan

# Projects, dossiers, defences (§3.6, §3.7, §6.7)
PROJECT_CONTROL_POINTS, PROJECT_CONTROL_LEVEL = 1.0, 2
PROJECT_MIN_CRITERIA, DOSSIER_MIN_CRITERIA = 3, 4
PROJECT_MIN_ORAL_QUESTIONS, DOSSIER_MIN_ORAL_QUESTIONS = 3, 5
DOSSIER_DEFENSE_MIN_QUESTIONS = 5       # every question (>= 5) of dossier.toml

# Coding lab (§3.5, §8)
LAB_TIMEOUT_S = 10.0
SNIPPET_TIMEOUT_S = 10.0                # lesson python blocks (E051)
LAB_MIN_TESTS = 2
LAB_SOLUTION_MIN_FAILS = 2              # corrige.py after 2 failing runs with every hint revealed
LAB_KILL_GRACE_S = 2.0                  # after a timeout: wait for the killed child's last output
LAB_FAILURE_MAX_CHARS = 300             # one failure message in a lab_run event (receipt size)
LAB_FAILURES_MAX = 20                   # failure messages kept in a lab_run event
LAB_OUTPUT_MAX_CHARS = 4000             # student output kept by the runner (shown by `lab check`)
LAB_OUTPUT_SHOWN_LINES = 15             # lines of that output printed by `lab check` after a failure

# Programs written and run in the app (type code without lab, V2.md §4.1; tools/programmes.py, lab/epreuve.py)
PROGRAM_LIMIT_S, PROGRAM_LIMIT_MIN_S, PROGRAM_LIMIT_MAX_S = 5, 1, 10    # limite_s of one run
PROGRAM_TESTS_MIN, PROGRAM_TESTS_MAX = 1, 6
PROGRAM_TRAPS_MIN = 2                   # W009: below, most wrong programs only get the message of a test
PROGRAM_MAX_LINES = 30                  # what a phone shows in two screens
PROGRAM_LINE_CHARS = 30                 # W009: a line of code that fits a 360 px wide phone (measured in app/src/python/python.css)
PROGRAM_MAX_DIGITS = 10                 # W009: an expected output nobody can compare by eye
PROGRAM_FILES_MAX_CHARS = 4000          # [question.fichiers], all files together
PROGRAM_MODULES = ('math', 'random', 'statistics', 'csv', 'json', 'datetime', 'collections', 'itertools', 'functools', 'heapq', 'bisect',
                   'string', 'decimal', 'fractions', 'dataclasses', 're', 'io', 'sqlite3', 'base', 'terminal', 'matplotlib', 'scipy',
                   'pytest', 'numpy', 'pandas')      # what a program may import
PROGRAM_TOOLS = ('numpy', 'pandas')     # of which not in the standard library: kept apart in the app (app/scripts/python-outils.mjs)
PROGRAM_CHECK_TIMEOUT_S = 60.0          # the child process that runs every program of a chapter
PROGRAM_CHECK_MEMORY_BYTES = 1024 ** 3  # address space of that process
PROGRAM_TOOLS_MEMORY_BYTES = 6 * 1024 ** 3      # the same with NumPy and pandas, which reserve much more than they use
ORDER_MAX_RIGHT = 6                     # ordre, forme code: more right orders and there is nothing left to order
QUIZ_MAX_CODE = 2                       # code questions of a quiz pool (the quiz can always be drawn without them)

# Formats and store (§4.4, §3.12, §7)
EMPREINTE_HEX_CHARS = 12
CONTENT_HASH_HEX_CHARS = 16
RECEIPT_CHECK_HEX_CHARS = 12
PUSH_CHUNK_ROWS = 500
PULL_PAGE_ROWS = 1000
IMPORT_CHUNK_ROWS = 500
MAX_TIME_EVENT_S = 86400                # upper bound of time_logged.secondes in one event
MAX_PAYLOAD_DEPTH = 32                  # nesting of an event (payloads use at most 5 levels)
ERROR_EXAMPLES_MAX = 2                  # recurring errors: up to two real wrong answers

# Mastery reducer (engine/mastery.py, §6)
PCT_TOLERANCE = 1e-9                    # a share compared with a threshold: 85 - 1e-9 still passes 85 (float sums)
CUMULATIVE_MAX_INDEX = 99               # CUM-T01 .. CUM-T99 (two-digit ids, §2.1)
# Exam thresholds of earlier RULES_VERSION values: {version: (MODULE_PASS_PCT, PREREQ_PASS_PCT,
# CRITICAL_SKILL_FLOOR_PCT)}. Fill it when RULES_VERSION is bumped: an attempt that was `valide`
# under the thresholds of its own version stays `valide` (§6.1, never withdrawn by a change of rules).
PAST_EXAM_THRESHOLDS: dict[int, tuple[float, float, float]] = {}

# Assessment engine (engine/assessment.py, §5)
STORED_ANSWER_MAX_CHARS = 6000          # longest raw answer stored in an event (written ouverte answers; 64 kB cap)
TARDIF_KEPT_CHARS = 500                 # late values (§5.3 tardif) cut to this length if the event would exceed 64 kB
PAPER_ANSWERS_MAX_BYTES = 40000         # all typed answers of one copy (UTF-8), so attempt_submitted fits in 64 kB

# Planner, dashboard and brief (engine/planner.py §9.6, engine/dashboard.py §9.5, engine/brief.py §10)
# One session of PROJET §6 split into segments (minutes, summing to SESSION_MINUTES): 'cours' days
# (Monday to Thursday), the Friday project session, the Saturday mixed session (exercises, exams and
# revisions, then reading in English). The 10-hour mode removes WEEK_MODE_10_CUT_H from the Friday
# 'projet' segment and from the Saturday 'lecture' segment, never from 'exercices'.
SESSION_SEGMENTS_MIN = {                # §9.2: 10 recall, 5 objectives, 45 lesson, 45 exercises, 15 quiz or closing
    'cours': (('rappel', 10), ('objectifs', 5), ('lecon', 45), ('exercices', 45), ('cloture', 15)),
    'projet': (('rappel', 10), ('projet', 95), ('cloture', 15)),
    'mixte': (('rappel', 10), ('exercices', 50), ('lecture', 60)),
}
PLANNER_ROUND_MIN = 5                   # session_plan scales the segments to `minutes`, rounded to 5 min
PLANNER_ACTION_MIN = {                  # duree_min of an action when the content gives no duration
    'correction': 20, 'soutenance': 30, 'classer_erreurs': 10, 'remediation': 45, 'exercices': 45,
    'lecon': 30, 'points_de_controle': 10, 'projet': 60, 'lecture': 60, 'revision': 30, 'inscription': 5,
    'cloture': 15, 'repos': 0,
}
ERROR_TAGGING_WINDOW_H = 48             # planner: untagged wrong answers of a summative attempt submitted < 48 h ago
REPORT_MAX_BYTES = 131072               # brief.parse_report: longest pasted report accepted (128 KiB)
BRIEF_SNAPSHOT_MAX_CHARS = 12000        # brief: "État de l'étudiant" section, truncated beyond (paste size)

# UI display limits (academy/ui screens lab, professeur, sauvegarde, §8, §9.2, §10)
UI_LAB_RUNS_SHOWN = 10                  # lab screen: latest lab_run rows listed
UI_TUTOR_NOTES_SHOWN = 5                # professeur screen: latest tutor notes listed
UI_CONFLICTS_SHOWN = 50                 # sauvegarde screen: latest conflicts listed
