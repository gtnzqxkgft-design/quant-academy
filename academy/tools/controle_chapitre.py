from __future__ import annotations

# Contrôle de forme d'un chapitre : ce que le lint ne voit pas et qui rend un chapitre pauvre. Une ligne par défaut, code de
# sortie 1 s'il en reste un. Un chapitre sans défaut n'est pas forcément bon : il est prêt à être relu. Les seuils viennent des
# chapitres de finance déjà relus et publiés (docs/quant_academy/ECRIRE_UN_CHAPITRE.md).

import re
import sys
import tomllib
from collections import Counter
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1] / 'content' / 'modules'

CARTES_MIN = {'predire': 3, 'exemple': 1, 'estompe': 2, 'piege': 3, 'manipuler': 1, 'recap': 3}
QUESTIONS_MIN = {'cartes': 30, 'quiz': 12, 'exercices': 8, 'diagnostic': 4}
ENTRETIEN_MIN = 4                            # questions de la dernière section
RETOUR_MAX = 6                               # au-delà, un même retour n'aide plus : il ne parle d'aucune erreur précise
LONGUE_MAX = 0.25                            # part des choix où la bonne réponse est nettement la plus longue
ABSOLU_MAX = 0.40                            # part des choix où seuls les mauvais disent « toujours », « jamais »…

ABSOLU = re.compile(r'\b(toujours|jamais|nécessairement|forcément|garanti\w*|uniquement|aucune?|automatiquement|obligatoirement)\b', re.I)
CODE = re.compile(r'\b(?:FIN|MATH|PROB|PHYS|INFO|PRO|PORT|HF|REC|AERO|ASTRO|IA|LOG|CULT)-\d{3}\b')


def _questions(dossier: Path, fichier: str) -> list[dict]:
    chemin = dossier / f'{fichier}.toml'
    return tomllib.loads(chemin.read_text(encoding='utf-8')).get('question', []) if chemin.exists() else []


def _parties(question: dict) -> list[dict]:
    return [question, *question.get('partie', [])]


def _retours(partie: dict) -> list[str]:
    """Ce que l'étudiant lit après une erreur : retours des choix et des pièges, messages d'un programme à écrire."""
    out = [un.get('retour', '') for un in [*partie.get('choix', []), *partie.get('piege', [])]]
    return out + [un.get('message', '') for un in [*partie.get('test', []), *partie.get('interdit', [])]]


def _cles(partie: dict) -> list[str]:
    """Ce qui est attendu : la réponse, la sortie d'un programme montré, ou ce que donne chaque test d'un programme."""
    if 'reponse' in partie:
        return [str(partie['reponse'])]
    if partie.get('forme') == 'sortie':
        return partie.get('acceptees', [])
    return [str(test.get('attendu', '')) for test in partie.get('test', [])]


def _textes(question: dict) -> list[str]:
    out = []
    for partie in _parties(question):
        out += [partie.get('enonce', ''), partie.get('solution', '')]
        out += [str(un.get('texte', '')) for un in partie.get('choix', [])] + _retours(partie)
    return out


def _reponses(question: dict) -> list[str]:
    """La réponse de chaque jeu de valeurs, une fois les valeurs remises à leur place."""
    modele = '|'.join(cle for partie in _parties(question) for cle in _cles(partie))
    return [re.sub(r'<<(\w+)>>', lambda m: str(jeu['valeurs'].get(m[1], m[0])), modele) for jeu in question.get('jeu', [])]


def _nombres(question: dict) -> set[tuple[str, ...]]:
    """Les nombres de chaque jeu de valeurs, quel que soit leur nom, sans ceux des mauvaises réponses (w1, w2…)."""
    jeux = [{str(v) for k, v in jeu['valeurs'].items() if not re.fullmatch(r'w\d+', k)} for jeu in question.get('jeu', [])]
    return {tuple(sorted(jeu)) for jeu in jeux if len(jeu) > 2}


def defauts(dossier: Path) -> list[str]:
    out: list[str] = []
    cartes = (dossier / 'cartes.md').read_text(encoding='utf-8')
    genres = Counter(re.findall(r'(?m)^:::([a-z]+)\b', cartes))
    toutes = {fichier: _questions(dossier, fichier) for fichier in QUESTIONS_MIN}
    a_lancer = any('depart' in question for question in toutes['cartes'])        # un programme à modifier vaut un curseur
    for genre, au_moins in CARTES_MIN.items():
        if genres[genre] < au_moins and not (genre == 'manipuler' and a_lancer):
            out.append(f'cartes « {genre} » : {genres[genre]}, il en faut au moins {au_moins}')
    if not re.search(r'(?m)^:::mission\b.*\bretour=', cartes):
        out.append('mission d\'ouverture : absente, ou jamais reprise (retour=)')

    for fichier, au_moins in QUESTIONS_MIN.items():
        if len(toutes[fichier]) < au_moins:
            out.append(f'{fichier}.toml : {len(toutes[fichier])} questions, il en faut au moins {au_moins}')

    sections = re.split(r'(?m)^## ', cartes)[1:]
    derniere = sections[-1] if sections else ''
    if not derniere.startswith('Comme'):
        out.append('dernière section : « Comme en entretien » (ou « Comme un quant ») attendue')
    entretien = len(set(re.findall(r'\bref=(\w+)', derniere)))
    if entretien < ENTRETIEN_MIN:
        out.append(f'dernière section : {entretien} question(s), il en faut au moins {ENTRETIEN_MIN}')

    retours: Counter[str] = Counter()
    choix = longues = absolus = 0
    for fichier, questions in toutes.items():
        for question in questions:
            nom = question['id'].split('.')[-1]
            reponses = _reponses(question)
            if len(reponses) > 1 and len(set(reponses)) == 1 and re.search(r'\d', reponses[0]):
                out.append(f'{fichier}, {nom} : tous les jeux de valeurs ont la même réponse ({reponses[0]})')
            codes = {code for texte in _textes(question) for code in CODE.findall(texte)}
            if codes:
                out.append(f'{fichier}, {nom} : code de module à l\'écran ({", ".join(sorted(codes))})')
            for partie in _parties(question):
                retours.update(retour.strip() for retour in _retours(partie) if retour)
                liste = partie.get('choix', [])
                justes = [un['texte'] for un in liste if un.get('correct') and 'texte' in un]
                faux = [un['texte'] for un in liste if not un.get('correct') and 'texte' in un]
                if len(justes) != 1 or len(faux) < 2:
                    continue
                choix += 1
                longues += len(justes[0]) > 1.15 * max(map(len, faux))
                absolus += any(map(ABSOLU.search, faux)) and not ABSOLU.search(justes[0])
    # Une question revient (un rappel, par exemple) avec un autre jeu de valeurs, ou elle ne revient pas.
    jeux = {question['id'].split('.')[-1]: len(question.get('jeu', [])) or 1 for question in toutes['cartes']}
    posees = Counter(nom for bloc in re.findall(r'(?m)^:::(?!:).*$', cartes) for noms in re.findall(r'\brefs?=([\w,]+)', bloc) for nom in noms.split(','))
    for nom, fois in posees.items():
        if fois > jeux.get(nom, fois):
            out.append(f'cartes, {nom} : posée {fois} fois avec {jeux[nom]} jeu(x) de valeurs, la question revient à l\'identique')
    ailleurs = {nombres: question['id'].split('.')[-1] for fichier in ('cartes', 'exercices') for question in toutes.get(fichier, []) for nombres in _nombres(question)}
    for question in toutes['quiz']:
        reprises = sorted({ailleurs[nombres] for nombres in _nombres(question) if nombres in ailleurs})
        if reprises:
            out.append(f'quiz, {question["id"].split(".")[-1]} : reprend les nombres de {", ".join(reprises)}')
    for texte, fois in retours.most_common():
        if fois > RETOUR_MAX:
            out.append(f'le même retour sert à {fois} erreurs : « {texte[:90]} »')
    if choix and longues / choix > LONGUE_MAX:
        out.append(f'la bonne réponse est la plus longue dans {longues} questions sur {choix}')
    if choix and absolus / choix > ABSOLU_MAX:
        out.append(f'« toujours », « jamais », « nécessairement »… trahissent les mauvaises réponses dans {absolus} questions sur {choix}')
    for ligne in cartes.splitlines():
        if not ligne.startswith((':::', '## ')) and CODE.search(ligne):
            out.append(f'cartes.md : code de module à l\'écran (« {ligne[:80]} »)')
    return out


def main(argv: list[str] | None = None) -> int:
    chapitres = sys.argv[1:] if argv is None else argv
    if not chapitres:
        print('Usage : python3 -m academy.tools.controle_chapitre FIN-104/C2 FIN-104/C4')
        return 2
    code = 0
    for chapitre in chapitres:
        dossier = RACINE / chapitre
        if not (dossier / 'cartes.md').exists():
            print(f'{chapitre} : cartes.md introuvable')
            code = 1
            continue
        trouves = defauts(dossier)
        print(f'{chapitre} : {len(trouves)} défaut(s)' if trouves else f'{chapitre} : prêt à être relu')
        for un in trouves:
            print(f'  - {un}')
        code = code or int(bool(trouves))
    return code


if __name__ == '__main__':
    sys.exit(main())
