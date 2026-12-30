## Dix pièces de dix centimes {#S1}

:::presentation
Une fonction financière fausse ne tombe pas en panne : elle rend un nombre, et quelqu'un le croit. pytest rejoue des dizaines de vérifications en une seconde, après chaque changement. Ce chapitre montre les trois outils qui servent tous les jours, puis comment lire un échec. Les fonctions et les chiffres sont inventés.
:::

:::objectifs
- Comparer des nombres à virgule avec une marge qui a un sens.
- Écrire un seul test pour une table de cas.
- Vérifier qu'une fonction refuse une entrée impossible.
- Trouver une piste dans un échec avant d'ouvrir le code.
:::

## Comparer avec une marge {#S2}

:::definition id=def-approx titre="Deux marges"
`approx(b, rel=r, abs=c)` accepte un nombre $a$ si $\lvert a - b \rvert$ ne dépasse pas la plus grande des deux marges : $r \times \lvert b \rvert$, ou $c$. Sans précision, $r$ vaut un millionième.
:::

:::attention
Autour de zéro, une marge relative ne vaut rien. Donne toujours `abs=`.
:::

:::point id=P1 type=nombre reponse="404"
On attend 400, avec `rel=0.01`. Quelle est la plus grande valeur acceptée ?
:::

## Un test, plusieurs cas {#S3}

:::definition id=def-parametre titre="Un test paramétré"
`pytest.mark.parametrize` lance la même fonction de test une fois par ligne d'une table. Chaque ligne compte comme un test, avec son propre résultat.
:::

```python
import pytest

@pytest.mark.parametrize('taux, attendu', [
    (0, 100),        # un bord
    (0.1, 110),      # un calcul fait de tête
    (-0.5, 50),      # une perte
])
def test_un_an(taux, attendu):
    assert 100 * (1 + taux) == pytest.approx(attendu)
```

:::point id=P2 type=nombre reponse="18"
Six prix et trois durées, toutes les combinaisons. Combien d'essais ?
:::

## Attendre une erreur {#S4}

:::methode titre="Tester un refus"
1. **Prépare** les données avant le `with`.
2. **Annonce l'erreur** : `with pytest.raises(ValueError, match='taux'):`.
3. **Une seule ligne** à l'intérieur : l'appel testé.
4. **Vérifie le contraire** : une valeur juste au bord, mais permise, doit passer.
:::

:::point id=P3 type=nombre reponse="900"
Quelqu'un écrit 2 au lieu de 0,02. Sans contrôle, quelle valeur la fonction annonce-t-elle, en €, pour 300 € placés un an ?
:::

## Lire un échec {#S5}

Voici une fonction avec une erreur, et quatre tests. La boucle de la fin fait le travail de pytest : trouver les tests, les lancer tous, faire le compte.

:::python
```python
from pytest import approx, raises

def valeur(somme, taux, annees):
    if taux <= -1:
        raise ValueError(f'taux impossible : {taux}')
    return somme * (1 + taux * annees)

def test_un_an():
    assert valeur(100, 0.05, 1) == approx(105)

def test_taux_nul():
    assert valeur(100, 0, 10) == approx(100)

def test_deux_ans():
    assert valeur(100, 0.05, 2) == approx(110.25)

def test_taux_impossible():
    with raises(ValueError, match='impossible'):
        valeur(100, -2, 1)

bons = rates = 0
for nom, test in list(globals().items()):
    if nom.startswith('test_'):
        try:
            test()
            bons += 1
            print(nom, 'PASSED')
        except AssertionError:
            rates += 1
            print(nom, 'FAILED')
print(f'{rates} failed, {bons} passed')
```
:::

Trois tests passent, et la fonction est fausse. À un an, ou au taux nul, la bonne formule et la mauvaise donnent le même résultat : ces deux tests ne pouvaient rien voir.

Dans un terminal, on tape `pytest`, et l'échec s'affiche ainsi :

```text
>   assert valeur(100, 0.05, 2) == approx(110.25)
E   assert 110.00000000000001 == 110.25 ± 1.1e-04
```

Lis les deux nombres : 110, c'est 100 plus deux fois 5. La fonction ajoute les intérêts sans les faire travailler. Il fallait écrire `somme * (1 + taux) ** annees`.

:::point id=P4 type=nombre reponse="95"
pytest affiche « 3 failed, 57 passed ». Quelle part des tests passe, en % ?
:::

## Comme un quant {#S6}

:::exemple titre="« Un rapport faux est parti hier »"
Hier, un rapport a annoncé un rendement deux fois trop grand. L'erreur est corrigée. On te demande ce que tu fais maintenant.

--- solution ---

« J'écris d'abord le test qui aurait attrapé cette erreur, avec les nombres d'hier. Je le lance sur l'ancienne version : il doit être rouge. Puis sur la nouvelle : il doit être vert. Sinon, il ne teste pas ce que je crois.

Ensuite, je cherche la famille de l'erreur. Ici, un taux annuel avait été appliqué deux fois. J'ajoute donc une table de durées : zéro mois, six mois, un an, deux ans.

Enfin, le rapport ne part plus si un test échoue. Une heure de travail, et cette erreur-là ne reviendra pas sans se faire remarquer. »
:::

## Récapitulatif {#S7}

:::resume
- `approx` : une marge relative, et `abs=` autour de zéro.
- `parametrize` : une table de cas, des bords d'abord.
- `raises` : une seule ligne, et `match=` pour la bonne raison.
- À gauche, l'obtenu. À droite, l'attendu.
- Avant de changer la valeur attendue, refais le calcul.
:::

:::references
- [doc-pytest-assert] couvre : assert, approx et raises. En anglais.
:::
