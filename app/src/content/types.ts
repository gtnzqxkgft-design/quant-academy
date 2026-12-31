// Contract between the content compiler (academy/tools/export_web.py, then
// app/scripts/render-content.mjs) and the v2 app. See docs/quant_academy/V2.md §3.
//
// Files: manifest.json (Manifest), chapters/<id>.json (ChapterContent: what a lesson needs, the only
// file read when a lesson opens), chapters/<id>.practice.json (ChapterPractice: card questions and
// exercises with every value set, for the practice and review screens), chapters/<id>.quiz.json
// (ChapterQuiz, for the quiz screen), figures/<id>/<name>.svg and <name>.sombre.svg (light, dark),
// classeurs/<id>/<name>.<hash>.csv or .xlsx (CardFile: the spreadsheet files of the « fichier » cards), and
// fichiers.json (ContentFiles: the fingerprint of every file above, for the courses kept on the device).
//
// Rendering rule: the Python exporter writes Markdown + LaTeX source in fields whose name ends
// in `_md` (a string, or an array of strings). render-content.mjs adds, next to each of them, the
// same field with the suffix `_html` (KaTeX and French typography already applied). The app only
// displays `_html` fields; `_md` fields stay for search and for the AI tutor brief.
// Grading fields (reponse, tolerance, acceptees, pieges[].reponse, ...) are copied verbatim from
// the Python model (academy/engine/model.py Part), so the TypeScript grader sees exactly what the
// Python grader sees.

export type Domain = 'maths' | 'physique' | 'info' | 'ia' | 'logistique' | 'finance' | 'culture' | 'pro';

export type QuestionType =
  | 'nombre' | 'fraction' | 'expression' | 'ensemble' | 'vecteur' | 'matrice' | 'droite' | 'texte'
  | 'qcm' | 'qcm_multi' | 'ordre' | 'code' | 'ouverte' | 'probleme';

export type Usage = 'diagnostic' | 'exercice' | 'quiz' | 'examen' | 'diagnostic_initial' | 'carte';

// ---------------------------------------------------------------- manifest.json

export interface Manifest {
  version: string;            // hash of the compiled content
  generated: string;          // ISO date of the build
  domains: DomainInfo[];
  departments: DepartmentInfo[];
  salles?: SalleInfo[];       // rooms and shelves of a very large subject (salles.toml); absent from a manifest of 2026
  parcours: ParcoursInfo[];   // learning paths (parcours.toml); [] when the file does not exist
  quiz_delais_h: number[];    // QUIZ_COOLDOWN_H, as ChapterQuiz.delais_h: known without opening a quiz file
  modules: ModuleInfo[];
}

/** A learning path: its modules in the order they are studied, each prerequisite before what needs it. */
export interface ParcoursInfo {
  id: string;                 // 'quant'
  titre: string;              // 'Quant'
  groupe?: string;            // heading of the path in the list of « Moi » ('' or absent: none)
  publie?: boolean;           // false: not proposed on screen (absent, in a file of an older build: true)
  promesse?: string;          // one sentence, at the top of its page ('' or absent: none)
  acquis?: string[];          // what one can do at the end of it
  modules: string[];          // module ids
}

/** One room of a subject too large for one page: its shelves, and every course planned on them. */
export interface SalleInfo {
  id: string;                 // 'monde'
  domaine: Domain;
  titre: string;
  phrase: string;
  rayons: RayonInfo[];
}

export interface RayonInfo {
  id: string;                 // 'geographie': also the name of its picture (ui/salles)
  titre: string;
  question: string;           // the puzzle at its door
  utile: string;              // what it is good for
  cours: CoursPrevu[];
}

export interface CoursPrevu {
  niveau: 1 | 2 | 3;          // essential, deeper, master
  titre: string;
  sujet: string;
  module?: string;            // module id, once it has a sheet
}

export interface DomainInfo {
  id: Domain;
  label: string;              // French, e.g. 'Physique et espace'
}

export interface DepartmentInfo {
  id: string;                 // 'MATH', 'PHYS', ...
  label: string;              // French display label
  domain: Domain;
  order: number;
}

export interface ModuleInfo {
  id: string;                 // 'MATH-101' (never shown to the student)
  titre: string;
  departement: string;
  domain: Domain;
  phase: number;              // hundreds digit of the id
  niveau?: 'fondamental' | 'intermediaire' | 'avance';   // absent from a manifest kept from before December 2026
  heures: number;
  statut: 'fiche' | 'brouillon' | 'redige';
  optionnel: boolean;
  relu?: boolean;                     // false: checked by program only, nobody has read it again yet
  mois_debut: number;
  prerequis: string[];        // module ids
  objectifs: string[];
  chapitres: ChapterInfo[];   // empty for a 'fiche' module
  dessin?: string;            // fingerprint of figures/<first chapter>/_couverture.svg, when the module has its picture
}

export interface ChapterInfo {
  id: string;                 // 'MATH-101.C1'
  titre: string;
  duree_min: number;
  n_cards: number;            // 0 when the chapter has no lesson yet
  hand_written: boolean;      // true when cartes.md exists (false: automatic conversion)
  edition: number;            // edition of the cards: 0 converted, 1 hand-written, 2+ `edition = n` of cartes.toml
  has_quiz: boolean;
  n_exercices: number;
  notions: NotionInfo[];      // the lesson's notions and their review pools
  travaux?: WorkInfo[];       // cards to do outside the app, in order: listed without opening the chapter
  dessin?: string;            // fingerprint of figures/<id>/_dessin.svg, when the chapter has its picture
}

/** A card the student can put off: a personal work, or a spreadsheet file with its question. */
export interface WorkInfo {
  id: string;                 // card id
  kind: 'travail' | 'fichier';
  titre_md: string;
  titre_html?: string;
  duree_min?: number;         // travail
  criteres?: number;          // travail: how many criteria its checklist has
}

export interface NotionInfo {
  id: string;                 // 'MATH-101.C1:priorites' (never shown)
  titre: string;
  competence: string;
  pool: string[];             // item ids for reviews: K questions, checkpoints, exercises (never quiz, exam, diagnostic)
}

// ---------------------------------------------------------------- fichiers.json

/** Written by render-content.mjs, from the very bytes the app receives. By path in the content folder. */
export interface ContentFiles {
  version: string;            // hash of the lists below
  fichiers: Record<string, ContentFile>;      // chapters/ and figures/ only: an app already installed refuses the whole list for any other path
  classeurs?: Record<string, ContentFile>;    // the spreadsheet files; absent from an older list
  moteur?: PythonEngine;                      // Python, to write and run code; absent from an older list
}

/** Python for the browser (Pyodide, V2.md §5.2), written by scripts/python-engine.mjs: two files, cut into slices compressed one
 * by one, so a cut costs one slice. Their fingerprint is the one of the bytes once decompressed: the same whether or not
 * something on the way has already decompressed them. */
export interface PythonEngine {
  id: string;                 // '314.0.8-1': the folder of the slices
  python: string;             // '3.14.2'
  verrou: object;             // what Pyodide needs to know of its own version (pyodide-lock.json without the packages)
  octets: Record<string, number>;             // size of each file once put back together: 'pyodide.asm.wasm', 'python_stdlib.zip'
  fichiers: Record<string, ContentFile>;      // moteur/<id>/<file>.<nn>.bin, in order
  outils?: PythonTools;       // NumPy and pandas; absent from an older list
}

/** Packages for the programs that ask for them, in slices like Python: 'numpy.zip', 'pandas.zip' (app/scripts/python-outils.mjs). */
export type PythonTools = Pick<PythonEngine, 'octets' | 'fichiers'> & { id?: string };

export type ContentFile = [empreinte: string, octets: number, compresse: number];    // SHA-256 (16 hex digits), bytes, bytes in gzip

// ---------------------------------------------------------------- chapters/<id>.json

export interface ChapterContent {
  id: string;
  module_id: string;
  titre: string;
  domain: Domain;
  duree_min: number;
  edition: number;                    // same as ChapterInfo.edition: written in every card event
  objectifs_md: string[];
  objectifs_html?: string[];
  notions: Notion[];
  mission: Card | null;               // opening challenge, answered again at the end
  mission_retour_section: string | null;   // section id after which the mission comes back
  sections: Section[];
  reading: ReadingSection[];          // continuous text (lecon.md), for the reading mode
  questions: Record<string, Question>;     // the questions the cards ask (their value set), by item id
  references_md: string;
  references_html?: string;
}

// chapters/<id>.practice.json: loaded on demand (practice, reviews).
export interface ChapterPractice {
  id: string;
  questions: Record<string, Question>;     // card questions (K, checkpoints) and exercises, every value set
  variants: Record<string, string[]>;      // authored question id -> its item ids (value sets)
  exercices: string[];                // item ids, in order (first variant of each exercise)
}

// chapters/<id>.quiz.json: loaded by the quiz screen only. Draw rules of v1 (academy/engine/rules.py,
// assessment.draw_quiz_items): one item per chapter skill first, at most max_qcm choice questions, at
// least min_niveau2 items of level 2 or more.
export interface ChapterQuiz {
  id: string;
  duree_min: number;
  n_questions: number;
  seuil: number;              // QUIZ_PASS_PCT / 100 (0.8: 7 of 8)
  max_qcm: number;
  min_niveau2: number;
  delais_h: number[];         // QUIZ_COOLDOWN_H: wait after a first failure, after later consecutive ones
  competences: string[];      // the chapter's skills, in order
  pool: string[];             // item ids
  questions: Record<string, Question>;
}

export interface Notion {
  id: string;                 // 'MATH-101.C1:priorites' (never shown)
  titre: string;
  competence: string;
}

export interface Section {
  id: string;                 // 'S1'
  titre: string;
  cards: Card[];
}

export interface ReadingSection {
  id: string;
  titre: string;
  body_md: string;
  body_html?: string;
}

export type CardKind =
  | 'intro'          // « Dans ce chapitre » : objectives
  | 'explication'    // text, definition, propriete, methode, finance, resume (auto conversion)
  | 'question'       // a question card (checkpoint, twin question)
  | 'predire'        // answer before the explanation; apres_md shown after
  | 'manipuler'      // sliders to move to answer the question (manip); never counts for mastery
  | 'piege'          // trap: question + confidence, apres_md after
  | 'exemple'        // worked example revealed step by step; optional 'pourquoi' question (ref)
  | 'estompe'        // faded example: show_steps steps shown, then the student completes (ref)
  | 'demonstration'  // proof revealed step by step
  | 'serie'          // several parts at once (ref is a probleme); `sinon` card shown on error
  | 'classer'        // sort items (ref is a probleme of qcm parts)
  | 'memo'           // recall card that goes to the review queue
  | 'pont'           // bridge to another domain
  | 'python'         // code; with `sortie`, « Prédis la sortie » (graded by exact text)
  | 'recap'          // closing questions with new values (refs)
  | 'fichier'        // a spreadsheet file to download (fichier), checked by a typed answer (ref); can be put off
  | 'travail'        // personal work done outside the app, checked by the student (grille_md); never counts for mastery
  | 'mission';       // opening challenge (ref), not graded until it comes back

export interface Card {
  id: string;                 // `${chapterId}.${sectionId}.c${nn}`, stable across builds
  kind: CardKind;
  label: string;              // French tag shown on the card: 'DÉFINITION', 'PIÈGE', ...
  kp: string;                 // notion id ('' for a travail: it counts for none)
  titre_md?: string;
  titre_html?: string;
  body_md: string;
  body_html?: string;
  ref?: string | null;        // item id of the card's question
  refs?: string[];            // recap: several item ids
  confiance?: boolean;        // ask « Sûr / Hésitant / Au hasard » before checking
  apres_md?: string;          // shown once the card is answered
  apres_html?: string;
  steps?: Step[];             // exemple, estompe, demonstration
  show_steps?: number;        // estompe: how many steps are shown before the student's turn
  parts?: string[];           // estompe: the parts asked (the others are answered by the steps shown)
  why_after?: number;         // exemple: ask the `ref` question after this step (1-based)
  sinon?: string;             // serie: id of a card shown only when the serie has an error
  only_if_error?: boolean;    // true for a card reached only through `sinon`
  domaine?: Domain;           // pont / finance / python cards
  figure?: string | null;     // URL of a static SVG, relative to the content folder (dark theme: <name>.sombre.svg)
  figure_alt?: string;        // text alternative: the SVG's <title> and <desc>
  code?: string;              // python card
  sortie?: string | null;     // expected output of `code`
  self_check?: boolean;       // exemple without a machine answer: « J'avais trouvé / Pas trouvé »
  manip?: ManipSpec;          // manipuler: the figure and its sliders
  fichier?: CardFile;         // fichier: the file to download; travail: a model or the data of the work
  corrige?: CardFile;         // fichier: the finished file, offered once the question is closed
  duree_min?: number;         // travail: the time to give it, in minutes
  grille_md?: string[];       // travail: 3 to 6 criteria the student checks alone
  grille_html?: string[];
  source_block?: string;      // id or type of the lecon.md block it comes from (traceability)
}

/** A spreadsheet file of a chapter (academy/tools/sheets.py). */
export interface CardFile {
  nom: string;                // the name it is saved under: 'ventes-2025.csv'
  chemin: string;             // relative to the content folder, with the hash of its bytes in the name
  octets: number;
  type: 'csv' | 'xlsx';
}

// « manipuler » (V2.md §3.3, academy/tools/manip.py, manip_maths.py and manip_analyse.py). The figures share one shape:
// starting values, sliders, axis bounds. A quantity without a slider is fixed. fonction, loi and frequence have a `famille`.
export type ManipModel = 'position' | 'vecteurs' | 'acceleration' | 'pas_a_pas' | 'fonction' | 'loi' | 'frequence'
  | 'secante' | 'limite' | 'combinaison' | 'matrice';
export type ManipFamily = 'affine' | 'trinome' | 'exponentielle' | 'logarithme' | 'option' | 'cout' | 'binomiale' | 'finie'
  | 'piece' | 'de' | 'urne' | 'pari';

export interface ManipSlider {
  nom: string;                // the quantity it sets: 'v'
  min: number;
  max: number;
  pas: number;                // (max - min) is a whole number of steps, and so is (start - min); 0 with `crans`
  crans?: number[];           // every position, one by one, instead of a regular step: h = -1, -0.1, -0.01, 0.01, 0.1, 1
}

/** secante, limite: a function or a sequence written by the author. */
export interface ManipFormula {
  formule_md: string;         // '$f(x) = x^{2}$'
  formule_html?: string;
  calcul: string;             // its operations in postfix order: 'x 2 ^' (engine/manip/formule.ts)
  derivee?: string;           // secante: those of its derivative
}

/** fonction: the second curve, which never moves. */
export interface ManipCurve {
  famille: ManipFamily;
  valeurs: Record<string, number>;
  type?: 'call' | 'put';
}

/** loi finie, frequence: one outcome. */
export interface ManipIssue {
  nom?: string;               // frequence: 'pile', '6', 'rouge'
  valeur: number;
  proba: number;
  favorable?: boolean;        // frequence: counted by the figure
}

export interface ManipSpec {
  modele: ManipModel;
  famille?: ManipFamily;
  valeurs: Record<string, number>;    // starting value of every quantity, fixed or adjustable
  curseurs: ManipSlider[];            // in screen order, 1 to 4
  axes: Record<string, number>;       // t_max, and the bounds the author chose: x_min, x_max, v_min…
  unites: Record<string, string>;     // x, t, v, a ('' for none)
  masquer: string[];                  // values not written on screen, because the question asks for them
  lettre: string;                     // letter of the position: 'x', 'h'…
  noms: Record<string, string>;       // names of the two objects: a, b, of the axes: x, y, and of the value where the curve is 0: zero (may be missing)
  type?: 'call' | 'put';              // fonction, famille option
  echelle?: 'log';                    // fonction: the vertical axis is logarithmic
  trace?: 'complet';                  // fonction: the whole curve from the opening, even when x is a slider
  compare?: ManipCurve;               // fonction
  cote?: 'droite' | 'gauche' | 'egal';    // loi: P(X ≥ seuil), P(X ≤ seuil), P(X = seuil); limite: one side of the point
  issues?: ManipIssue[];              // loi finie, frequence
  sans?: string[];                    // values never written nor drawn (not met yet); 'formule': no expression of f
  experience?: string;                // frequence: the experiment repeated, in the author's words
  tirages?: string;                   // frequence: the draws, one character each (index of the outcome, base 12)
  fonction?: ManipFormula;            // secante, limite
  approximation?: boolean;            // secante: the affine approximation at a + h, and its error
  suite?: boolean;                    // limite: a sequence; axes n_min, n_max
  en?: number | 'inf';                // limite of a function: where
  bande?: 'ouverte';                  // limite: the edges of the band are out of it
  maillage?: boolean;                 // combinaison: the slanted grid of the points i·u + j·v
  inatteignable?: boolean;            // combinaison: aligned vectors, a target off their line
}

export interface Step {
  but: string;                // the goal of the step, short: 'Parenthèses'
  body_md: string;
  body_html?: string;
}

// ---------------------------------------------------------------- questions

export interface Choice {
  texte_md: string;
  texte_html?: string;
  correct: boolean;
  erreur: string | null;
  retour_md: string | null;
  retour_html?: string | null;
}

export interface Trap {
  reponse: string;
  erreur: string;
  tolerance?: string;         // type nombre: every rounding of the same error is recognised, not one spelling
  retour_md: string | null;
  retour_html?: string | null;
}

export interface QPart {
  id: string;                 // '' for an atomic question, 'a'..'z' inside a probleme
  type: Exclude<QuestionType, 'probleme'>;
  enonce_md: string;          // '' in an atomic question: its statement is the question's (no copy)
  enonce_html?: string;
  points: number;
  niveau: number;
  reponse: string | null;
  tolerance: string;
  unite: string | null;
  forme: string | null;
  variables: string[];
  acceptees: string[];
  strict: boolean;
  choix: Choice[];            // authored order; raw qcm answers are indexes in this order
  pieges: Trap[];
  solution_md: string;        // '' in an atomic question when it is the question's solution
  solution_html?: string;
  lab: string | null;         // code: a lab of the former version; null: the program is written here
  programme?: Programme | null;       // code without lab
  affiche?: string;           // texte, forme 'sortie': the program whose output is asked
}

/** A program to write (V2.md §4.1), given as it is to academy/lab/epreuve.py, which corrects it for the authors and for the app.
 * The wrong programs of the typical errors stay with the author: only what they give comes here. */
export interface Programme {
  depart: string;             // what the student starts from; ___ is a hole to fill
  corrige: string;
  limite_s: number;
  fichiers: Record<string, string>;                   // placed next to the program before each test
  interdit: { mot: string; message_md: string; message_html?: string }[];
  tests: TestCode[];
  pieges: { erreur: string; retour_md: string; retour_html?: string; donne: string[] }[];     // donne: one result by test
}

export interface TestCode {
  appel: string | null;       // an expression read after the program; null when `sortie`
  sortie: boolean;            // everything the program displays
  attendu: string;
  tolerance: string;
  avec: string | null;        // another starting value: a result copied by hand fails
  cache: boolean;             // not shown before « Vérifier »
  message_md: string;
  message_html?: string;
}

export interface Question {
  id: string;                 // item id: 'MATH-101.C2.E07', 'MATH-101.C2.E07/2'
  question_id: string;        // authored id
  jeu: number | null;
  usage: Usage;
  type: QuestionType;
  niveau: number;
  competences: string[];
  kp: string | null;          // notion, when known
  kp_repli?: string;          // quiz question without a notion of its own: the notion an error is sent to (never a success)
  points: number;
  enonce_md: string;          // shared context of a probleme; the statement otherwise
  enonce_html?: string;
  parts: QPart[];
  indices_md: string[];
  indices_html?: string[];
  solution_md: string;
  solution_html?: string;
  calculatrice: boolean | null;
}

// Raw answer of one part, as the Python grader takes it (academy/engine/model.py RawAnswer):
// typed text, or chosen option indexes in authored order.
export type RawAnswer = string | number[];
export type Answers = Record<string, RawAnswer | null>;   // by part id
