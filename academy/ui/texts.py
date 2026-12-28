from __future__ import annotations

# Every UI string of Quant Academy (SPEC §9, §11.4): French, "tu", no emoji, no praise word.
# Feedback states facts only ("Correct.", "Incorrect.", "85 % requis, 78 % obtenus.").
# Engine-made sentences (gate reasons, planner actions, describe_debt, dashboard labels) are shown
# as they come; this module holds the UI's own words, labels and templates (str.format fields).
#
# Also here: the small date and duration formatters the screens share (French, dd/mm/yyyy).

from collections.abc import Mapping
from datetime import date, datetime

from academy.engine import localtime, rules

APP_TITLE = 'Quant Academy'
APP_SUBTITLE = 'Formation quantitative sur 30 mois : un module à la fois, chaque statut prouvé par une épreuve.'

# --- Navigation (§9.2) ---------------------------------------------------------------------------
NAV_LABEL = 'Navigation'
SCREEN_LABELS: Mapping[str, str] = {
    'cours': 'Cours',
    'aujourdhui': "Aujourd'hui",
    'cursus': 'Cursus',
    'module': 'Fiche module',
    'chapitre': 'Leçon',
    'exercices': 'Exercices',
    'evaluation': 'Évaluation',
    'lab': 'Coding Lab',
    'projets': 'Projets',
    'tableau': 'Tableau de bord',
    'professeur': 'Professeur IA',
    'sauvegarde': 'Sauvegarde',
}
BACK = 'Retour'
BACK_TO = 'Retour : {target}'
NAV_AREA_ROOT = "Retour à l'écran {area}"   # drill-down screens: back to the area's own screen
PLACEHOLDER_SCREEN = ("L'écran « {label} » n'est pas encore disponible dans cette version. "
                      "Utilise « Aujourd'hui » et « Cursus » en attendant.")

# --- Passcode (§7.5) -----------------------------------------------------------------------------
PASSCODE_TITLE = "Code d'accès"
PASSCODE_LABEL = "Code d'accès de l'académie"
PASSCODE_SUBMIT = 'Entrer'
PASSCODE_WRONG = 'Code incorrect.'
PASSCODE_HELP = 'Le code est défini dans les secrets du déploiement (QA_PASSCODE).'

# --- Store banners (§7.4, DECISIONS.md item 4) ---------------------------------------------------
BANNER_INCOMPLETE = ('Stockage distant injoignable : ta progression affichée est peut-être incomplète. '
                     'Les évaluations restent fermées tant que la synchronisation complète n\'a pas réussi.')
BANNER_REMOTE_ROWS_REJECTED = ('Des lignes du stockage distant sont illisibles pour cette version de l\'application '
                               '(version plus récente ou modification à la main) : ta progression affichée est '
                               'incomplète. Les évaluations restent fermées ; mets l\'application à jour, puis '
                               'lance « python -m academy doctor ».')
BANNER_NOT_DURABLE = ('Stockage non durable : ta progression peut disparaître au prochain redémarrage. '
                      'Exporte-la depuis Sauvegarde. Les évaluations restent fermées tant qu\'aucun stockage '
                      'durable n\'est configuré.')
BANNER_READ_ONLY = ('Lecture seule : définis QA_PASSCODE dans les secrets. Toutes les actions sont '
                    'désactivées ; la progression reste consultable.')
BANNER_UNSYNCED = '{n} événement(s) non synchronisé(s) avec le stockage distant.'
BANNER_UNSYNCED_DOWNLOAD = 'Télécharger la progression (JSON)'
BANNER_CONFLICTS = '{n} conflit(s) de synchronisation enregistré(s) : détail dans Sauvegarde.'
BANNER_LAST_ERROR = 'Dernière erreur du stockage : {error}'
STORE_OPEN_FAILED = 'Stockage local inaccessible : {error}'
CONTENT_LOAD_ERRORS = '{n} problème(s) de contenu détecté(s) au chargement : les modules concernés sont traités comme non rédigés.'
READ_ONLY_HELP = 'lecture seule : définis QA_PASSCODE dans les secrets'

# --- Generic --------------------------------------------------------------------------------------
NOT_EVALUATED = 'non évalué'
YES = 'oui'
SEP = ' ; '                      # French list separator (space before the semicolon)
NO = 'non'
NONE_YET = 'aucune pour le moment'
OPEN = 'ouvert'
CLOSED = 'fermé'
CLOSED_BECAUSE = 'Fermé :'
ACTION_FAILED = 'Action refusée : {reason}'
SAVED = 'Enregistré.'
ESTIMATION = 'estimation'
MINUTES = '{n} min'
HOURS = '{h} h'
MONTHS_SPAN = '{debut} à {fin}'
OPEN_SCREEN = 'Ouvrir'
CONFIRM = 'Confirmer'
CANCEL = 'Annuler'
UNKNOWN_ROUTE = 'Écran inconnu : retour à « Aujourd\'hui ».'

# --- Status labels -------------------------------------------------------------------------------
MODULE_STATUS: Mapping[str, str] = {
    'fiche': 'non rédigé',
    'en_examen': 'examen en cours',
    'suspendu': 'suspendu',
    'a_consolider': 'à consolider',
    'valide': 'validé',
    'correction_en_attente': 'correction en attente',
    'refuse': 'refusé',
    'pret': "prêt pour l'examen",
    'en_cours': 'en cours',
    'disponible': 'disponible',
    'verrouille': 'verrouillé',
}
CHAPTER_STATUS: Mapping[str, str] = {
    'non_commence': 'non commencé',
    'en_cours': 'en cours',
    'etudie': 'étudié',
    'compris': 'compris',
    'valide': 'validé',
}
SKILL_STATUS: Mapping[str, str] = {
    'non_evaluee': 'non évaluée',
    'en_acquisition': 'en acquisition',
    'validee': 'validée',
    'regression': 'en régression',
}
PROJECT_STATUS: Mapping[str, str] = {
    'verrouille': 'verrouillé',
    'ouvert': 'ouvert',
    'en_cours': 'en cours',
    'rendu': 'rendu',
    'valide': 'validé',
    'a_reprendre': 'à reprendre',
}
PART_STATUS: Mapping[str, str] = {
    'correct': 'correct',
    'incorrect': 'incorrect',
    'invalide': 'illisible',
    'vide': 'vide',
    'en_attente': 'en attente de correction',
    'ne_sait_pas': 'je ne sais pas',
}
DECISION: Mapping[str, str] = {
    'valide': 'validé',
    'refuse': 'refusé',
    'en_attente': 'correction en attente',
    'non_conforme': 'non conforme',
    'annule': 'annulé',
    'reussi': 'réussi',
    'echoue': 'échoué',
    'informatif': 'informatif',
}
KIND: Mapping[str, str] = {
    'diagnostic_initial': 'Diagnostic initial',
    'diagnostic_chapitre': 'Diagnostic de chapitre',
    'quiz': 'Quiz de chapitre',
    'examen': 'Examen de module',
    'reevaluation': 'Réévaluation différée',
    'cumulatif': 'Examen cumulatif',
    'rappel': 'Rappel',
    'dossier': 'Dossier',
    'projet': 'Projet',
}
CLOSED_BY: Mapping[str, str] = {
    'rendu': 'rendue',
    'delai': 'close au délai',
    'abandon': 'abandonnée',
    'annule': 'annulée (contenu modifié)',
}
EVALUATION: Mapping[str, str] = {'examen': 'examen', 'dossier': 'dossier et oral'}
TRACK: Mapping[str, str] = {
    'maths': 'Mathématiques',
    'physique': 'Physique et spatial',
    'python': 'Python',
    'finance': 'Finance',
    'quant': 'Quant et projets',
    'lecture': 'Lecture en anglais',
    'mixte': 'Exercices, révisions et lecture',
}
ACTIVITY: Mapping[str, str] = {
    'lecon': 'Leçon',
    'exercices': 'Exercices',
    'evaluation': 'Évaluation',
    'lab': 'Coding Lab',
    'projet': 'Projet',
    'revision': 'Révision',
    'lecture': 'Lecture',
}
DAY: Mapping[str, str] = {
    'lundi': 'Lundi', 'mardi': 'Mardi', 'mercredi': 'Mercredi', 'jeudi': 'Jeudi', 'vendredi': 'Vendredi',
    'samedi': 'Samedi', 'dimanche': 'Dimanche',
}
LEVEL: Mapping[int, str] = {
    1: 'niveau 1 — compréhension',
    2: 'niveau 2 — application',
    3: 'niveau 3 — résolution autonome',
    4: 'niveau 4 — maîtrise avancée et transfert',
}
NIVEAU_MODULE: Mapping[str, str] = {'fondamental': 'fondamental', 'intermediaire': 'intermédiaire',
                                    'avance': 'avancé'}

# Pill colour per status (classes .qa1-pill.<colour> of assets/style.css).
PILL_COLOURS: Mapping[str, str] = {
    'valide': 'mint', 'validee': 'mint', 'reussi': 'mint', 'compris': 'mint', 'correct': 'mint',
    'pret': 'blue', 'etudie': 'blue', 'en_cours': 'blue', 'disponible': 'blue', 'ouvert': 'blue',
    'rendu': 'blue', 'en_acquisition': 'blue', 'informatif': 'blue',
    'correction_en_attente': 'yellow', 'en_attente': 'yellow', 'a_consolider': 'yellow', 'en_examen': 'yellow',
    'a_reprendre': 'yellow', 'regression': 'yellow',
    'refuse': 'red', 'suspendu': 'red', 'non_conforme': 'red', 'echoue': 'red', 'incorrect': 'red',
}

# --- Courses (cours: the reading library, DECISIONS.md item 5) ----------------------------------
COURSES_TITLE = 'Cours'
COURSES_INTRO = ("Ouvre n'importe quel chapitre et lis-le. Aucun test n'est exigé avant : saute ce que tu connais "
                 'déjà. Dans chaque leçon, « J\'ai étudié cette section » garde ta place. Le quiz de fin de chapitre '
                 '(7 sur 8) compte : il marque le chapitre « compris », même sans l\'avoir lu, et les cours du module '
                 'suivant s\'ouvrent quand chaque chapitre du module précédent est réussi au quiz, ou quand ce module '
                 'est validé par son examen.')
COURSES_RESUME = 'Reprendre la lecture'
COURSES_START = 'Commencer par'
COURSES_RESUME_LINE = '**{chapitre} — {titre}** ({module})'
COURSES_RESUME_GO = 'Ouvrir la leçon'
COURSES_ALL_READ = ('Toutes les leçons ouvertes sont lues ou réussies au quiz. Les exercices et les quiz restent '
                    'ouverts dans chaque chapitre.')
COURSES_ALL_CLOSED = 'Les cours rédigés sont fermés pour le moment : la raison est indiquée sous chaque module.'
COURSES_MODULE = '{titre}'
COURSES_MODULE_LINE = '{id} · {departement} · {lus}/{total} chapitres terminés (lus ou réussis au quiz)'
COURSES_CHAPTER = '**{k}. {titre}**'
COURSES_NOT_STARTED = 'pas commencé · {n} sections · environ {duree}'
COURSES_IN_PROGRESS = 'en cours : {read}/{n} sections lues'
COURSES_READ = 'lu'
COURSES_UNDERSTOOD = 'quiz réussi'
COURSES_VALIDATED = 'validé par l\'examen'
COURSES_READ_AND = 'lu · {etat}'
COURSES_NO_LESSON = 'leçon pas encore rédigée'
COURSES_OPEN = 'Lire'
COURSES_CONTINUE = 'Continuer'
COURSES_REREAD = 'Relire'
COURSES_LOCKED = 'Fermé pour le moment : {reasons}'
COURSES_LATER = ('Les cours des mois suivants s\'ajoutent ici au fur et à mesure de leur rédaction '
                 '({n} modules du programme ont pour l\'instant seulement leur fiche, visible dans Cursus).')
COURSES_NONE = "Aucun cours n'est encore rédigé."

# --- Today (§9.2 aujourdhui) ---------------------------------------------------------------------
TODAY_TITLE = "Aujourd'hui"
TODAY_NOW = 'À faire maintenant'
TODAY_GO = 'Y aller'
TODAY_DURATION = 'Durée prévue : {n} min'
TODAY_NO_BUTTON = 'Rien à ouvrir pour cette étape.'
TODAY_WEEK = 'Semaine du {start}'
TODAY_WEEK_MODE = 'Rythme de la semaine : {mode} h'
TODAY_WEEK_TABLE = '| Jour | Piste | Durée | Première étape |\n|---|---|---|---|'
TODAY_TRACKS = 'Heures de la semaine par piste (estimation)'
TODAY_TRACKS_TABLE = '| Piste | Fait | Objectif |\n|---|---|---|'
TODAY_DEBTS = 'Dettes'
TODAY_NO_DEBT = 'Aucune dette due.'
TODAY_DEBT_BLOCKING = 'bloquante : examens et dossiers fermés tant qu\'elle n\'est pas réglée'
TODAY_DEBT_NOT_BLOCKING = 'non bloquante'
TODAY_DEBT_BANK = 'banque épuisée : le contenu doit être complété, elle ne bloque rien'
TODAY_MODE_EXPANDER = 'Changer le rythme de cette semaine'
TODAY_MODE_LABEL = 'Rythme'
TODAY_MODE_OPTIONS: Mapping[int, str] = {12: '12 h par semaine', 10: '10 h par semaine (moins de projet et de lecture)'}
TODAY_MODE_SUBMIT = 'Appliquer à cette semaine'
TODAY_MODE_DONE = 'Rythme de la semaine enregistré.'
TODAY_CLOSE = 'Clore la session'
TODAY_CLOSE_HELP = ('Déclare le temps passé hors de l\'écran (exercices sur papier, lecture, notebook). '
                    'Le temps mesuré à l\'écran est une estimation ; la déclaration le complète.')
TODAY_CLOSE_ACTIVITY = 'Activité'
TODAY_CLOSE_MODULE = 'Module (facultatif)'
TODAY_CLOSE_NO_MODULE = 'aucun'
TODAY_CLOSE_MINUTES = 'Minutes hors écran'
TODAY_CLOSE_SUBMIT = 'Déclarer et clore'
TODAY_CLOSE_DONE = '{n} min déclarées.'
TODAY_CLOSE_ZERO = 'Indique un nombre de minutes supérieur à 0.'
TODAY_TIME_TODAY = "Temps enregistré aujourd'hui : {n} min ({label})."
ENROL_TITLE = 'Inscription'
ENROL_INTRO = ('La date de début fixe le calendrier des 30 mois (mois prévu, examens cumulatifs). '
               'Le rythme peut changer chaque semaine.')
ENROL_DATE = 'Date de début'
ENROL_MODE = 'Rythme hebdomadaire'
ENROL_SUBMIT = "M'inscrire"
ENROL_DONE = 'Inscription enregistrée.'
ENROL_DONE_ON = 'Inscrit depuis le {date} ; rythme initial : {mode} h par semaine.'
DIAGS_EXPANDER = 'Diagnostics de départ (facultatifs) : {done}/{total} faits'
DIAGS_INTRO = ('Facultatifs : tu peux commencer les cours sans les passer. Ils servent à repérer ce que tu sais '
               'déjà ; rien n\'est validé ni bloqué. « Je ne sais pas » est une réponse valable.')
DIAG_DONE = 'fait le {date} : {answered}/{total} items répondus'
DIAG_TODO = 'à faire ({n} min)'
DIAG_MISSING = 'pas encore rédigé : il sera livré avec son contenu'
DIAG_PARTIAL = 'commencé : {answered}/{total} items répondus (un domaine compte quand chaque item est répondu ou marqué « je ne sais pas »)'
DIAG_OPEN = 'Faire ce diagnostic'

# --- Cursus (§9.2 cursus) ------------------------------------------------------------------------
CURSUS_TITLE = 'Cursus'
CURSUS_INTRO = ('Neuf départements ; chaque module affiche trois compteurs séparés : chapitres étudiés '
                '(lecture, ne prouve rien), compris (quiz réussi), validés (examen ou dossier).')
CURSUS_DEPT = '{numero}. {titre}'
CURSUS_DEPT_SEPARATE = 'Département séparé'
CURSUS_DEPT_COUNTS = ('Chapitres : {etudies} étudiés, {compris} compris, {valides} validés sur {chapitres} '
                      '— modules validés : {modules_valides} sur {modules}.')
CURSUS_SEMESTER = 'Phase {n} : {nom}'
CURSUS_MODULE_LINE = '{titre} — mois {mois} — {evaluation}'
CURSUS_COUNTERS = 'étudiés {etudies}/{total} · compris {compris}/{total} · validés {valides}/{total}'
CURSUS_OPTIONAL = 'optionnel'
CURSUS_LOCKED = 'Verrouillé : {reasons}'

# --- Module (§9.2 module) ------------------------------------------------------------------------
MODULE_UNKNOWN = 'Module inconnu : {id}.'
MODULE_FICHE = 'Fiche du module'
MODULE_FIELDS = ('**Département** : {departement} · **Matière** : {matiere} · **Niveau** : {niveau} · '
                 '**Phase** {semestre} · **Mois** {mois} · **Durée estimée** : {heures} h')
MODULE_PREREQ = 'Prérequis'
MODULE_PREREQ_NONE = 'Aucun prérequis.'
MODULE_PREREQ_CRIT = 'Prérequis critiques (80 % exigés à l\'examen)'
MODULE_OBJECTIVES = 'Objectifs'
MODULE_THEORY = 'Théorie'
MODULE_PROOFS = 'Démonstrations'
MODULE_EXERCISES_RULE = 'Exercices : {n} questions d\'entraînement, quatre niveaux.'
MODULE_EXAM_RULE = ('Examen : {q} questions et {p} problèmes, {pts} points ; validation à {pass_pct} % '
                    'au moins et {prereq_pct} % sur les prérequis critiques ; chaque compétence critique du '
                    'module doit atteindre {floor_pct} % de ses parties.')
MODULE_DOSSIER_RULE = ('Évaluation : dossier et oral, au moins {pct} % à la grille et à l\'oral ; correcteur IA '
                       'ou humain, jamais l\'auto-évaluation.')
MODULE_PROJECT = 'Projet d\'application : {titre}'
MODULE_REFERENCES = 'Références'
MODULE_REF_VERIFIED = 'vérifiée le {date}'
MODULE_REF_UNVERIFIED = 'non vérifiée'
MODULE_SKILLS = 'Compétences'
MODULE_SKILL_CRITICAL = 'critique'
MODULE_SKILLS_TABLE = '| Compétence | Statut | Preuve |\n|---|---|---|'
MODULE_CHAPTERS = 'Chapitres'
MODULE_CHAPTER_FACTS = ('étudié : {etudie} · compris : {compris} · validé : {valide} — sections lues {read}/{sections}, '
                        'points de contrôle {cp}/{cp_total}, dernier quiz : {quiz}')
MODULE_CHAPTER_REWORK = 'module validé — chapitre à retravailler : {skills}'
MODULE_LESSON = 'Leçon'
MODULE_EXERCISES = 'Exercices'
MODULE_QUIZ = 'Quiz'
MODULE_EXAM = 'Examen du module'
MODULE_EXAM_OPEN = 'Voir l\'examen'
MODULE_EXAM_DIRECT = ('Examen direct possible : une seule tentative sans avoir suivi les chapitres, pour un '
                      'contenu déjà couvert ailleurs. Une tentative échouée ne montre aucun corrigé.')
MODULE_REEVAL = 'Réévaluation différée'
MODULE_REEVAL_DUE = 'Prochaine réévaluation : {date}.'
MODULE_REEVAL_CONFIRMED = 'Confirmations : {n}/2 ; échecs consécutifs : {f}.'
MODULE_COOLDOWN = 'Nouvelle tentative possible à partir du {date}.'
MODULE_REMEDIATION = 'Remédiation avant de repasser l\'examen'
MODULE_REMEDIATION_LINE = '{skill} : {done}/{required} exercices nouveaux réussis sans aide'
MODULE_REMEDIATION_EXHAUSTED = "banque d'exercices épuisée pour {skill} : exigence levée"
MODULE_DOSSIER = 'Dossier du module'
MODULE_DOSSIER_OPEN = 'Ouvrir le dossier'
MODULE_ATTEMPTS = 'Tentatives'
MODULE_NO_ATTEMPT = 'Aucune tentative pour le moment.'
MODULE_ATTEMPT_LINE = '{date} — {kind} {aid} — {decision} — {score}'
MODULE_BRIEF = 'Préparer une séance avec le Professeur IA'
MODULE_VALIDATED_RULES = 'validé selon les règles v{n}'
MODULE_FICHE_ONLY = ("Ce module n'est pas encore rédigé : seule sa fiche existe. Il sera livré avant que tu "
                     'en aies besoin ; rien ici ne prétend qu\'il existe.')

# --- Chapter (§9.2 chapitre, §3.3) ---------------------------------------------------------------
CHAPTER_UNKNOWN = 'Chapitre inconnu : {id}.'
CHAPTER_NO_LESSON = "Ce chapitre n'a pas encore de leçon rédigée."
CHAPTER_DIAG_TITLE = 'Facultatif : tester ce que le chapitre suppose acquis'
CHAPTER_DIAG_TEXT = ('{n} questions, {m} min. Rien n\'est validé ni bloqué : la leçon reste ouverte que tu le '
                     'passes ou non. Il dit quoi revoir avant la leçon. Pour sauter un chapitre que tu connais '
                     'déjà, passe plutôt son quiz : c\'est lui qui le marque « compris ».')
CHAPTER_DIAG_GO = 'Passer le diagnostic'
CHAPTER_DIAG_DONE = 'Diagnostic du chapitre : {pct}.'
CHAPTER_SECTION = 'Section {k} / {n}'
CHAPTER_READ = "J'ai étudié cette section"
CHAPTER_READ_DONE = 'Section marquée comme étudiée.'
CHAPTER_ALREADY_READ = 'Section déjà marquée comme étudiée.'
CHAPTER_PREV = 'Section précédente'
CHAPTER_NEXT = 'Section suivante'
CHAPTER_END = 'Fin de la leçon'
CHAPTER_NEXT_CHAPTER = 'Chapitre suivant : {titre}'
CHAPTER_NEXT_MODULE = 'Cours suivant, autre module : {titre}'
CHAPTER_BACK_COURSES = 'Retour à la liste des cours'
CHAPTER_ASK = 'Une question sur cette leçon ? Professeur IA'
CHAPTER_ASK_HELP = ("Ouvre l'écran Professeur IA réglé sur ce chapitre : il prépare le texte à coller dans Claude "
                    'ou ChatGPT pour poser tes questions.')
CHAPTER_END_TEXT = ('Étudier une leçon ne prouve rien : le chapitre devient « compris » par le quiz '
                    '(7 sur 8), et « validé » seulement par l\'examen du module.')
CHAPTER_TO_EXERCISES = 'Exercices du chapitre'
CHAPTER_TO_QUIZ = 'Quiz du chapitre'
CHAPTER_FACTS = ('Étudié : {etudie} · compris : {compris} · validé : {valide} — sections lues {read}/{sections}, '
                 'points de contrôle répondus {cp}/{cp_total}')
BLOCK_TITLES: Mapping[str, str] = {
    'presentation': 'Présentation',
    'objectifs': 'Objectifs',
    'definition': 'Définition',
    'propriete': 'Propriété',
    'exemple': 'Exemple',
    'finance': 'Application en finance',
    'python': 'Python',
    'methode': 'Méthode',
    'attention': 'Erreur fréquente',
    'resume': 'Résumé',
    'references': 'Références',
    'point': 'Point de contrôle',
}
BLOCK_DEMONSTRATION = "Démonstration — cherche-la d'abord"
BLOCK_SOLUTION = 'Voir la résolution'
BLOCK_PYTHON_OUTPUT = 'Sortie attendue :'
BLOCK_ADMIS = 'Propriété admise ; la preuve se trouve dans : {ref}'
REFS_NONE_VERIFIED = 'Aucune source vérifiée pour ce chapitre.'
REFS_NONE = 'Aucune source : {raison}'
REFS_LINE = '**[{id}]** {titre}{auteurs} — {statut}. Couvre : {couvre}'
REFS_UNKNOWN = '**[{id}]** référence absente du registre. Couvre : {couvre}'
REFS_LAW = 'Le droit évolue : vérifie la version en vigueur à la date du jour.'
CHECKPOINT_ANSWER = 'Ta réponse'
CHECKPOINT_SUBMIT = 'Vérifier'
CHECKPOINT_CORRECT = 'Correct.'
CHECKPOINT_WRONG = 'Relis le passage au-dessus, puis réessaie.'
CHECKPOINT_EMPTY = 'Réponds avant de vérifier.'
CHECKPOINT_ANSWERED = 'Déjà répondu ({status}).'

# --- Exercises (§9.2 exercices, §5.6) ------------------------------------------------------------
EX_TITLE = 'Exercices'
EX_SCOPE_CHAPTER = 'Exercices du chapitre {id} — {titre}'
EX_SCOPE_MODULE = 'Exercices du module {id} — {titre}'
EX_NONE = 'Aucun exercice rédigé ici pour le moment.'
EX_FILTER_LEVEL = 'Niveau'
EX_FILTER_SKILL = 'Compétence'
EX_FILTER_STATUS = 'Résultat'
EX_FILTER_ALL = 'tous'
EX_LIST_LINE = '**{id}** ({type}) — {outcome}'
EX_OUTCOMES = 'Résultats : {counts}'
EX_NOT_EXERCISE = "{id} n'est pas un exercice : il ne peut pas être affiché ici."
EX_UNKNOWN = 'Exercice inconnu : {id}.'
EX_HEADER = '{id} — {level}'
EX_STATE = 'Résultat : {outcome} · essais dans ce cycle : {tries} · indices : {hints}/{hints_total}'
EX_SUBMIT = 'Valider ma réponse'
EX_CORRECT = 'Correct.'
EX_INCORRECT = 'Incorrect.'
EX_NOT_A_TRY = 'Réponds à toutes les parties avant de valider : cette soumission ne compte pas comme un essai.'
EX_PART_FEEDBACK = 'Partie {part} : {status}'
EX_HINT = 'Indice {k}'
EX_HINT_SHOW = 'Afficher l\'indice {k}'
EX_HINT_LOCKED = 'Indices disponibles après un premier essai.'
EX_SOLUTION = 'Solution'
EX_SOLUTION_SHOW = 'Voir la solution'
EX_SOLUTION_WHY = 'Solution : {reason}'
EX_ABANDON = "J'abandonne cet exercice"
EX_ABANDON_CONFIRM = ('Abandonner affiche la solution et clôt ce cycle comme « échoué » : un nouvel essai sur cet '
                      'item sera possible dans {h} h. Confirmer ?')
EX_ABANDON_WHY = 'Abandon : {reason}'
EX_RETRY_AT = 'Solution affichée : un nouvel essai sur cet item sera possible à partir du {date}.'
EX_CODE = ('Exercice de code : sur ton ordinateur, lance « python -m academy.lab start {lab} », puis '
           '« python -m academy.lab check {lab} ». Chaque exécution compte comme un essai ; le reçu se colle '
           'dans l\'écran Coding Lab si ton stockage n\'est pas partagé.')
EX_CODE_APP = 'Cet exercice se fait dans la nouvelle version.'
EX_CODE_LAB = 'Ouvrir le Coding Lab'
EX_OPEN_PART = ('Partie rédigée : elle n\'est pas notée ; compare ton texte avec la solution quand elle est '
                'disponible.')
EX_NEXT = 'Exercice suivant'
EX_LIST = 'Liste des exercices'
EX_SERVED_OTHER = 'Item servi : {id}.'

# --- Assessment (§9.2 evaluation, §5.3) ----------------------------------------------------------
EVAL_UNKNOWN = 'Évaluation inconnue : {id}.'
EVAL_NO_PAPER = "{id} n'a pas de copie : c'est un projet ou un dossier (écran Projets)."
EVAL_BEFORE = 'Avant de commencer'
EVAL_DURATION = 'Durée : {n} min.'
EVAL_PASS = 'Réussite : {pct} % au moins.'
EVAL_PASS_EXAM = ('Validation : {pass_pct} % au moins (score = minimum de la partie corrigée automatiquement et du '
                  'total), {prereq_pct} % sur les prérequis critiques, {floor_pct} % sur chaque compétence critique.')
EVAL_INFORMATIVE = 'Épreuve informative : elle ne valide et ne bloque rien.'
EVAL_SKILLS = 'Compétences couvertes : {skills}'
EVAL_CALCULATOR_ON = 'Calculatrice autorisée.'
EVAL_CALCULATOR_OFF = 'Calculatrice interdite.'
EVAL_CALCULATOR_MIXED = "Calculatrice : indiquée sur chaque question de l'examen."
EVAL_RULES = ('Règles : une seule copie ouverte à la fois ; pendant l\'épreuve, le reste de l\'académie est fermé '
              '(leçons, exercices, solutions, Professeur IA, exports). Compose sans cours, sans corrigé, sans IA et '
              'sans aide extérieure. Les clés et les solutions ne sont montrées qu\'après une copie réussie.')
EVAL_START = "Commencer l'épreuve"
EVAL_START_CONFIRM = ('Le chronomètre démarre dès la confirmation : {n} min. Les réponses s\'enregistrent avec « Enregistrer » ; '
                      'une copie ouverte ne peut plus être fermée sans être rendue ou abandonnée.')
EVAL_START_OK = 'Confirmer le début'
EVAL_STARTED = 'Épreuve commencée.'
EVAL_GATE_CLOSED = 'Épreuve fermée pour le moment.'
EVAL_ATTEMPTS = 'Tentatives précédentes'
EVAL_NO_ATTEMPT = 'Aucune tentative pour le moment.'
EVAL_ATTEMPT_LINE = '{date} — tentative {no} — {decision} — {score}'
EVAL_SHOW_ATTEMPT = 'Voir la copie'
EVAL_DIRECT = MODULE_EXAM_DIRECT
EVAL_PAPER = 'Copie'
EVAL_PAPER_HEADER = '{kind} — {aid}'
EVAL_QUESTION = 'Question {k} — {points} pt'
EVAL_QUESTION_GONE = 'Question {k} : cet item n\'existe plus dans le contenu ; la copie sera annulée et ne comptera pas.'
EVAL_PART = 'Partie {part}'
EVAL_ANSWER = 'Ta réponse'
EVAL_ANSWER_OPEN = 'Ta rédaction'
EVAL_ANSWER_OPEN_HELP = 'Tu peux écrire « rédigé sur papier » si tu as composé à la main.'
EVAL_DONT_KNOW = 'Je ne sais pas'
EVAL_CHOICE = 'Choisis une réponse'
EVAL_CHOICES = 'Coche toutes les bonnes réponses'
EVAL_ORDER = 'Choisis tous les éléments, l\'un après l\'autre, dans le bon ordre'
EVAL_UNIT = 'Unité : {unite}'
PLACEHOLDERS: Mapping[str, str] = {
    'nombre': 'ex. 1 234,5',
    'fraction': 'ex. 19/12',
    'expression': 'ex. 2*x^2 + 1',
    'ensemble': 'ex. ]-inf ; 2] U {5}',
    'vecteur': 'ex. (7 ; -9)',
    'matrice': 'ex. 7 ; -9 | 8 ; 6',
    'droite': 'ex. y = 7x - 9',
    'texte': '',
}
EVAL_CODE_PART = ('Partie de code : sur ton ordinateur, lance « python -m academy.lab check {lab} » avant la fin '
                  'du temps ; une exécution réussie entre le début et 2 min après l\'échéance compte.')
EVAL_LAB_STATEMENT = 'Énoncé du lab {lab}'
EVAL_LAB_MISSING = 'Lab {lab} absent du contenu : signale-le.'
EVAL_LAB_NO_RUN = ('Aucune exécution de ce lab connue depuis le début de l\'épreuve. Après la vérification, '
                   'clique « Enregistrer et synchroniser » ou colle le reçu plus bas.')
EVAL_LAB_RUNS = ('{n} exécution(s) connue(s) depuis le début de l\'épreuve ; la dernière, à {time} : '
                 '{passed}/{total} tests passés.')
EVAL_LAB_PASSED = 'Une exécution de cette période passe tous les tests : elle compte pour cette partie.'
EVAL_RECEIPT = 'Reçu du lab (facultatif)'
EVAL_RECEIPT_HELP = 'Colle ici le reçu imprimé par « python -m academy.lab check » si ton ordinateur ne partage pas ce stockage.'
EVAL_SAVE = 'Enregistrer'
EVAL_SAVE_SYNC = 'Enregistrer et synchroniser'
EVAL_HAND_IN = 'Rendre la copie'
EVAL_CONFIRM_TITLE = 'Remise de la copie'
EVAL_GAPS = 'Parties vides ou illisibles :'
EVAL_NO_GAP = 'Aucune partie vide ou illisible.'
EVAL_GAP_LINE = '{item} {part} : {status}'
EVAL_DECLARATION = 'Je déclare avoir composé sans cours, sans corrigé, sans IA et sans aide extérieure.'
EVAL_DECLARATION_MISSING = 'Sans cette déclaration, la copie sera non conforme : elle ne validera rien.'
EVAL_CONFIRM_HAND_IN = 'Confirmer la remise'
EVAL_SAVED = 'Réponses enregistrées.'
EVAL_NOTHING_CHANGED = 'Aucune réponse modifiée depuis le dernier enregistrement.'
EVAL_SYNCED = 'Réponses enregistrées et synchronisation effectuée.'
EVAL_RECEIPT_ADDED = 'Reçu du lab enregistré.'
EVAL_RECEIPT_BAD = 'Reçu refusé : {reason}'           # the reason already says « reçu illisible » when it is
EVAL_RECEIPT_NOT_HANDED_IN = ("La copie n'est pas rendue : corrige le reçu ou vide son champ, "
                              'puis confirme de nouveau la remise.')
EVAL_HANDED_IN = 'Copie rendue.'
EVAL_EXPIRED = ('Délai dépassé : les réponses ne sont plus enregistrées. Rends la copie ; seules les réponses '
                'enregistrées à temps sont corrigées.')
EVAL_ABANDON = "Abandonner l'épreuve"
EVAL_ABANDON_CONFIRM = 'Abandonner clôt la copie : elle compte comme une tentative échouée. Confirmer ?'
EVAL_ABANDONED = 'Épreuve abandonnée.'
EVAL_CANCEL_COPY = 'Clore la copie (annulée)'
EVAL_GATE_WAS_CLOSED = ('Cette copie a été ouverte alors que l\'épreuve était fermée ({reasons}) : elle sera '
                        'non conforme.')
EVAL_OTHER_OPEN = 'Autre copie ouverte sur un autre appareil : {ids}. Elle sera close après celle-ci.'
EVAL_LU_COMME = 'Lu comme : ${latex}$'
EVAL_LU_COMME_NOTE = 'Lu comme : ${latex}$ — {note}'
EVAL_ATTEMPT_NO = 'Tentative {no}.'
EVAL_LOCK = ('Épreuve en cours : le reste de l\'académie est fermé jusqu\'à la remise de la copie '
             '(leçons, exercices, solutions, Professeur IA, exports).')
EVAL_UNKNOWN_DURATION = 'Durée : indiquée au début de l\'épreuve.'
EVAL_DRAW_FAILED = 'Copie impossible à tirer pour le moment : {reason}'
EVAL_BANK_NOTE = 'Les items déjà vus ou déjà corrigés sont évités ; la copie est tirée au début de l\'épreuve.'
EVAL_PASS_SHORT = 'Réussite : {pct} % au moins.'
EVAL_SCOPE = 'Modules couverts : {modules}'
EVAL_CLOSED_ELSEWHERE = 'Cette copie a déjà été close (autre appareil ou session).'
CORR_INFORMATIVE = 'Épreuve informative : elle ne valide et ne bloque rien.'
CORR_DIAG_BY_MODULE = 'Réussite par module : {modules}'
CORR_TO_RECORD = 'Voir le bilan'
COUNTDOWN_LEFT = 'Temps restant : {n} min'
COUNTDOWN_GRACE = 'Échéance dépassée : rends la copie dans les {n} s ; les réponses enregistrées avant {time} comptent.'
COUNTDOWN_OVER = 'Temps écoulé à {time} : rends la copie ; seules les réponses enregistrées à temps sont corrigées.'
COUNTDOWN_SAVED = 'Dernier enregistrement il y a {n} min.'
COUNTDOWN_NEVER = 'Aucun enregistrement pour le moment.'
COUNTDOWN_DEADLINE = 'Échéance : {time}.'
CORR_TITLE = 'Correction'
CORR_REPORT_TITLE = 'Bilan par compétence'
CORR_HEADER = '{kind} {aid} — tentative {no} du {date}'
CORR_DECISION = 'Décision : {decision}.'
CORR_SCORES = 'Partie corrigée automatiquement : {auto} · total : {total} · prérequis critiques : {prereq}'
CORR_FLOOR = 'Compétences critiques : {floors}'
CORR_FLOOR_ITEM = '{skill} {correct}/{total}'
CORR_THRESHOLD = '{need} % requis, {got} obtenus.'
CORR_NON_CONFORME = 'Copie non conforme : {why}. Elle ne valide rien.'
CORR_WHY_SANS_AIDE = 'déclaration « sans aide » absente'
CORR_WHY_ABANDON = 'épreuve abandonnée'
CORR_WHY_GATE = 'épreuve fermée au moment du début ({reasons})'
CORR_ANNULE = 'Copie annulée : un item n\'existe plus dans le contenu. Elle ne compte pas.'
CORR_CONTENT_CHANGED = 'Copie évaluée sur un contenu antérieur.'
CORR_PAST_RULES = 'Décision prise selon les règles v{n}.'
CORR_AWAITING = ('Correction en attente : les réponses rédigées doivent être corrigées par le Professeur IA '
                 '(mode correction) ou par une personne nommée. L\'auto-évaluation ne compte pas.')
CORR_AWAITING_GO = 'Préparer la correction (Professeur IA)'
CORR_RUBRIC_SOURCE = 'Correction des parties rédigées : source {source}.'
CORR_AUTO_EVAL = 'Auto-évaluation : {pct} ({label}).'
CORR_RELEASED = 'Correction complète : chaque réponse avec sa clé et sa solution.'
CORR_WITHHELD = ('Ni clé ni solution : les items restent dans la banque, tu peux les retravailler sur papier. '
                 'La prochaine copie privilégie des items jamais vus.')
CORR_BY_SKILL = '| Compétence | Parties correctes |\n|---|---|'
CORR_BY_LEVEL = '| Niveau | Parties correctes |\n|---|---|'
CORR_BY_MODULE = '| Module | Parties correctes |\n|---|---|'
CORR_ITEM = 'Question {k} — {item}'
CORR_ITEM_GONE = '(énoncé absent du contenu actuel)'
CORR_YOUR_ANSWER = 'Ta réponse :'
CORR_NO_ANSWER = '(vide)'
CORR_DONT_KNOW = '(je ne sais pas)'
CORR_PAPER_WRITTEN = '(réponse rédigée)'
CORR_STATUS = 'Statut : {status}'
CORR_ERROR_TAG = 'Erreur reconnue : {tag}'
CORR_KEY = 'Clé : {key}'
CORR_SOLUTION = 'Solution'
CORR_RENVOI = 'À revoir : {chapters}'
CORR_DIAG_RENVOI = 'À revoir avant la leçon : {renvoi}'
CORR_POINTS = '{awarded} / {points} pt'
CORR_CODE_ANSWER = '(partie de code : évaluée sur les exécutions du lab)'
CLASSIFY_TITLE = 'Classer mes erreurs'
CLASSIFY_INTRO = ('Pour chaque réponse fausse sans étiquette, indique la famille de l\'erreur. Les erreurs '
                  'récurrentes (3 en 30 jours) guident tes révisions.')
CLASSIFY_FAMILY = 'Famille ({item} {part})'
CLASSIFY_DETAIL = 'Précision (facultatif, lettres minuscules et _)'
CLASSIFY_NONE = '(ne pas classer)'
CLASSIFY_SUBMIT = 'Enregistrer le classement'
CLASSIFY_DONE = '{n} erreur(s) classée(s).'
CLASSIFY_EMPTY = 'Aucune erreur choisie.'
CLASSIFY_DEFAULT_DETAIL = 'non_precise'
DISPUTE_TITLE = 'Contester cette correction'
DISPUTE_ITEM = 'Item contesté'
DISPUTE_COMMENT = 'Ton argument'
DISPUTE_SUBMIT = 'Enregistrer la contestation'
DISPUTE_DONE = 'Contestation enregistrée ; elle ne modifie pas la correction (pas de recorrection automatique).'
DISPUTE_EMPTY = 'Écris ton argument avant d\'enregistrer.'
AUTOEVAL_TITLE = "S'auto-évaluer (entraînement, ne compte pas pour la validation)"
AUTOEVAL_INTRO = ('Coche chaque critère que ta réponse satisfait. L\'auto-évaluation est enregistrée comme '
                  'entraînement : elle ne lève jamais l\'attente de correction.')
AUTOEVAL_SUBMIT = "Enregistrer l'auto-évaluation"
AUTOEVAL_DONE = 'Auto-évaluation enregistrée (ne compte pas pour la validation).'
DIAG_RESULT = 'Diagnostic : {answered}/{total} items répondus, {pct} de réponses correctes.'
DIAG_BY_MODULE = '| Module | Réussite |\n|---|---|'

# --- Shared by the screens lab, projets, tableau, professeur, sauvegarde ---------------------------
SOURCE: Mapping[str, str] = {'ia': 'Professeur IA', 'humain': 'personne nommée', 'auto_evaluation': 'auto-évaluation'}
SECTION_FAILED = 'Section indisponible : {reason}'

# --- Coding Lab (§8, §9.2 lab) -------------------------------------------------------------------
LAB_TITLE = 'Coding Lab'
LAB_INTRO = ("Le serveur n'exécute jamais ton code. Tu travailles sur ton ordinateur : « start » copie le fichier "
             "de départ dans travail/, « check » lance les tests dans un processus séparé et enregistre "
             "l'exécution. Chaque exécution d'un lab de chapitre compte comme un essai de l'exercice de code lié.")
LAB_SCOPE_CHAPTER = 'Labs du chapitre {id} — {titre}'
LAB_SCOPE_MODULE = 'Labs du module {id} — {titre}'
LAB_SCOPE_ALL = 'Tous les labs rédigés'
LAB_NONE = 'Aucun lab rédigé ici pour le moment.'
LAB_UNKNOWN = 'Lab inconnu : {id}.'
LAB_MODULE_HEADER = '{id} — {titre}'
LAB_LINE = '**{id}** — chapitre {chapitre}'
LAB_EXAM_LINE = "**{id}** — lab d'examen"
LAB_STATUS = 'Statut : {status}'
LAB_STATUS_NONE = 'aucune exécution enregistrée'
LAB_STATUS_RUNS = '{n} exécution(s), meilleur résultat {passed}/{total} test(s), aucune réussie'
LAB_STATUS_PASSED = 'réussi à la {k} exécution ({n} exécution(s) en tout)'   # k: fmt_ordinal
LAB_COMMANDS = 'Sur ton ordinateur, dans le dossier du dépôt :'
LAB_DATA = 'Fichiers de données copiés par « start » dans travail/donnees/ : {files}.'
LAB_STATEMENT = 'Énoncé'
LAB_DEPART = 'Fichier de départ (copié par « start » ; il ne contient aucune logique)'
LAB_RUNS = 'Exécutions enregistrées'
LAB_RUNS_MORE = 'Les {n} dernières sur {total}.'
LAB_RUN_COLS: tuple[str, ...] = ('Date', 'Tests réussis', 'Origine')
LAB_ORIGIN: Mapping[str, str] = {'local': 'commande check', 'recu': 'reçu collé'}
LAB_LAST_FAILURES = 'Tests en échec à la dernière exécution :'
LAB_EXAM_NOTE = ("Lab d'examen : son énoncé est dans la copie d'examen. Une exécution compte seulement pendant une "
                 "épreuve ouverte, au plus tard 2 min après l'échéance. Aucun corrigé n'est affiché ici.")
LAB_CORRIGE = 'Corrigé (corrige.py)'
LAB_CORRIGE_SHOW = 'Voir le corrigé'
LAB_CORRIGE_WHY = 'Corrigé : {reason}'
LAB_CORRIGE_RULE = 'Corrigé disponible après une exécution réussie ou après {n} exécutions en échec.'
LAB_CORRIGE_AFTER_PASS = 'Affiché après une exécution réussie.'
LAB_CORRIGE_AFTER_FAILS = 'Affiché après {n} exécutions en échec.'
LAB_CORRIGE_MISSING = 'corrige.py absent du contenu de ce lab.'
LAB_CORRIGE_RETRY = 'Nouveau cycle ouvert sur cet exercice : le corrigé est masqué jusqu\'à sa fin.'
LAB_EXERCISE = "Ouvrir l'exercice lié"
LAB_EXERCISE_STATE = 'Exercice lié {id} : {outcome} ; indices révélés {hints}/{total}.'
LAB_OPEN = 'Ouvrir'
LAB_RECEIPT_TITLE = 'Coller un reçu'
LAB_RECEIPT_TEXT = ("« check » imprime toujours un reçu (non infalsifiable). Colle-le ici quand l'exécution n'a pas "
                    "pu être envoyée au stockage partagé : il est vérifié (somme de contrôle) et enregistré une seule fois.")
LAB_RECEIPT_LABEL = 'Reçu (ligne qui commence par QA2.)'
LAB_RECEIPT_SUBMIT = 'Enregistrer le reçu'
LAB_RECEIPT_EMPTY = 'Colle un reçu avant de valider.'
LAB_RECEIPT_BAD = 'Reçu refusé : {reason}'
LAB_RECEIPT_DONE = 'Reçu enregistré : {lab}, {passed}/{total} test(s), exécution du {date}.'
LAB_RECEIPT_KNOWN = 'Ce reçu est déjà enregistré : rien à ajouter.'
LAB_RECEIPT_UNKNOWN_LAB = 'Reçu enregistré, mais {lab} est absent du contenu actuel : il ne compte pour aucun exercice.'

# --- Projects and dossiers (§3.6, §3.7, §6.7, §9.2 projets) --------------------------------------
PRJ_TITLE = 'Projets'
PRJ_INTRO = ('Mini-projets, projets, examens pratiques et dossiers de module. Validation : contrôles justes, '
             'grille corrigée par le Professeur IA ou une personne nommée (au moins {rubric} %, critères '
             'obligatoires satisfaits) et soutenance d\'au moins {oral} %. L\'auto-évaluation ne compte jamais.')
PRJ_KIND: Mapping[str, str] = {'mini_projet': 'Mini-projets', 'projet': 'Projets',
                               'examen_pratique': 'Examens pratiques', 'dossier': 'Dossiers de module'}
PRJ_KIND_ONE: Mapping[str, str] = {'mini_projet': 'mini-projet', 'projet': 'projet',
                                   'examen_pratique': 'examen pratique', 'dossier': 'dossier de module'}
PRJ_LINE = '**{id}** — {titre} — mois {mois}'
PRJ_NONE = 'Aucun projet ni dossier dans le catalogue.'
PRJ_UNKNOWN = 'Projet ou dossier inconnu : {id}.'
PRJ_FICHE_ONLY = ("Pas encore rédigé : seule la fiche existe (description, modules, livrables). Contrôles, grille "
                  "et questions orales seront livrés avant l'ouverture.")
PRJ_FIELDS = '**Type** : {kind} · **Mois** {mois} · **Durée estimée** : {heures} h'
PRJ_DESCRIPTION = 'Description'
PRJ_CONSIGNES = 'Consignes'
PRJ_DELIVERABLES = 'Livrables'
PRJ_MODULES = 'Modules appliqués'
PRJ_MODULE_LINE = '{id} {titre} — {statut}'
PRJ_OPENING_PROJECT = "S'ouvre quand les leçons de chacun de ces modules sont ouvertes."
PRJ_OPENING_EXAM = "S'ouvre quand chacun de ces modules est validé."
PRJ_OPENING_DOSSIER = "S'ouvre quand chaque chapitre du module est compris (quiz réussi)."
PRJ_FILES = 'Fichiers à télécharger'
PRJ_DATA_FILE = 'Données : {name}'
PRJ_START_FILE = 'Départ : {name}'
PRJ_FILE_MISSING = '{name} : fichier absent du contenu actuel.'
PRJ_CONTROLS = 'Contrôles (corrigés automatiquement, essais illimités)'
PRJ_CONTROL_STATUS = 'Contrôle {id} : {status}'
PRJ_DELIVERY = 'Ton livrable'
PRJ_LINKS = 'Liens vers ton livrable (un par ligne)'
PRJ_LINKS_HELP = 'Par exemple le lien du notebook dans ton dépôt.'
PRJ_NOTE = 'Note (facultative)'
PRJ_SAVE = 'Enregistrer (en cours)'
PRJ_HAND_IN = 'Rendre pour correction'
PRJ_HAND_IN_HELP = ('Rendre fige le livrable (empreinte) : la correction et la soutenance porteront sur ce rendu. '
                    'Un nouveau rendu reste possible ; il sera corrigé à nouveau.')
PRJ_CONTROLS_WRONG = 'Un rendu avec un contrôle faux ou vide donne « à reprendre ».'
PRJ_SAVED = 'Projet enregistré.'
PRJ_HANDED_IN = ('Rendu enregistré : demande maintenant la correction et la soutenance (Professeur IA ou '
                 'personne nommée).')
PRJ_VALIDATED_LOCK = 'Validé : plus de modification.'
PRJ_CRITERIA = 'Grille de correction (critères binaires)'
PRJ_CRITERIA_TABLE = '| Critère | Points | Obligatoire |\n|---|---|---|'
PRJ_ORAL = 'Questions de soutenance'
PRJ_ORAL_HIDDEN = 'Les questions de soutenance apparaissent après le rendu.'
PRJ_FORMAT_ORAL: Mapping[str, str] = {'soutenance': 'soutenance du dossier', 'entretien': "simulation d'entretien du métier",
                                      'comite': "comité d'investissement"}
PRJ_FORMAT = 'Oral : {format}.'
PRJ_STATE = 'Où en est ce travail'
PRJ_RENDU = 'Dernier rendu le {date} ; empreinte {empreinte}.'
PRJ_NO_RENDU = 'Aucun rendu pour le moment.'
PRJ_CONTROLS_COUNT = 'Contrôles justes : {ok}/{total}.'
PRJ_RUBRIC = 'Grille : {pct} ({source}) ; critères obligatoires : {mandatory}.'
PRJ_RUBRIC_NONE = 'Grille : correction attendue (Professeur IA ou personne nommée).'
PRJ_DEFENSE = 'Soutenance : {pct} ({source}), {asked} question(s) notée(s), {required} requise(s).'
PRJ_DEFENSE_NONE = 'Soutenance : attendue (Professeur IA ou personne nommée).'
PRJ_AUTO_EVAL = 'Auto-évaluation : {pct} ({label}).'
PRJ_VALIDATED_ON = 'Validé le {date}.'
PRJ_REASONS = 'Ce qui manque ou bloque :'
PRJ_GO_CORRECTION = 'Préparer la correction (Professeur IA)'
PRJ_GO_DEFENSE = 'Préparer la soutenance (Professeur IA)'

# --- Dashboard (§9.5, PROJET partie VIII) ---------------------------------------------------------
DASH_TITLE = 'Tableau de bord'
DASH_INTRO = ('Trois comptes séparés : étudié (lecture et points de contrôle, ne prouve rien), compris (quiz '
              'réussi), validé (examen ou dossier). Chaque statut renvoie à sa preuve ; « non évalué » n\'est '
              'jamais 0 %.')
DASH_DOMAINS = 'Quant Academy — Student Dashboard : {done}/{total} premiers domaines diagnostiqués'
DASH_DOMAINS_TABLE = '| Domaine | Diagnostic initial | Modules |\n|---|---|---|'
DASH_DOMAINS_NOTE = ("Un domaine n'est coché que si une évaluation indépendante a été passée. Ce tableau est un point "
                     "de départ, pas une validation automatique des compétences. Les diagnostics initiaux sont "
                     "facultatifs : ils se font depuis le volet « Diagnostics de départ » de l'écran Aujourd'hui, et "
                     "les cours s'ouvrent sans eux.")
DASH_DOMAIN_NAMES: Mapping[str, str] = {
    'DIAG-MATH': 'Mathématiques fondamentales — algèbre, fonctions, équations et logarithmes',
    'DIAG-PY': 'Python — syntaxe, conditions, boucles et fonctions',
    'DIAG-FIN': 'Finance générale — marchés, instruments et comptabilité',
    'DIAG-PROBA': 'Probabilités — événements, variables et espérance',
    'DIAG-ANAFIN': 'Analyse financière — états financiers et valorisation',
}
DASH_DOMAIN_DONE = 'diagnostiqué le {date} : {answered}/{total} items répondus, {pct} de réponses correctes'
DASH_DOMAIN_PARTIAL = 'commencé : {answered}/{total} items répondus, pas encore diagnostiqué'
DASH_DOMAIN_TODO = 'non diagnostiqué (facultatif)'
DASH_DOMAIN_MISSING = 'diagnostic pas encore rédigé'
DASH_DOMAIN_MODULES = 'modules du domaine validés : {valid}/{total}'
DASH_CALENDAR = 'Position dans le calendrier'
DASH_PLANNED = 'Mois prévu'
DASH_VALIDATED_MONTH = 'Dernier mois entièrement validé'
DASH_LAG = 'Retard (mois)'
DASH_NOT_ENROLLED = 'avant inscription'
DASH_COUNTS = 'Chapitres : trois comptes séparés'
DASH_STUDIED = 'Étudiés'
DASH_UNDERSTOOD = 'Compris'
DASH_VALIDATED = 'Validés'
DASH_OF = 'sur {n} chapitres du catalogue (modules non rédigés compris)'
DASH_DEPARTMENTS = 'Par département'
DASH_DEPT_COLS: tuple[str, ...] = ('Département', 'Chapitres', 'Étudiés', 'Compris', 'Validés', 'Modules validés')
DASH_SEPARATE = '{titre} (département séparé)'
DASH_PROGRESS = 'Tableau de progression'
DASH_PROGRESS_COLS: tuple[str, ...] = ('Département', 'Matière', 'Module', 'Chapitre', 'Statut', 'Score',
                                       'Date de validation', 'Erreurs récurrentes', 'Compétences acquises',
                                       'Compétences à retravailler', 'Prochaine étape', 'Preuve')
DASH_PROGRESS_EMPTY = 'Aucun module rédigé : rien à suivre pour le moment.'
DASH_SCORE_SOURCE: Mapping[str, str] = {'examen': 'examen', 'dossier': 'dossier', 'quiz': 'quiz'}
DASH_SKILLS = 'Compétences'
DASH_SKILLS_COLS: tuple[str, ...] = ('Compétence', 'Module', 'Critique', 'Statut', 'Score', 'Parties justes',
                                     'Niveau démontré', 'Dernière preuve', 'Type de preuve')
DASH_SKILLS_EMPTY = 'Aucune compétence à suivre pour le moment.'
DASH_EVIDENCE: Mapping[str, str] = {'aucune': 'aucune', 'formative': 'formative (ne valide rien)',
                                    'sommative': 'sommative', 'dossier': 'dossier'}
DASH_EXAMS = 'Historique des évaluations sommatives'
DASH_EXAMS_COLS: tuple[str, ...] = ('Date', 'Épreuve', 'Type', 'Tentative', 'Décision', 'Score', 'Remarque')
DASH_EXAMS_EMPTY = 'Aucune évaluation sommative rendue.'
DASH_EXAM_NOTE_CONTENT = 'contenu antérieur'
DASH_EXAM_NOTE_AWAITING = 'correction rédigée attendue'
DASH_ERRORS = 'Erreurs récurrentes (au moins {n} fois en {days} jours)'
DASH_ERRORS_EMPTY = 'Aucune erreur récurrente.'
DASH_ERROR_LINE = '**{tag}** — {family} : {recent} fois en {days} jours ({count} en tout) ; compétences : {skills}.'
DASH_ERROR_COLS: tuple[str, ...] = ('Item', 'Partie', 'Ta réponse', 'Date')
DASH_TIME = 'Temps de la semaine du {start} par piste (estimation)'
DASH_TIME_COLS: tuple[str, ...] = ('Piste', 'Fait (h)', 'Objectif (h)')
DASH_EXERCISES = 'Exercices : meilleur résultat par question'
DASH_EXERCISE_COLS: tuple[str, ...] = ('Résultat', 'Questions')
DASH_EXERCISES_NOTE = '« Réussi après lecture du corrigé » ne compte nulle part.'
DASH_PROJECTS = 'Projets et dossiers commencés'
DASH_PROJECTS_EMPTY = 'Aucun projet ni dossier commencé.'
DASH_PROJECT_COLS: tuple[str, ...] = ('Projet', 'Statut', 'Contrôles', 'Grille', 'Soutenance', 'Preuve')
DASH_NOTIONS = 'Notions à réviser'
DASH_NOTIONS_KEYS: Mapping[str, str] = {
    'competences': 'Compétences en acquisition ou en régression',
    'chapitres': 'Chapitres à retravailler',
    'erreurs': 'Erreurs récurrentes',
    'professeur': 'Compétences signalées par le Professeur IA',
}
DASH_NOTIONS_EMPTY = 'Rien à signaler pour le moment.'
DASH_DEBTS = 'Dettes dues'
DASH_WARNINGS = 'Avertissements du moteur ({n})'

# --- Professeur IA (§10, §9.2 professeur, §4.4) ----------------------------------------------------
PROF_TITLE = 'Professeur IA'
PROF_WHAT = ("Le professeur IA, c'est Claude ou ChatGPT, utilisé comme professeur particulier. L'app ne contacte "
             'aucune IA : elle prépare un texte qui explique à l\'IA le programme Quant Academy, le chapitre choisi '
             'et où tu en es. Tu colles ce texte au début d\'une nouvelle conversation, puis tu poses tes questions '
             'normalement : elle t\'explique, te fait pratiquer et corrige tes essais.')
PROF_STEP1 = '1. Choisis le chapitre et ce que tu veux faire'
PROF_STEP2 = '2. Copie le texte préparé'
PROF_STEP2_HELP = ('Environ {n} caractères : c\'est normal, ce texte contient les règles du programme et la fiche du '
                   'chapitre. Tu n\'as pas besoin de le lire.')
PROF_STEP3 = '3. Colle-le dans Claude ou ChatGPT'
PROF_STEP3_TEXT = ('Ouvre une nouvelle conversation, colle le texte comme premier message et envoie-le. Une nouvelle '
                   'conversation par chapitre ou par séance.')
PROF_STEP3_BY_GOAL: Mapping[str, str] = {
    'cours': ("L'IA nomme le chapitre et te demande ce que tu veux faire ; ensuite, pose tes questions comme à un "
              "professeur. Elle ne voit pas le texte de la leçon : pour une question sur un passage précis, colle "
              "aussi ce passage."),
    'remediation': ("L'IA reprend les erreurs enregistrées par l'app et te donne des exercices nouveaux. S'il n'y en "
                    "a pas encore, elle te propose quelques exercices du chapitre pour repérer tes erreurs."),
    'sources': "Demande-lui des sources sur une notion précise du chapitre : livres, cours, articles vérifiables.",
}
PROF_STEP4 = '4. Facultatif : garde une trace de la séance'
PROF_STEP4_TEXT = ('À la fin, écris « rapport » à l\'IA : elle répond par un bloc de code. Copie-le et colle-le '
                   'ci-dessous : les notions vues et les points à retravailler apparaissent dans « Dernières notes '
                   'de séance ». Cela ne valide rien.')
PROF_CHAPTER_PICK = 'Chapitre'
PROF_GOAL = 'Ce que tu veux faire'
PROF_GOALS: Mapping[str, str] = {
    'cours': 'Comprendre la leçon ou poser des questions',
    'remediation': 'Retravailler mes erreurs',
    'sources': 'Trouver des sources pour aller plus loin',
}
PROF_COPY = 'Copier le texte'
PROF_COPY_DONE = 'Texte copié. Colle-le dans Claude ou ChatGPT.'
PROF_COPY_FAILED = 'Copie impossible ici : ouvre « Voir le texte » et utilise l\'icône de copie du bloc.'
PROF_SHOW = 'Voir le texte'
PROF_OPEN_CLAUDE = 'Ouvrir Claude'
PROF_OPEN_CHATGPT = 'Ouvrir ChatGPT'
PROF_NO_CHAPTER = "Aucun chapitre n'est encore rédigé."
PROF_ADVANCED = 'Avancé : corrections, soutenances et entretiens'
PROF_EVAL_INFO = ('Correction ou soutenance attendue : construis le brief ci-dessous, copie-le dans Claude ou '
                  'ChatGPT, puis colle son rapport à l\'étape suivante. C\'est ce rapport qui enregistre la '
                  'correction ; la décision reste celle de la plateforme.')
PROF_STEP4_EVAL = 'Colle le rapport de correction'
PROF_STEP4_EVAL_TEXT = ("À la fin de la séance, l'IA donne un bloc de code « qa-rapport ». Colle-le ici : il "
                        'enregistre la correction ou la soutenance de la cible.')
PROF_SIMPLE_LATER = 'Séance de cours avec le professeur'
PROF_ADVANCED_TEXT = ('Pour faire corriger une réponse rédigée, un projet ou un dossier, ou passer une soutenance : '
                      'choisis le mode, construis le brief, puis colle le rapport à l\'étape 4.')
PROF_INTRO = ("Le brief se colle dans l'assistant IA de ton choix ; aucun appel n'est fait d'ici. Le professeur ne "
              "valide jamais rien : son rapport ajoute des notes de séance et, s'il y a une cible, une correction "
              "ou une soutenance de source IA, jamais un statut.")
PROF_HONOUR = ("Système d'honneur : rien ne prouve qu'une correction collée ou saisie vient d'une IA ou d'une "
               "personne ; l'empreinte garantit seulement qu'elle note les réponses figées ou le rendu qu'elle nomme.")
PROF_PENDING = 'En attente'
PROF_PENDING_CORRECTION = 'Correction attendue : {targets}'
PROF_PENDING_DEFENSE = 'Soutenance attendue : {targets}'
PROF_PENDING_NONE = 'Aucune correction ni soutenance en attente.'
PROF_BRIEF = 'Construire un brief'
PROF_MODE = 'Mode'
PROF_MODES: Mapping[str, str] = {
    'cours': 'Cours : la leçon du chapitre',
    'remediation': 'Remédiation : tes erreurs à travailler',
    'correction': 'Correction : réponses rédigées, projet ou dossier',
    'soutenance': "Soutenance : jury ou comité d'investissement",
    'entretien': "Entretien : simulation d'entretien d'un module REC",
    'sources': 'Sources : trouver des sources vérifiables',
}
PROF_MODULE = 'Module'
PROF_CHAPTER = 'Chapitre'
PROF_AUTO = 'choix automatique'
PROF_TARGET = 'Cible'
PROF_NO_TARGET = 'Aucune cible en attente pour ce mode.'
PROF_BUILD = 'Construire le brief'
PROF_BRIEF_READY = 'Brief construit le {date} ({mode}). Copie-le en entier dans ton assistant IA.'
PROF_DOWNLOAD = 'Télécharger le brief (.md)'
PROF_BRIEF_FAILED = 'Brief impossible : {reason}'
PROF_REPORT = 'Coller le rapport du professeur'
PROF_REPORT_TEXT = ("Colle le rapport JSON « qa-rapport » produit à la fin de la séance (le texte autour est ignoré). "
                    "Il est vérifié : identifiants, familles d'erreurs, critères et empreinte de la cible.")
PROF_REPORT_LABEL = 'Rapport JSON'
PROF_REPORT_SUBMIT = 'Importer le rapport'
PROF_REPORT_EMPTY = "Colle un rapport avant d'importer."
PROF_REPORT_BAD = 'Rapport refusé : {reason}'
PROF_REPORT_DONE = 'Rapport importé : {what}.'
PROF_REPORT_NOTE = 'note de séance enregistrée'
PROF_REPORT_RUBRIC = 'correction de {target} enregistrée (source : Professeur IA)'
PROF_REPORT_ORAL = 'soutenance de {target} enregistrée (source : Professeur IA)'
PROF_HUMAN = 'Correction par une personne nommée'
PROF_HUMAN_TEXT = ("Pour une correction faite par une personne (enseignant, tuteur) : elle lit les réponses figées "
                   "ou le livrable, puis tu reportes son verdict critère par critère, avec son nom. Ce formulaire "
                   "n'est pas une auto-correction : l'auto-évaluation se fait sur l'écran de la copie et ne compte pas.")
PROF_HUMAN_KIND = 'Type de correction'
PROF_HUMAN_KINDS: Mapping[str, str] = {'rubrique': 'Grille de correction', 'oral': 'Soutenance orale'}
PROF_HUMAN_NONE = 'Aucune cible en attente de ce type.'
PROF_HUMAN_PART = 'Partie {item} {part}'
PROF_HUMAN_ANSWER = 'Réponse figée :'
PROF_HUMAN_GRID = 'Grille de {target}'
PROF_HUMAN_QUESTION_OPTIONS: Mapping[str, str] = {'': 'non posée', 'oui': 'réponse satisfaisante',
                                                  'non': 'réponse insuffisante'}
PROF_HUMAN_CORRECTOR = 'Nom de la personne qui corrige'
PROF_HUMAN_COMMENT = 'Commentaire de la personne (facultatif)'
PROF_HUMAN_SUBMIT = 'Enregistrer la correction'
PROF_HUMAN_NO_NAME = 'Indique le nom de la personne qui corrige.'
PROF_HUMAN_NO_GRADE = 'Aucune question notée.'
PROF_HUMAN_DONE = 'Correction de {target} enregistrée (source : personne nommée, {name}).'
PROF_NOTES = 'Dernières notes de séance'
PROF_NOTES_NONE = 'Aucune note de séance importée.'
PROF_NOTE_LINE = '**{date}** — {where}'
PROF_NOTE_DETAIL = 'Notions : {notions} ; à retravailler : {skills}.'
PROF_TARGET_ATTEMPT = '{kind} {aid} rendue le {date}'
PROF_TARGET_PROJECT = '{id} — {titre}'

# --- Sauvegarde (§7.4, §7.5, DECISIONS.md item 4) -------------------------------------------------
BACKUP_TITLE = 'Sauvegarde'
BACKUP_INTRO = ("Ta progression est un journal d'événements : un fichier local toujours présent et, en option, une "
                "réplique Supabase. Rien n'est jamais effacé ni remplacé.")
BACKUP_STATUS = 'État du stockage'
BACKUP_FLAG_COLS: tuple[str, ...] = ('Indicateur', 'État', 'Conséquence')
BACKUP_REMOTE: Mapping[str, str] = {
    'non_configure': 'non configuré (fichier local seulement)',
    'ok': 'joignable',
    'table_absente': 'table academy_events absente : exécute le SQL plus bas',
    'acces_refuse': 'accès refusé : SUPABASE_KEY doit être la clé secrète du projet',
    'injoignable': 'injoignable ou pas encore contacté',
}
BACKUP_FLAG_REMOTE = 'Stockage distant'
BACKUP_FLAG_COMPLETE = 'Progression complète'
BACKUP_FLAG_DURABLE = 'Stockage durable'
BACKUP_FLAG_WRITABLE = 'Écriture autorisée'
BACKUP_FLAG_LOCAL = 'Fichier local'
BACKUP_FLAG_UNSYNCED = 'Événements non synchronisés'
BACKUP_FLAG_CONFLICTS = 'Conflits enregistrés'
BACKUP_FLAG_ERROR = 'Dernière erreur'
BACKUP_WHY_COMPLETE_OK = 'tout ce qui est enregistré est lu'
BACKUP_WHY_COMPLETE_NO = 'synchronisation complète pas encore réussie : évaluations fermées'
BACKUP_WHY_DURABLE_OK = 'les évaluations peuvent s\'ouvrir'
BACKUP_WHY_DURABLE_NO = 'progression perdue au prochain redémarrage possible : évaluations fermées, exporte-la'
BACKUP_WHY_WRITABLE_OK = 'les actions sont enregistrées'
BACKUP_WHY_WRITABLE_NO = 'lecture seule : définis QA_PASSCODE dans les secrets'
BACKUP_TEMPORARY = '{path} (dossier temporaire)'
BACKUP_NONE = 'aucune'
BACKUP_SYNC = 'Synchroniser'
BACKUP_SYNC_TEXT = 'Lecture complète du stockage distant, puis envoi des événements locaux qui lui manquent.'
BACKUP_SYNC_NONE = 'Aucun stockage distant configuré : rien à synchroniser.'
BACKUP_SYNC_DONE = 'Synchronisation : {pulled} événement(s) reçu(s), {pushed} envoyé(s), {conflicts} conflit(s).'
BACKUP_SYNC_FAILED = 'Synchronisation incomplète : {error}'
BACKUP_EXPORT = 'Exporter'
BACKUP_EXPORT_TEXT = ('Un fichier JSON de tous tes événements, avec un résumé lisible : garde-le en lieu sûr. Il se '
                      'réimporte ici ou avec « python -m academy import FICHIER.json ».')
BACKUP_EXPORT_BUTTON = 'Télécharger la progression (JSON)'
BACKUP_EXPORT_COUNT = '{n} événement(s) dans le fichier.'
BACKUP_EXPORT_FAILED = 'Export impossible : {error}'
BACKUP_EXPORT_LOCKED = 'Export fermé pendant une épreuve.'
BACKUP_IMPORT = 'Importer'
BACKUP_IMPORT_TEXT = ("Union avec ce qui est déjà enregistré : rien n'est supprimé ni remplacé. L'import ne peut pas "
                      "prouver d'où viennent les événements (système d'honneur) ; il refuse une copie d'examen sans "
                      "son début, ou dont un résultat a été modifié sans ses réponses.")
BACKUP_IMPORT_FILE = 'Fichier exporté (.json)'
BACKUP_IMPORT_SUBMIT = 'Importer le fichier'
BACKUP_IMPORT_EMPTY = "Choisis un fichier avant d'importer."
BACKUP_IMPORT_FAILED = 'Import refusé : {error}'
BACKUP_IMPORT_DONE = ('Import terminé : {added} ajouté(s), {present} déjà présent(s), {conflicts} conflit(s), '
                      '{rejected} refusé(s).')
BACKUP_IMPORT_REPORT = 'Rapport du dernier import'
BACKUP_REJECTED = 'Événements refusés :'
BACKUP_CONFLICTS = 'Conflits de synchronisation'
BACKUP_CONFLICTS_NONE = 'Aucun conflit enregistré.'
BACKUP_CONFLICTS_TEXT = ("Même identifiant, contenus différents (inscription ou copie envoyée depuis deux appareils). "
                         "À la synchronisation la version distante est gardée, à l'import la version locale ; "
                         "l'autre reste conservée dans le fichier local.")
BACKUP_CONFLICT_COLS: tuple[str, ...] = ('Événement', 'Type', 'Origine', 'Version gardée', 'Détail')
BACKUP_KEPT: Mapping[str, str] = {'remote': 'distante', 'local': 'locale'}
BACKUP_ORIGIN: Mapping[str, str] = {'sync': 'synchronisation', 'import': 'import'}
BACKUP_SQL = 'SQL Supabase de la table academy_events'
BACKUP_SQL_TEXT = 'À coller une fois dans Supabase, SQL Editor, puis Run ; il peut être réexécuté sans risque.'
BACKUP_SQL_MISSING = 'schema.sql illisible : {error}'
BACKUP_SETUP = "Stockage durable et code d'accès"
BACKUP_SETUP_TEXT = (
    "- **Streamlit Cloud** : définis `SUPABASE_URL`, `SUPABASE_KEY` et `QA_PASSCODE` dans les secrets de "
    "l'application, puis exécute une fois le SQL ci-dessous dans Supabase. `SUPABASE_KEY` est la clé secrète du "
    "projet (« secret » ou « service_role ») : elle ouvre toute la base, donc garde-la dans les secrets, jamais "
    "dans le code ni dans une page web. Sans `QA_PASSCODE`, l'application reste en lecture seule.\n"
    "- **Ton ordinateur** : `QA_LOCAL_DURABLE=1` dans le fichier `.env` déclare durable le fichier local "
    "(academy/data/progress.db) ; les mêmes clés Supabase dans `.env` partagent la progression avec "
    "l'application en ligne.\n"
    "- Sans stockage durable, cours et exercices restent ouverts ; quiz et examens restent fermés.\n"
    "- Détails : docs/quant_academy/INSTALLATION.md.")
BACKUP_NO_RESET = ("Pas de remise à zéro dans l'application : l'historique des évaluations (tentatives, items vus "
                   "et corrigés, délais) est permanent. La procédure administrateur est décrite dans "
                   "docs/quant_academy/INSTALLATION.md.")

# --- Time tracking (§9.3 tick) -------------------------------------------------------------------
TIME_FLUSH_FAILED = 'Temps mesuré non enregistré : {reason}'
TZ_FALLBACK = ('Attention : {warning}. Corrige QA_TZ dans les secrets ou installe tzdata '
               '(docs/quant_academy/INSTALLATION.md, section 5).')


# --- Formatters -----------------------------------------------------------------------------------

def fmt_ordinal(rank: int) -> str:
    """French ordinal of a rank: '1re', '2e', '3e' (feminine: « la 1re exécution »)."""
    return '1re' if rank == 1 else f'{rank}e'


# Dates and times are shown in the student's zone (QA_TZ, engine/localtime.py; a naive datetime is
# read as UTC); ' UTC' is appended only when the calendar runs in UTC.

def fmt_day(moment: datetime | date | None) -> str:
    """dd/mm/yyyy (local day of a datetime); '—' for None."""
    if moment is None:
        return '—'
    return localtime.format_day(moment)


def fmt_dt(moment: datetime | None) -> str:
    """dd/mm/yyyy à HH:MM (local time); '—' for None."""
    if moment is None:
        return '—'
    return localtime.format_datetime(moment)


def fmt_time(moment: datetime | None) -> str:
    """HH:MM (local time); '—' for None."""
    if moment is None:
        return '—'
    return localtime.format_time(moment)


def fmt_iso_day(value: object) -> str:
    """dd/mm/yyyy of an ISO date or timestamp text (local day of a timestamp); '—' when empty."""
    found = localtime.parse_day(value)
    if found is None:
        return str(value or '')[:10] or '—'
    return localtime.format_day(found)


def fmt_hours(value: float) -> str:
    """'3,5 h', '0 h'."""
    text = f'{value:.1f}'.replace('.', ',')
    if text.endswith(',0'):
        text = text[:-2]
    return HOURS.format(h=text)


def fmt_months(debut: int, fin: int) -> str:
    """'3' for a single month, '1 à 12' for a span (never '1 à 1')."""
    return str(debut) if debut == fin else MONTHS_SPAN.format(debut=debut, fin=fin)


def fmt_points(value: float) -> str:
    """'4', '2,5'."""
    text = f'{value:.2f}'.rstrip('0').rstrip('.')
    return text.replace('.', ',')


def label(mapping: Mapping[str, str], key: str | None) -> str:
    """mapping[key], or the key itself (never an empty label)."""
    if key is None:
        return '—'
    return mapping.get(key, key)


RULE_NUMBERS: Mapping[str, object] = {
    'pass_pct': f'{rules.MODULE_PASS_PCT:g}',
    'prereq_pct': f'{rules.PREREQ_PASS_PCT:g}',
    'floor_pct': f'{rules.CRITICAL_SKILL_FLOOR_PCT:g}',
}
