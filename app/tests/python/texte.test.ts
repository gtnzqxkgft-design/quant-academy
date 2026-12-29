// What the editor does to the text of a program (src/python/texte.ts), and what the app says without Python (src/python/erreurs.ts).

import { describe, expect, it } from 'vitest';
import type { Programme } from '../../src/content/types';
import { lignes } from '../../src/python/dire';
import { arretDit, enFrancais, plain, verdictDit, virgule } from '../../src/python/erreurs';
import type { ResultatTest, Verdict } from '../../src/python/python';
import { decale, hasBlock, noms, propres, retrait } from '../../src/python/texte';

const read = (text: string): string => text.replace(/\u202f/g, ' ');

describe('le texte tapé', () => {
  it('puts back the signs of Python that a phone replaces', () => {
    expect(propres('print(“oui”)')).toBe('print("oui")');
    expect(propres('x = ‘a’')).toBe("x = 'a'");
    expect(propres('gain = vente – achat')).toBe('gain = vente - achat');
    expect(propres('x\u00a0=\u202f1')).toBe('x = 1');
    expect(propres('print(« oui »)')).toBe('print(" oui ")');
  });

  it('leaves alone what belongs to a text, and a program already right', () => {
    expect(propres('print("Il dit « oui »")')).toBe('print("Il dit « oui »")');
    expect(propres('# un « commentaire »')).toBe('# un « commentaire »');
    const program = 'def f(x):\n    return "é" + str(x)  # -\n';
    expect(propres(program)).toBe(program);
  });

  it('knows a program with a block from a list of sums', () => {
    expect(hasBlock('for d in l:\n    print(d)')).toBe(true);
    expect(hasBlock('if x > 2:  # assez')).toBe(true);
    expect(hasBlock('reste = 3\nprint(f"Reste : {reste} €")\nprint("Total :")')).toBe(false);
  });

  it('gives the next line its place', () => {
    expect(retrait('for x in l:')).toBe('    ');
    expect(retrait('def f():\n    if x:  # si')).toBe('        ');
    expect(retrait('def f():\n    y = 1')).toBe('    ');
    expect(retrait('def f():\n    return 1')).toBe('');
    expect(retrait('    for x in l:\n        break')).toBe('    ');
    expect(retrait('x = 1')).toBe('');
    expect(retrait('')).toBe('');
  });

  it('moves one line, or several, by one step', () => {
    const text = 'a\nb\n  c';
    const right = decale(text, 0, 3, true)!;
    expect(text.slice(0, right.de) + right.texte + text.slice(right.a)).toBe('    a\n    b\n  c');
    expect(right.choix).toEqual([4, 11]);
    const left = decale(text, 6, 6, false)!;
    expect(text.slice(0, left.de) + left.texte + text.slice(left.a)).toBe('a\nb\nc');
    expect(decale(text, 0, 0, false)).toBeNull();                       // already at the edge
  });

  it('offers the names of the program, six at most, and nothing of a text or a comment', () => {
    const source = 'prix_achat = 1  # secret\nprint("bonjour")\npri';
    expect(noms(source, source.length)).toEqual({ debut: 'pri', liste: ['print', 'prix_achat'] });
    expect(noms(source, source.length).liste).not.toContain('secret');
    const blank = 'def total(depenses):\n    somme = ___\n';
    expect(noms(blank, blank.indexOf('___') + 3)).toEqual({ debut: '', liste: ['somme', 'depenses', 'total'] });          // a blank is no name
    expect(noms('aa bb cc dd ee ff gg ', 21).liste).toHaveLength(6);
  });
});

const programme = {
  depart: '', corrige: '', limite_s: 5, fichiers: {}, interdit: [{ mot: 'sum', message_md: 'Sans `sum`.', message_html: 'Sans <code>sum</code>.' }],
  tests: [
    { appel: 'f(2)', sortie: false, attendu: '4', tolerance: '0', avec: null, cache: false, message_md: 'Et 2 ?', message_html: 'Et 2 ?' },
    { appel: null, sortie: true, attendu: '1\n2', tolerance: '0', avec: 'x = 3', cache: true, message_md: 'Et 3 ?', message_html: 'Et 3 ?' },
  ],
  pieges: [{ erreur: 'notion:a', retour_md: 'Un piège ?', retour_html: 'Un piège ?', donne: ['2', '1'] }],
} as unknown as Programme;
const result = (more: Partial<ResultatTest>): ResultatTest => ({ ok: false, donne: null, erreur: null, arret: null, absent: null, ...more }) as ResultatTest;
const wrong = (rate: number, one: Partial<ResultatTest>, piege: number | null = null): Verdict => ({
  etat: 'faux', rate, piege, tests: [0, 1].map((k) => (k === rate ? result(one) : { ...result({}), ok: true })),
}) as Verdict;
const say = (verdict: Verdict, source = 'x = 1\n') => {
  const dit = verdictDit(verdict, programme, source);
  return { ...dit, phrase: read(plain(dit.phrase)), suite: plain(dit.suite) };
};

describe('ce que l\'écran dit d\'un programme', () => {
  it('a wrong result: what it gives, what is asked, then one question', () => {
    expect(say(wrong(0, { donne: '5' }))).toMatchObject({ titre: 'Pas encore', phrase: 'f(2) donne 5, pas 4.', html: 'Et 2 ?', suite: '', note: null });
    expect(say(wrong(0, { donne: '2' }, 0)).html).toBe('Un piège ?');                                  // the trap speaks instead of the test
    expect(say(wrong(0, { donne: 'None' })).suite).toBe('print affiche, return rend le résultat.');
    expect(say(wrong(0, { absent: 'f' })).phrase).toBe('Il n\'y a pas de f dans ton programme. L\'énoncé demande ce nom exact : comment s\'appelle ta fonction ?');
    const asked = { ...programme, tests: [{ ...programme.tests[0]!, appel: 'bus' }] };
    expect(read(plain(verdictDit(wrong(0, { absent: 'bus' }), asked, 'transports = 40\n').phrase))).toContain('sous quel nom as-tu rangé cette valeur ?');
    expect(read(plain(verdictDit(wrong(0, { absent: 'bus' }), asked, 'Bus = 40\n').phrase))).toContain('lettre par lettre, avec Bus.');
  });

  it('a wrong output: the first line that differs, and a hidden test is said to be one', () => {
    const visible = (avec: string) => plain(verdictDit(wrong(0, { donne: '5' }), { ...programme, tests: [{ ...programme.tests[0]!, avec }, ...programme.tests.slice(1)] }, '').phrase);
    expect(visible('a = 1\nb = 2')).toBe('Avec a = 1, b = 2, f(2) donne 5, pas 4.');
    expect(visible('a = 1\nb = 2\nc = 3')).toBe('Avec les données du test, f(2) donne 5, pas 4.');
    expect(say(wrong(1, { donne: '1\n3' })).phrase).toBe('Un test que tu ne voyais pas : avec x = 3. Ligne 2 de l\'affichage : 3, pas 2.');
    expect(say(wrong(1, { donne: '' })).phrase).toContain('Ton programme n\'affiche rien. Il doit afficher 1 en premier.');
    expect(say(wrong(1, { donne: '1' })).phrase).toContain('s\'arrête après la ligne 1 affichée. Il manque 2.');
    expect(say(wrong(1, { donne: '1\n2\n3' })).phrase).toContain('affiche 3 lignes. Il en faut 2.');
  });

  it('what is not a try says so, and gives the line to look at', () => {
    const note = 'Ça ne compte pas comme un essai.';
    expect(say({ etat: 'a_completer', ligne: 4 })).toMatchObject({ phrase: 'Il reste un trou ___ à la ligne 4.', ligne: 4, note });
    expect(say({ etat: 'consigne', regle: 0 })).toMatchObject({ html: 'Sans <code>sum</code>.', note });
    expect(say({ etat: 'erreur', erreur: { type: 'NameError', ligne: 2, colonne: null, brut: 'NameError: name \'total\' is not defined' }, sortie: '' }))
      .toMatchObject({ titre: 'Python s\'arrête à la ligne 2', ligne: 2, note, brut: 'NameError: name \'total\' is not defined' });
    expect(say({ etat: 'arret', arret: { cause: 'tours', ligne: 1, tours: 200_000, noms: { n: '3' } }, sortie: '' }, 'while n > 0:\n    pass\n'))
      .toMatchObject({ titre: 'Arrêté par l\'app', phrase: 'La boucle de la ligne 1 ne s\'arrête pas. Après 200 000 tours, n vaut 3. Qu\'est-ce qui doit changer à chaque tour ?', note });
  });

  it('every way of being stopped has its sentence', () => {
    for (const cause of ['tours', 'temps', 'sortie', 'memoire', 'bloque'] as const) {
      for (const ligne of [null, 1]) expect(plain(arretDit({ cause, ligne, tours: null, noms: {} } as never, 'for x in l:\n'))).not.toBe('');
    }
  });

  it('the errors of a query are said in French, from the course\'s base or from sqlite3 itself', () => {
    const cases: [string, string][] = [
      ['near "FORM": syntax error', 'à FORM'], ['incomplete input', 's\'arrête trop tôt'], ['no such column: nomm', 's\'appelle nomm'],
      ['no such table: titre', 'Quelles tables'], ['ambiguous column name: id', 'Laquelle veux-tu'], ['misuse of aggregate: SUM()', 'filtre les groupes'],
    ];
    for (const kind of ['ErreurSQL', 'sqlite3.OperationalError']) for (const [text, said] of cases) expect(plain(enFrancais(`${kind}: ${text}`))).toContain(said);
    expect(plain(enFrancais('sqlite3.ProgrammingError: Incorrect number of bindings supplied. The current statement uses 1, and there are 6 supplied.'))).toMatch(/1.*6/);
  });

  it('an error never met still says what to look at', () => {
    expect(plain(enFrancais('LookupError: unknown'))).toContain('la ligne marquée');
  });

  it('a decimal comma that Python accepts is shown, and not a true pair', () => {
    expect(read(plain(virgule('a = 1\nprix = 52,4\n')!.dit))).toBe('Ligne 2 : Python lit deux nombres, 52 et 4. Quel signe attend-il dans un nombre à virgule ?');
    expect(virgule('somme = 500\nsomme = somme * 1,04\n')?.ligne).toBe(2);
    expect(virgule('print(200 * 1,5)\n')?.ligne).toBe(1);
    expect(virgule('a, b = 1, 2\npoint = (3,4)\n')).toBeNull();
    expect(virgule('a, b = 1,2\nfor k in range(1,5):\n    l = [1,2]\nprint("1,5", round(2.55,1))\nx = 1,2,3\n')).toBeNull();
  });
});

describe('un texte de plusieurs lignes', () => {
  it('is shown on several lines, and any other value as Python writes it', () => {
    expect(lignes(String.raw`'un\ndeux'`)).toBe('un\ndeux');
    expect(lignes(String.raw`"l'un\n\\n"`)).toBe("l'un\n\\n");
    expect(lignes(String.raw`'c\'est\nfini'`)).toBe("c'est\nfini");
    for (const autre of ["'un'", '[1, 2]', String.raw`'a\\n'`, String.raw`['a\nb', 'c']`, String.raw`'a\tb\n'`, String.raw`'a\n`, '']) expect(lignes(autre)).toBeNull();
  });
});
