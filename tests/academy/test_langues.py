from __future__ import annotations

# The languages (docs/quant_academy/LANGUES.md): the compiler academy/tools/langues.py, its place in export_web.py and in
# app/scripts/render-content.mjs, and the types of app/src/content/langues.ts.
#
# Source of the tests: fixtures/semaine_zh (two days, one card of each kind, whistles instead of voices). Its compiled form,
# app/tests/langues/contenu, feeds the tests of the app: a test here says when it must be written again.

import json
import re
import shutil
import struct
import subprocess
from pathlib import Path
from typing import Any

import pytest
import test_export_web as web

from academy.engine import grading
from academy.tools import export_web, langues

REPO_ROOT = Path(__file__).resolve().parents[2]
FIXTURE = Path(__file__).resolve().parent / 'fixtures' / 'semaine_zh'
COMPILED = REPO_ROOT / 'app' / 'tests' / 'langues' / 'contenu'
SECOND = FIXTURE.parent / 'semaine_zh_s2'                      # laid over FIXTURE: a second week, of one day
COMPILED_2 = REPO_ROOT / 'app' / 'tests' / 'langues' / 'contenu2'
LANGUES_TS = REPO_ROOT / 'app' / 'src' / 'content' / 'langues.ts'
DOC = REPO_ROOT / 'docs' / 'quant_academy' / 'LANGUES.md'
REAL = REPO_ROOT / 'academy' / 'content' / 'langues' / 'zh'
WEEK = 'langues/zh/S1.json'
MD, TOML, SONS = 'S1/cartes.md', 'S1/cartes.toml', 'S1/sons/sons.tsv'
NODE = shutil.which('node')
needs_node = pytest.mark.skipif(NODE is None or not (REPO_ROOT / 'app' / 'node_modules').is_dir(),
                                reason='Node et app/node_modules absents')


@pytest.fixture(scope='module')
def files() -> dict[str, bytes]:
    return langues.compile_langues(FIXTURE)


@pytest.fixture(scope='module')
def week(files: dict[str, bytes]) -> dict[str, Any]:
    return json.loads(files[WEEK])


@pytest.fixture
def copy(tmp_path: Path) -> Path:
    shutil.copytree(FIXTURE, tmp_path / 'contenu')
    return tmp_path / 'contenu'


def _edit(root: Path, name: str, old: str, new: str) -> None:
    path = root / 'langues' / 'zh' / name
    text = path.read_text(encoding='utf-8')
    assert old in text, old
    path.write_text(text.replace(old, new, 1), encoding='utf-8')


def _cards(week: dict[str, Any]) -> list[dict[str, Any]]:
    return [card for day in week['jours'] for step in day['etapes'] for card in step['cartes']]


def _render(folder: Path) -> None:
    subprocess.run([str(NODE), str(web.RENDER), str(folder)], check=True, capture_output=True, timeout=120)


# --- What comes out ---------------------------------------------------------------------------------------------------

def test_the_example_week_compiles_into_an_index_a_week_and_a_bundle(files: dict[str, bytes], week: dict[str, Any]) -> None:
    index = json.loads(files[langues.INDEX])
    assert set(files) == {langues.INDEX, WEEK, week['sons']['chemin']}
    entry = index['langues'][0]
    assert (entry['code'], entry['lang'], entry['voix']['B']['chinois']) == ('zh', 'zh-Hans', '李明')
    assert entry['semaines'][0]['jours'] == [
        {'id': 'zh.J1', 'n': 1, 'titre': 'Saluer', 'duree_min': 45, 'court_min': 30, 'mots': 4, 'phrases': 1},
        {'id': 'zh.J2', 'n': 2, 'titre': 'Se quitter', 'duree_min': 45, 'court_min': 25, 'mots': 3, 'phrases': 1}]
    assert {card['kind'] for card in _cards(week)} == set(langues.BLOCKS)
    assert [card['id'] for card in _cards(week)][:2] == ['zh.J1.c01', 'zh.J1.c02']
    assert all(raw.startswith(b'{"id":"') for rel, raw in files.items() if rel.endswith('.json'))
    assert langues.compile_langues(FIXTURE) == files


def test_two_weeks_compile_into_contenu2_and_leave_the_first_one_as_it_was(tmp_path: Path, files: dict[str, bytes]) -> None:
    root = tmp_path / 'deux'
    shutil.copytree(FIXTURE, root)
    shutil.copytree(SECOND, root, dirs_exist_ok=True)
    made = langues.compile_langues(root)
    second = 'langues/zh/S2.json'
    assert {path: raw for path, raw in made.items() if '/S1.' in path} == {path: raw for path, raw in files.items() if '/S1.' in path}
    first, later = json.loads(made[WEEK]), json.loads(made[second])
    assert later['dialogues'][0] == first['dialogues'][1]                  # quoted: copied as it was, day and all
    assert later['mots'][0] == next(word for word in first['mots'] if word['cle'] == 'zh.m.谢谢')
    assert 'zh.m.谢谢' not in later['jours'][0]['mots']
    for key in ['zh.m.谢谢', *(line['son'] for line in later['dialogues'][0]['repliques'])]:
        assert later['sons']['table'][key]['octets'] == first['sons']['table'][key]['octets']
    assert [week['id'] for week in json.loads(made[langues.INDEX])['langues'][0]['semaines']] == ['zh.S1', 'zh.S2']
    for path, raw in made.items():                             # app/tests/langues/contenu2 is up to date
        written = (COMPILED_2 / path).read_bytes()
        if path.endswith('.json'):
            old, new = json.loads(written), json.loads(raw)
            if path == second:
                assert (old['mots'][0]['cle'], old['sons']) == (new['mots'][0]['cle'], new['sons'])
        else:
            assert written == raw


def test_a_word_of_another_week_with_a_close_meaning_is_never_offered(tmp_path: Path) -> None:
    root = tmp_path / 'deux'
    shutil.copytree(FIXTURE, root)
    shutil.copytree(SECOND, root, dirs_exist_ok=True)
    _edit(root, 'mots.tsv', 'péngyou\tami; amie', 'péngyou\tmerci; ami')
    made = langues.compile_langues(root)
    words = {word['cle']: word for name in ('S1', 'S2') for word in json.loads(made[f'langues/zh/{name}.json'])['mots']}
    assert 'zh.m.朋友' in words['zh.m.谢谢']['a_eviter'] and 'zh.m.谢谢' in words['zh.m.朋友']['a_eviter']


def test_a_week_quotes_every_kind_of_key_of_an_earlier_week(tmp_path: Path) -> None:
    root = tmp_path / 'deux'
    shutil.copytree(FIXTURE, root)
    shutil.copytree(SECOND, root, dirs_exist_ok=True)
    _edit(root, 'S2/cartes.md', 'montre=zh.m.谢谢', 'montre=zh.m.谢谢,zh.p001,zh.f01.我叫,zh.r02.拜拜')
    _edit(root, 'S2/cartes.md', ':::carte titre="Pour partir"',
          ':::ecouter paires=ma1-ma4 ecoutes=4\nDeux sons.\n:::\n\n:::dire phrases=zh.p001\nDis-la.\n--- grille ---\n- Dit.\n- Sans lire.\n:::\n\n'
          ':::ecouter tons=zh.o.ma1-ma4.1,zh.o.ma1-ma4.2 ecoutes=4\nUn son.\n:::\n\n:::carte titre="Pour partir"')
    later = json.loads(langues.compile_langues(root)['langues/zh/S2.json'])
    assert [pair['id'] for pair in later['paires']] == ['ma1-ma4', 'shu1-shu4']
    assert {'zh.p001', 'zh.f01.我叫', 'zh.r02.拜拜', 'zh.o.ma1-ma4.1', 'zh.o.ma1-ma4.2'} <= set(later['sons']['table'])
    assert [sentence['cle'] for sentence in later['phrases']] == ['zh.p001', 'zh.p004']


@pytest.mark.parametrize(('week_name', 'old', 'new'), [
    ('S1', 'montre=zh.p001\n', 'montre=zh.m.老师\n'),
    ('S1', 'ref=zh.d01 ', 'ref=zh.d08 '),
    ('S1', 'paires=ma1-ma4 ', 'paires=shu1-shu4 '),
    ('S2', 'montre=zh.m.谢谢', 'montre=zh.m.明天'),
])
def test_a_key_of_a_later_week_or_of_no_week_is_refused(tmp_path: Path, week_name: str, old: str, new: str) -> None:
    root = tmp_path / 'deux'
    shutil.copytree(FIXTURE, root)
    shutil.copytree(SECOND, root, dirs_exist_ok=True)
    _edit(root, f'{week_name}/cartes.md', old, new)
    with pytest.raises(langues.LanguesError) as refused:
        langues.compile_langues(root)
    assert new.split('=')[1].strip() in str(refused.value)


def test_every_sound_of_the_bundle_is_a_whole_m4a(files: dict[str, bytes], week: dict[str, Any]) -> None:
    sons, raw = week['sons'], files[week['sons']['chemin']]
    assert re.fullmatch(r'sons/zh/S1\.[0-9a-f]{8}\.bin', sons['chemin'])
    assert sons['octets'] == len(raw) and sons['empreinte'].startswith(sons['chemin'].split('.')[1])
    end = 0
    for key, son in sons['table'].items():
        part = raw[son['debut']:son['debut'] + son['octets']]
        assert son['debut'] == end and part[4:8] == b'ftyp', key
        assert langues.audio_info(part) == (son['duree_ms'], 1)
        end += son['octets']
    assert end == len(raw)


def test_a_line_without_its_own_sound_takes_one_that_says_the_same(week: dict[str, Any]) -> None:
    lines = {line['cle']: line for scene in week['dialogues'] for line in scene['repliques']}
    assert lines['zh.d01.1']['son'] == 'zh.d01.1'
    assert lines['zh.d01.2']['son'] == 'zh.m.谢谢'
    assert lines['zh.d02.1']['son'] == 'zh.p001'
    words = {word['chinois']: (word['son'], word['son_de']) for word in week['mots']}
    assert words['谢谢'] == ('zh.m.谢谢', 'mot') and words['叫'] == ('zh.p001', 'phrase')
    assert '明天' not in words                                          # no day yet: read, never published


def test_the_first_name_is_the_voice_for_a_and_the_student_for_b(week: dict[str, Any]) -> None:
    lines = {line['cle']: line for scene in week['dialogues'] for line in scene['repliques']}
    assert (lines['zh.d02.1']['chinois'], lines['zh.d02.1']['prenom']) == ('你好！我叫……。', True)
    voice = lines['zh.d02.2']
    assert (voice['chinois'], voice['pinyin'], voice['fr_md'], voice['prenom']) == (
        '我叫王芳。再见！', 'Wǒ jiào Wáng Fāng. Zàijiàn!', "Je m'appelle Wáng Fāng. Au revoir\u202f!", False)


def test_the_cases_give_every_other_version_of_a_sentence(copy: Path, week: dict[str, Any]) -> None:
    line = week['dialogues'][1]['repliques'][2]
    assert [(v['choix'], v['chinois'], v['fr_md'], v['son']) for v in line['variantes']] == [
        ({'motif': 'stage'}, '我是实习生。再见！', 'Je suis stagiaire. Au revoir\u202f!', None)]
    _edit(copy, 'langue.toml', '[[case]]', "[[case]]\nid = 'mot'\ntitre = 'Au revoir'\nchoix = [\n"
          "  { id = 'a', chinois = '再见', pinyin = 'Zàijiàn', francais = 'Au revoir' },\n"
          "  { id = 'b', chinois = '拜拜', pinyin = 'Báibái', francais = 'Salut' },\n]\n\n[[case]]")
    made = json.loads(langues.compile_langues(copy)[WEEK])['dialogues'][1]['repliques'][2]['variantes']
    assert [v['choix'] for v in made] == [{'mot': 'a', 'motif': 'stage'}, {'mot': 'b', 'motif': 'etudes'},
                                         {'mot': 'b', 'motif': 'stage'}]
    assert made[2]['chinois'] == '我是实习生。拜拜！'


def test_each_sentence_and_each_sound_carries_its_review(week: dict[str, Any]) -> None:
    assert {found['cle']: found['relue_le'] for found in week['phrases']} == {'zh.p001': None, 'zh.p002': '2026-12-20'}
    assert week['sons']['table']['zh.m.再见']['relu_le'] == '2026-12-20'
    assert week['sons']['table']['zh.p001']['relu_le'] is None
    assert week['sons']['table']['zh.p001']['voix'] == 'synthese'


def test_a_choice_that_is_a_sound_is_named_after_its_place_on_screen(week: dict[str, Any]) -> None:
    for ident, question in week['questions'].items():
        choices = question['parts'][0]['choix']
        if not all('son' in choice for choice in choices):
            continue
        shown = [choices[index]['texte_md'] for index in grading.choice_order(len(choices), ident)]
        assert shown == [f'Son {place}' for place in range(1, len(choices) + 1)]


def test_the_answers_of_a_listening_are_french_words(week: dict[str, Any]) -> None:
    labels = {pair['id']: [side['etiquette'] for side in pair['cotes']] for pair in week['paires']}
    assert labels == {'ma1-ma4': ['Elle tient', 'Elle tombe'], 'bao3-pao3': ['b, sans souffle', 'p, avec souffle']}
    run = next(card['serie'] for card in _cards(week) if card.get('serie', {}).get('type') == 'tons')
    assert run['tons'][1] == {'son': 'zh.o.ma1-ma4.2', 'ton': 4, 'etiquette': 'Elle tombe'}


@pytest.mark.parametrize(('pinyin', 'count', 'name'), [
    ('mǎi', 1, 'mai3'), ('nǐ hǎo', 2, 'nihao33'), ('nǚ', 1, 'nv3'), ('xièxie', 2, 'xiexie40'), ('Běijīngrén', 3, 'beijingren312')])
def test_pinyin_names(pinyin: str, count: int, name: str) -> None:
    assert (langues.syllables(pinyin), langues.numbered(pinyin)) == (count, name)


def test_segment_finds_only_the_unknown_characters() -> None:
    assert langues.segment('我们加个微信吧。', ['我们', '加', '微信', '吧', '我']) == ['个']


# --- Types ------------------------------------------------------------------------------------------------------------

def _langues_types() -> tuple[dict[str, dict[str, tuple[str, bool]]], dict[str, set[str]], dict[str, list[str]]]:
    """Interfaces of langues.ts with the fields they inherit, literal aliases, and unions of interfaces."""
    text = re.sub(r'/\*\*.*?\*/', '', re.sub(r'(?<!:)//[^\n]*', '', LANGUES_TS.read_text(encoding='utf-8')), flags=re.S)
    interfaces: dict[str, dict[str, tuple[str, bool]]] = {}
    for found in re.finditer(r'export interface (\w+)(?: extends (\w+))? \{\n(.*?)\n\}', text, re.S):
        fields = dict((interfaces.get(found.group(2)) or web.INTERFACES[found.group(2)]) if found.group(2) else {})
        for line in filter(None, map(str.strip, found.group(3).split('\n'))):
            field = re.fullmatch(r'(\w+)(\??): (.+);', line)
            assert field is not None, line
            fields[field.group(1)] = (field.group(3), field.group(2) == '?')
        interfaces[found.group(1)] = fields
    aliases, unions = {}, {}
    for found in re.finditer(r'export type (\w+) =(.*?);', text, re.S):
        values = re.findall(r"'([^']*)'", found.group(2))
        if values:
            aliases[found.group(1)] = set(values)
        else:
            unions[found.group(1)] = re.findall(r'\w+', found.group(2))
    return interfaces, aliases, unions


@pytest.fixture
def types(monkeypatch: pytest.MonkeyPatch) -> dict[str, list[str]]:
    """web.check_object also knows langues.ts during the test; returns the unions."""
    interfaces, aliases, unions = _langues_types()
    for name, fields in interfaces.items():
        monkeypatch.setitem(web.INTERFACES, name, fields)
    for name, values in aliases.items():
        monkeypatch.setitem(web.ALIASES, name, values)
    return unions


def _member(value: dict[str, Any], tag: str, union: list[str]) -> str:
    return next(name for name in union if web.INTERFACES[name][tag][0] == f"'{value[tag]}'")


def _check_types(week: dict[str, Any], index: dict[str, Any], unions: dict[str, list[str]]) -> list[str]:
    problems: list[str] = []
    web.check_object(index, 'IndexLangues', 'index', problems)
    week = json.loads(json.dumps(week))
    for card in _cards(week):
        run = card.get('serie')
        if run is not None:
            web.check_object(run, _member(run, 'type', unions['Serie']), card['id'] + '.serie', problems)
            del card['serie']
        web.check_object(card, _member(card, 'kind', unions['CarteLangue']), card['id'], problems)
    for day in week['jours']:
        for step in day['etapes']:
            step['cartes'] = []
    web.INTERFACES['CarteLangue'] = {}
    try:
        web.check_object(week, 'Semaine', 'S1', problems)
    finally:
        del web.INTERFACES['CarteLangue']
    return problems


def test_the_files_match_langues_ts(types: dict[str, list[str]], files: dict[str, bytes], week: dict[str, Any]) -> None:
    assert _check_types(week, json.loads(files[langues.INDEX]), types) == []
    rendered = json.loads((COMPILED / WEEK).read_text(encoding='utf-8'))
    assert _check_types(rendered, json.loads((COMPILED / langues.INDEX).read_text(encoding='utf-8')), types) == []


def test_the_checker_of_types_sees_a_wrong_key_and_a_wrong_value(types: dict[str, list[str]], files: dict[str, bytes],
                                                                week: dict[str, Any]) -> None:
    index = json.loads(files[langues.INDEX])
    for change in ({'mots': 3}, {'nouveau': 1}, {'sons': {**week['sons'], 'type': 'audio/ogg'}}):
        assert _check_types({**week, **change}, index, types) != []


# --- Refused, one by one -------------------------------------------------------------------------------------------------

CARD = ':::carte titre="Dire ton nom" montre=zh.p001\n'
REFUSED = [
    # L001: files and columns
    ('mots.tsv', 'mot\tpinyin', 'mot\tpin', 'L001', 'colonne(s) absente(s) : pinyin'),
    ('mots.tsv', 'theme\n', 'theme\tnote\n', 'L001', 'colonne(s) inconnue(s) : note'),
    ('mots.tsv', '谢谢\txièxie\tmerci', '谢谢\txièxie\tmerci\tet\tencore', 'L001', '10 cellules pour 8 colonnes'),
    ('mots.tsv', '\n', '\r\n', 'L001', 'fins de ligne Unix'),
    ('langue.toml', "lang = 'zh-Hans'", 'lang = ', 'L001', ''),
    # L002: data
    ('mots.tsv', '再见\tzàijiàn\tau revoir\t2', '你好\tnǐ hǎo\tau revoir\t2', 'L002', '« 你好 » en double'),
    ('mots.tsv', 'xièxie', 'xiè', 'L002', '2 caractère(s), « xiè » 1 syllabe(s)'),
    ('mots.tsv', 'merci\t1\tS1', 'merci\t1\tS2', 'L002', 'le jour 1 est dans la semaine S1'),
    ('mots.tsv', 'merci\t1\tS1\t2', 'merci\t1\tS1\t3', 'L002', 'sens « 3 »'),
    ('mots.tsv', '我\twǒ\tje, moi\t1', '我\twǒ\tje, moi\t2', 'L002', '« 我 » n\'est pas encore appris le jour 1'),
    ('phrases.tsv', 'dire\tSaluer', 'lire\tSaluer', 'L002', 'rôle « lire »'),
    ('phrases.tsv', '2026-12-20', '20/12/2026', 'L002', 'une date AAAA-MM-JJ'),
    ('phrases.tsv', 'Wǒ jiào …', 'Wǒ jiào', 'L002', 'marquent le prénom'),
    ('dialogues.tsv', '\t2\tA\t', '\t3\tA\t', 'L002', 'rangs 1, 2, 3'),
    ('dialogues.tsv', '\t2\tB\t谢谢', '\t2\tC\t谢谢', 'L002', 'genre (dialogue ou scène)'),
    ('paires.tsv', '骂\tmà', '骂\tmò', 'L002', 'deux fois la même syllabe'),
    ('langue.toml', "pinyin = 'liúxuéshēng'", "pinyin = 'liú xué shēng'", 'L002', 'est une case à changer'),
    # L003: cartes.md
    (MD, '## Jour 1. Saluer {#J1}', '## Jour 1 : Saluer {#J1}', 'L003', 'titre mal formé'),
    (MD, '## Jour 1. Saluer {#J1}', '## Jour 1. Saluer {#J3}', 'L003', 'titre mal formé'),
    (MD, '## Jour 2. Se quitter {#J2}', '## Jour 8. Se quitter {#J8}', 'L003', 'pas dans la semaine 1'),
    (MD, '## Jour 2. Se quitter {#J2}', '## Jour 1. Se quitter {#J1}', 'L003', 'les jours se suivent'),
    (MD, '### Séance : essayer, 5 min', '### Séance : jouer, 5 min', 'L003', 'étape mal formée'),
    (MD, '### Séance : essayer, 5 min', '### Matin : essayer, 5 min', 'L003', 'ou une seule séance'),
    (MD, '### Soir : comprendre', '### Matin : comprendre', 'L003', 'matin, puis midi, puis soir'),
    (MD, '### Matin : réviser, 10 min\n', '### Matin : réviser, 10 min\n\n:::carte\nTexte.\n:::\n', 'L003', 'n\'a pas de carte'),
    (MD, CARD, 'Un mot.\n\n' + CARD, 'L003', 'texte hors d\'une carte'),
    (MD, CARD, ':::exo\n', 'L003', 'carte inconnue « exo »'),
    (MD, CARD, ':::tracer\n', 'L003', 'lot suivant'),
    (MD, CARD, ':::carte son=zh.p001\n', 'L003', 'dans cartes.toml'),
    (MD, CARD, ':::carte couleur=bleu\n', 'L003', 'attribut « couleur » inconnu'),
    (MD, CARD, ':::carte montre=zh.p002\n', 'L003', 'appris après le jour 1'),
    (MD, CARD, ':::carte montre=zh.m.猫\n', 'L003', '« zh.m.猫 » inconnu'),
    (MD, "我叫, puis ton nom, et rien d'autre.\n:::", "我叫, puis ton nom.\n", 'L003', 'titre dans la carte ouverte'),
    (MD, "我叫, puis ton nom, et rien d'autre.", 'mot ' * 61, 'L003', '61 mots, 60 au plus'),
    (MD, '--- apres ---\n你好', '你好', 'L003', '« --- apres --- » est obligatoire'),
    (MD, 'ref=K02', 'ref=K09', 'L003', 'question « K09 » absente'),
    (MD, 'ref=K02', 'ref=K02 paires=ma1-ma4', 'L003', 'une seule chose à la fois'),
    (MD, 'paires=ma1-ma4', 'paires=bao3-pao3', 'L003', 'prévue après le jour 1'),
    (MD, 'ecoutes=12', 'ecoutes=2', 'L003', 'un nombre de 4 à 60'),
    (MD, 'tons=zh.o.ma1-ma4.1,zh.o.ma1-ma4.2', 'tons=zh.o.ma1-ma4.1', 'L003', 'au moins deux'),
    (MD, 'passes=ecoute:3,', 'passes=ecoute:9,', 'L003', 'passe « ecoute:9 »'),
    (MD, 'ref=zh.d01', 'ref=zh.d05', 'L003', 'dialogue « zh.d05 » inconnu'),
    (MD, 'phrases=zh.p001 prises=3', 'phrases=zh.p001 libre=oui', 'L003', 'ou libre=oui'),
    (MD, '- J\'ai parlé sans lire.\n', 'J\'ai parlé sans lire.\n', 'L003', 'un critère par ligne'),
    (MD, "- L'enregistrement est gardé.\n", '', 'L003', 'de 2 à 5 critères'),
    # L003: cartes.toml
    (TOML, "titre = 'Se présenter'", '', 'L003', 'titre de la semaine'),
    (TOML, "type = 'qcm'", "type = 'texte'", 'L003', 'efface les tons'),
    (TOML, "type = 'qcm'", "type = 'pinyin'", 'L003', 'seul « qcm »'),
    (TOML, "id = 'K03'", "id = 'K02'", 'L003', 'chacun une fois'),
    (TOML, 'correct = true', 'correct = false', 'L003', 'un seul « correct = true »'),
    (TOML, "texte = 'bonjour'", "texte = 'merci'", 'L003', 'deux choix se lisent pareil'),
    (TOML, "texte = 'bonjour'", "correct = false", 'L003', 'un texte, un son, ou les deux'),
    (TOML, "solution = 'Elle part de haut et tombe.'\n", '', 'L003', 'solution'),
    (TOML, "sons = ['zh.o.ma1-ma4.2']\n", '', 'L003', 'ne fait rien entendre'),
    # L004: sounds
    (TOML, "sons = ['zh.m.谢谢']", "sons = ['zh.m.猫']", 'L004', 'son « zh.m.猫 » absent'),
    (SONS, 'zh.d01.1\td01-1.m4a', 'zh.d01.1\tautre.m4a', 'L004', 'le fichier « autre.m4a » n\'existe pas'),
    (SONS, 'zh.f01.我叫', 'zh.x01.我叫', 'L004', 'ne commence pas par « zh.f »'),
    (SONS, '谢谢\txièxie\tvoix réelle', '谢谢\txièxie\tvoix de synthèse', 'L004', 'jamais de voix de synthèse pour un mot seul'),
    (SONS, '谢谢\txièxie\tvoix réelle', '谢谢\txièxie\trobot', 'L004', 'voix « robot »'),
    (SONS, '你好！我叫李明。\tNǐ hǎo! Wǒ jiào Lǐ Míng.', '你好！我叫王芳。\tNǐ hǎo! Wǒ jiào Wáng Fāng.', 'L004', 'il dit « 你好！我叫王芳。 »'),
    (SONS, 'zh.o.bao3-pao3.2', 'zh.o.bao3-pao3.3', 'L004', 'son « zh.o.bao3-pao3.2 » absent'),
    (SONS, '\t0,12', '\t0,7', 'L004', 'de 0 à 0,5'),
    (SONS, '\t0,12', '\t', 'L004', 'colonne ecart'),
    # L005: licences
    ('sources.toml', "'mots.tsv', ", '', 'L005', 'mots.tsv n\'a ni licence ni auteurs'),
    ('sources.toml', "auteurs = 'Quant Academy'", "auteurs = ''", 'L005', 'tous remplis'),
    ('sources.toml', "licence = 'Fabriqué pour les tests'", "licence = 'CC BY 4.0'", 'L005', 'l\'adresse de son texte'),
    (SONS, 'Sifflement\tFabriqué pour les tests', '\tFabriqué pour les tests', 'L005', 'sans auteur ou sans licence'),
    (SONS, 'Sifflement\tFabriqué pour les tests', 'Sifflement\tCC0', 'L005', 'licence « CC0 »'),
    (SONS, 'tests\texemple', 'tests\tailleurs', 'L005', 'absente de sources.toml'),
    # L006: to have reviewed first
    ('phrases.tsv', '1\t1\tS1\t你好！我叫……。\tNǐ hǎo! Wǒ jiào …\tBonjour ! Je m\'appelle …\tdire\tSaluer, se présenter\tTatoeba',
     '73\t1\tS1\t你好！我叫……。\tNǐ hǎo! Wǒ jiào …\tBonjour ! Je m\'appelle …\tdire\tSaluer, se présenter\t', 'L006',
     'ni relue ni attestée'),
    # L007: text on screen
    (MD, "Écoute, puis choisis une réponse à l'oreille.", 'On te dit 你好.', 'L007', 'se lit avant la réponse'),
    (MD, "Écoute, puis choisis une réponse à l'oreille.", 'On te dit nǐ hǎo.', 'L007', 'se lit avant la réponse'),
    (TOML, "texte = 'bonjour'", "texte = '你好'", 'L007', 'se lit avant la réponse'),
    (MD, 'Tu l\'entendras souvent.', 'Bravo.', 'L007', 'sans éloge'),
    (MD, 'Tu l\'entendras souvent.', 'Tu es au niveau A2.', 'L007', 'n\'annonce aucun niveau'),
    (MD, 'Tu l\'entendras souvent.', 'Tu l\'entendras \U0001f44b.', 'L007', 'pas d\'emoji'),
]


@pytest.mark.parametrize(('name', 'old', 'new', 'code', 'words'), REFUSED)
def test_each_mistake_is_refused_with_its_code(copy: Path, name: str, old: str, new: str, code: str, words: str) -> None:
    _edit(copy, name, old, new)
    with pytest.raises(langues.LanguesError) as caught:
        langues.compile_langues(copy)
    assert any(f'[{code}]' in problem and words in problem for problem in caught.value.problems), caught.value.problems
    assert all(problem.startswith('langues/zh/') for problem in caught.value.problems)


def test_a_sentence_to_hear_is_never_to_say(copy: Path) -> None:
    _edit(copy, 'phrases.tsv', 'dire\tSaluer', 'entendre\tSaluer')
    with pytest.raises(langues.LanguesError, match='une phrase à entendre, pas à dire'):
        langues.compile_langues(copy)


def test_a_dialogue_of_health_must_be_reviewed(copy: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(langues, 'SENSITIVE_DIALOGUES', frozenset({2}))
    with pytest.raises(langues.LanguesError, match=r'\[L006\]'):
        langues.compile_langues(copy)
    path = copy / 'langues' / 'zh' / 'dialogues.tsv'
    path.write_text(path.read_text(encoding='utf-8').replace('non relu', '2026-12-20'), encoding='utf-8')
    langues.compile_langues(copy)


def test_a_sentence_with_no_sound_or_an_unknown_word_is_refused_unless_announced(copy: Path) -> None:
    _edit(copy, 'dialogues.tsv', '谢谢！\tXièxie!', '谢个！\tXiège!')
    with pytest.raises(langues.LanguesError) as caught:
        langues.compile_langues(copy)
    said = '\n'.join(caught.value.problems)
    assert '« 个 » n\'est pas encore appris' in said and 'ajoute « zh.d01.2 » à sons.tsv' in said
    _edit(copy, TOML, "titre = 'Se présenter'", "titre = 'Se présenter'\n\n[[annonce]]\nmot = '个'\njour = 1")
    _, problems, _ = langues.check(copy)
    assert not any('« 个 »' in problem for problem in problems)


def _tagged(whole: bytes) -> bytes:
    """The same .m4a with a title inside: a udta box at the end of moov."""
    box = struct.pack('>I4sI4s4s', 20, b'udta', 12, b'\xa9nam', b'Nom.')
    start = whole.index(b'moov') - 4
    size = int.from_bytes(whole[start:start + 4], 'big')
    return whole[:start] + struct.pack('>I', size + len(box)) + whole[start + 4:start + size] + box + whole[start + size:]


def test_a_sound_file_out_of_the_table_or_not_a_sound_is_refused(copy: Path) -> None:
    folder = copy / 'langues' / 'zh' / 'S1' / 'sons'
    shutil.copy(folder / 'p001.m4a', folder / 'p002.m4a')
    with pytest.raises(langues.LanguesError, match='un son sans auteur ne se publie pas'):
        langues.compile_langues(copy)
    (folder / 'p002.m4a').unlink()
    whole = (folder / 'p001.m4a').read_bytes()
    for raw, words in ((b'RIFF' + whole, 'pas un fichier .m4a'), (whole[:-40], 'coupé ou abîmé'),
                       (whole.replace(b'mp4a', b'alac'), 'pas en AAC'), (_tagged(whole), 'étiquette')):
        (folder / 'p001.m4a').write_bytes(raw)
        with pytest.raises(langues.LanguesError, match=re.escape(words)):
            langues.compile_langues(copy)


def test_unused_sounds_questions_and_missing_days_are_notes_not_refusals(copy: Path) -> None:
    _edit(copy, MD, ':::recap refs=K03\n:::\n', ':::carte\nRien de neuf.\n:::\n')
    _, problems, notes = langues.check(copy)
    assert problems == []
    assert 'zh.S1 : la question K03 n\'est posée par aucune carte' in notes
    assert 'zh.S1 : pas encore de cartes pour le(s) jour(s) 3, 4, 5, 6, 7' in notes


def test_the_time_with_a_person_is_a_step_of_its_own_and_never_of_a_short_day(copy: Path) -> None:
    _edit(copy, MD, '### Soir : parler, 10 min\n', '### Soir : avec une personne, 15 min\n\n:::dire libre=oui prises=1 minutes=15\nParle.\n'
          '--- grille ---\n- On m\'a compris.\n- J\'ai compris.\n:::\n\n### Soir : parler, 10 min\n')
    made = langues.compile_langues(copy)
    steps = json.loads(made[WEEK])['jours'][1]['etapes']
    assert [(step['etape'], step['titre'], step['duree_min'], step['court_min']) for step in steps][-2:] == [
        ('personne', 'Avec une personne', 15, 0), ('parler', 'Parler', 10, 10)]
    day = json.loads(made[langues.INDEX])['langues'][0]['semaines'][0]['jours'][1]
    assert (day['duree_min'], day['court_min']) == (60, 25)


def test_an_unused_sound_is_named_and_left_out_of_the_bundle(copy: Path, week: dict[str, Any]) -> None:
    _edit(copy, MD, ':::repeter montre=zh.f01.我叫,zh.p001', ':::repeter montre=zh.p001')
    files, problems, notes = langues.check(copy)
    assert problems == []
    assert 'zh.S1 : le son « zh.f01.我叫 » ne sert nulle part, il n\'est pas publié' in notes
    table = json.loads(files[WEEK])['sons']['table']
    assert set(week['sons']['table']) - set(table) == {'zh.f01.我叫'}


def test_no_line_breaks_before_a_french_question_mark(copy: Path) -> None:
    _edit(copy, 'phrases.tsv', 'Au revoir !', 'Au revoir\u00a0! Déjà ?')
    found = {one['cle']: one['fr_md'] for one in json.loads(langues.compile_langues(copy)[WEEK])['phrases']}
    assert found['zh.p002'] == 'Au revoir\u202f! Déjà\u202f?'


def test_a_language_not_written_yet_has_its_place_in_the_index(copy: Path, types: dict[str, list[str]], week: dict[str, Any]) -> None:
    sheet = (REAL.parent / 'ar' / langues.FICHE).read_text(encoding='utf-8')
    (copy / 'langues' / 'ar').mkdir()
    (copy / 'langues' / 'ar' / langues.FICHE).write_text(sheet, encoding='utf-8')
    (copy / 'langues' / 'zh' / langues.FICHE).write_text(sheet.replace("'ar'", "'zh'"), encoding='utf-8')     # published: no sheet
    index = json.loads(langues.compile_langues(copy)[langues.INDEX])
    assert [one['code'] for one in index['langues']] == ['zh'] and [one['code'] for one in index['a_venir']] == ['ar']
    assert index['a_venir'][0]['sens'] == 'rtl' and _check_types(week, index, types) == []


@pytest.mark.parametrize('old, new', [("lang = 'ar'", "lang = 'en'"), ("sens = 'rtl'", "sens = 'droite'"), ('rang = 7\n', ''), ('modules = []', "modules = ['arabe']")])
def test_a_wrong_sheet_is_refused(tmp_path: Path, old: str, new: str) -> None:
    sheet = (REAL.parent / 'ar' / langues.FICHE).read_text(encoding='utf-8')
    assert old in sheet
    (tmp_path / 'langues' / 'ar').mkdir(parents=True)
    (tmp_path / 'langues' / 'ar' / langues.FICHE).write_text(sheet.replace(old, new), encoding='utf-8')
    with pytest.raises(langues.LanguesError, match='L001'):
        langues.compile_langues(tmp_path)


def _alone(code: str, root: Path) -> dict[str, Any]:
    """The first week of one real language, compiled alone."""
    shutil.copytree(REAL.parent / code, root / 'langues' / code)
    return json.loads(langues.compile_langues(root)[f'langues/{code}/S1.json'])


@pytest.mark.parametrize('code', ['en', 'es', 'it', 'ja', 'ru', 'ar'])
def test_each_other_language_has_one_first_day_with_all_its_sounds(code: str, tmp_path: Path) -> None:
    week = _alone(code, tmp_path)
    index = json.loads(langues.compile_langues(tmp_path)[langues.INDEX])['langues'][0]
    assert index['fiche'] and index['code'] == code and [jour['id'] for jour in week['jours']] == [f'{code}.J1']     # a sample: its sheet stays on screen
    kinds = [carte['kind'] for etape in week['jours'][0]['etapes'] for carte in etape['cartes']]
    assert {'predire', 'dialogue', 'ecouter', 'carte', 'repeter', 'dire'} <= set(kinds)
    keys = [mot['cle'] for mot in week['mots']]
    assert len(keys) == len(set(keys)) >= 7 and all(' ' not in key for key in keys)
    assert len(week['sons']['table']) >= 20 and all(' ' not in name for name in week['sons']['table'])


def test_two_words_that_differ_by_an_accent_are_a_pair(tmp_path: Path) -> None:
    pair = next(one for one in _alone('es', tmp_path)['paires'] if one['id'] == 'hablo-hablo2')
    assert [side['chinois'] for side in pair['cotes']] == ['hablo', 'habló'] and len({side['son'] for side in pair['cotes']}) == 2


def test_a_word_never_taught_is_refused_from_zero_and_accepted_when_resuming(tmp_path: Path) -> None:
    refused = {}
    for code, start in (('ja', 'commencer'), ('es', 'reprendre')):
        folder = tmp_path / code / 'langues' / code
        shutil.copytree(REAL.parent / code, folder)
        assert f"depart = '{start}'" in (folder / langues.FICHE).read_text(encoding='utf-8')
        was, now = {'ja': ('フランス', 'イタリア'), 'es': ('playa', 'montaña')}[code]
        path = folder / 'dialogues.tsv'
        table = path.read_text(encoding='utf-8')
        assert was in table
        path.write_text(table.replace(was, now), encoding='utf-8')
        _, refused[code], _ = langues.check(tmp_path / code)
    assert any('L002' in line and 'イ' in line for line in refused['ja']) and not any('L002' in line for line in refused['es'])      # L004: the sound says the former word


def test_the_other_writings_carry_their_language_in_the_html(tmp_path: Path) -> None:
    script = ("import { markHan } from './scripts/render-content.mjs'; process.stdout.write(JSON.stringify(["
              "markHan('<b>Р</b> se dit r, да, из Франции. Fin.', 'ru'), markHan('قَلْب qalb', 'ar'), markHan('はじめまして。 Bonjour', 'ja'), markHan('hola', 'es')]))")
    done = subprocess.run(['node', '--input-type=module', '-e', script], cwd=REPO_ROOT / 'app', capture_output=True, text=True, encoding='utf-8', check=True)
    assert json.loads(done.stdout) == ['<b><span lang="ru">Р</span></b> se dit r, <span lang="ru">да, из Франции</span>. Fin.', '<bdi lang="ar" dir="rtl">قَلْب</bdi> qalb',
                                       '<span lang="ja">はじめまして。</span> Bonjour', 'hola']


def test_every_real_sheet_has_its_own_place() -> None:
    sheets = [langues.read_fiche(path.parent) for path in sorted(REAL.parent.glob(f'*/{langues.FICHE}'))]
    assert {one['code'] for one in sheets} >= {'en', 'es', 'it', 'ja', 'ru', 'ar'} and len({one['rang'] for one in sheets}) == len(sheets)
    written = {path.name for path in (REAL.parents[1] / 'modules').iterdir() if list(path.glob('C*/cartes.md'))}
    assert {module for one in sheets for module in one['modules']} <= written


def test_command_line_refuses_a_folder_without_languages(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert langues.main(['--racine', str(tmp_path)]) == 2
    assert 'attend un dossier de contenu' in capsys.readouterr().err


def test_command_line_checks_then_writes(copy: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert langues.main(['--racine', str(copy)]) == 0
    assert 'zh.S1 : 2 jour(s), 7 mots' in capsys.readouterr().out
    old = tmp_path / 'sortie' / 'sons' / 'zh' / 'S1.00000000.bin'
    old.parent.mkdir(parents=True)
    old.write_bytes(b'old')
    assert langues.main(['--racine', str(copy), '--out', str(tmp_path / 'sortie')]) == 0
    assert not old.exists() and (tmp_path / 'sortie' / WEEK).is_file()
    _edit(copy, MD, CARD, ':::exo\n')
    assert langues.main(['--racine', str(copy)]) == 1
    assert 'Langues refusées : 1 problème(s).' in capsys.readouterr().err


# --- Documentation and real data -------------------------------------------------------------------------------------------

def _blocks(language: str) -> list[str]:
    found = re.findall(r'^```(\w*)\n(.*?)^```$', DOC.read_text(encoding='utf-8'), re.M | re.S)
    return [block for name, block in found if name == language]


def _examples() -> list[str]:
    return [block for block in _blocks('') if block.startswith(':::')]


def test_the_documentation_has_an_example_of_each_card() -> None:
    assert {re.match(r':::(\w+)', block).group(1) for block in _examples()} == set(langues.BLOCKS)     # type: ignore[union-attr]


@pytest.mark.parametrize('block', _examples())
def test_each_example_of_the_documentation_compiles(copy: Path, block: str) -> None:
    if ' prix=' in block:                                      # the prices have a small example of their own
        shutil.rmtree(copy)
        shutil.copytree(FIXTURE.parent / 'semaine_zh_prix', copy)
    path = copy / 'langues' / 'zh' / MD
    path.write_text(path.read_text(encoding='utf-8') + '\n' + block, encoding='utf-8')
    langues.compile_langues(copy)


def test_the_questions_of_the_documentation_compile(copy: Path) -> None:
    block = next(block for block in _blocks('toml') if '[[question]]' in block)
    path = copy / 'langues' / 'zh' / TOML
    rest = path.read_text(encoding='utf-8')
    path.write_text(block + '\n' + rest[rest.index("[[question]]\nid = 'K02'"):], encoding='utf-8')
    langues.compile_langues(copy)


def test_the_real_data_of_week_one_is_read_without_a_problem() -> None:
    _, problems, _ = langues.check()
    assert problems == []
    rows = {name: langues.read_table(REAL / name, name) for name in ('mots.tsv', 'phrases.tsv', 'dialogues.tsv', 'paires.tsv')}
    dated = {name: [row for row in table if row['jour']] for name, table in rows.items()}       # without a day: read, never published
    assert all(1 <= int(row['jour']) for table in dated.values() for row in table)
    assert {int(row['jour']) for row in dated['mots.tsv']} >= set(range(1, 7))


# --- Export and rendering -----------------------------------------------------------------------------------------------------

def _tree_bytes(folder: Path) -> dict[str, bytes]:
    return {path.relative_to(folder).as_posix(): path.read_bytes() for path in sorted(folder.rglob('*')) if path.is_file()}


@pytest.fixture(scope='module')
def exported(tmp_path_factory: pytest.TempPathFactory) -> dict[str, Path]:
    """The same small course, exported without languages, with data alone, then with the example week."""
    base = tmp_path_factory.mktemp('export')
    root = base / 'contenu'
    shutil.copytree(REPO_ROOT / 'academy' / 'content', root, ignore=lambda folder, names: [
        name for name in names if name in ('langues', 'parcours.toml', '__pycache__')      # the paths name absent modules
        or (Path(folder).name == 'modules' and name != web.CH.split('.')[0])])
    out = {}
    for name in ('sans', 'donnees', 'avec'):
        if name == 'donnees':
            shutil.copytree(FIXTURE / 'langues', root / 'langues', ignore=shutil.ignore_patterns('S1'))
        if name == 'avec':
            shutil.copytree(FIXTURE / 'langues' / 'zh' / 'S1', root / 'langues' / 'zh' / 'S1')
        out[name] = base / name
        export_web.export(out[name], root, web.DATE)
    return {**out, 'racine': root}


def test_the_languages_change_no_byte_of_the_courses(exported: dict[str, Path]) -> None:
    before, data, after = (_tree_bytes(exported[name]) for name in ('sans', 'donnees', 'avec'))
    assert data == before
    assert set(after) - set(before) == set(langues.compile_langues(FIXTURE))
    assert {rel: raw for rel, raw in after.items() if rel in before} == before


def test_a_course_without_languages_is_exported_as_before(exported: dict[str, Path]) -> None:
    """compile_content is the export of before: without languages, export() writes its files and nothing else."""
    from academy.engine import content
    root = exported['racine']
    curriculum, errors = content.load_with_errors(root)
    assert _tree_bytes(exported['sans']) == export_web.compile_content(curriculum, errors, generated=web.DATE)


def test_the_export_stops_on_a_language_problem(exported: dict[str, Path], tmp_path: Path) -> None:
    root = tmp_path / 'contenu'
    shutil.copytree(exported['racine'], root)
    _edit(root, MD, CARD, ':::exo\n')
    with pytest.raises(export_web.ExportError) as caught:
        export_web.export(tmp_path / 'sortie', root, web.DATE)
    assert 'langues/zh/S1/cartes.md' in caught.value.problems[0] and not (tmp_path / 'sortie').exists()


@needs_node
def test_fichiers_json_gains_two_keys_and_loses_nothing(exported: dict[str, Path], tmp_path: Path) -> None:
    listed = {}
    for name in ('sans', 'donnees', 'avec'):
        shutil.copytree(exported[name], tmp_path / name)
        _render(tmp_path / name)
        listed[name] = json.loads((tmp_path / name / 'fichiers.json').read_text(encoding='utf-8'))
    assert listed['donnees'] == listed['sans'] and list(listed['sans']) == ['version', 'fichiers', 'classeurs']
    assert list(listed['avec']) == ['version', 'fichiers', 'classeurs', 'langues', 'sons']
    assert (listed['avec']['fichiers'], listed['avec']['classeurs']) == (listed['sans']['fichiers'], listed['sans']['classeurs'])
    assert listed['avec']['version'] != listed['sans']['version']
    week = json.loads((tmp_path / 'avec' / WEEK).read_text(encoding='utf-8'))
    (bundle, entry), = listed['avec']['sons'].items()
    assert (bundle, entry[0], entry[1]) == (week['sons']['chemin'], week['sons']['empreinte'], week['sons']['octets'])
    assert set(listed['avec']['langues']) == {langues.INDEX, WEEK}
    before, after = _tree_bytes(tmp_path / 'sans'), _tree_bytes(tmp_path / 'avec')
    assert [rel for rel in before if after[rel] != before[rel]] == ['fichiers.json']


@needs_node
def test_the_compiled_example_of_the_app_is_up_to_date(files: dict[str, bytes], tmp_path: Path) -> None:
    export_web.write_langues(tmp_path / 'contenu', files)
    _render(tmp_path / 'contenu')
    assert _tree_bytes(tmp_path / 'contenu') == _tree_bytes(COMPILED), 'recompile l\'exemple : LANGUES.md §8'


def test_chinese_characters_carry_their_language_in_the_html() -> None:
    week = json.loads((COMPILED / WEEK).read_text(encoding='utf-8'))
    card = next(card for card in _cards(week) if card.get('ref') == 'zh.S1.K02')
    assert card['apres_html'].startswith('<span lang="zh-Hans">骂</span> mà tombe, <span lang="zh-Hans">妈</span> mā tient.')
    assert '骂' in card['apres_md'] and '<span' not in card['apres_md']


# --- Prices (prix.tsv, genre « prix », :::ecouter prix=) ---------------------------------------------------------------

PRICES = FIXTURE.parent / 'semaine_zh_prix'
COMPILED_PRICES = REPO_ROOT / 'app' / 'tests' / 'langues' / 'contenu_prix'
PRIX = 'prix.tsv'


@pytest.fixture
def prices(tmp_path: Path) -> Path:
    shutil.copytree(PRICES, tmp_path / 'prix')
    return tmp_path / 'prix'


def test_the_prices_compile_with_their_sounds_and_match_contenu_prix(types: dict[str, list[str]]) -> None:
    made = langues.compile_langues(PRICES)
    week = json.loads(made[WEEK])
    assert [price['valeur'] for price in week['prix']] == [5, 15, 35, 53, 80, 99, 105, 250]
    assert week['prix'][2] == {'cle': 'zh.prix.35', 'jour': 1, 'valeur': 35, 'chinois': '三十五块', 'pinyin': 'sānshíwǔ kuài',
                               'sons': ['zh.prix.35', 'zh.prix.35.2']}
    assert _cards(week)[0]['serie'] == {'type': 'prix', 'prix': [5, 15, 35, 53, 80, 99, 105, 250], 'ecoutes': 6}
    assert {son['genre'] for son in week['sons']['table'].values()} == {'prix'} and len(week['sons']['table']) == 9
    assert _check_types(week, json.loads(made[langues.INDEX]), types) == []
    for path, raw in made.items():                             # app/tests/langues/contenu_prix is up to date
        if path.endswith('.bin'):
            assert (COMPILED_PRICES / path).read_bytes() == raw
    assert json.loads((COMPILED_PRICES / WEEK).read_text(encoding='utf-8'))['prix'] == week['prix']


def test_a_week_without_prices_says_nothing_of_them(week: dict[str, Any]) -> None:
    assert 'prix' not in week


def test_a_price_not_reached_yet_is_not_drawn_nor_published(prices: Path) -> None:
    _edit(prices, PRIX, 'liǎngbǎi wǔshí kuài\t1', 'liǎngbǎi wǔshí kuài\t2')
    week = json.loads(langues.compile_langues(prices)[WEEK])
    assert 250 not in _cards(week)[0]['serie']['prix'] and 250 not in [price['valeur'] for price in week['prix']]


def test_a_later_week_takes_the_prices_of_an_earlier_one_with_it(prices: Path) -> None:
    second = prices / 'langues' / 'zh' / 'S2'
    second.mkdir()
    (second / 'cartes.toml').write_text("titre = 'Encore'\n", encoding='utf-8')
    (second / 'sons').mkdir()
    header = (prices / 'langues' / 'zh' / SONS).read_text(encoding='utf-8').split('\n')[0]
    (second / 'sons' / 'sons.tsv').write_text(header + '\n', encoding='utf-8')
    (second / 'cartes.md').write_text('## Jour 8. Encore {#J8}\n\n### Séance : écouter, 5 min\n\n'
                                      ':::ecouter prix=11-99 ecoutes=4\nÉcris le prix.\n:::\n', encoding='utf-8')
    _edit(prices, PRIX, '十五块\tshíwǔ kuài\t1', '十五块\tshíwǔ kuài\t1\n11\t十一块\tshíyī kuài\t20')
    with pytest.raises(langues.LanguesError, match='au moins 6'):
        langues.compile_langues(prices)                        # 15, 35, 53, 80, 99: five between 11 and 99
    _edit(prices, 'S2/cartes.md', 'prix=11-99', 'prix=5-99')
    made = langues.compile_langues(prices)
    first, later = json.loads(made[WEEK]), json.loads(made['langues/zh/S2.json'])
    assert later['prix'] == [price for price in first['prix'] if price['valeur'] <= 99]
    assert later['jours'][0]['mots'] == [] and _cards(later)[0]['serie']['prix'] == [5, 15, 35, 53, 80, 99]
    for key in ('zh.prix.35', 'zh.prix.35.2'):
        assert later['sons']['table'][key]['octets'] == first['sons']['table'][key]['octets']
    assert 'zh.prix.105' not in later['sons']['table']


@pytest.mark.parametrize(('name', 'old', 'new', 'code', 'words'), [
    (PRIX, 'valeur\tchinois', 'valeurs\tchinois', 'L001', 'colonne(s) absente(s) : valeur'),
    (PRIX, '15\t十五块', '0\t十五块', 'L002', 'de 1 à 9999'),
    (PRIX, '15\t十五块', '10000\t十五块', 'L002', 'de 1 à 9999'),
    (PRIX, '15\t十五块', '5\t十五块', 'L002', 'prix « 5 » en double'),
    (PRIX, 'shíwǔ kuài\t1', 'shíwǔ kuài\t', 'L002', 'jour'),
    (PRIX, 'shíwǔ kuài', 'shíwǔ', 'L002', '3 caractère(s)'),
    (MD, 'prix=1-999', 'prix=999', 'L003', 'deux nombres'),
    (MD, 'prix=1-999', 'prix=90-10', 'L003', 'deux nombres'),
    (MD, 'prix=1-999', 'prix=1-99', 'L003', None),
    (MD, 'prix=1-999', 'prix=36-999', 'L003', 'au moins 6'),
    (MD, 'ecoutes=6', 'ecoutes=3', 'L003', 'un nombre de 4 à 30'),
    (MD, 'ecoutes=6', 'ecoutes=31', 'L003', 'un nombre de 4 à 30'),
    (MD, 'prix=1-999', 'prix=1-999 paires=ma1-ma4', 'L003', 'une seule chose à la fois'),
    (SONS, 'zh.prix.15\t', 'zh.prix.16\t', 'L004', 'zh.prix.15'),
    (SONS, 'prix\t十五块\tshíwǔ kuài', 'prix\t五十块\twǔshí kuài', 'L004', 'il dit'),
    (SONS, 'zh.prix.35.2', 'zh.prix.35.3', 'L004', 'zh.prix.35.3'),
    ('sources.toml', ", 'prix.tsv'", '', 'L005', 'prix.tsv n\'a ni licence'),
])
def test_each_mistake_on_a_price_is_refused(prices: Path, name: str, old: str, new: str, code: str, words: str | None) -> None:
    _edit(prices, name, old, new)
    if words is None:                                          # 1 to 99 still holds six prices
        langues.compile_langues(prices)
        return
    with pytest.raises(langues.LanguesError) as refused:
        langues.compile_langues(prices)
    assert any(f'[{code}]' in line or code in line for line in str(refused.value).split('\n') if words in line), str(refused.value)
