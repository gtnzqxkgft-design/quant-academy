from __future__ import annotations

# test_faits.py (SPEC §3.11, rule E052): every fact of academy/content/data/faits.toml is recomputed
# from the frozen CSV files (read with parse_dates) by its recipe in academy/tools/facts.py and must
# equal its `valeur` within its `tolerance`. Also checks the schema of faits.toml (all fields
# required, rule E002), the coherence of `affichage` with `valeur`, the dates quoted in the
# descriptions, the format of the CSV files, and that freeze_data only reads data/.
#
# Two daily series are not published with the repository (academy/content/data/non_publiees.toml): when they
# are missing, what needs them is skipped with the reason (see test_donnees.py).

import re
import tomllib
from pathlib import Path

import pytest

pd = pytest.importorskip('pandas')

from academy import paths  # noqa: E402
from academy.tools import donnees, facts, freeze_data  # noqa: E402

DATA = paths.CONTENT_DATA_DIR
FAITS_PATH = DATA / 'faits.toml'
CHAMPS = ('id', 'description', 'fichiers', 'valeur', 'tolerance', 'affichage')
ID_RE = re.compile(r'^[a-z0-9_]+$')
DATE_RE = re.compile(r'\b(\d{4}-\d{2}-\d{2})\b')


def _charger() -> list[dict]:
    return list(tomllib.loads(FAITS_PATH.read_text(encoding='utf-8')).get('fait', []))


FAITS = _charger()
PAR_ID = {f.get('id'): f for f in FAITS}
NON_PUBLIEES = donnees.non_publiees(DATA)


def _il_faut(*noms: str) -> None:
    """Skip the test when one of these files is not published and not there."""
    absentes = donnees.absentes(noms, DATA)
    if absentes:
        pytest.skip(f'{absentes[0].nom} n\'est pas publié avec le dépôt (python -m academy.tools.donnees)')


def _nombre(valeur: object) -> bool:
    return isinstance(valeur, (int, float)) and not isinstance(valeur, bool)


def _chaines(valeur: object) -> list[str]:
    if isinstance(valeur, str):
        return [valeur]
    if isinstance(valeur, dict):
        return [s for v in valeur.values() for s in _chaines(v)]
    if isinstance(valeur, list):
        return [s for v in valeur for s in _chaines(v)]
    return []


def _lire_francais(texte: str) -> float:
    """'-5 881,63', '5\\,881{,}63', '86 153' -> float."""
    brut = texte.replace('{,}', ',').replace('\\,', '').replace(' ', '').replace(' ', '')
    brut = brut.replace('−', '-').replace(',', '.')
    return float(brut)


# --- faits.toml : fichier, schéma, identifiants ---------------------------------------------

def test_fichier_brut_utf8_sans_bom_ni_crlf_ni_tabulation() -> None:
    octets = FAITS_PATH.read_bytes()
    assert not octets.startswith(b'\xef\xbb\xbf'), 'faits.toml commence par un BOM.'
    assert b'\r' not in octets, 'faits.toml contient un retour chariot (CRLF).'
    assert b'\t' not in octets, 'faits.toml contient une tabulation.'
    octets.decode('utf-8')


def test_e002_chaque_chaine_chargee_figure_telle_quelle() -> None:
    brut = FAITS_PATH.read_text(encoding='utf-8')
    donnees = tomllib.loads(brut)
    for chaine in _chaines(donnees):
        assert chaine in brut, f'Chaîne transformée au chargement (séquence d\'échappement ?) : {chaine!r}'
        assert not re.search(r'[\x00-\x09\x0b-\x1f\x7f]', chaine), f'Caractère de contrôle dans {chaine!r}'


def test_seule_cle_de_premier_niveau_fait() -> None:
    assert set(tomllib.loads(FAITS_PATH.read_text(encoding='utf-8'))) == {'fait'}


@pytest.mark.parametrize('fait', FAITS, ids=[str(f.get('id')) for f in FAITS])
def test_schema_du_fait(fait: dict) -> None:
    assert tuple(sorted(fait)) == tuple(sorted(CHAMPS)), f'Champs attendus : {CHAMPS}, trouvés : {sorted(fait)}'
    assert isinstance(fait['id'], str) and ID_RE.match(fait['id'])
    assert isinstance(fait['description'], str) and fait['description'].strip()
    assert isinstance(fait['fichiers'], list) and fait['fichiers']
    for nom in fait['fichiers']:
        assert isinstance(nom, str) and ((DATA / nom).is_file() or nom in NON_PUBLIEES), f'Fichier absent de content/data : {nom}'
    assert _nombre(fait['valeur']), 'valeur doit être un nombre (entier ou décimal), jamais un booléen.'
    assert _nombre(fait['tolerance']) and fait['tolerance'] >= 0
    assert isinstance(fait['affichage'], list) and fait['affichage']
    assert all(isinstance(a, str) and a.strip() for a in fait['affichage'])
    assert len(set(fait['affichage'])) == len(fait['affichage']), 'affichage contient un doublon.'


def test_identifiants_uniques() -> None:
    ids = [f['id'] for f in FAITS]
    assert len(ids) == len(set(ids)), 'Identifiant de fait en double.'


def test_chaque_fait_a_une_recette_et_inversement() -> None:
    sans_recette = sorted(set(PAR_ID) - set(facts.RECIPES))
    sans_fait = sorted(set(facts.RECIPES) - set(PAR_ID))
    assert not sans_recette, f'[E052] faits sans recette : {sans_recette}'
    assert not sans_fait, f'Recettes sans fait : {sans_fait}'


# --- E052 : chaque fait recalculé depuis les CSV gelés ---------------------------------------

@pytest.mark.parametrize('fait_id', sorted(PAR_ID))
def test_fait_recalcule_dans_la_tolerance(fait_id: str) -> None:
    fait = PAR_ID[fait_id]
    _il_faut(*fait['fichiers'])
    calcule = float(facts.RECIPES[fait_id](DATA))
    assert abs(calcule - float(fait['valeur'])) <= float(fait['tolerance']), (
        f'[E052] {fait_id} : faits.toml dit {fait["valeur"]}, la recette donne {calcule:.6f} '
        f'(tolérance {fait["tolerance"]}).'
    )


def test_ecarts_vide() -> None:
    assert facts.ecarts(DATA) == []


# --- affichage : chaînes françaises cohérentes avec la valeur --------------------------------

@pytest.mark.parametrize('fait_id', sorted(PAR_ID))
def test_affichage_coherent_avec_la_valeur(fait_id: str) -> None:
    fait = PAR_ID[fait_id]
    valeur = float(fait['valeur'])
    premier = fait['affichage'][0]
    assert _lire_francais(premier) == pytest.approx(valeur, abs=1e-9), (
        f'Le premier affichage {premier!r} ne vaut pas {valeur}.'
    )
    for texte in fait['affichage']:
        assert '.' not in texte, f'{texte!r} : virgule décimale attendue, pas de point.'
        assert abs(_lire_francais(texte)) == pytest.approx(abs(valeur), abs=1e-9), (
            f'{texte!r} ne représente pas {valeur} (au signe près).'
        )
        if '{,}' in texte or '\\,' in texte:
            assert ',' not in texte.replace('{,}', '').replace('\\,', ''), f'{texte!r} : virgule nue en maths.'


# --- dates citées dans les descriptions -------------------------------------------------------

@pytest.mark.parametrize('fait_id', sorted(PAR_ID))
def test_dates_des_descriptions_presentes_dans_les_fichiers(fait_id: str) -> None:
    fait = PAR_ID[fait_id]
    _il_faut(*fait['fichiers'])
    dates_fichiers: set[str] = set()
    for nom in fait['fichiers']:
        df = pd.read_csv(DATA / nom, encoding='utf-8')
        if 'date' in df.columns:
            dates_fichiers.update(df['date'].astype(str))
    if not dates_fichiers:          # comptes annuels : pas de colonne date, l'exercice est cité
        assert re.search(r'exercice \d{4}', fait['description']), f'{fait_id} : exercice non daté.'
        return
    for jour in DATE_RE.findall(fait['description']):
        assert jour in dates_fichiers, f'{fait_id} : la date {jour} de la description est absente de {fait["fichiers"]}.'


def test_dates_des_extremes() -> None:
    _il_faut('spy_2025.csv', 'sp500_2007_2013.csv')
    serie = pd.read_csv(DATA / 'spy_2025.csv', parse_dates=['date'], index_col='date')['SPY']
    rendements = serie.dropna().pct_change().dropna()
    assert f'{rendements.idxmin():%Y-%m-%d}' == '2025-04-04'
    assert f'{rendements.idxmax():%Y-%m-%d}' == '2025-04-09'
    crise = pd.read_csv(DATA / 'sp500_2007_2013.csv', parse_dates=['date'], index_col='date')['SP500']
    assert f'{crise.loc[:"2008-12-31"].idxmax():%Y-%m-%d}' == '2007-10-09'
    assert f'{crise.idxmin():%Y-%m-%d}' == '2009-03-09'
    assert f'{(crise / crise.cummax() - 1).idxmin():%Y-%m-%d}' == '2009-03-09'


# --- fichiers CSV -------------------------------------------------------------------------------

@pytest.mark.parametrize('nom', freeze_data.FICHIERS)
def test_csv_gele(nom: str) -> None:
    _il_faut(nom)
    chemin = DATA / nom
    octets = chemin.read_bytes()
    assert not octets.startswith(b'\xef\xbb\xbf') and b'\r' not in octets and b'\t' not in octets
    assert octets.endswith(b'\n')
    octets.decode('utf-8')
    if nom == freeze_data.COMPTES_FICHIER:
        df = pd.read_csv(chemin, encoding='utf-8')
        assert list(df.columns) == ['ticker', 'exercice', 'poste', 'valeur']
        assert not df.isna().any().any()
        assert not df.duplicated(['ticker', 'exercice', 'poste']).any()
        return
    df = pd.read_csv(chemin, parse_dates=['date'], index_col='date', encoding='utf-8')
    assert isinstance(df.index, pd.DatetimeIndex), 'La colonne date doit se lire avec parse_dates.'
    assert df.shape[1] == 1 and not df.isna().any().any()
    assert df.index.is_monotonic_increasing and df.index.is_unique
    assert (df.iloc[:, 0] > 0).all()
    if nom.endswith('_fin_annee.csv'):
        assert df.index.year.is_unique and df.index.year.max() == freeze_data.DERNIERE_ANNEE


def test_spy_2025_bornes() -> None:
    _il_faut('spy_2025.csv')
    df = pd.read_csv(DATA / 'spy_2025.csv', parse_dates=['date'], index_col='date')
    assert list(df.columns) == ['SPY']
    assert f'{df.index[0]:%Y-%m-%d}' == '2024-12-31' and f'{df.index[-1]:%Y-%m-%d}' == '2025-12-31'
    assert len(df) == 251
    assert len(df.loc['2025-12']) > 0


def test_comptes_bilan_equilibre() -> None:
    df = pd.read_csv(DATA / 'comptes_exemples.csv', encoding='utf-8')
    table = df.pivot_table(index=['ticker', 'exercice'], columns='poste', values='valeur')
    ecart = table['total_actif'] - table['total_dettes'] - table['capitaux_propres_groupe'] - table['interets_minoritaires']
    assert (ecart.abs() < 0.11).all(), 'actif = dettes + capitaux propres du groupe + intérêts minoritaires'


# --- freeze_data : lecture seule de data/ -------------------------------------------------------

def _etat(dossier: Path) -> dict[str, tuple[int, int]]:
    return {str(p.relative_to(dossier)): (p.stat().st_size, p.stat().st_mtime_ns) for p in dossier.rglob('*') if p.is_file()}


def test_freeze_data_ne_modifie_pas_data() -> None:
    donnees = paths.ROOT / 'data'
    if not freeze_data.DB_PATH.is_file() or not freeze_data.PRICES_DIR.is_dir():
        pytest.skip('données suivies absentes (data/prices, data/investment.db)')
    avant = _etat(donnees)
    contenus, _ = freeze_data.construire()
    assert _etat(donnees) == avant, 'freeze_data a modifié un fichier sous data/.'
    assert set(contenus) == set(freeze_data.FICHIERS)
    for nom, texte in contenus.items():
        assert texte.splitlines()[0] in ('date,SPY', 'date,SP500', 'date,CAC40', 'date,EURUSD', 'ticker,exercice,poste,valeur'), nom


def test_freeze_data_refuse_une_sortie_sous_data() -> None:
    cible = paths.ROOT / 'data' / 'sortie_interdite'
    assert freeze_data.main(['--sortie', str(cible)]) == 2
    assert not cible.exists()


def test_freeze_data_sans_data_le_dit(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setattr(freeze_data, 'PRICES_DIR', tmp_path / 'absent')
    assert freeze_data.main(['--sortie', str(tmp_path / 'sortie')]) == 1
    assert 'academy.tools.donnees' in capsys.readouterr().out and not (tmp_path / 'sortie').exists()
