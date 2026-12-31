from __future__ import annotations

# Linter of the Quant Academy content (SPEC §11.1 to §11.4): every rule E001-E055, C101-C190 and
# W001-W005 on the content tree academy/content/ (or a fixture tree), with French messages that
# name the file and the line.
#
#   python -m academy lint [--module ID]            (= python -m academy.tools.validate …)
#
# Exit code 1 when at least one issue is an 'erreur', 0 otherwise (warnings never fail), 2 for a
# usage error.
#
# How it works. The tree is loaded by engine/content.py (syntax, schemas, lesson grammar, value
# sets: E001-E005, E010, E020, E035, E038, E040, E050, E053), with one difference: a module or a
# project with a load error keeps the content that did load, so that every other file of it is
# still checked (the app's non-strict load turns it into a fiche). The linter then adds the
# cross-file rules (E011-E018), maths hygiene (E021), the key checks through engine/grading.py
# (E030-E037), the labs and lesson code (E040, E051, run in child processes), facts (E050,
# E052), registries (E054, E055), the warnings (W001-W005) and, for `statut = 'redige'` only,
# the completeness checklist of §11.3 (C101-C180). C190 (no flattery) applies to every file.
#
# Code is executed only here and in academy/lab (SPEC §0): labs through academy.lab.runner when it
# exists, otherwise through a local child process `python -X utf8` with a timeout; lesson python
# blocks with cwd = <content>/data. Nothing is ever written under the content tree.
#
# Additions to the §11.1 listing (documented in the WP-A report): validate(..., execute=True)
# (False skips every child process: E040 runs, E051, E052 recipes), RULES, format_issue,
# maths_problems (E021 on one text), flattery_hits (C190 on one text), needs_blind_key,
# blind_key_parts, blind_key_id, load_for_lint, run_lab_tests, run_python_block, and the CLI
# options --racine, --sans-execution, --erreurs and --regles.
# v2 cards (docs/quant_academy/V2.md §3): C<n>/cartes.toml (notions, K questions checked like any question),
# C<n>/cartes.md (grammar and refs through tools/cards.py), C<n>/figures/*.svg and C<n>/fichiers/*.csv, *.xlsx
# (tools/sheets.py, E056) are allowed files.
# Data the project may not redistribute (data/non_publiees.toml, tools/donnees.py): when such a file is missing, what
# reads it is skipped with a warning (W008) instead of an error.

import ast
import functools
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from collections import Counter
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass, replace
from fractions import Fraction
from pathlib import Path
from typing import Any, Literal

from academy import paths
from academy.engine import content, grading, rules
from academy.engine import mathparse as mp
from academy.engine.content import ContentError
from academy.engine.model import (
    CARD_USAGE, Chapter, Curriculum, Item, Lab, Module, Part, Project, is_id, module_of_id,
)
from academy.tools import cards, donnees, katex_macros, programmes, salles, sheets

Severity = Literal['erreur', 'avertissement']


@dataclass(frozen=True)
class LintIssue:
    code: str
    severity: Severity
    path: str           # relative to the content root, '/' separators ('' for the whole tree)
    line: int           # 1-based; 0 when unknown
    message: str        # French

    def __str__(self) -> str:
        return format_issue(self)


# Every rule code (§11.2-§11.4), with a short French title (used by --regles and the tests).
RULES: Mapping[str, str] = {
    'E001': 'TOML illisible',
    'E002': 'chaîne TOML non littérale (échappement, guillemets doubles) ou caractère de contrôle',
    'E003': 'champ inconnu, manquant, de mauvais type ou valeur non admise',
    'E004': 'ordre des clés TOML',
    'E005': 'encodage du fichier (BOM, CRLF, tabulation, pas UTF-8)',
    'E010': 'identifiant, dossier, fichier ou numérotation',
    'E011': 'identifiant en double',
    'E012': 'référence à un objet inconnu',
    'E013': 'département, semestre ou mois incohérents',
    'E014': 'cycle de prérequis, ordre des mois ou ordre d\'un parcours',
    'E015': 'prérequis critique hors des prérequis transitifs',
    'E016': "règle d'ordre du §2.2",
    'E017': 'budget horaire mensuel dépassé',
    'E018': 'module à examen avec prérequis sans prérequis critiques',
    'E020': 'grammaire de la leçon',
    'E021': 'hygiène des maths (KaTeX)',
    'E030': 'clé illisible',
    'E031': "la clé tapée comme réponse n'obtient pas tous les points",
    'E032': 'piège noté correct, en double ou illisible',
    'E033': 'verif en désaccord avec la clé, ou manquante',
    'E034': 'QCM mal formé',
    'E035': 'problème ou partie ouverte mal formés',
    'E036': 'indices ou solution',
    'E037': 'seconde clé aveugle manquante ou discordante',
    'E038': 'jeux de valeurs',
    'E040': 'lab',
    'E050': 'bloc finance',
    'E051': 'bloc python',
    'E052': 'fait sans recette ou recette en désaccord',
    'E053': 'bloc références',
    'E054': 'référence juridique non vérifiée',
    'E055': 'critères et oral de projet ou de dossier',
    'E056': 'fichier de tableur à télécharger',
    'E057': 'programme à écrire : corrigé, départ, tests ou pièges qui ne donnent pas ce qui est écrit',
    'E058': 'lignes de code à ranger ou sortie à prédire : le programme lancé dit autre chose',
    'W001': 'références non vérifiées',
    'W002': 'clés vérifiées seulement à la main',
    'W003': 'module en brouillon',
    'W004': 'chapitre sans source vérifiée',
    'W005': 'réponse texte de commande ou de code sans strict',
    'W006': 'notion sans question de révision suffisante, ou question sans notion',
    'W007': 'probabilité demandée sans forme = probabilite',
    'W008': 'donnée non publiée absente : contrôles sautés',
    'W009': 'programme à écrire : résultat recopié non repéré, ligne trop longue pour un téléphone, pièges',
    'C101': 'module complet : fiche',
    'C110': 'module complet : leçon',
    'C120': 'module complet : diagnostic de chapitre',
    'C130': 'module complet : exercices',
    'C140': 'module complet : quiz',
    'C150': 'module complet : examen',
    'C155': 'module complet : dossier',
    'C160': 'module complet : projet',
    'C170': 'module complet : labs (INFO)',
    'C180': 'module complet : secondes clés',
    'C190': 'pas de flatterie dans les retours',
}


# W005 (review ASM-6): the texte fold keeps letters and digits only (§4.2), so a command or a piece
# of code loses what makes it right: 'python -v' matches 'python -V', 'lsl' matches 'ls -l'.
_CODE_LIKE = re.compile(r'(?:^|\s)--?[A-Za-z]|[()\[\]{}_/\\]|[A-Za-z0-9]\.[A-Za-z_]')


def code_like_answers(part: Part) -> tuple[str, ...]:
    """Accepted answers of a non-strict texte part that look like a command or code (W005)."""
    if part.type != 'texte' or part.strict:
        return ()
    answers = ((part.reponse,) if part.reponse else ()) + tuple(part.acceptees)
    return tuple(answer for answer in answers if answer and _CODE_LIKE.search(answer))


def _code_like_message(label: str, found: Sequence[str]) -> str:
    return (f'{label} : réponse(s) acceptée(s) de commande ou de code sans strict = true '
            f'({" ; ".join(_excerpt(answer, 40) for answer in found)}) : la comparaison ne garde que lettres et '
            'chiffres ; mets strict = true et liste chaque forme acceptée')


_ASKS_PROBABILITY_RE = re.compile(
    r"(?:quelle (?:est|sera|serait)|calcule|donne|détermine|estime|trouve|quelle)\s+(?:donc |alors |maintenant )?"
    r"(?:la probabilité|\$P(?:_\{?[^$()]*\}?)?\()", re.IGNORECASE)


def _plain_probability(part: Part) -> bool:
    """A `nombre` without unit, between 0 and 1, whose question asks for a probability: '25 %' and '1/4' are right
    answers that only forme = 'probabilite' accepts."""
    if part.type != 'nombre' or part.unite or part.forme or not _ASKS_PROBABILITY_RE.search(part.enonce):
        return False
    try:
        return 0 <= mp.parse_number(part.reponse or '') <= 1
    except mp.ParseError:
        return False


def _probability_message(label: str) -> str:
    return (f'{label} : la question demande une probabilité, et seul le nombre décimal est accepté ; mets forme = '
            'probabilite pour lire aussi « 25 % » et « 1/4 »')


def severity_of(code: str) -> Severity:
    """'avertissement' for W codes, 'erreur' for every other code."""
    return 'avertissement' if code.startswith('W') else 'erreur'


def format_issue(issue: LintIssue) -> str:
    """'path:line: [code] message' (§11.1)."""
    return f'{issue.path or "."}:{issue.line}: [{issue.code}] {issue.message}'


# --- Constants -------------------------------------------------------------------------------------

# Ordering guards of §2.2 (E016): module -> modules its prerequisite closure must contain.
ORDERING_GUARDS: Mapping[str, tuple[str, ...]] = {
    'PROB-201': ('MATH-104', 'MATH-202'),
    'PROB-401': ('MATH-301', 'MATH-302', 'PROB-301'),
    'QUANT-301': ('PROB-301', 'MATH-202', 'FIN-301'),
    'QUANT-408': ('PROB-401', 'QUANT-301'),
    'QUANT-403': ('QUANT-402',),
    'QUANT-404': ('QUANT-402',),
    'QUANT-405': ('QUANT-402',),
    'INFO-203': ('PROB-201',),
    'INFO-204': ('PROB-202',),
    # merged curriculum (research report 04 §10.5)
    'PHYS-201': ('MATH-103',),
    'PHYS-203': ('MATH-202',),
    'PHYS-304': ('MATH-204',),
    'PHYS-403': ('MATH-204',),
    'IA-301': ('MATH-201', 'PROB-201'),
}
QUANT_ADVANCED_GUARD: tuple[str, ...] = ('MATH-201', 'MATH-202', 'PROB-201')   # every QUANT-4xx and QUANT-6xx

LEGAL_MATIERE = 'HF.juridique_operationnel'
LEGAL_CRITERION = 'texte officiel'          # C155: "chaque affirmation juridique cite un texte officiel vérifié"
SKELETON_MARKER = 'À RÉDIGER'               # left by tools/new_module.py; refused in a redige module

# String fields shown to the student (scanned by E021); every other TOML string is a machine field.
DISPLAY_KEYS = frozenset({'enonce', 'solution', 'indices', 'texte', 'retour', 'criteres', 'renvoi', 'titre', 'elements',
                          'objectifs', 'theorie', 'demonstrations', 'note', 'description', 'livrables',
                          'consignes', 'question', 'objectif', 'sans_propriete', 'sans_python', 'message'})
FEEDBACK_KEYS = frozenset({'retour', 'message'})       # C190 scans these (and lab assertion messages)

FLATTERY_WORDS = ('bravo', 'félicitations', 'excellent', 'parfait', 'génial', 'super', 'impressionnant',
                  'brillant')
_FLATTERY_RE = re.compile(r'(?<!\w)(bravo|félicitations?|excellent(?:e|s|es)?|parfait(?:e|s|es)?|'
                          r'géniale?s?|géniaux|super|impressionnant(?:e|s|es)?|brillant(?:e|s|es)?)(?!\w)',
                          re.IGNORECASE)

_TEXT_SUFFIXES = frozenset({'.toml', '.md', '.py', '.txt', '.csv', '.ipynb', '.json'})
_MODULE_FILES = frozenset({'module.toml', 'examen.toml', 'dossier.toml', 'cles_independantes.toml'})
_CHAPTER_FILES = frozenset({'lecon.md', 'diagnostic.toml', 'exercices.toml', 'quiz.toml',
                            'cartes.md', 'cartes.toml'})          # the last two: v2 cards (V2.md §3)
_FIGURES_DIR = 'figures'                    # C<n>/figures/*.svg: static figures of the v2 cards
_LAB_FILES = ('enonce.md', 'depart.py', 'tests.py', 'corrige.py')
_LAB_OPTIONAL = frozenset({'donnees.txt'})
_ROOT_FILES = frozenset({'departements.toml', 'calendrier.toml', 'references.toml', 'erreurs.toml', content.PARCOURS_FILE,
                         salles.SALLES_FILE})
_ROOT_DIRS = frozenset({'modules', 'projets', 'diagnostics', 'data'})

_CHAPTER_DIR_RE = re.compile(r'C[1-9]\Z')
_LAB_DIR_RE = re.compile(r'L[0-9]{2}\Z')
_INPUT_RE = re.compile(r'\binput\s*\(')
_HTML_RE = re.compile(r'<(?:!--|/?[A-Za-z][A-Za-z0-9-]*(?:\s[^<>\n]*)?/?>)')
_PLACEHOLDER_RE = re.compile(r'<<[A-Za-z_][A-Za-z0-9_]*>>')
_TITRE_ATTR_RE = re.compile(r'titre="([^"]*)"')
_QUESTION_NUMBER_RE = re.compile(r'(?:\.[DEQK]|\.Q)([0-9]{2})\Z')

# Hints for characters typed directly in maths (E021).
_UNICODE_HINTS = {
    '≤': '\\leq', '≥': '\\geq', '≠': '\\neq', '×': '\\times', '÷': '\\div', '−': '-', '…': '\\dots',
    '∞': '\\infty', '·': '\\cdot', '±': '\\pm', '→': '\\to', '∈': '\\in', '≈': '\\approx', '√': '\\sqrt{…}',
    ' ': 'une espace ordinaire', ' ': 'une espace ordinaire ou \\,', 'π': '\\pi', 'σ': '\\sigma',
    'μ': '\\mu', 'α': '\\alpha', 'β': '\\beta', 'Δ': '\\Delta', '’': "'",
}


# --- E021: maths hygiene of one text ----------------------------------------------------------------

def _mask(text: str, spans: Iterable[tuple[int, int]]) -> str:
    """Replace the characters of the spans by spaces (newlines kept), so offsets do not move."""
    chars = list(text)
    for start, stop in spans:
        for index in range(max(start, 0), min(stop, len(chars))):
            if chars[index] != '\n':
                chars[index] = ' '
    return ''.join(chars)


def _excerpt(text: str, limit: int = 50) -> str:
    flat = ' '.join(text.split())
    return flat if len(flat) <= limit else flat[:limit - 1] + '…'


def _matching_brace(body: str, start: int) -> int | None:
    """Index of the '}' closing the '{' at `start` (escaped braces skipped), or None."""
    depth = 0
    index = start
    while index < len(body):
        char = body[index]
        if char == '\\':
            index += 2
            continue
        if char == '{':
            depth += 1
        elif char == '}':
            depth -= 1
            if depth == 0:
                return index
        index += 1
    return None


def _maths_body_problems(body: str) -> list[tuple[int, str]]:
    """Problems inside one maths span (offsets relative to the body)."""
    problems: list[tuple[int, str]] = []
    depth = 0
    lefts = rights = 0
    environments: list[tuple[str, int]] = []
    text_ranges: list[tuple[int, int]] = []
    index, size = 0, len(body)
    while index < size:
        char = body[index]
        if char == '\\':
            if index + 1 >= size:
                problems.append((index, 'barre oblique inverse isolée à la fin des maths'))
                break
            following = body[index + 1]
            if following.isascii() and following.isalpha():
                stop = index + 1
                while stop < size and body[stop].isascii() and body[stop].isalpha():
                    stop += 1
                name = body[index + 1:stop]
                if name not in katex_macros.ALLOWED_COMMANDS:
                    known = f'\\{name}' in katex_macros.KNOWN_FAILURES
                    problems.append((index, f'commande « \\{name} » hors de la liste autorisée de KaTeX (§3.1)'
                                            + (' : elle échoue dans KaTeX' if known else '')))
                elif name in ('begin', 'end'):
                    found = re.match(r'\s*\{([^{}]*)\}', body[stop:])
                    if found is None:
                        problems.append((index, f'\\{name} sans nom d\'environnement entre accolades'))
                    else:
                        environment = found.group(1).strip()
                        if environment not in katex_macros.ALLOWED_ENVIRONMENTS:
                            allowed = ', '.join(sorted(katex_macros.ALLOWED_ENVIRONMENTS))
                            problems.append((index, f'environnement « {environment} » non autorisé '
                                                    f'(environnements admis : {allowed})'))
                        if name == 'begin':
                            environments.append((environment, index))
                        elif environments and environments[-1][0] == environment:
                            environments.pop()
                        else:
                            problems.append((index, f'\\end{{{environment}}} sans \\begin{{{environment}}} '
                                                    'correspondant'))
                        stop += found.end()
                elif name == 'left':
                    lefts += 1
                elif name == 'right':
                    rights += 1
                elif name in katex_macros.TEXT_MODE_COMMANDS:
                    cursor = stop
                    while cursor < size and body[cursor] == ' ':
                        cursor += 1
                    if cursor < size and body[cursor] == '{':
                        closing = _matching_brace(body, cursor)
                        if closing is not None:
                            text_ranges.append((cursor + 1, closing))
                            inner = body[cursor + 1:closing]
                            for found in re.finditer(r'(?<!\\)_', inner):
                                problems.append((cursor + 1 + found.start(),
                                                 f'« _ » non échappé dans \\{name}{{…}} : écris « \\_ » '
                                                 '(sinon KaTeX refuse le texte)'))
                index = stop
                continue
            if following not in katex_macros.ALLOWED_SYMBOL_COMMANDS:
                if following in '([':
                    problems.append((index, f'« \\{following} » : les maths s\'écrivent entre $…$ ou $$…$$, '
                                            'jamais \\(…\\) ni \\[…\\]'))
                elif following.isascii() and not following.isspace():
                    problems.append((index, f'commande « \\{following} » hors de la liste autorisée de KaTeX '
                                            '(§3.1)'))
            index += 2
            continue
        if char == '{':
            depth += 1
        elif char == '}':
            depth -= 1
            if depth < 0:
                problems.append((index, 'accolade fermante « } » sans accolade ouvrante'))
                depth = 0
        elif char == '%':
            problems.append((index, '« % » nu dans les maths : écris « \\% » (un % nu commence un commentaire '
                                    'TeX et efface la suite)'))
        index += 1
    if depth > 0:
        problems.append((len(body), f'{depth} accolade(s) « {{ » non fermée(s)'))
    if lefts != rights:
        problems.append((0, f'\\left et \\right non appariés ({lefts} \\left, {rights} \\right)'))
    for environment, position in environments:
        problems.append((position, f'\\begin{{{environment}}} sans \\end{{{environment}}}'))
    for position, char in enumerate(body):
        if ord(char) < 128:
            continue
        if char == '€':
            problems.append((position, '« € » dans les maths : écris \\text{EUR} dans les maths, ou € hors des maths'))
            continue
        if any(start <= position < stop for start, stop in text_ranges):
            continue
        hint = _UNICODE_HINTS.get(char)
        advice = f' : écris {hint}' if hint else ' : un mot français se met dans \\text{…}'
        problems.append((position, f'caractère non ASCII « {char} » dans les maths hors de \\text{{…}}{advice}'))
    return problems


def maths_problems(text: str) -> list[tuple[int, str]]:
    """E021 on one Markdown text: (offset, French message) for each problem, in text order.

    Code fences and inline code spans are skipped (§3.1 rule 6). Checks: unbalanced $ or $$, \\( and
    \\[, raw HTML tags outside maths, and inside maths: bare %, unescaped _ in \\text{…}, commands and
    environments outside the allow-list (tools/katex_macros.py), unbalanced braces, \\left/\\right
    and \\begin/\\end, non-ASCII characters outside \\text{…}, € anywhere."""
    masked = _mask(text, content.code_spans(text))
    problems: list[tuple[int, str]] = []
    spans: list[tuple[int, int, str]] = []
    index, size = 0, len(masked)
    while index < size:
        char = masked[index]
        if char == '\\':
            following = masked[index + 1:index + 2]
            if following in ('(', '['):
                problems.append((index, f'« \\{following} » : les maths s\'écrivent entre $…$ ou $$…$$, '
                                        'jamais \\(…\\) ni \\[…\\]'))
            index += 2
            continue
        if char == '$':
            delimiter = '$$' if masked.startswith('$$', index) else '$'
            cursor = index + len(delimiter)
            while cursor < size and not masked.startswith(delimiter, cursor):
                cursor += 2 if masked[cursor] == '\\' else 1
            if cursor >= size:
                problems.append((index, f'« {delimiter} » ouvert sans « {delimiter} » fermant près de '
                                        f'« {_excerpt(text[index:index + 40])} » (le $ est réservé aux maths ; '
                                        'une somme s\'écrit USD, EUR ou €)'))
                index += len(delimiter)
                continue
            spans.append((index + len(delimiter), cursor, delimiter))
            index = cursor + len(delimiter)
            continue
        index += 1
    outside = _mask(masked, [(start - len(delimiter), stop + len(delimiter)) for start, stop, delimiter in spans])
    for found in _HTML_RE.finditer(outside):
        problems.append((found.start(), f'balise HTML « {_excerpt(found.group(), 30)} » : le HTML brut est '
                                        'interdit dans le contenu'))
    for start, stop, delimiter in spans:
        body = masked[start:stop]
        shown = f'{delimiter}{_excerpt(text[start:stop])}{delimiter}'
        for offset, message in _maths_body_problems(body):
            problems.append((start + offset, f'{message}, dans « {shown} »'))
    return sorted(problems, key=lambda problem: problem[0])


def flattery_hits(text: str) -> list[tuple[int, str]]:
    """C190 on one text: (offset, word) for each praise word outside code spans (§11.4)."""
    masked = _mask(text, content.code_spans(text))
    return [(found.start(), found.group()) for found in _FLATTERY_RE.finditer(masked)]


def _lesson_scan_text(text: str) -> str:
    """lecon.md with every ':::' line blanked except the value of its titre attribute (shown)."""
    lines = []
    for line in text.split('\n'):
        if line.startswith(':::'):
            kept = [' '] * len(line)
            for found in _TITRE_ATTR_RE.finditer(line):
                for index in range(found.start(1), found.end(1)):
                    kept[index] = line[index]
            line = ''.join(kept)
        lines.append(line)
    return '\n'.join(lines)


def _neutralise_placeholders(text: str) -> str:
    """<<name>> -> '1' padded with spaces (same length), for E021 and C190 on raw value-set texts."""
    return _PLACEHOLDER_RE.sub(lambda found: '1' + ' ' * (len(found.group()) - 1), text)


# --- Blind keys (E037) ----------------------------------------------------------------------------

_CLE_HEADER_RE = re.compile(r'^\s*\[\[cle\]\]')     # one entry of a key file


def _part_needs_blind_key(part: Part) -> bool:
    if programmes.concerned(part):
        return False                   # the linter runs the program: that is the second, independent key (E057, E058)
    return part.type in ('qcm', 'qcm_multi', 'texte', 'ordre') or (part.verif is not None and part.verif.kind == 'manuel')


def blind_key_parts(item: Item) -> tuple[Part, ...]:
    """Parts of an item that E037 covers: the single part of an atomic qcm, qcm_multi, texte or ordre item, or
    of one whose key is verif = { manuel = … }; for a probleme, every part that meets the same test."""
    if item.type != 'probleme' and len(item.parts) != 1:
        return ()
    return tuple(part for part in item.parts if _part_needs_blind_key(part))


def needs_blind_key(item: Item, part: Part | None = None) -> bool:
    """True if E037 covers the item (at least one of its parts) or, with `part`, that part of the item."""
    covered = blind_key_parts(item)
    return bool(covered) if part is None else any(found.id == part.id for found in covered)


def blind_key_id(item: Item, part: Part | None = None) -> str:
    """Key of Curriculum.blind_keys: the item id ([[cle]] question = item id, the value-set suffix
    included); for a part of a probleme, 'item id#part id' ([[cle]] question = item id, partie = part id)."""
    return f'{item.id}#{part.id}' if part is not None and part.id else item.id


# --- Loading ------------------------------------------------------------------------------------------

@functools.lru_cache(maxsize=1)
def _keeping_loader() -> type:
    """A content loader that keeps the content of a module or project with a load error."""
    base = content._Loader              # noqa: SLF001 (same work package)

    class KeepingLoader(base):          # type: ignore[misc, valid-type]
        def module(self, folder: Path) -> tuple[Module, dict] | None:
            rel = f'modules/{folder.name}/module.toml'
            if not (folder / 'module.toml').is_file():
                raise ContentError('module.toml absent : chaque dossier de module contient sa fiche', rel)
            data, lines = content._read_toml(folder / 'module.toml', rel)
            soft: list[ContentError] = []
            module = content._module_fiche(data, folder.name,
                                           content._Ctx(rel, lines, f'module {folder.name}', 1, soft))
            for error in soft:
                self.record(error)
            if module is None:
                return None
            keys: dict = {}
            if module.statut in ('brouillon', 'redige'):
                module, keys = self.module_content(folder, module)
            return module, keys

        def project(self, path: Path, rel: str) -> Project | None:
            data, lines = content._read_toml(path, rel)
            soft: list[ContentError] = []
            project = content._project(data, path.stem, content._Ctx(rel, lines, f'projet {path.stem}', 1, soft))
            for error in soft:
                self.record(error)
            return project

    return KeepingLoader


def load_for_lint(root: Path | None = None) -> tuple[Curriculum, tuple[ContentError, ...]]:
    """Non-strict load that keeps what loaded in a faulty module or project (falls back to
    content.load_with_errors if the loader internals change)."""
    base = Path(root) if root is not None else Path(paths.CONTENT_DIR)
    try:
        loader = _keeping_loader()(base, False)
        curriculum = loader.run()
        return curriculum, tuple(loader.errors)
    except Exception:
        return content.load_with_errors(base)


# --- Running code (E040, E051, E052) ------------------------------------------------------------------

@dataclass(frozen=True)
class _LabOutcome:
    passed: int
    total: int
    failures: tuple[str, ...]
    timed_out: bool


_LAB_MARK = '__QA_LINT_LAB__ '

# Child program of the local lab runner (standard library only; run with python -X utf8 -c).
# It mirrors academy/lab/_child.py (§8) without catching the interpreter exit exception: sys.exit,
# exit and quit are replaced by a function that raises an ordinary exception.
_LAB_CHILD = r'''
import builtins, contextlib, inspect, io, json, runpy, sys, types

class _Arret(Exception):
    pass

def _input_interdit(*args, **kwargs):
    raise RuntimeError("input() est interdit dans un lab")

def _arret(*args, **kwargs):
    raise _Arret("le script appelle sys.exit()")

def _ligne(exc):
    lignes = str(exc).strip().splitlines()
    return type(exc).__name__ + (" : " + lignes[-1] if lignes else "")

eleve, fichier_tests = sys.argv[1], sys.argv[2]
with open(eleve, encoding="utf-8") as lecture:
    source = lecture.read()
builtins.input = _input_interdit
sys.exit = _arret
builtins.exit = _arret
builtins.quit = _arret
capture = io.StringIO()
erreur = None
espace = {}
try:
    with contextlib.redirect_stdout(capture):
        espace = runpy.run_path(eleve, run_name="__main__")
except Exception as exc:
    erreur = _ligne(exc)
module = types.SimpleNamespace(**{nom: valeur for nom, valeur in espace.items() if not nom.startswith("__")})
valeurs = {"m": module, "sortie": capture.getvalue(), "source": source}
resultat = {"passed": 0, "total": 0, "failures": []}
try:
    with contextlib.redirect_stdout(io.StringIO()):
        definitions = runpy.run_path(fichier_tests, run_name="tests_du_lab")
    fonctions = [(nom, f) for nom, f in definitions.items() if nom.startswith("test_") and callable(f)]
except Exception as exc:
    fonctions = []
    resultat["failures"].append("tests.py : " + _ligne(exc))
resultat["total"] = len(fonctions)
for nom, fonction in fonctions:
    if erreur is not None:
        resultat["failures"].append(nom + " : " + erreur)
        continue
    try:
        arguments = {p: valeurs.get(p) for p in inspect.signature(fonction).parameters}
        with contextlib.redirect_stdout(io.StringIO()):
            fonction(**arguments)
        resultat["passed"] += 1
    except AssertionError as exc:
        resultat["failures"].append(nom + " : " + (str(exc) or "échec"))
    except Exception as exc:
        resultat["failures"].append(nom + " : " + _ligne(exc))
print("__QA_LINT_LAB__ " + json.dumps(resultat, ensure_ascii=False))
'''


def _child_env() -> dict[str, str]:
    env = dict(os.environ)
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    env['PYTHONIOENCODING'] = 'utf-8'
    env['OPENBLAS_NUM_THREADS'] = '1'
    return env


def _lab_runner() -> Any:
    """academy.lab.runner (WP-F) when it exists, else None."""
    try:
        from academy.lab import runner
    except Exception:
        return None
    return runner


def _run_lab_locally(student: Path, tests: Path, *, cwd: Path, timeout_s: float) -> _LabOutcome:
    command = [sys.executable, '-X', 'utf8', '-c', _LAB_CHILD, str(student), str(tests)]
    try:
        done = subprocess.run(command, cwd=str(cwd), capture_output=True, text=True, encoding='utf-8',
                              errors='replace', timeout=timeout_s, stdin=subprocess.DEVNULL, env=_child_env())
    except subprocess.TimeoutExpired:
        return _LabOutcome(0, 0, (f'délai de {timeout_s:g} s dépassé',), True)
    except OSError as exc:
        return _LabOutcome(0, 0, (f'lancement impossible : {exc}',), False)
    for line in reversed(done.stdout.splitlines()):
        if line.startswith(_LAB_MARK):
            try:
                data = json.loads(line[len(_LAB_MARK):])
                return _LabOutcome(int(data['passed']), int(data['total']), tuple(map(str, data['failures'])), False)
            except Exception:
                break
    last = (done.stderr.strip().splitlines() or ['aucun message'])[-1]
    return _LabOutcome(0, 0, (f'le processus de test s\'est arrêté sans résultat ({last})',), False)


def run_lab_tests(student: Path, tests: Path, *, cwd: Path, lab_id: str = '',
                  timeout_s: float = rules.LAB_TIMEOUT_S) -> _LabOutcome:
    """Run tests.py against one student file: academy.lab.runner.run_tests when it exists (§8),
    otherwise a local child process `python -X utf8` with the same contract."""
    runner = _lab_runner()
    run_tests = getattr(runner, 'run_tests', None) if runner is not None else None
    if callable(run_tests):
        try:
            result = run_tests(student, tests, cwd=cwd, lab_id=lab_id, timeout_s=timeout_s)
            return _LabOutcome(int(result.passed), int(result.total), tuple(result.failures),
                               bool(getattr(result, 'timed_out', False)))
        except Exception:
            pass
    return _run_lab_locally(student, tests, cwd=cwd, timeout_s=timeout_s)


def run_python_block(code: str, *, cwd: Path, timeout_s: float = rules.SNIPPET_TIMEOUT_S) -> tuple[bool, str, str]:
    """Run a lesson python block: (succeeded, stdout, short error). Uses academy.lab.runner.run_snippet
    when the block runs in the real content/data folder, otherwise a local child process."""
    runner = _lab_runner()
    snippet = getattr(runner, 'run_snippet', None) if runner is not None else None
    if callable(snippet):
        try:
            if Path(cwd).resolve() == Path(paths.CONTENT_DATA_DIR).resolve():
                succeeded, stdout = snippet(code, timeout_s=timeout_s)
                return bool(succeeded), str(stdout), '' if succeeded else 'le code échoue'
        except Exception:
            pass
    command = [sys.executable, '-X', 'utf8', '-c', code]
    try:
        done = subprocess.run(command, cwd=str(cwd), capture_output=True, text=True, encoding='utf-8',
                              errors='replace', timeout=timeout_s, stdin=subprocess.DEVNULL, env=_child_env())
    except subprocess.TimeoutExpired:
        return False, '', f'le code dure plus de {timeout_s:g} s'
    except OSError as exc:
        return False, '', f'lancement impossible : {exc}'
    if done.returncode != 0:
        last = (done.stderr.strip().splitlines() or [f'code de sortie {done.returncode}'])[-1]
        return False, done.stdout, last
    return True, done.stdout, ''


def _same_output(stdout: str, expected: str) -> bool:
    def lines(text: str) -> list[str]:
        out = [line.rstrip() for line in text.replace('\r\n', '\n').split('\n')]
        while out and not out[-1]:
            out.pop()
        return out
    return lines(stdout) == lines(expected)


def _fact_recipes() -> Mapping[str, Callable[[Path], float]] | None:
    """RECIPES of academy/tools/facts.py (E052), or None when it cannot be imported (no pandas)."""
    try:
        from academy.tools import facts
    except Exception:
        return None
    recipes = getattr(facts, 'RECIPES', None)
    return recipes if isinstance(recipes, Mapping) else None


# --- Small helpers -----------------------------------------------------------------------------------

def _normalise_statement(text: str) -> str:
    return ' '.join(unicodedata.normalize('NFKC', text).casefold().split())


def _number(value: float) -> str:
    return f'{value:g}'.replace('.', ',')


def _shown_answer(answer: object) -> str:
    if isinstance(answer, tuple):
        return '[' + ', '.join(str(index) for index in answer) + ']'
    return f'« {answer} »'


def _walk_strings(value: object, key: str = '') -> Iterator[tuple[str, str]]:
    """(last table key, string) for every string of a parsed TOML document; the `elements` of an « ordre » of
    lines of code come under the key 'code', which is not a text."""
    if isinstance(value, str):
        yield key, value
    elif isinstance(value, dict):
        for sub_key, sub in value.items():
            of_code = sub_key == 'elements' and value.get('forme') == grading.CODE
            yield from _walk_strings(sub, grading.CODE if of_code else str(sub_key))
    elif isinstance(value, list):
        for sub in value:
            yield from _walk_strings(sub, key)


def _quiz_draws_feasible(items: Sequence[Item], *, draws: int = rules.QUIZ_DRAW_REPEATS,
                         size: int = rules.QUIZ_QUESTIONS, max_qcm: int = rules.QUIZ_MAX_QCM,
                         min_level2: int = rules.QUIZ_MIN_LEVEL2) -> bool:
    """C140: `draws` disjoint papers of `size` items, each with at most `max_qcm` QCM and at least
    `min_level2` items of level >= 2, can be drawn from the pool (dynamic programming on counts)."""
    capacity = [0, 0, 0, 0]       # non-QCM level>=2, non-QCM level 1, QCM level>=2, QCM level 1
    for item in items:
        qcm = item.type in grading.CHOICE_TYPES
        capacity[(2 if qcm else 0) + (0 if item.niveau >= 2 else 1)] += 1
    compositions = [(a, b, c, size - a - b - c)
                    for a in range(size + 1) for b in range(size + 1 - a) for c in range(size + 1 - a - b)
                    if c + (size - a - b - c) <= max_qcm and a + c >= min_level2]
    states = {(0, 0, 0, 0)}
    for _ in range(draws):
        reached: set[tuple[int, int, int, int]] = set()
        for state in states:
            for composition in compositions:
                total = tuple(x + y for x, y in zip(state, composition))
                if all(total[index] <= capacity[index] for index in range(4)):
                    reached.add(total)          # type: ignore[arg-type]
        states = reached
        if not states:
            return False
    return True


# --- The linter ------------------------------------------------------------------------------------------

class _Linter:
    def __init__(self, root: Path, module_id: str | None, execute: bool) -> None:
        self.root = root
        self.scope = module_id
        self.execute = execute
        self.issues: list[LintIssue] = []
        self._seen: set[tuple[str, str, int, str]] = set()
        self._texts: dict[str, str | None] = {}
        self._tomls: dict[str, dict | None] = {}
        self.failed: set[str] = set()
        self.curriculum: Curriculum
        self.skills: dict[str, Any] = {}
        self.chapters: dict[str, Chapter] = {}
        self.key_problems: Counter[str] = Counter()      # module id -> E037 issues (for C180)
        self.unpublished: dict[str, donnees.NonPubliee] = {}        # data/non_publiees.toml, by file name (W008)

    # -- recording --------------------------------------------------------------------------------

    def add(self, code: str, path: str, line: int, message: str) -> None:
        key = (code, path, int(line or 0), message)
        if key in self._seen:
            return
        self._seen.add(key)
        self.issues.append(LintIssue(code, severity_of(code), path, int(line or 0), message))

    def in_scope(self, rel: str) -> bool:
        if self.scope is None:
            return True
        return rel.startswith(self._scope_prefixes())

    @functools.cached_property
    def _scope_prefix_tuple(self) -> tuple[str, ...]:
        scope = self.scope or ''
        if is_id('initial_diagnostic', scope):
            return (f'diagnostics/{scope}.toml',)
        if is_id('project', scope):
            return (f'projets/{scope}.toml', f'projets/{scope}/')
        return (f'modules/{scope}/',)

    def _scope_prefixes(self) -> tuple[str, ...]:
        return self._scope_prefix_tuple

    def module_in_scope(self, module_id: str) -> bool:
        return self.scope is None or self.scope == module_id

    # -- data files (E012, E040, W008) ----------------------------------------------------------------

    def _data_missing(self, name: str) -> bool:
        return not (self.root / 'data' / name).is_file()

    def _not_provided(self, name: str) -> bool:
        """A missing file of data/non_publiees.toml: what needs it is skipped with a warning (W008), not an error."""
        return name in self.unpublished and self._data_missing(name)

    # -- raw files ----------------------------------------------------------------------------------

    def text(self, rel: str) -> str | None:
        if rel not in self._texts:
            path = self.root / rel
            try:
                self._texts[rel] = content.read_content_text(path, rel) if path.is_file() else None
            except ContentError:
                self._texts[rel] = None
        return self._texts[rel]

    def toml(self, rel: str) -> dict | None:
        if rel not in self._tomls:
            text = self.text(rel)
            try:
                self._tomls[rel] = content.parse_toml(text, rel) if text is not None else None
            except ContentError:
                self._tomls[rel] = None
        return self._tomls[rel]

    def find(self, rel: str, needle: str | re.Pattern[str], start: int = 1, stop: int = 0) -> int:
        """Line (1-based) of the first line at or after `start` holding `needle`; 0 if absent."""
        text = self.text(rel)
        if not text:
            return 0
        lines = text.split('\n')
        last = len(lines) if stop <= 0 else min(stop, len(lines))
        for number in range(max(start, 1), last + 1):
            line = lines[number - 1]
            if (needle.search(line) is not None) if isinstance(needle, re.Pattern) else (needle in line):
                return number
        return 0

    def id_line(self, rel: str, value: str, start: int = 1) -> int:
        found = self.find(rel, re.compile(r'\b(?:id|question)\s*=\s*' + re.escape(f"'{value}'")), start)
        return found or self.find(rel, f"'{value}'", start)

    def key_line(self, rel: str, key: str, start: int = 1) -> int:
        return self.find(rel, re.compile(r'^\s*' + re.escape(key) + r'\s*='), start)

    def offset_line(self, rel: str, value: str, offset: int) -> int:
        """Line of offset `offset` inside the string `value`, which occurs verbatim in the file."""
        text = self.text(rel) or ''
        base = text.find(value)
        if base < 0:
            probe = value.split('\n', 1)[0][:40]
            base = text.find(probe) if probe else -1
            if base < 0:
                return 0
            return text.count('\n', 0, base) + 1
        return text.count('\n', 0, base + max(offset, 0)) + 1

    def item_line(self, item: Item) -> int:
        rel = item.source_file
        if item.slot_id:
            slot = self.id_line(rel, item.slot_id)
            letter = item.question_id.rsplit('/', 1)[-1]
            line = self.find(rel, re.compile(r"^\s*v\s*=\s*'" + re.escape(letter) + "'"), slot) or slot
            end = self._next(rel, line, re.compile(r'^\s*(\[\[question\]\]|\[\[question\.variante\]\])'))
        else:
            line = self.id_line(rel, item.question_id)
            end = self._next(rel, line, re.compile(r'^\s*\[\[question\]\]'))
        if item.jeu:
            pattern = re.compile(r'^\s*\[\[question(?:\.variante)?\.jeu\]\]')
            cursor = line
            for _ in range(item.jeu):
                found = self.find(rel, pattern, cursor + 1, end)
                if not found:
                    return line
                cursor = found
            return cursor
        return line

    def part_line(self, item: Item, part: Part) -> int:
        line = self.item_line(item)
        if not part.id:
            return line
        rel = item.source_file
        start = self.id_line(rel, item.slot_id) if item.slot_id else self.id_line(rel, item.question_id)
        if item.slot_id:
            letter = item.question_id.rsplit('/', 1)[-1]
            start = self.find(rel, re.compile(r"^\s*v\s*=\s*'" + re.escape(letter) + "'"), start) or start
        found = self.find(rel, re.compile(r"^\s*id\s*=\s*'" + re.escape(part.id) + "'"), start + 1)
        return found or line

    def _next(self, rel: str, line: int, pattern: re.Pattern[str]) -> int:
        found = self.find(rel, pattern, line + 1) if line else 0
        return found - 1 if found else 0

    # -- entry point -------------------------------------------------------------------------------

    def run(self) -> list[LintIssue]:
        if not self.root.is_dir():
            self.add('E001', '', 0, f'dossier de contenu introuvable : {self.root}')
            return self.issues
        self.curriculum, errors = load_for_lint(self.root)
        for error in errors:
            path = (error.path or '').replace('\\', '/')
            self.failed.add(path)
            self.add(error.code, path, error.line, error.message)
        try:
            self.unpublished = donnees.non_publiees(self.root / 'data')
        except donnees.DonneesError as error:
            self.add('E003', f'data/{donnees.LISTE}', 1, error.message)
        for module in self.curriculum.modules.values():
            for skill in module.competences:
                self.skills.setdefault(skill.id, skill)
            for chapter in module.chapitres:
                self.chapters.setdefault(chapter.id, chapter)
        if self.scope is not None and not self._scope_exists():
            self.issues = [LintIssue('E012', 'erreur', self._scope_prefix_tuple[0], 0,
                                     f'« {self.scope} » : module, diagnostic initial ou projet inconnu')]
            return self.issues
        steps: list[tuple[str, Callable[[], None]]] = [
            ('E005', self.check_files),
            ('E011', self.check_registries),
            ('E013', self.check_catalogue),
            ('E014', self.check_prerequisite_graph),
            ('E014', self.check_parcours),
            ('E017', self.check_budget),
            ('E055', self.check_projects),
            ('E030', self.check_modules),
            ('E030', self.check_diagnostics),
            ('E037', self.check_blind_key_files),
            ('E011', self.check_item_ids),
            ('E021', self.check_maths),
            ('C190', self.check_flattery),
            ('E052', self.check_facts),
        ]
        for code, step in steps:
            try:
                step()
            except Exception as exc:
                self.add(code, '', 0, f'vérification interrompue par une erreur interne du linter '
                                      f'({type(exc).__name__} : {exc}) ; signale-la, le contenu n\'est pas en cause')
        issues = [issue for issue in self.issues if self.in_scope(issue.path)]
        return sorted(issues, key=lambda issue: (issue.path, issue.line, issue.code, issue.message))

    def _scope_exists(self) -> bool:
        scope = self.scope or ''
        if is_id('initial_diagnostic', scope):
            return (self.root / 'diagnostics' / f'{scope}.toml').is_file()
        if is_id('project', scope):
            return (self.root / 'projets' / f'{scope}.toml').is_file()
        return (self.root / 'modules' / scope).is_dir()

    # -- files and layout (E005, E010) ---------------------------------------------------------------

    def check_files(self) -> None:
        for path in sorted(self.root.rglob('*')):
            relative = path.relative_to(self.root)
            if any(part.startswith('.') or part == '__pycache__' for part in relative.parts):
                continue
            rel = relative.as_posix()
            if path.is_dir():
                self._check_directory(path, rel)
                continue
            if not self.in_scope(rel) or path.suffix not in _TEXT_SUFFIXES:
                continue
            if path.parent.name == sheets.FILES_DIR and rel.startswith('modules/'):
                continue                     # a file for a spreadsheet, BOM included: its own rules (E056)
            try:
                content.read_content_text(path, rel)
            except ContentError as error:
                self.add(error.code, rel, error.line, error.message)

    def _check_directory(self, path: Path, rel: str) -> None:
        parts = rel.split('/')
        names = sorted(child.name for child in path.iterdir() if not child.name.startswith('.')
                       and child.name != '__pycache__')
        if len(parts) == 2 and parts[0] == 'modules':
            module = self.curriculum.modules.get(parts[1])
            if module is not None and module.statut == 'fiche':
                for name in names:
                    if name != 'module.toml':
                        self.add('E010', f'{rel}/{name}', 0, 'le module est en statut fiche : ce fichier n\'est pas '
                                                             'chargé ; passe statut à \'brouillon\' dans module.toml')
                return
            chapter_numbers = {chapter.id.rsplit('.C', 1)[1] for chapter in module.chapitres} if module else set()
            for name in names:
                child = path / name
                if child.is_dir():
                    if name == 'X':
                        continue
                    if not _CHAPTER_DIR_RE.match(name):
                        self.add('E010', f'{rel}/{name}', 0, f'dossier inattendu « {name} » (attendu : C1, C2, … '
                                                             'ou X)')
                    elif module is not None and name[1:] not in chapter_numbers:
                        self.add('E010', f'{rel}/{name}', 0, f'dossier « {name} » sans chapitre {parts[1]}.{name} '
                                                             'dans module.toml')
                elif name not in _MODULE_FILES:
                    self.add('E010', f'{rel}/{name}', 0, f'fichier inattendu « {name} » (fichiers admis : '
                                                         f'{", ".join(sorted(_MODULE_FILES))})')
        elif len(parts) == 3 and parts[0] == 'modules' and (_CHAPTER_DIR_RE.match(parts[2]) or parts[2] == 'X'):
            for name in names:
                child = path / name
                if child.is_dir():
                    if name in (_FIGURES_DIR, sheets.FILES_DIR) and parts[2] != 'X':
                        continue
                    if not _LAB_DIR_RE.match(name):
                        self.add('E010', f'{rel}/{name}', 0, f'dossier inattendu « {name} » (un lab se nomme L01, '
                                                             'L02, …)')
                elif parts[2] == 'X' or name not in _CHAPTER_FILES:
                    allowed = 'aucun fichier, seulement des labs L01, L02…' if parts[2] == 'X' else \
                        ', '.join(sorted(_CHAPTER_FILES))
                    self.add('E010', f'{rel}/{name}', 0, f'fichier inattendu « {name} » ({allowed})')
        elif len(parts) == 4 and parts[0] == 'modules' and parts[3] == _FIGURES_DIR:
            for name in names:
                if (path / name).is_dir() or not re.fullmatch(r'[a-z0-9][a-z0-9_-]*\.svg', name):
                    self.add('E010', f'{rel}/{name}', 0, f'fichier inattendu « {name} » dans figures/ (des fichiers '
                                                         'nom.svg : minuscules, chiffres, - et _)')
        elif len(parts) == 4 and parts[0] == 'modules' and parts[3] == sheets.FILES_DIR:
            offered = (self.root / '/'.join(parts[:3]) / cards.CARDS_MD).is_file()
            for name in names:                       # with cartes.md, the cards check their files (tools/cards.py)
                if not offered:
                    self.add('E056', f'{rel}/{name}', 0, f'« {name} » : le chapitre n\'a pas de {cards.CARDS_MD}, aucune '
                                                         'carte ne propose ce fichier')
        elif len(parts) == 4 and parts[0] == 'modules' and _LAB_DIR_RE.match(parts[3]):
            for name in names:
                if (path / name).is_dir() or (name not in _LAB_FILES and name not in _LAB_OPTIONAL):
                    self.add('E010', f'{rel}/{name}', 0, f'fichier inattendu « {name} » dans un lab (fichiers admis : '
                                                         f'{", ".join(_LAB_FILES)}, donnees.txt)')
        elif rel == 'diagnostics':
            for name in names:
                stem = name[:-5] if name.endswith('.toml') else ''
                if name != 'cles_independantes.toml' and not is_id('initial_diagnostic', stem):
                    self.add('E010', f'{rel}/{name}', 0, f'fichier inattendu « {name} » (DIAG-….toml ou '
                                                         'cles_independantes.toml)')
        elif rel == 'projets':
            for name in names:
                stem = name[:-5] if name.endswith('.toml') else name
                if not is_id('project', stem) or ((path / name).is_dir() and not (path / f'{name}.toml').is_file()):
                    self.add('E010', f'{rel}/{name}', 0, f'« {name} » : un projet est un fichier <ID>.toml, ses '
                                                         'fichiers de départ dans un dossier <ID>/')

    # -- registries (E011, E012) ---------------------------------------------------------------------

    def check_registries(self) -> None:
        for rel, table, label in (('departements.toml', 'departement', 'département'),
                                  ('references.toml', 'reference', 'référence'),
                                  ('erreurs.toml', 'famille', 'famille d\'erreurs'),
                                  ('data/faits.toml', 'fait', 'fait')):
            data = self.toml(rel)
            if not data:
                continue
            self._duplicates(rel, [entry.get('id') for entry in data.get(table, []) if isinstance(entry, dict)],
                             label)
        data = self.toml('departements.toml') or {}
        matieres = [matiere.get('id') for department in data.get('departement', []) if isinstance(department, dict)
                    for matiere in department.get('matiere', []) if isinstance(matiere, dict)]
        self._duplicates('departements.toml', matieres, 'matière')
        for found in salles.problemes(self.curriculum, (self.toml(salles.SALLES_FILE) or {}).get('salle', [])):
            self.add('E012', salles.SALLES_FILE, 1, found)
        calendar = self.toml('calendrier.toml') or {}
        ids = [entry.get('id') for kind in ('cumulatif', 'examen_special', 'jalon')
               for entry in calendar.get(kind, []) if isinstance(entry, dict)]
        self._duplicates('calendrier.toml', ids, 'entrée de calendrier')
        for entry in self.curriculum.calendar:
            for project_id in entry.projets:
                if project_id not in self.curriculum.projects:
                    self.add('E012', 'calendrier.toml', self.id_line('calendrier.toml', entry.id),
                             f'{entry.id} : projet inconnu « {project_id} » (aucun fichier projets/{project_id}.toml)')
        unchecked: Counter[str] = Counter()
        for fact in self.curriculum.facts.values():
            for name in fact.fichiers:
                if self._data_missing(name) and name not in self.unpublished:
                    self.add('E012', 'data/faits.toml', self.id_line('data/faits.toml', fact.id),
                             f'fait {fact.id} : fichier « {name} » absent de data/')
            unchecked.update(name for name in fact.fichiers if self._not_provided(name))
        for name in self.unpublished:                # one line by file, whatever the number of facts
            if self._not_provided(name):
                rel = f'data/{donnees.LISTE}'
                self.add('W008', rel, self.find(rel, f"nom = '{name}'"),
                         f'« {name} » n\'est pas publié avec le dépôt : {unchecked[name]} fait(s) non recalculé(s) ; '
                         'python -m academy.tools.donnees le télécharge')
        for department in self.curriculum.departments.values():
            if department.piste != rules.DEPARTMENT_TRACKS.get(department.id, department.piste):
                self.add('E003', 'departements.toml', self.id_line('departements.toml', department.id),
                         f'département {department.id} : piste « {department.piste} », attendu '
                         f'« {rules.DEPARTMENT_TRACKS[department.id]} » (§2.2)')

    def _duplicates(self, rel: str, values: Sequence[object], label: str) -> None:
        counts: Counter[str] = Counter()
        for value in values:
            if not isinstance(value, str):
                continue
            counts[value] += 1
            if counts[value] == 2:
                first = self.id_line(rel, value)
                second = self.id_line(rel, value, first + 1) if first else 0
                self.add('E011', rel, second or first, f'{label} « {value} » déclaré(e) deux fois (première '
                                                       f'occurrence ligne {first})')

    # -- catalogue: fiches (E003, E010-E013, E015, E016, E018, E054, W001, W003) ---------------------------

    def check_catalogue(self) -> None:
        curriculum = self.curriculum
        for module in curriculum.modules.values():
            if not self.module_in_scope(module.id):
                continue
            rel = f'modules/{module.id}/module.toml'
            self._fiche_counts(module, rel)
            self._fiche_consistency(module, rel)
            self._fiche_references(module, rel)
            unverified = [ref_id for ref_id in self._module_citations(module)
                          if ref_id in self.curriculum.references and not self.curriculum.references[ref_id].verifie_le]
            if unverified:
                self.add('W001', rel, self.key_line(rel, 'references'),
                         f'{len(unverified)} référence(s) non vérifiée(s) citée(s) par {module.id} : '
                         f'{", ".join(unverified)}')
            if module.statut == 'brouillon':
                self.add('W003', rel, self.key_line(rel, 'statut'), f'module {module.id} en brouillon : il reste '
                                                                    'invisible pour l\'étudiant (sauf sa fiche)')

    def _fiche_counts(self, module: Module, rel: str) -> None:
        minima = (('objectifs', len(module.objectifs), rules.MODULE_MIN_OBJECTIVES),
                  ('theorie', len(module.theorie), rules.MODULE_MIN_THEORY),
                  ('references', len(module.references), rules.MODULE_MIN_REFERENCES))
        for key, count, minimum in minima:
            if count < minimum:
                self.add('E003', rel, self.key_line(rel, key), f'« {key} » : {count} entrée(s), au moins {minimum}')
        if module.departement in ('MATH', 'PROB') and len(module.demonstrations) < rules.MODULE_MIN_DEMONSTRATIONS:
            self.add('E003', rel, self.key_line(rel, 'demonstrations'),
                     f'« demonstrations » : au moins {rules.MODULE_MIN_DEMONSTRATIONS} dans un module '
                     f'{module.departement}')
        if len(module.competences) < rules.MODULE_MIN_SKILLS:
            self.add('E003', rel, self.find(rel, '[[competence]]') or 1,
                     f'{len(module.competences)} compétence(s) [[competence]], au moins {rules.MODULE_MIN_SKILLS}')
        if not module.chapitres:
            self.add('E003', rel, 1, 'aucun chapitre [[chapitre]] : au moins un')
        for index, chapter in enumerate(module.chapitres, 1):
            expected = f'{module.id}.C{index}'
            if chapter.id != expected:
                self.add('E010', rel, self.id_line(rel, chapter.id),
                         f'chapitre « {chapter.id} » : attendu « {expected} » (C1, C2, … dans l\'ordre, sans trou)')
            if chapter.sans_propriete and module.departement in ('MATH', 'PROB'):
                self.add('E003', rel, self.key_line(rel, 'sans_propriete', self.id_line(rel, chapter.id)),
                         f'{chapter.id} : « sans_propriete » est refusé dans un module {module.departement} '
                         '(chaque chapitre y garde une propriété démontrée)')
        for label, values in (('compétence', [skill.id for skill in module.competences]),
                              ('chapitre', [chapter.id for chapter in module.chapitres])):
            self._duplicates(rel, values, label)

    def _fiche_consistency(self, module: Module, rel: str) -> None:
        prefix, number = module.id.split('-')
        if module.departement != prefix:
            self.add('E013', rel, self.key_line(rel, 'departement'),
                     f'département « {module.departement} » : il est égal au préfixe de l\'identifiant ({prefix})')
        if module.semestre != int(number[0]):
            self.add('E013', rel, self.key_line(rel, 'semestre'),
                     f'semestre {module.semestre} : c\'est la phase, égale au chiffre des centaines de '
                     f'l\'identifiant ({number[0]})')
        if module.mois_fin < module.mois_debut:
            self.add('E013', rel, self.key_line(rel, 'mois_fin'),
                     f'mois_fin = {module.mois_fin} avant mois_debut = {module.mois_debut}')
        department = self.curriculum.departments.get(module.departement)
        if department is None:
            self.add('E012', rel, self.key_line(rel, 'departement'),
                     f'département « {module.departement} » absent de departements.toml')
        elif module.matiere and module.matiere not in department.matieres:
            self.add('E012', rel, self.key_line(rel, 'matiere'),
                     f'matière « {module.matiere} » non déclarée dans departements.toml (département '
                     f'{module.departement})')
        prerequisites_line = self.key_line(rel, 'prerequis')
        for prerequisite in module.prerequis:
            if prerequisite not in self.curriculum.modules:
                self.add('E012', rel, prerequisites_line, f'prérequis « {prerequisite} » : module inconnu')
            elif prerequisite == module.id:
                self.add('E014', rel, prerequisites_line, f'le module {module.id} est son propre prérequis')
        closure = self.curriculum.prerequisite_closure(module.id)
        critical_line = self.key_line(rel, 'prerequis_critiques')
        for skill_id in module.prerequis_critiques:
            skill = self.skills.get(skill_id)
            if skill is None:
                self.add('E012', rel, critical_line, f'prérequis critique « {skill_id} » : compétence inconnue')
            elif skill.module_id not in closure:
                self.add('E015', rel, critical_line,
                         f'prérequis critique « {skill_id} » : le module {skill.module_id} n\'est pas un prérequis '
                         f'(direct ou transitif) de {module.id}')
        if module.evaluation == 'examen' and module.prerequis and not module.prerequis_critiques:
            self.add('E018', rel, critical_line, f'module à examen avec des prérequis ({", ".join(module.prerequis)}) '
                                                 'mais « prerequis_critiques » vide : liste les compétences des '
                                                 'prérequis réinterrogées à l\'examen')
        guarded = ORDERING_GUARDS.get(module.id, ())
        if module.id.startswith(('QUANT-4', 'QUANT-6')):
            guarded = tuple(dict.fromkeys(guarded + QUANT_ADVANCED_GUARD))
        missing = [required for required in guarded if required not in closure]
        if missing:
            self.add('E016', rel, prerequisites_line,
                     f'règle d\'ordre du §2.2 : les prérequis (transitifs) de {module.id} doivent contenir '
                     f'{", ".join(missing)}')
        own = {skill.id for skill in module.competences}
        for chapter in module.chapitres:
            for skill_id in chapter.competences:
                if skill_id not in self.skills:
                    self.add('E012', rel, self.id_line(rel, chapter.id),
                             f'{chapter.id} : compétence inconnue « {skill_id} »')
                elif skill_id not in own:
                    self.add('E012', rel, self.id_line(rel, chapter.id),
                             f'{chapter.id} : « {skill_id} » n\'est pas une compétence du module {module.id}')
        project_id = module.projet_id
        if project_id and project_id not in self.curriculum.projects:
            self.add('E012', rel, self.find(rel, f"'{project_id}'"),
                     f'[projet] id = « {project_id} » : aucun fichier projets/{project_id}.toml')

    def _fiche_references(self, module: Module, rel: str) -> None:
        line = self.key_line(rel, 'references')
        for ref_id in module.references:
            reference = self.curriculum.references.get(ref_id)
            if reference is None:
                self.add('E012', rel, line, f'référence inconnue « {ref_id} » (absente de references.toml)')
            elif module.matiere == LEGAL_MATIERE and not (reference.url and reference.verifie_le):
                self.add('E054', rel, line, f'référence « {ref_id} » sans url ni date de vérification, dans un '
                                            'module juridique : chaque source citée y est vérifiée')

    def _module_citations(self, module: Module) -> list[str]:
        cited = list(module.references)
        for chapter in module.chapitres:
            lesson = chapter.lesson
            if lesson is None:
                continue
            cited += [citation.ref_id for citation in lesson.citations if citation.ref_id]
            cited += [block.attrs['admis'] for section in lesson.sections for block in section.blocks
                      if block.type == 'propriete' and block.attrs.get('admis')]
        return list(dict.fromkeys(cited))

    # -- prerequisite graph and budget (E014, E017) --------------------------------------------------------

    def check_prerequisite_graph(self) -> None:
        modules = self.curriculum.modules
        state: dict[str, int] = {}
        stack: list[str] = []
        reported: set[frozenset[str]] = set()

        def visit(module_id: str) -> None:
            state[module_id] = 1
            stack.append(module_id)
            for prerequisite in modules[module_id].prerequis:
                if prerequisite not in modules or prerequisite == module_id:
                    continue
                if state.get(prerequisite) == 1:
                    cycle = stack[stack.index(prerequisite):] + [prerequisite]
                    key = frozenset(cycle)
                    if key not in reported:
                        reported.add(key)
                        rel = f'modules/{module_id}/module.toml'
                        self.add('E014', rel, self.key_line(rel, 'prerequis'),
                                 'cycle de prérequis : ' + ' -> '.join(reversed(cycle)))
                elif prerequisite not in state:
                    visit(prerequisite)
            stack.pop()
            state[module_id] = 2

        limit = sys.getrecursionlimit()
        sys.setrecursionlimit(max(limit, 10 * len(modules) + 100))
        try:
            for module_id in modules:
                if module_id not in state:
                    visit(module_id)
        finally:
            sys.setrecursionlimit(limit)
        for module in modules.values():
            rel = f'modules/{module.id}/module.toml'
            for prerequisite_id in module.prerequis:
                prerequisite = modules.get(prerequisite_id)
                if prerequisite is None or prerequisite_id == module.id:
                    continue
                if prerequisite.mois_debut > module.mois_debut or prerequisite.mois_fin > module.mois_fin:
                    self.add('E014', rel, self.key_line(rel, 'prerequis'),
                             f'ordre des mois : le prérequis {prerequisite_id} (mois {prerequisite.mois_debut} à '
                             f'{prerequisite.mois_fin}) doit commencer et finir au plus tard avec {module.id} '
                             f'(mois {module.mois_debut} à {module.mois_fin})')

    def check_parcours(self) -> None:
        """parcours.toml (V2.md §3.4): known modules (E012), each one once (E011), and every prerequisite of a
        module in the path, before it (E014). A path with `publie = false` has the same checks. The paths of a
        group follow each other in the file (E014): the app lists them in its order. At least one is published."""
        rel = content.PARCOURS_FILE
        data = self.toml(rel) or {}
        self._duplicates(rel, [entry.get('id') for entry in data.get('parcours', []) if isinstance(entry, dict)],
                         'parcours')
        modules = self.curriculum.modules
        paths = self.curriculum.parcours
        if paths and not any(path.publie for path in paths):
            self.add('E003', rel, 0, 'aucun parcours publié (publie = false partout) : l\'app n\'aurait rien à proposer')
        groups: list[str] = []
        for path in paths:
            if path.groupe and path.groupe in groups and groups[-1] != path.groupe:
                self.add('E014', rel, self.id_line(rel, path.id),
                         f'parcours « {path.id} » : le groupe « {path.groupe} » est coupé en deux ; les parcours d\'un '
                         'même groupe se suivent dans le fichier')
            groups.append(path.groupe)
        for path in paths:
            start = self.id_line(rel, path.id)

            def line(module_id: str, start: int = start) -> int:
                return self.find(rel, f"'{module_id}'", start) or start

            place: dict[str, int] = {}
            for rank, module_id in enumerate(path.modules, 1):
                if module_id in place:
                    first = line(module_id)
                    again = self.find(rel, f"'{module_id}'", first + 1) if first else 0
                    self.add('E011', rel, again or first, f'parcours « {path.id} » : le module {module_id} y est deux '
                                                          f'fois (places {place[module_id]} et {rank})')
                    continue
                place[module_id] = rank
                if module_id not in modules:
                    self.add('E012', rel, line(module_id), f'parcours « {path.id} » : module inconnu « {module_id} »')
            for module_id, rank in place.items():
                for prerequisite in modules[module_id].prerequis if module_id in modules else ():
                    if prerequisite not in modules:
                        continue                          # already reported on the module itself (E012)
                    if prerequisite not in place:
                        self.add('E014', rel, line(module_id), f'parcours « {path.id} » : {prerequisite}, prérequis de '
                                                               f'{module_id}, n\'est pas dans le parcours')
                    elif place[prerequisite] > rank:
                        self.add('E014', rel, line(module_id), f'parcours « {path.id} » : {module_id} (place {rank}) '
                                                               f'vient avant son prérequis {prerequisite} (place '
                                                               f'{place[prerequisite]})')

    def check_budget(self) -> None:
        load: dict[int, float] = {}
        contributors: dict[int, list[tuple[float, str]]] = {}

        def spread(label: str, first: int, last: int, hours: float) -> None:
            if last < first or hours <= 0:
                return
            share = hours / (last - first + 1)
            for month in range(first, last + 1):
                load[month] = load.get(month, 0.0) + share
                contributors.setdefault(month, []).append((share, label))

        for module in self.curriculum.modules.values():
            if not module.optionnel:
                spread(module.id, module.mois_debut, module.mois_fin, module.heures)
        for project in self.curriculum.projects.values():
            spread(project.id, project.mois_debut, project.mois_fin, project.heures)
        load[1] = load.get(1, 0.0) + rules.INITIAL_DIAGNOSTICS_HOURS
        contributors.setdefault(1, []).append((rules.INITIAL_DIAGNOSTICS_HOURS, 'diagnostics initiaux'))
        for month in sorted(load):
            if load[month] > rules.MONTHLY_HOURS_BUDGET + 1e-9:
                biggest = sorted(contributors[month], reverse=True)[:4]
                detail = ', '.join(f'{label} {_number(round(share, 1))} h' for share, label in biggest)
                self.add('E017', 'modules', 0, f'mois {month} : {_number(round(load[month], 1))} h planifiées, au '
                                               f'plus {_number(round(rules.MONTHLY_HOURS_BUDGET, 1))} h '
                                               f'(principaux : {detail})')

    # -- projects (E003, E012, E013, E030-E034, E055, C160) -----------------------------------------------

    def check_projects(self) -> None:
        for project in self.curriculum.projects.values():
            rel = f'projets/{project.id}.toml'
            if not self.in_scope(rel):
                continue
            expected = ('mini_projet' if project.id.startswith('PRJ-M') else
                        'examen_pratique' if project.id.startswith('EXA-') else 'projet')
            if project.type != expected:
                self.add('E003', rel, self.key_line(rel, 'type'),
                         f'type « {project.type} » : un projet {project.id} est de type « {expected} »')
            if project.mois_fin < project.mois_debut:
                self.add('E013', rel, self.key_line(rel, 'mois_fin'),
                         f'mois_fin = {project.mois_fin} avant mois_debut = {project.mois_debut}')
            for module_id in project.modules:
                module = self.curriculum.modules.get(module_id)
                if module is None:
                    self.add('E012', rel, self.key_line(rel, 'modules'), f'module inconnu « {module_id} »')
                elif project.mois_fin < module.mois_debut:
                    self.add('E013', rel, self.key_line(rel, 'mois_fin'),
                             f'mois_fin = {project.mois_fin} précède le début du module {module_id} '
                             f'(mois {module.mois_debut})')
            for name in project.donnees:
                if self._not_provided(name):
                    self.add('W008', rel, self.key_line(rel, 'donnees'), f'donnée « {name} » non publiée et absente')
                elif self._data_missing(name):
                    self.add('E012', rel, self.key_line(rel, 'donnees'), f'donnée « {name} » absente de data/')
            for name in project.depart:
                if not (self.root / 'projets' / project.id / name).is_file():
                    self.add('E012', rel, self.key_line(rel, 'depart'),
                             f'fichier de départ « {name} » absent de projets/{project.id}/')
            for part in project.controles:
                line = self.find(rel, re.compile(r"^\s*id\s*=\s*'" + re.escape(part.id) + "'")) or 1
                label = f'contrôle {project.id}/{part.id}'
                self._check_error_tags(part, rel, line, label)
                self._check_choices(part, rel, line, label, exam=False)
                self._check_part_keys(part, rel, line, label, seed=grading.part_seed(project.id, part.id))
            if project.statut == 'redige':
                self._check_rubric(rel, project.criteres, project.questions_orales, dossier=False,
                                   label=f'projet {project.id}')
                if not any(part.verif is not None for part in project.controles):
                    self.add('C160', rel, self.find(rel, '[[controle]]') or 1,
                             f'projet {project.id} rédigé sans contrôle [[controle]] vérifié par verif')

    def _check_rubric(self, rel: str, criteres: Sequence[Any], orals: Sequence[str], *, dossier: bool,
                      label: str) -> None:
        line = self.find(rel, '[[critere]]') or 1
        minimum_criteria = rules.DOSSIER_MIN_CRITERIA if dossier else rules.PROJECT_MIN_CRITERIA
        minimum_orals = rules.DOSSIER_MIN_ORAL_QUESTIONS if dossier else rules.PROJECT_MIN_ORAL_QUESTIONS
        if len(criteres) < minimum_criteria:
            self.add('E055', rel, line, f'{label} : {len(criteres)} critère(s), au moins {minimum_criteria}')
        keys = Counter(critere.cle for critere in criteres if critere.cle)
        required = ('documentation',) if dossier else ('documentation', 'reproductible')
        for key in required:
            if keys[key] != 1:
                self.add('E055', rel, self.find(rel, f"'{key}'") or line,
                         f'{label} : {keys[key]} critère(s) avec cle = \'{key}\', exactement un attendu')
        if len(orals) < minimum_orals:
            self.add('E055', rel, self.find(rel, '[[oral]]') or line,
                     f'{label} : {len(orals)} question(s) orale(s) [[oral]], au moins {minimum_orals}')

    # -- modules: lessons, question files, exams, labs, dossiers --------------------------------------------

    def check_modules(self) -> None:
        for module in self.curriculum.modules.values():
            if module.statut == 'fiche' or not self.module_in_scope(module.id):
                continue
            rel = f'modules/{module.id}/module.toml'
            facts_needed = []
            for chapter in module.chapitres:
                self._check_lesson(module, chapter)
                self._check_cards(module, chapter)
                self._check_programs(self._chapter_items(chapter))
                for lab in chapter.labs:
                    self._check_lab(lab)
                facts_needed.append(chapter.id)
            items = self._module_items(module)
            for item in items:
                self._check_item(item, module=module)
            if module.examen is not None:
                for lab in module.examen.labs:
                    self._check_lab(lab)
                self._check_programs([item for slot in module.examen.slots for item in slot.items])
            self._check_question_files(module)
            self._check_blind_keys(items, strict=module.statut == 'redige', owner=module.id)
            manual = sum(1 for item in items for part in item.parts if part.verif and part.verif.kind == 'manuel')
            if manual:
                self.add('W002', rel, 1, f'{manual} clé(s) vérifiée(s) seulement à la main (verif = {{ manuel = … }}) '
                                         f'dans {module.id}')
            if module.evaluation == 'dossier' and module.dossier is not None and module.statut == 'redige':
                drel = f'modules/{module.id}/dossier.toml'
                self._check_rubric(drel, module.dossier.criteres, module.dossier.questions_orales, dossier=True,
                                   label=f'dossier {module.id}')
            if module.statut == 'redige':
                self._check_complete(module, items)

    def _chapter_items(self, chapter: Chapter) -> list[Item]:
        """Every question of a chapter that has its own file, the cards included."""
        deck = self.curriculum.card_decks.get(chapter.id)
        return [*(deck.items if deck is not None else ()), *chapter.diagnostic, *chapter.exercices,
                *(chapter.quiz.pool if chapter.quiz is not None else ())]

    def _check_programs(self, items: Sequence[Item]) -> None:
        """E057, E058, W009: the programs of a chapter are run, and what they give is compared with what is written
        next to them. The same remark about several value sets of a question is made once."""
        seen: set[tuple[str, str, str]] = set()
        for found in programmes.check(items, execute=self.execute):
            key = (found.item.question_id, found.code, found.message)
            if key in seen:
                continue
            seen.add(key)
            where = f', partie {found.part.id}' if found.part.id else ''
            self.add(found.code, found.item.source_file, self.part_line(found.item, found.part),
                     f'item {found.item.id}{where} : {found.message}')

    def _module_items(self, module: Module) -> list[Item]:
        items: list[Item] = []
        for chapter in module.chapitres:
            items += list(chapter.diagnostic) + list(chapter.exercices)
            if chapter.quiz is not None:
                items += list(chapter.quiz.pool)
        if module.examen is not None:
            for slot in module.examen.slots:
                items += list(slot.items)
        return items

    def _check_question_files(self, module: Module) -> None:
        """E010 and E011 (question numbering, duplicates) from the raw question files of a module."""
        folder = f'modules/{module.id}'
        for chapter in module.chapitres:
            number = chapter.id.rsplit('.C', 1)[1]
            for name in ('diagnostic.toml', 'exercices.toml', 'quiz.toml'):
                self._check_numbering(f'{folder}/C{number}/{name}')

    def _check_numbering(self, rel: str) -> None:
        data = self.toml(rel)
        if not data:
            return
        ids = [record.get('id') for record in data.get('question', []) if isinstance(record, dict)]
        self._duplicates(rel, ids, 'question')
        numbers = []
        for value in ids:
            found = _QUESTION_NUMBER_RE.search(value) if isinstance(value, str) else None
            if found:
                numbers.append(int(found.group(1)))
        expected = set(range(1, len(numbers) + 1))
        missing = sorted(expected - set(numbers))
        if missing and numbers:
            self.add('E010', rel, 1, f'numérotation des questions : {len(numbers)} question(s) mais le numéro '
                                     f'{missing[0]:02d} manque (numéros attendus 01 à {len(numbers):02d}, sans trou)')

    # -- lessons (E012, E020, E030, E031, E050, E051, E054, W004) -------------------------------------------

    def _check_lesson(self, module: Module, chapter: Chapter) -> None:
        lesson = chapter.lesson
        if lesson is None:
            return
        number = chapter.id.rsplit('.C', 1)[1]
        rel = f'modules/{module.id}/C{number}/lecon.md'
        references = self.curriculum.references
        legal = module.matiere == LEGAL_MATIERE
        point_lines: dict[str, int] = {}
        for section in lesson.sections:
            for block in section.blocks:
                if block.type == 'propriete' and block.attrs.get('admis'):
                    ref_id = block.attrs['admis']
                    if ref_id not in references:
                        self.add('E020', rel, block.line, f'propriete admis="{ref_id}" : référence inconnue (absente '
                                                          'de references.toml)')
                    elif legal and not (references[ref_id].url and references[ref_id].verifie_le):
                        self.add('E054', rel, block.line, f'admis="{ref_id}" : référence non vérifiée dans un module '
                                                          'juridique')
                elif block.type == 'finance':
                    self._check_finance_block(rel, block)
                elif block.type == 'python' and self.execute:
                    self._check_python_block(rel, block)
                elif block.type == 'point':
                    point_lines[f'{chapter.id}.{block.attrs.get("id", "")}'] = block.line
                elif block.type == 'references':
                    for citation in lesson.citations:
                        if citation.ref_id is None:
                            continue
                        line = self.find(rel, f'[{citation.ref_id}]', block.line) or block.line
                        if citation.ref_id not in references:
                            self.add('E012', rel, line, f'références : « {citation.ref_id} » absente de references.toml')
                        elif legal and not (references[citation.ref_id].url and references[citation.ref_id].verifie_le):
                            self.add('E054', rel, line, f'références : « {citation.ref_id} » non vérifiée dans un '
                                                        'module juridique (url et verifie_le requis)')
        for checkpoint in lesson.checkpoints:
            line = point_lines.get(checkpoint.id, 0)
            for problem in grading.check_key(checkpoint.part, seed=checkpoint.id):
                code = 'E030' if problem.startswith('clé illisible') else 'E031'
                self.add(code, rel, line, f'point {checkpoint.id} : {problem}')
            found = code_like_answers(checkpoint.part)
            if found:
                self.add('W005', rel, line, _code_like_message(f'point {checkpoint.id}', found))
            if _plain_probability(checkpoint.part):
                self.add('W007', rel, line, _probability_message(f'point {checkpoint.id}'))
        if not any(citation.ref_id and citation.ref_id in references and references[citation.ref_id].verifie_le
                   for citation in lesson.citations):
            line = next((block.line for section in lesson.sections for block in section.blocks
                         if block.type == 'references'), 0)
            self.add('W004', rel, line, f'{chapter.id} : aucune source vérifiée ; la leçon affichera « Aucune source '
                                        'vérifiée pour ce chapitre. »')

    # -- v2 cards: cartes.toml and cartes.md (V2.md §3; E010-E012, E020, E030-E036, C190) --------------------

    def _check_cards(self, module: Module, chapter: Chapter) -> None:
        number = chapter.id.rsplit('.C', 1)[1]
        folder = f'modules/{module.id}/C{number}'
        deck = self.curriculum.card_decks.get(chapter.id)
        if deck is not None:
            rel = deck.source_file or f'{folder}/cartes.toml'
            self._check_numbering(rel)
            self._duplicates(rel, [notion.id for notion in deck.notions], 'notion')
            for notion in deck.notions:
                line = self.id_line(rel, notion.id)
                skill = self.skills.get(notion.competence)
                if skill is None:
                    self.add('E012', rel, line, f'notion {notion.id} : compétence inconnue « {notion.competence} »')
                elif skill.module_id != module.id:
                    self.add('E012', rel, line, f'notion {notion.id} : la compétence « {notion.competence} » '
                                                f'n\'appartient pas au module {module.id}')
            for item in deck.items:
                self._check_item(item, module=module)
            checkpoints = {found.id: found for found in chapter.lesson.checkpoints} if chapter.lesson else {}
            for point in deck.points:
                if point.id not in checkpoints:
                    self.add('E012', rel, self.id_line(rel, point.id), f'[[point]] {point.id} : ce point de contrôle '
                                                                       'n\'existe pas dans lecon.md')
                    continue
                # The key itself is checked with the lesson (E030/E031); [[point]] adds traps only.
                part = replace(checkpoints[point.id].part, pieges=point.pieges)
                line, label = self.id_line(rel, point.id), f'[[point]] {point.id}'
                self._check_error_tags(part, rel, line, label)
                for problem in grading.check_traps(part, seed=grading.part_seed(point.id, part.id)):
                    self.add('E032', rel, line, f'{label} : {problem}')
        if not (self.root / folder / cards.CARDS_MD).is_file():
            return
        if chapter.lesson is None:
            self.add('E010', f'{folder}/{cards.CARDS_MD}', 0, f'{cards.CARDS_MD} sans lecon.md : les cartes reprennent '
                                                             'les sections de la leçon')
            return
        built, problems = cards.compile_chapter(self.curriculum, chapter)
        for problem in problems:
            self.add(problem.code, problem.path, problem.line, problem.message)
        if built is not None and not problems and deck is not None and deck.notions:
            self._check_notion_coverage(chapter, built, deck, deck.source_file or f'{folder}/cartes.toml')
        rel = f'{folder}/{cards.CARDS_MD}'
        text = self.text(rel) if self.execute else None
        try:
            sections = cards.parse_cartes(text) if text is not None else []
        except ContentError:
            sections = []          # already reported (E020)
        for section in sections:
            for block in section.blocks:
                if block.type == 'python':
                    self._check_python_block(rel, block)

    def _check_notion_coverage(self, chapter: Chapter, built: cards.ChapterCards, deck: Any, rel: str) -> None:
        """W006 (V2.md §3.3): in a chapter whose notions are declared in cartes.toml, every exercise,
        checkpoint and quiz question belongs to a notion (`questions = [...]`, or a card that asks it), and
        every notion has at least NOTION_POOL_MIN review questions (value sets counted)."""
        from academy.tools import export_web
        declared = {notion.id for notion in deck.notions}
        orphans: list[str] = []
        items = [*chapter.exercices, *(chapter.quiz.pool if chapter.quiz is not None else ())]
        lesson_points = [checkpoint.id for checkpoint in chapter.lesson.checkpoints] if chapter.lesson else []
        for question_id in [*lesson_points, *(item.question_id for item in items)]:
            if built.kp_by_question.get(question_id) not in declared and question_id not in orphans:
                orphans.append(question_id)
        if orphans:
            short = ', '.join(question_id.rsplit('.', 1)[1] for question_id in orphans)
            self.add('W006', rel, 1, f'{chapter.id} : question(s) sans notion ({short}) : les déclarer dans '
                                     '« questions = [...] » d\'une [[notion]]')
        pools = export_web.notion_pools(self.curriculum, chapter, built)
        for notion_id in sorted(declared):
            count = len(pools.get(notion_id, ()))
            if count < export_web.NOTION_POOL_MIN:
                self.add('W006', rel, self.id_line(rel, notion_id),
                         f'notion {notion_id} : {count} question(s) de révision (au moins '
                         f'{export_web.NOTION_POOL_MIN} pour qu\'elle puisse devenir acquise)')

    def _check_finance_block(self, rel: str, block: Any) -> None:
        raw = block.attrs.get('faits', '')
        for fact_id in (name.strip() for name in raw.split(',') if name.strip()):
            fact = self.curriculum.facts.get(fact_id)
            if fact is None:
                self.add('E050', rel, block.line, f'bloc finance : fait inconnu « {fact_id} » (absent de '
                                                  'data/faits.toml)')
            elif not any(shown in block.body for shown in fact.affichage):
                shown = ', '.join(f'« {value} »' for value in fact.affichage)
                self.add('E050', rel, block.line, f'bloc finance : le fait {fact_id} n\'apparaît pas dans le texte sous '
                                                  f'une de ses formes ({shown})')

    def _check_python_block(self, rel: str, block: Any) -> None:
        try:
            code, sortie = content.split_python_block(block.body)
        except ContentError:
            return
        data_dir = self.root / 'data'
        for name in self.unpublished:
            if name in code and self._not_provided(name):
                self.add('W008', rel, block.line, f'bloc python non exécuté : « {name} » non publié et absent')
                return
        succeeded, stdout, error = run_python_block(code, cwd=data_dir if data_dir.is_dir() else self.root)
        if not succeeded:
            self.add('E051', rel, block.line, f'bloc python : le code échoue ou dépasse '
                                              f'{_number(rules.SNIPPET_TIMEOUT_S)} s ({error})')
        elif sortie is not None and not _same_output(stdout, sortie):
            self.add('E051', rel, block.line, f'bloc python : la sortie diffère du bloc ```sortie (attendu '
                                              f'« {_excerpt(sortie, 60)} », obtenu « {_excerpt(stdout, 60)} »)')

    # -- labs (E040) --------------------------------------------------------------------------------------

    def _check_lab(self, lab: Lab) -> None:
        directory = Path(lab.directory)
        rel = directory.relative_to(self.root).as_posix() + '/'
        missing = [name for name in _LAB_FILES if not (directory / name).is_file()]
        for name in missing:
            self.add('E040', rel + name, 0, f'lab {lab.id} : fichier {name} absent')
        for name in ('depart.py', 'tests.py', 'corrige.py'):
            text = self.text(rel + name)
            if text is None:
                continue
            for number, line in enumerate(text.split('\n'), 1):
                if _INPUT_RE.search(line) and not line.lstrip().startswith('#'):
                    self.add('E040', rel + name, number, f'lab {lab.id} : « input( » interdit dans un fichier de lab '
                                                         '(le runner le refuse)')
        tests_text = self.text(rel + 'tests.py')
        if tests_text is not None:
            try:
                tree = ast.parse(tests_text)
            except SyntaxError as exc:
                self.add('E040', rel + 'tests.py', exc.lineno or 0, f'lab {lab.id} : tests.py ne se lit pas '
                                                                     f'({exc.msg})')
            else:
                count = sum(1 for node in tree.body if isinstance(node, ast.FunctionDef)
                            and node.name.startswith('test_'))
                if count < rules.LAB_MIN_TESTS:
                    self.add('E040', rel + 'tests.py', 1, f'lab {lab.id} : {count} fonction(s) test_…, au moins '
                                                          f'{rules.LAB_MIN_TESTS}')
        not_provided = [name for name in lab.donnees if self._not_provided(name)]
        for name in lab.donnees:
            line = self.find(rel + 'donnees.txt', name)
            if name in not_provided:
                self.add('W008', rel + 'donnees.txt', line,
                         f'lab {lab.id} non exécuté : « {name} » non publié et absent')
            elif self._data_missing(name):
                self.add('E040', rel + 'donnees.txt', line, f'lab {lab.id} : « {name} » absent de data/')
        if self.execute and not missing and not not_provided:
            self._run_lab(lab, rel)

    def _run_lab(self, lab: Lab, rel: str) -> None:
        directory = Path(lab.directory)
        data_dir = self.root / 'data'
        with tempfile.TemporaryDirectory(prefix='qa-lint-') as work:
            work_dir = Path(work)
            (work_dir / 'donnees').mkdir()
            for name in lab.donnees:
                source = data_dir / name
                if source.is_file():
                    shutil.copyfile(source, work_dir / 'donnees' / name)
            results = {}
            for name in ('corrige.py', 'depart.py'):
                student = work_dir / f'{lab.id}.py'
                shutil.copyfile(directory / name, student)
                results[name] = run_lab_tests(student, directory / 'tests.py', cwd=work_dir, lab_id=lab.id)
        corrige, depart = results['corrige.py'], results['depart.py']
        if corrige.timed_out or corrige.total == 0 or corrige.passed != corrige.total:
            detail = '; '.join(corrige.failures[:2]) or 'aucun test exécuté'
            self.add('E040', rel + 'corrige.py', 0, f'lab {lab.id} : corrige.py ne passe pas tests.py '
                                                    f'({corrige.passed}/{corrige.total} ; {_excerpt(detail, 160)})')
        if not depart.timed_out and depart.total > 0 and depart.passed == depart.total:
            self.add('E040', rel + 'depart.py', 0, f'lab {lab.id} : depart.py passe déjà tous les tests ; il doit les '
                                                   'faire échouer')

    # -- items (E003, E012, E030-E036) ------------------------------------------------------------------

    def _check_item(self, item: Item, *, module: Module | None, allowed_modules: Sequence[str] | None = None) -> None:
        rel = item.source_file
        line = self.item_line(item)
        label = f'item {item.id}'
        usage = item.usage
        skill_ids = list(dict.fromkeys(list(item.competences) + [skill for part in item.parts
                                                                    for skill in part.competences]))
        for skill_id in skill_ids:
            skill = self.skills.get(skill_id)
            if skill is None:
                self.add('E012', rel, line, f'{label} : compétence inconnue « {skill_id} »')
            elif allowed_modules is not None and skill.module_id not in allowed_modules:
                self.add('E012', rel, line, f'{label} : la compétence « {skill_id} » n\'appartient pas aux modules du '
                                            f'diagnostic ({", ".join(allowed_modules)})')
        if item.renvoi and is_id('chapter', item.renvoi) and item.renvoi not in self.chapters:
            self.add('E012', rel, line, f'{label} : renvoi vers le chapitre inconnu « {item.renvoi} »')
        if usage == 'exercice':
            if not any(hint.strip() for hint in item.indices):
                self.add('E036', rel, line, f'{label} : un exercice a au moins un indice (« indices »)')
        elif item.indices and usage != CARD_USAGE:             # K questions of cartes.toml may have hints
            self.add('E036', rel, self.key_line(rel, 'indices', line) or line,
                     f'{label} : « indices » interdit hors des exercices (quiz, examen, diagnostic)')
        if not item.solution.strip():
            self.add('E036', rel, line, f'{label} : « solution » manquante ou vide')
        if item.type == 'probleme':
            self._check_problem(item, rel, line, label)
        for part in item.parts:
            part_line = self.part_line(item, part)
            part_label = label + (f', partie {part.id}' if part.id else '')
            if part.lab and usage in ('quiz', 'diagnostic', 'diagnostic_initial'):      # a program: content.py (E057)
                self.add('E003', rel, part_line, f'{part_label} : un lab (type code avec « lab ») est interdit dans un '
                                                 'quiz ou un diagnostic')
            if part.type == 'ouverte' and usage in ('quiz', 'diagnostic', 'diagnostic_initial'):
                self.add('E035', rel, part_line, f'{part_label} : partie ouverte interdite dans un quiz ou un '
                                                 'diagnostic')
            if part.type == 'code' and part.lab:
                try:
                    lab = self.curriculum.lab(part.lab)
                except KeyError:
                    self.add('E012', rel, part_line, f'{part_label} : lab inconnu « {part.lab} »')
                else:
                    if usage == 'examen' and '.X.' not in lab.id:
                        self.add('E012', rel, part_line, f'{part_label} : une partie code d\'examen pointe vers un lab '
                                                         f'd\'examen (<module>.X.Lnn), pas « {lab.id} »')
            self._check_error_tags(part, rel, part_line, part_label)
            self._check_choices(part, rel, part_line, part_label, exam=usage == 'examen')
            if item.type == 'probleme' and not part.solution.strip() and part.type != 'code':
                self.add('E036', rel, part_line, f'{part_label} : « solution » de la partie manquante')
            self._check_part_keys(part, rel, part_line, part_label, seed=grading.part_seed(item.id, part.id))

    def _check_problem(self, item: Item, rel: str, line: int, label: str) -> None:
        count = len(item.parts)
        if not rules.PROBLEM_PARTS_MIN <= count <= rules.PROBLEM_PARTS_MAX:
            self.add('E035', rel, line, f'{label} : {count} partie(s), un problème en a de '
                                        f'{rules.PROBLEM_PARTS_MIN} à {rules.PROBLEM_PARTS_MAX}')
        if item.usage == 'examen':
            total = sum(part.points for part in item.parts)
            if not math.isclose(total, item.points):
                self.add('E035', rel, line, f'{label} : les points des parties font {_number(total)}, la question en '
                                            f'vaut {_number(item.points)}')
        if not any(part.type != 'ouverte' for part in item.parts):
            self.add('E035', rel, line, f'{label} : aucune partie corrigée automatiquement')
        for part in item.parts:
            if part.type == 'ouverte' and len(part.criteres) < rules.OPEN_PART_MIN_CRITERIA:
                self.add('E035', rel, self.part_line(item, part),
                         f'{label}, partie {part.id} : {len(part.criteres)} critère(s), au moins '
                         f'{rules.OPEN_PART_MIN_CRITERIA} pour une partie ouverte')

    def _check_error_tags(self, part: Part, rel: str, line: int, label: str) -> None:
        programme = part.programme
        tags = [choice.erreur for choice in part.choix if choice.erreur] + [trap.erreur for trap in part.pieges]
        tags += [trap.erreur for trap in programme.pieges] if programme is not None else []
        for tag in tags:
            family = tag.split(':', 1)[0]
            if family not in self.curriculum.error_families:
                self.add('E012', rel, line, f'{label} : famille d\'erreurs « {family} » (étiquette « {tag} ») absente '
                                            'de erreurs.toml')

    def _check_elements(self, part: Part, rel: str, line: int, label: str) -> None:
        """E034 for the elements to put in order: how many, how long, all different."""
        count = len(part.choix)
        if not rules.ORDER_MIN_ELEMENTS <= count <= rules.ORDER_MAX_ELEMENTS:
            self.add('E034', rel, line, f'{label} : {count} élément(s) à ranger, il en faut de '
                                        f'{rules.ORDER_MIN_ELEMENTS} à {rules.ORDER_MAX_ELEMENTS}')
        seen: set[str] = set()
        code = part.forme == grading.CODE                   # a line of code keeps its indentation and its capitals
        for choice in part.choix:
            text = choice.texte.rstrip() if code else ' '.join(choice.texte.split())
            if not text:
                self.add('E034', rel, line, f'{label} : un élément est vide')
            elif (text if code else text.casefold()) in seen:
                self.add('E034', rel, line, f'{label} : élément « {_excerpt(text, 40)} » en double (deux éléments '
                                            'identiques n\'ont pas d\'ordre)')
            elif len(text) > rules.ORDER_ELEMENT_MAX_CHARS:
                self.add('E034', rel, line, f'{label} : élément « {_excerpt(text, 40)} » trop long ({len(text)} '
                                            f'caractères, au plus {rules.ORDER_ELEMENT_MAX_CHARS})')
            seen.add(text if code else text.casefold())

    def _check_choices(self, part: Part, rel: str, line: int, label: str, *, exam: bool) -> None:
        if part.type == grading.ORDER_TYPE:
            self._check_elements(part, rel, line, label)
        if part.type not in grading.CHOICE_TYPES:
            return
        correct = sum(1 for choice in part.choix if choice.correct)
        if part.type == 'qcm' and correct != 1:
            self.add('E034', rel, line, f'{label} : {correct} option(s) correcte(s), un QCM en a exactement une')
        if part.type == 'qcm_multi' and correct < 1:
            self.add('E034', rel, line, f'{label} : aucune option correcte')
        minimum = rules.EXAM_QCM_MIN_CHOICES if exam else rules.QCM_MIN_CHOICES
        if len(part.choix) < minimum:
            self.add('E034', rel, line, f'{label} : {len(part.choix)} option(s), au moins {minimum}'
                                        + (' à l\'examen' if exam else ''))
        texts = Counter(' '.join(choice.texte.split()).casefold() for choice in part.choix)
        for text, count in texts.items():
            if count > 1:
                self.add('E034', rel, line, f'{label} : option « {_excerpt(text, 40)} » en double')

    def _check_part_keys(self, part: Part, rel: str, line: int, label: str, *, seed: str) -> None:
        if part.type in ('ouverte', 'code'):
            return
        found = code_like_answers(part)
        if found:
            self.add('W005', rel, line, _code_like_message(label, found))
        if rel.startswith('modules/') and _plain_probability(part):
            self.add('W007', rel, line, _probability_message(label))
        key_ok = True
        for problem in grading.check_key(part, seed=seed):
            if problem.startswith('un QCM a exactement'):
                continue                                    # E034
            if problem.startswith('clé illisible'):
                key_ok = False
                self.add('E030', rel, line, f'{label} : {problem}')
            else:
                self.add('E031', rel, line, f'{label} : {problem}')
        if not key_ok:
            return
        if part.pieges:
            for problem in grading.check_traps(part, seed=seed):
                self.add('E032', rel, line, f'{label} : {problem}')
        outcome = grading.check_verif(part, facts=self.curriculum.facts, seed=seed)
        if not outcome.ok:
            code = 'E012' if 'fait inconnu' in outcome.message else 'E033'
            self.add(code, rel, line, f'{label} : {outcome.message}')

    # -- exams (C150 slot structure) -------------------------------------------------------------------------

    def _check_exam_structure(self, module: Module, rel: str) -> None:
        exam = module.examen
        assert exam is not None
        for slot in exam.slots:
            line = self.id_line(rel, slot.id)
            kind = slot.id.rsplit('.', 1)[1]
            expected = rules.EXAM_QUESTION_POINTS if kind.startswith('Q') else rules.EXAM_PROBLEM_POINTS
            if not math.isclose(slot.points, expected):
                self.add('C150', rel, self.key_line(rel, 'points', line) or line,
                         f'emplacement {slot.id} : points = {_number(slot.points)}, attendu {expected}')
            reference: tuple | None = None
            for item in slot.items:
                shape = tuple((part.id, part.type, part.points, tuple(sorted(part.competences))) for part in item.parts)
                if reference is None:
                    reference = shape
                elif shape != reference:
                    self.add('C150', rel, self.item_line(item),
                             f'item {item.id} : les variantes d\'un emplacement ont la même structure de parties '
                             '(identifiants, types, points, compétences) que la première')
                    break

    # -- blind keys (E037, E010-E012 on key files) ---------------------------------------------------------

    def _check_blind_keys(self, items: Sequence[Item], *, strict: bool, owner: str) -> None:
        keys = self.curriculum.blind_keys
        keyed_questions = {key.question_id for key in keys.values()}
        with_sets = {item.question_id for item in items if item.jeu}
        for question_id in with_sets:
            if question_id in keyed_questions:
                where = self._key_file_for(question_id)
                self.add('E037', where, self.id_line(where, question_id),
                         f'clé « {question_id} » : la question a des jeux de valeurs, une clé [[cle]] par item '
                         f'({question_id}/1, …)' if '/' not in question_id else
                         f'clé « {question_id} » : la variante a des jeux de valeurs, une clé par item '
                         f'({question_id}1, …)')
        for item in items:
            if item.type == 'probleme' and blind_key_id(item) in keys:
                where = self._key_file_for(item.id)
                self.add('E037', where, self._key_entry_line(where, item.id),
                         f'clé « {item.id} » sans « partie » : un problème a une clé [[cle]] par partie à saisir '
                         f'(question = \'{item.id}\', partie = \'a\', …)')
            for part in blind_key_parts(item):
                label = f'item {item.id}' + (f', partie {part.id}' if part.id else '')
                key = keys.get(blind_key_id(item, part))
                line = self.part_line(item, part)
                if key is None:
                    if strict:
                        self.add('E037', item.source_file, line,
                                 f'{label} : seconde clé aveugle absente de {self._key_file_label(item)} '
                                 '(saisie par un second correcteur à partir de tools/blind_key.py)')
                        self.key_problems[owner] += 1
                    continue
                if part.type in (*grading.CHOICE_TYPES, grading.ORDER_TYPE):
                    answer: object = tuple(key.choix) if key.choix else None
                    expected_field = 'choix'
                    if part.type == grading.ORDER_TYPE and answer is not None:
                        # The numbers of the second key are those printed by blind_key.py, whose order is shuffled.
                        shown = grading.display_order(part, grading.part_seed(item.id, part.id))
                        answer = tuple(shown[number] if number < len(shown) else number for number in key.choix)
                else:
                    answer = key.texte
                    expected_field = 'texte'
                if answer is None:
                    self.add('E037', item.source_file, line,
                             f'{label} : la seconde clé doit renseigner « {expected_field} »')
                    self.key_problems[owner] += 1
                    continue
                result = grading.grade_part(part, answer,                       # type: ignore[arg-type]
                                            seed=grading.part_seed(item.id, part.id))
                if result.status != 'correct':
                    self.add('E037', item.source_file, line,
                             f'{label} : la seconde clé {_shown_answer(answer)} n\'obtient pas tous les points '
                             f'({result.status}) : corrige l\'item ambigu, ne recopie jamais la première clé')
                    self.key_problems[owner] += 1

    def _key_file_label(self, item: Item) -> str:
        if item.usage == 'diagnostic_initial':
            return 'diagnostics/cles_independantes.toml'
        return f'modules/{item.module_id}/cles_independantes.toml'

    def _key_file_for(self, question_id: str) -> str:
        module_id = module_of_id(question_id)
        return (f'modules/{module_id}/cles_independantes.toml' if module_id
                else 'diagnostics/cles_independantes.toml')

    def check_blind_key_files(self) -> None:
        files = sorted(self.root.glob('modules/*/cles_independantes.toml'))
        files += [self.root / 'diagnostics' / 'cles_independantes.toml']
        index = self._item_index()
        questions = {item.question_id for item in index.values()}
        for path in files:
            rel = path.relative_to(self.root).as_posix()
            if not path.is_file() or not self.in_scope(rel) or self._fiche_file(rel):
                continue
            folder = rel.rsplit('/', 1)[0] + '/'
            partial = any(failed.startswith(folder) for failed in self.failed)
            data = self.toml(rel)
            if not data:
                continue
            entries = [entry for entry in data.get('cle', []) if isinstance(entry, dict)]
            values = [entry.get('question') for entry in entries]
            self._duplicates(rel, [value for value, entry in zip(values, entries) if 'partie' not in entry], 'clé')
            owner = rel.split('/')[1] if rel.startswith('modules/') else None
            seen_parts: dict[tuple[str, str], int] = {}
            for value, entry, header in zip(values, entries, self._cle_headers(rel, len(entries))):
                if not isinstance(value, str):
                    continue
                partie = entry.get('partie')
                line = self.id_line(rel, value, header if isinstance(partie, str) else 1)
                if value not in index and value not in questions:
                    if partial:
                        continue                # a question file of this folder did not load (reported)
                    self.add('E012', rel, line, f'clé pour « {value} » : aucun item ni question de ce nom')
                elif owner is not None and module_of_id(value) != owner:
                    self.add('E010', rel, line, f'clé pour « {value} » : ce fichier ne contient que les clés du module '
                                                f'{owner}')
                elif owner is None and module_of_id(value) is not None:
                    self.add('E010', rel, line, f'clé pour « {value} » : les clés d\'un module vont dans '
                                                'modules/<ID>/cles_independantes.toml')
                elif isinstance(partie, str):
                    self._check_key_part(rel, line, value, partie, index, seen_parts)

    def _check_key_part(self, rel: str, line: int, value: str, partie: str, index: Mapping[str, Item],
                        seen: dict[tuple[str, str], int]) -> None:
        """A [[cle]] with partie = '…': the item (or every item of the question) is a probleme with that part,
        and the pair (question, partie) is keyed once (E011, E012)."""
        if (value, partie) in seen:
            self.add('E011', rel, line, f'clé « {value} », partie « {partie} » déclarée deux fois (première '
                                        f'occurrence ligne {seen[value, partie]})')
            return
        seen[value, partie] = line
        targets = ([index[value]] if value in index
                   else [item for item in index.values() if item.question_id == value])
        if not targets:
            return
        if all(item.type != 'probleme' for item in targets):
            self.add('E012', rel, line, f'clé pour « {value} », partie « {partie} » : cet item n\'est pas un '
                                        'problème, sa clé n\'a pas de champ « partie »')
            return
        names = sorted({part.id for item in targets for part in item.parts})
        if partie not in names:
            self.add('E012', rel, line, f'clé pour « {value} », partie « {partie} » : aucune partie de ce nom '
                                        f'(parties : {", ".join(names)})')

    def _cle_headers(self, rel: str, count: int) -> list[int]:
        """Line of each [[cle]] header of a key file, padded with 1 up to `count` entries."""
        headers = [number for number, text in enumerate((self.text(rel) or '').split('\n'), 1)
                   if _CLE_HEADER_RE.match(text)]
        return headers + [1] * (count - len(headers))

    def _key_entry_line(self, rel: str, question: str, partie: str = '') -> int:
        """Line of question = '…' in the [[cle]] entry for (question, partie) of a key file."""
        entries = [entry for entry in (self.toml(rel) or {}).get('cle', []) if isinstance(entry, dict)]
        for entry, header in zip(entries, self._cle_headers(rel, len(entries))):
            if entry.get('question') == question and (entry.get('partie') or '') == partie:
                return self.id_line(rel, question, header)
        return self.id_line(rel, question)

    # -- initial diagnostics -------------------------------------------------------------------------------

    def check_diagnostics(self) -> None:
        for diagnostic in self.curriculum.diagnostics.values():
            rel = f'diagnostics/{diagnostic.id}.toml'
            if not self.in_scope(rel):
                continue
            count = len(diagnostic.items)
            low, high = rules.INITIAL_DIAGNOSTIC_MIN_ITEMS, rules.INITIAL_DIAGNOSTIC_MAX_ITEMS
            if not low <= count <= high:
                self.add('E003', rel, self.find(rel, '[diagnostic]') or 1,
                         f'diagnostic {diagnostic.id} : {count} item(s), attendu de {low} à {high}')
            for module_id in diagnostic.modules:
                if module_id not in self.curriculum.modules:
                    self.add('E012', rel, self.key_line(rel, 'modules'), f'module inconnu « {module_id} »')
            for item in diagnostic.items:
                self._check_item(item, module=None, allowed_modules=diagnostic.modules)
            self._check_programs(diagnostic.items)
            self._check_numbering(rel)
            self._check_blind_keys(diagnostic.items, strict=True, owner=diagnostic.id)
            manual = sum(1 for item in diagnostic.items for part in item.parts
                         if part.verif and part.verif.kind == 'manuel')
            if manual:
                self.add('W002', rel, 1, f'{manual} clé(s) vérifiée(s) seulement à la main dans {diagnostic.id}')

    # -- global ids (E011) --------------------------------------------------------------------------------

    def check_item_ids(self) -> None:
        counts: Counter[str] = Counter()
        for item in self._all_items():
            counts[item.id] += 1
            if counts[item.id] == 2:
                self.add('E011', item.source_file, self.item_line(item),
                         f'identifiant d\'item « {item.id} » employé deux fois dans le contenu')
        for module in self.curriculum.modules.values():
            if module.examen is None:
                continue
            rel = f'modules/{module.id}/examen.toml'
            self._duplicates(rel, [slot.id for slot in module.examen.slots], 'emplacement d\'examen')

    def _item_index(self) -> Mapping[str, Item]:
        index: dict[str, Item] = {}
        for item in self._all_items():
            index.setdefault(item.id, item)
        return index

    def _all_items(self) -> Iterator[Item]:
        for module in self.curriculum.modules.values():
            yield from self._module_items(module)
        for diagnostic in self.curriculum.diagnostics.values():
            yield from diagnostic.items

    # -- maths hygiene (E021) ------------------------------------------------------------------------------

    def check_maths(self) -> None:
        for path in sorted(self.root.rglob('*')):
            relative = path.relative_to(self.root)
            if any(part.startswith('.') or part == '__pycache__' for part in relative.parts) or not path.is_file():
                continue
            rel = relative.as_posix()
            if not self.in_scope(rel) or self._fiche_file(rel):
                continue
            if path.suffix == '.md':
                text = self.text(rel)
                if text is None:
                    continue
                scanned = _lesson_scan_text(text) if path.name in ('lecon.md', cards.CARDS_MD) else text
                for offset, message in maths_problems(scanned):
                    self.add('E021', rel, text.count('\n', 0, offset) + 1, message)
            elif path.suffix == '.toml' and path.name != 'cles_independantes.toml':
                data = self.toml(rel)
                if data is None:
                    continue
                for key, value in _walk_strings(data):
                    if key not in DISPLAY_KEYS or not value:
                        continue
                    for offset, message in maths_problems(_neutralise_placeholders(value)):
                        self.add('E021', rel, self.offset_line(rel, value, offset), message)

    def _fiche_file(self, rel: str) -> bool:
        """A content file of a fiche module other than module.toml (not loaded, reported by E010)."""
        parts = rel.split('/')
        if len(parts) < 3 or parts[0] != 'modules' or parts[-1] == 'module.toml':
            return False
        module = self.curriculum.modules.get(parts[1])
        return module is not None and module.statut == 'fiche'

    # -- no flattery (C190) --------------------------------------------------------------------------------

    def check_flattery(self) -> None:
        words = ', '.join(FLATTERY_WORDS)
        for path in sorted(self.root.rglob('*.toml')):
            rel = path.relative_to(self.root).as_posix()
            if not self.in_scope(rel) or self._fiche_file(rel):
                continue
            data = self.toml(rel)
            if data is None:
                continue
            for key, value in _walk_strings(data):
                if key not in FEEDBACK_KEYS:
                    continue
                for offset, word in flattery_hits(_neutralise_placeholders(value)):
                    self.add('C190', rel, self.offset_line(rel, value, offset),
                             f'« {word} » dans un retour : un retour énonce des faits, sans éloge ({words} sont '
                             'refusés)')
        for path in sorted(self.root.glob('modules/*/**/tests.py')):
            rel = path.relative_to(self.root).as_posix()
            if not self.in_scope(rel) or self._fiche_file(rel):
                continue
            text = self.text(rel)
            if text is None:
                continue
            try:
                tree = ast.parse(text)
            except SyntaxError:
                continue
            for node in ast.walk(tree):
                if isinstance(node, ast.Assert) and node.msg is not None:
                    for constant in ast.walk(node.msg):
                        if isinstance(constant, ast.Constant) and isinstance(constant.value, str):
                            for _offset, word in flattery_hits(constant.value):
                                self.add('C190', rel, node.lineno, f'« {word} » dans un message d\'assertion : un '
                                                                   'message dit ce qui ne va pas, sans éloge')
        texts = Path(paths.ACADEMY_DIR) / 'ui' / 'texts.py'
        if self.scope is None and self.root.resolve() == Path(paths.CONTENT_DIR).resolve() and texts.is_file():
            try:
                tree = ast.parse(texts.read_text(encoding='utf-8'))
            except (OSError, SyntaxError, ValueError):
                return
            for node in ast.walk(tree):
                if isinstance(node, ast.Constant) and isinstance(node.value, str):
                    for _offset, word in flattery_hits(node.value):
                        self.add('C190', '../ui/texts.py', getattr(node, 'lineno', 0),
                                 f'« {word} » dans un texte de l\'interface : pas d\'éloge (§11.4)')

    # -- facts (E052) -------------------------------------------------------------------------------------

    def check_facts(self) -> None:
        rel = 'data/faits.toml'
        if not self.in_scope(rel) or not self.curriculum.facts:
            return
        recipes = _fact_recipes()
        if recipes is None:
            return
        for fact in self.curriculum.facts.values():
            line = self.id_line(rel, fact.id)
            recipe = recipes.get(fact.id)
            if recipe is None:
                self.add('E052', rel, line, f'fait {fact.id} sans recette RECIPES[\'{fact.id}\'] dans '
                                            'academy/tools/facts.py')
                continue
            if not self.execute or not all((self.root / 'data' / name).is_file() for name in fact.fichiers):
                continue                                    # missing files: E012 or W008 above
            try:
                value = float(recipe(self.root / 'data'))
            except Exception as exc:
                self.add('E052', rel, line, f'fait {fact.id} : la recette échoue ({type(exc).__name__} : {exc})')
                continue
            if not math.isfinite(value) or abs(value - fact.valeur) > fact.tolerance + 1e-12:
                self.add('E052', rel, line, f'fait {fact.id} : la recette donne {value:.6g}, valeur = '
                                            f'{fact.valeur:g} (tolérance {fact.tolerance:g})')

    # -- module complete (C101-C180, statut = 'redige') ---------------------------------------------------

    def _check_complete(self, module: Module, items: Sequence[Item]) -> None:
        rel = f'modules/{module.id}/module.toml'
        folder = f'modules/{module.id}'
        self._c101(module, rel)
        for chapter in module.chapitres:
            number = chapter.id.rsplit('.C', 1)[1]
            self._c110(module, chapter, f'{folder}/C{number}/lecon.md')
            self._c120(chapter, f'{folder}/C{number}/diagnostic.toml')
            self._c140(chapter, f'{folder}/C{number}/quiz.toml')
        self._c130(module, rel)
        if module.evaluation == 'examen':
            self._c150(module, f'{folder}/examen.toml')
        else:
            self._c155(module, f'{folder}/dossier.toml')
        self._c160(module, rel)
        if module.departement == 'INFO':
            self._c170(module, rel)
        if self.key_problems.get(module.id):
            self.add('C180', rel, 1, f'{self.key_problems[module.id]} item(s) ou partie(s) de problème sans seconde '
                                     'clé aveugle concordante (E037) : un module rédigé a toutes ses secondes clés')
        self._skeleton_markers(module)

    def _c101(self, module: Module, rel: str) -> None:
        own = {skill.id for skill in module.competences}
        covered: set[str] = set()
        for chapter in module.chapitres:
            line = self.id_line(rel, chapter.id)
            if chapter.duree_min <= 0:
                self.add('C101', rel, line, f'{chapter.id} : « duree_min » manquant (minutes prévues)')
            if len(chapter.objectifs) < rules.CHAPTER_MIN_OBJECTIVES:
                self.add('C101', rel, line, f'{chapter.id} : {len(chapter.objectifs)} objectif(s), au moins '
                                            f'{rules.CHAPTER_MIN_OBJECTIVES}')
            mine = [skill for skill in chapter.competences if skill in own]
            if not mine:
                self.add('C101', rel, line, f'{chapter.id} : aucune compétence du module dans « competences »')
            covered.update(mine)
        for skill in module.competences:
            if skill.id not in covered:
                self.add('C101', rel, self.id_line(rel, skill.id),
                         f'compétence {skill.id} rattachée à aucun chapitre')
        if module.evaluation == 'examen':
            critical = sum(1 for skill in module.competences if skill.critique)
            if not rules.CRITICAL_SKILLS_MIN <= critical <= rules.CRITICAL_SKILLS_MAX:
                self.add('C101', rel, self.find(rel, '[[competence]]') or 1,
                         f'{critical} compétence(s) critique(s), un module à examen en a de '
                         f'{rules.CRITICAL_SKILLS_MIN} à {rules.CRITICAL_SKILLS_MAX}')

    def _c110(self, module: Module, chapter: Chapter, rel: str) -> None:
        if rel in self.failed:
            return
        lesson = chapter.lesson
        if lesson is None:
            self.add('C110', rel, 0, f'{chapter.id} : leçon lecon.md absente')
            return
        blocks = [(section_index, block) for section_index, section in enumerate(lesson.sections)
                  for block in section.blocks]
        count = Counter(block.type for _, block in blocks)

        def need(condition: bool, message: str) -> None:
            if not condition:
                self.add('C110', rel, 0, f'{chapter.id} : {message}')

        need(len(lesson.sections) >= rules.LESSON_MIN_SECTIONS,
             f'{len(lesson.sections)} section(s), au moins {rules.LESSON_MIN_SECTIONS}')
        for block_type in ('presentation', 'objectifs'):
            need(sum(1 for index, block in blocks if block.type == block_type and index == 0) == 1,
                 f'exactement un bloc :::{block_type} dans la section S1')
        need(count['definition'] >= rules.LESSON_MIN_DEFINITIONS, 'au moins un bloc :::definition')
        need(count['exemple'] >= rules.LESSON_MIN_EXAMPLES, f'{count["exemple"]} bloc(s) :::exemple, au moins '
                                                            f'{rules.LESSON_MIN_EXAMPLES}')
        need(count['finance'] >= rules.LESSON_MIN_FINANCE, 'au moins un bloc :::finance')
        if not chapter.sans_python:
            need(count['python'] >= rules.LESSON_MIN_PYTHON, 'au moins un bloc :::python (ou sans_python sur le '
                                                             'chapitre)')
        need(count['point'] >= rules.LESSON_MIN_CHECKPOINTS, f'{count["point"]} point(s) de contrôle :::point, au '
                                                             f'moins {rules.LESSON_MIN_CHECKPOINTS}')
        need(count['references'] == 1, 'exactement un bloc :::references')
        demonstrated = {block.attrs.get('de') for _, block in blocks if block.type == 'demonstration'}
        properties = [block for _, block in blocks if block.type == 'propriete']
        if not chapter.sans_propriete:
            need(len(properties) >= rules.LESSON_MIN_PROPERTIES, 'au moins un bloc :::propriete (ou sans_propriete '
                                                                 'sur le chapitre)')
        for block in properties:
            if block.attrs.get('id') not in demonstrated and not block.attrs.get('admis'):
                self.add('C110', rel, block.line, f'propriete {block.attrs.get("id")} sans :::demonstration '
                                                  'de=… ni admis="ref"')
        if module.departement in ('MATH', 'PROB'):
            need(any(block.attrs.get('id') in demonstrated for block in properties),
                 f'un chapitre {module.departement} garde au moins une propriété démontrée')

    def _c120(self, chapter: Chapter, rel: str) -> None:
        if rel in self.failed:
            return
        questions = {item.question_id for item in chapter.diagnostic if item.renvoi}
        if len(questions) < rules.CHAPTER_DIAGNOSTIC_MIN_QUESTIONS:
            self.add('C120', rel, 0, f'{chapter.id} : {len(questions)} question(s) de diagnostic avec renvoi, au '
                                     f'moins {rules.CHAPTER_DIAGNOSTIC_MIN_QUESTIONS}')

    def _c130(self, module: Module, rel: str) -> None:
        folder = f'modules/{module.id}'
        if any(path.startswith(folder + '/') and path.endswith('exercices.toml') for path in self.failed):
            return
        levels: dict[str, int] = {}
        questions_by_skill: dict[str, set[str]] = {}
        items_by_skill: Counter[str] = Counter()
        for chapter in module.chapitres:
            number = chapter.id.rsplit('.C', 1)[1]
            erel = f'{folder}/C{number}/exercices.toml'
            chapter_levels: dict[str, int] = {}
            order: list[int] = []
            for item in chapter.exercices:
                if item.question_id not in chapter_levels:
                    chapter_levels[item.question_id] = item.niveau
                    order.append(item.niveau)
                for skill in item.competences:
                    questions_by_skill.setdefault(skill, set()).add(item.question_id)
                    items_by_skill[skill] += 1
            levels.update(chapter_levels)
            if len(chapter_levels) < rules.EXERCISES_PER_CHAPTER_MIN:
                self.add('C130', erel, 0, f'{chapter.id} : {len(chapter_levels)} exercice(s), au moins '
                                          f'{rules.EXERCISES_PER_CHAPTER_MIN}')
            if sum(1 for level in chapter_levels.values() if level == 4) < rules.LEVEL4_PER_CHAPTER_MIN:
                self.add('C130', erel, 0, f'{chapter.id} : aucun exercice de niveau 4 (problème avancé)')
            for index in range(1, len(order)):
                if order[index] < order[index - 1]:
                    self.add('C130', erel, 0, f'{chapter.id} : les niveaux des exercices décroissent dans le fichier '
                                              '(ordre attendu : niveaux croissants)')
                    break
        if len(levels) < rules.EXERCISES_PER_MODULE:
            self.add('C130', rel, 1, f'{len(levels)} exercice(s) dans le module, au moins {rules.EXERCISES_PER_MODULE}')
        per_level = Counter(levels.values())
        for level, minimum in rules.EXERCISE_LEVEL_MIN.items():
            if per_level[level] < minimum:
                self.add('C130', rel, 1, f'{per_level[level]} exercice(s) de niveau {level}, au moins {minimum}')
        for skill in module.competences:
            questions = len(questions_by_skill.get(skill.id, ()))
            if questions < 3 or items_by_skill[skill.id] < rules.EXERCISE_ITEMS_PER_SKILL_MIN:
                self.add('C130', rel, self.id_line(rel, skill.id),
                         f'compétence {skill.id} : {questions} exercice(s) et {items_by_skill[skill.id]} item(s), au '
                         f'moins 3 exercices et {rules.EXERCISE_ITEMS_PER_SKILL_MIN} items')

    def _c140(self, chapter: Chapter, rel: str) -> None:
        if rel in self.failed:
            return
        quiz = chapter.quiz
        if quiz is None:
            self.add('C140', rel, 0, f'{chapter.id} : quiz.toml absent')
            return
        if quiz.n_questions != rules.QUIZ_QUESTIONS:
            self.add('C140', rel, self.key_line(rel, 'n_questions'),
                     f'n_questions = {quiz.n_questions} : un quiz tire {rules.QUIZ_QUESTIONS} questions')
        # The programs leave the pool first: a device that has not received Python yet draws the quiz without them.
        pool = [item for item in quiz.pool if not item.in_app]
        questions: dict[str, Item] = {}
        for item in pool:
            questions.setdefault(item.question_id, item)
        checks = (
            (len(questions) >= rules.QUIZ_POOL_MIN_QUESTIONS,
             f'{len(questions)} question(s) dans le quiz, au moins {rules.QUIZ_POOL_MIN_QUESTIONS}'),
            (len(pool) >= rules.QUIZ_POOL_MIN_ITEMS,
             f'{len(pool)} item(s) après les jeux de valeurs, au moins {rules.QUIZ_POOL_MIN_ITEMS}'),
            (sum(1 for item in questions.values() if item.type not in grading.CHOICE_TYPES)
             >= rules.QUIZ_POOL_MIN_NON_QCM, f'moins de {rules.QUIZ_POOL_MIN_NON_QCM} questions qui ne sont pas des QCM'),
            (sum(1 for item in questions.values() if item.niveau >= 2) >= rules.QUIZ_POOL_MIN_LEVEL2_QUESTIONS,
             f'moins de {rules.QUIZ_POOL_MIN_LEVEL2_QUESTIONS} questions de niveau 2 ou plus'),
        )
        for ok, message in checks:
            if not ok:
                self.add('C140', rel, 0, f'{chapter.id} : {message}')
        for skill_id in chapter.competences:
            count = sum(1 for item in questions.values() if skill_id in item.competences)
            if count < 2:
                self.add('C140', rel, 0, f'{chapter.id} : la compétence {skill_id} figure dans {count} question(s) du '
                                         'quiz, au moins 2')
        programs = {item.question_id for item in quiz.pool if item.in_app}
        if len(programs) > rules.QUIZ_MAX_CODE:
            self.add('C140', rel, 0, f'{chapter.id} : {len(programs)} programmes à écrire (type code) dans le quiz, '
                                     f'{rules.QUIZ_MAX_CODE} au plus')
        if any(part.lab or part.type == 'ouverte' for item in quiz.pool for part in item.parts):
            self.add('C140', rel, 0, f'{chapter.id} : un quiz n\'a ni lab ni partie ouverte')
        if not _quiz_draws_feasible(pool):
            self.add('C140', rel, 0, f'{chapter.id} : impossible de tirer {rules.QUIZ_DRAW_REPEATS} copies de '
                                     f'{rules.QUIZ_QUESTIONS} items sans réutiliser un item avec au plus '
                                     f'{rules.QUIZ_MAX_QCM} QCM et au moins {rules.QUIZ_MIN_LEVEL2} items de niveau 2 ou '
                                     'plus par copie')

    def _c150(self, module: Module, rel: str) -> None:
        if rel in self.failed:
            return
        exam = module.examen
        if exam is None:
            self.add('C150', rel, 0, f'{module.id} : examen.toml absent')
            return
        self._check_exam_structure(module, rel)
        expected = [f'{module.id}.X.Q{number:02d}' for number in range(1, rules.EXAM_QUESTIONS + 1)]
        expected += [f'{module.id}.X.P{number}' for number in range(1, rules.EXAM_PROBLEMS + 1)]
        slots = {slot.id: slot for slot in exam.slots}
        missing = [slot_id for slot_id in expected if slot_id not in slots]
        extra = [slot_id for slot_id in slots if slot_id not in expected]
        if missing:
            self.add('C150', rel, 0, f'emplacement(s) manquant(s) : {", ".join(missing)}')
        if extra:
            self.add('C150', rel, 0, f'emplacement(s) en trop : {", ".join(extra)}')
        question_levels: Counter[int] = Counter()
        problem_levels: Counter[int] = Counter()
        open_points = qcm_points = 0.0
        skill_parts: Counter[str] = Counter()
        prerequisite_parts = 0
        critical_prerequisites = set(module.prerequis_critiques)
        for slot in exam.slots:
            line = self.id_line(rel, slot.id)
            is_problem = slot.id.rsplit('.', 1)[1].startswith('P')
            (problem_levels if is_problem else question_levels)[slot.niveau] += 1
            if is_problem != (slot.type == 'probleme'):
                self.add('C150', rel, line, f'emplacement {slot.id} : type {slot.type} ; les emplacements X.P sont des '
                                            'problèmes, les emplacements X.Q des questions')
            variants = {item.question_id for item in slot.items}
            if len(variants) < rules.EXAM_MIN_VARIANTS or len(slot.items) < rules.EXAM_MIN_ITEMS_PER_SLOT:
                self.add('C150', rel, line, f'emplacement {slot.id} : {len(variants)} variante(s) et {len(slot.items)} '
                                            f'item(s), au moins {rules.EXAM_MIN_VARIANTS} variantes et '
                                            f'{rules.EXAM_MIN_ITEMS_PER_SLOT} items')
            if not slot.items:
                continue
            for part in slot.items[0].parts:
                if part.type == 'ouverte':
                    open_points += part.points
                    continue
                if part.type in grading.CHOICE_TYPES:
                    qcm_points += part.points
                for skill in part.competences:
                    skill_parts[skill] += 1
                if critical_prerequisites.intersection(part.competences):
                    prerequisite_parts += 1
        for level, wanted in rules.EXAM_QUESTION_LEVELS.items():
            if question_levels[level] != wanted:
                self.add('C150', rel, 0, f'{question_levels[level]} question(s) de niveau {level}, attendu {wanted} '
                                         '(répartition 3 / 4 / 3)')
        for level, wanted in rules.EXAM_PROBLEM_LEVELS.items():
            if problem_levels[level] != wanted:
                self.add('C150', rel, 0, f'{problem_levels[level]} problème(s) de niveau {level}, attendu {wanted}')
        if open_points > rules.EXAM_MAX_OPEN_POINTS:
            self.add('C150', rel, 0, f'{_number(open_points)} points de parties ouvertes, au plus '
                                     f'{rules.EXAM_MAX_OPEN_POINTS}')
        if qcm_points > rules.EXAM_MAX_QCM_POINTS:
            self.add('C150', rel, 0, f'{_number(qcm_points)} points de QCM, au plus {rules.EXAM_MAX_QCM_POINTS}')
        for skill in module.competences:
            needed = rules.CRITICAL_SKILL_MIN_PARTS if skill.critique else rules.SKILL_MIN_PARTS
            if skill_parts[skill.id] < needed:
                kind = 'critique ' if skill.critique else ''
                self.add('C150', rel, 0, f'compétence {kind}{skill.id} : {skill_parts[skill.id]} partie(s) corrigée(s) '
                                         f'automatiquement à l\'examen, au moins {needed}')
        if critical_prerequisites and prerequisite_parts < rules.PREREQ_MIN_PARTS:
            self.add('C150', rel, 0, f'{prerequisite_parts} partie(s) sur les prérequis critiques, au moins '
                                     f'{rules.PREREQ_MIN_PARTS}')
        practice: dict[str, str] = {}
        for item in self._all_items():
            if item.usage in ('exercice', 'quiz'):
                for text in [item.enonce] + [part.enonce for part in item.parts if part.id]:
                    practice.setdefault(_normalise_statement(text), item.id)
        for slot in exam.slots:
            for item in slot.items:
                for text in [item.enonce] + [part.enonce for part in item.parts if part.id]:
                    other = practice.get(_normalise_statement(text))
                    if other is not None:
                        self.add('C150', rel, self.item_line(item),
                                 f'item {item.id} : énoncé identique à celui de {other} (exercice ou quiz) ; une question '
                                 'd\'examen n\'apparaît jamais à l\'entraînement')
                        break

    def _c155(self, module: Module, rel: str) -> None:
        if rel in self.failed:
            return
        dossier = module.dossier
        if dossier is None:
            self.add('C155', rel, 0, f'{module.id} : dossier.toml absent (module évalué sur dossier)')
            return
        if module.matiere == LEGAL_MATIERE and not any(
                grading.fold(LEGAL_CRITERION) in grading.fold(critere.texte) for critere in dossier.criteres):
            self.add('C155', rel, self.find(rel, '[[critere]]'),
                     'module juridique : un critère « chaque affirmation juridique cite un texte officiel vérifié » '
                     'est requis')

    def _c160(self, module: Module, rel: str) -> None:
        if not module.projet_titre.strip():
            self.add('C160', rel, self.find(rel, '[projet]'), '[projet] titre manquant')

    def _c170(self, module: Module, rel: str) -> None:
        for chapter in module.chapitres[1:]:
            if not chapter.labs:
                self.add('C170', rel, self.id_line(rel, chapter.id), f'{chapter.id} : aucun lab (au moins un par '
                                                                     'chapitre à partir de C2)')
        exam = module.examen
        if exam is None:
            return
        erel = f'modules/{module.id}/examen.toml'
        problems = [slot for slot in exam.slots if slot.type == 'probleme']
        if not any(part.type == 'code' for slot in problems for item in slot.items[:1] for part in item.parts):
            self.add('C170', erel, 0, 'aucun problème d\'examen ne contient de partie code (lab d\'examen)')
        trace_points = 0.0
        for slot in exam.slots:
            if not slot.items:
                continue
            item = slot.items[0]
            for part in item.parts:
                if part.type in ('code', 'ouverte'):
                    continue
                shown = part.enonce + ('\n' + item.enonce if part.id else '')
                if content.code_spans(shown):
                    trace_points += part.points
        if trace_points < rules.INFO_TRACE_POINTS_MIN:
            self.add('C170', erel, 0, f'{_number(trace_points)} points de questions de trace, de prédiction ou de '
                                      f'débogage (code montré, réponse dans l\'application), au moins '
                                      f'{rules.INFO_TRACE_POINTS_MIN}')

    def _skeleton_markers(self, module: Module) -> None:
        folder = self.root / 'modules' / module.id
        codes = {'lecon.md': 'C110', 'diagnostic.toml': 'C120', 'exercices.toml': 'C130', 'quiz.toml': 'C140',
                 'examen.toml': 'C150', 'dossier.toml': 'C155', 'module.toml': 'C101'}
        for path in sorted(folder.rglob('*')):
            if not path.is_file() or path.name not in codes:
                continue
            rel = path.relative_to(self.root).as_posix()
            line = self.find(rel, SKELETON_MARKER)
            if line:
                self.add(codes[path.name], rel, line, f'texte « {SKELETON_MARKER} » laissé par le squelette : à '
                                                      'rédiger avant statut = \'redige\'')


# --- Public API ------------------------------------------------------------------------------------------

def validate(root: Path | None = None, *, module_id: str | None = None, execute: bool = True) -> list[LintIssue]:
    """Run every rule of §11.2–11.4 on the content tree (or one module); never raises on bad content.

    `module_id` may also be an initial diagnostic (DIAG-MATH) or a project (PRJ-M01). `execute=False`
    skips every child process (lab runs of E040, E051, the recipes of E052)."""
    base = Path(root) if root is not None else Path(paths.CONTENT_DIR)
    try:
        base = base.resolve()
        return _Linter(base, module_id, execute).run()
    except Exception as exc:
        return [LintIssue('E001', 'erreur', '', 0, f'le linter s\'est arrêté sur une erreur interne '
                                                   f'({type(exc).__name__} : {exc})')]


_USAGE = """Utilisation : python -m academy lint [--module ID] [--racine DOSSIER] [--sans-execution] [--erreurs]

  --module ID        un seul module (MATH-101), diagnostic initial (DIAG-MATH) ou projet (PRJ-M01)
  --racine DOSSIER   dossier de contenu à vérifier (défaut : academy/content)
  --sans-execution   n'exécute ni les labs, ni les blocs python, ni les recettes des faits
  --erreurs          n'affiche que les erreurs (pas les avertissements)
  --regles           liste les codes des règles

Code de sortie : 1 si au moins une erreur, 0 sinon (les avertissements ne font pas échouer)."""


def _configure_output() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, 'reconfigure', None)
        if callable(reconfigure):
            try:
                reconfigure(errors='replace')
            except Exception:
                pass


def main(argv: Sequence[str] | None = None) -> int:
    """CLI: print issues as 'path:line: [code] message' in French; exit 1 if any 'erreur'."""
    _configure_output()
    args = list(sys.argv[1:] if argv is None else argv)
    module_id: str | None = None
    root: Path | None = None
    execute = True
    errors_only = False
    index = 0
    while index < len(args):
        arg = args[index]
        if arg in ('-h', '--help', '--aide'):
            print(_USAGE)
            return 0
        if arg == '--regles':
            for code, title in RULES.items():
                print(f'{code}  {title}')
            return 0
        if arg in ('--module', '--racine'):
            if index + 1 >= len(args) or args[index + 1].startswith('--'):
                print(f'Option {arg} sans valeur.\n\n{_USAGE}', file=sys.stderr)
                return 2
            if arg == '--module':
                module_id = args[index + 1]
            else:
                root = Path(args[index + 1])
            index += 2
            continue
        if arg.startswith('--module='):
            module_id = arg.split('=', 1)[1]
        elif arg.startswith('--racine='):
            root = Path(arg.split('=', 1)[1])
        elif arg == '--sans-execution':
            execute = False
        elif arg == '--erreurs':
            errors_only = True
        else:
            print(f'Argument inconnu : {arg}\n\n{_USAGE}', file=sys.stderr)
            return 2
        index += 1
    issues = validate(root, module_id=module_id, execute=execute)
    errors = [issue for issue in issues if issue.severity == 'erreur']
    warnings = [issue for issue in issues if issue.severity == 'avertissement']
    for issue in issues:
        if errors_only and issue.severity != 'erreur':
            continue
        print(format_issue(issue))
    by_scope: dict[str, list[int]] = {}
    for issue in issues:
        parts = issue.path.split('/')
        scope = parts[1] if parts[0] == 'modules' and len(parts) > 1 else (parts[0] or '.')
        counts = by_scope.setdefault(scope, [0, 0])
        counts[0 if issue.severity == 'erreur' else 1] += 1
    if len(by_scope) > 1:
        print()
        print('Par module ou dossier :')
        for scope, (error_count, warning_count) in sorted(by_scope.items()):
            print(f'  {scope} : {error_count} erreur(s), {warning_count} avertissement(s)')
    target = module_id or 'tout le contenu'
    print()
    print(f'Bilan ({target}) : {len(errors)} erreur(s), {len(warnings)} avertissement(s).')
    if not execute:
        print('Exécution désactivée : labs, blocs python et recettes des faits non lancés.')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
