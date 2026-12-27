from __future__ import annotations

# Skeletons for content authors (SPEC §1: "scaffolds a fiche or an empty chapter skeleton").
#
#   python -m academy.tools.new_module MATH-104                  fiche modules/MATH-104/module.toml
#   python -m academy.tools.new_module MATH-104.C2               files of chapter C2 (lecon.md, diagnostic.toml,
#                                                               exercices.toml, quiz.toml)
#   python -m academy.tools.new_module MATH-104 --contenu        every chapter of the fiche, plus examen.toml or
#                                                               dossier.toml and cles_independantes.toml
#   option --racine DOSSIER                                      another content tree (default academy/content)
#
# A file that exists is never overwritten (it is listed as kept). Every text to write is marked
# « À RÉDIGER »; the linter refuses that marker in a module whose statut is 'redige' (C1xx of the
# file), so a skeleton can never pass for finished content. The skeletons parse and load; they do
# not pass the completeness checklist (§11.3), by design. Standard library only.

import re
import sys
import tomllib
from collections.abc import Sequence
from pathlib import Path

from academy import paths
from academy.engine import rules
from academy.engine.model import is_id

SKELETON_MARKER = 'À RÉDIGER'

_CHAPTER_RE = re.compile(r'(?P<module>[A-Z]+-[0-9]{3})\.C(?P<number>[1-9])\Z')


def _first_matiere(root: Path, department: str) -> str:
    """First matière of the department in departements.toml ('' if unknown)."""
    try:
        data = tomllib.loads((root / 'departements.toml').read_text(encoding='utf-8'))
    except Exception:
        return ''
    for entry in data.get('departement', []):
        if isinstance(entry, dict) and entry.get('id') == department:
            for matiere in entry.get('matiere', []):
                if isinstance(matiere, dict) and isinstance(matiere.get('id'), str):
                    return matiere['id']
    return ''


def fiche_text(module_id: str, *, matiere: str = '') -> str:
    """module.toml skeleton of a module (statut 'fiche', §3.2)."""
    prefix, number = module_id.split('-')
    semestre = int(number[0])
    first = 1                     # months come from the reference plan (rules.py): set them by hand
    marker = SKELETON_MARKER
    return f"""# Fiche {module_id} : squelette créé par tools/new_module.py. Remplace chaque « {marker} »,
# puis lance : python -m academy lint --module {module_id}
id = '{module_id}'
titre = '''{marker} : titre du module'''
departement = '{prefix}'
matiere = '{matiere or prefix + '.' + marker}'
niveau = 'fondamental'
semestre = {semestre}
mois_debut = {first}
mois_fin = {first}
heures = 1
statut = 'fiche'
evaluation = 'examen'
optionnel = false
prerequis = []
prerequis_critiques = []
objectifs = [
  '''{marker} : objectif 1.''',
  '''{marker} : objectif 2.''',
  '''{marker} : objectif 3.''',
]
theorie = [
  '''{marker} : théorie 1.''',
  '''{marker} : théorie 2.''',
]
demonstrations = [
  '''{marker} : démonstration 1.''',
]
references = []

[projet]
titre = '''{marker} : projet du module'''

[[competence]]
id = '{module_id}:competence_a'
titre = '''{marker} : compétence A'''
critique = true

[[competence]]
id = '{module_id}:competence_b'
titre = '''{marker} : compétence B'''
critique = false

[[competence]]
id = '{module_id}:competence_c'
titre = '''{marker} : compétence C'''
critique = false

[[chapitre]]
id = '{module_id}.C1'
titre = '''{marker} : titre du chapitre 1'''
duree_min = 120
objectifs = [
  '''{marker} : objectif du chapitre.''',
  '''{marker} : second objectif du chapitre.''',
]
competences = ['{module_id}:competence_a', '{module_id}:competence_b', '{module_id}:competence_c']
"""


def lesson_text(chapter_id: str) -> str:
    """lecon.md skeleton: the required blocks of §3.3, each marked."""
    marker = SKELETON_MARKER
    return f"""## {marker} : titre de la section 1 {{#S1}}

:::presentation
{marker} : pourquoi ce chapitre, en deux ou trois phrases.
:::

:::objectifs
- {marker} : premier objectif.
- {marker} : second objectif.
:::

:::definition id=def-a titre="{marker}"
{marker} : définition.
:::

:::propriete id=prop-a titre="{marker}"
{marker} : énoncé de la propriété.
:::

:::demonstration de=prop-a
{marker} : démonstration.
:::

:::exemple titre="{marker}"
{marker} : énoncé de l'exemple.

--- solution ---

{marker} : solution rédigée.
:::

## {marker} : titre de la section 2 {{#S2}}

{marker} : ajoute au moins un bloc finance (faits="…" ou sans_donnees="…"), un bloc python avec
sa sortie (ou sans_python sur le chapitre), deux points de contrôle et un second exemple.

:::exemple titre="{marker}"
{marker} : énoncé du second exemple.

--- solution ---

{marker} : solution rédigée.
:::

:::resume
{marker} : ce qu'il faut retenir de {chapter_id}.
:::

:::references
- aucune : {marker}
:::
"""


def question_file_text(kind: str, chapter_id: str) -> str:
    """diagnostic.toml, exercices.toml or quiz.toml skeleton (comments, plus the [quiz] header)."""
    marker = SKELETON_MARKER
    letter = {'diagnostic': 'D', 'exercices': 'E', 'quiz': 'Q'}[kind]
    lines = [
        f'# {kind}.toml de {chapter_id} : squelette créé par tools/new_module.py ({marker}).',
        f"# Questions [[question]] numérotées {chapter_id}.{letter}01, {chapter_id}.{letter}02, … sans trou.",
        '# Chaînes entre apostrophes (\'…\' ou \'\'\'…\'\'\'), jamais entre guillemets doubles (E002).',
        '# Champs : voir SPEC §3.4 ; verif obligatoire pour les clés nombre, fraction, expression, ensemble, vecteur,',
        '# matrice et droite.',
    ]
    if kind == 'diagnostic':
        lines.append(f'# Au moins {rules.CHAPTER_DIAGNOSTIC_MIN_QUESTIONS} questions avec renvoi (C120).')
    elif kind == 'exercices':
        lines.append('# Niveaux croissants dans le fichier ; au moins un indice par exercice (E036).')
    else:
        lines.append(f'# Au moins {rules.QUIZ_POOL_MIN_QUESTIONS} questions et {rules.QUIZ_POOL_MIN_ITEMS} items '
                     '(C140) ; ni code ni ouverte.')
    text = '\n'.join(lines) + '\n'
    if kind == 'quiz':
        text += f'\n[quiz]\nduree_min = 20\nn_questions = {rules.QUIZ_QUESTIONS}\n'
    return text


def exam_text(module_id: str) -> str:
    marker = SKELETON_MARKER
    return (f'# examen.toml de {module_id} : squelette créé par tools/new_module.py ({marker}).\n'
            f'# {rules.EXAM_QUESTIONS} emplacements {module_id}.X.Q01 à Q{rules.EXAM_QUESTIONS:02d} de '
            f'{rules.EXAM_QUESTION_POINTS} points, {rules.EXAM_PROBLEMS} problèmes {module_id}.X.P1 à '
            f'P{rules.EXAM_PROBLEMS} de {rules.EXAM_PROBLEM_POINTS} points ;\n'
            f'# au moins {rules.EXAM_MIN_VARIANTS} variantes et {rules.EXAM_MIN_ITEMS_PER_SLOT} items par '
            'emplacement (C150). Voir SPEC §3.5.\n\n'
            '[examen]\nduree_min = 120\ncalculatrice = false\n')


def dossier_text(module_id: str) -> str:
    marker = SKELETON_MARKER
    criteria = ''.join(f"\n[[critere]]\ntexte = '''{marker} : critère {index}'''\npoints = 5\n"
                       + ("cle = 'documentation'\n" if index == 1 else '')
                       for index in range(1, rules.DOSSIER_MIN_CRITERIA + 1))
    orals = ''.join(f"\n[[oral]]\nquestion = '''{marker} : question orale {index}'''\n"
                    for index in range(1, rules.DOSSIER_MIN_ORAL_QUESTIONS + 1))
    return (f'# dossier.toml de {module_id} : squelette créé par tools/new_module.py ({marker}). Voir SPEC §3.7.\n'
            f"consignes = '''{marker} : consignes du dossier.'''\n"
            f"livrables = ['''{marker} : livrable.''']\n"
            "format_oral = 'soutenance'\n" + criteria + orals)


def keys_text(module_id: str) -> str:
    return (f'# Secondes clés aveugles de {module_id} (E037), saisies par un second correcteur à partir de\n'
            f'# python -m academy.tools.blind_key --module {module_id} (jamais à partir des fichiers de questions).\n')


def _module_fiche_data(root: Path, module_id: str) -> dict | None:
    try:
        return tomllib.loads((root / 'modules' / module_id / 'module.toml').read_text(encoding='utf-8'))
    except Exception:
        return None


def scaffold(target: str, *, root: Path | None = None, content: bool = False) -> tuple[list[Path], list[Path]]:
    """Create the skeleton files of a module (fiche, and with content=True every chapter, the exam or
    dossier and the blind-key file) or of one chapter. Returns (created, kept); never overwrites.
    Raises ValueError (French message) for an invalid target."""
    base = Path(root) if root is not None else Path(paths.CONTENT_DIR)
    planned: list[tuple[Path, str]] = []
    found = _CHAPTER_RE.match(target)
    if found:
        module_id, number = found.group('module'), found.group('number')
        if not is_id('module', module_id):
            raise ValueError(f'« {target} » : identifiant de chapitre invalide')
        if not (base / 'modules' / module_id / 'module.toml').is_file():
            raise ValueError(f'module {module_id} sans fiche : crée-la d\'abord (python -m academy.tools.new_module '
                             f'{module_id})')
        planned += _chapter_files(base, module_id, number)
    elif is_id('module', target):
        folder = base / 'modules' / target
        planned.append((folder / 'module.toml',
                        fiche_text(target, matiere=_first_matiere(base, target.split('-')[0]))))
        if content:
            data = _module_fiche_data(base, target)
            chapters = []
            evaluation = 'examen'
            if data is not None:
                evaluation = data.get('evaluation', 'examen')
                chapters = [entry.get('id') for entry in data.get('chapitre', []) if isinstance(entry, dict)]
            else:
                chapters = [f'{target}.C1']
            for chapter_id in chapters:
                match = _CHAPTER_RE.match(chapter_id) if isinstance(chapter_id, str) else None
                if match:
                    planned += _chapter_files(base, target, match.group('number'))
            if evaluation == 'dossier':
                planned.append((folder / 'dossier.toml', dossier_text(target)))
            else:
                planned.append((folder / 'examen.toml', exam_text(target)))
            planned.append((folder / 'cles_independantes.toml', keys_text(target)))
    else:
        raise ValueError(f'« {target} » : attendu un identifiant de module (MATH-104) ou de chapitre (MATH-104.C2)')
    created: list[Path] = []
    kept: list[Path] = []
    for path, text in planned:
        if path.exists():
            kept.append(path)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8', newline='\n')
        created.append(path)
    return created, kept


def _chapter_files(base: Path, module_id: str, number: str) -> list[tuple[Path, str]]:
    chapter_id = f'{module_id}.C{number}'
    folder = base / 'modules' / module_id / f'C{number}'
    return [(folder / 'lecon.md', lesson_text(chapter_id)),
            (folder / 'diagnostic.toml', question_file_text('diagnostic', chapter_id)),
            (folder / 'exercices.toml', question_file_text('exercices', chapter_id)),
            (folder / 'quiz.toml', question_file_text('quiz', chapter_id))]


_USAGE = """Utilisation : python -m academy.tools.new_module ID [--contenu] [--racine DOSSIER]

  ID                 module (MATH-104 : crée la fiche) ou chapitre (MATH-104.C2 : crée ses fichiers)
  --contenu          avec un module : crée aussi les fichiers de chaque chapitre de la fiche, examen.toml
                     ou dossier.toml, et cles_independantes.toml
  --racine DOSSIER   dossier de contenu (défaut : academy/content)

Un fichier existant n'est jamais remplacé. Passe statut à 'brouillon' dans la fiche pour que le
contenu soit chargé."""


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    target: str | None = None
    root: Path | None = None
    content = False
    index = 0
    while index < len(args):
        arg = args[index]
        if arg in ('-h', '--help', '--aide'):
            print(_USAGE)
            return 0
        if arg == '--contenu':
            content = True
        elif arg == '--racine':
            if index + 1 >= len(args):
                print(f'Option --racine sans valeur.\n\n{_USAGE}', file=sys.stderr)
                return 2
            root = Path(args[index + 1])
            index += 1
        elif arg.startswith('--racine='):
            root = Path(arg.split('=', 1)[1])
        elif arg.startswith('-') or target is not None:
            print(f'Argument inconnu : {arg}\n\n{_USAGE}', file=sys.stderr)
            return 2
        else:
            target = arg
        index += 1
    if target is None:
        print(_USAGE, file=sys.stderr)
        return 2
    try:
        created, kept = scaffold(target, root=root, content=content)
    except ValueError as exc:
        print(f'Erreur : {exc}', file=sys.stderr)
        return 2
    base = Path(root) if root is not None else Path(paths.CONTENT_DIR)
    for path in created:
        print(f'créé : {_shown(path, base)}')
    for path in kept:
        print(f'conservé (existe déjà) : {_shown(path, base)}')
    found = _CHAPTER_RE.match(target)
    if found:
        data = _module_fiche_data(base, found.group('module')) or {}
        declared = {entry.get('id') for entry in data.get('chapitre', []) if isinstance(entry, dict)}
        if target not in declared:
            print(f"note : ajoute [[chapitre]] id = '{target}' dans modules/{found.group('module')}/module.toml "
                  '(sinon le linter signale E010)')
    return 0


def _shown(path: Path, base: Path) -> str:
    try:
        return path.relative_to(base).as_posix()
    except ValueError:
        return str(path)


if __name__ == '__main__':
    sys.exit(main())
