from __future__ import annotations

# academy/lab/graphique.py: the drawing commands of the courses, under the name `matplotlib.pyplot`. They must say and compute what
# the real matplotlib does; the last test compares both when it is installed.

import json
import subprocess
import sys
from pathlib import Path

import pytest

LAB = Path(__file__).resolve().parents[2] / 'academy' / 'lab'
MARQUE = '\x1dgraphique '

PROGRAMME = '''
fig, ax = plt.subplots()
a, = ax.plot([1, 2, 3], [4, 6, 5], 'r--', label='A')
b, = ax.plot([10, 20, 15], marker='o')
hauteurs, bords, _ = ax.hist([1, 2, 2, 3, 3, 3, 9], bins=4)
ax.set_title('Titre'); ax.set_xlabel('x'); ax.set_ylabel('y'); ax.set_yscale('log')
ax.legend()
vu = [list(map(float, a.get_xdata())), list(map(float, a.get_ydata())), a.get_linestyle(), a.get_label(),
      list(map(float, b.get_xdata())), b.get_linestyle(), list(map(float, hauteurs)), list(map(float, bords)),
      ax.get_title(), ax.get_xlabel(), ax.get_ylabel(), ax.get_xscale(), ax.get_yscale(), len(ax.lines)]
'''


def lance(source: str) -> dict:
    """Le programme, dans un Python neuf : epreuve.py remplace matplotlib pour tout le processus."""
    done = subprocess.run([sys.executable, '-c', 'import epreuve, json, sys; print(json.dumps(epreuve.lancer(sys.stdin.read())))'], input=source,
                          cwd=LAB, text=True, encoding='utf-8', capture_output=True, timeout=60, check=True)
    return json.loads(done.stdout)


def dessins(sortie: str) -> list[dict]:
    return [json.loads(ligne[len(MARQUE):]) for ligne in sortie.split('\n') if ligne.startswith(MARQUE)]


def test_what_is_drawn() -> None:
    vu = lance('''import matplotlib.pyplot as plt
print('avant')
plt.plot([100, 110, 121], label='A')
plt.scatter([0, 1], [100, None])
plt.bar(['u', 'v'], [3, -1])
plt.axhline(100, linestyle='--')
plt.title('T'); plt.xlabel('jour'); plt.yscale('log'); plt.legend()
plt.show()
plt.show()
plt.hist([1, 2, 2, 3], bins=[1, 2, 3])
plt.show()''')
    assert vu['etat'] == 'fini' and vu['sortie'].startswith('avant\n')
    premier, second = dessins(vu['sortie'])                 # la deuxième commande show() n'a plus rien à montrer
    assert [s['g'] for s in premier['s']] == ['courbe', 'points', 'barres', 'niveau']
    assert premier['s'][0] == {'g': 'courbe', 'x': [0, 1], 'y': [100, 110, 121], 't': '-', 'r': True, 'n': 'A'}
    assert premier['s'][1]['y'] == [100, None] and premier['s'][2]['x'] == [0, 1] and premier['s'][3]['t'] == '--'
    assert (premier['titre'], premier['x'], premier['noms'], premier['ly'], premier['legende']) == ('T', 'jour', ['u', 'v'], True, True)
    assert second['s'][0]['x'] == [1, 2, 3] and second['s'][0]['y'] == [1, 3]


def test_a_long_series_fits_in_the_output() -> None:
    vu = lance('import matplotlib.pyplot as plt\nfor k in range(3):\n    plt.plot([100 + 0.123 * j * k for j in range(5000)])\nplt.show()')
    assert vu['etat'] == 'fini'
    (dessin,) = dessins(vu['sortie'])
    assert all(len(s['y']) == 80 for s in dessin['s']) and dessin['s'][2]['x'][-1] == 4999


@pytest.mark.parametrize('ligne, message', [
    ('plt.plot([1, 2], [1, 2, 3])', 'ValueError: x and y must have same first dimension, but have shapes (2,) and (3,)'),
    ("plt.plot([1, 2], colour='red')", "AttributeError: Line2D.set() got an unexpected keyword argument 'colour'"),
    ('plt.dessine()', "AttributeError: module 'matplotlib.pyplot' has no attribute 'dessine'"),
    ('plt.scatter([1], [1, 2])', 'ValueError: x and y must be the same size'),
])
def test_errors_have_the_words_of_matplotlib(ligne: str, message: str) -> None:
    assert lance('import matplotlib.pyplot as plt\n' + ligne)['erreur']['brut'] == message


def test_each_program_starts_with_a_blank_sheet() -> None:
    done = subprocess.run([sys.executable, '-c', '''import epreuve
epreuve.lancer("import matplotlib.pyplot as plt\\nplt.plot([1, 2])\\nplt.title = 3")
print(repr(epreuve.lancer("import matplotlib.pyplot as plt\\nplt.show()\\nplt.title(1)\\nprint(plt.gca().lines)")['sortie']))'''],
                          cwd=LAB, text=True, encoding='utf-8', capture_output=True, timeout=60, check=True)
    assert done.stdout == repr('[]\n') + '\n'


def test_a_function_that_draws_is_seen_by_the_learner() -> None:
    source = 'import matplotlib.pyplot as plt\ndef f(y):\n    plt.plot(y)\n    plt.show()\n    return len(y)'
    spec = {'tests': [{'appel': 'f([1, 2])', 'attendu': '2'}, {'appel': 'f([1, 2, 3])', 'attendu': '3', 'cache': True}]}
    done = subprocess.run([sys.executable, '-c', 'import epreuve, json, sys; s, spec = json.load(sys.stdin)\n'
                           'print(json.dumps([epreuve.lancer(s, spec, ["f([1, 2])"]), epreuve.verifier(s, spec), epreuve.verifier(s.replace("len(y)", "0"), spec)]))'],
                          input=json.dumps([source, spec]), cwd=LAB, text=True, encoding='utf-8', capture_output=True, timeout=60, check=True)
    lancer, juste, faux = json.loads(done.stdout)
    assert (lancer['sortie'], juste['etat'], faux['etat']) == ('', 'juste', 'faux')
    for vu in (lancer, juste, faux):                        # le dessin du test caché n'est pas montré
        (dessin,) = dessins('\n'.join(vu['dessins']))
        assert dessin['s'][0]['y'] == [1, 2]


def test_same_answers_as_matplotlib() -> None:
    pytest.importorskip('matplotlib')
    vrai = subprocess.run([sys.executable, '-c', "import matplotlib; matplotlib.use('Agg')\nimport matplotlib.pyplot as plt" + PROGRAMME + 'import json; print(json.dumps(vu))'],
                          text=True, encoding='utf-8', capture_output=True, timeout=120, check=True).stdout
    assert json.loads(lance('import matplotlib.pyplot as plt' + PROGRAMME + 'import json; print(json.dumps(vu))')['sortie']) == json.loads(vrai)
