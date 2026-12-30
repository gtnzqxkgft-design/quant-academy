"""Étape 2. Découper : les pages deviennent des passages.

Un passage est assez court pour être précis, assez long pour se comprendre seul. Il ne passe jamais d'une page à l'autre :
c'est ce qui permet de citer une page sans se tromper. La dernière phrase d'un passage est répétée au début du suivant.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from moteur.lire import FIN, PUCE, Page

TAILLE = 80                      # mots par passage, au plus (une phrase plus longue reste entière)


@dataclass(frozen=True)
class Passage:
    numero: int
    page: int
    titre: str                   # le dernier titre lu avant lui, sur cette page ou une page d'avant
    phrases: tuple[str, ...]

    @property
    def texte(self) -> str:
        return ' '.join(self.phrases)


# Un point qui ne finit pas une phrase : « M. Durand », « art. 5 », « 1. Ouvrir ».
ABREGE = re.compile(r'(?:\b(?:M|MM|Mme|Dr|art|p|pp|cf|ex|n°|vol|fig|etc|env)|^\d{1,2})\.$')


def phrases(ligne: str) -> list[str]:
    """Les phrases d'un paragraphe."""
    sortie: list[str] = []
    for morceau in re.split(r'(?<=[.!?…])\s+(?=[«"(A-ZÀ-Ý0-9])', ligne):
        if sortie and ABREGE.search(sortie[-1]):
            sortie[-1] += ' ' + morceau
        else:
            sortie.append(morceau)
    return sortie


def est_titre(ligne: str) -> bool:
    return len(ligne.split()) <= 12 and not FIN.search(ligne) and not PUCE.match(ligne) and not re.match(r'[a-zà-ÿ]', ligne)


def decouper(pages: list[Page], taille: int = TAILLE) -> list[Passage]:
    passages: list[Passage] = []
    titre = ''

    def ranger(page: int, contenu: list[str]) -> None:
        if contenu:
            passages.append(Passage(len(passages), page, titre, tuple(contenu)))

    for page in pages:
        encours: list[str] = []
        for ligne in page.lignes:
            if est_titre(ligne):
                ranger(page.numero, encours)
                encours, titre = [], ligne
                continue
            for phrase in phrases(ligne):
                if encours and len(' '.join(encours).split()) + len(phrase.split()) > taille:
                    ranger(page.numero, encours)
                    encours = encours[-1:] if len(encours) > 1 else []
                encours.append(phrase)
        ranger(page.numero, encours)
    return passages
