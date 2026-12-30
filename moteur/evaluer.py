"""Étape 5. Mesurer : combien de fois le moteur a-t-il raison ?

    python3 -m moteur.evaluer              les résultats, et chaque question ratée
    python3 -m moteur.evaluer --seuils     ce que devient chaque erreur quand le seuil change
    python3 -m moteur.evaluer --ecrire     garde les résultats dans rapport.json, que l'app affiche

Une question qui a sa réponse dans le document compte juste si la première page citée est la bonne. Une question sans réponse
compte juste si le moteur se tait. Les réglages ont été choisis sur le premier document, puis mesurés une fois sur le second.
Les questions courantes demandent la même chose avec les mots d'une personne : c'est là que comparer des mots ne suffit plus.
"""

from __future__ import annotations

import json
import sys
import tomllib
from pathlib import Path

from moteur.lire import Page, lire_pdf
from moteur.repondre import SEUIL, Moteur, exacte

ICI = Path(__file__).resolve().parent
RAPPORT = ICI / 'rapport.json'


def questions(fichier: str = 'questions') -> dict[str, dict[str, str]]:
    return tomllib.loads((ICI / f'{fichier}.toml').read_text(encoding='utf-8'))


def pages_de(document: str) -> list[Page]:
    return lire_pdf((ICI / 'exemples' / f'{document}.pdf').read_bytes())


def mesurer(document: str, seuil: float = SEUIL, fichier: str = 'questions') -> dict:
    pages = pages_de(document)
    moteur = Moteur(pages, seuil)
    bilan = {'document': document, 'pages': len(pages), 'avec_reponse': 0, 'bonne_page': 0, 'bon_passage': 0, 'bonne_phrase': 0, 'parmi_les_5': 0,
             'refus_de_trop': 0, 'sans_reponse': 0, 'bons_refus': 0, 'ratees': []}
    for question, extrait in questions(fichier)[document].items():
        reponse = moteur.repondre(question)
        citee = reponse.citations[0] if reponse.citations else None
        if not extrait:
            bilan['sans_reponse'] += 1
            bilan['bons_refus'] += reponse.refus
            juste = reponse.refus
        else:
            bonnes = {page.numero for page in pages if exacte(extrait, page)}
            if not bonnes:
                raise ValueError(f'extrait introuvable dans {document} : {extrait}')
            juste = citee is not None and citee.page in bonnes
            bilan['avec_reponse'] += 1
            bilan['bonne_page'] += juste
            bilan['bon_passage'] += citee is not None and extrait.lower() in ' '.join(citee.phrases).lower()
            bilan['bonne_phrase'] += citee is not None and extrait.lower() in citee.extrait.lower()
            bilan['parmi_les_5'] += any(t.passage.page in bonnes for t in reponse.consultes)
            bilan['refus_de_trop'] += reponse.refus
        if not juste:
            bilan['ratees'].append({'question': question, 'attendu': extrait or 'se taire', 'donne': f'p. {citee.page} : {citee.extrait}' if citee else 'refus'})
    return bilan


def rapport() -> dict:
    return {'seuil': SEUIL, 'reglage': mesurer('hedge-funds'), 'mesure': mesurer('droit-ia'),
            'courant_reglage': mesurer('hedge-funds', fichier='questions_courantes'), 'courant': mesurer('droit-ia', fichier='questions_courantes')}


def dire(bilan: dict) -> str:
    a, s = bilan['avec_reponse'], bilan['sans_reponse']
    return (f"{bilan['document']:<12} bonne page {bilan['bonne_page']}/{a}   bon passage {bilan['bon_passage']}/{a}   bonne phrase {bilan['bonne_phrase']}/{a}   parmi les 5 passages {bilan['parmi_les_5']}/{a}"
            f"   refus de trop {bilan['refus_de_trop']}   bons refus {bilan['bons_refus']}/{s}")


if __name__ == '__main__':
    if '--seuils' in sys.argv:
        for centieme in range(20, 85, 5):
            print(f'seuil {centieme / 100:.2f}  ', dire(mesurer('hedge-funds', centieme / 100)))
        sys.exit()
    tout = rapport()
    for partie in ('reglage', 'mesure', 'courant_reglage', 'courant'):
        print(dire(tout[partie]))
        for ratee in tout[partie]['ratees']:
            print(f"    {ratee['question']}\n        attendu : {ratee['attendu']}\n        donné   : {ratee['donne'][:150]}")
    if '--ecrire' in sys.argv:
        RAPPORT.write_text(json.dumps(tout, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
