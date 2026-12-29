// What the screen says of a program (docs/quant_academy/V2.md §4.1): what Python saw, in French, then a question; never the
// correction. Python's own message stays under it, because reading it is one of the things to learn. When Python only says
// « invalid syntax », the line itself is read (ligne.ts).

import type { Programme, TestCode } from '../content/types';
import { dire, type Piece } from './dire';
import { deuxNombres, ligneDite, nomProche, nomsDonnes } from './ligne';
import type { Arret, Erreur, Verdict } from './python';

export { dire, plain, type Piece } from './dire';

const N = '\u202f';                                // thin space before « : ; ? ! », and in 200 000
const TOO_LONG = 'Ce calcul est trop long pour l\'app.';
const FIRST_READ = 'Lis le message de Python, puis la ligne marquée. Quel signe ou quel nom ne va pas ?';

const TYPES: Record<string, string> = {
  int: 'nombre entier', float: 'nombre à virgule', str: 'texte', list: 'liste', dict: 'dictionnaire', tuple: 'suite fixe', bool: 'vrai ou faux',
  function: 'fonction', builtin_function_or_method: 'fonction', NoneType: 'rien (None)', set: 'ensemble',
};
const kind = (type: string): string => TYPES[type] ?? type;

interface Ici { source: string; numero: number | null; ligne: string }     // the program, and the line Python stopped at ('' when unknown)

/** A name without a value: written after, badly written, taken for a text, or announced with « : ». */
function inconnu(name: string, near: string | undefined, { source, ligne }: Ici): Piece[] {
  if (source === '') return near !== undefined ? dire`Python ne connaît pas ${name}. Compare-le, lettre par lettre, avec ${near}.` : dire`Python ne connaît pas ${name}. Quelle ligne lui donne une valeur\u202f?`;
  const later = nomsDonnes(source).get(name);
  if (later !== undefined) return dire`${name} reçoit sa valeur à la ligne `.concat(`${later}. Python lit de haut en bas${N}: la connaît-il déjà ici${N}?`);
  const announced = source.split('\n').findIndex((line) => new RegExp(`^\\s*${name}\\s*:`, 'u').test(line));
  if (announced >= 0) return [`À la ligne ${announced + 1}, `, { code: name }, ' est suivi de ', { code: ':' }, `. Quel signe range une valeur sous un nom${N}?`];
  const close = nomProche(name, source, near);
  if (close !== null) return dire`Python ne connaît pas ${name}. Compare-le, lettre par lettre, avec ${close}.`;
  if (new RegExp(`${name}\\s*\\(`, 'u').test(codeOf(ligne))) return dire`Python ne connaît pas ${name}. Quel mot de Python as-tu déjà utilisé pour faire cela\u202f?`;
  return dire`Aucune ligne ne donne une valeur à ${name}. Est-ce un nom qui manque plus haut, ou un texte sans ses guillemets\u202f?`;
}

const SIGNES: Readonly<Record<string, string>> = { '×': 'multiplié par', '÷': 'divisé par', '²': 'puissance 2', '³': 'puissance 3' };
const textes = (left: string, right: string): boolean => [left, right].includes('str') && [left, right].every((type) => ['str', 'int', 'float'].includes(type));

/** [Python's message, what is said of it]. The first one that fits. */
const ERREURS: [RegExp, (found: string[], ici: Ici) => Piece[]][] = [
  [/^SyntaxError: expected ':'/, () => ['Cette ligne ouvre un bloc. Quel signe doit la terminer ?']],
  [/^IndentationError: expected an indented block after '?(\w+)'?.* on line (\d+)/, ([word, line]) => dire`Le bloc du ${word!} de la ligne `.concat(`${line} est vide. Quelles lignes doivent être décalées vers la droite ?`)],
  [/^IndentationError: unexpected indent/, (_, { source }) => [source !== '' && !/:\s*(?:#.*)?$/m.test(source)
    ? `Cette ligne commence plus à droite que les autres. Qu'y a-t-il avant son premier mot${N}?` : 'Cette ligne est décalée sans raison. À quel bloc appartient-elle ?']],
  [/^(?:IndentationError: unindent does not match|TabError)/, () => ['Ce retrait ne correspond à aucun bloc au-dessus. Compte les espaces du début de la ligne.']],
  [/expression cannot contain assignment/, (_, { ligne }) => (/^\s*print\b/.test(ligne) ? dire`Dans les parenthèses de ${'print'}, Python fait le calcul lui-même. À quoi sert le signe ${'='} ici\u202f?`
    : dire`Dans des parenthèses, ${'='} ne range pas une valeur. Que veux-tu faire à cette ligne\u202f?`)],
  [/Maybe you meant '==' or ':='/, () => dire`Un seul ${'='} range une valeur dans un nom. Comment écrit-on « est égal à » dans une condition ?`],
  [/^SyntaxError: cannot assign to/, () => dire`À gauche du ${'='}, Python attend un nom seul. Que veux-tu ranger, et sous quel nom ?`],
  [/^SyntaxError: unterminated (?:f-)?string literal/, () => [`Il manque un guillemet à un texte de cette ligne. Où commence ce texte, et où finit-il${N}?`]],
  [/^SyntaxError: '(.)' was never closed/, ([sign]) => dire`Le ${sign!} de cette ligne n'est jamais refermé. Où doit-il l'être ?`],
  [/^SyntaxError: (?:unmatched '(.)'|closing parenthesis '(.)')/, ([one, two]) => dire`Le ${(one ?? two)!} ne va avec rien. Associe chaque ouverture à sa fermeture.`],
  [/^(?:ErreurSQL|sqlite3\.OperationalError): near "(.*?)": syntax error/, ([word]) => dire`SQL ne comprend plus la requête à ${word!}. Regarde le mot juste avant${N}: manque-t-il quelque chose${N}?`],
  [/^sqlite3\.ProgrammingError: Incorrect number of bindings supplied. The current statement uses (\d+), and there (?:is|are) (\d+)/, ([want, got]) => dire`La requête a ${want!} point(s) d\'interrogation, et reçoit ${got!} valeur(s). As-tu donné une suite, comme ${'(p,)'}${N}?`],
  [/^(?:ErreurSQL|sqlite3\.OperationalError): incomplete input/, () => ['La requête s\'arrête trop tôt. Quelle partie n\'est pas finie ?']],
  [/^(?:ErreurSQL|sqlite3\.OperationalError): no such column: (.*)/, ([name]) => dire`Aucune colonne ne s'appelle ${name!}. Est-ce un nom de colonne, ou un texte à mettre entre apostrophes${N}?`],
  [/^(?:ErreurSQL|sqlite3\.OperationalError): no such table: (.*)/, ([name]) => dire`Aucune table ne s'appelle ${name!}. Quelles tables contient la base${N}?`],
  [/^(?:ErreurSQL|sqlite3\.OperationalError): ambiguous column name: (.*)/, ([name]) => dire`Deux tables ont une colonne ${name!}. Laquelle veux-tu${N}?`],
  [/^(?:ErreurSQL|sqlite3\.OperationalError): misuse of aggregate/, () => dire`Un calcul de groupe ne va pas dans ${'WHERE'}. Quel mot filtre les groupes${N}?`],
  [/^NameError: (?:name|cannot access free variable) '([^']+)'.*?(?:Did you mean: '([^']+)'|$)/, ([name, near], ici) => inconnu(name!, near, ici)],
  [/^TypeError: can only concatenate str \(not "(\w+)"\) to str/, ([type]) => [type === 'int' || type === 'float'
    ? 'Tu ajoutes un nombre à un texte. Veux-tu calculer, ou écrire le nombre dans la phrase ?' : `Tu ajoutes à un texte une valeur d'un autre type${N}: ${kind(type!)}. Laquelle faut-il convertir ?`]],
  [/^ValueError: could not convert string to float: '(.*)'/, ([text]) => (/\d,\d/.test(text!)
    ? dire`${text!}\u202f: quel signe Python attend-il à la place de la virgule ?` : dire`${text!} n'est pas l'écriture d'un nombre. D'où vient ce texte ?`)],
  [/^ValueError: invalid literal for int\(\) with base 10: '(.*)'/, ([text]) => dire`${text!} n'est pas un nombre entier. Quel type convient ?`],
  [/^IndexError: (?:list|tuple|string) index out of range/, () => ['Cette place n\'existe pas. Le premier élément est à la place 0 : quelle est la dernière place ?']],
  [/^KeyError: (.*)/, ([key]) => dire`Le nom ${key!} n'existe pas ici. Affiche les clés du dictionnaire, ou les colonnes de la table, pour comparer.`],
  [/^ValueError: operands could not be broadcast together with shapes (\(.*?\)) (\(.*?\))/, ([one, two]) => dire`Ces deux tableaux n'ont pas des tailles compatibles\u202f: ${one!.replace(/,\)$/, ')')} et ${two!.replace(/,\)$/, ')')}. Lequel n'a pas la taille prévue\u202f?`],
  [/^ValueError: matmul: .*mismatch/, () => dire`Pour ${'@'}, le nombre de colonnes à gauche doit égaler le nombre de lignes à droite. Quelles sont les deux tailles\u202f?`],
  [/^ValueError: The truth value of an? (?:array|Series|DataFrame)/, () => dire`Cette condition compare tout un tableau d'un coup. Veux-tu filtrer avec ${'[ ]'}, ou résumer avec ${'.any()'} ou ${'.all()'}\u202f?`],
  [/^IndexError: index (-?\d+) is out of bounds for axis (\d+) with size (\d+)/, ([place, axis, size]) => [`La place ${place} n'existe pas${N}: ${axis === '0' ? 'il y a' : 'dans ce sens, il y a'} ${size} élément${size === '1' ? '' : 's'}. Quelle est la dernière place${N}?`]],
  [/^AttributeError: '(?:DataFrame|Series)' object has no attribute '([^']+)'/, ([name]) => dire`Ce tableau n'a rien qui s'appelle ${name!}. Est-ce une colonne\u202f? Elle s'écrit entre crochets et guillemets.`],
  [/^ZeroDivisionError/, () => ['Tu divises par zéro. Quel nom vaut 0 à ce moment-là ?']],
  [/^TypeError: unsupported operand type\(s\) for (.+?): '(\w+)' and '(\w+)'/, ([sign, left, right]) => {
    if (left === 'NoneType' || right === 'NoneType') return ['Une des deux valeurs est None, c\'est-à-dire rien. Quelle fonction affiche ou calcule sans renvoyer son résultat ?'];
    if (left === 'ellipsis' || right === 'ellipsis') return dire`Une ligne contient encore ${'...'}. Laquelle reste à compléter ?`;
    if (left === 'tuple' || right === 'tuple') return ['Un côté de ce calcul contient plusieurs valeurs au lieu d\'une. À quelle ligne une virgule les sépare-t-elle ?'];
    if (sign === '^') return dire`En Python, ${'^'} n'est pas la puissance. Avec quels signes l'écris-tu\u202f?`;
    if (textes(left!, right!)) return dire`${sign!} ne marche pas avec un texte. Dans ce calcul, quelle valeur a des guillemets, ici ou à la ligne qui l'a rangée\u202f?`;
    return dire`${sign!.replace(' or pow()', '')} ne marche pas entre ces deux types\u202f: `.concat(`${kind(left!)}, puis ${kind(right!)}. Lequel n'est pas celui que tu crois ?`);
  }],
  [/^TypeError: can't multiply sequence by non-int of type/, () => dire`${'*'} ne marche pas avec un texte. Dans ce calcul, quelle valeur a des guillemets, ici ou à la ligne qui l'a rangée\u202f?`],
  [/^TypeError: print\(\) got an unexpected keyword argument|^TypeError: '\w+' is an invalid keyword argument for print/, () => ['Ranger une valeur et l\'afficher sont deux actions. Combien de lignes faut-il ?']],
  [/^TypeError: ([^\s()]+)\(\) missing (\d+) required positional arguments?: (.*)/, ([name, count, which]) => dire`${name!} attend encore `.concat(
    `${count} valeur${count === '1' ? '' : 's'}${N}: `, { code: which!.replaceAll('\'', '').replace(' and ', ', ') }, '. Que lui donnes-tu entre les parenthèses ?')],
  [/^TypeError: ([^\s()]+)\(\) takes (?:from )?(\d+)?.*positional arguments? but (\d+) (?:was|were) given/, ([name, , given]) => dire`${name!} reçoit `.concat(
    `${given} valeur${given === '1' ? '' : 's'}, plus qu'il n'en attend. Compte celles de sa définition.`)],
  [/^SyntaxError: (?:invalid non-printable character|source code string cannot contain null)|^UnicodeEncodeError: .*surrogates/, () => ['Un signe invisible s\'est glissé dans ton programme. Efface la ligne, puis retape-la.']],
  [/^SyntaxError: '(return|yield)' outside function/, ([word]) => dire`Ce ${word!} n'est dans aucune fonction. Où doit-il commencer sur la ligne pour en faire partie\u202f?`],
  [/^SyntaxError: '?(break|continue)'? (?:outside loop|not properly in loop)/, ([word]) => dire`Ce ${word!} n'est dans aucune boucle. Où doit-il commencer sur la ligne pour en faire partie\u202f?`],
  [/^SyntaxError: invalid character '?(.)/u, ([sign]) => (/[€$£¥]/.test(sign!) ? dire`Python calcule sans unité\u202f: il ne comprend pas ${sign!}. À quel endroit ce signe serait-il seulement affiché\u202f?`
    : SIGNES[sign!] !== undefined ? dire`Python ne comprend pas ${sign!}. Comment écrit-il « `.concat(`${SIGNES[sign!]!} »${N}?`) : dire`Le signe ${sign!} n'existe pas en Python. Quel signe du clavier veux-tu ?`)],
  [/^SyntaxError: '(\w+)' block follows an 'else' block/, ([word]) => dire`${word!} arrive après ${'else'}. Dans quel ordre se rangent les branches ?`],
  [/^SyntaxError: invalid decimal literal/, (_, { ligne }) => (/\d[xX]\d/.test(ligne) ? dire`Python ne comprend pas ${/\d+[xX]\d+/.exec(ligne)![0]}. Quel signe écrit une multiplication\u202f?` : ['Un nombre est collé à une lettre. En Python, comment écrit-on « 2 fois x » ? Un nom ne commence jamais par un chiffre.'])],
  [/^SyntaxError: leading zeros in decimal integer/, (_, { source, numero, ligne }) => (/\d,\d/.test(codeOf(ligne)) ? dire`Python lit deux nombres dans ${/\d+,\d+/.exec(codeOf(ligne))![0]}. Quel signe attend-il dans un nombre à virgule\u202f?`
    : numero !== null && /\d\s+0\d/.test(ligne) ? ligneDite(source, numero) ?? [FIRST_READ] : ['Un nombre entier ne commence pas par 0 en Python. Est-ce un nombre, ou un code à écrire comme un texte ?'])],
  [/^TypeError: '(\w+)' object is not callable/, ([type]) => (type === 'int' || type === 'float'
    ? ['Une parenthèse suit un nombre : Python croit que tu appelles une fonction. Quel signe manque entre les deux ?']
    : [`Tu appelles comme une fonction une valeur d'un autre type${N}: ${kind(type!)}. Un de tes noms a-t-il remplacé celui d'une fonction ?`])],
  [/^TypeError: '(\w+)' object is not subscriptable/, ([type], { ligne }) => (/\bprint\s*\[/.test(ligne) ? dire`Après ${'print'}, Python attend un autre signe que ${'['}. Lequel\u202f?` : dire`Les crochets ${'[ ]'} suivent une valeur qui n'a pas de places\u202f: `.concat(`${kind(type!)}. D'où vient-elle ?`))],
  [/^TypeError: '(\w+)' object does not support item assignment/, ([type]) => [`Une valeur de ce type ne se change pas sur place${N}: ${kind(type!)}. Comment en faire une nouvelle ?`]],
  [/^SyntaxError: Missing parentheses in call to '(\w+)'/, ([name]) => dire`Deux signes doivent entourer ce que tu donnes à ${name!}. Lesquels\u202f?`],
  [/^UnboundLocalError: .*variable '([^']+)'/, ([name]) => dire`Dans la fonction, ${name!} est utilisé avant d'avoir une valeur. Où devrait-il naître ?`],
  [/^AttributeError: '(\w+)' object has no attribute '([^']+)'/, ([type, name]) => dire`${name!} n'existe pas pour ce type de valeur\u202f: `.concat(`${kind(type!)}. Quel est le bon nom, ou le bon type ?`)],
  [/^(?:AttributeError|ImportError): .*?(?:module|from) '(\w+)'.*?(?:attribute|name)? ?'?(\w+)?'?/, ([name]) => dire`Le module ${name!} n'a rien de ce nom. Est-il écrit comme dans la leçon ?`],
  [/^TypeError: '(\w+)' object is not iterable/, ([type]) => (type === 'NoneType'
    ? ['La boucle reçoit None, c\'est-à-dire rien. Quelle ligne devait donner la liste ?'] : [`On ne peut pas parcourir une valeur de ce type${N}: ${kind(type!)}. Que doit parcourir ta boucle ?`])],
  [/^TypeError: '(?:float|str)' object cannot be interpreted as an integer/, () => ['Il faut ici un nombre entier. D\'où vient la valeur que tu donnes ?']],
  [/^TypeError: '(.+)' not supported between instances of '(\w+)' and '(\w+)'/, ([, left, right]) => [`Tu compares deux types différents${N}: ${kind(left!)} et ${kind(right!)}. Lequel faut-il convertir ?`]],
  [/^ValueError: not enough values to unpack|^ValueError: too many values to unpack/, () => dire`Compte les noms à gauche du ${'='}, puis les valeurs à droite. Y en a-t-il autant ?`],
  [/^ValueError: Exceeds the limit \(\d+ digits\)/, () => [`Ce nombre a des milliers de chiffres${N}: Python refuse de l'écrire. Quel calcul le fait grandir autant${N}?`]],
  [/^SystemExit/, () => dire`${'exit()'} arrête tout le programme. Que se passe-t-il si tu l'enlèves\u202f?`],
  [/^RecursionError/, () => ['La fonction s\'appelle elle-même sans jamais s\'arrêter. Dans quel cas doit-elle répondre directement ?']],
  [/^RuntimeError: input\(\)/, () => dire`${'input()'} attend le clavier, qui n'existe pas ici. Quelle valeur peux-tu écrire à sa place, sur cette ligne ?`],
  [/^ModuleNotFoundError: No module named '([\w.]+)'/, ([name]) => dire`Le module ${name!} n'est pas dans l'app. Son nom est-il bien écrit ? Sinon, la question se fait sans lui.`],
  [/^FileNotFoundError: .*'(.*)'/, ([name]) => dire`Il n'y a pas de fichier ${name!} ici. Compare ce nom avec celui de l'énoncé.`],
  [/^MemoryError/, () => ['Ton programme garde trop de valeurs à la fois. Laquelle grandit à chaque tour ?']],
  [/^SyntaxError: f-string: single '\}'/, () => dire`L'accolade ${'}'} se ferme sans s'être ouverte. Où commence ce que Python doit calculer\u202f?`],
  [/^SyntaxError: f-string: (?:valid expression required|empty expression)/, () => ['Il n\'y a rien entre les accolades. Quelle valeur la phrase doit-elle afficher à cet endroit ?']],
  [/^SyntaxError: f-string: /, () => ['Entre les accolades, Python attend un nom ou un calcul, rien d\'autre. Qu\'y a-t-il dans les tiennes ?']],
  [/^SyntaxError: invalid syntax/, () => ['Python ne comprend pas cette ligne. Lis-la signe par signe : lequel manque, ou lequel est de trop ?']],
];

/** Python's message in French, and a question. With the program, the question is about what the line says. */
export function enFrancais(brut: string, source = '', number: number | null = null): Piece[] {
  if (/^SyntaxError: invalid syntax/.test(brut) && number !== null) {
    const said = ligneDite(source, number);
    if (said !== null) return said;
  }
  const ici: Ici = { source, numero: number, ligne: number === null ? '' : source.split('\n')[number - 1] ?? '' };
  for (const [pattern, say] of ERREURS) {
    const found = pattern.exec(brut);
    if (found !== null) return say(found.slice(1) as string[], ici);
  }
  return [FIRST_READ];
}

/** A line that Python accepts and that means something else: `prix = 52,4`. */
export function virgule(source: string): { ligne: number; dit: Piece[] } | null {
  const lines = source.split('\n');
  const at = lines.findIndex((line) => deuxNombres(line) !== null);
  if (at < 0) return null;
  const [whole, decimals] = deuxNombres(lines[at]!)!;
  return { ligne: at + 1, dit: [`Ligne ${at + 1}${N}: Python lit deux nombres, `, { code: whole }, ' et ', { code: decimals }, '. Quel signe attend-il dans un nombre à virgule ?'] };
}

// ---- a verdict in words --------------------------------------------------------------------------------------------------

export interface Dit {
  titre: string;
  phrase: Piece[];                                 // what happened
  html: string | null;                             // then the question of the author: the typical mistake, the test or the rule
  suite: Piece[];                                  // then a reminder
  brut: string | null;                             // Python's own message
  ligne: number | null;                            // the line to mark
  note: string | null;
}

const NOT_COUNTED = 'Ça ne compte pas comme un essai.';
const tours = (count: number): string => String(count).replace(/\B(?=(\d{3})+$)/g, N);
const codeOf = (line: string | undefined): string => (line ?? '').replace(/(["']).*?\1/g, '').replace(/#.*/, '');

/** The names a loop looks at, with what they were worth when it was stopped. */
function seen(arret: Arret, line: string): [string, string][] {
  const wanted = (codeOf(line).match(/[\p{L}_][\p{L}\p{M}\d_]*/gu) ?? []).filter((name, k, all) => all.indexOf(name) === k);
  return wanted.flatMap((name): [string, string][] => (arret.noms[name] !== undefined && arret.noms[name].length <= 24 ? [[name, arret.noms[name]]] : [])).slice(0, 2);
}

export function arretDit(arret: Arret, source: string): Piece[] {
  const { cause, ligne } = arret;
  const line = ligne === null ? '' : source.split('\n')[ligne - 1] ?? '';
  if (cause === 'tours' && ligne !== null && /\bwhile\b/.test(codeOf(line))) {
    const names = seen(arret, line).flatMap(([name, value], k): Piece[] => [k === 0 ? ', ' : ' et ', { code: name }, ' vaut ', { code: value }]);
    return [`La boucle de la ligne ${ligne} ne s'arrête pas. Après ${tours(arret.tours ?? 200_000)} tours`, ...(names.length > 0 ? names : [', elle tourne encore']), '. Qu\'est-ce qui doit changer à chaque tour ?'];
  }
  if (cause === 'tours') return [`${ligne === null ? 'Ton programme' : `La boucle de la ligne ${ligne}`} dépasse ${tours(arret.tours ?? 200_000)} tours${N}: c'est trop pour l'app. Combien en faut-il vraiment ?`];
  if (cause === 'sortie' && !/^\s*(?:for|while|def)\b/m.test(source)) return [`Ton programme affiche plus de ${tours(4_000)} signes. Que lui demandes-tu d'afficher${ligne === null ? '' : ` à la ligne ${ligne}`}${N}?`];
  if (cause === 'sortie') return ['Ton programme affiche trop de texte.', ligne === null ? ` Combien de tours fait sa boucle${N}?` : ` La ligne ${ligne} écrit à chaque tour${N}: combien de tours y a-t-il${N}?`];
  if (cause === 'plante') return ['Ce programme a fait tomber Python, qui redémarre. Retire ce que tu as écrit en dernier, puis relance.'];
  if (cause === 'memoire') return ['Ton programme garde trop de valeurs à la fois. Laquelle grandit à chaque tour ?'];
  return [TOO_LONG];
}

export const erreurTitre = (erreur: Erreur): string => (erreur.ligne === null ? 'Python s\'arrête' : `Python s'arrête à la ligne ${erreur.ligne}`);

/** What the program shows, against what is asked: the first line that differs. */
function sortieDit(donne: string, attendu: string): Piece[] {
  const [got, want] = [donne, attendu].map((text) => text.replace(/\s+$/, '').split('\n')) as [string[], string[]];
  if (donne.trim() === '') return dire`Ton programme n'affiche rien. Il doit afficher ${want[0]!}`.concat(want.length > 1 ? ' en premier.' : '.');
  const at = want.findIndex((line, k) => line !== got[k]);
  if (at < 0) return [`Ton programme affiche ${got.length} lignes. Il en faut ${want.length}.`];
  if (got[at] === undefined) return [`Ton programme s'arrête après la ligne ${got.length} affichée. Il manque `, { code: want[at]! }, '.'];
  return want.length === 1 && got.length === 1 ? dire`Ton programme affiche ${got[0]!}, pas ${want[0]!}.`
    : [`Ligne ${at + 1} de l'affichage${N}: `, { code: got[at] || ' ' }, ', pas ', { code: want[at] || ' ' }, '.'];
}

const FEW = 2;
/** The data of a test: each one named, unless there are many and he reads them in the list of the tests. */
function given(test: TestCode): Piece[] {
  const lines = test.avec!.trim().split('\n');
  return !test.cache && lines.length > FEW ? ['avec les données du test'] : ['avec ', ...lines.flatMap((line, k): Piece[] => (k === 0 ? [{ code: line }] : [', ', { code: line }]))];
}
const begin = ([first, ...rest]: Piece[]): Piece[] => (typeof first === 'string' ? [first.charAt(0).toUpperCase() + first.slice(1), ...rest] : [first!, ...rest]);

/** What is asked of a test: its call, or the whole output. */
export const demande = (test: TestCode): Piece[] => [
  ...(test.avec === null ? [] : [...given(test), ', ']), ...(test.sortie ? ['le programme'] : [{ code: test.appel! }])];

/** A name asked for that the program does not have: he has often chosen another one. */
function absentDit(name: string, test: TestCode, source: string): Piece[] {
  const missing = dire`Il n'y a pas de ${name} dans ton programme. `;
  if (test.appel?.includes(`${name}(`)) return missing.concat(`L'énoncé demande ce nom exact${N}: comment s'appelle ta fonction${N}?`);
  const close = nomProche(name, source, undefined);
  return missing.concat(close === null ? [`L'énoncé demande ce nom exact${N}: sous quel nom as-tu rangé cette valeur${N}?`] : dire`Compare ce nom, lettre par lettre, avec ${close}.`);
}

export function verdictDit(verdict: Verdict, programme: Programme, source: string): Dit {
  const said = (titre: string, phrase: Piece[], more: Partial<Dit> = {}): Dit => ({ titre, phrase, html: null, suite: [], brut: null, ligne: null, note: NOT_COUNTED, ...more });
  if (verdict.etat === 'juste') return said('Juste.', [], { note: null });
  if (verdict.etat === 'a_completer') return said('Pas encore complet', dire`Il reste un trou ${'___'} à la ligne `.concat(`${verdict.ligne}.`), { ligne: verdict.ligne });
  if (verdict.etat === 'consigne') {
    const rule = programme.interdit[verdict.regle];
    return said('Relis la consigne', [], { html: rule?.message_html ?? rule?.message_md ?? null });
  }
  if (verdict.etat === 'erreur') return said(erreurTitre(verdict.erreur), enFrancais(verdict.erreur.brut, source, verdict.erreur.ligne), { brut: verdict.erreur.brut, ligne: verdict.erreur.ligne });
  if (verdict.etat === 'arret') return said('Arrêté par l\'app', arretDit(verdict.arret, source), { ligne: verdict.arret.ligne });

  const test = programme.tests[verdict.rate]!;
  const got = verdict.tests[verdict.rate]!;
  const trap = verdict.piege === null ? null : programme.pieges[verdict.piege]!;
  const html = trap === null ? test.message_html ?? test.message_md : trap.retour_html ?? trap.retour_md;
  const hidden: Piece[] = test.cache ? [`Un test que tu ne voyais pas${N}: `] : [];
  const about: Piece[] = test.cache ? [...hidden, ...demande(test)] : begin(demande(test));
  if (got.absent !== null) return said('Pas encore', absentDit(got.absent, test, source), { note: null });
  if (got.erreur !== null) {
    return said('Pas encore', [...about, `${N}: ${got.erreur.ligne === null ? 'Python s\'arrête' : `Python s'arrête à la ligne ${got.erreur.ligne}`}. `, ...enFrancais(got.erreur.brut, source, got.erreur.ligne)],
      { brut: got.erreur.brut, ligne: got.erreur.ligne, html: trap === null ? null : html, note: null });
  }
  if (got.arret !== null) return said('Pas encore', [...about, `${N}: `, ...arretDit(got.arret, source)], { ligne: got.arret.ligne, html: trap === null ? null : html, note: null });
  if (test.sortie) {
    const context: Piece[] = test.avec === null ? hidden : test.cache ? [...hidden, ...given(test), '. '] : [...begin(given(test)), '. '];
    return said('Pas encore', [...context, ...sortieDit(got.donne ?? '', test.attendu)], { html, note: null });
  }
  const none = got.donne === 'None' && test.attendu.trim() !== 'None' && test.appel!.includes('(');
  return said('Pas encore', [...about, ' donne ', { code: got.donne ?? '' }, ', pas ', { code: test.attendu }, '.'],
    { html, suite: none ? dire`${'print'} affiche, ${'return'} rend le résultat.` : [], note: null });
}
