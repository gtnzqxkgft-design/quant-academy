from __future__ import annotations

# The engine that questions a PDF (moteur/): each step alone, then what it is worth. The figures shown in the app (rapport.json)
# are the ones measured here, on every run.

import ast
import io
import json
import re
import sys
from pathlib import Path

import pytest

from moteur import evaluer, pont
from moteur.chercher import Index, mots
from moteur.decouper import TAILLE, decouper, phrases
from moteur.lire import Illisible, Page, lire_pdf, nettoyer
from moteur.repondre import Moteur, exacte

MOTEUR = Path(evaluer.__file__).resolve().parent


@pytest.fixture(scope='module')
def pages() -> dict[str, list[Page]]:
    return {document: evaluer.pages_de(document) for document in evaluer.questions()}


def test_reading_repairs_the_lines() -> None:
    page = ['Mon cours', 'Le prix', "La valeur d'un inves-", 'tissement dépend du temps, du risque et du', 'montant.', '- Premier point.', '- Second point.', 'Page 4']
    lues = nettoyer([page, ['Mon cours', 'Autre titre', 'Une phrase entière.', 'Page 5'], ['Mon cours', 'Encore un titre', 'Une autre phrase.', 'Page 6']])
    assert lues[0].lignes == ('Le prix', "La valeur d'un investissement dépend du temps, du risque et du montant.", '- Premier point.', '- Second point.')
    assert [page.numero for page in lues] == [1, 2, 3]


def test_unreadable_files_say_why() -> None:
    from pypdf import PdfReader, PdfWriter
    vide = PdfWriter()
    vide.add_blank_page(300, 300)
    ferme = PdfWriter(clone_from=PdfReader(MOTEUR / 'exemples' / 'droit-ia.pdf'))
    ferme.encrypt('secret', algorithm='RC4-128')
    for writer, cause in ((vide, 'scan'), (ferme, 'protege')):
        sortie = io.BytesIO()
        writer.write(sortie)
        assert pont.lire(sortie.getvalue()) == {'illisible': cause}
    assert pont.lire(b'rien du tout') == {'illisible': 'abime'}
    with pytest.raises(Illisible):
        lire_pdf(b'')


def test_progress_is_told_page_by_page() -> None:
    vues: list[tuple[int, int]] = []
    lire_pdf((MOTEUR / 'exemples' / 'droit-ia.pdf').read_bytes(), lambda faites, total: vues.append((faites, total)))
    assert vues == [(k, len(vues)) for k in range(1, len(vues) + 1)]


def test_sentences_keep_their_abbreviations() -> None:
    assert phrases('Voir M. Durand, art. 5. Il répond. 3 % suffisent !') == ['Voir M. Durand, art. 5.', 'Il répond.', '3 % suffisent !']
    assert phrases('1. Ouvrir le texte. 2. Lire.') == ['1. Ouvrir le texte.', '2. Lire.']


def test_a_passage_stays_on_its_page(pages: dict[str, list[Page]]) -> None:
    for document in pages.values():
        textes = {page.numero: page for page in document}
        for passage in decouper(document):
            assert all(exacte(phrase, textes[passage.page]) for phrase in passage.phrases)
            assert len(passage.texte.split()) <= TAILLE or len(passage.phrases) <= 2


def test_words_of_a_family_meet() -> None:
    assert len({mots(mot)[0] for mot in ('gérant', 'gérants', 'gérer')}) == 1
    assert len({mots(mot)[0] for mot in ('vente', 'vendre', 'vendeurs')}) == 1
    assert mots('Pourquoi est-ce ?') == []


def test_a_rare_word_counts_more() -> None:
    index = Index(decouper([Page(1, ('Le fonds achète des titres.',)), Page(2, ('Le fonds vend un étranglement.',)), Page(3, ('Le fonds attend.',))]))
    assert index.chercher('fonds étranglement')[0].passage.page == 2
    assert index.poids(mots('étranglement')[0]) > index.poids(mots('fonds')[0])
    assert index.absents('Le fonds a-t-il un salaire ?') == ['salaire']


def test_nothing_is_said_that_is_not_in_the_page(pages: dict[str, list[Page]]) -> None:
    for document, liste in pages.items():
        moteur = Moteur(liste)
        for question in evaluer.questions()[document]:
            for citation in moteur.repondre(question).citations:
                assert exacte(citation.extrait, moteur.pages[citation.page])
    assert not Moteur(pages['droit-ia']).repondre('Pourquoi ?').citations


def test_the_bridge_asks_for_its_document() -> None:
    pont.ouvrir('a', [['Le bêta mesure le lien avec le marché.']])
    assert pont.poser('b', 'bêta ?') == {'absent': 'document'}
    dit = json.loads(json.dumps(pont.poser('a', "Qu'est-ce que le bêta ?")))
    assert dit['citations'][0]['page'] == 1 and dit['consultes'][0]['part'] == 1


def test_the_figures_shown_are_the_figures_measured() -> None:
    ecrit = json.loads(evaluer.RAPPORT.read_text(encoding='utf-8'))
    assert ecrit == json.loads(json.dumps(evaluer.rapport()))
    courantes = [extrait for liste in evaluer.questions('questions_courantes').values() for extrait in liste.values()]
    toutes = [extrait for liste in evaluer.questions().values() for extrait in liste.values()] + courantes
    annonce = re.search(r'(\d+) questions, dont (\d+) sans réponse et (\d+) en langage courant', (MOTEUR / '__init__.py').read_text(encoding='utf-8'))
    assert annonce and [int(n) for n in annonce.groups()] == [len(toutes), toutes.count(''), len(courantes)]
    assert '' not in courantes


def test_the_engine_needs_only_python_and_pypdf() -> None:
    for chemin in MOTEUR.glob('*.py'):
        for noeud in ast.walk(ast.parse(chemin.read_text(encoding='utf-8'))):
            noms = [a.name for a in noeud.names] if isinstance(noeud, ast.Import) else [noeud.module or ''] if isinstance(noeud, ast.ImportFrom) else []
            assert all(nom.split('.')[0] in {'moteur', 'pypdf', *sys.stdlib_module_names} for nom in noms), chemin.name
