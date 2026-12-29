## Mille fois le même calcul {#S1}

:::presentation
Une boucle Python traite les nombres un par un. NumPy traite tout un tableau d'un coup, en une ligne plus courte et bien plus rapide. Ce chapitre apprend à calculer, filtrer et modifier un tableau, sans une seule boucle.
:::

:::objectifs
- Calculer sur un tableau entier : prix, rendements, valeur d'un portefeuille.
- Filtrer et compter avec un masque.
- Savoir quand un morceau de tableau est une fenêtre, et quand c'est une copie.
- Prévoir la forme d'un résultat, avec des lignes et des colonnes.
:::

Les prix, les durées et les stratégies de ce chapitre sont inventés. Dans l'app, `import numpy as np` marche comme sur un ordinateur.

## Un tableau calcule {#S2}

:::definition id=def-tableau titre="Tableau NumPy"
`np.array([10, 20, 30])` crée un **tableau** : des cases du **même type**, en nombre fixe. Une opération s'applique à chaque case.

- `a + b` : case par case, entre deux tableaux de même taille.
- `a + 5` : le 5 s'ajoute à toutes les cases.
- Une **liste**, elle, se colle avec `+` et se répète avec `*`.
:::

:::python
```python
import numpy as np
p = np.array([10, 12, 15])
print(p - 1)
print(p * 2)
```
```sortie
[ 9 11 14]
[20 24 30]
```
:::

À l'écran, un tableau s'écrit sans virgules, et NumPy aligne les nombres avec des espaces.

:::point id=P1 type=nombre reponse="7"
Que contient la case 0 de `np.array([4, 7]) + 3` ?
:::

## Sans boucle {#S3}

:::methode titre="Les rendements en une ligne"
1. `p[1:]` : tous les prix, sauf le premier. Ce sont les prix d'**aujourd'hui**.
2. `p[:-1]` : tous les prix, sauf le dernier. Ce sont les prix d'**hier**.
3. `p[1:] / p[:-1] - 1` : tous les rendements.
:::

:::python
```python
import numpy as np
p = np.array([100, 110, 99])
print(p[1:] / p[:-1] - 1)
```
```sortie
[ 0.1 -0.1]
```
:::

`.sum()` additionne toutes les cases : `(q * p).sum()` est la valeur d'un portefeuille.

:::attention
Les deux côtés d'un calcul doivent avoir des tailles compatibles. Trois cases contre quatre : NumPy s'arrête avec une erreur, il ne devine pas.
:::

:::point id=P2 type=nombre reponse="5"
Un tableau contient 6 prix. Combien de rendements donne `p[1:] / p[:-1] - 1` ?
:::

## Fabriquer un tableau {#S4}

:::definition id=def-creer titre="Créer un tableau"
- `np.arange(0, 10, 2)` : de 0 à 10 **non compris**, en avançant de 2.
- `np.linspace(0, 10, 6)` : **6 valeurs** régulières, de 0 à 10 compris.
- `np.zeros(3)` : trois cases à 0, en décimal.
:::

:::attention
Un tableau garde le type de sa naissance. Ranger 12,9 dans un tableau d'entiers y met 12, sans prévenir. Pour des prix, écris `np.array([10.0, 20.0])`.
:::

:::point id=P3 type=nombre reponse="4"
Combien de cases dans `np.arange(5, 9)` ?
:::

## Le masque {#S5}

:::definition id=def-masque titre="Masque"
`p > 100` donne un tableau de `True` et de `False` : un **masque**.

- `p[p > 100]` garde les cases vraies.
- `(p > 100).sum()` les compte, car `True` vaut 1. `.mean()` donne leur part.
- `(p > 90) & (p < 110)` : et. `|` : ou. `~` : non. Une parenthèse par comparaison.
- `np.where(p > 100, a, b)` : `a` où c'est vrai, `b` ailleurs.
:::

:::point id=P4 type=nombre reponse="2"
`r = np.array([1, -2, 3, 0])`. Que vaut `(r > 0).sum()` ?
:::

## Fenêtre ou copie ? {#S6}

:::propriete id=prop-vue titre="Vue et copie"
- Une **tranche**, comme `p[2:5]`, est une **vue** : une fenêtre sur le même tableau. Y écrire modifie `p`.
- Un **masque**, comme `p[p > 0]`, donne un nouveau tableau.
- `p.copy()` donne un double indépendant.
:::

:::point id=P5 type=nombre reponse="3"
`v = p[3:7]`. Quelle case de `p` modifie-t-on en écrivant dans `v[0]` ?
:::

## Lignes et colonnes {#S7}

:::definition id=def-forme titre="Forme d'un tableau"
Un tableau à deux dimensions a des lignes et des colonnes. `m.shape` donne sa **forme** : `(lignes, colonnes)`.

- `m[1, 0]` : ligne 1, colonne 0.
- `m[0]` : toute la première ligne.
- `m[:, 2]` : toute la colonne 2.
:::

:::propriete id=prop-diffusion titre="Diffusion (broadcasting)"
Pour calculer avec deux formes différentes, NumPy les compare en partant de la **droite**. Deux nombres vont ensemble s'ils sont **égaux**, ou si l'un vaut **1**. La dimension qui vaut 1, ou qui manque, est répétée.

- `(250, 4)` et `(4,)` : une valeur par colonne.
- `(250, 4)` et `(250, 1)` : une valeur par ligne.
- `(250, 4)` et `(250,)` : erreur.
- `(3, 1)` et `(4,)` : résultat de forme `(3, 4)`.
:::

:::point id=P6 type=nombre reponse="4"
`m.shape` vaut `(250, 4)`. Combien `m` a-t-il de colonnes ?
:::

## Comme un quant {#S8}

:::exemple titre="Une stratégie testée en trois lignes"
Chaque soir, on achète si la séance a monté, on vend sinon. On gagne le rendement du lendemain. Comment l'écrire ?

--- solution ---

1. `r = p[1:] / p[:-1] - 1` : les rendements.
2. `s = np.where(r > 0, 1, -1)` : la position choisie chaque soir.
3. `(s[:-1] * r[1:]).sum()` : la position d'**hier** gagne le rendement d'**aujourd'hui**.

Sans le décalage de la ligne 3, le programme connaîtrait l'avenir, et gagnerait tous les jours.
:::

**Ton tour.** Cherche dans tes anciens programmes une boucle qui parcourt une liste de nombres. Écris-la en une ligne avec NumPy, et compare les deux résultats.

## Récapitulatif {#S9}

:::resume
- Un tableau calcule sur toutes ses cases.
- `p[1:] / p[:-1] - 1` : les rendements.
- Un masque filtre, compte et choisit.
- Tranche : fenêtre. `.copy()` : double.
- Formes comparées par la droite : égales, ou 1.
- La position d'hier, le rendement d'aujourd'hui.
:::

:::references
- [numpy-debutants] couvre : les tableaux, les tranches, les masques et la diffusion ; en anglais.
- [python-tutoriel-fr] couvre : les listes et les modules de Python.
:::
