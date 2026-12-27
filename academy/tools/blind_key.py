from __future__ import annotations

# Blind keying (SPEC §11.2, E037): prints the public view of every question, or part of a probleme,
# that needs a second, independent key (qcm, qcm_multi, texte, ordre, and keys verified with
# verif = { manuel = … }), as a draft of cles_independantes.toml for the second keyer.
#
#   python -m academy.tools.blind_key --module MATH-101         a module (every chapter and the exam)
#   python -m academy.tools.blind_key --module DIAG-MATH        one initial diagnostic
#   python -m academy.tools.blind_key --module diagnostics      every initial diagnostic
#   options --manquantes (only items and parts without a second key yet), --racine DOSSIER
#
# What is printed comes from grading.public_view only: statement, choices in authored order (the elements
# of an « ordre » shuffled: their authored order is the key), unit,
# expected form, value set substituted; for a part of a probleme, the shared statement and the
# statements of the preceding parts as well (never their answers). Never a key (reponse, acceptees,
# correct), a solution, a hint, a trap, a verif or a feedback text. The second keyer fills each
# [[cle]] skeleton (question = item id, plus partie = part id for a part of a probleme) and the
# result goes, unchanged, to modules/<ID>/cles_independantes.toml (diagnostics/cles_independantes.toml
# for initial diagnostics); the linter then grades each second key against the item or part (E037).

import sys
from collections.abc import Sequence
from pathlib import Path

from academy import paths
from academy.engine import grading
from academy.engine.model import Curriculum, Item, Part, is_id
from academy.tools.validate import blind_key_id, blind_key_parts, load_for_lint

_TYPE_HELP = {
    'qcm': 'une seule option correcte : choix = [numéro]',
    'qcm_multi': 'toutes les options correctes : choix = [numéros]',
    'ordre': 'tous les numéros, dans le bon ordre : choix = [numéros]',
    'texte': 'la réponse attendue en toutes lettres : texte = \'…\'',
    'nombre': 'un nombre, tapé comme dans l\'application : texte = \'…\'',
    'fraction': 'une fraction p/q irréductible, tapée comme dans l\'application : texte = \'…\'',
    'expression': 'une expression, tapée comme dans l\'application : texte = \'…\'',
    'ensemble': 'un ensemble ou un intervalle, tapé comme dans l\'application : texte = \'…\'',
    'vecteur': 'les coordonnées, tapées comme dans l\'application : texte = \'(… ; …)\'',
    'matrice': 'les coefficients, tapés comme dans l\'application : texte = \'… ; … | … ; …\'',
    'droite': 'une équation de la droite, tapée comme dans l\'application : texte = \'…\'',
}


def scope_items(curriculum: Curriculum, scope: str) -> list[Item]:
    """Items of a module, of one initial diagnostic or of every initial diagnostic ('diagnostics'),
    in file order. Raises KeyError (French message) for an unknown scope."""
    if scope == 'diagnostics':
        return [item for diagnostic in curriculum.diagnostics.values() for item in diagnostic.items]
    if is_id('initial_diagnostic', scope):
        if scope not in curriculum.diagnostics:
            raise KeyError(f'diagnostic initial inconnu : {scope}')
        return list(curriculum.diagnostics[scope].items)
    module = curriculum.modules.get(scope)
    if module is None:
        raise KeyError(f'module inconnu : {scope}')
    items: list[Item] = []
    for chapter in module.chapitres:
        items += list(chapter.diagnostic) + list(chapter.exercices)
        if chapter.quiz is not None:
            items += list(chapter.quiz.pool)
    if module.examen is not None:
        for slot in module.examen.slots:
            items += list(slot.items)
    return items


def blind_targets(curriculum: Curriculum, scope: str, *,
                  missing_only: bool = False) -> list[tuple[Item, Part]]:
    """(public view of the item, public view of the part) for every item or part of a probleme of `scope`
    that E037 covers, in file order (optionally only those without a second key)."""
    out = []
    for item in scope_items(curriculum, scope):
        covered = blind_key_parts(item)
        if not covered:
            continue
        view = grading.public_view(item)
        for part in covered:
            if missing_only and blind_key_id(item, part) in curriculum.blind_keys:
                continue
            out.append((view, next(shown for shown in view.parts if shown.id == part.id)))
    return out


def _comment(text: str, indent: str = '#   ') -> list[str]:
    lines = text.strip('\n').split('\n') or ['']
    return [(indent + line).rstrip() for line in lines]


def _toml_literal(text: str) -> str:
    return "'" + text + "'" if "'" not in text and '\n' not in text else "'''" + text + "'''"


def render_item(item: Item, part_id: str = '') -> str:
    """One block of the draft: the public view as comments, then the [[cle]] skeleton to fill.
    `part_id` names a part of a probleme ('' for an atomic item)."""
    view = grading.public_view(item)          # idempotent; guarantees nothing secret is read below
    position = next(index for index, part in enumerate(view.parts) if part.id == part_id)
    part = view.parts[position]
    if part.id:
        lines = [f'# ─── {view.id}, partie {part.id} : {part.type}, {view.usage}, niveau {part.niveau}']
        lines.append('# Énoncé commun du problème :')
        lines += _comment(view.enonce)
        for previous in view.parts[:position]:
            lines.append(f'# Partie {previous.id} (déjà posée, pour le contexte) :')
            lines += _comment(previous.enonce)
        lines.append(f'# Partie {part.id}, à saisir :')
        lines += _comment(part.enonce)
    else:
        lines = [f'# ─── {blind_key_id(view)} : {part.type}, {view.usage}, niveau {view.niveau}']
        lines.append('# Énoncé :')
        lines += _comment(view.enonce)
    if part.choix:
        choices = part.choix
        if part.type == grading.ORDER_TYPE:
            lines.append('# Éléments à ranger (numérotés à partir de 0, dans le désordre) :')
            choices = tuple(part.choix[index] for index in grading.display_order(part, grading.part_seed(view.id, part.id)))
        else:
            lines.append('# Options (numérotées à partir de 0, dans l\'ordre du fichier) :')
        for index, choice in enumerate(choices):
            texts = _comment(choice.texte, '')
            lines.append(f'#   [{index}] {texts[0]}')
            lines += [f'#       {line}' for line in texts[1:]]
    if part.unite:
        lines.append(f'# Unité : {part.unite}')
    if part.forme and part.forme != 'libre':
        lines.append(f'# Forme demandée : {part.forme.replace("_", " ")}')
    if part.type in ('expression', 'vecteur', 'matrice') and tuple(part.variables) != ('x',):
        lines.append(f'# Variables : {", ".join(part.variables)}')
    lines.append(f'# À saisir : {_TYPE_HELP.get(part.type, "la réponse : texte = …")}')
    lines.append('[[cle]]')
    lines.append(f'question = {_toml_literal(view.id)}')
    if part.id:
        lines.append(f'partie = {_toml_literal(part.id)}')
    lines.append('choix = []' if part.choix else "texte = ''")
    return '\n'.join(lines)


def blind_view(curriculum: Curriculum, scope: str, *, missing_only: bool = False) -> str:
    """The whole draft for a scope (module id, DIAG id or 'diagnostics')."""
    targets = blind_targets(curriculum, scope, missing_only=missing_only)
    target = ('diagnostics/cles_independantes.toml' if scope == 'diagnostics' or is_id('initial_diagnostic', scope)
              else f'modules/{scope}/cles_independantes.toml')
    parts = sum(1 for _item, part in targets if part.id)
    header = [
        f'# Saisie aveugle des secondes clés : {scope} ({len(targets) - parts} item(s), {parts} partie(s) de '
        'problème).',
        f'# Destination : {target}. Remplis chaque [[cle]] à partir de ce texte seulement,',
        '# sans ouvrir les fichiers de questions ni les solutions. Une clé par item : un item issu d\'un jeu',
        '# de valeurs (…/1, …/2) a sa propre clé. Dans un problème, une clé par partie : garde la ligne',
        '# partie = \'…\' du squelette. Si un énoncé est ambigu, signale-le au lieu de deviner.',
        '',
    ]
    if not targets:
        header.append('# Aucun item à saisir.')
    return '\n'.join(header) + '\n' + '\n\n'.join(render_item(item, part.id) for item, part in targets) + '\n'


_USAGE = """Utilisation : python -m academy.tools.blind_key --module ID [--manquantes] [--racine DOSSIER]

  --module ID        module (MATH-101), diagnostic initial (DIAG-MATH) ou « diagnostics » (tous)
  --manquantes       seulement les items et parties qui n'ont pas encore de seconde clé
  --racine DOSSIER   dossier de contenu (défaut : academy/content)

Affiche la vue publique des questions QCM, texte, à ranger et à vérification manuelle, et des parties de problème
de ces types (énoncé, options ; pour une partie, l'énoncé commun et ceux des parties précédentes), jamais
la clé, la solution, les indices ni les pièges, suivie d'un squelette [[cle]] à remplir."""


def main(argv: Sequence[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, 'reconfigure', None)
        if callable(reconfigure):
            try:
                reconfigure(errors='replace')
            except Exception:
                pass
    args = list(sys.argv[1:] if argv is None else argv)
    scope: str | None = None
    root: Path | None = None
    missing_only = False
    index = 0
    while index < len(args):
        arg = args[index]
        if arg in ('-h', '--help', '--aide'):
            print(_USAGE)
            return 0
        if arg in ('--module', '--racine'):
            if index + 1 >= len(args):
                print(f'Option {arg} sans valeur.\n\n{_USAGE}', file=sys.stderr)
                return 2
            if arg == '--module':
                scope = args[index + 1]
            else:
                root = Path(args[index + 1])
            index += 2
            continue
        if arg.startswith('--module='):
            scope = arg.split('=', 1)[1]
        elif arg.startswith('--racine='):
            root = Path(arg.split('=', 1)[1])
        elif arg == '--manquantes':
            missing_only = True
        else:
            print(f'Argument inconnu : {arg}\n\n{_USAGE}', file=sys.stderr)
            return 2
        index += 1
    if scope is None:
        print(_USAGE, file=sys.stderr)
        return 2
    curriculum, _errors = load_for_lint(Path(root) if root is not None else Path(paths.CONTENT_DIR))
    try:
        text = blind_view(curriculum, scope, missing_only=missing_only)
    except KeyError as exc:
        print(f'Erreur : {exc.args[0] if exc.args else exc}', file=sys.stderr)
        return 2
    sys.stdout.write(text)
    return 0


if __name__ == '__main__':
    sys.exit(main())
