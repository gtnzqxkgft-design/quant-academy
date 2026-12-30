## Une fois tous les cent ans {#S1}

:::presentation
SciPy connaît toutes les lois du cours de probabilités. Plus besoin de table : `cdf` donne une part, `ppf` donne un seuil, `fit` règle une loi sur des données. Reste la question que la bibliothèque ne pose jamais à ta place : cette loi convient-elle ? Les rendements de ce chapitre sont inventés.
:::

:::objectifs
- Passer d'un seuil à une part, et d'une part à un seuil.
- Donner à SciPy le bon centre et la bonne échelle.
- Choisir une loi selon ce que l'on compte ou mesure.
- Ajuster une loi, puis vérifier ce qu'elle promet dans les extrêmes.
:::

## D'un seuil à une part {#S2}

:::definition id=def-cdf titre="Répartition et queue"
Pour une loi, `cdf(x)` est la probabilité d'obtenir une valeur inférieure ou égale à $x$, et `sf(x)` la probabilité d'obtenir une valeur strictement supérieure. Leur somme vaut 1.
:::

:::attention
`pdf(x)` est la hauteur de la courbe, pas une probabilité. Elle peut dépasser 1.
:::

:::point id=P1 type=nombre reponse="0.106" forme=probabilite
`norm.cdf(1.25)` affiche 0.894. Quelle est la part des valeurs au-dessus de 1,25 ?
:::

## D'une part à un seuil {#S3}

:::propriete id=prop-aller-retour titre="L'aller-retour"
Pour une loi continue dont la répartition $F$ croît strictement, `ppf` est la fonction réciproque de `cdf` : pour toute part $q$ strictement comprise entre 0 et 1, $F(F^{-1}(q)) = q$.
:::

:::demonstration de=prop-aller-retour
$F$ est continue et strictement croissante, et passe de 0 à 1. Pour chaque $q$ entre 0 et 1, le théorème des valeurs intermédiaires donne un seuil $x$ tel que $F(x) = q$. La croissance stricte interdit qu'il y en ait deux. Ce seuil unique est $F^{-1}(q)$, et lui appliquer $F$ redonne $q$. Pour une loi qui compte, comme `binom`, $F$ monte par marches : `ppf(q)` rend alors le premier nombre dont la répartition atteint $q$, et l'aller-retour n'est plus exact.
:::

:::point id=P2 type=nombre reponse="3.29"
`norm.ppf(0.05)` vaut −1,645. Un rendement a une moyenne nulle et un écart type de 2 %. Quelle perte, en %, n'est dépassée qu'un jour sur vingt ?
:::

## Centre et échelle {#S4}

:::methode titre="Écrire une loi sans se tromper"
1. **Compte ou mesure ?** `binom` et `poisson` comptent, `norm`, `t` et `expon` mesurent.
2. **Les formes d'abord** : le nombre de degrés de liberté pour `t`, `n` et `p` pour `binom`.
3. **Le centre, puis l'échelle** : `loc`, puis `scale`, dans l'unité des données.
4. **Un contrôle** : demande `loi.mean()` et `loi.std()`, et compare à ce que tu voulais.
:::

:::point id=P3 type=nombre reponse="5"
Une loi normale a une variance de 25. Que mets-tu dans `scale` ?
:::

## Ajuster, puis douter {#S5}

Voici dix ans de rendements fabriqués pour l'exercice : des jours calmes, et un jour sur vingt beaucoup plus agité. On ajuste une loi normale, puis on compare ses promesses au compte réel.

:::python
```python
import random
from scipy.stats import norm, t

h = random.Random(5)
jours = [h.gauss(0.03, 3.2 if h.random() < 0.05 else 0.9) for _ in range(2500)]

m, s = norm.fit(jours)
print(f'moyenne {m:.2f} %   écart type {s:.2f} %')
print()
cloche = norm(m, s)
epaisse = t(4, m, s / 2 ** 0.5)          # même écart type, bords plus épais
print('écarts types   compté   normale   Student')
for k in (1, 2, 3, 4, 5):
    compte = sum(abs(v - m) > k * s for v in jours)
    n1 = 2500 * 2 * cloche.sf(m + k * s)
    n2 = 2500 * 2 * epaisse.sf(m + k * s)
    print(f'plus de {k}  {compte:9d} {n1:9.1f} {n2:9.1f}')
print()
for nom, loi in (('normale', cloche), ('Student', epaisse)):
    print(f'{nom} : perte dépassée un jour sur mille, {-loi.ppf(0.001):.1f} %')
print(f'compté : {-sorted(jours)[2]:.1f} %')
```
:::

Lis la ligne « plus de 3 » : la loi normale promettait sept jours, il y en a 29. À cinq écarts types, elle n'en promettait aucun, et il y en a neuf. La loi de Student, réglée sur le même écart type, se trompe beaucoup moins.

La première ligne se trompe dans l'autre sens : la loi normale promettait 793 jours au-delà d'un écart type, et il n'y en a que 613. Des bords épais vont avec un centre plus serré : beaucoup de jours très calmes, et quelques jours violents.

Pour la perte dépassée un jour sur mille, l'écart se paie en euros : 3,4 % selon la loi normale, 5,6 % selon Student, et 6,6 % dans les données. Aucune des deux n'est exacte. L'une est dangereuse.

:::point id=P4 type=nombre reponse="8.1"
La loi normale promet 0,0027 jour extrême par jour. Combien de jours attends-tu sur 3 000 jours ?
:::

## Comme un quant {#S6}

:::exemple titre="« Votre seuil de perte est-il fiable ? »"
Tu as calculé avec une loi normale la perte dépassée un jour sur cent. Ton responsable te demande si l'on peut s'y fier. Que réponds-tu en une minute ?

--- solution ---

« Le calcul est juste, l'hypothèse l'est moins. Sur dix ans, la loi normale promettait sept jours au-delà de trois écarts types. J'en ai compté quatre fois plus.

Pour un mauvais jour ordinaire, un sur vingt, les deux lois donnent presque le même seuil. Pour un jour sur mille, la loi de Student annonce une perte bien plus grande, et plus proche de ce que l'on a vu. Je propose donc d'afficher les deux chiffres, et de compter chaque mois combien de fois le seuil est dépassé. »
:::

## Récapitulatif {#S7}

:::resume
- `cdf` : d'un seuil à une part. `ppf` : le retour.
- `sf` pour les très petites parts.
- `scale` est un écart type, jamais une variance.
- `fit` répond toujours, même quand la loi ne convient pas.
- Compare ce que la loi promet à ce que tu comptes.
:::

:::references
- [doc-scipy-lois] couvre : les méthodes d'une loi et le sens de loc et scale. En anglais.
- [mit-18-05] couvre : les lois usuelles et leurs quantiles. En anglais.
:::
