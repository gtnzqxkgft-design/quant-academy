from __future__ import annotations

# academy/lab/scipy_court.py et pytest_court.py : ce que les programmes du cours utilisent de SciPy et de pytest. Le premier test compare
# chaque loi, chaque test et chaque solveur au vrai SciPy, quand il est installé ; les autres lancent des programmes dans un Python neuf.

import json
import math
import subprocess
import sys
from pathlib import Path

import pytest

LAB = Path(__file__).resolve().parents[2] / 'academy' / 'lab'


def lance(source: str) -> dict:
    code = f'import json, sys; sys.path.insert(0, {str(LAB)!r}); import epreuve; print(json.dumps(epreuve.lancer(sys.stdin.read())))'
    out = subprocess.run([sys.executable, '-c', code], input=source, capture_output=True, text=True, encoding='utf-8', timeout=60, check=True)
    return json.loads(out.stdout)


@pytest.fixture(scope='module')
def court():
    from academy.lab import scipy_court
    return scipy_court


LOIS = {'norm': [(), (1, 2)], 't': [(1,), (3,), (29,), (251,), (4, .1, .02)], 'chi2': [(1,), (2,), (10,), (250,)],
        'expon': [(), (0, 3)], 'uniform': [(), (-1, 4)], 'binom': [(10, .3), (250, .01), (1000, .5)], 'poisson': [(2.5,), (40,)]}
X = [-6, -2.5, -1, -0.1, 0, 0.3, 1, 1.96, 4, 9]
K = [-1, 0, 1, 3, 7, 30, 500]
Q = [1e-6, .001, .01, .05, .3, .5, .7, .95, .975, .999]


def _pres(obtenu, attendu, rel=1e-8) -> None:
    np = pytest.importorskip('numpy')
    np.testing.assert_allclose(np.asarray(obtenu, float), np.asarray(attendu, float), rtol=rel, atol=1e-13)


@pytest.mark.parametrize('nom', LOIS)
def test_laws_equal_scipy(court, nom: str) -> None:
    vraie, la = getattr(pytest.importorskip('scipy.stats'), nom), getattr(court, nom)
    discrete = nom in ('binom', 'poisson')
    for p in LOIS[nom]:
        for methode in ('pmf' if discrete else 'pdf', 'cdf', 'sf'):
            for x in K if discrete else X:
                if not (nom == 'chi2' and x == 0):          # la densité y est infinie pour un seul degré de liberté
                    _pres(getattr(la, methode)(x, *p), getattr(vraie, methode)(x, *p))
        _pres([la.ppf(q, *p) for q in Q], vraie.ppf(Q, *p))
        _pres([la.mean(*p), la.var(*p), la.std(*p)], [vraie.mean(*p), vraie.var(*p), vraie.std(*p)])
        _pres(la(*p).interval(0.95), vraie(*p).interval(0.95))


@pytest.mark.parametrize('n', [3, 8, 40, 252])
def test_statistical_tests_equal_scipy(court, n: int) -> None:
    np, vrai = pytest.importorskip('numpy'), pytest.importorskip('scipy.stats')
    h = np.random.default_rng(n)
    x, y = h.normal(.1, 1, n), h.normal(0, 2, n + 2)
    for alternative in ('two-sided', 'less', 'greater'):
        a, b = court.ttest_1samp(x, 0, alternative=alternative), vrai.ttest_1samp(x, 0, alternative=alternative)
        _pres([*a, a.df], [b.statistic, b.pvalue, b.df])
        a, b = court.ttest_rel(x, y[:n], alternative=alternative), vrai.ttest_rel(x, y[:n], alternative=alternative)
        _pres([*a, a.df], [b.statistic, b.pvalue, b.df])
        for egales in (True, False):
            a, b = (m.ttest_ind(x, y, equal_var=egales, alternative=alternative) for m in (court, vrai))
            _pres([*a, a.df], [b.statistic, b.pvalue, b.df])
    _pres(court.ttest_1samp(x, 0).confidence_interval(.9), vrai.ttest_1samp(x, 0).confidence_interval(.9))
    _pres([court.skew(x), court.kurtosis(x), *court.norm.fit(x)], [vrai.skew(x), vrai.kurtosis(x), *vrai.norm.fit(x)])
    _pres(list(court.jarque_bera(x)), [vrai.jarque_bera(x).statistic, vrai.jarque_bera(x).pvalue])
    _pres(list(court.pearsonr(x, y[:n])), [vrai.pearsonr(x, y[:n]).statistic, vrai.pearsonr(x, y[:n]).pvalue])
    a, b = court.linregress(x, y[:n]), vrai.linregress(x, y[:n])
    _pres(list(a), [b.slope, b.intercept, b.rvalue, b.pvalue, b.stderr])


def test_solvers(court) -> None:
    prix = lambda r: sum(4 / (1 + r) ** i for i in range(1, 11)) + 100 / (1 + r) ** 10 - 95
    for f, a, b in ((prix, 0, .2), (math.cos, 0, 3), (lambda x: x ** 3 - 2, 0, 5), (lambda x: math.exp(-x) - x, 0, 1)):
        r = court.brentq(f, a, b)
        assert abs(f(r)) < 1e-9 and court.newton(f, b * .4) == pytest.approx(r, abs=1e-7)
    with pytest.raises(ValueError, match='different signs'):
        court.brentq(math.cos, 0, 1)
    assert court.minimize_scalar(lambda x: (x - 2) ** 2 + 1, bounds=(0, 5)).x == pytest.approx(2, abs=1e-6)
    assert court.minimize_scalar(lambda x: (x + 30) ** 2).x == pytest.approx(-30, abs=1e-5)
    for f, depart, bornes, attendu in ((lambda v: (1 - v[0]) ** 2 + 100 * (v[1] - v[0] ** 2) ** 2, [-1, 2], None, [1, 1]),
                                       (lambda v: (v[0] - 3) ** 2 + (v[1] + 1) ** 2, [0, 0], [(0, 2), (0, None)], [2, 0]),
                                       (lambda v: sum((v[i] - i) ** 2 * (i + 1) for i in range(4)), [5, 5, 5, 5], None, [0, 1, 2, 3])):
        r = court.minimize(f, depart, bounds=bornes)
        assert r.success and list(r.x) == pytest.approx(attendu, abs=1e-6)


ESSAIS = '''
import pytest

def rendement(avant, apres):
    if avant <= 0:
        raise ValueError('prix négatif')
    return apres / avant - 1

def test_juste():
    assert rendement(100, 110) == pytest.approx(0.1)

def test_faux():
    assert rendement(100, 150) == 0.6

@pytest.mark.parametrize('a, b, r', [(10, 10, 0), (10, 5, -0.4)])
def test_deux(a, b, r):
    assert rendement(a, b) == pytest.approx(r)

def test_erreur():
    with pytest.raises(ValueError, match='négatif'):
        rendement(0, 1)

def test_pas_d_erreur():
    with pytest.raises(ValueError):
        rendement(1, 1)

print(pytest.main())
'''


def test_pytest_runs_the_tests_of_the_program() -> None:
    r = lance(ESSAIS)
    assert r['erreur'] is None
    assert r['sortie'] == '''test_juste PASSED
test_faux FAILED
test_deux[10-10-0] PASSED
test_deux[10-5--0.4] FAILED
test_erreur PASSED
test_pas_d_erreur FAILED

____ test_faux ____
>   assert rendement(100, 150) == 0.6
E   assert 0.5 == 0.6

____ test_deux[10-5--0.4] ____
>   assert rendement(a, b) == pytest.approx(r)
E   assert -0.5 == -0.4 ± 4.0e-07

____ test_pas_d_erreur ____
>   with pytest.raises(ValueError):
E   Failed: DID NOT RAISE <class 'ValueError'>

3 failed, 3 passed
1
'''


@pytest.mark.parametrize('attendu, obtenu', [(0.3, 0.1 + 0.2), (0.3, 0.3001), ([1, 2], [1, 2.0000001]), ({'a': 1}, {'a': 1.1}), (1e9, 1e9 + 10), (0, 1e-13), ('a', 'a')])
def test_approx_agrees_with_pytest(attendu, obtenu) -> None:
    from academy.lab import pytest_court
    assert (obtenu == pytest_court.approx(attendu)) == (obtenu == pytest.approx(attendu))
    if isinstance(attendu, float):
        assert repr(pytest_court.approx(attendu)) == repr(pytest.approx(attendu))


def test_each_program_starts_afresh() -> None:
    r = lance('from scipy import stats\nstats.norm = 3\nimport scipy.optimize\nprint(stats.norm)')
    assert (r['sortie'], r['erreur']) == ('3\n', None)
    assert lance('from scipy import stats\nprint(stats.norm.ppf(0.975))')['sortie'].startswith('1.95996398454')
    assert "no attribute 'gamma'" in lance('from scipy import stats\nstats.gamma')['erreur']['brut']
    assert 'import numpy' in lance('from scipy import stats\nstats.norm.cdf([1, 2])')['erreur']['brut']
    code = f'import sys; sys.path.insert(0, {str(LAB)!r}); import epreuve; epreuve.lancer("import pytest, scipy.stats"); print("pytest" in sys.modules)'
    assert subprocess.run([sys.executable, '-c', code], capture_output=True, text=True, encoding='utf-8', timeout=60).stdout == 'False\n'
