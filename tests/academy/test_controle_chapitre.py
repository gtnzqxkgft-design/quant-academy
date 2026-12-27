from __future__ import annotations

# Le contrôle de forme laisse passer un chapitre relu, et dit ce qui manque à un chapitre appauvri.

import shutil

import pytest

from academy.tools import controle_chapitre as outil


@pytest.mark.parametrize('chapitre', ['FIN-103/C4', 'FIN-104/C2', 'FIN-104/C3', 'FIN-104/C4', 'MATH-103/C2'])
def test_un_chapitre_relu_passe(chapitre: str, capsys: pytest.CaptureFixture[str]) -> None:
    assert outil.main([chapitre]) == 0, capsys.readouterr().out


def test_un_chapitre_appauvri_est_refuse(tmp_path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    dossier = tmp_path / 'FIN-104' / 'C3'
    shutil.copytree(outil.RACINE / 'FIN-104' / 'C3', dossier)
    cartes = (dossier / 'cartes.md').read_text(encoding='utf-8')
    (dossier / 'cartes.md').write_text(cartes.replace(':::manipuler ', ':::carte ').replace('## Comme en entretien', '## Suite'), encoding='utf-8')
    questions = (dossier / 'cartes.toml').read_text(encoding='utf-8')
    lignes = ["retour = \'\'\'Relis la leçon.\'\'\'" if ligne.startswith('retour = ') and ligne.endswith("\'\'\'") else ligne for ligne in questions.splitlines()]
    (dossier / 'cartes.toml').write_text('\n'.join(lignes) + '\n', encoding='utf-8')
    monkeypatch.setattr(outil, 'RACINE', tmp_path)
    assert outil.main(['FIN-104/C3', 'FIN-104/C9']) == 1
    said = capsys.readouterr().out
    assert '« manipuler » : 0' in said
    assert 'dernière section' in said
    assert 'Relis la leçon.' in said
    assert 'FIN-104/C9 : cartes.md introuvable' in said


def test_une_question_ne_revient_pas_a_l_identique(tmp_path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    dossier = tmp_path / 'FIN-104' / 'C2'
    shutil.copytree(outil.RACINE / 'FIN-104' / 'C2', dossier)
    cartes = (dossier / 'cartes.md').read_text(encoding='utf-8')
    (dossier / 'cartes.md').write_text(cartes.replace('refs=K33', 'refs=K12'), encoding='utf-8')
    quiz = (dossier / 'quiz.toml').read_text(encoding='utf-8')
    (dossier / 'quiz.toml').write_text(quiz.replace("ca = '400', c = '220', r = '45'", "ca = '500', c = '300', r = '40'"), encoding='utf-8')
    monkeypatch.setattr(outil, 'RACINE', tmp_path)
    assert outil.main(['FIN-104/C2']) == 1
    said = capsys.readouterr().out
    assert 'K12 : posée 2 fois' in said
    assert 'Q01 : reprend les nombres de K06' in said
