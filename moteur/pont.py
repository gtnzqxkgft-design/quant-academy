"""Le pont entre l'app et le moteur : que des listes, des textes et des nombres, pour passer en JSON.

Dans l'app, ces trois fonctions tournent sur l'appareil (app/src/moteur/). Demain, un serveur appellera les mêmes."""

from __future__ import annotations

from collections.abc import Callable

from moteur.chercher import mots
from moteur.lire import Illisible, Page, lire_pdf
from moteur.repondre import Moteur

_ouvert: dict[str, Moteur] = {}


def lire(octets: bytes, signale: Callable[[int, int], None] | None = None) -> dict:
    """Le texte de chaque page, ou la raison pour laquelle on ne peut pas le lire."""
    try:
        return {'pages': [list(page.lignes) for page in lire_pdf(octets, signale)]}
    except Illisible as erreur:
        return {'illisible': erreur.cause}


def ouvrir(cle: str, pages: list[list[str]]) -> dict:
    """Prépare un document pour les questions. Un seul à la fois : la mémoire d'un téléphone est petite."""
    _ouvert.clear()
    moteur = Moteur([Page(k, tuple(lignes)) for k, lignes in enumerate(pages, 1)])
    _ouvert[cle] = moteur
    return {'pages': len(pages), 'passages': len(moteur.index.passages), 'mots': len(moteur.index.ou)}


def poser(cle: str, question: str) -> dict:
    moteur = _ouvert.get(cle)
    if moteur is None:
        return {'absent': 'document'}
    reponse = moteur.repondre(question)
    return {
        'vide': not mots(question),
        'seuil': moteur.seuil,
        'absents': reponse.absents,
        'citations': [{'page': c.page, 'titre': c.titre, 'extrait': c.extrait, 'phrases': list(c.phrases)} for c in reponse.citations],
        'consultes': [{'page': t.passage.page, 'titre': t.passage.titre, 'texte': t.passage.texte, 'part': round(t.part, 3), 'score': round(t.score, 2)}
                      for t in reponse.consultes],
    }
