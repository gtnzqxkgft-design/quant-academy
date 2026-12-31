from __future__ import annotations

# Content compiler of the v2 web app (docs/quant_academy/V2.md §3).
#
#     python3 -m academy.tools.export_web --out app/public/content [--date AAAA-MM-JJ] [--racine DOSSIER]
#
# Loads the curriculum (engine/content.py, load_with_errors) and refuses to compile (exit code 1, every
# problem printed) when the content or the cards have an error, or when a program written in a question does not
# give what is written next to it (tools/programmes.py, E057 and E058). Writes:
#
# - manifest.json: type Manifest of app/src/content/types.ts (domains, departments with French labels,
#   modules with their chapters);
# - chapters/<chapter>.json: type ChapterContent, one per chapter that has a lesson, the only file read when
#   a lesson opens: cards from tools/cards.py, the questions the cards ask (one value set each), the
#   continuous reading text;
# - chapters/<chapter>.practice.json: type ChapterPractice, loaded on demand by the practice and review
#   screens: card questions (K, checkpoints) and exercises with every value set;
# - chapters/<chapter>.quiz.json: type ChapterQuiz (chapters with a quiz), loaded by the quiz screen only;
# - figures/<chapter>/<name>.svg and <name>.sombre.svg: C<n>/figures/*.svg for the light and the dark theme
#   (the app picks the file of its own theme: an <img> would follow the system's, see theme_svg);
# - classeurs/<chapter>/<name>.<hash>.csv or .xlsx: C<n>/fichiers/*, the spreadsheet files that a :::fichier card
#   offers (tools/sheets.py). The hash of the bytes is in the name: a corrected file has a new address;
# - langues/ and sons/: the languages (tools/langues.py, docs/quant_academy/LANGUES.md), nothing while none has a week.
#   They are left out of the manifest: the courses are the same bytes with and without them.
#
# The manifest lists, for each chapter, its notions and their review pools (card questions and exercises
# of that notion, every value set, never a quiz, exam or diagnostic question, never a program to write).
#
# Text meant for display is Markdown + LaTeX in `*_md` fields; app/scripts/render-content.mjs adds the
# `*_html` siblings, then writes fichiers.json (the fingerprint of every file, for the courses kept on the
# device). The output is deterministic: same content, same bytes (keys in a fixed order, files
# written in sorted order); `version` is a hash of the compiled content, `generated` the build date
# (today, or --date, or SOURCE_DATE_EPOCH). Questions are serialised by tools/web_schema.py.

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from collections.abc import Mapping, Sequence
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

from academy.engine import content, rules
from academy.engine.content import ContentError
from academy.engine.model import CARD_USAGE, Chapter, Curriculum, Item, Module
from academy.tools import cards as cards_mod
from academy.tools import donnees, illustrations, langues, programmes, salles as salles_mod, sheets
from academy.tools.web_schema import item_to_json

# Display labels (French). departements.toml keeps its historical English titres; the app shows these.
DOMAINS: tuple[tuple[str, str], ...] = (
    ('maths', 'Mathématiques et probabilités'),
    ('physique', 'Physique et espace'),
    ('info', 'Informatique'),
    ('ia', 'Intelligence artificielle'),
    ('logistique', 'Logistique et supply chain'),
    ('finance', 'Finance'),
    ('culture', 'Culture générale'),
    ('pro', 'Développement professionnel'),
)
# Department -> (French label, domain), in display order (recherche/05_synthese.md §5.1).
DEPARTMENTS: tuple[tuple[str, str, str], ...] = (
    ('MATH', 'Mathématiques', 'maths'),
    ('PROB', 'Probabilités et statistiques', 'maths'),
    ('INFO', 'Informatique et programmation', 'info'),
    ('IA', 'Intelligence artificielle', 'ia'),
    ('LOG', 'Logistique et supply chain', 'logistique'),
    ('CULT', 'Culture générale', 'culture'),
    ('FIN', 'Finance et marchés', 'finance'),
    ('QUANT', 'Finance quantitative et recherche', 'finance'),
    ('PORT', 'Gestion de portefeuille', 'finance'),
    ('HF', 'Fonds spéculatifs et stratégies', 'finance'),
    ('PRO', 'Développement professionnel et recherche', 'pro'),
    ('PHYS', 'Physique et espace', 'physique'),     # the department is the whole domain: one name
    ('REC', 'Recrutement : finance, finance quantitative et spatial', 'pro'),
)
DEPARTMENT_LABELS: Mapping[str, str] = {dept: label for dept, label, _ in DEPARTMENTS}
DEPARTMENT_DOMAINS: Mapping[str, str] = {dept: domain for dept, _, domain in DEPARTMENTS}
DEPARTMENT_ORDER: Mapping[str, int] = {dept: index for index, (dept, _, _) in enumerate(DEPARTMENTS, 1)}

# Titles of the lecon.md blocks in the reading mode (same words as the v1 lesson screen).
READING_TITLES: Mapping[str, str] = {
    'objectifs': 'Objectifs', 'definition': 'Définition', 'propriete': 'Propriété', 'exemple': 'Exemple',
    'finance': 'Application en finance', 'python': 'Python', 'methode': 'Méthode', 'attention': 'Erreur fréquente',
    'resume': 'Résumé', 'point': 'Point de contrôle', 'demonstration': 'Démonstration',
}
READING_SOLUTION = 'Résolution'
READING_OUTPUT = 'Sortie attendue :'
REFS_NONE_VERIFIED = 'Aucune source vérifiée pour ce chapitre.'
REFS_NONE = 'Aucune source : {raison}'
REFS_VERIFIED = 'vérifiée le {date}'
REFS_UNVERIFIED = 'non vérifiée'

MANIFEST = 'manifest.json'
RENDERED_FILES = 'fichiers.json'        # written by render-content.mjs: out of date as soon as the export runs again
CHAPTERS_DIR = 'chapters'
FIGURES_DIR = 'figures'
DRAWING, COVER = '_dessin', '_couverture'      # the illustration of a chapter; the one of its module, with the first chapter
PRACTICE_SUFFIX = '.practice.json'
QUIZ_SUFFIX = '.quiz.json'
DARK_SUFFIX = '.sombre.svg'
# Cards a student can put off, then find again in one list (types.ts WorkInfo).
DEFERRABLE_KINDS = ('travail', 'fichier')
# A notion needs two clean successes on value sets never seen to be « acquise » (V2.md §5): below this many
# review questions, it cannot get there through its reviews (linter W006, export summary).
NOTION_POOL_MIN = 2
# Never in a review pool: a review lasts a minute; a program takes longer and needs its Python (V2.md §4.1).
NOT_REVIEWABLE = frozenset({'code', 'ouverte'})


class ExportError(Exception):
    """The content cannot be compiled; .problems lists every reason (French lines)."""

    def __init__(self, problems: Sequence[str]) -> None:
        super().__init__('\n'.join(problems))
        self.problems = tuple(problems)


# --- Helpers -------------------------------------------------------------------------------------------------

def _json_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, separators=(',', ':')) + '\n').encode('utf-8')


_MONTHS_FR = ('janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre',
              'novembre', 'décembre')


def _french_date(iso: str) -> str:
    """'2026-12-18' -> '18 décembre 2026', '2026-12-01' -> '1er décembre 2026' (the wording of the app)."""
    try:
        found = date.fromisoformat(iso)
    except ValueError:
        return iso
    return f'{"1er" if found.day == 1 else found.day} {_MONTHS_FR[found.month - 1]} {found.year}'


def module_domain(module_id_or_department: str) -> str:
    department = module_id_or_department.split('-', 1)[0]
    if department not in DEPARTMENT_DOMAINS:
        raise ExportError([f'département « {department} » sans libellé ni domaine dans '
                           'academy/tools/export_web.py (table DEPARTMENTS)'])
    return DEPARTMENT_DOMAINS[department]


def module_phase(module_id: str) -> int:
    """Phase of a module: the hundreds digit of its number (MATH-101 -> 1)."""
    return int(module_id.split('-', 1)[1][0])


def chapter_dir(curriculum: Curriculum, chapter: Chapter) -> Path:
    return Path(curriculum.root) / 'modules' / chapter.module_id / f'C{chapter.id.rsplit(".C", 1)[1]}'


def _checkpoint_items(curriculum: Curriculum, chapter: Chapter) -> list[Item]:
    """Lesson checkpoints as items (usage 'carte'), so that they travel as Question objects."""
    if chapter.lesson is None:
        return []
    deck = curriculum.card_decks.get(chapter.id)
    return [content.checkpoint_item(checkpoint, chapter.module_id, deck) for checkpoint in chapter.lesson.checkpoints]


# --- Reading mode and references ---------------------------------------------------------------------------------

def _titled(kind: str, attrs: Mapping[str, str]) -> str:
    base = READING_TITLES[kind]
    titre = (attrs.get('titre') or '').strip()
    return f'**{base} — {titre}**' if titre else f'**{base}**'


def data_note(curriculum: Curriculum, code: str) -> str:
    """What to type to run a program whose data file is not published with the course (data/non_publiees.toml);
    '' when it reads none, or when the file is there."""
    return '\n\n'.join(donnees.note(donnee) for donnee in donnees.citees(code, Path(curriculum.root) / 'data'))


def _with_data_note(curriculum: Curriculum, card: dict[str, Any]) -> dict[str, Any]:
    note = data_note(curriculum, card.get('code') or '')
    return {**card, 'body_md': '\n\n'.join(text for text in (card.get('body_md', ''), note) if text)} if note else card


def _reading_block(curriculum: Curriculum, block: Any, properties: Mapping[str, str]) -> str:
    kind, attrs, body = block.type, block.attrs, block.body
    if kind in ('texte', 'presentation'):
        return body
    if kind == 'references':
        return ''
    if kind == 'exemple':
        statement, solution = content.split_example(body)
        return f'{_titled(kind, attrs)}\n\n{statement}\n\n**{READING_SOLUTION}**\n\n{solution}'
    if kind == 'python':
        code, sortie = content.split_python_block(body)
        text = f'**{READING_TITLES["python"]}**\n\n```python\n{code}\n```'
        if sortie is not None:
            text += f'\n\n{READING_OUTPUT}\n\n```text\n{sortie}\n```'
        note = data_note(curriculum, code)
        return f'{text}\n\n{note}' if note else text
    if kind == 'demonstration':
        target = properties.get(attrs.get('de', ''), '')
        title = f'**{READING_TITLES[kind]} — {target}**' if target else f'**{READING_TITLES[kind]}**'
        return f'{title}\n\n{body}'
    if kind == 'propriete' and attrs.get('admis'):
        reference = curriculum.references.get(attrs['admis'])
        note = cards_mod.ADMITTED.format(ref=reference.titre if reference is not None else 'une référence du cours')
        return f'{_titled(kind, attrs)}\n\n{body}\n\n{note}'
    if kind in READING_TITLES:
        return f'{_titled(kind, attrs)}\n\n{body}'
    return body


def reading_sections(curriculum: Curriculum, chapter: Chapter) -> list[dict[str, str]]:
    """The lesson as continuous Markdown, one entry per section (types.ts ReadingSection)."""
    lesson = chapter.lesson
    if lesson is None:
        return []
    properties = {block.attrs.get('id', ''): block.attrs.get('titre', '') or ''
                  for section in lesson.sections for block in section.blocks if block.type == 'propriete'}
    out = []
    for section in lesson.sections:
        parts = [_reading_block(curriculum, block, properties) for block in section.blocks]
        out.append({'id': section.id.rsplit('.', 1)[1], 'titre': section.titre,
                    'body_md': '\n\n'.join(part for part in parts if part.strip())})
    return out


def references_markdown(curriculum: Curriculum, chapter: Chapter) -> str:
    """The references block of lecon.md for the end of the chapter, without reference ids."""
    lesson = chapter.lesson
    if lesson is None:
        return ''
    lines: list[str] = []
    none_reason = ''
    verified = 0
    for citation in lesson.citations:
        if citation.ref_id is None:
            none_reason = citation.couvre
            continue
        reference = curriculum.references.get(citation.ref_id)
        if reference is None:
            continue                                  # unknown id: reported by the linter (E012)
        if reference.verifie_le:
            verified += 1
            statut = REFS_VERIFIED.format(date=_french_date(reference.verifie_le))
        else:
            statut = REFS_UNVERIFIED
        title = f'[{reference.titre}]({reference.url})' if reference.url else f'**{reference.titre}**'
        auteurs = f' ({reference.auteurs})' if reference.auteurs else ''
        lines.append(f'- {title}{auteurs} — {statut}. Couvre : {citation.couvre}')
    out = []
    if none_reason:
        out.append(REFS_NONE.format(raison=none_reason))
    if lines:
        if not verified:
            out.append(REFS_NONE_VERIFIED)
        out.append('\n'.join(lines))
    return '\n\n'.join(out)


# --- Chapters ---------------------------------------------------------------------------------------------------

def _item_types(item: Item) -> set[str]:
    return {part.type for part in item.parts} | {item.type}


def notion_of(question_id: str, competences: Sequence[str], kp_by_question: Mapping[str, str],
              notions: Sequence[Mapping[str, str]]) -> str | None:
    """The notion of a question: the one of the cards that ask it, else the only notion of the chapter
    whose competence is one of the question's (None when there is none or several)."""
    if question_id in kp_by_question:
        return kp_by_question[question_id]
    found = {notion['id'] for notion in notions if notion['competence'] in competences}
    return found.pop() if len(found) == 1 else None


def _card_refs(built: cards_mod.ChapterCards) -> list[str]:
    """Item ids asked by the cards (mission included), in card order."""
    out: list[str] = []
    for card in built.cards:
        for ref in ([card['ref']] if card.get('ref') else []) + list(card.get('refs') or ()):
            if ref not in out:
                out.append(ref)
    return out


def _practice_items(curriculum: Curriculum, chapter: Chapter) -> list[Item]:
    """Card questions (checkpoints, K) then exercises, every value set, without duplicates."""
    deck = curriculum.card_decks.get(chapter.id)
    out: dict[str, Item] = {}
    for item in [*_checkpoint_items(curriculum, chapter), *(deck.items if deck is not None else ()), *chapter.exercices]:
        out.setdefault(item.id, item)
    return list(out.values())


def section_notions(chapter: Chapter, built: cards_mod.ChapterCards, items: Sequence[Item],
                    any_skill: bool = False) -> dict[str, str]:
    """Automatically converted sections (notion '<chapter>:<section>'): question id -> the notion of the
    section whose text best matches the question (cards.section_scores), among the notions of one of its
    skills. Used for the review pools and as the fallback notion of a missed quiz question (`kp_repli`),
    never to count a right quiz answer. Questions with a notion of their own are left out.
    `any_skill`: a question whose skills no notion of the chapter carries takes the best section of all,
    so that a miss always names what to work on."""
    lesson = chapter.lesson
    if lesson is None:
        return {}
    by_id = {notion['id']: notion for notion in built.notions}
    sections = [section for section in lesson.sections
                if cards_mod.default_notion(chapter.id, section.id) in by_id]
    out: dict[str, str] = {}
    for item in items:
        if item.question_id in out or notion_of(item.question_id, _skills(item), built.kp_by_question,
                                                 built.notions) is not None:
            continue
        skills = set(_skills(item))
        candidates = [index for index, section in enumerate(sections)
                      if by_id[cards_mod.default_notion(chapter.id, section.id)]['competence'] in skills]
        if not candidates and any_skill:
            candidates = list(range(len(sections)))
        if not candidates:
            continue
        scores = cards_mod.section_scores(lesson.sections, cards_mod.item_text(item))
        position = {section.id: index for index, section in enumerate(lesson.sections)}
        best = max(candidates, key=lambda k: (scores[position[sections[k].id]], -k))
        if scores[position[sections[best].id]] > 0:
            out[item.question_id] = cards_mod.default_notion(chapter.id, sections[best].id)
    return out


def notion_pools(curriculum: Curriculum, chapter: Chapter, built: cards_mod.ChapterCards) -> dict[str, list[str]]:
    """Notion id -> item ids usable in its reviews (every value set), in authored order: the notion of the
    question (declared, asked by a card, or the only notion of its skill), else its best matching section. The
    question of a :::fichier card is left out: a review has no spreadsheet at hand."""
    pools: dict[str, list[str]] = {notion['id']: [] for notion in built.notions}
    items = [item for item in _practice_items(curriculum, chapter)
             if not _item_types(item) & NOT_REVIEWABLE and item.question_id not in built.file_questions]
    guessed = section_notions(chapter, built, items)
    for item in items:
        kp = notion_of(item.question_id, _skills(item), built.kp_by_question, built.notions)
        kp = kp or guessed.get(item.question_id)
        if kp in pools:
            pools[kp].append(item.id)
    return pools


def _skills(item: Item) -> tuple[str, ...]:
    found: list[str] = []
    for skill in item.competences + tuple(skill for part in item.parts for skill in part.competences):
        if skill not in found:
            found.append(skill)
    return tuple(found)


def _question_json(item: Item, built: cards_mod.ChapterCards) -> dict[str, Any]:
    kp = notion_of(item.question_id, _skills(item), built.kp_by_question, built.notions)
    return item_to_json(item, kp=kp)


# ---------------------------------------------------------------- module and chapter codes, in words
#
# The lessons name other modules and chapters by their codes (« le module INFO-101 », « (module MATH-101,
# chapitre C2) », « au chapitre FIN-101.C3 »): the v1 shows codes everywhere, the v2 never shows an
# internal identifier (V2.md §6). In every `*_md` field of a chapter file, outside code and formulas,
# a code becomes the title it stands for. The source text (lecon.md, read by the v1) is unchanged.

_PROTECTED = re.compile(r'```[\s\S]*?```|`[^`\n]*`|\$\$[\s\S]*?\$\$|\$[^$\n]*\$')
_CODE = r'([A-Z]{2,5}-\d{3})'
_REF_RULES: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r'\bmodule ' + _CODE + r' \(chapitre C(\d+)\)'), 'chapter'),         # module X (chapitre C2)
    (re.compile(r'\bmodule ' + _CODE + r', chapitre C(\d+)\b'), 'chapter'),           # module X, chapitre C2
    (re.compile(r'\bchapitre C(\d+) du module ' + _CODE), 'chapter-rev'),            # chapitre C4 du module X
    (re.compile(r'\bchapitre ' + _CODE + r'\.C(\d+)\b'), 'chapter'),                 # chapitre X.C3
    (re.compile(r'\b' + _CODE + r'\.C(\d+)\b(?!\.)'), 'chapter-bare'),             # X.C3 (not X.C3.L01)
    (re.compile(r'\bchapitre C(\d+)\b'), 'number'),                                  # chapitre C2 (same module)
    (re.compile(r'\b' + _CODE + r'\b(?![.\-]\w)'), 'module'),                       # X
)


def humanize_refs(curriculum: Curriculum, text: str) -> str:
    """Module and chapter codes of `text` replaced by their titles, outside code spans and formulas."""
    def chapter_title(module_id: str, number: int) -> str | None:
        module = curriculum.modules.get(module_id)
        if module is None or not 1 <= number <= len(module.chapitres):
            return None
        return module.chapitres[number - 1].titre

    def module_title(module_id: str) -> str | None:
        module = curriculum.modules.get(module_id)
        return module.titre if module is not None else None

    def prose(segment: str) -> str:
        for pattern, kind in _REF_RULES:
            def swap(match: re.Match[str], kind: str = kind) -> str:
                if kind == 'number':
                    return f'chapitre {match.group(1)}'
                if kind == 'module':
                    title = module_title(match.group(1))
                    return f'« {title} »' if title else match.group(0)
                module_id, number = ((match.group(2), match.group(1)) if kind == 'chapter-rev'
                                     else (match.group(1), match.group(2)))
                title = chapter_title(module_id, int(number))
                if title is None:
                    return match.group(0)
                return f'« {title} »' if kind == 'chapter-bare' else f'chapitre « {title} »'
            segment = pattern.sub(swap, segment)
        return segment

    out: list[str] = []
    last = 0
    for match in _PROTECTED.finditer(text):
        out.append(prose(text[last:match.start()]))
        out.append(match.group(0))
        last = match.end()
    out.append(prose(text[last:]))
    return ''.join(out)


def _humanize_fields(curriculum: Curriculum, value: Any, key: str = '') -> Any:
    """Apply humanize_refs to every string under a `*_md` key, recursively."""
    if isinstance(value, dict):
        lines = 'choix' if value.get('type') == 'ordre' and value.get('forme') == 'code' else None      # a program
        return {k: v if k == lines else _humanize_fields(curriculum, v, k) for k, v in value.items()}
    if isinstance(value, list):
        return [_humanize_fields(curriculum, v, key) for v in value]
    if isinstance(value, str) and key.endswith('_md'):
        return humanize_refs(curriculum, value)
    return value


def _figure_alt(curriculum: Curriculum, chapter: Chapter, url: str) -> str:
    """Text alternative of a figure: the <title> and <desc> of its SVG (an <img> does not expose them)."""
    path = chapter_dir(curriculum, chapter) / cards_mod.FIGURES_DIR / url.rsplit('/', 1)[1]
    try:
        text = path.read_text(encoding='utf-8')
    except OSError:
        return ''
    parts = []
    for tag in ('title', 'desc'):
        found = re.search(rf'<{tag}\b[^>]*>(.*?)</{tag}>', text, re.S)
        if found:
            value = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', found.group(1))).strip()
            if value:
                parts.append(value if value.endswith(('.', '!', '?')) else value + '.')
    return ' '.join(parts)


def _with_figure_alt(curriculum: Curriculum, chapter: Chapter, card: Mapping[str, Any] | None) -> Any:
    if card is None:
        return None
    out = dict(card)
    if out.get('figure'):
        alt = _figure_alt(curriculum, chapter, out['figure'])
        if alt:
            out['figure_alt'] = alt
    return out


def chapter_content(curriculum: Curriculum, module: Module, chapter: Chapter,
                    built: cards_mod.ChapterCards) -> dict[str, Any]:
    """ChapterContent (types.ts): what a lesson needs, and nothing else (practice_content, quiz_content)."""
    items = {item.id: item for item in _practice_items(curriculum, chapter)}
    questions: dict[str, Any] = {}
    for ref in _card_refs(built):
        item = items.get(ref)
        if item is not None:
            questions[ref] = _question_json(item, built)
    sections = [{**section, 'cards': [_with_data_note(curriculum, _with_figure_alt(curriculum, chapter, card))
                                      for card in section['cards']]}
                for section in built.sections]
    return {
        'id': chapter.id,
        'module_id': module.id,
        'titre': chapter.titre,
        'domain': module_domain(module.id),
        'duree_min': chapter.duree_min,
        'edition': built.edition,
        'objectifs_md': list(chapter.objectifs),
        'notions': list(built.notions),
        'mission': _with_figure_alt(curriculum, chapter, built.mission),
        'mission_retour_section': built.mission_retour_section,
        'sections': sections,
        'reading': reading_sections(curriculum, chapter),
        'questions': questions,
        'references_md': references_markdown(curriculum, chapter),
    }


def practice_content(curriculum: Curriculum, chapter: Chapter, built: cards_mod.ChapterCards) -> dict[str, Any]:
    """ChapterPractice (types.ts): card questions and exercises with every value set (practice, reviews)."""
    questions: dict[str, Any] = {}
    variants: dict[str, list[str]] = {}
    for item in _practice_items(curriculum, chapter):
        questions[item.id] = _question_json(item, built)
        variants.setdefault(item.question_id, []).append(item.id)
    exercices: list[str] = []
    for item in chapter.exercices:
        first = variants[item.question_id][0]
        if first not in exercices:
            exercices.append(first)
    return {'id': chapter.id, 'questions': questions, 'variants': variants, 'exercices': exercices}


def quiz_content(chapter: Chapter, built: cards_mod.ChapterCards) -> dict[str, Any] | None:
    """ChapterQuiz (types.ts): the pool and the v1 draw rules (engine/assessment.draw_quiz_items)."""
    if chapter.quiz is None:
        return None
    guessed = section_notions(chapter, built, chapter.quiz.pool, any_skill=True)
    return {
        'id': chapter.id,
        'duree_min': chapter.quiz.duree_min,
        'n_questions': chapter.quiz.n_questions or rules.QUIZ_QUESTIONS,
        'seuil': rules.QUIZ_PASS_PCT / 100.0,
        'max_qcm': rules.QUIZ_MAX_QCM,
        'min_niveau2': rules.QUIZ_MIN_LEVEL2,
        'delais_h': list(rules.QUIZ_COOLDOWN_H),
        'competences': list(chapter.competences),
        'pool': [item.id for item in chapter.quiz.pool],
        'questions': {item.id: _quiz_question_json(item, built, guessed) for item in chapter.quiz.pool},
    }


def _quiz_question_json(item: Item, built: cards_mod.ChapterCards, guessed: Mapping[str, str]) -> dict[str, Any]:
    """A quiz question; without a notion of its own, `kp_repli` names the section it best matches (the notion
    a miss sends to the reviews; a right answer counts for no notion)."""
    out = _question_json(item, built)
    if out.get('kp') is None and item.question_id in guessed:
        out['kp_repli'] = guessed[item.question_id]
    return out


def _drawing(curriculum: Curriculum, module: Module, chapter: Chapter | None = None) -> bytes | None:
    return illustrations.drawing(module.id, chapter.id.rpartition('.')[2] if chapter else illustrations.COVER, curriculum.root)


def _drawn(drawn: bytes | None) -> dict[str, str]:
    """The fingerprint of an illustration, as in fichiers.json: the app asks for this very version of it."""
    return {'dessin': hashlib.sha256(drawn).hexdigest()[:16]} if drawn is not None else {}


def _chapter_info(curriculum: Curriculum, module: Module, chapter: Chapter, built: cards_mod.ChapterCards | None) -> dict[str, Any]:
    pools = notion_pools(curriculum, chapter, built) if built is not None else {}
    return {
        'id': chapter.id,
        'titre': chapter.titre,
        'duree_min': chapter.duree_min,
        'n_cards': len(built.cards) if built is not None else 0,
        'hand_written': bool(built.hand_written) if built is not None else False,
        'edition': built.edition if built is not None else 0,
        'has_quiz': chapter.quiz is not None,
        'n_exercices': len({item.question_id for item in chapter.exercices}),
        'notions': [{**notion, 'pool': pools.get(notion['id'], [])} for notion in built.notions] if built else [],
        'travaux': _works(curriculum, built) if built is not None else [],
        **(_drawn(_drawing(curriculum, module, chapter)) if built is not None else {}),
    }


def _works(curriculum: Curriculum, built: cards_mod.ChapterCards) -> list[dict[str, Any]]:
    """The personal works and the spreadsheet cards of a chapter: what « à faire hors de l'app » lists without
    opening the chapter."""
    out = []
    for section in built.sections:
        for card in section['cards']:
            if card['kind'] not in DEFERRABLE_KINDS:
                continue
            work = {'id': card['id'], 'kind': card['kind'], 'titre_md': card.get('titre_md', '')}
            if card.get('duree_min'):
                work['duree_min'] = card['duree_min']
            if card.get('grille_md'):
                work['criteres'] = len(card['grille_md'])
            out.append(_humanize_fields(curriculum, work))
    return out


def _module_info(curriculum: Curriculum, module: Module, built: Mapping[str, cards_mod.ChapterCards]
                 ) -> dict[str, Any]:
    return {
        'id': module.id,
        'titre': module.titre,
        'departement': module.departement,
        'domain': module_domain(module.departement),
        'phase': module_phase(module.id),
        'niveau': module.niveau,
        'heures': module.heures,
        'statut': module.statut,
        'optionnel': bool(module.optionnel),
        'relu': bool(module.relu),
        'mois_debut': module.mois_debut,
        'prerequis': list(module.prerequis),
        'objectifs': list(module.objectifs),
        'chapitres': [] if module.statut == 'fiche' else [_chapter_info(curriculum, module, chapter, built.get(chapter.id))
                                                          for chapter in module.chapitres],
        **(_drawn(_drawing(curriculum, module)) if module.chapitres and module.chapitres[0].id in built else {}),
    }


def _departments(curriculum: Curriculum) -> list[dict[str, Any]]:
    ids = set(curriculum.departments) | {module.departement for module in curriculum.modules.values()}
    unknown = sorted(dept for dept in ids if dept not in DEPARTMENT_LABELS)
    if unknown:
        raise ExportError([f'département « {dept} » sans libellé français ni domaine dans '
                           'academy/tools/export_web.py (table DEPARTMENTS)' for dept in unknown])
    return [{'id': dept, 'label': DEPARTMENT_LABELS[dept], 'domain': DEPARTMENT_DOMAINS[dept],
             'order': DEPARTMENT_ORDER[dept]} for dept in sorted(ids, key=DEPARTMENT_ORDER.__getitem__)]


# --- Figures -----------------------------------------------------------------------------------------------------

_SCHEME_RE = re.compile(r'@media\s*\(\s*prefers-color-scheme\s*:\s*(light|dark)\s*\)\s*\{')


def theme_svg(text: str, *, dark: bool) -> str:
    """The SVG for one theme: its `@media (prefers-color-scheme: …)` blocks resolved (the block of the theme
    is kept without its wrapper, the other one is removed). Inside an <img>, such a query follows the
    system, not the theme chosen in the app; resolved at build, the app shows the file of its own theme."""
    out: list[str] = []
    index = 0
    for found in _SCHEME_RE.finditer(text):
        if found.start() < index:
            continue
        depth, cursor = 1, found.end()
        while cursor < len(text) and depth:
            depth += {'{': 1, '}': -1}.get(text[cursor], 0)
            cursor += 1
        if depth:
            break                                      # unbalanced: left as written
        out.append(text[index:found.start()])
        if (found.group(1) == 'dark') == dark:
            out.append(text[found.end():cursor - 1].strip())
        index = cursor
    out.append(text[index:])
    return ''.join(out)


# The hue of a subject in its figures: (a line or a dot, the flat of an area), for the light and the dark theme. The
# lines pass 4.5:1 on the ground of a figure. One hue only: light and dark areas keep their meaning without it.
FIGURE_INKS: Mapping[str, tuple[tuple[str, str], tuple[str, str]]] = {
    'maths': (('#2F6391', '#7FA6CC'), ('#9DC1E2', '#6FA0CC')),
    'physique': (('#4A5AA0', '#93A0D6'), ('#B9BFE6', '#8A97D0')),
    'info': (('#1F6B73', '#6FB3B8'), ('#86CDD0', '#58A5AB')),
    'ia': (('#9A4A33', '#DB937A'), ('#EFA48A', '#CF7B5F')),
    'logistique': (('#5F6B2E', '#A9B56E'), ('#C3CF8A', '#94A257')),
    'culture': (('#6B4562', '#BD97B3'), ('#D9B8D0', '#A97F9F')),
    'finance': (('#2B6B52', '#7DB898'), ('#9ED3B9', '#62A585')),
    'pro': (('#7A6033', '#C6A96F'), ('#DCC69C', '#B7995C')),
}
_SHAPE_RE = re.compile(r'<(?:path|rect|circle|ellipse|line|polyline|polygon|g)\b[^>]*currentColor[^>]*>')
_ATTRIBUTE_RE = re.compile(r'(?<![\w-])(fill|stroke|fill-opacity|stroke-width)="([^"]*)"')
_RULE_RE = re.compile(r'([^{}]+)\{([^{}]*)\}')
_TEXT_RE = re.compile(r'font-|text-anchor|(?:^|;)\s*color\s*:')
_THICK = 2.2                                                       # from this width on, a line is the subject of the figure


def _declared(body: str) -> dict[str, str]:
    return {name.strip(): value.strip() for name, _, value in (one.partition(':') for one in body.split(';')) if value}


def _tint(said: Mapping[str, str], line: str, flat: str) -> dict[str, str]:
    """What the hue changes in a drawing style: an area, a dot, a thick line. Nothing for an axis or a thin line."""
    filled, tint = said.get('fill') == 'currentColor', {}
    share = float(said.get('fill-opacity', '1'))
    if filled:
        tint['fill'] = flat if share < 0.5 else line
        if share < 0.5:
            tint['fill-opacity'] = f'{min(0.85, share * 2.2):.2g}'
    if said.get('stroke') == 'currentColor' and (filled or float(said.get('stroke-width', '1').removesuffix('px')) >= _THICK):
        tint['stroke'] = line
    return tint


def tint_svg(text: str, domain: str, *, dark: bool) -> str:
    """The figure in the hue of its subject. A figure is drawn in one ink (`currentColor`), by named styles or by the
    attributes of its shapes; its areas, its dots and its thick lines take the hue here, its words, its axes and its thin
    lines keep the ink. The files of the chapters stay as they are. `text`: the figure of one theme (theme_svg)."""
    inks = FIGURE_INKS.get(domain)
    if inks is None:
        return text
    line, flat = inks[1 if dark else 0]
    head, end, body = text.rpartition('</style>')
    rules = []
    for selector, said in _RULE_RE.findall(re.sub(r'/\*.*?\*/', '', head[head.find('<style>') + 7:] if end else '', flags=re.S)):
        tint = {} if '@' in selector or _TEXT_RE.search(said) else _tint(_declared(said), line, flat)
        if tint:
            rules.append(f'{selector.strip()} {{ {"; ".join(f"{name}: {value}" for name, value in tint.items())}; }}')

    def shape(found: re.Match[str]) -> str:
        tag = found.group(0)
        for name, value in _tint(dict(_ATTRIBUTE_RE.findall(tag)), line, flat).items():
            tag = re.sub(rf'(?<![\w-]){name}="[^"]*"', f'{name}="{value}"', tag, count=1)
        return tag
    body = _SHAPE_RE.sub(shape, body)
    return head + ('\n    ' + '\n    '.join(rules) + '\n  ' if rules else '') + end + body


def _parcours(curriculum: Curriculum) -> list[dict[str, Any]]:
    """The learning paths (parcours.toml). The app follows them as they are: a module it does not know, or one
    listed twice, stops the export (the linter also checks the order of the prerequisites)."""
    problems = [f'{content.PARCOURS_FILE} : parcours « {path.id} », module « {module_id} » '
                + ('inconnu' if module_id not in curriculum.modules else 'présent deux fois')
                for path in curriculum.parcours for k, module_id in enumerate(path.modules)
                if module_id not in curriculum.modules or module_id in path.modules[:k]]
    if problems:
        raise ExportError(problems)
    return [{'id': path.id, 'titre': path.titre, 'groupe': path.groupe, 'publie': path.publie,
             'promesse': path.promesse, 'acquis': list(path.acquis), 'modules': list(path.modules)} for path in curriculum.parcours]


# --- Compilation -------------------------------------------------------------------------------------------------

def compile_content(curriculum: Curriculum, errors: Sequence[ContentError] = (),
                    generated: str | None = None) -> dict[str, bytes]:
    """Every output file (relative path -> bytes). Raise ExportError when the content or the cards have
    an error."""
    parcours = _parcours(curriculum)
    salles = salles_mod.lire(Path(curriculum.root))
    problems = [str(error) for error in errors]
    problems += [f'{salles_mod.SALLES_FILE} : {found}' for found in salles_mod.problemes(curriculum, salles)]
    built: dict[str, cards_mod.ChapterCards] = {}
    for module in curriculum.modules.values():
        for chapter in module.chapitres:
            if chapter.lesson is None:
                continue
            result, found = cards_mod.compile_chapter(curriculum, chapter)
            if found or result is None:
                problems += [str(problem) for problem in found]
                continue
            built[chapter.id] = result
            # Runs every program of the chapter in one child process; web_schema then reads the results it kept.
            deck = curriculum.card_decks.get(chapter.id)
            questions = [*(deck.items if deck is not None else ()), *chapter.exercices,
                         *(chapter.quiz.pool if chapter.quiz is not None else ())]
            problems += [f'{found.item.source_file}: {found}' for found in programmes.check(questions)
                         if not found.code.startswith('W')]
    if problems:
        raise ExportError(problems)
    files: dict[str, bytes] = {}
    for module in curriculum.modules.values():
        for chapter in module.chapitres:
            if chapter.id in built:
                cards = built[chapter.id]
                files[f'{CHAPTERS_DIR}/{chapter.id}.json'] = _json_bytes(_humanize_fields(
                    curriculum, chapter_content(curriculum, module, chapter, cards)))
                files[f'{CHAPTERS_DIR}/{chapter.id}{PRACTICE_SUFFIX}'] = _json_bytes(_humanize_fields(
                    curriculum, practice_content(curriculum, chapter, cards)))
                quiz = quiz_content(chapter, cards)
                if quiz is not None:
                    files[f'{CHAPTERS_DIR}/{chapter.id}{QUIZ_SUFFIX}'] = _json_bytes(_humanize_fields(curriculum, quiz))
                directory = chapter_dir(curriculum, chapter) / cards_mod.FIGURES_DIR
                if directory.is_dir():
                    for path in sorted(directory.glob('*.svg')):
                        text = path.read_text(encoding='utf-8')
                        for dark, suffix in ((False, '.svg'), (True, DARK_SUFFIX)):
                            files[f'{FIGURES_DIR}/{chapter.id}/{path.stem}{suffix}'] = tint_svg(
                                theme_svg(text, dark=dark), DEPARTMENT_DOMAINS[module.departement], dark=dark).encode('utf-8')
                # Among the figures of the chapter, so that they are kept offline with it, by every version of the app.
                for name, drawn in ((DRAWING, _drawing(curriculum, module, chapter)),
                                    (COVER, _drawing(curriculum, module) if chapter is module.chapitres[0] else None)):
                    if drawn is not None:
                        files[f'{FIGURES_DIR}/{chapter.id}/{name}.svg'] = drawn
                for name, compiled in cards.files.items():
                    files[compiled] = (chapter_dir(curriculum, chapter) / sheets.FILES_DIR / name).read_bytes()
    body = {
        'domains': [{'id': domain, 'label': label} for domain, label in DOMAINS],
        'departments': _departments(curriculum),
        'parcours': parcours,
        'salles': salles_mod.pour_app(curriculum, salles),
        'quiz_delais_h': list(rules.QUIZ_COOLDOWN_H),
        'modules': [_module_info(curriculum, module, built) for module in curriculum.modules.values()],
    }
    digest = hashlib.sha256()
    for rel in sorted(files):
        digest.update(rel.encode('utf-8') + b'\0')
        digest.update(hashlib.sha256(files[rel]).digest())
    digest.update(_json_bytes(body))
    manifest = {'version': digest.hexdigest()[:rules.CONTENT_HASH_HEX_CHARS],
                'generated': generated or build_date()}
    manifest.update(body)
    files[MANIFEST] = _json_bytes(manifest)
    return files


def build_date(override: str | None = None) -> str:
    """ISO date of the build: --date, else SOURCE_DATE_EPOCH (reproducible builds), else today (UTC)."""
    if override:
        return date.fromisoformat(override).isoformat()
    epoch = os.environ.get('SOURCE_DATE_EPOCH', '').strip()
    if epoch.isdigit():
        return datetime.fromtimestamp(int(epoch), tz=timezone.utc).date().isoformat()
    return datetime.now(tz=timezone.utc).date().isoformat()


def write_files(out: Path, files: Mapping[str, bytes]) -> None:
    """Replace manifest.json, chapters/, figures/ and classeurs/ under `out`, and remove the fichiers.json of the former
    ones (nothing else there is touched)."""
    out.mkdir(parents=True, exist_ok=True)
    for name in (CHAPTERS_DIR, FIGURES_DIR, sheets.PUBLISHED_DIR):
        if (out / name).is_dir():
            shutil.rmtree(out / name)
    for name in (MANIFEST, RENDERED_FILES):
        (out / name).unlink(missing_ok=True)
    _write(out, files)


def _write(out: Path, files: Mapping[str, bytes]) -> None:
    for rel in sorted(files):
        path = out / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(files[rel])


def write_langues(out: Path, files: Mapping[str, bytes]) -> None:
    """Replace langues/ and sons/ under `out` (tools/langues.py)."""
    for name in (langues.LANGUES_DIR, langues.SONS_DIR):
        if (out / name).is_dir():
            shutil.rmtree(out / name)
    _write(out, files)


def export(out: Path, root: Path | None = None, generated: str | None = None) -> dict[str, bytes]:
    curriculum, errors = content.load_with_errors(root)
    files = compile_content(curriculum, errors, generated=generated)
    try:
        spoken = langues.compile_langues(Path(curriculum.root))
    except langues.LanguesError as error:
        raise ExportError(error.problems) from None
    write_files(out, files)
    write_langues(out, spoken)
    return {**files, **spoken}


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog='python3 -m academy.tools.export_web',
                                     description='Compile le cursus en JSON pour l\'app v2 (docs/quant_academy/V2.md §3).')
    parser.add_argument('--out', required=True, type=Path, help='dossier de sortie, ex. app/public/content')
    parser.add_argument('--date', default=None, help='date de génération AAAA-MM-JJ (défaut : aujourd\'hui)')
    parser.add_argument('--racine', default=None, type=Path, help='dossier de contenu (défaut : academy/content)')
    parser.add_argument('--enregistrer', action='store_true', help='enregistre les résultats des programmes avec NumPy ou pandas')
    args = parser.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8')          # type: ignore[union-attr]
        except (AttributeError, ValueError):
            pass
    try:
        files = export(args.out, args.racine, build_date(args.date))
    except ExportError as error:
        print(f'Export refusé : {len(error.problems)} problème(s) dans le contenu.', file=sys.stderr)
        for problem in error.problems:
            print(f'  {problem}', file=sys.stderr)
        return 1
    if args.enregistrer:
        print(f'{programmes.record()} programme(s) avec NumPy ou pandas : résultats enregistrés.')
    chapters = sum(1 for rel in files if rel.startswith(CHAPTERS_DIR + '/') and rel.count('.') == 2)
    figures = sum(1 for rel in files if rel.startswith(FIGURES_DIR + '/'))
    workbooks = sum(1 for rel in files if rel.startswith(sheets.PUBLISHED_DIR + '/'))
    manifest = json.loads(files[MANIFEST])
    print(f'Contenu compilé dans {args.out} : version {manifest["version"]}, {len(manifest["modules"])} modules, '
          f'{chapters} chapitres, {figures} figures, {workbooks} fichier(s) de tableur.')
    weeks = sum(1 for rel in files if rel.startswith(langues.SONS_DIR + '/'))
    if weeks:
        print(f'Langues : {weeks} semaine(s), avec leurs sons.')
    notions = [notion for module in manifest['modules'] for chapter in module['chapitres'] for notion in chapter['notions']]
    thin = [notion['id'] for notion in notions if len(notion['pool']) < NOTION_POOL_MIN]
    if thin:
        print(f'{len(thin)} notion(s) sur {len(notions)} ont moins de {NOTION_POOL_MIN} questions de révision : '
              'elles ne peuvent pas devenir acquises par les révisions (ajouter des exercices ou des jeux de valeurs).')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
