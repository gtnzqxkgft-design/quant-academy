from __future__ import annotations

import csv
import re
import tomllib
from pathlib import Path

import pytest

from academy.tools import illustrations as il

ROOT = Path(__file__).resolve().parents[2] / 'academy/content'
OWN = 'images'                                       # the words of one language alone: langues/<code>/images
FILES = sorted([*(ROOT / 'illustrations').glob('*/*.svg'), *ROOT.glob(f'langues/*/{OWN}/*.svg')])
INKS = sorted(il.PALETTE)[:6]
GOOD = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300"><rect width="480" height="300" fill="{INKS[5]}"/>'
        + ''.join(f'<circle cx="{20 * k}" cy="40" r="6" fill="{c}"/>' for k, c in enumerate(INKS * 4)) + '</svg>')


def test_every_drawing_on_disk_respects_the_charter():
    faults = {str(f.relative_to(ROOT)): p for f in FILES if (p := il.problems(f.read_text(encoding='utf-8'), f.parent.name in (il.WORDS, OWN)))}
    assert not faults, faults


def test_every_drawing_belongs_to_something_that_exists():
    words: dict[str, set[str]] = {}
    for table in ROOT.glob('langues/*/mots.tsv'):
        with table.open(encoding='utf-8') as f:
            words[table.parent.name] = {il.word_name(x['francais']) for x in csv.DictReader(f, delimiter='\t')}
    for f in FILES:
        folder, name = f.parent.name, f.stem
        if folder == il.WORDS:
            assert any(name in of for of in words.values()), f
        elif folder == OWN:
            assert name in words[f.parents[1].name] and not (ROOT / 'illustrations' / il.WORDS / f.name).exists(), f
        elif folder.startswith('langue-'):
            assert (ROOT / 'langues' / folder[7:]).is_dir() and re.fullmatch(r'couverture|S\d+', name), f
        else:
            chapters = tomllib.loads((ROOT / 'modules' / folder / 'module.toml').read_text(encoding='utf-8'))['chapitre']
            assert name == il.COVER or f'{folder}.{name}' in {c['id'] for c in chapters}, f


def test_no_two_drawings_are_the_same():
    seen: dict[str, Path] = {}
    for f in FILES:
        text = f.read_text(encoding='utf-8')
        assert text not in seen, (f, seen[text])
        seen[text] = f


def test_a_good_drawing_passes():
    assert il.problems(GOOD, False) == []


@pytest.mark.parametrize('before, after', [
    ('<circle', '<script/><circle'), (f'fill="{INKS[0]}"', 'fill="#FF00FF"'), (f'fill="{INKS[0]}"', 'onclick="x()"'), ('</svg>', '<text>mot</text></svg>'),
    ('</svg>', 'mot</svg>'), ('480 300', '100 100'), ('</svg>', ''), ('<rect width="480"', '<rect width="20"'), (f'fill="{INKS[0]}"', 'style="fill:url(http://x)"')])
def test_a_bad_drawing_is_refused(before, after):
    assert il.problems(GOOD.replace(before, after, 1), False)


def test_a_word_keeps_its_first_meaning():
    assert (il.word_name('eau ; jus'), il.word_name('œuf (de poule)'), il.word_name("porte d'entrée")) == ('eau', 'oeuf', 'porte-d-entree')
