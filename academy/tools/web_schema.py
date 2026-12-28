from __future__ import annotations

# Shared JSON serialisation of questions for the v2 web app (docs/quant_academy/V2.md §3).
#
# One function per model type, used by both academy/tools/export_web.py (content compiler) and
# academy/tools/golden_web.py (grading parity cases), so the TypeScript grader always receives a
# question in exactly the shape the exporter ships. The shape is the `Question` / `QPart` types of
# app/src/content/types.ts: text meant for display goes in `*_md` fields (render-content.mjs adds
# the `*_html` siblings); grading fields are copied verbatim from academy/engine/model.py. `programme` (a
# program to write) and `affiche` (a program whose output is asked) are absent from every other question.

from typing import Any

from academy.engine.model import Choice, Item, Part, Trap
from academy.tools import programmes


def choice_to_json(choice: Choice) -> dict[str, Any]:
    return {
        'texte_md': choice.texte,
        'correct': bool(choice.correct),
        'erreur': choice.erreur,
        'retour_md': choice.retour,
    }


def trap_to_json(trap: Trap) -> dict[str, Any]:
    return {
        'reponse': trap.reponse,
        'erreur': trap.erreur,
        'retour_md': trap.retour,
        **({'tolerance': trap.tolerance} if trap.tolerance is not None else {}),
    }


def part_to_json(part: Part) -> dict[str, Any]:
    out = {
        'id': part.id,
        'type': part.type,
        'enonce_md': part.enonce,
        'points': float(part.points),
        'niveau': int(part.niveau),
        'reponse': part.reponse,
        'tolerance': part.tolerance,
        'unite': part.unite,
        'forme': part.forme,
        'variables': list(part.variables),
        'acceptees': list(part.acceptees),
        'strict': bool(part.strict),
        'choix': [choice_to_json(choice) for choice in part.choix],
        'pieges': [trap_to_json(trap) for trap in part.pieges],
        'solution_md': part.solution,
        'lab': part.lab,
    }
    if part.programme is not None:
        out['programme'] = programmes.exported(part.programme)       # runs the wrong programs, once per process
    if part.affiche is not None:
        out['affiche'] = part.affiche
    return out


def item_to_json(item: Item, *, kp: str | None = None, usage: str | None = None) -> dict[str, Any]:
    """`usage` overrides item.usage (for example 'carte' for a checkpoint shown as a card).

    The part of an atomic item (one part, id '') repeats the item's statement and solution: they are
    written once, on the item, and the part's copies are left empty (no grader reads them)."""
    parts = [part_to_json(part) for part in item.parts]
    if len(item.parts) == 1 and item.parts[0].id == '':
        if item.parts[0].enonce == item.enonce:
            parts[0]['enonce_md'] = ''
        if item.parts[0].solution == item.solution:
            parts[0]['solution_md'] = ''
    return {
        'id': item.id,
        'question_id': item.question_id,
        'jeu': item.jeu,
        'usage': usage or item.usage,
        'type': item.type,
        'niveau': int(item.niveau),
        'competences': list(item.competences),
        'kp': kp,
        'points': float(item.points),
        'enonce_md': item.enonce,
        'parts': parts,
        'indices_md': list(item.indices),
        'solution_md': item.solution,
        'calculatrice': item.calculatrice,
    }
