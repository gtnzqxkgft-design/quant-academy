from __future__ import annotations

# The merged curriculum in the shipped content (DECISIONS.md item 6; research report
# docs/quant_academy/recherche/04_curriculum.md §5, §6 and §10): catalogue size, the physics department, the
# reference plan at 25 h a week (months, monthly budget, ordering guards), month 1, the calendar and the
# references of the new fiches. The « Diriger » path (research report 06_diriger.md) adds 27 optional modules in PRO, the
# banking paths (research report 07_banque_marches.md) 10 more in FIN, PRO and REC, the audit of 2026-12-23 7 more: five for the
# path « Avant le master de finance » and two of proved mathematics. All stay out of the monthly budget, so the reference plan
# does not move.

from collections import defaultdict
from functools import cache
from pathlib import Path

import pytest

from academy import paths
from academy.engine import content, model, rules
from academy.tools import validate


@cache
def curriculum() -> model.Curriculum:
    return content.load_curriculum(Path(paths.CONTENT_DIR), strict=True)


def test_catalogue_size_and_departments():
    c = curriculum()
    # 126 of the merged curriculum, 27 of « Diriger », 10 of the banking paths, 7 of the audit of 2026-12-23,
    # 1 for the six projects (QUANT-409), 12 of the path « Intelligence artificielle » (three others were in INFO),
    # 14 of the path « Logistique et supply chain » (five others were in PRO), 14 of the path « Culture générale »,
    # 10 of the master and research levels of artificial intelligence, 6 of the same levels of mathematics,
    # 16 for the empty shelves of general culture and its 13 other essentials (PLAN_CULTURE.md)
    assert len(c.modules) == 126 + 27 + 10 + 7 + 1 + 12 + 14 + 14 + 10 + 6 + 16 + 13 and len(c.projects) == 24
    per_department = defaultdict(int)
    for module in c.modules.values():
        per_department[module.departement] += 1
    assert set(per_department) == set(model.DEPARTMENTS)
    assert per_department['PHYS'] == 22 and per_department['PRO'] == 9 + 28 - 5 and per_department['LOG'] == 14 + 5
    assert per_department['FIN'] == 12 + 6 + 4 and per_department['REC'] == 5 + 3
    assert per_department['IA'] == 12 + 3 + 10 and per_department['MATH'] == 16 + 2 + 6 and per_department['PROB'] == 10 + 1
    assert [d.id for d in sorted(c.departments.values(), key=lambda d: d.numero)] == list(model.DEPARTMENTS)
    assert c.departments['PHYS'].numero == 9 and c.departments['PHYS'].piste == 'physique'
    assert c.departments['REC'].numero == 10 and c.departments['REC'].separe
    assert c.departments['IA'].numero == 11 and not c.departments['IA'].separe
    assert c.departments['LOG'].numero == 12 and not c.departments['LOG'].separe
    assert c.departments['CULT'].numero == 13 and not c.departments['CULT'].separe and per_department['CULT'] == 14 + 16 + 13


def test_hours_of_the_merged_curriculum():
    # research report 04 §5.5: 6 755 h without the optional modules (modules 6 062 h, projects 693 h); 6 750 h since
    # FIN-102 lost its double-entry chapter, now in the optional FIN-109 (5 h, DECISIONS.md item 8)
    c = curriculum()
    hours = defaultdict(int)
    for module in c.modules.values():
        if not module.optionnel:
            hours[module.departement] += module.heures
    assert dict(hours) == {'MATH': 1005, 'PROB': 600, 'INFO': 447, 'IA': 310, 'FIN': 312, 'QUANT': 454, 'PORT': 255, 'HF': 208,
                           'PRO': 330, 'PHYS': 2040, 'REC': 120}
    assert sum(p.heures for p in c.projects.values()) == 693
    optional = {m.id: m.heures for m in c.modules.values() if m.optionnel}
    assert sum(hours.values()) == 6081
    assert {i: h for i, h in optional.items() if not i.startswith(('PRO-', 'FIN-', 'REC-', 'IA-', 'LOG-', 'CULT-'))} == {
        'INFO-601': 60, 'PHYS-501': 150, 'PHYS-502': 170, 'MATH-108': 35, 'MATH-206': 45, 'PROB-204': 28,
        'MATH-207': 45, 'MATH-208': 45, 'MATH-305': 40, 'MATH-401': 50, 'MATH-402': 45, 'MATH-601': 80}
    # the 27 modules of « Diriger », PRO-104 cut in two (24 h + 11 h for PRO-114); 150 h moved to LOG on 2026-12-30
    assert sum(h for i, h in optional.items() if i.startswith('PRO-')) == 738 - 150
    assert sum(h for i, h in optional.items() if i.startswith('LOG-')) == 150 + 244
    assert {i: h for i, h in optional.items() if i.startswith(('FIN-', 'REC-'))} == {
        'FIN-107': 18, 'FIN-108': 18, 'FIN-109': 5, 'FIN-110': 25, 'FIN-111': 15, 'FIN-112': 15, 'FIN-113': 10,
        'FIN-206': 25, 'FIN-207': 30, 'FIN-208': 25,
        'REC-101': 10, 'REC-201': 12, 'REC-202': 15}


def test_path_artificial_intelligence():
    # docs/quant_academy/PROGRAMME_IA.md: use and build first, then the mathematics, then the inside of the models
    c = curriculum()
    path = next(path for path in c.parcours if path.id == AI_PATH)
    own = [m for m in path.modules if m.startswith('IA-')]
    assert own == ['IA-101', 'IA-102', 'IA-201', 'IA-202', 'IA-203', 'IA-204', 'IA-302', 'IA-303', 'IA-304', 'IA-205',
                   'IA-301', 'IA-401', 'IA-402', 'IA-501', 'IA-502',
                   # master level, then research
                   'IA-403', 'IA-404', 'IA-405', 'IA-503', 'IA-504', 'IA-505', 'IA-506', 'IA-507', 'IA-601', 'IA-602']
    assert set(own) == {m for m in c.modules if m.startswith('IA-')} and len(path.modules) == 57
    for module in (c.modules[m] for m in own if c.modules[m].optionnel):
        assert module.departement == 'IA' and module.projet_titre and module.master_note, module.id
        assert len(module.objectifs) >= rules.MODULE_MIN_OBJECTIVES and len(module.theorie) >= 2, module.id
        assert all(len(chapter.objectifs) >= 2 for chapter in module.chapitres), module.id
        assert {s for chapter in module.chapitres for s in chapter.competences} == {s.id for s in module.competences}
        minutes = sum(ch.duree_min for ch in module.chapitres) / (60 * module.heures)
        assert 0.5 <= minutes <= 0.56 if module.evaluation == 'examen' else 0.78 <= minutes <= 0.82, module.id
        assert set(module.references) <= set(c.references), module.id


def test_curriculum_months_is_the_end_of_the_reference_plan():
    c = curriculum()
    last = max([m.mois_fin for m in c.modules.values()] + [p.mois_fin for p in c.projects.values()])
    assert last == rules.CURRICULUM_MONTHS
    assert all(1 <= m.mois_debut <= m.mois_fin for m in c.modules.values())


def test_phase_is_the_hundreds_digit():
    for module in curriculum().modules.values():
        assert module.semestre == module.phase == rules.phase_of(module.id)


def test_reference_plan_respects_the_monthly_budget():
    # E017 recomputed here: hours spread uniformly over mois_debut..mois_fin, never above the 25 h budget
    c = curriculum()
    load = defaultdict(float)
    load[1] += rules.INITIAL_DIAGNOSTICS_HOURS
    items = [m for m in c.modules.values() if not m.optionnel] + list(c.projects.values())
    for item in items:
        span = item.mois_fin - item.mois_debut + 1
        for month in range(item.mois_debut, item.mois_fin + 1):
            load[month] += item.heures / span
    assert max(load.values()) <= rules.MONTHLY_HOURS_BUDGET + 1e-9
    assert sorted(load) == list(range(1, rules.CURRICULUM_MONTHS + 1))


def test_month_one_at_25_hours():
    c = curriculum()
    starting = sorted(m.id for m in c.modules.values() if m.mois_debut == 1)
    assert starting == ['FIN-101', 'INFO-101', 'MATH-101', 'PHYS-101', 'PHYS-102', 'PRO-101', 'PRO-102']
    assert [p.id for p in c.projects.values() if p.mois_debut == 1] == ['PRJ-M01']
    assert (c.modules['PHYS-101'].mois_debut, c.modules['PHYS-101'].mois_fin) == (1, 1)
    # the three written modules keep their chapters
    assert all(c.modules[m].statut == 'redige' for m in ('MATH-101', 'INFO-101', 'FIN-101'))


@pytest.mark.parametrize('module_id', ['PHYS-101', 'PHYS-102'])
def test_first_physics_fiches_are_detailed(module_id):
    module = curriculum().modules[module_id]
    assert module.statut == 'brouillon' and module.evaluation == 'examen'   # chapters written, no exam yet
    assert len(module.chapitres) == 5
    assert sum(chapter.duree_min for chapter in module.chapitres) <= module.heures * 60
    own = {skill.id for skill in module.competences}
    covered = {skill for chapter in module.chapitres for skill in chapter.competences}
    assert covered == own
    assert rules.CRITICAL_SKILLS_MIN <= sum(skill.critique for skill in module.competences) <= rules.CRITICAL_SKILLS_MAX
    assert all(len(chapter.objectifs) >= 2 for chapter in module.chapitres)


@pytest.mark.parametrize('module_id, chapters, prerequisites, critical', [
    ('MATH-102', 5, ('MATH-101',), {'fonctions', 'polynomes', 'exponentielles', 'logarithmes'}),
    ('PROB-101', 6, ('MATH-102',), {'denombrement', 'probabilite', 'conditionnelle_intro', 'variable_esperance'}),
])
def test_first_quant_wave_is_open_for_writing(module_id, chapters, prerequisites, critical):
    """First wave of the quant track: status, chapters, skills and references the authors rely on."""
    c = curriculum()
    module = c.modules[module_id]
    assert module.statut == 'brouillon' and module.evaluation == 'examen'   # chapters in writing, no exam yet
    assert module.examen is None and not c.assessable(module_id)
    assert [chapter.id for chapter in module.chapitres] == [f'{module_id}.C{n}' for n in range(1, chapters + 1)]
    assert sum(chapter.duree_min for chapter in module.chapitres) <= module.heures * 60
    assert tuple(module.prerequis) == prerequisites
    own = {skill.id for skill in module.competences}
    assert {skill for chapter in module.chapitres for skill in chapter.competences} == own
    assert {skill.id for skill in module.competences if skill.critique} == {f'{module_id}:{s}' for s in critical}
    assert rules.CRITICAL_SKILLS_MIN <= len(critical) <= rules.CRITICAL_SKILLS_MAX
    assert all(len(chapter.objectifs) >= 2 for chapter in module.chapitres)
    assert set(module.references) <= set(c.references)


@pytest.mark.parametrize('module_id, evaluation, chapters, prerequisites, critical', [
    ('FIN-102', 'examen', 4, ('FIN-101',), {'bilan', 'compte_resultat', 'engagement'}),
    ('PRO-104', 'examen', 6, (), {'formules', 'tableau_croise', 'modele', 'controle'}),
    ('PRO-107', 'dossier', 5, (), set()),
    ('REC-101', 'dossier', 4, ('PRO-107',), set()),
])
def test_first_banking_wave_is_open_for_writing(module_id, evaluation, chapters, prerequisites, critical):
    """First wave of the banking paths: status, chapters, skills and references the authors rely on."""
    c = curriculum()
    module = c.modules[module_id]
    assert module.statut == 'brouillon' and module.evaluation == evaluation   # chapters in writing, no exam yet
    assert module.examen is None and module.dossier is None and not c.assessable(module_id)
    assert [chapter.id for chapter in module.chapitres] == [f'{module_id}.C{n}' for n in range(1, chapters + 1)]
    assert sum(chapter.duree_min for chapter in module.chapitres) <= module.heures * 60
    assert tuple(module.prerequis) == prerequisites
    own = {skill.id for skill in module.competences}
    assert {skill for chapter in module.chapitres for skill in chapter.competences} == own
    assert {skill.id for skill in module.competences if skill.critique} == {f'{module_id}:{s}' for s in critical}
    assert all(len(chapter.objectifs) >= 2 for chapter in module.chapitres)
    assert set(module.references) <= set(c.references)


@pytest.mark.parametrize('module_id, hours, chapters, prerequisites, critical, others', [
    ('MATH-103', 40, 6, ('MATH-102',), {'limites', 'derivee_definition', 'regles_derivation', 'variations'},
     {'continuite', 'approximation_affine', 'accroissements_finis'}),
    ('MATH-105', 25, 5, ('MATH-102',), {'vecteurs', 'produit_scalaire', 'matrices', 'systemes_lineaires'},
     {'inverse_determinant', 'independance'}),
    ('FIN-103', 20, 5, ('FIN-102',), {'lecture_bilan', 'lecture_resultat', 'flux_tresorerie', 'liens_etats'},
     {'documents_publies', 'consolidation'}),
])
def test_third_wave_is_open_for_writing(module_id, hours, chapters, prerequisites, critical, others):
    """First-year mathematics and consolidated accounts: status, hours, chapters, skills and references of the authors."""
    c = curriculum()
    module = c.modules[module_id]
    assert module.statut == 'brouillon' and module.evaluation == 'examen' and not module.optionnel
    assert module.examen is None and not c.assessable(module_id)      # chapters in writing, no exam yet
    assert module.heures == hours
    assert [chapter.id for chapter in module.chapitres] == [f'{module_id}.C{n}' for n in range(1, chapters + 1)]
    assert sum(chapter.duree_min for chapter in module.chapitres) <= 0.6 * 60 * hours   # the rest is practice and the exam
    assert tuple(module.prerequis) == prerequisites
    own = {skill.id: skill.critique for skill in module.competences}
    assert own == {f'{module_id}:{s}': s in critical for s in critical | others}
    assert {skill for chapter in module.chapitres for skill in chapter.competences} == set(own)
    assert rules.CRITICAL_SKILLS_MIN <= len(critical) <= rules.CRITICAL_SKILLS_MAX
    assert all(len(chapter.objectifs) >= 2 for chapter in module.chapitres)
    # every source was opened or, for a book, checked
    assert module.references and all(c.references[r].verifie_le for r in module.references)


def test_double_entry_is_outside_every_path():
    # a student who refuses to keep books reads accounts in FIN-102; the journal is in FIN-109, that no path contains
    c = curriculum()
    assert not any('FIN-109' in path.modules for path in c.parcours)
    assert not any('FIN-109' in module.prerequis for module in c.modules.values())
    skills = {skill.id for module in c.modules.values() for skill in module.competences}
    assert 'FIN-109:partie_double' in skills and 'FIN-102:partie_double' not in skills


def test_new_prerequisites_and_ordering_guards():
    c = curriculum()
    assert 'IA-301' in c.modules['QUANT-406'].prerequis
    for guarded, required in (('PHYS-201', ('MATH-103',)), ('PHYS-203', ('MATH-202',)), ('PHYS-304', ('MATH-204',)),
                              ('PHYS-403', ('MATH-204',)), ('IA-301', ('MATH-201', 'PROB-201'))):
        assert validate.ORDERING_GUARDS[guarded] == required
        closure, todo = set(), list(c.modules[guarded].prerequis)
        while todo:
            module_id = todo.pop()
            if module_id not in closure:
                closure.add(module_id)
                todo.extend(c.modules[module_id].prerequis)
        assert set(required) <= closure, guarded


def test_new_fiches_are_complete():
    c = curriculum()
    new = [m for m in c.modules.values() if m.departement == 'PHYS'] + [
        c.modules[m] for m in ('MATH-106', 'MATH-107', 'MATH-204', 'MATH-205', 'MATH-303', 'MATH-304', 'INFO-107',
                               'INFO-108', 'IA-301', 'IA-401', 'IA-402', 'PRO-102', 'PRO-402', 'PRO-403',
                               'PRO-501', 'REC-602')]
    assert len(new) == 38
    for module in new:
        assert module.statut == ('brouillon' if module.id in ('PHYS-101', 'PHYS-102', 'MATH-106', 'MATH-107', 'MATH-204',
                                                                'MATH-205', 'MATH-303', 'MATH-304', 'INFO-107', 'IA-301',
                                                                'IA-401', 'IA-402') else
                                 'fiche'), module.id
        # research report 04 §10.4: the level of a new fiche follows its phase
        assert module.niveau == ('fondamental' if module.phase == 1 else
                                 'intermediaire' if module.phase <= 3 else 'avance'), module.id
        assert len(module.objectifs) >= rules.MODULE_MIN_OBJECTIVES and len(module.theorie) >= 2, module.id
        assert module.chapitres and module.references and module.competences, module.id
        if module.departement == 'PHYS':
            assert module.master_recoupe == 'aucun'
    assert {m.id for m in new if m.evaluation == 'dossier'} == {'PRO-402', 'PRO-403', 'PRO-501', 'REC-602'}


DIRIGER_ENTRY = ('PRO-103', 'PRO-102', 'PRO-104', 'PRO-114', 'FIN-101', 'FIN-102', 'PRO-105', 'PRO-107', 'PRO-106',
                 'PRO-110', 'PRO-111', 'LOG-101', 'LOG-102', 'PRO-108', 'PRO-113')
BANKING_ENTRY = ('FIN-101', 'MATH-101', 'PRO-107', 'REC-101', 'PRO-104', 'FIN-102', 'FIN-103')
BANKING_PATHS = ('credit', 'tresorerie', 'negoce', 'banque-hedge-funds')
MASTER_PATH = 'avant-master'
AI_PATH = 'ia'
LOGISTICS_PATH = 'logistique'
CULTURE_PATH = 'culture'
CROSSED_PATHS = ('physique-finance', 'physique-ia', 'ia-finance')
SCIENCE_PATHS = ('maths', 'programmer')
DIRIGER_PATHS = ('diriger', 'diriger-industrie', 'diriger-entrepot', 'diriger-spatial', 'diriger-sante', 'diriger-sites')


def test_paths_groups_and_titles():
    c = curriculum()
    assert tuple(path.id for path in c.parcours) == (
        'quant', AI_PATH, MASTER_PATH) + BANKING_PATHS + SCIENCE_PATHS + CROSSED_PATHS + (CULTURE_PATH, LOGISTICS_PATH) + DIRIGER_PATHS      # « Quant » is the default
    assert {path.id: path.groupe for path in c.parcours} == {
        'quant': 'Marchés', AI_PATH: 'Intelligence artificielle', **dict.fromkeys((MASTER_PATH,) + BANKING_PATHS, 'Banque et finance'),
        **dict.fromkeys(SCIENCE_PATHS, 'Maths et programmation'), **dict.fromkeys((LOGISTICS_PATH,) + DIRIGER_PATHS, 'Opérations'), CULTURE_PATH: 'Culture',
        **dict.fromkeys(CROSSED_PATHS, 'Parcours croisés')}
    # « Diriger » starts with PRO-103, not written yet: checked, but not offered to the student
    assert {path.id for path in c.parcours if not path.publie} == set(DIRIGER_PATHS)
    # measured on a 360 px phone: the longest, 26 characters, takes 205 of the 220 px of a row of the list; longer ones wrap
    assert all(len(path.titre) <= 26 for path in c.parcours)


def test_science_paths_hold_written_modules_only():
    # 2026-12-29: finished modules of maths were in no path, so the app never proposed them
    c = curriculum()
    paths_by_id = {path.id: path.modules for path in c.parcours}
    assert not [m for path_id in SCIENCE_PATHS for m in paths_by_id[path_id] if c.modules[m].statut == 'fiche']
    assert {m.id for m in c.modules.values() if m.id.startswith('MATH-') and m.statut != 'fiche'} <= set(paths_by_id['maths'])
    everywhere = {m for modules in paths_by_id.values() for m in modules}
    assert {m.id for m in c.modules.values() if m.statut != 'fiche'} <= everywhere


def test_banking_paths():
    # 07_banque_marches.md: the same seven first modules everywhere, then credit, treasury, trading or the long path
    c = curriculum()
    paths_by_id = {path.id: path.modules for path in c.parcours if path.id in BANKING_PATHS}
    hours = {path_id: sum(c.modules[m].heures for m in modules) for path_id, modules in paths_by_id.items()}
    assert hours == {'credit': 181, 'tresorerie': 138, 'negoce': 163, 'banque-hedge-funds': 923}
    assert {path_id: len(modules) for path_id, modules in paths_by_id.items()} == {
        'credit': 11, 'tresorerie': 9, 'negoce': 10, 'banque-hedge-funds': 39}
    for path_id, modules in paths_by_id.items():
        assert modules[:len(BANKING_ENTRY)] == BANKING_ENTRY, path_id
        assert set(modules) <= set(paths_by_id['banque-hedge-funds']), path_id
    # offered because the whole entry is written or open for writing: no bare fiche is left
    assert not [m for m in BANKING_ENTRY if c.modules[m].statut == 'fiche']
    # the long path reaches the hedge fund modules without the quant models of phases 3 and 4
    assert not any(m.startswith('QUANT-') for m in paths_by_id['banque-hedge-funds'])


def test_banking_fiches_are_complete():
    c = curriculum()
    new = [c.modules[m] for m in ('FIN-107', 'FIN-108', 'FIN-109', 'FIN-206', 'FIN-207', 'FIN-208', 'REC-101',
                                  'REC-201', 'REC-202')]
    for module in new:
        written = (Path(paths.CONTENT_DIR) / 'modules' / module.id / 'C1' / 'cartes.md').exists()
        assert module.optionnel and module.statut == ('brouillon' if written else 'fiche'), module.id
        assert module.niveau in ('fondamental', 'intermediaire') and module.mois_debut >= 3, module.id
        assert len(module.objectifs) >= rules.MODULE_MIN_OBJECTIVES and len(module.theorie) >= 2, module.id
        assert module.projet_titre and module.master_note, module.id
        assert all(len(chapter.objectifs) >= 2 for chapter in module.chapitres), module.id
        assert {s for chapter in module.chapitres for s in chapter.competences} == {s.id for s in module.competences}
        minutes, critical = sum(ch.duree_min for ch in module.chapitres), sum(s.critique for s in module.competences)
        if module.evaluation == 'examen':
            assert 0.5 <= minutes / (60 * module.heures) <= 0.56, module.id
            assert rules.CRITICAL_SKILLS_MIN <= critical <= rules.CRITICAL_SKILLS_MAX, module.id
        else:
            assert 0.78 <= minutes / (60 * module.heures) <= 0.82 and critical == 0, module.id
        # every source of these fiches was opened or, for a book, checked
        assert module.references and all(c.references[r].verifie_le for r in module.references), module.id


def test_path_before_the_master():
    # audit of 2026-12-23, §6: a first circle of 19 modules, without which the student is not ready, then a second one of 8
    c = curriculum()
    path = next(path for path in c.parcours if path.id == MASTER_PATH)
    assert path.titre == 'Avant le master de finance' and path.publie
    first, second = path.modules[:19], path.modules[19:]
    assert set(first) == {'FIN-101', 'FIN-102', 'FIN-103', 'FIN-104', 'FIN-105', 'FIN-106', 'FIN-201', 'FIN-203', 'FIN-204',
                          'FIN-205', 'INFO-101', 'MATH-101', 'MATH-102', 'MATH-103', 'MATH-105', 'PORT-201', 'PRO-104',
                          'PRO-203', 'PROB-101'}
    assert set(second) == {'PROB-204', 'FIN-110', 'FIN-111', 'FIN-112', 'FIN-113', 'INFO-102', 'INFO-103', 'PRO-101'}
    assert len(path.modules) == 27
    assert sum(c.modules[m].heures for m in first) == 483 and sum(c.modules[m].heures for m in second) == 193
    # offered because it opens on written lessons: no bare fiche among the first ten modules
    assert not [m for m in path.modules[:10] if c.modules[m].statut == 'fiche']


def test_fiches_of_the_audit_are_complete():
    c = curriculum()
    new = [c.modules[m] for m in ('FIN-110', 'FIN-111', 'FIN-112', 'FIN-113', 'PROB-204', 'MATH-108', 'MATH-206')]
    for module in new:
        assert module.optionnel and module.evaluation == 'examen' and module.mois_debut >= 2, module.id
        assert module.niveau == ('fondamental' if module.phase == 1 else 'intermediaire'), module.id
        assert len(module.objectifs) >= rules.MODULE_MIN_OBJECTIVES and len(module.theorie) >= 2, module.id
        assert len(module.demonstrations) >= 2 and module.projet_titre and module.master_note, module.id
        assert all(len(chapter.objectifs) >= 2 for chapter in module.chapitres), module.id
        assert {s for chapter in module.chapitres for s in chapter.competences} == {s.id for s in module.competences}
        minutes, critical = sum(ch.duree_min for ch in module.chapitres), sum(s.critique for s in module.competences)
        # the hours of the audit: about half in the lessons, the rest in exercises, reviews and the exam
        assert 0.46 <= minutes / (60 * module.heures) <= 0.6, module.id
        assert rules.CRITICAL_SKILLS_MIN <= critical <= rules.CRITICAL_SKILLS_MAX, module.id
        assert module.references and all(c.references[r].verifie_le for r in module.references), module.id
    assert sum(len(module.chapitres) for module in new) == 6 + 4 + 4 + 3 + 6 + 6 + 7


def test_diriger_paths():
    # 06_diriger.md: a common core for several families of jobs, then one branch
    c = curriculum()
    paths_by_id = {path.id: path.modules for path in c.parcours if path.id not in (AI_PATH, MASTER_PATH, LOGISTICS_PATH, CULTURE_PATH) + BANKING_PATHS + SCIENCE_PATHS + CROSSED_PATHS}
    assert tuple(paths_by_id) == ('quant',) + DIRIGER_PATHS
    hours = {path_id: sum(c.modules[m].heures for m in modules) for path_id, modules in paths_by_id.items()}
    assert hours['quant'] == 2668 and len(paths_by_id['quant']) == 62
    assert hours['diriger'] == 825 + 14 and len(paths_by_id['diriger']) == 36
    assert sum(c.modules[m].heures for m in DIRIGER_ENTRY) == 315 + 14
    for path_id, modules in paths_by_id.items():
        if path_id != 'quant':
            assert modules[:len(DIRIGER_ENTRY)] == DIRIGER_ENTRY, path_id
    # every module of a branch is outside the core, and closes its path
    assert {modules[-1] for path_id, modules in paths_by_id.items() if '-' in path_id} == {
        'PRO-502', 'PRO-504', 'PRO-505', 'PRO-506', 'LOG-103'}
    # PRO-503 (ports) is in the catalogue, in no path
    assert c.modules['PRO-503'].optionnel and not any('PRO-503' in path.modules for path in c.parcours)
    # no Python module is needed before the data block: the simulations of the core run in a spreadsheet
    before_data = paths_by_id['diriger'][:paths_by_id['diriger'].index('INFO-101')]
    assert not any(m.startswith('INFO-') for m in before_data) and len(before_data) == 30


def test_diriger_fiches_are_complete():
    c = curriculum()
    new = [m for m in c.modules.values() if m.departement == 'PRO' and m.optionnel]
    assert len(new) == 28 - 5
    for module in new:
        # PRO-104, PRO-107, PRO-203 and PRO-204 are shared with other paths and open for writing
        assert module.statut == ('brouillon' if module.id in ('PRO-104', 'PRO-107', 'PRO-203', 'PRO-204') else 'fiche'), module.id
        assert module.mois_debut >= 2, module.id
        assert module.niveau == ('fondamental' if module.phase == 1 else
                                 'intermediaire' if module.phase <= 3 else 'avance'), module.id
        assert len(module.objectifs) >= rules.MODULE_MIN_OBJECTIVES and len(module.theorie) >= 2, module.id
        assert module.projet_titre and module.master_note, module.id
        assert all(len(chapter.objectifs) >= 2 for chapter in module.chapitres), module.id
        assert {s for chapter in module.chapitres for s in chapter.competences} == {s.id for s in module.competences}
        minutes, critical = sum(ch.duree_min for ch in module.chapitres), sum(s.critique for s in module.competences)
        if module.evaluation == 'examen':
            assert 0.5 <= minutes / (60 * module.heures) <= 0.56, module.id
            assert rules.CRITICAL_SKILLS_MIN <= critical <= rules.CRITICAL_SKILLS_MAX, module.id
        else:
            assert 0.78 <= minutes / (60 * module.heures) <= 0.82 and critical == 0, module.id
    # every source of these fiches was opened, except one still to be chosen (shared with PRO-403, W001)
    unverified = {r for m in new for r in m.references if not c.references[r].verifie_le}
    assert unverified == {'a-choisir-economie-spatiale'}


def test_path_logistics():
    # docs/quant_academy/PROGRAMME_LOGISTIQUE.md: see the chain, decide, model it in Python, lead it, then prove it on real cases
    c = curriculum()
    path = next(path for path in c.parcours if path.id == LOGISTICS_PATH)
    own = [m for m in path.modules if m.startswith('LOG-')]
    assert own == ['LOG-101', 'LOG-102', 'LOG-103', 'LOG-203', 'LOG-307', 'LOG-202', 'LOG-201', 'LOG-301', 'LOG-302', 'LOG-304',
                   'LOG-305', 'LOG-306', 'LOG-303', 'LOG-308', 'LOG-401', 'LOG-402', 'LOG-403', 'LOG-501', 'LOG-502']
    assert set(own) == {m for m in c.modules if m.startswith('LOG-')} and len(path.modules) == 32
    assert sum(len(c.modules[m].chapitres) for m in own) == 105
    for module in (c.modules[m] for m in own):
        assert module.departement == 'LOG' and module.optionnel and module.projet_titre and module.master_note, module.id
        assert module.niveau == ('fondamental' if module.phase == 1 else 'intermediaire' if module.phase <= 3 else 'avance'), module.id
        assert len(module.objectifs) >= rules.MODULE_MIN_OBJECTIVES and len(module.theorie) >= 2, module.id
        assert all(len(chapter.objectifs) >= 2 for chapter in module.chapitres), module.id
        assert {s for chapter in module.chapitres for s in chapter.competences} == {s.id for s in module.competences}
        minutes = sum(chapter.duree_min for chapter in module.chapitres) / (60 * module.heures)
        assert 0.5 <= minutes <= 0.56 if module.evaluation == 'examen' else 0.78 <= minutes <= 0.82, module.id
        assert module.references and all(c.references[r].verifie_le for r in module.references), module.id


def test_path_culture():
    # docs/quant_academy/PROGRAMME_CULTURE.md: think straight first, then history, society, arts, ideas, and an essay to defend
    c = curriculum()
    path = next(path for path in c.parcours if path.id == CULTURE_PATH)
    assert list(path.modules) == sorted(m for m in c.modules if m.startswith('CULT-')) and len(path.modules) == 43
    assert sum(len(c.modules[m].chapitres) for m in path.modules) == 254
    for module in (c.modules[m] for m in path.modules):
        assert module.departement == 'CULT' and module.optionnel and module.projet_titre and module.master_note, module.id
        assert module.niveau == ('fondamental' if module.phase == 1 else 'intermediaire' if module.phase <= 3 else 'avance'), module.id
        assert all(len(chapter.objectifs) >= 2 for chapter in module.chapitres), module.id
        assert {s for chapter in module.chapitres for s in chapter.competences} == {s.id for s in module.competences}
        assert module.references and all(c.references[r].verifie_le for r in module.references), module.id


def test_project_tracks():
    c = curriculum()
    assert {p.id for p in c.projects.values() if p.piste == 'physique'} == {'PRJ-M06', 'PRJ-11', 'PRJ-12', 'PRJ-13'}
    assert {p.id for p in c.projects.values() if p.piste == 'python'} == {'PRJ-14', 'PRJ-15'}
    assert c.projects['PRJ-16'].piste == 'lecture'
    assert all(p.piste in rules.TRACKS for p in c.projects.values())


def test_calendar_of_the_merged_curriculum():
    c = curriculum()
    by_kind = defaultdict(list)
    for entry in c.calendar:
        by_kind[entry.kind].append(entry)
    assert [e.id for e in by_kind['cumulatif']] == [f'CUM-T{k:02d}' for k in range(1, rules.CUMULATIVE_COUNT + 1)]
    assert [e.mois for e in by_kind['cumulatif']] == [3 * k for k in range(1, rules.CUMULATIVE_COUNT + 1)]
    assert [e.id for e in by_kind['jalon']] == ['JAL-M43']
    for entry in by_kind['examen_special']:
        # a special exam sits at the end of its projects in the reference plan
        assert entry.mois == max(c.projects[p].mois_fin for p in entry.projets), entry.id
    assert {'EXA-P2', 'EXA-P3', 'EXA-P4', 'EXA-FIN'} <= {e.id for e in by_kind['examen_special']}


def test_references_of_the_merged_curriculum():
    c = curriculum()
    used = {ref for module in c.modules.values() for ref in module.references}
    assert used <= set(c.references)
    for ref_id in ('mit-8-01sc', 'mit-8-282j', 'mit-16-001', 'curtis-orbital-mechanics', 'yang-2021-tests-classe'):
        reference = c.references[ref_id]
        assert reference.url.startswith('https://') and reference.verifie_le == '2026-12-16'
        assert 'page non ouverte' in reference.note or 'non relu' in reference.note
    for ref_id in ('carroll-ostlie', 'schutz-gr', 'boas-methods', 'ryden-cosmology', 'a-choisir-ia-generative'):
        reference = c.references[ref_id]
        assert reference.url == '' and reference.verifie_le == ''     # W001: shown as not verified
