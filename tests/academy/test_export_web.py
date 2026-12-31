from __future__ import annotations

# Content compiler of the v2 app (docs/quant_academy/V2.md §3): academy/tools/export_web.py,
# academy/tools/cards.py and app/scripts/render-content.mjs.
#
# - The export runs on the real content tree (once per module, two compilations to check that the
#   bytes and the card ids are stable) and every JSON object is checked against the interfaces of
#   app/src/content/types.ts (keys, required keys, primitive types and literal unions).
# - A copy of the real tree receives a hand-written cartes.toml + cartes.md for MATH-101.C1 (the
#   example of recherche/05_synthese.md §6.3); the linter and the export are run on it, then each
#   test breaks one thing (unknown ref, undeclared notion, invalid K question, quiz question...).
# - render-content.mjs runs when Node and app/node_modules are present (skipped otherwise).

import dataclasses
import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any

import pytest

from academy import paths
from academy.engine import content, rules
from academy.engine.model import Parcours
from academy.tools import cards, export_web, manip, manip_maths, validate

REPO_ROOT = Path(__file__).resolve().parents[2]
TYPES_TS = REPO_ROOT / 'app' / 'src' / 'content' / 'types.ts'
RENDER = REPO_ROOT / 'app' / 'scripts' / 'render-content.mjs'
DATE = '2026-12-16'
CH = 'MATH-101.C1'
CARD_ID_RE = re.compile(r'(?P<chapter>[A-Z]+-[0-9]{3}\.C[0-9]+)\.(?P<section>S[0-9]+)\.c[0-9]{2}\Z')


# --- types.ts -----------------------------------------------------------------------------------------------

def _types() -> tuple[dict[str, dict[str, tuple[str, bool]]], dict[str, set[str]]]:
    """Interfaces (name -> field -> (type text, optional)) and literal unions (alias -> values) of types.ts."""
    text = re.sub(r'//[^\n]*', '', TYPES_TS.read_text(encoding='utf-8'))
    interfaces: dict[str, dict[str, tuple[str, bool]]] = {}
    for found in re.finditer(r'export interface (\w+) \{\n(.*?)\n\}', text, re.S):
        fields = {}
        for line in found.group(2).split('\n'):
            line = line.split('//', 1)[0].strip()
            if not line:
                continue
            field = re.fullmatch(r'(\w+)(\??): (.+);', line)
            assert field is not None, line
            fields[field.group(1)] = (field.group(3).strip(), field.group(2) == '?')
        interfaces[found.group(1)] = fields
    aliases: dict[str, set[str]] = {}
    for found in re.finditer(r'export type (\w+) =(.*?);', text, re.S):
        body = re.sub(r'//[^\n]*', '', found.group(2))
        values = re.findall(r"'([^']*)'", body)
        if values:
            aliases[found.group(1)] = set(values)
    return interfaces, aliases


INTERFACES, ALIASES = _types()


def _check_value(value: Any, type_text: str, where: str, problems: list[str]) -> None:
    inline = re.fullmatch(r'(\{.*\})(\[\])?', type_text)                        # { mot: string; donne: string[] }[]
    if inline is not None:
        name = inline.group(1)
        INTERFACES.setdefault(name, {field: (text.strip(), mark == '?') for field, mark, text in re.findall(
            r'(\w+)(\??): ([^;}]+)', name)})
        for index, item in enumerate(value if inline.group(2) else [value]):
            check_object(item, name, f'{where}[{index}]' if inline.group(2) else where, problems)
        return
    options = [option.strip() for option in type_text.split('|')] if '<' not in type_text else [type_text]
    if value is None:
        if 'null' not in options:
            problems.append(f'{where} : null non admis ({type_text})')
        return
    options = [option for option in options if option != 'null']
    literal = [option[1:-1] for option in options if option.startswith("'")]
    if literal:                                                  # 'inf', or a number as well: number | 'inf'
        if value not in literal and not any(_accepts(value, option) for option in options if not option.startswith("'")):
            problems.append(f'{where} : {value!r} hors de {literal}')
        return
    if len(options) != 1:
        if not any(_accepts(value, option) for option in options):
            problems.append(f'{where} : {value!r} ne correspond pas à {type_text}')
        return
    option = options[0]
    record = re.fullmatch(r'Record<string, ([\w\[\]]+)>', option)
    if record is not None:
        if not isinstance(value, dict):
            problems.append(f'{where} : objet attendu')
            return
        for key, item in value.items():
            _check_value(item, record.group(1), f'{where}[{key}]', problems)
        return
    if option.endswith('[]'):
        if not isinstance(value, list):
            problems.append(f'{where} : tableau attendu')
            return
        for index, item in enumerate(value):
            _check_value(item, option[:-2], f'{where}[{index}]', problems)
        return
    if option.startswith('Exclude<'):
        base = re.fullmatch(r"Exclude<(\w+), '(\w+)'>", option)
        assert base is not None
        allowed = ALIASES[base.group(1)] - {base.group(2)}
        if value not in allowed:
            problems.append(f'{where} : {value!r} hors de {sorted(allowed)}')
        return
    if option in INTERFACES:
        check_object(value, option, where, problems)
    elif option in ALIASES:
        if value not in ALIASES[option]:
            problems.append(f'{where} : {value!r} hors de {option}')
    elif not _accepts(value, option):
        problems.append(f'{where} : {value!r} n\'est pas {option}')


def _accepts(value: Any, option: str) -> bool:
    if option == 'string':
        return isinstance(value, str)
    if option == 'number':
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if option == 'boolean':
        return isinstance(value, bool)
    if option.endswith('[]'):
        return isinstance(value, list) and all(_accepts(item, option[:-2]) for item in value)
    if option.isdecimal():                                       # a literal: 1 | 2 | 3
        return isinstance(value, int) and not isinstance(value, bool) and value == int(option)
    raise AssertionError(f'type inconnu {option}')


def check_object(value: Any, interface: str, where: str, problems: list[str]) -> None:
    if not isinstance(value, dict):
        problems.append(f'{where} : objet {interface} attendu')
        return
    fields = INTERFACES[interface]
    for key in value:
        if key not in fields:
            problems.append(f'{where} : clé {key!r} absente de {interface}')
    for key, (type_text, optional) in fields.items():
        if key not in value:
            if not optional and not key.endswith('_html'):
                problems.append(f'{where} : clé {key!r} obligatoire ({interface})')
            continue
        _check_value(value[key], type_text, f'{where}.{key}', problems)


# --- Fixtures -----------------------------------------------------------------------------------------------

@pytest.fixture(scope='module')
def real() -> dict[str, Any]:
    curriculum, errors = content.load_with_errors()
    assert list(errors) == []
    first = export_web.compile_content(curriculum, errors, generated=DATE)
    again = export_web.compile_content(content.load_with_errors()[0], (), generated='2027-01-02')
    return {'curriculum': curriculum, 'files': first, 'again': again,
            'json': {rel: json.loads(data) for rel, data in first.items() if rel.endswith('.json')}}


def _chapters(real: dict[str, Any], kind: str = '') -> dict[str, dict[str, Any]]:
    """Chapter files by chapter id: the lessons (kind ''), or the 'practice' or 'quiz' files."""
    suffix = f'.{kind}.json' if kind else '.json'
    return {rel.split('/')[1][:-len(suffix)]: data for rel, data in real['json'].items()
            if rel.startswith('chapters/') and rel.endswith(suffix) and rel.split('/')[1].count('.') == 1 + suffix.count('.')}


def _spreadsheets(chapter: dict[str, Any]) -> set[str]:
    """The compiled spreadsheet files that the cards of a chapter offer."""
    return {card[key]['chemin'] for card in _cards(chapter) for key in ('fichier', 'corrige') if key in card}


def _interface(rel: str) -> str:
    if rel == 'manifest.json':
        return 'Manifest'
    return {'practice': 'ChapterPractice', 'quiz': 'ChapterQuiz'}.get(rel.split('.')[-2], 'ChapterContent')


def _quiz(chapter: Any) -> tuple[Any, ...]:
    return tuple(chapter.quiz.pool) if chapter.quiz is not None else ()


def _graded_items(curriculum: Any) -> tuple[Any, ...]:
    """Every quiz, exam and diagnostic item of the curriculum."""
    out: list[Any] = []
    for module in curriculum.modules.values():
        for chapter in module.chapitres:
            out += list(_quiz(chapter)) + list(chapter.diagnostic)
        if module.examen is not None:
            out += [item for slot in module.examen.slots for item in slot.items]
    for diagnostic in curriculum.diagnostics.values():
        out += list(diagnostic.items)
    return tuple(out)


def _cards(chapter: dict[str, Any]) -> list[dict[str, Any]]:
    out = [chapter['mission']] if chapter['mission'] else []
    return out + [card for section in chapter['sections'] for card in section['cards']]


CARTES_TOML = """[[notion]]
id = 'MATH-101.C1:priorites'
titre = '''Ordre des priorités opératoires'''
competence = 'MATH-101:fractions'

[[notion]]
id = 'MATH-101.C1:carre-du-negatif'
titre = '''Carré d'un nombre négatif'''
competence = 'MATH-101:fractions'

[[notion]]
id = 'MATH-101.C1:variations-successives'
titre = '''Variations successives'''
competence = 'MATH-101:pourcentages'

[[question]]
id = 'MATH-101.C1.K01'
type = 'qcm'
niveau = 1
competences = ['MATH-101:fractions']
enonce = '''On tape $2 + 3 \\times 4$ sur une calculette de base, puis sur une calculatrice scientifique. L'une affiche $20$, l'autre $14$. Quel résultat suit la convention des mathématiciens ?'''
solution = '''La multiplication passe avant l'addition : $2 + 3 \\times 4 = 2 + 12 = 14$.'''

[[question.choix]]
texte = '''$14$'''
correct = true

[[question.choix]]
texte = '''$20$'''
erreur = 'priorite:addition_avant_multiplication'
retour = '''Cette machine a calculé dans l'ordre de frappe. Quelle opération passe en premier ?'''

[[question.choix]]
texte = '''Les deux se valent'''
erreur = 'notion:convention_ignoree'
retour = '''Une expression écrite doit avoir une seule valeur pour tout le monde. Qu'est-ce qui le garantit ?'''

[[question]]
id = 'MATH-101.C1.K02'
type = 'nombre'
niveau = 1
competences = ['MATH-101:fractions']
enonce = '''Calcule $<<a>> + <<b>> \\times <<c>>^2$. Donne un entier.'''
reponse = '<<r>>'
verif = { calcul = '<<a>> + <<b>> * <<c>>^2' }
solution = '''Le carré d'abord : $<<c>>^2 = <<s>>$. Puis la multiplication : $<<b>> \\times <<s>> = <<p>>$. Enfin l'addition : $<<a>> + <<p>> = <<r>>$.'''

[[question.piege]]
reponse = '<<w1>>'
erreur = 'priorite:addition_avant_multiplication'
retour = '''As-tu commencé par l'addition ? Quelle opération passe avant elle ?'''

[[question.piege]]
reponse = '<<w2>>'
erreur = 'priorite:carre_sur_le_produit'
retour = '''Dans $<<b>> \\times <<c>>^2$, le carré porte-t-il sur le produit ou seulement sur $<<c>>$ ?'''

[[question.jeu]]
valeurs = { a = '5', b = '2', c = '3', s = '9', p = '18', r = '23', w1 = '63', w2 = '41' }

[[question.jeu]]
valeurs = { a = '4', b = '3', c = '2', s = '4', p = '12', r = '16', w1 = '28', w2 = '40' }

[[question.jeu]]
valeurs = { a = '1', b = '5', c = '2', s = '4', p = '20', r = '21', w1 = '24', w2 = '101' }

[[question]]
id = 'MATH-101.C1.K03'
type = 'qcm'
niveau = 1
competences = ['MATH-101:fractions']
enonce = '''Que vaut $-3^2$ ?'''
solution = '''La puissance passe avant le signe moins : $-3^2 = -(3^2) = -9$.'''

[[question.choix]]
texte = '''$-9$'''
correct = true

[[question.choix]]
texte = '''$9$'''
erreur = 'signe:carre_du_negatif'
retour = '''Dans $-3^2$, quel nombre le carré élève-t-il, d'après les priorités opératoires ?'''

[[question.choix]]
texte = '''$-6$'''
erreur = 'calcul:puissance_comme_produit'
retour = '''$3^2$ veut dire $3 \\times 3$. Combien vaut $3 \\times 3$ ?'''

[[question]]
id = 'MATH-101.C1.K04'
type = 'nombre'
niveau = 1
competences = ['MATH-101:pourcentages']
enonce = '''Exemple fictif. Un fonds vaut $100$ millions d'euros. Il gagne $50\\,\\%$ la première année, puis perd $50\\,\\%$ la deuxième. Combien vaut-il au bout des deux ans, en millions d'euros ?'''
reponse = '75'
verif = { calcul = '100 * 1.5 * 0.5' }
solution = '''Les coefficients se multiplient : $100 \\times 1{,}5 \\times 0{,}5 = 75$.'''

[[question.piege]]
reponse = '100'
erreur = 'methode:taux_additionnes'
retour = '''As-tu additionné $+50\\,\\%$ et $-50\\,\\%$ ? Par quel nombre la valeur est-elle multipliée chaque année ?'''

[[question]]
id = 'MATH-101.C1.K05'
type = 'probleme'
niveau = 1
competences = ['MATH-101:fractions']
enonce = '''Calcule chaque expression. Donne des entiers.'''
solution = '''Le carré porte sur ce qui le précède immédiatement.'''

[[question.partie]]
id = 'a'
type = 'nombre'
enonce = '''$-2^2$'''
reponse = '-4'
verif = { calcul = '-2^2' }
solution = '''$-2^2 = -(2^2) = -4$.'''

[[question.partie]]
id = 'b'
type = 'nombre'
enonce = '''$(-2)^2$'''
reponse = '4'
verif = { calcul = '(-2)^2' }
solution = '''$(-2)^2 = (-2) \\times (-2) = 4$.'''
"""

CARTES_MD = """## Nombres et priorités opératoires {#S1}

:::mission ref=MATH-101.C1.K04 kp=MATH-101.C1:variations-successives retour=S5
Un fonds gagne $50\\,\\%$, puis perd $50\\,\\%$. Donne ton estimation : on y revient à la fin du chapitre.
:::

:::predire ref=MATH-101.C1.K01 kp=MATH-101.C1:priorites confiance=oui
On tape $2 + 3 \\times 4$ sur une calculette de base, qui calcule au fur et à mesure, puis sur une calculatrice scientifique.
--- apres ---
La calculette de base a fait $(2 + 3) \\times 4 = 20$. La convention fait passer la multiplication avant l'addition : $2 + 12 = 14$.
:::

:::carte kp=MATH-101.C1:priorites figure=echelle-priorites ref=K02 lire=def-priorites
Quand une expression mélange plusieurs opérations, on descend toujours la même échelle. À un même rang, on lit de gauche à droite.
:::

:::piege ref=MATH-101.C1.K03 kp=MATH-101.C1:carre-du-negatif confiance=oui
--- apres ---
$-3^2 = -(3^2) = -9$. Pour élever $-3$ au carré, il faut des parenthèses : $(-3)^2 = 9$.
:::

:::exemple kp=MATH-101.C1:priorites ref=P1 pourquoi_apres=2 titre="Un calcul complet"
Calcule $A = 7 - 2 \\times (1 - 4)^2 + 18 \\div 3 \\times 2$.
--- etape but="Parenthèses" ---
$1 - 4 = -3$.
--- etape but="Puissance" ---
$(-3)^2 = 9$.
--- etape but="Multiplications et divisions" ---
$2 \\times 9 = 18$, $18 \\div 3 = 6$, $6 \\times 2 = 12$, donc $A = 7 - 18 + 12$.
--- etape but="Additions et soustractions" ---
$A = 1$.
:::

:::serie ref=K05 kp=MATH-101.C1:carre-du-negatif sinon=rappel-carre
Deux expressions qui se ressemblent.
:::

:::carte kp=MATH-101.C1:carre-du-negatif id=rappel-carre
Le signe moins devant un nombre n'est pas dans le carré : $-2^2 = -(2 \\times 2)$. Pour élever $-2$ au carré, on écrit $(-2)^2$.
:::

:::python kp=MATH-101.C1:priorites
```python
print(-2**4)
```
```sortie
-16
```
:::

:::recap refs=K02,E01
:::
"""

SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><rect width="10" height="10"/></svg>\n'


@pytest.fixture(scope='module')
def tree(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """A copy of the real content tree with hand-written cards for MATH-101.C1."""
    root = tmp_path_factory.mktemp('cartes') / 'content'
    shutil.copytree(paths.CONTENT_DIR, root, ignore=shutil.ignore_patterns('__pycache__'))
    folder = root / 'modules' / 'MATH-101' / 'C1'
    (folder / 'cartes.toml').write_text(CARTES_TOML, encoding='utf-8')
    (folder / 'cartes.md').write_text(CARTES_MD, encoding='utf-8')
    (folder / 'figures').mkdir(exist_ok=True)
    (folder / 'figures' / 'echelle-priorites.svg').write_text(SVG, encoding='utf-8')
    return root


@pytest.fixture(scope='module')
def hand(tree: Path) -> dict[str, Any]:
    curriculum, errors = content.load_with_errors(tree)
    assert [str(error) for error in errors] == []
    files = export_web.compile_content(curriculum, errors, generated=DATE)
    return {'curriculum': curriculum, 'files': files, 'chapter': json.loads(files[f'chapters/{CH}.json']),
            'practice': json.loads(files[f'chapters/{CH}.practice.json']),
            'manifest': json.loads(files['manifest.json'])}


def _broken(tree: Path, tmp_path: Path, *, toml: str | None = None, md: str | None = None) -> Path:
    """A copy of the fixture tree (only the MATH-101 module and the registries) with cartes.* replaced. The
    learning paths are left out: they name modules that this small tree does not have."""
    root = tmp_path / 'content'
    shutil.copytree(tree, root, ignore=lambda folder, names: [name for name in names if name == 'parcours.toml' or (
        Path(folder).name == 'modules' and name != 'MATH-101')])
    folder = root / 'modules' / 'MATH-101' / 'C1'
    if toml is not None:
        (folder / 'cartes.toml').write_text(toml, encoding='utf-8')
    if md is not None:
        (folder / 'cartes.md').write_text(md, encoding='utf-8')
    return root


def _lint(root: Path, execute: bool = False) -> list[tuple[str, str, int, str]]:
    return [(issue.code, issue.path, issue.line, issue.message)
            for issue in validate.validate(root, module_id='MATH-101', execute=execute) if issue.severity == 'erreur']


# --- Export of the real tree ----------------------------------------------------------------------------------

def test_export_writes_a_manifest_and_one_file_per_written_chapter(real: dict[str, Any]) -> None:
    curriculum = real['curriculum']
    with_lesson = {chapter.id for module in curriculum.modules.values() for chapter in module.chapitres
                   if chapter.lesson is not None}
    assert with_lesson
    assert set(_chapters(real)) == with_lesson == set(_chapters(real, 'practice'))
    with_quiz = {cid for cid in with_lesson if curriculum.chapter(cid).quiz is not None}
    assert set(_chapters(real, 'quiz')) == with_quiz
    figures = {rel for rel in real['files'] if rel.startswith('figures/')}
    classeurs = {rel for rel in real['files'] if rel.startswith('classeurs/')}
    assert classeurs == {path for deck in _chapters(real).values() for path in _spreadsheets(deck)}
    assert set(real['files']) - figures - classeurs == ({'manifest.json'} | {f'chapters/{cid}.json' for cid in with_lesson}
                                            | {f'chapters/{cid}.practice.json' for cid in with_lesson}
                                            | {f'chapters/{cid}.quiz.json' for cid in with_quiz})
    assert all(rel.split('/')[1] in with_lesson and rel.endswith('.svg') for rel in figures)
    # every figure has its dark-theme twin
    illustrations = {rel for rel in figures if rel.rpartition('/')[2].startswith('_')}       # one for both themes, named by the manifest
    modules = [m for m in real['json']['manifest.json']['modules'] if m['chapitres']]
    assert illustrations == ({f"figures/{c['id']}/_dessin.svg" for m in modules for c in m['chapitres'] if c.get('dessin')}
                             | {f"figures/{m['chapitres'][0]['id']}/_couverture.svg" for m in modules if m.get('dessin')})
    figures -= illustrations
    assert {rel for rel in figures if not rel.endswith('.sombre.svg')} == {
        rel.replace('.sombre.svg', '.svg') for rel in figures if rel.endswith('.sombre.svg')}


def test_a_lesson_file_stays_under_150_kb_compressed(real: dict[str, Any]) -> None:
    """Budget of synthèse §4.11, on the exporter's output (render-content.mjs adds the HTML: the rendered
    files are measured by app/e2e/parcours.mjs). The lesson file holds only what the cards ask."""
    import gzip
    for cid, chapter in _chapters(real).items():
        refs = {ref for card in _cards(chapter) for ref in ([card['ref']] if card.get('ref') else []) + card.get('refs', [])}
        assert set(chapter['questions']) == refs, cid
        assert len(gzip.compress(real['files'][f'chapters/{cid}.json'], 9)) < 150 * 1024, cid


def test_figures_follow_the_theme_of_the_app_not_the_system() -> None:
    svg = ('<svg><style>.a { color: #111; }\n@media (prefers-color-scheme: dark) { .a { color: #eee; } }\n'
           '.b { fill: red; }</style></svg>')
    light = export_web.theme_svg(svg, dark=False)
    dark = export_web.theme_svg(svg, dark=True)
    assert 'prefers-color-scheme' not in light + dark
    assert '#eee' not in light and '.b { fill: red; }' in light
    assert dark.index('#111') < dark.index('.a { color: #eee; }') and '.b { fill: red; }' in dark
    assert export_web.theme_svg('<svg/>', dark=True) == '<svg/>'


def test_every_json_file_matches_types_ts(real: dict[str, Any]) -> None:
    problems: list[str] = []
    for rel, data in real['json'].items():
        check_object(data, _interface(rel), rel, problems)
    assert problems[:20] == []


def test_types_ts_checker_catches_a_wrong_key_and_a_wrong_type(real: dict[str, Any]) -> None:
    chapter = json.loads(json.dumps(next(iter(_chapters(real).values()))))
    chapter['sections'][0]['cards'][0]['kind'] = 'carte'
    chapter['sections'][0]['cards'][0]['inconnu'] = 1
    del chapter['reading']
    problems: list[str] = []
    check_object(chapter, 'ChapterContent', 'x', problems)
    assert len(problems) == 3


def test_export_is_deterministic_and_the_version_hashes_the_content(real: dict[str, Any]) -> None:
    first, again = real['files'], real['again']
    assert set(first) == set(again)
    assert all(first[rel] == again[rel] for rel in first if rel != 'manifest.json')
    one, two = json.loads(first['manifest.json']), json.loads(again['manifest.json'])
    assert (one['generated'], two['generated']) == (DATE, '2027-01-02')
    assert one['version'] == two['version'] and re.fullmatch(r'[0-9a-f]{16}', one['version'])
    one.pop('generated'), two.pop('generated')
    assert one == two


def test_card_ids_are_unique_stable_and_follow_the_section(real: dict[str, Any]) -> None:
    again = {rel.split('/')[1][:-5]: json.loads(data) for rel, data in real['again'].items()
             if rel.startswith('chapters/') and rel.count('.') == 2}
    for cid, chapter in _chapters(real).items():
        ids = [card['id'] for card in _cards(chapter)]
        assert len(ids) == len(set(ids)), cid
        assert ids == [card['id'] for card in _cards(again[cid])]
        for section in chapter['sections']:
            for card in section['cards']:
                found = CARD_ID_RE.match(card['id'])
                assert found and found['chapter'] == cid and found['section'] == section['id'], card['id']


def test_every_card_ref_is_a_question_of_the_chapter(real: dict[str, Any]) -> None:
    for cid, chapter in _chapters(real).items():
        questions = chapter['questions']
        for card in _cards(chapter):
            for ref in ([card['ref']] if card.get('ref') else []) + card.get('refs', []):
                assert ref in questions, (card['id'], ref)
            if 'sinon' in card:
                assert card['sinon'] in {other['id'] for other in _cards(chapter)}
        practice = _chapters(real, 'practice')[cid]
        for ref in questions:
            assert practice['questions'][ref] == questions[ref], ref
        for question_id, items in practice['variants'].items():
            assert items and all(practice['questions'][item]['question_id'] == question_id for item in items)
        assert all(item in practice['questions'] for item in practice['exercices'])


def test_review_pools_hold_card_questions_and_exercises_only(real: dict[str, Any]) -> None:
    """A notion's pool: questions of the notion (K, checkpoints, exercises) with every value set, never a
    quiz, exam or diagnostic question, never a type the browser cannot grade (V2.md §3.1)."""
    curriculum = real['curriculum']
    graded = {item.id for item in _graded_items(curriculum)}
    manifest = real['json']['manifest.json']
    infos = {chapter['id']: chapter for module in manifest['modules'] for chapter in module['chapitres']}
    for cid, chapter in _chapters(real).items():
        practice = _chapters(real, 'practice')[cid]
        notions = infos[cid]['notions']
        assert [notion['id'] for notion in notions] == [notion['id'] for notion in chapter['notions']]
        assert sum(len(notion['pool']) for notion in notions) > 0, cid
        for notion in notions:
            for item_id in notion['pool']:
                question = practice['questions'][item_id]
                assert item_id not in graded and question['usage'] in ('carte', 'exercice')
                # kp is the notion when the content declares it; a question of a converted section is put in
                # the pool of the notion it best matches (export_web.section_notions) and keeps kp null.
                assert question['kp'] in (notion['id'], None)
                assert not {part['type'] for part in question['parts']} & {'code', 'ouverte'}
                assert set(practice['variants'][question['question_id']]) <= set(notion['pool'])


def test_every_quiz_question_names_what_to_work_on(real: dict[str, Any]) -> None:
    """A missed quiz question always names a notion of its chapter: its own, else its fallback, even when no notion of
    the chapter carries its skill (FIN-101.C3, « rendements »): a failed quiz or module test never stays without a word."""
    quizzes = {rel[len('chapters/'):-len('.quiz.json')]: data for rel, data in real['json'].items() if rel.endswith('.quiz.json')}
    assert quizzes
    for cid, quiz in quizzes.items():
        notions = {notion['id'] for notion in _chapters(real)[cid]['notions']}
        for qid, question in quiz['questions'].items():
            assert (question.get('kp') or question.get('kp_repli')) in notions, (cid, qid)


def test_cards_never_use_a_quiz_exam_or_diagnostic_question(real: dict[str, Any]) -> None:
    curriculum = real['curriculum']
    graded = {item.question_id for item in _graded_items(curriculum)}
    for cid, chapter in _chapters(real).items():
        used, items = [], []
        for card in _cards(chapter):
            for ref in ([card['ref']] if card.get('ref') else []) + card.get('refs', []):
                question = chapter['questions'][ref]
                assert question['usage'] in ('carte', 'exercice'), (card['id'], ref)
                assert question['question_id'] not in graded
                used.append(question['question_id'])
                items.append(ref)
        # A question comes back (a recap, a twin of a converted section) only with a value set not used yet.
        assert len(items) == len(set(items)), f'{cid} : un même jeu de valeurs est posé deux fois'
        for question_id in {question_id for question_id in used if used.count(question_id) > 1}:
            assert len(_chapters(real, 'practice')[cid]['variants'][question_id]) > 1, (cid, question_id)


def test_every_written_chapter_has_cards_and_actions(real: dict[str, Any]) -> None:
    curriculum = real['curriculum']
    manifest = real['json']['manifest.json']
    infos = {chapter['id']: chapter for module in manifest['modules'] for chapter in module['chapitres']}
    for cid, chapter in _chapters(real).items():
        lesson = curriculum.chapter(cid).lesson
        assert [section['id'] for section in chapter['sections']] == [s.id.rsplit('.', 1)[1] for s in lesson.sections]
        cards_list = _cards(chapter)
        assert cards_list and all(section['cards'] for section in chapter['sections'][:-1]), cid
        assert sum(cards.is_action(card) for card in cards_list) >= 5, cid
        assert infos[cid]['n_cards'] == len(cards_list)
        hand_written = cards.cartes_path(curriculum, curriculum.chapter(cid)).is_file()
        assert infos[cid]['hand_written'] is hand_written
        assert infos[cid]['edition'] == chapter['edition'] and (chapter['edition'] > 0) is hand_written
        assert chapter['reading'] and all(section['body_md'] for section in chapter['reading'])


def test_twin_questions_are_easy_exercises_after_their_topic(real: dict[str, Any]) -> None:
    """Twin questions of a converted section: level 1 first (a new value set of a level-1 question before a
    level-2 one), level 3 only after a long stretch of reading (cards.py, _auto_sections)."""
    for chapter in _chapters(real).values():
        levels = []
        for card in _cards(chapter):
            if card.get('source_block') == 'exercice':
                question = chapter['questions'][card['ref']]
                assert question['usage'] == 'exercice' and question['niveau'] in (1, 2, 3)
                assert question['type'] not in ('code', 'ouverte')
                levels.append(question['niveau'])
        assert levels.count(1) + levels.count(2) >= levels.count(3) or len(levels) <= 3, levels


def test_actions_are_never_more_than_about_250_words_apart_when_questions_remain(real: dict[str, Any]) -> None:
    """Between two actions, the words read stay under 250 + one card, unless no level-1 exercise
    question is left for the topic (counted per chapter: at most a few long stretches)."""
    for cid, chapter in _chapters(real).items():
        gap, long_gaps = 0, 0
        for card in _cards(chapter):
            if cards.is_action(card):
                gap = 0
                continue
            gap += cards.word_count(card['body_md']) + sum(cards.word_count(step['body_md'])
                                                           for step in card.get('steps', []))
            if gap > cards.WORDS_BETWEEN_ACTIONS + 200:
                long_gaps += 1
                gap = 0
        assert long_gaps <= 8, cid


def test_questions_hold_every_value_set_and_the_quiz_reads_the_rules(real: dict[str, Any]) -> None:
    curriculum = real['curriculum']
    for cid, chapter in _chapters(real).items():
        source = curriculum.chapter(cid)
        practice = _chapters(real, 'practice')[cid]
        for item in source.exercices:
            assert item.id in practice['questions']
            assert item.id in practice['variants'][item.question_id]
        quiz = _chapters(real, 'quiz').get(cid)
        if source.quiz is not None:
            assert quiz is not None and quiz['seuil'] == rules.QUIZ_PASS_PCT / 100
            assert quiz['pool'] == [item.id for item in _quiz(source)] == list(quiz['questions'])
            assert (quiz['n_questions'], quiz['max_qcm'], quiz['min_niveau2']) == (
                source.quiz.n_questions or rules.QUIZ_QUESTIONS, rules.QUIZ_MAX_QCM, rules.QUIZ_MIN_LEVEL2)
            assert quiz['competences'] == list(source.competences)
            assert all(question['usage'] == 'quiz' for question in quiz['questions'].values())
        checkpoints = [card['ref'] for card in _cards(chapter) if card.get('source_block', '').startswith('P')]
        assert all(chapter['questions'][ref]['usage'] == 'carte' for ref in checkpoints)


def test_an_atomic_question_writes_its_statement_and_solution_once(real: dict[str, Any]) -> None:
    for chapter in _chapters(real, 'practice').values():
        for question in chapter['questions'].values():
            if len(question['parts']) == 1 and question['parts'][0]['id'] == '':
                assert question['parts'][0]['enonce_md'] == ''
                if question['solution_md']:
                    assert question['parts'][0]['solution_md'] == ''


def test_manifest_has_french_labels_domains_and_phases(real: dict[str, Any]) -> None:
    manifest = real['json']['manifest.json']
    assert [domain['id'] for domain in manifest['domains']] == ['maths', 'physique', 'info', 'ia', 'logistique', 'finance', 'culture', 'pro']
    departments = {department['id']: department for department in manifest['departments']}
    assert export_web.module_domain('PHYS-201') == 'physique'          # department not created yet
    # One department makes the whole physics domain: it has the domain's name (one name on every screen).
    assert export_web.DEPARTMENT_LABELS['PHYS'] == dict(export_web.DOMAINS)['physique'] == 'Physique et espace'
    assert {departments[name]['domain'] for name in ('FIN', 'QUANT', 'PORT', 'HF')} == {'finance'}
    assert departments['MATH']['label'] == 'Mathématiques' and departments['INFO']['domain'] == 'info'
    english = re.compile(r'\b(Sciences?|Computer|Mathematical|Professional|Development|Hedge|Funds?|Markets?)\b')
    assert not [department for department in departments.values() if english.search(department['label'])]
    for module in manifest['modules']:
        assert module['phase'] == int(module['id'].split('-')[1][0])
        assert module['domain'] == departments[module['departement']]['domain']
        if module['statut'] == 'fiche':
            assert module['chapitres'] == []


def test_manifest_ships_the_learning_paths_in_order(real: dict[str, Any]) -> None:
    manifest = real['json']['manifest.json']
    quant = next(path for path in manifest['parcours'] if path['id'] == 'quant')
    source = real['curriculum'].parcours[0]
    assert quant == {'id': 'quant', 'titre': 'Quant', 'groupe': source.groupe, 'publie': True, 'promesse': source.promesse,
                     'acquis': list(source.acquis), 'modules': list(source.modules)}
    # every path on offer says what it leads to
    assert all(path['promesse'] and len(path['acquis']) >= 3 for path in manifest['parcours'] if path['publie'])
    # The delays of the quiz, known without opening a quiz file (the choices of « Je connais déjà » show the date).
    assert manifest['quiz_delais_h'] == list(rules.QUIZ_COOLDOWN_H)
    assert set(quant['modules']) <= {module['id'] for module in manifest['modules']}


def test_export_refuses_a_path_with_an_unknown_or_repeated_module(real: dict[str, Any]) -> None:
    curriculum = real['curriculum']
    for modules, word in ((('MATH-101', 'MATH-999'), 'inconnu'), (('MATH-101', 'MATH-101'), 'deux fois')):
        broken = dataclasses.replace(curriculum)
        broken.__dict__.update(card_decks=curriculum.card_decks, parcours=(Parcours('quant', 'Quant', modules),))
        with pytest.raises(export_web.ExportError, match=word):
            export_web.compile_content(broken, (), generated=DATE)
    bare = dataclasses.replace(curriculum, modules={})                  # built by hand: no parcours.toml
    assert json.loads(export_web.compile_content(bare, (), generated=DATE)['manifest.json'])['parcours'] == []


def test_card_labels_are_french_words(real: dict[str, Any]) -> None:
    allowed = set(cards.LABELS.values())
    for chapter in _chapters(real).values():
        for card in _cards(chapter):
            assert card['label'] in allowed
            assert card['label'] == card['label'].upper()


def test_long_text_is_cut_into_cards_of_about_90_words(real: dict[str, Any]) -> None:
    sizes = [cards.word_count(card['body_md']) for chapter in _chapters(real).values() for card in _cards(chapter)
             if card['kind'] in ('explication', 'piege')]
    assert sorted(sizes)[len(sizes) // 2] <= 80                      # median
    over = [size for size in sizes if size > cards.WORDS_HARD_PARAGRAPH]
    assert len(over) <= len(sizes) // 10                             # whole lists, tables, long sentences


def test_write_files_replaces_only_its_own_folders(tmp_path: Path, real: dict[str, Any]) -> None:
    (tmp_path / 'chapters').mkdir()
    (tmp_path / 'chapters' / 'ancien.json').write_text('{}', encoding='utf-8')
    (tmp_path / 'garde.txt').write_text('x', encoding='utf-8')
    (tmp_path / 'fichiers.json').write_text('{}', encoding='utf-8')
    export_web.write_files(tmp_path, real['files'])
    assert not (tmp_path / 'fichiers.json').exists()           # fingerprints of the former files: written again by the rendering
    assert not (tmp_path / 'chapters' / 'ancien.json').exists()
    assert (tmp_path / 'garde.txt').read_text(encoding='utf-8') == 'x'
    assert (tmp_path / 'manifest.json').read_bytes() == real['files']['manifest.json']


# --- Automatic conversion helpers -----------------------------------------------------------------------------

def test_split_text_never_cuts_a_formula_a_list_or_code() -> None:
    sentence = 'Une phrase de dix mots pour remplir la carte vite. '
    text = (sentence * 8 + '\n\n$$x = 1 + 2$$\n\n- un\n- deux\n\n' + sentence * 8 + '\n\n```python\nprint(1)\n```')
    chunks = cards.split_text(text)
    assert len(chunks) >= 2
    joined = '\n\n'.join(chunks)
    assert '$$x = 1 + 2$$' in joined and '- un\n- deux' in joined and '```python\nprint(1)\n```' in joined
    assert all(chunk.count('$$') % 2 == 0 and chunk.count('```') % 2 == 0 for chunk in chunks)


def test_split_steps_reads_numbered_solutions_and_goals() -> None:
    steps = cards.split_steps('1. **Parenthèses.** $1 - 4 = -3$.\n2. Puissance : $(-3)^2 = 9$.\n\nDonc $A = 1$.')
    assert [goal for goal, _ in steps] == ['Parenthèses', 'Puissance', 'Conclusion']
    assert cards.split_steps('Un seul paragraphe.') == [('Résolution', 'Un seul paragraphe.')]


# --- Hand-written cards (cartes.toml + cartes.md) -----------------------------------------------------------

def test_hand_written_fixture_is_lint_clean_and_runs_its_python(tree: Path, tmp_path: Path) -> None:
    root = _broken(tree, tmp_path)
    assert _lint(root, execute=True) == []
    folder = root / 'modules' / 'MATH-101' / 'C1'
    (folder / 'cartes.md').write_text(CARTES_MD.replace('\n-16\n', '\n-17\n'), encoding='utf-8')
    assert [code for code, *_ in _lint(root, execute=True)] == ['E051']


def test_hand_written_cards_replace_the_conversion_of_their_sections(hand: dict[str, Any]) -> None:
    chapter = hand['chapter']
    info = next(c for module in hand['manifest']['modules'] for c in module['chapitres'] if c['id'] == CH)
    assert info['hand_written'] is True
    assert chapter['mission']['kind'] == 'mission' and chapter['mission']['ref'] == f'{CH}.K04'
    assert chapter['mission']['confiance'] is True and chapter['mission_retour_section'] == 'S5'
    s1 = chapter['sections'][0]['cards']
    assert [card['kind'] for card in s1] == ['predire', 'explication', 'piege', 'exemple', 'serie', 'explication',
                                             'python', 'recap']
    predire, carte, piege, exemple, serie, rappel, python, recap = s1
    assert predire['apres_md'].startswith('La calculette') and predire['confiance'] is True
    assert carte['label'] == 'DÉFINITION' and carte['figure'] == f'figures/{CH}/echelle-priorites.svg'
    assert carte['ref'] == f'{CH}.K02/1'
    assert [step['but'] for step in exemple['steps']] == ['Parenthèses', 'Puissance', 'Multiplications et divisions',
                                                          'Additions et soustractions']
    assert exemple['why_after'] == 2 and exemple['ref'] == f'{CH}.P1' and exemple['self_check'] is False
    assert serie['sinon'] == rappel['id'] and rappel['only_if_error'] is True
    assert python['titre_md'] == cards.PREDICT_TITLE and python['sortie'] == '-16' and python['code'] == 'print(-2**4)'
    assert recap['refs'] == [f'{CH}.K02/2', f'{CH}.E01/1'] and recap['body_md'] == cards.RECAP_BODY
    # S2..S6 are still converted from lecon.md, without reusing a question of S1.
    assert all(section['cards'] for section in chapter['sections'][1:])
    later = [card.get('ref') for section in chapter['sections'][1:] for card in section['cards']]
    assert not {f'{CH}.E01/1', f'{CH}.K02/2'} & set(later) and not any(ref and '.K' in ref for ref in later)
    assert hand['files'][f'figures/{CH}/echelle-priorites.svg'] == SVG.encode('utf-8')
    assert hand['files'][f'figures/{CH}/echelle-priorites.sombre.svg'] == SVG.encode('utf-8')   # no dark rule


def test_k_questions_are_card_questions_with_their_notion(hand: dict[str, Any]) -> None:
    chapter, curriculum, practice = hand['chapter'], hand['curriculum'], hand['practice']
    assert practice['variants'][f'{CH}.K02'] == [f'{CH}.K02/1', f'{CH}.K02/2', f'{CH}.K02/3']
    for item_id in (f'{CH}.K01', f'{CH}.K02/3', f'{CH}.K05'):
        assert practice['questions'][item_id]['usage'] == 'carte'
    assert practice['questions'][f'{CH}.K03']['kp'] == f'{CH}:carre-du-negatif'
    assert chapter['questions'][f'{CH}.K03'] == practice['questions'][f'{CH}.K03']
    info = next(c for module in hand['manifest']['modules'] for c in module['chapitres'] if c['id'] == CH)
    pools = {notion['id']: notion['pool'] for notion in info['notions']}
    assert set(practice['variants'][f'{CH}.K02']) <= set(pools[practice['questions'][f'{CH}.K02/1']['kp']])
    assert f'{CH}.K03' in pools[f'{CH}:carre-du-negatif']
    assert chapter['notions'][:3] == [
        {'id': f'{CH}:priorites', 'titre': 'Ordre des priorités opératoires', 'competence': 'MATH-101:fractions'},
        {'id': f'{CH}:carre-du-negatif', 'titre': 'Carré d\'un nombre négatif', 'competence': 'MATH-101:fractions'},
        {'id': f'{CH}:variations-successives', 'titre': 'Variations successives',
         'competence': 'MATH-101:pourcentages'}]
    assert f'{CH}:S2' in {notion['id'] for notion in chapter['notions']}
    source = curriculum.chapter(CH)
    graded = {item.id for item in _graded_items(curriculum) + tuple(source.exercices)}
    assert not [item_id for item_id in graded if '.K' in item_id]
    problems: list[str] = []
    check_object(chapter, 'ChapterContent', CH, problems)
    assert problems == []


@pytest.mark.parametrize('change, code, words', [
    (('ref=K02 lire', 'ref=K09 lire'), 'E012', 'question inconnue'),
    (('ref=MATH-101.C1.K03 kp=MATH-101.C1:carre-du-negatif confiance', 'ref=MATH-101.C1.Q01 kp=MATH-101.C1:'
                                                                     'carre-du-negatif confiance'), 'E012', 'quiz'),
    (('ref=P1 pourquoi', 'ref=MATH-101.C2.E01 pourquoi'), 'E012', 'chapitre'),
    (('kp=MATH-101.C1:priorites figure', 'kp=MATH-101.C1:inconnue figure'), 'E012', 'notion non déclarée'),
    (('figure=echelle-priorites', 'figure=absente'), 'E012', 'figure'),
    (('sinon=rappel-carre', 'sinon=personne'), 'E012', 'sinon'),
    (('retour=S5', 'retour=S9'), 'E012', 'retour'),
    ((':::serie', ':::tableau'), 'E020', 'type de bloc inconnu'),
    (('--- apres ---\nLa calculette', '--- avant ---\nLa calculette'), 'E020', 'séparateur'),
    (('\n:::\n\n:::serie', '\n\n:::serie'), 'E020', 'imbriquent'),
    (('{#S1}\n', '{#S1}\nTexte libre.\n'), 'E020', 'hors bloc'),
    (('apres ---\n$-3^2', 'apres ---\nExcellent : $-3^2'), 'C190', 'éloge'),
])
def test_each_broken_card_is_reported(hand: dict[str, Any], change: tuple[str, str], code: str, words: str) -> None:
    assert CARTES_MD.count(change[0]) == 1
    curriculum = hand['curriculum']
    result, found = cards.compile_chapter(curriculum, curriculum.chapter(CH), CARTES_MD.replace(*change))
    assert any(problem.code == code and problem.path == 'modules/MATH-101/C1/cartes.md' and words in problem.message
               for problem in found), [str(problem) for problem in found]
    if code == 'E020':
        assert result is None


@pytest.mark.parametrize('change, words', [
    (('ref=K02 lire', 'ref=K09 lire'), 'question inconnue'),
    (('kp=MATH-101.C1:priorites figure', 'kp=MATH-101.C1:inconnue figure'), 'notion non déclarée'),
])
def test_linter_reports_an_unknown_ref_or_notion(tree: Path, tmp_path: Path, change: tuple[str, str],
                                                 words: str) -> None:
    root = _broken(tree, tmp_path, md=CARTES_MD.replace(*change))
    found = _lint(root)
    assert [(code, path, line) for code, path, line, message in found if words in message] == [
        ('E012', 'modules/MATH-101/C1/cartes.md', 13)], found


@pytest.mark.parametrize('change, code', [
    (("id = 'MATH-101.C1.K05'", "id = 'MATH-101.C1.K5'"), 'E010'),
    (("reponse = '75'", "reponse = '76'"), 'E033'),
    (("competence = 'MATH-101:pourcentages'", "competence = 'MATH-101:inconnue'"), 'E012'),
    (("id = 'MATH-101.C1:priorites'", "id = 'MATH-101.C2:priorites'"), 'E010'),
    (("enonce = '''$-2^2$'''", "enonce = ''''''"), 'E003'),
])
def test_linter_reports_an_invalid_cartes_toml(tree: Path, tmp_path: Path, change: tuple[str, str], code: str) -> None:
    assert CARTES_TOML.count(change[0]) == 1
    root = _broken(tree, tmp_path, toml=CARTES_TOML.replace(*change))
    found = _lint(root)
    assert any(issue[0] == code and 'cartes.toml' in issue[1] for issue in found), found


def _warnings(root: Path, code: str) -> list[tuple[str, int, str]]:
    return [(issue.path, issue.line, issue.message) for issue in validate.validate(root, module_id='MATH-101')
            if issue.code == code]


def test_w006_questions_without_notion_and_thin_notions(tree: Path, tmp_path: Path) -> None:
    """W006 (V2.md §3.3): exercises, checkpoints and quiz questions of a hand-written chapter are declared
    under a notion, and each notion has at least two review questions."""
    found = _warnings(_broken(tree, tmp_path), 'W006')
    assert any('question(s) sans notion' in message and 'E01' in message for _, _, message in found), found
    assert any(f'notion {CH}:variations-successives : 1 question' in message for _, _, message in found), found
    assert all(issue[0] == 'modules/MATH-101/C1/cartes.toml' for issue in found)


def test_declared_questions_join_the_pool_of_their_notion(tree: Path, tmp_path: Path) -> None:
    toml = CARTES_TOML.replace("competence = 'MATH-101:fractions'\n\n[[notion]]\nid = 'MATH-101.C1:carre",
                               "competence = 'MATH-101:fractions'\nquestions = ['E01', 'Q01']\n\n[[notion]]\n"
                               "id = 'MATH-101.C1:carre", 1)
    assert toml != CARTES_TOML
    root = _broken(tree, tmp_path, toml=toml)
    curriculum, errors = content.load_with_errors(root)
    assert [str(error) for error in errors] == []
    files = export_web.compile_content(curriculum, errors, generated=DATE)
    practice = json.loads(files[f'chapters/{CH}.practice.json'])
    quiz = json.loads(files[f'chapters/{CH}.quiz.json'])
    manifest = json.loads(files['manifest.json'])
    info = next(c for module in manifest['modules'] for c in module['chapitres'] if c['id'] == CH)
    pools = {notion['id']: notion['pool'] for notion in info['notions']}
    assert f'{CH}.E01/1' in pools[f'{CH}:priorites'] or f'{CH}.E01' in pools[f'{CH}:priorites']
    assert quiz['questions'][f'{CH}.Q01']['kp'] == f'{CH}:priorites'
    assert 'kp_repli' not in quiz['questions'][f'{CH}.Q01']
    # A quiz question without a notion of its own names a fallback notion, used only for an error.
    other = [q for qid, q in quiz['questions'].items() if qid != f'{CH}.Q01' and not q.get('kp')]
    assert other and all(q.get('kp_repli') for q in other)
    assert practice['questions']
    # A question declared under two notions is refused.
    twice = toml.replace("competence = 'MATH-101:pourcentages'",
                         "competence = 'MATH-101:pourcentages'\nquestions = ['E01']", 1)
    found = _lint(_broken(tree, tmp_path / 'twice', toml=twice))
    assert any(code == 'E012' and 'E01' in message for code, _, _, message in found), found


# --- « manipuler » (academy/tools/manip.py) -------------------------------------------------------------------

MANIP = {
    'position': 'modele=position x0=-10 v=2 v_min=-4 v_max=8 v_pas=0.5 t=0 t_min=0 t_max=10 t_pas=0.5 masquer=x',
    'poursuite': 'modele=position x0=0 v=3 v_min=0 v_max=8 v_pas=1 x0b=20 vb=1 t=4 t_max=12 x_min=-5 x_max=40 '
                 'nom_a="sonde" nom_b="cargo" unite_x=km unite_t=h',
    'vecteurs': 'modele=vecteurs ax=3 ay=4 bx=1 by=-2 bx_min=-5 bx_max=5 bx_pas=1 by_min=-5 by_max=5 by_pas=1 '
                'unite_x=N masquer=somme,norme_somme',
    'acceleration': 'modele=acceleration v0=0 a=2 a_min=-2 a_max=4 a_pas=0.5 t=3 t_min=0 t_max=8 t_pas=0.5',
    'pas_a_pas': 'modele=pas_a_pas x0=20 a=-9.81 dt=0.5 dt_min=0.1 dt_max=1 dt_pas=0.1 t_max=2 lettre=h',
    'fonction': 'modele=fonction famille=exponentielle u0=1000 taux=0.05 taux_min=0.01 taux_max=0.1 taux_pas=0.01 x=0 '
                'x_min=0 x_max=30 x_pas=1 niveau=2000 echelle=log compare=option compare_type=put compare_k=5000 '
                'compare_prime=1 nom_x=années unite_y=€ masquer=antecedent,image_b lettre=n',
    'loi': 'modele=loi famille=finie valeurs=35,-1 probas=1/37,36/37 mise=0 mise_min=0 mise_max=1 mise_pas=0.5 seuil=0 '
           'cote=gauche y_max=1 unite_x=€ nom_x="gain net" masquer=esperance',
    'frequence': 'modele=frequence famille=de favorables=2,4 graine=3 n=0 n_min=0 n_max=60 n_pas=5 masquer=probabilite',
}


def test_a_card_that_only_asks_is_labelled_question(hand: dict[str, Any]) -> None:
    curriculum = hand['curriculum']
    block = ':::carte ref={ref} kp=MATH-101.C1:priorites {extra}\nUn rappel utile.\n:::\n\n'
    head = ':::carte kp=MATH-101.C1:priorites figure'
    for ref, extra, label in (('K02', 'titre="À toi, vite"', 'QUESTION'), ('K02', 'titre="Seul, sans aide"', 'QUESTION'),
                              ('P1', 'titre="Contrôle"', 'QUESTION'), ('K02', 'titre="Une idée"', 'EXPLICATION')):
        md = CARTES_MD.replace(head, block.format(ref=ref, extra=extra) + head, 1)
        built, _found = cards.compile_chapter(curriculum, curriculum.chapter(CH), md)
        assert built is not None
        card = next(card for card in built.cards if card['body_md'] == 'Un rappel utile.')
        assert (card['kind'], card['label']) == ('explication', label), extra


def _manip_md(figure: str, *, ref: str = 'ref=K02 ', apres: str = '--- apres ---\nLa pente est la vitesse.\n') -> str:
    block = f':::manipuler {ref}kp={CH}:priorites confiance=oui titre="Règle" {figure}\nRègle le curseur.\n{apres}:::\n\n'
    return CARTES_MD.replace(':::carte kp=MATH-101.C1:priorites figure', block + ':::carte kp=MATH-101.C1:priorites '
                                                                                 'figure', 1)


def _manip_card(hand: dict[str, Any], md: str) -> tuple[dict[str, Any] | None, list[Any]]:
    curriculum = hand['curriculum']
    built, found = cards.compile_chapter(curriculum, curriculum.chapter(CH), md)
    if built is None:
        return None, found
    return next(card for card in built.cards if card['kind'] == 'manipuler'), found


@pytest.mark.parametrize('name', sorted(MANIP))
def test_manipuler_cards_compile_and_match_types_ts(hand: dict[str, Any], name: str) -> None:
    card, found = _manip_card(hand, _manip_md(MANIP[name]))
    assert found == [] and card is not None
    problems: list[str] = []
    check_object(json.loads(json.dumps(card)), 'Card', name, problems)
    assert problems == []
    assert card['label'] == 'MANIPULE' and card['ref'] == f'{CH}.K02/1' and cards.is_action(card)
    assert card['confiance'] is True and card['apres_md'] == 'La pente est la vitesse.'
    assert card['titre_md'] == 'Règle' and card['body_md'] == 'Règle le curseur.'


def test_manipuler_spec_of_each_model(hand: dict[str, Any]) -> None:
    def spec(name: str) -> dict[str, Any]:
        card, _ = _manip_card(hand, _manip_md(MANIP[name]))
        assert card is not None
        return card['manip']

    assert spec('position') == {
        'modele': 'position', 'valeurs': {'x0': -10, 'v': 2, 't': 0},
        'curseurs': [{'nom': 'v', 'min': -4, 'max': 8, 'pas': 0.5}, {'nom': 't', 'min': 0, 'max': 10, 'pas': 0.5}],
        'axes': {'t_max': 10}, 'unites': {'x': 'm', 't': 's', 'v': 'm/s', 'a': 'm/s²'}, 'masquer': ['x'],
        'lettre': 'x', 'noms': {}}
    chase = spec('poursuite')
    assert [slider['nom'] for slider in chase['curseurs']] == ['v']           # t is fixed: t_max alone is the axis
    assert chase['axes'] == {'t_max': 12, 'x_min': -5, 'x_max': 40} and chase['noms'] == {'a': 'sonde', 'b': 'cargo'}
    assert chase['unites'] == {'x': 'km', 't': 'h', 'v': 'km/h', 'a': 'km/h²'}
    assert spec('vecteurs')['unites'] == {'x': 'N'} and spec('vecteurs')['masquer'] == ['somme', 'norme_somme']
    assert spec('acceleration')['valeurs'] == {'x0': 0, 'v0': 0, 'a': 2, 't': 3}
    steps = spec('pas_a_pas')
    assert steps['valeurs'] == {'x0': 20, 'v0': 0, 'a': -9.81, 'dt': 0.5} and steps['lettre'] == 'h'


@pytest.mark.parametrize('change, words', [
    (('modele=position', 'modele=pendule'), 'modèle inconnu'),
    (('v_pas=0.5 ', ''), 'borne manquante « v_pas »'),
    (('t_min=0 ', ''), 'borne manquante « t_min »'),
    (('v=2', 'v=9'), 'hors des bornes'),
    (('v=2', 'v=2.25'), 'entre deux crans'),
    (('v_pas=0.5', 'v_pas=0'), 'positif'),
    (('v_pas=0.5', 'v_pas=-1'), 'positif'),
    (('v_pas=0.5', 'v_pas=0.7'), 'nombre entier de crans'),
    (('v_pas=0.5', 'v_pas=0.01'), 'positions'),
    (('v_min=-4', 'v_min=9'), 'inférieur'),
    (('v=2', 'v=0,5'), 'pas de virgule'),
    (('x0=-10 ', ''), 'x0'),
    ((' t=0 t_min=0 t_max=10 t_pas=0.5', ''), 't_max absent'),
    (('masquer=x', 'masquer=xb'), 'n\'a pas de x0b ni de vb'),
    (('masquer=x', 'masquer=force'), 'grandeur inconnue'),
    (('masquer=x', 'x0b=3'), 'vont ensemble'),
    (('masquer=x', 'x_min=0'), 'vont ensemble'),
    (('masquer=x', 'x_min=0 x_max=50'), 'hors de l\'axe'),
    (('masquer=x', 'dt=1'), 'attribut « dt » inconnu'),
    (('masquer=x', 'lettre=X'), 'minuscule'),
    (('v_min=-4 v_max=8 v_pas=0.5 t=0 t_min=0 t_max=10 t_pas=0.5', 't_max=10'), 'aucun curseur'),
])
def test_each_broken_manipuler_is_an_e020_on_its_line(hand: dict[str, Any], change: tuple[str, str],
                                                      words: str) -> None:
    figure = MANIP['position']
    assert figure.count(change[0]) == 1
    md = _manip_md(figure.replace(*change))
    line = 1 + [text.startswith(':::manipuler') for text in md.split('\n')].index(True)
    _, found = _manip_card(hand, md)
    assert [(problem.code, problem.line) for problem in found if words in problem.message] == [('E020', line)], [
        str(problem) for problem in found]


def test_the_manipuler_examples_of_the_documentation_compile(hand: dict[str, Any]) -> None:
    """V2.md §3.3 and AUTHORING.md §5.3: what authors copy is accepted as it is."""
    seen: list[str] = []
    for name in ('V2.md', 'AUTHORING.md'):
        text = (paths.ROOT / 'docs' / 'quant_academy' / name).read_text(encoding='utf-8')
        for line in re.findall(r'^:::manipuler (modele=[a-z].*)$', text, flags=re.M):
            figure = re.sub(r'(?:ref|kp|titre|confiance)=(?:"[^"]*"|\S+) ?', '', line)
            card, found = _manip_card(hand, _manip_md(figure))
            assert found == [] and card is not None, (name, line, [str(problem) for problem in found])
            seen.append(' '.join(card['manip'][key] for key in ('modele', 'famille') if key in card['manip']))
    families = {f'{modele} {famille}' for modele, all_ in manip_maths.FAMILIES.items() for famille in all_}
    assert set(seen) == set(manip.MODELS) | set(manip.ANALYSIS_MODELS) | families and len(seen) == 37


def test_manipuler_needs_a_question_a_model_and_an_instruction(hand: dict[str, Any]) -> None:
    curriculum = hand['curriculum']
    for md, words in ((_manip_md(MANIP['position'], ref=''), '« ref » absent'),
                      (_manip_md(MANIP['position'].replace('modele=position ', '')), '« modele » absent'),
                      (_manip_md(MANIP['position']).replace('Règle le curseur.\n', ''), 'vide'),
                      (_manip_md(MANIP['position'], apres='--- apres ---\nBravo.\n'), 'éloge')):
        _, found = cards.compile_chapter(curriculum, curriculum.chapter(CH), md)
        assert any(words in problem.message for problem in found), (words, [str(problem) for problem in found])


@pytest.mark.parametrize('figure, words', [
    ('modele=pas_a_pas a=2 dt=0.5 dt_min=0 dt_max=1 dt_pas=0.5 t_max=4', 'un pas de temps est positif'),
    ('modele=pas_a_pas a=2 dt=0.5 dt_min=0.5 dt_max=5 dt_pas=0.5 t_max=4', 'plus que la durée'),
    ('modele=pas_a_pas a=2 dt=0.5 dt_min=0.01 dt_max=1 dt_pas=0.01 t_max=4', 'plus de 200 pas'),
    ('modele=vecteurs ax=1 ay=2 ax_min=0 ax_max=5 ax_pas=1 masquer=somme', 'n\'a pas de bx ni de by'),
    ('modele=vecteurs ax=1 ay=2 bx=1 ax_min=0 ax_max=5 ax_pas=1', 'vont ensemble'),
    ('modele=acceleration v0=0 a=2 t=9 t_min=0 t_max=8 t_pas=1', 'hors des bornes'),
])
def test_manipuler_checks_of_the_other_models(figure: str, words: str) -> None:
    from academy.tools import manip
    attrs = dict(found.split('=', 1) for found in figure.split())
    spec, problems = manip.compile_manip(attrs)
    assert spec is None and any(words in problem for problem in problems), problems


def test_the_linter_reports_a_broken_manipuler(tree: Path, tmp_path: Path) -> None:
    md = _manip_md(MANIP['position'].replace('v=2', 'v=9'))
    found = [issue for issue in _lint(_broken(tree, tmp_path, md=md)) if 'hors des bornes' in issue[3]]
    assert [(code, path) for code, path, _, _ in found] == [('E020', 'modules/MATH-101/C1/cartes.md')]


# --- Edition of the cards (V2.md §3.3) --------------------------------------------------------------------------

def test_edition_is_0_converted_1_hand_written_or_declared(hand: dict[str, Any], tree: Path, tmp_path: Path) -> None:
    infos = {c['id']: c for module in hand['manifest']['modules'] for c in module['chapitres']}
    assert infos[CH]['edition'] == hand['chapter']['edition'] == 1
    converted = [info for info in infos.values() if not info['hand_written']]
    assert converted and all(info['edition'] == 0 for info in converted)
    root = _broken(tree, tmp_path, toml='edition = 2\n\n' + CARTES_TOML)
    assert [issue for issue in _lint(root) if 'edition' in issue[3]] == []
    curriculum, errors = content.load_with_errors(root)
    files = export_web.compile_content(curriculum, errors, generated=DATE)
    assert json.loads(files[f'chapters/{CH}.json'])['edition'] == 2


@pytest.mark.parametrize('toml, code', [
    ('edition = 0\n\n' + CARTES_TOML, 'E003'), ("edition = '2'\n\n" + CARTES_TOML, 'E003'),
    (CARTES_TOML.replace("[[question]]", "edition = 2\n\n[[question]]", 1), 'E003')])
def test_the_linter_checks_the_edition(tree: Path, tmp_path: Path, toml: str, code: str) -> None:
    found = [issue for issue in _lint(_broken(tree, tmp_path, toml=toml)) if 'edition' in issue[3]]
    assert [(issue[0], issue[1]) for issue in found] == [(code, 'modules/MATH-101/C1/cartes.toml')], found


def test_an_edition_without_hand_written_cards_is_refused(tree: Path, tmp_path: Path) -> None:
    root = _broken(tree, tmp_path, toml='edition = 2\n\n' + CARTES_TOML)
    (root / 'modules' / 'MATH-101' / 'C1' / 'cartes.md').unlink()
    curriculum, _ = content.load_with_errors(root)
    problems = cards.chapter_problems(curriculum, curriculum.chapter(CH))
    assert [(p.code, p.path) for p in problems] == [('E012', 'modules/MATH-101/C1/cartes.toml')]


POINT_TOML = r"""
[[point]]
id = 'MATH-101.C1.P1'
indices = ['''Quelle opération est prioritaire ?''']
solution = '''$-4 + 3 \times (-2) = -10$.'''

[[point.piege]]
reponse = '-2'
erreur = 'signe:carre_du_signe'
retour = '''Le carré porte-t-il sur le signe ?'''
"""


def test_point_help_travels_with_the_checkpoint(tree: Path, tmp_path: Path) -> None:
    """[[point]] of cartes.toml gives a lesson checkpoint its hints, traps and solution (V2.md §3.3); the
    statement and the key stay those of lecon.md."""
    root = _broken(tree, tmp_path, toml=CARTES_TOML + POINT_TOML)
    assert [issue for issue in _lint(root) if 'cartes.toml' in issue[1]] == []
    curriculum, errors = content.load_with_errors(root)
    files = export_web.compile_content(curriculum, errors, generated=DATE)
    question = json.loads(files[f'chapters/{CH}.practice.json'])['questions'][f'{CH}.P1']
    checkpoint = curriculum.chapter(CH).lesson.checkpoints[0]
    text = json.dumps(question, ensure_ascii=False)
    assert 'Quelle opération est prioritaire ?' in text and 'Le carré porte-t-il sur le signe ?' in text
    part = question['parts'][0]
    assert part['reponse'] == checkpoint.part.reponse == '-10'
    assert [trap['reponse'] for trap in part['pieges']] == ['-2']
    problems: list[str] = []
    check_object(question, 'Question', 'P1', problems)
    assert problems == []


@pytest.mark.parametrize('change, code', [
    (("id = 'MATH-101.C1.P1'", "id = 'MATH-101.C1.P9'"), 'E012'),
    (("id = 'MATH-101.C1.P1'", "id = 'MATH-101.C2.P1'"), 'E010'),
    (("reponse = '-2'", "reponse = '-10'"), 'E032'),
    (("erreur = 'signe:carre_du_signe'", "erreur = 'inconnue:mot'"), 'E012'),
])
def test_linter_reports_an_invalid_point_help(tree: Path, tmp_path: Path, change: tuple[str, str], code: str) -> None:
    assert POINT_TOML.count(change[0]) == 1
    root = _broken(tree, tmp_path, toml=CARTES_TOML + POINT_TOML.replace(*change))
    found = _lint(root)
    assert any(issue[0] == code and 'cartes.toml' in issue[1] for issue in found), found


@pytest.mark.parametrize('iso, words', [
    ('2026-12-18', '18 décembre 2026'), ('2026-08-01', '1er août 2026'), ('sans date', 'sans date')])
def test_dates_are_written_in_words(iso: str, words: str) -> None:
    assert export_web._french_date(iso) == words


def test_export_refuses_broken_cards_with_exit_code_1(tree: Path, tmp_path: Path,
                                                      capsys: pytest.CaptureFixture[str]) -> None:
    root = _broken(tree, tmp_path, md=CARTES_MD.replace('ref=K02 lire', 'ref=K09 lire'))
    out = tmp_path / 'sortie'
    assert export_web.main(['--racine', str(root), '--out', str(out), '--date', DATE]) == 1
    assert 'K09' in capsys.readouterr().err
    assert not out.exists()


def test_export_main_writes_the_files(tree: Path, tmp_path: Path) -> None:
    root = _broken(tree, tmp_path)
    out = tmp_path / 'sortie'
    assert export_web.main(['--racine', str(root), '--out', str(out), '--date', DATE]) == 0
    assert (out / 'manifest.json').is_file() and (out / 'chapters' / f'{CH}.json').is_file()
    assert (out / 'chapters' / f'{CH}.practice.json').is_file() and (out / 'chapters' / f'{CH}.quiz.json').is_file()
    assert (out / 'figures' / CH / 'echelle-priorites.svg').is_file()
    assert (out / 'figures' / CH / 'echelle-priorites.sombre.svg').is_file()


# --- render-content.mjs ---------------------------------------------------------------------------------------

def _node() -> str | None:
    node = shutil.which('node')
    if node is None or not (REPO_ROOT / 'app' / 'node_modules' / 'katex').is_dir():
        return None
    return node


def _render(node: str, folder: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run([node, str(RENDER), str(folder)], cwd=REPO_ROOT / 'app', capture_output=True, text=True,
                          encoding='utf-8', timeout=300)


def _md_fields(value: Any, where: str = '') -> list[tuple[str, dict[str, Any], str]]:
    found = []
    if isinstance(value, dict):
        for key, item in value.items():
            if key.endswith('_md') and (isinstance(item, str) or isinstance(item, list)):
                found.append((f'{where}.{key}', value, key))
            else:
                found += _md_fields(item, f'{where}.{key}')
    elif isinstance(value, list):
        for index, item in enumerate(value):
            found += _md_fields(item, f'{where}[{index}]')
    return found


@pytest.mark.skipif(_node() is None, reason='Node ou app/node_modules absent')
def test_render_content_adds_html_next_to_every_md_field(hand: dict[str, Any], tmp_path: Path) -> None:
    files = {rel: data for rel, data in hand['files'].items() if rel in ('manifest.json', f'chapters/{CH}.json')}
    export_web.write_files(tmp_path, files)
    result = _render(_node() or '', tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr
    chapter = json.loads((tmp_path / 'chapters' / f'{CH}.json').read_text(encoding='utf-8'))
    fields = _md_fields(chapter)
    assert len(fields) > 200
    for where, holder, key in fields:
        html_key = key[:-3] + '_html'
        assert html_key in holder, where
        if isinstance(holder[key], list):
            assert len(holder[html_key]) == len(holder[key]), where
    card = chapter['sections'][0]['cards'][0]
    assert 'class="katex"' in card['apres_html'] and '<math' in card['apres_html']
    assert '<annotation' not in card['apres_html']             # MathML kept for screen readers, without the TeX copy
    assert ' :' in card['apres_html']                          # French spacing before the colon
    titled = [card for section in chapter['sections'] for card in section['cards'] if card.get('titre_md')]
    assert titled and not any(card['titre_html'].startswith('<p>') for card in titled)     # inline rendering
    assert not chapter['mission']['body_html'].startswith('<p>')                             # one short line
    assert chapter['reading'][0]['body_html'].startswith('<p>')                              # block rendering
    again = _render(_node() or '', tmp_path)
    assert again.returncode == 0
    assert json.loads((tmp_path / 'chapters' / f'{CH}.json').read_text(encoding='utf-8')) == chapter


@pytest.mark.skipif(_node() is None, reason='Node ou app/node_modules absent')
def test_a_formula_in_code_is_never_cut_after_a_sign(tmp_path: Path) -> None:
    source = '`=NB.SI.ENS(D2:D130; "<"&$F$1)` et `EQUIV` et `=SOMME.SI.ENS(ventes!D2:D9000)` : fin'
    (tmp_path / 'x.json').write_text(json.dumps({'texte_md': source}), encoding='utf-8')
    assert _render(_node() or '', tmp_path).returncode == 0
    html = json.loads((tmp_path / 'x.json').read_text(encoding='utf-8'))['texte_html']
    word, long = '<span class="qa-word">{}</span>'.format, '<span class="qa-word qa-word-long">{}</span>'.format
    assert html.startswith(f'<code>{long("=NB.SI.ENS(D2:D130;")} {word("&quot;&lt;&quot;&amp;$F$1)")}</code> et <code>EQUIV</code>')
    assert '<code>=SOMME.SI.ENS(ventes!D2:D9000)</code>' in html                          # wider than a phone: may be cut
    assert '.qa-word { white-space: nowrap; }' in (REPO_ROOT / 'app' / 'src' / 'styles.css').read_text(encoding='utf-8')


@pytest.mark.skipif(_node() is None, reason='Node ou app/node_modules absent')
def test_a_line_never_ends_on_the_hyphen_of_a_pronoun(tmp_path: Path) -> None:
    source = "Que se passe-t-il ? Peut-on s'arrêter là, dis-tu ? Au-delà, soi-même, chef-lieu."
    (tmp_path / 'x.json').write_text(json.dumps({'titre_md': source}), encoding='utf-8')
    assert _render(_node() or '', tmp_path).returncode == 0
    html = json.loads((tmp_path / 'x.json').read_text(encoding='utf-8'))['titre_html']
    assert re.findall(r'<span class="qa-word">(.*?)</span>', html) == ['passe-t-il', 'Peut-on', 'dis-tu']
    assert re.sub(r'<[^>]+>', '', html).replace('\u202f', ' ').replace('\xa0', ' ') == source


@pytest.mark.skipif(_node() is None, reason='Node ou app/node_modules absent')
def test_a_unit_never_starts_a_line_alone(tmp_path: Path) -> None:
    (tmp_path / 'x.json').write_text(json.dumps({'texte_md': 'De 25 % à $30$ %, en % ? Soit 12 k€, en k€ ou en euros.'}),
                                     encoding='utf-8')
    assert _render(_node() or '', tmp_path).returncode == 0
    html = json.loads((tmp_path / 'x.json').read_text(encoding='utf-8'))['texte_html']
    assert re.findall(r'(\w+|>)\xa0(%|k€)', html) == [('25', '%'), ('>', '%'), ('en', '%'), ('12', 'k€'), ('en', 'k€')]
    assert 'ou en euros' in html


@pytest.mark.skipif(_node() is None, reason='Node ou app/node_modules absent')
def test_the_title_of_a_chapter_never_starts_a_line_with_a_colon(tmp_path: Path) -> None:
    """`titre` has no `_html` twin: the app shows it as it is, in a title of two lines on a phone."""
    titles = ['Résultat et trésorerie : pourquoi ?', 'Le mot « juste »', 'Les formules =SI(A1>0;1;0)']
    (tmp_path / 'x.json').write_text(json.dumps({'titre': titles[0], 'sections': [{'titre': title} for title in titles[1:]]}), encoding='utf-8')
    assert _render(_node() or '', tmp_path).returncode == 0
    data = json.loads((tmp_path / 'x.json').read_text(encoding='utf-8'))
    assert [data['titre'], *(section['titre'] for section in data['sections'])] == [
        'Résultat et trésorerie\u202f: pourquoi\u202f?', 'Le mot «\u202fjuste\u202f»', titles[2]]


@pytest.mark.skipif(_node() is None, reason='Node ou app/node_modules absent')
def test_render_content_lists_the_final_bytes_of_every_file(hand: dict[str, Any], tmp_path: Path) -> None:
    """fichiers.json: what the app compares the courses kept on the device with."""
    sheet = f'classeurs/{CH}/ventes.0123abcd.csv'
    export_web.write_files(tmp_path, {rel: data for rel, data in hand['files'].items() if rel == 'manifest.json' or f'/{CH}' in rel}
                           | {sheet: b'\xef\xbb\xbfdate;montant\r\n2025-03-04;1250,50\r\n'})
    assert _render(_node() or '', tmp_path).returncode == 0
    listed = json.loads((tmp_path / 'fichiers.json').read_text(encoding='utf-8'))
    written = {path.relative_to(tmp_path).as_posix(): path.read_bytes() for path in sorted(tmp_path.rglob('*'))
               if path.is_file() and path.parent != tmp_path}
    assert {f'chapters/{CH}.json', f'chapters/{CH}.practice.json', f'chapters/{CH}.quiz.json'} < set(written)
    assert any(rel.endswith('.sombre.svg') for rel in written)
    assert set(listed) == set(INTERFACES['ContentFiles']) - {'moteur'}          # Python, which only `npm run content` prepares
    assert set(listed['classeurs']) == {sheet} and set(listed['fichiers']) == set(written) - {sheet}
    for rel, data in written.items():
        entry = (listed['fichiers'] | listed['classeurs'])[rel]
        assert entry == [hashlib.sha256(data).hexdigest()[:16], len(data), entry[2]], rel
        assert 0 < entry[2] <= len(data) + 32
    assert _render(_node() or '', tmp_path).returncode == 0          # rendered twice: the same list, which does not list itself
    assert json.loads((tmp_path / 'fichiers.json').read_text(encoding='utf-8')) == listed
    lesson = tmp_path / 'chapters' / f'{CH}.json'
    data = json.loads(lesson.read_text(encoding='utf-8'))
    lesson.write_text(json.dumps({**data, 'duree_min': data['duree_min'] + 1}), encoding='utf-8')
    assert _render(_node() or '', tmp_path).returncode == 0
    again = json.loads((tmp_path / 'fichiers.json').read_text(encoding='utf-8'))
    changed = {rel for rel in listed['fichiers'] if again['fichiers'][rel] != listed['fichiers'][rel]}
    assert changed == {f'chapters/{CH}.json'} and again['version'] != listed['version']
    (tmp_path / sheet).write_bytes(b'\xef\xbb\xbfdate;montant\r\n')
    assert _render(_node() or '', tmp_path).returncode == 0
    last = json.loads((tmp_path / 'fichiers.json').read_text(encoding='utf-8'))
    assert last['fichiers'] == again['fichiers'] and last['version'] != again['version']


@pytest.mark.skipif(_node() is None, reason='Node ou app/node_modules absent')
def test_the_list_has_every_spreadsheet_file_as_it_was_written(real: dict[str, Any], tmp_path: Path) -> None:
    """The app keeps them with the courses, without opening the chapter (V2.md §5.2): the very bytes of C<n>/fichiers/."""
    sheets = {rel: data for rel, data in real['files'].items() if rel.startswith('classeurs/')}
    assert sheets
    lesson = f'chapters/{sorted(sheets)[0].split("/")[1]}.json'
    export_web.write_files(tmp_path, {'manifest.json': b'{}', lesson: real['files'][lesson], **sheets})
    assert _render(_node() or '', tmp_path).returncode == 0
    listed = json.loads((tmp_path / 'fichiers.json').read_text(encoding='utf-8'))
    assert set(listed['classeurs']) == set(sheets)
    for rel, entry in listed['classeurs'].items():
        chapter_id, name = rel.split('/')[1:]
        module_id, chapter = chapter_id.split('.')
        stem, _, suffix = name.split('.')
        source = (REPO_ROOT / 'academy' / 'content' / 'modules' / module_id / chapter / 'fichiers' / f'{stem}.{suffix}').read_bytes()
        assert (tmp_path / rel).read_bytes() == source, rel                          # nothing is rendered in them
        assert entry[:2] == [hashlib.sha256(source).hexdigest()[:16], len(source)], rel
    # An older version of the app refuses the whole list when one path of `fichiers` is not one of these, and says that the
    # network answers with a page: a device that still has it would no longer receive any course.
    known = re.compile(r'(?:chapters/[A-Z]+-[0-9]{3}\.C[0-9]+(?:\.(?:practice|quiz))?\.json|figures/[A-Z]+-[0-9]{3}\.C[0-9]+/[^/?#]+\.svg)')
    assert list(listed['fichiers']) == [lesson]
    assert all(known.fullmatch(rel) for rel in listed['fichiers'])


@pytest.mark.skipif(_node() is None, reason='Node ou app/node_modules absent')
def test_render_content_fails_on_an_invalid_formula_and_names_the_field(tmp_path: Path) -> None:
    (tmp_path / 'chapters').mkdir()
    (tmp_path / 'chapters' / 'X.json').write_text(json.dumps({'sections': [{'body_md': 'Un $\\frac{1}{$ faux.'}]}),
                                                 encoding='utf-8')
    result = _render(_node() or '', tmp_path)
    assert result.returncode == 1
    assert 'X.json' in result.stdout + result.stderr and 'body_md' in result.stdout + result.stderr


def test_a_figure_takes_the_hue_of_its_subject_and_keeps_its_words_in_ink() -> None:
    svg = ('<svg class="f"><style>.f { color: #111; font-family: serif; } .txt { fill: currentColor; font-size: 13px; }\n'
           '.axe { stroke: currentColor; stroke-width: 1.4; fill: none; } .fort { stroke: currentColor; stroke-width: 3; fill: none; }\n'
           '.zone { fill: currentColor; fill-opacity: 0.12; } .plein { fill: currentColor; }</style><path class="fort"/></svg>')
    light, dark = (export_web.tint_svg(svg, 'finance', dark=dark) for dark in (False, True))
    (line, flat), (night, _) = export_web.FIGURE_INKS['finance']
    added = light.replace(svg[:svg.index('</style>')], '')
    assert f'.fort {{ stroke: {line}; }}' in added and f'.plein {{ fill: {line}; }}' in added
    assert f'.zone {{ fill: {flat}; fill-opacity: 0.26; }}' in added
    assert '.txt' not in added and '.axe' not in added and '.f ' not in added
    assert night in dark and line not in dark
    assert light.endswith('</style><path class="fort"/></svg>')
    assert export_web.tint_svg('<svg/>', 'finance', dark=False) == '<svg/>'
    # the same, for a figure drawn by attributes
    drawn = ('<svg><rect fill="currentColor" fill-opacity="0.2" stroke="currentColor" stroke-width="1"/>'
             '<line stroke="currentColor" stroke-width="1.4"/><text fill="currentColor">a</text></svg>')
    assert export_web.tint_svg(drawn, 'finance', dark=False) == drawn.replace(
        'fill="currentColor" fill-opacity="0.2" stroke="currentColor"', f'fill="{flat}" fill-opacity="0.44" stroke="{line}"')
    assert export_web.tint_svg(svg, 'inconnu', dark=False) == svg
    assert set(export_web.FIGURE_INKS) == set(export_web.DEPARTMENT_DOMAINS.values()) - {'langues'}
