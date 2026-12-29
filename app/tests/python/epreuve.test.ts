// The real Python of the app, under Node: the package of the site (pyodide) and the one file that corrects the programs
// (academy/lab/epreuve.py). What an author checked with Python on his computer gives the same verdict here, and the faults of a
// beginner are all said in French.
//
// The programs: academy/tools/programmes_exemples.json, and, when `npm run test:grading` has written them, those of the
// courses (app/tests/golden/code.json) with what the grader makes of them.

import { existsSync, readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { loadPyodide, type PyodideInterface } from 'pyodide';
import { beforeAll, describe, expect, it } from 'vitest';
import type { Programme, QPart } from '../../src/content/types';
import { gradePart } from '../../src/engine/grading';
import { enFrancais, plain, verdictDit } from '../../src/python/erreurs';
import type { Lancer, Verdict } from '../../src/python/python';

const file = (path: string): string => fileURLToPath(new URL(path, import.meta.url));
const json = <T>(path: string): T => JSON.parse(readFileSync(file(path), 'utf-8')) as T;

const EXAMPLES = json<{ questions: Record<string, Programme>; cas: { question: string; cas: string; source: string; verdict: Verdict }[] }>('../../../academy/tools/programmes_exemples.json');
interface Golden { id: string; programme: Programme; cas: { nom: string; source: string; verdict: Verdict; resultat: unknown }[] }
const GOLDEN = '../golden/code.json';

let python: PyodideInterface;
let verifier: (source: string, spec: unknown) => Verdict;
let lancer: (source: string) => Lancer;

beforeAll(async () => {
  python = await loadPyodide();
  python.FS.writeFile('/home/pyodide/epreuve.py', readFileSync(file('../../../academy/lab/epreuve.py'), 'utf-8'));
  python.FS.writeFile('/home/pyodide/terminal.py', readFileSync(file('../../../academy/lab/terminal.py'), 'utf-8'));
  python.FS.writeFile('/home/pyodide/graphique.py', readFileSync(file('../../../academy/lab/graphique.py'), 'utf-8'));
  python.runPython(`
import json, os, shutil, epreuve
def appelle(faire, source, *suite):
    os.chdir('/')
    shutil.rmtree('/essai', ignore_errors=True)
    os.mkdir('/essai')
    os.chdir('/essai')
    return json.dumps(getattr(epreuve, faire)(source, *map(json.loads, suite)), ensure_ascii=False)
`);
  const call = python.globals.get('appelle') as (...args: string[]) => string;
  verifier = (source, spec) => JSON.parse(call('verifier', source, JSON.stringify(spec))) as Verdict;
  lancer = (source) => JSON.parse(call('lancer', source, '{}', '[]')) as Lancer;
}, 60_000);

/** Without Python's own words, which may change from one version to the next. */
const bare = (value: unknown): unknown => JSON.parse(JSON.stringify(value, (key, inside: unknown) => (key === 'brut' ? undefined : inside)));

/** The programs of the courses: those of plain Python first, those that import NumPy or pandas once these are there. */
const TOOLS = /^\s*(?:import|from) (?:numpy|pandas)\b/m;
function courses(tools: boolean): number {
  let seen = 0;
  for (const { id, programme, cas } of json<Golden[]>(GOLDEN)) {
    if (cas.some(({ source }) => TOOLS.test(source)) !== tools) continue;
    seen += 1;
    const part = {
      id: '', type: 'code', enonce_md: '', enonce_html: '', points: 1, niveau: 1, reponse: null, tolerance: '0', unite: null, forme: null, variables: ['x'], acceptees: [],
      strict: false, choix: [], pieges: [], solution_md: '', solution_html: '', lab: null, programme,
    } as unknown as QPart;
    for (const { nom, source, verdict, resultat } of cas) {
      const found = verifier(source, programme);
      expect(bare(found), `${id}, ${nom}`).toEqual(bare(verdict));
      expect(gradePart(part, source, { seed: '', verdict: found }), `${id}, ${nom}`).toEqual(resultat);
    }
  }
  return seen;
}

describe('le Python de l\'app corrige comme celui des auteurs', () => {
  it('le terminal du cours répond, et chaque programme en a un neuf', () => {
    const source = "from terminal import taper\ntaper('''\nls cours | wc -l\nrm notes.txt\nls *.txt\n''')";
    for (let k = 0; k < 2; k += 1) expect(lancer(source)).toMatchObject({ sortie: "3\nls: impossible d'accéder à '*.txt': Aucun fichier ou dossier de ce nom\n" });
  });

  it.each(EXAMPLES.cas.map((one) => [`${one.question}, ${one.cas}`, one] as const))('%s', (_, one) => {
    const programme = EXAMPLES.questions[one.question]!;
    const found = verifier(one.source, programme);
    expect(bare(found)).toEqual(bare(one.verdict));
    const dit = verdictDit(found, programme, one.source);                          // every verdict has something to say
    expect(dit.titre).not.toBe('');
    if (found.etat !== 'juste') expect(plain(dit.phrase) + (dit.html ?? '')).not.toBe('');
  });

  it.skipIf(!existsSync(file(GOLDEN)))('the programs of the courses, and what the grader makes of them', () => { expect(courses(false)).toBeGreaterThan(0); });
});

/** The faults of a beginner, and a word that what is said of each holds. */
const FAULTS: [name: string, source: string, word: string][] = [
  ['deux-points oubliés', 'prix = 52\nif prix > 50\n    print("cher")\n', 'Quel signe doit la terminer'],
  ['bloc sans retrait', 'for p in [1, 2]:\nprint(p)\n', 'vers la droite'],
  ['retrait en trop', 'x = 1\n  y = 2\nprint(x)\n', 'plus à droite que les autres'],
  ['retrait en trop, avec un bloc', 'for k in [1]:\n    x = 1\n      y = 2\n', 'décalée sans raison'],
  ['retrait bancal', 'if True:\n        x = 1\n    y = 2\n', 'Compte les espaces'],
  ['= au lieu de ==', 'x = 3\nif x = 3:\n    print("trois")\n', 'est égal à'],
  ['= à l\'envers', '3 = x\n', 'un nom seul'],
  ['guillemet non fermé', 'print("bonjour)\n', 'Où commence ce texte'],
  ['parenthèse non fermée', 'print((3 + 2) * 4\nx = 1\n', 'jamais refermé'],
  ['parenthèse en trop', 'print(3 + 2))\n', 'ne va avec rien'],
  ['nom mal écrit', 'prix_achat = 48\nprint(prix_acaht)\n', 'prix_acaht'],
  ['majuscule', 'Print("bonjour")\n', 'Print'],
  ['texte + nombre', 'prix = 5\nprint("prix : " + prix)\n', 'Tu ajoutes un nombre à un texte'],
  ['entier d\'un décimal', 'x = int("52.4")\n', 'pas un nombre entier'],
  ['virgule décimale', 'x = float("52,4")\n', 'à la place de la virgule'],
  ['hors de la liste', 'l = [1, 2, 3]\nprint(l[3])\n', 'la place 0'],
  ['clé absente', 'd = {"a": 1}\nprint(d["b"])\n', '\'b\''],
  ['division par zéro', 'print(10 / 0)\n', 'divises par zéro'],
  ['return oublié', 'def double(x):\n    y = 2 * x\nprint(double(3) + 1)\n', 'sans renvoyer'],
  ['valeur manquante', 'def f(a, b):\n    return a + b\nprint(f(1))\n', 'attend encore 1 valeur'],
  ['valeur en trop', 'def f(a):\n    return a\nprint(f(1, 2))\n', 'plus qu\'il n\'en attend'],
  ['virgule des arguments', 'print("a" "b" 3)\n', 'Il manque un signe entre "b" et 3'],
  ['guillemets d\'un traitement de texte', 'print(“bonjour”)\n', '“'],
  ['elif après else', 'x = 1\nif x:\n    pass\nelse:\n    pass\nelif x:\n    pass\n', 'Dans quel ordre'],
  ['2x', 'x = 3\nprint(2x)\n', '2 fois x'],
  ['2(x)', 'x = 3\nprint(2(x))\n', 'Quel signe manque'],
  ['print sans parenthèses', 'print "bonjour"\n', 'Deux signes doivent entourer'],
  ['nom de la fonction', 't = 0\ndef f():\n    t = t + 1\nf()\n', 'avant d\'avoir une valeur'],
  ['méthode inconnue', 'l = [1]\nl.add(2)\n', 'add'],
  ['module sans ce nom', 'import math\nmath.racine(2)\n', 'math'],
  ['boucle sur rien', 'for x in print("a"):\n    pass\n', 'Quelle ligne devait donner la liste'],
  ['points de suspension', 'x = ...\nprint(x * 2)\n', 'reste à compléter'],
  ['range d\'un nombre à virgule', 'for k in range(2.5):\n    pass\n', 'nombre entier'],
  ['texte contre nombre', 'print("3" > 2)\n', 'deux types différents'],
  ['trop de valeurs', 'a, b = 1, 2, 3\n', 'Compte les noms'],
  ['sans fin', 'def f(x):\n    return f(x)\nf(1)\n', 'elle-même'],
  ['module absent', 'import numpy\n', 'numpy'],
  ['fichier absent', 'open("prix.csv")\n', 'prix.csv'],
  ['clavier', 'nom = input("Ton nom ? ")\n', 'clavier'],
  ['texte changé sur place', 's = "abc"\ns[0] = "z"\n', 'ne se change pas'],
  ['crochets sur un nombre', 'x = 5\nprint(x[0])\n', 'n\'a pas de places'],
  // « invalid syntax », or a name unknown: what the line says (ligne.ts).
  ['texte sans guillemets', 'print(Par an)\n', 'prend Par an pour des noms'],
  ['un seul mot sans guillemets', 'print(Fin)\n', 'un texte sans ses guillemets'],
  ['nom rangé plus bas', 'total = prix * 2\nprix = 5\n', 'à la ligne 2'],
  ['nom accentué', 'hotel = 90\nprint(hôtel)\n', 'avec hotel'],
  ['nom coupé par une espace', 'par_an = 5\nprint(par an * 2)\n', 'par_an'],
  ['deux-points au lieu de =', 'bus : 40\nprint(bus)\n', 'suivi de :'],
  ['mot français à la place de print', 'afficher("a")\n', 'Quel mot de Python'],
  ['x pour multiplier', 'print(40 x 12)\n', 'une multiplication'],
  ['x collé', 'print(40x12)\n', 'une multiplication'],
  ['× pour multiplier', 'print(40 × 12)\n', 'multiplié par'],
  ['pour cent', 'somme = 100 * 4%\n', '« pour cent »'],
  ['virgule dans un calcul', 'somme = 500 * 1,04\n', 'deux nombres dans 1,04'],
  ['espace dans un nombre', 'somme = 1 450\n', 'Entre 1 et 450'],
  ['espace puis zéro', 'somme = 5 * 1 04\n', 'Entre 1 et 04'],
  ['deux points dans un nombre', 'somme = 1.000.000\n', 'deux points'],
  ['unité dans un calcul', 'print(450 € + 180 €)\n', 'sans unité'],
  ['unité en lettres', 'print(12 mois * 40)\n', 'mois'],
  ['aucun signe entre deux noms', 'a = 1\nb = 2\nprint(a b)\n', 'Quelle opération'],
  ['texte puis nom', 'a = 1\nprint("Total :" a)\n', 'sépare deux choses'],
  ['deux print sur une ligne', 'print("a") print("b")\n', 'deux print'],
  ['= dans print', 'print(40 * 12 = 480)\n', 'À quoi sert le signe ='],
  ['= en tête', '= 40 * 12\n', 'commence par ='],
  ['rien après =', 'total =\n', 'à droite de ='],
  ['étoiles séparées', 'print(2 * * 3)\n', 'sépare les deux étoiles'],
  ['chapeau pour une puissance', 'print(1.03 ^ 8)\n', 'n\'est pas la puissance'],
  ['signe sans suite', 'print(40 *)\n', 'Il manque une valeur après *'],
  ['f détaché', 'a = 1\nprint(f "Total : {a}")\n', 'toucher le guillemet'],
  ['accolades vides', 'print(f"Total : {}")\n', 'rien entre les accolades'],
  ['accolade seule', 'a = 1\nprint(f"Total : a}")\n', 'sans s\'être ouverte'],
  ['crochets après print', 'print["a"]\n', 'un autre signe que ['],
  ['nombre entre guillemets', 'print(450 + "180")\n', 'a des guillemets'],
  ['deux textes multipliés', 'print("12" * "15")\n', 'a des guillemets'],
  ['deux valeurs au lieu d\'une', 'prix = 1450,50\nprint(prix - 3)\n', 'une virgule les sépare'],
];

describe('les fautes d\'un débutant', () => {
  it.each(FAULTS)('%s', (_, source, word) => {
    const found = lancer(source);
    expect(found.erreur).not.toBeNull();
    expect(plain(enFrancais(found.erreur!.brut, source, found.erreur!.ligne)).replace(/\u202f/g, ' '), found.erreur!.brut).toContain(word);
    if (!/numpy|RecursionError/.test(found.erreur!.brut)) expect(found.erreur!.ligne, 'une ligne à marquer').not.toBeNull();
  });

  it('his own numbers are run too, once every test has replaced them', () => {
    const programme = { fichiers: {}, limite_s: 5, interdit: [], pieges: [], tests: [{ appel: 'reste', avec: 'revenu = 1000', attendu: '600', tolerance: '0' }] };
    expect(verifier('revenu = 1450.50\nreste = revenu - 400\n', programme).etat).toBe('juste');
    expect(verifier('revenu = 1450,50\nreste = revenu - 400\n', programme)).toMatchObject({ etat: 'erreur', erreur: { ligne: 2 } });
  });

  it('a loop that never ends is stopped, with what its names were worth', () => {
    const { arret } = lancer('n = 10\nwhile n > 0:\n    x = n\n');
    expect(arret).toMatchObject({ cause: 'tours', ligne: 2 });
    expect(arret!.noms['n']).toBe('10');
  });
});

/** The files of app/python/, as the worker places them. */
describe('NumPy et pandas', () => {
  const spec = (corrige: string, appel: string, attendu: string): Programme => ({ depart: '', corrige, limite_s: 5, fichiers: {}, interdit: [], pieges: [],
    tests: [{ appel, sortie: false, attendu, tolerance: '0.001', avec: null, cache: false, message_md: 'x' }] });

  beforeAll(() => {
    const site = python.runPython('import site; site.getsitepackages()[0]') as string;
    for (const name of ['numpy.zip', 'pandas.zip']) python.unpackArchive(new Uint8Array(readFileSync(file(`../../python/${name}`))), 'zip', { extractDir: site });
    python.runPython('import importlib; importlib.invalidate_caches(); import numpy, pandas');
  }, 60_000);

  it.skipIf(!existsSync(file(GOLDEN)))('the programs of the courses that use them', () => { expect(courses(true)).toBeGreaterThan(0); });

  it('a table, a column, an array and a date are compared like the values of Python', () => {
    const numpy = 'import numpy as np\ndef r(p):\n    p = np.array(p)\n    return p[1:] / p[:-1] - 1\n';
    expect(verifier(numpy, spec(numpy, 'r([10, 11, 11])', '[0.1, 0.0]')).etat).toBe('juste');
    const pandas = 'import pandas as pd\nt = pd.DataFrame({"a": [1, 2], "b": [3.5, 4]})\nd = pd.Timestamp("2026-01-05")\n';
    for (const [appel, attendu] of [['t', "{'a': [1, 2], 'b': [3.5, 4.0]}"], ['t["a"]', '[1, 2]'], ['t["a"].sum()', '3'], ['d', "'2026-01-05'"], ['t["a"] > 1', '[False, True]'],
      ['t.shape', '(2, 2)'], ['list(t.columns)', "['a', 'b']"]] as const) {
      expect([appel, verifier(pandas, spec(pandas, appel, attendu)).etat]).toEqual([appel, 'juste']);
    }
    expect(verifier(pandas, spec(pandas, 't["a"]', '[1, 3]')).etat).not.toBe('juste');
  });

  it.each([
    ['import numpy as np\nprint(np.array([1, 2]) + np.array([1, 2, 3]))', '(2) et (3)'],
    ['import numpy as np\nif np.array([1, 2]) > 1:\n    print(1)', '.any()'],
    ['import numpy as np\nprint(np.array([1, 2])[5])', 'La place 5'],
    ['import pandas as pd\nprint(pd.DataFrame({"a": [1]}).prix)', 'prix'],
    ['import pandas as pd\nprint(pd.DataFrame({"a": [1]})["prix"])', 'prix'],
  ])('%s', (source, said) => {
    const { erreur } = lancer(source + '\n');
    expect(plain(enFrancais(erreur!.brut, source, erreur!.ligne))).toContain(said);
  });
});
