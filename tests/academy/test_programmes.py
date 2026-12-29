from __future__ import annotations

# Python to write and to run in the app (docs/quant_academy/V2.md §4.1): academy/tools/programmes.py (E057, E058,
# W009), academy/lab/epreuve.py as the authors' side runs it, and what the loader, the grader, the cards, the quiz
# draw, the export and the golden cases do with the three kinds of question. One test per refusal of the document.

import dataclasses
import json
import re
import sys
from pathlib import Path
from typing import Any

import pytest

import mastery_kit as kit
from academy import paths
from academy.lab import epreuve
from academy.engine import assessment, content, grading, mastery, rules
from academy.engine.content import ContentError
from academy.engine.model import Item, Part, Programme
from academy.tools import cards, controle_chapitre, export_web, golden_web, programmes, validate
from test_assessment import T0, _check_quiz, _quiz_chapter, _quiz_item, build_curriculum
from test_export_web import CARTES_MD, CARTES_TOML, CH, DATE, _broken, check_object, tree  # noqa: F401

DOCS = {name: (paths.ROOT / 'docs' / 'quant_academy' / name).read_text(encoding='utf-8')
        for name in ('V2.md', 'ECRIRE_UN_CHAPITRE.md')}
KP = f'{CH}:priorites'
SKILL = 'MATH-101:fractions'

TOTAL = """
[[question]]
id = 'MATH-101.C1.K06'
type = 'code'
niveau = 2
competences = ['MATH-101:fractions']
enonce = '''Complète `total` : elle rend la somme des dépenses.'''
depart = '''
def total(depenses):
    somme = 0
    for d in depenses:
        ___
    return somme
'''
corrige = '''
def total(depenses):
    somme = 0
    for d in depenses:
        somme = somme + d
    return somme
'''
interdit = [{ mot = 'sum', message = '''Ici, écris la boucle toi-même.''' }]
solution = '''Chaque tour ajoute `d`.'''

[[question.test]]
appel = 'total([12, 8.5, 30])'
attendu = '50.5'
message = '''Que contient `somme` après le deuxième tour ?'''

[[question.test]]
appel = 'total([])'
attendu = '0'
cache = true
message = '''Que vaut une somme quand il n'y a rien à additionner ?'''

[[question.piege]]
erreur = 'notion:remplace'
retour = '''Après le tour de 8.5, que contient `somme` ?'''
programme = '''
def total(depenses):
    somme = 0
    for d in depenses:
        somme = d
    return somme
'''

[[question.piege]]
erreur = 'logique:return_dans_la_boucle'
retour = '''À quel tour le `return` est-il lu ?'''
programme = '''
def total(depenses):
    somme = 0
    for d in depenses:
        somme = somme + d
        return somme
'''
"""

LIGNES = """
[[question]]
id = 'MATH-101.C1.K07'
type = 'ordre'
forme = 'code'
niveau = 1
competences = ['MATH-101:fractions']
enonce = '''Remets les lignes dans l'ordre : le programme affiche le gain.'''
elements = ['achat = 10', 'vente = 12', 'gain = vente - achat', 'print(gain)']
acceptees = ['1,0,2,3']
solution = '''`gain` se sert des deux prix.'''

[[question.piege]]
reponse = '4 avant 3'
erreur = 'logique:affiche_avant_de_calculer'
retour = '''Que vaut `gain` quand `print` le lit ?'''
"""

SORTIE = """
[[question]]
id = 'MATH-101.C1.K08'
type = 'texte'
forme = 'sortie'
niveau = 1
competences = ['MATH-101:fractions']
enonce = '''Qu'affiche ce programme ?'''
affiche = '''
prix = [10, 12]
print(prix[1])
'''
acceptees = ['12']
solution = '''Le premier élément porte le numéro 0.'''

[[question.piege]]
reponse = '10'
erreur = 'notion:indice_commence_a_un'
retour = '''Quel numéro porte le premier élément ?'''
"""


def items(toml: str, usage: str = 'carte') -> list[Item]:
    """The items of a questions file, as the loader makes them."""
    kind = {'carte': 'card_question', 'quiz': 'quiz_question', 'exercice': 'exercise_question'}[usage]
    ctx = content._Ctx('essai.toml', toml.split('\n'))                       # noqa: SLF001 (as the loader)
    out: list[Item] = []
    for record in content.parse_toml(toml, 'essai.toml')['question']:
        out += content._question_items(record, ctx.child(record['id']), usage=usage, module_id='MATH-101',      # noqa: SLF001
                                       chapter_id=CH, id_kind=kind, id_prefix=CH, source_file='essai.toml')
    return out


def found(toml: str, *changes: tuple[str, str], execute: bool = True) -> list[tuple[str, str]]:
    """(code, message) of what the check says of these questions once changed."""
    for old, new in changes:
        assert old in toml, old
        toml = toml.replace(old, new, 1)
    return [(finding.code, finding.message) for finding in programmes.check(items(toml), execute=execute)]


def says(got: list[tuple[str, str]], code: str, words: str) -> bool:
    return any(one == code and words in message for one, message in got)


# --- The three questions, right ----------------------------------------------------------------------------------

def test_the_three_questions_are_accepted() -> None:
    assert found(TOTAL + LIGNES + SORTIE) == []


@pytest.mark.parametrize('name', ['V2.md', 'ECRIRE_UN_CHAPITRE.md'])
def test_the_examples_of_the_documentation_are_accepted(name: str) -> None:
    blocks = [block for block in re.findall(r'```toml\n(.*?)```', DOCS[name], re.S)
              if re.search(r"(?m)^(?:depart = |affiche = |forme = 'code')", block)]
    assert blocks, name
    kinds = set()
    for number, block in enumerate(blocks, 1):
        text = re.sub(r"(?m)^id = '[A-Z]+-\d{3}\.C\d\.K\d+'", f"id = '{CH}.K{number:02d}'", block)
        got = items(text)
        kinds |= {part.type for item in got for part in item.parts}
        assert [str(finding) for finding in programmes.check(got)] == [], block
    assert kinds == {'code', 'ordre', 'texte'}


def test_the_24_programs_of_students_get_the_same_verdict_as_in_the_app() -> None:
    """programmes_exemples.json: verdicts given by Pyodide and by CPython 3.13 when the corrector was written. The
    words of an error (`brut`) change with the version of Python; the app never shows them alone."""
    def without_words(value: Any) -> Any:
        if isinstance(value, dict):
            return {key: without_words(sub) for key, sub in value.items() if key != 'brut'}
        return [without_words(sub) for sub in value] if isinstance(value, list) else value

    data = json.loads(programmes.EXAMPLES_PATH.read_text(encoding='utf-8'))
    got = programmes.run_jobs([{'faire': 'verifier', 'source': case['source'], 'spec': data['questions'][case['question']]}
                               for case in data['cas']])
    assert len(data['cas']) == 24
    for case, verdict in zip(data['cas'], got):
        assert verdict['etat'] == case['verdict']['etat'], case['cas']
        if hasattr(sys, 'monitoring'):        # Python 3.11 stops an endless loop one turn earlier or later
            assert without_words(verdict) == without_words(case['verdict']), case['cas']
    assert {verdict['etat'] for verdict in got} == {'juste', 'faux', 'erreur', 'arret', 'a_completer', 'consigne'}


def test_the_numbers_of_the_student_are_run_too() -> None:
    """Every test replaces `revenu`: his own line, which stops the program, must still be seen."""
    spec = {'tests': [{'appel': 'reste', 'avec': 'revenu = 1000', 'attendu': '600'}]}
    good, bad = programmes.run_jobs([{'faire': 'verifier', 'source': f'revenu = {own}\nreste = revenu - 400\n', 'spec': spec} for own in ('1450.50', '1450,50')])
    assert good['etat'] == 'juste' and (bad['etat'], bad['erreur']['ligne']) == ('erreur', 2)


# --- E057, seen in the text of the question -----------------------------------------------------------------------

LAST_TEST = TOTAL[TOTAL.index("[[question.test]]\nappel = 'total([])'"):TOTAL.index('[[question.piege]]')]


@pytest.mark.parametrize('changes, words', [
    ([(TOTAL[TOTAL.index('[[question.test]]'):TOTAL.index('[[question.piege]]')], '')], '0 test(s) [[….test]] : de 1 à 6'),
    ([(LAST_TEST, LAST_TEST * 6)], '7 test(s) [[….test]] : de 1 à 6'),
    ([("message = '''Que contient `somme` après le deuxième tour ?'''", "message = ''")], 'test n° 1 : « message » vide'),
    ([("message = '''Que contient `somme` après le deuxième tour ?'''\n", '')], 'test n° 1 : « message » vide'),
    ([("retour = '''À quel tour le `return` est-il lu ?'''\n", '')], 'piège « logique:return_dans_la_boucle » : « retour » vide'),
    ([("message = '''Ici, écris la boucle toi-même.'''", "message = ' '")], 'interdit « sum » : « message » vide'),
    ([("appel = 'total([])'\n", '')], 'test n° 2 : ni « appel » ni « sortie = true »'),
    ([("appel = 'total([])'\n", "appel = 'total([])'\nsortie = true\n")], 'test n° 2 : « appel » et « sortie » ensemble'),
    ([("attendu = '50.5'\n", "attendu = '50.5'\ncache = true\n")], 'test n° 1 : caché'),
    ([('def total(depenses):\n    somme = 0', 'import requests\ndef total(depenses):\n    somme = 0')],
     'départ : module « requests » absent de l\'app'),
    ([("corrige = '''\n", "corrige = '''\nfrom os.path import join\n")], 'corrigé : module « os » absent de l\'app'),
    ([("corrige = '''\n", "corrige = '''\nimport random\n")], 'corrigé : « random » sans « random.seed(…) »'),
    ([("corrige = '''\n", "corrige = '''\n" + 'x = 1\n' * 26)], 'corrigé : 31 lignes, 30 au plus'),
    ([("appel = 'total([])'", "appel = 'total(['")], 'test n° 2 : appel « total([ » illisible'),
    ([("attendu = '50.5'", "attendu = 'Paris'")], 'un texte garde ses guillemets : attendu = "\'Paris\'"'),
    ([("attendu = '50.5'", "attendu = '50.5'\ntolerance = '0,01'")], 'test n° 1 : tolerance « 0,01 »'),
    ([("attendu = '50.5'", "attendu = '50.5'\navec = 'print(3)'")], 'test n° 1 : avec « print(3) » : seulement des données'),
    ([("solution = ", "fichiers = { 'Mes Prix.csv' = 'a,b' }\nsolution = ")], 'fichiers : nom « Mes Prix.csv » refusé'),
    ([("solution = ", "fichiers = { 'prix.csv' = '" + 'a' * 4001 + "' }\nsolution = ")], 'fichiers : 4001 caractères en tout'),
])
def test_e057_seen_in_the_text(changes: list[tuple[str, str]], words: str) -> None:
    got = found(TOTAL, *changes)
    assert says(got, 'E057', words), got
    assert got[0] in found(TOTAL, *changes, execute=False)         # said without running anything


def test_nothing_is_run_when_the_text_is_refused(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(programmes, '_run_child', lambda *_: pytest.fail('un programme refusé a été lancé'))
    assert says(found(TOTAL, ("corrige = '''\n", "corrige = '''\nimport os\n")), 'E057', '« os »')


@pytest.mark.parametrize('change, code, words', [
    (("solution = ", "lab = 'MATH-101.C1.L01'\nsolution = "), 'E057', '« lab » et « '),
    (("solution = ", "paquets = ['numpy']\nsolution = "), 'E057', '« paquets » est réservé'),
    (("solution = ", "limite_s = 11\nsolution = "), 'E003', 'limite_s'),
    (("solution = ", "affiche = 'print(1)'\nsolution = "), 'E003', 'affiche'),
])
def test_the_loader_refuses(change: tuple[str, str], code: str, words: str) -> None:
    with pytest.raises(ContentError) as caught:
        items(TOTAL.replace(*change, 1))
    assert caught.value.code == code and words in caught.value.message, caught.value


@pytest.mark.parametrize('where', ['partie', 'diagnostic', 'examen'])
def test_e057_a_program_is_a_whole_question_of_a_card_an_exercise_or_a_quiz(where: str) -> None:
    fields = TOTAL[TOTAL.index('depart = '):TOTAL.index('solution = ')]
    tests = TOTAL[TOTAL.index('[[question.test]]'):]
    with pytest.raises(ContentError) as caught:
        if where == 'partie':
            items(TOTAL[:TOTAL.index('depart = ')].replace("'code'", "'probleme'") + "solution = 'x'\n[[question.partie]]\nid = 'a'\n"
                  + f"type = 'code'\nenonce = 'x'\n{fields}solution = 'x'\n" + tests.replace('[[question.', '[[question.partie.'))
        elif where == 'diagnostic':
            record = content.parse_toml(TOTAL.replace(f'{CH}.K06', f'{CH}.D01'), 'essai.toml')['question'][0]
            content._question_items({**record, 'renvoi': CH}, content._Ctx('essai.toml', TOTAL.split('\n')), usage=where,      # noqa: SLF001
                                    module_id='MATH-101', chapter_id=CH, id_kind='diagnostic_question', id_prefix=CH,
                                    source_file='essai.toml')
        else:
            record = content.parse_toml(TOTAL, 'essai.toml')['question'][0]
            slot = {key: record.pop(key) for key in ('type', 'niveau', 'competences')}
            record.pop('id')
            content._exam_slot({**slot, 'id': 'MATH-101.X.Q01', 'points': 2, 'variante': [{'v': 'a', **record}]},              # noqa: SLF001
                               content._Ctx('essai.toml', TOTAL.split('\n')), module_id='MATH-101', calculatrice=False,         # noqa: SLF001
                               source_file='essai.toml')
    assert caught.value.code == 'E057' and 'ne va pas dans' in caught.value.message, caught.value


# --- E057, seen when the programs are run -------------------------------------------------------------------------

@pytest.mark.parametrize('changes, words', [
    ([("attendu = '50.5'", "attendu = '50'")], 'le corrigé n\'est pas juste : test n° 1 : « total([12, 8.5, 30]) » donne 50.5, pas 50'),
    ([('        somme = somme + d\n    return somme', '        somme = somme + e\n    return somme')],
     'le corrigé n\'est pas juste : erreur Python, ligne 4, NameError'),
    ([('    for d in depenses:\n        somme = somme + d', '    while True:\n        somme = somme + 1')],
     'le corrigé n\'est pas juste : la boucle ne s\'arrête pas (ligne'),
    ([('        somme = somme + d\n    return somme', '        ___\n    return somme')], 'il reste un « ___ » à la ligne 4'),
    ([('    for d in depenses:\n        somme = somme + d', '    return sum(depenses)')], 'il emploie « sum », que la question interdit'),
    ([('def total(depenses):\n    somme = 0\n    for d in depenses:\n        somme = somme + d', 'def totale(depenses):\n    somme = 0')],
     'il n\'y a pas de « total » dans le programme'),
    ([('        ___\n', '        somme = somme + d\n')], 'le départ est déjà juste'),
    ([('        somme = d\n', '        somme = d + somme\n')],
     'piège « notion:remplace » : ce programme doit tourner et donner un mauvais résultat ; ici, tous les tests passent'),
    ([('        somme = d\n', '        somme = e\n')],
     'piège « notion:remplace » : ce programme doit tourner et donner un mauvais résultat ; ici, erreur Python, ligne 4'),
    ([('        somme = somme + d\n        return somme', '        somme = 0 + d\n    return somme')],
     'il donne à chaque test la même chose que le piège « notion:remplace »'),
    ([('        somme = d\n    return somme', '        import datetime\n    return datetime.datetime.now().microsecond')],
     'piège « notion:remplace » : il ne reçoit pas son propre retour, mais aucun'),
])
def test_e057_seen_when_it_runs(changes: list[tuple[str, str]], words: str) -> None:
    got = found(TOTAL, *changes)
    assert says(got, 'E057', words), got
    assert not any(code == 'E057' for code, _ in found(TOTAL, *changes, execute=False))


def test_e057_the_output_and_the_other_value_are_quoted() -> None:
    question = """
[[question]]
id = 'MATH-101.C1.K06'
type = 'code'
niveau = 1
competences = ['MATH-101:fractions']
enonce = 'x'
depart = 'prix = ___'
corrige = '''
prix = 12
print('Total :')
print(prix)
'''
solution = 'x'
[[question.test]]
sortie = true
attendu = '''Total :
12'''
message = 'x'
[[question.test]]
appel = 'prix'
avec = 'prix = 20'
attendu = '20'
message = 'x'
"""
    assert not any(code == 'E057' for code, _ in found(question))
    assert says(found(question, ("Total :\n12'''", "Total :\n13'''")), 'E057',
                'test n° 1 : affiche « Total : ⏎ 12 », pas « Total : ⏎ 13 »')
    assert says(found(question, ("attendu = '20'", "attendu = '21'")), 'E057',
                'test n° 2 (avec « prix = 20 ») : « prix » donne 20, pas 21')


def test_every_value_set_is_run() -> None:
    sets = "\n[[question.jeu]]\nvaleurs = { a = '12', t = '50.5' }\n\n[[question.jeu]]\nvaleurs = { a = '4', t = '%s' }\n"
    text = TOTAL.replace('[12, 8.5, 30]', '[<<a>>, 8.5, 30]').replace("attendu = '50.5'", "attendu = '<<t>>'").replace(
        'rend la somme des dépenses.', 'rend la somme. Essaie `total([<<a>>, 8.5, 30])`.')
    assert found(text + sets % '42.5') == []
    assert [item.enonce for item in items(text + sets % '42.5')][1].endswith('`total([4, 8.5, 30])`.')
    got = programmes.check(items(text + sets % '43'))
    assert [(finding.item.id, finding.code) for finding in got] == [(f'{CH}.K06/2', 'E057')]
    assert 'donne 42.5, pas 43' in got[0].message


def test_a_check_that_lasts_too_long_names_the_question(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(programmes, '_results', {})
    got = programmes.check(items(TOTAL + SORTIE), timeout_s=0.001)
    assert [(finding.item.id, finding.code) for finding in got] == [(f'{CH}.K06', 'E057')]
    assert got[0].message == ('le contrôle a duré plus de 0.001 s et s\'est arrêté sur cette question ; 1 autre(s) programme(s) '
                              'non contrôlé(s)')


def test_the_results_are_kept_and_the_child_starts_once(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(programmes, '_results', {})
    runs = []
    child = programmes._run_child                                            # noqa: SLF001
    monkeypatch.setattr(programmes, '_run_child', lambda jobs, timeout: runs.append(len(jobs)) or child(jobs, timeout))
    questions = items(TOTAL + LIGNES + SORTIE)
    assert programmes.check(questions) == [] and runs == [3]
    exported = programmes.exported(questions[0].parts[0].programme)
    assert [trap['donne'] for trap in exported['pieges']] == [['30', '0'], ['12', 'None']]
    assert programmes.check(questions) == [] and runs == [3]


# --- E058 -----------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize('text, changes, words', [
    (LIGNES, [("'achat = 10', 'vente = 12', 'gain = vente - achat'", "'gain = vente - achat', 'achat = 10', 'vente = 12'")],
     'le programme, dans l\'ordre écrit, ne convient pas : erreur Python, ligne 1, NameError'),
    (LIGNES, [("'print(gain)'", "'gain = gain + 1'")], 'dans l\'ordre écrit, ne convient pas : il n\'affiche rien'),
    (LIGNES, [("acceptees = ['1,0,2,3']\n", '')], 'autres ordres justes : écris « acceptees = [\'1,0,2,3\'] »'),
    (LIGNES, [("['1,0,2,3']", "['1,0,2,3', '2,0,1,3']")], 'écris « acceptees = [\'1,0,2,3\'] »'),
    (LIGNES, [("'vente = 12', 'gain = vente - achat'", "'vente = achat + 2', 'gain = vente - achat'")],
     'aucun autre ordre n\'affiche la même chose : retire « acceptees »'),
    (LIGNES, [("'achat = 10', 'vente = 12', 'gain = vente - achat', 'print(gain)'", "'a = 1', 'b = 2', 'c = 3', 'd = 4', 'print(4)'")],
     '120 ordres justes, 6 au plus'),
    (LIGNES, [("'achat = 10'", "'import os'")], 'elements : module « os » absent de l\'app'),
    (SORTIE, [('print(prix[1])', 'print(prix[2])')], 'le programme montré ne convient pas : erreur Python, ligne 2, IndexError'),
    (SORTIE, [('print(prix[1])', 'prix[1]')], 'le programme montré ne convient pas : il n\'affiche rien'),
    (SORTIE, [("acceptees = ['12']", "acceptees = ['12', '13']")], 'le programme affiche « 12 », pas « 13 » (acceptees)'),
    (SORTIE, [("affiche = '''\n", "affiche = '''\n" + 'x = 1\n' * 29)], 'affiche : 31 lignes, 30 au plus'),
])
def test_e058(text: str, changes: list[tuple[str, str]], words: str) -> None:
    got = found(text, *changes)
    assert says(got, 'E058', words), got


# --- W009 -----------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize('text, changes, words', [
    (TOTAL, [(LAST_TEST, '')], 'rien ne repère un résultat recopié'),
    (TOTAL, [("appel = 'total([])'\nattendu = '0'", "appel = 'total([50.5])'\nattendu = '50.5'")], 'rien ne repère un résultat recopié'),
    (TOTAL, [('        ___\n', '        ___  # ajoute la dépense du tour à la somme\n')], 'départ, ligne 4 : 51 caractères, 30'),
    (TOTAL, [(TOTAL[TOTAL.rindex('[[question.piege]]'):], '')], '1 piège(s) : écris les programmes faux les plus fréquents, au moins 2'),
    (TOTAL, [("attendu = '50.5'", "attendu = '50.50000000001'")], 'test n° 1, attendu : « 50.50000000001 » a 13 chiffres'),
    (SORTIE, [("acceptees = ['12']", "acceptees = ['0.30000000000000004']")], 'acceptees : « 0.30000000000000004 » a 18 chiffres'),
    (LIGNES, [("'print(gain)'", "'print(\"Le gain est de\", gain, \"euros\")'")], 'elements, ligne 4 : 38 caractères'),
])
def test_w008(text: str, changes: list[tuple[str, str]], words: str) -> None:
    got = found(text, *changes, execute=False)
    assert says(got, 'W009', words), got


FIRST = """
[[question]]
id = 'MATH-101.C1.K09'
type = 'code'
niveau = 1
competences = ['MATH-101:fractions']
enonce = 'x'
depart = 'print(___)'
corrige = 'print(450 + 180)'
interdit = [{ mot = '630', message = 'x' }]
solution = 'x'
[[question.test]]
sortie = true
attendu = '630'
message = 'x'
[[question.piege]]
erreur = 'notion:texte'
retour = 'x'
programme = 'print("450 + 180")'
[[question.piege]]
erreur = 'signe:difference'
retour = 'x'
programme = 'print(450 - 180)'
"""


def test_a_first_program_forbids_the_result_itself() -> None:
    """Before variables, no « avec » is possible: the number computed by hand is the word forbidden."""
    assert found(FIRST) == []
    assert says(found(FIRST, ("mot = '630'", "mot = 'sum'")), 'W009', 'rien ne repère un résultat recopié')
    spec = programmes.exported(items(FIRST)[0].parts[0].programme)
    sources = ('print(450 + 180)', 'print(630)', 'print("630")', 'print(630.0)', 'print(1630 - 1000)')
    got = programmes.run_jobs([{'faire': 'verifier', 'source': source, 'spec': spec} for source in sources])
    assert [verdict['etat'] for verdict in got] == ['juste', 'consigne', 'consigne', 'faux', 'juste']


def test_a_program_that_only_writes_words_has_no_result_to_copy() -> None:
    words = FIRST.replace("interdit = [{ mot = '630', message = 'x' }]\n", '').replace('print(450 + 180)', 'print("Loyer")').replace(
        "attendu = '630'", "attendu = 'Loyer'")
    assert found(words) == []


# --- Grader: the verdict given by the corrector ----------------------------------------------------------------------

def _graded(source: str, change: tuple[str, str] | None = None) -> grading.PartResult:
    part = items(TOTAL)[0].parts[0]
    verdict = programmes.run_jobs([{'faire': 'verifier', 'source': source, 'spec': programmes.exported(part.programme)}])[0]
    return grading.grade_part(part, source, seed='', verdict=verdict)


def test_a_verdict_becomes_a_grade() -> None:
    programme = items(TOTAL)[0].parts[0].programme
    assert programme is not None
    assert (_graded(programme.corrige).status, _graded(programme.depart).status) == ('correct', 'invalide')
    trap = _graded(programme.pieges[1].programme)
    assert (trap.status, trap.error_tag, trap.feedback) == ('incorrect', 'logique:return_dans_la_boucle', 'À quel tour le `return` est-il lu ?')
    other = _graded('def total(depenses):\n    return 50.5\n')
    assert (other.status, other.error_tag, other.feedback) == ('incorrect', None, 'Que vaut une somme quand il n\'y a rien à additionner ?')
    assert _graded('def total(depenses):\n    return sum(depenses)\n').feedback == 'Ici, écris la boucle toi-même.'
    waiting = grading.grade_part(items(TOTAL)[0].parts[0], programme.corrige, seed='')
    assert waiting.status == 'en_attente'


def test_the_public_view_hides_the_answers_of_a_program() -> None:
    view = str(grading.public_view(items(TOTAL)[0]))
    for secret in ('somme = somme + d', 'somme = d', 'rien à additionner', 'Chaque tour ajoute'):
        assert secret not in view


# --- Cards ------------------------------------------------------------------------------------------------------------

EXERCICE = TOTAL.replace(f'{CH}.K06', f'{CH}.E{{number}}').replace('niveau = 2', "niveau = 4\nindices = ['''Relis la boucle.''']")
QUIZ = TOTAL.replace(f'{CH}.K06', f'{CH}.Q{{number}}')


@pytest.fixture(scope='module')
def root(tree: Path, tmp_path_factory: pytest.TempPathFactory) -> Path:  # noqa: F811
    """The fixture chapter with the three questions in its cards, a program in its exercises and one in its quiz."""
    out = _broken(tree, tmp_path_factory.mktemp('programmes'), toml=CARTES_TOML + TOTAL + LIGNES + SORTIE, md=CARTES_MD)
    for name, text in (('exercices.toml', EXERCICE), ('quiz.toml', QUIZ)):
        path = out / 'modules' / 'MATH-101' / 'C1' / name
        before = path.read_text(encoding='utf-8')
        number = len(re.findall(r'(?m)^\[\[question\]\]', before)) + 1
        path.write_text(before + text.replace('{number}', f'{number:02d}'), encoding='utf-8')
    return out


@pytest.fixture(scope='module')
def base(root: Path) -> Any:
    curriculum, errors = content.load_with_errors(root)
    assert [str(error) for error in errors] == []
    return curriculum


STEPS = '--- etape but="Partir de zéro" ---\n`somme = 0`.\n--- etape but="Lire chaque dépense" ---\n`for d in depenses:`.\n'
CARDS = f""":::carte ref=K06 kp={KP}
Écris la ligne qui manque.
:::
:::estompe ref=K06 kp={KP}
On additionne des dépenses.
{STEPS}:::
:::estompe ref=K07 kp={KP}
Les lignes d'un programme.
{STEPS}:::
:::predire ref=K08 kp={KP}
Lis, puis écris ce qui s'affiche.
:::
"""


def _compiled(base: Any, blocks: str) -> tuple[Any, list[tuple[str, str]]]:
    built, problems = cards.compile_chapter(base, base.chapter(CH), CARTES_MD.replace(':::recap refs=K02,E01', blocks + '\n:::recap refs=K02,E01'))
    return built, [(problem.code, problem.message) for problem in problems]


def test_the_cards_that_ask_a_program(base: Any) -> None:
    built, problems = _compiled(base, CARDS)
    assert problems == []
    asked = [(card['kind'], card['label'], card.get('ref'), card.get('show_steps'), card.get('parts')) for card in built.cards
             if card.get('ref') in {f'{CH}.K06', f'{CH}.K07', f'{CH}.K08'}]
    assert asked == [('explication', "À TOI D'ÉCRIRE", f'{CH}.K06', None, None),
                     ('estompe', 'EXEMPLE À COMPLÉTER', f'{CH}.K06', 2, None), ('estompe', 'EXEMPLE À COMPLÉTER', f'{CH}.K07', 2, None),
                     ('predire', 'PRÉDICTION', f'{CH}.K08', None, None)]
    for kind in ('exemple', 'piege', 'pont'):
        block = f':::{kind} ref=K06 kp={KP}' + (' domaine=info' if kind == 'pont' else '') + '\nTexte.\n' + (
            STEPS if kind == 'exemple' else '') + ':::\n'
        assert _compiled(base, block)[1] == [], kind
    assert _compiled(base, ':::recap refs=K07,K08\n:::\n')[1] == []


@pytest.mark.parametrize('block', [
    ':::recap refs=K02,K06\n:::\n',
    f':::predire ref=K06 kp={KP}\nTexte.\n:::\n',
    f':::serie ref=K06 kp={KP}\nTexte.\n:::\n',
    f':::classer ref=K06 kp={KP}\nTexte.\n:::\n',
    f':::memo ref=K06 kp={KP}\n:::\n',
    f':::fichier nom=ventes.csv ref=K06 kp={KP} titre="x"\nTexte.\n:::\n',
    f':::manipuler modele=position x0=0 v=1 v_min=-2 v_max=2 v_pas=1 ref=K06 kp={KP}\nTexte.\n:::\n',
    f':::mission ref=K06 kp={KP}\nTexte.\n:::\n',
])
def test_e020_a_program_in_a_block_that_cannot_ask_it(base: Any, block: str) -> None:
    _, problems = _compiled(base, block)
    assert says(problems, 'E020', '« K06 » est un programme à écrire'), problems


def test_e020_parties_only_with_a_problem(base: Any) -> None:
    _, problems = _compiled(base, CARDS.replace(f'estompe ref=K06 kp={KP}', f'estompe ref=K06 kp={KP} parties=a'))
    assert says(problems, 'E020', '« parties » ne sert qu\'avec un problème'), problems
    _, problems = _compiled(base, CARDS.replace('estompe ref=K06', 'estompe ref=K02'))
    assert says(problems, 'E020', 'doit être un problème à parties'), problems


# --- Linter and export of a whole chapter --------------------------------------------------------------------------------

def _write_cards(root: Path, md: str, toml: str) -> None:
    folder = root / 'modules' / 'MATH-101' / 'C1'
    (folder / 'cartes.md').write_text(md, encoding='utf-8')
    (folder / 'cartes.toml').write_text(toml, encoding='utf-8')


def test_a_chapter_with_programs_is_lint_clean_and_matches_types_ts(root: Path) -> None:
    md = CARTES_MD.replace(':::recap refs=K02,E01', CARDS + '\n:::recap refs=K02,E01')
    _write_cards(root, md, CARTES_TOML + TOTAL + LIGNES + SORTIE)
    issues = validate.validate(root, module_id='MATH-101', execute=False)
    assert [str(issue) for issue in issues if issue.severity == 'erreur'] == []
    assert [str(issue) for issue in issues if issue.code == 'W009'] == []

    curriculum, errors = content.load_with_errors(root)
    files = export_web.compile_content(curriculum, errors, generated=DATE)
    chapter, practice, quiz = (json.loads(files[f'chapters/{CH}{suffix}.json']) for suffix in ('', '.practice', '.quiz'))
    problems: list[str] = []
    check_object(chapter, 'ChapterContent', 'chapitre', problems)
    check_object(practice, 'ChapterPractice', 'pratique', problems)
    check_object(quiz, 'ChapterQuiz', 'quiz', problems)
    assert problems == []

    part = chapter['questions'][f'{CH}.K06']['parts'][0]
    assert list(part)[-2:] == ['lab', 'programme'] and part['lab'] is None and part['pieges'] == []
    assert list(part['programme']) == ['depart', 'corrige', 'limite_s', 'fichiers', 'interdit', 'tests', 'pieges']
    assert part['programme']['tests'][1] == {
        'appel': 'total([])', 'sortie': False, 'attendu': '0', 'tolerance': '0', 'avec': None, 'cache': True,
        'message_md': 'Que vaut une somme quand il n\'y a rien à additionner ?'}
    assert part['programme']['pieges'][0] == {
        'erreur': 'notion:remplace', 'retour_md': 'Après le tour de 8.5, que contient `somme` ?', 'donne': ['30', '0']}
    assert 'somme = d\\n' not in json.dumps(chapter)                      # the wrong programs stay with the author
    lines = chapter['questions'][f'{CH}.K07']['parts'][0]
    assert (lines['forme'], lines['acceptees'], lines['choix'][2]['texte_md']) == ('code', ['1,0,2,3'], 'gain = vente - achat')
    shown = chapter['questions'][f'{CH}.K08']['parts'][0]
    assert (shown['affiche'], shown['acceptees'], shown['strict']) == ('prix = [10, 12]\nprint(prix[1])', ['12'], True)
    for other in (lines, chapter['questions'][f'{CH}.K01']['parts'][0]):
        assert 'programme' not in other and 'affiche' not in other

    # Practice and quiz have it, the reviews never.
    exercise, asked = next(e for e in practice['exercices'] if practice['questions'][e]['type'] == 'code'), quiz['pool'][-1]
    assert quiz['questions'][asked]['parts'][0]['programme'] == practice['questions'][exercise]['parts'][0]['programme']
    info = next(c for m in json.loads(files['manifest.json'])['modules'] for c in m['chapitres'] if c['id'] == CH)
    pool = [item for notion in info['notions'] for item in notion['pool']]
    assert f'{CH}.K07' in pool and f'{CH}.K08' in pool and not {f'{CH}.K06', exercise} & set(pool)


def test_the_linter_and_the_export_refuse_a_wrong_program(root: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    md = CARTES_MD.replace(':::recap refs=K02,E01', CARDS + '\n:::recap refs=K02,E01')
    _write_cards(root, md, CARTES_TOML + TOTAL.replace("'50.5'", "'51'") + LIGNES + SORTIE.replace("['12']", "['10']").replace(
        "reponse = '10'", "reponse = '12'"))
    programs = [issue for issue in validate.validate(root, module_id='MATH-101') if issue.code in ('E057', 'E058')]
    assert [(issue.code, issue.path.rsplit('/', 1)[1]) for issue in programs] == [('E057', 'cartes.toml'), ('E058', 'cartes.toml')]
    text = (root / programs[0].path).read_text(encoding='utf-8').split('\n')
    assert text[programs[0].line - 1] == f"id = '{CH}.K06'" and 'donne 50.5, pas 51' in programs[0].message
    assert export_web.main(['--out', str(tmp_path / 'sortie'), '--racine', str(root)]) == 1
    printed = capsys.readouterr().err
    assert f'cartes.toml: [E057] item {CH}.K06 : le corrigé n\'est pas juste' in printed and '[E058]' in printed


def test_a_module_code_in_a_line_of_code_is_left_alone(base: Any) -> None:
    part = {'type': 'ordre', 'forme': 'code', 'enonce_md': 'Voir MATH-101.', 'choix': [{'texte_md': "print('MATH-101')"}]}
    out = export_web._humanize_fields(base, part)                            # noqa: SLF001
    assert out['choix'] == part['choix'] and 'MATH-101' not in out['enonce_md']


def test_w006_a_notion_keeps_two_questions_that_are_not_programs(root: Path) -> None:
    notion = f"[[notion]]\nid = '{CH}:boucles'\ntitre = 'Boucles'\ncompetence = '{SKILL}'\n\n"
    card = f':::carte ref=K06 kp={CH}:boucles\nTexte.\n:::\n'
    for extra, count in ((LIGNES + SORTIE, None), (LIGNES, 1), ('', 0)):
        toml = notion.replace("competence", ("questions = ['K07', 'K08']\n" if 'K08' in extra else "questions = ['K07']\n" if extra else '')
                              + 'competence') + CARTES_TOML + TOTAL + extra
        _write_cards(root, CARTES_MD.replace(':::recap refs=K02,E01', card + '\n:::recap refs=K02,E01'), toml)
        thin = [issue.message for issue in validate.validate(root, module_id='MATH-101', execute=False)
                if issue.code == 'W006' and ':boucles' in issue.message]
        assert [f'{count} question(s) de révision' in message for message in thin] == ([] if count is None else [True]), thin


def test_c140_the_quiz_is_checked_without_its_programs(root: Path, base: Any) -> None:
    chapter = base.chapter(CH)
    linter = validate._Linter(root, 'MATH-101', False)                       # noqa: SLF001

    def said(pool: list[Item]) -> list[str]:
        before = len(linter.issues)
        linter._c140(dataclasses.replace(chapter, quiz=dataclasses.replace(chapter.quiz, pool=tuple(pool))), 'quiz.toml')  # noqa: SLF001
        return [issue.message for issue in linter.issues[before:]]

    pool = list(chapter.quiz.pool)
    program = pool[-1]
    assert program.in_app and said(pool) == []
    more = [dataclasses.replace(program, id=f'{CH}.Q{n}', question_id=f'{CH}.Q{n}') for n in (90, 91)]
    assert said(pool + more[:1]) == []
    assert any('3 programmes à écrire (type code) dans le quiz, 2 au plus' in message for message in said(pool + more))
    other = [item for item in pool if not item.in_app]
    short = list({item.question_id: item for item in other}.values())[:rules.QUIZ_POOL_MIN_QUESTIONS - 1]
    assert any('11 question(s) dans le quiz' in message for message in said([*short, program]))


def test_programs_need_no_second_blind_key(base: Any) -> None:
    for item in items(TOTAL + LIGNES + SORTIE):
        assert validate.blind_key_parts(item) == (), item.id


# --- The old app -----------------------------------------------------------------------------------------------------------

def test_the_quiz_of_the_old_app_never_draws_a_program() -> None:
    plain = [_quiz_item(k, 'nombre', 2, kit.A if k % 2 else kit.C) for k in range(1, 16)]
    program = items(TOTAL.replace(f'{CH}.K06', f'{CH}.Q16').replace('MATH-101:fractions', kit.A), 'quiz')[0]
    state = mastery.reduce([], build_curriculum(), T0)
    mixed = plain[:7] + [program] + plain[7:]
    drawn_with = 0
    for seed in range(20):
        without = assessment.draw_quiz_items(_quiz_chapter(mixed), state, seed=('u', 'q', seed))
        assert without == assessment.draw_quiz_items(_quiz_chapter(plain), state, seed=('u', 'q', seed))
        _check_quiz(without)
        drawn = assessment.draw_quiz_items(_quiz_chapter(mixed), state, seed=('u', 'q', seed), sans_code=False)
        _check_quiz(drawn)
        drawn_with += program in drawn
    assert drawn_with > 0
    assert assessment.draw_quiz_items(_quiz_chapter([*plain[:7], program]), state, seed=('u', 'q', 1)) == ()


def test_the_old_app_neither_asks_nor_counts_a_program() -> None:
    curriculum = build_curriculum()
    module = curriculum.modules['MATH-101']
    program = items(TOTAL.replace(f'{CH}.K06', f'{CH}.E90').replace('MATH-101:fractions', kit.A), 'exercice')[0]
    chapter = module.chapitres[0]
    changed = dataclasses.replace(chapter, exercices=(*chapter.exercices, program))
    with_program = dataclasses.replace(curriculum, modules={
        **curriculum.modules, 'MATH-101': dataclasses.replace(module, chapitres=(changed, *module.chapitres[1:]))})
    before, after = (mastery._Index(one) for one in (curriculum, with_program))          # noqa: SLF001
    assert before.exercise_questions == after.exercise_questions and before.exercise_by_skill == after.exercise_by_skill
    state = mastery.reduce([], with_program, T0)
    with pytest.raises(assessment.GateError, match='nouvelle version'):
        assessment.answer_exercise(with_program, state, program.id, {'': 'print(1)'}, T0, event_id='e1')


# --- Authors' tools ---------------------------------------------------------------------------------------------------------

def test_the_form_check_asks_no_slider_when_a_program_is_run(tmp_path: Path) -> None:
    (tmp_path / 'cartes.md').write_text('', encoding='utf-8')
    for toml, asked in ((LIGNES, True), (LIGNES + TOTAL, False)):
        (tmp_path / 'cartes.toml').write_text(toml, encoding='utf-8')
        assert any('« manipuler »' in line for line in controle_chapitre.defauts(tmp_path)) is asked


def test_the_form_check_reads_the_texts_of_a_program() -> None:
    question = content.parse_toml(TOTAL.replace('Que contient `somme`', 'Relis INFO-101 : que contient `somme`'), 'x')['question'][0]
    assert any('INFO-101' in text for text in controle_chapitre._textes(question))         # noqa: SLF001
    assert controle_chapitre._cles(question) == ['50.5', '0']                             # noqa: SLF001


def test_golden_cases_of_the_programs() -> None:
    questions = golden_web.golden_code(items(TOTAL))
    assert [question['id'] for question in questions] == ['EXEMPLE.total', 'EXEMPLE.rendement', 'EXEMPLE.csv', f'{CH}.K06']
    assert sum(len(question['cas']) for question in questions[:3]) == 24
    for question in questions:
        assert list(question) == ['id', 'programme', 'cas']
        states = {case['nom']: case['verdict']['etat'] for case in question['cas']}
        assert states['corrige'] == 'juste' and states['depart'] != 'juste'
        assert all(state == 'faux' for name, state in states.items() if name.startswith('piege'))
        assert all('programme' not in trap for trap in question['programme']['pieges'])
        for case in question['cas']:
            expected = {'juste': 'correct', 'faux': 'incorrect'}.get(case['verdict']['etat'], 'invalide')
            assert case['resultat']['status'] == expected, case['nom']


@pytest.mark.parametrize('shown, typed, status', [
    ('[10, 12]', '[10,12]', 'correct'), ('[10, 12]', '[ 10 , 12 ]', 'correct'), ('52.4', '52,4', 'invalide'),
    ("['a', 'b']", '[\u201ca\u201d, "b"]', 'correct'), ('1\n2', '1\n2\n', 'correct'), ('1\n2', '1 2', 'incorrect'),
    ('True', 'true', 'incorrect'), ('a b', 'ab', 'incorrect'), ('3.0', '3', 'incorrect'), ('-3', '\u22123', 'correct'),
    ('(1, 2)', '(1,2)', 'correct'), ('[1.5, 2]', '[1,5, 2]', 'invalide'),
])
def test_a_predicted_output(shown: str, typed: str, status: str) -> None:
    part = Part(id='', type='texte', enonce='', points=1.0, niveau=1, competences=(), forme='sortie', strict=True,
                affiche='print(1)', acceptees=(shown,))
    result = grading.grade_part(part, typed, seed='')
    assert result.status == status
    assert result.feedback == ('Python écrit les décimales avec un point.' if status == 'invalide' else None)
    samples = [item for item, answers in golden_web.sample_items() if item.parts[0].acceptees == (shown,) and typed in answers]
    assert samples, 'ce cas manque aux fichiers de parité'


def test_programme_defaults_are_those_of_the_document() -> None:
    programme = Programme(depart='', corrige='')
    assert programme.limite_s == rules.PROGRAM_LIMIT_S == 5
    assert (rules.PROGRAM_LIMIT_MIN_S, rules.PROGRAM_LIMIT_MAX_S, rules.PROGRAM_TESTS_MAX, rules.PROGRAM_MAX_LINES) == (1, 10, 6, 30)


# --- NumPy and pandas ----------------------------------------------------------------------------------------------

_TOOL_JOBS = [
    {'faire': 'lancer', 'source': 'import numpy as np\nprint(np.array([1, 2]) * 2)\n'},
    {'faire': 'programme', 'spec': {
        'depart': 'import numpy as np\n', 'corrige': 'import numpy as np\ndef r(p):\n    p = np.array(p)\n    return p[1:] / p[:-1] - 1\n',
        'limite_s': 5, 'fichiers': {}, 'interdit': [],
        'tests': [{'appel': 'r([10, 11])', 'sortie': False, 'attendu': '[0.1]', 'tolerance': '0.001', 'avec': None, 'cache': False,
                   'message_md': 'x'}],
        'pieges': [{'erreur': 'e1', 'retour_md': 'x', 'programme': 'import numpy as np\ndef r(p):\n    return np.diff(p)\n'}]}},
]


def test_a_program_with_numpy_is_run_or_read_from_the_record(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    pytest.importorskip('numpy')
    pytest.importorskip('pandas')
    monkeypatch.setattr(programmes, '_results', {})
    monkeypatch.setattr(programmes, 'RECORDED_PATH', tmp_path / 'enregistres.json')
    here = programmes.run_jobs(_TOOL_JOBS)
    assert here[0]['sortie'].strip() == '[2 4]'
    assert here[1]['donne'][0][0] == '[1]'                     # an array is compared and shown as a list
    assert programmes.record() == 2

    monkeypatch.setattr(programmes, '_results', {})
    monkeypatch.setattr(programmes, 'tools_here', lambda: False)
    monkeypatch.setattr(programmes, '_run_child', lambda *_: pytest.fail('nothing to run'))
    assert programmes.run_jobs(_TOOL_JOBS) == here
    with pytest.raises(RuntimeError, match='enregistr'):
        programmes.run_jobs([{'faire': 'lancer', 'source': 'import pandas\n'}])


@pytest.mark.parametrize(('source', 'expected'), [
    ('import numpy as np', True), ('from io import StringIO\nfrom pandas import read_csv', True),
    ('import math\n\nimport pandas as pd', True), ('def f():\n    import numpy', True), ('x = "importe numpy"', False),
])
def test_a_program_with_numpy_or_pandas_is_seen_on_any_line(source: str, expected: bool) -> None:
    """The site is built without them: a program that is not seen has no recorded result, and stops the build."""
    assert programmes._with_tools(json.dumps({'source': source})) is expected


def test_a_query_runs_on_the_course_base() -> None:
    lire = "from base import lire\nr = lire('SELECT nom, prix FROM titres WHERE prix IS NULL'{})\n"
    assert epreuve.lancer(lire.format(''))['sortie'].split('\n')[:2] == ['nom | prix', 'Eiger | NULL']
    assert epreuve.lancer(lire.format(', base=2'))['sortie'].split('\n')[1] == 'Jade | NULL'
    wrong = epreuve.lancer("from base import lire\nlire('SELECT nomm FROM titres')\n")
    assert wrong['erreur']['ligne'] == 2 and 'no such column: nomm' in wrong['erreur']['brut']


def test_each_connection_is_a_fresh_copy_of_the_base() -> None:
    source = ("from base import ouvrir\nq = 'SELECT COUNT(*) FROM ordres'\na = ouvrir()\na.execute('DELETE FROM ordres')\na.commit()\n"
              "print(a.execute(q).fetchone()[0])\nprint(ouvrir().execute(q).fetchone()[0])\n")
    assert epreuve.lancer(source)['sortie'].split() == ['0', '4']
