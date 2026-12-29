## La moyenne qui ment {#S1}

:::presentation
Un tableau de rendements ne dit rien tant qu'on ne l'a pas résumé. Ce chapitre apprend à demander à NumPy une moyenne, un cumul ou un tirage au hasard, dans la bonne direction, et à reconnaître le résumé qui trompe.
:::

:::objectifs
- Résumer un tableau : somme, moyenne, écart-type, extrêmes.
- Cumuler des rendements et mesurer la pire baisse.
- Choisir l'axe d'un calcul sur des lignes et des colonnes.
- Tirer des nombres au hasard, et retrouver les mêmes demain.
:::

Les rendements de ce chapitre sont inventés.

## Résumer {#S2}

:::definition id=def-resume titre="Agrégation"
Une **agrégation** réduit un tableau à un nombre.

- `r.sum()`, `r.mean()`, `r.min()`, `r.max()`.
- `r.argmax()` : la **place** du plus grand, pas sa valeur.
- `r.std()` : l'écart-type, en divisant par $n$. `r.std(ddof=1)` divise par $n - 1$ : c'est celui d'un échantillon.
:::

:::attention
pandas utilise $n - 1$ sans qu'on le demande, NumPy utilise $n$. Écris `ddof=1` dans les deux cas : le résultat ne dépendra plus de l'outil.
:::

Un écart-type grandit comme la **racine** du temps : celui d'une année vaut celui d'un jour, fois $\sqrt{252}$.

:::point id=P1 type=nombre reponse="6"
Que vaut `np.array([3, 5, 10]).mean()` ?
:::

## Depuis le début {#S3}

:::definition id=def-cumul titre="Cumul"
Un **cumul** garde un résultat à chaque case.

- `cumsum` : la somme depuis le début.
- `cumprod` : le produit depuis le début.
- `np.maximum.accumulate` : le plus haut depuis le début.
:::

:::python
```python
import numpy as np
r = np.array([0.5, -0.5])
print(r.mean())
print(100 * (1 + r).cumprod())
```
```sortie
0.0
[150.  75.]
```
:::

:::methode titre="La pire baisse d'une courbe"
1. `m = np.maximum.accumulate(v)` : le sommet de chaque jour.
2. `v / m - 1` : la distance au sommet, en proportion.
3. `.min()` : la plus grande chute.
:::

:::point id=P2 type=nombre reponse="9"
Quelle est la dernière case de `np.array([2, 6, 1]).cumsum()` ?
:::

## Quel axe ? {#S4}

:::propriete id=prop-axe titre="L'axe qui disparaît"
L'axe indiqué est celui que le calcul **fait disparaître**. Pour des rendements avec un jour par ligne et une action par colonne :

- `m.mean(axis=0)` : les jours disparaissent, un nombre par **action**.
- `m.mean(axis=1)` : les actions disparaissent, un nombre par **jour**.
- `m.mean()` : tout disparaît, un seul nombre.
- `keepdims=True` : l'axe garde une longueur de 1, pour la diffusion.
:::

:::point id=P3 type=nombre reponse="6"
`m` a la forme `(100, 6)`. Combien de cases dans `m.mean(axis=0)` ?
:::

## Le hasard qui se répète {#S5}

:::definition id=def-hasard titre="Générateur et graine"
`rng = np.random.default_rng(7)` prépare un générateur. Sa **graine** est 7 : la même graine redonne la même suite. Dans les programmes courts, on écrit `import numpy.random as npr`, puis `npr.default_rng(7)`.

- `rng.normal(m, s, n)` : `n` tirages d'une loi normale de moyenne `m` et d'écart-type `s`.
- `rng.integers(1, 7)` : un entier de 1 à 6.
- `rng.choice(r)` : une case de `r`, prise au hasard.
:::

:::propriete id=prop-monte-carlo titre="Estimer en comptant"
La moyenne d'un masque sur de nombreux tirages estime une probabilité. L'erreur diminue comme $1 / \sqrt{n}$ : quatre fois plus de tirages, deux fois plus de précision.
:::

:::point id=P4 type=nombre reponse="4"
Quelle est la plus grande valeur possible de `rng.integers(1, 5)` ?
:::

## Comme un quant {#S6}

:::exemple titre="Le bulletin d'une stratégie"
On te donne `r`, les rendements journaliers d'une stratégie. Quels nombres montres-tu ?

--- solution ---

1. `(1 + r).prod() - 1` : le gain total. Pas la moyenne.
2. `r.std(ddof=1) * np.sqrt(252)` : la volatilité annuelle.
3. `r.mean() / r.std(ddof=1) * np.sqrt(252)` : le ratio de Sharpe.
4. La pire baisse, avec le sommet cumulé.

Le premier nombre dit ce qu'on a gagné. Les trois autres disent ce qu'il a fallu supporter.
:::

**Ton tour.** Simule mille jours avec `rng.normal(0, 0.01, 1000)`, puis calcule la pire baisse. Recommence avec dix graines. Entre quelles valeurs varie-t-elle, alors que rien n'a changé ?

## Récapitulatif {#S7}

:::resume
- Les rendements se multiplient : `(1 + r).prod()`.
- `ddof=1` pour un échantillon.
- Le risque grandit comme la racine du temps.
- L'axe nommé disparaît.
- Même graine, mêmes tirages.
- La moyenne d'un masque estime une probabilité.
:::

:::references
- [numpy-debutants] couvre : les agrégations, les axes et les nombres aléatoires ; en anglais.
:::
