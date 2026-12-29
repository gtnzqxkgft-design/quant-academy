from __future__ import annotations

"""Un petit terminal Linux et un petit Git, pour les cours : `from terminal import taper`.

Tout se passe en mémoire : aucun vrai fichier n'est lu ni écrit. `taper` reçoit une ou plusieurs lignes, affiche ce que le
terminal afficherait et rend le même texte. Le terminal vit dans le programme qui l'appelle : le programme suivant en a un neuf.
`taper(lignes, 2)` repart du monde 2 : un essai voit ainsi si les commandes dépendent vraiment des fichiers.
Les messages sont ceux d'un système en français, un peu raccourcis. Ce que le cours n'enseigne pas n'existe pas ici."""

import builtins
import contextlib
import difflib
import fnmatch
import io
import posixpath
import re
import sys
import zlib

MAISON = '/home/toi'
ETOILE, POINT = '\ue000', '\ue001'          # un * et un ? hors des guillemets : à remplacer par les noms de fichiers
NOM = re.compile('\ue002(.*?)\ue003')       # un $nom : à remplacer au moment où la commande commence


class _Non(Exception):
    """Une commande refuse : son message, puis son code de sortie."""

    def __init__(self, texte, code=1):
        super().__init__(texte)
        self.code = code


class _Fini(Exception):
    """Un script s'arrête, avec ce code."""


def _lignes(texte):
    return texte.splitlines()


def _texte(lignes):
    return ''.join(ligne + '\n' for ligne in lignes)


def _motif(texte, etendu=False):
    """Un motif de grep ou de sed, pour Python. Sans -E, les signes ( ) { } + ? | ne sont spéciaux qu'après un \\."""
    if etendu:
        return texte
    return re.sub(r'\\?[(){}+?|]', lambda m: m[0][1] if len(m[0]) == 2 else '\\' + m[0], texte)


def _ouvert(texte):
    """Reste-t-il un guillemet à refermer ?"""
    dans, i = '', 0
    while i < len(texte):
        c = texte[i]
        if dans:
            dans = '' if c == dans else dans
        elif c == '\\':
            i += 1
        elif c in '\'"':
            dans = c
        elif c == '#' and (i == 0 or texte[i - 1] in ' \t\n'):
            i = texte.find('\n', i) if '\n' in texte[i:] else len(texte)
        i += 1
    return bool(dans)


def _suites(texte):
    """Les lignes ; celle qui finit par « | », « && », « || » ou « \\ », ou dans un texte entre guillemets, continue sur la suivante."""
    lignes, debut = [], ''
    for ligne in texte.splitlines():
        debut += ligne
        if _ouvert(debut):
            debut += '\n'
        elif debut.endswith('\\') or re.search(r'(\||&&)\s*$', debut):
            debut = debut.removesuffix('\\').rstrip() + ' '
        else:
            lignes.append(debut)
            debut = ''
    return [*lignes, debut] if debut else lignes


def _options(mots, avec='', sans=''):
    """Les options d'une commande : « -rn », « -k2 » ou « -k 2 ». Rend ({lettre: valeur}, [le reste])."""
    vues, reste, i = {}, [], 0
    while i < len(mots):
        mot = mots[i]
        if mot == '--':
            return vues, reste + mots[i + 1:]
        if len(mot) > 1 and mot[0] == '-' and not (mot[1:].isdigit() and 'n' in avec):
            for j, lettre in enumerate(mot[1:], 2):
                if lettre in avec:
                    if mot[j:]:
                        vues[lettre] = mot[j:]
                    elif i + 1 < len(mots):
                        i += 1
                        vues[lettre] = mots[i]
                    else:
                        raise _Non(f"l'option requiert un argument -- '{lettre}'", 2)
                    break
                if lettre not in sans:
                    raise _Non(f"option invalide -- '{lettre}'", 2)
                vues[lettre] = True
        elif len(mot) > 1 and mot[0] == '-':
            vues['n'] = mot[1:]                                             # head -3
        else:
            reste.append(mot)
        i += 1
    return vues, reste


class Terminal:
    def __init__(self, monde=1):
        self.fichiers, self.dossiers = {}, {'/': 0o755, '/home': 0o755, MAISON: 0o755}      # chemin -> [texte, droits], chemin -> droits
        self.ici, self.code, self.depots = MAISON, 0, {}
        self.variables = {'HOME': MAISON, 'USER': 'toi'}
        contenu, commandes, *ailleurs = MONDES[monde]
        for nom, texte in contenu.items():
            chemin = self.chemin(nom)
            dossier = posixpath.dirname(chemin)
            while dossier not in self.dossiers:
                self.dossiers[dossier] = 0o755
                dossier = posixpath.dirname(dossier)
            self.fichiers[chemin] = [texte, 0o644]
        self.lance(commandes)
        if ailleurs:
            self.depot().partage_avec(ailleurs[0])
        self.code = 0

    # --- les chemins ---

    def chemin(self, nom):
        if nom == '~' or nom.startswith('~/'):
            nom = MAISON + nom[1:]
        return posixpath.normpath(posixpath.join(self.ici, nom))

    def contenu(self, dossier, caches=False):
        debut = dossier.rstrip('/') + '/'
        noms = {c[len(debut):] for c in (*self.fichiers, *self.dossiers) if c.startswith(debut) and c != debut}
        return sorted(n for n in noms if '/' not in n and (caches or n[0] != '.'))

    def lit(self, nom, qui):
        chemin = self.chemin(nom)
        if chemin in self.dossiers:
            raise _Non(f'{qui}: {nom}: est un dossier')
        if chemin not in self.fichiers:
            raise _Non(f'{qui}: {nom}: Aucun fichier ou dossier de ce nom')
        if not self.fichiers[chemin][1] & 0o400:
            raise _Non(f'{qui}: {nom}: Permission non accordée')
        return self.fichiers[chemin][0]

    def ecrit(self, nom, texte, qui='bash', ajoute=False):
        chemin = self.chemin(nom)
        if chemin == '/dev/null':
            return
        if chemin in self.dossiers:
            raise _Non(f'{qui}: {nom}: est un dossier')
        if posixpath.dirname(chemin) not in self.dossiers:
            raise _Non(f'{qui}: {nom}: Aucun fichier ou dossier de ce nom')
        ancien = self.fichiers.setdefault(chemin, ['', 0o644])
        if not ancien[1] & 0o200:
            raise _Non(f'{qui}: {nom}: Permission non accordée')
        ancien[0] = ancien[0] + texte if ajoute else texte

    def sources(self, noms, entree, qui):
        """[(nom, texte)] ; un fichier absent n'empêche pas de lire les suivants."""
        lus = [] if noms else [('', entree)]
        for nom in noms:
            try:
                lus.append((nom, self.lit(nom, qui)))
            except _Non as non:
                self.absents.append(str(non))
        return lus

    # --- une ligne ---

    def mots(self, ligne):
        """Découpe une ligne : ('mot', texte) ou ('signe', texte). Les $noms sont marqués, sauf entre deux « ' »."""
        sortie, mot, dans, i = [], None, '', 0
        while i < len(ligne):
            c = ligne[i]
            if dans == "'" and c != "'":
                mot += c
            elif c == '$' and (trouve := re.compile(r'\$(?:\{(\w+)\}|(\w+|[?@#]))').match(ligne, i)):
                mot = (mot or '') + f'\ue002{trouve[1] or trouve[2]}\ue003'
                i = trouve.end() - 1
            elif c in '\'"' and dans in ('', c):
                dans, mot = ('' if dans else c), mot or ''
            elif dans:
                mot += c
            elif c == '\\' and i + 1 < len(ligne):
                i += 1
                mot = (mot or '') + ligne[i]
            elif c in ' \t':
                if mot is not None:
                    sortie.append(('mot', mot))
                mot = None
            elif c == '#' and mot is None:
                break
            elif mot is None and (trouve := re.compile(r'2>&1|2>>|2>').match(ligne, i)):
                sortie.append(('signe', trouve[0]))
                i = trouve.end() - 1
            elif c in '|&;<>':
                if mot is not None:
                    sortie.append(('mot', mot))
                mot, signe = None, c
                if ligne[i + 1:i + 2] == c and c in '|&>':
                    signe, i = c * 2, i + 1
                sortie.append(('signe', signe))
            else:
                mot = (mot or '') + {'*': ETOILE, '?': POINT}.get(c, c)
            i += 1
        if dans:
            raise _Non('bash: un guillemet n\'est pas refermé', 2)
        if mot is not None:
            sortie.append(('mot', mot))
        return sortie

    def valeur(self, nom):
        return str(self.code) if nom[1] == '?' else self.variables.get(nom[1], '')

    def noms(self, mot):
        """« *.csv » devient les noms qui conviennent ; sans aucun, le mot reste tel quel."""
        simple = mot.replace(ETOILE, '*').replace(POINT, '?')
        if simple == mot:
            return [mot]
        dossier, _, motif = simple.rpartition('/')
        lieu = self.chemin(dossier or ('/' if simple[0] == '/' else '.'))
        trouves = [n for n in self.contenu(lieu, motif[0] == '.') if fnmatch.fnmatchcase(n, motif)] if lieu in self.dossiers else []
        return [f'{dossier}/{n}' if '/' in simple else n for n in trouves] or [simple]

    def lance(self, texte):
        """Toutes les lignes ; rend ce qui s'affiche. Après `set -e`, la première commande qui échoue arrête tout."""
        sortie = []
        for ligne in _suites(texte):
            try:
                self.ligne(self.mots(ligne), sortie)
            except _Non as non:
                sortie.append(f'{non}\n')
                self.code = non.code
            except _Fini as fini:
                self.code = fini.args[0]
                break
        return ''.join(sortie)

    def ligne(self, mots, sortie):
        suite, debut = True, 0
        for i in [i for i, m in enumerate(mots) if m in (('signe', '&&'), ('signe', '||'), ('signe', ';'))] + [len(mots)]:
            if suite and i > debut:
                contraire = mots[debut] == ('mot', '!')                     # « ! grep … » réussit quand grep échoue
                self.tuyau(mots[debut + contraire:i], sortie)
                self.code = int(not self.code) if contraire else self.code
                if self.code and not contraire and self.variables.get('-e') and mots[i:i + 1] not in ([('signe', '&&')], [('signe', '||')]):
                    raise _Fini(self.code)
            if i < len(mots):
                signe = mots[i][1]
                suite = signe == ';' or (self.code == 0) == (signe == '&&')
            debut = i + 1

    def tuyau(self, mots, sortie):
        """« a | b > c » : la sortie de chaque commande est l'entrée de la suivante ; les messages d'erreur vont à l'écran."""
        morceaux, entree = [[]], ''
        for m in mots:
            morceaux.append([]) if m == ('signe', '|') else morceaux[-1].append(m)
        for rang, morceau in enumerate(morceaux):
            args, vers, plaintes, ensemble, i = [], None, None, False, 0
            morceau = [(s, NOM.sub(self.valeur, v)) for s, v in morceau]
            while i < len(morceau):
                sorte, valeur = morceau[i]
                if (sorte, valeur) == ('signe', '2>&1'):
                    ensemble = True
                elif sorte == 'signe':
                    if valeur not in ('<', '>', '>>', '2>', '2>>') or i + 1 == len(morceau) or morceau[i + 1][0] == 'signe':
                        raise _Non(f"bash: erreur de syntaxe près de « {valeur} »", 2)
                    i += 1
                    if valeur == '<':
                        entree = self.lit(self.noms(morceau[i][1])[0], 'bash')
                    elif valeur[0] == '2':
                        plaintes = (self.noms(morceau[i][1])[0], valeur == '2>>')
                    else:
                        vers = (self.noms(morceau[i][1])[0], valeur == '>>')
                else:
                    args += self.noms(valeur)
                i += 1
            if not args and vers is None:
                raise _Non('bash: erreur de syntaxe près de « | »', 2)
            for fichier in (vers, plaintes):
                if fichier and not fichier[1]:
                    self.ecrit(fichier[0], '')                             # vidé avant même que la commande commence
            self.seul = rang == len(morceaux) - 1 and vers is None         # la sortie va à l'écran
            try:
                entree, self.code = self.commande(args, entree) if args else '', 0
            except _Non as non:
                entree, self.code = getattr(non, 'debut', ''), non.code
                if str(non) and ensemble:
                    entree += f'{non}\n'
                elif str(non) and plaintes:
                    self.ecrit(plaintes[0], f'{non}\n', ajoute=True)
                elif str(non):
                    sortie.append(f'{non}\n')
            if vers:
                self.ecrit(vers[0], entree, ajoute=vers[1])
                entree = ''
        sortie.append(entree)

    def commande(self, args, entree):
        nom, *reste = args
        if re.fullmatch(r'\w+=.*', nom, re.S) and not reste:
            self.variables[nom.split('=')[0]] = nom.split('=', 1)[1]
            return ''
        if '/' in nom:
            return self.programme(nom, reste)
        fait = getattr(self, 'c_test' if nom == '[' else 'c_' + nom, None)
        if fait is None:
            raise _Non(f'bash: {nom} : commande introuvable', 127)
        self.absents = []
        try:
            rendu = fait(reste, entree) or ''
            if self.absents:
                non = _Non('\n'.join(self.absents), 2 if nom in ('ls', 'grep') else 1)
                non.debut = rendu
                raise non
            return rendu
        except _Non as non:
            if ': ' not in str(non) and str(non) and nom != 'git':
                raise _Non(f'{nom}: {non}', non.code) from None
            raise

    # --- les commandes ---

    def programme(self, nom, args):
        chemin = self.chemin(nom)
        if chemin not in self.fichiers:
            raise _Non(f'bash: {nom}: Aucun fichier ou dossier de ce nom', 127)
        if not self.fichiers[chemin][1] & 0o100:
            raise _Non(f'bash: {nom}: Permission non accordée', 126)
        return self.c_sh([nom, *args], '')

    def c_sh(self, a, _):
        if not a:
            raise _Non('quel script faut-il lancer ?', 2)
        texte, avant, ici = self.lit(a[0], 'sh'), dict(self.variables), self.ici
        self.variables.update({str(i): v for i, v in enumerate(a)}, **{'#': str(len(a) - 1), '@': ' '.join(a[1:]), '-e': ''})
        sortie, code = [], 0
        try:
            for ligne in _suites(texte):
                try:
                    self.ligne(self.mots(ligne), sortie)
                except _Non as non:
                    sortie.append(f'{non}\n')
                    self.code = non.code
            code = self.code
        except _Fini as fini:
            code = fini.args[0]
        self.variables, self.ici = avant, ici
        if code:
            non = _Non('', code)
            non.debut = ''.join(sortie)
            raise non
        return ''.join(sortie)

    c_bash = c_sh

    def c_set(self, a, _):
        if a not in (['-e'], ['+e']):
            raise _Non('ici, seul « set -e » existe')
        self.variables['-e'] = 'oui' if a == ['-e'] else ''

    def c_exit(self, a, _):
        raise _Fini(int(a[0]) if a else self.code)

    def c_true(self, a, _):
        return ''

    def c_false(self, a, _):
        raise _Non('')

    def c_export(self, a, _):
        for mot in a:
            if '=' in mot:
                self.variables[mot.split('=')[0]] = mot.split('=', 1)[1]

    def c_test(self, a, _):
        """« test -f a.txt » ou « [ -f a.txt ] » : rien à l'écran, seulement un code."""
        a = a[:-1] if a[-1:] == [']'] else a
        if len(a) == 2 and a[0] in ('-f', '-d', '-e', '-s', '-x', '-n', '-z'):
            chemin = self.chemin(a[1])
            fichier = self.fichiers.get(chemin)
            vrai = {'-f': fichier is not None, '-d': chemin in self.dossiers, '-e': fichier is not None or chemin in self.dossiers, '-s': bool(fichier and fichier[0]),
                    '-x': bool(fichier and fichier[1] & 0o100), '-n': bool(a[1]), '-z': not a[1]}[a[0]]
        elif len(a) == 3 and a[1] in ('=', '!='):
            vrai = (a[0] == a[2]) == (a[1] == '=')
        elif len(a) == 3 and a[1] in ('-eq', '-ne', '-lt', '-le', '-gt', '-ge') and all(re.fullmatch(r'-?\d+', n) for n in a[::2]):
            vrai = getattr(int(a[0]), f'__{a[1][1:]}__')(int(a[2]))
        else:
            raise _Non('test : essaie « test -f fichier », « test a = b » ou « test 2 -lt 3 »', 2)
        if not vrai:
            raise _Non('')

    def c_echo(self, a, _):
        return ' '.join(a[1:]) if a[:1] == ['-n'] else ' '.join(a) + '\n'

    def c_pwd(self, a, _):
        return self.ici + '\n'

    def c_cd(self, a, _):
        vers = self.chemin(a[0] if a else '~')
        if vers not in self.dossiers:
            raise _Non(f"bash: cd: {a[0]}: {'N’est pas un dossier' if vers in self.fichiers else 'Aucun fichier ou dossier de ce nom'}")
        self.ici = vers

    def droits(self, chemin):
        mode = self.dossiers.get(chemin) or self.fichiers[chemin][1]
        return ('d' if chemin in self.dossiers else '-') + ''.join(l if mode >> (8 - i) & 1 else '-' for i, l in enumerate('rwxrwxrwx'))

    def c_ls(self, a, _):
        o, noms = _options(a, sans='la1h')
        sortie = []
        for nom in noms or ['.']:
            chemin = self.chemin(nom)
            if chemin not in self.dossiers and chemin not in self.fichiers:
                self.absents.append(f"ls: impossible d'accéder à '{nom}': Aucun fichier ou dossier de ce nom")
                continue
            dedans = ([(n, posixpath.join(chemin, n)) for n in self.contenu(chemin, 'a' in o)] if chemin in self.dossiers else [(nom, chemin)])
            if len(noms) > 1 and chemin in self.dossiers:
                sortie.append(f'{nom}:')
            if 'l' in o:
                sortie += [f'{self.droits(c)} toi {len(self.fichiers[c][0].encode()) if c in self.fichiers else 4096:>5} {n}' for n, c in dedans]
            elif dedans:
                sortie += ['  '.join(n for n, _ in dedans)] if self.seul and '1' not in o else [n for n, _ in dedans]
        return _texte(sortie)

    def c_cat(self, a, entree):
        o, noms = _options(a, sans='n')
        texte = ''.join(t for _, t in self.sources(noms, entree, 'cat'))
        return _texte(f'{i:6}\t{l}' for i, l in enumerate(_lignes(texte), 1)) if 'n' in o else texte

    def c_touch(self, a, _):
        for nom in a:
            if self.chemin(nom) not in self.dossiers:
                self.ecrit(nom, '', 'touch', ajoute=True)

    def c_mkdir(self, a, _):
        o, noms = _options(a, sans='p')
        for nom in noms:
            chemin = self.chemin(nom)
            if chemin in self.dossiers or chemin in self.fichiers:
                if 'p' in o and chemin in self.dossiers:
                    continue
                raise _Non(f"mkdir: impossible de créer le dossier « {nom} »: Le fichier existe")
            manquants = [chemin]
            while posixpath.dirname(manquants[-1]) not in self.dossiers:
                manquants.append(posixpath.dirname(manquants[-1]))
            if len(manquants) > 1 and 'p' not in o:
                raise _Non(f"mkdir: impossible de créer le dossier « {nom} »: Aucun fichier ou dossier de ce nom")
            self.dossiers.update(dict.fromkeys(manquants, 0o755))

    def arrivee(self, qui, noms):
        """Pour cp et mv : [(source, arrivée)]."""
        if len(noms) < 2:
            raise _Non(f'{qui}: il faut une source et une arrivée')
        vers = self.chemin(noms[-1])
        if len(noms) > 2 and vers not in self.dossiers:
            raise _Non(f"{qui}: la cible '{noms[-1]}' n'est pas un dossier")
        paires = []
        for nom in noms[:-1]:
            de = self.chemin(nom)
            if de not in self.fichiers and de not in self.dossiers:
                raise _Non(f"{qui}: impossible d'évaluer '{nom}': Aucun fichier ou dossier de ce nom")
            paires.append((nom, de, posixpath.join(vers, posixpath.basename(de)) if vers in self.dossiers else vers))
        if posixpath.dirname(paires[0][2]) not in self.dossiers:
            raise _Non(f"{qui}: impossible de créer '{noms[-1]}': Aucun fichier ou dossier de ce nom")
        return paires

    def dedans(self, chemin):
        return [c for c in (*self.dossiers, *self.fichiers) if c == chemin or c.startswith(chemin + '/')]

    def c_cp(self, a, _):
        o, noms = _options(a, sans='r')
        for nom, de, vers in self.arrivee('cp', noms):
            if de in self.dossiers and 'r' not in o:
                raise _Non(f"cp: -r non spécifié ; omission du dossier '{nom}'")
            for c in self.dedans(de):
                if c in self.dossiers:
                    self.dossiers[vers + c[len(de):]] = self.dossiers[c]
                else:
                    self.fichiers[vers + c[len(de):]] = list(self.fichiers[c])

    def c_mv(self, a, _):
        for _nom, de, vers in self.arrivee('mv', _options(a)[1]):
            if de == vers:
                raise _Non('mv: la source et la cible sont le même fichier')
            for c in self.dedans(de):
                ou = self.dossiers if c in self.dossiers else self.fichiers
                ou[vers + c[len(de):]] = ou.pop(c)

    def c_rm(self, a, _):
        o, noms = _options(a, sans='rf')
        for nom in noms:
            chemin = self.chemin(nom)
            if chemin in self.dossiers and 'r' not in o:
                raise _Non(f"rm: impossible de supprimer '{nom}': est un dossier")
            if not self.dedans(chemin) and 'f' not in o:
                raise _Non(f"rm: impossible de supprimer '{nom}': Aucun fichier ou dossier de ce nom")
            if self.ici == chemin or self.ici.startswith(chemin.rstrip('/') + '/'):
                raise _Non(f"rm: refus de supprimer le dossier où tu te trouves: '{nom}'")
            for c in self.dedans(chemin):
                (self.dossiers if c in self.dossiers else self.fichiers).pop(c)

    def c_rmdir(self, a, _):
        for nom in a:
            if len(self.dedans(self.chemin(nom))) != 1:
                raise _Non(f"rmdir: impossible de supprimer '{nom}': Le dossier n'est pas vide")
            self.dossiers.pop(self.chemin(nom))

    def c_chmod(self, a, _):
        if len(a) < 2:
            raise _Non('chmod: il faut des droits, puis un fichier')
        for nom in a[1:]:
            chemin = self.chemin(nom)
            if chemin not in self.fichiers and chemin not in self.dossiers:
                raise _Non(f"chmod: impossible d'accéder à '{nom}': Aucun fichier ou dossier de ce nom")
            mode = self.dossiers.get(chemin) or self.fichiers[chemin][1]
            if re.fullmatch('[0-7]{3}', a[0]):
                mode = int(a[0], 8)
            elif trouve := re.fullmatch(r'([ugoa]*)([+-])([rwx]+)', a[0]):
                qui = trouve[1].replace('a', 'ugo') or 'ugo'
                bits = sum({'r': 4, 'w': 2, 'x': 1}[d] << {'u': 6, 'g': 3, 'o': 0}[q] for q in set(qui) for d in set(trouve[3]))
                mode = mode | bits if trouve[2] == '+' else mode & ~bits
            else:
                raise _Non(f"chmod: droits invalides: '{a[0]}'")
            if chemin in self.dossiers:
                self.dossiers[chemin] = mode
            else:
                self.fichiers[chemin][1] = mode

    def c_head(self, a, entree):
        o, noms = _options(a, avec='n')
        return ''.join(_texte(_lignes(t)[:int(o.get('n', 10))]) for _, t in self.sources(noms, entree, 'head'))

    def c_tail(self, a, entree):
        o, noms = _options(a, avec='n')
        n = str(o.get('n', 10))
        return ''.join(_texte(_lignes(t)[int(n[1:]) - 1:] if n[0] == '+' else _lignes(t)[-int(n):] if int(n) else []) for _, t in self.sources(noms, entree, 'tail'))

    def c_wc(self, a, entree):
        o, noms = _options(a, sans='lwc')
        lots = [(n, (t.count('\n'), len(t.split()), len(t.encode()))) for n, t in self.sources(noms, entree, 'wc')]
        if len(lots) > 1:
            lots.append(('total', tuple(map(sum, zip(*(c for _, c in lots))))))
        return _texte(' '.join([str(c) for lettre, c in zip('lwc', compte) if lettre in o or not o] + [n] * bool(n)) for n, compte in lots)

    def c_grep(self, a, entree):
        o, reste = _options(a, sans='ivcnlrEq')
        if not reste:
            raise _Non('grep: quel motif faut-il chercher ?', 2)
        motif, noms = reste[0], reste[1:]
        if 'r' in o:
            racine = noms or ['.']
            noms = [posixpath.join(n, posixpath.relpath(c, self.chemin(n))) if c != self.chemin(n) else n
                    for n in racine for c in sorted(self.dedans(self.chemin(n))) if c in self.fichiers and '/.git' not in c]
        try:
            cherche = re.compile(_motif(motif, 'E' in o), re.I if 'i' in o else 0)
        except re.error:
            raise _Non('grep: motif invalide', 2) from None
        sortie, trouve = [], False
        for nom, texte in self.sources(noms, entree, 'grep'):
            avant = f'{nom}:' if len(noms) > 1 or 'r' in o else ''
            bons = [(i, l) for i, l in enumerate(_lignes(texte), 1) if bool(cherche.search(l)) != ('v' in o)]
            trouve |= bool(bons)
            if 'l' in o:
                sortie += [nom] * bool(bons)
            elif 'c' in o:
                sortie.append(f'{avant}{len(bons)}')
            else:
                sortie += [avant + (f'{i}:' if 'n' in o else '') + l for i, l in bons]
        if 'q' in o:
            sortie = []
        if not trouve:
            non = _Non('\n'.join(self.absents), 1)
            non.debut = _texte(sortie)
            raise non
        return _texte(sortie)

    def c_sort(self, a, entree):
        o, noms = _options(a, avec='tk', sans='nru')

        def cle(ligne):
            if 'k' in o:
                champs = ligne.split(o.get('t')) if 't' in o else ligne.split()
                k = int(str(o['k']).split(',')[0])
                ligne = champs[k - 1] if k <= len(champs) else ''
            if 'n' in o:
                trouve = re.match(r'\s*-?\d+(?:\.\d+)?', ligne)
                return float(trouve[0]) if trouve else 0.0
            return ligne
        lignes = sorted((l for _, t in self.sources(noms, entree, 'sort') for l in _lignes(t)), key=lambda l: (cle(l), l), reverse='r' in o)
        return _texte(dict.fromkeys(lignes) if 'u' in o else lignes)

    def c_uniq(self, a, entree):
        o, noms = _options(a, sans='c')
        lots = []
        for ligne in [l for _, t in self.sources(noms[:1], entree, 'uniq') for l in _lignes(t)]:
            if lots and lots[-1][1] == ligne:
                lots[-1][0] += 1
            else:
                lots.append([1, ligne])
        return _texte(f'{n:7} {l}' if 'c' in o else l for n, l in lots)

    def c_cut(self, a, entree):
        o, noms = _options(a, avec='df')
        if 'f' not in o:
            raise _Non('cut: il faut dire quelles colonnes garder', 2)
        signe, sortie = o.get('d', '\t'), []
        for _, texte in self.sources(noms, entree, 'cut'):
            for ligne in _lignes(texte):
                champs = ligne.split(signe)
                voulus = set()
                for k in o['f'].split(','):                                # 2, 1-3 ou 2-
                    un, tiret, deux = k.partition('-')
                    voulus |= set(range(int(un or 1), int(deux or len(champs)) + 1 if tiret else int(un) + 1))
                sortie.append(signe.join(c for k, c in enumerate(champs, 1) if k in voulus) if len(champs) > 1 else ligne)
        return _texte(sortie)

    def c_sed(self, a, entree):
        o, reste = _options(a, sans='i')
        ordre = re.fullmatch(r's(.)((?:\\.|(?!\1).)*)\1((?:\\.|(?!\1).)*)\1(g?)', reste[0]) if reste else None
        if ordre is None:
            raise _Non('sed: ici, seul « s/avant/après/ » existe')
        rendu, avant, apres = '', _motif(ordre[2]), re.sub(r'\\([^0-9])', r'\1', ordre[3])
        for nom, texte in self.sources(reste[1:], entree, 'sed'):
            neuf = _texte(re.sub(avant, apres, l, count=0 if ordre[4] else 1) for l in _lignes(texte))
            if 'i' in o:
                self.ecrit(nom, neuf, 'sed')
            else:
                rendu += neuf
        return rendu

    def c_find(self, a, _):
        lieu = a[0] if a and a[0][0] != '-' else '.'
        reste = a[1:] if a and a[0][0] != '-' else a
        if len(reste) % 2 or any(o not in ('-name', '-type') for o in reste[::2]):
            raise _Non('find: ici, seuls -name et -type existent')
        voulu, racine = dict(zip(reste[::2], reste[1::2])), self.chemin(lieu)
        if not self.dedans(racine):
            raise _Non(f"find: '{lieu}': Aucun fichier ou dossier de ce nom")
        sortie = []
        for c in sorted(self.dedans(racine)):
            if fnmatch.fnmatchcase(posixpath.basename(c), voulu.get('-name', '*')) and voulu.get('-type', 'fd').find('d' if c in self.dossiers else 'f') >= 0:
                sortie.append(lieu if c == racine else posixpath.join(lieu, posixpath.relpath(c, racine)))
        return _texte(sortie)

    def c_python3(self, a, _):
        """Lance un programme du dossier. Une erreur affiche sa dernière ligne et rend le code 1."""
        if not a:
            raise _Non('python3: quel programme faut-il lancer ?', 2)
        chemin, sortie = self.chemin(a[0]), io.StringIO()
        texte, dossier = self.lit(a[0], 'python3'), posixpath.dirname(chemin)
        code, message = 0, ''
        voisins = {posixpath.basename(c)[:-3]: f[0] for c, f in self.fichiers.items() if posixpath.dirname(c) == dossier and c.endswith('.py')}
        with contextlib.redirect_stdout(sortie):
            try:
                _execute(texte, voisins, '__main__', lambda nom, mode='r', **_: self.ouvre(nom, mode))
            except (Exception, SystemExit) as fin:
                if isinstance(fin, SystemExit):
                    code = fin.code if isinstance(fin.code, int) else int(fin.code is not None)
                else:
                    code, message = 1, f'{type(fin).__name__}: {fin}'.rstrip(': ')
        if code:
            non = _Non(message, code)
            non.debut = sortie.getvalue()
            raise non
        return sortie.getvalue()

    c_python = c_python3

    def ouvre(self, nom, mode):
        """`open`, pour un programme du dossier : il ne voit que les fichiers du petit terminal."""
        chemin = self.chemin(nom)
        if mode[0] in 'ra' and chemin not in self.fichiers and mode[0] == 'r':
            raise FileNotFoundError(f"[Errno 2] No such file or directory: '{nom}'")
        avant = self.fichiers.get(chemin, [''])[0] if mode[0] in 'ra' else ''
        page = io.StringIO(avant)
        if mode[0] != 'r':
            page.seek(0, 2)
            self.ecrit(nom, avant)
            ferme = page.close
            page.close = lambda: (self.ecrit(nom, page.getvalue()) if not page.closed else None, ferme())[0]
        return page

    # --- git ---

    def depot(self):
        lieu = self.ici
        while lieu not in self.depots:
            if lieu == '/':
                raise _Non('fatal : ni ceci ni aucun de ses dossiers parents n\'est un dépôt git : .git', 128)
            lieu = posixpath.dirname(lieu)
        return self.depots[lieu]

    def c_git(self, a, _):
        if not a:
            raise _Non('git: que faut-il faire ? init, status, add, commit, log…')
        if a[0] == 'init':
            neuf = self.ici not in self.depots
            self.depots.setdefault(self.ici, Depot(self, self.ici))
            for dossier in ('.git', '.git/hooks'):
                self.dossiers[posixpath.join(self.ici, dossier)] = 0o755
            return f"Dépôt Git {'vide ' if neuf else 'existant ré'}initialisé dans {self.ici}/.git/\n"
        fait = getattr(Depot, 'g_' + a[0].replace('-', '_'), None)
        if fait is None:
            raise _Non(f"git : '{a[0]}' n'est pas une commande git.")
        depot = self.depot()
        depot.dit = ''
        rendu = fait(depot, [m for m in a[1:] if m != '-q']) or ''
        return depot.dit if '-q' in a else rendu                             # `-q` fait taire Git, pas le crochet


def _execute(texte, voisins, nom, ouvre):
    """Un programme du terminal, qui peut importer ses voisins."""
    vrai = __import__

    def importe(module, *reste, **options):
        if module in voisins:
            import types
            fait = types.ModuleType(module)
            fait.__dict__.update(_execute(voisins[module], voisins, module, ouvre))
            return fait
        return vrai(module, *reste, **options)
    espace = {'__name__': nom, '__builtins__': {**vars(builtins), '__import__': importe, 'open': ouvre}}
    builtins.exec(builtins.compile(texte, 'programme.py', 'exec', dont_inherit=True), espace)
    return espace


# --- Git ----------------------------------------------------------------------------------------------------------------

def fusionne(base, a, b, nom):
    """Fusion ligne par ligne : (lignes, y a-t-il un conflit). Un côté qui n'a pas changé laisse passer l'autre."""
    def suit(autre):
        blocs = difflib.SequenceMatcher(None, base, autre, autojunk=False).get_matching_blocks()
        return {m.a + k: m.b + k for m in blocs for k in range(m.size)}
    la, lb, sortie, conflit, i, ja, jb = suit(a), suit(b), [], False, 0, 0, 0
    for k in [k for k in range(len(base)) if k in la and k in lb] + [None]:
        x, y = (a[ja:la[k]], b[jb:lb[k]]) if k is not None else (a[ja:], b[jb:])
        z = base[i:k] if k is not None else base[i:]
        if x == z or x == y:
            sortie += y
        elif y == z:
            sortie += x
        else:
            conflit = True
            sortie += ['<<<<<<< HEAD', *x, '=======', *y, f'>>>>>>> {nom}']
        if k is not None:
            sortie.append(base[k])
            i, ja, jb = k + 1, la[k] + 1, lb[k] + 1
    return sortie, conflit


class Depot:
    """Un commit garde une photo complète des fichiers suivis : {nom: texte}, avec son message et ses parents."""

    def __init__(self, terminal, racine, commits=None, distant=None):
        self.t, self.racine = terminal, racine
        self.commits, self.branches, self.branche = commits if commits is not None else {}, {}, 'main'
        self.index, self.fusion, self.conflits = {}, None, set()      # la zone de préparation ; la branche en cours de fusion
        self.distant, self.vu = distant, {}                  # le dépôt partagé : {branche: commit}, et ce que l'on en sait

    # --- lire ---

    def tete(self):
        return self.branches.get(self.branche)

    def photo(self, commit):
        return dict(self.commits[commit][2]) if commit else {}

    def ignore(self, nom):
        motifs = _lignes(self.t.fichiers.get(f'{self.racine}/.gitignore', [''])[0])
        return any(nom == m or nom.startswith(m.rstrip('/') + '/') or fnmatch.fnmatchcase(posixpath.basename(nom), m)
                   for m in map(str.strip, motifs) if m and m[0] != '#')

    def travail(self):
        debut = self.racine + '/'
        return {c[len(debut):]: f[0] for c, f in self.t.fichiers.items() if c.startswith(debut) and not c.startswith(debut + '.git/')}

    def pose(self, avant, apres):
        """Met les fichiers du dossier dans l'état `apres`."""
        for nom in avant.keys() - apres.keys():
            self.t.fichiers.pop(f'{self.racine}/{nom}', None)
        for nom, texte in apres.items():
            chemin = f'{self.racine}/{nom}'
            dossier = posixpath.dirname(chemin)
            while dossier not in self.t.dossiers:
                self.t.dossiers[dossier] = 0o755
                dossier = posixpath.dirname(dossier)
            self.t.fichiers.setdefault(chemin, ['', 0o644])[0] = texte

    def ancetres(self, commit):
        vus, reste = [], [commit] if commit else []
        while reste:
            c = reste.pop(0)
            if c not in vus:
                vus.append(c)
                reste += self.commits[c][0]
        return vus

    def trouve(self, nom):
        """Une branche, origin/main, HEAD, HEAD~2 ou le début d'un numéro."""
        base, _, recule = nom.partition('~')
        commit = self.tete() if base == 'HEAD' else self.branches.get(base) or self.vu.get(base.removeprefix('origin/') if base.startswith('origin/') else '')
        if commit is None and len(base) >= 4:
            commit = next((c for c in self.commits if c.startswith(base)), None)
        for _ in range(int(recule or 1) if '~' in nom else 0):
            commit = (self.commits[commit][0] or [None])[0] if commit else None
        if commit is None:
            raise _Non(f"fatal : référence inconnue : {nom}", 128)
        return commit

    def noms(self, demandes, connus):
        """Les fichiers visés par « . », un dossier ou un nom."""
        voulus = []
        for demande in demandes:
            chemin = self.t.chemin(demande)
            relatif = '' if chemin == self.racine else posixpath.relpath(chemin, self.racine)
            bons = [n for n in connus if not relatif or n == relatif or n.startswith(relatif + '/')]
            if not bons and relatif:
                raise _Non(f"fatal : le chemin '{demande}' ne correspond à aucun fichier", 128)
            voulus += bons
        return voulus

    # --- écrire ---

    def enregistre(self, message, parents, photo):
        numero = f'{zlib.crc32(repr((list(parents), message, sorted(photo.items()))).encode()):08x}'[:7]
        self.commits[numero] = (tuple(parents), message, dict(photo))
        self.branches[self.branche] = numero
        return numero

    def changements(self, avant, apres):
        for nom in sorted(avant.keys() | apres.keys()):
            if avant.get(nom) != apres.get(nom):
                yield 'nouveau fichier' if nom not in avant else 'supprimé' if nom not in apres else 'modifié', nom

    def g_status(self, a):
        o, _ = _options(a, sans='s')
        photo, travail = self.photo(self.tete()), self.travail()
        prets = list(self.changements(photo, self.index))
        suivis = {n: t for n, t in travail.items() if n in self.index}
        reste = [(q, n) for q, n in self.changements(self.index, suivis) if n not in self.conflits]
        neufs = [n for n in sorted(travail) if n not in self.index and not self.ignore(n)]
        if 's' in o:
            lettre = {'nouveau fichier': 'A', 'modifié': 'M', 'supprimé': 'D'}
            un, deux = {n: lettre[q] for q, n in prets}, {n: lettre[q] for q, n in reste}
            un.update(dict.fromkeys(self.conflits, 'U'))
            deux.update(dict.fromkeys(self.conflits, 'U'))
            return _texte([f"{un.get(n, ' ')}{deux.get(n, ' ')} {n}" for n in sorted({*un, *deux})] + [f'?? {n}' for n in neufs])
        sortie = [f'Sur la branche {self.branche}']
        if self.distant is not None and self.branche in self.vu:
            devant = len(set(self.ancetres(self.tete())) - set(self.ancetres(self.vu[self.branche])))
            derriere = len(set(self.ancetres(self.vu[self.branche])) - set(self.ancetres(self.tete())))
            sortie.append(f"Votre branche et 'origin/{self.branche}' ont divergé." if devant and derriere else
                          f"Votre branche est en avance sur 'origin/{self.branche}' de {devant} commit{'s' * (devant > 1)}." if devant else
                          f"Votre branche est en retard sur 'origin/{self.branche}' de {derriere} commit{'s' * (derriere > 1)}." if derriere else
                          f"Votre branche est à jour avec 'origin/{self.branche}'.")
        if self.tete() is None:
            sortie.append('Aucun commit')
        if self.fusion:
            sortie.append('Vous êtes en train de fusionner.')
        for titre, lot in (('Modifications qui seront validées :', [f'{q} : {n}' for q, n in prets]),
                           ('Chemins non fusionnés :', [f'modifié des deux côtés : {n}' for n in sorted(self.conflits)]),
                           ('Modifications qui ne seront pas validées :', [f'{q} : {n}' for q, n in reste]), ('Fichiers non suivis :', neufs)):
            if lot:
                sortie += [titre, *('  ' + n for n in lot)]
        if not (prets or reste or neufs or self.fusion):
            sortie.append('rien à valider, la copie de travail est propre')
        return _texte(sortie)

    def g_add(self, a):
        if not a:
            raise _Non('Rien de spécifié, rien n\'a été ajouté.')
        travail = self.travail()
        tout = '.' if a in (['-A'], ['--all']) else None
        voulus = self.noms([self.racine] if tout else a, {**travail, **self.index})
        self.conflits -= set(voulus)
        for nom in voulus:
            if nom in travail and (nom in self.index or not self.ignore(nom)):
                self.index[nom] = travail[nom]
            elif nom not in travail:
                self.index.pop(nom, None)
            elif nom in a:
                raise _Non('Les chemins suivants sont ignorés par un de vos fichiers .gitignore :\n' + nom)

    def g_rm(self, a):
        garde = '--cached' in a
        for nom in self.noms([m for m in a if m != '--cached'], self.index):
            self.index.pop(nom)
            if not garde:
                self.t.fichiers.pop(f'{self.racine}/{nom}', None)

    def crochet(self):
        """Lance .git/hooks/pre-commit avant un commit. S'il échoue, rien n'est enregistré."""
        chemin = f'{self.racine}/.git/hooks/pre-commit'
        if chemin not in self.t.fichiers:
            return ''
        if not self.t.fichiers[chemin][1] & 0o100:
            return "aide : le crochet pre-commit est ignoré, car il n'est pas exécutable.\n"
        ici, self.t.ici = self.t.ici, self.racine
        try:
            return self.t.c_sh([chemin], '')
        finally:
            self.t.ici = ici

    def g_commit(self, a):
        libre, a = '--no-verify' in a, [m for m in a if m != '--no-verify']
        tout = bool(a) and a[0] in ('-am', '-a')
        message = a[a.index(m) + 1] if (m := next((x for x in a if x in ('-m', '-am')), None)) and a.index(m) + 1 < len(a) else ''
        if not message:
            raise _Non('Abandon de la validation dû à un message de validation vide.')
        if tout:
            travail = self.travail()
            self.index = {n: travail[n] for n in self.index if n in travail}
            self.conflits.clear()
        if self.conflits:
            raise _Non('erreur : impossible de valider, des fichiers ne sont pas fusionnés :\n  ' + '\n  '.join(sorted(self.conflits)), 128)
        if self.index == self.photo(self.tete()) and not self.fusion:
            raise _Non(self.g_status([]).rstrip('\n'))
        avant = self.dit = '' if libre else self.crochet()
        parents = [c for c in (self.tete(), self.fusion) if c]
        racine, self.fusion = not parents, None
        change = len(list(self.changements(self.photo(self.tete()), self.index)))
        numero = self.enregistre(message, parents, self.index)
        return avant + f"[{self.branche}{' (commit racine)' * racine} {numero}] {message}\n {change} fichier{'s' * (change > 1)} modifié{'s' * (change > 1)}\n"

    def g_log(self, a):
        court = '--oneline' in a
        nombre = next((int(m[1:]) for m in a if re.fullmatch(r'-\d+', m)), None)
        noms = [m for m in a if m[0] != '-']
        if self.tete() is None:
            raise _Non(f"fatal : votre branche actuelle '{self.branche}' ne contient encore aucun commit", 128)
        depart = self.trouve(noms.pop(0)) if noms and self.t.chemin(noms[0]) not in self.t.fichiers else self.tete()
        sortie = []
        for c in self.ancetres(depart):
            parents, message, photo = self.commits[c]
            if noms and all(photo.get(n) == self.photo(parents[0] if parents else None).get(n) for n in noms):
                continue
            sortie += [f'{c} {message}'] if court else [f'commit {c}', '', f'    {message}', '']
            if nombre and len(sortie) == nombre * (1 if court else 4):
                break
        return _texte(sortie[:-1] if sortie and not court else sortie)

    def ecarts(self, avant, apres, noms):
        sortie = []
        for quoi, nom in self.changements(avant, apres):
            if noms and nom not in noms:
                continue
            lignes = difflib.unified_diff(_lignes(avant.get(nom, '')), _lignes(apres.get(nom, '')),
                                          '/dev/null' if quoi == 'nouveau fichier' else f'a/{nom}', '/dev/null' if quoi == 'supprimé' else f'b/{nom}', lineterm='')
            sortie += lignes
        return _texte(sortie)

    def g_diff(self, a):
        pret = '--staged' in a or '--cached' in a
        reste, commits, noms = [m for m in a if m[0] != '-'], [], []
        for mot in reste:
            try:
                commits.append(self.trouve(mot))
            except _Non:
                noms += self.noms([mot], {**self.index, **self.travail()})
        if len(commits) == 2:
            return self.ecarts(self.photo(commits[0]), self.photo(commits[1]), noms)
        if pret:
            return self.ecarts(self.photo(commits[0] if commits else self.tete()), self.index, noms)
        travail = {n: t for n, t in self.travail().items() if n in self.index}
        return self.ecarts(self.photo(commits[0]) if commits else self.index, travail, noms)

    def g_show(self, a):
        nom, _, fichier = (a[0] if a else 'HEAD').partition(':')
        commit = self.trouve(nom)
        parents, message, photo = self.commits[commit]
        if fichier:
            if fichier not in photo:
                raise _Non(f"fatal : le chemin '{fichier}' n'existe pas dans '{nom}'", 128)
            return photo[fichier]
        return f'commit {commit}\n\n    {message}\n\n' + self.ecarts(self.photo(parents[0] if parents else None), photo, [])

    def g_restore(self, a):
        if '-s' in a[:-1]:                                                  # « -s HEAD~1 » comme « --source=HEAD~1 »
            k = a.index('-s')
            a = [*a[:k], '--source=' + a[k + 1], *a[k + 2:]]
        source = next((m.split('=', 1)[1] for m in a if m.startswith('--source=')), None)
        photo = self.photo(self.trouve(source)) if source else None
        noms = [m for m in a if m[0] != '-']
        if '--staged' in a:
            avant = photo if photo is not None else self.photo(self.tete())
            for nom in self.noms(noms, {**avant, **self.index}):
                if nom in avant:
                    self.index[nom] = avant[nom]
                else:
                    self.index.pop(nom, None)
            return
        avant = photo if photo is not None else self.index
        self.pose({}, {nom: avant[nom] for nom in self.noms(noms, avant)})

    def g_revert(self, a):
        commit = self.trouve(next(m for m in a if m[0] != '-'))
        parents, message, photo = self.commits[commit]
        avant, neuf = self.photo(parents[0] if parents else None), self.photo(self.tete())
        for _, nom in self.changements(avant, photo):
            lignes, conflit = fusionne(_lignes(photo.get(nom, '')), _lignes(neuf.get(nom, '')), _lignes(avant.get(nom, '')), commit)
            if conflit:
                raise _Non(f'erreur : impossible d\'annuler {commit}… {message}')
            if nom in avant:
                neuf[nom] = _texte(lignes)
            else:
                neuf.pop(nom, None)
        self.pose(self.index, neuf)
        self.index = neuf
        titre = f'Revert "{message}"'
        return f'[{self.branche} {self.enregistre(titre, [self.tete()], neuf)}] {titre}\n'

    # --- les branches ---

    def g_branch(self, a):
        if a[:1] in (['-d'], ['-D']):
            if a[1] not in self.branches:
                raise _Non(f"erreur : branche '{a[1]}' non trouvée.")
            if a[1] == self.branche:
                raise _Non(f"erreur : impossible de supprimer la branche '{a[1]}' : tu es dessus")
            if a[0] == '-d' and self.branches[a[1]] not in self.ancetres(self.tete()):
                raise _Non(f"erreur : la branche '{a[1]}' n'est pas totalement fusionnée.")
            return f'Branche {a[1]} supprimée (précédemment {self.branches.pop(a[1])}).\n'
        if a:
            if a[0] in self.branches:
                raise _Non(f"fatal : une branche nommée '{a[0]}' existe déjà", 128)
            self.branches[a[0]] = self.trouve(a[1] if len(a) > 1 else 'HEAD')
            return None
        return _texte(('* ' if n == self.branche else '  ') + n for n in sorted({*self.branches, self.branche}))

    def g_switch(self, a):
        neuve = a[:1] == ['-c']
        nom = a[-1] if a else ''
        if neuve:
            if nom in self.branches:
                raise _Non(f"fatal : une branche nommée '{nom}' existe déjà", 128)
            if self.tete():
                self.branches[nom] = self.tete()
            self.branche = nom
            return f"Basculement sur la nouvelle branche '{nom}'\n"
        if nom not in self.branches and nom in self.vu:
            self.branches[nom] = self.vu[nom]
        if nom not in self.branches:
            raise _Non(f'fatal : référence invalide : {nom}', 128)
        if nom == self.branche:
            return f"Déjà sur '{nom}'\n"
        avant, apres, travail = self.photo(self.tete()), self.photo(self.branches[nom]), self.travail()
        touches = {n for _, n in self.changements(avant, apres)}
        genes = [n for n in sorted(touches) if travail.get(n) != avant.get(n) or self.index.get(n) != avant.get(n)]
        if genes:
            raise _Non('erreur : vos modifications locales seraient écrasées :\n  ' + '\n  '.join(genes) + '\nValidez-les avant de changer de branche.')
        garde = {n: t for n, t in self.index.items() if n not in touches}
        self.pose({n: '' for n in touches}, {n: apres[n] for n in touches if n in apres})
        self.index, self.branche = {**garde, **{n: apres[n] for n in touches if n in apres}}, nom
        return f"Basculement sur la branche '{nom}'\n"

    def g_checkout(self, a):
        if a[:1] == ['-b']:
            return self.g_switch(['-c', *a[1:]])
        return self.g_restore(a[1:]) if a[:1] == ['--'] else self.g_switch(a)

    def g_merge(self, a):
        if a == ['--abort']:
            if not self.fusion:
                raise _Non("fatal : il n'y a pas de fusion à abandonner", 128)
            photo = self.photo(self.tete())
            self.pose(self.index, photo)
            self.index, self.fusion = photo, None
            self.conflits.clear()
            return None
        if not a:
            raise _Non('fatal : quelle branche faut-il fusionner ?', 128)
        autre, moi = self.trouve(a[0]), self.tete()
        if self.fusion:
            raise _Non('erreur : une fusion est déjà en cours.', 128)
        if self.index != self.photo(moi) or any(self.travail().get(n) != t for n, t in self.index.items()):
            raise _Non('erreur : vos modifications locales seraient écrasées par la fusion.\nValidez-les avant de fusionner.')
        miens = self.ancetres(moi)
        if autre in miens:
            return 'Déjà à jour.\n'
        photo = self.photo(autre)
        if moi in self.ancetres(autre):
            self.pose(self.index, photo)
            self.index, self.branches[self.branche] = photo, autre
            return f'Mise à jour {moi}..{autre}\nAvance rapide\n'
        commun = next(c for c in self.ancetres(autre) if c in miens)
        base, a_moi, neuf, conflits, sortie = self.photo(commun), self.photo(moi), {}, [], []
        for nom in sorted({*base, *a_moi, *photo}):
            x, y, z = a_moi.get(nom), photo.get(nom), base.get(nom)
            if x == y or y == z:
                rendu = x
            elif x == z:
                rendu = y
            else:
                sortie.append(f'Fusion automatique de {nom}')
                lignes, conflit = fusionne(_lignes(z or ''), _lignes(x or ''), _lignes(y or ''), a[0])
                rendu = _texte(lignes)
                if conflit:
                    conflits.append(nom)
                    sortie.append(f'CONFLIT (contenu) : Conflit de fusion dans {nom}')
            if rendu is not None:
                neuf[nom] = rendu
        self.pose(self.index, neuf)
        self.index = neuf
        if conflits:
            self.fusion, self.conflits = autre, set(conflits)
            self.index.update({n: a_moi[n] for n in conflits if n in a_moi})
            raise _Non('\n'.join([*sortie, 'La fusion automatique a échoué ; réglez les conflits et validez le résultat.']))
        self.enregistre(f"Merge branch '{a[0]}'", [moi, autre], neuf)
        return _texte([*sortie, "Fusion par la stratégie 'ort'."])

    # --- le dépôt partagé ---

    def partage_avec(self, autres):
        """Toutes les branches sont partagées, puis une collègue ajoute ses commits : [(message, {nom: texte})]."""
        self.distant, moi, main = {'main': self.branches['main']}, self.branche, self.branches['main']
        self.vu = dict(self.distant)
        for message, fichiers in autres:
            self.branche = 'main'
            self.distant['main'] = self.enregistre(message, [self.distant['main']], {**self.photo(self.distant['main']), **fichiers})
        self.branche, self.branches['main'] = moi, main

    def partage(self):
        if self.distant is None:
            raise _Non("fatal : 'origin' ne semble pas être un dépôt git", 128)
        return self.distant

    def g_remote(self, a):
        return '' if self.distant is None else 'origin  https://exemple.org/projet.git\n' if '-v' in a else 'origin\n'

    def g_fetch(self, _):
        neufs = [f'  {n} -> origin/{n}' for n, c in sorted(self.partage().items()) if self.vu.get(n) != c]
        self.vu = dict(self.distant)
        return _texte(neufs)

    def g_pull(self, _):
        sortie = self.g_fetch([])
        if self.branche not in self.vu:
            raise _Non(f"Il n'y a pas d'informations de suivi pour la branche '{self.branche}'.")
        return sortie + self.g_merge([f'origin/{self.branche}'])

    def g_push(self, a):
        distant, reste = self.partage(), [m for m in a if m[0] != '-' and m != 'origin']
        nom = reste[0] if reste else self.branche
        if nom not in distant and not reste:
            raise _Non(f"fatal : la branche actuelle {nom} n'a pas de branche amont.\nPour la créer : git push -u origin {nom}", 128)
        commit = self.trouve(nom)
        if distant.get(nom) == commit:
            return 'Tout est à jour\n'
        if nom in distant and distant[nom] not in self.ancetres(commit):
            raise _Non(f' ! [rejeté] {nom} -> {nom} (récupérer d\'abord)\nerreur : le dépôt partagé contient des commits que tu n\'as pas. Fais d\'abord git pull.')
        neuve, distant[nom], self.vu[nom] = nom not in distant, commit, commit
        return f"{' * [nouvelle branche] ' if neuve else '   '}{nom} -> {nom}\n"


# --- Les mondes : ce que contient l'ordinateur au départ ------------------------------------------------------------------

_PROJET = 'cd projet\ngit init\n'
_BRANCHES = '''
git add . ; git commit -m "Crée le projet"
git switch -c taux ; sed -i 's/0.01/{autre}/' frais.py ; git commit -am "Monte le taux"
git switch main ; git switch -c minimum ; sed -i 's/m \\* TAUX/max(m * TAUX, {mini})/' frais.py ; git commit -am "Ajoute un minimum"
git switch main ; git switch -c essais ; echo 'from frais import frais' > test.py ; echo 'print(frais(1000))' >> test.py
git add . ; git commit -m "Ajoute un essai"
git switch main ; sed -i 's/0.01/{main}/' frais.py ; git commit -am "Change le taux"
'''

_REGLES = '''import sys

fautes = 0
for nom in ["prix.py", "essais.py"]:
    n = 0
    for ligne in open(nom):
        n = n + 1
        if "TODO" in ligne:
            print(nom, n, "TODO oublié")
            fautes = fautes + 1
if fautes == 0:
    print("regles : ok")
sys.exit(fautes > 0)
'''


def _controle(diviseur, reste):
    return ({
        'projet/prix.py': f'{reste}def moyenne(p):\n    return sum(p) / {diviseur}\n',
        'projet/essais.py': 'from prix import moyenne\nassert moyenne([2, 4]) == 3\nassert moyenne([5, 5, 5]) == 5\nprint("essais : ok")\n',
        'projet/regles.py': _REGLES,
        'projet/controle.sh': 'set -e\npython3 regles.py\npython3 essais.py\n',
    }, _PROJET + 'git add . ; git commit -m "Crée le projet"\n')


MONDES = {
    1: ({
        'notes.txt': 'relire le cours\nappeler Nina\nrendre le livre\n',
        'ordres.csv': 'client,sens,quantite\nNina,achat,10\nOmar,vente,5\nNina,achat,20\nLou,achat,8\nOmar,achat,12\n',
        'journal.log': '09:00 INFO ouverture\n09:12 ERREUR prix absent\n09:30 INFO ordre 1\n10:05 ERREUR prix absent\n10:40 ALERTE lenteur\n',
        'cours/alba.csv': 'date,prix\n2026-01-05,40\n2026-01-06,42\n2026-01-07,41\n',
        'cours/boreal.csv': 'date,prix\n2026-01-05,25\n2026-01-06,24\n',
        'cours/lisez-moi.txt': 'Prix fictifs.\n',
        'scripts/bonjour.sh': 'echo Bonjour $USER\n',
    }, ''),
    2: ({
        'notes.txt': 'ranger le bureau\nappeler Lou\n',
        'ordres.csv': 'client,sens,quantite\nIris,vente,7\nNina,achat,3\nIris,achat,30\nIris,vente,1\nJade,vente,15\nNina,vente,2\nJade,achat,4\n',
        'journal.log': '08:55 ERREUR connexion\n09:00 INFO ouverture\n09:20 ERREUR prix absent\n11:00 INFO ordre 1\n11:30 ERREUR connexion\n12:00 INFO pause\n',
        'cours/cobalt.csv': 'date,prix\n2026-02-02,60\n2026-02-03,61\n2026-02-04,59\n2026-02-05,63\n',
        'cours/delta.csv': 'date,prix\n2026-02-02,90\n',
        'cours/eiger.csv': 'date,prix\n2026-02-02,12\n2026-02-03,13\n',
        'scripts/bonjour.sh': 'echo Bonjour $USER\n',
    }, ''),
    # Un projet suivi par Git, avec un défaut entré en route ; un fichier de clé, pas encore ignoré.
    3: ({'projet/README.md': 'Projet d\'exercice.\n'}, _PROJET + '''
git add . ; git commit -m "Crée le projet"
echo 'def moyenne(p):' > prix.py ; echo '    return sum(p) / len(p)' >> prix.py
git add . ; git commit -m "Ajoute la moyenne"
echo 'def rendement(a, b):' >> prix.py ; echo '    return b / a - 1' >> prix.py
git add . ; git commit -m "Ajoute le rendement"
sed -i 's/len(p)/2/' prix.py ; git add . ; git commit -m "Raccourcit la moyenne"
echo 'CLE=exemple-123' > cles.env
'''),
    4: ({'projet/README.md': 'Autre projet.\n'}, _PROJET + '''
git add . ; git commit -m "Crée le projet"
echo 'def rendement(a, b):' > prix.py ; echo '    return b / a - 1' >> prix.py
git add . ; git commit -m "Ajoute le rendement"
sed -i 's/ - 1//' prix.py ; git add . ; git commit -m "Raccourcit le rendement"
echo 'def moyenne(p):' >> prix.py ; echo '    return sum(p) / len(p)' >> prix.py
git add . ; git commit -m "Ajoute la moyenne"
echo 'def volume(q):' >> prix.py ; echo '    return sum(q)' >> prix.py
git add . ; git commit -m "Ajoute le volume"
echo 'CLE=exemple-987' > cles.env
'''),
    # Un projet avec ses essais et son petit linter. En 7 tout va bien ; en 8 un essai échoue ; en 9 le linter se plaint ; en 10 les deux.
    7: _controle('len(p)', ''),
    8: _controle('2', ''),
    9: _controle('len(p)', '# TODO : la liste vide\n'),
    10: _controle('2', '# TODO : la liste vide\n'),
    # Un projet à plusieurs branches, partagé avec une collègue. `taux` contredit `main` ; `minimum` et `essais` non.
    5: ({'projet/README.md': 'Projet d\'exercice.\n', 'projet/frais.py': 'TAUX = 0.01\ndef frais(m):\n    return m * TAUX\n'},
        _PROJET + _BRANCHES.format(main='0.005', autre='0.02', mini='2'), [('Ajoute un exemple', {'exemple.py': 'print(100)\n'})]),
    6: ({'projet/README.md': 'Autre projet.\n', 'projet/frais.py': 'TAUX = 0.01\ndef frais(m):\n    return m * TAUX\n'},
        _PROJET + _BRANCHES.format(main='0.03', autre='0.04', mini='5'), [('Ajoute des notes', {'notes.md': 'Relire les frais.\n'})]),
}


def taper(lignes, monde=None):
    """Tape une ou plusieurs lignes, affiche ce que le terminal répond et rend le même texte."""
    espace = sys._getframe(1).f_globals
    if monde is not None or '_terminal' not in espace:
        espace['_terminal'] = Terminal(monde or 1)
    texte = espace['_terminal'].lance(lignes)
    if texte:
        print(texte, end='' if texte.endswith('\n') else '\n')
    return texte.rstrip('\n')
