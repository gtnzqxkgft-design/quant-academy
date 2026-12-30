from __future__ import annotations

# Linter tests (SPEC §11.5): a complete, lint-clean content tree is built in a temporary folder,
# then each test breaks it in one place and checks the rule code. Code that runs child processes
# (E040 lab runs, E051, E052 recipes) is tested with execute=True, everything else with
# execute=False. The real content tree has its own test, test_real_content_tree_clean, which can be
# deselected while content is being written (-k "not real_content").

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from academy import paths
from academy.engine import content, grading, rules
from academy.tools import blind_key, katex_macros, new_module, validate

M = 'MATH-101'
S1, S2, S3 = f'{M}:calcul', f'{M}:produits', f'{M}:ordres'
SKILLS = (S1, S2, S3)
REPO_ROOT = Path(__file__).resolve().parents[2]


# --- Builder of the clean tree --------------------------------------------------------------------------

def _w(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8', newline='\n')


REGISTRIES = {
    'departements.toml': """[[departement]]
id = 'MATH'
numero = 1
titre = 'Mathematical Sciences'
objectif = '''Mathématiques de base.'''
piste = 'maths'
separe = false

[[departement.matiere]]
id = 'MATH.algebre'
titre = '''Algèbre'''
""",
    'calendrier.toml': """[[jalon]]
id = 'JAL-M18'
mois = 18
titre = '''Choix d'une stratégie'''
""",
    'references.toml': """[[reference]]
id = 'ref-a'
type = 'livre'
titre = '''Manuel de calcul'''
institution = 'OpenStax'
auteurs = 'Auteur Un'
url = 'https://example.org/manuel'
verifie_le = '2026-12-01'
note = '''Vérifiée.'''
""",
    'erreurs.toml': """[[famille]]
id = 'calcul'
titre = '''Erreur de calcul'''

[[famille]]
id = 'methode'
titre = '''Méthode inadaptée'''
""",
    'data/faits.toml': """[[fait]]
id = 'nb_lignes'
description = '''Nombre de lignes de données de serie.csv.'''
fichiers = ['serie.csv']
valeur = 3
tolerance = 0
affichage = ['3']
""",
    'data/serie.csv': 'date,prix\n2025-01-02,100\n2025-01-03,101\n2025-01-06,102\n',
}

UNVERIFIED_REFERENCE = """
[[reference]]
id = 'ref-b'
type = 'livre'
titre = '''Manuel non vérifié'''
institution = ''
auteurs = 'Auteur Deux'
url = ''
verifie_le = ''
note = ''
"""


# First month of each phase in the fixture tree (the former semester boundaries: phases have no fixed months since the
# merged curriculum, DECISIONS.md point 6; any month from 1 to rules.CURRICULUM_MONTHS is valid for any phase).
_FIXTURE_FIRST_MONTH = {1: 1, 2: 7, 3: 13, 4: 19, 5: 25, 6: 28}


def fiche(module_id: str, *, statut: str = 'fiche', evaluation: str = 'examen', prerequis: str = '[]',
          critiques: str = '[]', heures: int = 10, mois: tuple[int, int] | None = None, matiere: str | None = None,
          references: str = "['ref-a']", departement: str | None = None, projet_id: str = 'PRJ-M01',
          chapitre_objectifs: str = "['''Premier objectif.''', '''Second objectif.''']", titre: str = "'''Calcul'''",
          extra_top: str = '') -> str:
    prefix, number = module_id.split('-')
    semestre = int(number[0])
    first = _FIXTURE_FIRST_MONTH[semestre]
    debut, fin = mois or (first, first)
    department = departement or prefix
    return f"""id = '{module_id}'
titre = {titre}
departement = '{department}'
matiere = '{matiere or department + '.algebre'}'
niveau = 'fondamental'
semestre = {semestre}
mois_debut = {debut}
mois_fin = {fin}
heures = {heures}
statut = '{statut}'
evaluation = '{evaluation}'
optionnel = false
prerequis = {prerequis}
prerequis_critiques = {critiques}
{extra_top}objectifs = [
  '''Calculer une somme sans erreur.''',
  '''Calculer un produit sans erreur.''',
  '''Comparer deux nombres.''',
]
theorie = [
  '''Sommes et produits de nombres réels.''',
  '''Ordre sur les réels.''',
]
demonstrations = [
  '''Commutativité de l'addition, par comptage.''',
]
references = {references}

[projet]
titre = '''Moyenne d'une série'''
id = '{projet_id}'

[[competence]]
id = '{module_id}:calcul'
titre = '''Calculer une somme'''
critique = true

[[competence]]
id = '{module_id}:produits'
titre = '''Calculer un produit'''
critique = false

[[competence]]
id = '{module_id}:ordres'
titre = '''Comparer deux nombres'''
critique = false

[[chapitre]]
id = '{module_id}.C1'
titre = '''Sommes, produits et ordre'''
duree_min = 120
objectifs = {chapitre_objectifs}
competences = ['{module_id}:calcul', '{module_id}:produits', '{module_id}:ordres']
"""


LESSON = """## Sommes et produits {#S1}

:::presentation
Ce chapitre fixe les règles de calcul utilisées dans tout le module.
:::

:::objectifs
- Calculer une somme et un produit sans erreur.
- Vérifier un résultat par un ordre de grandeur.
:::

:::definition id=def-somme titre="Somme"
La somme de $a$ et $b$ est le nombre $a + b$.
:::

:::propriete id=prop-comm titre="Commutativité"
Pour tous réels $a$ et $b$ : $a + b = b + a$.
:::

:::demonstration de=prop-comm
On compte les mêmes unités dans les deux ordres.
:::

:::point id=P1 type=nombre reponse="5"
Combien vaut $2 + 3$ ?
:::

:::exemple titre="Une somme"
Calcule $4 + 5$.

--- solution ---

$4 + 5 = 9$.
:::

## Données réelles {#S2}

:::finance faits="nb_lignes"
Le fichier de test contient 3 cours de clôture.
:::

:::python
```python
print(1 + 2)
```
```sortie
3
```
:::

:::point id=P2 type=nombre reponse="12"
Combien vaut $3 \\times 4$ ?
:::

:::exemple
Calcule $6 \\times 7$.

--- solution ---

$6 \\times 7 = 42$.
:::

:::references
- [ref-a] couvre : les règles de calcul de ce chapitre.
:::
"""


def _question(qid: str, level: int, skill: str, statement: str, a: int, b: int, *, hints: bool = False,
              renvoi: str | None = None) -> str:
    lines = [
        '[[question]]',
        f"id = '{qid}'",
        "type = 'nombre'",
        f'niveau = {level}',
        f"competences = ['{skill}']",
    ]
    if renvoi:
        lines.append(f"renvoi = '{renvoi}'")
    lines += [
        f"enonce = '''{statement} : calcule ${a} + {b}$.'''",
        f"reponse = '{a + b}'",
        f"verif = {{ calcul = '{a} + {b}' }}",
    ]
    if hints:
        lines.append("indices = ['''Additionne les deux nombres.''']")
    lines.append(f"solution = '''${a} + {b} = {a + b}$.'''")
    return '\n'.join(lines) + '\n'


def _qcm(qid: str, skill: str, statement: str, n: int, *, level: int = 1, choices: int = 3) -> str:
    out = [
        '[[question]]', f"id = '{qid}'", "type = 'qcm'", f'niveau = {level}', f"competences = ['{skill}']",
        f"enonce = '''{statement} : combien vaut $2 \\times {n}$ ?'''",
        f"solution = '''$2 \\times {n} = {2 * n}$.'''",
    ]
    for index in range(choices):
        out += ['', '[[question.choix]]', f"texte = '''${2 * n + index}$'''"]
        if index == 0:
            out.append('correct = true')
        elif index == 1:
            out += ["erreur = 'calcul:produit'", "retour = '''Relis la table de 2.'''"]
    return '\n'.join(out) + '\n'


def exercises_text() -> str:
    blocks = []
    for i in range(1, 31):
        level = 1 if i <= 6 else 2 if i <= 16 else 3 if i <= 25 else 4
        blocks.append(_question(f'{M}.C1.E{i:02d}', level, SKILLS[(i - 1) % 3], f'Exercice {i}', 10 + i, 3 * i,
                                hints=True))
    return '\n'.join(blocks)


def quiz_text() -> str:
    blocks = ['[quiz]\nduree_min = 20\nn_questions = 8\n']
    for i in range(1, 25):
        qid, skill = f'{M}.C1.Q{i:02d}', SKILLS[(i - 1) % 3]
        if i <= 4:
            blocks.append(_qcm(qid, skill, f'Quiz {i}', 10 + i))
        else:
            blocks.append(_question(qid, 1 if i <= 14 else 2, skill, f'Quiz {i}', 40 + i, 7 * i))
    return '\n'.join(blocks)


def diagnostic_text() -> str:
    return '\n'.join(_question(f'{M}.C1.D{i:02d}', 1, SKILLS[i - 1], f'Diagnostic {i}', i, 2 * i,
                               renvoi=f'{M}.C1') for i in range(1, 4))


def exam_text() -> str:
    blocks = ['[examen]\nduree_min = 120\ncalculatrice = false\n']
    levels = [1, 1, 1, 2, 2, 2, 2, 3, 3, 3]
    for i in range(1, 11):
        skill = SKILLS[(i - 1) % 3]
        block = [
            '[[question]]', f"id = '{M}.X.Q{i:02d}'", "type = 'nombre'", f'niveau = {levels[i - 1]}', 'points = 4',
            f"competences = ['{skill}']",
        ]
        for v in 'abc':
            block += [
                '', '[[question.variante]]', f"v = '{v}'",
                f"enonce = '''Examen {i}{v} : calcule $<<a>> \\times <<b>>$.'''",
                "reponse = '<<r>>'", "verif = { calcul = '<<a>>*<<b>>' }",
                "solution = '''$<<a>> \\times <<b>> = <<r>>$.'''",
            ]
            for a, b in ((i + 2, 3), (i + 3, 5)):
                block += ['[[question.variante.jeu]]', f"valeurs = {{ a = '{a}', b = '{b}', r = '{a * b}' }}"]
        blocks.append('\n'.join(block) + '\n')
    for i, level in ((1, 3), (2, 3), (3, 4)):
        block = [
            '[[question]]', f"id = '{M}.X.P{i}'", "type = 'probleme'", f'niveau = {level}', 'points = 20',
            f"competences = ['{S1}', '{S2}']",
        ]
        for v in 'abc':
            block += [
                '', '[[question.variante]]', f"v = '{v}'",
                f"enonce = '''Problème {i}{v} : un capital de $<<c>>$ EUR.'''",
                "solution = '''Voir chaque partie.'''",
                '', '[[question.variante.partie]]', "id = 'a'", "type = 'nombre'", 'points = 10',
                f"competences = ['{S1}']", "enonce = '''Calcule le double du capital.'''",
                "reponse = '<<d>>'", "verif = { calcul = '2*<<c>>' }",
                "solution = '''$2 \\times <<c>> = <<d>>$.'''",
                '', '[[question.variante.partie]]', "id = 'b'", "type = 'nombre'", 'points = 10',
                f"competences = ['{S2}']", "enonce = '''Calcule le triple du capital.'''",
                "reponse = '<<t>>'", "verif = { calcul = '3*<<c>>' }",
                "solution = '''$3 \\times <<c>> = <<t>>$.'''",
            ]
            for c in (100 * i + 10, 100 * i + 20):
                block += ['[[question.variante.jeu]]', f"valeurs = {{ c = '{c}', d = '{2 * c}', t = '{3 * c}' }}"]
        blocks.append('\n'.join(block) + '\n')
    return '\n'.join(blocks)


def module_keys_text() -> str:
    return '\n'.join(f"[[cle]]\nquestion = '{M}.C1.Q{i:02d}'\nchoix = [0]\n" for i in range(1, 5))


def initial_diagnostic_text() -> str:
    blocks = ["[diagnostic]\nid = 'DIAG-MATH'\ntitre = '''Diagnostic initial'''\ndomaine = 1\nduree_min = 30\n"
              f"modules = ['{M}']\n"]
    for i in range(1, 12):
        blocks.append(_question(f'DIAG-MATH.Q{i:02d}', 1, SKILLS[(i - 1) % 3], f'Initial {i}', 100 + i, i))
    blocks.append(_qcm('DIAG-MATH.Q12', S2, 'Initial 12', 50))
    return '\n'.join(blocks)


PROJECT = """id = 'PRJ-M01'
titre = '''Moyenne d'une série'''
type = 'mini_projet'
statut = 'redige'
mois_debut = 1
mois_fin = 1
heures = 4
modules = ['MATH-101']
description = '''Notebook qui lit une série de prix et calcule sa moyenne.'''
livrables = ['''Un notebook qui s'exécute de haut en bas.''']
donnees = ['serie.csv']
depart = ['depart.ipynb']

[[controle]]
id = 'a'
type = 'nombre'
enonce = '''Nombre de lignes de données du fichier.'''
reponse = '3'
verif = { fait = 'nb_lignes' }

[[critere]]
texte = '''Chaque chiffre cité est daté et sourcé.'''
points = 2

[[critere]]
texte = '''Chaque calcul est précédé d'une cellule qui l'explique.'''
points = 2
cle = 'documentation'

[[critere]]
texte = '''Tout réexécuter donne les mêmes chiffres.'''
points = 2
cle = 'reproductible'

[[oral]]
question = '''Pourquoi la moyenne ne suffit-elle pas ?'''

[[oral]]
question = '''Que se passe-t-il si une ligne manque ?'''

[[oral]]
question = '''Quelle ligne changerais-tu pour un autre fichier ?'''
"""

LAB = {
    'enonce.md': 'Complète le fichier pour calculer `moyenne`.\n',
    'depart.py': 'valeurs = [1, 2, 3]\nmoyenne = 0\nprint(moyenne)\n',
    'corrige.py': 'valeurs = [1, 2, 3]\nmoyenne = sum(valeurs) / len(valeurs)\nprint(moyenne)\n',
    'tests.py': ('def test_moyenne(m):\n    assert m.moyenne == 2, "La moyenne de 1, 2 et 3 vaut 2."\n\n\n'
                 'def test_affichage(sortie):\n    assert sortie.strip() == "2.0", "Le script affiche la moyenne."\n'),
    'donnees.txt': 'serie.csv\n',
}


def build_tree(root: Path) -> Path:
    for rel, text in REGISTRIES.items():
        _w(root, rel, text)
    _w(root, f'modules/{M}/module.toml', fiche(M, statut='redige', heures=20))
    _w(root, f'modules/{M}/C1/lecon.md', LESSON)
    _w(root, f'modules/{M}/C1/diagnostic.toml', diagnostic_text())
    _w(root, f'modules/{M}/C1/exercices.toml', exercises_text())
    _w(root, f'modules/{M}/C1/quiz.toml', quiz_text())
    for name, text in LAB.items():
        _w(root, f'modules/{M}/C1/L01/{name}', text)
    _w(root, f'modules/{M}/examen.toml', exam_text())
    _w(root, f'modules/{M}/cles_independantes.toml', module_keys_text())
    _w(root, 'projets/PRJ-M01.toml', PROJECT)
    _w(root, 'projets/PRJ-M01/depart.ipynb', json.dumps({'cells': [], 'metadata': {}, 'nbformat': 4,
                                                         'nbformat_minor': 5}) + '\n')
    _w(root, 'diagnostics/DIAG-MATH.toml', initial_diagnostic_text())
    _w(root, 'diagnostics/cles_independantes.toml', "[[cle]]\nquestion = 'DIAG-MATH.Q12'\nchoix = [0]\n")
    return root


def _count_rows(data_dir: Path) -> float:
    return float(len((data_dir / 'serie.csv').read_text(encoding='utf-8').strip().split('\n')) - 1)


FAKE_RECIPES = {'nb_lignes': _count_rows}


@pytest.fixture(autouse=True)
def fake_recipes(monkeypatch: pytest.MonkeyPatch, request: pytest.FixtureRequest) -> dict:
    """academy/tools/facts.py needs pandas and the real data: the built trees use a recipe of their own
    (the real content tree keeps the real recipes)."""
    recipes = dict(FAKE_RECIPES)
    if 'real_content' not in request.node.name:
        monkeypatch.setattr(validate, '_fact_recipes', lambda: recipes)
    return recipes


@pytest.fixture(scope='module', autouse=True)
def forget_tool_attributes():
    """Once this module is done, drop the tool submodules from the academy.tools namespace, so that a
    later test simulating an absent linter (sys.modules['academy.tools.validate'] = None) still sees
    `from academy.tools import validate` fail, whatever the test order."""
    yield
    import academy.tools as tools_package
    for name in ('validate', 'blind_key', 'new_module', 'katex_macros'):
        if name in vars(tools_package):
            delattr(tools_package, name)


@pytest.fixture(scope='session')
def clean_source(tmp_path_factory: pytest.TempPathFactory) -> Path:
    return build_tree(tmp_path_factory.mktemp('lint') / 'content')


@pytest.fixture
def tree(clean_source: Path, tmp_path: Path) -> Path:
    target = tmp_path / 'content'
    shutil.copytree(clean_source, target)
    return target


# --- Helpers --------------------------------------------------------------------------------------------

def edit(root: Path, rel: str, old: str, new: str, count: int = 1) -> None:
    path = root / rel
    text = path.read_text(encoding='utf-8')
    assert old in text, f'{old!r} absent de {rel}'
    path.write_text(text.replace(old, new, count), encoding='utf-8', newline='\n')


def append(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.write_text(path.read_text(encoding='utf-8') + '\n' + text, encoding='utf-8', newline='\n')


def lint(root: Path, *, execute: bool = False, module_id: str | None = None) -> list[validate.LintIssue]:
    return validate.validate(root, module_id=module_id, execute=execute)


def codes(issues: list[validate.LintIssue]) -> set[str]:
    return {issue.code for issue in issues}


def errors(issues: list[validate.LintIssue]) -> list[validate.LintIssue]:
    return [issue for issue in issues if issue.severity == 'erreur']


def show(issues: list[validate.LintIssue]) -> str:
    return '\n'.join(validate.format_issue(issue) for issue in issues)


def assert_code(issues: list[validate.LintIssue], code: str, *, path: str | None = None,
                text: str | None = None) -> validate.LintIssue:
    found = [issue for issue in issues if issue.code == code and (path is None or issue.path == path)
             and (text is None or text in issue.message)]
    assert found, f'{code} attendu ({path or "tout fichier"}, « {text or ""} »), obtenu :\n{show(issues)}'
    return found[0]


EXTRA_EXERCISE = """[[question]]
id = 'MATH-101.C1.E31'
niveau = 4
competences = ['MATH-101:calcul']
indices = ['''Relis l'énoncé.''']
solution = '''Voir le cours.'''
"""


def add_exercise(root: Path, fields: str, tail: str = '') -> None:
    """Append exercise E31 (level 4, keeps the order and the numbering) with extra fields."""
    append(root, f'modules/{M}/C1/exercices.toml', EXTRA_EXERCISE + fields.strip() + '\n' + tail)


def add_department(root: Path, dept: str, piste: str, matiere: str) -> None:
    number = {'PROB': 2, 'INFO': 3, 'FIN': 4, 'HF': 6, 'PHYS': 9}[dept]
    append(root, 'departements.toml', f"""[[departement]]
id = '{dept}'
numero = {number}
titre = '{dept}'
objectif = '''Objectif.'''
piste = '{piste}'
separe = false

[[departement.matiere]]
id = '{matiere}'
titre = '''Matière'''
""")


# --- The clean tree -------------------------------------------------------------------------------------

def test_clean_tree_loads_strictly(clean_source: Path) -> None:
    curriculum = content.load_curriculum(clean_source, strict=True)
    assert curriculum.modules[M].statut == 'redige'


def test_clean_tree_has_no_issue(tree: Path) -> None:
    issues = lint(tree)
    assert issues == [], show(issues)


def test_clean_tree_has_no_issue_with_execution(tree: Path) -> None:
    issues = lint(tree, execute=True)
    assert issues == [], show(issues)


def test_clean_tree_cli_exit_zero(tree: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert validate.main(['--racine', str(tree), '--sans-execution']) == 0
    out = capsys.readouterr().out
    assert '0 erreur(s)' in out


# --- E0xx: one broken fixture per rule ------------------------------------------------------------------

def test_e001_toml_does_not_parse(tree: Path) -> None:
    append(tree, 'references.toml', "id = = 'x'\n")
    assert_code(lint(tree), 'E001', path='references.toml')


def test_e002_backslash_in_double_quoted_string(tree: Path) -> None:
    # "\n" of "\neq" is read as a newline: the loaded string is not the text of the file.
    edit(tree, f'modules/{M}/module.toml', "titre = '''Calcul'''", 'titre = "Calcul pour $a \\neq 0$"')
    issue = assert_code(lint(tree), 'E002', path=f'modules/{M}/module.toml')
    assert issue.line == 2


def test_e003_unknown_field(tree: Path) -> None:
    edit(tree, f'modules/{M}/module.toml', "niveau = 'fondamental'", "niveau = 'fondamental'\ncouleur = 'bleu'")
    assert_code(lint(tree), 'E003', path=f'modules/{M}/module.toml')


def test_e003_quiz_with_code_question(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/quiz.toml', "id = 'MATH-101.C1.Q05'\ntype = 'nombre'",
         "id = 'MATH-101.C1.Q05'\ntype = 'code'\nlab = 'MATH-101.C1.L01'")
    assert 'E003' in codes(lint(tree))


def test_e004_top_level_key_after_table(tree: Path) -> None:
    rel = f'modules/{M}/module.toml'
    edit(tree, rel, "references = ['ref-a']\n", '')
    edit(tree, rel, "[projet]\n", "[projet]\nreferences = ['ref-a']\n")
    assert_code(lint(tree), 'E004', path=rel)


def test_e005_bom_and_crlf(tree: Path) -> None:
    path = tree / 'references.toml'
    path.write_bytes(b'\xef\xbb\xbf' + path.read_bytes())
    lesson = tree / f'modules/{M}/C1/lecon.md'
    lesson.write_bytes(lesson.read_bytes().replace(b'\n', b'\r\n'))
    issues = lint(tree)
    assert_code(issues, 'E005', path='references.toml')
    assert_code(issues, 'E005', path=f'modules/{M}/C1/lecon.md')


def test_e010_unexpected_file_and_undeclared_chapter(tree: Path) -> None:
    _w(tree, f'modules/{M}/notes.txt', 'brouillon\n')
    _w(tree, f'modules/{M}/C2/lecon.md', LESSON)
    issues = lint(tree)
    assert_code(issues, 'E010', path=f'modules/{M}/notes.txt')
    assert_code(issues, 'E010', path=f'modules/{M}/C2')


def test_e010_question_numbering_gap(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/exercices.toml', "id = 'MATH-101.C1.E30'", "id = 'MATH-101.C1.E32'")
    assert_code(lint(tree), 'E010', path=f'modules/{M}/C1/exercices.toml')


def test_e010_content_in_a_fiche_module(tree: Path) -> None:
    edit(tree, f'modules/{M}/module.toml', "statut = 'redige'", "statut = 'fiche'")
    assert_code(lint(tree), 'E010', path=f'modules/{M}/C1', text='statut fiche')


def test_e011_duplicate_reference(tree: Path) -> None:
    append(tree, 'references.toml', REGISTRIES['references.toml'])
    issue = assert_code(lint(tree), 'E011', path='references.toml')
    assert issue.line == 12


def test_e011_duplicate_question_id(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/exercices.toml', "id = 'MATH-101.C1.E30'", "id = 'MATH-101.C1.E29'")
    assert_code(lint(tree), 'E011', path=f'modules/{M}/C1/exercices.toml')


def test_e012_unknown_reference(tree: Path) -> None:
    edit(tree, f'modules/{M}/module.toml', "references = ['ref-a']", "references = ['ref-a', 'ref-inconnue']")
    issue = assert_code(lint(tree), 'E012', path=f'modules/{M}/module.toml', text='ref-inconnue')
    assert issue.line > 0


def test_e012_unknown_error_family_and_skill(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/quiz.toml', "erreur = 'calcul:produit'", "erreur = 'inconnue:produit'")
    edit(tree, f'modules/{M}/C1/exercices.toml', "competences = ['MATH-101:calcul']",
         "competences = ['MATH-101:inexistante']")
    issues = lint(tree)
    assert_code(issues, 'E012', path=f'modules/{M}/C1/quiz.toml', text='inconnue')
    assert_code(issues, 'E012', path=f'modules/{M}/C1/exercices.toml', text='inexistante')


def test_e013_semester_inconsistent(tree: Path) -> None:
    edit(tree, f'modules/{M}/module.toml', 'semestre = 1', 'semestre = 2')
    assert_code(lint(tree), 'E013', path=f'modules/{M}/module.toml')


def test_e013_project_ends_before_module(tree: Path) -> None:
    edit(tree, f'modules/{M}/module.toml', 'mois_debut = 1\nmois_fin = 1', 'mois_debut = 2\nmois_fin = 2')
    assert_code(lint(tree), 'E013', path='projets/PRJ-M01.toml')


def test_e014_prerequisite_cycle(tree: Path) -> None:
    _w(tree, 'modules/MATH-102/module.toml', fiche('MATH-102', prerequis="['MATH-101']",
                                                     critiques="['MATH-101:calcul']"))
    edit(tree, f'modules/{M}/module.toml', 'prerequis = []\nprerequis_critiques = []',
         "prerequis = ['MATH-102']\nprerequis_critiques = ['MATH-102:calcul']")
    assert_code(lint(tree), 'E014', text='cycle')


def test_e014_month_order_on_edge(tree: Path) -> None:
    _w(tree, 'modules/MATH-102/module.toml', fiche('MATH-102', prerequis="['MATH-101']",
                                                     critiques="['MATH-101:calcul']", mois=(1, 1)))
    edit(tree, f'modules/{M}/module.toml', 'mois_fin = 1', 'mois_fin = 2')
    assert_code(lint(tree), 'E014', path='modules/MATH-102/module.toml', text='ordre des mois')


# --- parcours.toml: the learning paths of the v2 app (V2.md §3) ---

def _path_tree(tree: Path, modules: str, extra: str = '') -> Path:
    _w(tree, 'modules/MATH-102/module.toml', fiche('MATH-102', prerequis="['MATH-101']",
                                                     critiques="['MATH-101:calcul']"))
    _w(tree, 'parcours.toml', f"[[parcours]]\nid = 'quant'\ntitre = '''Quant'''\nmodules = [\n{modules}]\n{extra}")
    return tree


def test_parcours_is_optional_and_clean(tree: Path) -> None:
    assert not (tree / 'parcours.toml').exists() and content.load_curriculum(tree).parcours == ()
    _path_tree(tree, "  'MATH-101',\n  'MATH-102',\n")
    assert [issue for issue in lint(tree) if issue.severity == 'erreur'] == []
    assert content.load_curriculum(tree, strict=True).parcours[0].modules == ('MATH-101', 'MATH-102')


def test_parcours_unknown_module_is_e012(tree: Path) -> None:
    issue = assert_code(lint(_path_tree(tree, "  'MATH-101',\n  'MATH-199',\n")), 'E012', path='parcours.toml')
    assert 'MATH-199' in issue.message and issue.line == 6


def test_parcours_duplicates_are_e011(tree: Path) -> None:
    twice = "\n[[parcours]]\nid = 'quant'\ntitre = '''Encore'''\nmodules = ['MATH-101']\n"
    issues = lint(_path_tree(tree, "  'MATH-101',\n  'MATH-102',\n  'MATH-101',\n", twice))
    issue = assert_code(issues, 'E011', path='parcours.toml', text='deux fois (places 1 et 3)')
    assert issue.line == 7
    assert_code(issues, 'E011', path='parcours.toml', text='parcours « quant » déclaré(e) deux fois')


def test_parcours_prerequisite_missing_or_after_is_e014(tree: Path) -> None:
    issue = assert_code(lint(_path_tree(tree, "  'MATH-102',\n  'MATH-101',\n")), 'E014', path='parcours.toml')
    assert 'MATH-102 (place 1) vient avant son prérequis MATH-101 (place 2)' in issue.message and issue.line == 5
    issue = assert_code(lint(_path_tree(tree, "  'MATH-102',\n")), 'E014', path='parcours.toml')
    assert "MATH-101, prérequis de MATH-102, n'est pas dans le parcours" in issue.message


def test_parcours_bad_fields_use_the_loader_codes(tree: Path) -> None:
    assert_code(lint(_path_tree(tree, "  'math-101',\n")), 'E010', path='parcours.toml')
    assert_code(lint(_path_tree(tree, '')), 'E003', path='parcours.toml', text='vide')
    assert_code(lint(_path_tree(tree, "  'MATH-101',\n", "note = 'x'\n")), 'E003', path='parcours.toml', text='note')


def test_real_content_quant_path() -> None:
    curriculum = content.load_curriculum(strict=True)
    quant = next(path for path in curriculum.parcours if path.id == 'quant')
    assert quant.titre == 'Quant' and len(quant.modules) == 62 and quant.modules[0] == 'MATH-101'
    # The whole prerequisite closure of the path is in the path; physics is not.
    assert not [m for module_id in quant.modules for m in curriculum.prerequisite_closure(module_id)
                if m not in quant.modules]
    assert not [module_id for module_id in quant.modules if module_id.startswith('PHYS-')]


def test_e015_critical_skill_outside_prerequisites(tree: Path) -> None:
    _w(tree, 'modules/MATH-102/module.toml', fiche('MATH-102', critiques="['MATH-101:calcul']"))
    assert_code(lint(tree), 'E015', path='modules/MATH-102/module.toml')


def test_e016_ordering_guard(tree: Path) -> None:
    add_department(tree, 'PROB', 'maths', 'PROB.probabilites')
    _w(tree, 'modules/PROB-201/module.toml', fiche('PROB-201', prerequis="['MATH-101']",
                                                     critiques="['MATH-101:calcul']",
                                                     matiere='PROB.probabilites'))
    issue = assert_code(lint(tree), 'E016', path='modules/PROB-201/module.toml')
    assert 'MATH-104' in issue.message and 'MATH-202' in issue.message


def test_e016_ordering_guard_of_the_merged_curriculum(tree: Path) -> None:
    # research report 04 §10.5: the mechanics with derivatives needs MATH-103 in its prerequisite closure
    add_department(tree, 'PHYS', 'physique', 'PHYS.mecanique')
    _w(tree, 'modules/PHYS-201/module.toml', fiche('PHYS-201', prerequis="['MATH-101']",
                                                     critiques="['MATH-101:calcul']", matiere='PHYS.mecanique'))
    issue = assert_code(lint(tree), 'E016', path='modules/PHYS-201/module.toml')
    assert 'MATH-103' in issue.message


def test_e017_monthly_budget(tree: Path) -> None:
    # 100 h + 2.5 h of initial diagnostics + the month-1 project exceed the 95.8 h of a month at 25 h a week
    assert rules.MONTHLY_HOURS_BUDGET < 100
    edit(tree, f'modules/{M}/module.toml', 'heures = 20', 'heures = 100')
    issue = assert_code(lint(tree), 'E017', path='modules')
    assert 'mois 1' in issue.message


def test_e018_exam_module_without_critical_prerequisites(tree: Path) -> None:
    _w(tree, 'modules/MATH-102/module.toml', fiche('MATH-102', prerequis="['MATH-101']", mois=(2, 2)))
    assert_code(lint(tree), 'E018', path='modules/MATH-102/module.toml')


def test_e020_lesson_grammar(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/lecon.md', ':::presentation', ':::inconnu')
    assert_code(lint(tree), 'E020', path=f'modules/{M}/C1/lecon.md')


def test_e020_admis_unknown_reference(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/lecon.md', ':::propriete id=prop-comm titre="Commutativité"',
         ':::propriete id=prop-comm titre="Commutativité" admis="ref-inconnue"')
    assert_code(lint(tree), 'E020', path=f'modules/{M}/C1/lecon.md', text='ref-inconnue')


def test_e021_bare_percent_in_maths(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/exercices.toml', "'''Exercice 1 : calcule $11 + 3$.'''",
         "'''Exercice 1 : le taux vaut $14{,}72 %$ ; calcule $11 + 3$.'''")
    issue = assert_code(lint(tree), 'E021', path=f'modules/{M}/C1/exercices.toml', text='%')
    text = (tree / f'modules/{M}/C1/exercices.toml').read_text(encoding='utf-8')
    assert text.split('\n')[issue.line - 1].count('14{,}72 %') == 1


def test_e021_code_span_with_missing_brace_is_fine(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/exercices.toml', "'''Exercice 1 : calcule $11 + 3$.'''",
         "'''Exercice 1 : le code `d = {` est incomplet ; calcule $11 + 3$.'''")
    assert 'E021' not in codes(lint(tree))


def test_e021_in_lesson_and_text_command(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/lecon.md', 'La somme de $a$ et $b$',
         'La somme de \\(a\\) et $\\text{prix_achat}$ et $x ≤ 2$ et <b>b</b> et $\\euro$')
    issues = [issue for issue in lint(tree) if issue.code == 'E021']
    messages = ' | '.join(issue.message for issue in issues)
    assert '\\(' in messages and '\\_' in messages and '\\leq' in messages and 'HTML' in messages
    assert '\\euro' in messages
    assert all(issue.line == 13 for issue in issues), show(issues)


def test_e021_unbalanced_dollar_and_braces(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/quiz.toml', "'''Quiz 5 : calcule $45 + 35$.'''",
         "'''Quiz 5 : coûte 5 $ ; calcule $\\dfrac{45}{35 + 1$.'''")
    issues = [issue for issue in lint(tree) if issue.code == 'E021']
    assert issues, 'E021 attendu'


@pytest.mark.parametrize(('text', 'expected'), [
    ('$14{,}72 %$', 'nu'),
    ('$\\text{prix_achat}$', '\\_'),
    ('\\(x\\)', '\\('),
    ('\\[x\\]', '\\['),
    ('<span>x</span>', 'HTML'),
    ('$\\left( x$', '\\left'),
    ('$\\frac{1}{2$', 'accolade'),
    ('$\\begin{align} x \\end{align}$', 'environnement'),
    ('$\\mathbbm{R}$', '\\mathbbm'),
    ('$é$', 'non ASCII'),
    ('$\\text{€}$', '€'),
    ('$x$ puis $y', '$'),
])
def test_maths_problems_detects(text: str, expected: str) -> None:
    problems = validate.maths_problems(text)
    assert any(expected in message for _offset, message in problems), problems


@pytest.mark.parametrize('text', [
    '$14{,}72\\,\\%$',
    '$\\text{prix\\_achat}$',
    'Prix : 100 EUR, `d = {` et `$x`',
    '```python\nprint("$")\n```',
    '$\\begin{cases} x & y \\\\ z & t \\end{cases}$',
    '$$\\sum_{i=1}^{n} x_i$$',
    '$\\text{coût é}$',
    '$a \\leq b$ et 50 % hors des maths',
    '$\\left( \\dfrac{1}{2} \\right)$',
    '$\\{1 ; 2\\}$',
])
def test_maths_problems_accepts(text: str) -> None:
    assert validate.maths_problems(text) == []


def test_e030_key_does_not_parse(tree: Path) -> None:
    add_exercise(tree, "type = 'nombre'\nenonce = '''Calcule $1 + 1$.'''\nreponse = 'deux'\n"
                       "verif = { calcul = '1 + 1' }")
    assert_code(lint(tree), 'E030', path=f'modules/{M}/C1/exercices.toml')


def test_e030_negative_tolerance(tree: Path) -> None:
    # Review: a negative tolerance was silently read as its absolute value, with no issue.
    add_exercise(tree, "type = 'nombre'\nenonce = '''Calcule $1 + 1$.'''\nreponse = '2'\ntolerance = '-0.5'\n"
                       "verif = { calcul = '1 + 1' }")
    issue = assert_code(lint(tree), 'E030', path=f'modules/{M}/C1/exercices.toml', text='tolérance négative')
    assert 'MATH-101.C1.E31' in issue.message


def test_e038_negative_value_before_a_power(tree: Path) -> None:
    # Review addition: '$<<a>>^2$' with a = '-3' shows -3² (that is -9) while the key is 9.
    add_exercise(tree, "type = 'nombre'\nenonce = '''Calcule $<<a>>^2$.'''\nreponse = '<<r>>'\n"
                       "verif = { calcul = '(<<a>>)^2' }",
                 "\n[[question.jeu]]\nvaleurs = { a = '3', r = '9' }\n"
                 "\n[[question.jeu]]\nvaleurs = { a = '-3', r = '9' }\n")
    assert_code(lint(tree), 'E038', path=f'modules/{M}/C1/exercices.toml', text='juste avant « ^ »')


def test_e031_key_rejected_by_its_form(tree: Path) -> None:
    add_exercise(tree, "type = 'expression'\nenonce = '''Développe $(x + 1)^2$.'''\nreponse = '(x + 1)^2'\n"
                       "forme = 'developpee'\nverif = { calcul = '(x + 1)^2' }")
    assert_code(lint(tree), 'E031', path=f'modules/{M}/C1/exercices.toml')


def test_e032_trap_graded_correct(tree: Path) -> None:
    add_exercise(tree, "type = 'nombre'\nenonce = '''Calcule $3 + 4$.'''\nreponse = '7'\n"
                       "verif = { calcul = '3 + 4' }",
                 "\n[[question.piege]]\nreponse = '7.0'\nerreur = 'calcul:x'\n")
    assert_code(lint(tree), 'E032', path=f'modules/{M}/C1/exercices.toml', text='noté correct')


def test_e033_verif_disagrees_and_prints_the_value(tree: Path) -> None:
    add_exercise(tree, "type = 'nombre'\nenonce = '''Calcule $3 + 4$.'''\nreponse = '8'\n"
                       "verif = { calcul = '3 + 4' }")
    issue = assert_code(lint(tree), 'E033', path=f'modules/{M}/C1/exercices.toml')
    assert '7' in issue.message
    lines = (tree / f'modules/{M}/C1/exercices.toml').read_text(encoding='utf-8').split('\n')
    assert "MATH-101.C1.E31" in lines[issue.line - 1]


def test_e033_verif_missing(tree: Path) -> None:
    add_exercise(tree, "type = 'nombre'\nenonce = '''Calcule $3 + 4$.'''\nreponse = '7'")
    assert_code(lint(tree), 'E033', text='verif manquante')


def test_e034_qcm_two_choices_and_two_correct(tree: Path) -> None:
    add_exercise(tree, "type = 'qcm'\nenonce = '''Combien vaut $1 + 1$ ?'''",
                 "\n[[question.choix]]\ntexte = '''$2$'''\ncorrect = true\n"
                 "\n[[question.choix]]\ntexte = '''$3$'''\ncorrect = true\n")
    issues = [issue for issue in lint(tree) if issue.code == 'E034']
    assert len(issues) >= 2, show(issues)


def test_e035_problem_with_one_part_and_weak_open_part(tree: Path) -> None:
    add_exercise(tree, "type = 'probleme'\nenonce = '''Un capital de 100 EUR.'''",
                 "\n[[question.partie]]\nid = 'a'\ntype = 'ouverte'\n"
                 "competences = ['MATH-101:calcul']\nenonce = '''Commente.'''\n"
                 "solution = '''Commentaire.'''\ncriteres = ['''Un seul critère.''']\n")
    issues = [issue for issue in lint(tree) if issue.code == 'E035']
    messages = ' | '.join(issue.message for issue in issues)
    assert 'partie(s)' in messages and 'corrigée automatiquement' in messages and 'critère' in messages


def test_e036_exercise_without_hint_and_quiz_with_hint(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/exercices.toml', "indices = ['''Additionne les deux nombres.''']\n", '')
    edit(tree, f'modules/{M}/C1/quiz.toml', "reponse = '80'", "reponse = '80'\nindices = ['''Indice.''']")
    issues = lint(tree)
    assert_code(issues, 'E036', path=f'modules/{M}/C1/exercices.toml', text='indice')
    assert_code(issues, 'E036', path=f'modules/{M}/C1/quiz.toml', text='interdit')


def test_e037_missing_and_disagreeing_blind_key(tree: Path) -> None:
    edit(tree, f'modules/{M}/cles_independantes.toml', "[[cle]]\nquestion = 'MATH-101.C1.Q01'\nchoix = [0]\n", '')
    edit(tree, f'modules/{M}/cles_independantes.toml', "question = 'MATH-101.C1.Q02'\nchoix = [0]",
         "question = 'MATH-101.C1.Q02'\nchoix = [1]")
    issues = lint(tree)
    assert_code(issues, 'E037', path=f'modules/{M}/C1/quiz.toml', text='absente')
    assert_code(issues, 'E037', path=f'modules/{M}/C1/quiz.toml', text='[1]')
    assert_code(issues, 'C180')


def test_e037_initial_diagnostic(tree: Path) -> None:
    (tree / 'diagnostics/cles_independantes.toml').unlink()
    assert_code(lint(tree), 'E037', path='diagnostics/DIAG-MATH.toml')


# A probleme exercise: parts a (texte) and b (nombre, verif = { manuel }) are blind-keyed, part c (nombre,
# verif = { calcul }) is not. No statement holds a key, a trap, a solution or a feedback text.
PROBLEM_FIELDS = "type = 'probleme'\nenonce = '''Un portefeuille contient $<<n>>$ actions achetées $30$ EUR chacune.'''"
PROBLEM_PARTS = """
[[question.partie]]
id = 'a'
type = 'texte'
enonce = '''Quel mot désigne la somme des valeurs des lignes d'un portefeuille ?'''
acceptees = ['''valorisation''']
solution = '''La valorisation additionne les lignes.'''

[[question.partie.piege]]
reponse = '''rendement'''
erreur = 'methode:x'
retour = '''Sens inverse.'''

[[question.partie]]
id = 'b'
type = 'nombre'
enonce = '''Combien vaut cette somme, en EUR ?'''
reponse = '<<r>>'
verif = { manuel = '''Compté à la main.''' }
solution = '''$<<n>> \\times 30 = <<r>>$.'''

[[question.partie]]
id = 'c'
type = 'nombre'
enonce = '''Combien vaut le double de cette somme, en EUR ?'''
reponse = '<<d>>'
verif = { calcul = '2*<<r>>' }
solution = '''$2 \\times <<r>> = <<d>>$.'''
"""
ONE_SET = "\n[[question.jeu]]\nvaleurs = { n = '12', r = '360', d = '720' }\n"
TWO_SETS = ONE_SET + "\n[[question.jeu]]\nvaleurs = { n = '5', r = '150', d = '300' }\n"
E31 = f'{M}.C1.E31'


def add_problem(root: Path, sets: str = ONE_SET) -> None:
    add_exercise(root, PROBLEM_FIELDS, PROBLEM_PARTS + sets)


def part_key(question: str, partie: str | None, answer: str) -> str:
    return (f"[[cle]]\nquestion = '{question}'\n" + (f"partie = '{partie}'\n" if partie else '')
            + f"texte = '''{answer}'''\n")


def e037_labels(issues: list[validate.LintIssue]) -> list[str]:
    return sorted(issue.message.split(' :')[0] for issue in issues if issue.code == 'E037')


def test_e037_problem_parts_missing_agreeing_disagreeing(tree: Path) -> None:
    add_problem(tree)
    path, keys = f'modules/{M}/C1/exercices.toml', f'modules/{M}/cles_independantes.toml'
    issues = lint(tree)
    assert e037_labels(issues) == [f'item {E31}/1, partie a', f'item {E31}/1, partie b'], show(issues)
    for issue in issues:
        if issue.code == 'E037':
            assert issue.path == path and 'absente' in issue.message and issue.line > 0
    assert_code(issues, 'C180', text='2 item(s) ou partie(s)')
    append(tree, keys, part_key(f'{E31}/1', 'a', 'Valorisation') + '\n' + part_key(f'{E31}/1', 'b', '360'))
    issues = lint(tree)
    assert errors(issues) == [], show(issues)
    curriculum = content.load_curriculum(tree, strict=True)
    key = curriculum.blind_keys[f'{E31}/1#b']
    assert (key.question_id, key.partie, key.texte) == (f'{E31}/1', 'b', '360')
    assert curriculum.blind_keys[f'{M}.C1.Q01'].partie == ''
    edit(tree, keys, "texte = '''360'''", "texte = '''361'''")
    issues = lint(tree)
    assert e037_labels(issues) == [f'item {E31}/1, partie b'], show(issues)
    issue = assert_code(issues, 'E037', path=path, text='361')
    assert 'tous les points' in issue.message
    assert_code(issues, 'C180', text='1 item(s) ou partie(s)')


def test_e037_problem_parts_with_value_sets(tree: Path) -> None:
    add_problem(tree, TWO_SETS)
    keys = f'modules/{M}/cles_independantes.toml'
    append(tree, keys, part_key(E31, 'a', 'valorisation'))
    assert_code(lint(tree), 'E037', path=keys, text='jeux de valeurs')
    edit(tree, keys, f"question = '{E31}'\npartie = 'a'", f"question = '{E31}/1'\npartie = 'a'")
    append(tree, keys, part_key(f'{E31}/1', 'b', '360') + '\n' + part_key(f'{E31}/2', 'a', 'valorisation')
           + '\n' + part_key(f'{E31}/2', 'b', '360'))
    assert e037_labels(lint(tree)) == [f'item {E31}/2, partie b']
    edit(tree, keys, "question = 'MATH-101.C1.E31/2'\npartie = 'b'\ntexte = '''360'''",
         "question = 'MATH-101.C1.E31/2'\npartie = 'b'\ntexte = '''150'''")
    assert errors(lint(tree)) == []


def test_blind_keys_of_parts_that_do_not_exist(tree: Path) -> None:
    add_problem(tree)
    keys = f'modules/{M}/cles_independantes.toml'
    append(tree, keys, '\n'.join([
        part_key(f'{E31}/1', 'a', 'valorisation'), part_key(f'{E31}/1', 'b', '360'),
        part_key(f'{E31}/1', 'z', '1'),                  # no part z
        part_key(f'{M}.C1.E01', 'a', '14'),              # an atomic item has no part
        part_key(f'{E31}/1', None, 'valorisation'),      # a problem is keyed part by part
        part_key(f'{E31}/1', 'b', '360'),                # the same part twice
    ]))
    issues = lint(tree)
    text = (tree / keys).read_text(encoding='utf-8')
    assert_code(issues, 'E012', path=keys, text='partie « z »')
    issue = assert_code(issues, 'E012', path=keys, text="n'est pas un problème")
    assert issue.line == text[:text.index(f"question = '{M}.C1.E01'")].count('\n') + 1
    issue = assert_code(issues, 'E037', path=keys, text='sans « partie »')
    assert issue.line == text[:text.index(f"question = '{E31}/1'\ntexte")].count('\n') + 1
    assert_code(issues, 'E011', path=keys, text='partie « b »')
    append(tree, keys, part_key(f'{E31}/1', 'B', '1'))
    assert_code(lint(tree), 'E010', path=keys, text='partie')


def test_e038_value_set_placeholder_without_value(tree: Path) -> None:
    add_exercise(tree, "type = 'nombre'\nenonce = '''Calcule $<<a>> + <<z>>$.'''\nreponse = '<<a>>'\n"
                       "verif = { calcul = '<<a>>' }",
                 "\n[[question.jeu]]\nvaleurs = { a = '1' }\n")
    assert_code(lint(tree), 'E038', path=f'modules/{M}/C1/exercices.toml')


def test_e040_lab_file_missing_and_input(tree: Path) -> None:
    (tree / f'modules/{M}/C1/L01/tests.py').unlink()
    edit(tree, f'modules/{M}/C1/L01/depart.py', 'moyenne = 0', 'moyenne = float(input())')
    issues = lint(tree)
    assert_code(issues, 'E040', path=f'modules/{M}/C1/L01/tests.py', text='absent')
    assert_code(issues, 'E040', path=f'modules/{M}/C1/L01/depart.py', text='input(')


def test_e040_lab_runs(tree: Path) -> None:
    lab = tree / f'modules/{M}/C1/L01'
    (lab / 'depart.py').write_text((lab / 'corrige.py').read_text(encoding='utf-8'), encoding='utf-8')
    issues = lint(tree, execute=True)
    assert_code(issues, 'E040', path=f'modules/{M}/C1/L01/depart.py', text='passe déjà')
    (lab / 'corrige.py').write_text('valeurs = [1, 2, 3]\nmoyenne = 1\nprint(moyenne)\n', encoding='utf-8')
    issues = lint(tree, execute=True)
    assert_code(issues, 'E040', path=f'modules/{M}/C1/L01/corrige.py', text='ne passe pas')


def test_e040_lab_too_few_tests_and_missing_data(tree: Path) -> None:
    lab = tree / f'modules/{M}/C1/L01'
    (lab / 'tests.py').write_text('def test_moyenne(m):\n    assert m.moyenne == 2, "La moyenne vaut 2."\n',
                                  encoding='utf-8')
    (lab / 'donnees.txt').write_text('serie.csv\nabsent.csv\n', encoding='utf-8')
    issues = lint(tree)
    assert_code(issues, 'E040', path=f'modules/{M}/C1/L01/tests.py', text='au moins')
    assert_code(issues, 'E040', path=f'modules/{M}/C1/L01/donnees.txt', text='absent.csv')


def test_e050_finance_block(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/lecon.md', ':::finance faits="nb_lignes"\nLe fichier de test contient 3 cours',
         ':::finance faits="nb_lignes,fait_inconnu"\nLe fichier de test contient trois cours')
    issues = lint(tree)
    assert_code(issues, 'E050', path=f'modules/{M}/C1/lecon.md', text='fait_inconnu')
    assert_code(issues, 'E050', path=f'modules/{M}/C1/lecon.md', text='n\'apparaît pas')


def test_e051_python_block_output_differs(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/lecon.md', '```sortie\n3\n```', '```sortie\n4\n```')
    issue = assert_code(lint(tree, execute=True), 'E051', path=f'modules/{M}/C1/lecon.md')
    assert 'sortie' in issue.message
    assert 'E051' not in codes(lint(tree, execute=False))


def test_e051_python_block_fails(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/lecon.md', 'print(1 + 2)', 'print(1 / 0)')
    assert_code(lint(tree, execute=True), 'E051', text='ZeroDivisionError')


def test_e052_fact_without_recipe(tree: Path, fake_recipes: dict) -> None:
    fake_recipes.clear()
    assert_code(lint(tree), 'E052', path='data/faits.toml', text='sans recette')


def test_e052_recipe_disagrees(tree: Path) -> None:
    _w(tree, 'data/serie.csv', REGISTRIES['data/serie.csv'] + '2025-01-07,103\n')
    issue = assert_code(lint(tree, execute=True), 'E052', path='data/faits.toml')
    assert '4' in issue.message


def test_e053_references_block(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/lecon.md', '- [ref-a] couvre : les règles de calcul de ce chapitre.',
         '- une ligne sans référence')
    assert_code(lint(tree), 'E053', path=f'modules/{M}/C1/lecon.md')


def test_e054_legal_module_unverified_reference(tree: Path) -> None:
    add_department(tree, 'HF', 'finance', 'HF.juridique_operationnel')
    append(tree, 'references.toml', UNVERIFIED_REFERENCE)
    _w(tree, 'modules/HF-101/module.toml', fiche('HF-101', matiere='HF.juridique_operationnel',
                                                   references="['ref-b']", evaluation='dossier'))
    assert_code(lint(tree), 'E054', path='modules/HF-101/module.toml', text='ref-b')


def test_e055_project_rubric(tree: Path) -> None:
    edit(tree, 'projets/PRJ-M01.toml', "points = 2\ncle = 'reproductible'", 'points = 2')
    issue = assert_code(lint(tree), 'E055', path='projets/PRJ-M01.toml', text='reproductible')
    assert issue.line > 0


def test_e056_spreadsheet_file_without_card(tree: Path) -> None:
    # The checks of the file itself (separator, dates, macros…) are in test_outils_web.py.
    rel = f'modules/{M}/C1/fichiers/ventes.csv'
    _w(tree, rel, 'date;montant\n2025-03-04;1250,50\n')
    issues = lint(tree)
    assert_code(issues, 'E056', path=rel, text='aucune carte')
    assert codes(errors(issues)) == {'E056'}


PROGRAM = """type = 'code'
enonce = '''Écris `double` : elle rend deux fois son nombre.'''
depart = '''
def double(x):
    return ___
'''
corrige = '''
def double(x):
    return 2 * x
'''"""
PROGRAM_TAIL = """
[[question.test]]
appel = 'double(4)'
attendu = '8'
message = '''Que vaut deux fois 4 ?'''

[[question.test]]
appel = 'double(0.5)'
attendu = '1.0'
message = '''Et deux fois un demi ?'''

[[question.piege]]
erreur = 'calcul:tables'
retour = '''Que fait `**` ?'''
programme = '''
def double(x):
    return x ** 2
'''

[[question.piege]]
erreur = 'calcul:tables'
retour = '''Que vaut `double(4)` avec ta ligne ?'''
programme = '''
def double(x):
    return x + 2
'''
"""


def test_e057_w008_program_to_write(tree: Path) -> None:
    # Every refusal is in test_programmes.py.
    rel = f'modules/{M}/C1/exercices.toml'
    add_exercise(tree, PROGRAM, PROGRAM_TAIL)
    issues = lint(tree, execute=True)
    assert not {'E057', 'E058', 'W009'} & codes(issues) and errors(issues) == [], show(issues)
    edit(tree, rel, "attendu = '8'", "attendu = '9'")
    issue = assert_code(lint(tree, execute=True), 'E057', path=rel, text='« double(4) » donne 8, pas 9')
    assert issue.line > 0 and 'E057' not in codes(lint(tree))
    edit(tree, rel, "attendu = '9'", "attendu = '8'")
    edit(tree, rel, '    return ___', '    return ___   # deux fois le nombre reçu')
    assert_code(lint(tree, execute=True), 'W009', path=rel, text='caractères')


def test_e058_order_of_lines_and_predicted_output(tree: Path) -> None:
    rel = f'modules/{M}/C1/exercices.toml'
    add_exercise(tree, "type = 'texte'\nforme = 'sortie'\nenonce = '''Qu'affiche ce programme ?'''\n"
                       "affiche = '''\nx = 3\nprint(x + 1)\n'''\nacceptees = ['4']")
    issues = lint(tree, execute=True)
    assert 'E058' not in codes(issues) and errors(issues) == [], show(issues)
    edit(tree, rel, "acceptees = ['4']", "acceptees = ['5']")
    assert_code(lint(tree, execute=True), 'E058', path=rel, text='le programme affiche « 4 », pas « 5 »')


def test_e058_in_an_initial_diagnostic(tree: Path) -> None:
    rel = 'diagnostics/DIAG-MATH.toml'
    text = (tree / rel).read_text(encoding='utf-8')
    number = text.count('[[question]]') + 1
    append(tree, rel, f"""[[question]]
id = 'DIAG-MATH.Q{number:02d}'
type = 'texte'
forme = 'sortie'
niveau = 1
competences = ['MATH-101:calcul']
enonce = '''Qu'affiche ce programme ?'''
affiche = 'print(1 + 1)'
acceptees = ['3']
solution = '''`1 + 1` vaut 2.'''
""")
    assert_code(lint(tree, execute=True), 'E058', path=rel, text='le programme affiche « 2 », pas « 3 »')


# --- Warnings ---------------------------------------------------------------------------------------------

def test_w001_unverified_reference(tree: Path) -> None:
    append(tree, 'references.toml', UNVERIFIED_REFERENCE)
    edit(tree, f'modules/{M}/module.toml', "references = ['ref-a']", "references = ['ref-a', 'ref-b']")
    issues = lint(tree)
    issue = assert_code(issues, 'W001', path=f'modules/{M}/module.toml')
    assert issue.severity == 'avertissement'
    assert errors(issues) == [], show(issues)


def test_w002_manual_verif(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/exercices.toml', "verif = { calcul = '11 + 3' }",
         "verif = { manuel = '''Vérifié à la main.''' }")
    issues = lint(tree)
    assert_code(issues, 'W002', path=f'modules/{M}/module.toml')
    assert_code(issues, 'E037', path=f'modules/{M}/C1/exercices.toml')     # a manual key is blind-keyed


def test_w003_draft_module_skips_completeness(tree: Path) -> None:
    edit(tree, f'modules/{M}/module.toml', "statut = 'redige'", "statut = 'brouillon'")
    path = tree / f'modules/{M}/C1/exercices.toml'
    text = path.read_text(encoding='utf-8')
    path.write_text(text[:text.index("[[question]]\nid = 'MATH-101.C1.E30'")], encoding='utf-8')
    (tree / f'modules/{M}/cles_independantes.toml').unlink()
    issues = lint(tree)
    assert_code(issues, 'W003', path=f'modules/{M}/module.toml')
    assert errors(issues) == [], show(issues)


def test_w004_chapter_without_verified_source(tree: Path) -> None:
    append(tree, 'references.toml', UNVERIFIED_REFERENCE)
    edit(tree, f'modules/{M}/C1/lecon.md', '- [ref-a] couvre', '- [ref-b] couvre')
    assert_code(lint(tree), 'W004', path=f'modules/{M}/C1/lecon.md')


def test_w005_command_answer_without_strict(tree: Path) -> None:
    # ASM-6: the texte fold keeps letters and digits only: 'python -v' (verbose) matched 'python -V'
    accepted = "acceptees = ['''python -V''', '''python --version''']"
    add_exercise(tree, "type = 'texte'\nenonce = '''Commande qui affiche la version de Python ?'''\n" + accepted)
    issue = assert_code(lint(tree), 'W005', path=f'modules/{M}/C1/exercices.toml', text='python -V')
    assert issue.severity == 'avertissement' and 'strict = true' in issue.message
    edit(tree, f'modules/{M}/C1/exercices.toml', accepted, accepted + '\nstrict = true')
    assert 'W005' not in codes(lint(tree))



def test_w005_checkpoint_command_answer_and_strict(tree: Path) -> None:
    # The checkpoint grammar takes strict=true, so the advice of W005 can be followed on a :::point too
    point = ':::point id=P2 type=texte reponse="python -V|python --version"'
    edit(tree, f'modules/{M}/C1/lecon.md', ':::point id=P2 type=nombre reponse="12"', point)
    issue = assert_code(lint(tree), 'W005', path=f'modules/{M}/C1/lecon.md', text='python -V')
    assert issue.message.startswith('point MATH-101.C1.P2 :')
    edit(tree, f'modules/{M}/C1/lecon.md', point, point + ' strict=true')
    issues = lint(tree)
    assert 'W005' not in codes(issues) and errors(issues) == [], show(issues)


def test_w007_probability_asked_without_its_forme(tree: Path) -> None:
    record = "type = 'nombre'\nenonce = '''Quelle est la probabilité de tirer un as ?'''\nreponse = '0,25'\nverif = { calcul = '1/4' }"
    add_exercise(tree, record)
    issue = assert_code(lint(tree), 'W007', path=f'modules/{M}/C1/exercices.toml', text='forme = probabilite')
    assert issue.severity == 'avertissement'
    edit(tree, f'modules/{M}/C1/exercices.toml', record, record + "\nforme = 'probabilite'")
    issues = lint(tree)
    assert 'W007' not in codes(issues) and errors(issues) == [], show(issues)


def test_w007_checkpoint_and_its_forme(tree: Path) -> None:
    lesson = f'modules/{M}/C1/lecon.md'
    edit(tree, lesson, ':::point id=P2 type=nombre reponse="12"', ':::point id=P2 type=nombre reponse="0,5" forme=probabilite')
    assert errors(lint(tree)) == []
    edit(tree, lesson, 'reponse="0,5" forme=probabilite', 'reponse="5" forme=probabilite')
    assert_code(lint(tree), 'E030', path=lesson, text='entre 0 et 1')


def test_w006_hand_written_notions_cover_their_questions() -> None:
    # W006 is tested on a chapter with cartes.toml in test_export_web.py; the real hand-written chapters
    # declare every exercise, checkpoint and quiz question under a notion, with at least two review questions.
    issues = validate.validate(Path(paths.CONTENT_DIR))
    assert [str(issue) for issue in issues if issue.code == 'W006'] == []


UNPUBLISHED = """[[donnee]]
nom = 'serie.csv'
contenu = '''Trois cours.'''
raison = '''Le projet ne peut pas les redistribuer.'''
obtenir = ['python -m academy.tools.donnees']
"""


def test_w008_unpublished_data_missing(tree: Path) -> None:
    # A file of data/non_publiees.toml that is not there: a warning where it is read, and nothing that needs it runs
    edit(tree, f'modules/{M}/C1/lecon.md', "print(1 + 2)", "print(len(open('serie.csv').readlines()) - 1)")
    _w(tree, 'data/non_publiees.toml', UNPUBLISHED)
    (tree / 'data' / 'serie.csv').unlink()
    issues = lint(tree, execute=True)
    assert errors(issues) == [], show(issues)
    assert_code(issues, 'W008', path='data/non_publiees.toml', text='1 fait(s) non recalculé(s)')
    assert_code(issues, 'W008', path=f'modules/{M}/C1/L01/donnees.txt', text='non exécuté')
    assert_code(issues, 'W008', path=f'modules/{M}/C1/lecon.md', text='bloc python non exécuté')
    assert_code(issues, 'W008', path='projets/PRJ-M01.toml', text='serie.csv')
    # The same missing file without the list, then a list that cannot be read: errors again
    (tree / 'data' / 'non_publiees.toml').unlink()
    assert {'E012', 'E040', 'E051'} <= codes(errors(lint(tree, execute=True)))
    _w(tree, 'data/non_publiees.toml', "[[donnee]]\nnom = 'serie.csv'\n")
    assert_code(lint(tree), 'E003', path='data/non_publiees.toml', text='obtenir')


# --- Completeness (statut = 'redige') ---------------------------------------------------------------------

def test_c101_chapter_with_one_objective(tree: Path) -> None:
    edit(tree, f'modules/{M}/module.toml', "objectifs = ['''Premier objectif.''', '''Second objectif.''']",
         "objectifs = ['''Premier objectif.''']")
    assert_code(lint(tree), 'C101', path=f'modules/{M}/module.toml')


def test_c110_lesson_with_one_example(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/lecon.md', ':::exemple\nCalcule $6 \\times 7$.\n\n--- solution ---\n\n'
                                           '$6 \\times 7 = 42$.\n:::\n', '')
    assert_code(lint(tree), 'C110', path=f'modules/{M}/C1/lecon.md', text='exemple')


def test_c120_diagnostic_questions(tree: Path) -> None:
    path = tree / f'modules/{M}/C1/diagnostic.toml'
    text = path.read_text(encoding='utf-8')
    path.write_text(text[:text.index("[[question]]\nid = 'MATH-101.C1.D03'")], encoding='utf-8')
    assert_code(lint(tree), 'C120', path=f'modules/{M}/C1/diagnostic.toml')


def test_c130_too_few_exercises(tree: Path) -> None:
    path = tree / f'modules/{M}/C1/exercices.toml'
    text = path.read_text(encoding='utf-8')
    path.write_text(text[:text.index("[[question]]\nid = 'MATH-101.C1.E30'")], encoding='utf-8')
    issue = assert_code(lint(tree), 'C130', text='29 exercice(s)')
    assert issue.path == f'modules/{M}/module.toml'


def test_c130_levels_decrease(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/exercices.toml', "id = 'MATH-101.C1.E02'\ntype = 'nombre'\nniveau = 1",
         "id = 'MATH-101.C1.E02'\ntype = 'nombre'\nniveau = 2")
    assert_code(lint(tree), 'C130', path=f'modules/{M}/C1/exercices.toml', text='décroissent')


def test_c140_quiz_draws(tree: Path) -> None:
    path = tree / f'modules/{M}/C1/quiz.toml'
    text = path.read_text(encoding='utf-8')
    path.write_text(text[:text.index("[[question]]\nid = 'MATH-101.C1.Q24'")], encoding='utf-8')
    assert_code(lint(tree), 'C140', path=f'modules/{M}/C1/quiz.toml', text='impossible de tirer')


def test_c140_n_questions(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/quiz.toml', 'n_questions = 8', 'n_questions = 7')
    assert_code(lint(tree), 'C140', path=f'modules/{M}/C1/quiz.toml', text='n_questions')


def test_quiz_draw_feasibility() -> None:
    from academy.engine.model import Item, Part

    def make(n: int, kind: str, level: int) -> list[Item]:
        part = Part(id='', type=kind, enonce='', points=1.0, niveau=level, competences=(S1,))
        return [Item(id=f'X{kind}{level}{i}', question_id=f'X{kind}{level}{i}', jeu=None, slot_id=None,
                     module_id=M, chapter_id=f'{M}.C1', usage='quiz', type=kind, niveau=level, competences=(S1,),
                     points=1.0, enonce='', parts=(part,)) for i in range(n)]

    assert validate._quiz_draws_feasible(make(15, 'nombre', 2) + make(9, 'qcm', 1))
    assert not validate._quiz_draws_feasible(make(14, 'nombre', 2) + make(10, 'qcm', 1))
    assert not validate._quiz_draws_feasible(make(16, 'nombre', 1) + make(8, 'nombre', 2))
    assert validate._quiz_draws_feasible(make(15, 'nombre', 1) + make(9, 'nombre', 2))


def test_c150_exam_levels(tree: Path) -> None:
    edit(tree, f'modules/{M}/examen.toml', "id = 'MATH-101.X.Q01'\ntype = 'nombre'\nniveau = 1",
         "id = 'MATH-101.X.Q01'\ntype = 'nombre'\nniveau = 2")
    assert_code(lint(tree), 'C150', path=f'modules/{M}/examen.toml', text='niveau 1')


def test_c150_exam_statement_seen_in_training(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/exercices.toml', "'''Exercice 1 : calcule $11 + 3$.'''",
         "'''Examen 1a : calcule $3 \\times 3$.'''")
    assert_code(lint(tree), 'C150', path=f'modules/{M}/examen.toml', text='identique')


def test_c155_dossier_missing(tree: Path) -> None:
    edit(tree, f'modules/{M}/module.toml', "evaluation = 'examen'", "evaluation = 'dossier'")
    (tree / f'modules/{M}/examen.toml').unlink()
    assert_code(lint(tree), 'C155', path=f'modules/{M}/dossier.toml')


def test_c160_project_control_without_verif(tree: Path) -> None:
    edit(tree, 'projets/PRJ-M01.toml', "verif = { fait = 'nb_lignes' }\n", '')
    issues = lint(tree)
    assert_code(issues, 'C160', path='projets/PRJ-M01.toml')
    assert_code(issues, 'E033', path='projets/PRJ-M01.toml')


def test_c160_project_file_missing(tree: Path) -> None:
    edit(tree, f'modules/{M}/module.toml', "id = 'PRJ-M01'", "id = 'PRJ-M02'")
    assert_code(lint(tree), 'E012', path=f'modules/{M}/module.toml', text='PRJ-M02')


def test_c170_info_module(tree: Path) -> None:
    add_department(tree, 'INFO', 'python', 'INFO.python')
    source = tree / 'modules' / M
    target = tree / 'modules' / 'INFO-101'
    shutil.copytree(source, target)
    for path in target.rglob('*'):
        if path.is_file():
            text = path.read_text(encoding='utf-8').replace(M, 'INFO-101')
            path.write_text(text, encoding='utf-8', newline='\n')
    edit(tree, 'modules/INFO-101/module.toml', "departement = 'MATH'\nmatiere = 'MATH.algebre'",
         "departement = 'INFO'\nmatiere = 'INFO.python'")
    issues = [issue for issue in lint(tree) if issue.path.startswith('modules/INFO-101/')]
    messages = ' | '.join(issue.message for issue in issues if issue.code == 'C170')
    assert 'partie code' in messages and 'trace' in messages, show(issues)


def test_c190_flattery_in_feedback(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/quiz.toml', "retour = '''Relis la table de 2.'''",
         "retour = '''Bravo, presque : relis la table de 2.'''")
    issue = assert_code(lint(tree), 'C190', path=f'modules/{M}/C1/quiz.toml')
    assert 'Bravo' in issue.message


def test_c190_flattery_in_lab_assertion(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/L01/tests.py', '"La moyenne de 1, 2 et 3 vaut 2."', '"Excellent travail."')
    assert_code(lint(tree), 'C190', path=f'modules/{M}/C1/L01/tests.py')


def test_flattery_hits_whole_words_outside_code() -> None:
    assert [word for _o, word in validate.flattery_hits('Parfaite réponse, SUPER !')] == ['Parfaite', 'SUPER']
    assert validate.flattery_hits('superposition, imparfait, `super()`') == []


def test_skeleton_marker_in_a_finished_module(tree: Path) -> None:
    edit(tree, f'modules/{M}/C1/lecon.md', 'On compte les mêmes unités', 'À RÉDIGER : on compte les mêmes unités')
    assert_code(lint(tree), 'C110', path=f'modules/{M}/C1/lecon.md', text='À RÉDIGER')


# --- Registry and initial diagnostic rules -----------------------------------------------------------------

def test_initial_diagnostic_size_and_skills(tree: Path) -> None:
    path = tree / 'diagnostics/DIAG-MATH.toml'
    text = path.read_text(encoding='utf-8')
    path.write_text(text[:text.index("[[question]]\nid = 'DIAG-MATH.Q12'")], encoding='utf-8')
    (tree / 'diagnostics/cles_independantes.toml').unlink()
    edit(tree, 'diagnostics/DIAG-MATH.toml', "competences = ['MATH-101:calcul']", "competences = ['MATH-102:x']")
    issues = lint(tree)
    assert_code(issues, 'E003', path='diagnostics/DIAG-MATH.toml', text='11 item(s)')
    assert_code(issues, 'E012', path='diagnostics/DIAG-MATH.toml', text='MATH-102:x')


def test_blind_key_for_unknown_question(tree: Path) -> None:
    append(tree, f'modules/{M}/cles_independantes.toml', "[[cle]]\nquestion = 'MATH-101.C1.Q99'\nchoix = [0]\n")
    assert_code(lint(tree), 'E012', path=f'modules/{M}/cles_independantes.toml', text='Q99')


# --- Output, filter, robustness ----------------------------------------------------------------------------

def test_issue_format_and_exit_code(tree: Path, capsys: pytest.CaptureFixture[str]) -> None:
    edit(tree, f'modules/{M}/module.toml', "references = ['ref-a']", "references = ['ref-a', 'ref-inconnue']")
    assert validate.main(['--racine', str(tree), '--sans-execution']) == 1
    out = capsys.readouterr().out
    line = next(text for text in out.splitlines() if '[E012]' in text)
    path, number, rest = line.split(':', 2)
    assert path == f'modules/{M}/module.toml' and int(number) > 0 and rest.startswith(' [E012] ')


def test_warnings_do_not_fail(tree: Path, capsys: pytest.CaptureFixture[str]) -> None:
    edit(tree, f'modules/{M}/module.toml', "statut = 'redige'", "statut = 'brouillon'")
    assert validate.main(['--racine', str(tree), '--sans-execution']) == 0
    assert '[W003]' in capsys.readouterr().out


def test_cli_usage_errors(capsys: pytest.CaptureFixture[str]) -> None:
    assert validate.main(['--inconnu']) == 2
    assert validate.main(['--module']) == 2
    assert validate.main(['--aide']) == 0
    assert 'Utilisation' in capsys.readouterr().out


def test_module_filter(tree: Path) -> None:
    edit(tree, f'modules/{M}/module.toml', "references = ['ref-a']", "references = ['ref-a', 'ref-inconnue']")
    assert lint(tree, module_id='DIAG-MATH') == []
    assert lint(tree, module_id='PRJ-M01') == []
    assert {issue.path for issue in lint(tree, module_id=M)} == {f'modules/{M}/module.toml'}
    unknown = lint(tree, module_id='MATH-999')
    assert [issue.code for issue in unknown] == ['E012']


def test_module_filter_keeps_module_files_only(tree: Path) -> None:
    append(tree, 'references.toml', "id = = 'x'\n")
    issues = lint(tree, module_id=M)
    assert all(issue.path.startswith(f'modules/{M}/') for issue in issues), show(issues)


def test_cli_through_academy_main(tree: Path) -> None:
    # The child process uses the real fact recipes: the module filter leaves data/faits.toml out.
    done = subprocess.run([sys.executable, '-X', 'utf8', '-m', 'academy', 'lint', '--racine', str(tree),
                           '--module', M, '--sans-execution'], cwd=str(REPO_ROOT), capture_output=True, text=True,
                          encoding='utf-8', timeout=120)
    assert done.returncode == 0, done.stdout + done.stderr
    edit(tree, f'modules/{M}/module.toml', 'semestre = 1', 'semestre = 2')
    done = subprocess.run([sys.executable, '-X', 'utf8', '-m', 'academy.tools.validate', '--racine', str(tree),
                           '--module', M, '--sans-execution'], cwd=str(REPO_ROOT), capture_output=True, text=True,
                          encoding='utf-8', timeout=120)
    assert done.returncode == 1
    assert f'modules/{M}/module.toml:' in done.stdout and '[E013]' in done.stdout


def test_validate_never_raises(tmp_path: Path) -> None:
    root = tmp_path / 'content'
    (root / 'modules' / 'MATH-101' / 'C1').mkdir(parents=True)
    (root / 'modules' / 'MATH-101' / 'module.toml').write_bytes(b'\xff\xfe garbage = = [')
    (root / 'modules' / 'MATH-101' / 'C1' / 'lecon.md').write_text(':::\n$\\(', encoding='utf-8')
    (root / 'modules' / 'notamodule').mkdir()
    (root / 'references.toml').write_text("[[reference]]\nid = 3\n", encoding='utf-8')
    (root / 'projets').mkdir()
    (root / 'projets' / 'PRJ-M01.toml').write_text("id = 'PRJ-M01'\n", encoding='utf-8')
    issues = validate.validate(root, execute=False)
    assert issues and all(isinstance(issue, validate.LintIssue) for issue in issues)
    assert all(issue.severity in ('erreur', 'avertissement') for issue in issues)
    assert validate.validate(tmp_path / 'absent') != []


def test_every_rule_has_a_test() -> None:
    source = Path(__file__).read_text(encoding='utf-8')
    missing = [code for code in validate.RULES if f"'{code}'" not in source and f'_{code.lower()}_' not in source]
    assert missing == []


def test_messages_name_file_and_line(tree: Path) -> None:
    add_exercise(tree, "type = 'nombre'\nenonce = '''Calcule $3 + 4$.'''\nreponse = '8'\n"
                       "verif = { calcul = '3 + 4' }")
    edit(tree, f'modules/{M}/module.toml', 'semestre = 1', 'semestre = 2')
    for issue in errors(lint(tree)):
        if issue.code.startswith('E'):
            assert issue.path and issue.line > 0, validate.format_issue(issue)


# --- katex_macros ----------------------------------------------------------------------------------------

def test_katex_allow_list() -> None:
    assert len(katex_macros.ALLOWED_COMMANDS) == 147
    assert isinstance(katex_macros.ALLOWED_COMMANDS, frozenset)
    for name in ('frac', 'dfrac', 'sqrt', 'left', 'right', 'text', 'times', 'leq', 'mathbb', 'begin', 'end'):
        assert name in katex_macros.ALLOWED_COMMANDS
    for name in ('euro', 'mathbbm', 'align', 'href', 'url', 'includegraphics'):
        assert name not in katex_macros.ALLOWED_COMMANDS
    assert katex_macros.ALLOWED_ENVIRONMENTS == frozenset({'aligned', 'cases', 'matrix', 'pmatrix', 'bmatrix',
                                                           'vmatrix', 'array'})


# --- blind_key ---------------------------------------------------------------------------------------------

def test_blind_key_prints_public_view_only(tree: Path, capsys: pytest.CaptureFixture[str]) -> None:
    edit(tree, f'modules/{M}/C1/exercices.toml', "verif = { calcul = '11 + 3' }",
         "verif = { manuel = '''Raison secrète du contrôle.''' }")
    assert blind_key.main(['--module', M, '--racine', str(tree)]) == 0
    out = capsys.readouterr().out
    assert "question = 'MATH-101.C1.Q01'" in out and "question = 'MATH-101.C1.E01'" in out
    assert 'Relis la table de 2' not in out           # retour
    assert '$2 \\times 11 = 22$' not in out           # solution
    assert 'Additionne' not in out                    # indice
    assert 'Raison secrète' not in out                # verif
    assert "reponse = '14'" not in out and 'correct = true' not in out
    assert out.count('choix = []') == 4 and "texte = ''" in out
    curriculum = content.load_curriculum(tree, strict=False)
    text = blind_key.blind_view(curriculum, M)
    assert content.parse_toml(text, 'brouillon')['cle'][0]['question'] == f'{M}.C1.E01'


def test_blind_key_diagnostics_and_missing_only(tree: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert blind_key.main(['--module', 'DIAG-MATH', '--racine', str(tree), '--manquantes']) == 0
    assert 'Aucun item' in capsys.readouterr().out
    assert blind_key.main(['--module', 'diagnostics', '--racine', str(tree)]) == 0
    assert "question = 'DIAG-MATH.Q12'" in capsys.readouterr().out
    assert blind_key.main(['--module', 'MATH-999', '--racine', str(tree)]) == 2


def test_blind_key_never_prints_traps(tree: Path, capsys: pytest.CaptureFixture[str]) -> None:
    add_exercise(tree, "type = 'texte'\nenonce = '''Nom du mécanisme ?'''\nacceptees = ['''capitalisation''']",
                 "\n[[question.piege]]\nreponse = '''actualisation'''\nerreur = 'methode:x'\n"
                 "retour = '''Sens inverse.'''\n")
    assert blind_key.main(['--module', M, '--racine', str(tree), '--manquantes']) == 0
    out = capsys.readouterr().out
    assert 'Nom du mécanisme' in out
    assert 'capitalisation' not in out and 'actualisation' not in out and 'Sens inverse' not in out


def test_blind_key_prints_problem_parts_without_keys(tree: Path, capsys: pytest.CaptureFixture[str]) -> None:
    add_problem(tree)
    assert blind_key.main(['--module', M, '--racine', str(tree)]) == 0
    out = capsys.readouterr().out
    blocks = {block.split('\n', 1)[0]: block for block in out.split('\n\n') if block.startswith('# ─── ')}
    first = blocks[f'# ─── {E31}/1, partie a : texte, exercice, niveau 4']
    second = blocks[f'# ─── {E31}/1, partie b : nombre, exercice, niveau 4']
    statement = 'Un portefeuille contient $12$ actions achetées $30$ EUR chacune.'
    assert statement in first and statement in second
    assert 'somme des valeurs des lignes' in first and 'somme des valeurs des lignes' in second   # a, as context
    assert 'Combien vaut cette somme' in second and 'Combien vaut cette somme' not in first
    assert "partie = 'a'" in first and "partie = 'b'" in second and "partie = 'c'" not in out
    assert 'le double' not in out                                       # a later part is never shown
    for secret in ('valorisation', 'rendement', 'Sens inverse', '360', '720', 'Compté à la main',
                   'additionne les lignes', '\\times 30', "Relis l'énoncé", 'Voir le cours'):
        assert secret not in out, secret
    entries = content.parse_toml(blind_key.blind_view(content.load_curriculum(tree, strict=False), M),
                                 'brouillon')['cle']
    assert {(entry['question'], entry.get('partie')) for entry in entries
            if entry['question'].startswith(E31)} == {(f'{E31}/1', 'a'), (f'{E31}/1', 'b')}
    append(tree, f'modules/{M}/cles_independantes.toml', part_key(f'{E31}/1', 'a', 'valorisation'))
    assert blind_key.main(['--module', M, '--racine', str(tree), '--manquantes']) == 0
    out = capsys.readouterr().out
    assert "partie = 'b'" in out and "partie = 'a'" not in out


# --- new_module ----------------------------------------------------------------------------------------------

def test_new_module_fiche_and_content(tree: Path) -> None:
    created, kept = new_module.scaffold('MATH-102', root=tree)
    assert [path.name for path in created] == ['module.toml'] and kept == []
    curriculum = content.load_curriculum(tree, strict=True)
    assert curriculum.modules['MATH-102'].statut == 'fiche'
    edit(tree, 'modules/MATH-102/module.toml', "statut = 'fiche'", "statut = 'brouillon'")
    edit(tree, 'modules/MATH-102/module.toml', 'mois_debut = 1\nmois_fin = 1', 'mois_debut = 2\nmois_fin = 2')
    created, kept = new_module.scaffold('MATH-102', root=tree, content=True)
    names = sorted(path.relative_to(tree / 'modules/MATH-102').as_posix() for path in created)
    assert names == ['C1/diagnostic.toml', 'C1/exercices.toml', 'C1/lecon.md', 'C1/quiz.toml',
                     'cles_independantes.toml', 'examen.toml']
    assert [path.name for path in kept] == ['module.toml']
    curriculum, load_errors = content.load_with_errors(tree)
    assert [error for error in load_errors if 'MATH-102' in (error.path or '')] == []
    module = curriculum.modules['MATH-102']
    assert module.chapitres[0].lesson is not None and module.examen is not None
    issues = [issue for issue in lint(tree, module_id='MATH-102') if issue.code[0] in 'EC']
    assert all(issue.code in ('E003', 'E012') for issue in issues), show(issues)


def test_new_module_never_overwrites(tree: Path) -> None:
    before = (tree / f'modules/{M}/C1/lecon.md').read_text(encoding='utf-8')
    created, kept = new_module.scaffold(f'{M}.C1', root=tree)
    assert created == [] and len(kept) == 4
    assert (tree / f'modules/{M}/C1/lecon.md').read_text(encoding='utf-8') == before
    assert new_module.main([M, '--racine', str(tree)]) == 0
    assert new_module.main(['pas-un-id', '--racine', str(tree)]) == 2


def test_new_module_dossier_skeleton_loads(tmp_path: Path) -> None:
    root = build_tree(tmp_path / 'content')
    new_module.scaffold('MATH-102', root=root)
    edit(root, 'modules/MATH-102/module.toml', "statut = 'fiche'\nevaluation = 'examen'",
         "statut = 'brouillon'\nevaluation = 'dossier'")
    new_module.scaffold('MATH-102', root=root, content=True)
    curriculum = content.load_curriculum(root, strict=False)
    dossier = curriculum.modules['MATH-102'].dossier
    assert dossier is not None and len(dossier.criteres) == rules.DOSSIER_MIN_CRITERIA


# --- The real content tree -------------------------------------------------------------------------------------

def test_real_content_tree_clean() -> None:
    """The shipped content has no 'erreur' (deselect with -k 'not real_content' while it is written)."""
    issues = validate.validate(Path(paths.CONTENT_DIR))
    bad = errors(issues)
    assert bad == [], f'{len(bad)} erreur(s) dans academy/content :\n' + show(bad[:60])


@pytest.mark.parametrize(('checkpoint_id', 'accepted', 'near_misses'), [
    ('INFO-101.C1.P2', ('python --version', 'python3 -V', 'py --version', ' python -V\n'),
     ('python -v', 'python version', 'python-version', 'pythonV', 'Python --version')),
    ('INFO-101.C1.P3', ('ls', 'ls -l', 'dir', 'Get-ChildItem', 'gci', 'ls -la '),
     ('lsl', 'ls l', 'l s -l', 'ls-l', 'pwd')),
])
def test_real_content_command_checkpoints_are_strict(checkpoint_id: str, accepted: tuple[str, ...],
                                                     near_misses: tuple[str, ...]) -> None:
    # W005 on INFO-101.C1.P2/P3: the fold accepted 'python -v' and 'lsl'; strict=true keeps only the listed forms
    checkpoint = content.load_curriculum(Path(paths.CONTENT_DIR)).checkpoint(checkpoint_id)
    assert checkpoint.part.strict
    seed = grading.part_seed(checkpoint_id, checkpoint.part.id)
    for answer in accepted:
        assert grading.grade_part(checkpoint.part, answer, seed=seed).status == 'correct', answer
    for answer in near_misses:
        assert grading.grade_part(checkpoint.part, answer, seed=seed).status == 'incorrect', answer
