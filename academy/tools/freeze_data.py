from __future__ import annotations

# Gèle les données de cours dans academy/content/data/*.csv (SPEC §3.11).
#
# Outil de l'auteur : il lit le dossier data/, des données téléchargées depuis Yahoo Finance avec la bibliothèque
# yfinance, qui ne sont pas publiées avec le dépôt. Sans ce dossier, la commande le dit et s'arrête. Pour avoir
# les séries jour par jour des leçons, il n'en faut pas tant : python -m academy.tools.donnees.
#
# - cours : un fichier par catégorie (ETF, indices, devises), DataFrame large (une colonne par ticker, index
#   de dates), cours de clôture ajustés (auto_adjust=True) ;
# - comptes annuels : table `fundamentals` d'une base SQLite, ouverte en lecture seule (URI `file:` et `mode=ro`).
#
# Rien n'est jamais écrit sous data/. Les CSV sont écrits une fois puis versionnés : si un fichier
# existe déjà avec un autre contenu, la commande s'arrête sans l'écraser (option --force pour le
# remplacer, --verifier pour seulement comparer).
#
# Usage depuis la racine du dépôt :
#
#     python -m academy.tools.freeze_data            # écrit les fichiers absents, compare les autres
#     python -m academy.tools.freeze_data --verifier # compare sans rien écrire
#     python -m academy.tools.freeze_data --sortie DOSSIER

import argparse
import sqlite3
import sys
from collections.abc import Sequence
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from academy import paths

PRICES_DIR = paths.ROOT / 'data' / 'prices'
DB_PATH = paths.ROOT / 'data' / 'investment.db'

DERNIERE_ANNEE = 2025          # dernière année complète gelée (les données de 2026 sont partielles)

# Décimales : 4 pour SPY (le cours ajusté est un nombre calculé ; avec 4 décimales, les 250
# rendements journaliers de 2025 arrondis au centième de % sont ceux de la source, alors qu'au
# centime 22 changeraient, dont le minimum : -5,85 % deviendrait -5,86 %), 2 pour les indices
# (précision publiée), 4 pour EUR/USD (cotation usuelle).
# (fichier CSV, fichier parquet, ticker source, nom de colonne, décimales)
SERIES_FIN_ANNEE: tuple[tuple[str, str, str, str, int], ...] = (
    ('spy_fin_annee.csv', 'etf.parquet', 'SPY', 'SPY', 4),
    ('sp500_fin_annee.csv', 'indices.parquet', '^GSPC', 'SP500', 2),
    ('cac40_fin_annee.csv', 'indices.parquet', '^FCHI', 'CAC40', 2),
    ('eurusd_fin_annee.csv', 'forex.parquet', 'EURUSD=X', 'EURUSD', 4),
)

# (fichier CSV, fichier parquet, ticker source, nom de colonne, décimales, début, fin)
SERIES_JOURNALIERES: tuple[tuple[str, str, str, str, int, str, str], ...] = (
    ('spy_2025.csv', 'etf.parquet', 'SPY', 'SPY', 4, '2024-12-31', '2025-12-31'),
    ('sp500_2007_2013.csv', 'indices.parquet', '^GSPC', 'SP500', 2, '2007-01-01', '2013-12-31'),
)

COMPTES_FICHIER = 'comptes_exemples.csv'
COMPTES_TICKERS: tuple[str, ...] = ('AI.PA', 'CA.PA', 'MC.PA')     # Air Liquide, Carrefour, LVMH
COMPTES_EXERCICES: tuple[int, ...] = (2022, 2023, 2024, 2025)
# métrique de la table fundamentals -> poste (ordre d'écriture dans le CSV)
COMPTES_POSTES: tuple[tuple[str, str], ...] = (
    ('Revenues', 'chiffre_affaires'),
    ('GrossProfit', 'marge_brute'),
    ('OperatingIncomeLoss', 'resultat_operationnel'),
    ('NetIncomeLoss', 'resultat_net'),
    ('Assets', 'total_actif'),
    ('Liabilities', 'total_dettes'),
    ('StockholdersEquity', 'capitaux_propres_groupe'),
    ('CashAndCashEquivalentsAtCarryingValue', 'tresorerie'),
    ('LongTermDebt', 'dette_long_terme'),
    ('NetCashProvidedByUsedInOperatingActivities', 'flux_tresorerie_exploitation'),
)
# poste calculé : total_actif - total_dettes - capitaux_propres_groupe
POSTE_MINORITAIRES = 'interets_minoritaires'

FICHIERS: tuple[str, ...] = tuple(
    [f[0] for f in SERIES_JOURNALIERES] + [f[0] for f in SERIES_FIN_ANNEE] + [COMPTES_FICHIER]
)


def _colonne(prices_dir: Path, parquet: str, ticker: str) -> pd.Series:
    """Une colonne d'un parquet large, sans valeur manquante, index de dates nommé 'date'."""
    df = pd.read_parquet(prices_dir / parquet, columns=[ticker])
    serie = df[ticker].dropna().astype(float)
    serie.index = pd.DatetimeIndex(serie.index).normalize()
    serie.index.name = 'date'
    return serie.sort_index()


def _csv_dates(serie: pd.Series, colonne: str, decimales: int) -> str:
    """Texte CSV `date,<colonne>` : dates ISO, valeurs arrondies, fins de ligne Unix."""
    df = pd.DataFrame({'date': serie.index.strftime('%Y-%m-%d'), colonne: serie.round(decimales).to_numpy()})
    return df.to_csv(index=False, float_format=f'%.{decimales}f', lineterminator='\n')


def fin_annee(serie: pd.Series) -> pd.Series:
    """Dernière clôture présente dans les données pour chaque année jusqu'à DERNIERE_ANNEE."""
    serie = serie.loc[serie.index.year <= DERNIERE_ANNEE]
    return serie.groupby(serie.index.year).tail(1)


def seances_manquantes_fin_annee(serie: pd.Series) -> list[str]:
    """Années dont la dernière date des données précède le dernier jour ouvré (lundi-vendredi)."""
    manquantes = []
    for jour in fin_annee(serie).index:
        dernier_ouvre = pd.Timestamp(year=jour.year, month=12, day=31)
        while dernier_ouvre.dayofweek >= 5:
            dernier_ouvre -= pd.Timedelta(days=1)
        if jour < dernier_ouvre:
            manquantes.append(f'{jour.year} (dernière donnée {jour:%Y-%m-%d})')
    return manquantes


def _format_millions(valeur: float) -> str:
    """Millions avec au plus une décimale, sans zéro inutile : 86153, 27607.6."""
    texte = f'{valeur:.1f}'
    return texte[:-2] if texte.endswith('.0') else texte


def _lire_fondamentaux(db_path: Path) -> pd.DataFrame:
    """Lignes annuelles de la table fundamentals pour les sociétés retenues (lecture seule)."""
    uri = db_path.resolve().as_uri() + '?mode=ro'
    connexion = sqlite3.connect(uri, uri=True)
    try:
        marques = ','.join('?' for _ in COMPTES_TICKERS)
        metriques = ','.join('?' for _ in COMPTES_POSTES)
        requete = (
            'SELECT ticker, metric, period_end, value FROM fundamentals '
            f"WHERE form = 'ANNUAL' AND ticker IN ({marques}) AND metric IN ({metriques})"
        )
        parametres = list(COMPTES_TICKERS) + [m for m, _ in COMPTES_POSTES]
        return pd.read_sql_query(requete, connexion, params=parametres)
    finally:
        connexion.close()


def comptes_exemples(db_path: Path = DB_PATH) -> str:
    """Texte CSV `ticker,exercice,poste,valeur` (valeurs en millions d'euros)."""
    brut = _lire_fondamentaux(db_path)
    brut['exercice'] = brut['period_end'].str[:4].astype(int)
    brut = brut[brut['exercice'].isin(COMPTES_EXERCICES)]
    if brut.duplicated(['ticker', 'metric', 'exercice']).any():
        raise ValueError('fundamentals : plusieurs lignes annuelles pour un même poste et un même exercice.')
    table = brut.set_index(['ticker', 'exercice', 'metric'])['value'] / 1e6
    lignes = []
    for ticker in COMPTES_TICKERS:
        for exercice in COMPTES_EXERCICES:
            valeurs: dict[str, float] = {}
            for metrique, poste in COMPTES_POSTES:
                cle = (ticker, exercice, metrique)
                if cle not in table.index:
                    raise ValueError(f'fundamentals : {metrique} manquant pour {ticker} {exercice}.')
                valeurs[poste] = float(table.loc[cle])
            valeurs[POSTE_MINORITAIRES] = round(
                valeurs['total_actif'] - valeurs['total_dettes'] - valeurs['capitaux_propres_groupe'], 1
            )
            ordre = [p for _, p in COMPTES_POSTES]
            ordre.insert(ordre.index('capitaux_propres_groupe') + 1, POSTE_MINORITAIRES)
            for poste in ordre:
                lignes.append(f'{ticker},{exercice},{poste},{_format_millions(valeurs[poste])}')
    return 'ticker,exercice,poste,valeur\n' + '\n'.join(lignes) + '\n'


def construire(prices_dir: Path = PRICES_DIR, db_path: Path = DB_PATH) -> tuple[dict[str, str], list[str]]:
    """Contenu de chaque fichier CSV, et avertissements de qualité des données (en français).

    N'écrit rien : main() compare puis écrit sous le dossier de sortie."""
    contenus: dict[str, str] = {}
    avertissements: list[str] = []
    for fichier, parquet, ticker, colonne, decimales, debut, fin in SERIES_JOURNALIERES:
        serie = _colonne(prices_dir, parquet, ticker).loc[debut:fin]
        contenus[fichier] = _csv_dates(serie, colonne, decimales)
    for fichier, parquet, ticker, colonne, decimales in SERIES_FIN_ANNEE:
        serie = _colonne(prices_dir, parquet, ticker)
        contenus[fichier] = _csv_dates(fin_annee(serie), colonne, decimales)
        manquantes = seances_manquantes_fin_annee(serie)
        if manquantes:
            avertissements.append(
                f'{fichier} ({ticker}) : la dernière date des données précède le dernier jour ouvré '
                'de l\'année (séance absente des données ou marché fermé) pour ' + ', '.join(manquantes) + '.'
            )
    contenus[COMPTES_FICHIER] = comptes_exemples(db_path)
    return contenus, avertissements


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog='python -m academy.tools.freeze_data',
        description='Gèle les données de cours dans academy/content/data/ (lecture seule de data/).',
    )
    parser.add_argument('--sortie', type=Path, default=None, help='dossier de sortie (défaut : academy/content/data)')
    parser.add_argument('--force', action='store_true', help='remplace un fichier existant différent')
    parser.add_argument('--verifier', action='store_true', help='compare sans rien écrire')
    args = parser.parse_args(argv)

    sortie = (args.sortie or paths.CONTENT_DATA_DIR).resolve()
    donnees = (paths.ROOT / 'data').resolve()
    if sortie == donnees or donnees in sortie.parents:
        print(f'Refusé : {sortie} est sous data/, qui ne doit jamais être modifié.')
        return 2

    if not PRICES_DIR.is_dir() or not DB_PATH.is_file():
        print('Rien à geler : le dossier data/ des données téléchargées n\'est pas là (il n\'est pas publié avec le '
              'dépôt). Pour les séries jour par jour des leçons : python -m academy.tools.donnees')
        return 1

    contenus, avertissements = construire()
    jour = datetime.now(timezone.utc)
    print(f'Extraction du {jour:%Y-%m-%d} depuis {PRICES_DIR} et {DB_PATH} (lecture seule).')
    for texte in avertissements:
        print(f'Avertissement : {texte}')

    code = 0
    if not args.verifier:
        sortie.mkdir(parents=True, exist_ok=True)
    for fichier, contenu in contenus.items():
        chemin = sortie / fichier
        nb_lignes = contenu.count('\n') - 1
        existant = chemin.read_bytes() if chemin.exists() else None
        if existant == contenu.encode('utf-8'):
            print(f'{fichier} : inchangé ({nb_lignes} lignes).')
        elif args.verifier:
            etat = 'absent' if existant is None else 'différent des données suivies'
            print(f'{fichier} : {etat}.')
            code = 1
        elif existant is not None and not args.force:
            print(f'{fichier} : existe avec un autre contenu ; non écrasé (utilise --force pour le remplacer).')
            code = 1
        else:
            chemin.write_text(contenu, encoding='utf-8', newline='\n')
            print(f'{fichier} : écrit ({nb_lignes} lignes).')
    return code


if __name__ == '__main__':
    sys.exit(main())
