"""Étape 1. Lire : un PDF devient une liste de pages.

Un PDF ne contient pas des phrases : il contient des lettres posées à des endroits. Le texte que l'on en tire est abîmé :
mots coupés en fin de ligne, titre répété en haut de chaque page, phrases sur trois lignes. On répare avant de chercher.
"""

from __future__ import annotations

import io
import re
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class Page:
    numero: int                  # le rang de la page dans le fichier, à partir de 1 : c'est lui que l'on cite
    lignes: tuple[str, ...]      # un titre, un élément de liste ou un paragraphe entier par ligne

    @property
    def texte(self) -> str:
        return '\n'.join(self.lignes)


class Illisible(Exception):
    """Le document ne peut pas être lu. `cause` : 'abime', 'protege' ou 'scan' (des photos de pages, sans texte)."""

    def __init__(self, cause: str) -> None:
        super().__init__(cause)
        self.cause = cause


FIN = re.compile(r'[.!?…:;»)]$')
PUCE = re.compile(r'^(?:[-•–▪◦*]|\d{1,2}[.)])\s')


def lire_pdf(octets: bytes, signale: Callable[[int, int], None] | None = None) -> list[Page]:
    """Les pages du PDF. `signale(faites, total)` est appelée après chaque page, pour montrer où l'on en est."""
    from pypdf import PdfReader
    from pypdf.errors import PyPdfError
    try:
        lecteur = PdfReader(io.BytesIO(octets))
        if lecteur.is_encrypted and not lecteur.decrypt(''):
            raise Illisible('protege')
        total = len(lecteur.pages)
    except Illisible:
        raise
    except (PyPdfError, ValueError, KeyError, TypeError, OSError, RecursionError) as erreur:
        raise Illisible('abime') from erreur
    brutes: list[list[str]] = []
    for k in range(total):
        try:
            texte = lecteur.pages[k].extract_text() or ''
        except (PyPdfError, ValueError, KeyError, TypeError, IndexError, RecursionError):
            texte = ''                                              # une page abîmée n'empêche pas de lire les autres
        brutes.append([ligne for ligne in (propre(une) for une in texte.splitlines()) if ligne])
        if signale:
            signale(k + 1, total)
    pages = nettoyer(brutes)
    if sum(len(page.texte.split()) for page in pages) < 5 * max(1, total) and total:
        raise Illisible('scan')                                     # moins de 5 mots par page : ce sont des images
    return pages


def propre(ligne: str) -> str:
    """Les lettres liées (« ﬁ ») redeviennent deux lettres, et les espaces rares des espaces simples."""
    for avant, apres in (('ﬁ', 'fi'), ('ﬂ', 'fl'), ('ﬀ', 'ff'), ('ﬃ', 'ffi'), ('ﬄ', 'ffl'), ('\u00ad', ''), ('’', "'"), ('\x00', '')):
        ligne = ligne.replace(avant, apres)
    return ' '.join(ligne.split())


def nettoyer(brutes: list[list[str]]) -> list[Page]:
    """Retire ce qui se répète d'une page à l'autre, puis recolle les phrases."""
    repetees = en_tetes(brutes)
    return [Page(k, tuple(recoller([une for une in lignes if gabarit(une) not in repetees]))) for k, lignes in enumerate(brutes, 1)]


def gabarit(ligne: str) -> str:
    """« Page 12 » et « Page 13 » ont le même gabarit : « page # »."""
    return re.sub(r'\d+', '#', ligne.lower())


def en_tetes(brutes: list[list[str]]) -> set[str]:
    """Les gabarits vus au bord de plus de la moitié des pages : en-têtes, pieds de page, numéros."""
    vus = Counter(g for lignes in brutes for g in {gabarit(une) for une in lignes[:3] + lignes[-2:]})
    return {g for g, n in vus.items() if n >= 3 and n > len(brutes) / 2}


def recoller(lignes: list[str]) -> list[str]:
    """Des lignes de la page aux paragraphes. Une ligne courte, sans point, suivie d'une majuscule, est un titre."""
    if not lignes:
        return []
    large = sorted(len(une) for une in lignes)[int(0.9 * (len(lignes) - 1))]
    sortie = [lignes[0]]
    for avant, une in zip(lignes, lignes[1:]):
        if re.search(r'[a-zà-ÿ]-$', avant) and re.match(r'[a-zà-ÿ]', une):
            sortie[-1] = sortie[-1][:-1] + une                      # « inves- » + « tissement »
        elif PUCE.match(une) or (len(avant) < 0.75 * large and re.match(r'[^a-zà-ÿ]', une)) or (FIN.search(avant) and len(avant) < 0.9 * large):
            sortie.append(une)
        else:
            sortie[-1] += ' ' + une
    return sortie
