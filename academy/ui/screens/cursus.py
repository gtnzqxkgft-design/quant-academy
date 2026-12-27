from __future__ import annotations

# Screen 'cursus' (SPEC §9.2): the eight departments, then the separate department REC; modules by
# semester; per module: status pill, the three counters étudié / compris / validé, the evaluation
# (examen or dossier) and the lock reasons. Navigation by buttons (route callbacks).

import streamlit as st

from academy.engine import dashboard, rules
from academy.engine.model import Module
from academy.ui import state as S
from academy.ui import texts as T
from academy.ui import widgets as W

SCREEN = 'cursus'


def _counters(ctx: S.Ctx, module: Module) -> tuple[int, int, int, int]:
    states = [ctx.state.chapters.get(chapter.id) for chapter in module.chapitres]
    etudies = sum(1 for found in states if found is not None and found.etudie)
    compris = sum(1 for found in states if found is not None and found.compris)
    valides = sum(1 for found in states if found is not None and found.valide)
    return etudies, compris, valides, len(module.chapitres)


def _module_row(ctx: S.Ctx, module: Module) -> None:
    module_state = ctx.state.modules.get(module.id)
    statut = module_state.statut if module_state is not None else ('fiche' if module.statut == 'fiche' else 'verrouille')
    cols = st.columns([7, 2, 2])
    with cols[0]:
        line = T.CURSUS_MODULE_LINE.format(titre=module.titre, mois=T.fmt_months(module.mois_debut, module.mois_fin),
                                          evaluation=T.label(T.EVALUATION, module.evaluation))
        optional = f' ({T.CURSUS_OPTIONAL})' if module.optionnel else ''
        st.markdown(f'**{module.id}** — {line}{optional}')
        if module.chapitres:
            etudies, compris, valides, total = _counters(ctx, module)
            st.caption(T.CURSUS_COUNTERS.format(etudies=etudies, compris=compris, valides=valides, total=total))
        gate = ctx.state.gates.get(module.id)
        if module.statut != 'fiche' and gate is not None and not gate.ok and gate.reasons:
            st.caption(T.CURSUS_LOCKED.format(reasons=T.SEP.join(gate.reasons)))
    with cols[1]:
        W.status_pill(statut)
    with cols[2]:
        W.nav_button(T.OPEN_SCREEN, 'module', key=S.widget_key(SCREEN, 'open', module.id), m=module.id)


def render(ctx: S.Ctx) -> None:
    st.header(T.CURSUS_TITLE)
    st.caption(T.CURSUS_INTRO)
    counts = {count.departement: count for count in dashboard.department_counts(ctx.curriculum, ctx.state)}
    current = None
    for module in ctx.curriculum.modules.values():
        found = ctx.state.modules.get(module.id)
        if found is not None and found.statut in ('en_cours', 'disponible', 'pret', 'en_examen'):
            current = module.departement
            break
    for dept_id, titre, separe, numero in dashboard.department_order(ctx.curriculum):
        modules = [module for module in ctx.curriculum.modules.values()
                   if (module.departement or module.id.split('-', 1)[0]) == dept_id]
        if not modules:
            continue
        label = T.CURSUS_DEPT.format(numero=numero, titre=titre)
        if separe:
            label = f'{label} — {T.CURSUS_DEPT_SEPARATE}'
        with st.expander(label, expanded=dept_id == current):
            count = counts.get(dept_id)
            if count is not None:
                st.caption(T.CURSUS_DEPT_COUNTS.format(etudies=count.etudies, compris=count.compris,
                                                       valides=count.valides, chapitres=count.chapitres,
                                                       modules_valides=count.modules_valides, modules=count.modules))
            for semestre in sorted({module.semestre for module in modules}):
                st.markdown(f'**{T.CURSUS_SEMESTER.format(n=semestre, nom=rules.PHASES.get(semestre, ""))}**')
                for module in sorted((m for m in modules if m.semestre == semestre),
                                     key=lambda m: (m.mois_debut, m.id)):
                    _module_row(ctx, module)
