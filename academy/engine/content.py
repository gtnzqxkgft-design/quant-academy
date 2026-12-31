from __future__ import annotations

# Content loader of Quant Academy (SPEC §3.12): TOML files read under the escaping rules of §3.1
# (E001, E002, E005), the line grammar of the lessons (§3.3: E020, E050, E053), value-set expansion
# (§3.4: E038) and the schemas of §3.2-§3.11 (E003, E004, E010), assembled into a model.Curriculum.
# Standard library only; nothing here runs content code (the lab runner and the linter do that).
#
# Division of labour with tools/validate.py: this loader checks what makes a file readable and its
# objects well formed (syntax, field names, types, allowed values, id regexes, the file or folder
# each id belongs to, the lesson grammar, value sets). Cross-file references (E011-E018), maths
# hygiene (E021), keys and verif (E030-E037), labs (E040, except a donnees.txt line that is not a
# plain file name), facts (E050 for an unknown fact, E052), registry rules (E054, E055) and the
# completeness checklist (C1xx) are the linter's.
#
# load_curriculum(strict=False) never raises on content: each problem becomes one French line of
# Curriculum.load_errors, 'modules/MATH-101/C2/quiz.toml:12: [E003] …' (path relative to the content
# root with '/' separators: the convention model.Curriculum.assessable relies on), and a module
# with any problem in its folder is kept as a fiche (statut 'fiche', chapters without lesson,
# items or labs, no exam, no dossier, no blind keys). A project file with a problem is kept the
# same way (statut 'fiche', no control, criterion or oral question). A file that cannot be read at
# all (module.toml, a project or an initial diagnostic) leaves its object out.
#
# Additions to the §3.12 listing (documented in the WP-A report):
# - ContentError.code (the linter code) and ContentError.at();
# - read_content_text, parse_toml, load_with_errors (structured errors of a non-strict load);
# - value_to_latex, placeholders, math_spans, code_spans, split_example, split_python_block;
# - the constants TEXT_FIELDS, ANSWER_FIELDS, FORMES, BLOCK_ATTRIBUTES, CHECKPOINT_TYPES,
#   SOLUTION_SEPARATOR, PUBLIC_LAB_FILES, PLACEHOLDER_RE.
# - v2 lesson cards (docs/quant_academy/V2.md §3): C<n>/cartes.toml ([[notion]] and K questions with the
#   question schema of §3.4, plus [[point]]: hints, traps and solution of the lesson checkpoints, see
#   checkpoint_item) is read with the chapter and validated like any question file; the decks
#   fill Curriculum.card_decks (CARD_FILE, parse_card_deck). cartes.md is read by tools/cards.py.
# - v2 learning paths: parcours.toml at the content root ([[parcours]]: id, titre, modules), an optional
#   file (PARCOURS_FILE) that fills Curriculum.parcours; the linter checks its modules and their order.
# - v2 programs (V2.md §4.1): type code without lab (model.Programme), ordre with forme = 'code', texte with
#   forme = 'sortie'. Their fields are read as written, indentation kept. What a program does is checked by
#   tools/programmes.py (E057, E058, W009), which runs it in a child process.

import copy
import hashlib
import math
import os
import re
import tomllib
from collections.abc import Callable, Iterator, Mapping, Sequence
from dataclasses import replace
from datetime import date
from pathlib import Path
from typing import Any

from academy import paths
from academy.engine import rules
from academy.engine.model import (
    CARD_USAGE, DEPARTMENTS, PART_TYPES, QUESTION_TYPES, BlindKey, Block, CalendarEntry, CardDeck, Chapter,
    Checkpoint, Choice, Citation, Critere, Curriculum, Department, DossierSpec, ExamSlot, ExamSpec, Fact,
    InitialDiagnostic, Item, Lab, Lesson, Module, Notion, Parcours, Part, PointHelp, Programme, ProgramRule, ProgramTest,
    ProgramTrap, Project, QuizSpec, Reference, Section, Skill, Trap, Verif, is_id, module_of_id,
)


class ContentError(Exception):
    """A content file cannot be loaded; carries .path, .line and a French .message.

    Also .code, the linter code of the problem (E001, E002, E003, E004, E005, E010, E020, E035,
    E038, E040, E050, E053, E057). str(error) is 'path:line: [code] message'; the path is relative to the
    content root, with '/' separators, when the error comes from load_curriculum; line 0 = unknown."""

    def __init__(self, message: str, path: str | os.PathLike[str] | None = None, line: int = 0, *,
                 code: str = 'E003') -> None:
        super().__init__(message)
        self.message = message
        self.path = '' if path is None else str(os.fspath(path))
        self.line = line if isinstance(line, int) and not isinstance(line, bool) and line > 0 else 0
        self.code = code

    def __str__(self) -> str:
        if self.path:
            location = f'{self.path}:{self.line}: '
        elif self.line:
            location = f'ligne {self.line} : '
        else:
            location = ''
        return f'{location}[{self.code}] {self.message}'

    def at(self, path: str | os.PathLike[str] | None = None, line: int = 0) -> ContentError:
        """Copy with the path, and the line when this error has none, filled in."""
        return ContentError(self.message, self.path or path, self.line or line, code=self.code)


# --- Constants ---------------------------------------------------------------------------------------

# Text fields of a question record: a value-set placeholder is allowed there only inside $…$, where it is
# rendered in French (§3.4), or inside `code`, where it is written as in a program (V2.md §4.1). Every other
# string field is a machine field (substituted as written); so are the `elements` of an « ordre » of code lines.
TEXT_FIELDS = frozenset({'enonce', 'solution', 'indices', 'texte', 'retour', 'criteres', 'renvoi', 'elements', 'message'})
CODE = 'code'                             # forme of an « ordre »: its elements are the lines of a program
SORTIE = 'sortie'                         # forme of a « texte »: the student writes what the program `affiche` prints
PROGRAM_FIELDS = frozenset({'depart', 'corrige', 'limite_s', 'interdit', 'fichiers', 'test', 'piege', 'paquets'})

# Answer fields allowed for each part type (§3.4, "the answer fields of its type"); 'piege' is the
# [[….piege]] array of tables, 'choix' the [[….choix]] one.
ANSWER_FIELDS: Mapping[str, frozenset[str]] = {
    'qcm': frozenset({'choix', 'verif'}),
    'qcm_multi': frozenset({'choix', 'verif'}),
    'nombre': frozenset({'reponse', 'tolerance', 'unite', 'forme', 'verif', 'piege'}),
    'fraction': frozenset({'reponse', 'forme', 'verif', 'piege'}),
    'expression': frozenset({'reponse', 'tolerance', 'forme', 'variables', 'verif', 'piege'}),
    'ensemble': frozenset({'reponse', 'forme', 'verif', 'piege'}),
    'vecteur': frozenset({'reponse', 'tolerance', 'forme', 'variables', 'verif', 'piege'}),
    'matrice': frozenset({'reponse', 'tolerance', 'variables', 'verif', 'piege'}),
    'droite': frozenset({'reponse', 'forme', 'variables', 'verif', 'piege'}),
    'texte': frozenset({'acceptees', 'strict', 'forme', 'affiche', 'verif', 'piege'}),
    'ordre': frozenset({'elements', 'forme', 'acceptees', 'verif', 'piege'}),
    'code': frozenset({'lab'}) | PROGRAM_FIELDS,          # a lab of the old app, or a program written in the app
    'ouverte': frozenset({'criteres'}),
}
_ALL_ANSWER_FIELDS = frozenset().union(*ANSWER_FIELDS.values())
FORMES: Mapping[str, tuple[str, ...]] = {
    'nombre': ('probabilite',),
    'fraction': ('irreductible', 'libre'),
    'expression': ('libre', 'developpee', 'reduite', 'factorisee', 'sans_decimale', 'limite'),
    'ensemble': ('numeros',),
    'vecteur': ('colineaire',),
    'droite': ('reduite',),
    'texte': (SORTIE,),
    'ordre': (CODE,),
}
VERIF_KINDS = ('calcul', 'equation', 'inequation', 'fait', 'manuel')
LINE_VARIABLES = ('x', 'y')               # letters of the equation of a line, unless « variables » says otherwise
RECORD_TYPES = tuple(t for t in QUESTION_TYPES if t != 'ouverte')   # 'ouverte' only as a part
CONTROL_TYPES = tuple(t for t in QUESTION_TYPES if t not in ('ouverte', 'probleme'))

# Lesson blocks (§3.3): type -> (required attributes, optional attributes).
BLOCK_ATTRIBUTES: Mapping[str, tuple[tuple[str, ...], tuple[str, ...]]] = {
    'presentation': ((), ()),
    'objectifs': ((), ()),
    'definition': ((), ('id', 'titre')),
    'propriete': (('id',), ('titre', 'admis')),
    'demonstration': (('de',), ()),
    'exemple': ((), ('titre',)),
    'finance': ((), ('faits', 'sans_donnees')),
    'python': ((), ()),
    'methode': ((), ('titre',)),
    'attention': ((), ()),
    'point': (('id', 'type', 'reponse'), ('tolerance', 'unite', 'forme', 'variables', 'strict')),
    'resume': ((), ()),
    'references': ((), ()),
}
CHECKPOINT_TYPES = ('nombre', 'fraction', 'expression', 'ensemble', 'vecteur', 'matrice', 'droite', 'texte')
SOLUTION_SEPARATOR = '--- solution ---'
PUBLIC_LAB_FILES = ('enonce.md', 'depart.py')
CARD_FILE = 'cartes.toml'                 # v2 cards: notions and K questions (V2.md §3)
PARCOURS_FILE = 'parcours.toml'           # v2 learning paths, at the content root (V2.md §3.4)

NIVEAUX_MODULE = ('fondamental', 'intermediaire', 'avance')
STATUTS_MODULE = ('fiche', 'brouillon', 'redige')
EVALUATIONS = ('examen', 'dossier')
RECOUPEMENTS = ('aucun', 'partiel', 'large')
REFERENCE_TYPES = ('cours', 'livre', 'documentation', 'guide', 'programme', 'article', 'texte_officiel')
PROJECT_TYPES = ('mini_projet', 'projet', 'examen_pratique')
PROJECT_STATUTS = ('fiche', 'redige')
CRITERE_CLES = ('documentation', 'reproductible')
FORMATS_ORAUX = ('soutenance', 'entretien', 'comite')

PLACEHOLDER_RE = re.compile(r'<<([A-Za-z_][A-Za-z0-9_]*)>>')
_VALUE_RE = re.compile(r'-?(?:[0-9]+/[0-9]+|[0-9]+(?:\.[0-9]+)?)\Z')
_SIGN_RE = re.compile(r'\+\s*-|-\s*-|\\times\s*-|=\s*\+')
_CONTROL_RE = re.compile(r'[\x00-\x09\x0b-\x1f\x7f-\x9f]')
_LETTER_RE = re.compile(r'[A-Za-z]\Z')
_LAB_DIR_RE = re.compile(r'L[0-9]{2}\Z')
_DATE_RE = re.compile(r'[0-9]{4}-[0-9]{2}-[0-9]{2}\Z')
_FAMILY_RE = re.compile(r'[a-z_]+\Z')
_BLOCK_ID_RE = re.compile(r'[a-z][a-z0-9-]*\Z')
_CHECKPOINT_ID_RE = re.compile(r'P[1-9][0-9]?\Z')

_PATTERN_FR = {
    'module': 'module, ex. MATH-101', 'chapter': 'chapitre, ex. MATH-101.C2', 'skill': 'compétence, ex. MATH-101:puissances',
    'matiere': 'matière, ex. MATH.algebre', 'reference': 'référence, ex. mit-18-01', 'fact': 'fait, ex. spy_cagr_2015_2025_pct',
    'error_tag': 'étiquette famille:detail', 'project': 'projet, ex. PRJ-M01', 'part': 'partie, une lettre a…z',
    'lab': 'lab, ex. INFO-101.C2.L01', 'calendar_entry': 'entrée de calendrier, ex. CUM-T01',
    'initial_diagnostic': 'diagnostic initial, ex. DIAG-MATH', 'item': 'question ou item',
    'parcours': 'parcours, ex. quant',
}


# --- Reading files (§3.1: E001, E002, E005) ---------------------------------------------------------------

def read_content_text(path: Path, label: str | None = None) -> str:
    """Read a content file under rule 7 of §3.1 (E005): UTF-8 without BOM, Unix newlines, no tab.

    `label` is the path shown in errors (default: str(path)); an unreadable file is E001."""
    shown = str(path) if label is None else label
    try:
        data = Path(path).read_bytes()
    except OSError as exc:
        raise ContentError(f'fichier illisible : {exc.strerror or exc}', shown, code='E001') from None
    if data.startswith(b'\xef\xbb\xbf'):
        raise ContentError("le fichier commence par une marque d'ordre des octets (BOM) : enregistre-le en "
                           'UTF-8 sans BOM (§3.1, règle 7)', shown, 1, code='E005')
    try:
        text = data.decode('utf-8')
    except UnicodeDecodeError as exc:
        line = data.count(b'\n', 0, exc.start) + 1
        raise ContentError(f"le fichier n'est pas en UTF-8 (octet 0x{data[exc.start]:02x} invalide) : "
                           'enregistre-le en UTF-8 (§3.1, règle 7)', shown, line, code='E005') from None
    if '\r' in text:
        index = text.index('\r')
        kind = 'fins de ligne Windows (CRLF)' if text.startswith('\r\n', index) else 'retour chariot (CR) isolé'
        raise ContentError(f'{kind} : utilise des fins de ligne Unix (LF) (§3.1, règle 7)', shown,
                           text.count('\n', 0, index) + 1, code='E005')
    if '\t' in text:
        index = text.index('\t')
        raise ContentError('caractère de tabulation : remplace-le par des espaces (§3.1, règle 7)', shown,
                           text.count('\n', 0, index) + 1, code='E005')
    return text


def parse_toml(text: str, label: str = '') -> dict:
    """Parse TOML text with tomllib (E001) and apply rule E002: every loaded string occurs verbatim in
    the text and holds no control character other than the newline."""
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError as exc:
        found = re.search(r'line (\d+)', str(exc))
        raise ContentError(f'TOML illisible : {exc}', label, int(found.group(1)) if found else 0,
                           code='E001') from None
    last = 0   # the strings come in the order of the file: look from the previous one first
    for where, value in _iter_strings(data, ''):
        bad = _CONTROL_RE.search(value)
        if bad is not None:
            raise ContentError(f'la chaîne « {where} » contient le caractère de contrôle U+{ord(bad.group()):04X} : '
                               "seul le retour à la ligne est permis ; écris le texte entre apostrophes simples "
                               '(§3.1, règle 1)', label, _guess_line(text, value, where), code='E002')
        found_at = text.find(value, last)
        if found_at >= 0:
            last = found_at
        elif value not in text:
            raise ContentError(f'la chaîne « {where} » ne figure pas telle quelle dans le fichier : une séquence '
                               "d'échappement entre guillemets doubles (\\n, \\t, \\f…) a changé le texte ; écris-la "
                               "entre apostrophes simples ('…' ou '''…''') (§3.1, règle 1)",
                               label, _guess_line(text, value, where), code='E002')
    return data


def load_toml(path: Path) -> dict:
    """Read UTF-8 bytes, reject BOM, CRLF and tabs, parse with tomllib, apply rule E002 (verbatim strings)."""
    return parse_toml(read_content_text(Path(path)), str(path))


def _read_toml(path: Path, label: str) -> tuple[dict, list[str]]:
    text = read_content_text(path, label)
    return parse_toml(text, label), text.split('\n')


def _iter_strings(value: object, where: str) -> Iterator[tuple[str, str]]:
    if isinstance(value, str):
        yield where, value
    elif isinstance(value, dict):
        for key, sub in value.items():
            yield from _iter_strings(sub, f'{where}.{key}' if where else str(key))
    elif isinstance(value, list):
        for index, sub in enumerate(value, 1):
            yield from _iter_strings(sub, f'{where}[{index}]')


def _guess_line(text: str, value: str, where: str = '') -> int:
    """Line of a string that does not occur verbatim (E002), 0 when it cannot be found.

    The loaded value differs from its source only around escapes, so it is searched by its pieces
    between control characters, backslashes and double quotes, longest first (\\frac loads as U+000C
    followed by 'rac', which is findable); an occurrence on a line holding a double quote wins. When
    no piece of three characters or more is findable, the line of the key `name =` is returned."""
    pieces = [piece for piece in re.split(r'[\x00-\x1f\x7f"\\]+', value) if len(piece.strip()) >= 3]
    pieces.sort(key=len, reverse=True)
    for piece in pieces[:8]:
        first = -1
        for found in re.finditer(re.escape(piece), text):
            start = text.rfind('\n', 0, found.start()) + 1
            end = text.find('\n', found.end())
            line = text[start:end if end >= 0 else len(text)]
            if '"' in line:
                return text.count('\n', 0, found.start()) + 1
            if first < 0:
                first = found.start()
        if first >= 0:
            return text.count('\n', 0, first) + 1
    key = re.sub(r'\[\d+\]', '', where).rsplit('.', 1)[-1]
    if key:
        found = re.search(r'^[ ]*["\']?' + re.escape(key) + r'["\']?[ ]*=', text, re.MULTILINE)
        if found is not None:
            return text.count('\n', 0, found.start()) + 1
    return 0


# --- Schema helpers (E003, E004, E010) ----------------------------------------------------------------

class _Ctx:
    """Where fields are read: file label, raw lines (line numbers), description, line, soft list.

    With soft=None a problem raises ContentError; otherwise it is appended to soft and the getter
    returns its default (used to keep a faulty fiche, §3.12)."""

    __slots__ = ('label', 'lines', 'desc', 'line', 'soft')

    def __init__(self, label: str, lines: Sequence[str], desc: str = '', line: int = 0,
                 soft: list[ContentError] | None = None) -> None:
        self.label = label
        self.lines = lines
        self.desc = desc
        self.line = line
        self.soft = soft

    def find(self, needle: str) -> int:
        start = max(self.line, 1) - 1
        for index in list(range(start, len(self.lines))) + list(range(0, start)):
            if needle in self.lines[index]:
                return index + 1
        return 0

    def child(self, desc: str, needle: str | None = None, *, strict: bool = False) -> _Ctx:
        line = (self.find(needle) or self.line) if needle else self.line
        return _Ctx(self.label, self.lines, desc, line, None if strict else self.soft)

    def key_line(self, key: str) -> int:
        name = re.escape(key)
        pattern = re.compile(r'\s*(?:' + name + r'\s*=|\[\[?' + name + r'[\].])')
        for index in range(max(self.line, 1) - 1, len(self.lines)):
            if pattern.match(self.lines[index]):
                return index + 1
        return self.line

    def error(self, message: str, *, key: str | None = None, code: str = 'E003') -> ContentError:
        text = f'{self.desc} : {message}' if self.desc else message
        return ContentError(text, self.label, self.key_line(key) if key else self.line, code=code)

    def fail(self, message: str, *, key: str | None = None, code: str = 'E003', default: Any = None) -> Any:
        error = self.error(message, key=key, code=code)
        if self.soft is None:
            raise error
        self.soft.append(error)
        return default


_KIND_FR = {
    'str': 'une chaîne', 'int': 'un entier', 'bool': 'un booléen (true ou false)', 'num': 'un nombre',
    'str_list': 'une liste de chaînes', 'int_list': "une liste d'entiers", 'table': 'une table',
    'table_list': 'une liste de tables [[…]]',
}


def _describe(value: object) -> str:
    if isinstance(value, bool):
        return 'un booléen'
    if isinstance(value, int):
        return 'un entier'
    if isinstance(value, float):
        return 'un nombre décimal'
    if isinstance(value, str):
        return 'une chaîne'
    if isinstance(value, list):
        return 'une liste'
    if isinstance(value, dict):
        return 'une table'
    return type(value).__name__


def _convert(value: object, kind: str) -> tuple[bool, Any]:
    if kind == 'str':
        return isinstance(value, str), value
    if kind == 'int':
        return isinstance(value, int) and not isinstance(value, bool), value
    if kind == 'bool':
        return isinstance(value, bool), value
    if kind == 'num':
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return False, value
        number = float(value)
        return math.isfinite(number), number
    if kind == 'str_list':
        ok = isinstance(value, list) and all(isinstance(element, str) for element in value)
        return ok, tuple(value) if ok else value          # type: ignore[arg-type]
    if kind == 'int_list':
        ok = isinstance(value, list) and all(isinstance(element, int) and not isinstance(element, bool)
                                             for element in value)
        return ok, tuple(value) if ok else value          # type: ignore[arg-type]
    if kind == 'table':
        return isinstance(value, dict), value
    if kind == 'table_list':
        return isinstance(value, list) and all(isinstance(element, dict) for element in value), value
    raise ValueError(kind)


def _get(data: Mapping[str, Any], key: str, ctx: _Ctx, kind: str, *, required: bool = False,
         default: Any = None, allowed: Sequence[object] | None = None, pattern: str | None = None,
         lo: float | None = None, hi: float | None = None, nonempty: bool = False) -> Any:
    """Read one field with its type, allowed values, id regex, range and non-emptiness (E003, E010)."""
    if key not in data:
        if required:
            return ctx.fail(f'champ obligatoire « {key} » absent', default=default)
        return default
    ok, value = _convert(data[key], kind)
    if not ok:
        return ctx.fail(f'« {key} » doit être {_KIND_FR[kind]}, pas {_describe(data[key])}', key=key,
                        default=default)
    values = value if kind.endswith('_list') else (value,)
    if allowed is not None:
        for element in values:
            if element not in allowed:
                listed = ', '.join(str(option) for option in allowed)
                return ctx.fail(f'valeur « {element} » non admise pour « {key} » (valeurs admises : {listed})',
                                key=key, default=default)
    if pattern is not None:
        for element in values:
            if not is_id(pattern, element):
                return ctx.fail(f"« {element} » n'est pas un identifiant valide pour « {key} » "
                                f'({_PATTERN_FR.get(pattern, pattern)})', key=key, code='E010', default=default)
    if kind in ('int', 'num') and ((lo is not None and value < lo) or (hi is not None and value > hi)):
        bounds = f'entre {lo:g} et {hi:g}' if lo is not None and hi is not None else (
            f'au moins {lo:g}' if lo is not None else f'au plus {hi:g}')
        return ctx.fail(f'« {key} » vaut {value:g} : attendu {bounds}', key=key, default=default)
    if nonempty and (not value or (isinstance(value, str) and not value.strip())):
        return ctx.fail(f'« {key} » ne doit pas être vide', key=key, default=default)
    return value


def _check_keys(data: Mapping[str, Any], allowed: Sequence[str] | frozenset[str] | set[str], ctx: _Ctx, *,
                misplaced: frozenset[str] = frozenset(), table: str = '') -> None:
    """Unknown fields (E003); a top-level key of the file found inside a table is E004 (§3.1, rule 3)."""
    for key in data:
        if key in allowed:
            continue
        if key in misplaced:
            ctx.fail(f'la clé « {key} » est rattachée à la table {table} : toute clé de premier niveau se place '
                     'avant le premier en-tête de table (§3.1, règle 3)', key=key, code='E004')
        else:
            hint = (" (une clé écrite après un en-tête de table est rattachée à cette table, §3.1, règle 3)"
                    if table else '')
            ctx.fail(f'champ inconnu « {key} »{hint}', key=key)


def _id_needle(entry: Mapping[str, Any], key: str = 'id') -> str | None:
    value = entry.get(key)
    return f"'{value}'" if isinstance(value, str) and value else None


def _each(entries: Sequence[Mapping[str, Any]] | None, ctx: _Ctx, label: str,
          build: Callable[[Mapping[str, Any], _Ctx], Any], *, key: str = 'id') -> list[Any]:
    """Build every entry of an array of tables; in soft mode a faulty entry is skipped and recorded."""
    out: list[Any] = []
    for index, entry in enumerate(entries or (), 1):
        name = entry.get(key) if isinstance(entry.get(key), str) else None
        sub = ctx.child(f'{label} {name}' if name else f'{label} n° {index}', _id_needle(entry, key), strict=True)
        try:
            out.append(build(entry, sub))
        except ContentError as error:
            if ctx.soft is None:
                raise
            ctx.soft.append(error)
    return out


# --- Value sets (§3.4, E038) -------------------------------------------------------------------------

def value_to_latex(value: str) -> str:
    """French LaTeX of a value-set machine string (§3.4): '-3' -> '-3', '0.5' -> '0{,}5',
    '2/3' -> '\\dfrac{2}{3}', '1500' -> '1\\,500' (thin-space groups from 1000 on); ValueError otherwise."""
    if not isinstance(value, str) or not _VALUE_RE.match(value):
        raise ValueError(f'valeur de jeu invalide : {value!r}')
    sign = '-' if value.startswith('-') else ''
    body = value[1:] if sign else value
    if '/' in body:
        numerator, denominator = body.split('/')
        return f'{sign}\\dfrac{{{_group_digits(numerator)}}}{{{_group_digits(denominator)}}}'
    whole, _, decimals = body.partition('.')
    return sign + _group_digits(whole) + ('{,}' + decimals if decimals else '')


def _group_digits(digits: str) -> str:
    if int(digits) < 1000:
        return digits
    head = len(digits) % 3 or 3
    groups = [digits[:head]] + [digits[index:index + 3] for index in range(head, len(digits), 3)]
    return '\\,'.join(groups)


def placeholders(text: str) -> list[str]:
    """Names of the <<name>> placeholders of a text, in order of appearance (repeats included)."""
    return [match.group(1) for match in PLACEHOLDER_RE.finditer(text)]


_FENCE_RE = re.compile(r'(?P<fence>`{3,}|~{3,})(?P<info>.*)\Z')


def _fence_open(line: str) -> tuple[str, int, str] | None:
    match = _FENCE_RE.match(line)
    if match is None:
        return None
    fence = match.group('fence')
    if fence[0] == '`' and '`' in match.group('info'):
        return None
    return fence[0], len(fence), match.group('info').strip()


def _fence_closes(line: str, char: str, length: int) -> bool:
    stripped = line.rstrip(' ')
    return len(stripped) >= length and stripped == char * len(stripped)


def code_spans(text: str) -> list[tuple[int, int]]:
    """(start, end) offsets of the fenced code blocks and inline code spans of a Markdown text,
    delimiters included (rule 6 of §3.1: code is not prose)."""
    spans: list[tuple[int, int]] = []
    fence: tuple[str, int, int] | None = None
    offset = 0
    if '`' not in text and '~~~' not in text:
        return spans
    for line in text.split('\n'):
        end = offset + len(line)
        if fence is None:
            opened = _fence_open(line)
            if opened is not None:
                fence = (opened[0], opened[1], offset)
        elif _fence_closes(line, fence[0], fence[1]):
            spans.append((fence[2], end))
            fence = None
        offset = end + 1
    if fence is not None:
        spans.append((fence[2], len(text)))
    blocks = list(spans)
    index = text.find('`')
    while index >= 0:   # from one backtick to the next: every other character is skipped at once
        inside = next((stop for start, stop in blocks if start <= index < stop), None)
        if inside is None:
            run = len(text[index:]) - len(text[index:].lstrip('`'))
            closing = re.compile(r'(?<!`)`{%d}(?!`)' % run).search(text, index + run)
            if closing is not None:
                spans.append((index, closing.end()))
            inside = index + run if closing is None else closing.end()
        index = text.find('`', inside)
    return sorted(spans)


def math_spans(text: str) -> list[tuple[int, int]]:
    """(start, end) offsets of the content of every $…$ and $$…$$ outside code (delimiters excluded);
    a backslash escapes the next character; an unclosed $ opens nothing."""
    spans: list[tuple[int, int]] = []
    if '$' not in text:
        return spans
    code = code_spans(text)
    index, size = 0, len(text)
    while index < size:
        inside = next((stop for start, stop in code if start <= index < stop), None)
        if inside is not None:
            index = inside
            continue
        char = text[index]
        if char == '\\':
            index += 2
            continue
        if char == '$':
            delimiter = '$$' if text.startswith('$$', index) else '$'
            cursor = index + len(delimiter)
            while cursor < size and not text.startswith(delimiter, cursor):
                cursor += 2 if text[cursor] == '\\' else 1
            if cursor >= size:
                index += 1
                continue
            spans.append((index + len(delimiter), cursor))
            index = cursor + len(delimiter)
            continue
        index += 1
    return spans


def _is_text(table: Mapping[str, Any], key: str) -> bool:
    """`key` of this table holds French text: the lines of a program to put in order are not."""
    return key in TEXT_FIELDS and not (key == 'elements' and table.get('forme') == CODE)


def _walk(value: object, where: str, text: bool) -> Iterator[tuple[str, bool, str]]:
    """(key path, is a text field, string) for every string of a question record."""
    if isinstance(value, str):
        yield where, text, value
    elif isinstance(value, dict):
        for key, sub in value.items():
            yield from _walk(sub, f'{where}.{key}' if where else str(key), _is_text(value, key))
    elif isinstance(value, list):
        for index, sub in enumerate(value, 1):
            yield from _walk(sub, f'{where}[{index}]', text)


def _in_spans(match: re.Match[str], spans: Sequence[tuple[int, int]]) -> bool:
    return any(start <= match.start() and match.end() <= stop for start, stop in spans)


def _program_spans(text: str) -> list[tuple[int, int]]:
    """The code of a text where a value is written as in a program. Code with a « $ » is not: `$<<a>>$` is maths put
    between backquotes by mistake."""
    return [(start, stop) for start, stop in code_spans(text) if '$' not in text[start:stop]]


def _render_text(text: str, values: Mapping[str, str]) -> tuple[str, list[tuple[int, int]]]:
    """(text with its values, where a value was written in maths): LaTeX in $…$, as written in `code`."""
    pieces: list[str] = []
    inserted: list[tuple[int, int]] = []
    cursor = position = 0
    code = _program_spans(text)
    for match in PLACEHOLDER_RE.finditer(text):
        pieces.append(text[position:match.start()])
        cursor += match.start() - position
        rendered = values[match.group(1)]
        if not _in_spans(match, code):
            rendered = value_to_latex(rendered)
            inserted.append((cursor, cursor + len(rendered)))
        pieces.append(rendered)
        cursor += len(rendered)
        position = match.end()
    pieces.append(text[position:])
    return ''.join(pieces), inserted


def _check_exponents(text: str, values: Mapping[str, str], item_id: str, where: str) -> None:
    """E038, review addition to the four sign patterns of §3.4 (same intent: a substituted text must
    read as the key means). A placeholder right after `^` or `_` takes its first character only as
    exponent or index (`x^<<n>>` with n = '12' shows x¹2, with '-2' shows x⁻2, '2/3' breaks KaTeX);
    a negative value right before `^` reads as minus a power (`<<a>>^2` with a = '-3' shows -3²,
    which is -9, not 9)."""
    code = _program_spans(text)
    for match in PLACEHOLDER_RE.finditer(text):
        if _in_spans(match, code):
            continue
        name = match.group(1)
        value = values[name]
        rendered = value_to_latex(value)
        before = text[:match.start()].rstrip(' ')
        if before.endswith(('^', '_')) and len(rendered) > 1:
            mark = before[-1]
            raise ContentError(f'{item_id} : <<{name}>> = « {value} » juste après « {mark} » dans « {where} » : seul '
                               f'son premier caractère serait en {"exposant" if mark == "^" else "indice"} ; '
                               f'écris {mark}{{<<{name}>>}}', code='E038')
        if value.startswith('-') and text[match.end():].lstrip(' ').startswith('^'):
            raise ContentError(f'{item_id} : <<{name}>> = « {value} » juste avant « ^ » dans « {where} » : '
                               f'« {rendered}^… » se lit « -({rendered[1:]}^…) » ; écris \\left(<<{name}>>\\right)^… '
                               'ou choisis une valeur positive', code='E038')


def _substitute(value: object, values: Mapping[str, str], item_id: str, where: str, text: bool) -> object:
    if isinstance(value, str):
        if '<<' not in value:
            return value
        if not text:
            return PLACEHOLDER_RE.sub(lambda match: values[match.group(1)], value)
        _check_exponents(value, values, item_id, where)
        rendered, inserted = _render_text(value, values)
        for match in _SIGN_RE.finditer(rendered):
            if any(match.start() <= stop and match.end() >= start for start, stop in inserted):
                snippet = rendered[max(0, match.start() - 12):match.end() + 12].replace('\n', ' ')
                raise ContentError(f'{item_id} : après substitution, « {match.group()} » dans « {where} » '
                                   f'(…{snippet}…) : choisis des valeurs qui se lisent sans double signe '
                                   '(« + - », « - - », « \\times - » et « = + » sont refusés)', code='E038')
        return rendered
    if isinstance(value, dict):
        return {key: _substitute(sub, values, item_id, f'{where}.{key}' if where else str(key), _is_text(value, key))
                for key, sub in value.items()}
    if isinstance(value, list):
        return [_substitute(sub, values, item_id, f'{where}[{index}]', text) for index, sub in enumerate(value, 1)]
    return value


def expand_value_sets(question: Mapping[str, object], question_id: str) -> list[tuple[str, int | None, dict]]:
    """Return (item id, jeu index, substituted record) for each value set, or one record without suffix.

    `question` is a raw [[question]] (or exam [[question.variante]]) table; the records returned are
    deep copies without the 'jeu' key. Item ids: question + '/k' ('MATH-101.C2.E07/2'), an exam
    variant + 'k' ('MATH-101.X.Q07/a2'). Raises ContentError (code E038, or E003 for a malformed
    [[…jeu]] table) for every value-set rule of §3.4 and §11.2."""
    record = {key: value for key, value in question.items() if key != 'jeu'}
    jeux = question.get('jeu', [])
    if not isinstance(jeux, list) or not all(isinstance(jeu, dict) for jeu in jeux):
        raise ContentError(f'{question_id} : « jeu » doit être une liste de tables [[…jeu]]', code='E003')
    uses: dict[str, str] = {}
    for where, _text, string in _walk(record, '', False):
        for name in placeholders(string):
            uses.setdefault(name, where)
    if not jeux:
        if uses:
            name, where = next(iter(uses.items()))
            raise ContentError(f'{question_id} : espace réservé <<{name}>> dans « {where} » sans jeu de valeurs '
                               '[[…jeu]]', code='E038')
        return [(question_id, None, copy.deepcopy(record))]
    if len(jeux) > rules.VALUE_SETS_MAX:
        raise ContentError(f'{question_id} : {len(jeux)} jeux de valeurs, au plus {rules.VALUE_SETS_MAX}',
                           code='E038')
    names: set[str] | None = None
    sets: list[dict[str, str]] = []
    for number, jeu in enumerate(jeux, 1):
        unknown = [key for key in jeu if key != 'valeurs']
        if unknown:
            raise ContentError(f'{question_id}, jeu {number} : champ inconnu « {unknown[0]} » (seul « valeurs » '
                               'est permis)', code='E003')
        valeurs = jeu.get('valeurs')
        if not isinstance(valeurs, dict):
            raise ContentError(f'{question_id}, jeu {number} : « valeurs » doit être une table en ligne '
                               "{ nom = 'valeur' }", code='E038')
        if not valeurs:
            raise ContentError(f'{question_id}, jeu {number} : jeu de valeurs vide', code='E038')
        for name, value in valeurs.items():
            if not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', name):
                raise ContentError(f'{question_id}, jeu {number} : nom « {name} » invalide (lettres, chiffres, _)',
                                   code='E038')
            if not isinstance(value, str):
                raise ContentError(f"{question_id}, jeu {number} : la valeur de « {name} » s'écrit entre apostrophes "
                                   f"('{value}'), c'est une chaîne machine", code='E038')
            if not _VALUE_RE.match(value) or ('/' in value and int(value.split('/')[1]) == 0):
                raise ContentError(f"{question_id}, jeu {number} : « {name} » = « {value} » n'est ni un entier, ni un "
                                   "décimal avec un point, ni une fraction p/q", code='E038')
        if names is None:
            names = set(valeurs)
        elif set(valeurs) != names:
            raise ContentError(f'{question_id}, jeu {number} : noms {sorted(valeurs)} différents de ceux du jeu 1 '
                               f'{sorted(names)}', code='E038')
        sets.append(dict(valeurs))
    assert names is not None
    missing = [name for name in uses if name not in names]
    if missing:
        raise ContentError(f'{question_id} : espace réservé <<{missing[0]}>> (« {uses[missing[0]]} ») sans valeur '
                           'dans les jeux', code='E038')
    unused = sorted(name for name in names if name not in uses)
    if unused:
        raise ContentError(f'{question_id} : la valeur « {unused[0]} » des jeux n\'est utilisée nulle part',
                           code='E038')
    for where, text, string in _walk(record, '', False):
        if not text or '<<' not in string:
            continue
        spans = math_spans(string) + _program_spans(string)
        for match in PLACEHOLDER_RE.finditer(string):
            if not _in_spans(match, spans):
                raise ContentError(f'{question_id} : espace réservé <<{match.group(1)}>> hors des maths dans '
                                   f'« {where} » : dans un texte, il s\'écrit entre $…$, ou entre `…` dans du code',
                                   code='E038')
    expanded: list[tuple[str, int | None, dict]] = []
    for number, values in enumerate(sets, 1):
        item_id = f'{question_id}{number}' if '/' in question_id else f'{question_id}/{number}'
        substituted = _substitute(record, values, item_id, '', False)
        expanded.append((item_id, number, substituted))          # type: ignore[arg-type]
    return expanded


# --- Lessons (§3.3: E020, E050, E053) -----------------------------------------------------------------

_HEADING_RE = re.compile(r'(#{1,6})(?=\s|\Z)')
# Matched against lines stripped of trailing spaces: a lazy group before ` *\Z` is quadratic on long runs
# of inner spaces (review fix).
_OPEN_RE = re.compile(r':::(?P<type>[^\s:]+)(?: +(?P<attrs>.*))?\Z')
_CLOSE_RE = re.compile(r':::\s*\Z')
_ATTR_RE = re.compile(r'([a-z_]+)=("[^"]*"|[^\s"]+)')
_CITATION_RE = re.compile(r'- +\[(?P<ref>[^\]]*)\] +couvre *: *(?P<couvre>.*)\Z')
_NONE_RE = re.compile(r'- +aucune *: *(?P<raison>.*)\Z')


def _match_section(line: str) -> tuple[str, str] | None:
    """(titre, sid) of a heading « ## Titre {#S1} », or None when malformed.

    Same reading as the pattern `## +(?P<titre>.*?) *\\{#(?P<sid>[^}]*)\\} *\\Z` (the titre may keep
    surrounding spaces, the caller strips it), scanned in linear time: that pattern backtracks
    cubically on a heading made of thousands of spaces (review fix)."""
    if not line.startswith('## '):
        return None
    stripped = line.rstrip(' ')
    end = len(stripped) - 1
    if end < 3 or stripped[end] != '}':
        return None
    start = stripped.find('{#', max(stripped.rfind('}', 0, end) + 1, 3), end)
    if start < 0:
        return None
    return stripped[3:start], stripped[start + 2:end]


def _strip_blank(lines: Sequence[tuple[int, str]]) -> tuple[str, int]:
    """Body of numbered lines without leading and trailing blank lines, and its first line number."""
    start, stop = 0, len(lines)
    while start < stop and not lines[start][1].strip():
        start += 1
    while stop > start and not lines[stop - 1][1].strip():
        stop -= 1
    if start == stop:
        return '', lines[0][0] if lines else 0
    return '\n'.join(line for _, line in lines[start:stop]), lines[start][0]


def split_example(body: str) -> tuple[str, str]:
    """(statement, solution) of an `exemple` block: the text before and after the single line
    '--- solution ---'; ContentError (E020, line relative to the body) otherwise."""
    lines = body.split('\n')
    marks = [index for index, line in enumerate(lines) if line.strip() == SOLUTION_SEPARATOR]
    if len(marks) != 1:
        problem = 'sans' if not marks else f'avec {len(marks)} lignes'
        raise ContentError(f'bloc exemple {problem} « {SOLUTION_SEPARATOR} » : une seule ligne de séparation sépare '
                           "l'énoncé de la résolution", None, (marks[1] + 1) if len(marks) > 1 else 1, code='E020')
    mark = marks[0]
    return '\n'.join(lines[:mark]).strip('\n'), '\n'.join(lines[mark + 1:]).strip('\n')


def split_python_block(body: str) -> tuple[str, str | None]:
    """(code, expected output or None) of a lesson `python` block: one ```python fence, optionally
    followed by one ```sortie fence, nothing else; ContentError (E020, line relative to the body)."""
    lines = body.split('\n')
    index = 0

    def skip_blank(position: int) -> int:
        while position < len(lines) and not lines[position].strip():
            position += 1
        return position

    def read_fence(position: int, info: str) -> tuple[str, int]:
        opened = _fence_open(lines[position])
        if opened is None or opened[2] != info:
            raise ContentError(f'bloc python : ligne inattendue, attendu un bloc ```{info}', None, position + 1,
                               code='E020')
        char, length, _ = opened
        for cursor in range(position + 1, len(lines)):
            if _fence_closes(lines[cursor], char, length):
                return '\n'.join(lines[position + 1:cursor]), cursor + 1
        raise ContentError(f'bloc python : le bloc ```{info} n\'est pas fermé', None, position + 1, code='E020')

    index = skip_blank(index)
    if index >= len(lines):
        raise ContentError('bloc python vide : il contient un bloc ```python, puis éventuellement un bloc ```sortie',
                           None, 1, code='E020')
    code, index = read_fence(index, 'python')
    index = skip_blank(index)
    sortie: str | None = None
    if index < len(lines):
        sortie, index = read_fence(index, 'sortie')
        index = skip_blank(index)
    if index < len(lines):
        raise ContentError('bloc python : texte après le bloc ```sortie (seuls un bloc ```python puis un bloc '
                           '```sortie facultatif sont permis)', None, index + 1, code='E020')
    return code, sortie


class _LessonParser:
    """The line grammar of §3.3 (one pass, then the cross-block checks)."""

    def __init__(self, text: str, chapter_id: str) -> None:
        self.lines = text.split('\n')
        self.chapter_id = chapter_id
        self.sections: list[tuple[str, str, list[Block], int]] = []
        self.block: dict[str, Any] | None = None
        self.text: list[tuple[int, str]] = []
        self.fence: tuple[str, int, int] | None = None
        self.singletons: dict[str, tuple[int, int]] = {}     # type -> (section index, line)
        self.block_ids: dict[str, int] = {}                   # definition / propriete id -> line
        self.properties: set[str] = set()
        self.demonstrations: list[tuple[str, int]] = []
        self.checkpoint_ids: set[str] = set()
        self.checkpoints: list[Checkpoint] = []
        self.citations: list[Citation] = []

    @staticmethod
    def fail(message: str, line: int, code: str = 'E020') -> None:
        raise ContentError(message, None, line, code=code)

    def run(self) -> Lesson:
        for number, line in enumerate(self.lines, 1):
            if self.fence is not None:
                self.append(number, line)
                if _fence_closes(line, self.fence[0], self.fence[1]):
                    self.fence = None
                continue
            opened = _fence_open(line)
            if opened is not None:
                if self.block is None and not self.sections:
                    self.fail('texte avant la première section : la leçon commence par « ## Titre {#S1} »', number)
                self.fence = (opened[0], opened[1], number)
                self.append(number, line)
                continue
            if _HEADING_RE.match(line):
                self.heading(number, line)
            elif line.startswith(':::'):
                if _CLOSE_RE.match(line):
                    self.close_block(number)
                else:
                    self.open_block(number, line)
            elif self.block is not None:
                self.block['lines'].append((number, line))
            elif not self.sections:
                if line.strip():
                    self.fail('texte avant la première section : la leçon commence par « ## Titre {#S1} »', number)
            else:
                self.text.append((number, line))
        if self.fence is not None:
            self.fail(f'bloc de code ouvert ligne {self.fence[2]} et jamais fermé', self.fence[2])
        if self.block is not None:
            self.fail(f'bloc :::{self.block["type"]} ouvert ligne {self.block["line"]} et jamais fermé par « ::: »',
                      self.block['line'])
        self.flush_text()
        for target, line in self.demonstrations:
            if target not in self.properties:
                self.fail(f'demonstration de={target} : aucune propriete id={target} dans cette leçon', line)
        last = len(self.sections) - 1
        for block_type in ('resume', 'references'):
            if block_type in self.singletons and self.singletons[block_type][0] != last:
                self.fail(f'le bloc :::{block_type} se place dans la dernière section', self.singletons[block_type][1])
        sections = tuple(Section(f'{self.chapter_id}.{sid}', titre, tuple(blocks))
                         for sid, titre, blocks, _ in self.sections)
        return Lesson(self.chapter_id, sections, tuple(self.checkpoints), tuple(self.citations))

    def append(self, number: int, line: str) -> None:
        if self.block is not None:
            self.block['lines'].append((number, line))
        else:
            self.text.append((number, line))

    def flush_text(self) -> None:
        body, first = _strip_blank(self.text)
        self.text = []
        if body and self.sections:
            self.sections[-1][2].append(Block('texte', {}, body, first))

    def heading(self, number: int, line: str) -> None:
        match = _HEADING_RE.match(line)
        assert match is not None
        level = len(match.group(1))
        if self.block is not None:
            self.fail(f'titre « {line.strip()} » dans le bloc :::{self.block["type"]} ouvert ligne {self.block["line"]} : '
                      'un bloc ne traverse jamais une section, ferme-le par « ::: »', number)
        if level != 2:
            self.fail(f'titre de niveau {level} interdit : seuls les titres « ## Titre {{#Sn}} » ouvrent une section '
                      '(les autres niveaux ne sont permis que dans un bloc de code)', number)
        section = _match_section(line)
        if section is None:
            self.fail('titre de section mal formé : attendu « ## Titre {#S1} »', number)
            return
        expected = f'S{len(self.sections) + 1}'
        if section[1] != expected:
            self.fail(f'identifiant de section « {section[1]} » : attendu « {expected} » '
                      '(S1, S2, … dans l\'ordre, sans trou)', number)
        titre = section[0].strip()
        if not titre:
            self.fail('titre de section vide', number)
        self.flush_text()
        self.sections.append((expected, titre, [], number))

    def open_block(self, number: int, line: str) -> None:
        match = _OPEN_RE.match(line.rstrip(' '))
        if match is None:
            self.fail('ligne « ::: » mal formée : « :::type attr=valeur » ouvre un bloc, « ::: » seul le ferme', number)
            return
        block_type = match.group('type')
        if self.block is not None:
            self.fail(f'bloc :::{block_type} ouvert alors que le bloc :::{self.block["type"]} de la ligne '
                      f'{self.block["line"]} n\'est pas fermé : les blocs ne s\'imbriquent pas', number)
        if not self.sections:
            self.fail('bloc avant la première section : la leçon commence par « ## Titre {#S1} »', number)
        if block_type not in BLOCK_ATTRIBUTES:
            hint = ' (le texte du cours s\'écrit hors bloc)' if block_type == 'texte' else ''
            self.fail(f'type de bloc inconnu « {block_type} »{hint} ; types admis : {", ".join(BLOCK_ATTRIBUTES)}',
                      number)
        attrs = self.attributes(match.group('attrs') or '', number)
        required, optional = BLOCK_ATTRIBUTES[block_type]
        for key in attrs:
            if key not in required and key not in optional:
                self.fail(f'attribut « {key} » inconnu pour le bloc :::{block_type}', number)
        for key in required:
            if not attrs.get(key, '').strip():
                self.fail(f'attribut obligatoire « {key} » absent du bloc :::{block_type}', number)
        self.check_block(block_type, attrs, number)
        self.flush_text()
        self.block = {'type': block_type, 'attrs': attrs, 'lines': [], 'line': number}

    def attributes(self, text: str, number: int) -> dict[str, str]:
        attrs: dict[str, str] = {}
        rest = text.strip()
        while rest:
            match = _ATTR_RE.match(rest)
            if match is None:
                self.fail(f'attribut mal formé : « {rest} » (forme attendue : nom=valeur ou nom="valeur avec espaces")',
                          number)
                return attrs
            key, raw = match.group(1), match.group(2)
            if key in attrs:
                self.fail(f'attribut « {key} » répété', number)
            attrs[key] = raw[1:-1] if raw.startswith('"') else raw
            rest = rest[match.end():]
            if rest and not rest[0].isspace():
                self.fail(f'attribut mal formé près de « {rest} » (sépare les attributs par une espace)', number)
            rest = rest.lstrip()
        return attrs

    def check_block(self, block_type: str, attrs: Mapping[str, str], number: int) -> None:
        section_index = len(self.sections) - 1
        if block_type in ('presentation', 'objectifs', 'resume', 'references'):
            if block_type in self.singletons:
                self.fail(f'un seul bloc :::{block_type} par leçon (déjà un ligne {self.singletons[block_type][1]})',
                          number)
            if block_type in ('presentation', 'objectifs') and section_index != 0:
                self.fail(f'le bloc :::{block_type} se place dans la section S1', number)
            self.singletons[block_type] = (section_index, number)
        if block_type in ('definition', 'propriete') and 'id' in attrs:
            block_id = attrs['id']
            if not _BLOCK_ID_RE.match(block_id):
                self.fail(f'identifiant de bloc « {block_id} » invalide (minuscules, chiffres et tirets, ex. '
                          'prop-produit)', number)
            if block_id in self.block_ids:
                self.fail(f'identifiant de bloc « {block_id} » déjà employé ligne {self.block_ids[block_id]}', number)
            self.block_ids[block_id] = number
            if block_type == 'propriete':
                self.properties.add(block_id)
        if block_type == 'propriete' and 'admis' in attrs and not is_id('reference', attrs['admis']):
            self.fail(f'admis="{attrs["admis"]}" : identifiant de référence invalide', number)
        if block_type == 'demonstration':
            self.demonstrations.append((attrs['de'], number))
        if block_type == 'finance':
            has_facts, has_reason = bool(attrs.get('faits', '').strip()), bool(attrs.get('sans_donnees', '').strip())
            if not has_facts and not has_reason:
                self.fail('bloc :::finance sans faits="id,id" ni sans_donnees="raison" (un des deux est obligatoire)',
                          number, code='E050')
            if has_facts and has_reason:
                self.fail('bloc :::finance : faits et sans_donnees s\'excluent', number)
            if has_facts:
                for fact in attrs['faits'].split(','):
                    if not is_id('fact', fact.strip()):
                        self.fail(f'faits="{attrs["faits"]}" : « {fact.strip()} » n\'est pas un identifiant de fait',
                                  number)
        if block_type == 'point':
            self.check_point(attrs, number)

    def check_point(self, attrs: Mapping[str, str], number: int) -> None:
        point_id, point_type = attrs['id'], attrs['type']
        if not _CHECKPOINT_ID_RE.match(point_id):
            self.fail(f'point id={point_id} : identifiant attendu P1, P2, …', number)
        if point_id in self.checkpoint_ids:
            self.fail(f'point id={point_id} répété dans la leçon', number)
        self.checkpoint_ids.add(point_id)
        if point_type not in CHECKPOINT_TYPES:
            self.fail(f'point type={point_type} : types admis {", ".join(CHECKPOINT_TYPES)}', number)
        for key in ('tolerance', 'unite', 'forme', 'variables', 'strict'):
            if key in attrs and (key not in ANSWER_FIELDS[point_type] or (key, point_type) == ('forme', 'texte')):
                self.fail(f'point : l\'attribut « {key} » ne s\'emploie pas avec type={point_type}', number)
        if 'strict' in attrs and attrs['strict'] not in ('true', 'false'):
            self.fail(f'point strict="{attrs["strict"]}" : valeurs admises true, false', number)
        if 'forme' in attrs and attrs['forme'] not in FORMES[point_type]:
            self.fail(f'point forme={attrs["forme"]} : formes admises {", ".join(FORMES[point_type])}', number)
        if 'unite' in attrs and not 0 < len(attrs['unite']) <= rules.UNIT_MAX_CHARS:
            self.fail(f'point unite="{attrs["unite"]}" : au plus {rules.UNIT_MAX_CHARS} caractères', number)
        if 'variables' in attrs:
            letters = [letter.strip() for letter in attrs['variables'].split(',')]
            if not all(_LETTER_RE.match(letter) for letter in letters):
                self.fail(f'point variables="{attrs["variables"]}" : des lettres séparées par des virgules', number)
        if point_type == 'texte' and not all(answer.strip() for answer in attrs['reponse'].split('|')):
            self.fail('point type=texte : réponse vide entre deux « | »', number)

    def close_block(self, number: int) -> None:
        if self.block is None:
            self.fail('« ::: » ferme un bloc qui n\'est pas ouvert', number)
            return
        block, self.block = self.block, None
        block_type, attrs, opened = block['type'], block['attrs'], block['line']
        body, first = _strip_blank(block['lines'])
        if not body:
            self.fail(f'bloc :::{block_type} vide', opened)
        if block_type == 'exemple':
            try:
                split_example(body)
            except ContentError as error:
                self.fail(error.message, opened)
        elif block_type == 'python':
            try:
                split_python_block(body)
            except ContentError as error:
                self.fail(error.message, first + error.line - 1 if error.line else opened)
        elif block_type == 'point':
            self.add_checkpoint(attrs, body)
        elif block_type == 'references':
            self.add_citations(block['lines'])
        self.sections[-1][2].append(Block(block_type, dict(attrs), body, opened))

    def add_checkpoint(self, attrs: Mapping[str, str], body: str) -> None:
        point_type = attrs['type']
        if point_type == 'texte':
            reponse, acceptees = None, tuple(answer.strip() for answer in attrs['reponse'].split('|'))
        else:
            reponse, acceptees = attrs['reponse'], ()
        variables = (tuple(letter.strip() for letter in attrs['variables'].split(','))
                     if 'variables' in attrs else _default_variables(point_type, attrs.get('forme')))
        part = Part(id='', type=point_type, enonce=body, points=rules.CHECKPOINT_POINTS,  # type: ignore[arg-type]
                    niveau=rules.CHECKPOINT_LEVEL, competences=(), reponse=reponse,
                    tolerance=attrs.get('tolerance', '0'), unite=attrs.get('unite'), forme=attrs.get('forme'),
                    variables=variables, acceptees=acceptees, strict=attrs.get('strict') == 'true')
        section_id = f'{self.chapter_id}.{self.sections[-1][0]}'
        self.checkpoints.append(Checkpoint(f'{self.chapter_id}.{attrs["id"]}', self.chapter_id, section_id, part))

    def add_citations(self, lines: Sequence[tuple[int, str]]) -> None:
        citations: list[Citation] = []
        none_line = 0
        for number, line in lines:
            if not line.strip():
                continue
            citation = _CITATION_RE.match(line.rstrip())
            nothing = _NONE_RE.match(line.rstrip())
            if citation is not None:
                if not is_id('reference', citation.group('ref')):
                    self.fail(f'références : « {citation.group("ref")} » n\'est pas un identifiant de référence', number,
                              'E053')
                if not citation.group('couvre').strip():
                    self.fail(f'références : [{citation.group("ref")}] sans texte après « couvre : »', number, 'E053')
                citations.append(Citation(citation.group('ref'), citation.group('couvre').strip()))
            elif nothing is not None:
                if not nothing.group('raison').strip():
                    self.fail('références : « - aucune : » sans raison', number, 'E053')
                if none_line:
                    self.fail('références : une seule ligne « - aucune : raison »', number, 'E053')
                none_line = number
                citations.append(Citation(None, nothing.group('raison').strip()))
            else:
                self.fail('références : ligne invalide, attendu « - [id] couvre : … » ou « - aucune : raison »',
                          number, 'E053')
        if none_line and len(citations) > 1:
            self.fail('références : « - aucune » ne se mélange pas avec des citations', none_line, 'E053')
        self.citations.extend(citations)


def parse_lesson(text: str, chapter_id: str) -> Lesson:
    """Parse lecon.md with the line grammar of §3.3; raise ContentError with a line number.

    Section ids are full (chapter + '.S1'), as are checkpoint ids (chapter + '.P1'); checkpoint parts
    have no skill here (load_curriculum gives them the chapter's competences). Codes: E020, E050
    (finance block without faits nor sans_donnees), E053 (references block lines)."""
    return _LessonParser(text, chapter_id).run()


# --- Question files (§3.4) -----------------------------------------------------------------------------

def _record_keys(record: Mapping[str, Any], envelope: frozenset[str] | set[str], qtype: str, ctx: _Ctx) -> None:
    content = {'enonce', 'solution', 'indices', 'jeu'} | ({'partie'} if qtype == 'probleme' else ANSWER_FIELDS[qtype])
    for key in record:
        if key in envelope or key in content:
            continue
        if key in _ALL_ANSWER_FIELDS or key == 'partie':
            ctx.fail(f'champ « {key} » non admis pour le type {qtype}', key=key)
        else:
            ctx.fail(f'champ inconnu « {key} » (une clé de la question écrite après une sous-table est rattachée à '
                     'cette sous-table, §3.1, règle 3)', key=key)


def _verif(record: Mapping[str, Any], ctx: _Ctx) -> Verif | None:
    if 'verif' not in record:
        return None
    table = _get(record, 'verif', ctx, 'table', required=True)
    others = [key for key in table if key not in VERIF_KINDS and key != 'inconnue']
    if others:
        ctx.fail(f'verif : clé inconnue « {others[0]} » (clés admises : {", ".join(VERIF_KINDS)}, inconnue)', key='verif')
    kinds = [key for key in table if key in VERIF_KINDS]
    if len(kinds) != 1:
        ctx.fail(f'verif : exactement une clé parmi {", ".join(VERIF_KINDS)}', key='verif')
    kind = kinds[0]
    value = table[kind]
    if not isinstance(value, str) or not value.strip():
        ctx.fail(f'verif : la valeur de « {kind} » est une chaîne non vide', key='verif')
    inconnue = table.get('inconnue', 'x')
    if 'inconnue' in table and kind not in ('equation', 'inequation'):
        ctx.fail('verif : « inconnue » ne s\'emploie qu\'avec equation ou inequation', key='verif')
    if not isinstance(inconnue, str) or not _LETTER_RE.match(inconnue):
        ctx.fail('verif : « inconnue » est une lettre', key='verif')
    if kind == 'fait' and not is_id('fact', value):
        ctx.fail(f'verif : « {value} » n\'est pas un identifiant de fait', key='verif', code='E010')
    return Verif(kind, value, inconnue)          # type: ignore[arg-type]


def _choice(entry: Mapping[str, Any], ctx: _Ctx) -> Choice:
    _check_keys(entry, ('texte', 'correct', 'erreur', 'retour'), ctx, table='[[….choix]]')
    return Choice(texte=_get(entry, 'texte', ctx, 'str', required=True, nonempty=True),
                  correct=_get(entry, 'correct', ctx, 'bool', default=False),
                  erreur=_get(entry, 'erreur', ctx, 'str', pattern='error_tag'),
                  retour=_get(entry, 'retour', ctx, 'str'))


def _default_variables(qtype: str, forme: object = None) -> tuple[str, ...]:
    """x, except for the equation of a line (x and y) and for what is made of numbers (a vector, a matrix, a limit: none)."""
    return {'droite': LINE_VARIABLES, 'vecteur': (), 'matrice': ()}.get(qtype, () if forme == 'limite' else ('x',))


def _trap(entry: Mapping[str, Any], ctx: _Ctx) -> Trap:
    _check_keys(entry, ('reponse', 'erreur', 'retour', 'tolerance'), ctx, table='[[….piege]]')
    return Trap(reponse=_get(entry, 'reponse', ctx, 'str', required=True, nonempty=True),
                erreur=_get(entry, 'erreur', ctx, 'str', required=True, pattern='error_tag'),
                retour=_get(entry, 'retour', ctx, 'str'),
                tolerance=_get(entry, 'tolerance', ctx, 'str', nonempty=True))


def program_text(text: str) -> str:
    """A program as it is run and shown: no blank line before it, one newline after it, its indentation kept."""
    return text.strip('\n') + '\n'


def _program_test(entry: Mapping[str, Any], ctx: _Ctx) -> ProgramTest:
    _check_keys(entry, ('appel', 'sortie', 'attendu', 'tolerance', 'avec', 'cache', 'message'), ctx, table='[[….test]]')
    return ProgramTest(attendu=_get(entry, 'attendu', ctx, 'str', required=True, nonempty=True),
                       message=_get(entry, 'message', ctx, 'str', default=''),
                       appel=_get(entry, 'appel', ctx, 'str', nonempty=True),
                       sortie=_get(entry, 'sortie', ctx, 'bool', default=False),
                       tolerance=_get(entry, 'tolerance', ctx, 'str', default='0', nonempty=True),
                       avec=_get(entry, 'avec', ctx, 'str', nonempty=True),
                       cache=_get(entry, 'cache', ctx, 'bool', default=False))


def _program_rule(entry: Mapping[str, Any], ctx: _Ctx) -> ProgramRule:
    _check_keys(entry, ('mot', 'message'), ctx, table='interdit')
    return ProgramRule(mot=_get(entry, 'mot', ctx, 'str', required=True, nonempty=True),
                       message=_get(entry, 'message', ctx, 'str', default=''))


def _program_trap(entry: Mapping[str, Any], ctx: _Ctx) -> ProgramTrap:
    _check_keys(entry, ('erreur', 'retour', 'programme'), ctx, table='[[….piege]]')
    return ProgramTrap(erreur=_get(entry, 'erreur', ctx, 'str', required=True, pattern='error_tag'),
                       retour=_get(entry, 'retour', ctx, 'str', default=''),
                       programme=program_text(_get(entry, 'programme', ctx, 'str', required=True, nonempty=True)))


def _program_answer(record: Mapping[str, Any], ctx: _Ctx) -> dict[str, Any]:
    """A `code` question: the id of its lab (old app), or its program and its tests (V2.md §4.1), never both."""
    own = [key for key in record if key in PROGRAM_FIELDS]
    if 'lab' in record or not own:
        if own:
            ctx.fail(f'« lab » et « {own[0]} » dans la même question : un lab se fait sur un ordinateur, un programme '
                     '(depart, corrige, [[….test]]) dans l\'app ; choisis l\'un des deux', key=own[0], code='E057')
        return {'lab': _get(record, 'lab', ctx, 'str', required=True, pattern='lab')}
    if 'paquets' in record:
        ctx.fail('« paquets » est réservé : NumPy et pandas ne sont pas encore dans l\'app', key='paquets', code='E057')
    tests = _get(record, 'test', ctx, 'table_list', default=[])
    banned = _get(record, 'interdit', ctx, 'table_list', default=[])
    traps = _get(record, 'piege', ctx, 'table_list', default=[])
    files = _get(record, 'fichiers', ctx, 'table', default={})
    for name, text in files.items():
        if not isinstance(text, str):
            ctx.fail(f'fichiers : « {name} » doit être une chaîne, pas {_describe(text)}', key='fichiers')
    return {'programme': Programme(
        depart=program_text(_get(record, 'depart', ctx, 'str', required=True, nonempty=True)),
        corrige=program_text(_get(record, 'corrige', ctx, 'str', required=True, nonempty=True)),
        tests=tuple(_program_test(entry, ctx.child(f'{ctx.desc}, test n° {index}')) for index, entry in enumerate(tests, 1)),
        limite_s=_get(record, 'limite_s', ctx, 'int', default=rules.PROGRAM_LIMIT_S, lo=rules.PROGRAM_LIMIT_MIN_S,
                      hi=rules.PROGRAM_LIMIT_MAX_S),
        fichiers=tuple(files.items()),
        interdit=tuple(_program_rule(entry, ctx.child(f'{ctx.desc}, interdit n° {index}'))
                       for index, entry in enumerate(banned, 1)),
        pieges=tuple(_program_trap(entry, ctx.child(f'{ctx.desc}, piège n° {index}'))
                     for index, entry in enumerate(traps, 1)))}


def _light_form(record: Mapping[str, Any], answer: dict[str, Any], qtype: str, ctx: _Ctx) -> None:
    """The fields that only make sense for a predicted output (texte) or for lines of code (ordre)."""
    if qtype == 'texte':
        shown = _get(record, 'affiche', ctx, 'str', nonempty=True)
        if (shown is not None) is not (answer['forme'] == SORTIE):
            ctx.fail('« forme = \'sortie\' » et « affiche » (le programme montré) vont ensemble', key='affiche')
        if answer['forme'] == SORTIE:
            if 'strict' in record:
                ctx.fail('« strict » ne sert pas avec forme = \'sortie\' : une sortie se compare toujours à la majuscule '
                         'près', key='strict')
            answer.update(affiche=shown.strip('\n'), strict=True)
    elif 'acceptees' in record and answer['forme'] != CODE:
        ctx.fail('« acceptees » (les autres ordres justes) ne sert qu\'avec forme = \'code\'', key='acceptees')


def _answer(record: Mapping[str, Any], qtype: str, ctx: _Ctx, *, part_points: float) -> dict[str, Any]:
    """Part keyword arguments of the answer fields of a type (§3.4)."""
    if qtype == 'code':
        return _program_answer(record, ctx)
    fields = ANSWER_FIELDS[qtype]
    answer: dict[str, Any] = {}
    if 'reponse' in fields:
        answer['reponse'] = _get(record, 'reponse', ctx, 'str', required=True, nonempty=True)
    if 'tolerance' in fields:
        answer['tolerance'] = _get(record, 'tolerance', ctx, 'str', default='0', nonempty=True)
    if 'unite' in fields:
        unite = _get(record, 'unite', ctx, 'str')
        if unite is not None and not 0 < len(unite) <= rules.UNIT_MAX_CHARS:
            ctx.fail(f'« unite » : de 1 à {rules.UNIT_MAX_CHARS} caractères', key='unite')
        answer['unite'] = unite
    if 'forme' in fields:
        answer['forme'] = _get(record, 'forme', ctx, 'str', allowed=FORMES[qtype])
    if 'variables' in fields:
        variables = _get(record, 'variables', ctx, 'str_list', default=_default_variables(qtype, record.get('forme')))
        if ('variables' in record and not variables) or not all(_LETTER_RE.match(letter) for letter in variables):
            ctx.fail('« variables » : une liste de lettres, ex. [\'x\', \'y\']', key='variables')
        answer['variables'] = variables
    if 'acceptees' in fields:
        required = qtype == 'texte'
        answer['acceptees'] = _get(record, 'acceptees', ctx, 'str_list', required=required, nonempty=required, default=())
    if 'strict' in fields:
        answer['strict'] = _get(record, 'strict', ctx, 'bool', default=False)
    if 'choix' in fields:
        entries = _get(record, 'choix', ctx, 'table_list', default=[])
        answer['choix'] = tuple(_choice(entry, ctx.child(f'{ctx.desc}, choix n° {index}'))
                                for index, entry in enumerate(entries, 1))
    if 'elements' in fields:
        elements = _get(record, 'elements', ctx, 'str_list', required=True, nonempty=True, default=())
        answer['choix'] = tuple(Choice(texte=texte, correct=True) for texte in elements)
    if 'piege' in fields:
        entries = _get(record, 'piege', ctx, 'table_list', default=[])
        answer['pieges'] = tuple(_trap(entry, ctx.child(f'{ctx.desc}, piège n° {index}'))
                                 for index, entry in enumerate(entries, 1))
    if 'criteres' in fields:
        criteres = _get(record, 'criteres', ctx, 'str_list', default=())
        weight = part_points / len(criteres) if criteres else 0.0
        answer['criteres'] = tuple(Critere(texte=texte, points=weight) for texte in criteres)
    if 'verif' in fields:
        answer['verif'] = _verif(record, ctx)
    if qtype in ('texte', 'ordre'):
        _light_form(record, answer, qtype, ctx)
    return answer


def _no_program(part: Part, ctx: _Ctx, where: str) -> Part:
    """A program is written in a card, in practice or in a quiz: nothing else in the app can run it (E057)."""
    if part.programme is not None:
        ctx.fail(f'une question `code` sans « lab » ne va pas dans {where} : sa place est dans cartes.toml, '
                 'exercices.toml ou quiz.toml, comme question entière', key='type', code='E057')
    return part


def _partie(record: Mapping[str, Any], ctx: _Ctx, *, exam: bool, niveau: int,
            competences: tuple[str, ...]) -> Part:
    ptype = _get(record, 'type', ctx, 'str', required=True, allowed=PART_TYPES)
    envelope = {'id', 'type', 'competences', 'niveau', 'enonce', 'solution'} | ({'points'} if exam else set())
    for key in record:
        if key in envelope or key in ANSWER_FIELDS[ptype]:
            continue
        if key == 'points':
            ctx.fail('« points » est réservé aux parties d\'examen', key=key)
        elif key == 'reponse' and ptype == 'ouverte':
            ctx.fail('une partie ouverte n\'a pas de « reponse » : elle est corrigée sur critères', key=key, code='E035')
        elif key in _ALL_ANSWER_FIELDS:
            ctx.fail(f'champ « {key} » non admis pour le type {ptype}', key=key)
        else:
            ctx.fail(f'champ inconnu « {key} »', key=key)
    part_id = _get(record, 'id', ctx, 'str', required=True, pattern='part')
    points = _get(record, 'points', ctx, 'num', required=True, lo=0) if exam else rules.ITEM_POINTS
    part_skills = _get(record, 'competences', ctx, 'str_list', pattern='skill', default=competences)
    extra = [skill for skill in part_skills if skill not in competences]
    if extra:
        ctx.fail(f'compétence « {extra[0]} » absente de la question : les compétences d\'une partie sont un '
                 'sous-ensemble de celles de la question', key='competences')
    return Part(id=part_id, type=ptype, enonce=_get(record, 'enonce', ctx, 'str', required=True, nonempty=True),
                points=float(points), niveau=_get(record, 'niveau', ctx, 'int', lo=1, hi=4, default=niveau),
                competences=tuple(part_skills), solution=_get(record, 'solution', ctx, 'str', default=''),
                **_answer(record, ptype, ctx, part_points=float(points)))


def _parts(record: Mapping[str, Any], ctx: _Ctx, *, qtype: str, niveau: int, competences: tuple[str, ...],
           enonce: str, solution: str, exam_points: float | None) -> tuple[tuple[Part, ...], float]:
    """Parts of one expanded item and the item's points."""
    if qtype == 'probleme':
        entries = _get(record, 'partie', ctx, 'table_list', required=True, default=[])
        if not entries:
            ctx.fail('un problème a des parties [[….partie]]', code='E035')
        parts: list[Part] = []
        for index, entry in enumerate(entries, 1):
            name = entry.get('id') if isinstance(entry.get('id'), str) else str(index)
            pctx = ctx.child(f'{ctx.desc}, partie {name}')
            part = _no_program(_partie(entry, pctx, exam=exam_points is not None, niveau=niveau,
                                       competences=competences), pctx, 'une partie de problème')
            if any(other.id == part.id for other in parts):
                ctx.fail(f'partie « {part.id} » répétée', code='E010')
            parts.append(part)
        points = exam_points if exam_points is not None else rules.ITEM_POINTS * len(parts)
        return tuple(parts), float(points)
    points = exam_points if exam_points is not None else rules.ITEM_POINTS
    part = Part(id='', type=qtype, enonce=enonce, points=float(points), niveau=niveau,   # type: ignore[arg-type]
                competences=competences, solution=solution,
                **_answer(record, qtype, ctx, part_points=float(points)))
    return (part,), float(points)


def _expand(record: Mapping[str, Any], question_id: str, ctx: _Ctx) -> list[tuple[str, int | None, dict]]:
    try:
        return expand_value_sets(record, question_id)
    except ContentError as error:
        raise error.at(ctx.label, ctx.line) from None


def _question_items(record: Mapping[str, Any], ctx: _Ctx, *, usage: str, module_id: str | None,
                    chapter_id: str | None, id_kind: str, id_prefix: str, source_file: str) -> list[Item]:
    """Items of one [[question]] of a diagnostic, exercise, quiz or initial-diagnostic file."""
    question_id = _get(record, 'id', ctx, 'str', required=True, pattern=id_kind)
    if not question_id.startswith(id_prefix + '.'):
        ctx.fail(f'l\'identifiant « {question_id} » n\'appartient pas à « {id_prefix} », dont ce fichier est la '
                 'source', key='id', code='E010')
    qtype = _get(record, 'type', ctx, 'str', required=True, allowed=RECORD_TYPES)
    envelope = {'id', 'type', 'niveau', 'competences'} | ({'renvoi'} if usage == 'diagnostic' else set())
    for key in ('points', 'calculatrice'):
        if key in record:
            ctx.fail(f'« {key} » est réservé aux questions d\'examen', key=key)
    if 'renvoi' in record and usage != 'diagnostic':
        ctx.fail('« renvoi » est réservé au diagnostic de chapitre', key='renvoi')
    _record_keys(record, envelope, qtype, ctx)
    niveau = _get(record, 'niveau', ctx, 'int', required=True, lo=1, hi=4)
    competences = _get(record, 'competences', ctx, 'str_list', required=True, pattern='skill')
    if not competences and usage != 'diagnostic':
        ctx.fail('« competences » : au moins une compétence', key='competences')
    if usage == 'diagnostic':
        _get(record, 'renvoi', ctx, 'str', required=True, nonempty=True)
    items: list[Item] = []
    for item_id, jeu, expanded in _expand(record, question_id, ctx):
        item_ctx = ctx.child(f'item {item_id}', strict=True) if jeu else ctx
        enonce = _get(expanded, 'enonce', item_ctx, 'str', required=True, nonempty=True)
        solution = _get(expanded, 'solution', item_ctx, 'str', default='')
        parts, points = _parts(expanded, item_ctx, qtype=qtype, niveau=niveau, competences=competences,
                               enonce=enonce, solution=solution, exam_points=None)
        if usage in ('diagnostic', 'diagnostic_initial'):
            _no_program(parts[0], item_ctx, 'un diagnostic')
        items.append(Item(id=item_id, question_id=question_id, jeu=jeu, slot_id=None, module_id=module_id,
                          chapter_id=chapter_id, usage=usage, type=qtype, niveau=niveau,   # type: ignore[arg-type]
                          competences=competences, points=points, enonce=enonce, parts=parts, calculatrice=None,
                          renvoi=expanded.get('renvoi') if usage == 'diagnostic' else None,
                          indices=_get(expanded, 'indices', item_ctx, 'str_list', default=()),
                          solution=solution, source_file=source_file))
    return items


def _questions(data: Mapping[str, Any], ctx: _Ctx, **kwargs: Any) -> tuple[Item, ...]:
    items: list[Item] = []
    for index, record in enumerate(_get(data, 'question', ctx, 'table_list', default=[]), 1):
        question_id = record.get('id')
        desc = f'question {question_id}' if isinstance(question_id, str) else f'[[question]] n° {index}'
        items.extend(_question_items(record, ctx.child(desc, _id_needle(record)), **kwargs))
    return tuple(items)


def _exam_slot(record: Mapping[str, Any], ctx: _Ctx, *, module_id: str, calculatrice: bool,
               source_file: str) -> ExamSlot:
    _check_keys(record, ('id', 'type', 'niveau', 'points', 'competences', 'calculatrice', 'variante'), ctx,
                table='[[question]]')
    slot_id = _get(record, 'id', ctx, 'str', required=True, pattern='exam_slot')
    if module_of_id(slot_id) != module_id:
        ctx.fail(f'l\'emplacement « {slot_id} » n\'appartient pas au module {module_id}', key='id', code='E010')
    qtype = _get(record, 'type', ctx, 'str', required=True, allowed=RECORD_TYPES)
    niveau = _get(record, 'niveau', ctx, 'int', required=True, lo=1, hi=4)
    points = float(_get(record, 'points', ctx, 'num', required=True, lo=0))
    competences = _get(record, 'competences', ctx, 'str_list', required=True, pattern='skill', nonempty=True)
    slot_calculator = _get(record, 'calculatrice', ctx, 'bool', default=calculatrice)
    variants = _get(record, 'variante', ctx, 'table_list', required=True, nonempty=True)
    seen: set[str] = set()
    items: list[Item] = []
    for index, variant in enumerate(variants, 1):
        letter = variant.get('v') if isinstance(variant.get('v'), str) else None
        vctx = ctx.child(f'{slot_id}/{letter}' if letter else f'{slot_id}, variante n° {index}',
                         f"v = '{letter}'" if letter else None)
        letter = _get(variant, 'v', vctx, 'str', required=True, pattern='part')
        if letter in seen:
            vctx.fail(f'variante « {letter} » répétée dans l\'emplacement', key='v', code='E010')
        seen.add(letter)
        _record_keys(variant, {'v'}, qtype, vctx)
        question_id = f'{slot_id}/{letter}'
        for item_id, jeu, expanded in _expand(variant, question_id, vctx):
            item_ctx = vctx.child(f'item {item_id}') if jeu else vctx
            enonce = _get(expanded, 'enonce', item_ctx, 'str', required=True, nonempty=True)
            solution = _get(expanded, 'solution', item_ctx, 'str', default='')
            parts, item_points = _parts(expanded, item_ctx, qtype=qtype, niveau=niveau, competences=competences,
                                        enonce=enonce, solution=solution, exam_points=points)
            _no_program(parts[0], item_ctx, 'un examen')
            items.append(Item(id=item_id, question_id=question_id, jeu=jeu, slot_id=slot_id, module_id=module_id,
                              chapter_id=None, usage='examen', type=qtype, niveau=niveau,   # type: ignore[arg-type]
                              competences=competences, points=item_points, enonce=enonce, parts=parts,
                              calculatrice=slot_calculator,
                              indices=_get(expanded, 'indices', item_ctx, 'str_list', default=()),
                              solution=solution, source_file=source_file))
    return ExamSlot(id=slot_id, type=qtype, niveau=niveau, points=points, competences=competences,
                    calculatrice=slot_calculator, items=tuple(items))


def _critere(entry: Mapping[str, Any], ctx: _Ctx) -> Critere:
    _check_keys(entry, ('texte', 'points', 'cle'), ctx, table='[[critere]]')
    return Critere(texte=_get(entry, 'texte', ctx, 'str', required=True, nonempty=True),
                   points=float(_get(entry, 'points', ctx, 'num', required=True, lo=0)),
                   cle=_get(entry, 'cle', ctx, 'str', allowed=CRITERE_CLES))


def _oral(entry: Mapping[str, Any], ctx: _Ctx) -> str:
    _check_keys(entry, ('question',), ctx, table='[[oral]]')
    return _get(entry, 'question', ctx, 'str', required=True, nonempty=True)


# --- Fiches, registries and projects (§3.2, §3.6-§3.11) -----------------------------------------------

_MODULE_KEYS = frozenset({'id', 'titre', 'departement', 'matiere', 'niveau', 'semestre', 'mois_debut', 'mois_fin',
                          'heures', 'statut', 'evaluation', 'optionnel', 'relu', 'prerequis', 'prerequis_critiques',
                          'objectifs', 'theorie', 'demonstrations', 'references', 'projet', 'master', 'competence',
                          'chapitre'})
_MODULE_SCALARS = _MODULE_KEYS - {'projet', 'master', 'competence', 'chapitre'}


def _skill(entry: Mapping[str, Any], ctx: _Ctx, module_id: str) -> Skill:
    _check_keys(entry, ('id', 'titre', 'critique'), ctx, misplaced=_MODULE_SCALARS, table='[[competence]]')
    skill_id = _get(entry, 'id', ctx, 'str', required=True, pattern='skill')
    if not skill_id.startswith(module_id + ':'):
        ctx.fail(f'la compétence « {skill_id} » doit commencer par « {module_id}: »', key='id', code='E010')
    return Skill(id=skill_id, titre=_get(entry, 'titre', ctx, 'str', required=True, nonempty=True),
                 critique=_get(entry, 'critique', ctx, 'bool', default=False), module_id=module_id)


def _chapter_fiche(entry: Mapping[str, Any], ctx: _Ctx, module_id: str) -> Chapter:
    _check_keys(entry, ('id', 'titre', 'duree_min', 'objectifs', 'competences', 'sans_propriete', 'sans_python'),
                ctx, misplaced=_MODULE_SCALARS, table='[[chapitre]]')
    chapter_id = _get(entry, 'id', ctx, 'str', required=True, pattern='chapter')
    if not chapter_id.startswith(module_id + '.'):
        ctx.fail(f'le chapitre « {chapter_id} » doit commencer par « {module_id}. »', key='id', code='E010')
    return Chapter(id=chapter_id, module_id=module_id,
                   titre=_get(entry, 'titre', ctx, 'str', required=True, nonempty=True),
                   duree_min=_get(entry, 'duree_min', ctx, 'int', default=0, lo=0),
                   objectifs=_get(entry, 'objectifs', ctx, 'str_list', default=()),
                   competences=_get(entry, 'competences', ctx, 'str_list', default=(), pattern='skill'),
                   lesson=None, diagnostic=(), exercices=(), quiz=None, labs=(),
                   sans_propriete=_get(entry, 'sans_propriete', ctx, 'str', nonempty=True),
                   sans_python=_get(entry, 'sans_python', ctx, 'str', nonempty=True))


def _module_fiche(data: Mapping[str, Any], folder: str, ctx: _Ctx) -> Module | None:
    """The fiche of module.toml (§3.2), chapters without content. In soft mode a faulty field takes a
    neutral default and a faulty [[competence]] or [[chapitre]] is skipped; None if no usable id."""
    _check_keys(data, _MODULE_KEYS, ctx)
    module_id = _get(data, 'id', ctx, 'str', required=True, pattern='module', default=folder)
    if module_id != folder:
        ctx.fail(f'l\'identifiant « {module_id} » diffère du nom du dossier « {folder} »', key='id', code='E010')
    if not is_id('module', module_id):
        return None
    prefix, number = module_id.split('-')
    semestre = _get(data, 'semestre', ctx, 'int', required=True, lo=1, hi=6, default=int(number[0]))   # the phase
    projet = _get(data, 'projet', ctx, 'table', required=True, default={})
    pctx = ctx.child('[projet]', '[projet]')
    _check_keys(projet, ('titre', 'id'), pctx, misplaced=_MODULE_SCALARS, table='[projet]')
    master = _get(data, 'master', ctx, 'table', default={})
    mctx = ctx.child('[master]', '[master]')
    _check_keys(master, ('recoupe', 'note'), mctx, misplaced=_MODULE_SCALARS, table='[master]')
    return Module(
        id=module_id,
        titre=_get(data, 'titre', ctx, 'str', required=True, nonempty=True, default=module_id),
        departement=_get(data, 'departement', ctx, 'str', required=True, allowed=DEPARTMENTS, default=prefix),
        matiere=_get(data, 'matiere', ctx, 'str', required=True, pattern='matiere', default=''),
        niveau=_get(data, 'niveau', ctx, 'str', required=True, allowed=NIVEAUX_MODULE, default='fondamental'),
        semestre=semestre,
        mois_debut=_get(data, 'mois_debut', ctx, 'int', required=True, lo=1, hi=rules.CURRICULUM_MONTHS, default=1),
        mois_fin=_get(data, 'mois_fin', ctx, 'int', required=True, lo=1, hi=rules.CURRICULUM_MONTHS, default=1),
        heures=_get(data, 'heures', ctx, 'int', required=True, lo=0, default=0),
        statut=_get(data, 'statut', ctx, 'str', required=True, allowed=STATUTS_MODULE, default='fiche'),
        evaluation=_get(data, 'evaluation', ctx, 'str', required=True, allowed=EVALUATIONS, default='examen'),
        optionnel=_get(data, 'optionnel', ctx, 'bool', default=False),
        relu=_get(data, 'relu', ctx, 'bool', default=True),
        prerequis=_get(data, 'prerequis', ctx, 'str_list', required=True, pattern='module', default=()),
        prerequis_critiques=_get(data, 'prerequis_critiques', ctx, 'str_list', required=True, pattern='skill',
                                 default=()),
        objectifs=_get(data, 'objectifs', ctx, 'str_list', required=True, default=()),
        theorie=_get(data, 'theorie', ctx, 'str_list', required=True, default=()),
        demonstrations=_get(data, 'demonstrations', ctx, 'str_list', required=True, default=()),
        projet_titre=_get(projet, 'titre', pctx, 'str', required=True, nonempty=True, default=''),
        projet_id=_get(projet, 'id', pctx, 'str', pattern='project'),
        references=_get(data, 'references', ctx, 'str_list', required=True, pattern='reference', default=()),
        master_recoupe=_get(master, 'recoupe', mctx, 'str', allowed=RECOUPEMENTS),
        master_note=_get(master, 'note', mctx, 'str'),
        competences=tuple(_each(_get(data, 'competence', ctx, 'table_list', required=True, default=[]), ctx,
                                '[[competence]]', lambda entry, sub: _skill(entry, sub, module_id))),
        chapitres=tuple(_each(_get(data, 'chapitre', ctx, 'table_list', required=True, default=[]), ctx,
                              '[[chapitre]]', lambda entry, sub: _chapter_fiche(entry, sub, module_id))),
        examen=None, dossier=None)


def _as_fiche(module: Module) -> Module:
    chapters = tuple(replace(chapter, lesson=None, diagnostic=(), exercices=(), quiz=None, labs=())
                     for chapter in module.chapitres)
    return replace(module, statut='fiche', chapitres=chapters, examen=None, dossier=None)


def _department(entry: Mapping[str, Any], ctx: _Ctx) -> Department:
    _check_keys(entry, ('id', 'numero', 'titre', 'objectif', 'piste', 'separe', 'matiere'), ctx,
                table='[[departement]]')
    department_id = _get(entry, 'id', ctx, 'str', required=True, allowed=DEPARTMENTS)
    matieres: dict[str, str] = {}
    for index, matiere in enumerate(_get(entry, 'matiere', ctx, 'table_list', required=True), 1):
        mctx = ctx.child(f'{ctx.desc}, matière n° {index}', _id_needle(matiere))
        _check_keys(matiere, ('id', 'titre'), mctx, table='[[departement.matiere]]')
        matiere_id = _get(matiere, 'id', mctx, 'str', required=True, pattern='matiere')
        if not matiere_id.startswith(department_id + '.'):
            mctx.fail(f'la matière « {matiere_id} » doit commencer par « {department_id}. »', key='id', code='E010')
        matieres.setdefault(matiere_id, _get(matiere, 'titre', mctx, 'str', required=True, nonempty=True))
    return Department(id=department_id, numero=_get(entry, 'numero', ctx, 'int', required=True, lo=1),
                      titre=_get(entry, 'titre', ctx, 'str', required=True, nonempty=True),
                      objectif=_get(entry, 'objectif', ctx, 'str', required=True, nonempty=True),
                      piste=_get(entry, 'piste', ctx, 'str', required=True, allowed=rules.TRACKS),
                      separe=_get(entry, 'separe', ctx, 'bool', required=True), matieres=matieres)


def _family(entry: Mapping[str, Any], ctx: _Ctx) -> tuple[str, str]:
    _check_keys(entry, ('id', 'titre'), ctx, table='[[famille]]')
    family = _get(entry, 'id', ctx, 'str', required=True)
    if not _FAMILY_RE.match(family):
        ctx.fail(f'famille « {family} » invalide (minuscules et _)', key='id', code='E010')
    return family, _get(entry, 'titre', ctx, 'str', required=True, nonempty=True)


def _reference(entry: Mapping[str, Any], ctx: _Ctx) -> Reference:
    _check_keys(entry, ('id', 'type', 'titre', 'institution', 'auteurs', 'url', 'verifie_le', 'note'), ctx,
                table='[[reference]]')
    verifie_le = _get(entry, 'verifie_le', ctx, 'str', required=True)
    if verifie_le:
        valid = bool(_DATE_RE.match(verifie_le))
        if valid:
            try:
                date.fromisoformat(verifie_le)
            except ValueError:
                valid = False
        if not valid:
            ctx.fail(f'« verifie_le » = « {verifie_le} » : date AAAA-MM-JJ ou chaîne vide', key='verifie_le')
    return Reference(id=_get(entry, 'id', ctx, 'str', required=True, pattern='reference'),
                     type=_get(entry, 'type', ctx, 'str', required=True, allowed=REFERENCE_TYPES),
                     titre=_get(entry, 'titre', ctx, 'str', required=True, nonempty=True),
                     institution=_get(entry, 'institution', ctx, 'str', required=True),
                     auteurs=_get(entry, 'auteurs', ctx, 'str', required=True),
                     url=_get(entry, 'url', ctx, 'str', required=True), verifie_le=verifie_le,
                     note=_get(entry, 'note', ctx, 'str', required=True))


def _fact(entry: Mapping[str, Any], ctx: _Ctx) -> Fact:
    _check_keys(entry, ('id', 'description', 'fichiers', 'valeur', 'tolerance', 'affichage'), ctx, table='[[fait]]')
    return Fact(id=_get(entry, 'id', ctx, 'str', required=True, pattern='fact'),
                valeur=_get(entry, 'valeur', ctx, 'num', required=True),
                tolerance=_get(entry, 'tolerance', ctx, 'num', required=True, lo=0),
                affichage=_get(entry, 'affichage', ctx, 'str_list', required=True, nonempty=True),
                fichiers=_get(entry, 'fichiers', ctx, 'str_list', required=True),
                description=_get(entry, 'description', ctx, 'str', required=True, nonempty=True))


def _calendar_entry(entry: Mapping[str, Any], ctx: _Ctx, kind: str) -> CalendarEntry:
    keys = ('id', 'mois', 'titre', 'description') + (('projets',) if kind == 'examen_special' else ())
    _check_keys(entry, keys, ctx, table=f'[[{kind}]]')
    entry_id = _get(entry, 'id', ctx, 'str', required=True, pattern='calendar_entry')
    prefix = {'cumulatif': 'CUM-', 'examen_special': 'EXA-', 'jalon': 'JAL-'}[kind]
    if not entry_id.startswith(prefix):
        ctx.fail(f'une entrée [[{kind}]] a un identifiant {prefix}…', key='id', code='E010')
    projets = (_get(entry, 'projets', ctx, 'str_list', required=True, nonempty=True, pattern='project')
               if kind == 'examen_special' else ())
    return CalendarEntry(id=entry_id, kind=kind,                   # type: ignore[arg-type]
                         mois=_get(entry, 'mois', ctx, 'int', required=True, lo=1),
                         titre=_get(entry, 'titre', ctx, 'str', required=True, nonempty=True),
                         description=_get(entry, 'description', ctx, 'str', default=''), projets=projets)


def _parcours(entry: Mapping[str, Any], ctx: _Ctx) -> Parcours:
    _check_keys(entry, ('id', 'titre', 'groupe', 'publie', 'promesse', 'acquis', 'modules'), ctx, table='[[parcours]]')
    return Parcours(id=_get(entry, 'id', ctx, 'str', required=True, pattern='parcours'),
                    titre=_get(entry, 'titre', ctx, 'str', required=True, nonempty=True),
                    modules=_get(entry, 'modules', ctx, 'str_list', required=True, nonempty=True, pattern='module'),
                    groupe=_get(entry, 'groupe', ctx, 'str', default='', nonempty=True),
                    publie=_get(entry, 'publie', ctx, 'bool', default=True),
                    promesse=_get(entry, 'promesse', ctx, 'str', default='', nonempty=True),
                    acquis=_get(entry, 'acquis', ctx, 'str_list', default=(), nonempty=True))


_PROJECT_KEYS = frozenset({'id', 'titre', 'type', 'statut', 'mois_debut', 'mois_fin', 'heures', 'modules',
                           'description', 'livrables', 'donnees', 'depart', 'controle', 'critere', 'oral',
                           'piste'})
_PROJECT_SCALARS = _PROJECT_KEYS - {'controle', 'critere', 'oral'}


def _controle(entry: Mapping[str, Any], ctx: _Ctx) -> Part:
    ctype = _get(entry, 'type', ctx, 'str', required=True, allowed=CONTROL_TYPES)
    allowed = {'id', 'type', 'enonce', 'solution'} | ANSWER_FIELDS[ctype]
    _check_keys(entry, allowed, ctx, misplaced=_PROJECT_SCALARS, table='[[controle]]')
    return _no_program(Part(id=_get(entry, 'id', ctx, 'str', required=True, pattern='part'), type=ctype,
                            enonce=_get(entry, 'enonce', ctx, 'str', required=True, nonempty=True),
                            points=rules.PROJECT_CONTROL_POINTS, niveau=rules.PROJECT_CONTROL_LEVEL, competences=(),
                            solution=_get(entry, 'solution', ctx, 'str', default=''),
                            **_answer(entry, ctype, ctx, part_points=rules.PROJECT_CONTROL_POINTS)), ctx, 'un projet')


def _project(data: Mapping[str, Any], stem: str, ctx: _Ctx) -> Project | None:
    _check_keys(data, _PROJECT_KEYS, ctx)
    project_id = _get(data, 'id', ctx, 'str', required=True, pattern='project', default=stem)
    if project_id != stem:
        ctx.fail(f'l\'identifiant « {project_id} » diffère du nom du fichier « {stem}.toml »', key='id', code='E010')
    if not is_id('project', project_id):
        return None
    mois_debut = _get(data, 'mois_debut', ctx, 'int', required=True, lo=1, hi=rules.CURRICULUM_MONTHS, default=1)
    controles = _each(_get(data, 'controle', ctx, 'table_list', default=[]), ctx, '[[controle]]', _controle)
    for index, part in enumerate(controles):
        if any(other.id == part.id for other in controles[:index]):
            ctx.fail(f'contrôle « {part.id} » répété', code='E010')
    return Project(
        id=project_id, titre=_get(data, 'titre', ctx, 'str', required=True, nonempty=True, default=project_id),
        type=_get(data, 'type', ctx, 'str', required=True, allowed=PROJECT_TYPES, default='projet'),
        mois_debut=mois_debut,
        mois_fin=_get(data, 'mois_fin', ctx, 'int', required=True, lo=1, hi=rules.CURRICULUM_MONTHS,
                      default=mois_debut),
        heures=_get(data, 'heures', ctx, 'int', required=True, lo=0, default=0),
        modules=_get(data, 'modules', ctx, 'str_list', required=True, pattern='module', default=()),
        description=_get(data, 'description', ctx, 'str', required=True, nonempty=True, default=''),
        livrables=_get(data, 'livrables', ctx, 'str_list', required=True, default=()),
        donnees=_get(data, 'donnees', ctx, 'str_list', default=()),
        depart=_get(data, 'depart', ctx, 'str_list', default=()),
        controles=tuple(controles),
        criteres=tuple(_each(_get(data, 'critere', ctx, 'table_list', default=[]), ctx, '[[critere]]', _critere,
                             key='texte')),
        questions_orales=tuple(_each(_get(data, 'oral', ctx, 'table_list', default=[]), ctx, '[[oral]]', _oral,
                                     key='question')),
        statut=_get(data, 'statut', ctx, 'str', required=True, allowed=PROJECT_STATUTS, default='fiche'),
        piste=_get(data, 'piste', ctx, 'str', allowed=rules.TRACKS, default=rules.PROJECT_TRACK))


def _module_sort_key(name: str) -> tuple[int, str]:
    prefix = name.split('-', 1)[0]
    return (DEPARTMENTS.index(prefix) if prefix in DEPARTMENTS else len(DEPARTMENTS), name)


# --- v2 card decks (cartes.toml, V2.md §3) ----------------------------------------------------------------

def _notion(entry: Mapping[str, Any], ctx: _Ctx, chapter_id: str) -> Notion:
    _check_keys(entry, ('id', 'titre', 'competence', 'questions'), ctx, table='[[notion]]')
    notion_id = _get(entry, 'id', ctx, 'str', required=True, pattern='notion')
    if notion_id is not None and notion_id.split(':', 1)[0] != chapter_id:
        ctx.fail(f'la notion « {notion_id} » n\'appartient pas au chapitre {chapter_id} (forme attendue : '
                 f'{chapter_id}:nom)', key='id', code='E010')
    return Notion(id=notion_id or '', titre=_get(entry, 'titre', ctx, 'str', required=True, nonempty=True) or '',
                  competence=_get(entry, 'competence', ctx, 'str', required=True, pattern='skill') or '',
                  questions=tuple(_get(entry, 'questions', ctx, 'str_list', default=[]) or ()))


def _point_help(entry: Mapping[str, Any], ctx: _Ctx, chapter_id: str) -> PointHelp:
    _check_keys(entry, ('id', 'indices', 'solution', 'piege'), ctx, table='[[point]]')
    point_id = _get(entry, 'id', ctx, 'str', required=True, nonempty=True, default='')
    if point_id.rpartition('.')[0] != chapter_id or not is_id('checkpoint', point_id):
        ctx.fail(f'« {point_id} » n\'est pas un point de contrôle du chapitre (forme attendue : {chapter_id}.P1)',
                 key='id', code='E010')
    pieges = _get(entry, 'piege', ctx, 'table_list', default=[])
    return PointHelp(id=point_id, indices=_get(entry, 'indices', ctx, 'str_list', default=()),
                     pieges=tuple(_trap(trap, ctx.child(f'{ctx.desc}, piège n° {index}'))
                                  for index, trap in enumerate(pieges, 1)),
                     solution=_get(entry, 'solution', ctx, 'str', required=True, nonempty=True, default=''))


def checkpoint_item(checkpoint: Checkpoint, module_id: str, deck: CardDeck | None = None) -> Item:
    """A lesson checkpoint as a one-part question of usage 'carte', with the hints, traps and solution that
    [[point]] of cartes.toml gives it (graded with seed = checkpoint id + part id, like the v1 checkpoint)."""
    part = checkpoint.part
    aide = next((point for point in deck.points if point.id == checkpoint.id), None) if deck is not None else None
    if aide is not None:
        part = replace(part, pieges=aide.pieges)
    return Item(id=checkpoint.id, question_id=checkpoint.id, jeu=None, slot_id=None, module_id=module_id,
                chapter_id=checkpoint.chapter_id, usage=CARD_USAGE, type=part.type,  # type: ignore[arg-type]
                niveau=part.niveau, competences=tuple(part.competences), points=part.points, enonce=part.enonce,
                parts=(part,), indices=aide.indices if aide is not None else (),
                solution=aide.solution if aide is not None else part.solution,
                source_file=deck.source_file if deck is not None else '')


def parse_card_deck(data: Mapping[str, Any], ctx: _Ctx, *, module_id: str, chapter_id: str,
                    source_file: str) -> CardDeck:
    """`edition`, [[notion]], [[point]] and [[question]] (K ids, usage 'carte') of a parsed cartes.toml (E003,
    E010, E038)."""
    _check_keys(data, ('edition', 'notion', 'point', 'question'), ctx)
    edition = _get(data, 'edition', ctx, 'int', lo=1)
    notions = tuple(_each(_get(data, 'notion', ctx, 'table_list', default=[]), ctx, '[[notion]]',
                          lambda entry, sub: _notion(entry, sub, chapter_id)))
    items = _questions(data, ctx, usage=CARD_USAGE, module_id=module_id, chapter_id=chapter_id,
                       id_kind='card_question', id_prefix=chapter_id, source_file=source_file)
    points = _each(_get(data, 'point', ctx, 'table_list', default=[]), ctx, '[[point]]',
                   lambda entry, sub: _point_help(entry, sub, chapter_id))
    for index, point in enumerate(points):
        if any(other.id == point.id for other in points[:index]):
            ctx.fail(f'[[point]] « {point.id} » répété', code='E010')
    return CardDeck(chapter_id=chapter_id, notions=notions, items=items, source_file=source_file, points=tuple(points),
                    edition=edition)


# --- The loader -------------------------------------------------------------------------------------------

class _Loader:
    """One load of a content tree; records (non-strict) or raises (strict) every ContentError."""

    def __init__(self, root: Path, strict: bool) -> None:
        self.root = root
        self.strict = strict
        self.errors: list[ContentError] = []
        self.card_decks: dict[str, CardDeck] = {}      # by chapter id (cartes.toml, V2.md §3)

    def record(self, error: ContentError) -> None:
        if self.strict:
            raise error
        self.errors.append(error)

    def guard(self, label: str, action: Callable[[], Any], default: Any) -> Any:
        try:
            return action()
        except ContentError as error:
            self.record(error.at(label))
        except Exception as exc:       # a file being written or removed while it is read
            if self.strict:
                raise
            self.record(ContentError(f'erreur inattendue au chargement : {type(exc).__name__} : {exc}', label,
                                     code='E001'))
        return default

    def soft(self) -> list[ContentError] | None:
        return None if self.strict else []

    def run(self) -> Curriculum:
        if not self.root.is_dir():
            self.record(ContentError('dossier de contenu introuvable', self.root.as_posix(), code='E001'))
            return self.curriculum({}, {}, {}, {}, {}, {}, {}, (), {})
        departments: dict[str, Department] = {}
        for department in sorted(self.registry('departements.toml', 'departement', _department),
                                 key=lambda found: found.numero):
            departments.setdefault(department.id, department)
        families: dict[str, str] = {}
        for family, titre in self.registry('erreurs.toml', 'famille', _family):
            families.setdefault(family, titre)
        references: dict[str, Reference] = {}
        for reference in self.registry('references.toml', 'reference', _reference):
            references.setdefault(reference.id, reference)
        facts: dict[str, Fact] = {}
        for fact in self.registry('data/faits.toml', 'fait', _fact):
            facts.setdefault(fact.id, fact)
        calendar = self.calendar()
        projects = self.projects()
        modules, module_keys = self.modules()
        diagnostics, diagnostic_keys = self.diagnostics()
        blind_keys = dict(module_keys)
        for key, value in diagnostic_keys.items():
            blind_keys.setdefault(key, value)
        return self.curriculum(departments, modules, projects, diagnostics, references, facts, families, calendar,
                               blind_keys, self.parcours())

    def curriculum(self, departments: dict, modules: dict, projects: dict, diagnostics: dict, references: dict,
                   facts: dict, families: dict, calendar: tuple, blind_keys: dict,
                   parcours: tuple[Parcours, ...] = ()) -> Curriculum:
        curriculum = Curriculum(root=self.root, departments=departments, modules=modules, projects=projects,
                                diagnostics=diagnostics, references=references, facts=facts,
                                error_families=families, calendar=calendar, blind_keys=blind_keys,
                                load_errors=tuple(str(error) for error in self.errors))
        loaded = {chapter.id for module in modules.values() for chapter in module.chapitres}
        # Fills the cached properties parcours and card_decks (a frozen dataclass keeps its __dict__).
        curriculum.__dict__['parcours'] = parcours
        curriculum.__dict__['card_decks'] = {chapter_id: deck for chapter_id, deck in self.card_decks.items()
                                             if chapter_id in loaded}
        return curriculum

    def read(self, rel: str) -> tuple[dict, list[str]] | None:
        return self.guard(rel, lambda: _read_toml(self.root / rel, rel), None)

    def registry(self, rel: str, table: str, build: Callable[[Mapping[str, Any], _Ctx], Any]) -> list[Any]:
        if not (self.root / rel).is_file():
            self.record(ContentError('fichier obligatoire absent', rel, code='E003'))
            return []
        loaded = self.read(rel)
        if loaded is None:
            return []
        data, lines = loaded
        ctx = _Ctx(rel, lines)
        self.guard(rel, lambda: _check_keys(data, (table,), ctx), None)
        entries = self.guard(rel, lambda: _get(data, table, ctx, 'table_list', required=True, default=[]), [])
        out: list[Any] = []
        for index, entry in enumerate(entries or (), 1):
            name = entry.get('id') if isinstance(entry.get('id'), str) else None
            sub = ctx.child(f'[[{table}]] {name}' if name else f'[[{table}]] n° {index}', _id_needle(entry))
            built = self.guard(rel, lambda entry=entry, sub=sub: build(entry, sub), None)
            if built is not None:
                out.append(built)
        return out

    def calendar(self) -> tuple[CalendarEntry, ...]:
        rel = 'calendrier.toml'
        if not (self.root / rel).is_file():
            self.record(ContentError('fichier obligatoire absent', rel, code='E003'))
            return ()
        loaded = self.read(rel)
        if loaded is None:
            return ()
        data, lines = loaded
        ctx = _Ctx(rel, lines)
        kinds = ('cumulatif', 'examen_special', 'jalon')
        for key in data:
            if key not in kinds:
                self.guard(rel, lambda key=key: ctx.fail(f'table inconnue « {key} » (tables admises : '
                                                         f'{", ".join(kinds)})', key=key), None)
        entries: list[CalendarEntry] = []
        for kind in kinds:
            records = self.guard(rel, lambda kind=kind: _get(data, kind, ctx, 'table_list', default=[]), [])
            for index, record in enumerate(records or (), 1):
                sub = ctx.child(f'[[{kind}]] {record.get("id")}' if isinstance(record.get('id'), str)
                                else f'[[{kind}]] n° {index}', _id_needle(record))
                built = self.guard(rel, lambda record=record, sub=sub, kind=kind: _calendar_entry(record, sub, kind),
                                   None)
                if built is not None:
                    entries.append(built)
        order = {kind: index for index, kind in enumerate(kinds)}
        return tuple(sorted(entries, key=lambda entry: (entry.mois, order[entry.kind])))

    def parcours(self) -> tuple[Parcours, ...]:
        """The learning paths, in file order. No file: no path (the app then follows the whole catalogue)."""
        if not (self.root / PARCOURS_FILE).is_file():
            return ()
        found: dict[str, Parcours] = {}
        for path in self.registry(PARCOURS_FILE, 'parcours', _parcours):
            found.setdefault(path.id, path)
        return tuple(found.values())

    def projects(self) -> dict[str, Project]:
        base = self.root / 'projets'
        projects: dict[str, Project] = {}
        if not base.is_dir():
            return projects
        for path in sorted(base.glob('*.toml')):
            rel = f'projets/{path.name}'
            project = self.guard(rel, lambda path=path, rel=rel: self.project(path, rel), None)
            if project is not None:
                projects.setdefault(project.id, project)
        return projects

    def project(self, path: Path, rel: str) -> Project | None:
        before = len(self.errors)
        data, lines = _read_toml(path, rel)
        soft = self.soft()
        project = _project(data, path.stem, _Ctx(rel, lines, f'projet {path.stem}', 1, soft))
        for error in soft or ():
            self.record(error)
        if project is not None and len(self.errors) > before:
            project = replace(project, statut='fiche', controles=(), criteres=(), questions_orales=())
        return project

    def modules(self) -> tuple[dict[str, Module], dict[str, BlindKey]]:
        base = self.root / 'modules'
        modules: dict[str, Module] = {}
        keys: dict[str, BlindKey] = {}
        if not base.is_dir():
            return modules, keys
        folders = sorted((path for path in base.iterdir() if path.is_dir()), key=lambda path: _module_sort_key(path.name))
        for folder in folders:
            if folder.name.startswith('.') or folder.name == '__pycache__':
                continue
            label = f'modules/{folder.name}/'
            if not is_id('module', folder.name):
                self.record(ContentError(f'dossier « {folder.name} » : un dossier de module porte un identifiant de '
                                         'module (ex. MATH-101)', label, code='E010'))
                continue
            result = self.guard(label, lambda folder=folder: self.module(folder), None)
            if result is None:
                continue
            module, module_keys = result
            if module.id not in modules:
                modules[module.id] = module
                for key, value in module_keys.items():
                    keys.setdefault(key, value)
        return modules, keys

    def module(self, folder: Path) -> tuple[Module, dict[str, BlindKey]] | None:
        before = len(self.errors)
        rel = f'modules/{folder.name}/module.toml'
        if not (folder / 'module.toml').is_file():
            raise ContentError('module.toml absent : chaque dossier de module contient sa fiche', rel)
        data, lines = _read_toml(folder / 'module.toml', rel)
        soft = self.soft()
        module = _module_fiche(data, folder.name, _Ctx(rel, lines, f'module {folder.name}', 1, soft))
        for error in soft or ():
            self.record(error)
        if module is None:
            return None
        keys: dict[str, BlindKey] = {}
        if module.statut in ('brouillon', 'redige'):
            module, keys = self.module_content(folder, module)
        if not self.strict and len(self.errors) > before:
            for chapter in module.chapitres:
                self.card_decks.pop(chapter.id, None)
            return _as_fiche(module), {}
        return module, keys

    def module_content(self, folder: Path, module: Module) -> tuple[Module, dict[str, BlindKey]]:
        base = f'modules/{folder.name}/'
        chapters = tuple(self.chapter(folder, module, chapter) for chapter in module.chapitres)
        examen = dossier = None
        if module.evaluation == 'examen' and (folder / 'examen.toml').is_file():
            examen = self.guard(base + 'examen.toml', lambda: self.exam(folder, module), None)
        if module.evaluation == 'dossier' and (folder / 'dossier.toml').is_file():
            dossier = self.guard(base + 'dossier.toml', lambda: self.dossier(folder, module), None)
        keys: dict[str, BlindKey] = {}
        if (folder / 'cles_independantes.toml').is_file():
            rel = base + 'cles_independantes.toml'
            keys = self.guard(rel, lambda: self.blind_keys(folder / 'cles_independantes.toml', rel), {})
        return replace(module, chapitres=chapters, examen=examen, dossier=dossier), keys

    def chapter(self, folder: Path, module: Module, chapter: Chapter) -> Chapter:
        number = chapter.id.rsplit('.C', 1)[1]
        directory = folder / f'C{number}'
        base = f'modules/{folder.name}/C{number}/'

        def file(name: str, action: Callable[[Path, str], Any], default: Any) -> Any:
            path = directory / name
            if not path.is_file():
                return default
            return self.guard(base + name, lambda: action(path, base + name), default)

        lesson = file('lecon.md', lambda path, rel: self.lesson(path, rel, chapter), None)
        common = {'module_id': module.id, 'chapter_id': chapter.id, 'id_prefix': chapter.id}
        diagnostic = file('diagnostic.toml', lambda path, rel: self.question_file(
            path, rel, usage='diagnostic', id_kind='diagnostic_question', **common), ())
        exercices = file('exercices.toml', lambda path, rel: self.question_file(
            path, rel, usage='exercice', id_kind='exercise_question', **common), ())
        quiz = file('quiz.toml', lambda path, rel: self.quiz(path, rel, **common), None)
        labs = self.labs(directory, chapter.id, base)
        deck = file(CARD_FILE, lambda path, rel: self.card_deck(path, rel, module_id=module.id,
                                                                 chapter_id=chapter.id), None)
        if deck is not None:
            self.card_decks[chapter.id] = deck
        return replace(chapter, lesson=lesson, diagnostic=diagnostic, exercices=exercices, quiz=quiz, labs=labs)

    def card_deck(self, path: Path, rel: str, *, module_id: str, chapter_id: str) -> CardDeck:
        data, lines = _read_toml(path, rel)
        return parse_card_deck(data, _Ctx(rel, lines), module_id=module_id, chapter_id=chapter_id, source_file=rel)

    def lesson(self, path: Path, rel: str, chapter: Chapter) -> Lesson:
        text = read_content_text(path, rel)
        try:
            lesson = parse_lesson(text, chapter.id)
        except ContentError as error:
            raise error.at(rel) from None
        checkpoints = tuple(replace(checkpoint, part=replace(checkpoint.part, competences=chapter.competences))
                            for checkpoint in lesson.checkpoints)
        return replace(lesson, checkpoints=checkpoints)

    def question_file(self, path: Path, rel: str, *, usage: str, id_kind: str, module_id: str, chapter_id: str,
                      id_prefix: str) -> tuple[Item, ...]:
        data, lines = _read_toml(path, rel)
        ctx = _Ctx(rel, lines)
        _check_keys(data, ('question',), ctx)
        return _questions(data, ctx, usage=usage, module_id=module_id, chapter_id=chapter_id, id_kind=id_kind,
                          id_prefix=id_prefix, source_file=rel)

    def quiz(self, path: Path, rel: str, *, module_id: str, chapter_id: str, id_prefix: str) -> QuizSpec:
        data, lines = _read_toml(path, rel)
        ctx = _Ctx(rel, lines)
        _check_keys(data, ('quiz', 'question'), ctx)
        header = _get(data, 'quiz', ctx, 'table', required=True)
        hctx = ctx.child('[quiz]', '[quiz]')
        _check_keys(header, ('duree_min', 'n_questions'), hctx, table='[quiz]')
        duree = _get(header, 'duree_min', hctx, 'int', required=True, lo=1)
        count = _get(header, 'n_questions', hctx, 'int', required=True, lo=1)
        pool = _questions(data, ctx, usage='quiz', module_id=module_id, chapter_id=chapter_id,
                          id_kind='quiz_question', id_prefix=id_prefix, source_file=rel)
        return QuizSpec(duree_min=duree, n_questions=count, pool=pool)

    def exam(self, folder: Path, module: Module) -> ExamSpec:
        rel = f'modules/{folder.name}/examen.toml'
        data, lines = _read_toml(folder / 'examen.toml', rel)
        ctx = _Ctx(rel, lines)
        _check_keys(data, ('examen', 'question'), ctx)
        header = _get(data, 'examen', ctx, 'table', required=True)
        hctx = ctx.child('[examen]', '[examen]')
        _check_keys(header, ('duree_min', 'calculatrice'), hctx, table='[examen]')
        duree = _get(header, 'duree_min', hctx, 'int', default=rules.EXAM_DEFAULT_DURATION_MIN, lo=1)
        calculatrice = _get(header, 'calculatrice', hctx, 'bool', required=True)
        slots: list[ExamSlot] = []
        for index, record in enumerate(_get(data, 'question', ctx, 'table_list', default=[]), 1):
            slot_id = record.get('id')
            sctx = ctx.child(f'emplacement {slot_id}' if isinstance(slot_id, str) else f'[[question]] n° {index}',
                             _id_needle(record))
            slots.append(_exam_slot(record, sctx, module_id=module.id, calculatrice=calculatrice, source_file=rel))
        labs = self.labs(folder / 'X', f'{module.id}.X', f'modules/{folder.name}/X/')
        return ExamSpec(module_id=module.id, duree_min=duree, slots=tuple(slots), labs=labs)

    def dossier(self, folder: Path, module: Module) -> DossierSpec:
        rel = f'modules/{folder.name}/dossier.toml'
        data, lines = _read_toml(folder / 'dossier.toml', rel)
        ctx = _Ctx(rel, lines, 'dossier', 1)
        scalars = frozenset({'consignes', 'livrables', 'format_oral'})
        _check_keys(data, scalars | {'critere', 'oral'}, ctx)
        return DossierSpec(
            module_id=module.id, consignes=_get(data, 'consignes', ctx, 'str', required=True, nonempty=True),
            livrables=_get(data, 'livrables', ctx, 'str_list', required=True),
            criteres=tuple(_each(_get(data, 'critere', ctx, 'table_list', required=True), ctx, '[[critere]]',
                                 lambda entry, sub: _dossier_critere(entry, sub, scalars), key='texte')),
            format_oral=_get(data, 'format_oral', ctx, 'str', required=True, allowed=FORMATS_ORAUX),
            questions_orales=tuple(_each(_get(data, 'oral', ctx, 'table_list', required=True), ctx, '[[oral]]',
                                         lambda entry, sub: _dossier_oral(entry, sub, scalars), key='question')))

    def labs(self, directory: Path, owner_id: str, base: str) -> tuple[Lab, ...]:
        if not directory.is_dir():
            return ()
        labs: list[Lab] = []
        for sub in sorted(directory.iterdir()):
            if sub.is_dir() and _LAB_DIR_RE.match(sub.name):
                rel = f'{base}{sub.name}/'
                lab = self.guard(rel, lambda sub=sub, rel=rel: _load_lab(sub, f'{owner_id}.{sub.name}', rel), None)
                if lab is not None:
                    labs.append(lab)
        return tuple(labs)

    def blind_keys(self, path: Path, rel: str) -> dict[str, BlindKey]:
        data, lines = _read_toml(path, rel)
        ctx = _Ctx(rel, lines)
        _check_keys(data, ('cle',), ctx)
        keys: dict[str, BlindKey] = {}
        for index, entry in enumerate(_get(data, 'cle', ctx, 'table_list', default=[]), 1):
            question = entry.get('question')
            label = f'[[cle]] {question}' if isinstance(question, str) else f'[[cle]] n° {index}'
            if isinstance(entry.get('partie'), str):
                label += f' partie {entry["partie"]}'
            ectx = ctx.child(label, _id_needle(entry, 'question'))
            _check_keys(entry, ('question', 'partie', 'choix', 'texte'), ectx, table='[[cle]]')
            question = _get(entry, 'question', ectx, 'str', required=True, pattern='item')
            partie = _get(entry, 'partie', ectx, 'str', pattern='part')     # a part of a probleme
            if partie is None and 'partie' in entry:
                continue                        # unreadable part id (reported): never read as an item key
            partie = partie or ''
            choix = _get(entry, 'choix', ectx, 'int_list')
            texte = _get(entry, 'texte', ectx, 'str')
            if (choix is None) == (texte is None):
                ectx.fail('exactement un des champs « choix » (QCM) ou « texte » (réponse tapée)')
            if choix is not None and (not choix or any(index < 0 for index in choix)):
                ectx.fail('« choix » : des indices d\'options ≥ 0, dans l\'ordre de rédaction', key='choix')
            keys.setdefault(f'{question}#{partie}' if partie else question,
                            BlindKey(question_id=question, choix=tuple(choix or ()), texte=texte, partie=partie))
        return keys

    def diagnostics(self) -> tuple[dict[str, InitialDiagnostic], dict[str, BlindKey]]:
        base = self.root / 'diagnostics'
        found: dict[str, InitialDiagnostic] = {}
        keys: dict[str, BlindKey] = {}
        if not base.is_dir():
            return found, keys
        for path in sorted(base.glob('*.toml')):
            rel = f'diagnostics/{path.name}'
            if path.name == 'cles_independantes.toml':
                keys = self.guard(rel, lambda path=path, rel=rel: self.blind_keys(path, rel), {})
                continue
            diagnostic = self.guard(rel, lambda path=path, rel=rel: self.initial_diagnostic(path, rel), None)
            if diagnostic is not None:
                found.setdefault(diagnostic.id, diagnostic)
        order = {name: index for index, name in enumerate(rules.INITIAL_DIAGNOSTICS)}
        ordered = sorted(found.values(), key=lambda diagnostic: (order.get(diagnostic.id, len(order)), diagnostic.id))
        return {diagnostic.id: diagnostic for diagnostic in ordered}, keys

    def initial_diagnostic(self, path: Path, rel: str) -> InitialDiagnostic:
        data, lines = _read_toml(path, rel)
        ctx = _Ctx(rel, lines)
        _check_keys(data, ('diagnostic', 'question'), ctx)
        header = _get(data, 'diagnostic', ctx, 'table', required=True)
        hctx = ctx.child('[diagnostic]', '[diagnostic]')
        _check_keys(header, ('id', 'titre', 'domaine', 'duree_min', 'modules'), hctx, table='[diagnostic]')
        diagnostic_id = _get(header, 'id', hctx, 'str', required=True, pattern='initial_diagnostic')
        if diagnostic_id != path.stem:
            hctx.fail(f'l\'identifiant « {diagnostic_id} » diffère du nom du fichier « {path.name} »', key='id',
                      code='E010')
        titre = _get(header, 'titre', hctx, 'str', required=True, nonempty=True)
        domaine = _get(header, 'domaine', hctx, 'int', required=True, lo=1, hi=5)
        duree = _get(header, 'duree_min', hctx, 'int', required=True, lo=1)
        modules = _get(header, 'modules', hctx, 'str_list', required=True, pattern='module', nonempty=True)
        items = _questions(data, ctx, usage='diagnostic_initial', module_id=None, chapter_id=None,
                           id_kind='initial_diagnostic_question', id_prefix=diagnostic_id, source_file=rel)
        return InitialDiagnostic(id=diagnostic_id, titre=titre, domaine=domaine, duree_min=duree, modules=modules,
                                 items=items)


def _dossier_critere(entry: Mapping[str, Any], ctx: _Ctx, scalars: frozenset[str]) -> Critere:
    _check_keys(entry, ('texte', 'points', 'cle'), ctx, misplaced=scalars, table='[[critere]]')
    return _critere(entry, ctx)


def _dossier_oral(entry: Mapping[str, Any], ctx: _Ctx, scalars: frozenset[str]) -> str:
    _check_keys(entry, ('question',), ctx, misplaced=scalars, table='[[oral]]')
    return _oral(entry, ctx)


def _load_lab(directory: Path, lab_id: str, rel: str) -> Lab:
    enonce_path = directory / 'enonce.md'
    enonce = read_content_text(enonce_path, rel + 'enonce.md') if enonce_path.is_file() else ''
    donnees: tuple[str, ...] = ()
    listing = directory / 'donnees.txt'
    if listing.is_file():
        text = read_content_text(listing, rel + 'donnees.txt')
        names = []
        for number, line in enumerate(text.split('\n'), 1):
            name = line.strip()
            if not name:
                continue
            if '/' in name or '\\' in name or name in ('.', '..') or name.startswith('.'):
                raise ContentError(f'donnees.txt : « {name} » n\'est pas un simple nom de fichier de content/data/',
                                   rel + 'donnees.txt', number, code='E040')
            names.append(name)
        donnees = tuple(names)
    return Lab(id=lab_id, directory=directory, enonce=enonce, donnees=donnees)


# --- Public entry points (§3.12) -------------------------------------------------------------------------

def _load(root: Path | None, strict: bool) -> tuple[Curriculum, tuple[ContentError, ...]]:
    base = Path(root) if root is not None else Path(paths.CONTENT_DIR)
    loader = _Loader(base, strict)
    try:
        curriculum = loader.run()
    except Exception as exc:                 # last resort: a non-strict load never raises on content
        if strict:
            raise
        loader.errors.append(ContentError(f'erreur inattendue du chargeur : {type(exc).__name__} : {exc}', '.',
                                          code='E001'))
        curriculum = loader.curriculum({}, {}, {}, {}, {}, {}, {}, (), {})
    return curriculum, tuple(loader.errors)


def load_curriculum(root: Path | None = None, *, strict: bool = False) -> Curriculum:
    """Load everything under content/. strict=True raises on the first error (linter, tests);
    strict=False records errors in Curriculum.load_errors and treats the faulty module as a fiche."""
    return _load(root, strict)[0]


def load_with_errors(root: Path | None = None) -> tuple[Curriculum, tuple[ContentError, ...]]:
    """Non-strict load that also returns the structured errors (code, path, line, message) behind
    Curriculum.load_errors, in the same order (for the linter)."""
    return _load(root, False)


def content_mtime(root: Path | None = None) -> float:
    """Newest modification time of any file under content/ (cache key, §9.3).

    Directories count too (a deleted file changes its folder's time); 0.0 if the folder is missing."""
    base = Path(root) if root is not None else Path(paths.CONTENT_DIR)
    try:
        newest = base.stat().st_mtime
    except OSError:
        return 0.0
    for directory, subdirectories, files in os.walk(base):
        subdirectories[:] = [name for name in subdirectories if name != '__pycache__']
        for name in subdirectories + files:
            try:
                newest = max(newest, os.stat(os.path.join(directory, name)).st_mtime)
            except OSError:
                continue
    return newest


def _tree_files(directory: Path) -> list[Path]:
    if not directory.is_dir():
        return []
    found: list[Path] = []
    for path in directory.rglob('*'):
        relative = path.relative_to(directory).parts
        if path.is_file() and not any(part.startswith('.') or part == '__pycache__' for part in relative) \
                and path.suffix != '.pyc':
            found.append(path)
    return found


def _assessment_files(root: Path, assessment_id: str) -> list[Path]:
    modules = root / 'modules'
    if is_id('chapter_diagnostic', assessment_id) or is_id('quiz', assessment_id):
        chapter_id, kind = assessment_id.rsplit('.', 1)
        module_id = module_of_id(chapter_id)
        name = 'diagnostic.toml' if kind == 'DIAG' else 'quiz.toml'
        candidates = [modules / str(module_id) / f'C{chapter_id.rsplit(".C", 1)[1]}' / name]
    elif is_id('exam', assessment_id) or is_id('reevaluation', assessment_id):
        folder = modules / str(module_of_id(assessment_id))
        if not (folder / 'examen.toml').is_file():
            return []
        candidates = [folder / 'examen.toml'] + _tree_files(folder / 'X')
    elif is_id('dossier', assessment_id):
        candidates = [modules / str(module_of_id(assessment_id)) / 'dossier.toml']
    elif is_id('initial_diagnostic', assessment_id):
        candidates = [root / 'diagnostics' / f'{assessment_id}.toml']
    elif is_id('project', assessment_id):
        candidates = [root / 'projets' / f'{assessment_id}.toml']
    elif is_id('cumulative', assessment_id):
        candidates = []
        if modules.is_dir():
            for folder in sorted(modules.iterdir()):
                if (folder / 'examen.toml').is_file():
                    candidates += [folder / 'examen.toml'] + _tree_files(folder / 'X')
    elif assessment_id == 'RAPPEL':
        candidates = sorted(modules.glob('*/C*/quiz.toml')) if modules.is_dir() else []
    else:
        raise KeyError(f'évaluation inconnue : {assessment_id}')
    return [path for path in candidates if path.is_file()]


def content_hash(curriculum: Curriculum, assessment_id: str) -> str:
    """16 hex chars of the sha256 of the source file(s) of an assessment, read under curriculum.root.

    One file: the sha256 of its bytes. Several (an exam with its X/ labs, CUM-Txx = every examen.toml
    with its labs, RAPPEL = every quiz.toml): the sha256 of the sorted (relative path, sha256 of the
    bytes) list. KeyError when the id is not an assessment or project id, or no source file exists."""
    root = Path(curriculum.root)
    files = sorted(_assessment_files(root, assessment_id), key=lambda path: path.relative_to(root).as_posix())
    if not files:
        raise KeyError(f'aucun fichier source pour l\'évaluation {assessment_id}')
    if len(files) == 1:
        digest = hashlib.sha256(files[0].read_bytes())
    else:
        digest = hashlib.sha256()
        for path in files:
            digest.update(path.relative_to(root).as_posix().encode('utf-8') + b'\0')
            digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()[:rules.CONTENT_HASH_HEX_CHARS]


def public_lab_files(lab: Lab) -> Mapping[str, str]:
    """Return {'enonce.md': …, 'depart.py': …}: what may be shown before a pass (never tests or corrige).

    Both keys are always present; a missing file gives '' (enonce.md falls back to lab.enonce)."""
    files: dict[str, str] = {}
    for name in PUBLIC_LAB_FILES:
        try:
            files[name] = (Path(lab.directory) / name).read_text(encoding='utf-8')
        except OSError:
            files[name] = lab.enonce if name == 'enonce.md' else ''
    return files
