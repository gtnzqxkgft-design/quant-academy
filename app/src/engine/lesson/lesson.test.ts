// The path through a chapter (plan.ts) and the error path of a card (attempt.ts).

import { createElement } from 'react';
import { renderToString } from 'react-dom/server';
import { describe, expect, it } from 'vitest';
import type { Card, ChapterContent, QPart, Question } from '../../content/types';
import { HYPERCORRECTION, checkAnswers, compareOutput, keyLines, normalizeOutput, nudge } from './attempt';
import { buildSlots, notionTitle, openingSlot, serieOf, slotAfter } from './plan';
import { displayOrder, grade, startOrder } from '../grading';
import { moved } from '../../ui/OrderList';
import { KeyLines } from '../../screens/lesson/KeyLines';
import { Correction, type Graded } from '../../screens/work/Paper';

const C = 'MATH-101.C1';

function card(id: string, extra: Partial<Card> = {}): Card {
  return { id: `${C}.${id}`, kind: 'explication', label: 'EXPLICATION', kp: `${C}:S1`, body_md: '', ...extra };
}

function chapter(extra: Partial<ChapterContent> = {}): ChapterContent {
  return {
    id: C, module_id: 'MATH-101', titre: 'Nombres', domain: 'maths', duree_min: 60, objectifs_md: [], notions: [],
    mission: null, mission_retour_section: null,
    sections: [
      { id: 'S1', titre: 'Priorités', cards: [card('S1.c01'), card('S1.c02', { kind: 'serie', sinon: `${C}.S1.c03` }),
        card('S1.c03', { only_if_error: true })] },
      { id: 'S2', titre: 'Fractions', cards: [card('S2.c01')] },
    ],
    reading: [], questions: {}, variants: {}, exercices: [], quiz: null, references_md: '',
    ...extra,
  } as ChapterContent;
}

function part(extra: Partial<QPart>): QPart {
  return {
    id: '', type: 'nombre', enonce_md: '', points: 1, niveau: 1, reponse: '-10', tolerance: '0', unite: null, forme: null,
    variables: ['x'], acceptees: [], strict: false, choix: [], pieges: [], solution_md: '', lab: null, ...extra,
  };
}

function q(parts: QPart[], extra: Partial<Question> = {}): Question {
  return {
    id: `${C}.K01`, question_id: `${C}.K01`, jeu: null, usage: 'carte', type: parts.length > 1 ? 'probleme' : parts[0]!.type,
    niveau: 1, competences: [], kp: null, points: 1, enonce_md: '', parts, indices_md: [], solution_md: '',
    calculatrice: null, ...extra,
  } as Question;
}

describe('buildSlots', () => {
  it('puts a summary between sections and the chapter end last', () => {
    const slots = buildSlots(chapter());
    expect(slots.map((s) => s.kind)).toEqual(['card', 'card', 'card', 'section_end', 'card', 'chapter_end']);
    expect(slots[3]!.key).toBe(`${C}#fin-S1`);
    expect(slots[4]).toMatchObject({ section: 1, index: 0 });
  });

  it('opens with the mission and brings it back after its section', () => {
    const mission = card('S1.c00', { kind: 'mission', label: 'MISSION' });
    const slots = buildSlots(chapter({ mission, mission_retour_section: 'S2' }));
    expect(slots.map((s) => s.kind)).toEqual(['mission', 'card', 'card', 'card', 'section_end', 'card', 'mission_return', 'chapter_end']);
    expect(slots[6]!.card).toBe(mission);
  });

  it('goes on after a section known: its mission first, else the next section, else the end', () => {
    const mission = card('S1.c00', { kind: 'mission', label: 'MISSION' });
    const kind = (slots: ReturnType<typeof buildSlots>, s: number) => slots[slotAfter(slots, s)]!.key;
    const plain = buildSlots(chapter());
    expect([kind(plain, 0), kind(plain, 1)]).toEqual([`${C}.S2.c01`, `${C}#fin`]);
    const back = buildSlots(chapter({ mission, mission_retour_section: 'S1' }));
    expect([kind(back, 0), kind(back, 1)]).toEqual([`${C}#retour`, `${C}#fin`]);
  });

  it('never opens on the first card of a section passed by its test', () => {
    const slots = buildSlots(chapter());
    const passed = (...ids: string[]) => (id: string) => ids.includes(id);
    const first = ['S1.c01', 'S1.c02', 'S1.c03'].map((id) => `${C}.${id}`);
    expect(openingSlot(slots, 0, passed())).toBe(0);
    expect(openingSlot(slots, 0, passed(...first.slice(0, 2)))).toBe(0);      // a card of it was answered
    expect(slots[openingSlot(slots, 0, passed(...first))]!.key).toBe(`${C}.S2.c01`);
    expect(slots[openingSlot(slots, 0, passed(...first, `${C}.S2.c01`))]!.kind).toBe('chapter_end');
    expect(openingSlot(slots, 1, passed(...first))).toBe(1);                   // a place chosen inside it is kept
  });

  it('finds the series of a card reached only after an error, and the notion titles', () => {
    const ch = chapter({ notions: [{ id: `${C}:priorites`, titre: 'Priorités opératoires', competence: '' }] });
    expect(serieOf(ch, `${C}.S1.c03`)?.id).toBe(`${C}.S1.c02`);
    expect(serieOf(ch, `${C}.S1.c01`)).toBeNull();
    expect(notionTitle(ch, `${C}:priorites`)).toBe('Priorités opératoires');
    expect(notionTitle(ch, `${C}:S2`)).toBe('Fractions');
  });
});

describe('checkAnswers and nudge', () => {
  const trapRetour = '<p>Le carré ne porte que sur 2.</p>';
  const question = q([part({ pieges: [{ reponse: '-2', erreur: 'priorite:carre_signe', retour_md: 'Le carré ne porte que sur 2.', retour_html: trapRetour }] })],
    { indices_html: ['<p>Commence par la parenthèse.</p>'] });

  it('counts a right and a wrong answer, never an unreadable one', () => {
    expect(checkAnswers(question, { '': '-10' })).toMatchObject({ counted: true, verdict: 'correct' });
    expect(checkAnswers(question, { '': '7' })).toMatchObject({ counted: true, verdict: 'incorrect' });
    const unreadable = checkAnswers(question, { '': '3 +* (' });
    expect(unreadable.counted).toBe(false);
    expect(checkAnswers(question, { '': '' }).counted).toBe(false);
  });

  it('answers a recognised error with its feedback, else with the first hint', () => {
    const trap = checkAnswers(question, { '': '-2' });
    expect(trap.counted && trap.verdict).toBe('incorrect');
    expect(nudge(question, trap.result, { '': '-2' }).html).toBe(trapRetour);
    const other = checkAnswers(question, { '': '7' });
    expect(nudge(question, other.result, { '': '7' })).toMatchObject({ html: '<p>Commence par la parenthèse.</p>', hint: 0 });
    const bare = q([part({})]);
    const plain = checkAnswers(bare, { '': '7' });
    expect(nudge(bare, plain.result, { '': '7' }).text).toBe('Reprends le calcul étape par étape, puis réessaie.');
  });

  it('uses the feedback of a wrong choice', () => {
    const choices = q([part({ type: 'qcm', reponse: null, choix: [
      { texte_md: '13', correct: false, erreur: 'priorite:gauche_droite', retour_md: 'La multiplication passe avant.', retour_html: '<p>La multiplication passe avant.</p>' },
      { texte_md: '11', texte_html: '11', correct: true, erreur: null, retour_md: null },
    ] })]);
    const wrong = checkAnswers(choices, { '': [0] });
    expect(wrong.counted && wrong.verdict).toBe('incorrect');
    expect(nudge(choices, wrong.result, { '': [0] }).html).toBe('<p>La multiplication passe avant.</p>');
    expect(keyLines(choices)).toEqual([{ label: '', html: '11', math: null }]);
  });

  it('shows one accepted form of a text answer, not the whole list', () => {
    const text = q([part({ type: 'texte', reponse: 'interpréteur', acceptees: ['interpréteur', "l'interpréteur", 'un interpréteur'] })]);
    expect(keyLines(text)).toEqual([{ label: '', html: null, math: null, text: 'interpréteur' }]);
  });

  it('shows an answer in words as it is typed: the dollars of a spreadsheet are not maths', () => {
    const cell = q([part({ type: 'texte', reponse: '$F$1', acceptees: ['$F$1', '=$F$1'], strict: true })], { points: 1 });
    expect(keyLines(cell)[0]).toMatchObject({ math: null, text: '$F$1' });
    const key = renderToString(createElement(KeyLines, { keys: keyLines(cell) }));
    expect(key.replace(/<[^>]*>/g, '')).toBe('Réponse attendue\u202f:$F$1');
    const graded = { question: cell, answers: { '': '=$A6*D$1' }, result: { id: 'x', statut: 'incorrect', awarded: 0, points: 1, raw: {}, kp: null } } as unknown as Graded;
    const correction = renderToString(createElement(Correction, { graded, index: 0 })).replace(/<!-- -->|<[^>]*>/g, '');
    expect(correction).toContain('=$A6*D$1');
    expect(correction).toContain('$F$1');
  });

  it('says the unit of a number in words, also with a tolerance', () => {
    const euros = q([part({ type: 'nombre', reponse: '50', unite: 'EUR', tolerance: '0.005' })]);
    expect(keyLines(euros)[0]!.math).toBe('$50$ euros (à $0{,}005$ près)');
    const millions = q([part({ type: 'nombre', reponse: '12', unite: 'M EUR', tolerance: '' })]);
    expect(keyLines(millions)[0]!.math).toBe("$12$ millions d'euros");
  });

  it('writes the hypercorrection sentence without exclamation mark', () => {
    expect(HYPERCORRECTION).not.toMatch(/!/);
  });
});

describe('a typed answer right but for a detail', () => {
  const ask = (forme: 'sortie' | null, key: string, affiche = '') => (given: string) => {
    const part = { id: '', type: 'texte', enonce_md: '', enonce_html: '', points: 1, niveau: 1, reponse: null, tolerance: '0', unite: null, forme, variables: ['x'],
      acceptees: [key], strict: true, choix: [], pieges: [], solution_md: '', solution_html: '', lab: null, affiche };
    const question = { id: 'X', question_id: 'X', type: 'texte', parts: [part], indices_html: ['<p>Un indice.</p>'], indices_md: ['Un indice.'], solution_md: '', solution_html: '' } as unknown as Question;
    const outcome = checkAnswers(question, { '': given });
    if (!outcome.counted || outcome.verdict === 'correct') return null;
    const said = nudge(question, outcome.result, { '': given });
    return said.text ?? said.html;
  };

  it('says which one before any hint: spaces, a capital, quotation marks', () => {
    const command = ask(null, 'python --version');
    expect(command('python --version')).toBeNull();
    expect(command('Python --version')).toContain('majuscule');
    expect(command('python  --version')).toContain('espaces');
    expect(command('"python --version"')).toContain('guillemets');
    expect(command('python')).toBe('<p>Un indice.</p>');
  });

  it('of an output: the program copied, everything on one line, and what to look at when no name is there', () => {
    const output = ask('sortie', 'Loyer\n3 * 4', 'print("Loyer")\nprint("3 * 4")');
    expect(output('loyer\n3 * 4')).toContain('majuscule');
    expect(output('Loyer\n3*4')).toContain('espaces');
    expect(output('"Loyer"\n"3 * 4"')).toContain('guillemets');
    expect(output('Loyer 3 * 4')).toContain('à la ligne');
    expect(output('print("Loyer")\nprint("3 * 4")')).toContain('pas la ligne du programme');
  });
});

describe('compareOutput (« Prédis la sortie »)', () => {
  it('compares the exact text after normalising line endings and trailing spaces', () => {
    expect(normalizeOutput('-16\r\n')).toBe('-16');
    expect(compareOutput('-16  \n', '-16\n').ok).toBe(true);
    expect(compareOutput('16', '-16').ok).toBe(false);
    expect(compareOutput('1\r\n2', '1\n2\n').ok).toBe(true);
    expect(compareOutput('1\n3', '1\n2').nudge).toBe('La ligne 2 ne correspond pas à ce qu\'affiche Python.');
    expect(compareOutput('1', '1\n2').nudge).toMatch(/^Python affiche 2 lignes/);
  });
});

describe('elements to put in order', () => {
  const order = q([part({ type: 'ordre', choix: ['Commande', 'Livraison', 'Facture', 'Paiement'].map((texte_md, index) => ({ index, texte_md, correct: false })) as unknown as QPart['choix'],
    pieges: [{ reponse: '3 avant 2', erreur: 'conception:facture', retour_md: 'On facture ce qui est livré.' }] as unknown as QPart['pieges'] })],
  { indices_md: ['Qui attend qui ?'], indices_html: ['Qui attend qui ?'] });

  it('is shown in a stable order, never the right one', () => {
    for (const n of [4, 5, 6]) for (let k = 0; k < 400; k += 1) {
      const shown = startOrder(n, `MATH-101.C1.K${k}/0`);
      expect([...shown].sort()).toEqual(Array.from({ length: n }, (_, i) => i));
      expect(shown.every((element, place) => element === place)).toBe(false);
      expect(startOrder(n, `MATH-101.C1.K${k}/0`)).toEqual(shown);
    }
    expect(displayOrder(order.parts[0]!, order.id)).toEqual(startOrder(4, order.id));
  });

  it('moves one element, and the others make room', () => {
    expect(moved([2, 0, 3, 1], 0, 2)).toEqual([0, 3, 2, 1]);
    expect(moved([2, 0, 3, 1], 3, 0)).toEqual([1, 2, 0, 3]);
    expect(moved([2, 0, 3, 1], 0, -1)).toEqual([2, 0, 3, 1]);
    expect(moved([2, 0, 3, 1], 3, 4)).toEqual([2, 0, 3, 1]);
  });

  it('is right in one order only; a trap speaks first, then the places', () => {
    const say = (raw: number[]) => grade(order, { '': raw });
    expect(say([0, 1, 2, 3]).status).toBe('correct');
    expect(say([0, 2, 1, 3]).parts[0]).toMatchObject({ status: 'incorrect', error_tag: 'conception:facture', feedback: 'On facture ce qui est livré.' });
    expect(say([3, 0, 1, 2]).parts[0]!.feedback).toBe('Aucun élément n\'est encore à sa place.');
    expect(say([0, 1, 3, 2]).parts[0]!.feedback).toBe('2 éléments sur 4 sont à leur place.');
    expect(say([0, 0, 1, 2]).status).toBe('invalide');
    // First mistake: the places, then the hint; the right order is shown once the question is closed.
    const first = nudge(order, say([0, 1, 3, 2]), { '': [0, 1, 3, 2] });
    expect([first.prefix, first.html]).toEqual(['2 éléments sur 4 sont à leur place. ', 'Qui attend qui ?']);
    expect(keyLines(order)[0]!.items).toEqual(['Commande', 'Livraison', 'Facture', 'Paiement']);
  });
});
