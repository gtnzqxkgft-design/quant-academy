from __future__ import annotations

# Module and chapter codes in the text of the v2 chapter files (academy/tools/export_web.py,
# humanize_refs): the v2 never shows an internal identifier (docs/quant_academy/V2.md §6), so a code
# named in a lesson becomes the title it stands for, outside code spans and formulas. lecon.md (read
# by the v1) is not changed.

import json
import re

import pytest

from academy.engine import content
from academy.engine.model import Curriculum
from academy.tools import export_web


@pytest.fixture(scope='module')
def curriculum() -> Curriculum:
    return content.load_curriculum()


@pytest.mark.parametrize(('source', 'expected'), [
    ('que tu verras dans le module INFO-101.',
     'que tu verras dans le module « Python 1 : environnement, variables, types et conditions ».'),
    ('du module MATH-101 (chapitre C1) : augmenter', 'du chapitre « Nombres, priorités et fractions » : augmenter'),
    ('car $1 + R > 0$ (module MATH-101, chapitre C2). Quand', 'car $1 + R > 0$ (chapitre « Puissances et racines »). Quand'),
    ('au chapitre C4 du module INFO-101 : lis-le',
     'au chapitre « Premiers pas : listes, boucles, fonctions et fichiers CSV » : lis-le'),
    ('Au chapitre FIN-101.C1, tu as vu', 'Au chapitre « Actions, obligations, ETF et indices », tu as vu'),
    ('les modules INFO-102 et INFO-103 reprennent',
     'les modules « Python 2 : boucles et fonctions » et « Python 3 : listes, dictionnaires et fichiers » reprennent'),
    ('voir le chapitre C2.', 'voir le chapitre 2.'),
])
def test_codes_become_titles(curriculum: Curriculum, source: str, expected: str) -> None:
    assert export_web.humanize_refs(curriculum, source) == expected


@pytest.mark.parametrize('kept', [
    'Lance `python -m academy lab start INFO-101.C3.L01`.',
    '```\npython INFO-101.C4.L02.py\n```',
    'Le module XYZ-999 est inconnu.',
    '$MATH-101$',
])
def test_code_formulas_and_unknown_codes_are_kept(curriculum: Curriculum, kept: str) -> None:
    assert export_web.humanize_refs(curriculum, kept) == kept


def test_only_display_fields_change(curriculum: Curriculum) -> None:
    value = {'body_md': 'module FIN-101', 'reponse': 'FIN-101', 'list_md': ['FIN-101.C2'], 'nested': {'titre_md': 'INFO-101'}}
    out = export_web._humanize_fields(curriculum, value)
    assert out == {'body_md': 'module « Introduction aux marchés financiers »', 'reponse': 'FIN-101',
                   'list_md': ['« Fonctionnement d\'une bourse »'],
                   'nested': {'titre_md': '« Python 1 : environnement, variables, types et conditions »'}}


def test_no_module_code_is_left_in_the_displayed_text(curriculum: Curriculum) -> None:
    files = export_web.compile_content(curriculum, generated='2026-12-16')
    protected = re.compile(r'```[\s\S]*?```|`[^`\n]*`|\$\$[\s\S]*?\$\$|\$[^$\n]*\$')
    left: list[str] = []

    def walk(value: object, key: str, where: str) -> None:
        if isinstance(value, dict):
            for k, v in value.items():
                walk(v, k, where)
        elif isinstance(value, list):
            for v in value:
                walk(v, key, where)
        elif isinstance(value, str) and key.endswith('_md'):
            for code in re.findall(r'\b[A-Z]{2,5}-\d{3}\b', protected.sub(' ', value)):
                left.append(f'{where}: {code}')

    for rel, data in files.items():
        if rel.startswith('chapters/'):
            walk(json.loads(data), '', rel)
    assert left == []
