from __future__ import annotations

# test_comptes_loreal.py: the published accounts of comptes_loreal.csv (FIN-103) hold together. Each value was copied from the
# registration document of the company; these identities catch a wrong copy, a wrong sign or a missing line. The company rounds
# to 0.1 million, so a sum of n lines may differ by a few tenths.
import csv

import pytest

from academy import paths

YEARS = ('2023', '2024', '2025')
ROUNDING = 0.31


def _lines() -> dict[tuple[str, str], dict[str, str]]:
    with (paths.CONTENT_DATA_DIR / 'comptes_loreal.csv').open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    table = {(row['etat'], row['poste']): row for row in rows}
    assert len(table) == len(rows) == 136       # no line twice
    return table


@pytest.fixture(params=YEARS)
def value(request: pytest.FixtureRequest):
    table, year = _lines(), request.param

    def read(statement: str, *names: str) -> float:
        return sum(float(table[(statement, name)][year]) for name in names)
    return read


def _same(left: float, right: float) -> None:
    assert left == pytest.approx(right, abs=ROUNDING)


def test_the_balance_sheet_balances(value) -> None:
    _same(value('actif', 'actifs_non_courants', 'actifs_courants'), value('actif', 'total_actif'))
    _same(value('actif', 'ecarts_acquisition', 'autres_incorporels', 'droits_utilisation', 'immobilisations_corporelles',
                'actifs_financiers', 'titres_equivalence', 'impots_differes_actifs'), value('actif', 'actifs_non_courants'))
    _same(value('actif', 'stocks', 'clients', 'autres_actifs_courants', 'impots_actif', 'tresorerie'),
          value('actif', 'actifs_courants'))
    _same(value('passif', 'capitaux_propres', 'passifs_non_courants', 'passifs_courants'), value('passif', 'total_passif'))
    _same(value('passif', 'capital', 'primes', 'autres_reserves', 'autres_elements_resultat_global', 'resultat_net_groupe'),
          value('passif', 'capitaux_propres_groupe'))
    _same(value('passif', 'capitaux_propres_groupe', 'interets_minoritaires'), value('passif', 'capitaux_propres'))
    _same(value('passif', 'retraites', 'provisions_non_courantes', 'impots_non_courants', 'impots_differes_passifs',
                'emprunts_non_courants', 'dettes_location_non_courantes'), value('passif', 'passifs_non_courants'))
    _same(value('passif', 'fournisseurs', 'provisions_courantes', 'autres_passifs_courants', 'impots_passif',
                'emprunts_courants', 'dettes_location_courantes'), value('passif', 'passifs_courants'))
    assert value('actif', 'total_actif') == value('passif', 'total_passif')


def test_the_income_statement_adds_up(value) -> None:
    _same(value('resultat', 'chiffre_affaires', 'cout_des_ventes'), value('resultat', 'marge_brute'))
    _same(value('resultat', 'marge_brute', 'recherche_innovation', 'publi_promotion', 'commerciaux_administratifs'),
          value('resultat', 'resultat_exploitation'))
    _same(value('resultat', 'resultat_exploitation', 'autres_produits_charges'), value('resultat', 'resultat_operationnel'))
    _same(value('resultat', 'cout_endettement_brut', 'produits_tresorerie'), value('resultat', 'cout_endettement_net'))
    _same(value('resultat', 'resultat_operationnel', 'cout_endettement_net', 'autres_financiers', 'dividendes_recus'),
          value('resultat', 'resultat_avant_impot'))
    _same(value('resultat', 'resultat_avant_impot', 'impots', 'mise_en_equivalence'), value('resultat', 'resultat_net'))
    _same(value('resultat', 'resultat_net_groupe', 'resultat_net_minoritaires'), value('resultat', 'resultat_net'))


def test_the_cash_flow_statement_leads_to_the_cash_of_the_balance_sheet(value) -> None:
    _same(value('flux', 'resultat_net_groupe', 'resultat_net_minoritaires', 'amortissements_provisions', 'impots_differes',
                'actions_gratuites', 'plus_moins_values', 'autres_sans_tresorerie', 'equivalence_net_dividendes'),
          value('flux', 'marge_brute_autofinancement'))
    _same(value('flux', 'marge_brute_autofinancement', 'variation_bfr'), value('flux', 'flux_exploitation'))
    _same(value('flux', 'investissements', 'cessions_immobilisations', 'actifs_financiers', 'perimetre'),
          value('flux', 'flux_investissement'))
    _same(value('flux', 'dividendes_verses', 'augmentation_capital', 'actions_propres', 'rachat_minoritaires',
                'emprunts_court_terme', 'emprunts_long_terme', 'remboursement_long_terme', 'remboursement_location'),
          value('flux', 'flux_financement'))
    _same(value('flux', 'flux_exploitation', 'flux_investissement', 'flux_financement', 'change'),
          value('flux', 'variation_tresorerie'))
    _same(value('flux', 'tresorerie_ouverture', 'variation_tresorerie'), value('flux', 'tresorerie_cloture'))
    assert value('flux', 'tresorerie_cloture') == value('actif', 'tresorerie')
    _same(value('note', 'bfr_stocks', 'bfr_clients', 'bfr_fournisseurs', 'bfr_autres'), value('flux', 'variation_bfr'))


def test_the_result_per_share(value) -> None:
    shares = value('note', 'nombre_moyen_actions')
    diluted = shares + value('note', 'actions_gratuites_dilutives')
    for profit, base, dilution in (
            (value('resultat', 'resultat_net_groupe'), 'resultat_par_action', 'resultat_dilue_par_action'),
            (value('note', 'resultat_hors_non_recurrent'), 'resultat_hors_non_recurrent_par_action',
             'resultat_hors_non_recurrent_dilue_par_action')):
        assert round(profit * 1e6 / shares, 2) == value('resultat', base)
        assert round(profit * 1e6 / diluted, 2) == value('resultat', dilution)
    _same(value('note', 'resultat_net_groupe', 'plus_moins_values', 'depreciations', 'restructurations',
                'autres_non_recurrents', 'impot_sur_non_recurrents', 'contribution_exceptionnelle',
                'minoritaires_non_recurrents', 'impot_acquisitions'), value('note', 'resultat_hors_non_recurrent'))
    _same(-value('note', 'plus_moins_values', 'depreciations', 'restructurations', 'autres_non_recurrents'),
          value('resultat', 'autres_produits_charges'))


def test_the_same_line_says_the_same_thing_everywhere(value) -> None:
    profit = value('resultat', 'resultat_net_groupe')
    assert value('passif', 'resultat_net_groupe') == value('flux', 'resultat_net_groupe') == profit
    assert value('note', 'resultat_net_groupe') == profit
    assert value('flux', 'resultat_net_minoritaires') == value('resultat', 'resultat_net_minoritaires')
    assert value('flux', 'dividendes_recus') == value('resultat', 'dividendes_recus')


def test_goodwill_of_the_year_2025() -> None:
    table = _lines()
    price, net_assets, minority, goodwill = (
        float(table[('note', f'acquisitions_{name}')]['2025']) for name in ('prix', 'actifs_nets', 'part_minoritaires', 'ecart'))
    _same(price - (net_assets + minority), goodwill)


def test_the_equity_of_the_year_2025() -> None:
    table = _lines()
    changes = [float(row['2025']) for (statement, name), row in table.items()
               if statement == 'capitaux' and name not in ('ouverture', 'cloture')]
    opening, closing = (float(table[('capitaux', name)]['2025']) for name in ('ouverture', 'cloture'))
    assert len(changes) == 7
    _same(opening + sum(changes), closing)
    assert opening == float(table[('passif', 'capitaux_propres')]['2024'])
    assert closing == float(table[('passif', 'capitaux_propres')]['2025'])


@pytest.mark.parametrize('year', ('2024', '2025'))
def test_the_accounts_of_the_parent_company_alone(year: str) -> None:
    alone = {name: float(row[year]) for (statement, name), row in _lines().items() if statement == 'sociaux'}
    assert len(alone) == 8
    _same(alone['resultat_exploitation'] + alone['resultat_financier'], alone['courant_avant_impots'])
    _same(alone['courant_avant_impots'] + alone['exceptionnel'] + alone['participation'] + alone['impots'], alone['resultat_net'])
    assert alone['chiffre_affaires'] < 0.2 * float(_lines()[('resultat', 'chiffre_affaires')][year])


def test_cash_carries_over_from_one_year_to_the_next() -> None:
    table = _lines()
    for before, after in (('2023', '2024'), ('2024', '2025')):
        assert table[('flux', 'tresorerie_ouverture')][after] == table[('flux', 'tresorerie_cloture')][before]
