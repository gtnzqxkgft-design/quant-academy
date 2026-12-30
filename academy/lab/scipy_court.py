from __future__ import annotations

# Ce que `from scipy import stats, optimize` donne dans l'app. SciPy pèse trop lourd pour un téléphone : ce fichier en garde les lois,
# les tests et les solveurs du cours, avec les mêmes noms et les mêmes résultats (tests/academy/test_scipy_court.py les compare à SciPy).
# epreuve.py le lit quand un programme en a besoin. Une liste ou un tableau donne un tableau NumPy, si le programme importe numpy.

import collections
import math
import random
import statistics
import sys


# --- Fonctions de base --------------------------------------------------------------------------------------------------------

def _gamma_basse(a, x):
    """La part de la fonction gamma avant x, entre 0 et 1 : série, ou fraction continue quand x est grand."""
    if x <= 0:
        return 0.0
    facteur = math.exp(-x + a * math.log(x) - math.lgamma(a))
    if x < a + 1:
        terme = somme = 1 / a
        n = a
        while abs(terme) > abs(somme) * 1e-17:
            n += 1
            terme *= x / n
            somme += terme
        return somme * facteur
    b, c = x + 1 - a, 1e300
    d = h = 1 / b
    for i in range(1, 1000):
        an = -i * (i - a)
        b += 2
        d = 1 / ((an * d + b) or 1e-300)
        c = (b + an / c) or 1e-300
        h *= d * c
        if abs(d * c - 1) < 1e-16:
            break
    return 1 - facteur * h


def _beta(a, b, x):
    """La part de la fonction bêta avant x, entre 0 et 1."""
    if x <= 0 or x >= 1:
        return 0.0 if x <= 0 else 1.0
    if x > (a + 1) / (a + b + 2):
        return 1 - _beta(b, a, 1 - x)
    facteur = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log1p(-x)) / a
    c, d = 1.0, 1 / ((1 - (a + b) * x / (a + 1)) or 1e-300)
    h = d
    for m in range(1, 1000):
        for k in (m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m)), -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))):
            d = 1 / ((1 + k * d) or 1e-300)
            c = (1 + k / c) or 1e-300
            h *= d * c
        if abs(d * c - 1) < 1e-16:
            break
    return facteur * h


def _inverse(cdf, q, bas, haut):
    """La valeur où cdf atteint q, par moitiés."""
    for _ in range(200):
        milieu = (bas + haut) / 2
        if milieu in (bas, haut):
            break
        bas, haut = (milieu, haut) if cdf(milieu) < q else (bas, milieu)
    return (bas + haut) / 2


def _liste(x):
    if hasattr(x, 'tolist'):
        x = x.tolist()
    return x if isinstance(x, (list, tuple)) else None


def _partout(f, x):
    """f sur un nombre, ou sur chaque valeur d'une liste ou d'un tableau."""
    valeurs = _liste(x)
    if valeurs is None:
        if hasattr(x, 'to_list'):
            valeurs = x.to_list()
        else:
            return f(float(x))
    return _tableau([_partout(f, v) for v in valeurs])


def _tableau(valeurs):
    numpy = sys.modules.get('numpy')
    if numpy is None:
        raise TypeError("dans l'app, ajoute « import numpy as np » pour donner une liste à scipy")
    return numpy.array(valeurs)


def _donnees(x, minimum=2):
    valeurs = [float(v) for v in (_liste(x) or (x.to_list() if hasattr(x, 'to_list') else list(x)))]
    if len(valeurs) < minimum:
        raise ValueError(f'il faut au moins {minimum} valeurs')
    return valeurs


# --- Les lois -------------------------------------------------------------------------------------------------------------------

class _Loi:
    """Une loi continue : formes (df…), puis loc et scale. `norm(2, 3)` la fige, comme dans SciPy."""

    formes, bas = 0, -math.inf

    def __call__(self, *args, **kw):
        return _Figee(self, args, kw)

    def _regle(self, args, kw):
        noms = [*self.noms, 'loc', 'scale']
        if len(args) > len(noms) or any(k not in noms or k in noms[:len(args)] for k in kw):
            raise TypeError(f'paramètres attendus : {", ".join(noms)}')
        p = {'loc': 0, 'scale': 1, **dict(zip(noms, args)), **kw}
        manque = [n for n in self.noms if n not in p]
        if manque:
            raise TypeError(f'il manque un paramètre : {manque[0]}')
        return [p[n] for n in self.noms], p['loc'], p['scale']

    def pdf(self, x, *args, **kw):
        f, loc, s = self._regle(args, kw)
        return _partout(lambda v: self._pdf((v - loc) / s, *f) / s if s > 0 else math.nan, x)

    def cdf(self, x, *args, **kw):
        f, loc, s = self._regle(args, kw)
        return _partout(lambda v: self._cdf((v - loc) / s, *f) if s > 0 else math.nan, x)

    def sf(self, x, *args, **kw):
        f, loc, s = self._regle(args, kw)
        return _partout(lambda v: self._sf((v - loc) / s, *f) if s > 0 else math.nan, x)

    def ppf(self, q, *args, **kw):
        f, loc, s = self._regle(args, kw)

        def un(v):
            if not 0 <= v <= 1 or not s > 0:
                return math.nan
            return loc + s * (self.bas if v == 0 else math.inf if v == 1 else self._ppf(v, *f))
        return _partout(un, q)

    def isf(self, q, *args, **kw):
        return self.ppf(1 - q, *args, **kw)

    def interval(self, confidence, *args, **kw):
        cote = (1 - confidence) / 2
        return self.ppf(cote, *args, **kw), self.ppf(1 - cote, *args, **kw)

    def mean(self, *args, **kw):
        f, loc, s = self._regle(args, kw)
        return float(loc + s * self._moments(*f)[0])

    def var(self, *args, **kw):
        f, loc, s = self._regle(args, kw)
        return float(s * s * self._moments(*f)[1])

    def std(self, *args, **kw):
        return math.sqrt(self.var(*args, **kw))

    def rvs(self, *args, size=None, random_state=None, **kw):
        """Tire au hasard. Les tirages ne sont pas ceux de SciPy : seule leur loi est la même."""
        h = random.Random(random_state) if random_state is not None else random
        un = lambda: self.ppf(h.random() or 0.5, *args, **kw)
        return un() if size is None else _tableau([un() for _ in range(size)])

    def _sf(self, x, *f):
        return 1 - self._cdf(x, *f)

    def _ppf(self, q, *f):
        haut = 1.0
        while self._cdf(haut, *f) < q:
            haut *= 2
        bas = max(self.bas, -1.0)
        while self.bas == -math.inf and self._cdf(bas, *f) > q:
            bas *= 2
        return _inverse(lambda v: self._cdf(v, *f), q, bas, haut)


class _Figee:
    """`loi = norm(0, 0.02)` : les paramètres sont donnés une fois."""

    def __init__(self, loi, args, kw):
        loi._regle(args, kw)
        self._a = loi, args, kw

    def __getattr__(self, nom):
        loi, args, kw = self.__dict__['_a']
        methode = getattr(loi, nom)
        if nom.startswith('_') or nom == 'fit':
            raise AttributeError(nom)
        return (lambda *x, **autres: methode(*x, *args, **kw, **autres))


class _Normale(_Loi):
    noms = ()

    def _pdf(self, x):
        return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)

    def _cdf(self, x):
        return math.erfc(-x / math.sqrt(2)) / 2

    def _sf(self, x):
        return math.erfc(x / math.sqrt(2)) / 2

    def _ppf(self, q):
        return statistics.NormalDist().inv_cdf(q)

    def _moments(self):
        return 0, 1

    def fit(self, data):
        """La moyenne et l'écart type des données (divisé par n, comme dans SciPy)."""
        x = _donnees(data, 1)
        return statistics.fmean(x), statistics.pstdev(x)


class _Student(_Loi):
    noms = ('df',)

    def _pdf(self, x, df):
        return math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2) - (df + 1) / 2 * math.log1p(x * x / df)) / math.sqrt(df * math.pi)

    def _sf(self, x, df):
        queue = _beta(df / 2, 0.5, df / (df + x * x)) / 2
        return queue if x > 0 else 1 - queue

    def _cdf(self, x, df):
        return self._sf(-x, df)

    def _ppf(self, q, df):
        if q == 0.5:
            return 0.0
        return super()._ppf(q, df) if q > 0.5 else -super()._ppf(1 - q, df)

    def _moments(self, df):
        return (0 if df > 1 else math.inf), (df / (df - 2) if df > 2 else math.inf if df > 1 else math.nan)


class _Khi2(_Loi):
    noms, bas = ('df',), 0

    def _pdf(self, x, df):
        return math.exp((df / 2 - 1) * math.log(x) - x / 2 - df / 2 * math.log(2) - math.lgamma(df / 2)) if x > 0 else 0.0

    def _cdf(self, x, df):
        return _gamma_basse(df / 2, x / 2)

    def _moments(self, df):
        return df, 2 * df


class _Exponentielle(_Loi):
    noms, bas = (), 0

    def _pdf(self, x):
        return math.exp(-x) if x >= 0 else 0.0

    def _cdf(self, x):
        return -math.expm1(-x) if x > 0 else 0.0

    def _sf(self, x):
        return math.exp(-x) if x > 0 else 1.0

    def _ppf(self, q):
        return -math.log1p(-q)

    def _moments(self):
        return 1, 1


class _Uniforme(_Loi):
    noms, bas = (), 0

    def _pdf(self, x):
        return 1.0 if 0 <= x <= 1 else 0.0

    def _cdf(self, x):
        return min(1.0, max(0.0, x))

    def ppf(self, q, *args, **kw):
        _, loc, s = self._regle(args, kw)
        return _partout(lambda v: loc + s * v if 0 <= v <= 1 else math.nan, q)

    def _moments(self):
        return 0.5, 1 / 12


class _Discrete(_Loi):
    """binom et poisson : pmf au lieu de pdf, et pas de scale."""

    def _regle(self, args, kw):
        if 'scale' in kw or len(args) > len(self.noms) + 1:
            raise TypeError('une loi discrète n\'a pas de scale')
        return super()._regle(args, kw)

    def pdf(self, *_, **__):
        raise AttributeError('une loi discrète a une pmf, pas une pdf')

    def pmf(self, k, *args, **kw):
        f, loc, _ = self._regle(args, kw)
        return _partout(lambda v: self._pmf(int(v - loc), *f) if v == int(v) else 0.0, k)

    def _cdf(self, x, *f):
        return min(1.0, math.fsum(self._pmf(k, *f) for k in range(0, int(math.floor(x)) + 1)))

    def _sf(self, x, *f):
        return max(0.0, 1 - self._cdf(x, *f))

    def _ppf(self, q, *f):
        k, somme = 0, self._pmf(0, *f)
        while somme < q * (1 - 1e-14):
            k += 1
            somme += self._pmf(k, *f)
        return float(k)


class _Binomiale(_Discrete):
    noms, bas = ('n', 'p'), -1

    def _pmf(self, k, n, p):
        return math.comb(n, k) * p ** k * (1 - p) ** (n - k) if 0 <= k <= n else 0.0

    def _cdf(self, x, n, p):
        return 1.0 if x >= n else super()._cdf(x, n, p)

    def _moments(self, n, p):
        return n * p, n * p * (1 - p)


class _Poisson(_Discrete):
    noms, bas = ('mu',), -1

    def _pmf(self, k, mu):
        return math.exp(k * math.log(mu) - mu - math.lgamma(k + 1)) if k >= 0 else 0.0

    def _moments(self, mu):
        return mu, mu


norm, t, chi2, expon, uniform, binom, poisson = _Normale(), _Student(), _Khi2(), _Exponentielle(), _Uniforme(), _Binomiale(), _Poisson()


# --- Les tests ------------------------------------------------------------------------------------------------------------------

class TtestResult(collections.namedtuple('TtestResult', 'statistic pvalue')):
    """statistic et pvalue, à lire par leur nom ou à déballer ; df donne les degrés de liberté."""

    def __repr__(self):
        return f'TtestResult(statistic={self.statistic!r}, pvalue={self.pvalue!r}, df={self.df!r})'

    def confidence_interval(self, confidence_level=0.95):
        ecart = t.ppf((1 + confidence_level) / 2, self.df) * self._erreur
        return collections.namedtuple('ConfidenceInterval', 'low high')(self._estimation - ecart, self._estimation + ecart)


SignificanceResult = collections.namedtuple('SignificanceResult', 'statistic pvalue')
LinregressResult = collections.namedtuple('LinregressResult', 'slope intercept rvalue pvalue stderr')


def _student(estimation, reference, erreur, df, alternative):
    if alternative not in ('two-sided', 'less', 'greater'):
        raise ValueError("alternative vaut 'two-sided', 'less' ou 'greater'")
    s = (estimation - reference) / erreur if erreur else math.nan if estimation == reference else math.copysign(math.inf, estimation - reference)
    p = {'two-sided': lambda: 2 * t.sf(abs(s), df), 'greater': lambda: t.sf(s, df), 'less': lambda: t.cdf(s, df)}[alternative]()
    r = TtestResult(s, min(1.0, p))
    r.df, r._estimation, r._erreur = df, estimation, erreur
    return r


def ttest_1samp(a, popmean, *, alternative='two-sided'):
    x = _donnees(a)
    return _student(statistics.fmean(x), popmean, statistics.stdev(x) / math.sqrt(len(x)), len(x) - 1, alternative)


def ttest_rel(a, b, *, alternative='two-sided'):
    x, y = _donnees(a), _donnees(b)
    if len(x) != len(y):
        raise ValueError('les deux listes doivent avoir la même longueur')
    return ttest_1samp([u - v for u, v in zip(x, y)], 0, alternative=alternative)


def ttest_ind(a, b, *, equal_var=True, alternative='two-sided'):
    x, y = _donnees(a), _donnees(b)
    n, m, v, w = len(x), len(y), statistics.variance(x), statistics.variance(y)
    if equal_var:
        df = n + m - 2
        erreur = math.sqrt(((n - 1) * v + (m - 1) * w) / df * (1 / n + 1 / m))
    else:
        erreur = math.sqrt(v / n + w / m)
        df = (v / n + w / m) ** 2 / ((v / n) ** 2 / (n - 1) + (w / m) ** 2 / (m - 1))
    return _student(statistics.fmean(x) - statistics.fmean(y), 0, erreur, df, alternative)


def _moment(x, k):
    m = statistics.fmean(x)
    return math.fsum((v - m) ** k for v in x) / len(x)


def skew(a):
    x = _donnees(a)
    return _moment(x, 3) / _moment(x, 2) ** 1.5


def kurtosis(a, fisher=True):
    x = _donnees(a)
    return _moment(x, 4) / _moment(x, 2) ** 2 - (3 if fisher else 0)


def jarque_bera(x):
    s = len(_donnees(x)) / 6 * (skew(x) ** 2 + kurtosis(x) ** 2 / 4)
    return SignificanceResult(s, chi2.sf(s, 2))


def pearsonr(x, y):
    u, v = _donnees(x), _donnees(y)
    r = max(-1.0, min(1.0, statistics.correlation(u, v)))
    df = len(u) - 2
    s = math.inf if abs(r) == 1 else abs(r) * math.sqrt(df / (1 - r * r))
    return collections.namedtuple('PearsonRResult', 'statistic pvalue')(r, 2 * t.sf(s, df) if s < math.inf else 0.0)


def linregress(x, y):
    u, v = _donnees(x), _donnees(y)
    r = pearsonr(u, v)
    pente = r.statistic * statistics.stdev(v) / statistics.stdev(u)
    erreur = math.sqrt((1 - r.statistic ** 2) / (len(u) - 2)) * statistics.stdev(v) / statistics.stdev(u)
    return LinregressResult(pente, statistics.fmean(v) - pente * statistics.fmean(u), r.statistic, r.pvalue, erreur)


# --- Les solveurs -----------------------------------------------------------------------------------------------------------------

class OptimizeResult(dict):
    """Ce que rend un solveur : r.x, r.fun, r.success, r.message, r.nfev."""

    __getattr__ = dict.__getitem__


def brentq(f, a, b, args=(), xtol=2e-12, rtol=8.881784197001252e-16, maxiter=100, full_output=False):
    """La racine de f entre a et b, par la méthode de Brent : f doit changer de signe entre les deux."""
    a, b = float(a), float(b)
    fa, fb = f(a, *args), f(b, *args)
    if fa * fb > 0:
        raise ValueError('f(a) and f(b) must have different signs')
    c, fc, d, e, n = a, fa, b - a, b - a, 0
    if fa == 0 or fb == 0:
        b = a if fa == 0 else b
    while fa != 0 and fb != 0:
        if fb * fc > 0:
            c, fc, d, e = a, fa, b - a, b - a
        if abs(fc) < abs(fb):
            a, b, c, fa, fb, fc = b, c, b, fb, fc, fb
        tol, milieu = (xtol + rtol * abs(b)) / 2, (c - b) / 2
        if abs(milieu) <= tol or fb == 0:
            break
        if n == maxiter:
            raise RuntimeError(f'Failed to converge after {maxiter} iterations.')
        n += 1
        if abs(e) >= tol and abs(fa) > abs(fb):
            s = fb / fa
            p, q = (2 * milieu * s, 1 - s) if a == c else (
                s * (2 * milieu * (fa / fc) * (fa / fc - fb / fc) - (b - a) * (fb / fc - 1)), (fa / fc - 1) * (fb / fc - 1) * (s - 1))
            p, q = (abs(p), -q) if p > 0 else (-p, q)
            d, e = (p / q, d) if 2 * p < min(3 * milieu * q - abs(tol * q), abs(e * q)) else (milieu, milieu)
        else:
            d = e = milieu
        a, fa = b, fb
        b += d if abs(d) > tol else math.copysign(tol, milieu)
        fb = f(b, *args)
    return (b, OptimizeResult(root=b, iterations=n, converged=True)) if full_output else b


def newton(func, x0, fprime=None, args=(), tol=1.48e-8, maxiter=50):
    """La racine près de x0 : méthode de Newton avec la dérivée fprime, ou de la sécante sans elle."""
    x = float(x0)
    if fprime:
        for _ in range(maxiter):
            y, pente = func(x, *args), fprime(x, *args)
            if y == 0:
                return x
            if pente == 0:
                raise RuntimeError('Derivative was zero.')
            neuf = x - y / pente
            if abs(neuf - x) <= tol:
                return neuf
            x = neuf
    else:
        p0, p1 = x, x * (1 + 1e-4) + (1e-4 if x >= 0 else -1e-4)
        q0, q1 = func(p0, *args), func(p1, *args)
        for _ in range(maxiter):
            if q1 == q0:
                return (p1 + p0) / 2
            x = p1 - q1 * (p1 - p0) / (q1 - q0)
            if abs(x - p1) <= tol:
                return x
            p0, q0, p1, q1 = p1, q1, x, func(x, *args)
    raise RuntimeError(f'Failed to converge after {maxiter} iterations, value is {x}.')


def minimize_scalar(fun, bounds=None, args=(), method=None):
    """Le minimum d'une fonction d'une variable, dans bounds ou partout."""
    n = [0]

    def f(x):
        n[0] += 1
        return fun(x, *args)
    or_ = (3 - math.sqrt(5)) / 2
    if bounds is None:
        a, b = 0.0, 1.0
        if f(b) > f(a):
            a, b = b, a
        c = b + 1.618034 * (b - a)
        while f(c) < f(b) and abs(c) < 1e12:
            a, b, c = b, c, c + 1.618034 * (c - b)
        bas, haut = min(a, c), max(a, c)
    else:
        bas, haut = map(float, bounds)
        if bas > haut:
            raise ValueError('The lower bound exceeds the upper bound.')
    u, v = bas + or_ * (haut - bas), haut - or_ * (haut - bas)
    fu, fv = f(u), f(v)
    while haut - bas > 1e-9 * (1 + abs(bas) + abs(haut)):
        if fu <= fv:
            haut, v, fv = v, u, fu
            u = bas + or_ * (haut - bas)
            fu = f(u)
        else:
            bas, u, fu = u, v, fv
            v = haut - or_ * (haut - bas)
            fv = f(v)
    x = (bas + haut) / 2
    return OptimizeResult(x=x, fun=f(x), success=True, message='Solution found.', nfev=n[0])


def minimize(fun, x0, args=(), method=None, bounds=None, options=None):
    """Le minimum d'une fonction de plusieurs variables, à partir de x0, par la méthode de Nelder et Mead, relancée jusqu'à ne plus
    rien gagner. bounds : une liste de couples (min, max). Pas de contraintes dans l'app."""
    depart = _liste(x0)
    depart = [float(v) for v in (depart if depart is not None else [x0])]
    k, compte, limite = len(depart), [0], (options or {}).get('maxiter', 4000 * len(depart))
    bornes = bounds or [(None, None)] * k

    def dedans(x):
        return [max(v if a is None else max(v, a), -math.inf) if b is None else min(v if a is None else max(v, a), b) for v, (a, b) in zip(x, bornes)]

    def f(x):
        compte[0] += 1
        return float(fun(_tableau(x) if 'numpy' in sys.modules else list(x), *args))
    x = dedans(depart)
    fx = f(x)
    for pas in (0.05, 0.01, 0.002):
        sommets = [(fx, x)]
        for i in range(k):
            y = list(x)
            y[i] += pas * abs(y[i]) if y[i] else pas * 0.005 / 0.05
            y = dedans(y)
            if y == x:
                y[i] -= 2 * pas * (abs(y[i]) or 0.1)
                y = dedans(y)
            sommets.append((f(y), y))
        while compte[0] < limite:
            sommets.sort(key=lambda s: s[0])
            if (sommets[-1][0] - sommets[0][0] <= 1e-14 * (1 + abs(sommets[0][0]))
                    and max(abs(a - b) for s in sommets[1:] for a, b in zip(s[1], sommets[0][1])) <= 1e-8 * (1 + max(map(abs, sommets[0][1])))):
                break
            centre = [math.fsum(s[1][i] for s in sommets[:-1]) / k for i in range(k)]
            vers = lambda c: dedans([m + c * (m - p) for m, p in zip(centre, sommets[-1][1])])
            y = vers(1)
            fy = f(y)
            if fy < sommets[0][0]:
                z = vers(2)
                fz = f(z)
                sommets[-1] = (fz, z) if fz < fy else (fy, y)
            elif fy < sommets[-2][0]:
                sommets[-1] = (fy, y)
            else:
                z = vers(0.5 if fy < sommets[-1][0] else -0.5)
                fz = f(z)
                if fz < min(fy, sommets[-1][0]):
                    sommets[-1] = (fz, z)
                else:
                    m = sommets[0][1]
                    sommets[1:] = [(f(q), q) for q in ([(a + b) / 2 for a, b in zip(s[1], m)] for s in sommets[1:])]
        fx, x = min(sommets, key=lambda s: s[0])
    bon = compte[0] < limite
    return OptimizeResult(x=_tableau(x) if 'numpy' in sys.modules else list(x), fun=fx, success=bon, nfev=compte[0],
                          message='Optimization terminated successfully.' if bon else 'Maximum number of iterations has been exceeded.')


STATS = {n: globals()[n] for n in ('norm', 't', 'chi2', 'expon', 'uniform', 'binom', 'poisson', 'ttest_1samp', 'ttest_ind', 'ttest_rel', 'skew', 'kurtosis',
                                   'jarque_bera', 'pearsonr', 'linregress')}
OPTIMIZE = {n: globals()[n] for n in ('brentq', 'newton', 'minimize_scalar', 'minimize', 'OptimizeResult')}
