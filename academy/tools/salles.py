from __future__ import annotations

# The rooms and shelves of a very large subject (academy/content/salles.toml): general culture has 24 disciplines, too
# many for one page. A shelf (« rayon ») is a matière of departements.toml; it lists every planned course, written or not.
# Read by the exporter (manifest.json, `salles`) and by the linter. The app shows a course that has a written module as
# a card, the others as « à venir »: nothing here says that a course exists.

import re
import tomllib
from pathlib import Path
from typing import Any

from academy.engine.model import Curriculum

SALLES_FILE = 'salles.toml'
NIVEAUX = (1, 2, 3)                      # essentiel, approfondir, niveau master
_ID_RE = re.compile(r'[a-z][a-z_]*\Z')
_SIGNE_RE = re.compile(r' ([?!;:»])')


def _lie(texte: str) -> str:
    """A sign never starts a line: the space before it does not break."""
    return _SIGNE_RE.sub('\u202f\\1', texte)


def lire(root: Path) -> list[dict[str, Any]]:
    """The tables of the file, as written; [] when the content has none."""
    path = Path(root) / SALLES_FILE
    if not path.is_file():
        return []
    return list(tomllib.loads(path.read_text(encoding='utf-8')).get('salle', []))


def problemes(curriculum: Curriculum, salles: list[dict[str, Any]]) -> list[str]:
    """What would make the page wrong: an unknown matière, a shelf twice, a module on no shelf or on two."""
    out: list[str] = []
    titres = {matiere for department in curriculum.departments.values() for matiere in department.matieres}
    vues: set[str] = set()
    ranges: dict[str, str] = {}
    for salle in salles:
        nom = salle.get('id', '')
        if not _ID_RE.match(nom) or not salle.get('titre') or not salle.get('phrase') or not salle.get('domaine'):
            out.append(f'salle « {nom} » : id, domaine, titre et phrase sont obligatoires')
        for rayon in salle.get('rayon', []):
            matiere = rayon.get('matiere', '')
            if matiere not in titres:
                out.append(f'rayon « {matiere} » : matière absente de departements.toml')
            if matiere in vues:
                out.append(f'rayon « {matiere} » : présent deux fois')
            vues.add(matiere)
            if not rayon.get('question') or not rayon.get('utile') or not rayon.get('cours'):
                out.append(f'rayon « {matiere} » : question, utile et cours sont obligatoires')
            for cours in rayon.get('cours', []):
                if cours.get('niveau') not in NIVEAUX or not cours.get('titre') or not cours.get('sujet'):
                    out.append(f'rayon « {matiere} » : un cours a besoin de niveau (1 à 3), titre et sujet')
                module_id = cours.get('module')
                if module_id is None:
                    continue
                if module_id in ranges:
                    out.append(f'module « {module_id} » : rangé deux fois')
                ranges[module_id] = matiere
                module = curriculum.modules.get(module_id)
                if module is not None and module.matiere != matiere:
                    out.append(f'module « {module_id} » : matière « {module.matiere} », rangé dans « {matiere} »')
    for module in curriculum.modules.values():
        if module.matiere in vues and module.id not in ranges:
            out.append(f'module « {module.id} » : absent de son rayon « {module.matiere} »')
    return out


def pour_app(curriculum: Curriculum, salles: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """`salles` of manifest.json (type SalleInfo of app/src/content/types.ts)."""
    titres = {matiere: titre for department in curriculum.departments.values() for matiere, titre in department.matieres.items()}
    return [{
        'id': salle['id'], 'domaine': salle['domaine'], 'titre': salle['titre'], 'phrase': _lie(salle['phrase']),
        'rayons': [{
            'id': rayon['matiere'].split('.', 1)[1], 'titre': titres[rayon['matiere']],
            'question': _lie(rayon['question']), 'utile': _lie(rayon['utile']),
            'cours': [{'niveau': cours['niveau'], 'titre': _lie(cours['titre']), 'sujet': _lie(cours['sujet']),
                       **({'module': cours['module']} if cours.get('module') in curriculum.modules else {})}
                      for cours in rayon['cours']],
        } for rayon in salle['rayon']],
    } for salle in salles]
