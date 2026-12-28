from __future__ import annotations

# AI professor bridge of Quant Academy (SPEC §10): the session brief (Markdown, pasted by the student
# into any AI assistant) and the import of the "qa-rapport" JSON the assistant gives back. No API
# call, no key. Pure functions: the master prompt is read from academy/prompts/master_prompt.md only
# when the caller does not pass it; nothing else is read (no lab file, no corrige.py).
#
# The brief never contains (§10): an item the student has not attempted (no exercise, quiz or exam
# statement at all, except the student's own wrong answers of section 6 and the frozen answers of
# section 8), the key or the solution of any item (not even released ones: the brief has no use for
# them), the model solution of an `ouverte` part, the expected value of a project control, corrige.py.
# The `correction` mode holds the frozen `ouverte` answers and their binary criteria only.
#
# The import adds notes, rubric grades and defence grades of source 'ia', never an attempt, a status
# or a validation: one tutor_report (deterministic id, events.tutor_report_event_id) and at most one
# rubric_graded or defense_graded (event_id given by the caller), built by assessment.grade_rubric /
# assessment.grade_oral (§5.7, imported at call time) so that the checks of a pasted report and of a
# grading typed in the app are the same.
#
# Empreinte (§4.4): first 12 hex characters of the sha256 of the canonical JSON (ensure_ascii=False,
# sort_keys=True, separators=(',', ':')) of the frozen answers. For an attempt the hashed object is
# [{'item_id', 'part', 'raw'}] of its `ouverte` parts in paper order (attempt_answers), exactly what
# assessment.attempt_empreinte hashes; for a project or a dossier it is the empreinte of the latest
# rendu (ProjectState.empreinte, computed by assessment.update_project).
#
# Additions to the §10 listing (documented in the WP-C report): BRIEF_MODES, BriefError (invalid
# arguments, .message_fr), attempt_answers, attempt_empreinte, target_empreinte, pending_targets,
# REPORT_FORMAT, REPORT_VERSION, REPORT_KEYS, report_template.
#
# Interpretations:
# - correction: the target defaults to the oldest pending correction (attempt `en_attente`, then a
#   project or dossier `rendu` without its counting rubric); an attempt must still await its rubric.
# - soutenance needs a project or a dossier `rendu` (oral questions come after the rendu, §9.2);
#   `comite` dossiers get the investment-committee wording. entretien needs a dossier.
# - parse_report rejects (French message): an open attempt, a read-only store, a text over
#   REPORT_MAX_BYTES, no JSON, an unknown or missing field, a wrong format or version, a date that is
#   not ISO or is after tomorrow (the student's local day, engine/localtime.py), an unknown module,
#   chapter or skill, a chapter outside the module, an error tag that is not 'famille:detail' or
#   whose family is unknown, a target that does not await this grading (attempt with a counting
#   rubric already, project not `rendu`, defence complete), an empreinte different from the target's
#   current one, criteria or questions out of range, duplicated or incomplete (assessment rules).

import hashlib
import json
import re
from collections.abc import Mapping, Sequence
from datetime import date, datetime, timedelta, timezone
from typing import Literal

from academy.engine import dashboard, grading, localtime, rules
from academy.engine.mastery import MSG_LOCKED, MSG_READ_ONLY, AcademyState, AttemptRecord, ProjectState
from academy.engine.model import Chapter, Curriculum, Module, is_id, module_of_id
from academy.store import events as ev
from academy.store.events import Event

BriefMode = Literal['cours', 'remediation', 'correction', 'soutenance', 'entretien', 'sources']
BRIEF_MODES: tuple[str, ...] = ('cours', 'remediation', 'correction', 'soutenance', 'entretien', 'sources')
EVALUATED_MODES: tuple[str, ...] = ('correction', 'soutenance', 'entretien')
REPORT_FORMAT = 'qa-rapport'
REPORT_VERSION = 2
REPORT_KEYS: tuple[str, ...] = ('format', 'version', 'date', 'module', 'chapitre', 'notions_travaillees',
                                'erreurs_observees', 'a_retravailler', 'resume', 'evaluation')
SECTION_TITLES: tuple[str, ...] = (
    '1. Prompt maître', '2. Règles de session', '3. Mode', '4. Fiche du module et chapitre',
    "5. État de l'étudiant", '6. Erreurs récurrentes', '7. Références autorisées', '8. À évaluer',
    '9. Format de retour',
)
MSG_BRIEF_LOCKED = ("une épreuve est en cours : aucun brief ne peut être exporté avant la remise de la copie")
_OK_PLACEHOLDER = 'true ou false'


class BriefLocked(Exception):
    """Raised while an attempt is open: no brief can be exported during an assessment."""

    def __init__(self, message: str = MSG_BRIEF_LOCKED) -> None:
        self.message_fr = message
        super().__init__(message)


class BriefError(ValueError):
    """build_brief was called with invalid arguments (unknown mode, module, chapter or target)."""

    def __init__(self, message: str) -> None:
        self.message_fr = message
        super().__init__(message)


class ReportError(ValueError):
    """A pasted report is invalid; .message_fr says why."""

    def __init__(self, message: str) -> None:
        self.message_fr = message
        super().__init__(message)


# =================================================================================================
# Empreinte
# =================================================================================================

def _json_default(value: object) -> object:
    if isinstance(value, tuple):
        return list(value)
    if isinstance(value, Mapping):
        return dict(value)
    return str(value)


def empreinte(answers: object) -> str:
    """First 12 hex characters of the sha256 of the canonical JSON of frozen answers (§4.4)."""
    text = json.dumps(answers, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False,
                      default=_json_default)
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:rules.EMPREINTE_HEX_CHARS]


def attempt_answers(record: AttemptRecord) -> list[dict[str, object]]:
    """The frozen `ouverte` answers of a submitted attempt, in paper order: [{'item_id', 'part', 'raw'}]."""
    return [{'item_id': part.item_id, 'part': part.part_id,
             'raw': list(part.raw) if isinstance(part.raw, tuple) else part.raw}
            for part in record.parts if not part.auto]


def attempt_empreinte(record: AttemptRecord) -> str:
    """Empreinte of the frozen `ouverte` answers of an attempt (same as assessment.attempt_empreinte)."""
    return empreinte(attempt_answers(record))


def _record(state: AcademyState, attempt_id: str) -> AttemptRecord | None:
    return next((r for r in state.attempts if r.attempt_id == attempt_id), None)


def target_empreinte(curriculum: Curriculum, state: AcademyState, target_id: str) -> str | None:
    """Current empreinte of a correction target: an attempt (its ouverte answers), a project or a
    dossier (its latest rendu); None when the target is unknown or has nothing frozen."""
    if ev.is_uuid4(target_id):
        record = _record(state, target_id)
        return attempt_empreinte(record) if record is not None else None
    project = state.projects.get(target_id)
    return project.empreinte if project is not None else None


def pending_targets(state: AcademyState, mode: str = 'correction') -> list[str]:
    """Targets awaiting the grading a brief of this mode produces: attempts `en_attente` with ouverte
    parts awaiting their rubric, then projects and dossiers `rendu` without counting rubric
    (correction); projects and dossiers `rendu` whose defence is missing or incomplete (soutenance,
    entretien: dossiers only)."""
    found: list[str] = []
    if mode == 'correction':
        found.extend(r.attempt_id for r in state.attempts
                     if r.decision == 'en_attente' and r.awaiting_rubric and any(not p.auto for p in r.parts))
        found.extend(t for t, p in state.projects.items() if p.statut == 'rendu' and p.rubric_pct is None)
    elif mode in ('soutenance', 'entretien'):
        for target, project in state.projects.items():
            if mode == 'entretien' and not target.endswith('.DOSSIER'):
                continue
            if project.statut == 'rendu' and _defense_open(project):
                found.append(target)
    return found


def _defense_open(project: ProjectState) -> bool:
    return project.defense_pct is None or project.defense_questions < max(1, project.defense_required)


# =================================================================================================
# Brief
# =================================================================================================

def _aware(moment: datetime) -> datetime:
    if moment.tzinfo is None or moment.utcoffset() is None:
        return moment.replace(tzinfo=timezone.utc)
    return moment.astimezone(timezone.utc)


def _fence(text: str) -> str:
    """A tilde fence longer than any run of tildes or backticks in `text`."""
    longest = max([len(m) for m in re.findall(r'~+|`+', text)] + [0])
    return '~' * max(4, longest + 1)


def _fenced(text: str, info: str = '') -> str:
    fence = _fence(text)
    return f'{fence}{info}\n{text.rstrip()}\n{fence}'


def _raw_text(raw: object) -> str:
    if raw is None:
        return '(sans réponse)'
    if isinstance(raw, (list, tuple)):
        return ', '.join(str(v) for v in raw)
    return str(raw)


def _master_prompt(master_prompt: str | None) -> str:
    if master_prompt is not None:
        return master_prompt
    from academy import paths   # read only when not given (tests pass the text)
    try:
        return paths.PROMPT_PATH.read_text(encoding='utf-8')
    except Exception:
        return f'(prompt maître illisible : {paths.PROMPT_PATH.name})'


def _resolve_target(curriculum: Curriculum, state: AcademyState, mode: str, target_id: str | None) -> str:
    if target_id is None:
        pending = pending_targets(state, mode)
        if not pending:
            what = ('aucune copie ni aucun rendu en attente de correction' if mode == 'correction'
                    else 'aucun rendu en attente de soutenance')
            raise BriefError(f'{what} : indique une cible')
        return pending[0]
    if ev.is_uuid4(target_id):
        if mode != 'correction':
            raise BriefError(f'le mode {mode} porte sur un projet ou un dossier, pas sur une copie')
        record = _record(state, target_id)
        if record is None:
            raise BriefError(f'copie inconnue ou pas encore rendue : {target_id}')
        if record.decision == 'annule':
            raise BriefError('copie annulée : rien à corriger')
        if not any(not p.auto for p in record.parts):
            raise BriefError("cette copie n'a aucune réponse rédigée à corriger")
        if not record.awaiting_rubric:
            raise BriefError('cette copie a déjà une correction comptée (IA ou humaine)')
        return target_id
    project = state.projects.get(target_id)
    known = target_id in curriculum.projects or (target_id.endswith('.DOSSIER')
                                                 and module_of_id(target_id) in curriculum.modules)
    if project is None or not known:
        raise BriefError(f'cible inconnue : {target_id}')
    if mode == 'entretien' and not target_id.endswith('.DOSSIER'):
        raise BriefError("le mode entretien porte sur le dossier d'un module")
    if project.statut != 'rendu' or project.empreinte is None:
        raise BriefError(f"{target_id} n'a pas de rendu en attente (statut : {project.statut})")
    if mode == 'correction' and project.rubric_pct is not None:
        raise BriefError(f'{target_id} a déjà une correction comptée')
    if mode in ('soutenance', 'entretien') and not _defense_open(project):
        raise BriefError(f'{target_id} a déjà une soutenance complète')
    return target_id


def _target_module(curriculum: Curriculum, state: AcademyState, target: str) -> str | None:
    if ev.is_uuid4(target):
        record = _record(state, target)
        return record.module_id if record is not None else None
    if target.endswith('.DOSSIER'):
        return module_of_id(target)
    project = curriculum.projects.get(target)
    return project.modules[0] if project is not None and project.modules else None


def _default_chapter(curriculum: Curriculum, state: AcademyState, module_id: str | None) -> str | None:
    modules = [curriculum.modules[module_id]] if module_id else sorted(
        (m for m in curriculum.modules.values() if curriculum.assessable(m.id)),
        key=lambda m: (m.mois_debut, m.mois_fin))
    for module in modules:
        if module_id is None:
            module_state = state.modules.get(module.id)
            if module_state is not None and module_state.statut in ('valide', 'a_consolider'):
                continue
            gate = state.gates.get(module.id)
            if gate is None or not gate.ok:
                continue
        for chapter in module.chapitres:
            chapter_state = state.chapters.get(chapter.id)
            if chapter_state is None or not chapter_state.compris:
                return chapter.id
        if module_id is not None and module.chapitres:
            return module.chapitres[0].id
    return None


_MODE_TEXT: Mapping[str, str] = {
    'cours': ("Mode cours. L'étudiant lit la leçon du chapitre de la section 4 dans la plateforme. Ton premier "
              "message tient en quelques lignes : tu nommes le chapitre et tu lui demandes ce qu'il veut faire, "
              "par exemple poser une question sur un passage de la leçon, se faire réexpliquer une notion, "
              "s'entraîner sur des exercices, ou suivre tout le chapitre avec toi. Tu ne vois pas le texte de la "
              "leçon : pour une question sur un passage, tu lui demandes de coller ce passage avant de répondre. "
              "Les diagnostics de la plateforme sont facultatifs : tu ne lui demandes pas de les passer. S'il "
              "choisit tout le chapitre, tu suis la structure en 16 étapes du prompt maître (méthode "
              "d'enseignement). Dans tous les cas, tu "
              "fais travailler l'étudiant : une question avant chaque explication, des exemples qu'il tente "
              "d'abord, une vérification de compréhension après chaque notion. Les exercices, quiz et examens de "
              "la plateforme ne sont pas dans ce brief : tu inventes tes propres exercices et tu n'en donnes la "
              "solution qu'après une tentative."),
    'remediation': ("Mode remédiation. Tu travailles les erreurs récurrentes de la section 6 et les compétences à "
                    "retravailler de la section 5 : tu fais expliquer chaque erreur par l'étudiant, tu identifies la "
                    "notion en cause, puis tu proposes des exercices nouveaux que tu inventes (jamais ceux de la "
                    "plateforme), du plus simple au plus exigeant, avec l'explication après la tentative. "
                    "Si les sections 5 et 6 ne listent aucune erreur ni compétence à retravailler, tu le dis en une "
                    "phrase et tu proposes quelques exercices sur le chapitre de la section 4 pour repérer ses "
                    "erreurs."),
    'correction': ("Mode correction. Tu corriges les réponses figées de la section 8 avec la grille binaire : un "
                   "verdict vrai ou faux par critère, chaque critère jugé une seule fois, sans note globale ni "
                   "demi-point. Tu ne réécris pas la réponse, tu ne donnes pas de corrigé modèle et tu ne juges que ce "
                   "qui est écrit. Tu recopies l'identifiant de la cible et l'empreinte exactement dans le rapport."),
    'soutenance': ("Mode soutenance. Tu es le jury du projet ou du dossier de la section 8 : tu poses les questions "
                   "orales une par une, tu attends la réponse, tu contestes les limites (hypothèses, données, risques, "
                   "reproductibilité), puis tu notes chaque question vrai ou faux."),
    'comite': ("Mode soutenance devant un comité d'investissement. Tu es le comité : l'étudiant présente sa "
               "recommandation ; tu poses les questions de la section 8 une par une, tu attaques la thèse "
               "(valorisation, risques, scénario défavorable, liquidité, taille de position), puis tu notes chaque "
               "question vrai ou faux."),
    'entretien': ("Mode entretien. Tu simules un entretien de recrutement pour le métier du module : tu poses les "
                  "questions de la section 8 une par une, avec des relances sur chaque réponse, puis tu notes chaque "
                  "question vrai ou faux."),
    'sources': ("Mode sources. Tu aides l'étudiant à trouver des sources primaires (états financiers publiés, textes "
                "réglementaires, articles publiés, données officielles). Chaque source doit être vérifiable par "
                "l'étudiant : titre exact, auteur ou institution, date, lien. Tu n'inventes aucune référence ; sans "
                "source, tu écris « je n'ai pas de source »."),
}

_RULES_TEXT = (
    "- La plateforme est le registre officiel : seules ses épreuves valident. Tu ne déclares jamais un module, un "
    "chapitre ou une compétence validé, et ton rapport ne peut rien valider.\n"
    "- Tu ne donnes aucune solution avant que l'étudiant ait essayé.\n"
    "- Tu cites seulement les références de la section 7 ; tu écris « référence non vérifiée » pour celles qui sont "
    "marquées ainsi, et « je n'ai pas de source » quand aucune ne couvre le point.\n"
    "- Pas de flatterie : des constats factuels, les erreurs nommées précisément.\n"
    "- En Python, tu n'écris pas le code de la solution : questions, indices, relecture du code de l'étudiant.\n"
    "- Tu réponds en français et tu tutoies l'étudiant.\n"
    "- Quand l'étudiant écrit « rapport » ou annonce la fin de la séance, tu produis le rapport JSON de la "
    "section 9, seul, dans un bloc de code."
)


def _module_card(curriculum: Curriculum, module: Module | None, chapter: Chapter | None) -> str:
    if module is None:
        return 'Aucun module choisi pour cette séance.'
    lines = [f'**Module {module.id} — {module.titre}**', '',
             f'- Département : {module.departement} ; matière : {module.matiere} ; niveau : {module.niveau} ; '
             f'phase {module.semestre} ; mois {module.mois_debut} à {module.mois_fin} ; {module.heures} h.',
             f"- Évaluation : {'examen (10 questions et 3 problèmes)' if module.evaluation == 'examen' else 'dossier et oral'} ;"
             f" contenu : {module.statut}.",
             f"- Prérequis : {', '.join(module.prerequis) if module.prerequis else 'aucun'}"
             + (f" ; compétences critiques des prérequis : {', '.join(module.prerequis_critiques)}"
                if module.prerequis_critiques else '') + '.']
    for label, values in (('Objectifs', module.objectifs), ('Théorie', module.theorie),
                          ('Démonstrations', module.demonstrations)):
        if values:
            lines.append(f'- {label} :')
            lines.extend(f'  - {value}' for value in values)
    if module.competences:
        lines.append('- Compétences :')
        lines.extend(f"  - {skill.id} — {skill.titre}{' (critique)' if skill.critique else ''}"
                     for skill in module.competences)
    if module.master_recoupe:
        lines.append(f'- Recoupement avec le master : {module.master_recoupe}.')
    if chapter is not None:
        lines.extend(['', f'**Chapitre {chapter.id} — {chapter.titre}** ({chapter.duree_min} min prévues)'])
        if chapter.objectifs:
            lines.append('- Objectifs :')
            lines.extend(f'  - {value}' for value in chapter.objectifs)
        if chapter.lesson is not None and chapter.lesson.sections:
            lines.append('- Sections : ' + ' ; '.join(section.titre for section in chapter.lesson.sections) + '.')
        if chapter.competences:
            lines.append('- Compétences : ' + ', '.join(chapter.competences) + '.')
    return '\n'.join(lines)


def _day(value: object) -> str:
    """'2026-01-05' or '2026-01-05T23:30:00+00:00' (ISO date or timestamp of the snapshot) ->
    '05/01/2026' or '06/01/2026' (a timestamp gives its local day, localtime.parse_day)."""
    found = localtime.parse_day(value)
    if found is None:
        return str(value or '')[:10]
    return dashboard.format_day(found)


def _hours(value: object) -> str:
    return f'{float(value):.1f} h'.replace('.', ',')   # type: ignore[arg-type]


def _student_state(curriculum: Curriculum, state: AcademyState, snapshot: Mapping[str, object],
                   module: Module | None) -> str:
    lines: list[str] = []
    done, total = snapshot['domaines_diagnostiques']   # type: ignore[misc]
    calendar = snapshot['calendrier']   # type: ignore[assignment]
    lines.append(f'- Domaines diagnostiqués : {done}/{total}.')
    if isinstance(calendar, Mapping) and calendar.get('mois_prevu') is not None:
        lines.append(f"- Calendrier : mois prévu {calendar['mois_prevu']}, dernier mois entièrement validé "
                     f"{calendar['mois_valide']}, retard {calendar['retard_mois']} mois.")
    times = snapshot['temps_semaine']   # type: ignore[assignment]
    if isinstance(times, Mapping):
        parts = [f"{track} {_hours(value['fait_h'])} sur {_hours(value['objectif_h'])}" for track, value in times.items()]
        lines.append(f'- Temps de la semaine ({dashboard.TIME_LABEL}) : ' + ' ; '.join(parts) + '.')
    debts = snapshot['dettes']   # type: ignore[assignment]
    if debts:
        for debt in debts:   # type: ignore[union-attr]
            lines.append(f"- Dette : {debt['type']} {debt['cible']}, échue le {_day(debt['echeance'])}"
                         f"{' (bloquante)' if debt['bloquante'] else ''}.")
    else:
        lines.append('- Dettes : aucune.')
    if module is not None:
        entry = next((m for m in snapshot['modules'] if m['id'] == module.id), None)   # type: ignore[union-attr]
        if entry is not None:
            text = (f"- Module {module.id} : statut {entry['statut']} ; chapitres étudiés {entry['chapitres_etudies']}, "
                    f"compris {entry['chapitres_compris']}, validés {entry['chapitres_valides']} sur {entry['chapitres']}")
            if 'exercices' in entry:
                text += f" ; exercices réussis sans aide {entry['exercices_sans_aide']}/{entry['exercices']}"
            if entry.get('valide_le'):
                text += (f" ; validé le {_day(entry['valide_le'])} "
                         f"({dashboard.format_pct(entry.get('score_validation'))}, preuve : {entry.get('preuve_validation')})")
            if entry.get('reevaluation_due'):
                text += f" ; prochaine réévaluation le {_day(entry['reevaluation_due'])}"
            lines.append(text + '.')
            last = entry.get('dernier_examen')
            if isinstance(last, Mapping):
                lines.append(f"- Dernier examen : {last['decision_texte']} le {_day(last['remise'])}, score "
                             f"{dashboard.format_pct(last['score'])}.")
        for row in snapshot['chapitres']:   # type: ignore[union-attr]
            if row['module'] != module.id:
                continue
            lines.append(f"- Chapitre {row['id']} : {row['statut']} — {row['preuve']} ; prochaine étape : "
                         f"{row['prochaine_etape']}.")
        for skill in snapshot['competences']:   # type: ignore[union-attr]
            if skill['module'] != module.id:
                continue
            evidence = 'aucune preuve' if skill['preuve'] == 'aucune' else f"preuve {skill['preuve']}"
            pct = dashboard.format_pct(skill['pct'])
            when = f", le {_day(skill['derniere_preuve'])}" if skill['derniere_preuve'] else ''
            lines.append(f"- Compétence {skill['id']} : {skill['statut']} ({pct}, {evidence}{when}).")
    notions = snapshot['notions_a_reviser']   # type: ignore[assignment]
    if isinstance(notions, Mapping):
        rework = sorted(set(notions.get('competences', [])) | set(notions.get('professeur', [])))
        if rework:
            lines.append('- Compétences à retravailler : ' + ', '.join(rework) + '.')
    text = '\n'.join(lines)
    if len(text) > rules.BRIEF_SNAPSHOT_MAX_CHARS:
        text = text[:rules.BRIEF_SNAPSHOT_MAX_CHARS].rsplit('\n', 1)[0] + '\n- (état tronqué)'
    return text


def _statement(curriculum: Curriculum, item_id: str, part_id: str) -> str:
    """Public statement of an item part (no key, no choice flag, no solution)."""
    try:
        item = curriculum.item(item_id)
    except KeyError:
        return '(énoncé absent du contenu actuel)'
    part = next((p for p in item.parts if p.id == part_id), item.parts[0] if item.parts else None)
    texts = [item.enonce.strip()]
    if part is not None and part.enonce.strip() and part.enonce.strip() != item.enonce.strip():
        texts.append(f'({part.id}) {part.enonce.strip()}' if part.id else part.enonce.strip())
    if part is not None and part.affiche is not None:
        texts.append('Programme montré :\n' + part.affiche)
    if part is not None and part.choix:
        # Never the file's order (the key is often authored first, AUTHORING §6.10): the order of the
        # exercise screen, without numbers; the example names the chosen option by its text (ASM-4/5).
        order = grading.display_order(part, f'{item.id}|{part.id}')
        texts.append(('Éléments à ranger' if part.type == 'ordre' else 'Options') + ' (ordre mélangé) : ' + ' ; '.join(part.choix[index].texte for index in order))
    return '\n'.join(t for t in texts if t)


def _errors_section(curriculum: Curriculum, state: AcademyState, now: datetime, module: Module | None) -> str:
    stats = dashboard.recurring_errors(state, now)
    if module is not None:
        stats.sort(key=lambda s: (not any(k.startswith(module.id + ':') for k in s.skills), -s.count_recent, s.tag))
    if not stats:
        return (f'Aucune erreur récurrente ({rules.RECURRING_ERROR_MIN} fois ou plus en '
                f'{rules.RECURRING_ERROR_WINDOW_DAYS} jours).')
    blocks: list[str] = []
    for stat in stats:
        family = stat.tag.split(':', 1)[0]
        lines = [f"### {stat.tag} — {stat.count_recent} fois en {rules.RECURRING_ERROR_WINDOW_DAYS} jours "
                 f"({stat.count} au total)"]
        if family in curriculum.error_families:
            lines.append(f'Famille : {curriculum.error_families[family]}.')
        if stat.skills:
            lines.append('Compétences : ' + ', '.join(stat.skills) + '.')
        for example in stat.examples[:rules.ERROR_EXAMPLES_MAX]:
            item_id = str(example.get('item_id', ''))
            part = str(example.get('part', ''))
            lines.append(f"Exemple ({item_id}{' partie ' + part if part else ''}, {_day(example.get('date', ''))}) :")
            lines.append(_fenced(_statement(curriculum, item_id, part)))
            lines.append("Réponse de l'étudiant :")
            lines.append(_fenced(str(example.get('reponse', ''))))
        blocks.append('\n'.join(lines))
    return '\n\n'.join(blocks)


def _references_section(curriculum: Curriculum, module: Module | None, chapter: Chapter | None) -> str:
    ids: list[str] = list(module.references) if module is not None else []
    citations = chapter.lesson.citations if chapter is not None and chapter.lesson is not None else ()
    for citation in citations:
        if citation.ref_id and citation.ref_id not in ids:
            ids.append(citation.ref_id)
    lines: list[str] = []
    for ref_id in ids:
        reference = curriculum.references.get(ref_id)
        if reference is None:
            lines.append(f'- {ref_id} : référence absente du registre (référence non vérifiée).')
            continue
        who = ', '.join(v for v in (reference.auteurs, reference.institution) if v)
        verified = f'vérifiée le {_day(reference.verifie_le)}' if reference.verifie_le else 'non vérifiée'
        url = f' — {reference.url}' if reference.url else ''
        lines.append(f'- {reference.id} : {reference.titre}' + (f' ({who})' if who else '') + f'{url} — {verified}.')
    if not lines:
        lines.append("- Aucune référence enregistrée : écris « je n'ai pas de source » pour tout point à sourcer.")
    if citations:
        lines.extend(['', f'Ce que couvre chaque citation du chapitre {chapter.id if chapter else ""} :'])
        for citation in citations:
            lines.append(f"- {citation.ref_id or 'aucune'} : {citation.couvre}")
    return '\n'.join(lines)


def _attempt_section(curriculum: Curriculum, record: AttemptRecord) -> tuple[str, list[dict[str, object]]]:
    lines = [f'- Cible : {record.attempt_id}', f'- Épreuve : {record.assessment_id} (copie remise le '
             f'{dashboard.format_day(record.submitted_at)})', f'- Empreinte : {attempt_empreinte(record)}', '',
             'Réponses rédigées figées, dans l\'ordre de la copie ; critères binaires numérotés à partir de 0 :']
    template: list[dict[str, object]] = []
    for part in record.parts:
        if part.auto:
            continue
        lines.extend(['', f"### {part.item_id}{' partie ' + part.part_id if part.part_id else ''} ({part.points:g} points)",
                      'Énoncé :', _fenced(_statement(curriculum, part.item_id, part.part_id)),
                      "Réponse de l'étudiant :", _fenced(_raw_text(part.raw)), 'Critères :'])
        criteria = _criteria(curriculum, part.item_id, part.part_id)
        if not criteria:
            lines.append('- (critères absents du contenu actuel : cette partie ne peut pas être corrigée ici)')
        for index, (texte, points) in enumerate(criteria):
            lines.append(f'{index}. {texte} ({points:g} point{"s" if points > 1 else ""})')
            template.append({'item': part.item_id, 'partie': part.part_id, 'critere': index, 'ok': _OK_PLACEHOLDER})
    return '\n'.join(lines), template


def _criteria(curriculum: Curriculum, item_id: str, part_id: str) -> list[tuple[str, float]]:
    try:
        item = curriculum.item(item_id)
    except KeyError:
        return []
    part = next((p for p in item.parts if p.id == part_id), None)
    return [(c.texte, c.points) for c in part.criteres] if part is not None else []


def _grid(curriculum: Curriculum, target: str) -> tuple[list[tuple[str, float, str | None]], tuple[str, ...], str]:
    """(criteria, oral questions, oral format) of a project or a dossier."""
    if target.endswith('.DOSSIER'):
        module = curriculum.modules.get(module_of_id(target) or '')
        if module is None or module.dossier is None:
            return [], (), 'soutenance'
        spec = module.dossier
        return [(c.texte, c.points, c.cle) for c in spec.criteres], spec.questions_orales, spec.format_oral
    project = curriculum.projects.get(target)
    if project is None:
        return [], (), 'soutenance'
    return [(c.texte, c.points, c.cle) for c in project.criteres], project.questions_orales, 'soutenance'


def _project_section(curriculum: Curriculum, state: AcademyState, target: str, mode: str
                     ) -> tuple[str, list[dict[str, object]], str]:
    project = state.projects[target]
    criteria, questions, oral = _grid(curriculum, target)
    lines = [f'- Cible : {target}', f'- Rendu du {dashboard.format_day(project.rendu_on)} ; empreinte : {project.empreinte}']
    if target.endswith('.DOSSIER'):
        module = curriculum.modules.get(module_of_id(target) or '')
        if module is not None and module.dossier is not None:
            lines.append('- Consignes :')
            lines.append(_fenced(module.dossier.consignes))
            if module.dossier.livrables:
                lines.append('- Livrables attendus : ' + ' ; '.join(module.dossier.livrables) + '.')
    else:
        spec = curriculum.projects.get(target)
        if spec is not None:
            lines.append(f'- Projet : {spec.titre} ({spec.type})')
            if spec.description.strip():
                lines.append(_fenced(spec.description))
            if spec.livrables:
                lines.append('- Livrables attendus : ' + ' ; '.join(spec.livrables) + '.')
    lines.append('- Liens du rendu : ' + (' ; '.join(project.liens) if project.liens else 'aucun') + '.')
    if project.note.strip():
        lines.extend(["- Note de l'étudiant :", _fenced(project.note)])
    if project.controles_total:
        lines.append(f'- Contrôles automatiques : {project.controles_ok}/{project.controles_total} justes.')
    template: list[dict[str, object]] = []
    if mode == 'correction':
        lines.extend(['', 'Grille binaire (critères numérotés à partir de 0) :'])
        for index, (texte, points, cle) in enumerate(criteria):
            tag = {'documentation': ' [obligatoire : documentation]',
                   'reproductible': ' [obligatoire : reproductible]'}.get(cle or '', '')
            lines.append(f'{index}. {texte} ({points:g} point{"s" if points > 1 else ""}){tag}')
            template.append({'item': '', 'partie': '', 'critere': index, 'ok': _OK_PLACEHOLDER})
    else:
        required = len(questions) if target.endswith('.DOSSIER') else min(rules.DEFENSE_MIN_QUESTIONS, len(questions))
        lines.extend(['', f'Questions orales (numérotées à partir de 0 ; {required} au moins à noter'
                          f'{", toutes" if required == len(questions) else ""}) :'])
        for index, question in enumerate(questions):
            lines.append(f'{index}. {question}')
            template.append({'question': index, 'ok': _OK_PLACEHOLDER})
    return '\n'.join(lines), template, oral


def report_template(*, day: date, module_id: str | None, chapter_id: str | None,
                    evaluation: Mapping[str, object] | None = None) -> str:
    """The JSON skeleton of section 9 (placeholders to replace; it is rejected as is)."""
    skeleton: dict[str, object] = {
        'format': REPORT_FORMAT, 'version': REPORT_VERSION, 'date': day.isoformat(), 'module': module_id,
        'chapitre': chapter_id, 'notions_travaillees': ['…'],
        'erreurs_observees': [{'etiquette': 'famille:detail', 'commentaire': '…'}],
        'a_retravailler': [], 'resume': '…'}
    if evaluation is not None:
        skeleton['evaluation'] = dict(evaluation)
    return json.dumps(skeleton, ensure_ascii=False, indent=1)


def build_brief(curriculum: Curriculum, state: AcademyState, *, mode: BriefMode, now: datetime,
                module_id: str | None = None, chapter_id: str | None = None,
                target_id: str | None = None, master_prompt: str | None = None) -> str:
    """Assemble the session brief (sections below); raise BriefLocked during an attempt."""
    if state.open_attempt is not None:
        raise BriefLocked()
    if mode not in BRIEF_MODES:
        raise BriefError(f'mode de brief inconnu : {mode!r} ({", ".join(BRIEF_MODES)})')
    moment = _aware(now)
    target: str | None = None
    if mode in EVALUATED_MODES:
        target = _resolve_target(curriculum, state, mode, target_id)
        module_id = module_id or _target_module(curriculum, state, target)
    elif target_id is not None:
        raise BriefError(f'le mode {mode} ne porte sur aucune cible')
    if chapter_id is not None:
        try:
            chapter_module = curriculum.chapter(chapter_id).module_id
        except KeyError:
            raise BriefError(f'chapitre inconnu : {chapter_id}') from None
        if module_id is not None and module_id != chapter_module:
            raise BriefError(f"le chapitre {chapter_id} n'appartient pas au module {module_id}")
        module_id = chapter_module
    if module_id is not None and module_id not in curriculum.modules:
        raise BriefError(f'module inconnu : {module_id}')
    if chapter_id is None and mode in ('cours', 'remediation', 'sources'):
        chapter_id = _default_chapter(curriculum, state, module_id)
        if chapter_id is not None and module_id is None:
            module_id = curriculum.chapter(chapter_id).module_id
    if mode == 'cours' and chapter_id is None:
        raise BriefError('mode cours : indique un chapitre (aucun chapitre en cours)')
    module = curriculum.modules.get(module_id) if module_id else None
    chapter = curriculum.chapter(chapter_id) if chapter_id else None
    snapshot = dashboard.snapshot(curriculum, state, moment)

    evaluation: dict[str, object] | None = None
    section8 = 'Sans objet dans ce mode.'
    mode_key = mode
    if target is not None:
        if ev.is_uuid4(target):
            record = _record(state, target)
            assert record is not None
            section8, criteria = _attempt_section(curriculum, record)
            evaluation = {'cible': target, 'empreinte': attempt_empreinte(record), 'type': 'rubrique',
                          'commentaire': '…', 'criteres': criteria}
        else:
            section8, grades, oral = _project_section(curriculum, state, target, mode)
            project = state.projects[target]
            if mode == 'correction':
                evaluation = {'cible': target, 'empreinte': project.empreinte, 'type': 'rubrique',
                              'commentaire': '…', 'criteres': grades}
            else:
                evaluation = {'cible': target, 'empreinte': project.empreinte, 'type': 'oral',
                              'commentaire': '…', 'questions': grades}
                if mode == 'soutenance' and oral == 'comite':
                    mode_key = 'comite'

    families = ', '.join(f'{k} ({v})' if v else k for k, v in curriculum.error_families.items()) or 'aucune'
    skills = ', '.join(s.id for s in module.competences) if module is not None else ''
    format_text = (
        "À la fin de la séance, produis ce rapport JSON (seul, dans un bloc de code) en remplaçant chaque « … » et "
        f"chaque « {_OK_PLACEHOLDER} ». Les étiquettes d'erreur s'écrivent « famille:detail » (minuscules, chiffres, "
        f"tirets bas) avec une famille de cette liste : {families}. "
        + (f'« a_retravailler » ne contient que des identifiants de compétences ({skills}). ' if skills else
           '« a_retravailler » ne contient que des identifiants de compétences du cursus. ')
        + ("La section « evaluation » est obligatoire dans ce mode : une entrée par critère ou par question, "
           "l'empreinte recopiée exactement." if evaluation is not None else
           "Pas de section « evaluation » dans ce mode."))
    template = report_template(day=localtime.local_day(moment), module_id=module_id, chapter_id=chapter_id,
                               evaluation=evaluation)

    title_bits = [f'mode {mode}']
    if module is not None:
        title_bits.append(module.id)
    if chapter is not None:
        title_bits.append(chapter.id)
    if target is not None:
        title_bits.append(f'cible {target}')
    header = (f'# Brief de séance Quant Academy — {" — ".join(title_bits)}\n\n'
              f'Exporté le {dashboard.format_day(moment)} ; règles version {rules.RULES_VERSION}. '
              "Colle ce brief en entier dans ton assistant IA, travaille la séance, puis colle son rapport JSON "
              "dans l'écran Professeur IA.")
    bodies = [
        _fenced(_master_prompt(master_prompt), 'markdown'),
        _RULES_TEXT,
        _MODE_TEXT[mode_key],
        _module_card(curriculum, module, chapter),
        _student_state(curriculum, state, snapshot, module),
        _errors_section(curriculum, state, moment, module),
        _references_section(curriculum, module, chapter),
        section8,
        format_text + '\n\n' + _fenced(template, 'json'),
    ]
    sections = [f'## {title}\n\n{body}' for title, body in zip(SECTION_TITLES, bodies)]
    return header + '\n\n' + '\n\n'.join(sections) + '\n'


# =================================================================================================
# Report import
# =================================================================================================

_FENCE_RE = re.compile(r'(?:```|~~~)[ \t]*(?:json)?[ \t]*\n(.*?)\n[ \t]*(?:```|~~~)', re.DOTALL)
_EVALUATION_KEYS = {'rubrique': ('cible', 'empreinte', 'type', 'commentaire', 'criteres'),
                    'oral': ('cible', 'empreinte', 'type', 'commentaire', 'questions')}


def _reject_constant(value: str) -> object:
    raise ValueError(f'valeur non admise en JSON : {value}')


def _extract_json(text: str) -> object:
    candidates: list[str] = [text.strip()]
    candidates.extend(m.group(1) for m in _FENCE_RE.finditer(text))
    first, last = text.find('{'), text.rfind('}')
    if 0 <= first < last:
        candidates.append(text[first:last + 1])
    for candidate in candidates:
        if not candidate.startswith('{'):
            continue
        try:
            return json.loads(candidate, parse_constant=_reject_constant)
        except (ValueError, RecursionError):
            continue
    raise ReportError('aucun objet JSON lisible dans le texte collé (colle le rapport « qa-rapport » en entier)')


def _is_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _text(report: Mapping[str, object], key: str, where: str = 'rapport') -> str:
    value = report.get(key)
    if not isinstance(value, str):
        raise ReportError(f'{where} : « {key} » doit être un texte')
    return value


def _text_list(report: Mapping[str, object], key: str) -> list[str]:
    value = report.get(key)
    if not isinstance(value, list) or not all(isinstance(v, str) for v in value):
        raise ReportError(f'rapport : « {key} » doit être une liste de textes')
    return [v.strip() for v in value if v.strip()]


def _check_keys(obj: Mapping[str, object], allowed: Sequence[str], where: str, *, optional: Sequence[str] = ()) -> None:
    for key in obj:
        if key not in allowed:
            raise ReportError(f'{where} : champ inconnu « {key} »')
    for key in allowed:
        if key not in obj and key not in optional:
            raise ReportError(f'{where} : champ obligatoire absent « {key} »')


def _grading_error(exc: Exception) -> ReportError:
    reasons = getattr(exc, 'reasons', None)
    text = ' ; '.join(reasons) if reasons else str(exc)
    return ReportError(f'évaluation refusée : {text}')


def parse_report(curriculum: Curriculum, state: AcademyState, text: str, *, now: datetime,
                 event_id: str) -> list[Event]:
    """Validate a pasted 'qa-rapport' JSON against the curriculum and the state and convert it to a
    tutor_report and at most one rubric_graded or defense_graded of source 'ia' (using event_id)."""
    if state.open_attempt is not None:
        raise ReportError(MSG_LOCKED)
    if not state.writable:
        raise ReportError(MSG_READ_ONLY)
    if not isinstance(text, str) or not text.strip():
        raise ReportError('rapport vide')
    if len(text.encode('utf-8')) > rules.REPORT_MAX_BYTES:
        raise ReportError(f'rapport trop long ({len(text.encode("utf-8"))} octets, {rules.REPORT_MAX_BYTES} au plus)')
    moment = _aware(now)
    report = _extract_json(text)
    if not isinstance(report, dict):
        raise ReportError('le rapport doit être un objet JSON')
    _check_keys(report, REPORT_KEYS, 'rapport', optional=('evaluation',))
    if report['format'] != REPORT_FORMAT:
        raise ReportError(f"format inconnu : {report['format']!r} (attendu {REPORT_FORMAT!r})")
    if not _is_int(report['version']) or report['version'] != REPORT_VERSION:
        raise ReportError(f"version de rapport non prise en charge : {report['version']!r} (attendue {REPORT_VERSION})")
    raw_date = report['date']
    try:
        if not isinstance(raw_date, str):
            raise ValueError
        day = date.fromisoformat(raw_date)
    except ValueError:
        raise ReportError(f'date invalide : {raw_date!r} (format AAAA-MM-JJ)') from None
    if day > localtime.local_day(moment) + timedelta(days=1):   # the report's day is a local day
        raise ReportError(f'date postérieure à aujourd\'hui : {raw_date}')

    module_id = report['module']
    chapter_id = report['chapitre']
    if module_id is not None and (not isinstance(module_id, str) or module_id not in curriculum.modules):
        raise ReportError(f'module inconnu : {module_id!r}')
    if chapter_id is not None:
        if not isinstance(chapter_id, str):
            raise ReportError(f'chapitre inconnu : {chapter_id!r}')
        try:
            chapter_module = curriculum.chapter(chapter_id).module_id
        except KeyError:
            raise ReportError(f'chapitre inconnu : {chapter_id!r}') from None
        if module_id is not None and module_id != chapter_module:
            raise ReportError(f"le chapitre {chapter_id} n'appartient pas au module {module_id}")

    notions = _text_list(report, 'notions_travaillees')
    errors_raw = report['erreurs_observees']
    if not isinstance(errors_raw, list):
        raise ReportError('rapport : « erreurs_observees » doit être une liste')
    errors: list[dict[str, str]] = []
    for index, entry in enumerate(errors_raw):
        where = f'erreurs_observees[{index}]'
        if not isinstance(entry, dict):
            raise ReportError(f'{where} : objet attendu')
        _check_keys(entry, ('etiquette', 'commentaire'), where)
        tag = _text(entry, 'etiquette', where).strip()
        comment = _text(entry, 'commentaire', where)
        if not is_id('error_tag', tag):
            raise ReportError(f"{where} : étiquette invalide {tag!r} (format « famille:detail », minuscules)")
        family = tag.split(':', 1)[0]
        if family not in curriculum.error_families:
            raise ReportError(f'{where} : famille d\'erreur inconnue « {family} »')
        errors.append({'etiquette': tag, 'commentaire': comment})
    rework = _text_list(report, 'a_retravailler')
    for skill_id in rework:
        try:
            curriculum.skill(skill_id)
        except KeyError:
            raise ReportError(f'compétence inconnue dans a_retravailler : {skill_id!r}') from None
    resume = _text(report, 'resume')

    payload = {'notions': notions, 'erreurs': errors, 'a_retravailler': list(dict.fromkeys(rework)), 'resume': resume}
    try:
        tutor = ev.new_event('tutor_report', payload=payload, now=moment, event_id=ev.tutor_report_event_id(payload),
                             module_id=module_of_id(chapter_id) if chapter_id else None, ref_id=chapter_id)
    except ev.EventError as exc:
        raise ReportError(f'rapport refusé : {getattr(exc, "message", exc)}') from None
    found: list[Event] = [tutor]

    evaluation = report.get('evaluation')
    if evaluation is None:
        return found
    if not isinstance(evaluation, dict):
        raise ReportError('« evaluation » doit être un objet')
    kind = evaluation.get('type')
    if kind not in _EVALUATION_KEYS:
        raise ReportError(f"type d'évaluation inconnu : {kind!r} (rubrique ou oral)")
    _check_keys(evaluation, _EVALUATION_KEYS[kind], 'evaluation', optional=('commentaire',))
    target = evaluation['cible']
    stamp = _text(evaluation, 'empreinte', 'evaluation').strip().lower()
    comment = evaluation.get('commentaire', '')
    if not isinstance(comment, str):
        raise ReportError('evaluation : « commentaire » doit être un texte')
    if not isinstance(target, str) or not target:
        raise ReportError('evaluation : « cible » doit être un identifiant')
    _check_target(curriculum, state, target, kind)
    expected = target_empreinte(curriculum, state, target)
    if expected is None or stamp != expected:
        raise ReportError(f'empreinte différente de celle de la cible {target} : attendue {expected}, reçue {stamp!r} '
                          '(la copie ou le rendu a changé, ou le rapport porte sur une autre cible)')
    from academy.engine import assessment   # §5.7 functions, imported at call time
    later = moment + timedelta(microseconds=1)
    try:
        if kind == 'rubrique':
            grades = [_rubric_grade(assessment, entry, index) for index, entry in enumerate(_list(evaluation, 'criteres'))]
            grading = assessment.grade_rubric(curriculum, state, target, grades, source='ia', empreinte=stamp,
                                              now=later, event_id=event_id, commentaire=comment)
        else:
            questions = [_oral_grade(assessment, entry, index) for index, entry in enumerate(_list(evaluation, 'questions'))]
            grading = assessment.grade_oral(curriculum, state, target, questions, source='ia', now=later,
                                            event_id=event_id, commentaire=comment)
    except ReportError:
        raise
    except Exception as exc:
        raise _grading_error(exc) from None
    found.append(grading)
    return found


def _list(evaluation: Mapping[str, object], key: str) -> list[object]:
    value = evaluation.get(key)
    if not isinstance(value, list) or not value:
        raise ReportError(f'evaluation : « {key} » doit être une liste non vide')
    return value


def _check_target(curriculum: Curriculum, state: AcademyState, target: str, kind: str) -> None:
    """The target must await the grading of this kind (§10)."""
    if ev.is_uuid4(target):
        if kind != 'rubrique':
            raise ReportError('une soutenance porte sur un projet ou un dossier, pas sur une copie')
        record = _record(state, target)
        if record is None:
            raise ReportError(f'copie inconnue : {target}')
        if record.decision == 'annule' or not any(not p.auto for p in record.parts):
            raise ReportError(f"la copie {target} n'attend aucune correction")
        if not record.awaiting_rubric:
            raise ReportError(f'la copie {target} a déjà une correction comptée : ce rapport ne la remplace pas')
        return
    known = target in curriculum.projects or (target.endswith('.DOSSIER') and is_id('dossier', target)
                                              and module_of_id(target) in curriculum.modules)
    project = state.projects.get(target)
    if not known or project is None:
        raise ReportError(f'cible inconnue : {target}')
    if project.statut != 'rendu':
        raise ReportError(f"{target} n'attend pas de correction (statut : {project.statut})")
    if kind == 'rubrique' and project.rubric_pct is not None:
        raise ReportError(f'{target} a déjà une correction comptée pour ce rendu')
    if kind == 'oral' and not _defense_open(project):
        raise ReportError(f'{target} a déjà une soutenance complète pour ce rendu')


def _rubric_grade(assessment: object, entry: object, index: int) -> object:
    where = f'criteres[{index}]'
    if not isinstance(entry, dict):
        raise ReportError(f'{where} : objet attendu')
    _check_keys(entry, ('item', 'partie', 'critere', 'ok'), where)
    item = entry['item'] if entry['item'] is not None else ''
    part = entry['partie'] if entry['partie'] is not None else ''
    if not isinstance(item, str) or not isinstance(part, str):
        raise ReportError(f'{where} : « item » et « partie » doivent être des textes')
    if not _is_int(entry['critere']):
        raise ReportError(f'{where} : « critere » doit être un entier (index à partir de 0)')
    if not isinstance(entry['ok'], bool):
        raise ReportError(f'{where} : « ok » doit valoir true ou false')
    return assessment.RubricGrade(item, part, entry['critere'], entry['ok'])   # type: ignore[attr-defined]


def _oral_grade(assessment: object, entry: object, index: int) -> object:
    where = f'questions[{index}]'
    if not isinstance(entry, dict):
        raise ReportError(f'{where} : objet attendu')
    _check_keys(entry, ('question', 'ok'), where)
    if not _is_int(entry['question']):
        raise ReportError(f'{where} : « question » doit être un entier (index à partir de 0)')
    if not isinstance(entry['ok'], bool):
        raise ReportError(f'{where} : « ok » doit valoir true ou false')
    return assessment.OralGrade(entry['question'], entry['ok'])   # type: ignore[attr-defined]


__all__ = [
    'BRIEF_MODES', 'BriefError', 'BriefLocked', 'BriefMode', 'EVALUATED_MODES', 'MSG_BRIEF_LOCKED', 'REPORT_FORMAT',
    'REPORT_KEYS', 'REPORT_VERSION', 'ReportError', 'SECTION_TITLES', 'attempt_answers', 'attempt_empreinte',
    'build_brief', 'empreinte', 'parse_report', 'pending_targets', 'report_template', 'target_empreinte',
]
