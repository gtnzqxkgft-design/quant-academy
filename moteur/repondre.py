"""Étape 4. Répondre : citer une phrase du document, ou se taire.

Deux barrières. Avant : si aucun passage ne couvre assez la question, on refuse. Après : chaque extrait est recherché dans la
page qu'il annonce ; s'il n'y est pas mot pour mot, il est retiré. Quand un modèle de langage écrira les réponses, il passera
par les mêmes barrières.
"""

from __future__ import annotations

from dataclasses import dataclass

from moteur.chercher import Index, Trouve, mots
from moteur.decouper import decouper
from moteur.lire import Page

SEUIL = 0.45                     # choisi sur « hedge-funds.pdf », voir evaluer.py ; en dessous, le moteur se tait
SECONDE = 0.8                    # une seconde citation n'est montrée que si elle couvre presque autant la question que la première


@dataclass(frozen=True)
class Citation:
    page: int
    titre: str
    extrait: str                 # la phrase, mot pour mot
    phrases: tuple[str, ...]     # ce qui l'entoure : « sans frais » peut être suivi de « sauf la première année »


@dataclass(frozen=True)
class Reponse:
    citations: list[Citation]    # vide : c'est un refus
    consultes: list[Trouve]
    absents: list[str]

    @property
    def refus(self) -> bool:
        return not self.citations


def exacte(extrait: str, page: Page) -> bool:
    """L'extrait est-il dans la page, aux espaces et aux majuscules près ?"""
    def serre(texte: str) -> str:
        return ' '.join(texte.lower().split())
    return bool(extrait) and serre(extrait) in serre(page.texte)


class Moteur:
    """Un document ouvert."""

    def __init__(self, pages: list[Page], seuil: float = SEUIL) -> None:
        self.pages = {page.numero: page for page in pages}
        self.index = Index(decouper(pages))
        self.seuil = seuil

    def repondre(self, question: str, combien: int = 5) -> Reponse:
        trouves = self.index.chercher(question, combien)
        absents = self.index.absents(question)
        assez = [t for t in trouves if t.part >= self.seuil]                                        # première barrière
        assez = [t for t in assez[:2] if t.part >= SECONDE * assez[0].part]
        citations = [self.citer(question, t) for t in assez]
        citations = [c for c in citations if exacte(c.extrait, self.pages[c.page])]                 # seconde barrière
        uniques = {(c.page, c.extrait): c for c in reversed(citations)}
        return Reponse(list(reversed(uniques.values())), trouves, absents)

    def citer(self, question: str, trouve: Trouve) -> Citation:
        """La phrase du passage qui partage le plus de poids avec la question.

        Quand le titre est exactement ce que l'on demande, la phrase qui le suit est la définition : on prend celle-là."""
        passage, demandes = trouve.passage, set(mots(question)) & set(self.index.comptes[trouve.passage.numero])
        if demandes == set(mots(passage.titre)):
            extrait = passage.phrases[0]
        else:
            extrait = max(passage.phrases, key=lambda phrase: self.note(phrase, demandes))          # à égalité, la première
        return Citation(passage.page, passage.titre, extrait, passage.phrases)

    def note(self, phrase: str, demandes: set[str]) -> float:
        poids = sum(self.index.poids(mot) for mot in demandes & set(mots(phrase)))
        return poids / 2 if phrase.endswith(':') else poids                                         # « … : » annonce, sans répondre
