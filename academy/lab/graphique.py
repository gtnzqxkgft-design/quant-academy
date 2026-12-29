from __future__ import annotations

# Le dessin du cours : ce que `import matplotlib.pyplot as plt` donne dans l'app. matplotlib pèse trop lourd pour un téléphone : ce
# fichier en garde les commandes de tous les jours, avec les mêmes noms et les mêmes messages d'erreur, et `plt.show()` écrit le
# dessin sur une ligne que l'app reconnaît (app/src/python/Graphique.tsx). epreuve.py le lit quand un programme en a besoin.

import json
import math

MARQUE = '\x1dgraphique '
POINTS_MAX, NUAGE_MAX, SERIES_MAX = 80, 90, 5
STYLES = {'-': '-', 'solid': '-', '--': '--', 'dashed': '--', ':': ':', 'dotted': ':', '-.': '--', 'dashdot': '--', '': '', ' ': '', 'none': '', 'None': ''}
COULEURS = {'C0': 0, 'C1': 1, 'C2': 2, 'C3': 3, 'C4': 4, 'b': 0, 'blue': 0, 'tab:blue': 0, 'orange': 1, 'tab:orange': 1, 'g': 2, 'green': 2,
            'tab:green': 2, 'r': 3, 'red': 3, 'tab:red': 3, 'purple': 4, 'tab:purple': 4, 'k': 5, 'black': 5, 'gray': 6, 'grey': 6, 'tab:gray': 6}
COURTS = {'c': 'color', 'ls': 'linestyle', 'lw': 'linewidth', 'ms': 'markersize'}


def _liste(valeurs):
    for nom in ('tolist', 'to_list'):
        if hasattr(valeurs, nom):
            valeurs = getattr(valeurs, nom)()
            break
    return list(valeurs) if hasattr(valeurs, '__iter__') and not isinstance(valeurs, str) else [valeurs]


def _simple(x):
    """Un nombre ou un texte que JSON sait écrire ; une date devient un texte, une valeur absente devient None."""
    if x is None or isinstance(x, str):
        return x
    if hasattr(x, 'isoformat'):
        return x.isoformat()[:10]
    x = float(x)
    return x if math.isfinite(x) else None


def _court(x):
    if x is None or isinstance(x, str):
        return x
    x = float(f'{x:.4g}') if abs(x) < 1000 else round(x, 1)
    return int(x) if x == int(x) else x


def _couleur(nom):
    if nom is None:
        return None
    if nom not in COULEURS:
        raise ValueError(f'{nom!r} is not a valid value for color')
    return COULEURS[nom]


class Serie:
    """Une série dessinée : une courbe, un nuage de points, des barres."""

    def __init__(self, genre, x, y, label, style='-', points=False, couleur=None):
        self.genre, self.x, self.y, self.label, self.style, self.points, self.couleur = genre, x, y, label, style, points, couleur

    def get_xdata(self):
        return list(self.x)

    def get_ydata(self):
        return list(self.y)

    def get_label(self):
        return self.label or ''

    def get_linestyle(self):
        return self.style or 'None'


def _options(objet, options, permises):
    options = {COURTS.get(nom, nom): v for nom, v in options.items()}
    for nom in options:
        if nom not in permises:
            raise AttributeError(f'{objet}.set() got an unexpected keyword argument {nom!r}')
    return options


class Axes:
    def __init__(self):
        self.series, self.titre, self.nom_x, self.nom_y, self.legende = [], '', '', '', False
        self.echelle_x = self.echelle_y = 'linear'
        self.limites_x = self.limites_y = None

    @property
    def lines(self):
        return [s for s in self.series if s.genre in ('courbe', 'niveau', 'date')]

    def _ajoute(self, serie):
        self.series.append(serie)
        return serie

    def _paire(self, x, y):
        x, y = [_simple(v) for v in _liste(x)], [_simple(v) for v in _liste(y)]
        if len(x) != len(y):
            raise ValueError(f'x and y must have same first dimension, but have shapes ({len(x)},) and ({len(y)},)')
        return x, y

    def plot(self, *donnees, label=None, **options):
        options = _options('Line2D', options, ('color', 'linestyle', 'linewidth', 'marker', 'markersize', 'alpha'))
        forme = donnees[-1] if donnees and isinstance(donnees[-1], str) else ''
        donnees = donnees[:-1] if forme else donnees
        if len(donnees) not in (1, 2):
            raise TypeError('plot() takes x and y, or y alone')
        y = donnees[-1]
        x = donnees[0] if len(donnees) == 2 else y.index if hasattr(y, 'to_list') and hasattr(y, 'index') else range(len(_liste(y)))
        x, y = self._paire(x, y)
        couleur = options.get('color') or next((s for s in forme if s in 'bgrk'), None)
        reste = ''.join(s for s in forme if s not in 'bgrk')
        points = any(s in reste for s in 'o.xs^*+') and reste not in STYLES or bool(options.get('marker'))
        trait = ''.join(s for s in reste if s in '-:.') if reste in STYLES or '-' in reste or ':' in reste else ''
        style = options.get('linestyle') if options.get('linestyle') is not None else trait.strip('.') or ('' if reste else '-')
        if style not in STYLES:
            raise ValueError(f'{style!r} is not a valid value for ls')
        return [self._ajoute(Serie('courbe', x, y, label, STYLES[style], points, _couleur(couleur)))]

    def scatter(self, x, y, s=None, c=None, label=None, **options):
        options = _options('PathCollection', options, ('color', 'alpha', 'marker'))
        x, y = [_simple(v) for v in _liste(x)], [_simple(v) for v in _liste(y)]
        if len(x) != len(y):
            raise ValueError('x and y must be the same size')
        return self._ajoute(Serie('points', x, y, label, '', True, _couleur(options.get('color') or c)))

    def bar(self, x, height, width=0.8, label=None, **options):
        options = _options('Rectangle', options, ('color', 'alpha', 'edgecolor'))
        x, y = [_simple(v) for v in _liste(x)], [_simple(v) for v in _liste(height)]
        if len(x) != len(y):
            raise ValueError('shape mismatch: objects cannot be broadcast to a single shape')
        return self._ajoute(Serie('barres', x, y, label, '', False, _couleur(options.get('color'))))

    def hist(self, x, bins=10, range=None, density=False, label=None, **options):
        options = _options('Rectangle', options, ('color', 'alpha', 'edgecolor'))
        valeurs = [v for v in map(_simple, _liste(x)) if v is not None]
        if isinstance(bins, int):
            bas, haut = range or (min(valeurs, default=0), max(valeurs, default=1))
            if bas == haut:
                bas, haut = bas - 0.5, haut + 0.5
            bords = [bas + (haut - bas) * k / bins for k in _entiers(bins + 1)]
        else:
            bords = [_simple(b) for b in _liste(bins)]
        hauteurs = [0.0] * (len(bords) - 1)
        for v in valeurs:
            for k in _entiers(len(hauteurs)):
                if bords[k] <= v < bords[k + 1] or (k == len(hauteurs) - 1 and v == bords[-1]):
                    hauteurs[k] += 1
                    break
        if density:
            total = sum(hauteurs) or 1
            hauteurs = [h / total / (bords[k + 1] - bords[k]) for k, h in enumerate(hauteurs)]
        self._ajoute(Serie('histogramme', bords, hauteurs, label, '', False, _couleur(options.get('color'))))
        return hauteurs, bords, None

    def axhline(self, y=0, label=None, **options):
        options = _options('Line2D', options, ('color', 'linestyle', 'linewidth', 'alpha'))
        return self._ajoute(Serie('niveau', [0, 1], [_simple(y)] * 2, label, STYLES.get(options.get('linestyle', '-'), '-'), False, _couleur(options.get('color'))))

    def axvline(self, x=0, label=None, **options):
        options = _options('Line2D', options, ('color', 'linestyle', 'linewidth', 'alpha'))
        return self._ajoute(Serie('date', [_simple(x)] * 2, [0, 1], label, STYLES.get(options.get('linestyle', '-'), '-'), False, _couleur(options.get('color'))))

    def set_title(self, texte, **_):
        self.titre = str(texte)

    def set_xlabel(self, texte, **_):
        self.nom_x = str(texte)

    def set_ylabel(self, texte, **_):
        self.nom_y = str(texte)

    def _echelle(self, nom):
        if nom not in ('linear', 'log'):
            raise ValueError(f"{nom!r} is not a valid value for scale; supported values are 'linear', 'log'")
        return nom

    def set_xscale(self, nom):
        self.echelle_x = self._echelle(nom)

    def set_yscale(self, nom):
        self.echelle_y = self._echelle(nom)

    def set_xlim(self, gauche=None, droite=None):
        self.limites_x = tuple(gauche) if isinstance(gauche, (tuple, list)) else (gauche, droite)

    def set_ylim(self, bas=None, haut=None):
        self.limites_y = tuple(bas) if isinstance(bas, (tuple, list)) else (bas, haut)

    def legend(self, *_, **__):
        self.legende = True

    def grid(self, *_, **__):
        pass

    def get_title(self):
        return self.titre

    def get_xlabel(self):
        return self.nom_x

    def get_ylabel(self):
        return self.nom_y

    def get_xscale(self):
        return self.echelle_x

    def get_yscale(self):
        return self.echelle_y

    def get_xlim(self):
        return self.limites_x

    def get_ylim(self):
        return self.limites_y

    def _dessin(self):
        """Le dessin en quelques nombres : des points en moins quand il y en a trop, des abscisses régulières en deux nombres."""
        noms, series = [], []
        for s in self.series:
            if s.genre != 'histogramme':
                noms += [v for v in s.x if isinstance(v, str) and v not in noms]
        for s in self.series[:SERIES_MAX]:
            x, y = [noms.index(v) if isinstance(v, str) else v for v in s.x], s.y
            borne = NUAGE_MAX if s.genre == 'points' else POINTS_MAX
            if s.genre in ('courbe', 'points') and len(x) > borne:
                garde = sorted({round(k * (len(x) - 1) / (borne - 1)) for k in _entiers(borne)})
                x, y = [x[k] for k in garde], [y[k] for k in garde]
            pas = x[1] - x[0] if len(x) > 2 and None not in x else None
            regulier = s.genre == 'courbe' and pas and all(abs(x[k + 1] - x[k] - pas) < 1e-9 * abs(pas) + 1e-12 for k in _entiers(len(x) - 1))
            une = {'g': s.genre, 'x': [_simple(x[0]), pas] if regulier else [_court(v) for v in x], 'y': [_court(v) for v in y], 't': s.style}
            une |= {nom: v for nom, v in (('r', regulier), ('n', s.label), ('p', s.points)) if v}
            if s.couleur is not None:
                une['c'] = s.couleur
            series.append(une)
        tout = {'s': series, 'titre': self.titre, 'x': self.nom_x, 'y': self.nom_y, 'noms': noms[:POINTS_MAX], 'legende': self.legende,
                'lx': self.echelle_x == 'log', 'ly': self.echelle_y == 'log', 'bx': self.limites_x, 'by': self.limites_y}
        return {nom: v for nom, v in tout.items() if v}


_entiers = range                 # hist() a un paramètre qui s'appelle range, comme dans matplotlib
_figure: list[Axes] = []


def gca():
    if not _figure:
        _figure.append(Axes())
    return _figure[-1]


class Figure:
    def __init__(self, axes):
        self.axes = [axes]

    def savefig(self, *_, **__):
        pass

    def tight_layout(self, **_):
        pass


def figure(*_, **__):
    _figure[:] = [Axes()]
    return Figure(_figure[0])


def subplots(nrows=1, ncols=1, **_):
    if (nrows, ncols) != (1, 1):
        raise ValueError("Dans l'app, un seul graphique par figure.")
    dessin = figure()
    return dessin, dessin.axes[0]


def show(*_, **__):
    if _figure and _figure[-1].series:
        print(MARQUE + json.dumps(_figure[-1]._dessin(), ensure_ascii=False, separators=(',', ':')))
    _figure.clear()


def close(*_):
    _figure.clear()


clf = close


def savefig(*_, **__):
    pass


def tight_layout(**_):
    pass


def xticks(*_, **__):
    pass


yticks = xticks


def _vers(nom, autre=None):
    def commande(*donnees, **options):
        return getattr(gca(), autre or nom)(*donnees, **options)
    commande.__name__ = nom
    return commande


plot, scatter, bar, hist, axhline, axvline = map(_vers, ('plot', 'scatter', 'bar', 'hist', 'axhline', 'axvline'))
legend, grid = _vers('legend'), _vers('grid')
title, xlabel, ylabel = _vers('title', 'set_title'), _vers('xlabel', 'set_xlabel'), _vers('ylabel', 'set_ylabel')
xscale, yscale, xlim, ylim = (_vers(n, 'set_' + n) for n in ('xscale', 'yscale', 'xlim', 'ylim'))
