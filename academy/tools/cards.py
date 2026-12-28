from __future__ import annotations

# Lesson cards of the v2 app (docs/quant_academy/V2.md §3.2 and §3.3; design: recherche/05_synthese.md §4.4
# and §4.6).
#
# Two sources, one output (the `Card` type of app/src/content/types.ts, as plain dicts with a fixed key order):
#
# - automatic conversion of lecon.md (chapters without cartes.md): every block becomes one or more cards,
#   long texts are cut at paragraph limits (about 60 to 90 words per card, never inside a formula, a list
#   or a code block), worked examples and proofs become steps, a python block with an expected output
#   becomes « Prédis la sortie », and an exercise question of the chapter is inserted when about 250 words
#   separate two graded questions (level 1 first, then another value set of a level-1 question, then level 2,
#   level 3 after twice that much reading;
#   never a quiz, exam or diagnostic question, never the same value set twice in a lesson);
# - cartes.md written by hand (grammar of V2.md §3.3): blocks mission, predire, manipuler (tools/manip.py), carte,
#   exemple, estompe, piege, serie, classer, memo, pont, recap, python, fichier (a spreadsheet file to download,
#   tools/sheets.py), travail (a personal work with its checklist), with the separators « --- apres --- »,
#   « --- etape but="…" --- » and « --- grille --- ». A section of lecon.md that cartes.md does not contain is
#   converted automatically, so a chapter can be rewritten section by section.
#
# Card ids are `<chapter>.<section>.c<nn>`, numbered in order inside each section: they only change when
# the content changes. Problems are ContentError (path relative to the content root, line, code): E020
# for the grammar of cartes.md, E012 for an unknown ref, notion, figure or card, E056 for a file of fichiers/, C190
# for praise words in a card feedback. The linter (tools/validate.py) and the exporter (tools/export_web.py) both call
# chapter_problems(); build_chapter() raises CardsError when there is any.

import math
import re
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from academy.engine import content
from academy.engine.content import ContentError
from academy.engine.model import CardDeck, Chapter, Curriculum, Item, Module, Section, chapter_of_id, is_id
from academy.tools import manip, programmes, sheets

CARDS_MD = 'cartes.md'
CARD_FILE = 'cartes.toml'
FIGURES_DIR = 'figures'

WORDS_PER_CARD = 90            # a text block longer than this is cut (paragraph limits)
WORDS_HARD_PARAGRAPH = 110     # a single paragraph longer than this is cut between sentences
WORDS_BETWEEN_ACTIONS = 250    # automatic conversion: a level-1 exercise question is inserted beyond this
RECAP_QUESTIONS = 3            # « resume » → up to 3 exercise questions with new values
WORK_CRITERIA = (3, 6)         # :::travail: number of criteria of the checklist
WORK_CRITERION_CHARS = 160     # one observable fact, read at a glance
WORK_MINUTES = (5, 600)        # :::travail duree=, in minutes

# French tags shown on the cards (types.ts Card.label).
LABELS: Mapping[str, str] = {
    'intro': 'DANS CE CHAPITRE', 'texte': 'EXPLICATION', 'definition': 'DÉFINITION', 'propriete': 'PROPRIÉTÉ',
    'methode': 'MÉTHODE', 'finance': 'FINANCE', 'exemple': 'EXEMPLE', 'demonstration': 'DÉMONSTRATION',
    'attention': 'PIÈGE', 'point': 'QUESTION', 'question': 'QUESTION', 'python': 'PYTHON', 'resume': 'À RETENIR',
    'recap': 'RÉCAP', 'mission': 'MISSION', 'predire': 'PRÉDICTION', 'carte': 'EXPLICATION',
    'estompe': 'EXEMPLE À COMPLÉTER', 'piege': 'PIÈGE', 'serie': 'SÉRIE', 'classer': 'CLASSEMENT', 'memo': 'MÉMO',
    'pont': 'PONT', 'manipuler': 'MANIPULE', 'fichier': 'FICHIER', 'travail': 'TRAVAIL PERSONNEL',
    'code': 'À TOI D\'ÉCRIRE',                                   # a :::carte whose question is a program to write
}
PREDICT_TITLE = 'Prédis la sortie'
YOUR_TURN = ('À toi', 'sans aide')      # what the title of an exercise card says (« Écris l'équation, sans aide »)
RECAP_BODY = 'Sans relire la leçon, réponds à ces questions.'
ADMITTED = '*Propriété admise ; la preuve se trouve dans : {ref}.*'

# Key order of a compiled card (types.ts Card).
_CARD_KEYS = ('id', 'kind', 'label', 'kp', 'titre_md', 'body_md', 'ref', 'refs', 'confiance', 'apres_md', 'steps',
              'show_steps', 'parts', 'why_after', 'sinon', 'only_if_error', 'domaine', 'figure', 'code', 'sortie',
              'self_check', 'manip', 'fichier', 'corrige', 'duree_min', 'grille_md', 'source_block')

# cartes.md blocks: type -> (required attributes, optional attributes).
CARD_BLOCKS: Mapping[str, tuple[tuple[str, ...], tuple[str, ...]]] = {
    'mission': (('ref', 'kp'), ('retour', 'confiance', 'figure', 'titre', 'id')),
    'predire': (('ref', 'kp'), ('confiance', 'figure', 'titre', 'id')),
    # The attributes of the figure (modele=position x0=0 v_min=-4 …) are read by manip.compile_manip.
    'manipuler': (('modele', 'ref', 'kp'), ('confiance', 'titre', 'id')),
    'carte': (('kp',), ('ref', 'figure', 'lire', 'confiance', 'titre', 'id')),
    'exemple': (('kp',), ('ref', 'pourquoi_apres', 'figure', 'titre', 'id')),
    'estompe': (('ref', 'kp'), ('montrer', 'parties', 'show', 'figure', 'titre', 'id')),
    'piege': (('ref', 'kp'), ('confiance', 'figure', 'titre', 'id')),
    'serie': (('ref', 'kp'), ('sinon', 'figure', 'titre', 'id')),
    'classer': (('ref', 'kp'), ('figure', 'titre', 'id')),
    'memo': (('ref', 'kp'), ('titre', 'id')),
    'pont': (('ref', 'kp', 'domaine'), ('figure', 'titre', 'id')),
    'recap': (('refs',), ('kp', 'titre', 'id')),
    'python': (('kp',), ('ref', 'titre', 'id')),
    'fichier': (('nom', 'kp', 'titre', 'ref'), ('corrige', 'brut', 'confiance', 'id')),
    'travail': (('duree', 'titre'), ('fichier', 'id')),          # no kp: it never counts for a notion
}
_STEP_BLOCKS = ('exemple', 'estompe')
_NOT_PROSE = ('references', 'python')     # blocks left out of the word matching
_BODY_REQUIRED = ('mission', 'predire', 'manipuler', 'carte', 'exemple', 'estompe', 'serie', 'classer', 'pont',
                  'python', 'fichier', 'travail')
_NOT_TYPED = frozenset({'qcm', 'qcm_multi', 'ordre', 'ouverte', 'code'})      # answers a file cannot be checked by
_PROBLEM_BLOCKS = ('estompe', 'serie', 'classer')
# Blocks whose question may be a program to write (V2.md §4.1): the others ask several questions in a row, before
# the lesson or about something else than a program, and a program takes minutes on a phone.
PROGRAM_BLOCKS = ('carte', 'exemple', 'piege', 'pont', 'estompe')
_DOMAINES: Mapping[str, str] = {'maths': 'maths', 'physique': 'physique', 'info': 'info', 'ia': 'info',
                                'finance': 'finance', 'pro': 'pro'}
_YES_NO: Mapping[str, bool] = {'oui': True, 'non': False, 'true': True, 'false': False}
_LIRE_LABELS = ('definition', 'propriete', 'methode', 'exemple', 'attention', 'finance', 'resume')

_APRES_RE = re.compile(r'---\s+apres\s+---\s*\Z')
_ANNONCE_RE = re.compile(r"garde ta réponse|c'est noté|la même question reviendra|(?:à|d'ici) la fin du chapitre|ce chapitre t'|"
                         r"\btu vas (?:apprendre|distinguer|suivre|voir|ouvrir|mettre|compter|refaire)", re.I)
_GRILLE_RE = re.compile(r'---\s+grille\s+---\s*\Z')
_ETAPE_RE = re.compile(r'---\s+etape\s+but="(?P<but>[^"]*)"\s+---\s*\Z')
_SEPARATOR_RE = re.compile(r'---\s+\S.*---\s*\Z')
_ATTR_RE = re.compile(r'([a-z][a-z0-9_]*)=("[^"]*"|[^\s"]+)')      # content._ATTR_RE, with digits: x0=, x0b_min=
_LOCAL_ID_RE = re.compile(r'[a-z0-9][a-z0-9-]*\Z')
_SHORT_REF_RE = re.compile(r'[KEP][0-9]{1,2}(?:/[1-9])?\Z')
_DECLARED_RE = re.compile(r'[KEPQ][0-9]{1,2}\Z')          # questions = [...] of a [[notion]]
_FIGURE_RE = re.compile(r'[a-z0-9][a-z0-9_-]*(?:\.svg)?\Z')
_SECTION_RE = re.compile(r'S[1-9][0-9]?\Z')


class CardsError(Exception):
    """cartes.md or the conversion of a chapter has problems (a list of ContentError)."""

    def __init__(self, problems: Sequence[ContentError]) -> None:
        super().__init__('\n'.join(str(problem) for problem in problems))
        self.problems = tuple(problems)


# --- Markdown units ---------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Unit:
    """A top-level Markdown unit that is never cut: paragraph, list, code block, display maths, table."""
    kind: str                                        # 'para', 'list', 'code', 'math', 'table', 'quote'
    text: str
    items: tuple[tuple[str, str], ...] = ()          # list: (marker, item text without the marker)

    @property
    def ordered(self) -> bool:
        return bool(self.items) and self.items[0][0][:-1].isdigit()


_LIST_ITEM_RE = re.compile(r'(?P<indent> {0,3})(?P<marker>[-*+]|[0-9]{1,3}[.)])(?: +|\Z)')


def _list_item(line: str) -> re.Match[str] | None:
    return _LIST_ITEM_RE.match(line)


def _display_dollars(line: str) -> int:
    """Number of '$$' delimiters of a line outside inline code (to keep a display formula whole)."""
    masked = line
    for start, stop in reversed(content.code_spans(line)):
        masked = masked[:start] + ' ' * (stop - start) + masked[stop:]
    return masked.count('$$')


def units(markdown: str) -> list[Unit]:
    """Cut a Markdown text into units at blank lines, keeping fenced code, display maths ($$ … $$ over
    several lines), lists (tight or loose) and tables whole."""
    lines = markdown.split('\n')
    out: list[Unit] = []
    index, size = 0, len(lines)

    def take_math(start: int) -> int:
        """Index after the line that closes the display formula opened before `start` (odd count)."""
        cursor = start
        while cursor < size:
            if _display_dollars(lines[cursor]) % 2 == 1:
                return cursor + 1
            cursor += 1
        return size

    while index < size:
        line = lines[index]
        if not line.strip():
            index += 1
            continue
        opened = content._fence_open(line.lstrip(' ')) if len(line) - len(line.lstrip(' ')) <= 3 else None
        if opened is not None:
            stop = index + 1
            while stop < size and not content._fence_closes(lines[stop].lstrip(' '), opened[0], opened[1]):
                stop += 1
            stop = min(stop + 1, size)
            out.append(Unit('code', '\n'.join(lines[index:stop])))
            index = stop
            continue
        if line.lstrip().startswith('|'):
            stop = index
            while stop < size and lines[stop].lstrip().startswith('|'):
                stop += 1
            out.append(Unit('table', '\n'.join(lines[index:stop])))
            index = stop
            continue
        if line.lstrip().startswith('>'):
            stop = index
            while stop < size and lines[stop].strip():
                stop += 1
            out.append(Unit('quote', '\n'.join(lines[index:stop])))
            index = stop
            continue
        item = _list_item(line)
        if item is not None:
            stop, items, current = index, [], None
            ordered = item.group('marker')[:-1].isdigit()
            while stop < size:
                text = lines[stop]
                found = _list_item(text)
                if not text.strip():
                    ahead = stop + 1
                    while ahead < size and not lines[ahead].strip():
                        ahead += 1
                    nxt = lines[ahead] if ahead < size else ''
                    nxt_item = _list_item(nxt)
                    same_kind = nxt_item is not None and nxt_item.group('marker')[:-1].isdigit() == ordered
                    if ahead < size and (same_kind or nxt.startswith('  ')):
                        if current is not None:
                            current[1].append('')
                        stop += 1
                        continue
                    break
                if found is not None and len(found.group('indent')) <= 1:
                    if found.group('marker')[:-1].isdigit() != ordered:
                        break
                    current = (found.group('marker'), [text[found.end():]])
                    items.append(current)
                elif current is not None:
                    current[1].append(text.strip() if not text.startswith('    ') else text[2:])
                stop += 1
                if current is not None and _display_dollars(current[1][-1]) % 2 == 1:
                    after = take_math(stop)
                    current[1].extend(lines[stop:after])
                    stop = after
            body = lines[index:stop]
            while body and not body[-1].strip():
                body.pop()
            out.append(Unit('list', '\n'.join(body),
                            tuple((marker, '\n'.join(parts).strip('\n')) for marker, parts in items)))
            index = index + len(body)
            continue
        stop = index
        dollars = 0
        while stop < size:
            text = lines[stop]
            if stop > index and dollars % 2 == 0:
                if not text.strip() or _list_item(text) is not None or text.lstrip().startswith('|'):
                    break
                if content._fence_open(text.lstrip(' ')) is not None:
                    break
            dollars += _display_dollars(text)
            stop += 1
        body = lines[index:stop]
        while body and not body[-1].strip():
            body.pop()
        stripped = '\n'.join(body).strip()
        is_math = stripped.startswith('$$') and stripped.endswith('$$') and _display_dollars(stripped) == 2
        out.append(Unit('math' if is_math else 'para', '\n'.join(body)))
        index = stop
    return out


_WORD_RE = re.compile(r"[0-9A-Za-zÀ-ÖØ-öø-ÿŒœ]+(?:['’][0-9A-Za-zÀ-ÖØ-öø-ÿŒœ]+)*")


def _mask_math_and_code(text: str) -> str:
    """Each formula becomes one word 'X' (a display formula three), each code span one word 'C'."""
    pieces: list[tuple[int, int, str]] = []
    for start, stop in content.code_spans(text):
        pieces.append((start, stop, ' C '))
    for start, stop in content.math_spans(text):
        display = text.startswith('$$', start - 2) if start >= 2 else False
        delim = 2 if display else 1
        pieces.append((start - delim, stop + delim, ' X X X ' if display else ' X '))
    out, cursor = [], 0
    for start, stop, replacement in sorted(pieces):
        if start < cursor:
            continue
        out.append(text[cursor:start])
        out.append(replacement)
        cursor = stop
    out.append(text[cursor:])
    return ''.join(out)


def word_count(markdown: str) -> int:
    """Words of a Markdown text, a formula counting as one word (three for a display formula)."""
    return len(_WORD_RE.findall(_mask_math_and_code(markdown or '')))


_SENTENCE_END_RE = re.compile(r'(?<=[.!?…])\s+(?=[«A-ZÀÂÇÉÈÊËÎÏÔÛÙÜŒ$(])')
_NO_SPLIT_BEFORE = ('ex.', 'cf.', 'p.', 'M.', 'etc.', 'av.', 'n°.', 'éd.')


def _sentences(paragraph: str) -> list[str]:
    """Sentences of a paragraph, cut outside formulas and code only."""
    protected = content.code_spans(paragraph) + [(start - 2, stop + 2) for start, stop in content.math_spans(paragraph)]
    cuts: list[int] = []
    for found in _SENTENCE_END_RE.finditer(paragraph):
        position = found.start()
        if any(start <= position < stop for start, stop in protected):
            continue
        before = paragraph[:position].rsplit(None, 1)[-1] if paragraph[:position].strip() else ''
        if before in _NO_SPLIT_BEFORE or re.fullmatch(r'[0-9]+\.', before):
            continue
        cuts.append(position)
    for start, stop in content.math_spans(paragraph):      # after a display formula that ends a sentence
        if paragraph[start - 2:start] != '$$' or paragraph[stop:stop + 2] != '$$':
            continue
        formula = paragraph[start:stop].rstrip()
        after = paragraph[stop + 2:]
        if formula.endswith(('.', '\\,.')) and re.match(r'[ \t]*\n[ \t]*[«A-ZÀÂÇÉÈÊËÎÏÔÛÙÜŒ]', after):
            cuts.append(stop + 2)
    cuts.sort()
    pieces, last = [], 0
    for position in cuts:
        pieces.append(paragraph[last:position].strip())
        last = position
    pieces.append(paragraph[last:].strip())
    return [piece for piece in pieces if piece]


def _pack(pieces: Sequence[tuple[str, int, bool]], limit: int, joiner: str) -> list[str]:
    """Group indivisible pieces (text, words, glued to the next) into balanced chunks of about `limit`
    words at most; a piece glued to the next one (it ends with ':') is never separated from it."""
    total = sum(words for _, words, _ in pieces)
    if total <= limit or len(pieces) == 1:
        return [joiner.join(text for text, _, _ in pieces)]
    count = math.ceil(total / limit)
    target = total / count
    chunks: list[list[str]] = []
    current: list[str] = []
    current_words = 0
    for index, (text, words, glued) in enumerate(pieces):
        current.append(text)
        current_words += words
        last = index == len(pieces) - 1
        if last or glued:
            continue
        next_words = pieces[index + 1][1]
        if current_words >= target * 0.85 or current_words + next_words > limit * 1.2:
            chunks.append(current)
            current, current_words = [], 0
    if current:
        chunks.append(current)
    if len(chunks) >= 2:                              # a short tail goes back to the previous chunk
        tail = sum(word_count(text) for text in chunks[-1])
        previous = sum(word_count(text) for text in chunks[-2])
        if tail < 25 and tail + previous <= limit * 1.35:
            chunks[-2].extend(chunks.pop())
    return [joiner.join(chunk) for chunk in chunks]


def split_text(markdown: str, limit: int = WORDS_PER_CARD) -> list[str]:
    """Cut a Markdown text into card bodies of about `limit` words at most: at unit limits (blank lines),
    then between sentences for a very long paragraph; formulas, lists, code and tables stay whole."""
    pieces: list[tuple[str, int, bool]] = []
    for unit in units(markdown):
        words = word_count(unit.text)
        if unit.kind == 'para' and words > WORDS_HARD_PARAGRAPH:
            sentences = _sentences(unit.text)
            if len(sentences) > 1:
                joiner = '\n' if _display_dollars(unit.text) else ' '
                for text in _pack([(sentence, word_count(sentence), False) for sentence in sentences], limit, joiner):
                    pieces.append((text, word_count(text), False))
                continue
        pieces.append((unit.text, words, unit.text.rstrip().endswith(':')))
    if not pieces:
        return []
    return _pack(pieces, limit, '\n\n')


# --- Steps of an example or a proof --------------------------------------------------------------------------

_BOLD_LEAD_RE = re.compile(r'\*\*(?P<goal>[^*\n]{1,40}?)[.:]?\*\*[.:]?\s+')
_LETTER_LEAD_RE = re.compile(r'(?P<letter>[a-h])\)\s+')


def _colon_position(text: str) -> int:
    """Offset of the first French colon ' : ' outside formulas and code, or -1."""
    protected = content.code_spans(text) + [(start - 2, stop + 2) for start, stop in content.math_spans(text)]
    for found in re.finditer(r' :(?=\s)', text):
        if not any(start <= found.start() < stop for start, stop in protected):
            return found.start()
    return -1


def _capitalised(text: str) -> str:
    return text[:1].upper() + text[1:]


def step_goal(text: str) -> tuple[str, str] | None:
    """(short goal, rest) read at the start of a step: « **Idée.** … », « a) … », « Parenthèses : … »."""
    found = _BOLD_LEAD_RE.match(text)
    if found is not None and found.end() < len(text):
        return _capitalised(found.group('goal').strip(' .:')), text[found.end():].strip()
    found = _LETTER_LEAD_RE.match(text)
    if found is not None and found.end() < len(text):
        return f'Partie {found.group("letter")}', text[found.end():].strip()
    colon = _colon_position(text)
    if colon <= 0:
        return None
    head, rest = text[:colon].strip(), text[colon + 2:].strip()
    if not rest or '$' in head or '`' in head or '\n' in head or '*' in head:
        return None
    if not 1 <= word_count(head) <= 7:
        return None
    goal = head.split(',', 1)[0].strip()
    if not 1 <= word_count(goal) <= 5:
        return None
    return _capitalised(goal), rest


def split_steps(markdown: str) -> list[tuple[str, str]]:
    """(goal, body) of each step: one per item of a numbered list, one per paragraph otherwise; a formula,
    a code block or a table joins the step before it. The goal is a short title read in the step when
    there is one (« Parenthèses », « Idée »), otherwise « Étape n » (« Conclusion » for a closing paragraph
    after a numbered list)."""
    steps: list[list[Any]] = []          # [goal, [texts], from_list]
    pieces = units(markdown)
    seen_list = False
    for position, unit in enumerate(pieces):
        if unit.kind in ('math', 'code', 'table') and steps:
            steps[-1][1].append(unit.text)
            continue
        if unit.kind == 'list' and unit.ordered:
            seen_list = True
            for marker, text in unit.items:
                number = marker[:-1]
                found = step_goal(text)
                goal, body = found if found is not None else (f'Étape {number}', text)
                steps.append([goal, [body], True])
            continue
        if unit.kind == 'list' and steps and steps[-1][1][-1].rstrip().endswith(':'):
            steps[-1][1].append(unit.text)
            continue
        text = unit.text if unit.kind != 'list' else unit.text
        found = step_goal(text) if unit.kind == 'para' else None
        if found is not None:
            goal, body = found
        elif seen_list and (position == len(pieces) - 1 or text.startswith('Donc')):
            goal, body = 'Conclusion', text
        else:
            goal, body = f'Étape {len(steps) + 1}', text
        steps.append([goal, [body], False])
    if len(steps) == 1 and steps[0][0] == 'Étape 1':
        steps[0][0] = 'Résolution'
    return [(goal, '\n\n'.join(texts).strip()) for goal, texts, _ in steps]


# --- Card records -------------------------------------------------------------------------------------------

@dataclass
class _Draft:
    kind: str
    label: str
    kp: str
    body: str = ''
    titre: str | None = None
    extra: dict[str, Any] = field(default_factory=dict)
    action: bool = False
    local_id: str | None = None          # cartes.md id attribute (target of sinon)
    line: int = 0

    @property
    def words(self) -> int:
        total = word_count(self.body) + word_count(self.titre or '')
        for step in self.extra.get('steps', ()):
            total += word_count(step['body_md'])
        if self.extra.get('apres_md'):
            total += word_count(self.extra['apres_md'])
        return total


def _card_dict(card_id: str, draft: _Draft) -> dict[str, Any]:
    values: dict[str, Any] = {'id': card_id, 'kind': draft.kind, 'label': draft.label, 'kp': draft.kp,
                              'body_md': draft.body}
    if draft.titre:
        values['titre_md'] = draft.titre
    values.update(draft.extra)
    return {key: values[key] for key in _CARD_KEYS if key in values}


def is_action(card: Mapping[str, Any]) -> bool:
    """A card that asks for an answer: a question (ref or refs) or a « Prédis la sortie »."""
    return bool(card.get('ref') or card.get('refs')) or (card.get('kind') == 'python' and card.get('sortie') is not None)


# --- Chapter context ------------------------------------------------------------------------------------------

@dataclass
class _Chapter:
    curriculum: Curriculum
    module: Module
    chapter: Chapter
    deck: CardDeck | None
    rel_dir: str                                      # 'modules/MATH-101/C1'
    figures: frozenset[str]                           # names (without .svg) under C<n>/figures/
    files: Mapping[str, Path] = field(default_factory=dict)            # C<n>/fichiers/: name -> path
    cited_files: dict[str, dict[str, Any]] = field(default_factory=dict)      # name -> types.ts CardFile
    used_items: list[str] = field(default_factory=list)
    used_questions: set[str] = field(default_factory=set)
    kp_by_question: dict[str, str] = field(default_factory=dict)
    problems: list[ContentError] = field(default_factory=list)

    @property
    def cid(self) -> str:
        return self.chapter.id

    def problem(self, message: str, line: int = 0, code: str = 'E012', name: str = CARDS_MD) -> None:
        self.problems.append(ContentError(message, f'{self.rel_dir}/{name}', line, code=code))

    # questions a card may ask -----------------------------------------------------------------------------
    def card_items(self) -> dict[str, Item]:
        items: dict[str, Item] = {}
        for item in self.chapter.exercices:
            items.setdefault(item.id, item)
        if self.deck is not None:
            for item in self.deck.items:
                items.setdefault(item.id, item)
        return items

    def variants(self, question_id: str) -> list[str]:
        out = [item.id for item in self.chapter.exercices if item.question_id == question_id]
        if self.deck is not None:
            out += [item.id for item in self.deck.items if item.question_id == question_id]
        return out

    def checkpoint_ids(self) -> set[str]:
        lesson = self.chapter.lesson
        return {checkpoint.id for checkpoint in lesson.checkpoints} if lesson is not None else set()

    def question_of(self, item_id: str) -> str:
        return item_id.split('/', 1)[0]

    def resolve(self, raw: str, line: int, *, fresh: bool = False) -> str | None:
        """Item id of a ref: a K question or item of cartes.toml, an exercise of the chapter or a checkpoint
        (P1). A question id gives its first value set, or with fresh=True the first one not used yet in
        the lesson. Quiz, exam and diagnostic questions are refused."""
        value = raw.strip()
        if _SHORT_REF_RE.match(value):
            value = f'{self.cid}.{value}'
        if value in self.checkpoint_ids():
            return value
        items = self.card_items()
        for kind in ('quiz_item', 'diagnostic_item', 'exam_item', 'initial_diagnostic_item'):
            if is_id(kind, value):
                self.problem(f'ref « {raw} » : une carte ne pose jamais une question de quiz, d\'examen ni de '
                             'diagnostic (questions admises : K de cartes.toml, exercices, points de contrôle)', line)
                return None
        if chapter_of_id(value) is not None and chapter_of_id(value) != self.cid:
            self.problem(f'ref « {raw} » : une carte ne pose que des questions de son chapitre ({self.cid})', line)
            return None
        if value in items and '/' in value:
            return value
        variants = self.variants(value)
        if not variants:
            if value in items:
                return value
            self.problem(f'ref « {raw} » : question inconnue (ni dans cartes.toml, ni dans les exercices, ni '
                         'point de contrôle de la leçon)', line)
            return None
        if fresh:
            for item_id in variants:
                if item_id not in self.used_items:
                    return item_id
            return variants[-1]
        return variants[0]

    def use(self, item_id: str | None, kp: str | None) -> None:
        if item_id is None:
            return
        self.used_items.append(item_id)
        question = self.question_of(item_id)
        self.used_questions.add(question)
        if kp:
            self.kp_by_question.setdefault(question, kp)

    def declared_question(self, raw: str) -> str | None:
        """Question id of an entry of `questions = [...]` in a [[notion]] of cartes.toml: a K question, an
        exercise, a checkpoint or a quiz question of the chapter, short (E01, P2, Q05) or full, without value
        set. None (and a problem, E012) when it is none of these."""
        value = raw.strip()
        if _DECLARED_RE.match(value):
            value = f'{self.cid}.{value}'
        known = {item.question_id for item in self.chapter.exercices} | self.checkpoint_ids()
        if self.deck is not None:
            known |= {item.question_id for item in self.deck.items}
        if self.chapter.quiz is not None:
            known |= {item.question_id for item in self.chapter.quiz.pool}
        if value not in known:
            self.problem(f'notion : question « {raw} » inconnue dans {self.cid} (attendu : une question K, un '
                         'exercice, un point de contrôle ou une question de quiz du chapitre, sans jeu de valeurs)',
                         0, name=CARD_FILE)
            return None
        return value

    def figure_url(self, name: str, line: int) -> str | None:
        stem = name[:-4] if name.endswith('.svg') else name
        if not _FIGURE_RE.match(name) or stem not in self.figures:
            self.problem(f'figure « {name} » absente de {self.rel_dir}/{FIGURES_DIR}/ (fichier {stem}.svg attendu)',
                         line)
            return None
        return f'{FIGURES_DIR}/{self.cid}/{stem}.svg'

    def sheet(self, name: str, line: int, *, dirty: bool = False) -> dict[str, Any] | None:
        """types.ts CardFile of a file of C<n>/fichiers/ named by a card; its problems are reported once (E056)."""
        if name in self.cited_files:
            return self.cited_files[name]
        if sheets.name_problem(name) is None and name not in self.files:
            self.problem(f'fichier « {name} » absent de {self.rel_dir}/{sheets.FILES_DIR}/', line)
            return None
        raw = self.files[name].read_bytes() if name in self.files else b''
        problems = sheets.file_problems(name, raw, dirty=dirty)
        for message in problems:
            self.problem(message, 0 if name in self.files else line, 'E056',
                         f'{sheets.FILES_DIR}/{name}' if name in self.files else CARDS_MD)
        self.cited_files[name] = sheets.published(self.cid, name, raw) if not problems else {}
        return self.cited_files[name] or None

    def unused_files(self) -> None:
        """A file no card offers never reaches the student: remove it, or write its card (E056)."""
        for name in sorted(set(self.files) - set(self.cited_files)):
            self.problem(sheets.name_problem(name) or f'« {name} » : aucune carte ne propose ce fichier (nom= ou '
                         'corrige= de :::fichier, fichier= de :::travail)', 0, 'E056', f'{sheets.FILES_DIR}/{name}')


def _chapter_context(curriculum: Curriculum, chapter: Chapter) -> _Chapter:
    module = curriculum.modules[chapter.module_id]
    number = chapter.id.rsplit('.C', 1)[1]
    rel_dir = f'modules/{module.id}/C{number}'
    figures_dir = Path(curriculum.root) / rel_dir / FIGURES_DIR
    figures = frozenset(path.stem for path in figures_dir.glob('*.svg')) if figures_dir.is_dir() else frozenset()
    files_dir = Path(curriculum.root) / rel_dir / sheets.FILES_DIR
    files = {path.name: path for path in sorted(files_dir.iterdir()) if not path.name.startswith('.')
             } if files_dir.is_dir() else {}
    return _Chapter(curriculum, module, chapter, curriculum.card_decks.get(chapter.id), rel_dir, figures, files)


def default_notion(chapter_id: str, section_id: str) -> str:
    """Notion of an automatically converted section: '<chapter>:<section>' (MATH-101.C1:S2)."""
    return f'{chapter_id}:{section_id.rsplit(".", 1)[-1]}'


_STOP_WORDS = frozenset('''a au aux avec ce ces dans de des du en et la le les leur leurs un une ou par pour sur
son sa ses d l qu que qui se sans entre est sont plus'''.split())


def _stems(text: str) -> set[str]:
    words = (word.lower() for word in _WORD_RE.findall(_mask_math_and_code(text)))
    return {word[:6] for word in words if len(word) > 2 and word not in _STOP_WORDS}


def section_competence(ctx: _Chapter, section: Section) -> str:
    """Skill of an automatically converted section: the chapter skill whose title shares the most words
    with the section (title counted three times), the first skill of the chapter on a tie."""
    skills = [skill for skill in ctx.module.competences if skill.id in ctx.chapter.competences]
    if not skills:
        return ctx.chapter.competences[0] if ctx.chapter.competences else ''
    title = _stems(section.titre)
    text = _stems(' '.join(block.body for block in section.blocks if block.type not in _NOT_PROSE))
    best, best_score = skills[0].id, -1
    for skill in skills:
        stems = _stems(skill.titre)
        score = 3 * len(stems & title) + len(stems & text)
        if score > best_score:
            best, best_score = skill.id, score
    return best


# --- Automatic conversion of lecon.md ---------------------------------------------------------------------------

def _source(block: Any) -> str:
    block_id = block.attrs.get('id') if hasattr(block, 'attrs') else None
    return block_id or f'{block.type}@{block.line}'


def _explanations(kind: str, label: str, kp: str, body: str, titre: str | None, source: str,
                  extra: Mapping[str, Any] | None = None) -> list[_Draft]:
    drafts = []
    for index, chunk in enumerate(split_text(body)):
        values = dict(extra or {})
        values['source_block'] = source
        drafts.append(_Draft(kind, label, kp, chunk, titre if index == 0 else None, values))
    return drafts


def _steps_json(steps: Iterable[tuple[str, str]]) -> list[dict[str, str]]:
    return [{'but': goal, 'body_md': body} for goal, body in steps]


def _auto_block(ctx: _Chapter, block: Any, kp: str, properties: Mapping[str, str]) -> list[_Draft]:
    kind, attrs, body = block.type, block.attrs, block.body
    source = _source(block)
    titre = attrs.get('titre') or None
    if kind in ('presentation', 'references'):
        return []
    if kind == 'objectifs':
        return [_Draft('intro', LABELS['intro'], kp, body, ctx.chapter.titre, {'source_block': source})]
    if kind in ('texte', 'definition', 'propriete', 'methode'):
        text = body
        if kind == 'propriete' and attrs.get('admis'):
            reference = ctx.curriculum.references.get(attrs['admis'])
            text += '\n\n' + ADMITTED.format(ref=reference.titre if reference is not None else 'une référence du cours')
        return _explanations('explication', LABELS[kind], kp, text, titre, source)
    if kind == 'finance':
        return _explanations('explication', LABELS['finance'], kp, body, titre, source, {'domaine': 'finance'})
    if kind == 'attention':
        return _explanations('piege', LABELS['attention'], kp, body, titre, source)
    if kind == 'exemple':
        statement, solution = content.split_example(body)
        draft = _Draft('exemple', LABELS['exemple'], kp, statement, titre,
                       {'steps': _steps_json(split_steps(solution)), 'self_check': True, 'source_block': source},
                       action=True)
        return [draft]
    if kind == 'demonstration':
        return [_Draft('demonstration', LABELS['demonstration'], kp, '', properties.get(attrs.get('de', '')),
                       {'steps': _steps_json(split_steps(body)), 'source_block': source})]
    if kind == 'point':
        ref = f'{ctx.cid}.{attrs["id"]}'
        ctx.use(ref, kp)
        return [_Draft('question', LABELS['point'], kp, '', None, {'ref': ref, 'source_block': source}, action=True)]
    if kind == 'python':
        code, sortie = content.split_python_block(body)
        extra: dict[str, Any] = {'domaine': 'info', 'code': code, 'sortie': sortie, 'source_block': source}
        return [_Draft('python', LABELS['python'], kp, '', PREDICT_TITLE if sortie is not None else None, extra,
                       action=sortie is not None)]
    if kind == 'resume':
        # The recap questions are chosen once the twin questions are placed (_auto_sections).
        drafts = [_Draft('recap', LABELS['recap'], kp, RECAP_BODY, None, {'refs': [], 'source_block': source},
                         action=True)]
        return drafts + _explanations('explication', LABELS['resume'], kp, body, None, source)
    return _explanations('explication', LABELS['texte'], kp, body, titre, source)


def _gradable(item: Item) -> bool:
    return all(part.type not in ('code', 'ouverte') for part in item.parts)


def _exercise_questions(ctx: _Chapter) -> list[tuple[str, list[Item]]]:
    grouped: dict[str, list[Item]] = {}
    for item in ctx.chapter.exercices:
        grouped.setdefault(item.question_id, []).append(item)
    return list(grouped.items())


def _twin_pool(ctx: _Chapter, level: int = 1) -> list[tuple[str, list[Item]]]:
    """Exercise questions of the chapter of this level that can be graded on a card."""
    return [(question, items) for question, items in _exercise_questions(ctx)
            if items[0].niveau == level and _gradable(items[0])]


def _lesson_variant(items: Sequence[Item]) -> str:
    """The value set kept for the lesson: the last one (practice starts with the first)."""
    return items[-1].id


def _fresh_variant(ctx: _Chapter, items: Sequence[Item]) -> str | None:
    """A value set of the question not asked yet in the lesson, the last one first; None when all were."""
    for item in reversed(items):
        if item.id not in ctx.used_items:
            return item.id
    return None


def _recap_refs(ctx: _Chapter, reserved: set[str]) -> list[str]:
    """Up to RECAP_QUESTIONS exercise questions of level 1 or 2 for the « resume » card: questions the lesson
    has not asked first, then, when they are too few, another value set of a question it asked."""
    gradable = [(question, items) for question, items in _exercise_questions(ctx)
                if items[0].niveau <= 2 and _gradable(items[0])]
    unused = [entry for entry in gradable if entry[0] not in reserved]
    unused.sort(key=lambda entry: (len(entry[1]) < 2, entry[1][0].niveau, entry[0]))
    refs = [_lesson_variant(items) for _, items in unused[:RECAP_QUESTIONS]]
    for question, items in sorted(gradable, key=lambda entry: (entry[1][0].niveau, entry[0])):
        if len(refs) >= RECAP_QUESTIONS:
            break
        if question in reserved:
            fresh = _fresh_variant(ctx, items)
            if fresh is not None and fresh not in refs:
                refs.append(fresh)
    return refs


def section_scores(sections: Sequence[Section], text: str) -> list[float]:
    """How well `text` matches each section of the lesson: shared word stems, each weighted by 1 / number of
    sections that contain it (a word found everywhere says nothing about the topic)."""
    stems = [_stems(' '.join(block.body for block in section.blocks if block.type not in _NOT_PROSE)
                    + ' ' + section.titre) for section in sections]
    frequency: dict[str, int] = {}
    for found in stems:
        for stem in found:
            frequency[stem] = frequency.get(stem, 0) + 1
    wanted = _stems(text)
    return [sum(1.0 / frequency[stem] for stem in wanted & found) for found in stems]


def item_text(item: Item) -> str:
    """Statement and solution of an item, parts included (what section_scores compares)."""
    parts = ' '.join(part.enonce + ' ' + part.solution for part in item.parts)
    return item.enonce + ' ' + item.solution + ' ' + parts


def _home_sections(sections: Sequence[Section], pool: Sequence[tuple[str, list[Item]]]) -> dict[str, str]:
    """Section of the lesson whose text best matches each exercise question (section_scores): a twin
    question is never asked before its topic."""
    home: dict[str, str] = {}
    for question, items in pool:
        scores = section_scores(sections, items[0].enonce + ' ' + items[0].solution)
        best = max(range(len(sections)), key=lambda index: (scores[index], -index))
        home[question] = sections[best].id
    return home


def _auto_sections(ctx: _Chapter, sections: Sequence[Section]) -> dict[str, list[_Draft]]:
    """Drafts of the given lecon.md sections, with twin questions inserted between distant actions.

    Only a graded question counts as an action (a worked example checked by the student himself does not).
    When about WORDS_BETWEEN_ACTIONS words of reading would follow each other, a question is inserted, whose
    topic (best matching section) is already taught: a level-1 exercise question not asked yet, else another
    value set of a level-1 question already asked (never the one just asked), else a level-2 question, and
    after twice that much reading, a level-3 question."""
    lesson = ctx.chapter.lesson
    assert lesson is not None
    properties = {block.attrs.get('id', ''): block.attrs.get('titre', '') or ''
                  for section in lesson.sections for block in section.blocks if block.type == 'propriete'}
    level1 = [entry for entry in _twin_pool(ctx) if entry[0] not in ctx.used_questions]
    reused = list(_twin_pool(ctx))
    level2 = [entry for entry in _twin_pool(ctx, 2) if entry[0] not in ctx.used_questions]
    level3 = [entry for entry in _twin_pool(ctx, 3) if entry[0] not in ctx.used_questions]
    planned: list[_Draft] = []
    owner: list[str] = []
    for section in sections:
        kp = default_notion(ctx.cid, section.id)
        for block in section.blocks:
            for draft in _auto_block(ctx, block, kp, properties):
                planned.append(draft)
                owner.append(section.id)
    out: dict[str, list[_Draft]] = {section.id: [] for section in sections}
    gap = 0
    order = {section.id: index for index, section in enumerate(lesson.sections)}
    home = _home_sections(lesson.sections, [*level1, *reused, *level2, *level3])
    last_question: str | None = None

    def pick(section_id: str, long_gap: bool) -> str | None:
        here = order[section_id]
        pools = [(level1, False), (reused, True), (level2, False)] + ([(level3, False)] if long_gap else [])
        for pool, fresh_only in pools:
            taught = [entry for entry in pool if order[home[entry[0]]] <= here and entry[0] != last_question]
            if fresh_only:
                taught = [entry for entry in taught if entry[0] in ctx.used_questions
                          and _fresh_variant(ctx, entry[1]) is not None]
            if not taught:
                continue
            choice = max(taught, key=lambda entry: order[home[entry[0]]])     # the most recent topic
            if fresh_only:
                return _fresh_variant(ctx, choice[1])
            pool.remove(choice)
            return _lesson_variant(choice[1])
        return None

    for draft, section_id in zip(planned, owner):
        graded = draft.action and not draft.extra.get('self_check')
        if graded:
            gap = 0
        elif gap >= WORDS_BETWEEN_ACTIONS * 0.6 and gap + draft.words > WORDS_BETWEEN_ACTIONS:
            item_id = pick(section_id, gap >= 2 * WORDS_BETWEEN_ACTIONS)
            if item_id is not None:
                kp = default_notion(ctx.cid, section_id)
                ctx.use(item_id, kp)
                last_question = ctx.question_of(item_id)
                out[section_id].append(_Draft('question', LABELS['question'], kp, '', None,
                                              {'ref': item_id, 'source_block': 'exercice'}, action=True))
                gap = 0
        if not graded:
            gap += draft.words
        out[section_id].append(draft)
    for section_id, drafts in out.items():
        for draft in list(drafts):
            if draft.kind == 'recap' and not draft.extra['refs']:
                refs = _recap_refs(ctx, set(ctx.used_questions))
                for item_id in refs:
                    ctx.use(item_id, draft.kp)
                if refs:
                    draft.extra['refs'] = refs
                else:
                    drafts.remove(draft)
    return out


# --- cartes.md ------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class DocBlock:
    type: str
    attrs: Mapping[str, str]
    body: str
    steps: tuple[tuple[str, str, int], ...]      # (goal, body, line)
    apres: str | None
    line: int
    grille: tuple[str, ...] = ()                 # :::travail: the criteria of the checklist


@dataclass(frozen=True)
class DocSection:
    id: str                                       # 'S1'
    titre: str
    line: int
    blocks: tuple[DocBlock, ...]


def _attributes(text: str, line: int) -> dict[str, str]:
    attrs: dict[str, str] = {}
    rest = text.strip()
    while rest:
        found = _ATTR_RE.match(rest)
        if found is None:
            raise ContentError(f'attribut mal formé : « {rest} » (forme attendue : nom=valeur ou nom="valeur avec '
                               'espaces")', None, line, code='E020')
        key, raw = found.group(1), found.group(2)
        if key in attrs:
            raise ContentError(f'attribut « {key} » répété', None, line, code='E020')
        attrs[key] = raw[1:-1] if raw.startswith('"') else raw
        rest = rest[found.end():]
        if rest and not rest[0].isspace():
            raise ContentError(f'attribut mal formé près de « {rest} » (sépare les attributs par une espace)',
                               None, line, code='E020')
        rest = rest.lstrip()
    return attrs


def _criteria(text: str, line: int) -> tuple[str, ...]:
    """The criteria of « --- grille --- »: one list of WORK_CRITERIA items, one line each."""
    found = units(text)
    if len(found) != 1 or found[0].kind != 'list' or found[0].ordered:
        raise ContentError('bloc :::travail : après « --- grille --- », une seule liste, un critère par ligne « - … »',
                           None, line, code='E020')
    items = tuple(' '.join(item.split()) for _, item in found[0].items)
    low, high = WORK_CRITERIA
    if not low <= len(items) <= high:
        raise ContentError(f'bloc :::travail : {len(items)} critère(s) dans la grille, attendu {low} à {high}', None, line,
                           code='E020')
    for item in items:
        if not item or len(item) > WORK_CRITERION_CHARS:
            raise ContentError(f'bloc :::travail : critère vide ou trop long (« {item[:40]} … », '
                               f'{WORK_CRITERION_CHARS} caractères au plus)', None, line, code='E020')
    if len({item.casefold() for item in items}) < len(items):
        raise ContentError('bloc :::travail : deux critères identiques', None, line, code='E020')
    return items


def _split_block(block_type: str, lines: Sequence[tuple[int, str]], opened: int
                 ) -> tuple[str, tuple, str | None, tuple[str, ...]]:
    """(body, steps, apres, criteria) of a block from its lines, separators read outside code fences."""
    segments: list[tuple[str, str | None, int, list[tuple[int, str]]]] = [('body', None, opened, [])]
    fence: tuple[str, int] | None = None
    for number, text in lines:
        if fence is not None:
            if content._fence_closes(text, fence[0], fence[1]):
                fence = None
            segments[-1][3].append((number, text))
            continue
        opened_fence = content._fence_open(text)
        if opened_fence is not None:
            fence = (opened_fence[0], opened_fence[1])
            segments[-1][3].append((number, text))
            continue
        stripped = text.strip()
        if _APRES_RE.match(stripped):
            if any(kind == 'apres' for kind, _, _, _ in segments):
                raise ContentError(f'bloc :::{block_type} : une seule ligne « --- apres --- »', None, number,
                                   code='E020')
            segments.append(('apres', None, number, []))
            continue
        if _GRILLE_RE.match(stripped):
            if block_type != 'travail':
                raise ContentError(f'bloc :::{block_type} : « --- grille --- » est réservé au bloc travail', None, number,
                                   code='E020')
            if len(segments) > 1:
                raise ContentError('bloc :::travail : une seule grille, entre la consigne et « --- apres --- »', None,
                                   number, code='E020')
            segments.append(('grille', None, number, []))
            continue
        step = _ETAPE_RE.match(stripped)
        if step is not None:
            if block_type not in _STEP_BLOCKS:
                raise ContentError(f'bloc :::{block_type} : les étapes « --- etape but="…" --- » sont réservées aux '
                                   f'blocs {", ".join(_STEP_BLOCKS)}', None, number, code='E020')
            if any(kind == 'apres' for kind, _, _, _ in segments):
                raise ContentError(f'bloc :::{block_type} : une étape après « --- apres --- » (les étapes viennent '
                                   'avant)', None, number, code='E020')
            if not step.group('but').strip():
                raise ContentError('étape sans but : « --- etape but="Parenthèses" --- »', None, number, code='E020')
            segments.append(('etape', step.group('but').strip(), number, []))
            continue
        if _SEPARATOR_RE.match(stripped) and stripped.startswith('--- '):
            raise ContentError(f'séparateur inconnu « {stripped} » (admis : « --- apres --- », '
                               '« --- etape but="…" --- », « --- grille --- »)', None, number, code='E020')
        segments[-1][3].append((number, text))
    body = content._strip_blank(segments[0][3])[0]
    steps = []
    apres = None
    criteria: tuple[str, ...] = ()
    for kind, goal, number, chunk in segments[1:]:
        text = content._strip_blank(chunk)[0]
        if kind == 'etape':
            if not text:
                raise ContentError(f'étape « {goal} » vide', None, number, code='E020')
            steps.append((goal or '', text, number))
        elif kind == 'grille':
            criteria = _criteria(text, number)
        else:
            apres = text
    return body, tuple(steps), apres, criteria


def parse_cartes(text: str) -> list[DocSection]:
    """Read cartes.md (V2.md §3.3): sections « ## Titre {#Sn} » and blocks « :::type attr=valeur … ::: »,
    never nested, nothing outside a block. Raise ContentError (E020) with the line."""
    lines = text.split('\n')
    sections: list[tuple[str, str, int, list[DocBlock]]] = []
    block: dict[str, Any] | None = None
    fence: tuple[str, int, int] | None = None
    for number, line in enumerate(lines, 1):
        if block is not None and fence is not None:
            block['lines'].append((number, line))
            if content._fence_closes(line, fence[0], fence[1]):
                fence = None
            continue
        if block is not None:
            opened_fence = content._fence_open(line)
            if opened_fence is not None:
                fence = (opened_fence[0], opened_fence[1], number)
                block['lines'].append((number, line))
                continue
        if line.startswith('#'):
            if block is not None:
                raise ContentError(f'titre « {line.strip()} » dans le bloc :::{block["type"]} ouvert ligne '
                                   f'{block["line"]} : ferme le bloc par « ::: »', None, number, code='E020')
            found = content._match_section(line)
            if found is None or not content._HEADING_RE.match(line) or not line.startswith('## '):
                raise ContentError('titre mal formé : seules les lignes « ## Titre {#S1} » ouvrent une section',
                                   None, number, code='E020')
            titre, sid = found[0].strip(), found[1]
            if not _SECTION_RE.match(sid):
                raise ContentError(f'identifiant de section « {sid} » : attendu S1, S2, … (ceux de lecon.md)', None,
                                   number, code='E020')
            if any(existing == sid for existing, _, _, _ in sections):
                raise ContentError(f'section {sid} répétée', None, number, code='E020')
            if sections and int(sid[1:]) <= int(sections[-1][0][1:]):
                raise ContentError(f'section {sid} après {sections[-1][0]} : les sections suivent l\'ordre de '
                                   'lecon.md', None, number, code='E020')
            sections.append((sid, titre, number, []))
            continue
        if line.startswith(':::'):
            if content._CLOSE_RE.match(line):
                if block is None:
                    raise ContentError('« ::: » ferme un bloc qui n\'est pas ouvert', None, number, code='E020')
                body, steps, apres, criteria = _split_block(block['type'], block['lines'], block['line'])
                sections[-1][3].append(DocBlock(block['type'], block['attrs'], body, steps, apres, block['line'],
                                                criteria))
                block = None
                continue
            found = content._OPEN_RE.match(line.rstrip(' '))
            if found is None:
                raise ContentError('ligne « ::: » mal formée : « :::type attr=valeur » ouvre un bloc, « ::: » seul '
                                   'le ferme', None, number, code='E020')
            block_type = found.group('type')
            if block is not None:
                raise ContentError(f'bloc :::{block_type} ouvert alors que le bloc :::{block["type"]} de la ligne '
                                   f'{block["line"]} n\'est pas fermé : les blocs ne s\'imbriquent pas', None, number,
                                   code='E020')
            if not sections:
                raise ContentError('bloc avant la première section : cartes.md commence par « ## Titre {#S1} »',
                                   None, number, code='E020')
            if block_type not in CARD_BLOCKS:
                raise ContentError(f'type de bloc inconnu « {block_type} » ; types admis : '
                                   f'{", ".join(CARD_BLOCKS)}', None, number, code='E020')
            attrs = _attributes(found.group('attrs') or '', number)
            required, optional = CARD_BLOCKS[block_type]
            for key in attrs:
                if key not in required and key not in optional and block_type != 'manipuler':
                    raise ContentError(f'attribut « {key} » inconnu pour le bloc :::{block_type} (admis : '
                                       f'{", ".join(required + optional)})', None, number, code='E020')
            for key in required:
                if not attrs.get(key, '').strip():
                    raise ContentError(f'attribut obligatoire « {key} » absent du bloc :::{block_type}', None, number,
                                       code='E020')
            block = {'type': block_type, 'attrs': attrs, 'lines': [], 'line': number}
            continue
        if block is not None:
            block['lines'].append((number, line))
        elif line.strip():
            raise ContentError('texte hors bloc : dans cartes.md, chaque texte appartient à un bloc :::type … :::',
                               None, number, code='E020')
    if fence is not None:
        raise ContentError(f'bloc de code ouvert ligne {fence[2]} et jamais fermé', None, fence[2], code='E020')
    if block is not None:
        raise ContentError(f'bloc :::{block["type"]} ouvert ligne {block["line"]} et jamais fermé par « ::: »', None,
                           block['line'], code='E020')
    return [DocSection(sid, titre, line, tuple(blocks)) for sid, titre, line, blocks in sections]


def _flag(ctx: _Chapter, block: DocBlock, key: str, default: bool) -> bool:
    raw = block.attrs.get(key)
    if raw is None:
        return default
    if raw not in _YES_NO:
        ctx.problem(f'{key}={raw} : valeurs admises oui, non', block.line, 'E020')
        return default
    return _YES_NO[raw]


def _int_attr(ctx: _Chapter, block: DocBlock, key: str, low: int, high: int) -> int | None:
    raw = block.attrs.get(key)
    if raw is None:
        return None
    if not raw.isdigit() or not low <= int(raw) <= high:
        note = f' (nombre d\'étapes du bloc : {len(block.steps)})' if block.type in _STEP_BLOCKS else ''
        ctx.problem(f'{key}={raw} : un entier de {low} à {high}{note}', block.line, 'E020')
        return None
    return int(raw)


def _check_kp(ctx: _Chapter, kp: str, line: int, declared: set[str]) -> None:
    if kp not in declared:
        where = 'cartes.toml' if ctx.deck is not None else 'cartes.toml (absent)'
        ctx.problem(f'kp « {kp} » : notion non déclarée par une table [[notion]] de {where}', line)


def _check_problem_ref(ctx: _Chapter, block: DocBlock, item_id: str | None) -> None:
    if item_id is None or block.type not in _PROBLEM_BLOCKS:
        return
    item = ctx.card_items().get(item_id)
    if item is None:
        return
    if block.type == 'estompe' and item.type != 'probleme' and programmes.concerned(item.parts[0]):
        if 'parties' in block.attrs:          # the steps, then one program (or its lines, or what it prints)
            ctx.problem(f'bloc :::estompe : « parties » ne sert qu\'avec un problème ; « {block.attrs["ref"]} » est une '
                        'seule question', block.line, 'E020')
        return
    if item.type != 'probleme':
        ctx.problem(f'bloc :::{block.type} : ref « {block.attrs["ref"]} » doit être un problème à parties '
                    f'(type probleme), pas {item.type}', block.line, 'E020')
    elif block.type == 'classer' and any(part.type != 'qcm' for part in item.parts):
        ctx.problem(f'bloc :::classer : chaque partie de « {block.attrs["ref"]} » est un QCM', block.line, 'E020')


def _check_program_ref(ctx: _Chapter, block: DocBlock, item_id: str | None, raw: str) -> bool:
    """True when the question is a program to write; E020 in a block that cannot ask one."""
    item = ctx.card_items().get(item_id) if item_id is not None else None
    if item is None or not item.in_app:
        return False
    if block.type not in PROGRAM_BLOCKS:
        ctx.problem(f'bloc :::{block.type} : « {raw} » est un programme à écrire (type code) ; ces questions vont dans '
                    f'{", ".join(PROGRAM_BLOCKS)}, dans les exercices et dans le quiz', block.line, 'E020')
    return True


def _file_fields(ctx: _Chapter, block: DocBlock, item_id: str | None) -> dict[str, Any]:
    """`fichier` and `corrige` of a :::fichier card. The question a file is checked by is typed: a number the
    student can only have by doing the work, never an option to pick. It is a question of cartes.toml (K…), asked
    by this card alone: an exercise, a review or a recap would ask it without the file."""
    out: dict[str, Any] = {}
    given = ctx.sheet(block.attrs['nom'], block.line, dirty=_flag(ctx, block, 'brut', False))
    if given is not None:
        out['fichier'] = given
    item = ctx.card_items().get(item_id) if item_id is not None else None
    for part in item.parts if item is not None else ():
        if part.type in _NOT_TYPED:
            ctx.problem(f'bloc :::fichier : la question « {block.attrs["ref"]} » se tape (un nombre que seul un travail '
                        f'juste donne), pas de type {part.type}', block.line, 'E020')
            break
    if item is not None and item.question_id not in {own.question_id for own in (ctx.deck.items if ctx.deck else ())}:
        ctx.problem(f'bloc :::fichier : ref={block.attrs["ref"]} doit être une question de cartes.toml (K01, K02…), que '
                    'seule cette carte pose', block.line, 'E020')
    name = block.attrs.get('corrige')
    if name is not None:
        if name == block.attrs['nom']:
            ctx.problem('bloc :::fichier : le corrigé est un autre fichier que celui de départ', block.line, 'E020')
        answer = ctx.sheet(name, block.line)
        if answer is not None:
            out['corrige'] = answer
    return out


def _hand_block(ctx: _Chapter, block: DocBlock, section_id: str, declared: set[str],
                lesson_blocks: Mapping[str, str], sections: set[str]) -> _Draft | None:
    attrs = block.attrs
    kind = block.type
    kp = attrs.get('kp', '')
    if kp:
        _check_kp(ctx, kp, block.line, declared)
    if kind in _BODY_REQUIRED and not block.body.strip():
        ctx.problem(f'bloc :::{kind} vide', block.line, 'E020')
    local_id = attrs.get('id')
    if local_id is not None and not _LOCAL_ID_RE.match(local_id):
        ctx.problem(f'id={local_id} : minuscules, chiffres et tirets', block.line, 'E020')
    extra: dict[str, Any] = {}
    titre = attrs.get('titre') or None
    label = LABELS[kind]
    body = block.body
    if kind == 'recap':
        refs = []
        for raw in (value.strip() for value in attrs['refs'].split(',')):
            if not raw:
                continue
            item_id = ctx.resolve(raw, block.line, fresh=True)
            _check_program_ref(ctx, block, item_id, raw)
            if item_id is not None:
                refs.append(item_id)
                ctx.use(item_id, None)
        if not refs:
            return None
        if not kp:
            kp = next((ctx.kp_by_question[ctx.question_of(ref)] for ref in refs
                       if ctx.question_of(ref) in ctx.kp_by_question), default_notion(ctx.cid, section_id))
        extra['refs'] = refs
        return _Draft('recap', label, kp, body or RECAP_BODY, titre, extra, action=True, local_id=local_id,
                      line=block.line)
    ref = None
    program = False
    if attrs.get('ref'):
        ref = ctx.resolve(attrs['ref'], block.line)
        ctx.use(ref, kp)
        _check_problem_ref(ctx, block, ref)
        program = _check_program_ref(ctx, block, ref, attrs['ref'])
        if ref is not None:
            extra['ref'] = ref
    if kind == 'fichier':
        extra.update(_file_fields(ctx, block, ref))
    if kind == 'travail':
        extra['duree_min'] = _int_attr(ctx, block, 'duree', *WORK_MINUTES) or WORK_MINUTES[0]
        extra['grille_md'] = list(block.grille)
        if 'fichier' in attrs:                         # a model to fill in, or the data of the work
            given = ctx.sheet(attrs['fichier'], block.line)
            if given is not None:
                extra['fichier'] = given
        if not block.grille:
            ctx.problem('bloc :::travail sans grille : après « --- grille --- », 3 à 6 critères « - … » que l\'étudiant '
                        'vérifie lui-même', block.line, 'E020')
    if kind == 'manipuler':
        figure = {key: value for key, value in attrs.items() if key not in ('ref', 'kp', 'confiance', 'titre', 'id')}
        spec, problems = manip.compile_manip(figure)
        for problem in problems:
            ctx.problem(f'bloc :::manipuler : {problem}', block.line, 'E020')
        if spec is not None:
            extra['manip'] = spec
    if kind in ('mission', 'predire', 'manipuler', 'piege', 'carte', 'fichier'):
        default = kind == 'mission'
        if 'confiance' in attrs or default:
            extra['confiance'] = _flag(ctx, block, 'confiance', default)
    if block.apres:
        extra['apres_md'] = block.apres
    if block.steps:
        extra['steps'] = [{'but': goal, 'body_md': text} for goal, text, _ in block.steps]
    if kind in _STEP_BLOCKS and not block.steps:
        ctx.problem(f'bloc :::{kind} sans étape « --- etape but="…" --- »', block.line, 'E020')
    if kind == 'mission':
        if block.apres and _ANNONCE_RE.search(block.apres):
            ctx.problem('mission : « --- apres --- » est lu à la fin du chapitre, après la solution ; écris ce que la mission '
                        'apprend, pas une annonce (« garde ta réponse », « à la fin du chapitre »)', block.line, 'E020')
        retour = attrs.get('retour')
        if retour is not None and retour not in sections:
            ctx.problem(f'retour={retour} : section absente de lecon.md', block.line)
    if kind == 'carte':
        lire = attrs.get('lire')
        if lire is not None:
            if lire not in lesson_blocks:
                ctx.problem(f'lire={lire} : aucun bloc id={lire} dans lecon.md', block.line)
            else:
                extra['source_block'] = lire
                if lesson_blocks[lire] in _LIRE_LABELS:
                    label = LABELS[lesson_blocks[lire]]
        if program:
            label = LABELS['code']              # even with lire=: what he does there comes first
        elif lire is None and ref is not None and (is_id('checkpoint', ref) or any(sign in (titre or '') for sign in YOUR_TURN)):
            label = LABELS['question']          # nothing is explained there: the card is its question
    if kind == 'exemple':
        why = _int_attr(ctx, block, 'pourquoi_apres', 1, max(len(block.steps), 1))
        if why is not None:
            if ref is None:
                ctx.problem('pourquoi_apres sans ref : la question « pourquoi » est la ref du bloc', block.line, 'E020')
            extra['why_after'] = why
        extra['self_check'] = ref is None
    if kind == 'estompe':
        key = 'montrer' if 'montrer' in attrs else 'show'
        shown = _int_attr(ctx, block, key, 0, len(block.steps))
        extra['show_steps'] = shown if shown is not None else len(block.steps)
        if attrs.get('parties') and ref is not None:
            # parties=b: only these parts are asked; the others are answered by the steps already shown,
            # so asking them would count a copied value as a success.
            wanted = [name.strip() for name in attrs['parties'].split(',') if name.strip()]
            item = ctx.card_items().get(ref)
            known = [part.id for part in item.parts] if item is not None else []
            unknown = [name for name in wanted if name not in known]
            if unknown or not wanted or len(wanted) >= len(known):
                ctx.problem(f'parties={attrs["parties"]} : parties de {ref} admises {", ".join(known) or "aucune"} '
                            '(au moins une partie laissée de côté)', block.line)
            else:
                extra['parts'] = wanted
    if kind == 'pont':
        domaine = attrs['domaine']
        if domaine not in _DOMAINES:
            ctx.problem(f'domaine={domaine} : valeurs admises {", ".join(_DOMAINES)}', block.line, 'E020')
        else:
            extra['domaine'] = _DOMAINES[domaine]
    if kind == 'serie' and attrs.get('sinon'):
        extra['sinon'] = attrs['sinon']            # local id, resolved once every card has its id
    if kind == 'python':
        try:
            code, sortie = content.split_python_block(block.body)
        except ContentError as error:
            ctx.problem(error.message, block.line + error.line if error.line else block.line, 'E020')
            code, sortie = block.body, None
        body = ''
        extra.update({'domaine': 'info', 'code': code, 'sortie': sortie})
        if sortie is not None and titre is None:
            titre = PREDICT_TITLE
    if attrs.get('figure'):
        url = ctx.figure_url(attrs['figure'], block.line)
        if url is not None:
            extra['figure'] = url
    card_kind = {'carte': 'explication'}.get(kind, kind)
    action = ref is not None or (kind == 'python' and extra.get('sortie') is not None)
    return _Draft(card_kind, label, kp, body, titre, extra, action=action, local_id=local_id, line=block.line)


def _flattery(ctx: _Chapter, sections: Sequence[DocSection]) -> None:
    from academy.tools import validate        # late import: validate imports this module
    for section in sections:
        for block in section.blocks:
            if not block.apres:
                continue
            for _offset, word in validate.flattery_hits(block.apres):
                ctx.problem(f'« {word} » dans un retour de carte : un retour énonce des faits, sans éloge', block.line,
                            'C190')


# --- Chapters ------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class ChapterCards:
    hand_written: bool
    notions: tuple[dict[str, str], ...]
    mission: dict[str, Any] | None
    mission_retour_section: str | None
    sections: tuple[dict[str, Any], ...]          # {'id': 'S1', 'titre': …, 'cards': [Card, …]}
    kp_by_question: Mapping[str, str]             # authored question id -> notion id
    edition: int = 0                              # 0: converted; else `edition` of cartes.toml (1 by default)
    files: Mapping[str, str] = field(default_factory=dict)      # C<n>/fichiers/ name -> path in the compiled content
    file_questions: frozenset[str] = frozenset()  # questions of the :::fichier cards: never asked without the file

    @property
    def cards(self) -> list[dict[str, Any]]:
        out = [self.mission] if self.mission is not None else []
        return out + [card for section in self.sections for card in section['cards']]


def _apply_declared(ctx: _Chapter) -> None:
    """`questions = [...]` of the [[notion]] tables: each listed question belongs to that notion (its review
    pool, the notion a quiz answer counts for). A question listed twice, or listed for a notion while a card
    asks it for another declared notion, is a problem (E012); a converted section's own notion yields."""
    if ctx.deck is None:
        return
    declared: dict[str, str] = {}
    names = {notion.id for notion in ctx.deck.notions}
    for notion in ctx.deck.notions:
        for raw in notion.questions:
            question = ctx.declared_question(raw)
            if question is None:
                continue
            if question in declared and declared[question] != notion.id:
                ctx.problem(f'question « {raw} » déclarée pour deux notions ({declared[question]} et {notion.id})',
                            0, name=CARD_FILE)
                continue
            used = ctx.kp_by_question.get(question)
            if used is not None and used != notion.id and used in names:     # a section notion yields
                ctx.problem(f'question « {raw} » déclarée pour la notion {notion.id} alors qu\'une carte la pose '
                            f'pour {used}', 0, name=CARD_FILE)
                continue
            declared[question] = notion.id
    ctx.kp_by_question.update(declared)


def _number(ctx: _Chapter, section_id: str, drafts: Sequence[_Draft]) -> list[tuple[str, _Draft]]:
    return [(f'{ctx.cid}.{section_id}.c{index:02d}', draft) for index, draft in enumerate(drafts, 1)]


def _compile(ctx: _Chapter, doc: Sequence[DocSection] | None) -> ChapterCards:
    lesson = ctx.chapter.lesson
    assert lesson is not None
    lesson_sections = {section.id.rsplit('.', 1)[1]: section for section in lesson.sections}
    hand = {section.id: section for section in doc} if doc is not None else {}
    declared = {notion.id for notion in ctx.deck.notions} if ctx.deck is not None else set()
    lesson_blocks = {block.attrs['id']: block.type for section in lesson.sections for block in section.blocks
                     if block.attrs.get('id') and block.type in ('definition', 'propriete')}
    for sid, section in hand.items():
        if sid not in lesson_sections:
            ctx.problem(f'section {sid} absente de lecon.md (les sections de cartes.md reprennent ses identifiants)',
                        section.line, 'E020')
    numbered: dict[str, list[tuple[str, _Draft]]] = {}
    mission: tuple[str, _Draft] | None = None
    mission_retour: str | None = None
    for sid in lesson_sections:
        if sid in hand:
            drafts = []
            for block in hand[sid].blocks:
                draft = _hand_block(ctx, block, sid, declared, lesson_blocks, set(lesson_sections))
                if draft is not None:
                    drafts.append(draft)
            numbered[sid] = _number(ctx, sid, drafts)
    auto_ids = [sid for sid in lesson_sections if sid not in hand]
    auto = _auto_sections(ctx, [lesson_sections[sid] for sid in auto_ids]) if auto_ids else {}
    file_questions = frozenset(ctx.question_of(draft.extra['ref']) for entries in numbered.values() for _, draft in entries
                               if draft.kind == 'fichier' and draft.extra.get('ref'))
    for entries in numbered.values():
        for _card_id, draft in entries:
            asked = [ref for ref in (draft.extra.get('ref'), *(draft.extra.get('refs') or ())) if ref]
            for question in sorted({ctx.question_of(ref) for ref in asked} & file_questions):
                if draft.kind != 'fichier':
                    ctx.problem(f'la question « {question.rsplit(".", 1)[1]} » se résout avec un fichier : seule sa carte '
                                ':::fichier la pose', draft.line, 'E020')
    for sid, section in lesson_sections.items():
        if sid in hand:
            for card_id, draft in list(numbered[sid]):
                if draft.kind == 'mission':
                    if mission is not None:
                        ctx.problem('un seul bloc :::mission par chapitre', draft.line, 'E020')
                        continue
                    mission = (card_id, draft)
                    block = next(block for block in hand[sid].blocks if block.line == draft.line)
                    mission_retour = block.attrs.get('retour') or list(lesson_sections)[-1]
            numbered[sid] = [(card_id, draft) for card_id, draft in numbered[sid] if draft.kind != 'mission']
        else:
            numbered[sid] = _number(ctx, sid, auto.get(f'{ctx.cid}.{sid}', []))
    local = {draft.local_id: card_id for entries in numbered.values() for card_id, draft in entries if draft.local_id}
    if mission is not None and mission[1].local_id:
        local[mission[1].local_id] = mission[0]
    targets: set[str] = set()
    for entries in numbered.values():
        for _card_id, draft in entries:
            target = draft.extra.get('sinon')
            if target is None:
                continue
            if target not in local:
                ctx.problem(f'sinon={target} : aucune carte id={target} dans cartes.md', draft.line)
                draft.extra.pop('sinon')
            else:
                draft.extra['sinon'] = local[target]
                targets.add(local[target])
    if doc is not None:
        _flattery(ctx, doc)
    ctx.unused_files()
    _apply_declared(ctx)
    sections_out = []
    used_defaults: dict[str, str] = {}
    for sid, section in lesson_sections.items():
        cards = []
        for card_id, draft in numbered[sid]:
            if card_id in targets:
                draft.extra['only_if_error'] = True
            if draft.kp and draft.kp not in declared:
                used_defaults.setdefault(draft.kp, sid)
            cards.append(_card_dict(card_id, draft))
        sections_out.append({'id': sid, 'titre': section.titre, 'cards': cards})
    notions = [{'id': notion.id, 'titre': notion.titre, 'competence': notion.competence}
               for notion in (ctx.deck.notions if ctx.deck is not None else ())]
    for kp, sid in used_defaults.items():
        if kp == default_notion(ctx.cid, sid):
            section = lesson_sections[sid]
            notions.append({'id': kp, 'titre': section.titre, 'competence': section_competence(ctx, section)})
    return ChapterCards(hand_written=doc is not None, notions=tuple(notions),
                        mission=_card_dict(*mission) if mission is not None else None,
                        mission_retour_section=mission_retour, sections=tuple(sections_out),
                        kp_by_question=dict(ctx.kp_by_question), edition=_edition(ctx, doc is not None),
                        files={name: file['chemin'] for name, file in sorted(ctx.cited_files.items()) if file},
                        file_questions=file_questions)


def _edition(ctx: _Chapter, hand_written: bool) -> int:
    """The edition of the chapter's cards, written in every card event of the app: cards rewritten under the
    same ids are new cards (V2.md §3.3). 0 for a converted chapter, `edition = n` of cartes.toml otherwise."""
    declared = ctx.deck.edition if ctx.deck is not None else None
    if not hand_written:
        if declared is not None:
            ctx.problem(f'edition = {declared} sans {CARDS_MD} : un chapitre converti automatiquement a l\'édition 0',
                        0, name=CARD_FILE)
        return 0
    return declared if declared is not None else 1


def cartes_path(curriculum: Curriculum, chapter: Chapter) -> Path:
    module_id = chapter.module_id
    return Path(curriculum.root) / 'modules' / module_id / f'C{chapter.id.rsplit(".C", 1)[1]}' / CARDS_MD


def _read_doc(ctx: _Chapter, path: Path) -> list[DocSection] | None:
    rel = f'{ctx.rel_dir}/{CARDS_MD}'
    try:
        text = content.read_content_text(path, rel)
        return parse_cartes(text)
    except ContentError as error:
        ctx.problems.append(error.at(rel))
        return None


def _build(curriculum: Curriculum, chapter: Chapter,
           text: str | None = None) -> tuple[ChapterCards | None, list[ContentError]]:
    if chapter.lesson is None:
        return None, []
    ctx = _chapter_context(curriculum, chapter)
    if text is not None:
        try:
            doc: list[DocSection] | None = parse_cartes(text)
        except ContentError as error:
            return None, [error.at(f'{ctx.rel_dir}/{CARDS_MD}')]
    else:
        path = cartes_path(curriculum, chapter)
        doc = _read_doc(ctx, path) if path.is_file() else None
        if path.is_file() and doc is None:
            return None, ctx.problems
    try:
        result = _compile(ctx, doc)
    except ContentError as error:
        ctx.problems.append(error.at(f'{ctx.rel_dir}/lecon.md'))
        return None, ctx.problems
    return result, ctx.problems


def compile_chapter(curriculum: Curriculum, chapter: Chapter,
                    text: str | None = None) -> tuple[ChapterCards | None, list[ContentError]]:
    """(cards, problems) of a chapter in one pass; cards is None without a lesson or on a grammar error.
    `text` replaces the chapter's cartes.md (an editor preview, the tests)."""
    return _build(curriculum, chapter, text)


def chapter_problems(curriculum: Curriculum, chapter: Chapter) -> list[ContentError]:
    """Problems of the cards of a chapter (cartes.md grammar, refs, notions, figures, feedback words)."""
    return _build(curriculum, chapter)[1]


def build_chapter(curriculum: Curriculum, chapter: Chapter) -> ChapterCards:
    """Cards of a chapter that has a lesson: cartes.md when it exists (sections it lacks are converted),
    the automatic conversion of lecon.md otherwise. Raise CardsError on any problem."""
    result, problems = _build(curriculum, chapter)
    if problems:
        raise CardsError(problems)
    if result is None:
        raise ValueError(f'{chapter.id} : pas de leçon')
    return result
