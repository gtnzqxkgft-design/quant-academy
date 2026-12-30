// « Le carnet »: what a private teacher keeps of a student, computed from his own answers (docs/quant_academy/V2.md §5).
// - One line per notion with at least one wrong first try. The first try alone counts: the second one follows a nudge.
// - A line stays open until two right first tries in a row since the last error, one of them on a later day: being right
//   a minute after the correction proves nothing.
// - What comes back from one notion to another (the family of the recognised error) is said apart.
// Predictions and missions are left out: they are asked before the lesson, being wrong there is expected.
// Pure functions of the event log: nothing is stored, the notebook is the same on every device.

import type { Answers } from '../../content/types';
import type { QaEvent } from '../../store/db';
import { questionOf, pickVariant, type NotionMeta } from '../review/queue';
import { dayKey } from '../time/calendar';

export type Ou = 'lecon' | 'pratique' | 'revision' | 'quiz';

export interface Essai {
  ts: string;
  item: string;               // question answered (item id)
  juste: boolean;             // right at the first try, without a hint nor the solution
  sur: boolean;               // answered with « Sûr »
  raw: Answers | null;        // the wrong answer, when the log kept it
  tag: string | null;         // recognised error, 'signe:oublie'
  ou: Ou;
}

export interface Ligne {
  meta: NotionMeta;
  essais: Essai[];            // oldest first
  erreur: Essai;              // the last error (of the last ones, one whose answer was kept)
  fautes: number;
  etat: 'ouverte' | 'corrigee';
  suite: number;              // right first tries in a row since the last error
}

export interface Habitude { famille: string; fois: number; notions: number }

export interface Carnet { ouvertes: Ligne[]; corrigees: Ligne[]; habitudes: Habitude[] }

/** Right first tries in a row that close a line. */
export const SUITE = 2;
/** What comes back is looked for in the last thirty days, from three errors in two notions. */
const JOURS = 30;
const FOIS = 3;
/** Kinds of card that say nothing of what is known: asked before the lesson, or played with. */
const HORS = new Set(['predire', 'manipuler', 'python']);
/** Families too wide to help: « notion mal comprise » is what every line already says. */
const LARGES = new Set(['notion', 'methode', 'temps']);

const text = (value: unknown): string | null => (typeof value === 'string' && value !== '' ? value : null);
const answers = (value: unknown): Answers | null => (value !== null && typeof value === 'object' && !Array.isArray(value) ? value as Answers : null);

/** The first tries of an event, with their notion. */
function essaisOf(event: QaEvent): { kp: string; essai: Essai }[] {
  const p = event.payload;
  const base = { ts: event.ts, sur: p['confiance'] === 'sur', tag: text(p['error_tag']) };
  const kp = text(p['kp']);
  const item = text(p['question_id']);
  if (event.kind === 'card_answered' || event.kind === 'exercise_answered') {
    if (kp === null || item === null || p['essai'] !== 1 || p['auto_evaluation'] === true || p['retour_mission'] === true) return [];
    if (p['statut'] !== 'correct' && p['statut'] !== 'incorrect') return [];
    if (HORS.has(text(p['carte']) ?? '')) return [];
    const juste = p['statut'] === 'correct' && !(Number(p['indices']) > 0);
    // Right after a hint: neither an error nor a proof.
    if (!juste && p['statut'] === 'correct') return [];
    return [{ kp, essai: { ...base, item, juste, raw: juste ? null : answers(p['raw']), ou: event.kind === 'card_answered' ? 'lecon' : 'pratique' } }];
  }
  if (event.kind === 'review_answered') {
    if (kp === null || item === null) return [];
    const right = p['statut'] === 'correct' && Number(p['essais']) === 1;
    if (right && (Number(p['indices']) > 0 || p['solution'] === true)) return [];
    // Right at the second try: the answer kept is the right one, the wrong one is in `faux` (absent from older events).
    const raw = right ? null : p['statut'] === 'incorrect' ? answers(p['faux']) ?? answers(p['raw']) : answers(p['faux']);
    return [{ kp, essai: { ...base, item, juste: right, raw, ou: 'revision' } }];
  }
  if (event.kind === 'quiz_submitted' && Array.isArray(p['questions'])) {
    return (p['questions'] as Record<string, unknown>[]).flatMap((q) => {
      const [notion, id] = [text(q['kp']), text(q['id'])];
      if (notion === null || id === null || q['statut'] === 'vide') return [];
      const juste = q['statut'] === 'correct';
      // A fallback notion only receives errors (V2.md §4.4).
      if (juste && q['repli'] === true) return [];
      return [{ kp: notion, essai: { ts: event.ts, item: id, juste, sur: false, raw: juste ? null : answers(q['raw']), tag: null, ou: 'quiz' as const } }];
    });
  }
  return [];
}

function ligne(meta: NotionMeta, essais: Essai[]): Ligne | null {
  const fausses = essais.filter((e) => !e.juste);
  const last = fausses[fausses.length - 1];
  if (last === undefined) return null;
  const depuis = essais.slice(essais.lastIndexOf(last) + 1);
  const later = depuis.some((e) => dayKey(e.ts) > dayKey(last.ts));
  // The words of the teacher need the answer itself: without it, the error before is shown, if it is of the same week.
  const kept = last.raw !== null ? last
    : [...fausses].reverse().find((e) => e.raw !== null && new Date(last.ts).getTime() - new Date(e.ts).getTime() < 7 * 86_400_000) ?? last;
  return { meta, essais, erreur: kept, fautes: fausses.length, suite: depuis.length, etat: depuis.length >= SUITE && later ? 'corrigee' : 'ouverte' };
}

function habitudes(lines: readonly Ligne[], now: Date): Habitude[] {
  const since = now.getTime() - JOURS * 86_400_000;
  const seen = new Map<string, { fois: number; notions: Set<string> }>();
  for (const line of lines) {
    for (const e of line.essais) {
      const family = e.tag?.split(':', 1)[0];
      if (e.juste || !family || LARGES.has(family) || new Date(e.ts).getTime() < since) continue;
      const entry = seen.get(family) ?? { fois: 0, notions: new Set<string>() };
      entry.fois += 1;
      entry.notions.add(line.meta.id);
      seen.set(family, entry);
    }
  }
  return [...seen].map(([famille, e]) => ({ famille, fois: e.fois, notions: e.notions.size }))
    .filter((h) => h.fois >= FOIS && h.notions >= 2)
    .sort((a, b) => b.fois - a.fois || (a.famille < b.famille ? -1 : 1));
}

const lastError = (l: Ligne): string => l.essais.filter((e) => !e.juste).at(-1)!.ts;
/** Weight of a line: an error made with « Sûr » counts double, one older than a month half. */
const poids = (l: Ligne, now: Date): number => l.essais.reduce((sum, e) => sum
  + (e.juste ? 0 : (e.sur ? 2 : 1) * (now.getTime() - new Date(e.ts).getTime() > JOURS * 86_400_000 ? 0.5 : 1)), 0) - l.suite * 0.5;

export function carnetOf(events: readonly QaEvent[], catalog: ReadonlyMap<string, NotionMeta>, now: Date): Carnet {
  const byNotion = new Map<string, Essai[]>();
  for (const event of [...events].sort((a, b) => (a.ts < b.ts ? -1 : a.ts > b.ts ? 1 : 0))) {
    for (const { kp, essai } of essaisOf(event)) {
      if (!catalog.has(kp)) continue;
      const list = byNotion.get(kp);
      if (list) list.push(essai); else byNotion.set(kp, [essai]);
    }
  }
  const lines = [...byNotion].map(([kp, essais]) => ligne(catalog.get(kp)!, essais)).filter((l): l is Ligne => l !== null);
  return {
    ouvertes: lines.filter((l) => l.etat === 'ouverte')
      .sort((a, b) => poids(b, now) - poids(a, now) || (lastError(a) < lastError(b) ? 1 : -1)),
    corrigees: lines.filter((l) => l.etat === 'corrigee').sort((a, b) => (a.essais.at(-1)!.ts < b.essais.at(-1)!.ts ? 1 : -1)),
    habitudes: habitudes(lines, now),
  };
}

/** The questions asked again on a line: first the missed one with other values, when it has some, then two others. */
export function questionsOf(line: Ligne, available: (item: string) => boolean, lastSeen: (item: string) => string | null, seed: string,
  count = 3): string[] {
  const pool = line.meta.pool.filter(available);
  const missed = questionOf(line.erreur.item);
  const out: string[] = [];
  const twins = pool.filter((item) => questionOf(item) === missed && item !== line.erreur.item);
  const first = pickVariant(twins, lastSeen, seed);
  if (first !== null) out.push(first);
  while (out.length < count) {
    const asked = new Set(out.map(questionOf));
    const left = pool.filter((item) => !out.includes(item));
    const others = left.filter((item) => !asked.has(questionOf(item)));
    const next = pickVariant(others.length > 0 ? others : left, lastSeen, `${seed}|${out.length}`);
    if (next === null) break;
    out.push(next);
  }
  return out;
}
