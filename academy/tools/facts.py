from __future__ import annotations

# Recettes des faits de academy/content/data/faits.toml (SPEC §3.11, règle E052).
#
# RECIPES['<id>'] recalcule la valeur d'un fait à partir des CSV gelés de content/data/ ; l'argument
# est le dossier qui contient ces CSV (CONTENT_DATA_DIR). La valeur rendue n'est pas arrondie :
# tests/academy/test_faits.py vérifie que |recette - valeur| <= tolerance pour chaque fait.
# Outil d'auteur et de test : l'application ne l'importe jamais.
#
# Pièges pandas 3 : lire les dates avec parse_dates=['date'] ; dropna() avant pct_change() ;
# Series.std() divise par n - 1.
#
# Un fait tiré d'un fichier non publié (non_publiees.toml) n'est pas recalculé quand ce fichier manque.
#
# Usage : python -m academy.tools.facts   (affiche chaque fait, sa recette et l'écart)

import math
import sys
import tomllib
from collections.abc import Callable, Sequence
from fractions import Fraction
from pathlib import Path

import pandas as pd

from academy import paths
from academy.tools import donnees

FAITS_TOML = 'faits.toml'


def _serie(d: Path, fichier: str) -> pd.Series:
    """Unique colonne de valeurs d'un CSV `date,<colonne>`, indexée par des dates."""
    df = pd.read_csv(d / fichier, parse_dates=['date'], index_col='date', encoding='utf-8')
    return df.iloc[:, 0].dropna()


def _rendements_spy_2025(d: Path) -> pd.Series:
    """Rendements journaliers simples de SPY en 2025 (250 valeurs, en décimal)."""
    return _serie(d, 'spy_2025.csv').pct_change().dropna()


def _variation_pct(d: Path, fichier: str, debut: str, fin: str) -> float:
    s = _serie(d, fichier)
    return (s.loc[fin] / s.loc[debut] - 1) * 100


def _poste(d: Path, ticker: str, exercice: int, poste: str) -> float:
    df = pd.read_csv(d / 'comptes_exemples.csv', encoding='utf-8')
    ligne = df[(df['ticker'] == ticker) & (df['exercice'] == exercice) & (df['poste'] == poste)]
    return float(ligne['valeur'].iloc[0])


# --- SPY : cours ajustés et taux annuel moyen ----------------------------------------------

def spy_cours_2015_12_31(d: Path) -> float:
    return float(_serie(d, 'spy_fin_annee.csv').loc['2015-12-31'])


def spy_cours_2024_12_31(d: Path) -> float:
    return float(_serie(d, 'spy_fin_annee.csv').loc['2024-12-31'])


def spy_cours_2025_12_31(d: Path) -> float:
    return float(_serie(d, 'spy_fin_annee.csv').loc['2025-12-31'])


def spy_cagr_2015_2025_pct(d: Path) -> float:
    s = _serie(d, 'spy_fin_annee.csv')
    return ((s.loc['2025-12-31'] / s.loc['2015-12-31']) ** (1 / 10) - 1) * 100


def spy_var_2025_pct(d: Path) -> float:
    return _variation_pct(d, 'spy_fin_annee.csv', '2024-12-31', '2025-12-31')


def spy_var_2025_eur_pct(d: Path) -> float:
    spy, eur = _serie(d, 'spy_fin_annee.csv'), _serie(d, 'eurusd_fin_annee.csv')
    en_euros = spy / eur          # cours en EUR = cours en USD / (USD pour 1 EUR), dates communes
    return (en_euros.loc['2025-12-31'] / en_euros.loc['2024-12-31'] - 1) * 100


# --- EUR/USD -----------------------------------------------------------------------------

def eurusd_fin_2024(d: Path) -> float:
    return float(_serie(d, 'eurusd_fin_annee.csv').loc['2024-12-31'])


def eurusd_fin_2025(d: Path) -> float:
    return float(_serie(d, 'eurusd_fin_annee.csv').loc['2025-12-31'])


def eurusd_var_2025_pct(d: Path) -> float:
    return _variation_pct(d, 'eurusd_fin_annee.csv', '2024-12-31', '2025-12-31')


# --- SPY : statistiques des rendements journaliers de 2025 ----------------------------------

def spy_2025_nb_rendements(d: Path) -> float:
    return float(len(_rendements_spy_2025(d)))


def spy_2025_moyenne_pct(d: Path) -> float:
    return _rendements_spy_2025(d).mean() * 100


def spy_2025_ecart_type_pct(d: Path) -> float:
    return _rendements_spy_2025(d).std() * 100          # ddof = 1 : division par n - 1


def spy_2025_vol_annualisee_pct(d: Path) -> float:
    return _rendements_spy_2025(d).std() * math.sqrt(252) * 100


def spy_2025_min_pct(d: Path) -> float:
    return _rendements_spy_2025(d).min() * 100           # séance du 2025-04-04


def spy_2025_max_pct(d: Path) -> float:
    return _rendements_spy_2025(d).max() * 100           # séance du 2025-04-09


def spy_2025_somme_rendements_pct(d: Path) -> float:
    return _rendements_spy_2025(d).sum() * 100


# --- SPY : séances de 2025 et second semestre (contrôles de PRJ-M01) -------------------------

def spy_2025_nb_baisses(d: Path) -> float:
    return float((_rendements_spy_2025(d) < 0).sum())     # rendements strictement négatifs


def spy_2025_nb_hors_2pct(d: Path) -> float:
    return float((_rendements_spy_2025(d).abs() > 0.02).sum())


def spy_2025_s2_moyenne_pct(d: Path) -> float:
    return _rendements_spy_2025(d).loc['2025-07-01':].mean() * 100     # 128 séances


def spy_2025_s2_ecart_type_pct(d: Path) -> float:
    return _rendements_spy_2025(d).loc['2025-07-01':].std() * 100      # ddof = 1


def spy_2025_s2_vol_annualisee_pct(d: Path) -> float:
    return _rendements_spy_2025(d).loc['2025-07-01':].std() * math.sqrt(252) * 100


def spy_base100_2025_06_30(d: Path) -> float:
    s = _serie(d, 'spy_2025.csv')
    return float(100 * s.loc['2025-06-30'] / s.loc['2024-12-31'])


def spy_var_s2_2025_pct(d: Path) -> float:
    return _variation_pct(d, 'spy_2025.csv', '2025-06-30', '2025-12-31')


# --- S&P 500 et CAC 40 : niveaux et variations annuelles ----------------------------------

def sp500_fin_2021(d: Path) -> float:
    return float(_serie(d, 'sp500_fin_annee.csv').loc['2021-12-31'])


def sp500_fin_2022(d: Path) -> float:
    return float(_serie(d, 'sp500_fin_annee.csv').loc['2022-12-30'])


def sp500_fin_2023(d: Path) -> float:
    return float(_serie(d, 'sp500_fin_annee.csv').loc['2023-12-29'])


def sp500_fin_2024(d: Path) -> float:
    return float(_serie(d, 'sp500_fin_annee.csv').loc['2024-12-31'])


def sp500_fin_2025(d: Path) -> float:
    return float(_serie(d, 'sp500_fin_annee.csv').loc['2025-12-31'])


def sp500_var_2022_pct(d: Path) -> float:
    return _variation_pct(d, 'sp500_fin_annee.csv', '2021-12-31', '2022-12-30')


def sp500_var_2023_pct(d: Path) -> float:
    return _variation_pct(d, 'sp500_fin_annee.csv', '2022-12-30', '2023-12-29')


def sp500_var_2024_pct(d: Path) -> float:
    return _variation_pct(d, 'sp500_fin_annee.csv', '2023-12-29', '2024-12-31')


def sp500_var_2025_pct(d: Path) -> float:
    return _variation_pct(d, 'sp500_fin_annee.csv', '2024-12-31', '2025-12-31')


def sp500_var_2022_2023_pct(d: Path) -> float:
    return _variation_pct(d, 'sp500_fin_annee.csv', '2021-12-31', '2023-12-29')


def cac40_fin_2024(d: Path) -> float:
    return float(_serie(d, 'cac40_fin_annee.csv').loc['2024-12-31'])


def cac40_fin_2025(d: Path) -> float:
    return float(_serie(d, 'cac40_fin_annee.csv').loc['2025-12-31'])


def cac40_var_2025_pct(d: Path) -> float:
    return _variation_pct(d, 'cac40_fin_annee.csv', '2024-12-31', '2025-12-31')


# --- S&P 500 : crise de 2007-2009 ----------------------------------------------------------

def sp500_pic_2007_10_09(d: Path) -> float:
    s = _serie(d, 'sp500_2007_2013.csv')
    return float(s.loc[:'2008-12-31'].max())             # plus haut de clôture, le 2007-10-09


def sp500_creux_2009_03_09(d: Path) -> float:
    s = _serie(d, 'sp500_2007_2013.csv')
    return float(s.min())                                # plus bas de clôture, le 2009-03-09


def sp500_baisse_2007_2009_pct(d: Path) -> float:
    s = _serie(d, 'sp500_2007_2013.csv')
    return (s / s.cummax() - 1).min() * 100               # plus forte baisse depuis un plus haut


def sp500_hausse_pour_effacer_pct(d: Path) -> float:
    s = _serie(d, 'sp500_2007_2013.csv')
    return (1 / (1 + (s / s.cummax() - 1).min()) - 1) * 100


# --- Comptes de LVMH (millions d'euros) -----------------------------------------------------

def lvmh_ca_2023_meur(d: Path) -> float:
    return _poste(d, 'MC.PA', 2023, 'chiffre_affaires')


def lvmh_resultat_net_2023_meur(d: Path) -> float:
    return _poste(d, 'MC.PA', 2023, 'resultat_net')


def lvmh_marge_nette_2023_pct(d: Path) -> float:
    return _poste(d, 'MC.PA', 2023, 'resultat_net') / _poste(d, 'MC.PA', 2023, 'chiffre_affaires') * 100


# --- Constantes physiques (PHYS-101) : valeurs exactes par définition ou nominales -------------
# constantes_physiques.csv : `date` est la date de vérification de la source, `source` un id de
# references.toml. Les valeurs sont lues en chaînes et calculées en fractions exactes.

def _constante(d: Path, nom: str) -> Fraction:
    df = pd.read_csv(d / 'constantes_physiques.csv', dtype=str, encoding='utf-8')
    return Fraction(df.loc[df['constante'] == nom, 'valeur'].iloc[0])


def vitesse_lumiere_m_s(d: Path) -> float:
    return float(_constante(d, 'vitesse_lumiere'))


def frequence_cesium_hz(d: Path) -> float:
    return float(_constante(d, 'frequence_cesium'))


def unite_astronomique_m(d: Path) -> float:
    return float(_constante(d, 'unite_astronomique'))


def annee_julienne_s(d: Path) -> float:
    return float(_constante(d, 'jours_annee_julienne') * _constante(d, 'secondes_par_jour'))


def annee_lumiere_m(d: Path) -> float:
    return float(_constante(d, 'vitesse_lumiere') * _constante(d, 'jours_annee_julienne')
                 * _constante(d, 'secondes_par_jour'))


def temps_lumiere_ua_s(d: Path) -> float:
    return float(_constante(d, 'unite_astronomique') / _constante(d, 'vitesse_lumiere'))


def temps_lumiere_lune_s(d: Path) -> float:
    return float(_constante(d, 'demi_grand_axe_lune') * 1000 / _constante(d, 'vitesse_lumiere'))


def distance_terre_lune_km(d: Path) -> float:
    return float(_constante(d, 'demi_grand_axe_lune'))


def rayon_terre_nominal_m(d: Path) -> float:
    return float(_constante(d, 'rayon_terre_equatorial_nominal'))


def rayon_soleil_nominal_m(d: Path) -> float:
    return float(_constante(d, 'rayon_soleil_nominal'))


def rayon_jupiter_nominal_m(d: Path) -> float:
    return float(_constante(d, 'rayon_jupiter_equatorial_nominal'))


def livre_force_n(d: Path) -> float:
    return float(_constante(d, 'livre') * _constante(d, 'pesanteur_normale'))


def bolt_vitesse_moyenne_m_s(d: Path) -> float:
    return 100 / float(_constante(d, 'record_100m_hommes'))


def tgv_2001_vitesse_moyenne_km_h(d: Path) -> float:
    return float(_constante(d, 'tgv_endurance_2001_distance') / _constante(d, 'tgv_endurance_2001_duree') * 60)


def vitesse_rotation_equateur_km_h(d: Path) -> float:
    """Tour de l'équateur en 24 h ; un tour en 23 h 56 min donnerait environ 1 674 km/h."""
    return 2 * math.pi * float(_constante(d, 'rayon_terre_equatorial_nominal')) / 1000 / 24


def voyager1_jour_lumiere_suivant_ans(d: Path) -> float:
    secondes = _constante(d, 'distance_voyager1_jour_lumiere') / _constante(d, 'voyager1_vitesse_soleil')
    return float(secondes / (_constante(d, 'jours_annee_julienne') * _constante(d, 'secondes_par_jour')))


def pesanteur_lune_m_s2(d: Path) -> float:
    return float(_constante(d, 'pesanteur_surface_lune'))


def breme_duree_chute_s(d: Path) -> float:
    return math.sqrt(2 * float(_constante(d, 'tour_breme_hauteur_chute')) / float(_constante(d, 'pesanteur_normale')))


def breme_vitesse_arrivee_km_h(d: Path) -> float:
    g = float(_constante(d, 'pesanteur_normale'))
    return math.sqrt(2 * g * float(_constante(d, 'tour_breme_hauteur_chute'))) * 3.6


def apollo15_duree_chute_s(d: Path) -> float:
    h, g = float(_constante(d, 'apollo15_hauteur_lacher')), float(_constante(d, 'pesanteur_surface_lune'))
    return math.sqrt(2 * h / g)


def iode_131_periode_jours(d: Path) -> float:
    return float(_constante(d, 'iode_131_periode'))


# --- MATH-102 : taux, inflation et rendements logarithmiques -----------------------------------
# constantes_finance.csv : mêmes colonnes que constantes_physiques.csv (taux annoncés, règles de jeu).

def _constante_finance(d: Path, nom: str) -> Fraction:
    df = pd.read_csv(d / 'constantes_finance.csv', dtype=str, encoding='utf-8')
    return Fraction(df.loc[df['constante'] == nom, 'valeur'].iloc[0])


def livret_a_taux_aout_2026_pct(d: Path) -> float:
    return float(_constante_finance(d, 'livret_a_taux_aout_2026'))


def livret_a_doublement_ans(d: Path) -> float:
    return math.log(2) / math.log(1 + float(_constante_finance(d, 'livret_a_taux_aout_2026')) / 100)


def inflation_france_2022_pct(d: Path) -> float:
    return float(_constante_finance(d, 'inflation_france_moyenne_2022'))


def inflation_france_2023_pct(d: Path) -> float:
    return float(_constante_finance(d, 'inflation_france_moyenne_2023'))


def inflation_france_2024_pct(d: Path) -> float:
    return float(_constante_finance(d, 'inflation_france_moyenne_2024'))


def inflation_france_2025_pct(d: Path) -> float:
    return float(_constante_finance(d, 'inflation_france_moyenne_2025'))


def inflation_france_2022_2025_pct(d: Path) -> float:
    coefficient = Fraction(1)
    for annee in range(2022, 2026):
        coefficient *= 1 + _constante_finance(d, f'inflation_france_moyenne_{annee}') / 100
    return float((coefficient - 1) * 100)


def spy_2025_log_rendement_pct(d: Path) -> float:
    s = _serie(d, 'spy_2025.csv')
    return sum(math.log(b / a) for a, b in zip(s.iloc[:-1], s.iloc[1:])) * 100


def sp500_hausse_2008_10_13_pct(d: Path) -> float:
    return _rendements_sp500_crise(d).max() * 100        # plus forte hausse, le 2008-10-13


def sp500_log_2008_10_13_pct(d: Path) -> float:
    s = _serie(d, 'sp500_2007_2013.csv')
    return math.log(s.loc['2008-10-13'] / s.loc['2008-10-10']) * 100


# --- PROB-101 : jeux de hasard et fréquences de marché -----------------------------------------

def _rendements_sp500_crise(d: Path) -> pd.Series:
    """Rendements journaliers simples du S&P 500 de 2007 à 2013 (1761 valeurs, en décimal)."""
    return _serie(d, 'sp500_2007_2013.csv').pct_change().dropna()


def _part_sachant_pct(evenement: pd.Series, veille: bool) -> float:
    """Part (en %) des séances où l'événement a lieu parmi celles où il valait `veille` la veille."""
    jour, avant = evenement.iloc[1:].to_numpy(), evenement.iloc[:-1].to_numpy()
    return float(jour[avant == veille].mean() * 100)


def loto_nb_combinaisons_numeros(d: Path) -> float:
    return math.comb(int(_constante_finance(d, 'loto_numeros_grille')), int(_constante_finance(d, 'loto_numeros_tires')))


def loto_nb_grilles(d: Path) -> float:
    return loto_nb_combinaisons_numeros(d) * int(_constante_finance(d, 'loto_numeros_chance'))


def roulette_proba_rouge_pct(d: Path) -> float:
    return float(_constante_finance(d, 'roulette_cases_rouges') / _constante_finance(d, 'roulette_cases') * 100)


def roulette_esperance_pct(d: Path) -> float:
    cases, plein = _constante_finance(d, 'roulette_cases'), _constante_finance(d, 'roulette_gain_numero_plein')
    rouge = 2 * _constante_finance(d, 'roulette_cases_rouges') / cases - 1
    assert rouge == (plein + 1) / cases - 1              # même espérance sur rouge et sur un numéro plein
    return float(rouge * 100)


def spy_2025_nb_hausses(d: Path) -> float:
    return int((_rendements_spy_2025(d) > 0).sum())


def sp500_2007_2013_nb_rendements(d: Path) -> float:
    return len(_rendements_sp500_crise(d))


def sp500_2007_2013_nb_hausses(d: Path) -> float:
    return int((_rendements_sp500_crise(d) > 0).sum())


def sp500_2007_2013_hausse_pct(d: Path) -> float:
    return float((_rendements_sp500_crise(d) > 0).mean() * 100)


def sp500_hausse_sachant_hausse_pct(d: Path) -> float:
    return _part_sachant_pct(_rendements_sp500_crise(d) > 0, True)


def sp500_hausse_sachant_sans_hausse_pct(d: Path) -> float:
    return _part_sachant_pct(_rendements_sp500_crise(d) > 0, False)


def sp500_2007_2013_nb_grands(d: Path) -> float:
    return int((_rendements_sp500_crise(d).abs() > 0.02).sum())


def sp500_2007_2013_grand_pct(d: Path) -> float:
    return float((_rendements_sp500_crise(d).abs() > 0.02).mean() * 100)


def sp500_grand_sachant_grand_pct(d: Path) -> float:
    return _part_sachant_pct(_rendements_sp500_crise(d).abs() > 0.02, True)


def sp500_grand_sachant_calme_pct(d: Path) -> float:
    return _part_sachant_pct(_rendements_sp500_crise(d).abs() > 0.02, False)


# --- Banque, vague 1 (FIN-102, PRO-104, PRO-107, REC-101) : impôt, TVA, délais, comptes publiés, offres lues ---

def is_taux_normal_pct(d: Path) -> float:
    return float(_constante_finance(d, 'impot_societes_taux_normal'))


def is_taux_reduit_pct(d: Path) -> float:
    return float(_constante_finance(d, 'impot_societes_taux_reduit'))


def is_plafond_taux_reduit_eur(d: Path) -> float:
    return float(_constante_finance(d, 'impot_societes_plafond_taux_reduit'))


def tva_taux_normal_pct(d: Path) -> float:
    return float(_constante_finance(d, 'tva_taux_normal'))


def delai_paiement_defaut_jours(d: Path) -> float:
    return float(_constante_finance(d, 'delai_paiement_defaut'))


def delai_paiement_max_jours(d: Path) -> float:
    return float(_constante_finance(d, 'delai_paiement_maximal_facture'))


def thermador_ca_2024_keur(d: Path) -> float:
    return float(_constante_finance(d, 'thermador_ca_2024'))


def thermador_ca_2025_keur(d: Path) -> float:
    return float(_constante_finance(d, 'thermador_ca_2025'))


def thermador_resultat_operationnel_2025_keur(d: Path) -> float:
    return float(_constante_finance(d, 'thermador_resultat_operationnel_2025'))


def thermador_resultat_net_2025_keur(d: Path) -> float:
    return float(_constante_finance(d, 'thermador_resultat_net_2025'))


def thermador_bfr_2025_pct_ca(d: Path) -> float:
    return float(_constante_finance(d, 'thermador_bfr_exploitation_2025'))


def thermador_stock_2025_jours(d: Path) -> float:
    return float(_constante_finance(d, 'thermador_stock_2025'))


def test_numerique_nb_questions(d: Path) -> float:
    return float(_constante_finance(d, 'test_numerique_questions'))


def test_numerique_duree_min(d: Path) -> float:
    return float(_constante_finance(d, 'test_numerique_duree'))


def offres_finance_nb_lues(d: Path) -> float:
    return float(_constante_finance(d, 'offres_finance_lues'))


def offres_finance_nb_tableur(d: Path) -> float:
    return float(_constante_finance(d, 'offres_finance_tableur'))


def offres_finance_nb_anglais(d: Path) -> float:
    return float(_constante_finance(d, 'offres_finance_anglais'))


def offres_finance_nb_bac4_ou_bac5(d: Path) -> float:
    return float(_constante_finance(d, 'offres_finance_bac4_ou_bac5'))


def offres_finance_nb_rythme(d: Path) -> float:
    return float(_constante_finance(d, 'offres_finance_rythme'))


def offres_finance_nb_experience(d: Path) -> float:
    return float(_constante_finance(d, 'offres_finance_experience'))


def offres_finance_nb_test_en_ligne(d: Path) -> float:
    return float(_constante_finance(d, 'offres_finance_test_en_ligne'))


def thermador_ca_var_2025_pct(d: Path) -> float:
    return float((_constante_finance(d, 'thermador_ca_2025') / _constante_finance(d, 'thermador_ca_2024') - 1) * 100)


def thermador_marge_operationnelle_2025_pct(d: Path) -> float:
    return float(_constante_finance(d, 'thermador_resultat_operationnel_2025')
                 / _constante_finance(d, 'thermador_ca_2025') * 100)


def thermador_marge_nette_2025_pct(d: Path) -> float:
    return float(_constante_finance(d, 'thermador_resultat_net_2025') / _constante_finance(d, 'thermador_ca_2025') * 100)


# --- PORT-302 : règles du Comité de Bâle, krach de 1987 ---

def bale_test_nb_jours(d: Path) -> float:
    return float(_constante_finance(d, 'bale_test_nb_jours'))


def bale_test_niveau(d: Path) -> float:
    return float(_constante_finance(d, 'bale_test_niveau'))


def bale_zone_verte_max(d: Path) -> float:
    return float(_constante_finance(d, 'bale_zone_verte_max'))


def bale_zone_rouge_min(d: Path) -> float:
    return float(_constante_finance(d, 'bale_zone_rouge_min'))


def bale_perte_moyenne_niveau(d: Path) -> float:
    return float(_constante_finance(d, 'bale_perte_moyenne_niveau'))


def dow_jones_1987_10_19_pct(d: Path) -> float:
    return float(_constante_finance(d, 'dow_jones_1987_10_19'))


RECIPES: dict[str, Callable[[Path], float]] = {
    f.__name__: f
    for f in (
        spy_cours_2015_12_31, spy_cours_2024_12_31, spy_cours_2025_12_31, spy_cagr_2015_2025_pct,
        spy_var_2025_pct, spy_var_2025_eur_pct,
        eurusd_fin_2024, eurusd_fin_2025, eurusd_var_2025_pct,
        spy_2025_nb_rendements, spy_2025_moyenne_pct, spy_2025_ecart_type_pct,
        spy_2025_vol_annualisee_pct, spy_2025_min_pct, spy_2025_max_pct,
        spy_2025_somme_rendements_pct,
        spy_2025_nb_baisses, spy_2025_nb_hors_2pct, spy_2025_s2_moyenne_pct, spy_2025_s2_ecart_type_pct,
        spy_2025_s2_vol_annualisee_pct, spy_base100_2025_06_30, spy_var_s2_2025_pct,
        sp500_fin_2021, sp500_fin_2022, sp500_fin_2023, sp500_fin_2024, sp500_fin_2025,
        sp500_var_2022_pct, sp500_var_2023_pct, sp500_var_2024_pct, sp500_var_2025_pct,
        sp500_var_2022_2023_pct,
        cac40_fin_2024, cac40_fin_2025, cac40_var_2025_pct,
        sp500_pic_2007_10_09, sp500_creux_2009_03_09, sp500_baisse_2007_2009_pct,
        sp500_hausse_pour_effacer_pct,
        lvmh_ca_2023_meur, lvmh_resultat_net_2023_meur, lvmh_marge_nette_2023_pct,
        vitesse_lumiere_m_s, frequence_cesium_hz, unite_astronomique_m, annee_julienne_s, annee_lumiere_m,
        temps_lumiere_ua_s, temps_lumiere_lune_s, distance_terre_lune_km, rayon_terre_nominal_m,
        rayon_soleil_nominal_m, rayon_jupiter_nominal_m, livre_force_n,
        bolt_vitesse_moyenne_m_s, tgv_2001_vitesse_moyenne_km_h, vitesse_rotation_equateur_km_h,
        voyager1_jour_lumiere_suivant_ans, pesanteur_lune_m_s2, breme_duree_chute_s, breme_vitesse_arrivee_km_h,
        apollo15_duree_chute_s,
        # MATH-102
        livret_a_taux_aout_2026_pct, livret_a_doublement_ans,
        inflation_france_2022_pct, inflation_france_2023_pct, inflation_france_2024_pct, inflation_france_2025_pct,
        inflation_france_2022_2025_pct, spy_2025_log_rendement_pct,
        sp500_hausse_2008_10_13_pct, sp500_log_2008_10_13_pct, iode_131_periode_jours,
        # PROB-101
        loto_nb_combinaisons_numeros, loto_nb_grilles, roulette_proba_rouge_pct, roulette_esperance_pct,
        spy_2025_nb_hausses,
        sp500_2007_2013_nb_rendements, sp500_2007_2013_nb_hausses, sp500_2007_2013_hausse_pct,
        sp500_hausse_sachant_hausse_pct, sp500_hausse_sachant_sans_hausse_pct,
        sp500_2007_2013_nb_grands, sp500_2007_2013_grand_pct,
        sp500_grand_sachant_grand_pct, sp500_grand_sachant_calme_pct,
        # Banque, vague 1
        is_taux_normal_pct, is_taux_reduit_pct, is_plafond_taux_reduit_eur, tva_taux_normal_pct,
        delai_paiement_defaut_jours, delai_paiement_max_jours,
        thermador_ca_2024_keur, thermador_ca_2025_keur, thermador_ca_var_2025_pct,
        thermador_resultat_operationnel_2025_keur, thermador_marge_operationnelle_2025_pct,
        thermador_resultat_net_2025_keur, thermador_marge_nette_2025_pct,
        thermador_bfr_2025_pct_ca, thermador_stock_2025_jours,
        test_numerique_nb_questions, test_numerique_duree_min,
        offres_finance_nb_lues, offres_finance_nb_tableur, offres_finance_nb_anglais, offres_finance_nb_bac4_ou_bac5,
        offres_finance_nb_rythme, offres_finance_nb_experience, offres_finance_nb_test_en_ligne,
        bale_test_nb_jours, bale_test_niveau, bale_zone_verte_max, bale_zone_rouge_min,
        bale_perte_moyenne_niveau, dow_jones_1987_10_19_pct,
    )
}


def non_recalculables(data_dir: Path | None = None) -> dict[str, str]:
    """{fait: fichier non publié qui manque} : ces faits gardent leur valeur, sans contrôle."""
    d = data_dir or paths.CONTENT_DATA_DIR
    return {fait['id']: absents[0].nom for fait in charger_faits(d)
            if (absents := donnees.absentes(fait['fichiers'], d))}


def recalculer(data_dir: Path | None = None) -> dict[str, float]:
    """Valeur de chaque recette, non arrondie ; sans les faits dont le fichier n'est pas publié et manque."""
    d = data_dir or paths.CONTENT_DATA_DIR
    sautes = non_recalculables(d)
    return {fait_id: float(recette(d)) for fait_id, recette in RECIPES.items() if fait_id not in sautes}


def charger_faits(data_dir: Path | None = None) -> list[dict]:
    """Les tables [[fait]] de faits.toml, telles que tomllib les charge."""
    d = data_dir or paths.CONTENT_DATA_DIR
    texte = (d / FAITS_TOML).read_text(encoding='utf-8')
    return list(tomllib.loads(texte).get('fait', []))


def ecarts(data_dir: Path | None = None) -> list[str]:
    """Messages E052 en français : fait sans recette, recette sans fait, valeur hors tolérance."""
    d = data_dir or paths.CONTENT_DATA_DIR
    faits = {f['id']: f for f in charger_faits(d)}
    messages = [f'[E052] le fait {i} n\'a pas de recette.' for i in sorted(set(faits) - set(RECIPES))]
    messages += [f'[E052] la recette {i} n\'a pas de fait.' for i in sorted(set(RECIPES) - set(faits))]
    for fait_id in sorted((set(faits) & set(RECIPES)) - set(non_recalculables(d))):
        fait = faits[fait_id]
        calcule = float(RECIPES[fait_id](d))
        if abs(calcule - float(fait['valeur'])) > float(fait['tolerance']):
            messages.append(
                f'[E052] le fait {fait_id} vaut {fait["valeur"]} dans faits.toml, '
                f'la recette donne {calcule:.6f} (tolérance {fait["tolerance"]}).'
            )
    return messages


def main(argv: Sequence[str] | None = None) -> int:
    del argv
    faits = {f['id']: f for f in charger_faits()}
    for fait_id, calcule in recalculer().items():
        fait = faits.get(fait_id)
        if fait is None:
            print(f'{fait_id:32} recette {calcule:.6f}  (absent de faits.toml)')
            continue
        ecart = calcule - float(fait['valeur'])
        etat = 'ok' if abs(ecart) <= float(fait['tolerance']) else 'HORS TOLÉRANCE'
        print(f'{fait_id:32} recette {calcule:.6f}  valeur {fait["valeur"]}  écart {ecart:+.6f}  {etat}')
    for fait_id, nom in non_recalculables().items():
        print(f'{fait_id:32} non recalculé : {nom} manque (python -m academy.tools.donnees)')
    messages = ecarts()
    for message in messages:
        print(message)
    return 1 if messages else 0


if __name__ == '__main__':
    sys.exit(main())
