from __future__ import annotations

# Exécute et corrige le programme d'un étudiant (V2.md §4.1). Ce fichier est lu tel quel par CPython (lint,
# compilation du cours, tests) et par Pyodide (app) : même verdict par construction. Bibliothèque standard seulement.
# Tout ce qui sort est du JSON. Aucune phrase pour l'écran ici : l'app les écrit à partir de `etat`.
# Python 3.11 à 3.14. Ne jamais l'importer dans un serveur : il lance des programmes (academy/tools/programmes.py le
# charge dans un processus enfant, l'app dans un worker).

import ast
import builtins
import contextlib
import importlib.util
import io
import itertools
import linecache
import math
import os
import re
import sys
import time
import traceback
import types

NOM = 'programme.py'
TOURS_MAX = 200_000          # sauts en arrière et appels de fonctions, pour un lancer
SORTIE_MAX, LIGNES_MAX = 4_000, 200
MEMOIRE_MAX = 256 * 1024 * 1024
OUTIL = 4                    # identifiant libre de sys.monitoring
memoire = lambda: 0          # l'app met ici la taille du tas WebAssembly
signal = lambda k: None      # l'app reçoit ici le début de chaque test : son chien de garde repart
RIEN = object()


class Arret(BaseException):
    """Le programme a dépassé une limite."""


class _Sortie(io.StringIO):
    lignes, cause = 0, None

    def write(self, texte):
        self.lignes += texte.count('\n')
        if self.tell() + len(texte) > SORTIE_MAX or self.lignes > LIGNES_MAX:
            self.cause = 'sortie'
            raise Arret('sortie')
        return super().write(texte)

    def close(self):
        pass


def _court(valeur, n=80):
    try:
        texte = repr(valeur)
    except Exception:
        return '?'
    return texte if len(texte) <= n else texte[:n - 1] + '…'


def _ordinaire(valeur):
    """Un tableau, une colonne, une date ou une table de NumPy et pandas, en valeurs simples de Python : c'est ce que l'on compare
    et ce que l'on montre. Le reste ne change pas."""
    genre = type(valeur)
    if genre in (list, tuple):
        return genre(map(_ordinaire, valeur))
    if genre is dict:
        return {_ordinaire(nom): _ordinaire(v) for nom, v in valeur.items()}
    if genre.__module__.split('.')[0] in ('numpy', 'pandas'):
        if hasattr(valeur, 'tolist'):
            return _ordinaire(valeur.tolist())
        if hasattr(valeur, 'to_dict'):
            return _ordinaire(valeur.to_dict('list'))
        if hasattr(valeur, 'isoformat'):
            return valeur.isoformat().removesuffix('T00:00:00')
    return valeur


def _simple(valeur):
    if 'numpy' not in sys.modules:
        return valeur
    try:
        return _ordinaire(valeur)
    except RecursionError:                                # une liste rangée dans elle-même
        return valeur


def _dit(valeur):
    """La valeur telle qu'on la montre : NumPy n'affiche pas 0.10000000000000009, on ne l'affiche pas non plus."""
    if 'numpy' not in sys.modules:
        return _court(valeur)

    def arrondi(v):
        if type(v) is float:
            return float(f'{v:.10g}')
        if type(v) in (list, tuple):
            return type(v)(map(arrondi, v))
        return {nom: arrondi(x) for nom, x in v.items()} if type(v) is dict else v
    try:
        return _court(arrondi(_simple(valeur)))
    except RecursionError:
        return _court(valeur)


# --- La base de données du cours : `from base import lire, ouvrir` --------------------------------------------------------
# Des entreprises et des ordres fictifs, les mêmes dans tout le module SQL. `base.sql` (un fichier de la question) les remplace.
# `lire(requete, base=2)` interroge d'autres lignes : un essai voit ainsi si la requête dépend vraiment des données.

_TABLES = '''
CREATE TABLE titres (id INTEGER PRIMARY KEY, nom TEXT, secteur TEXT, pays TEXT, prix REAL);
CREATE TABLE ordres (id INTEGER PRIMARY KEY, titre_id INTEGER, client TEXT, quantite INTEGER);
'''
_LIGNES = {
    1: '''
INSERT INTO titres VALUES (1, 'Alba', 'énergie', 'France', 40), (2, 'Boréal', 'banque', 'Suède', 25),
  (3, 'Cobalt', 'énergie', 'France', 60), (4, 'Delta', 'santé', 'Italie', 90), (5, 'Eiger', 'banque', 'Suisse', NULL);
INSERT INTO ordres VALUES (1, 1, 'Nina', 10), (2, 3, 'Omar', 5), (3, 1, 'Omar', 20), (4, 4, 'Nina', 2);
''',
    2: '''
INSERT INTO titres VALUES (1, 'Fado', 'santé', 'France', 15), (2, 'Givre', 'énergie', 'Suède', 70),
  (3, 'Hélios', 'énergie', 'France', 35), (4, 'Iris', 'banque', 'France', 55), (5, 'Jade', 'santé', 'Italie', NULL),
  (6, 'Kelvin', 'énergie', 'Suisse', 85);
INSERT INTO ordres VALUES (1, 2, 'Lou', 4), (2, 2, 'Omar', 6), (3, 4, 'Nina', 30), (4, 6, 'Lou', 1), (5, 4, 'Nina', 12);
''',
}


class ErreurSQL(Exception):
    """La base refuse la requête."""
    __module__ = 'builtins'          # le message commence par son nom, sans celui de ce fichier


def ouvrir(base=1):
    """Une connexion neuve, dans la mémoire, à la base du cours."""
    import sqlite3
    lien = sqlite3.connect(':memory:')
    if os.path.exists('base.sql'):
        with open('base.sql', encoding='utf-8') as f:
            lien.executescript(f.read())
    else:
        lien.executescript(_TABLES + _LIGNES[base])
    return lien


def _nombre(valeur):
    return int(valeur) if type(valeur) is float and valeur.is_integer() else valeur


def lire(requete, *valeurs, base=1):
    """Affiche le résultat d'une requête, une ligne par ligne de la table, et le rend dans une liste de n-uplets."""
    import sqlite3
    with contextlib.closing(ouvrir(base)) as lien:
        try:
            fin = time.perf_counter() + 2
            lien.set_progress_handler(lambda: time.perf_counter() > fin, 10_000)
            curseur = lien.execute(requete, valeurs)
            lignes = [tuple(map(_nombre, ligne)) for ligne in curseur.fetchmany(LIGNES_MAX)]
        except sqlite3.Error as exc:
            raise ErreurSQL(str(exc)) from None
    if curseur.description:
        print(' | '.join(c[0] for c in curseur.description))
        for ligne in lignes:
            print(' | '.join('NULL' if v is None else str(v) for v in ligne))
    return lignes


_BASE = types.ModuleType('base')
_BASE.lire, _BASE.ouvrir, _BASE.ErreurSQL = lire, ouvrir, ErreurSQL
sys.modules.setdefault('base', _BASE)


# --- Le terminal du cours : `from terminal import taper`. Le fichier voisin n'est lu que par le premier programme qui s'en sert. ---

def _voisin(nom):
    fiche = importlib.util.spec_from_file_location(nom, os.path.join(os.path.dirname(os.path.abspath(__file__)), nom + '.py'))
    module = importlib.util.module_from_spec(fiche)
    fiche.loader.exec_module(module)
    return module


def _terminal(nom):
    if nom != 'taper':
        raise AttributeError(nom)
    _TERMINAL.taper = _voisin('terminal').taper
    return _TERMINAL.taper


_TERMINAL = types.ModuleType('terminal')
_TERMINAL.__getattr__ = _terminal
sys.modules.setdefault('terminal', _TERMINAL)


# --- Le dessin : `import matplotlib.pyplot as plt`. De même, graphique.py n'est lu qu'à la première commande. ---------------------

def _pyplot(nom):
    if nom.startswith('_'):
        raise AttributeError(nom)
    if not _DESSIN:
        _DESSIN.append(_voisin('graphique'))
    vars(_PYPLOT).update({k: v for k, v in vars(_DESSIN[0]).items() if not k.startswith('_')})
    if nom not in vars(_PYPLOT):
        raise AttributeError(f"module 'matplotlib.pyplot' has no attribute {nom!r}")
    return vars(_PYPLOT)[nom]


def _feuille_blanche():
    """Le programme suivant ne trouve ni le dessin du précédent, ni ce qu'il a changé (`plt.title = 'Cours'`)."""
    if _DESSIN:
        _DESSIN[0].close()
        for nom in [nom for nom in vars(_PYPLOT) if not nom.startswith('_')]:
            delattr(_PYPLOT, nom)


_DESSIN: list[types.ModuleType] = []
_MATPLOTLIB, _PYPLOT = types.ModuleType('matplotlib'), types.ModuleType('matplotlib.pyplot')
_PYPLOT.__getattr__, _MATPLOTLIB.pyplot, _MATPLOTLIB.__path__ = _pyplot, _PYPLOT, []
sys.modules.update({'matplotlib': _MATPLOTLIB, 'matplotlib.pyplot': _PYPLOT})


# --- SciPy et pytest : `from scipy import stats`, `import pytest`. Ces deux noms ne sont ceux du cours que pendant un programme : le vrai
# pytest essaie ce fichier. Ils sont lus à la première commande, et refaits à neuf pour chaque programme. ----------------------------

def _court_circuit():
    def module(nom, fichier, table=None):
        neuf = types.ModuleType(nom)

        def cherche(demande):
            if demande.startswith('_'):
                raise AttributeError(demande)
            if fichier not in _LUS:
                _LUS[fichier] = _voisin(fichier)
            noms = getattr(_LUS[fichier], table) if table else vars(_LUS[fichier])
            if demande not in noms:
                raise AttributeError(f"module '{nom}' has no attribute {demande!r}")
            return noms[demande]
        neuf.__getattr__ = cherche
        return neuf
    scipy = types.ModuleType('scipy')
    scipy.stats, scipy.optimize, scipy.__path__ = module('scipy.stats', 'scipy_court', 'STATS'), module('scipy.optimize', 'scipy_court', 'OPTIMIZE'), []
    return {'scipy': scipy, 'scipy.stats': scipy.stats, 'scipy.optimize': scipy.optimize, 'pytest': module('pytest', 'pytest_court')}


_LUS: dict[str, types.ModuleType] = {}


class _Partage:
    """Ce que tous les programmes partagent : les fonctions de Python et les modules. `del builtins.print` ou `math.pi = 3`
    toucheraient tous les programmes suivants, et le correcteur lui-même : tout est remis après chaque lancer."""

    def __init__(self):
        self.python, self.avant = builtins.__dict__, dict(builtins.__dict__)
        self.modules = dict(sys.modules)
        self.noms = [(m, dict(vars(m))) for m in self.modules.values() if isinstance(m, types.ModuleType) and m is not builtins]
        self.recursion = sys.getrecursionlimit()
        self.courts = _court_circuit()
        sys.modules.update(self.courts)

    def fonctions(self):
        """D'abord, et sans se servir d'aucune : la suite en a besoin."""
        self.python.clear()
        self.python.update(self.avant)

    def remet(self, arbre, espace):
        for module, avant in self.noms:
            la = vars(module)
            for nom, valeur in avant.items():
                if la.get(nom, RIEN) is not valeur and not nom.startswith('_'):
                    la[nom] = valeur
        for nom in self.courts:
            sys.modules.pop(nom, None)
        for nom, module in self.modules.items():
            if sys.modules.get(nom) is not module:
                sys.modules[nom] = module
        for n in ast.walk(arbre) if arbre else ():        # un module arrivé avec ce programme, et changé par lui : il sera relu
            if isinstance(n, ast.Attribute) and not isinstance(n.ctx, ast.Load) and isinstance(n.value, ast.Name):
                module = espace.get(n.value.id)
                if isinstance(module, types.ModuleType) and module.__name__ not in self.modules:
                    sys.modules.pop(module.__name__, None)
        _feuille_blanche()
        if 'decimal' in sys.modules:                      # le nombre de chiffres choisi par getcontext().prec
            sys.modules['decimal'].setcontext(sys.modules['decimal'].Context())
        sys.setrecursionlimit(self.recursion)


class _Garde:
    """Compte les tours de boucle et les appels ; sans sys.monitoring (Python 3.11), les retrouve instruction par
    instruction, plus lentement."""

    def __init__(self, limite_s, tours_max=TOURS_MAX):
        self.moniteur = getattr(sys, 'monitoring', None)        # Python 3.12 et plus
        self.tours_max = tours_max
        self.tours, self.ligne, self.cadre, self.fin = 0, None, None, time.perf_counter() + limite_s
        self.cause = None           # la première limite dépassée : un « except: » du programme n'y change rien
        self.vues = {}              # sans sys.monitoring : la dernière instruction vue de chaque fonction en cours
        self.boucles = []           # (première ligne, dernière ligne) de chaque boucle, de la plus courte à la plus longue

    def lit(self, arbre):
        self.boucles = sorted(((n.lineno, n.end_lineno) for n in ast.walk(arbre) if isinstance(n, (ast.While, ast.For))),
                              key=lambda b: b[1] - b[0])

    def _boucle(self, code, depart, arrivee):
        """La ligne du « while » ou du « for » : le saut lui-même n'est pas au même endroit en 3.13 et en 3.14."""
        ou = {l for p in (depart, arrivee) for a, b, l in code.co_lines() if a <= p < b and l}
        return next((a for a, b in self.boucles if ou and a <= min(ou) and max(ou) <= b), min(ou, default=None))

    def _compte(self, cadre, ligne):
        self.tours += 1
        cause = ('tours' if self.tours > self.tours_max else
                 None if self.tours & 1023 else
                 'temps' if time.perf_counter() > self.fin else 'memoire' if memoire() > MEMOIRE_MAX else None)
        if cause:
            if self.cause is None:
                self.cause, self.ligne, self.cadre = cause, ligne(), dict(cadre.f_locals)
            raise Arret(self.cause)

    def saut(self, code, depart, arrivee):
        if code.co_filename != NOM:
            return self.moniteur.DISABLE
        if arrivee <= depart:
            self._compte(sys._getframe(1), lambda: self._boucle(code, depart, arrivee))
        return None

    def entree(self, code, _):
        if code.co_filename != NOM:
            return self.moniteur.DISABLE
        self._compte(sys._getframe(1), lambda: code.co_firstlineno)
        return None

    def trace(self, cadre, quoi, _):
        if cadre.f_code.co_filename != NOM:
            return None
        if quoi == 'call':
            cadre.f_trace_opcodes = True
            self.vues[id(cadre)] = -1
            self._compte(cadre, lambda: cadre.f_code.co_firstlineno)
        elif quoi == 'opcode':
            depart, arrivee = self.vues.get(id(cadre), -1), cadre.f_lasti
            self.vues[id(cadre)] = arrivee
            if arrivee <= depart:
                self._compte(cadre, lambda: self._boucle(cadre.f_code, depart, arrivee))
        elif quoi == 'return':
            self.vues.pop(id(cadre), None)
        return self.trace

    def __enter__(self):
        m = self.moniteur
        if m:
            m.use_tool_id(OUTIL, 'epreuve')
            m.register_callback(OUTIL, m.events.JUMP, self.saut)
            m.register_callback(OUTIL, m.events.PY_START, self.entree)
            m.set_events(OUTIL, m.events.JUMP | m.events.PY_START)
        else:
            sys.settrace(self.trace)
        return self

    def __exit__(self, *_):
        m = self.moniteur
        if m:
            m.set_events(OUTIL, 0)
            m.free_tool_id(OUTIL)
        else:
            sys.settrace(None)


def _erreur(exc):
    ligne = colonne = None
    if isinstance(exc, SyntaxError) and exc.filename == NOM:
        ligne, colonne = exc.lineno, exc.offset
    else:
        for cadre, numero in traceback.walk_tb(exc.__traceback__):
            if cadre.f_code.co_filename == NOM:
                ligne = numero
    try:
        brut = list(traceback.TracebackException.from_exception(exc).format_exception_only())[-1].strip()
    except Exception:
        brut = type(exc).__name__
    return {'type': type(exc).__name__, 'ligne': ligne, 'colonne': colonne, 'brut': brut[:300]}


def _sans_clavier(*_):
    raise RuntimeError('input() : pas de clavier ici')


class _Remplace(ast.NodeTransformer):
    """`avec` : change la première affectation, au premier niveau, de chaque donnée du début."""

    def __init__(self, neuf):
        self.reste = {n.targets[0].id: n.value for n in ast.parse(neuf).body}

    def module(self, arbre):
        for noeud in arbre.body:
            if (isinstance(noeud, ast.Assign) and len(noeud.targets) == 1 and isinstance(noeud.targets[0], ast.Name)
                    and noeud.targets[0].id in self.reste):
                noeud.value = ast.copy_location(self.reste.pop(noeud.targets[0].id), noeud.value)
        return ast.fix_missing_locations(arbre)


def _un_lancer(source, spec, appels=(), avec=None):
    """-> (constat, espace). Un espace neuf, un dossier contenant seulement les fichiers de la question."""
    r = {'sortie': '', 'erreur': None, 'arret': None, 'absent': None}
    sortie, garde = _Sortie(), _Garde(float(spec.get('limite_s', 5)), spec.get('tours', TOURS_MAX))
    espace, valeurs, ancien, partage, arbre = {'__name__': '__main__'}, [], builtins.input, _Partage(), None
    for nom, texte in spec.get('fichiers', {}).items():
        with open(nom, 'w', encoding='utf-8', newline='') as f:
            f.write(texte)
    linecache.cache[NOM] = (len(source), None, source.splitlines(True), NOM)
    try:
        builtins.input = _sans_clavier
        arbre = ast.parse(source, NOM)
        if avec:
            change = _Remplace(avec)
            arbre = change.module(arbre)
            if change.reste:
                r['absent'] = next(iter(change.reste))
                return r, valeurs
        code = builtins.compile(arbre, NOM, 'exec', dont_inherit=True)
        garde.lit(arbre)
        with contextlib.redirect_stdout(sortie), contextlib.redirect_stderr(sortie), garde:
            try:
                builtins.exec(code, espace)
                affiche = sortie.getvalue()
                for appel in appels:
                    try:
                        valeurs.append(builtins.eval(builtins.compile(appel, '<essai>', 'eval', dont_inherit=True), espace))
                    except NameError as exc:
                        if exc.name in appel and traceback.extract_tb(exc.__traceback__)[-1].filename == '<essai>':
                            r['absent'] = exc.name
                            break
                        raise
            finally:
                partage.fonctions()
            if garde.cause or sortie.cause:
                raise Arret(garde.cause or sortie.cause)
        r['sortie'] = affiche
        r['dessins'] = _dessins(sortie.getvalue()[len(affiche):])
    except Arret as exc:
        # `tours` seulement quand il ne dépend pas de la vitesse de l'appareil
        cadre = garde.cadre or {}
        ligne = garde.ligne or next((n for c, n in reversed(list(traceback.walk_tb(exc.__traceback__)))
                                     if c.f_code.co_filename == NOM), None)
        r['arret'] = {'cause': str(exc), 'ligne': ligne, 'tours': garde.tours_max if str(exc) == 'tours' else None,
                      'noms': {k: _court(v, 40) for k, v in cadre.items()
                               if not k.startswith('__') and isinstance(v, (int, float, str, bool, list, dict, tuple))}}
    except (Exception, SystemExit) as exc:
        r['erreur'] = ({'type': 'SystemExit', 'ligne': None, 'colonne': None, 'brut': 'SystemExit'} if isinstance(exc, SystemExit)
                       else _erreur(exc))
    finally:
        partage.remet(arbre, espace)
        builtins.input = ancien
    if r['erreur'] or r['arret']:
        r['sortie'] = sortie.getvalue()
    return r, valeurs


def egal(a, b, tolerance=0.0):
    if isinstance(a, bool) or isinstance(b, bool):
        return isinstance(a, bool) and isinstance(b, bool) and a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        try:
            return math.isclose(a, b, rel_tol=1e-9, abs_tol=max(tolerance, 1e-12))
        except OverflowError:                             # un entier plus grand que tout nombre à virgule
            return a == b
    if type(a) is not type(b):
        return False
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(egal(x, y, tolerance) for x, y in zip(a, b))
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(egal(a[k], b[k], tolerance) for k in a)
    return a == b


def texte_affiche(sortie):
    """Les espaces de fin de ligne et les lignes vides du début et de la fin ne comptent pas."""
    return '\n'.join(ligne.rstrip() for ligne in sortie.replace('\r\n', '\n').split('\n')).strip('\n')


def _dessins(sortie):
    """Les graphiques d'une sortie : ce que `plt.show()` de graphique.py écrit, une ligne par dessin."""
    return [ligne for ligne in sortie.split('\n') if ligne.startswith('\x1dgraphique ')]


def _lit(texte):
    try:
        return ast.literal_eval(texte)
    except Exception:                                     # ce que le programme affiche peut être n'importe quoi
        return texte


def _essai(source, spec, test):
    """-> (résultat pour l'app, valeur comparable ou RIEN)."""
    r, valeurs = _un_lancer(source, spec, [test['appel']] if test.get('appel') else (), test.get('avec'))
    if r['erreur'] or r['arret'] or r['absent']:
        return {'ok': False, 'donne': None, 'erreur': r['erreur'], 'arret': r['arret'], 'absent': r['absent']}, r
    if test.get('appel'):
        valeur = _simple(valeurs[0])
        ok = egal(valeur, _lit(test['attendu']), float(test.get('tolerance', 0)))
        donne = _dit(valeur)
    else:
        donne = texte_affiche(r['sortie'])
        ok = donne == texte_affiche(test['attendu'])
    return {'ok': ok, 'donne': donne, 'erreur': None, 'arret': None, 'absent': None}, r


def _empreinte(resultat):
    """Ce qu'un piège et l'étudiant doivent avoir en commun : la valeur, ou le genre d'échec."""
    if resultat['donne'] is not None:
        return resultat['donne']
    return '!' + (resultat['erreur'] or {'type': 'arret' if resultat['arret'] else 'absent'})['type']


def _meme(a, b):
    return a == b or (not a.startswith('!') and not b.startswith('!') and egal(_lit(a), _lit(b)))


def _mots(arbre):
    mots = set()
    for n in ast.walk(arbre):
        mots.add(type(n).__name__.lower())                                   # for, while, if, import…
        if isinstance(n, ast.Name):
            mots.add(n.id)
        elif isinstance(n, ast.Attribute):
            mots.add(n.attr)
        elif isinstance(n, ast.Constant) and isinstance(n.value, str):       # un résultat recopié entre guillemets
            mots.update(re.findall(r'\d+(?:\.\d+)?', n.value))
        elif isinstance(n, ast.Constant):                                    # un nombre écrit : 630
            mots.add(repr(n.value))
    return mots


def verifier(source, spec):
    """Le verdict. Seuls « juste » et « faux » comptent comme un essai."""
    for numero, ligne in enumerate(source.splitlines(), 1):
        if '___' in ligne.split('#')[0]:
            return {'etat': 'a_completer', 'ligne': numero}
    try:
        arbre = ast.parse(source, NOM)
    except (SyntaxError, ValueError) as exc:
        return {'etat': 'erreur', 'erreur': _erreur(exc), 'sortie': ''}
    mots = _mots(arbre)
    for k, regle in enumerate(spec.get('interdit', [])):
        if regle['mot'] in mots:
            return {'etat': 'consigne', 'regle': k}
    tests, dessins = [], []
    for k, test in enumerate(spec['tests']):
        signal(k)
        resultat, r = _essai(source, spec, test)
        if k == 0 and (r['erreur'] or r['arret']):
            etat = 'erreur' if r['erreur'] else 'arret'
            return {'etat': etat, etat: r[etat], 'sortie': r['sortie']}
        tests.append(resultat)
        if not test.get('cache'):
            dessins += _dessins(r['sortie']) + r.get('dessins', [])
    if all(t['ok'] for t in tests):
        if all(test.get('avec') for test in spec['tests']):                  # ses propres données n'ont encore jamais servi
            signal(len(tests))
            r, _ = _un_lancer(source, spec)
            etat = 'erreur' if r['erreur'] else 'arret' if r['arret'] else None
            if etat:
                return {'etat': etat, etat: r[etat], 'sortie': r['sortie']}
        return {'etat': 'juste', 'tests': tests, **({'dessins': dessins} if dessins else {})}
    marque = [_empreinte(t) for t in tests]
    piege = next((k for k, p in enumerate(spec.get('pieges', [])) if all(map(_meme, marque, p['donne']))), None)
    return {'etat': 'faux', 'tests': tests, 'rate': next(k for k, t in enumerate(tests) if not t['ok']), 'piege': piege,
            **({'dessins': dessins} if dessins else {})}


def lancer(source, spec=None, appels=()):
    """« Lancer » : aucun verdict. Montre la sortie, puis ce que donnent les appels visibles."""
    r, valeurs = _un_lancer(source, spec or {}, appels)
    etat = 'erreur' if r['erreur'] else 'arret' if r['arret'] else 'fini'
    return {'etat': etat, 'sortie': r['sortie'], 'erreur': r['erreur'], 'arret': r['arret'],
            'appels': [_dit(v) for v in valeurs], **({'dessins': r['dessins']} if r.get('dessins') else {})}


# --- Côté auteur : appelé par academy/tools/programmes.py dans un processus enfant ------------------------------

def preparer(spec):
    """-> (pièges avec leur empreinte, problèmes). `spec` : la question, avec `corrige` et `pieges[].programme`."""
    problemes, vues = [], []
    seule = {**spec, 'pieges': []}          # les pièges n'ont pas encore leur empreinte
    v = verifier(spec['corrige'], seule)
    if v['etat'] != 'juste':
        problemes.append({'ou': 'corrige', 'verdict': v})
    v = verifier(spec['depart'], seule)
    if v['etat'] == 'juste':
        problemes.append({'ou': 'depart', 'verdict': v})
    for k, piege in enumerate(spec.get('pieges', [])):
        v = verifier(piege['programme'], seule)
        if v['etat'] != 'faux':
            problemes.append({'ou': f'piege:{k}', 'verdict': v})
            vues.append([])
            continue
        marque = [_empreinte(t) for t in v['tests']]
        double = next((j for j, autre in enumerate(vues) if autre and all(map(_meme, marque, autre))), None)
        if double is not None:
            problemes.append({'ou': f'piege:{k}', 'double': double})
        vues.append(marque)
    return vues, problemes


def ordres(lignes):
    """Les ordres justes (indices) : ceux qui affichent la même chose que l'ordre écrit, sans erreur."""
    attendu = lancer('\n'.join(lignes))
    if attendu['etat'] != 'fini' or not attendu['sortie'].strip():
        return []
    justes = []
    for ordre in itertools.permutations(range(len(lignes))):
        source = '\n'.join(lignes[i] for i in ordre)
        try:
            builtins.compile(source, NOM, 'exec', dont_inherit=True)
        except (SyntaxError, ValueError):
            continue
        r = lancer(source, {'limite_s': 2, 'tours': 5_000})
        if r['etat'] == 'fini' and r['sortie'] == attendu['sortie']:
            justes.append(list(ordre))
    return justes
