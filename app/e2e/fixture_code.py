"""Builds a compiled content folder where INFO-101.C1 is a chapter of programs, for app/e2e/python.mjs: programs to write (a hole, a
program from scratch, a file to read), lines of a program to order, « prédis la sortie », a program in the exercises and in the
quiz, with the Python engine of the app. Only INFO-101 is compiled. Nothing is written in academy/content.

    python3 app/e2e/fixture_code.py <dossier de sortie>             (from the repository root)
"""

from __future__ import annotations

import sys
from pathlib import Path

from fixture import build

SKILL = 'INFO-101:variables_types'


def test(attendu: str, message: str, appel: str | None = None, avec: str | None = None, tolerance: str | None = None, cache: bool = False) -> str:
    lines = ['[[question.test]]', 'sortie = true' if appel is None else f"appel = '{appel}'", f"attendu = '''{attendu}'''", f"message = '''{message}'''"]
    if avec is not None:
        lines.append(f"avec = '{avec}'")
    if tolerance is not None:
        lines.append(f"tolerance = '{tolerance}'")
    if cache:
        lines.append('cache = true')
    return '\n'.join(lines) + '\n'


def trap(erreur: str, retour: str, programme: str) -> str:
    return f"[[question.piege]]\nerreur = '{erreur}'\nretour = '''{retour}'''\nprogramme = '''\n{programme}'''\n"


def program(identifier: str, asked: str, start: str, right: str, tests: list[str], traps: list[str] = [], extra: str = '',  # noqa: B006
            solution: str = '', level: int = 2) -> str:
    return (f"\n[[question]]\nid = 'INFO-101.C1.{identifier}'\ntype = 'code'\nniveau = {level}\ncompetences = ['{SKILL}']\n"
            f"enonce = '''{asked}'''\ndepart = '''\n{start}'''\ncorrige = '''\n{right}'''\n"
            f"solution = '''{solution or 'Relis le programme ligne par ligne, dans l’ordre où Python le lit.'}'''\n{extra}\n"
            + '\n'.join([*tests, *traps]))


TOTAL = '''def total(depenses):
    somme = 0
    for d in depenses:
        {}
    return somme
'''
K01 = program('K01', 'Complète `total` : elle rend la somme des dépenses.', TOTAL.format('___'), TOTAL.format('somme = somme + d'), [
    test('50.5', 'Que contient `somme` après le deuxième tour ?', 'total([12, 8.5, 30])'),
    test('0', "Que vaut une somme quand il n'y a rien à additionner ?", 'total([])', cache=True),
], [
    trap('notion:remplace_au_lieu_d_ajouter', 'Après le tour de 8.5, que contient `somme` ?', TOTAL.format('somme = d')),
], "indices = ['''Que doit contenir `somme` après chaque tour ?''']\ninterdit = [{ mot = 'sum', message = '''Ici, écris la boucle toi-même, sans `sum`.''' }]\n",
              '`somme` garde ce qui est déjà compté ; chaque tour ajoute `d`.')
GAIN = 'achat = 48.5\nvente = 52.38\nrendement = {}\nprint(f"{{rendement:.1%}}")\n'
K02 = program('K02', "Calcule `rendement`, puis lance le programme.", GAIN.format('___'), GAIN.format('vente / achat - 1'), [
    test('8.0%', "Combien vaut 1 € placé à l'achat, au moment de la vente ?"),
    test('0.2371', 'Quand `vente` passe à 60, d\'où vient ton nombre ?', 'rendement', 'vente = 60', '0.0001', cache=True),
], [trap('calcul:priorite_des_operations', 'Dans `vente - achat / achat`, que calcule Python en premier ?', GAIN.format('vente - achat / achat'))],
              solution="Le prix de vente divisé par le prix d'achat, moins 1.")
ORDER = f'''
[[question]]
id = 'INFO-101.C1.K03'
type = 'ordre'
forme = 'code'
niveau = 1
competences = ['{SKILL}']
enonce = \'\'\'Remets le programme en ordre : il affiche le gain.\'\'\'
elements = ['achat = 10', 'vente = 12', 'gain = vente - achat', 'print(gain)']
acceptees = ['1,0,2,3']
solution = \'\'\'Python lit de haut en bas : une donnée existe avant qu'on s'en serve.\'\'\'

[[question]]
id = 'INFO-101.C1.K04'
type = 'texte'
forme = 'sortie'
niveau = 1
competences = ['{SKILL}']
enonce = \'\'\'Que va afficher ce programme ?\'\'\'
affiche = \'\'\'
prix = [10, 12]
print(prix[1])
print(prix[0])
\'\'\'
acceptees = [\'\'\'
12
10
\'\'\']
solution = \'\'\'Le premier élément porte le numéro 0, le deuxième le numéro 1.\'\'\'
'''
READ = '''somme = 0
with open("prix.csv") as fichier:
    next(fichier)
    for ligne in fichier:
        {}
print(somme)
'''
K05 = program('K05', 'Additionne la colonne `prix` du fichier `prix.csv`.', READ.format('___'), READ.format("somme = somme + float(ligne.split(',')[1])"),
              [test('30.5', 'Que contient `ligne`, en entier, au premier tour ?')],
              extra='fichiers = { "prix.csv" = \'\'\'\njour,prix\nlundi,10.5\nmardi,20\n\'\'\' }\n')

CARTES_TOML = f'''[[notion]]
id = 'INFO-101.C1:accumuler'
titre = \'\'\'Additionner dans une boucle\'\'\'
competence = '{SKILL}'
questions = [{', '.join(f"'E0{k}'" for k in (1, 2, 3))}, {', '.join(f"'Q{k:02d}'" for k in range(1, 11))}]
''' + K01 + K02 + ORDER + K05

CARTES_MD = """## Ton premier programme {#S1}

:::carte ref=K01 kp=INFO-101.C1:accumuler titre="Une somme, tour après tour"
Une boucle passe sur chaque dépense. `somme` commence à 0 : à toi d'écrire ce que fait un tour.
:::

:::carte ref=K02 kp=INFO-101.C1:accumuler titre="Le rendement d'un achat"
48.5 € placés deviennent 52.38 €. Le programme affiche le gain en pourcentage.
:::

:::carte ref=K03 kp=INFO-101.C1:accumuler titre="De haut en bas"
Python lit une ligne, puis la suivante.
:::

:::predire ref=K04 kp=INFO-101.C1:accumuler titre="Prédis la sortie"
Une liste range plusieurs valeurs sous un seul nom.
:::

:::carte ref=K05 kp=INFO-101.C1:accumuler titre="Lire un fichier"
Le fichier est déjà là : le programme le lit ligne par ligne.
:::
"""

HOLE = 'def double(x):\n    return ___\n'
QCM = '''
[[question]]
id = 'INFO-101.C1.{}'
type = 'nombre'
niveau = 1
competences = ['INFO-101:variables_types']
enonce = \'\'\'Que vaut `{} + 2` ?\'\'\'
reponse = '{}'
verif = {{ calcul = '{} + 2' }}
solution = \'\'\'On ajoute 2.\'\'\'
'''


def double(identifier: str) -> str:
    return program(identifier, 'Complète `double` : elle rend le double de `x`.', HOLE, HOLE.replace('___', '2 * x'), [
        test('8', 'Que rend ta fonction pour 4 ?', 'double(4)'), test('0', 'Et pour 0 ?', 'double(0)', cache=True),
    ], [trap('notion:carre_pris_pour_double', 'Pour 4, ta fonction rend 16. Est-ce le double ?', HOLE.replace('___', 'x * x'))])


EXERCICES = double('E01') + QCM.format('E02', 3, 5, 3) + QCM.format('E03', 5, 7, 5)
QUIZ = "[quiz]\nduree_min = 20\nn_questions = 8\n" + double('Q01') + double('Q02') + ''.join(QCM.format(f'Q{k:02d}', k, k + 2, k) for k in range(3, 11))


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    return build(Path(argv[0]).resolve(), 'INFO-101', 'C1', CARTES_TOML, CARTES_MD, only=('INFO-101',),
                 others={'exercices.toml': EXERCICES, 'quiz.toml': QUIZ}, python=True)


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
