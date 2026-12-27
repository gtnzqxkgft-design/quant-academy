from __future__ import annotations

# Données non publiées : la liste academy/content/data/non_publiees.toml et la commande qui les télécharge.
#
#     python -m academy.tools.donnees            # télécharge les fichiers qui manquent (Yahoo Finance)
#     python -m academy.tools.donnees --liste    # dit lesquels sont là, sans rien télécharger
#
# Ces fichiers servent à des leçons et à des labs, mais le projet n'a pas le droit de les redistribuer : le
# dépôt public ne les contient pas. Le linter (W008), les tests, les labs et l'export de l'app lisent cette
# liste pour le dire clairement quand un fichier manque.
#
# La liste se lit avec la bibliothèque standard seule ; pandas et yfinance ne sont importés que pour télécharger.

import argparse
import sys
import tomllib
from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from academy import paths

LISTE = 'non_publiees.toml'
_TEXTES = ('nom', 'contenu', 'raison')

# Un cours ajusté passé baisse à chaque nouveau dividende : la même date, téléchargée plus tard, donne un autre
# nombre. Tous les cours baissent dans la même proportion, donc on les ramène au dernier cours de l'année, connu
# par le fichier de fin d'année, lui publié : on retrouve ainsi les cours cités par les leçons.
# L'ajustement est refait ici à partir des cours cotés et des dividendes, et gardé avec 6 décimales : l'écart-type
# de 2025 vaut 1,2275497 %, si près de 1,22755 qu'un arrondi de plus ferait afficher 1,2276 au lieu de 1,2275.
_REPERES = {'spy_2025.csv': 'spy_fin_annee.csv', 'sp500_2007_2013.csv': 'sp500_fin_annee.csv'}
_AJUSTES = {'spy_2025.csv': 6}
_LIGNES = {'spy_2025.csv': 251, 'sp500_2007_2013.csv': 1762}
_ECART_MAX = 0.0005                        # relatif, entre une fin d'année téléchargée et celle du dépôt


@dataclass(frozen=True)
class NonPubliee:
    nom: str                               # nom du fichier dans content/data/
    contenu: str
    raison: str                            # pourquoi il n'est pas publié
    obtenir: tuple[str, ...]               # commandes à taper pour l'avoir chez soi


class DonneesError(Exception):
    """Liste illisible ou téléchargement impossible ; porte un .message en français."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


# --- La liste ---------------------------------------------------------------------------------------

def non_publiees(data_dir: Path | None = None) -> dict[str, NonPubliee]:
    """Les données non publiées, par nom de fichier ; {} quand le dossier n'a pas de liste."""
    chemin = Path(data_dir or paths.CONTENT_DATA_DIR) / LISTE
    if not chemin.is_file():
        return {}
    try:
        tables = tomllib.loads(chemin.read_text(encoding='utf-8')).get('donnee', [])
    except (OSError, ValueError) as exc:
        raise DonneesError(f'{LISTE} illisible : {exc}') from None
    liste: dict[str, NonPubliee] = {}
    for rang, table in enumerate(tables if isinstance(tables, list) else [tables], 1):
        champs = table if isinstance(table, dict) else {}
        textes = [champs.get(cle) for cle in _TEXTES]
        obtenir = champs.get('obtenir')
        if (set(champs) != {*_TEXTES, 'obtenir'} or not all(isinstance(t, str) and t.strip() for t in textes)
                or not isinstance(obtenir, list) or not obtenir
                or not all(isinstance(c, str) and c.strip() for c in obtenir)):
            raise DonneesError(f'{LISTE}, [[donnee]] n° {rang} : il faut nom, contenu, raison (textes) et obtenir '
                               '(liste de commandes), rien d\'autre')
        nom = str(champs['nom'])
        if Path(nom).name != nom or nom in liste:
            raise DonneesError(f'{LISTE} : « {nom} » n\'est pas un nom de fichier simple, ou il est en double')
        liste[nom] = NonPubliee(nom, str(champs['contenu']), str(champs['raison']), tuple(obtenir))
    return liste


def absentes(noms: Iterable[str], data_dir: Path | None = None) -> tuple[NonPubliee, ...]:
    """Parmi `noms`, les données non publiées qui manquent dans `data_dir` (ou content/data/)."""
    dossier = Path(data_dir or paths.CONTENT_DATA_DIR)
    liste = non_publiees(dossier)
    return tuple(liste[nom] for nom in noms if nom in liste and not (dossier / nom).is_file())


def citees(code: str, data_dir: Path | None = None) -> tuple[NonPubliee, ...]:
    """Les données non publiées qui manquent et dont un programme cite le nom."""
    dossier = Path(data_dir or paths.CONTENT_DATA_DIR)
    return absentes([nom for nom in non_publiees(dossier) if nom in code], dossier)


def explication(donnee: NonPubliee) -> str:
    """Pourquoi le fichier manque, puis quoi taper : le texte des labs, sur plusieurs lignes."""
    commandes = '\n'.join(f'  {commande}' for commande in donnee.obtenir)
    return (f'Le fichier {donnee.nom} n\'est pas fourni avec Quant Academy. {donnee.raison}\n'
            f'Pour l\'avoir chez toi, tape ces commandes depuis la racine du dépôt :\n{commandes}')


def note(donnee: NonPubliee) -> str:
    """La même chose en un paragraphe Markdown, sous un programme d'une leçon."""
    commandes = ', puis '.join(f'`{commande}`' for commande in donnee.obtenir)
    return (f'Ce programme lit `{donnee.nom}`, qui n\'est pas fourni avec Quant Academy : le projet n\'a pas le droit '
            f'de redistribuer ces données. Pour le lancer chez toi, tape depuis la racine du dépôt {commandes} : le '
            'fichier arrive dans `academy/content/data/`.')


# --- Le téléchargement ------------------------------------------------------------------------------

def _cours_yahoo(ticker: str, debut: str, fin: str) -> Any:
    """Clôtures cotées et dividendes de Yahoo Finance, du `debut` au `fin` inclus (colonnes Close et Dividends)."""
    try:
        import pandas as pd
        import yfinance as yf
    except ImportError as exc:
        raise DonneesError(f'Il manque la bibliothèque {exc.name} : python -m pip install yfinance') from None
    apres = (pd.Timestamp(fin) + pd.Timedelta(days=1)).strftime('%Y-%m-%d')      # yfinance exclut la date de fin
    try:
        table = yf.Ticker(ticker).history(start=debut, end=apres, auto_adjust=False)
    except Exception as exc:
        raise DonneesError(f'Yahoo Finance n\'a pas répondu pour {ticker} ({type(exc).__name__} : {exc}). '
                           'Vérifie ta connexion, puis réessaie plus tard.') from None
    if table is None or table.empty or 'Close' not in table:
        raise DonneesError(f'Yahoo Finance n\'a rien renvoyé pour {ticker}. Vérifie ta connexion, puis réessaie '
                           'plus tard : le site limite le nombre de demandes.')
    table = table[table['Close'].notna()]
    dividendes = table['Dividends'] if 'Dividends' in table else 0.0
    cours = pd.DataFrame({'Close': table['Close'].astype(float).round(4), 'Dividends': dividendes})
    cours.index = pd.DatetimeIndex([jour.date() for jour in table.index], name='date')
    return cours.sort_index()


def _ajuster(cours: Any) -> Any:
    """Cours ajustés : avant chaque dividende D, tous les cours sont multipliés par 1 - D / clôture de la veille."""
    ajustes = cours['Close'].copy()
    for rang, dividende in enumerate(cours['Dividends']):
        if rang and dividende > 0:
            ajustes.iloc[:rang] *= 1 - dividende / cours['Close'].iloc[rang - 1]
    return ajustes


def _controler(nom: str, serie: Any, reperes: Any) -> None:
    """Refuse une série incomplète ou différente de celle des cours : mieux vaut pas de fichier qu'un faux."""
    if len(serie) != _LIGNES[nom]:
        raise DonneesError(f'{nom} : {len(serie)} cours reçus au lieu de {_LIGNES[nom]} ; fichier non écrit.')
    for jour, attendu in reperes.items():
        obtenu = float(serie.get(jour, float('nan')))
        if not abs(obtenu / float(attendu) - 1) <= _ECART_MAX:
            raise DonneesError(f'{nom} : {obtenu:.2f} le {jour:%Y-%m-%d}, au lieu de {float(attendu):.2f} dans '
                               f'{_REPERES[nom]} ; fichier non écrit.')


def telecharger(nom: str, data_dir: Path | None = None, *,
                cours: Callable[[str, str, str], Any] = _cours_yahoo) -> str:
    """Texte CSV du fichier `nom`, téléchargé puis contrôlé ; n'écrit rien."""
    dossier = Path(data_dir or paths.CONTENT_DATA_DIR)
    try:
        import pandas as pd

        from academy.tools import freeze_data
    except ImportError as exc:
        raise DonneesError(f'Il manque la bibliothèque {exc.name} : python -m pip install yfinance') from None
    recettes = {ligne[0]: ligne for ligne in freeze_data.SERIES_JOURNALIERES}
    if nom not in recettes or nom not in _REPERES:
        raise DonneesError(f'{nom} : cette commande ne sait pas le télécharger (voir {LISTE}).')
    _, _, ticker, colonne, decimales, debut, fin = recettes[nom]
    recus = cours(ticker, debut, fin).loc[debut:fin]
    serie = recus['Close']
    reperes = pd.read_csv(dossier / _REPERES[nom], parse_dates=['date'], index_col='date').iloc[:, 0].loc[debut:fin]
    if nom in _AJUSTES and len(serie):
        serie = _ajuster(recus)
        serie *= float(reperes.iloc[-1]) / float(serie.iloc[-1])
        decimales = _AJUSTES[nom]
    _controler(nom, serie, reperes)
    return freeze_data._csv_dates(serie, colonne, decimales)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog='python -m academy.tools.donnees',
        description='Télécharge chez toi, depuis Yahoo Finance, les données que Quant Academy n\'a pas le droit '
                    'de redistribuer. Usage personnel : ne les republie pas.',
    )
    parser.add_argument('--liste', action='store_true', help='dit quels fichiers sont là, sans rien télécharger')
    args = parser.parse_args(argv)
    dossier = Path(paths.CONTENT_DATA_DIR)
    code = 0
    try:
        liste = non_publiees(dossier)
        for donnee in liste.values():
            chemin = dossier / donnee.nom
            if chemin.is_file():
                print(f'{donnee.nom} : déjà là, rien à faire.')
            elif args.liste:
                print(f'{donnee.nom} : absent. {donnee.contenu} {donnee.raison}')
            else:
                try:
                    texte = telecharger(donnee.nom, dossier)
                except DonneesError as exc:
                    print(f'{donnee.nom} : {exc.message}', file=sys.stderr)
                    code = 1
                    continue
                chemin.write_text(texte, encoding='utf-8', newline='\n')
                print(f'{donnee.nom} : écrit dans {dossier} ({len(texte.splitlines()) - 1} cours). '
                      'Usage personnel : ne le republie pas.')
    except DonneesError as exc:
        print(exc.message, file=sys.stderr)
        return 1
    return code


if __name__ == '__main__':
    sys.exit(main())
