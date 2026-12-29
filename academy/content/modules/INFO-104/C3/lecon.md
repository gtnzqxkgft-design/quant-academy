## Des nombres sans nom {#S1}

:::presentation
Un tableau NumPy ne connaît que des places. Dans la vraie vie, chaque nombre appartient à une action, à une date, à un client. pandas attache ces noms aux nombres et s'en sert dans tous les calculs.
:::

:::objectifs
- Lire et calculer avec une série : des valeurs, chacune sous son étiquette.
- Prévoir ce que devient un calcul quand les étiquettes diffèrent.
- Construire une table, y choisir une ligne, une colonne ou une case.
- Filtrer des lignes, ajouter une colonne, écrire au bon endroit.
:::

Les actions et les prix de ce chapitre sont inventés.

## Une série {#S2}

:::definition id=def-serie titre="Série"
Une **série** est une suite de valeurs, chacune sous une étiquette. L'ensemble des étiquettes s'appelle l'**index**.

- `s['B']` : la valeur rangée sous 'B'.
- `s.max()` : la plus grande valeur. `s.idxmax()` : son étiquette.
- `s.std()` et `s.var()` divisent par $n - 1$, sans qu'on le demande.
:::

:::python
```python
import pandas as pd
s = pd.Series({'A': 30, 'B': 10})
print(s / s.sum())
```
```sortie
A    0.75
B    0.25
dtype: float64
```
:::

La dernière ligne donne le type des valeurs.

:::point id=P1 type=nombre reponse="9"
`s = pd.Series({'A': 4, 'B': 9})`. Que vaut `s['B']` ?
:::

## L'étiquette avant la place {#S3}

:::propriete id=prop-alignement titre="Alignement"
Avant de calculer avec deux séries, pandas met face à face les cases qui portent la **même étiquette**.

- L'ordre ne compte pas.
- Une étiquette présente d'un seul côté donne **NaN** : pas de valeur.
- `sum` et `mean` sautent les NaN, sans message.
:::

:::attention
Un NaN sauté fait baisser un total sans rien dire. Compte-les avec `(q * p).isna().sum()`. Si l'absence veut dire zéro, écris `a.add(b, fill_value=0)`.
:::

:::point id=P2 type=nombre reponse="7"
`a` range 1 sous 'X' et 2 sous 'Y'. `b` range 5 sous 'Y' et 7 sous 'X'. Que vaut `(a + b)['Y']` ?
:::

## Une table {#S4}

:::definition id=def-table titre="DataFrame"
Un **DataFrame** est une table : des colonnes nommées, qui partagent les mêmes étiquettes de lignes.

- `t['prix']` : une colonne, donc une série.
- `t[['prix', 'nb']]` : une table plus petite.
- `t.shape`, `t.columns`, `t.dtypes` : la taille, les noms, les types.
:::

:::python
```python
import pandas as pd
d = {'prix': [10, 20], 'nb': [3, 1]}
t = pd.DataFrame(d, index=['A', 'B'])
print(t)
```
```sortie
   prix  nb
A    10   3
B    20   1
```
:::

:::point id=P3 type=nombre reponse="3"
`t.shape` vaut `(50, 3)`. Combien de colonnes ?
:::

## Choisir une case {#S5}

:::definition id=def-loc titre="loc et iloc"
- `t.loc[ligne, colonne]` lit des **étiquettes**. Dans une tranche, l'arrivée est comprise.
- `t.iloc[ligne, colonne]` lit des **places**, à partir de 0. Dans une tranche, l'arrivée n'est pas comprise.

`t.set_index('nom')` transforme une colonne en étiquettes.
:::

:::point id=P4 type=nombre reponse="4"
Combien de lignes dans `t.iloc[0:4]` ?
:::

## Filtrer et ajouter {#S6}

:::methode titre="Trois gestes sur une table"
1. **Ajouter** : `t['v'] = t['p'] * t['n']`.
2. **Filtrer** : `t[t['v'] > 100]` donne une autre table.
3. **Modifier** : `t.loc[t['p'] < 10, 'n'] = 0` écrit dans la table elle-même.
:::

Deux conditions se relient avec `&` ou `|`, chacune entre parenthèses, comme dans NumPy.

:::point id=P5 type=nombre reponse="2"
La colonne `prix` contient 5, 15 et 25. Combien de lignes dans `t[t['prix'] > 10]` ?
:::

## Comme un quant {#S7}

:::exemple titre="Un total qu'on peut croire"
Tu reçois des quantités `q` et des prix `p`, de deux sources différentes. Comment calculer la valeur du portefeuille ?

--- solution ---

1. `v = q * p` : pandas aligne les noms.
2. `v[v.isna()].index` : les actions sans prix, ou les prix sans position.
3. Si cette liste est vide, `v.sum()` est la bonne valeur. Sinon, on cherche d'abord pourquoi.

L'étape 2 ne sert à rien neuf jours sur dix. Le dixième, elle évite une fausse alerte.
:::

**Ton tour.** Invente un portefeuille de cinq actions, oublie volontairement un prix, et regarde le total. De combien se trompe-t-il ?

## Récapitulatif {#S8}

:::resume
- Une série : des valeurs, chacune sous une étiquette.
- pandas calcule par étiquette, pas par place.
- Une étiquette seule donne NaN, et `sum` la saute.
- `loc` lit des noms, arrivée comprise ; `iloc` lit des places.
- Un filtre donne une autre table.
:::

:::references
- [pandas-10-minutes] couvre : les séries, les tables, la sélection et les valeurs manquantes ; en anglais.
:::
