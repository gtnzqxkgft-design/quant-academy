from __future__ import annotations

# Compiler and checker of the languages (docs/quant_academy/LANGUES.md): academy/content/langues/<code>/ -> the JSON
# files of the app (types: app/src/content/langues.ts) and one bundle of sounds by week.
#
#     python3 -m academy.tools.langues [--racine DOSSIER] [--out DOSSIER]        (without --out: checks only)
#
# Read:                                               Written:
#   langue.toml     name, voices A and B, cases         langues/index.json              every language, its days, its sources
#   sources.toml    licence and authors of each file    langues/<code>/S<n>.json        one week: days, cards, words, sounds
#   mots.tsv, phrases.tsv, dialogues.tsv, paires.tsv    sons/<code>/S<n>.<hash>.bin     the .m4a of the week, end to end
#   prix.tsv (optional)
#   S<n>/cartes.md, S<n>/cartes.toml
#   S<n>/sons/sons.tsv and its .m4a
#
# A language with data but no S<n>/cartes.md publishes no lesson. Its fiche.toml, if there is one, holds its place in the app:
# « a_venir » in index.json, what the course will be and that it is not written yet. A published language needs none.
#
# export_web.py calls compile_langues() and refuses the whole export when it fails. Problems are ContentError with one code by family: L001 file or column, L002 data, L003
# grammar of cartes.md and cartes.toml, L004 sound, L005 licence, L006 sentence to have reviewed first, L007 text shown.
# The Markdown fields end in `_md`, as everywhere: app/scripts/render-content.mjs adds their `_html`.

import argparse
import hashlib
import json
import math
import re
import struct
import sys
import unicodedata
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any

from academy import paths
from academy.engine import content, grading, rules
from academy.engine.content import ContentError
from academy.engine.model import CARD_USAGE, Choice, Item, Part
from academy.tools import cards as cards_mod
from academy.tools import illustrations
from academy.tools.web_schema import item_to_json

LANGUES_DIR = 'langues'                     # source folder and folder of the compiled JSON
SONS_DIR = 'sons'                           # folder of the bundles, and of the .m4a of a week in the source
INDEX = f'{LANGUES_DIR}/index.json'
MOTS, PHRASES, DIALOGUES, PAIRES = 'mots.tsv', 'phrases.tsv', 'dialogues.tsv', 'paires.tsv'
PRIX = 'prix.tsv'                           # optional: the prices a student hears and types in figures
SONS_TSV = 'sons.tsv'
FICHE = 'fiche.toml'                        # the place of a language whose course is not written
BUNDLE_TYPE = 'audio/mp4'
HASH_CHARS = 8                              # in the name of a bundle, like the spreadsheet files
PRINT_CHARS = 16                            # fingerprint, as in fichiers.json

# Columns of each table: (required, in the order of the source; optional).
COLUMNS: Mapping[str, tuple[tuple[str, ...], tuple[str, ...]]] = {
    MOTS: (('mot', 'pinyin', 'francais', 'jour', 'semaine', 'sens', 'voix', 'theme'), ()),
    PHRASES: (('n', 'jour', 'semaine', 'chinois', 'pinyin', 'francais', 'role', 'theme', 'attestation', 'relu_le'), ()),
    DIALOGUES: (('jour', 'genre', 'titre', 'rang', 'role', 'chinois', 'pinyin', 'francais', 'relu_le'), ()),
    PAIRES: (('contraste', 'mot_1', 'pinyin_1', 'mot_2', 'pinyin_2', 'fichier_audio_1', 'fichier_audio_2', 'jour'),
             ('francais_1', 'francais_2')),
    PRIX: (('valeur', 'chinois', 'pinyin', 'jour'), ()),
    SONS_TSV: (('cle', 'fichier', 'genre', 'chinois', 'pinyin', 'voix', 'auteur', 'licence', 'source', 'relu_le',
                'retouches'), ('francais', 'ecart')),
}
NOT_REVIEWED = 'non relu'
DAYS = 7                                    # in a week: week n holds the days 7n - 6 to 7n
_QUOTABLE = ('mots', 'phrases', 'dialogues', 'paires', 'prix')  # what a later week may quote and copy

# Sentences and dialogues about allergy, health and emergencies: never published unless reviewed or attested.
SENSITIVE_PHRASES = frozenset({*range(73, 77), *range(96, 103), 105, 106})
SENSITIVE_DIALOGUES = frozenset({29, 30, 36, 37})

# Sounds: genre (« réplique » in sons.tsv, without its accent here) -> letter of its key.
GENRES: Mapping[str, str] = {'mot': 'm', 'phrase': 'p', 'replique': 'd', 'fragment': 'f', 'forme': 'r', 'syllabe': 's',
                             'paire': 'o', 'prix': 'prix.'}                  # zh.prix.<value>, and .2 for a second voice
ALONE = ('mot', 'forme', 'syllabe', 'paire')          # a word alone: never a synthetic voice (its tone 2 does not rise)
VOICES: Mapping[str, str] = {'voix réelle': 'reelle', 'voix de synthèse': 'synthese'}
MAX_SOUND_KB = 80
SOUND_MS = (150, 15_000)
MAX_GAP = 0.5                                # semitones between a sound of a pair and its version of equal length

MOMENTS: Mapping[str, str] = {'seance': 'Séance', 'matin': 'Matin', 'midi': 'Midi', 'soir': 'Soir'}
STEPS: Mapping[str, str] = {'reviser': 'Réviser', 'ecouter': 'Écouter', 'repeter': 'Répéter', 'essayer': 'Essayer',
                            'comprendre': 'Comprendre', 'parler': 'Parler', 'personne': 'Avec une personne',
                            'depart': 'Point de départ'}
_STEP_NAMES = {'point de depart': 'depart', 'avec une personne': 'personne', **{step: step for step in STEPS}}
# « Jour court »: the steps kept, each at its own length. The listening, the middle of the day (the dialogue of the day before)
# and the time with a person are left out.
SHORT_DAY = frozenset({'reviser', 'essayer', 'comprendre', 'repeter', 'parler'})
STEP_MINUTES = (1, 60)
DAY_MINUTES = 120

# cartes.md blocks: type -> (required attributes, optional attributes).
BLOCKS: Mapping[str, tuple[tuple[str, ...], tuple[str, ...]]] = {
    'carte': ((), ('titre', 'montre')),
    'ecouter': ((), ('ref', 'paires', 'tons', 'prix', 'ecoutes', 'titre', 'texte')),
    'predire': (('ref',), ('titre', 'texte')),
    'repeter': (('montre',), ('fois', 'titre')),
    'dialogue': (('ref', 'passes'), ('titre',)),
    'dire': ((), ('phrases', 'dialogue', 'role', 'libre', 'prises', 'minutes', 'titre')),
    'recap': (('refs',), ('titre', 'texte')),
}
LATER = ('tracer', 'classer', 'memo', 'mission', 'serie', 'piege', 'travail', 'montrer')      # their place, not their code
LABELS: Mapping[str, str] = {'carte': 'EXPLICATION', 'ecouter': 'ÉCOUTE', 'predire': 'PRÉDICTION', 'repeter': 'RÉPÈTE',
                             'dialogue': 'DIALOGUE', 'dire': 'À VOIX HAUTE', 'recap': 'RÉCAP'}
PASSES: Mapping[str, str] = {'ecoute': 'écouter sans texte', 'replique': 'réplique par réplique, en imitant',
                             'A': 'rôle A', 'B': 'rôle B', 'ensemble': 'en même temps que la voix', 'seul': 'seul, sans son'}
TONES: Mapping[int, str] = {1: 'Elle tient', 2: 'Elle monte', 3: 'Elle reste en bas', 4: 'Elle tombe'}
CARD_WORDS = 60
LISTENS = (4, 60)
PRICE_LISTENS = (4, 30)
PRICE_VALUES = (1, 9999)
PRICES_MIN = 6                               # fewer, and the answers of a series are guessed
CRITERIA = (2, 5)
CRITERION_CHARS = 120
CHOICES = (2, 4)

HAN = r'\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff'
_HAN_RE = re.compile(f'[{HAN}]')
_WORD_RE = re.compile("[^\\W_](?:[^\\W_]|[\u064b-\u0652\u0670]|['’](?=[^\\W_]))*")
# Letters of the pinyin that French never uses (é, è, à, ù, ü are left out).
_PINYIN_ONLY_RE = re.compile('[āáǎēěīíǐìōóǒòūúǔǖǘǚǜ]', re.I)
_TONE_MARKS = {'\u0304': 1, '\u0301': 2, '\u030c': 3, '\u0300': 4}
_NUCLEUS_RE = re.compile('[aeiouü]+')
_EMOJI_RE = re.compile('[\U0001f000-\U0001faff\u2600-\u27bf\u2b00-\u2bff\ufe0f]')
_LEVEL_RE = re.compile(r'(?<!\w)(?:[ABC][12]|HSK)(?!\w)')
_CODE_RE = re.compile(r'[a-z]{2}\Z')
_WEEK_RE = re.compile(r'S([1-9][0-9]?)\Z')
_DAY_ID_RE = re.compile(r'J([1-9][0-9]?)\Z')
_DAY_TITLE_RE = re.compile(r'Jour ([0-9]+)\. +(\S.*)\Z')
_STEP_RE = re.compile(r'### +(?P<moment>[^:]+?) *: *(?P<step>[^,]+?) *, *(?P<minutes>[0-9]+) min\Z')
_QUESTION_ID_RE = re.compile(r'K[0-9]{2}\Z')
_FILE_RE = re.compile(r'[a-z0-9][a-z0-9_-]*\.m4a\Z')
# The writing of each language that is not in our alphabet: a learner needs its reading beside it (`lecture`: pinyin, kana, transliteration).
_WRITING = {'zh': _HAN_RE, 'ja': re.compile(f'[{HAN}\\u3040-\\u30ff々]'), 'ru': re.compile('[\\u0400-\\u04ff]'), 'ar': re.compile('[\\u0600-\\u06ff]')}
_ALIASES = {'texte': 'chinois', 'lecture': 'pinyin'}             # the names of these two columns for every other language
_BLANK_ZH = '……'
_BLANK = '…'


class LanguesError(Exception):
    """The languages cannot be compiled; .problems lists every reason (French lines)."""

    def __init__(self, problems: Sequence[str]) -> None:
        super().__init__('\n'.join(problems))
        self.problems = tuple(problems)


# --- Small readers -------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Row:
    line: int
    cells: Mapping[str, str]

    def __getitem__(self, name: str) -> str:
        return self.cells.get(name, '')


def french(text: str) -> str:
    """No line break before « ? », « ! », « : » or « ; »: the app shows these cells as they are."""
    return re.sub(r'[ \u00a0]+(?=[?!:;])', '\u202f', text)


def read_table(path: Path, rel: str) -> list[Row]:
    """The rows of a .tsv: tabs between the columns, UTF-8 without BOM, Unix newlines, no quotes."""
    required, optional = COLUMNS[path.name]
    try:
        raw = path.read_bytes()
    except OSError:
        raise ContentError('fichier absent', rel, code='L001') from None
    try:
        text = raw.decode('utf-8')
    except UnicodeDecodeError:
        raise ContentError('le fichier n\'est pas en UTF-8', rel, code='L001') from None
    if text.startswith('\ufeff') or '\r' in text:
        raise ContentError('enregistre-le en UTF-8 sans BOM, avec des fins de ligne Unix', rel, 1, code='L001')
    lines = text.split('\n')
    header = [_ALIASES.get(name, name) for name in lines[0].split('\t')]
    missing = [name for name in required if name not in header]
    unknown = [name for name in header if name not in required + optional]
    if missing or unknown or len(set(header)) < len(header):
        said = (f'colonne(s) absente(s) : {", ".join(missing)}' if missing
                else f'colonne(s) inconnue(s) : {", ".join(unknown)}' if unknown else 'une colonne est en double')
        raise ContentError(f'{said} ; attendu, séparées par des tabulations : {", ".join(required)}'
                           + (f' (facultatives : {", ".join(optional)})' if optional else ''), rel, 1, code='L001')
    rows = []
    for number, line in enumerate(lines[1:], 2):
        if not line.strip():
            continue
        cells = [unicodedata.normalize('NFC', cell.strip()) for cell in line.split('\t')]
        if len(cells) > len(header):
            raise ContentError(f'{len(cells)} cellules pour {len(header)} colonnes', rel, number, code='L001')
        cells += [''] * (len(header) - len(cells))
        cells = [french(cell) if column.startswith(('francais', 'titre')) else cell
                 for column, cell in zip(header, cells, strict=True)]
        rows.append(Row(number, dict(zip(header, cells, strict=True))))
    return rows


def _boxes(raw: bytes, start: int, stop: int) -> Iterator[tuple[bytes, int, int]]:
    """(type, start and end of the content) of each box of an MP4 file between two offsets."""
    while start + 8 <= stop:
        size, name = struct.unpack('>I4s', raw[start:start + 8])
        head = 8
        if size == 1 and start + 16 <= stop:
            size, head = struct.unpack('>Q', raw[start + 8:start + 16])[0], 16
        elif size == 0:
            size = stop - start
        if size < head or start + size > stop:
            raise ValueError('il est coupé ou abîmé')
        yield name, start + head, start + size
        start += size


def audio_info(raw: bytes) -> tuple[int, int]:
    """(duration in ms, channels) of an .m4a holding one AAC track; ValueError (French) for anything else."""
    if raw[4:8] != b'ftyp':
        raise ValueError('ce n\'est pas un fichier .m4a')
    top = {name: (start, stop) for name, start, stop in _boxes(raw, 0, len(raw))}
    if b'moov' not in top or b'mdat' not in top:
        raise ValueError('il est coupé ou abîmé')
    duration = 0
    channels = 0
    tracks = 0

    def walk(start: int, stop: int) -> None:
        nonlocal duration, channels, tracks
        for name, begin, end in _boxes(raw, start, stop):
            if name == b'mvhd':
                scale, length = (struct.unpack('>IQ', raw[begin + 20:begin + 32]) if raw[begin] == 1
                                 else struct.unpack('>II', raw[begin + 12:begin + 20]))
                duration = round(1000 * length / scale) if scale else 0
            elif name in (b'trak', b'mdia', b'minf', b'stbl', b'udta', b'ilst'):
                tracks += name == b'trak'
                walk(begin, end)
            elif name == b'meta':
                walk(begin + 4, end)
            elif name == b'stsd':
                if raw[begin + 12:begin + 16] != b'mp4a':
                    raise ValueError('le son n\'est pas en AAC')
                channels = struct.unpack('>H', raw[begin + 32:begin + 34])[0]
            elif name[:1] == b'\xa9' and name != b'\xa9too':
                raise ValueError('il porte une étiquette (titre, auteur, lieu ou date) : retire-la avec '
                                 '« ffmpeg -map_metadata -1 »')

    try:
        walk(*top[b'moov'])
    except (struct.error, IndexError):
        raise ValueError('il est coupé ou abîmé') from None
    if tracks != 1 or not channels:
        raise ValueError('il faut une seule piste, de son')
    return duration, channels


# --- Chinese and pinyin ----------------------------------------------------------------------------------------

def han(text: str) -> str:
    """Only the characters: what is said, whatever the punctuation."""
    return ''.join(_HAN_RE.findall(text))


def tone_of(pinyin: str) -> int:
    """Tone of the first marked syllable, 0 for a light one."""
    return next((_TONE_MARKS[mark] for mark in unicodedata.normalize('NFD', pinyin) if mark in _TONE_MARKS), 0)


def _bare(pinyin: str) -> str:
    """Lower case, without tone marks; ü is kept."""
    text = unicodedata.normalize('NFD', pinyin.lower())
    return unicodedata.normalize('NFC', ''.join(char for char in text if char not in _TONE_MARKS))


def syllables(pinyin: str) -> int:
    """How many syllables a pinyin text has (groups of vowels)."""
    return len(_NUCLEUS_RE.findall(_bare(pinyin)))


def numbered(pinyin: str) -> str:
    """'mǎi' -> 'mai3', 'shuǐjiǎo' -> 'shuijiao33', 'nǚ' -> 'nv3': ASCII name of a word, for the identifiers."""
    marks = [_TONE_MARKS[mark] for mark in unicodedata.normalize('NFD', pinyin) if mark in _TONE_MARKS]
    marks += [0] * (syllables(pinyin) - len(marks))
    return re.sub('[^a-z]', '', _bare(pinyin).replace('ü', 'v')) + ''.join(map(str, marks))


def _slug(text: str) -> str:
    """ASCII name of a word of any other language, for the identifiers."""
    return re.sub('[^a-z0-9]', '', unicodedata.normalize('NFKD', text.casefold()).encode('ascii', 'ignore').decode())


def _word_key(word: str) -> str:
    """A word inside a key: a key has no space, and « to push back on » is one word to learn."""
    return re.sub(r'\s+', '_', word)


def segment(text: str, known: Sequence[str], writing: re.Pattern[str] = _HAN_RE) -> list[str]:
    """The characters of `text` that no known word covers, in order (the cut that leaves the fewest)."""
    out: list[str] = []
    words = sorted({word for word in known if word}, key=len, reverse=True)
    for run in re.findall(f'(?:{writing.pattern})+', text):
        best: list[tuple[int, tuple[str, ...]]] = [(0, ())]
        for index in range(1, len(run) + 1):
            left = (best[index - 1][0] + 1, (*best[index - 1][1], run[index - 1]))
            for word in words:
                if len(word) <= index and run.startswith(word, index - len(word)) and best[index - len(word)][0] < left[0]:
                    left = best[index - len(word)]
            best.append(left)
        out += best[-1][1]
    return out


def words_shown(markdown: str) -> int:
    """Words of a text on screen: anything between spaces that holds a letter or a digit."""
    return sum(1 for word in markdown.split() if any(char.isalnum() for char in word))


# --- cartes.md -----------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Bloc:
    type: str
    attrs: Mapping[str, str]
    body: str
    apres: str | None
    grille: tuple[str, ...]
    line: int


@dataclass
class Etape:
    moment: str
    step: str
    minutes: int
    line: int
    blocs: list[Bloc] = field(default_factory=list)


@dataclass
class Jour:
    n: int
    titre: str
    line: int
    etapes: list[Etape] = field(default_factory=list)


def _plain(text: str) -> str:
    """Lower case without accents: « Écouter » and « ecouter » are the same step."""
    folded = unicodedata.normalize('NFD', text.strip().lower())
    return ' '.join(''.join(char for char in folded if not unicodedata.combining(char)).split())


def _split(kind: str, lines: Sequence[tuple[int, str]], opened: int) -> tuple[str, str | None, tuple[str, ...]]:
    """(body, apres, criteria) of a block."""
    parts: dict[str, list[tuple[int, str]]] = {'corps': []}
    current = 'corps'
    for number, text in lines:
        mark = re.fullmatch(r'---\s*(\S.*?)\s*---', text.strip())
        if mark is None:
            parts[current].append((number, text))
            continue
        current = _plain(mark.group(1))
        allowed = {'predire': 'apres', 'ecouter': 'apres', 'dire': 'grille'}.get(kind)
        if current != allowed:
            raise ContentError(f'« {text.strip()} » n\'a pas sa place dans une carte {kind}'
                               + (f' (admis : « --- {allowed} --- »)' if allowed else ''), None, number, code='L003')
        if current in parts:
            raise ContentError(f'« --- {current} --- » deux fois dans la même carte', None, number, code='L003')
        parts[current] = []
    grille: tuple[str, ...] = ()
    if 'grille' in parts:
        items = [' '.join(text.split()) for _, text in parts['grille'] if text.strip()]
        if not all(item.startswith('- ') and len(item) > 2 for item in items):
            raise ContentError('grille : un critère par ligne, « - J\'ai parlé sans lire. »', None, opened, code='L003')
        grille = tuple(item[2:] for item in items)
        if not CRITERIA[0] <= len(grille) <= CRITERIA[1] or len(set(grille)) < len(grille) \
                or any(len(item) > CRITERION_CHARS for item in grille):
            raise ContentError(f'grille : de {CRITERIA[0]} à {CRITERIA[1]} critères différents, de {CRITERION_CHARS} '
                               'caractères au plus', None, opened, code='L003')
    apres = content._strip_blank(parts['apres'])[0] if 'apres' in parts else None
    return content._strip_blank(parts['corps'])[0], apres, grille


def parse_cartes(text: str, week: int) -> list[Jour]:
    """The days of cartes.md: « ## Jour 1. Saluer {#J1} », « ### Séance : essayer, 5 min », then the blocks."""
    days: list[Jour] = []
    block: dict[str, Any] | None = None

    def fail(message: str, line: int) -> None:
        raise ContentError(message, None, line, code='L003')

    for number, raw in enumerate(text.split('\n'), 1):
        line = raw.rstrip()
        if block is not None and not (line.startswith(('#', ':::'))):
            block['lines'].append((number, line))
            continue
        if line.startswith('#'):
            if block is not None:
                fail(f'titre dans la carte ouverte ligne {block["line"]} : ferme-la par « ::: »', number)
            if line.startswith('### '):
                found = _STEP_RE.match(line)
                moment = _plain(found.group('moment')) if found else ''
                step = _STEP_NAMES.get(_plain(found.group('step')), '') if found else ''
                if found is None or moment not in MOMENTS or not step:
                    fail('étape mal formée : « ### Soir : essayer, 5 min » (moments : '
                         f'{", ".join(MOMENTS.values()).lower()} ; étapes : {", ".join(STEPS.values()).lower()})', number)
                    continue
                if not days:
                    fail('une étape vient après « ## Jour 1. Saluer {#J1} »', number)
                minutes = int(found.group('minutes'))
                if not STEP_MINUTES[0] <= minutes <= STEP_MINUTES[1]:
                    fail(f'étape de {minutes} min : attendu {STEP_MINUTES[0]} à {STEP_MINUTES[1]}', number)
                days[-1].etapes.append(Etape(moment, step, minutes, number))
                continue
            section = content._match_section(line)
            title = _DAY_TITLE_RE.match(section[0].strip()) if section else None
            day = _DAY_ID_RE.match(section[1]) if section else None
            if title is None or day is None or title.group(1) != day.group(1):
                fail('titre mal formé : « ## Jour 1. Saluer {#J1} », avec le même numéro deux fois', number)
                continue
            n = int(day.group(1))
            if not (week - 1) * DAYS < n <= week * DAYS:
                fail(f'le jour {n} n\'est pas dans la semaine {week} (jours {(week - 1) * DAYS + 1} à {week * DAYS})', number)
            if days and n <= days[-1].n:
                fail(f'jour {n} après le jour {days[-1].n} : les jours se suivent, chacun une fois', number)
            days.append(Jour(n, title.group(2), number))
            continue
        if line.startswith(':::'):
            if content._CLOSE_RE.match(line):
                if block is None:
                    fail('« ::: » ferme une carte qui n\'est pas ouverte', number)
                    continue
                body, apres, grille = _split(block['type'], block['lines'], block['line'])
                days[-1].etapes[-1].blocs.append(Bloc(block['type'], block['attrs'], body, apres, grille, block['line']))
                block = None
                continue
            found = content._OPEN_RE.match(line)
            if found is None:
                fail('ligne mal formée : « :::ecouter ref=K01 » ouvre une carte, « ::: » seul la ferme', number)
                continue
            kind = found.group('type')
            if block is not None:
                fail(f'carte {kind} ouverte avant la fin de celle de la ligne {block["line"]}', number)
            if not days or not days[-1].etapes:
                fail('une carte vient après le titre du jour et une étape « ### Séance : essayer, 5 min »', number)
            if kind in LATER:
                fail(f'la carte « {kind} » viendra dans un lot suivant ; cartes de ce lot : {", ".join(BLOCKS)}', number)
            if kind not in BLOCKS:
                fail(f'carte inconnue « {kind} » ; cartes admises : {", ".join(BLOCKS)}', number)
            try:
                attrs = cards_mod._attributes(found.group('attrs') or '', number)
            except ContentError as error:
                raise ContentError(error.message, None, number, code='L003') from None
            required, optional = BLOCKS[kind]
            for key in attrs:
                if key == 'son':
                    fail('le son d\'une question se met dans cartes.toml : sons = [\'zh.p001\']', number)
                if key not in required + optional:
                    fail(f'attribut « {key} » inconnu pour une carte {kind} (admis : {", ".join(required + optional)})', number)
            for key in required:
                if not attrs.get(key, '').strip():
                    fail(f'attribut « {key} » absent de la carte {kind}', number)
            block = {'type': kind, 'attrs': attrs, 'lines': [], 'line': number}
            continue
        if line.strip():
            fail('texte hors d\'une carte : chaque texte est entre « :::carte » et « ::: »', number)
    if block is not None:
        fail(f'carte {block["type"]} ouverte ligne {block["line"]} et jamais fermée par « ::: »', block['line'])
    return days


# --- One language ----------------------------------------------------------------------------------------------------

@dataclass
class Son:
    key: str
    genre: str
    row: Row
    raw: bytes
    ms: int
    used: bool = False


class _Langue:
    """One folder of langues/: every problem is recorded, nothing stops at the first one."""

    def __init__(self, folder: Path) -> None:
        self.folder = folder
        self.code = folder.name
        self.zh = self.code == 'zh'
        self.resumed = _resumed(folder)                # a language already started: its sentences may use words of before
        self.problems: list[str] = []
        self.notes: list[str] = []
        self.files: dict[str, bytes] = {}
        self.sources: dict[str, dict[str, Any]] = {}
        # What the weeks before published, for a later one to quote: key -> (list of the week, item as published), and sounds.
        self.earlier: dict[str, tuple[str, dict[str, Any]]] = {}
        self.earlier_sons: dict[str, Son] = {}

    def rel(self, name: str) -> str:
        return f'{LANGUES_DIR}/{self.code}/{name}'

    def bad(self, message: str, name: str, line: int = 0, code: str = 'L002') -> None:
        said = str(ContentError(message, self.rel(name), line, code=code))
        if said not in self.problems:
            self.problems.append(said)

    def note(self, message: str) -> None:
        if message not in self.notes:
            self.notes.append(message)

    def attempt(self, name: str, action: Any, default: Any, code: str | None = None) -> Any:
        try:
            return action()
        except ContentError as error:
            self.bad(error.message, name, error.line, code or error.code)
            return default

    # -- text shown

    def text(self, value: str, name: str, line: int) -> str:
        """Rules of every text on screen (L007)."""
        from academy.tools import validate                         # late import, as in cards.py
        for _, word in validate.flattery_hits(value):
            self.bad(f'« {word} » : l\'app énonce des faits, sans éloge', name, line, 'L007')
        if _EMOJI_RE.search(value):
            self.bad('pas d\'emoji à l\'écran', name, line, 'L007')
        level = _LEVEL_RE.search(value)
        if level is not None:
            self.bad(f'« {level.group()} » : l\'app n\'annonce aucun niveau', name, line, 'L007')
        return value

    def before(self, value: str, name: str, line: int, free: bool) -> None:
        """What is read before the answer: no character and no pinyin, unless the card says texte=oui."""
        if not self.zh and not free and self.code in _WRITING and _WRITING[self.code].search(value):
            self.bad('un mot de la langue se lit avant la réponse : on écoute d\'abord, le texte vient après '
                     '(« --- apres --- », ou texte=oui sur la carte si c\'est voulu)', name, line, 'L007')
        if self.zh and not free and (_HAN_RE.search(value) or _PINYIN_ONLY_RE.search(value)):
            self.bad('du chinois ou du pinyin se lit avant la réponse : on écoute d\'abord, le texte vient après '
                     '(« --- apres --- », ou texte=oui sur la carte si c\'est voulu)', name, line, 'L007')

    # -- langue.toml and sources.toml

    def head(self) -> None:
        name = 'langue.toml'
        data = self.attempt(name, lambda: self.toml(name), None)
        self.titre, self.lang = '', ''
        self.voix: dict[str, dict[str, str]] = {}
        self.cases: list[dict[str, Any]] = []
        if data is None:
            return
        for key in data:
            if key not in ('titre', 'lang', 'voix', 'case'):
                self.bad(f'champ inconnu « {key} » (admis : titre, lang, [voix.A], [voix.B], [[case]])', name)
        self.titre, self.lang = str(data.get('titre', '')).strip(), str(data.get('lang', '')).strip()
        if not self.titre or not re.fullmatch(r'[a-z]{2}(-[A-Za-z]+)*', self.lang):
            self.bad('titre = \'Chinois\' et lang = \'zh-Hans\' sont obligatoires', name)
        voices = data.get('voix')
        for role in ('A', 'B'):
            voice = voices.get(role) if isinstance(voices, dict) else None
            if isinstance(voice, dict):
                voice = {_ALIASES.get(key, key): value for key, value in voice.items()}
            if not isinstance(voice, dict) or set(voice) != {'chinois', 'pinyin'} or not all(
                    isinstance(value, str) and value for value in voice.values()):
                self.bad(f'[voix.{role}] : le nom dit par la voix, en chinois et en pinyin', name)
                voice = {'chinois': '', 'pinyin': ''}
            self.voix[role] = {'chinois': voice['chinois'], 'pinyin': voice['pinyin']}
        for case in data.get('case', []):
            choices = case.get('choix') if isinstance(case, dict) else None
            good = (isinstance(case, dict) and set(case) == {'id', 'titre', 'choix'} and isinstance(choices, list)
                    and len(choices) >= 2 and all(isinstance(choice, dict) and set(choice) == {
                        'id', 'chinois', 'pinyin', 'francais'} and all(isinstance(v, str) and v for v in choice.values())
                        for choice in choices))
            if not good:
                self.bad('[[case]] : id, titre, et au moins deux choix { id, chinois, pinyin, francais }', name)
                continue
            self.cases.append(case)

    def toml(self, name: str) -> dict[str, Any]:
        path = self.folder / name
        if not path.is_file():
            raise ContentError('fichier absent', None, code='L001')
        try:
            return content.parse_toml(content.read_content_text(path, name), name)
        except ContentError as error:
            raise ContentError(error.message, None, error.line, code='L001') from None

    def licences(self) -> None:
        name = 'sources.toml'
        data = self.attempt(name, lambda: self.toml(name), None, 'L005')
        covered: set[str] = set()
        keys = ('id', 'titre', 'auteurs', 'licence', 'licence_url', 'url', 'fichiers', 'usage')
        for index, source in enumerate((data or {}).get('source', []), 1):
            if set(source) != set(keys) or not isinstance(source['fichiers'], list) or not all(
                    isinstance(source[key], str) for key in keys if key != 'fichiers') or not all(
                    source[key].strip() for key in ('id', 'titre', 'auteurs', 'licence', 'usage')):
                self.bad(f'[[source]] n° {index} : {", ".join(keys)}, tous remplis (url et licence_url peuvent être vides)',
                         name, 0, 'L005')
                continue
            if source['licence'].startswith('CC ') and not source['licence_url'].startswith('https://creativecommons.org/'):
                self.bad(f'source « {source["id"]} » : une licence {source["licence"]} demande l\'adresse de son texte '
                         '(licence_url)', name, 0, 'L005')
            if source['id'] in self.sources:
                self.bad(f'source « {source["id"]} » en double', name, 0, 'L005')
            self.sources[source['id']] = source
            covered |= set(source['fichiers'])
        if data is not None:
            tables = (MOTS, PHRASES, DIALOGUES, PAIRES, *((PRIX,) if (self.folder / PRIX).is_file() else ()))
            for table in tables:
                if table not in covered:
                    self.bad(f'{table} n\'a ni licence ni auteurs : nomme-le dans les fichiers d\'une [[source]]', name, 0,
                             'L005')

    # -- the four tables

    def day(self, row: Row, name: str, week: bool = True) -> int:
        """The day of a row, 0 when it has none yet (a word or a sentence kept for later)."""
        if row['jour'] == '' and week:
            return 0
        if not re.fullmatch('[1-9][0-9]?', row['jour']):
            self.bad(f'jour « {row["jour"]} » : un nombre attendu', name, row.line)
            return 0
        n = int(row['jour'])
        if week and row['semaine'] != f'S{math.ceil(n / DAYS)}':
            self.bad(f'le jour {n} est dans la semaine S{math.ceil(n / DAYS)}, pas « {row["semaine"]} »', name, row.line)
        return n

    def reviewed(self, row: Row, name: str) -> str | None:
        """The date of the review by a native speaker, or None (« non relu »)."""
        value = row['relu_le']
        if value == NOT_REVIEWED:
            return None
        try:
            return date.fromisoformat(value).isoformat()
        except ValueError:
            self.bad(f'relu_le « {value} » : une date AAAA-MM-JJ, ou « {NOT_REVIEWED} »', name, row.line)
            return None

    def spoken(self, row: Row, name: str, chinois: str, pinyin: str) -> None:
        """One syllable by character (儿 at the end of a syllable may have none)."""
        if not self.zh or not han(chinois) or re.search('[A-Za-z0-9]', chinois):
            return
        size, said = len(han(chinois)), syllables(pinyin)
        if not size - chinois.count('儿') <= said <= size:
            self.bad(f'« {chinois} » a {size} caractère(s), « {pinyin} » {said} syllabe(s)', name, row.line)

    def letters(self, text: str) -> str:
        """What is said, whatever the punctuation and the capitals."""
        return han(text) if self.zh else ''.join(char for char in unicodedata.normalize('NFC', text.casefold()) if char.isalnum())

    def readable(self, text: str, reading: str) -> bool:
        """Another writing than ours always comes with its reading; ours needs none."""
        return bool(reading) or self.code not in _WRITING or not _WRITING[self.code].search(text)

    def unknown(self, said: str, known: Sequence[str]) -> list[str]:
        """The words of a sentence that no day has taught yet: by character without spaces, by word elsewhere."""
        if self.zh:
            return segment(said, known)
        if self.code == 'ja':
            return segment(said, known, _WRITING['ja'])
        taught = {word for text in known for word in _WORD_RE.findall(unicodedata.normalize('NFC', text.casefold()))}
        return [word for word in _WORD_RE.findall(unicodedata.normalize('NFC', said.casefold())) if word not in taught and not word.isdigit()]

    def word_of(self, key: str) -> dict[str, Any] | None:
        return next((word for word in self.mots.values() if word['cle'] == key), None)

    def says(self, said: str, word: str) -> bool:
        return word in said if self.zh else self.letters(word) in self.letters(said)

    def drawn(self, french: str) -> dict[str, str]:
        """The picture of a word, whole: it travels with its week, so it is there without network. Every language shares it."""
        name = illustrations.word_name(french)
        own = self.folder / 'images' / f'{name}.svg'               # a word of this language alone: a place, a dish
        drawing = own.read_text(encoding='utf-8').encode('utf-8') if own.is_file() else illustrations.drawing(illustrations.WORDS, name, self.folder.parents[1])
        return {'dessin': drawing.decode('utf-8').strip()} if drawing is not None else {}

    def tables(self) -> None:
        read = {name: self.attempt(name, lambda name=name: read_table(self.folder / name, name), [])
                for name in (MOTS, PHRASES, DIALOGUES, PAIRES)}
        self.mots: dict[str, dict[str, Any]] = {}
        for row in read[MOTS]:
            word = row['mot']
            if not self.letters(word) or not self.readable(word, row['pinyin']) or not row['francais']:
                self.bad('mot, pinyin et français sont obligatoires', MOTS, row.line)
                continue
            if word in self.mots:
                self.bad(f'« {word} » en double', MOTS, row.line)
                continue
            if row['sens'] not in ('1', '2'):
                self.bad(f'sens « {row["sens"]} » : 1 (à entendre seulement) ou 2 (à dire aussi)', MOTS, row.line)
                continue
            self.spoken(row, MOTS, word, row['pinyin'])
            self.mots[word] = {'cle': f'{self.code}.m.{_word_key(word)}', 'jour': self.day(row, MOTS), 'chinois': word,
                               'pinyin': row['pinyin'], 'fr': self.text(re.sub(r' *; *', ', ', row['francais']), MOTS,
                                                                       row.line),
                               'sens': int(row['sens']), 'row': row, **self.drawn(row['francais'])}
        self.phrases: dict[str, dict[str, Any]] = {}
        for row in read[PHRASES]:
            if not re.fullmatch('[1-9][0-9]{0,2}', row['n']):
                self.bad(f'n « {row["n"]} » : un numéro attendu', PHRASES, row.line)
                continue
            key = f'{self.code}.p{int(row["n"]):03d}'
            if key in self.phrases:
                self.bad(f'phrase {row["n"]} en double', PHRASES, row.line)
                continue
            if row['role'] not in ('dire', 'entendre'):
                self.bad(f'rôle « {row["role"]} » : dire ou entendre', PHRASES, row.line)
            if row['jour']:
                self.phrases[key] = {**self.sentence(row, PHRASES, 'B', fill=False), 'cle': key, 'n': int(row['n']),
                                     'jour': self.day(row, PHRASES), 'role': row['role'],
                                     'attestee': row['attestation'] != ''}
        self.dialogues: dict[str, dict[str, Any]] = {}
        for row in read[DIALOGUES]:
            n = self.day(row, DIALOGUES, week=False)
            key = f'{self.code}.d{n:02d}'
            if row['genre'] not in ('dialogue', 'scène') or row['role'] not in ('A', 'B') or not row['titre']:
                self.bad('genre (dialogue ou scène), titre et rôle (A ou B, B est l\'étudiant) sont obligatoires',
                         DIALOGUES, row.line)
                continue
            found = self.dialogues.setdefault(key, {
                'cle': key, 'jour': n, 'genre': 'scene' if row['genre'] == 'scène' else 'dialogue',
                'titre': self.text(row['titre'], DIALOGUES, row.line), 'repliques': [], 'row': row})
            if row['titre'] != found['row']['titre'] or row['rang'] != str(len(found['repliques']) + 1):
                self.bad(f'jour {n} : un seul dialogue par jour, rangs 1, 2, 3… dans l\'ordre', DIALOGUES, row.line)
                continue
            found['repliques'].append({**self.sentence(row, DIALOGUES, row['role'], fill=row['role'] == 'A'),
                                       'cle': f'{key}.{row["rang"]}', 'role': row['role']})
        self.paires: dict[str, dict[str, Any]] = {}
        for row in read[PAIRES]:
            sides = [{'chinois': row[f'mot_{k}'], 'pinyin': row[f'pinyin_{k}'], 'fr': row[f'francais_{k}']}
                     for k in (1, 2)]
            names = [numbered(side['pinyin']) if self.zh else _slug(side['pinyin'] or side['chinois']) for side in sides]
            if not self.zh and names[0] == names[1] and self.letters(sides[0]['chinois']) != self.letters(sides[1]['chinois']):
                names[1] += '2'                                               # hablo, habló: one ASCII name, two words
            key = '-'.join(names)
            if not all(side['chinois'] and self.readable(side['chinois'], side['pinyin']) for side in sides) or names[0] == names[1]:
                self.bad('deux mots différents, avec leur pinyin', PAIRES, row.line)
                continue
            if key in self.paires:
                self.bad(f'paire « {key} » en double', PAIRES, row.line)
                continue
            for side in sides:
                self.spoken(row, PAIRES, side['chinois'], side['pinyin'])
            kind = 'tons' if row['contraste'] == 'tons' else 'souffle' if row['contraste'].startswith('souffle') else 'autre'
            if kind == 'tons' and _bare(sides[0]['pinyin']) != _bare(sides[1]['pinyin']):
                self.bad('une paire de tons a deux fois la même syllabe', PAIRES, row.line)
            for side, label in zip(sides, self.pair_labels(kind, sides), strict=True):
                side['etiquette'] = label
            self.paires[key] = {'id': key, 'contraste': kind, 'jour': self.day(row, PAIRES, week=False), 'cotes': sides,
                                'row': row}

    @staticmethod
    def pair_labels(kind: str, sides: Sequence[Mapping[str, str]]) -> list[str]:
        """What the two answers of a listening say, in French: the pinyin comes after."""
        if kind == 'tons' and all(syllables(side['pinyin']) == 1 for side in sides):
            return [TONES.get(tone_of(side['pinyin']), 'Elle est légère') for side in sides]
        if kind == 'souffle':
            starts = [re.match('[^aeiouü]*', _bare(side['pinyin'])).group() for side in sides]
            return [f'{starts[0]}, sans souffle', f'{starts[1]}, avec souffle']
        return [side['pinyin'] or side['chinois'] for side in sides]

    def sentence(self, row: Row, name: str, role: str, fill: bool) -> dict[str, Any]:
        """The fields a sentence and a line of a dialogue share. « …… » is the first name: the voice's in the sound, and on
        screen too for role A (`fill`); the student's on screen for role B (`prenom`)."""
        chinois, pinyin, fr = row['chinois'], row['pinyin'], row['francais']
        blanks = (chinois.count(_BLANK_ZH), pinyin.count(_BLANK), fr.count(_BLANK))
        if not chinois or not self.readable(chinois, pinyin) or not fr:
            self.bad('chinois, pinyin et français sont obligatoires', name, row.line)
        if len(set(blanks if pinyin else blanks[::2])) > 1:
            self.bad(f'« {_BLANK_ZH} » (chinois) et « {_BLANK} » (pinyin, français) marquent le prénom, autant de fois',
                     name, row.line)
        voice = self.voix.get(role, {'chinois': '', 'pinyin': ''})
        said_zh = chinois.replace(_BLANK_ZH, voice['chinois'])
        # « Wǒ jiào … Zàijiàn! »: the full stop that the blank replaced comes back with the name.
        said_py = re.sub(_BLANK + '(?= |$)', voice['pinyin'] + '.', pinyin).replace(_BLANK, voice['pinyin'])
        self.spoken(row, name, said_zh, said_py)
        self.text(fr, name, row.line)
        out = {'chinois': chinois, 'pinyin': pinyin, 'fr': fr, 'relue_le': self.reviewed(row, name), 'said': said_zh,
               'said_py': said_py, 'row': row, 'table': name, 'prenom': blanks[0] > 0 and not fill}
        if fill and blanks[0]:
            out.update(chinois=said_zh, pinyin=said_py,
                       fr=re.sub(_BLANK + '(?= |$)', voice['pinyin'] + '.', fr).replace(_BLANK, voice['pinyin']))
        out['variantes'] = self.variants(out, name, row.line)
        return out

    def variants(self, found: Mapping[str, Any], name: str, line: int) -> list[dict[str, Any]]:
        """The same sentence for every other choice of its cases (« Ton pays », « Motif du séjour »), several at once when it
        holds several cases."""
        usual = {key: found[key] for key in ('chinois', 'pinyin', 'fr')}
        made: list[tuple[dict[str, str], dict[str, str]]] = [({}, usual)]
        for case in self.cases:
            first = case['choix'][0]
            if first['chinois'] not in found['chinois']:
                continue
            if first['pinyin'] not in found['pinyin'] or first['francais'] not in found['fr']:
                self.bad(f'« {first["chinois"]} » est une case à changer : « {first["pinyin"]} » et « {first["francais"]} » '
                         'doivent figurer tels quels dans la phrase', name, line)
                continue
            made = [({**picked, case['id']: choice['id']},
                     {key: text[key].replace(first[source], choice[source])
                      for key, source in (('chinois', 'chinois'), ('pinyin', 'pinyin'), ('fr', 'francais'))})
                    for picked, text in made for choice in case['choix']]
        return [{'choix': picked, **text} for picked, text in made if text != usual]

    def prices(self) -> None:
        """prix.tsv: a price by line, the day it first appears."""
        self.prix: dict[int, dict[str, Any]] = {}
        if not (self.folder / PRIX).is_file():
            return
        for row in self.attempt(PRIX, lambda: read_table(self.folder / PRIX, PRIX), []):
            low, high = PRICE_VALUES
            if not re.fullmatch('[1-9][0-9]*', row['valeur']) or int(row['valeur']) > high:
                self.bad(f'valeur « {row["valeur"]} » : un nombre entier de {low} à {high}', PRIX, row.line)
                continue
            value = int(row['valeur'])
            if value in self.prix:
                self.bad(f'prix « {value} » en double', PRIX, row.line)
                continue
            if not self.letters(row['chinois']) or not self.readable(row['chinois'], row['pinyin']):
                self.bad('valeur, chinois, pinyin et jour sont obligatoires', PRIX, row.line)
                continue
            self.spoken(row, PRIX, row['chinois'], row['pinyin'])
            self.prix[value] = {'cle': f'{self.code}.prix.{value}', 'jour': self.day(row, PRIX, week=False), 'valeur': value,
                                'chinois': row['chinois'], 'pinyin': row['pinyin'], 'row': row}

    # -- a week

    def week(self, folder: Path) -> dict[str, Any] | None:
        name = f'{folder.name}/cartes'
        number = int(_WEEK_RE.match(folder.name).group(1))                               # type: ignore[union-attr]
        before = len(self.problems)
        days = self.attempt(f'{name}.md', lambda: parse_cartes(content.read_content_text(folder / 'cartes.md', name),
                                                              number), [])
        self.deck = self.attempt(f'{name}.toml', lambda: self.toml(f'{name}.toml'), {})
        self.week_id = f'{self.code}.{folder.name}'
        self.name = name
        if not days:
            if len(self.problems) == before:
                self.bad('aucun jour', f'{name}.md', 0, 'L003')
            return None
        self.known_days = [day.n for day in days]
        self.sounds(folder)
        self.quoted: dict[str, dict[str, dict[str, Any]]] = {kind: {} for kind in _QUOTABLE}
        self.borrowed: dict[str, Son] = {}
        self.announced()
        self.questions()
        absent = [n for n in range((number - 1) * DAYS + 1, number * DAYS + 1) if n not in self.known_days]
        if absent:
            self.note(f'{self.week_id} : pas encore de cartes pour le(s) jour(s) {", ".join(map(str, absent))}')
        sentences = [found for found in self.phrases.values() if found['jour'] in self.known_days]
        scenes = [found for found in self.dialogues.values() if found['jour'] in self.known_days]
        for found in sentences:
            self.publishable(found, found['jour'], self.zh and found['n'] in SENSITIVE_PHRASES)
        for scene in scenes:
            for line in scene['repliques']:
                self.publishable(line, scene['jour'], self.zh and scene['jour'] in SENSITIVE_DIALOGUES)
        mots = [self.word_json(word, sentences, scenes) for word in self.mots.values() if word['jour'] in self.known_days]
        jours = [self.day_json(day) for day in days]
        for key, question in self.asked.items():
            if not question['used']:
                self.note(f'{self.week_id} : la question {key} n\'est posée par aucune carte')
        paires = [self.pair_json(pair) for pair in self.paires.values() if pair['jour'] in self.known_days]
        phrases = [self.phrase_json(found) for found in sentences]
        dialogues = [{'cle': scene['cle'], 'jour': scene['jour'], 'genre': scene['genre'], 'titre': scene['titre'],
                      'repliques': [self.line_json(line) for line in scene['repliques']]} for scene in scenes]
        prix = [self.price_json(price) for price in self.prix.values() if price['jour'] in self.known_days]
        for son in self.sons.values():
            if not son.used:
                self.note(f'{self.week_id} : le son « {son.key} » ne sert nulle part, il n\'est pas publié')
        bundle, sons = self.bundle(folder.name)
        # What this week quotes comes first, as the week of origin published it: the day it was learned stays.
        mots, phrases, dialogues, paires, prix = ([*self.quoted[kind].values(), *own] for kind, own in
                                                  zip(_QUOTABLE, (mots, phrases, dialogues, paires, prix), strict=True))
        titre = self.deck.get('titre')
        if not isinstance(titre, str) or not titre.strip():
            self.bad('titre = \'Se présenter\' : le titre de la semaine est obligatoire', f'{name}.toml', 0, 'L003')
            titre = ''
        out = {
            'id': self.week_id, 'langue': self.code, 'lang': self.lang, 'titre': self.text(titre, f'{name}.toml', 0),
            'jours': jours, 'mots': mots, 'phrases': phrases, 'dialogues': dialogues, 'paires': paires,
            'questions': {question['json']['id']: question['json'] for question in self.asked.values()}, 'sons': sons,
        }
        if prix:                                             # no key at all without prices: the files stay as they were
            out['prix'] = sorted(prix, key=lambda price: (price['jour'], price['valeur']))
        self.publish(out)
        path = f'{LANGUES_DIR}/{self.code}/{folder.name}.json'
        self.files[path] = _json_bytes(out)
        self.files[sons['chemin']] = bundle
        return {'id': self.week_id, 'titre': titre, 'chemin': path, **picture(self.folder, folder.name),
                'jours': [{'id': day['id'], 'n': day['n'], 'titre': day['titre'], 'duree_min': day['duree_min'],
                           'court_min': day['court_min'], 'mots': len(day['mots']), 'phrases': len(day['phrases'])}
                          for day in jours],
                'sons': {'chemin': sons['chemin'], 'octets': sons['octets'], 'nombre': len(sons['table'])}}

    # -- what a week quotes from the weeks before

    def publish(self, week: Mapping[str, Any]) -> None:
        """Remembers what this week publishes. A line of a dialogue gives its whole dialogue, a sound of a pair its pair."""
        for kind in _QUOTABLE:
            for item in week.get(kind, []):
                if kind == 'dialogues':
                    keys = [item['cle'], *(line['cle'] for line in item['repliques'])]
                elif kind == 'paires':
                    keys = [item['id'], *(side['son'] for side in item['cotes'])]
                else:
                    keys = [item['cle']]
                for key in keys:
                    self.earlier.setdefault(key, (kind, item))
        for son in [*(son for son in self.sons.values() if son.used), *self.borrowed.values()]:
            self.earlier_sons.setdefault(son.key, son)

    def borrow(self, key: str) -> None:
        """A sound of an earlier week goes into the bundle of this one, unless this week records it itself."""
        if key in self.sons:
            self.sons[key].used = True
        elif key in self.earlier_sons:
            self.borrowed[key] = self.earlier_sons[key]

    def quote(self, key: str) -> bool:
        """True when `key` was published by an earlier week: its data and its sounds are copied into this one, which then
        stands on its own without the network. Its review and its licence were checked there."""
        found = self.earlier.get(key)
        if found is None and key not in self.earlier_sons:
            return False
        if found is not None:
            kind, item = found
            self.quoted[kind][item['id' if kind == 'paires' else 'cle']] = item
            said = item['repliques'] if kind == 'dialogues' else item['cotes'] if kind == 'paires' else [item]
            if kind == 'prix':                                # one sound by voice
                said = [{'son': son} for son in item['sons']]
            for one in said:
                for son in [one['son'], *(variant['son'] for variant in one.get('variantes', []))]:
                    if son:
                        self.borrow(son)
        self.borrow(key)
        return True

    def sounds(self, folder: Path) -> None:
        name = f'{folder.name}/{SONS_DIR}/{SONS_TSV}'
        directory = folder / SONS_DIR
        self.sons: dict[str, Son] = {}
        self.sons_name = name
        files = {path.name for path in directory.iterdir()} - {SONS_TSV} if directory.is_dir() else set()
        rows = self.attempt(name, lambda: read_table(directory / SONS_TSV, name), [])
        named = [row['fichier'] for row in rows]
        for row in rows:
            def bad(message: str, code: str = 'L004', line: int = row.line) -> None:
                self.bad(message, name, line, code)
            key, genre, file = row['cle'], _plain(row['genre']), row['fichier']
            if genre not in GENRES:
                bad(f'genre « {row["genre"]} » (admis : {", ".join(GENRES)})')
                continue
            pattern = r'prix\.[1-9][0-9]{0,3}(\.2)?' if genre == 'prix' else GENRES[genre] + r'\S+'
            if not re.fullmatch(rf'{self.code}\.{pattern}', key) or key in self.sons:
                bad(f'clé « {key} » en double, ou qui ne commence pas par « {self.code}.{GENRES[genre]} » comme un son de '
                    f'genre {genre}')
                continue
            if named.count(file) > 1:
                bad(f'« {file} » est donné à deux clés')
            if not _FILE_RE.match(file) or file not in files:
                bad(f'son « {key} » : le fichier « {file} » n\'existe pas dans {folder.name}/{SONS_DIR}/ (nom : minuscules, '
                    'chiffres, - et _, puis .m4a)')
                continue
            if row['voix'] not in VOICES:
                bad(f'voix « {row["voix"]} » (admis : {", ".join(VOICES)})')
                continue
            if self.zh and VOICES[row['voix']] == 'synthese' and genre in ALONE:
                bad(f'son « {key} » : jamais de voix de synthèse pour un mot seul, sa mélodie y est fausse')
            source = self.sources.get(row['source'])
            if not row['auteur'] or not row['licence']:
                bad(f'son « {key} » sans auteur ou sans licence', 'L005')
            elif source is None:
                bad(f'son « {key} » : source « {row["source"]} » absente de sources.toml', 'L005')
            elif row['licence'] != source['licence']:
                bad(f'son « {key} » : licence « {row["licence"]} », mais « {source["licence"]} » dans sources.toml', 'L005')
            if not row['chinois'] or not self.readable(row['chinois'], row['pinyin']):
                bad(f'son « {key} » : ce qu\'il dit, en chinois et en pinyin')
            raw = (directory / file).read_bytes()
            try:
                ms, channels = audio_info(raw)
            except ValueError as error:
                bad(f'« {file} » : {error}')
                continue
            if channels != 1 or not SOUND_MS[0] <= ms <= SOUND_MS[1] or len(raw) > MAX_SOUND_KB * 1024:
                bad(f'« {file} » : {channels} canal(aux), {ms} ms, {math.ceil(len(raw) / 1024)} Ko ; attendu un son mono, de '
                    f'{SOUND_MS[0]} à {SOUND_MS[1]} ms, de {MAX_SOUND_KB} Ko au plus')
                continue
            self.reviewed(row, name)
            self.spoken(row, name, row['chinois'], row['pinyin'])
            self.text(row['francais'], name, row.line)
            self.sons[key] = Son(key, genre, row, raw, ms)
            word = self.word_of(key) if genre == 'mot' else None
            if genre == 'mot' and (word is None or word['chinois'] != row['chinois'] or word['pinyin'] != row['pinyin']):
                bad(f'son « {key} » : il doit dire le mot de {MOTS}, avec le même pinyin')
            if genre == 'prix':
                price = self.prix.get(int(key.split('.')[2]))
                if price is None or self.letters(price['chinois']) != self.letters(row['chinois']) or _letters(price['pinyin']) != _letters(row['pinyin']):
                    said = 'il n\'y est pas' if price is None else f'il dit « {row["chinois"]} » ({row["pinyin"]})'
                    bad(f'son « {key} » : il doit dire le prix de {PRIX} ({said})')
        for file in sorted(files - set(named)):
            self.bad(f'« {file} » n\'est pas dans {SONS_TSV} : un son sans auteur ne se publie pas', name, 0, 'L005')

    def sound(self, found: Mapping[str, Any], role: str | None = None) -> str | None:
        """The sound of a sentence or of a line: its own, else one that says the same characters (a line only takes the
        line of the same role: the voice changes with the role)."""
        own = self.sons.get(found.get('cle', ''))
        order = ('phrase', 'replique', 'mot') if role is None else ('replique', 'phrase', 'mot')
        if own is not None:
            if self.letters(own.row['chinois']) != self.letters(found['said']) or _letters(own.row['pinyin']) != _letters(found['said_py']):
                self.bad(f'son « {own.key} » : il dit « {own.row["chinois"]} » ({own.row["pinyin"]}), la phrase est '
                         f'« {found["said"]} » ({found["said_py"]})', self.sons_name, own.row.line, 'L004')
            own.used = True
            return own.key
        roles = self.roles()
        for genre in order:
            for son in self.sons.values():
                if son.genre == genre and self.letters(son.row['chinois']) == self.letters(found['said']) and (
                        genre != 'replique' or role is None or role == roles.get(son.key)):
                    son.used = True
                    return son.key
        return None

    def roles(self) -> dict[str, str]:
        return {line['cle']: line['role'] for scene in self.dialogues.values() for line in scene['repliques']}

    def announced(self) -> None:
        """[[annonce]] of cartes.toml: a word met before it is learned, that a card explains."""
        self.extra: dict[str, int] = {}
        name = f'{self.name}.toml'
        for entry in self.deck.get('annonce', []) if isinstance(self.deck.get('annonce', []), list) else []:
            if set(entry) != {'mot', 'jour'} or not isinstance(entry['mot'], str) or not isinstance(entry['jour'], int):
                self.bad('[[annonce]] : mot = \'个\' et jour = 5', name, 0, 'L003')
                continue
            self.extra[entry['mot']] = entry['jour']

    def publishable(self, found: Mapping[str, Any], day: int, sensitive: bool) -> None:
        """A sentence of a published day: known words, a sound, and a review when it is about health."""
        row, name = found['row'], found['table']
        if sensitive and found['relue_le'] is None and not found.get('attestee', False):
            self.bad(f'« {found["chinois"]} » parle d\'allergie, de santé ou d\'urgence : ni relue ni attestée, elle ne se '
                     'publie pas', name, row.line, 'L006')
        known = [found['said']] if self.resumed else [word for word, entry in self.mots.items() if 0 < entry['jour'] <= day]
        known += [word for word, start in self.extra.items() if start <= day]
        known += [voice['chinois'] for voice in self.voix.values()]
        for left in dict.fromkeys(self.unknown(found['said'], known)):
            self.bad(f'« {left} » n\'est pas encore appris le jour {day} : mets-le dans {MOTS}, ou annonce-le ([[annonce]] '
                     'dans cartes.toml) si une carte l\'explique', name, row.line)
        if self.sound(found, found.get('role') if name == DIALOGUES else None) is None:
            self.bad(f'« {found["said"]} » n\'a pas de son : ajoute « {found["cle"]} » à {SONS_TSV}', name, row.line, 'L004')

    # -- questions

    def questions(self) -> None:
        name = f'{self.name}.toml'
        self.asked: dict[str, dict[str, Any]] = {}
        for key in self.deck:
            if key not in ('titre', 'annonce', 'question'):
                self.bad(f'champ inconnu « {key} » (admis : titre, [[annonce]], [[question]])', name, 0, 'L003')
        path = self.folder / name
        lines = path.read_text(encoding='utf-8').split('\n') if path.is_file() else []
        ctx = content._Ctx(self.rel(name), lines)
        entries = self.deck.get('question', [])
        for index, record in enumerate(entries if isinstance(entries, list) else [], 1):
            short = record.get('id') if isinstance(record.get('id'), str) else ''
            sub = ctx.child(f'question {short or index}', f"'{short}'" if short else None, strict=True)
            try:
                self.question(record, sub)
            except ContentError as error:
                self.bad(error.message, name, error.line, 'L003')

    def question(self, record: Mapping[str, Any], ctx: Any) -> None:
        name = f'{self.name}.toml'
        qtype = content._get(record, 'type', ctx, 'str', required=True)
        if qtype == 'texte':
            ctx.fail('type « texte » interdit ici : son correcteur efface les tons ; en attendant type = \'pinyin\', pose '
                     'un choix (type = \'qcm\')', key='type')
        if qtype != 'qcm':
            ctx.fail(f'type « {qtype} » : seul « qcm » existe dans ce lot', key='type')
        content._check_keys(record, ('id', 'type', 'enonce', 'sons', 'choix', 'indices', 'solution'), ctx, table='[[question]]')
        short = content._get(record, 'id', ctx, 'str', required=True)
        if not _QUESTION_ID_RE.match(short) or short in self.asked:
            ctx.fail(f'identifiant « {short} » : K01, K02…, chacun une fois', key='id')
        enonce = content._get(record, 'enonce', ctx, 'str', required=True, nonempty=True)
        solution = content._get(record, 'solution', ctx, 'str', required=True, nonempty=True)
        indices = content._get(record, 'indices', ctx, 'str_list', default=())
        sons = content._get(record, 'sons', ctx, 'str_list', default=())
        if len(sons) > 2:
            ctx.fail('« sons » : un ou deux sons à écouter avant de répondre', key='sons')
        entries = content._get(record, 'choix', ctx, 'table_list', required=True, nonempty=True)
        ident = f'{self.week_id}.{short}'
        order = grading.choice_order(len(entries), ident)                  # as the app shows them (part id '')
        choices, heard = [], []
        for index, entry in enumerate(entries):
            sub = ctx.child(f'{ctx.desc}, choix n° {index + 1}')
            content._check_keys(entry, ('texte', 'son', 'correct', 'retour'), sub, table='[[question.choix]]')
            son = content._get(entry, 'son', sub, 'str')
            texte = content._get(entry, 'texte', sub, 'str')
            if not son and not texte:
                sub.fail('un choix a un texte, un son, ou les deux')
            heard.append(son)
            choices.append(Choice(texte=texte or f'Son {order.index(index) + 1}',
                                  correct=content._get(entry, 'correct', sub, 'bool', default=False), erreur=None,
                                  retour=content._get(entry, 'retour', sub, 'str')))
        if not CHOICES[0] <= len(choices) <= CHOICES[1] or sum(choice.correct for choice in choices) != 1:
            ctx.fail(f'de {CHOICES[0]} à {CHOICES[1]} choix, dont un seul « correct = true »')
        if len({choice.texte for choice in choices}) < len(choices):
            ctx.fail('deux choix se lisent pareil')
        for key in [*sons, *(son for son in heard if son)]:
            self.use(key, name, ctx.line)
        for shown in (solution, *indices, *(choice.retour or '' for choice in choices)):
            self.text(shown, name, ctx.line)
        for shown in (enonce, *(choice.texte for choice in choices)):
            self.text(shown, name, ctx.line)
        if words_shown(enonce) + words_shown(solution) > CARD_WORDS:
            ctx.fail(f'énoncé et solution : {CARD_WORDS} mots au plus')
        points = float(rules.ITEM_POINTS)
        part = Part(id='', type='qcm', enonce=enonce, points=points, niveau=1, competences=(), choix=tuple(choices),
                    solution=solution)
        item = Item(id=ident, question_id=ident, jeu=None, slot_id=None, module_id=None, chapter_id=None, usage=CARD_USAGE,
                    type='qcm', niveau=1, competences=(), points=points, enonce=enonce, parts=(part,),
                    indices=tuple(indices), solution=solution)
        out = item_to_json(item)
        for choice, son in zip(out['parts'][0]['choix'], heard, strict=True):
            if son:
                choice['son'] = son
        out['sons'] = list(sons)
        self.asked[short] = {'json': out, 'used': False, 'line': ctx.line, 'heard': bool(sons) or any(heard),
                             'before': [enonce, *(choice.texte for choice in choices)]}

    def use(self, key: str, name: str, line: int) -> bool:
        self.quote(key)
        son = self.sons.get(key) or self.borrowed.get(key)
        if son is None:
            self.bad(f'son « {key} » absent de {self.sons_name}', name, line, 'L004')
            return False
        son.used = True
        return True

    # -- days and cards

    def day_json(self, day: Jour) -> dict[str, Any]:
        name = f'{self.name}.md'
        order = [etape.moment for etape in day.etapes]
        if not order:
            self.bad(f'jour {day.n} : aucune étape', name, day.line, 'L003')
        ranks = [list(MOMENTS).index(moment) for moment in order]
        if ranks != sorted(ranks) or ('seance' in order and len(set(order)) > 1):
            self.bad(f'jour {day.n} : matin, puis midi, puis soir ; ou une seule séance', name, day.line, 'L003')
        total = sum(etape.minutes for etape in day.etapes)
        if total > DAY_MINUTES:
            self.bad(f'jour {day.n} : {total} min, {DAY_MINUTES} au plus', name, day.line, 'L003')
        etapes, count = [], 0
        for index, etape in enumerate(day.etapes, 1):
            made = []
            if (etape.step == 'reviser') != (not etape.blocs):
                self.bad('réviser n\'a pas de carte, c\'est la file de l\'app' if etape.step == 'reviser'
                         else f'étape « {STEPS[etape.step]} » sans carte', name, etape.line, 'L003')
            for bloc in etape.blocs:
                count += 1
                made.append(self.card(bloc, day.n, f'{self.code}.J{day.n}.c{count:02d}'))
            short = etape.minutes if etape.step in SHORT_DAY and etape.moment != 'midi' else 0
            etapes.append({'id': f'{self.code}.J{day.n}.e{index}', 'moment': etape.moment, 'etape': etape.step,
                           'titre': STEPS[etape.step], 'duree_min': etape.minutes, 'court_min': short, 'cartes': made})
        scene = self.dialogues.get(f'{self.code}.d{day.n:02d}')
        return {'id': f'{self.code}.J{day.n}', 'n': day.n, 'titre': self.text(day.titre, name, day.line),
                'duree_min': total, 'court_min': sum(etape['court_min'] for etape in etapes), 'etapes': etapes,
                'mots': [word['cle'] for word in self.mots.values() if word['jour'] == day.n],
                'phrases': [found['cle'] for found in self.phrases.values() if found['jour'] == day.n],
                'dialogue': scene['cle'] if scene else None,
                'paires': [key for key, pair in self.paires.items() if pair['jour'] == day.n]}

    def card(self, bloc: Bloc, day: int, ident: str) -> dict[str, Any]:
        name, attrs, line = f'{self.name}.md', bloc.attrs, bloc.line

        def bad(message: str) -> None:
            self.bad(f'carte {bloc.type} : {message}', name, line, 'L003')

        def number(key: str, low: int, high: int, default: int) -> int:
            value = attrs.get(key, str(default))
            if not value.isdigit() or not low <= int(value) <= high:
                bad(f'{key}={value} : un nombre de {low} à {high}')
                return default
            return int(value)

        def flag(key: str) -> bool:
            if attrs.get(key, 'non') not in ('oui', 'non'):
                bad(f'{key}={attrs[key]} : oui ou non')
            return attrs.get(key) == 'oui'

        def listed(key: str) -> list[str]:
            values = [value for value in attrs.get(key, '').split(',') if value]
            if len(set(values)) < len(values):
                bad(f'{key} : deux fois la même valeur')
            return values

        titre = attrs.get('titre', '')
        for value in (titre, bloc.body, bloc.apres or '', *bloc.grille):
            self.text(value, name, line)
        size = words_shown(bloc.body) + words_shown(bloc.apres or '')
        if size > CARD_WORDS:
            bad(f'{size} mots, {CARD_WORDS} au plus')
        if not bloc.body and not (bloc.type in ('repeter', 'dialogue', 'recap') or attrs.get('montre')):
            bad('il manque la consigne')
        out: dict[str, Any] = {'id': ident, 'kind': bloc.type, 'label': LABELS[bloc.type]}
        if titre:
            out['titre_md'] = titre
        out['body_md'] = bloc.body
        if bloc.type in ('ecouter', 'predire', 'recap'):
            free = flag('texte')
            self.before(titre + ' ' + bloc.body, name, line, free)
            refs = listed('refs') if bloc.type == 'recap' else listed('ref')
            for ref in refs:
                question = self.asked.get(ref)
                if question is None:
                    bad(f'question « {ref} » absente de cartes.toml, ou refusée')
                    continue
                question['used'] = True
                for value in question['before']:
                    self.before(value, f'{self.name}.toml', question['line'], free)
                if bloc.type == 'ecouter' and not question['heard']:
                    bad(f'la question « {ref} » ne fait rien entendre : donne-lui « sons » ou un « son » par choix')
            full = [f'{self.week_id}.{ref}' for ref in refs]
            if bloc.type == 'recap':
                if len(refs) > 5:
                    bad('5 questions au plus')
                out['refs'] = full
            series = [key for key in ('paires', 'tons', 'prix') if attrs.get(key)]
            if bloc.type != 'recap' and len(refs) + len(series) != 1:
                bad('une seule chose à la fois : ref=K01' + (', paires=mai3-mai4, tons=zh.s.ma1,zh.s.ma2 ou prix=11-99'
                                                             if bloc.type == 'ecouter' else ''))
            elif bloc.type != 'recap' and refs:
                out['ref'] = full[0]
                if not bloc.apres:
                    bad('« --- apres --- » est obligatoire : le texte et l\'explication viennent après la réponse')
            elif series == ['prix']:
                out['serie'] = self.price_series(attrs['prix'], day, number('ecoutes', *PRICE_LISTENS, 12), bad)
            elif series:
                out['serie'] = self.series(series[0], listed(series[0]), day, number('ecoutes', *LISTENS, 20), bad)
            if bloc.apres is not None:
                out['apres_md'] = bloc.apres
        elif bloc.type in ('carte', 'repeter'):
            shown = listed('montre')
            if shown == ['mots']:
                shown = [word['cle'] for word in self.mots.values() if word['jour'] == day]
                if not shown:
                    bad(f'montre=mots : aucun mot neuf le jour {day}')
            for key in shown:
                self.show(key, day, bad)
            if shown:
                out['elements'] = shown
            if bloc.type == 'repeter':
                out['fois'] = number('fois', 1, 10, 3)
        elif bloc.type == 'dialogue':
            out['dialogue'] = self.scene(attrs['ref'], day, bad)
            passes = []
            for value in attrs['passes'].split(','):
                mode, _, times = value.partition(':')
                if mode not in PASSES or not re.fullmatch('[1-5]?', times) or (value.endswith(':')):
                    bad(f'passe « {value} » : ' + ', '.join(f'{key} ({said})' for key, said in PASSES.items())
                        + ' ; « ecoute:3 » pour trois fois')
                    continue
                passes.append({'mode': mode, 'fois': int(times or 1)})
            out['passes'] = passes
        elif bloc.type == 'dire':
            phrases, free = listed('phrases'), flag('libre')
            if bool(phrases) + bool(attrs.get('dialogue')) + free != 1:
                bad('phrases=zh.p001,zh.p006, ou dialogue=zh.d06, ou libre=oui')
            for key in phrases:
                found = self.phrases.get(key)
                if not self.quote(key) and (found is None or found['jour'] > day or found['jour'] not in self.known_days):
                    bad(f'phrase « {key} » inconnue, ou apprise après le jour {day}')
                elif found['role'] == 'entendre':
                    bad(f'« {found["chinois"]} » est une phrase à entendre, pas à dire')
            if phrases:
                out['phrases'] = phrases
            if attrs.get('dialogue'):
                out['dialogue'] = self.scene(attrs['dialogue'], day, bad)
                if attrs.get('role', 'B') not in ('A', 'B'):
                    bad(f'role={attrs["role"]} : A ou B')
                out['role'] = attrs.get('role', 'B')
            elif 'role' in attrs:
                bad('role ne va qu\'avec dialogue=')
            out['prises'] = number('prises', 1, 5, 3)
            if 'minutes' in attrs:
                out['minutes'] = number('minutes', 1, 60, 10)
            if not bloc.grille:
                bad('« --- grille --- » est obligatoire : ce que l\'étudiant coche en se réécoutant')
            out['grille_md'] = list(bloc.grille)
        return out

    def series(self, kind: str, keys: Sequence[str], day: int, listens: int, bad: Any) -> dict[str, Any]:
        """A run of short listenings: two sounds of a pair, or the four tones mixed."""
        if kind == 'paires':
            for key in keys:
                if self.quote(key):
                    continue
                pair = self.paires.get(key)
                if pair is None or pair['jour'] > day or pair['jour'] not in self.known_days:
                    bad(f'paire « {key} » inconnue dans {PAIRES}, ou prévue après le jour {day}')
            return {'type': 'paires', 'paires': list(keys), 'ecoutes': listens}
        out = []
        for key in keys:
            if not self.use(key, f'{self.name}.md', 0):
                continue
            row = (self.sons.get(key) or self.borrowed[key]).row
            tone = tone_of(row['pinyin'])
            if syllables(row['pinyin']) != 1 or not tone:
                bad(f'« {key} » ({row["pinyin"]}) : une série de tons prend des syllabes seules, avec un ton')
                continue
            out.append({'son': key, 'ton': tone, 'etiquette': TONES[tone]})
        if len({entry['ton'] for entry in out}) < 2:
            bad('une série de tons en mélange au moins deux')
        return {'type': 'tons', 'tons': out, 'ecoutes': listens}

    def price_series(self, interval: str, day: int, listens: int, bad: Any) -> dict[str, Any]:
        """The prices of an interval met by this day, those of the weeks before copied into this one."""
        found = re.fullmatch('([0-9]{1,4})-([0-9]{1,4})', interval)
        low, high = (int(found.group(1)), int(found.group(2))) if found else (1, 0)
        if not PRICE_VALUES[0] <= low <= high:
            bad(f'prix={interval} : deux nombres de {PRICE_VALUES[0]} à {PRICE_VALUES[1]}, le plus petit d\'abord (prix=11-99)')
            return {'type': 'prix', 'prix': [], 'ecoutes': listens}
        pool = []
        for value, price in sorted(self.prix.items()):
            if low <= value <= high and 0 < price['jour'] <= day and (self.quote(price['cle']) or price['jour'] in self.known_days):
                pool.append(value)
        if len(pool) < PRICES_MIN:
            bad(f'prix={interval} : {len(pool)} prix dans {PRIX} à ce jour-là, il en faut au moins {PRICES_MIN}')
        return {'type': 'prix', 'prix': pool, 'ecoutes': listens}

    def show(self, key: str, day: int, bad: Any) -> None:
        """An element that a card shows with its sound: a word, a sentence, a fragment, a form to recognise, a syllable."""
        prefix, _, rest = key.partition('.')
        found = self.word_of(key) if rest.startswith('m.') else self.phrases.get(key)
        if prefix != self.code:
            bad(f'« {key} » : une clé commence par « {self.code}. »')
        elif rest.startswith('m.') or rest.startswith('p'):
            if not self.quote(key) and (found is None or not 0 < found['jour'] <= day or found['jour'] not in self.known_days):
                bad(f'« {key} » inconnu, ou appris après le jour {day}')
        elif rest[:1] in ('f', 'r', 's'):
            self.use(key, f'{self.name}.md', 0)
        else:
            bad(f'« {key} » : montre un mot, une phrase, un fragment, une forme ou une syllabe')

    def scene(self, key: str, day: int, bad: Any) -> str:
        if self.quote(key):
            return key
        found = self.dialogues.get(key)
        if found is None or found['jour'] > day or found['jour'] not in self.known_days:
            bad(f'dialogue « {key} » inconnu, ou prévu après le jour {day}')
        return key

    # -- JSON

    def word_json(self, word: Mapping[str, Any], sentences: Sequence[Mapping[str, Any]],
                  scenes: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
        """A word, its sound (else the sentence of the day that holds it) and the words whose meaning is too close to be
        proposed next to it."""
        son, kind = self.sons.get(word['cle']), 'mot'
        if son is not None:
            son.used = True
            key: str | None = son.key
        else:
            kind = 'phrase'
            holders = [(found['jour'] > word['jour'], rank, len(found['said']), index, sound)
                       for index, (rank, found, sound) in enumerate(
                           [(0, found, self.sound(found)) for found in sentences]
                           + [(1, line, self.sound(line, line['role'])) for scene in scenes for line in
                              ({**line, 'jour': scene['jour']} for line in scene['repliques'])])
                       if self.says(found['said'], word['chinois']) and sound]
            key = min(holders)[-1] if holders else None
            if key is None:
                self.bad(f'« {word["chinois"]} » n\'a ni son ni phrase qui le dise', MOTS, word['row'].line, 'L004')
        # Every week: « Mes mots » offers the meanings of all the weeks begun next to one another.
        near = [other['cle'] for other in self.mots.values() if other is not word and other['jour'] > 0 and (
            _stems(other['fr']) & _stems(word['fr']) or other['pinyin'] == word['pinyin'])]
        return {'cle': word['cle'], 'jour': word['jour'], 'chinois': word['chinois'], 'pinyin': word['pinyin'],
                'fr_md': word['fr'], 'sens': word['sens'], 'son': key or '', 'son_de': kind, 'a_eviter': near, **({'dessin': word['dessin']} if 'dessin' in word else {})}

    def sentence_json(self, found: Mapping[str, Any], role: str | None) -> dict[str, Any]:
        out = {'chinois': found['chinois'], 'pinyin': found['pinyin'], 'fr_md': found['fr'], 'prenom': found['prenom'],
               'relue_le': found['relue_le'], 'son': self.sound(found, role) or ''}
        if found['variantes']:
            out['variantes'] = [{'choix': variant['choix'], 'chinois': variant['chinois'],
                                 'pinyin': variant['pinyin'], 'fr_md': variant['fr'],
                                 'son': self.sound({'said': variant['chinois']}, role)} for variant in found['variantes']]
        return out

    def phrase_json(self, found: Mapping[str, Any]) -> dict[str, Any]:
        return {'cle': found['cle'], 'jour': found['jour'], 'role': found['role'], 'attestee': found['attestee'],
                **self.sentence_json(found, None)}

    def line_json(self, found: Mapping[str, Any]) -> dict[str, Any]:
        return {'cle': found['cle'], 'role': found['role'], **self.sentence_json(found, found['role'])}

    def price_json(self, price: Mapping[str, Any]) -> dict[str, Any]:
        sons = []
        for key in (price['cle'], f'{price["cle"]}.2'):
            if key in self.sons:
                self.sons[key].used = True
                sons.append(key)
        if price['cle'] not in sons:
            self.bad(f'« {price["chinois"]} » n\'a pas de son : ajoute « {price["cle"]} » à {SONS_TSV}', PRIX, price['row'].line,
                     'L004')
        return {name: price[name] for name in ('cle', 'jour', 'valeur', 'chinois', 'pinyin')} | {'sons': sons}

    def pair_json(self, pair: Mapping[str, Any]) -> dict[str, Any]:
        sides = []
        for index, side in enumerate(pair['cotes'], 1):
            key = f'{self.code}.o.{pair["id"]}.{index}'
            son = self.sons.get(key)
            if son is None:
                self.bad(f'paire « {pair["id"]} » : son « {key} » absent de {self.sons_name}', PAIRES, pair['row'].line,
                         'L004')
            else:
                son.used = True
                if son.row['chinois'] != side['chinois'] or son.row['pinyin'] != side['pinyin']:
                    self.bad(f'son « {key} » : il doit dire « {side["chinois"]} » {side["pinyin"]}', self.sons_name,
                             son.row.line, 'L004')
                self.gap(son, pair['contraste'])
            sides.append({'chinois': side['chinois'], 'pinyin': side['pinyin'], 'etiquette': side['etiquette'], 'son': key,
                          **({'fr_md': self.text(side['fr'], PAIRES, pair['row'].line)} if side['fr'] else {})})
        return {'id': pair['id'], 'contraste': pair['contraste'], 'jour': pair['jour'], 'cotes': sides}

    def gap(self, son: Son, contrast: str) -> None:
        """Two tones to tell apart last as long as each other, and the melody did not move (measured on the file)."""
        if contrast != 'tons':
            return
        try:
            value = float(son.row['ecart'].replace(',', '.'))
        except ValueError:
            value = math.nan
        if not 0 <= value <= MAX_GAP:
            self.bad(f'son « {son.key} » : colonne ecart, l\'écart de hauteur mesuré après égalisation des durées, en '
                     f'demi-tons, de 0 à {str(MAX_GAP).replace(".", ",")}', self.sons_name, son.row.line, 'L004')

    def bundle(self, week: str) -> tuple[bytes, dict[str, Any]]:
        raw, table = bytearray(), {}
        for son in [*(son for son in self.sons.values() if son.used), *self.borrowed.values()]:
            row = son.row
            table[son.key] = {
                'debut': len(raw), 'octets': len(son.raw), 'duree_ms': son.ms, 'genre': son.genre, 'chinois': row['chinois'],
                'pinyin': row['pinyin'], **({'fr_md': row['francais']} if row['francais'] else {}),
                'voix': VOICES[row['voix']], 'auteur': row['auteur'], 'source': row['source'],
                'relu_le': None if row['relu_le'] == NOT_REVIEWED else row['relu_le']}
            raw += son.raw
        digest = hashlib.sha256(raw).hexdigest()
        return bytes(raw), {'chemin': f'{SONS_DIR}/{self.code}/{week}.{digest[:HASH_CHARS]}.bin', 'type': BUNDLE_TYPE,
                            'octets': len(raw), 'empreinte': digest[:PRINT_CHARS], 'table': table}

    # -- everything

    def run(self) -> dict[str, Any] | None:
        """The entry of the language in index.json, None when no week is published."""
        if not _CODE_RE.match(self.code):
            self.bad(f'dossier « {self.code} » : deux lettres attendues (zh)', '', 0, 'L001')
            return None
        self.head()
        self.licences()
        self.tables()
        self.prices()
        weeks = []
        for path in sorted((path for path in self.folder.iterdir() if path.is_dir() and path.name != 'images'),
                           key=lambda path: (len(path.name), path.name)):
            if not _WEEK_RE.match(path.name):
                self.bad(f'dossier inattendu « {path.name} » (attendu : S1, S2…)', '', 0, 'L001')
            elif (path / 'cartes.md').is_file():
                made = self.week(path)
                if made is not None:
                    weeks.append(made)
            else:
                self.note(f'{self.code}.{path.name} : pas de cartes.md, la semaine n\'est pas publiée')
        if not weeks:
            return None
        return {'code': self.code, 'titre': self.titre, 'lang': self.lang, 'voix': self.voix,
                'cases': [{'id': case['id'], 'titre': case['titre'], 'choix': [
                    {'id': choice['id'], 'chinois': choice['chinois'], 'pinyin': choice['pinyin'], 'fr_md': choice['francais']}
                    for choice in case['choix']]} for case in self.cases],
                'semaines': weeks,
                'sources': [{'id': source['id'], 'titre': source['titre'], 'auteurs': source['auteurs'],
                             'licence': source['licence'], 'licence_url': source['licence_url'] or None,
                             'url': source['url'] or None, 'usage_md': source['usage']}
                            for source in self.sources.values()], **picture(self.folder)}


_COMMON = frozenset({'parti', 'perso', 'chose', 'etre', 'avoir', 'faire'})         # words that make no two meanings close


def _stems(fr: str) -> set[str]:
    return {word[:5] for word in re.findall('[a-z]{4,}', _plain(fr))} - _COMMON


def _letters(pinyin: str) -> str:
    return ''.join(char for char in unicodedata.normalize('NFC', pinyin.lower()) if char.isalpha())


def _json_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, separators=(',', ':')) + '\n').encode('utf-8')


# --- A language whose course is not written ---------------------------------------------------------------------------

def _resumed(folder: Path) -> bool:
    path = folder / FICHE
    return path.is_file() and content.parse_toml(content.read_content_text(path, FICHE), FICHE).get('depart') == 'reprendre'


_FICHE_TEXTS = ('titre', 'nom', 'lang', 'signe', 'but', 'ecriture')
_FICHE_KEYS = {*_FICHE_TEXTS, 'rang', 'sens', 'depart', 'etapes', 'modules'}


def picture(folder: Path, name: str = illustrations.COVER) -> dict[str, str]:
    """The cover of a language, or of one of its weeks: whole in the file that names it."""
    drawing = illustrations.drawing(f'langue-{folder.name}', name, folder.parents[1])
    return {'dessin': drawing.decode('utf-8').strip()} if drawing is not None else {}


def read_fiche(folder: Path) -> dict[str, Any]:
    """The entry of `a_venir` in index.json. ContentError when the file is not as LANGUES.md, part 10, says."""
    name = f'{LANGUES_DIR}/{folder.name}/{FICHE}'
    data = content.parse_toml(content.read_content_text(folder / FICHE, name), name)

    def wrong(message: str) -> ContentError:
        return ContentError(message, name, code='L001')

    if not _CODE_RE.match(folder.name):
        raise wrong(f'dossier « {folder.name} » : deux lettres attendues (en)')
    if set(data) != _FICHE_KEYS:
        raise wrong(f'champs attendus, tous et seulement eux : {", ".join(sorted(_FICHE_KEYS))}')
    for key in _FICHE_TEXTS:
        if not isinstance(data[key], str) or not data[key].strip():
            raise wrong(f'{key} : un texte est attendu')
    if not re.fullmatch(r'[a-z]{2}(-[A-Za-z]+)*', data['lang']) or data['lang'][:2] != folder.name:
        raise wrong('lang : le code du dossier, « en » ou « en-GB »')
    if data['sens'] not in ('ltr', 'rtl') or data['depart'] not in ('reprendre', 'commencer') or type(data['rang']) is not int:
        raise wrong('sens = ltr ou rtl, depart = reprendre ou commencer, rang = un entier')
    steps = data['etapes']
    if not isinstance(steps, list) or not 2 <= len(steps) <= 6 or not all(
            isinstance(step, dict) and set(step) == {'titre', 'contenu'} and all(isinstance(v, str) and v.strip() for v in step.values())
            for step in steps):
        raise wrong('etapes : de deux à six { titre, contenu }')
    if not isinstance(data['modules'], list) or not all(isinstance(one, str) and re.fullmatch(r'[A-Z]+-\d{3}', one) for one in data['modules']):
        raise wrong('modules : une liste de modules déjà écrits, vide s\'il n\'y en a pas')
    return {'code': folder.name, 'rang': data['rang'], **{key: french(data[key].strip()) for key in _FICHE_TEXTS}, 'sens': data['sens'],
            'depart': data['depart'], 'etapes': [{key: french(step[key].strip()) for key in ('titre', 'contenu')} for step in steps],
            'modules': data['modules'], **picture(folder)}


# --- Every language -----------------------------------------------------------------------------------------------------

def check(root: Path | None = None) -> tuple[dict[str, bytes], list[str], list[str]]:
    """(files, problems, notes) of the languages of a content folder; ({}, [], []) when it has none."""
    base = (Path(root) if root is not None else Path(paths.CONTENT_DIR)) / LANGUES_DIR
    files: dict[str, bytes] = {}
    problems: list[str] = []
    notes: list[str] = []
    published, planned = [], []
    if base.is_dir():
        for folder in sorted(path for path in base.iterdir() if path.is_dir()):
            entry = None
            if (folder / 'langue.toml').is_file() or not (folder / FICHE).is_file():
                language = _Langue(folder)
                entry = language.run()
                files.update(language.files)
                problems += language.problems
                notes += language.notes
            if entry is not None:
                if (folder / FICHE).is_file():                                   # a sample: the rest of the course is still a plan
                    try:
                        entry['fiche'] = read_fiche(folder)
                    except ContentError as error:
                        problems.append(str(error))
                published.append(entry)
            elif (folder / FICHE).is_file():
                try:
                    planned.append(read_fiche(folder))
                except ContentError as error:
                    problems.append(str(error))
    if published or planned:
        planned.sort(key=lambda one: (one['rang'], one['code']))
        files[INDEX] = _json_bytes({'id': 'langues', 'langues': published, **({'a_venir': planned} if planned else {})})
    return files, problems, notes


def compile_langues(root: Path | None = None) -> dict[str, bytes]:
    """Every output file (relative path -> bytes), {} when no week is written. LanguesError when a check fails."""
    files, problems, _ = check(root)
    if problems:
        raise LanguesError(problems)
    return files


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog='python3 -m academy.tools.langues',
                                     description='Contrôle les langues, et les compile avec --out (docs/quant_academy/LANGUES.md).')
    parser.add_argument('--racine', default=None, type=Path, help='dossier de contenu (défaut : academy/content)')
    parser.add_argument('--out', default=None, type=Path, help='dossier de sortie ; sans lui, contrôles seulement')
    args = parser.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8')          # type: ignore[union-attr]
        except (AttributeError, ValueError):
            pass
    if args.racine is not None and not (args.racine / LANGUES_DIR).is_dir():
        print(f'« {args.racine} » n\'a pas de dossier {LANGUES_DIR}/ : --racine attend un dossier de contenu.', file=sys.stderr)
        return 2
    files, problems, notes = check(args.racine)
    for said in notes:
        print(f'  à savoir : {said}')
    if problems:
        print(f'Langues refusées : {len(problems)} problème(s).', file=sys.stderr)
        for problem in problems:
            print(f'  {problem}', file=sys.stderr)
        return 1
    if args.out is not None:
        from academy.tools import export_web              # late import: export_web imports this module
        export_web.write_langues(args.out, files)
    weeks = [json.loads(raw) for rel, raw in files.items() if rel.startswith(f'{LANGUES_DIR}/') and rel != INDEX]
    for week in weeks:
        first = min(day['n'] for day in week['jours'])      # what is quoted from an earlier week is not counted again
        mots, phrases, dialogues, paires, prix = (sum(item['jour'] >= first for item in week.get(kind, []))
                                                  for kind in _QUOTABLE)
        print(f'{week["id"]} : {len(week["jours"])} jour(s), {mots} mots, {phrases} phrases, '
              f'{dialogues} dialogues, {paires} paires, {f"{prix} prix, " if prix else ""}{len(week["questions"])} questions, '
              f'{len(week["sons"]["table"])} sons ({week["sons"]["octets"] / 1024:.0f} Ko).')
    if not weeks:
        print('Langues : données lues, aucune semaine à publier.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
