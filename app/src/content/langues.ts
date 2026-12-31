// Types of the language files: langues/index.json, langues/<code>/S<n>.json and the bundle of sounds of each week
// (academy/tools/langues.py, docs/quant_academy/LANGUES.md). tests/academy/test_langues.py checks real files against them.
//
// Order of the screens: the sound first, then the answer, then the text. Nothing in Chinese is shown before the first
// answer: `apres_*`, the characters and the pinyin come after it.
//
// Keys: 'zh.m.谢谢' word · 'zh.p001' sentence · 'zh.d01' dialogue of day 1 · 'zh.d01.2' its second line · 'zh.f01.我叫' piece
// of a sentence · 'zh.r05.拜拜' form to recognise, never to say · 'zh.s.ma1' syllable · 'zh.o.mai3-mai4.1' first sound of a pair.
// Ids: 'zh.S1' week · 'zh.J1' day · 'zh.J1.e2' step · 'zh.J1.c03' card · 'zh.S1.K01' question.

import type { Choice, ContentFile, ContentFiles, QPart, Question } from './types';

export const INDEX_LANGUES = 'langues/index.json';
export const LANGUES_PATH = /^langues\/(?:index|[a-z]{2}\/S[0-9]+)\.json$/;
export const SONS_PATH = /^sons\/[a-z]{2}\/S[0-9]+\.[0-9a-f]{8}\.bin$/;

/** fichiers.json with its two new keys, absent while no language is published. An app that does not know them ignores them. */
export interface FichiersLangues extends ContentFiles {
  langues?: Record<string, ContentFile>;      // LANGUES_PATH
  sons?: Record<string, ContentFile>;         // SONS_PATH: the hash is in the name, a corrected sound has a new address
}

// ---------------------------------------------------------------- langues/index.json

export interface IndexLangues {
  id: 'langues';
  langues: LangueInfo[];
  a_venir?: LangueAVenir[];   // their place in the app, before their course is written (fiche.toml)
}

export interface LangueAVenir {
  code: string;               // 'en'
  rang: number;
  titre: string;              // 'Anglais'
  nom: string;                // 'English', the language in its own words
  lang: string;
  sens: Sens;
  signe: string;              // one or two letters, for its cover
  depart: Depart;
  but: string;
  ecriture: string;
  etapes: EtapePrevue[];
  modules: string[];          // courses already written that help: 'PRO-101'
  dessin?: string;            // its cover, whole (SVG)
}

export type Sens = 'ltr' | 'rtl';
export type Depart = 'reprendre' | 'commencer';

export interface EtapePrevue {
  titre: string;
  contenu: string;
}

export interface LangueInfo {
  code: string;               // 'zh'
  titre: string;              // 'Chinois'
  lang: string;               // 'zh-Hans', for the lang attribute of every Chinese text put on screen by the app
  voix: Voix;
  cases: Case[];              // blanks the student fills once, on his device
  semaines: SemaineInfo[];
  sources: SourceLangue[];    // « Sources et licences »
  dessin?: string;            // its cover, whole (SVG)
  fiche?: LangueAVenir;       // what is written is a sample: the rest of the course is still a plan
}

export interface Voix {
  A: Nom;
  B: Nom;                     // B is the student's role
}

export interface Nom {
  chinois: string;
  pinyin: string;
}

/** « Ton pays », « Motif du séjour ». The first choice is the one of the sentences and of their sounds. */
export interface Case {
  id: string;
  titre: string;
  choix: CaseChoix[];
}

export interface CaseChoix {
  id: string;
  chinois: string;
  pinyin: string;
  fr_md: string;
  fr_html?: string;
}

export interface SemaineInfo {
  id: string;
  titre: string;
  chemin: string;             // 'langues/zh/S1.json'
  jours: JourInfo[];
  sons: SonsInfo;
  dessin?: string;            // its cover, whole (SVG)
}

export interface JourInfo {
  id: string;
  n: number;                  // 1 to 40: day of the course, not a date
  titre: string;
  duree_min: number;
  court_min: number;          // « Jour court »
  mots: number;
  phrases: number;
}

export interface SonsInfo {
  chemin: string;
  octets: number;
  nombre: number;
}

export interface SourceLangue {
  id: string;
  titre: string;
  auteurs: string;
  licence: string;
  licence_url: string | null;               // its text
  url: string | null;
  usage_md: string;
  usage_html?: string;
}

// ---------------------------------------------------------------- langues/<code>/S<n>.json

export interface Semaine {
  id: string;
  langue: string;
  lang: string;
  titre: string;
  jours: Jour[];
  mots: Mot[];                // of these days, in the order they are learned
  phrases: Phrase[];
  dialogues: Dialogue[];
  paires: Paire[];
  prix?: Prix[];              // absent from a week without prices
  questions: Record<string, LangQuestion>;
  sons: PaquetSons;
}

export interface Jour {
  id: string;
  n: number;
  titre: string;
  duree_min: number;
  court_min: number;
  etapes: Etape[];
  mots: string[];
  phrases: string[];
  dialogue: string | null;
  paires: string[];
}

export type Moment = 'seance' | 'matin' | 'midi' | 'soir';
export type EtapeNom = 'reviser' | 'ecouter' | 'repeter' | 'essayer' | 'comprendre' | 'parler' | 'personne' | 'depart';

export interface Etape {
  id: string;
  moment: Moment;
  etape: EtapeNom;
  titre: string;
  duree_min: number;
  court_min: number;          // 0: left out of a « Jour court »
  cartes: CarteLangue[];      // [] for 'reviser': the queue of the app
}

// ---- cards

export type CarteLangue =
  | CarteTexte
  | CarteEcouter
  | CartePredire
  | CarteRepeter
  | CarteDialogue
  | CarteDire
  | CarteRecap;

export interface CarteBase {
  id: string;
  label: string;              // 'ÉCOUTE'
  titre_md?: string;
  titre_html?: string;
  body_md: string;            // the instruction; '' when the title says it all
  body_html?: string;
}

export interface CarteTexte extends CarteBase {
  kind: 'carte';
  elements?: string[];        // words, sentences, pieces, forms, syllables: each with its sound
}

/** Either one question with its sounds (`ref`), or a run of short listenings (`serie`). */
export interface CarteEcouter extends CarteBase {
  kind: 'ecouter';
  ref?: string;
  serie?: Serie;
  apres_md?: string;          // always there with `ref`
  apres_html?: string;
}

export interface CartePredire extends CarteBase {
  kind: 'predire';
  ref: string;
  apres_md: string;
  apres_html?: string;
}

export interface CarteRepeter extends CarteBase {
  kind: 'repeter';
  elements: string[];
  fois: number;
}

export interface CarteDialogue extends CarteBase {
  kind: 'dialogue';
  dialogue: string;
  passes: Passe[];            // one after the other
}

/** `phrases`, or `dialogue` with the role to say, or neither: free speech (`minutes`). */
export interface CarteDire extends CarteBase {
  kind: 'dire';
  phrases?: string[];
  dialogue?: string;
  role?: Role;
  prises: number;
  minutes?: number;
  grille_md: string[];        // what the student ticks when he listens to himself: never a mark
  grille_html?: string[];
}

export interface CarteRecap extends CarteBase {
  kind: 'recap';
  refs: string[];
}

export type Role = 'A' | 'B';

/** 'ecoute': no text · 'replique': line by line, repeating · 'A' or 'B': the student says this role, the app the other one ·
 * 'ensemble': with the voice · 'seul': no sound. */
export type PasseMode = 'ecoute' | 'replique' | 'A' | 'B' | 'ensemble' | 'seul';

export interface Passe {
  mode: PasseMode;
  fois: number;
}

export type Serie = SeriePaires | SerieTons | SeriePrix;

/** A sound of one of the pairs, two answers: the `etiquette` of each side. */
export interface SeriePaires {
  type: 'paires';
  paires: string[];           // Paire.id
  ecoutes: number;            // how many sounds in all
}

/** A sound, one answer by tone present. */
export interface SerieTons {
  type: 'tons';
  tons: TonSon[];
  ecoutes: number;
}

/** A price heard, typed in figures. Drawn from `prix`, none twice before all of them went by. */
export interface SeriePrix {
  type: 'prix';
  prix: number[];             // Prix.valeur
  ecoutes: number;
}

export interface TonSon {
  son: string;
  ton: number;                // 1 to 4
  etiquette: string;          // 'Elle monte'
}

// ---- words, sentences, dialogues, pairs

export interface Mot {
  cle: string;
  jour: number;
  chinois: string;
  pinyin: string;
  fr_md: string;
  fr_html?: string;
  sens: number;               // 1: to understand only · 2: to say as well
  son: string;
  son_de: 'mot' | 'phrase';   // 'phrase': no recording of the word alone, the sound is a sentence that holds it
  a_eviter: string[];         // words whose meaning is too close: never offered as a wrong answer next to this one
  dessin?: string;            // its picture, whole (SVG), when one says it without hesitation
}

export interface Phrase {
  cle: string;
  jour: number;
  role: 'dire' | 'entendre';
  attestee: boolean;          // found as such in a corpus written by native speakers
  chinois: string;            // '……' is the first name when `prenom` is true
  pinyin: string;             // '…' there: add a full stop after the name when a space or the end follows
  fr_md: string;              // same rule as the pinyin
  fr_html?: string;
  prenom: boolean;
  relue_le: string | null;    // null: « Pas encore relue par une personne de langue chinoise »
  son: string;                // the model: it always says the name of the voice and the first choice of each case
  variantes?: Variante[];
}

/** The sentence for other choices of its cases: take the one whose `choix` are all the student's, else the sentence itself.
 * Nobody reviewed it: on screen it is « Pas encore relue », whatever the `relue_le` of the sentence. */
export interface Variante {
  choix: Record<string, string>;              // Case.id -> CaseChoix.id, for every case of the sentence
  chinois: string;
  pinyin: string;
  fr_md: string;
  fr_html?: string;
  son: string | null;         // null: play the sentence's own sound, the text alone changes
}

export interface Dialogue {
  cle: string;
  jour: number;
  genre: 'dialogue' | 'scene';
  titre: string;
  repliques: Replique[];
}

export interface Replique {
  cle: string;
  role: Role;
  chinois: string;            // role A already says its name; `prenom` as in Phrase
  pinyin: string;
  fr_md: string;
  fr_html?: string;
  prenom: boolean;
  relue_le: string | null;
  son: string;                // may be the sound of another line or sentence that says the same thing
  variantes?: Variante[];
}

export interface Paire {
  id: string;                 // 'mai3-mai4'
  contraste: 'tons' | 'souffle' | 'autre';
  jour: number;
  cotes: Cote[];              // two
}

export interface Cote {
  chinois: string;
  pinyin: string;
  etiquette: string;          // the answer on the button: 'Elle tombe', 'p, avec souffle'
  son: string;
  fr_md?: string;
  fr_html?: string;
}

export interface Prix {
  cle: string;                // 'zh.prix.35'
  jour: number;               // the day it first appears
  valeur: number;             // 1 to 9999
  chinois: string;
  pinyin: string;
  sons: string[];             // one, or two voices
}

// ---- questions: the ones of the courses, with sounds

export interface LangQuestion extends Question {
  parts: LangPart[];
  sons: string[];             // 0 to 2 sounds, played before the answer
}

export interface LangPart extends QPart {
  choix: LangChoice[];
}

export interface LangChoice extends Choice {
  son?: string;               // texte_md is then 'Son 2' in the order shown (displayOrder), or a text of the author
}

// ---------------------------------------------------------------- sons/<code>/S<n>.<hash>.bin

/** The .m4a of a week, end to end: `new Blob([bytes.subarray(debut, debut + octets)], { type })` is a whole sound. */
export interface PaquetSons {
  chemin: string;
  type: 'audio/mp4';
  octets: number;
  empreinte: string;          // SHA-256, 16 hex digits: the one of fichiers.json
  table: Record<string, Son>;
}

export interface Son {
  debut: number;
  octets: number;
  duree_ms: number;
  genre: SonGenre;
  chinois: string;            // what it says, names included
  pinyin: string;
  fr_md?: string;
  fr_html?: string;
  voix: 'reelle' | 'synthese';                // 'synthese' is said on screen: « Voix de synthèse »
  auteur: string;
  source: string;             // SourceLangue.id
  relu_le: string | null;     // date a native speaker listened to it
}

export type SonGenre = 'mot' | 'phrase' | 'replique' | 'fragment' | 'forme' | 'syllabe' | 'paire' | 'prix';
