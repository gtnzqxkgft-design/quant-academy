from __future__ import annotations

# Data the project may not redistribute (academy/content/data/non_publiees.toml, academy/tools/donnees.py): the
# list, the command that downloads the files (no network here), and what each part says when a file is missing:
# a lab, a program of a lesson in the app, the archive of the first version. The linter (W008) is tested in
# test_content_lint.py, the facts in test_faits.py.

import importlib.util
import io
import shutil
from pathlib import Path

import pytest

pd = pytest.importorskip('pandas')

from academy import paths  # noqa: E402
from academy.engine.content import load_curriculum  # noqa: E402
from academy.lab import __main__ as lab_cli  # noqa: E402
from academy.lab import runner  # noqa: E402
from academy.tools import donnees, export_web, freeze_data  # noqa: E402

DATA = paths.CONTENT_DATA_DIR
FIXTURE_CONTENT = Path(__file__).resolve().parent / 'fixtures' / 'content'
LISTE = donnees.non_publiees(DATA)
SPY = 'spy_2025.csv'


# --- la liste et la commande --------------------------------------------------------------------------

def test_la_liste_des_donnees_non_publiees() -> None:
    assert set(LISTE) == {'spy_2025.csv', 'sp500_2007_2013.csv'} == {ligne[0] for ligne in freeze_data.SERIES_JOURNALIERES}
    for donnee in LISTE.values():
        assert 'python -m academy.tools.donnees' in donnee.obtenir
        texte = donnees.explication(donnee)
        assert donnee.nom in texte and donnee.raison in texte and all(c in texte for c in donnee.obtenir)


def test_absentes_et_citees(tmp_path: Path) -> None:
    assert donnees.non_publiees(tmp_path) == {} and donnees.absentes(['spy_2025.csv'], tmp_path) == ()    # no list
    (tmp_path / donnees.LISTE).write_text((DATA / donnees.LISTE).read_text(encoding='utf-8'), encoding='utf-8')
    assert [d.nom for d in donnees.absentes(['autre.csv', 'spy_2025.csv'], tmp_path)] == ['spy_2025.csv']
    assert [d.nom for d in donnees.citees("open('spy_2025.csv')", tmp_path)] == ['spy_2025.csv']
    (tmp_path / 'spy_2025.csv').write_text('date,SPY\n', encoding='utf-8')
    assert donnees.absentes(['spy_2025.csv'], tmp_path) == () == donnees.citees("open('spy_2025.csv')", tmp_path)
    (tmp_path / donnees.LISTE).write_text("[[donnee]]\nnom = 'a.csv'\n", encoding='utf-8')
    with pytest.raises(donnees.DonneesError, match='obtenir'):
        donnees.non_publiees(tmp_path)


def _serie_simulee(nom: str) -> tuple[pd.Series, pd.Series]:
    """A made-up daily series that goes through the published year-end values of the real one, and these values."""
    _, _, _, colonne, _, debut, fin = next(ligne for ligne in freeze_data.SERIES_JOURNALIERES if ligne[0] == nom)
    reperes = pd.read_csv(DATA / donnees._REPERES[nom], parse_dates=['date'], index_col='date').iloc[:, 0].loc[debut:fin]
    autres = pd.bdate_range(debut, fin).difference(reperes.index)[:donnees._LIGNES[nom] - len(reperes)]
    return reperes.reindex(reperes.index.union(autres)).interpolate(method='time').bfill().rename(colonne), reperes


def _recue(clotures: pd.Series) -> pd.DataFrame:
    return pd.DataFrame({'Close': clotures, 'Dividends': 0.0})


def test_ajustement_des_dividendes() -> None:
    # 100 then a dividend of 2: the price falls to 98, the adjusted return is 0
    cours = pd.DataFrame({'Close': [100.0, 98.0, 99.0], 'Dividends': [0.0, 2.0, 0.0]})
    assert donnees._ajuster(cours).tolist() == pytest.approx([98.0, 98.0, 99.0])


@pytest.mark.parametrize('nom', sorted(donnees._LIGNES))
def test_telecharger_controle_la_serie(nom: str) -> None:
    serie, reperes = _serie_simulee(nom)
    decimales = donnees._AJUSTES.get(nom, 2)
    # SPY: a later download gives lower adjusted prices, all in the same proportion
    recue = _recue(serie * 0.98 if nom in donnees._AJUSTES else serie)
    lignes = donnees.telecharger(nom, DATA, cours=lambda *_: recue).splitlines()
    assert lignes[0] == f'date,{serie.name}' and len(lignes) == donnees._LIGNES[nom] + 1
    assert lignes[-1] == f'{serie.index[-1]:%Y-%m-%d},{serie.iloc[-1]:.{decimales}f}'
    fausse = recue.copy()
    fausse.loc[reperes.index[0], 'Close'] *= 1.01
    for refusee in (recue.iloc[1:], fausse, recue.iloc[:0]):                      # incomplete, wrong, empty
        with pytest.raises(donnees.DonneesError, match='non écrit'):
            donnees.telecharger(nom, DATA, cours=lambda *_, r=refusee: r)


def test_telecharger_rend_le_fichier_gele() -> None:
    """The real files, received with lower adjusted prices, come back with the same values."""
    if donnees.absentes(LISTE, DATA):
        pytest.skip('séries non publiées absentes (python -m academy.tools.donnees)')
    for nom, facteur in (('spy_2025.csv', 0.973), ('sp500_2007_2013.csv', 1.0)):
        gelee = pd.read_csv(DATA / nom, parse_dates=['date'], index_col='date').iloc[:, 0]
        texte = donnees.telecharger(nom, DATA, cours=lambda *_, r=_recue(gelee * facteur): r)
        rendue = pd.read_csv(io.StringIO(texte), parse_dates=['date'], index_col='date').iloc[:, 0]
        assert rendue.index.equals(gelee.index) and (rendue - gelee).abs().max() < 1e-5


def test_commande_donnees_dit_ce_qui_manque(monkeypatch: pytest.MonkeyPatch, tmp_path: Path,
                                            capsys: pytest.CaptureFixture[str]) -> None:
    (tmp_path / donnees.LISTE).write_text((DATA / donnees.LISTE).read_text(encoding='utf-8'), encoding='utf-8')
    monkeypatch.setattr(donnees.paths, 'CONTENT_DATA_DIR', tmp_path)
    assert donnees.main(['--liste']) == 0
    assert 'spy_2025.csv : absent.' in capsys.readouterr().out

    def coupe(nom: str, _dossier: Path) -> str:
        if nom == 'spy_2025.csv':
            raise donnees.DonneesError('réseau coupé')
        return 'date,SP500\n2007-01-03,1416.60\n'
    monkeypatch.setattr(donnees, 'telecharger', coupe)
    assert donnees.main([]) == 1
    sortie = capsys.readouterr()
    assert 'réseau coupé' in sortie.err and 'écrit dans' in sortie.out
    assert not (tmp_path / 'spy_2025.csv').exists() and (tmp_path / 'sp500_2007_2013.csv').is_file()


# --- ce que voit l'élève quand un fichier manque --------------------------------------------------------

@pytest.fixture
def contenu(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A copy of the fixture tree, whose lab reads spy_2025.csv, with the list and without the file."""
    racine = tmp_path / 'contenu'
    shutil.copytree(FIXTURE_CONTENT, racine)
    shutil.copyfile(DATA / donnees.LISTE, racine / 'data' / donnees.LISTE)
    monkeypatch.setattr(paths, 'CONTENT_DIR', racine)
    monkeypatch.setattr(paths, 'CONTENT_DATA_DIR', racine / 'data')
    monkeypatch.setattr(paths, 'WORK_DIR', tmp_path / 'travail')
    return racine


def test_un_lab_dit_quoi_taper(contenu: Path, capsys: pytest.CaptureFixture[str]) -> None:
    lab = 'MATH-101.C1.L01'                    # its donnees.txt lists spy_2025.csv
    assert lab_cli.main(['start', lab]) == 1
    err = capsys.readouterr().err
    assert f'Le fichier {SPY} n\'est pas fourni' in err and 'signale-le' not in err
    assert all(f'  {commande}\n' in err for commande in LISTE[SPY].obtenir) and f'start {lab}' in err
    assert lab_cli.main(['check', lab]) == 1
    err = capsys.readouterr().err
    assert all(commande in err for commande in LISTE[SPY].obtenir) and f'check {lab}' in err and 'Traceback' not in err
    (contenu / 'data' / SPY).write_text('date,SPY\n2025-01-02,100.0\n', encoding='utf-8')
    assert lab_cli.main(['start', lab]) == 0 and runner.work_file(lab).is_file()


def test_un_programme_de_lecon_le_dit_dans_l_app(contenu: Path) -> None:
    curriculum = load_curriculum(contenu)
    code = f"import csv\nopen('{SPY}')"
    note = export_web.data_note(curriculum, code)
    assert f'`{SPY}`' in note and all(f'`{commande}`' in note for commande in LISTE[SPY].obtenir)
    carte = {'id': 'c', 'kind': 'python', 'body_md': '', 'code': code}
    assert export_web._with_data_note(curriculum, carte)['body_md'] == note
    assert export_web.data_note(curriculum, "open('autre.csv')") == ''
    (contenu / 'data' / SPY).write_text('date,SPY\n', encoding='utf-8')
    assert export_web.data_note(curriculum, code) == '' and export_web._with_data_note(curriculum, carte) == carte


def test_l_archive_de_la_premiere_version_ne_les_contient_pas() -> None:
    chemin = paths.ROOT / 'web' / 'build.py'
    spec = importlib.util.spec_from_file_location('web_build', chemin)
    assert spec is not None and spec.loader is not None
    build = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(build)
    noms = {fichier.name for fichier in build.collect()}
    assert not noms & set(LISTE) and {'faits.toml', donnees.LISTE, 'spy_fin_annee.csv'} <= noms
