## Moins de hasard {#S1}

:::presentation
Pour diviser l'erreur par 10, on peut tirer 100 fois plus de nombres. Ou bien utiliser ce que l'on sait déjà : une symétrie, un prix exact, des probabilités. C'est souvent beaucoup moins cher.
:::

:::objectifs
- Utiliser des tirages miroirs, et savoir quand ils gênent.
- Corriger un prix avec une variable de contrôle.
- Répartir des tirages en strates.
- Mesurer le gain obtenu.
:::

## Le miroir {#S2}

:::propriete id=prop-miroir titre="Variables antithétiques"
Un gain de variance $V$, et une corrélation $\rho$ avec le gain du tirage opposé. La moyenne de la paire a pour variance :

$$\frac{V}{2} (1 + \rho)$$
:::

:::demonstration de=prop-miroir
La somme des deux gains a pour variance $V + V + 2 \rho V$. On divise par $2^2$ : il reste $\frac{V}{2}(1 + \rho)$. C'est moins que $V / 2$, la valeur de deux tirages indépendants, dès que $\rho < 0$.
:::

:::attention
Le miroir aide si le gain va toujours dans le même sens. Il gêne si $z$ et $-z$ donnent le même gain.
:::

:::point id=P1 type=nombre reponse="18"
Variance d'un gain : 60. Corrélation avec le gain du miroir : −0,4. Variance de la moyenne de la paire ?
:::

## Le produit témoin {#S3}

:::propriete id=met-temoin titre="Variable de contrôle"
$Y$ : le gain cherché. $C$ : le gain d'un témoin, de moyenne exacte $\mu$, simulé avec les mêmes tirages. On remplace $Y$ par :

$$Y - c \, (C - \mu)$$

Le meilleur coefficient est $c = \dfrac{\mathrm{Cov}(Y, C)}{\mathrm{Var}(C)}$. Il reste alors une part $1 - \rho^2$ de la variance.
:::

:::demonstration de=met-temoin
La moyenne ne change pas, car $C - \mu$ est nul en moyenne. La variance vaut $\mathrm{Var}(Y) - 2 c \, \mathrm{Cov}(Y, C) + c^2 \, \mathrm{Var}(C)$. C'est une parabole en $c$, dont le creux donne le coefficient. En le remplaçant, il reste $\mathrm{Var}(Y) (1 - \rho^2)$.
:::

:::point id=P2 type=nombre reponse="19,4"
Prix simulé : 20 €. Témoin simulé : 5,40 €, prix exact : 5 €. Coefficient : 1,5. Prix corrigé, en € ?
:::

## Les strates {#S4}

:::propriete id=prop-strates titre="Stratification"
On découpe les scénarios en strates de probabilités connues $p_k$. On estime la moyenne $m_k$ de chacune, puis :

$$\text{moyenne} = \sum_k p_k \, m_k$$

Avec un nombre de tirages proportionnel à $p_k$, la variance entre strates disparaît.
:::

:::demonstration de=prop-strates
La variance totale est la somme de la variance moyenne à l'intérieur des strates et de la variance entre leurs moyennes. Fixer le nombre de tirages par strate supprime la seconde partie, qui n'est jamais négative : on ne perd donc jamais.
:::

:::point id=P3 type=nombre reponse="14"
Strate 1 : poids 0,9, gain moyen 10 €. Strate 2 : poids 0,1, gain moyen 50 €. Gain moyen en tout, en € ?
:::

## Choisir, puis mesurer {#S5}

| Ce que tu sais | Technique |
|---|---|
| le gain va toujours dans le même sens | miroir |
| un produit voisin a un prix exact | témoin |
| des cas ont une probabilité connue | strates |

:::point id=P4 type=nombre reponse="5000"
Sans technique, il faut 60 000 tirages. Une technique divise la variance par 12, sans changer le temps. Combien de tirages suffisent ?
:::

## Comme un quant {#S6}

Le même prix, simulé simplement, puis avec le miroir :

```python
from random import gauss, seed
from statistics import stdev

def gain(z):
    return max(20 * z - 5, 0)

seed(1)
z = [gauss(0, 1) for i in range(4000)]
a = [gain(x) for x in z]
b = []
for x in z[:2000]:
    b.append((gain(x) + gain(-x)) / 2)
print(round(stdev(a) / 4000**0.5, 3))
print(round(stdev(b) / 2000**0.5, 3))
```

Les deux calculs utilisent 4 000 gains. Le second a la plus petite erreur standard.

:::exemple titre="Un témoin très fidèle"
Un témoin a une corrélation de 0,98 avec ton gain, et double le temps de calcul. Combien de fois plus efficace ?

--- solution ---

Il reste $1 - 0{,}98^2 = 0{,}0396$ de la variance, soit environ 25 fois moins. Avec un temps doublé, le calcul est environ 13 fois plus efficace.
:::

## Récapitulatif {#S7}

:::resume
- Miroir : variance $\frac{V}{2}(1 + \rho)$, utile si $\rho < 0$.
- Témoin : retirer $c$ fois son erreur, il reste $1 - \rho^2$.
- Strates : pondérer par les probabilités connues.
- Mesurer variance × temps, avec et sans.
- Une paire miroir compte pour un seul tirage.
:::

:::references
- [oxford-giles-variance] couvre : variables de contrôle et stratification ; diapositives non ouvertes.
- [hull-options] couvre : techniques de réduction de variance ; ouvrage non vérifié en ligne.
- [python-tutoriel-fr] couvre : les boucles et les listes des programmes.
:::
