"""Étape 3. Chercher : quels passages ressemblent à la question ?

La règle s'appelle BM25. Un passage gagne des points pour chaque mot de la question qu'il contient ; un mot rare rapporte
plus qu'un mot fréquent ; répéter un mot rapporte de moins en moins ; un passage long est un peu pénalisé.
"""

from __future__ import annotations

import math
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass

from moteur.decouper import Passage

K1, B = 1.5, 0.75                # les deux réglages habituels de BM25 : poids des répétitions, poids de la longueur
TITRE = 2                        # un mot du titre compte comme deux mots du texte

VIDES = set('''a ai au aux avec c ca ce ces cela cet cette ceci comme comment combien d dans de des du elle elles en entre est et etre eux fait
faire faut font il ils j je l la le les leur leurs lui m ma mais me meme mes moi mon n ne ni nos notre nous on ont ou par pas peut peuvent plus
pour pourquoi qu quand que quel quelle quelles quels qui quoi s sa sans se sera ses si son sont sur t ta te tes toi ton tous tout toute toutes tu
un une vos votre vous y avoir doit doivent dit dire deja donc alors aussi tres peu ici bien sert existe lorsque chez vers sous signifie
appelle appellent consiste explique definition definir difference veut fonctionne passe quoi'''.split())
FINS = ('issements', 'issement', 'ements', 'ement', 'ations', 'ation', 'itions', 'ition', 'antes', 'ante', 'eurs', 'euse', 'euses', 'trice', 'aient',
        'ions', 'ion', 'ants', 'ant', 'ees', 'ent', 'eur', 'ait', 'ee', 'er', 'es', 'ez', 'ir', 'e', 'x', 's', 'i')

# Des mots de la même famille que leur racine ne réunit pas : « vente » et « vendre », « gain » et « gagner ».
FAMILLES = {mot: famille.split()[0] for famille in (
    'vend vendr vent', 'perd perdr pert', 'rend rendr', 'prend prendr', 'gagn gain', 'achet achat', 'rachet rachat', 'chois choix', 'recoi recev recu',
    'voi voy', 'ecri ecriv ecrit', 'li lect', 'sort sorti') for mot in famille.split()}


def sans_accent(texte: str) -> str:
    texte = texte.lower().replace('œ', 'oe').replace('æ', 'ae')
    return ''.join(c for c in unicodedata.normalize('NFD', texte) if not unicodedata.combining(c))


def racine(mot: str) -> str:
    """« gérants », « gérant » et « gérer » donnent « ger ». C'est grossier, mais une question emploie rarement la forme exacte du texte."""
    if len(mot) <= 3 or mot.isdigit():
        return mot
    for fin in FINS:
        if mot.endswith(fin) and len(mot) - len(fin) >= 3:
            mot = mot[:-len(fin)]
            break
    return FAMILLES.get(mot, mot)


def mots(texte: str) -> list[str]:
    """Les racines des mots qui portent du sens."""
    return [racine(mot) for mot in re.findall(r'\d+(?:[.,]\d+)?|[a-z]+', sans_accent(texte)) if mot not in VIDES]


@dataclass(frozen=True)
class Trouve:
    passage: Passage
    score: float
    part: float                  # de 0 à 1 : ce que le passage couvre de la question, en comptant plus les mots rares


class Index:
    """Se construit une fois par document. Ensuite, chaque question ne lit que les passages qui partagent un mot avec elle."""

    def __init__(self, passages: list[Passage]) -> None:
        self.passages = passages
        self.comptes = [Counter(mots(p.titre) * TITRE + mots(p.texte)) for p in passages]
        self.longueurs = [sum(c.values()) for c in self.comptes]
        self.moyenne = sum(self.longueurs) / max(1, len(passages))
        self.ou: dict[str, list[int]] = {}
        for k, compte in enumerate(self.comptes):
            for mot in compte:
                self.ou.setdefault(mot, []).append(k)

    def poids(self, mot: str) -> float:
        """Un mot présent partout ne pèse presque rien ; un mot rare, ou absent du document, pèse le plus."""
        n = len(self.ou.get(mot, ()))
        return math.log(1 + (len(self.passages) - n + 0.5) / (n + 0.5))

    def score(self, mot: str, k: int) -> float:
        fois = self.comptes[k][mot]
        return self.poids(mot) * fois * (K1 + 1) / (fois + K1 * (1 - B + B * self.longueurs[k] / self.moyenne))

    def chercher(self, question: str, combien: int = 5) -> list[Trouve]:
        demandes = list(dict.fromkeys(mots(question)))
        total = sum(self.poids(mot) for mot in demandes)
        points: dict[int, float] = {}
        for mot in demandes:
            for k in self.ou.get(mot, ()):
                points[k] = points.get(k, 0.0) + self.score(mot, k)
        rang = sorted(points, key=lambda k: (-points[k], k))[:combien]
        return [Trouve(self.passages[k], points[k], sum(self.poids(m) for m in demandes if m in self.comptes[k]) / total) for k in rang]

    def absents(self, question: str) -> list[str]:
        """Les mots de la question que le document ne contient nulle part, tels qu'ils ont été écrits."""
        return [mot for mot in re.findall(r"[^\W_]+", question) if any(r not in self.ou for r in mots(mot))]
