from __future__ import annotations

# Frozen dataclasses for the curriculum content (SPEC §2.3). No I/O: the loader
# (engine/content.py) builds these objects; every other module only reads them.
#
# Additions to the §2.3 listing (all backward compatible, see the day-1 freeze report):
# - QUESTION_TYPES, PART_TYPES, USAGES, DEPARTMENTS: the literal values as tuples;
# - ID_PATTERNS, is_id, module_of_id, chapter_of_id: the exact regular expressions of §2.1;
# - Chapter.sans_propriete / Chapter.sans_python (fields of [[chapitre]], §3.2), with defaults;
# - the methods of Curriculum are implemented here on lazily built indexes.

import re
from collections.abc import Mapping
from dataclasses import dataclass
from functools import cached_property
from pathlib import Path
from typing import Literal

from academy.engine import rules

QuestionType = Literal['qcm', 'qcm_multi', 'nombre', 'fraction', 'expression', 'ensemble',
                       'vecteur', 'matrice', 'droite', 'texte', 'ordre', 'code', 'ouverte', 'probleme']
QUESTION_TYPES: tuple[str, ...] = ('qcm', 'qcm_multi', 'nombre', 'fraction', 'expression',
                                   'ensemble', 'vecteur', 'matrice', 'droite', 'texte', 'ordre', 'code',
                                   'ouverte', 'probleme')
AUTO_TYPES: tuple[str, ...] = ('qcm', 'qcm_multi', 'nombre', 'fraction', 'expression', 'ensemble',
                               'vecteur', 'matrice', 'droite', 'texte', 'ordre', 'code')   # all but 'ouverte' and 'probleme'
PART_TYPES: tuple[str, ...] = tuple(t for t in QUESTION_TYPES if t != 'probleme')
USAGES: tuple[str, ...] = ('diagnostic', 'exercice', 'quiz', 'examen', 'diagnostic_initial')
# Typed text, the chosen option indexes (qcm, qcm_multi), or the elements in the order the student gives them (ordre).
RawAnswer = str | tuple[int, ...]
Answers = Mapping[str, RawAnswer | None]   # by part id; None = "je ne sais pas" (initial diagnostics only)


def normalize_raw(value: object) -> RawAnswer | None:
    """Convert a JSON value (str, list of int, null) to a RawAnswer; raise ValueError otherwise.

    A tuple of int is accepted as well (idempotent). Option indexes are non-negative integers;
    booleans are refused (bool is a subclass of int)."""
    if value is None:
        return None
    if isinstance(value, str):
        return value
    if isinstance(value, (list, tuple)):
        indexes: list[int] = []
        for element in value:
            if isinstance(element, bool) or not isinstance(element, int):
                raise ValueError(f"réponse invalide : indice d'option non entier ({element!r})")
            if element < 0:
                raise ValueError(f"réponse invalide : indice d'option négatif ({element})")
            indexes.append(element)
        return tuple(indexes)
    raise ValueError(f"réponse invalide : type {type(value).__name__} (attendu : texte, liste d'entiers ou null)")


# --- Identifiers (§2.1, exact regular expressions) -------------------------------------------------

DEPARTMENTS: tuple[str, ...] = ('MATH', 'PROB', 'INFO', 'FIN', 'QUANT', 'PORT', 'HF', 'PRO', 'PHYS', 'REC', 'IA', 'LOG', 'CULT')

_DEPT = r'(?:MATH|PROB|INFO|FIN|QUANT|PORT|HF|PRO|PHYS|REC|IA|LOG|CULT)'
_MODULE = _DEPT + r'-[1-6][0-9]{2}'
_CHAPTER = _MODULE + r'\.C[1-9]'
_DIAG_INITIAL = r'DIAG-(?:MATH|PY|FIN|PROBA|ANAFIN)'
_SLOT = _MODULE + r'\.X\.(?:Q(?:0[1-9]|10)|P[1-3])'
_PROJECT = r'(?:PRJ-(?:0[1-9]|1[0-9]|M0[1-9])|EXA-(?:S1|A1))'

_ID_BODIES: dict[str, str] = {
    'department': _DEPT,
    'matiere': _DEPT + r'\.[a-z][a-z_]*',
    'module': _MODULE,
    'chapter': _CHAPTER,
    'section': _CHAPTER + r'\.S[1-9][0-9]?',
    'block': _CHAPTER + r'\.[a-z][a-z0-9-]*',
    'checkpoint': _CHAPTER + r'\.P[1-9][0-9]?',
    'skill': _MODULE + r':[a-z][a-z0-9_]*',
    'diagnostic_question': _CHAPTER + r'\.D[0-9]{2}',
    'exercise_question': _CHAPTER + r'\.E[0-9]{2}',
    'quiz_question': _CHAPTER + r'\.Q[0-9]{2}',
    'diagnostic_item': _CHAPTER + r'\.D[0-9]{2}(?:/[1-9])?',
    'exercise_item': _CHAPTER + r'\.E[0-9]{2}(?:/[1-9])?',
    'quiz_item': _CHAPTER + r'\.Q[0-9]{2}(?:/[1-9])?',
    'chapter_lab': _CHAPTER + r'\.L[0-9]{2}',
    'exam_slot': _SLOT,
    'exam_question_slot': _MODULE + r'\.X\.Q(?:0[1-9]|10)',
    'exam_problem_slot': _MODULE + r'\.X\.P[1-3]',
    'exam_variant': _SLOT + r'/[a-z]',
    'exam_item': _SLOT + r'/[a-z][1-9]?',
    'exam_lab': _MODULE + r'\.X\.L[0-9]{2}',
    'lab': '(?:' + _CHAPTER + r'|' + _MODULE + r'\.X)\.L[0-9]{2}',
    'part': r'[a-z]',                     # atomic items have the single part id ''
    'initial_diagnostic': _DIAG_INITIAL,
    'initial_diagnostic_question': _DIAG_INITIAL + r'\.Q[0-9]{2}',
    'initial_diagnostic_item': _DIAG_INITIAL + r'\.Q[0-9]{2}(?:/[1-9])?',
    'item': ('(?:' + _CHAPTER + r'\.[DEQ][0-9]{2}(?:/[1-9])?'
             + '|' + _SLOT + r'/[a-z][1-9]?'
             + '|' + _DIAG_INITIAL + r'\.Q[0-9]{2}(?:/[1-9])?)'),
    # v2 lesson cards (docs/quant_academy/V2.md §3): questions of cartes.toml and notions
    'card_question': _CHAPTER + r'\.K[0-9]{2}',
    'card_item': _CHAPTER + r'\.K[0-9]{2}(?:/[1-9])?',
    'notion': _CHAPTER + r':(?:S[1-9][0-9]?|[a-z][a-z0-9_-]*)',
    'chapter_diagnostic': _CHAPTER + r'\.DIAG',
    'quiz': _CHAPTER + r'\.QUIZ',
    'exam': _MODULE + r'\.EXAM',
    'reevaluation': _MODULE + r'\.REEVAL',
    'dossier': _MODULE + r'\.DOSSIER',
    'cumulative': r'CUM-T[0-9]{2}',
    'rappel': r'RAPPEL',
    'assessment': ('(?:' + _CHAPTER + r'\.(?:DIAG|QUIZ)|' + _MODULE + r'\.(?:EXAM|REEVAL|DOSSIER)|'
                   + _DIAG_INITIAL + r'|CUM-T[0-9]{2}|RAPPEL)'),
    'project': _PROJECT,
    'calendar_entry': r'(?:CUM-T[0-9]{2}|EXA-(?:S1|A1|S3|A2|FIN|P[1-6])|JAL-M[0-9]{2})',
    'parcours': r'[a-z][a-z0-9-]*',
    'error_tag': r'[a-z_]+:[a-z0-9_]+',
    'reference': r'[a-z0-9-]+',
    'fact': r'[a-z0-9_]+',
}

# Compiled with ^…\Z so that .match, .fullmatch and .search all test the whole string.
ID_PATTERNS: Mapping[str, re.Pattern[str]] = {
    name: re.compile(r'^(?:' + body + r')\Z') for name, body in _ID_BODIES.items()
}

_MODULE_PREFIX = re.compile(r'^(' + _MODULE + r')(?=[.:/]|\Z)')
_CHAPTER_PREFIX = re.compile(r'^(' + _CHAPTER + r')(?=[./]|\Z)')


def is_id(kind: str, value: object) -> bool:
    """True if `value` is a str matching the §2.1 regex named `kind` (a key of ID_PATTERNS)."""
    return isinstance(value, str) and ID_PATTERNS[kind].match(value) is not None


def module_of_id(value: str) -> str | None:
    """Module prefix of any id ('MATH-101.C2.E07/2' -> 'MATH-101', 'MATH-101:puissances' -> 'MATH-101')."""
    match = _MODULE_PREFIX.match(value) if isinstance(value, str) else None
    return match.group(1) if match else None


def chapter_of_id(value: str) -> str | None:
    """Chapter prefix of an id ('MATH-101.C2.S1' -> 'MATH-101.C2'); None outside a chapter."""
    match = _CHAPTER_PREFIX.match(value) if isinstance(value, str) else None
    return match.group(1) if match else None


# --- Question records ------------------------------------------------------------------------------

@dataclass(frozen=True)
class Choice:
    texte: str
    correct: bool = False
    erreur: str | None = None
    retour: str | None = None


@dataclass(frozen=True)
class Trap:
    reponse: str
    erreur: str
    retour: str | None = None
    tolerance: str | None = None       # type nombre only: every rounding of the same error is recognised


@dataclass(frozen=True)
class Verif:
    kind: Literal['calcul', 'equation', 'inequation', 'fait', 'manuel']
    value: str
    inconnue: str = 'x'


@dataclass(frozen=True)
class Critere:
    texte: str
    points: float = 1.0
    cle: str | None = None   # cle: 'documentation' | 'reproductible' | None


@dataclass(frozen=True)
class ProgramTest:
    """One test of a program (V2.md §4.1): exactly one of `appel` (an expression evaluated after the program)
    and `sortie` (all that is printed)."""
    attendu: str                   # a Python value written as text ("'abc'" for a text), or the printed text
    message: str                   # the question asked when no known mistake is recognised
    appel: str | None = None
    sortie: bool = False
    tolerance: str = '0'
    avec: str | None = None        # the program runs again with other starting data ('vente = 60')
    cache: bool = False            # not shown before « Vérifier »


@dataclass(frozen=True)
class ProgramRule:
    mot: str                       # a name, a method or a construction the program may not use
    message: str


@dataclass(frozen=True)
class ProgramTrap:
    """A typical mistake: a whole wrong program. A student whose program gives the same result to every test
    receives its `retour`."""
    erreur: str
    retour: str
    programme: str


@dataclass(frozen=True)
class Programme:
    """A program written in the app (type code without lab). Every program starts with no blank line and ends
    with one newline. Nothing here is ever run by the engine: academy/lab/epreuve.py runs it."""
    depart: str
    corrige: str
    tests: tuple[ProgramTest, ...] = ()
    limite_s: int = 5
    fichiers: tuple[tuple[str, str], ...] = ()      # (name, text), written next to the program before each test
    interdit: tuple[ProgramRule, ...] = ()
    pieges: tuple[ProgramTrap, ...] = ()


@dataclass(frozen=True)
class Part:
    id: str                        # '' for an atomic item, 'a'..'z' inside a probleme or a project
    type: QuestionType             # never 'probleme'
    enonce: str
    points: float
    niveau: int                    # 1..4; project controls: 2
    competences: tuple[str, ...]   # may be empty only for project controls
    reponse: str | None = None
    tolerance: str = '0'
    unite: str | None = None
    forme: str | None = None
    variables: tuple[str, ...] = ('x',)
    acceptees: tuple[str, ...] = ()
    strict: bool = False
    choix: tuple[Choice, ...] = ()     # ordre: its elements, in the right order
    pieges: tuple[Trap, ...] = ()
    criteres: tuple[Critere, ...] = ()
    lab: str | None = None
    verif: Verif | None = None
    solution: str = ''
    programme: Programme | None = None     # type code without lab: written and run in the app (V2.md §4.1)
    affiche: str | None = None             # type texte, forme sortie: the program shown


@dataclass(frozen=True)
class Item:
    id: str                        # item id: 'MATH-101.C2.E07', 'MATH-101.C2.E07/2', 'MATH-101.X.Q07/a2'
    question_id: str               # authored id: 'MATH-101.C2.E07', 'MATH-101.X.Q07/a'
    jeu: int | None                # 1..n when expanded from a value set
    slot_id: str | None            # exam slot for a variant, else None
    module_id: str | None
    chapter_id: str | None
    usage: Literal['diagnostic', 'exercice', 'quiz', 'examen', 'diagnostic_initial', 'carte']
    type: QuestionType
    niveau: int
    competences: tuple[str, ...]
    points: float
    enonce: str                    # for a probleme: the shared context
    parts: tuple[Part, ...]        # exactly one Part(id='') unless type == 'probleme'
    calculatrice: bool | None = None   # exam items: stated on the paper
    renvoi: str | None = None      # chapter diagnostic only
    indices: tuple[str, ...] = ()
    solution: str = ''
    source_file: str = ''

    @property
    def in_app(self) -> bool:
        """A program to write and run in the app (V2.md §4.1): the old Streamlit app neither asks nor counts it."""
        return any(part.programme is not None for part in self.parts)


# --- Lessons, chapters, modules ----------------------------------------------------------------------

@dataclass(frozen=True)
class Skill:
    id: str
    titre: str
    critique: bool
    module_id: str


@dataclass(frozen=True)
class Block:
    type: str
    attrs: Mapping[str, str]
    body: str
    line: int


@dataclass(frozen=True)
class Section:
    id: str
    titre: str
    blocks: tuple[Block, ...]


@dataclass(frozen=True)
class Checkpoint:
    id: str
    chapter_id: str
    section_id: str
    part: Part   # part.points = 1, part.niveau = 1


@dataclass(frozen=True)
class Citation:
    ref_id: str | None             # ref_id None = the line '- aucune : raison'
    couvre: str


@dataclass(frozen=True)
class Lesson:
    chapter_id: str
    sections: tuple[Section, ...]
    checkpoints: tuple[Checkpoint, ...]
    citations: tuple[Citation, ...]


@dataclass(frozen=True)
class Notion:
    """A knowledge point of the v2 lesson cards ([[notion]] of cartes.toml, V2.md §3)."""
    id: str                        # 'MATH-101.C1:priorites'
    titre: str
    competence: str                # skill id of the same module
    questions: tuple[str, ...] = ()   # questions of the chapter declared for this notion (E01, P2, Q05, K68):
                                      # its review pool and the notion a quiz answer counts for (V2.md §3.3)


@dataclass(frozen=True)
class PointHelp:
    """What the v2 cards add to a lesson checkpoint ([[point]] of cartes.toml, V2.md §3.3): hints, traps and a
    worked solution. The key and the statement stay in lecon.md."""
    id: str                        # 'MATH-101.C2.P1'
    indices: tuple[str, ...]
    pieges: tuple[Trap, ...]
    solution: str


@dataclass(frozen=True)
class CardDeck:
    """cartes.toml of a chapter (V2.md §3): notions and K questions (usage 'carte', value sets expanded).
    Kept out of Chapter, quiz pools, exams and diagnostics: a K question is never summative."""
    chapter_id: str
    notions: tuple[Notion, ...]
    items: tuple[Item, ...]
    source_file: str = ''
    points: tuple[PointHelp, ...] = ()
    edition: int | None = None     # `edition = 2` at the top of the file: cards rewritten since they were published


CARD_USAGE = 'carte'               # Item.usage of a K question (not in USAGES, frozen by the v1 tests)


@dataclass(frozen=True)
class Lab:
    id: str
    directory: Path
    enonce: str
    donnees: tuple[str, ...]


@dataclass(frozen=True)
class QuizSpec:
    duree_min: int
    n_questions: int
    pool: tuple[Item, ...]         # items, value sets expanded


@dataclass(frozen=True)
class Chapter:
    id: str
    module_id: str
    titre: str
    duree_min: int
    objectifs: tuple[str, ...]
    competences: tuple[str, ...]
    lesson: Lesson | None
    diagnostic: tuple[Item, ...]
    exercices: tuple[Item, ...]
    quiz: QuizSpec | None
    labs: tuple[Lab, ...]
    sans_propriete: str | None = None   # [[chapitre]] waiver reason (§3.2); refused in MATH and PROB
    sans_python: str | None = None      # [[chapitre]] waiver reason (§3.2)


@dataclass(frozen=True)
class ExamSlot:
    id: str
    type: QuestionType
    niveau: int
    points: float
    competences: tuple[str, ...]
    calculatrice: bool
    items: tuple[Item, ...]        # every variant, every value set


@dataclass(frozen=True)
class ExamSpec:
    module_id: str
    duree_min: int
    slots: tuple[ExamSlot, ...]
    labs: tuple[Lab, ...]


@dataclass(frozen=True)
class DossierSpec:
    module_id: str
    consignes: str
    livrables: tuple[str, ...]
    criteres: tuple[Critere, ...]
    format_oral: Literal['soutenance', 'entretien', 'comite']
    questions_orales: tuple[str, ...]


@dataclass(frozen=True)
class Module:
    id: str
    titre: str
    departement: str
    matiere: str
    niveau: str
    semestre: int
    mois_debut: int
    mois_fin: int
    heures: int
    statut: Literal['fiche', 'brouillon', 'redige']
    evaluation: Literal['examen', 'dossier']
    optionnel: bool
    prerequis: tuple[str, ...]
    prerequis_critiques: tuple[str, ...]
    objectifs: tuple[str, ...]
    theorie: tuple[str, ...]
    demonstrations: tuple[str, ...]
    projet_titre: str
    projet_id: str | None
    references: tuple[str, ...]
    master_recoupe: str | None
    master_note: str | None
    competences: tuple[Skill, ...]
    chapitres: tuple[Chapter, ...]
    examen: ExamSpec | None
    dossier: DossierSpec | None
    relu: bool = True              # False: written and checked by program, not read again yet

    @property
    def phase(self) -> int:
        """Phase 1 to 6 (rules.PHASES): the `semestre` field, equal to the hundreds digit of the id."""
        return self.semestre


# --- Registries ----------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Department:
    id: str
    numero: int
    titre: str
    objectif: str
    piste: str
    separe: bool
    matieres: Mapping[str, str]    # matière id -> titre, in file order


@dataclass(frozen=True)
class Reference:
    id: str
    type: str
    titre: str
    institution: str
    auteurs: str
    url: str
    verifie_le: str
    note: str


@dataclass(frozen=True)
class Fact:
    id: str
    valeur: float
    tolerance: float
    affichage: tuple[str, ...]
    fichiers: tuple[str, ...]
    description: str


@dataclass(frozen=True)
class Project:
    id: str
    titre: str
    type: Literal['mini_projet', 'projet', 'examen_pratique']
    mois_debut: int
    mois_fin: int
    heures: int
    modules: tuple[str, ...]
    description: str
    livrables: tuple[str, ...]
    donnees: tuple[str, ...]
    depart: tuple[str, ...]
    controles: tuple[Part, ...]
    criteres: tuple[Critere, ...]
    questions_orales: tuple[str, ...]
    statut: Literal['fiche', 'redige']
    piste: str = rules.PROJECT_TRACK       # track its time counts for (spatial projects: 'physique')


@dataclass(frozen=True)
class InitialDiagnostic:
    id: str
    titre: str
    domaine: int
    duree_min: int
    modules: tuple[str, ...]
    items: tuple[Item, ...]


@dataclass(frozen=True)
class CalendarEntry:
    id: str
    kind: Literal['cumulatif', 'examen_special', 'jalon']
    mois: int
    titre: str
    description: str
    projets: tuple[str, ...]       # examen_special: non-empty, projects that make it up


@dataclass(frozen=True)
class Parcours:
    """A learning path of the v2 app (parcours.toml, docs/quant_academy/V2.md §3.4): its modules, in the order they
    are studied. Every prerequisite of a module comes before it in the list (linter, E014)."""
    id: str
    titre: str
    modules: tuple[str, ...]
    groupe: str = ''               # heading of the path in the list of « Moi » ('' : no heading of its own)
    publie: bool = True            # false: checked by the linter, exported, never proposed on screen
    promesse: str = ''              # one sentence, at the top of the page of the path
    acquis: tuple[str, ...] = ()    # what one can do at the end of it


@dataclass(frozen=True)
class BlindKey:
    question_id: str
    choix: tuple[int, ...]
    texte: str | None
    partie: str = ''               # part id inside a probleme ([[cle]] partie = 'a'); '' for an atomic item


# --- Curriculum ------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Curriculum:
    root: Path                                   # the content directory that was loaded
    departments: Mapping[str, Department]
    modules: Mapping[str, Module]
    projects: Mapping[str, Project]
    diagnostics: Mapping[str, InitialDiagnostic]
    references: Mapping[str, Reference]
    facts: Mapping[str, Fact]
    error_families: Mapping[str, str]
    calendar: tuple[CalendarEntry, ...]
    blind_keys: Mapping[str, BlindKey]           # by item id; 'item id#part id' for a part of a probleme
    load_errors: tuple[str, ...]                 # non-fatal problems found by a non-strict load
    # Convention for load_errors (content.py): each entry is one French line that starts with the
    # path of the faulty file relative to the content root, with '/' separators
    # ('modules/MATH-101/C2/quiz.toml:12: …'); an error of a module therefore contains
    # 'modules/<module id>/'. assessable() relies on it.

    def __repr__(self) -> str:
        return (f'Curriculum(root={str(self.root)!r}, modules={len(self.modules)}, '
                f'projects={len(self.projects)}, diagnostics={len(self.diagnostics)}, '
                f'load_errors={len(self.load_errors)})')

    # Indexes, built on first use (cached_property writes the instance __dict__ directly, which
    # a frozen dataclass allows). The first occurrence of a duplicated id wins (the linter reports E011).

    @cached_property
    def _chapters(self) -> dict[str, Chapter]:
        index: dict[str, Chapter] = {}
        for module in self.modules.values():
            for chapter in module.chapitres:
                index.setdefault(chapter.id, chapter)
        return index

    @cached_property
    def _items(self) -> dict[str, Item]:
        index: dict[str, Item] = {}

        def add(items: tuple[Item, ...]) -> None:
            for item in items:
                index.setdefault(item.id, item)

        for module in self.modules.values():
            for chapter in module.chapitres:
                add(chapter.diagnostic)
                add(chapter.exercices)
                if chapter.quiz is not None:
                    add(chapter.quiz.pool)
            if module.examen is not None:
                for slot in module.examen.slots:
                    add(slot.items)
        for diagnostic in self.diagnostics.values():
            add(diagnostic.items)
        return index

    @cached_property
    def _items_by_question(self) -> dict[str, tuple[Item, ...]]:
        grouped: dict[str, list[Item]] = {}
        for item in self._items.values():
            grouped.setdefault(item.question_id, []).append(item)
        return {question_id: tuple(items) for question_id, items in grouped.items()}

    @cached_property
    def _checkpoints(self) -> dict[str, Checkpoint]:
        index: dict[str, Checkpoint] = {}
        for chapter in self._chapters.values():
            if chapter.lesson is not None:
                for checkpoint in chapter.lesson.checkpoints:
                    index.setdefault(checkpoint.id, checkpoint)
        return index

    @cached_property
    def _skills(self) -> dict[str, Skill]:
        index: dict[str, Skill] = {}
        for module in self.modules.values():
            for skill in module.competences:
                index.setdefault(skill.id, skill)
        return index

    @cached_property
    def _labs(self) -> dict[str, Lab]:
        index: dict[str, Lab] = {}
        for module in self.modules.values():
            for chapter in module.chapitres:
                for lab in chapter.labs:
                    index.setdefault(lab.id, lab)
            if module.examen is not None:
                for lab in module.examen.labs:
                    index.setdefault(lab.id, lab)
        return index

    @cached_property
    def _chapters_by_skill(self) -> dict[str, tuple[str, ...]]:
        grouped: dict[str, list[str]] = {}
        for chapter in self._chapters.values():
            for skill_id in chapter.competences:
                chapters = grouped.setdefault(skill_id, [])
                if chapter.id not in chapters:
                    chapters.append(chapter.id)
        return {skill_id: tuple(chapters) for skill_id, chapters in grouped.items()}

    @cached_property
    def card_decks(self) -> Mapping[str, CardDeck]:
        """cartes.toml decks by chapter id (V2.md §3). engine/content.py fills this cache when it
        loads the tree (it is not a dataclass field, so the §2.3 field list is unchanged); a
        Curriculum built by hand has none."""
        return {}

    @cached_property
    def parcours(self) -> tuple[Parcours, ...]:
        """Learning paths of the v2 app, in file order (parcours.toml, an optional file, V2.md §3.4). Filled by
        engine/content.py, like card_decks."""
        return ()

    def module(self, module_id: str) -> Module:
        """Return a module or raise KeyError."""
        return self.modules[module_id]

    def chapter(self, chapter_id: str) -> Chapter:
        """Return a chapter or raise KeyError."""
        return self._chapters[chapter_id]

    def item(self, item_id: str) -> Item:
        """Return any item (exercise, quiz, exam, diagnostic) or raise KeyError; callers check item.usage."""
        return self._items[item_id]

    def items_of_question(self, question_id: str) -> tuple[Item, ...]:
        """Every item expanded from one question (an exam question is a variant: 'MATH-101.X.Q07/a');
        an empty tuple for an unknown question."""
        return self._items_by_question.get(question_id, ())

    def checkpoint(self, checkpoint_id: str) -> Checkpoint:
        """Return a lesson checkpoint or raise KeyError."""
        return self._checkpoints[checkpoint_id]

    def skill(self, skill_id: str) -> Skill:
        """Return a skill or raise KeyError."""
        return self._skills[skill_id]

    def lab(self, lab_id: str) -> Lab:
        """Return a lab or raise KeyError."""
        return self._labs[lab_id]

    def own_critical_skills(self, module_id: str) -> frozenset[str]:
        """Own skills marked critique (KeyError for an unknown module)."""
        return frozenset(skill.id for skill in self.modules[module_id].competences if skill.critique)

    def critical_prerequisites(self, module_id: str) -> frozenset[str]:
        """prerequis_critiques of the module (KeyError for an unknown module)."""
        return frozenset(self.modules[module_id].prerequis_critiques)

    def chapters_of_skill(self, skill_id: str) -> tuple[str, ...]:
        """Chapters whose competences list the skill (used for 'renvoi'), in catalogue order."""
        return self._chapters_by_skill.get(skill_id, ())

    def prerequisite_closure(self, module_id: str) -> frozenset[str]:
        """All transitive prerequisite module ids (KeyError for an unknown module). An unknown
        prerequisite id is included but not expanded; a cycle (E014) does not loop."""
        seen: set[str] = set()
        stack = list(self.modules[module_id].prerequis)
        while stack:
            current = stack.pop()
            if current in seen:
                continue
            seen.add(current)
            module = self.modules.get(current)
            if module is not None:
                stack.extend(module.prerequis)
        seen.discard(module_id)
        return frozenset(seen)

    def piste(self, module_id: str) -> str:
        """Track of a module: maths, physique, python, finance, quant or lecture (from its department;
        rules.DEPARTMENT_TRACKS when the department is missing). KeyError if neither is known."""
        module = self.modules.get(module_id)
        department_id = module.departement if module is not None else module_id.split('-', 1)[0]
        department = self.departments.get(department_id)
        if department is not None and department.piste:
            return department.piste
        return rules.DEPARTMENT_TRACKS[department_id]

    def assessable(self, module_id: str) -> bool:
        """True only for statut == 'redige' with no load error."""
        module = self.modules.get(module_id)
        if module is None or module.statut != 'redige':
            return False
        markers = (f'modules/{module_id}/', f'modules\\{module_id}\\')
        return not any(marker in error for error in self.load_errors for marker in markers)
