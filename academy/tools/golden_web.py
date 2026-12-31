from __future__ import annotations

# Golden cases of the browser grader (docs/quant_academy/V2.md §4, recherche/05_synthese.md §4.7).
#
#     python3 -m academy.tools.golden_web --out app/tests/golden
#     python3 -m academy.tools.golden_web --unicode-table app/src/engine/grading/unicodeData.ts
#
# For every variant of every question of the real curriculum (chapter and initial diagnostics,
# exercises, quizzes, exams, lesson checkpoints, K questions of cartes.toml) and every part, the
# Python engine (academy/engine/grading.py) grades the key, each trap and synthetic inputs chosen by
# type (decimal comma and point, spaces, thin spaces, Unicode minus, 3/4 against 0,75, unsimplified
# fraction, wrong number, added unit, unreadable text, empty input, case and accents, every QCM
# index, qcm_multi combinations, elements put in every kind of wrong order, equivalent and non-equivalent expressions, sets and intervals
# written another way). The verdicts (PartResult, GradeResult, « Lu comme » preview, key text, QCM
# order) are written as deterministic JSON files that app/tests/grading*.parity.test.ts compare with
# the TypeScript port (app/src/engine/grading/), field by field. Questions are serialised with
# academy.tools.web_schema.item_to_json, the shape the content exporter ships.
#
# Side files: rng.json (CPython's Mersenne Twister), unicode.json (fold, strip, isprintable over
# all of Unicode), latex.json (number formatting), parse.json (a corpus of parser inputs),
# transcendantes.json (ln, exp and ** against a correctly rounded reference), manip.json (values of the figures
# « fonction », « loi » and « frequence », compared by app/tests/manip.parity.test.ts), code.json (programs written by
# students: the verdict of academy/lab/epreuve.py run by this Python, which Pyodide must give again, and the PartResult
# that grading.py draws from it).
#
# --unicode-table writes the Unicode data of the TypeScript port (fold map, Python whitespace,
# non-printable ranges) from this Python's unicodedata. Nothing is written to app/public.

import argparse
import decimal
import hashlib
import itertools
import json
import math
import platform
import random
import re
import struct
import sys
import unicodedata
from collections import Counter
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import asdict
from fractions import Fraction
from pathlib import Path
from typing import Any

from academy.engine import content, grading, rules
from academy.engine import mathparse as mp
from academy.engine.content import load_curriculum
from academy.engine.model import Choice, Curriculum, Item, Part, Programme, ProgramRule, ProgramTest, ProgramTrap, Trap
from academy.tools import manip, manip_analyse, manip_maths, programmes
from academy.tools.web_schema import item_to_json

DESCRIPTION = 'Golden cases of the browser grader (Python verdicts for the TypeScript port).'
FORMAT_VERSION = 1
GOLDEN_FILES_GLOB = ('*.json', 'items/*.json')
UNICODE_BLOCK = 0x1000
MAX_CODE_POINT = 0x110000

Raw = Any        # str | tuple[int, ...] | list | None | int: what a caller may hand to grade_part


# --- Programs of the course (code.json) ---------------------------------------------------------------

def example_programmes() -> dict[str, Programme]:
    """The three questions of programmes_exemples.json."""
    data = json.loads(programmes.EXAMPLES_PATH.read_text(encoding='utf-8'))
    return {name: Programme(
        depart=raw['depart'], corrige=raw['corrige'], limite_s=raw['limite_s'], fichiers=tuple(raw['fichiers'].items()),
        tests=tuple(ProgramTest(attendu=test['attendu'], message=test['message_md'], appel=test['appel'], sortie=test['sortie'],
                                tolerance=test['tolerance'], avec=test['avec'], cache=test['cache']) for test in raw['tests']),
        interdit=tuple(ProgramRule(rule['mot'], rule['message_md']) for rule in raw['interdit']),
        pieges=tuple(ProgramTrap(trap['erreur'], trap['retour_md'], trap['programme']) for trap in raw['pieges']))
        for name, raw in data['questions'].items()}


def golden_code(items: Iterable[Item]) -> list[dict[str, Any]]:
    """For each program to write (the examples, then the curriculum): its key, its start, its typical mistakes and,
    for the examples, 24 programs of students."""
    typed: dict[str, list[tuple[str, str]]] = {}
    for case in json.loads(programmes.EXAMPLES_PATH.read_text(encoding='utf-8'))['cas']:
        typed.setdefault(case['question'], []).append((case['cas'], case['source']))
    questions = [(f'EXEMPLE.{name}', programme, typed[name]) for name, programme in example_programmes().items()]
    questions += [(item.id, part.programme, []) for item in items for part in item.parts if part.programme is not None]
    out = []
    for question, programme, extra in questions:
        cases = [('corrige', programme.corrige), ('depart', programme.depart),
                 *((f'piege_{number}', trap.programme) for number, trap in enumerate(programme.pieges, 1))]
        known = {source for _, source in cases}
        cases += [(name, source) for name, source in extra if source not in known]
        given = programmes.exported(programme)
        verdicts = programmes.run_jobs([{'faire': 'verifier', 'source': source, 'spec': given} for _, source in cases])
        part = Part(id='', type='code', enonce='', points=1.0, niveau=1, competences=(), programme=programme)
        out.append({'id': question, 'programme': given, 'cas': [
            {'nom': name, 'source': source, 'verdict': verdict,
             'resultat': asdict(grading.grade_part(part, source, seed='', verdict=verdict))}
            for (name, source), verdict in zip(cases, verdicts)]})
    return out


# --- Questions of the curriculum ---------------------------------------------------------------------

def collect_items(curriculum: Curriculum) -> dict[str, list[Item]]:
    """Items by group (module id, or initial diagnostic id), in curriculum order, each item id once."""
    groups: dict[str, list[Item]] = {}
    seen: set[str] = set()

    def add(group: str, items: Iterable[Item]) -> None:
        for item in items:
            if item.id not in seen:
                seen.add(item.id)
                groups.setdefault(group, []).append(item)

    decks = getattr(curriculum, 'card_decks', {}) or {}
    for module in curriculum.modules.values():
        for chapter in module.chapitres:
            add(module.id, chapter.diagnostic)
            add(module.id, chapter.exercices)
            if chapter.quiz is not None:
                add(module.id, chapter.quiz.pool)
            if chapter.lesson is not None:
                add(module.id, (content.checkpoint_item(checkpoint, module.id, decks.get(chapter.id))
                                for checkpoint in chapter.lesson.checkpoints))
            deck = decks.get(chapter.id)
            if deck is not None:
                add(module.id, deck.items)
        if module.examen is not None:
            for slot in module.examen.slots:
                add(module.id, slot.items)
    for diagnostic in curriculum.diagnostics.values():
        add(diagnostic.id, diagnostic.items)
    return groups


# --- Sample questions --------------------------------------------------------------------------------
# Rules of the grader that few questions of the curriculum use yet: units typed the plain way, the three writings of
# a probability, ln / log / exp / e^x, a rounded value accepted next to an expression. Each sample has the answers
# that show the rule, on top of the inputs every question gets.

SAMPLE_GROUP = 'CORRECTEUR'
SAMPLE_UNITS = ('m/s²', 'm²', 'm³', 'EUR', '€', 'euros', 'an', 'ans', 'jour', 'jours', 'M EUR', 'millions EUR', 'Md EUR',
                '€/jour', 'N·s', 'kg/m³', 'J', 'km/h', 'min', 'fois', 'objets', '°C')
_TYPED_UNITS = ('m/s2', 'm/s^2', 'm/s²', 'm.s-2', 'm·s⁻²', 'm s^-2', 'm/s/s', 'm/s', 'm2', 'm^2', 'm²', 'm^ 2', 'm3',
                'm^3', 'm³', 'mètres', 'euro', 'euros', 'Euros', 'eur', 'EUR', '€', '€€', 'an', 'ans', 'Ans', 'année',
                'années', 'jour', 'jours', 'Jours', 'j', 'J', 'M€', 'M €', 'millions', "millions d'euros",
                'millions d’euros', 'Md€', "milliards d'euros", 'euros par jour', '€/j', '€ / jour', 'N.s', 'N s', 'Ns',
                'N*s', 'kg/m3', 'kg/m^3', 'kg/m2', 'km/heure', 'km h', 'km/h', 'kmh', 'minutes', 'min', 'mn', 'fois',
                'foi', 'objet', 'objets', 'Objets', '°C', 'C', 'mois', 'm/', '/m', 'm//s', 'm/s10', 'dollars', '$')
_PROBABILITIES = ('25 %', '25%', '0,25', '0.25', ',25', '1/4', '2/8', '1 / 4', '-1/4', '25', '2500 %', '100/4', '0/4',
                  '1/0', '0,5/2', '0,25/1', '25/100 %', '25 / 100', '1', '0', '1,0', '100 %', '0 %', '1,5', '-0,25', '-25 %',
                  '25,0 %', '24,9 %', '24.9%', '0,249', '3 sur 4', '1:4', '%', '1/4 €', '0,25 €', '1 000 %', '1/3', '33 %',
                  '33,3 %', '0,333', '17 %', '0,1667', '1/6', '16,67 %', '6/36', '1666,7 %', '16,67', '0,17', '5/6', '83 %',
                  '0,8333', '7/6', '116 %')
_LOGS = ('ln(2)/ln(1,05)', 'ln(2)/ln(1.05)', 'ln2/ln1,05', 'ln 2', 'log(2)/log(1,05)', 'log10(2)', 'log 10(2)', 'log(2)', 'ln(2)',
         'Ln(2)', 'LN(2)', 'Log(2)', 'lg(2)', 'exp(ln(2))', '14,2', '14,21', '14.2067', '14', '-14,2', '0,69', '0,693', '0,7',
         '0,3', '0,30103', 'e', 'e^1', 'exp(1)', '2,718', '2,72', 'e^(2x)', 'e^2x', 'e^(x)*e^x', 'exp(2x)', '(e^x)^2',
         'exp(x)^2', 'e^(2*x)', 'xe^x', 'x e^x', 'x*e^x', 'xe^(x)', 'xexp(x)', 'ex^x', 'xln(x)', 'x ln(x)', '2xln(x)', 'xln(x)^2',
         'xln x', 'xlog(x)', 'ln(x)x', 'ln(x)^2', '2ln(x)', 'ln(x^2)', 'racine(x)', 'xracine(x)', 'sqrt(x)', '√x', 'racine x', 'yln(x)',
         'ln(-1)', 'ln(0)', 'log(0)', 'log(-1)', 'log(1000)', '3', 'log()', 'ln(', '1000*1,05^x', '1000(1+0,05)^x',
         '1000e^(x*ln(1,05))', '1000exp(0,05x)', 'x^2x', 'xx^2')


# A vector, a matrix, the equation of a line, a limit, a set without some values, a derivative in every form.
_VECTORS = ('(2 ; -1)', '2 ; -1', '2;-1', '(2, -1)', '(2,-1)', '2,-1', '[2 ; -1]', 'u = (2 ; -1)', 'AB=(2;-1)',
            'A2 = (2 ; -1)', 'vec = (2 ; -1)', '{2 ; -1}', '(2 -1)', '(2 1)', '2', '(2 ; )', '( ; -1)', '(2 ; -1 ; 0)',
            '(4/2 ; -1,0)', '(2.0 ; −1)', '(2 ; -1', '2 ; -1)', '(-1 ; 2)', '(1,5,2)', '(1,5 ; 2)', '(1, 5, 2)', '(1, 2,5)',
            '2 | -1', '(-2 ; 1)', '(-4 ; 2)', '(0 ; 0)', '(1 ; -1/2)', '(sqrt(2) ; -sqrt(2)/2)', '(1 ; 2 ; 3 ; 4 ; 5 ; 6)',
            '(1 ; 2 ; 3 ; 4 ; 5 ; 6 ; 7)', '(1/3 ; 2/3)', '(0,33 ; 0,67)', '(0,333 ; 2/3)', '(0,9 ; 2/3)', '(a ; 2a)',
            '(a ; a+a)', '(2a ; 4a)', '(x ; 2x)', '(1/0 ; 2)', '(2 ; -1) (3 ; 4)', '((2) ; (-1))', '(1+1)/1 ; (-1)',
            '(2\u00a0; -1)', '\u2009(2 ; -1)\u2009', '(1 000 ; 2)', '(2 ; x = -1)', '(;)', ';', '()', '(ln(2) ; e)',
            '(e^x ; x)')
_MATRICES = ('1 ; 2 | 3 ; 4', '1;2|3;4', '(1 ; 2 | 3 ; 4)', '[1 ; 2 | 3 ; 4]', '| 1 ; 2 | 3 ; 4 |', '1 ; 2\n3 ; 4',
             '1 ; 2\r\n3 ; 4', '[[1, 2], [3, 4]]', '[[1,2],[3,4]]', '((1 ; 2) ; (3 ; 4))', '[[1 ; 2] [3 ; 4]]',
             'A = [[1, 2], [3, 4]]', 'M=1;2|3;4', '1, 2 | 3, 4', '1,2 | 3,4', '1,2,3 | 4,5,6', '1 2 | 3 4', '1 -2 | 3 4',
             '1 ; 2 ; 3 ; 4', '1 ; 2 | 3', '1 ; | 3 ; 4', '1 ; 2 |', '| |', '||', '1 ; 3 | 2 ; 4', '2/2 ; 4/2 | 3,0 ; 2^2',
             '4', '(4)', '1 ; 2 ; 3 | 4 ; 5 ; 6 | 7 ; 8 ; 9', '1;0;0|0;1;0|0;0;1', '1 ; 2 ; 3', '1 | 2 | 3', '(1 | 2)',
             '1.5 | 2', '3/2 | 2', '1,5 ; 2', '1;2|3;4|5;6|7;8', '1;2;3;4|1;2;3;4', '{1 ; 2 | 3 ; 4}',
             '((1+1)/2 ; 2) | (3 ; 4)', '((1+2)/3 ; 2)', '[1 ; 2', 'a ; 2a | 0 ; 1', 'a ; a+a | 0 ; 1',
             '0,71 ; -0,71 | 0,71 ; 0,71', 'racine(2)/2 ; -racine(2)/2 | racine(2)/2 ; 1/racine(2)', '0 ; 0 | 0 ; 0',
             '[[1, 2], 3]', '[[1, 2]], [3]', '[[]]', '1/0 ; 2 | 3 ; 4')
_LINES = ('y = 2x - 3', 'y=2x-3', '2x - y = 3', '2x - y - 3 = 0', '-2x + y + 3 = 0', '4x - 2y = 6', 'y = -3 + 2x',
          '2x - 3 = y', '0 = 2x - 3 - y', 'd : y = 2x - 3', "(D') : y = 2x - 3", 'd: 2x-y=3', 'y = 2(x - 1) - 1',
          'y + 1 = 2(x - 1)', 'y = 2,0x - 3', 'y = 4x/2 - 3', 'y = 2x + 3', 'y = 3x - 2', 'x = 4', '4 = x', '2x = 8',
          'x - 4 = 0', 'y = 4', '2x - 3', 'y', 'y = x^2', 'y = x*y', 'xy = 2', 'y/x = 2', '3 = 3', '0 = 3', 'x = x', 'x = y',
          'y > 2x', 'y <= 2x', 'y ≥ 2x', 'y = 2x = 3', 'y =', '= 2x', 'abc', 'y = 2z', 'f(x) = 2x - 3', 'y = x/e + 1',
          'e*y = x + e', 'y = 0,37x + 1', 'y = exp(-1)x + 1', 'y = x*sqrt(2)', 'y^2 = 2x', 'y = sqrt(x^2)',
          'y = 2x - 3 ; x = 1', 'x + y + z = 1', '2x + 2y + 2z = 2', 'x + y = 1', 'z = 1 - x - y', 'y = 2x - 3.',
          'y : 2x - 3', 'y = (2x^2 - 3x)/x', 'y = 1/3x', '3y = x', 'y = 0,33x', 'y = abs(x)')
_LIMITS = ('+inf', '-inf', 'inf', '+ inf', '- inf', '+∞', '−∞', '∞', '–∞', '+oo', '-oo', 'oo', 'infini', '+infini',
           'Plus l\'infini', 'moins l’infini', 'moins infini', "l'infini", 'pas de limite', 'Pas de limite', 'aucune',
           'aucune limite', "n'existe pas", 'n’existe pas', "la limite n'existe pas", 'vide', '±∞', '+-inf', 'inf + 1',
           '2inf', '0', '1/2', '0,5', '0,50', '2/4', '1', '-1/2', 'ln(2)', '0,69', 'log(2)', 'e', '2,718', 'exp(1)', 'e^1',
           'x', '1/x', 'l = 1/2', '1/0', '0/0', '')
_WITHOUT = ('R \\ {2}', 'R\\{2}', 'R∖{2}', 'ℝ \\ {2}', 'R privé de 2', 'R privé de {2}', 'R prive de 2', 'R privee de 2',
            'R \\ 2', 'R \\ -2', ']-inf ; 2[ U ]2 ; +inf[', 'R \\ {2 ; 0}', 'R \\ {0} \\ {2}', 'R \\', '\\ {2}', 'R \\ vide',
            'R \\ R', 'R \\ ]2 ; +inf[', 'R \\ [2 ; 2]', '[0 ; 5] \\ {2}', '[2 ; 5] \\ {2}', '{1 ; 2 ; 3} \\ {2}',
            '[0 ; 2] \\ [1 ; 3[', ']0 ; 3[ \\ ]1 ; 2[', 'R \\ {sqrt(2)}', 'R \\ 1,5', 'R \\ {1,5}', 'R \\ {1,5 ; 2}',
            'x \\ 2', 'R - {2}', 'R*', 'R *', 'ℝ*', 'R**', 'R+', 'R-', 'R*+', 'R+*', 'R*-', 'R-*', 'R+ U {-1}', '{-1} U R+',
            'R* u {0}', 'R++', 'xR+', ']-inf ; 0[ U ]0 ; +inf[', '[0 ; +inf[', ']0 ; +inf[', 'R \\ {x}', 'R privé de 2 et 3',
            'R / {2}')
_DERIVATIVES = ('(x^2 + 2x)e^x', 'x(x + 2)e^x', 'x^2e^x + 2xe^x', 'e^x(x^2 + 2x)', '2xe^x + x^2*exp(x)', '(x + 2)xe^x',
                '(x^2 + 2)e^x', '2xe^x', 'ln(x) + 1', '1 + ln(x)', 'x/x + ln(x)', 'ln(x)', 'ln(ex)', '2e^(2x)', '2(e^x)^2',
                '2exp(2x)', 'e^(2x)', '1/x', 'x^-1', 'x^(-1)', '2x/(x^2+1)', '(2x)/(1 + x^2)', '1/(x^2+1)', '-1/x^2', '-x^-2',
                '1/x^2', '(1 - ln(x))/x^2', '1/x^2 - ln(x)/x^2', '6x(x-1)', '6x^2 - 6x', '6(x^2 - x)', '3x(2x-2)',
                '1/(2racine(x))', 'racine(x)/(2x)', '0,5x^(-0,5)', '1/2*x^(-1/2)', "f'(x) = 1/x", '2x', '')


# « Prédis la sortie » (texte, forme sortie): (what the program prints, what is typed), then lines of code to order.
_OUTPUTS = (('[10, 12]', ('[10,12]', '[ 10 , 12 ]', '[10, 11]', '10, 12', '[10 12]', '[10, 12] ', '\n[10, 12]\n')),
            ('52.4', ('52,4', '52.40', '52 .4', '5,24')), ("['a', 'b']", ('[\u201ca\u201d, "b"]', '[a, b]', "['a','B']")),
            ('1\n2', ('1\n2\n', '1 2', '1\r\n2', '1\n\n2', ' 1 \n 2 ')), ('True', ('true', 'TRUE', 'True.')),
            ('a b', ('ab', 'a  b', 'a\tb', 'a\u00a0b')), ('3.0', ('3', '3,0', '3.00')), ('-3', ('\u22123', '\u20133', '- 3')),
            ('(1, 2)', ('(1,2)', '1,2')), ('[1.5, 2]', ('[1,5, 2]', '[1.5,2]', '[1,5,2]')))
_CODE_LINES = (
    (('prix = 48', 'n = 3', 'total = prix * n', 'print(total)'), ('1,0,2,3',), (Trap('3 avant 4', 'notion:essai', 'Relis.'),)),
    (('somme = 0', 'for d in [12, 8]:', '    somme = somme + d', 'print(somme)'), (),
     (Trap('4 avant 3', 'info:indentation', 'Combien de fois `print` est-il lu ?'),)),
    (('a = 1', 'b = 2', 'c = 3', 's = a + b + c', 'print(s)'), ('0,2,1,3,4', '1,0,2,3,4', '1,2,0,3,4', '2,0,1,3,4', '2,1,0,3,4'), ()),
)


def _sample(number: int, kind: str, reponse: str, **fields: Any) -> Item:
    item_id = f'{SAMPLE_GROUP}.C1.E{number:02d}'
    part = Part(id='', type=kind, enonce='Question d\'essai.', points=1.0, niveau=1,  # type: ignore[arg-type]
                competences=(), reponse=reponse or None, **fields)
    return Item(id=item_id, question_id=item_id, jeu=None, slot_id=None, module_id=SAMPLE_GROUP,
                chapter_id=f'{SAMPLE_GROUP}.C1', usage='exercice', type=part.type, niveau=1, competences=(), points=1.0,
                enonce=part.enonce, parts=(part,))


def sample_items() -> list[tuple[Item, tuple[str, ...]]]:
    """(question, answers) of the group CORRECTEUR."""
    samples: list[tuple[str, str, dict[str, Any], tuple[str, ...]]] = []
    for unite in SAMPLE_UNITS:
        samples.append(('nombre', '9,8', {'unite': unite}, tuple(f'9,8 {typed}' for typed in _TYPED_UNITS)
                        + tuple(f'1 200{typed}' for typed in ('m2', '€', 'j'))))
    trap = Trap(reponse='1/3', erreur='notion:essai', retour='Relis.', tolerance='0,01')
    for reponse, tolerance, pieges in (('0,25', '0', ()), ('1/4', '0,001', (trap,)), ('25 %', '0', ()),
                                       ('1/6', '0,005', (Trap('5/6', 'notion:contraire', None),)), ('1', '0', ()), ('0', '0', ())):
        samples.append(('nombre', reponse, {'forme': grading.PROBABILITE, 'tolerance': tolerance, 'pieges': pieges},
                        _PROBABILITIES))
    for reponse, tolerance, variables in (
            ('ln(2)/ln(1,05)', '0', ()), ('ln(2)/ln(1,05)', '0,05', ()), ('ln(2)', '0', ()), ('log(2)', '0', ()), ('log(1000)', '0', ()),
            ('e', '0', ()), ('exp(1)', '0,01', ()), ('e^(2x)', '0', ('x',)), ('xe^x', '0', ('x',)), ('x*ln(x)', '0', ('x',)),
            ('ln(x)^2', '0', ('x',)), ('racine(x)', '0', ('x',)), ('1000*1,05^x', '0', ('x',)), ('log(x)', '0', ('x',)),
            ('ab^2', '0', ('a', 'b'))):
        samples.append(('expression', reponse, {'tolerance': tolerance, 'variables': variables}, _LOGS))
    steps = ('Chiffre d\'affaires', 'Marge brute', 'Résultat d\'exploitation', 'Résultat net', 'Dividendes', 'Réserves')
    order_traps = (Trap('3 avant 2', 'notion:essai', 'Que faut-il retirer de la marge brute ?'), Trap('4 avant 1', 'notion:fin', None),
                   Trap('9 avant 1', 'notion:illisible', None))
    for count, pieges in ((2, ()), (3, ()), (4, order_traps), (4, ()), (5, order_traps[:1]), (6, order_traps)):
        samples.append(('ordre', '', {'choix': tuple(Choice(text, True) for text in steps[:count]), 'pieges': pieges}, ()))
    vector_trap = Trap(reponse='(-1 ; 2)', erreur='notion:ordre', retour='Laquelle se lit sur l\'axe horizontal ?')
    for reponse, fields in (
            ('(2 ; -1)', {'pieges': (vector_trap,)}), ('(2 ; -1)', {'forme': grading.COLINEAIRE, 'pieges': (vector_trap,)}), ('(1/3 ; 2/3)', {}),
            ('(1/3 ; 2/3)', {'tolerance': '0,01'}), ('(0,33 ; 0,67)', {'tolerance': '0,01'}), ('(a ; 2a)', {'variables': ('a',)}), ('(1 ; 5 ; 2)', {}),
            ('(1/3 ; 2/3)', {'forme': grading.COLINEAIRE}), ('(1 ; 2)', {'forme': 'inconnue'}), ('(1 ; 2', {})):
        samples.append(('vecteur', reponse, {'variables': (), **fields}, _VECTORS))
    for reponse, fields in (
            ('1 ; 2 | 3 ; 4', {'pieges': (Trap('1 ; 3 | 2 ; 4', 'notion:lignes_colonnes', 'Quelle est la première ligne ?'),)}), ('1.5 | 2', {}),
            ('1 ; 2 ; 3', {}), ('1 ; 0 ; 0 | 0 ; 1 ; 0 | 0 ; 0 ; 1', {}), ('a ; 2a | 0 ; 1', {'variables': ('a',)}),
            ('racine(2)/2 ; -racine(2)/2 | racine(2)/2 ; racine(2)/2', {}), ('0,71 ; -0,71 | 0,71 ; 0,71', {'tolerance': '0,01'})):
        samples.append(('matrice', reponse, {'variables': (), **fields}, _MATRICES))
    for reponse, fields in (
            ('y = 2x - 3', {'pieges': (Trap('y = 3x - 2', 'notion:pente', 'Où se lit la pente ?'),)}),
            ('y = 2x - 3', {'forme': grading.REDUITE}), ('x = 4', {}),
            ('x = 4', {'forme': grading.REDUITE}), ('y = x/e + 1', {}), ('y = x/3', {}), ('x + y + z = 1', {'variables': ('x', 'y', 'z')}), ('y = x^2', {}),
            ('y = 2x - 3', {'variables': ('x',)})):
        samples.append(('droite', reponse, {'variables': ('x', 'y'), **fields}, _LINES))
    for reponse, fields in (
            ('+inf', {'pieges': (Trap('-inf', 'notion:signe', 'Quel est le signe pour x très grand ?'),)}),
            ('-inf', {}), ('pas de limite', {}), ('1/2', {}), ('ln(2)', {}),
            ('ln(2)', {'tolerance': '0,01'}), ('0', {'pieges': (Trap('+inf', 'notion:essai', None), Trap('pas de limite', 'notion:absence', None))})):
        samples.append(('expression', reponse, {'forme': grading.LIMITE, **fields}, _LIMITS))
    for reponse in ('R \\ {2}', 'R*', '[0 ; +inf[', ']-inf ; 0[ U ]0 ; 2[ U ]2 ; +inf['):
        samples.append(('ensemble', reponse, {}, _WITHOUT))
    for reponse, forme in (('(x^2 + 2x)e^x', None), ('ln(x) + 1', None), ('2e^(2x)', None), ('1/x', None), ('2x/(x^2+1)', None),
                           ('-1/x^2', None), ('(1 - ln(x))/x^2', None),
                           ('6x(x-1)', None), ('6x^2 - 6x', 'reduite'), ('6x(x-1)', 'factorisee'), ('1/(2racine(x))', None)):
        samples.append(('expression', reponse, {'forme': forme}, _DERIVATIVES))
    output_trap = Trap('[10, 11]', 'info:borne_exclue', 'Que vaut la borne de droite ?')
    for shown, typed in _OUTPUTS:
        samples.append(('texte', '', {'forme': grading.SORTIE, 'strict': True, 'affiche': f'print({shown!r})', 'acceptees': (shown,),
                                      'pieges': (output_trap,) if shown == '[10, 12]' else ()}, typed))
    for lines, others, traps in _CODE_LINES:
        samples.append(('ordre', '', {'forme': grading.CODE, 'choix': tuple(Choice(line, True) for line in lines),
                                      'acceptees': others, 'pieges': traps}, ()))
    samples.append(('code', '', {'programme': example_programmes()['total']}, ('print(1)', '___')))
    return [(_sample(number, kind, reponse, **fields), typed)
            for number, (kind, reponse, fields, typed) in enumerate(samples, 1)]


# --- Synthetic inputs --------------------------------------------------------------------------------

class Inputs:
    """Ordered (label, raw) pairs without duplicate raw values (the first label wins)."""

    def __init__(self) -> None:
        self.pairs: list[tuple[str, Raw]] = []
        self._seen: set[str] = set()

    def add(self, label: str, raw: Raw) -> None:
        if isinstance(raw, tuple):
            raw = list(raw)
        marker = json.dumps(raw, ensure_ascii=False)
        if marker in self._seen:
            return
        self._seen.add(marker)
        self.pairs.append((label, raw))

    def add_text(self, label: str, raw: str | None) -> None:
        if raw is not None:
            self.add(label, raw)


def _dec(value: Fraction, sep: str = ',') -> str | None:
    parts = mp.decimal_parts(value)
    if parts is None:
        return None
    sign, whole, decimals = parts
    return sign + whole + (sep + decimals if decimals else '')


def _grouped(value: Fraction, space: str, sep: str = ',') -> str | None:
    text = _dec(value, sep)
    if text is None:
        return None
    sign = '-' if text.startswith('-') else ''
    body = text.lstrip('-')
    whole, _, decimals = body.partition(sep)
    head = len(whole) % 3 or 3
    groups = [whole[:head]] + [whole[k:k + 3] for k in range(head, len(whole), 3)]
    return sign + space.join(groups) + (sep + decimals if decimals else '')


def _safe(reader, *args, **kwargs):
    try:
        return reader(*args, **kwargs)
    except (mp.ParseError, ValueError, ZeroDivisionError):
        return None


def _frac_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f'{value.numerator}/{value.denominator}'


def _plain(value: Fraction | float) -> str:
    """A value typed in a set: a decimal with a point, 'p/q', or the float repr."""
    if isinstance(value, Fraction):
        return _dec(value, '.') or _frac_text(value)
    return repr(value)


GENERIC_UNREADABLE = ('abc', '1,2.3', '1..2', '12 34 5', '1e3', 'deux', '(3)', '|9|', '≤ 9', '٣', '９',
                      '--5', '+-3', '0x10', ', 5', '5,', '.5', '5.', '2^3', '√2', '9²', '3 ! ', '€5',
                      'un​deux', '\t\n', '3/4', '4*10^-3', '4 × 10^-3', '4e-3', '-1,5 x 10^(2)', 'LN(5)')
GENERIC_EMPTY = ('', '   ', ' ', '　', '\x85', '﻿', '​')


def common_inputs(inputs: Inputs) -> None:
    for text in GENERIC_EMPTY:
        inputs.add('vide', text)
    inputs.add('ne_sait_pas', None)
    inputs.add('indice_negatif', [-1])
    inputs.add('liste_vide', [])
    inputs.add('nombre_brut', 7)
    inputs.add('decimal_brut', [0.5])
    inputs.add('booleen', [True])


def nombre_inputs(part: Part, inputs: Inputs) -> None:
    unite = part.unite
    key = _safe(mp.parse_number, part.reponse or '', unite=unite)
    tol = _safe(mp.parse_number, part.tolerance or '0')
    tol = abs(tol) if tol is not None else Fraction(0)
    text = part.reponse or ''
    if key is not None:
        for sep, label in ((',', 'virgule'), ('.', 'point')):
            inputs.add_text(label, _dec(key, sep))
        inputs.add('espaces', f'  {text}  ')
        inputs.add('tabulation', '\t' + text)
        if abs(key) >= 1000:
            for label, space in (('espace', ' '), ('espace_fine', ' '), ('insecable', ' '),
                                 ('fine', ' '), ('ideographique', '　')):
                inputs.add_text(f'milliers_{label}', _grouped(key, space))
                inputs.add_text(f'milliers_{label}_point', _grouped(key, space, '.'))
            digits = (_dec(abs(key), ',') or '').split(',')[0]
            inputs.add('milliers_mal_groupes', digits[:-2] + ' ' + digits[-2:])
        if key < 0:
            inputs.add_text('moins_unicode', '−' + (_dec(-key) or ''))
            inputs.add_text('tiret_demi_cadratin', '–' + (_dec(-key) or ''))
            inputs.add_text('moins_espace', '- ' + (_dec(-key) or ''))
        else:
            inputs.add('moins_unicode', '−' + text)
            inputs.add('plus', '+' + text)
            inputs.add('plus_espace', '+ ' + text)
        inputs.add_text('oppose', _dec(-key))
        if key.denominator != 1:
            inputs.add('fraction', _frac_text(key))
        else:
            inputs.add('fraction', f'{key.numerator * 4}/4')
        for label, value in (('plus_un', key + 1), ('moins_un', key - 1), ('fois_dix', key * 10),
                             ('sur_dix', key / 10), ('fois_cent', key * 100), ('sur_cent', key / 100),
                             ('sur_mille', key / 1000)):
            inputs.add_text(label, _dec(value) or _frac_text(value))
        if tol:
            for label, value in (('tolerance_haute', key + tol), ('tolerance_basse', key - tol),
                                 ('demi_tolerance', key + tol / 2), ('hors_tolerance', key + 2 * tol),
                                 ('juste_hors_tolerance', key + tol + Fraction(1, 10 ** 9))):
                inputs.add_text(label, _dec(value, ','))
        if key.denominator != 1:
            for places in (0, 1, 2, 3):
                inputs.add_text(f'arrondi_{places}', _dec(Fraction(round(key, places)), ','))
        inputs.add('pourcent_colle', text + '%')
        inputs.add('pourcent_espace', text + ' %')
        inputs.add('pourcent_insecable', text + ' %')
        if unite and unite != '%':
            inputs.add('unite', f'{text} {unite}')
        inputs.add('euro', text + ' €')
        inputs.add('euros', text + ' euros')
        if unite == '%':
            inputs.add_text('decimal_au_lieu_de_pourcent', _dec(key / 100, ','))
            inputs.add_text('decimal_au_lieu_de_pourcent_point', _dec(key / 100, '.'))
            inputs.add_text('decimal_avec_pourcent', (_dec(key / 100, ',') or '') + ' %')
    for value in GENERIC_UNREADABLE:
        inputs.add('illisible', value)
    inputs.add('trop_long', '1' * 201)
    inputs.add('tres_long_valide', '1' * 200)
    inputs.add('liste', [0])


def fraction_inputs(part: Part, inputs: Inputs) -> None:
    key = _safe(mp.parse_fraction, part.reponse or '')
    if key is not None:
        p, q = key
        value = Fraction(p, q)
        inputs.add('espaces', f' {p} / {q} ')
        inputs.add('espace_fine', f'{p} / {q}')
        inputs.add('collee', f'{p}/{q}')
        inputs.add('signe_au_denominateur', f'{-p}/-{q}' if p < 0 else f'{p}/-{q}')
        inputs.add('double_signe', f'-{abs(p)}/-{q}')
        inputs.add('moins_unicode', ('−' if p >= 0 else '') + f'{p}/{q}'.replace('-', '−'))
        inputs.add('oppose', _frac_text(-value))
        inputs.add('non_simplifiee', f'{2 * p}/{2 * q}')
        inputs.add('non_simplifiee_3', f'{3 * p}/{3 * q}')
        inputs.add('simplifiee', _frac_text(value))
        inputs.add_text('decimal_virgule', _dec(value, ','))
        inputs.add_text('decimal_point', _dec(value, '.'))
        if p != 0:
            inputs.add('inverse', _frac_text(1 / value))
        inputs.add('numerateur_plus_un', f'{p + 1}/{q}')
        inputs.add('denominateur_plus_un', f'{p}/{q + 1}')
        inputs.add('signe_division', f'{p}÷{q}')
        inputs.add('denominateur_nul', f'{p}/0')
        inputs.add('entier', str(p))
        inputs.add('parentheses', f'({p})/({q})')
        inputs.add('double_barre', f'{p}//{q}')
        inputs.add('trois_niveaux', f'{p}/{q}/2')
        inputs.add('zero_sur', f'0/{q}')
        inputs.add('insecable', f'{p} /{q}')
    for value in ('trois quarts', '3 4', '3/', '/4', '3/4%', '1 000/2', 'x/2', '0/0', '+3/+4', '- 3/4'):
        inputs.add('illisible', value)
    inputs.add('liste', [0])


def _first_free_letter(variables: tuple[str, ...]) -> str:
    for letter in 'yzwtqkn':
        if letter not in variables:
            return letter
    return 'g'


def expression_inputs(part: Part, inputs: Inputs) -> None:
    text = part.reponse or ''
    variables = tuple(part.variables) or ('x',)
    v = variables[0]
    inputs.add('sans_espaces', text.replace(' ', ''))
    inputs.add('parentheses', f'({text})')
    inputs.add('plus_zero', f'{text} + 0')
    inputs.add('zero_plus', f'0 + {text}')
    inputs.add('fois_un', f'1*({text})')
    inputs.add('produit_par_un', f'({text})*1')
    inputs.add('double_moitie', f'2*({text})/2')
    inputs.add('oppose', f'-({text})')
    inputs.add('double_oppose', f'-(-({text}))')
    inputs.add('plus_un', f'{text} + 1')
    inputs.add('fois_deux', f'2({text})')
    inputs.add('carre', f'({text})^2')
    inputs.add('decimal', f'{text} + 0.0')
    inputs.add('decimal_virgule', f'{text} + 0,5 - 0,5')
    inputs.add('demi_decimal', f'0.5*(2*({text}))')
    explicit = re.sub(r'(\d)([A-Za-z(])', r'\1*\2', text)
    inputs.add('etoile', explicit)
    inputs.add('croix', explicit.replace('*', '×'))
    inputs.add('point_median', explicit.replace('*', '·'))
    inputs.add('operateur_point', explicit.replace('*', '⋅'))
    inputs.add('puissance_etoiles', text.replace('^', '**'))
    inputs.add('moins_unicode', text.replace('-', '−'))
    inputs.add('exposant_unicode', text.replace('^2', '²').replace('^3', '³'))
    inputs.add('variable_inconnue', f'{text} + {_first_free_letter(variables)}')
    inputs.add('nombre_apres_variable', f'{v}2')
    inputs.add('incomplet', f'{text} +')
    inputs.add('parenthese_ouverte', f'({text}')
    inputs.add('parenthese_fermee', f'{text})')
    if len(variables) >= 2:
        w = variables[1]
        swapped = text.translate(str.maketrans({v: w, w: v}))
        inputs.add('variables_echangees', swapped)
    for label, value in (
            ('sinus', f'sin({v})'), ('log', f'log({v})'), ('racine_sans_parentheses', f'sqrt {v}'),
            ('pi_colle', f'pi{v}'), ('egalite', f'{text} = 0'), ('inegalite', f'{v} <= 2'), ('crochets', f'[{v}]'),
            ('point_virgule', '2;3'), ('pourcent', '50%'), ('espace_nombres', '2 3'), ('milliers', '1 000' + v),
            ('double_point', '2..3'), ('racine_signe', f'√({v})'), ('racine_signe_nue', f'√{v}'),
            ('valeur_absolue', f'abs({v} - 1)'), ('exponentielle', f'exp({v})'), ('logarithme', f'ln({v})'),
            ('e_puissance', f'e^{v}'), ('pi_fois', f'pi*{v}'), ('division_nulle', f'{v}/0'), ('un_sur_zero', '1/0'),
            ('puissance_100', f'{v}^100'), ('racine_puissance', '2^(1/2)'), ('inverse', f'{v}^-1'),
            ('racine_du_carre', f'({v}^2)^0.5'), ('zero_inverse', '0^-1'), ('imbrique', '(' * 33 + v + ')' * 33),
            ('trop_long', '+'.join([v] * 101)), ('long_valide', '+'.join([v] * 100)),
            ('produit_implicite', v * 5), ('factorielle', '3!'), ('barres', f'|{v}|'), ('exposant_carre', f'{v}²'),
            ('racine_cubique_negative', '(-8)^(1/3)'), ('tres_grand', '9^9^9'), ('grand_exact', '2^64 * 2^64'),
            ('vide_parentheses', '()'), ('fonction_vide', 'sqrt()'), ('racine_colle', f'sqrt{v}'),
            ('virgule_seule', f'{v},'), ('point_seul', f'.{v}'), ('operateur_double', f'{v} ** * 2'),
            ('constante_e', f'2e{v}'), ('Ln', f'Ln({v})'), ('arcsin', f'arcsin({v})'), ('cosh', 'cosh(1)'),
            ('inf', 'inf'), ('union', 'U'), ('racine_negatif', 'sqrt(-1)'), ('ln_zero', 'ln(0)'),
            ('exp_grand', 'exp(1000)'), ('puissance_neg_fraction', '(-2)^0.5'), ('puissance_grande_neg', '(-10)^400.5'),
            ('zero_puissance_zero', '0^0'), ('division_par_zero_exacte', '1/(1-1)'), ('liste', [0])):
        inputs.add(label, value)


def _set_variants(solution: mp.SolutionSet) -> Iterator[tuple[str, str]]:
    intervals = solution.intervals
    points = [interval.lo for interval in intervals if interval.lo == interval.hi]
    ranges = [interval for interval in intervals if interval.lo != interval.hi]

    def bound(value: Fraction | float) -> str:
        if isinstance(value, float) and math.isinf(value):
            return '-inf' if value < 0 else '+inf'
        return _plain(value)

    def piece(interval: mp.Interval, flip_lo: bool = False, flip_hi: bool = False) -> str:
        lo_closed = interval.lo_closed != flip_lo
        hi_closed = interval.hi_closed != flip_hi
        return (('[' if lo_closed else ']') + bound(interval.lo) + ' ; ' + bound(interval.hi)
                + (']' if hi_closed else '['))

    if not intervals:
        yield 'reecrit', '{}'
        return
    if not ranges:
        yield 'reecrit', '{' + ' ; '.join(_plain(value) for value in points) + '}'
        yield 'ordre_inverse', '{' + ' ; '.join(_plain(value) for value in reversed(points)) + '}'
        yield 'doublon', '{' + ' ; '.join(_plain(value) for value in points + points[:1]) + '}'
        yield 'reunion_de_singletons', ' U '.join('{' + _plain(value) + '}' for value in points)
        yield 'fractions', '{' + ' ; '.join(_frac_text(value) if isinstance(value, Fraction) else repr(value)
                                           for value in points) + '}'
        yield 'virgule_decimale', '{' + ' ; '.join((_dec(value, ',') or _plain(value))
                                                   if isinstance(value, Fraction) else repr(value)
                                                   for value in points) + '}'
        if len(points) == 1:
            yield 'x_egal', 'x = ' + _plain(points[0])
        else:
            yield 'element_manquant', '{' + ' ; '.join(_plain(value) for value in points[:-1]) + '}'
            yield 'x_egal_plusieurs', 'x = ' + ' ; '.join(_plain(value) for value in points)
        yield 'element_en_plus', '{' + ' ; '.join(_plain(value) for value in points) + ' ; 1000}'
        yield 'intervalle_au_lieu_de_points', ('[' + _plain(points[0]) + ' ; ' + _plain(points[-1]) + ']'
                                               if len(points) > 1 else '[' + _plain(points[0]) + ' ; 1000]')
        return
    texts = [piece(interval) for interval in ranges] + (['{' + ' ; '.join(_plain(v) for v in points) + '}']
                                                        if points else [])
    yield 'reecrit', ' U '.join(texts)
    yield 'ordre_inverse', ' U '.join(reversed(texts))
    first = ranges[0]
    yield 'crochet_gauche_inverse', ' U '.join([piece(first, flip_lo=True)] + texts[1:])
    yield 'crochet_droit_inverse', ' U '.join([piece(first, flip_hi=True)] + texts[1:])
    yield 'crochets_inverses', ' U '.join([piece(first, True, True)] + texts[1:])
    lo, hi = first.lo, first.hi
    if not (isinstance(lo, float) or isinstance(hi, float)):
        middle = (lo + hi) / 2
        split = (('[' if first.lo_closed else ']') + _plain(lo) + ' ; ' + _plain(middle) + '] U ['
                 + _plain(middle) + ' ; ' + _plain(hi) + (']' if first.hi_closed else '['))
        yield 'decoupe', ' U '.join([split] + texts[1:])
        yield 'decoupe_trou', ' U '.join([split.replace('] U [', '[ U ]', 1)] + texts[1:])
        yield 'bornes_fractions', ' U '.join([piece(first).replace(_plain(lo), _frac_text(lo), 1)
                                              .replace(_plain(hi), _frac_text(hi), 1)] + texts[1:])
    yield 'avec_point_en_plus', ' U '.join(texts + ['{1000}'])
    yield 'infini_ferme', ' U '.join(texts).replace(']-inf', '[-inf').replace('+inf[', '+inf]')


def label_inputs(part: Part, inputs: Inputs) -> None:
    """The numbers of the lines chosen (forme = 'numeros'), written in every way a student types them, and some he should not."""
    labels = re.findall('[0-9]+', part.reponse or '')
    for name, separator in (('point_virgule', ' ; '), ('virgule', ','), ('virgule_espace', ', '), ('espace', ' '), ('et', ' et '),
                            ('et_majuscule', ' ET '), ('tiret', '-'), ('point', '.'), ('insecable', '\u00a0;\u202f'), ('colle', ''),
                            ('ou', ' ou '), ('plus', ' + '), ('barre', '/')):
        inputs.add(name, separator.join(labels))
    inputs.add('accolades', '{' + ' ; '.join(labels) + '}')
    inputs.add('accolades_virgule', '{' + ','.join(labels) + '}')
    inputs.add('desordre', ' ; '.join(reversed(labels)))
    inputs.add('double', ' ; '.join([*labels, labels[0]]))
    inputs.add('un_de_moins', ' ; '.join(labels[1:]))
    inputs.add('un_de_plus', ' ; '.join([*labels, str(int(labels[-1]) + 1)]))
    inputs.add('separateur_final', ';'.join(labels) + ' ;')
    inputs.add('liste_puces', '1. ' + ' '.join(labels))
    for name, value in (('accolade_ouverte', '{1 ; 2'), ('accolades_vides', '{}'), ('intervalle', '[1 ; 4]'), ('mot', 'aucune'),
                        ('phrases', 'phrases 1 et 2'), ('cent', '1 ; 100'), ('dix', '10'), ('zero', '0'), ('chiffre_arabe', '\u0661'),
                        ('liste', [0]), ('et_seul', 'et'), ('longue', '1 ; ' * 100)):
        inputs.add(name, value)


def ensemble_inputs(part: Part, inputs: Inputs) -> None:
    if part.forme == grading.NUMEROS:
        return label_inputs(part, inputs)
    text = part.reponse or ''
    inputs.add('sans_espaces', text.replace(' ', ''))
    inputs.add('espaces', f'  {text}  ')
    inputs.add('u_minuscule', text.replace('U', 'u'))
    inputs.add('union_unicode', text.replace('U', '∪'))
    inputs.add('infini_unicode', text.replace('inf', '∞'))
    inputs.add('moins_unicode', text.replace('-', '−'))
    inputs.add('decimal_virgule', text.replace('.', ','))
    solution = _safe(mp.parse_set, text)
    if solution is not None:
        for label, value in _set_variants(solution):
            inputs.add(label, value)
    for label, value in (
            ('vide_unicode', '∅'), ('vide', 'vide'), ('reels', 'R'), ('reels_unicode', 'ℝ'),
            ('accolades_vides', '{}'), ('reels_intervalle', ']-inf ; +inf['), ('reels_unicode_infini', ']-∞ ; +∞['),
            ('infini_ferme', '[-inf ; 2]'), ('desordre', '[3 ; 1]'), ('accolade_ouverte', '{1 ; 2'),
            ('sans_separateur', '{1 2}'), ('lettre', '{y}'), ('division_nulle', '{1/0}'), ('infini_element', '{inf}'),
            ('deux_morceaux_sans_union', '{1 ; 2} {3}'), ('virgule', '[1 , 2]'), ('x_egal_intervalle', 'x = [1 ; 2]'),
            ('x_egal_accolades', 'x = {1 ; 2}'), ('x_egal_deux', 'x = 1 ; 2'), ('racine', '{sqrt(2)}'),
            ('constante_e', '{e}'), ('logarithme', '[ln(2) ; 1]'), ('union_finale', '[1 ; 2] U'), ('union_seule', 'U'),
            ('reels_union', 'R U {1}'), ('point_ouvert', ']1 ; 1['), ('point_ferme', '[1 ; 1]'),
            ('fusion', '[1 ; 2] U [2 ; 3]'), ('fusion_ouverte', '[1 ; 2[ U ]2 ; 3]'), ('inclus', '[1 ; 5] U {2}'),
            ('decimal_point', '{0.5 ; 1.25}'), ('decimal_fraction', '{1/2 ; 5/4}'), ('egal_seul', 'x ='),
            ('lettre_egal', 'y = 3'), ('e_egal', 'e = 2'), ('parentheses', '(1 ; 2)'), ('borne_manquante', '[1 ; ]'),
            ('separateur_manquant', '[1 2]'), ('fermeture_manquante', '[1 ; 2'), ('incomplet', '['),
            ('mot', 'aucune'), ('vide_majuscule', 'Vide'), ('plus_infini', '[2 ; inf['), ('produit', '{2 3}'),
            ('calcul', '{2*3 ; 10/4}'), ('puissance', '{2^10}'), ('grand', '{10^60*10^60*10^60*10^60*10^60*10^60}'), ('racine_negative', '{sqrt(-1)}'),
            ('liste', [0])):
        inputs.add(label, value)


def _fullwidth(text: str) -> str:
    return ''.join(chr(ord(char) + 0xFEE0) if '!' <= char <= '~' else char for char in text)


def _strip_accents(text: str) -> str:
    return ''.join(char for char in unicodedata.normalize('NFKD', text) if not unicodedata.combining(char))


def texte_inputs(part: Part, inputs: Inputs) -> None:
    for accepted in part.acceptees:
        inputs.add('acceptee', accepted)
    if not part.acceptees:
        inputs.add('mot', 'reponse')
        return
    text = part.acceptees[0]
    for label, value in (
            ('majuscules', text.upper()), ('minuscules', text.lower()), ('titre', text.title()),
            ('espaces', f'  {text}  '), ('point_final', text + '.'), ('sans_accents', _strip_accents(text)),
            ('nfd', unicodedata.normalize('NFD', text)), ('nfc', unicodedata.normalize('NFC', text)),
            ('espaces_internes', text.replace(' ', '  ')), ('sans_espaces', text.replace(' ', '')),
            ('ligature_oe', text.replace('oe', 'œ')), ('eszett', text.replace('ss', 'ß')),
            ('pleine_chasse', _fullwidth(text)), ('bom', '﻿' + text), ('nel', text + '\x85'),
            ('insecable', ' ' + text + ' '), ('tirets', text.replace(' ', '-')),
            ('accents_ajoutes', text.replace('e', 'é')), ('apostrophe_typo', text.replace("'", '’')),
            ('guillemets', f'« {text} »'), ('tabulations', '\t' + text + '\n'),
            ('mauvais', 'xyz'), ('chiffre', '42'), ('trop_long', 'a' * 201), ('long_avec_espaces', ' ' * 300 + text),
            ('emoji', text + ' \U0001F600'), ('grec', 'ΣΑΣ'), ('cyrillique', 'Привет'), ('liste', [0])):
        inputs.add(label, value)


def choice_inputs(part: Part, inputs: Inputs) -> None:
    count = len(part.choix)
    if part.type == 'qcm':
        for index in range(count):
            inputs.add(f'option_{index}', [index])
        if count >= 2:
            inputs.add('deux_options', [0, 1])
        inputs.add('doublon', [0, 0])
    else:
        expected = [index for index, choice in enumerate(part.choix) if choice.correct]
        if count <= 7:
            for mask in range(1, 1 << count):
                inputs.add('combinaison', [index for index in range(count) if mask >> index & 1])
        else:
            for index in range(count):
                inputs.add('option', [index])
            inputs.add('toutes', list(range(count)))
        inputs.add('attendues', expected)
        inputs.add('attendues_desordre', list(reversed(expected)))
        inputs.add('attendues_doublon', expected + expected[:1])
        inputs.add('attendues_plus_une', expected + [index for index in range(count) if index not in expected][:1])
    inputs.add('option_inconnue', [count])
    inputs.add('texte', 'A')
    inputs.add('texte_chiffre', '0')


def order_inputs(part: Part, inputs: Inputs) -> None:
    count = len(part.choix)
    right = list(range(count))
    orders = itertools.permutations(right) if count <= 4 else (
        right[:i] + [right[j]] + right[i + 1:j] + [right[i]] + right[j + 1:] for i in range(count) for j in range(i + 1, count))
    for order in orders:
        inputs.add('ordre', list(order))
    for index in range(1, count):
        inputs.add('decale', right[index:] + right[:index])
        inputs.add('voisins', right[:index - 1] + [index, index - 1] + right[index + 1:])
    inputs.add('inverse', right[::-1])
    inputs.add('depart', list(grading.start_order(count, 'golden')))
    inputs.add('element_manquant', right[:-1])
    inputs.add('element_en_double', right + right[:1])
    inputs.add('element_repete', right[:-1] + right[:1])
    inputs.add('element_inconnu', right[:-1] + [count])
    inputs.add('texte', ' ; '.join(str(index) for index in right))


def object_inputs(part: Part, inputs: Inputs) -> None:
    """A vector, a matrix or a line: the key written in other ways, and near misses."""
    text = part.reponse or ''
    inputs.add('sans_espaces', text.replace(' ', ''))
    inputs.add('espaces_insecables', text.replace(' ', '\u202f'))
    inputs.add('parentheses', f'({text})')
    inputs.add('crochets', f'[{text}]')
    inputs.add('virgules', text.replace(' ;', ','))
    inputs.add('points', text.replace(',', '.'))
    inputs.add('nommee', f'u = {text}')
    inputs.add('double_nom', f'd : {text}')
    inputs.add('oppose', text.replace('-', '+') if '-' in text else text.replace('(', '(-', 1))
    inputs.add('moins_unicode', text.replace('-', '−'))
    inputs.add('sans_dernier', text.rpartition(';')[0])
    inputs.add('un_de_plus', f'{text} ; 1')
    inputs.add('une_ligne_de_plus', f'{text} | 1')
    inputs.add('ouverte', f'({text}')
    inputs.add('fermee', f'{text})')
    inputs.add('trop_long', ' ; '.join(['1'] * 120))
    for value in ('sin(1) ; 2', '1/0 ; 2', '2^64 ; 1', '50% ; 1', 'é ; 1', '|1| ; 2', '1e3 ; 2', '😀', 'x = 1', '9^9^9 ; 1'):
        inputs.add('autre', value)
    inputs.add('liste', [0])


def other_inputs(part: Part, inputs: Inputs) -> None:
    inputs.add('texte', 'Ma réponse rédigée.')
    inputs.add('code', 'print(1)')
    inputs.add('liste', [0])


INPUT_BUILDERS = {
    'nombre': nombre_inputs, 'fraction': fraction_inputs, 'expression': expression_inputs,
    'ensemble': ensemble_inputs, 'texte': texte_inputs, 'qcm': choice_inputs, 'qcm_multi': choice_inputs,
    'ordre': order_inputs, 'vecteur': object_inputs, 'matrice': object_inputs, 'droite': object_inputs,
    'code': other_inputs, 'ouverte': other_inputs,
}


def trap_edges(part: Part, trap: Trap) -> list[tuple[str, Fraction]]:
    """The two ends of a piege's own tolerance, and just outside."""
    if trap.tolerance is None or part.type != 'nombre':
        return []
    value, reach = _safe(mp.parse_number, trap.reponse, unite=part.unite), _safe(mp.parse_number, trap.tolerance)
    if value is None or reach is None:
        return []
    near = Fraction(1, 10 ** 9)
    return [('haut', value + reach), ('bas', value - reach), ('hors_haut', value + reach + near),
            ('hors_bas', value - reach - near)]


def part_inputs(part: Part, typed: Iterable[str] = ()) -> list[tuple[str, Raw]]:
    inputs = Inputs()
    for raw in typed:
        inputs.add('essai', raw)
    key = grading.key_answer(part)
    if key is not None:
        inputs.add('cle', key)
    for index, trap in enumerate(part.pieges, 1):
        inputs.add(f'piege_{index}', trap.reponse)
        for name, value in trap_edges(part, trap):
            inputs.add_text(f'piege_{index}_{name}', _dec(value))
    INPUT_BUILDERS[part.type](part, inputs)
    common_inputs(inputs)
    return inputs.pairs


# --- Python verdicts ---------------------------------------------------------------------------------

def preview_of(part: Part, raw: Raw) -> dict[str, str] | None:
    if part.type not in grading.MATH_TYPES or not isinstance(raw, str):
        return None
    try:
        result = grading.preview(part, raw)
    except mp.ParseError as exc:
        return {'error': exc.message_fr}
    except Exception as exc:                  # noqa: BLE001 (recorded, never expected)
        return {'exception': type(exc).__name__}
    return {'latex': result.latex, 'note': result.note}


def item_answer_sets(item: Item) -> list[tuple[str, dict[str, Raw]]]:
    keys = {part.id: grading.key_answer(part) for part in item.parts}
    keys = {part_id: (list(value) if isinstance(value, tuple) else value) for part_id, value in keys.items()}
    sets: list[tuple[str, dict[str, Raw]]] = [
        ('cles', dict(keys)),
        ('aucune_reponse', {}),
        ('ne_sait_pas', {part.id: None for part in item.parts}),
        ('textes_vides', {part.id: '' for part in item.parts}),
        ('partie_inconnue', {**keys, 'zz': '1'}),
        ('illisibles', {part.id: '???' for part in item.parts}),
        ('listes', {part.id: [0] for part in item.parts}),
    ]
    first = item.parts[0]
    wrong: Raw = first.pieges[0].reponse if first.pieges else ('9999' if first.type != 'texte' else 'xyz')
    if first.type in grading.CHOICE_TYPES:
        wrong = [index for index, choice in enumerate(first.choix) if not choice.correct][:1] or [len(first.choix)]
    if first.type == grading.ORDER_TYPE:
        wrong = list(range(len(first.choix)))[::-1]
        sets.append(('elements_echanges', {**keys, first.id: [1, 0, *range(2, len(first.choix))]}))
    sets.append(('premiere_fausse', {**keys, first.id: wrong}))
    if len(item.parts) > 1:
        sets.append(('premiere_seule', {first.id: keys[first.id]}))
        sets.append(('derniere_vide', {**keys, item.parts[-1].id: ''}))
        sets.append(('melange', {part.id: (keys[part.id] if index % 2 == 0 else None)
                                 for index, part in enumerate(item.parts)}))
    return sets


def golden_group(items: list[Item], stats: Counter, typed: Mapping[str, tuple[str, ...]] | None = None) -> dict[str, Any]:
    questions: list[dict[str, Any]] = []
    part_cases: list[dict[str, Any]] = []
    item_cases: list[dict[str, Any]] = []
    keys: list[dict[str, Any]] = []
    orders: list[dict[str, Any]] = []
    for item in items:
        questions.append(item_to_json(item))
        for part in item.parts:
            seed = grading.part_seed(item.id, part.id)
            for label, raw in part_inputs(part, (typed or {}).get(item.id, ())):
                result = grading.grade_part(part, raw, seed=seed)
                case: dict[str, Any] = {'q': item.id, 'p': part.id, 'label': label, 'raw': raw, 'seed': seed,
                                        'result': asdict(result)}
                view = preview_of(part, raw)
                if view is not None:
                    case['preview'] = view
                part_cases.append(case)
                stats[f'type:{part.type}'] += 1
                stats[f'status:{result.status}'] += 1
            if part.type == 'expression':
                for label, raw in part_inputs(part)[:6]:
                    other_seed = 'autre-graine|' + item.id
                    result = grading.grade_part(part, raw, seed=other_seed)
                    part_cases.append({'q': item.id, 'p': part.id, 'label': 'graine:' + label, 'raw': raw,
                                       'seed': other_seed, 'result': asdict(result)})
                    stats['type:expression'] += 1
                    stats[f'status:{result.status}'] += 1
            if part.type != 'ouverte':
                keys.append({'q': item.id, 'p': part.id, 'key_text': grading.key_text(part)})
            if part.choix:
                for seed_text in (f'golden|{item.id}', f'tentative-2|{item.id}', item.id + part.id):
                    orders.append({'n': len(part.choix), 'seed': seed_text,
                                   'order': list(grading.choice_order(len(part.choix), seed_text)),
                                   'start': list(grading.start_order(len(part.choix), seed_text))})
        for label, answers in item_answer_sets(item):
            result = grading.grade(item, answers)
            item_cases.append({'q': item.id, 'label': label, 'answers': answers, 'result': asdict(result),
                               'incomplete': list(grading.incomplete_parts(item, result))})
            stats['item_cases'] += 1
        stats['items'] += 1
        stats['parts'] += len(item.parts)
        stats[f'usage:{item.usage}'] += 1
    return {'questions': questions, 'part_cases': part_cases, 'item_cases': item_cases, 'keys': keys,
            'orders': orders}


# --- rng.json ------------------------------------------------------------------------------------------

RNG_STRING_SEEDS = ('', 'a', 'MATH-101.C1.E01', 'MATH-101.C3.E01/1', 'MATH-101.C4.Q12', 'golden|DIAG-MATH.Q14',
                    'é€\U0001F600', 'x' * 300, 'autre-graine|MATH-101.C3.Q05/2')
RNG_INT_SEEDS = (0, 1, 2, 5489, 2 ** 32 - 1, 2 ** 32, 2 ** 32 + 5, 2 ** 64 - 1, 2 ** 64, 2 ** 255 + 12345,
                 2 ** 256 - 1, -7, 10 ** 100)


def rng_script(rng: random.Random) -> dict[str, Any]:
    out: dict[str, Any] = {'random': [rng.random() for _ in range(5)]}
    out['getrandbits'] = [[k, rng.getrandbits(k)] for k in (1, 2, 5, 17, 31, 32)]
    out['randbelow'] = [[n, rng._randbelow(n)] for n in (1, 2, 3, 5, 7, 18, 100, 1000, 2 ** 31 - 1)]   # noqa: SLF001
    order = list(range(10))
    rng.shuffle(order)
    out['shuffle'] = order
    out['choice'] = [rng.choice((1, -1)) for _ in range(6)]
    out['uniform'] = [rng.uniform(0.5, 3.0) for _ in range(4)]
    out['numerators'] = [rng.choice(mp.EXACT_NUMERATORS) for _ in range(6)]
    out['denominators'] = [rng.choice(mp.EXACT_DENOMINATORS) for _ in range(6)]
    out['after_10000'] = [rng.random() for _ in range(10000)][-3:]
    return out


def golden_rng() -> dict[str, Any]:
    string_cases = []
    for seed in RNG_STRING_SEEDS:
        digest = hashlib.sha256(seed.encode('utf-8')).hexdigest()
        string_cases.append({'seed': seed, 'sha256': digest, 'script': rng_script(mp.seeded_rng(seed)),
                             'choice_order': {str(n): list(grading.choice_order(n, seed)) for n in (0, 1, 2, 3, 4, 5, 8)}})
    int_cases = [{'seed': str(seed), 'script': rng_script(random.Random(seed))} for seed in RNG_INT_SEEDS]
    return {'strings': string_cases, 'ints': int_cases}


# --- unicode.json and the Unicode table of the port -----------------------------------------------------

def _shown_class(cp: int) -> str:
    char = chr(cp)
    return str(int(char.isprintable()) + 2 * int(char.isspace()))


def golden_unicode() -> dict[str, Any]:
    fold_blocks = []
    class_blocks = []
    for start in range(0, MAX_CODE_POINT, UNICODE_BLOCK):
        points = range(start, start + UNICODE_BLOCK)
        folded = ','.join(grading.fold(chr(cp)) for cp in points)
        fold_blocks.append(hashlib.sha256(folded.encode('utf-8')).hexdigest())
        classes = ''.join(_shown_class(cp) for cp in points)
        class_blocks.append(hashlib.sha256(classes.encode('ascii')).hexdigest())
    rng = random.Random(20261216)
    pools = [range(0x20, 0x250), range(0x370, 0x530), range(0x1E00, 0x2000), range(0x2000, 0x2100),
             range(0x300, 0x370), range(0xFB00, 0xFB07), range(0xFF00, 0xFF60), range(0xAC00, 0xAC40),
             range(0x1D400, 0x1D500)]
    assigned = [cp for pool in pools for cp in pool if unicodedata.category(chr(cp)) != 'Cn']
    strings = []
    for _ in range(3000):
        length = rng.randrange(0, 12)
        chars = []
        for _ in range(length):
            roll = rng.random()
            if roll < 0.1:
                chars.append(rng.choice(' \t\n   　\x85﻿​'))
            else:
                chars.append(chr(rng.choice(assigned)))
        text = ''.join(chars)
        strings.append({'s': text, 'fold': grading.fold(text), 'strip': text.strip(),
                        'strict': unicodedata.normalize('NFC', text.strip()), 'len': len(text)})
    return {'unicode_version': unicodedata.unidata_version, 'block': UNICODE_BLOCK, 'fold_blocks': fold_blocks,
            'class_blocks': class_blocks, 'strings': strings}


def _b36(value: int) -> str:
    digits = '0123456789abcdefghijklmnopqrstuvwxyz'
    sign = '-' if value < 0 else ''
    value = abs(value)
    out = ''
    while True:
        out = digits[value % 36] + out
        value //= 36
        if value == 0:
            return sign + out


def _hangul_fold(cp: int) -> str:
    index = cp - 0xAC00
    lead, vowel, tail = 0x1100 + index // 588, 0x1161 + (index % 588) // 28, 0x11A7 + index % 28
    return chr(lead) + chr(vowel) + (chr(tail) if tail != 0x11A7 else '')


def fold_segments() -> str:
    """fold() of every code point, run-length encoded (see app/src/engine/grading/unicode.ts)."""
    classes: list[tuple] = []
    for cp in range(MAX_CODE_POINT):
        if 0xD800 <= cp <= 0xDFFF:
            classes.append(('x',))
            continue
        folded = grading.fold(chr(cp))
        if 0xAC00 <= cp <= 0xD7A3 and folded == _hangul_fold(cp):
            classes.append(('h',))
        elif folded == chr(cp):
            classes.append(('i',))
        elif folded == '':
            classes.append(('x',))
        elif len(folded) == 1:
            classes.append(('d', ord(folded) - cp))
        else:
            classes.append(('m', folded))
    targets = [cp + kind[1] if kind[0] == 'd' else None for cp, kind in enumerate(classes)]
    fields: list[str] = []
    cp = 0
    while cp < MAX_CODE_POINT:
        kind = classes[cp]
        if kind[0] == 'm':
            fields.append('m' + '.'.join(_b36(ord(char)) for char in kind[1]))
            cp += 1
            continue
        length = 1
        while cp + length < MAX_CODE_POINT and classes[cp + length] == kind:
            length += 1
        if kind[0] == 'd':
            same_target = 1
            while cp + same_target < MAX_CODE_POINT and targets[cp + same_target] == targets[cp]:
                same_target += 1
            if same_target > length:
                fields.append(f't{_b36(same_target)}.{_b36(targets[cp])}')
                cp += same_target
                continue
            fields.append(f'd{_b36(length)}.{_b36(kind[1])}')
        else:
            fields.append(f'{kind[0]}{_b36(length)}')
        cp += length
    encoded = ','.join(fields)
    _check_fold_segments(encoded)
    return encoded


def _check_fold_segments(encoded: str) -> None:
    """Decode the table as unicode.ts does and compare with fold() on every code point."""
    position = 0
    for field in encoded.split(','):
        kind, values = field[0], field[1:].split('.')
        if kind == 'm':
            expected = ''.join(chr(int(value, 36)) for value in values)
            assert grading.fold(chr(position)) == expected, hex(position)
            position += 1
            continue
        length = int(values[0], 36)
        for cp in range(position, position + length):
            folded = '' if 0xD800 <= cp <= 0xDFFF else grading.fold(chr(cp))
            if kind == 'i':
                assert folded == chr(cp), hex(cp)
            elif kind == 'x':
                assert folded == '', hex(cp)
            elif kind == 'h':
                assert folded == _hangul_fold(cp), hex(cp)
            elif kind == 'd':
                assert folded == chr(cp + int(values[1], 36)), hex(cp)
            else:
                assert folded == chr(int(values[1], 36)), hex(cp)
        position += length
    assert position == MAX_CODE_POINT


def nonprintable_ranges() -> str:
    fields: list[str] = []
    previous_end = 0
    start: int | None = None
    for cp in range(MAX_CODE_POINT + 1):
        nonprintable = cp < MAX_CODE_POINT and not chr(cp).isprintable()
        if nonprintable and start is None:
            start = cp
        if not nonprintable and start is not None:
            fields.append(f'{_b36(start - previous_end)}.{_b36(cp - start)}')
            previous_end = cp
            start = None
    return ','.join(fields)


def write_unicode_table(path: Path) -> None:
    whitespace = [cp for cp in range(MAX_CODE_POINT) if chr(cp).isspace()]
    assert all(cp <= 0xFFFF for cp in whitespace)
    lines = [
        '// Generated by academy/tools/golden_web.py --unicode-table: do not edit by hand.',
        f'// Python {platform.python_version()}, unicodedata {unicodedata.unidata_version}. The parity tests',
        '// (unicode.json) check this table against Python on every code point.',
        '',
        f'/*! Data derived from the Unicode Character Database {unicodedata.unidata_version}. Copyright © 1991-2026 '
        'Unicode, Inc.',
        ' * Unicode License V3 (Unicode-3.0): full text in licences-polices-et-donnees.txt (app/public). */',
        '',
        f"export const PY_UNICODE_VERSION = '{unicodedata.unidata_version}';",
        '',
        '/** str.isspace() code points (all in the BMP). */',
        'export const PY_WHITESPACE: readonly number[] = [' + ', '.join(f'0x{cp:04x}' for cp in whitespace) + '];',
        '',
        '/** Ranges of code points where str.isprintable() is False: "gap.length" in base 36. */',
        f"export const NONPRINTABLE_RANGES = '{nonprintable_ranges()}';",
        '',
        '/** grading.fold() of every code point, run-length encoded: i<n> identity, x<n> dropped, h<n> Hangul',
        ' * syllables (algorithmic), d<n>.<delta> code point + delta, t<n>.<target> one code point, m<cps> explicit. */',
        f"export const FOLD_SEGMENTS = '{fold_segments()}';",
        '',
    ]
    path.write_text('\n'.join(lines), encoding='utf-8')


# --- latex.json and parse.json ----------------------------------------------------------------------------

def encode_num(value: object) -> str:
    if isinstance(value, Fraction):
        return f'F:{value.numerator}/{value.denominator}'
    if isinstance(value, float):
        return 'f:' + repr(value)
    return 'other:' + type(value).__name__


LATEX_FLOATS = (0.0, -0.0, 1.0, -1.0, 0.5, 0.1, 1 / 3, 2 / 3, 1e-5, 1.5e-5, 0.0001, 0.00012345, 123456789.0,
                1234567890.0, 12345678905.0, 12345678915.0, 9999999999.5, 99999999995.0, 1e10, 1e16, 1.5e300,
                -2.5e-300, 5e-324, 1.7976931348623157e308, math.pi, math.e, math.sqrt(2), -math.sqrt(3) * 1000,
                1234.5, 0.125, 2.5, 3.5, 1e22, 123456.7890123, float('inf'), float('-inf'), 1000.0, 999999.9999)
LATEX_FRACTIONS = (Fraction(0), Fraction(1, 2), Fraction(-3, 4), Fraction(1, 3), Fraction(22, 7),
                   Fraction(1234567, 1000), Fraction(-1000000), Fraction(10 ** 25 + 1, 8), Fraction(5, 6),
                   Fraction(1, 1024), Fraction(-7, 40), Fraction(123456789, 1))


def golden_latex() -> dict[str, Any]:
    floats = [{'x': encode_num(value), 'g10': format(value, '.10g'), 'g12': format(value, '.12g'),
               'latex': mp.number_to_latex(value)} for value in LATEX_FLOATS]
    rng = random.Random(4242)
    for _ in range(400):
        value = rng.choice([rng.uniform(-1e6, 1e6), rng.uniform(-1, 1), 10 ** rng.uniform(-320, 308),
                            float(rng.randrange(-10 ** 12, 10 ** 12)), rng.randrange(1, 10 ** 6) / 8])
        floats.append({'x': encode_num(value), 'g10': format(value, '.10g'), 'g12': format(value, '.12g'),
                       'latex': mp.number_to_latex(value)})
    fractions = [{'x': encode_num(value), 'latex': mp.number_to_latex(value)} for value in LATEX_FRACTIONS]
    ratios = []
    for _ in range(600):
        numerator = rng.randrange(-10 ** rng.randrange(1, 400), 10 ** rng.randrange(1, 400))
        denominator = rng.randrange(1, 10 ** rng.randrange(1, 400))
        try:
            value: str = repr(numerator / denominator)
        except OverflowError:
            value = 'overflow'
        ratios.append({'n': str(numerator), 'd': str(denominator), 'float': value})
    for numerator, denominator in ((1, 3), (2 ** 53 + 1, 1), (2 ** 54 + 3, 2), (10 ** 400, 10 ** 399),
                                   (1, 10 ** 330), (1, 2 ** 1075), (3, 2 ** 1076), (1, 2 ** 1074), (2 ** 1024, 1),
                                   (2 ** 1024 - 2 ** 970, 1), (2 ** 1024 - 2 ** 971, 1), (-(2 ** 60 + 1), 3)):
        try:
            value = repr(numerator / denominator)
        except OverflowError:
            value = 'overflow'
        ratios.append({'n': str(numerator), 'd': str(denominator), 'float': value})
    return {'floats': floats, 'fractions': fractions, 'ratios': ratios}


PARSE_CORPUS = (
    '', ' ', '0', '-0', '007', '1,5', '1.5', '1 234,5', '1 234.5', '12 34', '1 2345', '+3', '- 3', '−3', '–3', '3%',
    '3 %', '%', '-%', '1,2.3', '3/4', '-3/4', '3/-4', '-3/-4', '3 / 4', '6/8', '3/0', '0/5', '3//4', '3/4/5', '(3)/4',
    '2x', '2 x', 'x2', 'xx', 'xxx', '2x^2 - 3x + 1', '(x+1)(x-1)', '(x+1)2', '-(x+1)', 'x^2 - (2x - 1)',
    '(x-1)(x+1)/2', '-x^2', '(-x)^2', 'x^-1', 'x^(-1)', 'x^(1/2)', 'x^0.5', 'x^2^3', '2^3^2', 'sqrt(x)', '√x',
    '√(x+1)', '√2x', 'racine(4)', 'ln(x)', 'exp(x)', 'abs(x)', 'abs(-3)', 'e', 'ex', 'xe', 'e^x', 'pi', 'pix', 'pi*x',
    '2pi', 'sin(x)', 'sinx', 'log(x)', 'Ln(2)', 'sqrt', 'sqrt(', 'sqrt()', 'sqrtx', 'x =', 'x = 2', 'x <= 2', 'x != 1',
    '2 < x < 3', 'x!', '[x]', '{x}', 'x;y', '50%', '1/0', '0^-1', '0^0', '2^64', '2^65', '9^9^9', '2^4096', '(1/3)^64',
    '10^400', '10^-400', '1.0', '2.50', 'x + 0.0', '0,5x', '1/2x', 'x/2', '(x)', '((x))', '()', ')', '(x', 'x)', '+',
    'x +', '* x', 'x ** 2', 'x² + x³', 'x × 2', 'x · 2', 'x ⋅ 2', 'x ÷ 2', '|x|', 'x ≤ 2', 'x ≥ 2', 'x ≠ 2', '3⁄4',
    '3∕4', 'ℝ', '∅', '∞', 'U', 'R', 'vide', 'inf', '[1 ; 2]', ']1 ; 2[', '[1 ; 2[ U ]2 ; 3]', '[1;2]U[2;3]', '{1 ; 2}',
    '{2 ; 1 ; 2}', '{}', ']-inf ; 2] U {5}', ']-∞ ; 2] ∪ {5}', '[-inf ; 2]', '[2 ; +inf]', '[2 ; +inf[', ']-inf ; +inf[',
    '[3 ; 1]', ']1 ; 1[', '[1 ; 1]', 'x = 3', 'x = -3', 'x = 3 ; 4', 'x = [1 ; 2]', 'x = {1 ; 2}', 'x = vide',
    '{sqrt(2)}', '{sqrt(2) ; 1.4142135623730951}', '[sqrt(2) ; 2]', '{pi}', '{e ; exp(1)}', '[ln(2) ; ln(3)]',
    '{1/0}', '{sqrt(-1)}', '{inf}', '{x}', '{1 2}', '{1 ; 2', '[1 , 2]', '{1,5}', '{0.5 ; 1/2}', '[0.5 ; 1/2]',
    '{-0}', '{2*3 ; 6}', '[1 ; 2] U', 'U [1 ; 2]', 'R U {1}', '{1} U vide', 'vide U vide', '[1 ; 3] U [2 ; 4]',
    '[1 ; 5] U {2} U ]5 ; 6]', '{1 ; 2} {3}', 'aucune', 'Vide', 'r', 'u', '(1 ; 2)', '[1 ; ]', '[ ; 2]', '[1 2]',
    '{2^10 ; 1024}', '{(-8)^(1/3)}', '{10^400 ; 1}', 'é', '😀', '​', '﻿1', '1\x85', '1' * 201, 'x' * 150,
    '(' * 33 + 'x' + ')' * 33, '(' * 32 + 'x' + ')' * 32, '-' * 40 + 'x', '+'.join(['x'] * 101), '*'.join(['2'] * 99),
    '2^2^2^2^2', 'x/(x-x)', '1/(x-x)', 'sqrt(x-5)', 'ln(x-10)', 'exp(x*1000)', '(-x)^0.5', 'abs(x)^0.5', '0.1 + 0.2',
    '3 3', '33', '3.', '.3', ',3', '3,', 'x.', '1e5', '0x1F', 'a', 'ab', 'ba', 'abc', 'a b', 'a(b+1)', '2a + 3b',
    # logarithms, exponentials, words of several letters
    'log(100)', 'log10(x)', 'log2(x)', 'log(x)^2', 'log 2', 'Log(2)', 'lg(2)', 'LOG(2)', 'xln(x)', '2xln(3)', 'xexp(x)', 'xe^x',
    'xe^(2x)', 'e^2x', 'ab^2', 'ab^2c', '-ab^2', 'eln(2)', 'xpi', 'zln(x)', 'xlnx', 'lnx', 'xsqrt(x)^2', '{log(10) ; 1}', '{ln(2)}',
    # forms: reduced sums, finished factorisations
    '3x*2x', '6x^2', 'x^2 - 2x + 6x - 12', '-12 + 4x + x^2', '9x^2 + 2*3x*2 + 4', '(3x)^2 + 1', '6x/2', '3*(-x)',
    '0x + 3', '-(2x)/3 + 1/2', 'x^2/3 - x/2', '0.5x + 0.5x', 'sqrt(2)x + 1', 'sqrt(2)x + sqrt(2)x', 'x*sqrt(x)*sqrt(x)',
    'x^-1 + 1/x', 'pi*x + 2', '2^x + 1', '2^3 + x', '3(3x^2-4x)', 'x(9x-12)', '((2x+3)-(x-1))((2x+3)+(x-1))',
    '1*(x^2-64)', '(x-8)(x+8)', '1*(x^2+10x+25)', '2(5x^2-2x)', '2(x^2-2)', '2(x^2+9)', '(4x-2)^2/4', '-(8-x)(x+8)',
    '4(x-3/2)(x+3/2)', '(x/2-1/2)(x+1)', '(x^2-1/4)*3', 'x(x^3-1)', '(x^3-x)(x+1)', '1/(x^2-1)', '(x^2-1)^2', '(x^2-1)^0.5',
    'a^2 + 2ab + b^2', 'ab + ba', '2(a^2-b^2)', 'a(b^2-4)', '(a-b)(a+b)', '3(ab+a)', '(a^2-2ab+b^2)/2', '-(-x)', '-(x+1)-1',
    # numbers followed by a unit
    '4 s', '62,16 €', '€', '5 €', '120 satellites', '3 EUR', '7 % par an', '5 ans', '5 an', '9,8 m/s', '1 200€', '12 $', '5 µs',
    # sets: decimal comma and thousands between semicolons
    '[119,5 ; 120,5]', ']2 000 ; +inf[', '[-273,15 ; +inf[', '{1 200 ; 1 500,5}', '{1,5 ; 2} U ]2 000 ; 3 000]', '{2 000}',
    '{1,5} U {2 ; 3}', '{1,5;2,5}', '[1 200 5 ; 3]', '{1 ; 12 3456}', '{1,2,3 ; 4}', '{1 000 000 ; 2}', '[2,5 ; 1 000,75[',
    # written the natural way: refused, with the way to write it
    'y = 2x + 1', 'f(x) = 2x', 'f(3)=2', 'C ( n ) = 3', 'x = 2 = 3', '-2 < x < 5', 'x > 3', '−2 ≤ x ≤ 5', 'x<1 ou x>4', 'x = 3 ou x = 5',
    '3 et 5', '{3} ou {5}', 'coule', 'LN(5)', '2LN(x)', '4*10^-3', '4 × 10^-3', '-1,5·10^(2)', '4e-3', '2 x 10^4', '1.5E3', '3 x 100', '4/1000',
)
CORPUS_VARIABLE_SETS = ((), ('x',), ('a', 'b'))
CORPUS_UNITS = (None, '%', 'EUR', 'M EUR', 's', 'ans', 'm/s', 'satellites')
EQUIVALENCE_PAIRS = (
    ('2x + 1', '1 + 2x', ('x',)), ('(x+1)^2', 'x^2 + 2x + 1', ('x',)), ('(x+1)^2', 'x^2 + 1', ('x',)),
    ('sqrt(x^2)', 'abs(x)', ('x',)), ('sqrt(x^2)', 'x', ('x',)), ('ln(x^2)', '2ln(x)', ('x',)),
    ('ln(exp(x))', 'x', ('x',)), ('exp(x)exp(x)', 'exp(2x)', ('x',)), ('x/x', '1', ('x',)), ('1/x', 'x^-1', ('x',)),
    ('(a+b)^2', 'a^2 + 2ab + b^2', ('a', 'b')), ('ab', 'ba', ('a', 'b')), ('a - b', 'b - a', ('a', 'b')),
    ('x^0.5', 'sqrt(x)', ('x',)), ('1/(x-x)', '1', ('x',)), ('x', 'x + 1e-12', ('x',)), ('0.1 + 0.2', '0.3', ()),
    ('1/3', '0.333333333333', ()), ('pi', '3.14159265358979', ()), ('e', 'exp(1)', ()), ('2^64 * 2^64', '2^128', ()),
    ('9^9^9', '9^9^9', ()), ('sqrt(-1)', 'sqrt(-1)', ()), ('x^64', 'x^64', ('x',)), ('x^65', 'x^65', ('x',)),
    ('(c - f)/v', '(c + f)/v', ('c', 'f', 'v')), ('(c - f)/v', 'c/v - f/v', ('c', 'f', 'v')), ('x', '-(-x)', ('x',)),
    ('x + 0.0', 'x', ('x',)), ('(-8)^(1/3)', '-2', ()), ('abs(x - 1)', 'abs(1 - x)', ('x',)),
    ('2^(1/2)', 'sqrt(2)', ()), ('x^2^0.5', 'x^1.4142135623730951', ('x',)), ('1/0', '1/0', ()),
)
CORPUS_SEEDS = ('', 'MATH-101.C3.E01/1', 'graine', 'é')


def _parse_entry(raw: str) -> dict[str, Any]:
    entry: dict[str, Any] = {'raw': raw}

    def outcome(reader) -> dict[str, Any]:
        try:
            return {'ok': reader()}
        except mp.ParseError as exc:
            return {'error': exc.message_fr}

    entry['normalize'] = outcome(lambda: mp.normalize(raw))
    entry['number'] = {str(unite): outcome(lambda unite=unite: encode_num(mp.parse_number(raw, unite=unite)))
                       for unite in CORPUS_UNITS}
    entry['fraction'] = outcome(lambda: list(map(str, mp.parse_fraction(raw))))
    expressions = {}
    for variables in CORPUS_VARIABLE_SETS:
        name = ','.join(variables)
        try:
            node = mp.parse_expression(raw, variables)
        except mp.ParseError as exc:
            expressions[name] = {'error': exc.message_fr}
            continue
        info: dict[str, Any] = {'latex': mp.to_latex(node), 'exact': mp.is_exact(node),
                                'vars': sorted(mp.free_variables(node)),
                                'forms': {forme: mp.check_form(node, forme)
                                          for forme in ('libre', 'developpee', 'reduite', 'factorisee',
                                                        'sans_decimale')}}
        env_exact = {name_: Fraction(3, 2) + index for index, name_ in enumerate(sorted(mp.free_variables(node)))}
        env_float = {name_: 1.5 + index for index, name_ in enumerate(sorted(mp.free_variables(node)))}
        for label, env, exact in (('value_exact', env_exact, True), ('value_float', env_float, False)):
            if exact and not info['exact']:
                continue
            try:
                info[label] = encode_num(mp.evaluate(node, env, exact=exact))
            except mp.EvalError as exc:
                info[label] = 'error:' + exc.message_fr
        expressions[name] = info
    entry['expression'] = expressions
    try:
        solution = mp.parse_set(raw)
        entry['set'] = {'latex': mp.set_to_latex(solution), 'counts': list(mp.set_counts(solution)),
                        'intervals': [[encode_num(i.lo), encode_num(i.hi), i.lo_closed, i.hi_closed]
                                      for i in solution.intervals]}
    except mp.ParseError as exc:
        entry['set'] = {'error': exc.message_fr}
    return entry


def golden_parse() -> dict[str, Any]:
    entries = [_parse_entry(raw) for raw in PARSE_CORPUS]
    pairs = []
    for left, right, variables in EQUIVALENCE_PAIRS:
        a = mp.parse_expression(left, variables)
        b = mp.parse_expression(right, variables)
        for seed in CORPUS_SEEDS:
            pairs.append({'a': left, 'b': right, 'vars': list(variables), 'seed': seed,
                          'equivalent': mp.equivalent(a, b, variables, seed=seed)})
    sets = [mp.parse_set(raw) for raw in ('{1 ; 2}', '{2 ; 1}', '{sqrt(2)}', '{1.4142135623730951}', '[1 ; 2]',
                                          '[1 ; 2[', 'R', 'vide', '{0.5}', '{1/2}', ']-inf ; 2]', '{10^60*10^60*10^60*10^60*10^60*10^60}')]
    set_pairs = [{'a': i, 'b': j, 'equal': _safe_equal(sets[i], sets[j])}
                 for i in range(len(sets)) for j in range(len(sets))]
    return {'entries': entries, 'pairs': pairs, 'set_sources': ['{1 ; 2}', '{2 ; 1}', '{sqrt(2)}',
            '{1.4142135623730951}', '[1 ; 2]', '[1 ; 2[', 'R', 'vide', '{0.5}', '{1/2}', ']-inf ; 2]', '{10^60*10^60*10^60*10^60*10^60*10^60}'],
            'set_pairs': set_pairs}


def _safe_equal(a: mp.SolutionSet, b: mp.SolutionSet) -> object:
    try:
        return mp.sets_equal(a, b)
    except OverflowError:
        return 'overflow'


# --- Writing ------------------------------------------------------------------------------------------------

# --- Transcendental functions ---------------------------------------------------------------------
# math.log, math.exp and float ** come from the C library; the port computes them correctly rounded
# (app/src/engine/grading/crmath.ts). The reference is Python's decimal module at 50 digits
# (correctly rounded ln and exp), rounded once to a double; cases within 1e-40 of a rounding
# boundary are marked ambiguous. The test checks the port against the reference everywhere and
# reports where this C library differs from the reference.

TRANSCENDENTAL_SAMPLES = 1500
TRANSCENDENTAL_FIXED = (
    ('log', 2.0, 0.0), ('log', 3.0, 0.0), ('log', 10.0, 0.0), ('log', 0.5, 0.0), ('log', 1.0, 0.0),
    ('log', 1e-310, 0.0), ('log', 5e-324, 0.0), ('log', 1.7976931348623157e308, 0.0), ('log', 1.0000000000000002, 0.0),
    ('log', 0.9999999999999999, 0.0), ('log', 1.05, 0.0), ('log', 1.1, 0.0),
    ('exp', 1.0, 0.0), ('exp', -1.0, 0.0), ('exp', 0.5, 0.0), ('exp', 709.78, 0.0), ('exp', 709.79, 0.0),
    ('exp', 710.0, 0.0), ('exp', -745.1, 0.0), ('exp', -745.2, 0.0), ('exp', -800.0, 0.0), ('exp', 1e-300, 0.0),
    ('exp', -1e-300, 0.0), ('exp', 0.05, 0.0),
    ('pow', 1.05, 10.0), ('pow', 2.0, 0.5), ('pow', 1.1, 0.25), ('pow', 10.0, -3.0), ('pow', 0.5, 1074.0),
    ('pow', 0.5, 1075.0), ('pow', 2.0, 1023.0), ('pow', 2.0, 1024.0), ('pow', 2.0, 1023.5), ('pow', 1.0000001, 1e9),
    ('pow', 1.01, 1.0 / 12.0), ('pow', 1.03, 30.0), ('pow', 1.07, -20.0), ('pow', 3.0, 1.0 / 3.0), ('pow', 10.0, 0.1),
    ('pow', 7.0, 65.0), ('pow', 0.99, 1000.0), ('pow', 1e-300, 1.5), ('pow', 1e300, 1.5),
)


def _random_double(rng: random.Random) -> float:
    """A positive finite double with a uniformly drawn bit pattern."""
    while True:
        value = struct.unpack('<d', struct.pack('<Q', rng.getrandbits(63)))[0]
        if 0.0 < value < math.inf:
            return value


def _transcendental_args(rng: random.Random) -> Iterator[tuple[str, float, float]]:
    yield from TRANSCENDENTAL_FIXED
    for _ in range(TRANSCENDENTAL_SAMPLES):
        yield 'log', rng.uniform(1e-3, 1e3), 0.0
        yield 'log', _random_double(rng), 0.0
        yield 'log', 1.0 + rng.uniform(-1e-6, 1e-6), 0.0
        yield 'exp', rng.uniform(-745.5, 710.0), 0.0
        yield 'exp', rng.uniform(-1.0, 1.0), 0.0
        yield 'pow', rng.uniform(0.01, 100.0), rng.uniform(-50.0, 50.0)
        yield 'pow', rng.uniform(0.5, 2.0), float(rng.randint(-64, 64) or 3)
        yield 'pow', 1.0 + rng.uniform(0.0, 0.2), float(rng.randint(65, 400))
        yield 'pow', 1.0 + rng.uniform(0.0, 0.2), rng.choice((1 / 12, 1 / 4, 1 / 2, 1 / 365, 2.5, 7.25))


def _python_value(func: str, x: float, y: float) -> float | str:
    try:
        if func == 'log':
            return math.log(x)
        if func == 'exp':
            return math.exp(x)
        return x ** y
    except OverflowError:
        return 'overflow'


def _reference_value(func: str, x: float, y: float) -> float | str | None:
    """Correctly rounded value, 'overflow', or None when too close to a rounding boundary."""
    with decimal.localcontext() as ctx:
        ctx.prec = 50
        ctx.Emax = decimal.MAX_EMAX
        ctx.Emin = decimal.MIN_EMIN
        if func == 'log':
            exact = ctx.ln(decimal.Decimal(x))
        elif func == 'exp':
            exact = ctx.exp(decimal.Decimal(x))
        else:
            exact = ctx.power(decimal.Decimal(x), decimal.Decimal(y))
    value = float(exact)                                   # correctly rounded from the decimal string
    if math.isinf(value):
        return 'overflow'
    target = Fraction(exact)
    for neighbour in (math.nextafter(value, math.inf), math.nextafter(value, -math.inf)):
        if math.isinf(neighbour):
            continue
        midpoint = (Fraction(value) + Fraction(neighbour)) / 2
        if abs(target - midpoint) <= abs(target) * Fraction(1, 10 ** 40):
            return None
    return value


def _encode_result(value: float | str) -> str:
    return value if isinstance(value, str) else 'f:' + repr(value)


def golden_transcendental() -> dict[str, Any]:
    rng = random.Random('transcendantes')
    cases = []
    for func, x, y in _transcendental_args(rng):
        reference = _reference_value(func, x, y)
        cases.append({'f': func, 'x': repr(x), 'y': repr(y), 'python': _encode_result(_python_value(func, x, y)),
                      'reference': None if reference is None else _encode_result(reference)})
    return {'cases': cases}


def _dump(path: Path, data: object) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(data, ensure_ascii=False, separators=(',', ':'), allow_nan=False) + '\n'
    path.write_text(text, encoding='utf-8')
    return len(text.encode('utf-8'))


# --- manip.json ----------------------------------------------------------------------------------------

MANIP_FIGURES = (
    'fonction famille=affine m=-2 m_min=-4 m_max=4 m_pas=0.5 p=3 x=1 x_min=-5 x_max=5 x_pas=0.5',
    'fonction famille=trinome a=1 a_min=-2 a_max=2 a_pas=0.5 b=-4 c=3 x=0.5 x_min=-1 x_max=5 x_pas=0.25',
    'fonction famille=exponentielle u0=1000 taux=0.05 taux_min=-0.5 taux_max=0.5 taux_pas=0.05 x=3 x_min=0 x_max=40 x_pas=1',
    'fonction famille=logarithme k=-3 k_min=-3 k_max=3 k_pas=1 x=2 x_min=0.5 x_max=20 x_pas=0.5',
    'fonction famille=logarithme base=10 base_min=2 base_max=10 base_pas=1 x=1 x_min=1 x_max=1000 x_pas=9',
    'fonction famille=option k=100 k_min=80 k_max=120 k_pas=10 prime=7.5 x=60 x_min=60 x_max=150 x_pas=2.5',
    'fonction famille=option type=put k=100 prime=7.5 prime_min=0 prime_max=15 prime_pas=2.5 x=60 x_min=60 x_max=150 x_pas=2.5',
    'fonction famille=cout a=80000 a_min=20000 a_max=200000 a_pas=20000 b=2 x=100 x_min=50 x_max=500 x_pas=10',
    'loi famille=binomiale n=10 n_min=1 n_max=100 n_pas=1 p=0.3 p_min=0 p_max=1 p_pas=0.05 seuil=4 seuil_min=0 seuil_max=100 '
    'seuil_pas=2',
    'loi famille=binomiale n=100 p=0.01 p_min=0.01 p_max=0.99 p_pas=0.01 seuil=3 cote=gauche',
    'loi famille=binomiale n=12 p=0.5 seuil=6 seuil_min=0 seuil_max=12 seuil_pas=1 cote=egal',
    'loi famille=finie valeurs=35,-1 probas=1/37,36/37 mise=0 mise_min=0 mise_max=2 mise_pas=0.5 seuil=0',
    'frequence famille=piece n=0 n_min=0 n_max=200 n_pas=5',
    'frequence famille=de favorables=2,4,6 faces=8 graine=12 n=0 n_min=0 n_max=300 n_pas=10',
    'frequence famille=urne boules=10 gagnantes=3 graine=11 n=10 n_min=10 n_max=500 n_pas=10',
    'frequence famille=pari valeurs=-2.5,0,4 probas=0.4,0.35,0.25 graine=5 n=0 n_min=0 n_max=1000 n_pas=50',
    'secante f=x^3-2*x a=1 a_min=-1.5 a_max=1.5 a_pas=0.5 h=0.5 h_crans=-0.5,-0.1,-0.01,-0.001,0.001,0.01,0.1,0.5 x_min=-2 x_max=2 '
    'approximation=oui',
    'secante f=racine(x) a=0 h=1 h_crans=0.0001,0.001,0.01,0.1,1 x_min=0 x_max=4',
    'secante f=abs(x) a=0 a_min=-1 a_max=1 a_pas=0.5 h=1 h_min=0.1 h_max=1 h_pas=0.1 x_min=-3 x_max=3 approximation=oui',
    'secante f=x*exp(-x)+ln(x+1)-2^x/(1+x^2) a=1 h=1 h_crans=-0.5,-0.01,0.0001,0.01,1 x_min=0 x_max=4 approximation=oui y_min=-3 y_max=3',
    'secante f=cos(2*t)^2-log(t+3)+abs(t-1)*pi a=0.5 h=1 h_crans=-1,-0.1,0.1,1 x_min=-2 x_max=4 lettre=t',
    'limite u=1+(-1)^n/n limite=1 epsilon=0.5 epsilon_crans=0.1,0.2,0.5 rang=1 rang_min=1 rang_max=30 rang_pas=1 n_max=40',
    'limite u=1/n limite=0 epsilon=0.5 epsilon_min=0.05 epsilon_max=0.5 epsilon_pas=0.05 rang=1 rang_min=1 rang_max=30 rang_pas=1 '
    'n_max=40 bande=ouverte',
    'limite u=(-1)^n limite=0 limite_min=-1.5 limite_max=1.5 limite_pas=0.5 epsilon=0.5 rang=0 rang_min=0 rang_max=20 rang_pas=1 '
    'n_min=0 n_max=30 sans_limite=oui',
    'limite f=(x^2-1)/(x-1) en=1 limite=2 epsilon=0.5 epsilon_crans=0.1,0.2,0.5 delta=1 delta_min=0.05 delta_max=1 delta_pas=0.05 '
    'x_min=-1 x_max=3',
    'limite f=abs(x)/x en=0 cote=droite limite=1 epsilon=0.5 epsilon_crans=0.1,0.25,0.5 delta=1 delta_crans=0.1,0.5,1 x_min=-2 x_max=2 '
    'bande=ouverte',
    'limite f=sin(x)/x en=inf limite=0 epsilon=0.2 epsilon_crans=0.1,0.2,0.4 rang=1 rang_min=1 rang_max=20 rang_pas=1 x_min=0.5 x_max=30',
    'combinaison ux=2 uy=1 vx=-1 vy=2 wx=4 wy=7 a=0 a_min=-4 a_max=4 a_pas=1 b=0 b_min=-4 b_max=4 b_pas=0.5',
    'combinaison ux=2 uy=1 vx=-4 vy=-2 wx=3 wy=3 a=1 a_min=-3 a_max=3 a_pas=1 b=1 b_min=-3 b_max=3 b_pas=1 inatteignable=oui',
    'matrice a=1 a_min=-3 a_max=3 a_pas=0.5 b=0 c=0 d=1 d_min=-3 d_max=3 d_pas=1 vx=2 vy=-1',
    'matrice a=2 b=1 b_min=-3 b_max=3 b_pas=1 c=4 c_min=-4 c_max=4 c_pas=1 d=2',
)


def golden_manip() -> list[dict[str, Any]]:
    """The spec of each figure, and what it computes for settings spread over its sliders."""
    out = []
    for figure in MANIP_FIGURES:
        attrs = dict(word.split('=', 1) for word in f'modele={figure}'.split())
        spec, problems = manip.compile_manip(attrs)
        if spec is None:
            raise ValueError(f'{figure} : {problems}')
        settings: list[dict[str, Any]] = [dict(spec['valeurs'])]
        for slider in spec['curseurs']:
            positions = manip_analyse.settings(spec, slider['nom'])
            count = len(positions) - 1
            spots = sorted({0, 1, count // 3, count // 2, count - 1, count})
            settings = [{**values, slider['nom']: positions[spot]} for values in settings for spot in spots]
        shown = (manip_analyse if spec['modele'] in manip.ANALYSIS_MODELS else manip_maths).shown
        out.append({'figure': figure, 'spec': spec, 'cas': [{'valeurs': values, 'montre': shown(spec, values)} for values in settings]})
    return out


def write_golden(out: Path, curriculum: Curriculum) -> dict[str, Any]:
    out.mkdir(parents=True, exist_ok=True)
    for pattern in GOLDEN_FILES_GLOB:
        for stale in out.glob(pattern):
            stale.unlink()
    stats: Counter = Counter()
    files: list[str] = []
    size = 0
    samples = sample_items()
    groups = {**collect_items(curriculum), SAMPLE_GROUP: [item for item, _ in samples]}
    for group, items in groups.items():
        data = golden_group(items, stats, {item.id: typed for item, typed in samples} if group == SAMPLE_GROUP else None)
        name = f'items/{group}.json'
        size += _dump(out / name, {'format': FORMAT_VERSION, 'group': group, **data})
        files.append(name)
    for name, builder in (('rng.json', golden_rng), ('unicode.json', golden_unicode), ('latex.json', golden_latex),
                          ('parse.json', golden_parse), ('transcendantes.json', golden_transcendental),
                          ('manip.json', golden_manip),
                          ('code.json', lambda: golden_code(item for items in groups.values() for item in items
                                                            if not item.id.startswith(f'{SAMPLE_GROUP}.')))):
        size += _dump(out / name, builder())
    counts = dict(sorted(stats.items()))
    index = {
        'format': FORMAT_VERSION,
        'python': platform.python_version(),
        'unicode_version': unicodedata.unidata_version,
        'rules': {'MAX_ANSWER_CHARS': rules.MAX_ANSWER_CHARS, 'EVAL_BIT_BUDGET': rules.EVAL_BIT_BUDGET,
                  'EQUIV_POINTS': rules.EQUIV_POINTS, 'EQUIV_MIN_VALID': rules.EQUIV_MIN_VALID,
                  'EQUIV_MAX_DRAWS': rules.EQUIV_MAX_DRAWS},
        'files': sorted(files),
        'counts': counts,
    }
    size += _dump(out / 'index.json', index)
    return {'counts': counts, 'files': len(files), 'bytes': size}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog='python3 -m academy.tools.golden_web', description=DESCRIPTION)
    parser.add_argument('--out', type=Path, help='output folder of the golden cases (app/tests/golden)')
    parser.add_argument('--unicode-table', type=Path, help='write the Unicode data file of the TypeScript port')
    args = parser.parse_args(argv)
    if args.out is None and args.unicode_table is None:
        parser.error('give --out, --unicode-table or both')
    if args.unicode_table is not None:
        write_unicode_table(args.unicode_table)
        print(f'table Unicode écrite : {args.unicode_table}')
    if args.out is not None:
        curriculum = load_curriculum()
        if curriculum.load_errors:
            print(f'le contenu a {len(curriculum.load_errors)} erreur(s) de chargement : corrige-les d\'abord',
                  file=sys.stderr)
            return 1
        summary = write_golden(args.out, curriculum)
        counts = summary['counts']
        by_type = ', '.join(f'{key[5:]} {value}' for key, value in counts.items() if key.startswith('type:'))
        part_cases = sum(value for key, value in counts.items() if key.startswith('type:'))
        print(f'{counts.get("items", 0)} questions, {counts.get("parts", 0)} parties, {part_cases} cas de partie, '
              f'{counts.get("item_cases", 0)} cas de question ; {summary["files"]} fichiers, '
              f'{summary["bytes"] / 1e6:.1f} Mo dans {args.out}')
        print(f'par type : {by_type}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
