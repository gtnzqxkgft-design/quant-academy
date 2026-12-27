from __future__ import annotations

# Screen 'projets' (SPEC §3.6, §3.7, §6.7, §9.2): mini-projects, projects, practical exams and module
# dossiers. List: by type, then the dossiers, each with its status. One target (?p=<id>): fiche
# (description or consignes, deliverables, modules, opening rule), data and starter downloads,
# where the work stands (rendu, controls, rubric and defence with their source, auto-evaluation
# labelled "ne compte pas"), ONE form with the controls and the deliverable ("Enregistrer (en
# cours)", "Rendre pour correction": assessment.update_project), the grid, the oral questions after a
# rendu, and the way to the Professeur IA for the correction and the defence.
# A route never opens anything: update_project raises GateError when the target is closed.

from pathlib import Path

import streamlit as st

from academy.engine import assessment, dashboard, grading, rules
from academy.engine.mastery import Gate, ProjectState
from academy.engine.model import Critere, Module, Part, Project, RawAnswer, module_of_id, normalize_raw
from academy.ui import state as S
from academy.ui import texts as T
from academy.ui import widgets as W

SCREEN = 'projets'
_PROJECT_KINDS = ('mini_projet', 'projet', 'examen_pratique')
_MIME = {'.csv': 'text/csv', '.ipynb': 'application/x-ipynb+json', '.json': 'application/json',
         '.txt': 'text/plain', '.py': 'text/x-python', '.md': 'text/markdown'}


def _cell(text: object) -> str:
    return str(text).replace('|', '\\|').replace('\n', ' ')


def _bullets(lines: list[str] | tuple[str, ...]) -> str:
    return '\n'.join(f'- {line}' for line in lines)


def _project_state(ctx: S.Ctx, target: str) -> ProjectState:
    found = ctx.state.projects.get(target)
    if found is not None:
        return found
    return ProjectState(target, 'verrouille', None, 0, 0, None, None, None, None, None, None, ())


def _dossier_module(ctx: S.Ctx, target: str) -> Module | None:
    if not target.endswith('.DOSSIER'):
        return None
    module = ctx.curriculum.modules.get(module_of_id(target) or '')
    return module if module is not None and module.evaluation == 'dossier' else None


def defense_mode(ctx: S.Ctx, target: str) -> str:
    """Brief mode of the defence of a target: 'entretien' for a dossier whose oral is an interview."""
    module = _dossier_module(ctx, target)
    if module is not None and module.dossier is not None and module.dossier.format_oral == 'entretien':
        return 'entretien'
    return 'soutenance'


def saved_controls(ctx: S.Ctx, target: str) -> dict[str, RawAnswer]:
    """Latest saved value of each control (project_updated payloads merged in log order)."""
    found: dict[str, RawAnswer] = {}
    for event in ctx.events:
        if event.kind != 'project_updated' or event.ref_id != target:
            continue
        controls = event.payload.get('controles')
        if not isinstance(controls, dict):
            continue
        for control_id, raw in controls.items():
            try:
                value = normalize_raw(raw)
            except ValueError:
                continue
            if value is not None:
                found[str(control_id)] = value
    return found


# --- List ------------------------------------------------------------------------------------------------

def _row(ctx: S.Ctx, target: str, titre: str, debut: int, fin: int, fiche: bool, module_id: str) -> None:
    found = _project_state(ctx, target)
    cols = st.columns([6, 2, 2])
    with cols[0]:
        st.markdown(T.PRJ_LINE.format(id=target, titre=titre, mois=T.fmt_months(debut, fin)))
    with cols[1]:
        if fiche:
            W.status_pill('fiche', T.MODULE_STATUS['fiche'])
        else:
            W.status_pill(found.statut, T.label(T.PROJECT_STATUS, found.statut))
    with cols[2]:
        W.nav_button(T.OPEN_SCREEN, SCREEN, key=S.widget_key(SCREEN, 'open', target), p=target, m=module_id or None)


def _list(ctx: S.Ctx) -> None:
    module_id = ctx.route.get('m', '')
    if module_id not in ctx.curriculum.modules:
        module_id = ''
    st.caption(T.PRJ_INTRO.format(rubric=f'{rules.PROJECT_RUBRIC_PASS_PCT:g}', oral=f'{rules.DEFENSE_PASS_PCT:g}'))
    projects = sorted(ctx.curriculum.projects.values(), key=lambda p: (p.mois_debut, p.mois_fin, p.id))
    if module_id:
        projects = [project for project in projects if module_id in project.modules]
    shown = 0
    for kind in _PROJECT_KINDS:
        group = [project for project in projects if project.type == kind]
        if not group:
            continue
        st.subheader(T.PRJ_KIND[kind])
        for project in group:
            _row(ctx, project.id, project.titre, project.mois_debut, project.mois_fin, project.statut != 'redige',
                 module_id)
            shown += 1
    dossiers = sorted((m for m in ctx.curriculum.modules.values() if m.evaluation == 'dossier'
                       and (not module_id or m.id == module_id)), key=lambda m: (m.mois_debut, m.id))
    if dossiers:
        st.subheader(T.PRJ_KIND['dossier'])
        for module in dossiers:
            _row(ctx, f'{module.id}.DOSSIER', module.titre, module.mois_debut, module.mois_fin,
                 not ctx.curriculum.assessable(module.id) or module.dossier is None, module_id)
            shown += 1
    if not shown:
        st.info(T.PRJ_NONE)


# --- One target --------------------------------------------------------------------------------------------

def _modules_lines(ctx: S.Ctx, module_ids: tuple[str, ...]) -> list[str]:
    lines = []
    for module_id in module_ids:
        module = ctx.curriculum.modules.get(module_id)
        found = ctx.state.modules.get(module_id)
        statut = T.label(T.MODULE_STATUS, found.statut) if found is not None else '—'
        lines.append(T.PRJ_MODULE_LINE.format(id=module_id, titre=module.titre if module is not None else '',
                                              statut=statut))
    return lines


def _download(ctx: S.Ctx, path: Path, label: str, name: str, ident: str) -> None:
    try:
        data = path.read_bytes() if path.is_file() else None
    except OSError:
        data = None
    if data is None:
        st.caption(T.PRJ_FILE_MISSING.format(name=name))
        return
    st.download_button(label, data=data, file_name=name, mime=_MIME.get(path.suffix.lower(), 'application/octet-stream'),
                       key=S.widget_key(SCREEN, 'dl', ident))


def _files(ctx: S.Ctx, project: Project) -> None:
    if not project.donnees and not project.depart:
        return
    st.markdown(f'**{T.PRJ_FILES}**')
    root = Path(ctx.curriculum.root)
    for index, name in enumerate(project.donnees):
        _download(ctx, root / 'data' / name, T.PRJ_DATA_FILE.format(name=name), name, f'{project.id}_d{index}')
    for index, name in enumerate(project.depart):
        _download(ctx, root / 'projets' / project.id / name, T.PRJ_START_FILE.format(name=name), name,
                  f'{project.id}_s{index}')


def _where(ctx: S.Ctx, target: str, found: ProjectState) -> None:
    st.subheader(T.PRJ_STATE)
    lines: list[str] = []
    if found.rendu_on is not None and found.empreinte:
        lines.append(T.PRJ_RENDU.format(date=T.fmt_dt(found.rendu_on), empreinte=found.empreinte))
    else:
        lines.append(T.PRJ_NO_RENDU)
    if found.controles_total:
        lines.append(T.PRJ_CONTROLS_COUNT.format(ok=found.controles_ok, total=found.controles_total))
    if found.empreinte:
        if found.rubric_pct is not None:
            mandatory = T.NOT_EVALUATED if found.mandatory_ok is None else (T.YES if found.mandatory_ok else T.NO)
            lines.append(T.PRJ_RUBRIC.format(pct=dashboard.format_pct(found.rubric_pct),
                                             source=T.label(T.SOURCE, found.rubric_source), mandatory=mandatory))
        else:
            lines.append(T.PRJ_RUBRIC_NONE)
        if found.defense_pct is not None:
            lines.append(T.PRJ_DEFENSE.format(pct=dashboard.format_pct(found.defense_pct),
                                              source=T.label(T.SOURCE, found.defense_source),
                                              asked=found.defense_questions, required=found.defense_required))
        else:
            lines.append(T.PRJ_DEFENSE_NONE)
    if found.auto_evaluation_pct is not None:
        lines.append(T.PRJ_AUTO_EVAL.format(pct=dashboard.format_pct(found.auto_evaluation_pct),
                                            label=dashboard.AUTO_EVAL_LABEL))
    if found.validated_on is not None:
        lines.append(T.PRJ_VALIDATED_ON.format(date=T.fmt_day(found.validated_on)))
    st.markdown(_bullets(lines))
    if found.reasons and found.statut != 'valide':
        st.markdown(f'{T.PRJ_REASONS}\n\n{_bullets(list(found.reasons))}')
    module_id = module_of_id(target)
    if found.statut == 'rendu' and found.rubric_pct is None:
        W.nav_button(T.PRJ_GO_CORRECTION, 'professeur', key=S.widget_key(SCREEN, 'correction', target), primary=True,
                     m=module_id, p=target, mode='correction', cible=target)
    elif found.statut == 'rendu' and (found.defense_pct is None or found.defense_questions < found.defense_required):
        W.nav_button(T.PRJ_GO_DEFENSE, 'professeur', key=S.widget_key(SCREEN, 'defense', target), primary=True,
                     m=module_id, p=target, mode=defense_mode(ctx, target), cible=target)


def _criteria(criteres: tuple[Critere, ...]) -> None:
    if not criteres:
        return
    st.markdown(f'**{T.PRJ_CRITERIA}**')
    rows = [T.PRJ_CRITERIA_TABLE]
    for critere in criteres:
        mandatory = f'{T.YES} ({critere.cle})' if critere.cle else '—'
        rows.append(f'| {_cell(critere.texte)} | {T.fmt_points(critere.points)} | {mandatory} |')
    st.markdown('\n'.join(rows))


def _oral(questions: tuple[str, ...], found: ProjectState, format_oral: str | None) -> None:
    if not questions:
        return
    st.markdown(f'**{T.PRJ_ORAL}**')
    if format_oral:
        st.caption(T.PRJ_FORMAT.format(format=T.label(T.PRJ_FORMAT_ORAL, format_oral)))
    if not found.empreinte:
        st.caption(T.PRJ_ORAL_HIDDEN)
        return
    st.markdown('\n'.join(f'{index}. {question}' for index, question in enumerate(questions, start=1)))


def _form(ctx: S.Ctx, target: str, controls: tuple[Part, ...], found: ProjectState, gate: Gate) -> None:
    """ONE form: the controls, the links and the note, two submit buttons (update_project)."""
    key = f'prj:{target}'
    nonce = S.pending_id(key)[:8]
    locked = found.statut == 'valide'
    disabled = not ctx.state.writable or not gate.ok or locked
    if locked:
        st.caption(T.PRJ_VALIDATED_LOCK)
    saved = saved_controls(ctx, target)
    answers: dict[str, RawAnswer] = {}
    with st.form(S.widget_key(SCREEN, 'form', target, nonce), enter_to_submit=False):
        if controls:
            st.markdown(f'**{T.PRJ_CONTROLS}**')
        for part in controls:
            W.md(f'**{part.id})** {part.enonce}')
            order = grading.display_order(part, f'{target}|{part.id}')
            answers[part.id] = W.part_input(part, key=S.widget_key(SCREEN, 'ctl', f'{target}_{part.id}', nonce),
                                            value=saved.get(part.id), order=order, disabled=disabled,
                                            label=T.EVAL_ANSWER)
            W.lu_comme(part, saved.get(part.id))
            status = found.controles.get(part.id)
            if status and (status != 'vide' or part.id in saved):
                st.caption(T.PRJ_CONTROL_STATUS.format(id=part.id, status=T.label(T.PART_STATUS, status)))
        st.markdown(f'**{T.PRJ_DELIVERY}**')
        links = st.text_area(T.PRJ_LINKS, value='\n'.join(found.liens), help=T.PRJ_LINKS_HELP, height=100,
                             key=S.widget_key(SCREEN, 'links', target, nonce), disabled=disabled)
        note = st.text_area(T.PRJ_NOTE, value=found.note, height=100, key=S.widget_key(SCREEN, 'note', target, nonce),
                            disabled=disabled, max_chars=rules.STORED_ANSWER_MAX_CHARS)
        st.caption(T.PRJ_HAND_IN_HELP)
        if controls:
            st.caption(T.PRJ_CONTROLS_WRONG)
        cols = st.columns(2)
        with cols[0]:
            save = st.form_submit_button(T.PRJ_SAVE, disabled=disabled)
        with cols[1]:
            hand_in = st.form_submit_button(T.PRJ_HAND_IN, type='primary', disabled=disabled)
    if disabled or not (save or hand_in):
        return
    controles = {control_id: raw for control_id, raw in answers.items()
                 if raw not in ('', ()) and not (isinstance(raw, str) and not raw.strip())}
    liens = [line.strip() for line in str(links).splitlines() if line.strip()]
    statut = 'rendu' if hand_in else 'en_cours'
    events = S.build_events(lambda: assessment.update_project(
        ctx.curriculum, ctx.state, target, ctx.now, statut=statut, controles=controles, liens=liens,
        note=str(note), event_id=S.pending_id(key)))
    if events and S.commit(ctx, events, pending_keys=[key]):
        S.flash('success', T.PRJ_HANDED_IN if hand_in else T.PRJ_SAVED)
    st.rerun()


def _project(ctx: S.Ctx, project: Project) -> None:
    found = _project_state(ctx, project.id)
    st.header(f'{project.id} — {project.titre}')
    if project.statut != 'redige':
        W.status_pill('fiche', T.MODULE_STATUS['fiche'])
    else:
        W.status_pill(found.statut, T.label(T.PROJECT_STATUS, found.statut))
    st.markdown(T.PRJ_FIELDS.format(kind=T.label(T.PRJ_KIND_ONE, project.type),
                                    mois=T.fmt_months(project.mois_debut, project.mois_fin), heures=project.heures))
    if project.description:
        st.markdown(f'**{T.PRJ_DESCRIPTION}**')
        W.md(project.description)
    if project.livrables:
        st.markdown(f'**{T.PRJ_DELIVERABLES}**')
        W.md(_bullets(project.livrables))
    if project.modules:
        st.markdown(f'**{T.PRJ_MODULES}**')
        st.markdown(_bullets(_modules_lines(ctx, project.modules)))
        st.caption(T.PRJ_OPENING_EXAM if project.type == 'examen_pratique' else T.PRJ_OPENING_PROJECT)
    if project.statut != 'redige':
        st.info(T.PRJ_FICHE_ONLY)
        return
    gate = ctx.state.gates.get(project.id, Gate(False, ()))
    W.gate_box(gate)
    _files(ctx, project)
    _where(ctx, project.id, found)
    if W.readable(gate) or found.statut not in ('verrouille', 'ouvert'):
        _form(ctx, project.id, project.controles, found, gate)
    _criteria(project.criteres)
    _oral(project.questions_orales, found, None)


def _dossier(ctx: S.Ctx, module: Module) -> None:
    target = f'{module.id}.DOSSIER'
    found = _project_state(ctx, target)
    st.header(f'{target} — {module.titre}')
    spec = module.dossier
    fiche = spec is None or not ctx.curriculum.assessable(module.id)
    if fiche:
        W.status_pill('fiche', T.MODULE_STATUS['fiche'])
    else:
        W.status_pill(found.statut, T.label(T.PROJECT_STATUS, found.statut))
    st.markdown(T.PRJ_FIELDS.format(kind=T.PRJ_KIND_ONE['dossier'], mois=T.fmt_months(module.mois_debut, module.mois_fin),
                                    heures=module.heures))
    st.markdown(f'**{T.PRJ_MODULES}**')
    st.markdown(_bullets(_modules_lines(ctx, (module.id,))))
    st.caption(T.PRJ_OPENING_DOSSIER)
    W.nav_button(T.MODULE_FICHE, 'module', key=S.widget_key(SCREEN, 'module', module.id), m=module.id)
    if spec is None:
        st.info(T.PRJ_FICHE_ONLY)
        return
    if spec.consignes:
        st.markdown(f'**{T.PRJ_CONSIGNES}**')
        W.md(spec.consignes)
    if spec.livrables:
        st.markdown(f'**{T.PRJ_DELIVERABLES}**')
        W.md(_bullets(spec.livrables))
    if fiche:
        st.info(T.PRJ_FICHE_ONLY)
        return
    gate = ctx.state.gates.get(target, Gate(False, ()))
    W.gate_box(gate)
    _where(ctx, target, found)
    if W.readable(gate) or found.statut not in ('verrouille', 'ouvert'):
        _form(ctx, target, (), found, gate)
    _criteria(spec.criteres)
    _oral(spec.questions_orales, found, spec.format_oral)


# --- Entry -------------------------------------------------------------------------------------------------

def render(ctx: S.Ctx) -> None:
    target = ctx.route.get('p', '')
    module_id = ctx.route.get('m') or (module_of_id(target) if target else None)
    if target:
        W.back_button(SCREEN, key=S.widget_key(SCREEN, 'back', 'list'), m=ctx.route.get('m'))
    elif module_id:
        W.back_button('module', key=S.widget_key(SCREEN, 'back', 'module'), m=module_id)
    else:
        W.back_button('cursus', key=S.widget_key(SCREEN, 'back', 'cursus'))
    if not target:
        st.header(T.PRJ_TITLE)
        _list(ctx)
        return
    project = ctx.curriculum.projects.get(target)
    if project is not None:
        _project(ctx, project)
        return
    module = _dossier_module(ctx, target)
    if module is not None:
        _dossier(ctx, module)
        return
    st.header(T.PRJ_TITLE)
    st.warning(T.PRJ_UNKNOWN.format(id=target))
