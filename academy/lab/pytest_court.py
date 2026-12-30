from __future__ import annotations

# Ce que `import pytest` donne dans l'app : approx, raises, mark.parametrize, et main(), qui lance les fonctions test_… du programme
# lui-même. Sur un ordinateur, on tape « pytest » dans le terminal et il cherche les fichiers test_….py ; ici tout tient dans une page.
# Les messages sont ceux de pytest, en plus courts. epreuve.py lit ce fichier quand un programme en a besoin.

import ast
import builtins
import linecache
import math
import re
import sys
import traceback

NOM = 'programme.py'


class approx:
    """Égal à très peu près : un millionième de la valeur attendue (rel), ou 1e-12 (abs), le plus large des deux."""

    __hash__ = None

    def __init__(self, expected, rel=None, abs=None, nan_ok=False):
        self.expected, self.rel, self.abs, self.nan_ok = expected, rel, abs, nan_ok

    def _marge(self, attendu):
        relative = (1e-6 if self.rel is None else self.rel) * builtins.abs(attendu)
        absolue = 1e-12 if self.abs is None else self.abs
        return absolue if self.abs is not None and self.rel is None else max(relative, absolue)

    def _proche(self, obtenu, attendu):
        if isinstance(attendu, bool) or not isinstance(attendu, (int, float)):
            return obtenu == attendu
        if math.isnan(attendu):
            return self.nan_ok and obtenu != obtenu
        return obtenu == attendu or (not math.isinf(attendu) and builtins.abs(obtenu - attendu) <= self._marge(attendu))

    def __eq__(self, obtenu):
        attendu = self.expected
        if hasattr(attendu, 'tolist') or hasattr(obtenu, 'tolist'):
            attendu, obtenu = (v.tolist() if hasattr(v, 'tolist') else v for v in (attendu, obtenu))
        if isinstance(attendu, dict):
            return isinstance(obtenu, dict) and obtenu.keys() == attendu.keys() and all(self._proche(obtenu[k], v) for k, v in attendu.items())
        if isinstance(attendu, (list, tuple)):
            return isinstance(obtenu, (list, tuple)) and len(obtenu) == len(attendu) and all(map(self._proche, obtenu, attendu))
        try:
            return bool(self._proche(obtenu, attendu))
        except TypeError:
            return False

    def _dit(self, v):
        return f'{v} ± {self._marge(v):.1e}' if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) else repr(v)

    def __repr__(self):
        v = self.expected
        if isinstance(v, dict):
            return 'approx({' + ', '.join(f'{k!r}: {self._dit(x)}' for k, x in v.items()) + '})'
        return f'approx([{", ".join(map(self._dit, v))}])' if isinstance(v, (list, tuple)) else self._dit(v)


class Failed(Exception):
    """Un test arrêté par pytest lui-même."""


class Skipped(Exception):
    """Un test sauté."""


class raises:
    """`with pytest.raises(ValueError):` : le bloc doit lever cette erreur, et match doit se trouver dans son message."""

    def __init__(self, expected_exception, *, match=None):
        self.attendue, self.match, self.value, self.type = expected_exception, match, None, None

    def __enter__(self):
        return self

    def __exit__(self, genre, erreur, _):
        if genre is None:
            raise Failed(f'DID NOT RAISE {self.attendue!r}')
        if not issubclass(genre, self.attendue):
            return False
        self.value, self.type = erreur, genre
        if self.match is not None and not re.search(self.match, str(erreur)):
            raise AssertionError(f'Regex pattern did not match.\n Regex: {self.match!r}\n Input: {str(erreur)!r}')
        return True


def fail(reason=''):
    raise Failed(reason)


def skip(reason=''):
    raise Skipped(reason)


class mark:
    @staticmethod
    def parametrize(argnames, argvalues, ids=None):
        noms = [n.strip() for n in argnames.split(',')] if isinstance(argnames, str) else list(argnames)
        jeux = [(tuple(v) if len(noms) > 1 else (v,)) for v in argvalues]
        for jeu in jeux:
            if len(jeu) != len(noms):
                raise Failed(f'in "parametrize" the number of names ({len(noms)}): {noms} must be equal to the number of values ({len(jeu)}): {jeu}')

        def pose(fonction):
            deja = getattr(fonction, '_jeux', [({}, '')])
            fonction._jeux = [({**dict(zip(noms, jeu)), **autres}, '-'.join(filter(None, [suite, ids[k] if ids else '-'.join(map(_id, jeu))])))
                              for autres, suite in deja for k, jeu in enumerate(jeux)]
            return fonction
        return pose


def _id(v):
    return str(v) if isinstance(v, (int, float, str, bool)) or v is None else getattr(v, '__name__', type(v).__name__)


def _valeur(noeud, cadre):
    code = builtins.compile(ast.fix_missing_locations(ast.Expression(noeud)), NOM, 'eval', dont_inherit=True)
    return builtins.eval(code, cadre.f_globals, dict(cadre.f_locals))


def _explique(erreur):
    """Les lignes « > » et « E » : l'instruction en cause, puis ce que valaient ses deux côtés."""
    pile = [(c, n) for c, n in traceback.walk_tb(erreur.__traceback__) if c.f_code.co_filename == NOM]
    if not pile:
        return [f'E   {type(erreur).__name__}: {erreur}']
    cadre, ligne = pile[-1]
    texte = linecache.getline(NOM, ligne).strip()
    dit = f'{type(erreur).__name__}: {erreur}' if str(erreur) else type(erreur).__name__
    if isinstance(erreur, AssertionError) and texte.startswith('assert'):
        arbre = ast.parse(''.join(linecache.getlines(NOM)))
        noeud = next((n for n in ast.walk(arbre) if isinstance(n, ast.Assert) and n.lineno <= ligne <= n.end_lineno), None)
        dit = f'AssertionError: {erreur}' if str(erreur) else ''
        if noeud is not None:
            test = noeud.test
            try:
                if isinstance(test, ast.Compare) and len(test.ops) == 1:
                    signe = ast.unparse(ast.Compare(ast.Name('a'), test.ops, [ast.Name('b')]))[2:-2]
                    vu = f'{_valeur(test.left, cadre)!r} {signe} {_valeur(test.comparators[0], cadre)!r}'
                else:
                    vu = repr(_valeur(test, cadre))
                dit = '\n'.join(filter(None, [dit, f'assert {vu}']))
            except Exception:
                dit = dit or 'AssertionError'
    return [f'>   {texte}', *(f'E   {morceau}' for morceau in dit.split('\n'))]


def main(args=None, plugins=None):
    """Lance les fonctions test_… du programme, dans l'ordre où elles sont écrites. Rend 0 si tout passe, 1 sinon, 5 sans aucun test."""
    espace = sys._getframe(1).f_globals
    tests = sorted(((n, f) for n, f in espace.items() if n.startswith('test') and callable(f) and hasattr(f, '__code__')),
                   key=lambda t: t[1].__code__.co_firstlineno)
    compte, details = {'failed': 0, 'passed': 0, 'skipped': 0}, []
    for nom, fonction in tests:
        for valeurs, suite in getattr(fonction, '_jeux', [({}, '')]):
            titre = f'{nom}[{suite}]' if suite else nom
            try:
                fonction(**valeurs)
                etat = 'passed'
            except Skipped:
                etat = 'skipped'
            except Exception as erreur:
                etat = 'failed'
                details += ['', f'____ {titre} ____', *_explique(erreur)]
            compte[etat] += 1
            print(titre, etat.upper())
    if details:
        print('\n'.join(details))
    print()
    print(', '.join(f'{n} {etat}' for etat, n in compte.items() if n) or 'no tests ran')
    return 1 if compte['failed'] else 0 if tests else 5
