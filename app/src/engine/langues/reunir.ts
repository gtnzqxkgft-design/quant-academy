// Several weeks seen as one, for what crosses them: « Mes mots », « Oreille » and the words of the step « réviser »
// (docs/quant_academy/LANGUES.md). Pure. Nothing is copied or decoded: each sound stays in the bundle of its own week, and in
// the table gathered here only what it says is read (`debut` and `octets` belong to that bundle).

import type { Semaine, SemaineInfo } from '../../content/langues';

const uneFois = <T>(list: readonly T[], id: (one: T) => string): T[] => [...new Map(list.map((one) => [id(one), one])).values()];

const VIDE: Semaine = {
  id: '', langue: '', lang: '', titre: '', jours: [], mots: [], phrases: [], dialogues: [], paires: [], questions: {},
  sons: { chemin: '', type: 'audio/mp4', octets: 0, empreinte: '', table: {} },
};

/** The first week given wins where two say the same key; words and pairs come in the order of the course. */
export function reunir(weeks: readonly Semaine[]): Semaine {
  if (weeks.length === 1) return weeks[0]!;
  const first = weeks[0] ?? VIDE;
  const all = <T>(of: (week: Semaine) => readonly T[], id: (one: T) => string): T[] => uneFois(weeks.flatMap(of), id);
  return {
    ...first,
    jours: all((week) => week.jours, (one) => one.id).sort((a, b) => a.n - b.n),
    mots: all((week) => week.mots, (one) => one.cle).sort((a, b) => a.jour - b.jour),
    phrases: all((week) => week.phrases, (one) => one.cle),
    dialogues: all((week) => week.dialogues, (one) => one.cle),
    paires: all((week) => week.paires, (one) => one.id).sort((a, b) => a.jour - b.jour),
    ...(weeks.some((week) => week.prix) ? { prix: all((week) => week.prix ?? [], (one) => one.cle).sort((a, b) => a.jour - b.jour || a.valeur - b.valeur) } : {}),
    questions: Object.assign({}, ...weeks.map((week) => week.questions).reverse()) as Semaine['questions'],
    sons: { ...first.sons, table: Object.assign({}, ...weeks.map((week) => week.sons.table).reverse()) as Semaine['sons']['table'] },
  };
}

/** « de la semaine 2 », « des semaines 1 et 3 ». */
export function semainesDites(semaines: readonly SemaineInfo[]): string {
  const n = semaines.map((semaine) => semaine.id.replace(/^.*\.S/, ''));
  return n.length === 1 ? `de la semaine ${n[0]}` : `des semaines ${n.slice(0, -1).join(', ')} et ${n.at(-1)}`;
}
