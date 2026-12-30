from __future__ import annotations

# The tools of the finance courses (docs/quant_academy/V2.md §3.3 and §3.4): the « fichier » card and its spreadsheet
# file (academy/tools/sheets.py, rule E056), the « travail » card and its checklist, the « ordre » question, and the
# fields `groupe` and `publie` of parcours.toml.
#
# Every example that the documentation gives to the authors is compiled here as it is written there: only the notion,
# the skill and the number of the question are replaced by those of the test chapter (MATH-101.C1, whose cards are the
# fixture of test_export_web.py).

import dataclasses
import io
import json
import re
import shutil
import subprocess
import tomllib
import zipfile
from fractions import Fraction
from pathlib import Path
from typing import Any

import pytest

from academy import paths
from academy.engine import content, grading, mathparse
from academy.engine.content import ContentError
from academy.tools import cards, export_web, golden_web, sheets, validate
from test_export_web import CARTES_MD, CARTES_TOML, CH, DATE, _broken, check_object, tree  # noqa: F401

DOCS = [(name, (paths.ROOT / 'docs' / 'quant_academy' / name).read_text(encoding='utf-8')) for name in ('V2.md', 'AUTHORING.md')]
KP = f'{CH}:priorites'
FOLDER = 'modules/MATH-101/C1/fichiers'

CSV = '\ufeffdate;client;montant\n2025-03-04;Dupré;1250,50\n2025-04-02;Morel;80\n'.encode()


def workbook(*, creator: str = 'openpyxl', extra: tuple[str, ...] = ()) -> bytes:
    """A minimal .xlsx: enough for the checks of sheets.py, no third-party library needed."""
    out = io.BytesIO()
    with zipfile.ZipFile(out, 'w') as book:
        parts = {'[Content_Types].xml': '<Types/>', 'xl/workbook.xml': '<workbook/>',
                 'docProps/core.xml': f'<cp:coreProperties><dc:creator>{creator}</dc:creator></cp:coreProperties>',
                 **dict.fromkeys(extra, 'x')}
        for name, text in parts.items():
            book.writestr(zipfile.ZipInfo(name), text)                  # no date of today: the same bytes at each call
    return out.getvalue()


QUESTION = """
[[question]]
id = 'MATH-101.C1.K06'
type = 'nombre'
niveau = 1
competences = ['MATH-101:fractions']
enonce = '''Dans ventes-2025.csv, quel est le total des montants de mars, en euros ?'''
reponse = '1250.50'
verif = { calcul = '1250.50' }
unite = '€'
solution = '''Seule la première ligne est en mars : $1250{,}50$.'''

[[question.piege]]
reponse = '1330.50'
erreur = 'calcul:filtre_oublie'
retour = '''As-tu gardé seulement le mois de mars ?'''
"""

FICHIER = f""":::fichier nom=ventes-2025.csv ref=K06 kp={KP} titre="Un an de ventes" corrige=ventes-2025-corrige.xlsx
Additionne les montants du mois de mars.
--- apres ---
`SOMME.SI.ENS` additionne les montants d'une période.
:::
"""
TRAVAIL = """:::travail duree=30 titre="Ton parcours"
Enregistre-toi une fois, sans lire.
--- grille ---
- L'enregistrement dure entre 75 et 100 secondes.
- Chaque étape contient un fait vérifiable.
- La dernière phrase dit quel poste tu cherches.
--- apres ---
Garde l'enregistrement.
:::
"""


@pytest.fixture(scope='module')
def base(tree: Path, tmp_path_factory: pytest.TempPathFactory) -> Any:  # noqa: F811
    """The fixture chapter with one more question (K06), loaded once: the tests change its cards and its files."""
    root = _broken(tree, tmp_path_factory.mktemp('outils'), toml=CARTES_TOML + QUESTION, md=CARTES_MD)
    curriculum, errors = content.load_with_errors(root)
    assert [str(error) for error in errors] == []
    return curriculum


def _md(blocks: str) -> str:
    return CARTES_MD.replace(':::recap refs=K02,E01', blocks + '\n:::recap refs=K02,E01')


def _files(root: Path, files: dict[str, bytes]) -> None:
    folder = root / FOLDER
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir()
    for name, raw in files.items():
        (folder / name).write_bytes(raw)


SALES = {'ventes-2025.csv': CSV, 'ventes-2025-corrige.xlsx': workbook()}


def _built(base: Any, blocks: str, files: dict[str, bytes]) -> tuple[Any, list[tuple[str, str]]]:
    """The cards of the chapter with these blocks at the end of its first section, and what is wrong with them."""
    _files(Path(base.root), files)
    built, found = cards.compile_chapter(base, base.chapter(CH), _md(blocks))
    return built, [(problem.code, problem.message) for problem in found]


def _tree(tree: Path, tmp_path: Path, blocks: str, toml: str, files: dict[str, bytes]) -> Path:  # noqa: F811
    root = _broken(tree, tmp_path, toml=CARTES_TOML + toml, md=_md(blocks))
    _files(root, files)
    return root


def _errors(root: Path) -> list[tuple[str, str]]:
    """What the linter says of the module of the fixture chapter."""
    return [(issue.code, issue.message) for issue in validate.validate(root, module_id='MATH-101', execute=False)
            if issue.severity == 'erreur']


def _compile(root: Path) -> tuple[dict[str, bytes], dict[str, Any], dict[str, Any]]:
    curriculum, errors = content.load_with_errors(root)
    assert [str(error) for error in errors] == []
    files = export_web.compile_content(curriculum, errors, generated=DATE)
    manifest = json.loads(files['manifest.json'])
    chapter = next(c for m in manifest['modules'] for c in m['chapitres'] if c['id'] == CH)
    return files, json.loads(files[f'chapters/{CH}.json']), chapter


def _card(chapter: dict[str, Any], kind: str) -> dict[str, Any]:
    return next(card for section in chapter['sections'] for card in section['cards'] if card['kind'] == kind)


# --- The three tools together, through the linter and the export ------------------------------------------------

def test_a_chapter_with_the_three_tools_is_lint_clean_and_matches_types_ts(tree: Path, tmp_path: Path) -> None:  # noqa: F811
    root = _tree(tree, tmp_path, '\n'.join((FICHIER, TRAVAIL, ASK)), QUESTION + ORDRE, SALES)
    assert _errors(root) == []
    files, chapter, info = _compile(root)
    problems: list[str] = []
    for kind in ('fichier', 'travail'):
        check_object(_card(chapter, kind), 'Card', kind, problems)
    check_object(info, 'ChapterInfo', 'manifeste', problems)
    check_object(chapter, 'ChapterContent', 'chapitre', problems)
    assert problems == []

    card = _card(chapter, 'fichier')
    assert (card['label'], card['ref'], card['kp']) == ('FICHIER', f'{CH}.K06', KP)
    assert card['fichier'] == {'nom': 'ventes-2025.csv', 'chemin': card['fichier']['chemin'], 'octets': len(CSV), 'type': 'csv'}
    assert re.fullmatch(rf'classeurs/{CH}/ventes-2025\.[0-9a-f]{{8}}\.csv', card['fichier']['chemin'])
    assert files[card['fichier']['chemin']] == CSV and files[card['corrige']['chemin']] == workbook()

    work = _card(chapter, 'travail')
    assert (work['kp'], work['label'], work['duree_min'], len(work['grille_md'])) == ('', 'TRAVAIL PERSONNEL', 30, 3)
    assert cards.is_action(card) and 'ref' not in work and not cards.is_action(work)     # never counted as a question asked
    assert info['travaux'] == [
        {'id': card['id'], 'kind': 'fichier', 'titre_md': 'Un an de ventes'},
        {'id': work['id'], 'kind': 'travail', 'titre_md': 'Ton parcours', 'duree_min': 30, 'criteres': 3}]

    part = chapter['questions'][f'{CH}.K07']['parts'][0]
    assert part['type'] == 'ordre' and [c['texte_md'] for c in part['choix']] == ['Parenthèses', 'Puissances', 'Produits', 'Sommes']
    assert part['pieges'][0]['reponse'] == '4 avant 3'

    # In the reviews: the order to find, never the question that needs a spreadsheet.
    pool = next(notion['pool'] for notion in info['notions'] if notion['id'] == KP)
    assert f'{CH}.K07' in pool and not any(item.startswith(f'{CH}.K06') for notion in info['notions'] for item in notion['pool'])

    # The files are written next to the chapters; those of the previous build go away.
    out = tmp_path / 'sortie'
    (out / 'classeurs' / CH).mkdir(parents=True)
    (out / 'classeurs' / CH / 'ancien.12345678.csv').write_bytes(b'x')
    export_web.write_files(out, files)
    assert sorted(path.name for path in (out / 'classeurs' / CH).iterdir()) == sorted(
        card[key]['chemin'].rsplit('/', 1)[1] for key in ('fichier', 'corrige'))

    # Without cards, nothing offers the files.
    (root / 'modules' / 'MATH-101' / 'C1' / 'cartes.md').unlink()
    assert sum(code == 'E056' and 'pas de cartes.md' in message for code, message in _errors(root)) == 2


# --- « fichier » ----------------------------------------------------------------------------------------------

def test_a_corrected_file_has_a_new_address() -> None:
    before, after = (sheets.published(CH, 'ventes-2025.csv', raw) for raw in (CSV, CSV + b'2025-05-01;Petit;10\n'))
    assert before['chemin'] != after['chemin'] and before['nom'] == after['nom']


@pytest.mark.parametrize('blocks', [f':::carte kp={KP} ref=K06\nEncore.\n:::\n', ':::recap refs=K06\n:::\n'])
def test_the_question_of_a_file_is_asked_with_the_file_only(base: Any, blocks: str) -> None:
    assert _built(base, FICHIER, SALES)[1] == []
    _, found = _built(base, FICHIER + '\n' + blocks, SALES)
    assert [code for code, message in found if 'seule sa carte' in message] == ['E020'], found


def test_one_file_can_serve_several_cards(base: Any) -> None:
    built, found = _built(base, FICHIER + '\n' + TRAVAIL.replace('duree=30', 'duree=30 fichier=ventes-2025.csv'), SALES)
    assert found == [] and len(built.files) == 2


@pytest.mark.parametrize('change, code, words', [
    (('nom=ventes-2025.csv ', ''), 'E020', '« nom » absent'),
    (('ref=K06 ', ''), 'E020', '« ref » absent'),
    (('ref=K06', 'ref=K01'), 'E020', 'se tape'),
    (('ref=K06', 'ref=E01'), 'E020', 'question de cartes.toml'),
    (('nom=ventes-2025.csv', 'nom=absent.csv'), 'E012', 'absent.csv » absent de modules/MATH-101/C1/fichiers/'),
    (('nom=ventes-2025.csv', 'nom=ventes-2025.pdf'), 'E056', 'extension non admise'),
    (('corrige=ventes-2025-corrige.xlsx', 'corrige=ventes-2025.csv'), 'E020', 'un autre fichier'),
    (('Additionne les montants du mois de mars.\n', ''), 'E020', 'vide'),
    ((' corrige=ventes-2025-corrige.xlsx', ''), 'E056', 'aucune carte ne propose ce fichier'),
])
def test_each_broken_file_card_is_reported(base: Any, change: tuple[str, str], code: str, words: str) -> None:
    assert change[0] in FICHIER
    _, found = _built(base, FICHIER.replace(*change), SALES)
    assert any(got == code and words in message for got, message in found), found


@pytest.mark.parametrize('name, raw, words', [
    ('ventes.csv', CSV, None),
    ('classeur.xlsx', workbook(), None),
    ('Ventes 2025.csv', CSV, 'nom de fichier à simplifier'),
    ('ventes_é.csv', CSV, 'nom de fichier à simplifier'),
    ('../ventes.csv', CSV, 'nom de fichier à simplifier'),
    ('ventes.xls', CSV, 'extension non admise'),
    ('ventes.xlsm', workbook(), 'extension non admise'),
    ('ventes.csv', b'', 'fichier vide'),
    ('ventes.csv', CSV + b'x' * sheets.MAX_BYTES, 'le maximum est 200 Ko'),
    ('ventes.csv', CSV[3:], 'avec BOM'),
    ('ventes.csv', '\ufeffdate;montant\nmars;12'.encode('utf-16'), 'pas en UTF-8'),
    ('ventes.csv', CSV.replace(b';', b','), 'point-virgule, pas par une virgule'),
    ('ventes.csv', CSV.replace(b'1250,50', b'1250.50'), 'ligne 2 : « 1250.50 » s\'écrit avec une virgule décimale'),
    ('ventes.csv', CSV.replace(b'1250,50', b'1 250,50'), 'ligne 2 : « 1 250,50 » s\'écrit sans espace'),
    ('ventes.csv', CSV.replace(b'Morel;80', b'Morel;80;7'), 'ligne 3 : 4 colonne(s) au lieu de 3'),
    ('ventes.csv', '\ufeffdate;montant\n'.encode(), 'au moins une ligne de données'),
    ('classeur.xlsx', b'PK\x03\x04 faux', 'n\'est pas un classeur .xlsx'),
    ('classeur.xlsx', workbook(extra=('xl/vbaProject.bin',)), 'macro'),
    ('classeur.xlsx', workbook(extra=('xl/externalLinks/externalLink1.xml',)), 'autre classeur'),
    ('classeur.xlsx', workbook(creator='Une personne'), 'nom d\'auteur'),
])
def test_file_checks_speak_french(name: str, raw: bytes, words: str | None) -> None:
    found = sheets.file_problems(name, raw)
    assert (found == []) if words is None else any(words in message for message in found), found


def test_a_file_dirty_on_purpose_says_so_on_its_card(base: Any) -> None:
    dirty = {'ventes-2025.csv': CSV.replace(b'1250,50', b'1250.50').replace(b'Morel;80', b'Morel')}
    card = FICHIER.replace(' corrige=ventes-2025-corrige.xlsx', '')
    _, found = _built(base, card, dirty)
    assert {code for code, _ in found} == {'E056'} and any('brut=oui' in message for _, message in found)
    assert _built(base, card.replace(' ref=', ' brut=oui ref='), dirty)[1] == []


# --- « travail » ----------------------------------------------------------------------------------------------

def test_a_personal_work_can_offer_a_model_to_fill_in(base: Any) -> None:
    built, found = _built(base, TRAVAIL.replace('duree=30', 'duree=30 fichier=modele.xlsx'), {'modele.xlsx': workbook()})
    card = next(card for card in built.cards if card['kind'] == 'travail')
    assert found == [] and built.files == {'modele.xlsx': card['fichier']['chemin']} and card['grille_md']


@pytest.mark.parametrize('change, words', [
    (('duree=30 ', ''), '« duree » absent'),
    (('duree=30', 'duree=2'), 'un entier de 5 à 600'),
    ((' titre="Ton parcours"', ''), '« titre » absent'),
    (('duree=30', f'duree=30 kp={KP}'), 'kp'),
    (('- La dernière phrase dit quel poste tu cherches.\n', ''), '2 critère(s) dans la grille, attendu 3 à 6'),
    (('- Chaque étape', '- L\'enregistrement dure entre 75 et 100 secondes.\n- Chaque étape'), 'deux critères identiques'),
    (('- Chaque étape', '- ' + 'long ' * 40 + '\n- Chaque étape'), 'trop long'),
    (('--- grille ---\n', ''), 'sans grille'),
    (('--- grille ---', '--- apres ---\nPlus tard.\n--- grille ---'), 'une seule grille'),
    (('Enregistre-toi une fois, sans lire.\n', ''), 'vide'),
])
def test_each_broken_personal_work_is_an_e020(base: Any, change: tuple[str, str], words: str) -> None:
    assert change[0] in TRAVAIL
    _, found = _built(base, TRAVAIL.replace(*change), {})
    assert any(code == 'E020' and words in message for code, message in found), found


def test_the_checklist_belongs_to_personal_works(base: Any) -> None:
    _, found = _built(base, f':::carte kp={KP}\nTexte.\n--- grille ---\n- a\n- b\n- c\n:::\n', {})
    assert any(code == 'E020' and 'réservé au bloc travail' in message for code, message in found), found


# --- « ordre » ------------------------------------------------------------------------------------------------

ORDRE = """
[[question]]
id = 'MATH-101.C1.K07'
type = 'ordre'
niveau = 1
competences = ['MATH-101:fractions']
enonce = '''Range ces opérations, de la première à la dernière.'''
elements = ['''Parenthèses''', '''Puissances''', '''Produits''', '''Sommes''']
solution = '''On descend l'échelle des priorités.'''

[[question.piege]]
reponse = '4 avant 3'
erreur = 'priorite:addition_avant_multiplication'
retour = '''Que vaut $2 + 3 \\times 4$ ?'''
"""
ASK = f':::carte kp={KP} ref=K07\nLes priorités, dans l\'ordre.\n:::\n'


def _order_errors(tree: Path, tmp_path: Path, toml: str) -> list[tuple[str, str]]:  # noqa: F811
    """What the linter says of one question, in a chapter whose cards ask it."""
    root = _tree(tree, tmp_path, ASK.replace('K07', 'K06'), toml.replace('.K07', '.K06'), {})
    shutil.rmtree(root / FOLDER)
    return _errors(root)


@pytest.mark.parametrize('change, code, words', [
    ((", '''Sommes'''", ''), 'E034', '3 élément(s) à ranger, il en faut de 4 à 6'),
    (("'''Sommes'''", "'''Puissances'''"), 'E034', 'en double'),
    (("'''Sommes'''", "'''" + 'mot ' * 30 + "'''"), 'E034', 'trop long'),
    (("'4 avant 3'", "'3 avant 4'"), 'E032', ''),
    (("'4 avant 3'", "'5 avant 1'"), 'E032', ''),
    (("elements = ['''Parenthèses''', '''Puissances''', '''Produits''', '''Sommes''']\n", ''), 'E003', 'elements'),
])
def test_each_broken_order_question_is_reported(tree: Path, tmp_path: Path, change: tuple[str, str], code: str, words: str) -> None:  # noqa: F811
    assert change[0] in ORDRE
    found = _order_errors(tree, tmp_path, ORDRE.replace(*change))
    assert any(got == code and words in message for got, message in found), found


def test_the_first_order_is_stable_and_never_right() -> None:
    for count in (4, 5, 6):
        for number in range(300):
            order = grading.start_order(count, f'{CH}.K{number}')
            assert sorted(order) == list(range(count)) and list(order) != list(range(count))
            assert order == grading.start_order(count, f'{CH}.K{number}')


# --- What the documentation gives to copy -----------------------------------------------------------------------

def _blocks(kind: str) -> list[tuple[str, str]]:
    out = []
    for name, text in DOCS:
        for found in re.findall(rf'^(:::{kind} [^\n]*\n.*?\n:::)$', text, flags=re.M | re.S):
            out.append((name, found))
    return out


@pytest.mark.parametrize('kind, count', [('fichier', 2), ('travail', 2)])
def test_the_card_examples_of_the_documentation_compile(base: Any, kind: str, count: int) -> None:
    examples = _blocks(kind)
    assert [name for name, _ in examples] == ['V2.md', 'AUTHORING.md'] and len(examples) == count
    for name, text in examples:
        block = re.sub(r'ref=\S+', 'ref=K06', re.sub(r'kp=\S+', f'kp={KP}', text)) + '\n'
        files = {file: workbook() if file.endswith('.xlsx') else CSV for file in re.findall(r'(?:nom|corrige|fichier)=(\S+)', text)}
        built, found = _built(base, block, files)
        assert found == [], name
        assert [card['kind'] for card in built.cards].count(kind) == 1 and set(built.files) == set(files)


def test_the_order_examples_of_the_documentation_compile(tree: Path, tmp_path: Path) -> None:  # noqa: F811
    seen = []
    for name, text in DOCS:
        for block in re.findall(r'^```toml\n(.*?)^```$', text, flags=re.M | re.S):
            if "type = 'ordre'" not in block or "forme = 'code'" in block:      # lines of code: test_programmes.py
                continue
            assert len(tomllib.loads(block)['question']) == 1
            toml = re.sub(r"^id = '.*'$", f"id = '{CH}.K07'", block, flags=re.M)
            toml = re.sub(r"^competences = .*$", "competences = ['MATH-101:fractions']", toml, flags=re.M)
            assert _order_errors(tree, tmp_path / name, '\n' + toml) == [], name
            seen.append(name)
    assert seen == ['V2.md', 'AUTHORING.md']


def test_the_path_example_and_the_csv_recipe_of_the_documentation() -> None:
    text = dict(DOCS)['V2.md']
    block = next(b for b in re.findall(r'^```toml\n(.*?)^```$', text, flags=re.M | re.S) if '[[parcours]]' in b)
    assert set(tomllib.loads(block)['parcours'][0]) == {'id', 'titre', 'groupe', 'publie', 'promesse', 'acquis', 'modules'}
    recipe = next(b for b in re.findall(r'^```python\n(.*?)^```$', text, flags=re.M | re.S) if 'utf-8-sig' in b)
    written = io.BytesIO()

    class Kept(io.TextIOWrapper):
        def close(self) -> None:
            self.flush()

    import csv
    exec(recipe, {'csv': csv, 'open': lambda _name, _mode, **options: Kept(written, **options)})      # noqa: S102
    assert sheets.file_problems('ventes-2025.csv', written.getvalue()) == []


# --- parcours.toml ----------------------------------------------------------------------------------------------

def _paths(root: Path, text: str) -> list[tuple[str, str]]:
    (root / 'parcours.toml').write_text(text, encoding='utf-8')
    return [(issue.code, issue.message) for issue in validate.validate(root, execute=False)
            if issue.severity == 'erreur' and issue.path == 'parcours.toml']


def _path(identifier: str, *extra: str, modules: str = "'MATH-101'") -> str:
    return '\n'.join(['[[parcours]]', f"id = '{identifier}'", f"titre = '''{identifier}'''", *extra, f'modules = [{modules}]', '', ''])


def test_a_path_can_wait_unpublished_with_all_its_checks(tree: Path, tmp_path: Path) -> None:  # noqa: F811
    root = _broken(tree, tmp_path)
    marches, ops = "groupe = '''Marchés'''", "groupe = '''Opérations'''"
    good = _path('quant', marches) + _path('port', ops, 'publie = false') + _path('sites', ops)
    assert _paths(root, good) == []
    curriculum, _ = content.load_with_errors(root)
    assert [(path.id, path.groupe, path.publie) for path in curriculum.parcours] == [
        ('quant', 'Marchés', True), ('port', 'Opérations', False), ('sites', 'Opérations', True)]
    shipped = json.loads(export_web.compile_content(curriculum, (), generated=DATE)['manifest.json'])['parcours']
    assert [(path['id'], path['groupe'], path['publie']) for path in shipped] == [
        ('quant', 'Marchés', True), ('port', 'Opérations', False), ('sites', 'Opérations', True)]

    # Not published: the same checks as the others.
    assert [code for code, _ in _paths(root, _path('quant') + _path('port', 'publie = false', modules="'MATH-101', 'MATH-999'"))] == ['E010']
    # Nothing to choose, then a group cut in two.
    assert [code for code, _ in _paths(root, _path('port', 'publie = false'))] == ['E003']
    cut = _paths(root, _path('quant', marches) + _path('port', ops) + _path('credit', marches))
    assert [code for code, _ in cut] == ['E014'] and 'coupé en deux' in cut[0][1]
    # A misspelt or mistyped field.
    for wrong in ('publié = false', "publie = 'non'", 'groupe = 3'):
        (root / 'parcours.toml').write_text(_path('quant', wrong), encoding='utf-8')
        try:
            _, errors = content.load_with_errors(root)
        except ContentError as error:
            errors = (error,)
        assert errors, wrong


def test_the_real_paths_are_grouped_and_quant_stays_first() -> None:
    curriculum, errors = content.load_with_errors()
    assert list(errors) == [] and dataclasses.is_dataclass(curriculum)
    assert curriculum.parcours[0].id == 'quant' and curriculum.parcours[0].publie


# --- the examples of the answer fields ---------------------------------------------------------------------------------

def _shown_examples() -> dict[str, set[Any]]:
    """Every answer written as an example by the app: under an empty field (MathInput.tsx) or in a message of the engine
    (mathparse.py), read as an answer of its type."""
    field = (paths.ROOT / 'app' / 'src' / 'ui' / 'MathInput.tsx').read_text(encoding='utf-8')
    engine = (paths.ROOT / 'academy' / 'engine' / 'mathparse.py').read_text(encoding='utf-8')
    texts = re.findall(r"'(Par exemple [^']*)'", field)
    assert len(texts) >= 3
    texts += [line.split('#')[0] for line in engine.split('\n') if re.search(r"exemple|Écris|sépare|s'écrit|Pour réunir", line)]
    out: dict[str, set[Any]] = {'ensemble': set(), 'fraction': set()}
    for text in texts:
        for found in re.findall(r'\{[^{}]*\}|[\[\]][^\[\]{}]* ; [^\[\]{}]*[\[\]]', text):
            try:
                out['ensemble'].add(mathparse.parse_set(found))
            except mathparse.ParseError:
                continue                                                 # « {…} » in a message, not an answer
        for one, other in re.findall(r'Par exemple (\d+) ; (\d+)', text):
            out['ensemble'].add(mathparse.parse_labels(f'{one} ; {other}'))
        out['fraction'].update(Fraction(found) for found in re.findall(r'-?\d+/\d+', text))
    return out


def _questions() -> list[tuple[str, Any]]:
    """(module id, item) of everything the app asks."""
    out = [(group, item) for group, items in golden_web.collect_items(content.load_curriculum()).items() for item in items]
    assert len(out) > 3000
    return out


def test_no_example_shown_under_a_field_is_the_answer_of_a_question() -> None:
    """« Par exemple {1 ; 2} » stood under the field of a question whose answer was {1 ; 2}."""
    shown = _shown_examples()
    assert mathparse.parse_set('{7 ; 9}') in shown['ensemble'] and Fraction(7, 19) in shown['fraction']
    given = []
    for _, item in _questions():
        for part in item.parts:
            if part.type == 'ensemble' and mathparse.parse_set(part.reponse or '') in shown['ensemble']:
                given.append(item.id)
            if (part.type == 'fraction' or part.forme == grading.PROBABILITE) and Fraction(part.reponse or '0') in shown['fraction']:
                given.append(item.id)
    assert given == []


def test_the_questions_on_numbered_lines_ask_for_numbers_only() -> None:
    """A student who has never written a set of solutions answers « 1 ; 4 »: the finance chapters use the form « numeros »,
    each line of the list on its own line, and never ask for braces."""
    seen = 0
    for module, item in _questions():
        if module not in ('FIN-102', 'FIN-103', 'PRO-104', 'PRO-107', 'REC-101'):
            continue
        for part in item.parts:
            if part.type != 'ensemble':
                continue
            seen += 1
            text = f'{item.enonce or ""}\n\n{part.enonce}' if part.enonce != item.enonce else part.enonce
            assert part.forme == grading.NUMEROS, item.id
            assert 'accolade' not in text and re.search(r'(?:^|\n\n)1\. .+\n2\. ', text), item.id
    assert seen >= 30


def test_git_keeps_the_files_offered_for_download_byte_for_byte() -> None:
    """`academy/content/** text eol=lf` once applied to the workbooks too: git would have stored a broken .xlsx."""
    root = Path(__file__).resolve().parents[2]
    files = sorted(str(path.relative_to(root)) for path in paths.CONTENT_DIR.glob('modules/*/C*/fichiers/*'))
    assert len(files) >= 17
    if shutil.which('git') is None or not (root / '.git').exists():
        pytest.skip('no git here')
    told = subprocess.run(['git', 'check-attr', 'text', '--', *files], cwd=root, capture_output=True, encoding='utf-8', check=True).stdout
    assert [line for line in told.splitlines() if not line.endswith(': text: unset')] == []
