## Le pétrole et l'avion {#S1}

:::presentation
Une action dépend rarement d'une seule chose. Avec plusieurs variables, le calcul est presque le même : le tableau gagne des colonnes. Ce qui change, c'est la lecture des coefficients, et les pièges.
:::

:::objectifs
- Lire un coefficient quand les autres variables ne bougent pas.
- Construire un tableau à plusieurs colonnes, avec des réponses oui/non.
- Repérer une colonne de trop avec le rang.
- Comparer des coefficients après standardisation.
:::

:::attention
Les données de ce chapitre sont inventées. scikit-learn ne tourne pas dans l'application : tu l'utiliseras sur un ordinateur.
:::

## Un coefficient par question {#S2}

:::definition id=def-multi titre="Régression à plusieurs variables"
On écrit $y = a + b x + c z + e$. Le coefficient $b$ mesure l'effet de $x$ quand $z$ ne bouge pas. On cherche, comme avant, la plus petite somme des carrés des écarts.
:::

:::propriete id=prop-oubli titre="Variable oubliée"
Si l'on oublie $z$, la pente de $x$ seule devient $b + c\, d$, où $d$ est la pente de la régression de $z$ sur $x$.
:::

:::demonstration de=prop-oubli
On écrit $z = h + d x + v$, où l'écart $v$ est sans lien avec $x$. Alors $y = (a + c h) + (b + c d) x + (c v + e)$. Le dernier terme n'a aucune covariance avec $x$ : la pente de $x$ seule vaut donc $b + c d$.
:::

:::point id=P1 type=nombre reponse="5"
Modèle : $2 + 1{,}5 x - 0{,}5 z$. Prévision pour $x = 4$ et $z = 6$ ?
:::

## Le tableau s'élargit {#S3}

:::python
```python
import numpy as np
from numpy.linalg import lstsq
from numpy.linalg import matrix_rank

surface = [20, 30, 40, 50, 60]
etage = [1, 4, 2, 5, 3]
balcon = [0, 1, 1, 0, 1]
loyer = [440, 760, 850, 1050, 1220]

u = np.ones(5)
X = np.column_stack(
    [u, surface, etage, balcon])
print('rang :', matrix_rank(X))

c = lstsq(X, loyer)[0]
noms = ['constante', 'surface',
        'étage', 'balcon']
for n, v in zip(noms, c):
    print(n, round(float(v), 1))
```
:::

Le rang vaut 4 : aucune colonne n'est de trop. Ajoute ensuite une colonne `2 * surface` et relance : le rang reste à 4, pour 5 colonnes.

Avec scikit-learn, on écrit `r = LinearRegression().fit(X, y)`, **sans** la colonne de 1. La constante est dans `r.intercept_`, les pentes dans `r.coef_`.

:::point id=P2 type=nombre reponse="4"
Loyer expliqué par la surface, l'étage et le balcon, avec une constante. Combien de colonnes ?
:::

## Les colonnes jumelles {#S4}

:::definition id=def-colin titre="Colinéarité"
Des colonnes sont **colinéaires** quand l'une se fabrique exactement avec les autres. Le **rang** du tableau est alors plus petit que son nombre de colonnes, et une infinité de coefficients donnent les mêmes prévisions.
:::

Quand une colonne est presque une copie, le calcul reste possible, mais la variance de son coefficient est multipliée par $\dfrac{1}{1 - R^2}$, où $R^2$ mesure à quel point les autres colonnes l'expliquent.

:::point id=P3 type=nombre reponse="2"
Colonnes : des 1, puis $x$, puis $3x$. Rang du tableau ?
:::

## Comparer ce qui se compare {#S5}

:::definition id=def-standard titre="Variable standardisée"
On retire la moyenne, puis on divise par l'écart type. Le coefficient se lit alors : effet d'**un écart type** de cette variable. Les prévisions et le $R^2$ ne changent pas.
:::

:::exemple titre="Surface ou étage ?"
15 € par m², écart type 10 m². 40 € par étage, écart type 2 étages.

--- solution ---

Surface : $15 \times 10 = 150$ € par écart type. Étage : $40 \times 2 = 80$ €. La surface explique plus les différences de loyer, malgré son petit coefficient.
:::

:::point id=P4 type=nombre reponse="240" unite=€
12 € par m². Écart type de la surface : 20 m². Que vaut un écart type de surface, en € ?
:::

## Comme un quant {#S6}

:::exemple titre="« J'ai mis trente variables, mon R² est de 0,9. »"
Une question d'entretien.

--- solution ---

Je demande combien de points il y a : trente variables et quarante mois, c'est presque recopier les données. Je vérifie le rang et les colonnes trop semblables. Je demande une raison pour chaque variable. Et je regarde le résultat sur des mois que le modèle n'a jamais vus.
:::

## Récapitulatif {#S7}

:::resume
- Un coefficient : effet d'une variable, les autres fixes.
- Oui/non : une colonne de 1 et de 0.
- Rang plus petit que le nombre de colonnes : une colonne de trop.
- On compare des coefficients par écart type.
:::

:::references
- [mit-18-06] couvre : rang, indépendance et moindres carrés ; en anglais.
- [stanford-cs229] couvre : régression à plusieurs variables ; en anglais.
- [numpy-debutants] couvre : tableaux et calcul par colonne ; en anglais.
:::
