"""Builds a compiled content folder where MATH-101.C1 is a chapter of the finance tools, for app/e2e/outils.mjs: a
spreadsheet file to download and the number it gives (« fichier »), two personal works (« travail »), and questions
« ordre » in the lesson, the exercises and the quiz. Every other module is compiled as it is, with the learning paths.
Nothing is written in academy/content.

    python3 app/e2e/fixture_outils.py <dossier de sortie>             (from the repository root)
"""

from __future__ import annotations

import csv
import io
import sys
import zipfile
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path
from xml.sax.saxutils import escape

from fixture import build

CLIENTS = ('Dupré & Fils', 'Morel', 'Atelier Nord', 'Société Élan', 'Café du Port')


def sales() -> list[tuple[date, str, int, Decimal]]:
    """A year of sales, always the same: date, customer, units, amount."""
    rows, day, seed = [], date(2025, 1, 2), 7
    while day.year == 2025:
        seed = (seed * 69_069 + 1) % 2**32
        units = seed // 65_536 % 40 + 1
        rows.append((day, CLIENTS[seed // 4_096 % len(CLIENTS)], units, units * Decimal('12.90')))
        day += timedelta(days=seed // 1_048_576 % 3 + 1)
    return rows


SALES = sales()
MARCH = sum((amount for day, _client, _units, amount in SALES if day.month == 3), Decimal(0))
YEAR = sum((amount for _day, _client, _units, amount in SALES), Decimal(0))


def as_csv() -> bytes:
    """For a French spreadsheet: UTF-8 with its mark, semicolons, decimal comma, ISO dates."""
    out = io.StringIO()
    table = csv.writer(out, delimiter=';', lineterminator='\r\n')
    table.writerow(['date', 'client', 'unités', 'montant'])
    for day, client, units, amount in SALES:
        table.writerow([day.isoformat(), client, units, f'{amount:.2f}'.replace('.', ',')])
    return out.getvalue().encode('utf-8-sig')


def as_xlsx(rows: list[list[str | int | Decimal]]) -> bytes:
    """A one-sheet workbook, without any library: texts inline, numbers as numbers, a formula when a text starts with « = »."""
    def cell(value: str | int | Decimal) -> str:
        if isinstance(value, str) and value.startswith('='):
            return f'<c><f>{escape(value[1:])}</f></c>'
        return f'<c t="inlineStr"><is><t>{escape(value)}</t></is></c>' if isinstance(value, str) else f'<c><v>{value}</v></c>'

    sheet = ''.join(f'<row>{"".join(cell(value) for value in row)}</row>' for row in rows)
    main = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
    link = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
    kinds = 'application/vnd.openxmlformats-officedocument.spreadsheetml'
    head = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    parts = {
        '[Content_Types].xml': '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                               '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                               f'<Override PartName="/xl/workbook.xml" ContentType="{kinds}.sheet.main+xml"/>'
                               f'<Override PartName="/xl/worksheets/sheet1.xml" ContentType="{kinds}.worksheet+xml"/></Types>',
        '_rels/.rels': '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                       f'<Relationship Id="rId1" Type="{link}/officeDocument" Target="xl/workbook.xml"/></Relationships>',
        'xl/workbook.xml': f'<workbook xmlns="{main}" xmlns:r="{link}"><sheets><sheet name="Ventes" sheetId="1" r:id="rId1"/></sheets></workbook>',
        'xl/_rels/workbook.xml.rels': '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                                      f'<Relationship Id="rId1" Type="{link}/worksheet" Target="worksheets/sheet1.xml"/></Relationships>',
        'xl/worksheets/sheet1.xml': f'<worksheet xmlns="{main}"><sheetData>{sheet}</sheetData></worksheet>',
    }
    out = io.BytesIO()
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as book:
        for name, text in parts.items():
            book.writestr(zipfile.ZipInfo(name), head + text)
    return out.getvalue()


FILES = {
    'ventes-2025.csv': as_csv(),
    'ventes-2025-corrige.xlsx': as_xlsx([['mois', 'montant'], ['mars', MARCH], ['année', YEAR]]),
    'modele-tresorerie.xlsx': as_xlsx([['semaine', 'entrées', 'sorties', 'solde'], [1, 0, 0, '=B2-C2'], [2, 0, 0, '=D2+B3-C3']]),
}


def order(identifier: str, asked: str, elements: list[str], solution: str, trap: tuple[str, str] | None = None,
          extra: str = '', skill: str = 'fractions', level: int = 1) -> str:
    listed = ',\n  '.join(f"'''{text}'''" for text in elements)
    text = (f"\n[[question]]\nid = 'MATH-101.C1.{identifier}'\ntype = 'ordre'\nniveau = {level}\n"
            f"competences = ['MATH-101:{skill}']\nenonce = '''{asked}'''\nelements = [\n  {listed},\n]\n{extra}"
            f"solution = '''{solution}'''\n")
    if trap is not None:
        text += f"\n[[question.piege]]\nreponse = '{trap[0]}'\nerreur = 'methode:etape_sautee'\nretour = '''{trap[1]}'''\n"
    return text


SALE = ['Le client passe commande', 'Tu livres la marchandise', 'Tu envoies la facture', 'Le client paie']
RESULT = ["Chiffre d'affaires", 'EBE : ce que rapporte l\'activité avant les machines',
          "Résultat d'exploitation : une fois l'usure des machines comptée", "Résultat avant impôt : une fois les intérêts payés", 'Résultat net']

CARTES_TOML = f"""[[notion]]
id = 'MATH-101.C1:cycle'
titre = '''De la commande au paiement'''
competence = 'MATH-101:fractions'
questions = ['E01', 'E02', 'Q01', 'Q02', 'Q03', 'Q04', 'Q05', 'Q06', 'Q07', 'Q08', 'Q09', 'Q10']

[[notion]]
id = 'MATH-101.C1:filtrer'
titre = '''Additionner sous condition'''
competence = 'MATH-101:pourcentages'
{order('K01', "Range les étapes d'une vente à crédit, de la première à la dernière.", SALE,
       "On livre avant de facturer, on facture avant d'encaisser : l'argent arrive en dernier.",
       ('4 avant 3', 'Le client peut-il payer une facture que tu n\'as pas envoyée ?'))}
[[question]]
id = 'MATH-101.C1.K02'
type = 'nombre'
niveau = 1
competences = ['MATH-101:pourcentages']
enonce = '''Dans ventes-2025.csv, quel est le total des montants de mars 2025, en euros ?'''
reponse = '{MARCH}'
verif = {{ calcul = '{MARCH}' }}
unite = '€'
solution = '''`=SOMME.SI.ENS(D:D;A:A;">="&DATE(2025;3;1);A:A;"<"&DATE(2025;4;1))` donne ${str(MARCH).replace('.', '{,}')}$ €.'''

[[question.piege]]
reponse = '{YEAR}'
erreur = 'methode:filtre_oublie'
retour = '''Tu as additionné toute l\'année. Quelle condition garde seulement le mois de mars ?'''
{order('K03', "Du chiffre d'affaires au résultat net : range ces lignes du compte de résultat.", RESULT,
       "Chaque ligne retire une charge de plus que la précédente.")}"""

CARTES_MD = """## Nombres et priorités opératoires {#S1}

:::carte ref=K01 kp=MATH-101.C1:cycle titre="Vendre n'est pas encaisser"
Une entreprise vend souvent à crédit : le client reçoit d'abord, il paie des semaines plus tard. Entre les deux, c'est elle qui avance l'argent.
--- apres ---
En entretien, une question revient : « L'entreprise est rentable, pourquoi manque-t-elle d'argent ? » La réponse tient dans cet écart.
:::

:::fichier nom=ventes-2025.csv ref=K02 kp=MATH-101.C1:filtrer titre="Un an de ventes" corrige=ventes-2025-corrige.xlsx
Une ligne par vente. Calcule le montant total de mars 2025 dans ton tableur, puis tape-le ici.
--- apres ---
`SOMME.SI.ENS` additionne une colonne sous plusieurs conditions : c'est la fonction la plus demandée en test de tableur.
:::

:::travail duree=30 titre="Explique une vente en 90 secondes" id=recit
Enregistre-toi avec ton téléphone, sans lire : pourquoi une entreprise rentable peut-elle manquer d'argent ?
--- grille ---
- L'enregistrement dure entre 75 et 100 secondes.
- Tu donnes un exemple avec des montants.
- Tu dis qui avance l'argent, et pendant combien de temps.
- La dernière phrase répond à la question.
--- apres ---
Garde l'enregistrement : tu le compareras à celui du mois prochain.
:::

:::carte ref=K03 kp=MATH-101.C1:cycle titre="Lire de haut en bas"
Un compte de résultat se lit de haut en bas : chaque ligne enlève une charge.
:::

:::travail duree=45 titre="Un tableau de trésorerie" fichier=modele-tresorerie.xlsx id=tresorerie
Remplis le modèle avec tes entrées et tes sorties des quatre prochaines semaines.
--- grille ---
- Chaque ligne du solde est une formule, pas un nombre tapé.
- Le solde de la dernière semaine est juste si tu refais le calcul à la main.
- Une semaine au moins montre un solde plus bas que la précédente.
:::

:::recap refs=K03
:::
"""

HINT = "indices = ['''Qui a besoin de quoi pour agir ?''']\n"
EXERCICES = (order('E01', "Range les étapes d'un achat payé à trente jours.",
                   ['Tu passes commande', 'Le fournisseur livre', 'Sa facture arrive', 'Tu paies'],
                   "Tu paies en dernier : pendant trente jours, c'est ton fournisseur qui avance l'argent.",
                   ('4 avant 2', "Paies-tu avant d'avoir reçu la marchandise ?"), HINT)
             + """
[[question]]
id = 'MATH-101.C1.E02'
type = 'probleme'
niveau = 2
competences = ['MATH-101:fractions']
enonce = '''Une entreprise achète $600$ € de tissu, le transforme, puis vend les vêtements $1\\,000$ €.'''
solution = '''Elle achète, transforme, vend, puis encaisse ; il lui reste $400$ €.'''
indices = ['''Suis le tissu, puis suis l\'argent.''']

[[question.partie]]
id = 'a'
type = 'ordre'
enonce = '''Range les étapes.'''
elements = ['''Acheter le tissu''', '''Coudre les vêtements''', '''Vendre à une boutique''', '''Encaisser''']

[[question.partie]]
id = 'b'
type = 'nombre'
enonce = '''Que reste-t-il, en euros ?'''
reponse = '400'
verif = { calcul = '1000 - 600' }
unite = '€'
""")

STEPS = ('Lire la question', 'Poser le calcul', "Vérifier l'unité", 'Rédiger la réponse', 'Relire', 'Rendre la copie')
QUIZ = "[quiz]\nduree_min = 25\nn_questions = 8\n" + ''.join(
    order(f'Q{k:02d}', f'Épreuve n° {k} : range ces étapes, de la première à la dernière.', list(STEPS[:4 + k % 3]),
          'On lit, on pose, on vérifie, puis on rédige.', ('2 avant 1', 'Peux-tu poser un calcul sans avoir lu la question ?'), level=1 + k % 2)
    for k in range(1, 11))


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    return build(Path(argv[0]).resolve(), 'MATH-101', 'C1', CARTES_TOML, CARTES_MD, files=FILES,
                 others={'exercices.toml': EXERCICES, 'quiz.toml': QUIZ})


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
