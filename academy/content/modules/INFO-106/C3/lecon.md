## Une fois en 14 000 ans {#S1}

:::presentation
Une moyenne et un écart type ne décrivent pas une série de rendements. Il manque la forme : de quel côté elle penche, et combien de jours extrêmes elle cache. C'est souvent là que se joue une carrière de gérant.
:::

:::objectifs
- Tracer et lire une fonction de répartition empirique.
- Comparer un nombre de jours extrêmes à ce que prévoit la loi normale.
- Lire une asymétrie et un aplatissement.
- Lire un diagramme quantile-quantile.
:::

## Compter en marchant {#S2}

:::definition id=def-repartition titre="Fonction de répartition empirique"
Pour des rendements $r_1, \dots, r_n$ :

$$F_n(x) = \frac{\text{nombre de jours où } r_i \leq x}{n}$$
:::

Elle va de 0 à 1 et ne redescend jamais. À la hauteur 0,5 on lit la médiane, à la hauteur 0,05 le quantile à 5 %. Aucune tranche à choisir : deux personnes obtiennent le même dessin.

:::point id=P1 type=nombre reponse="0.6" forme=probabilite
Rendements, en % : −2, 0, 1, 3, 6. Que vaut la fonction de répartition à 1 % ?
:::

## La cloche face aux faits {#S3}

:::definition id=def-normale titre="Loi normale"
Une courbe en cloche, entièrement fixée par sa moyenne $m$ et son écart type $s$. Part des valeurs à plus de $k$ écarts types de $m$ : environ 32 % pour $k = 1$, 5 % pour $k = 2$, 0,3 % pour $k = 3$.
:::

:::methode titre="Le test du comptage"
1. Ramène chaque rendement à un nombre d'écarts types : $z = (r - m) \div s$.
2. Compte les jours où $z$ dépasse 3, ou passe sous −3.
3. Compare à 0,3 % du nombre de jours.
:::

:::attention
Un rapport de 4 sur 1 000 jours est un signal. Le même rapport sur 100 jours ne repose que sur un ou deux jours.
:::

:::point id=P2 type=nombre reponse="-3"
Moyenne 0,2 %, écart type 1,5 %. Un jour à −4,3 % : à combien d'écarts types de la moyenne ?
:::

## La forme en deux nombres {#S4}

:::definition id=def-forme titre="Asymétrie et aplatissement"
Avec $z_i = (r_i - \bar{r}) \div s$, où $s$ est ici calculé en divisant par $n$ :

$$\text{asymétrie} = \frac{1}{n} \sum z_i^3 \qquad \text{aplatissement} = \frac{1}{n} \sum z_i^4$$

Pour une loi normale : 0 et 3.
:::

pandas donne `s.skew()` et `s.kurt()`. Il corrige un peu ces formules pour les petites séries, et il retire 3 à l'aplatissement.

:::point id=P3 type=nombre reponse="-2"
Moyenne des cubes des écarts : −16. Écart type : 2. Asymétrie ?
:::

## Quantile contre quantile {#S5}

:::definition id=def-qq titre="Diagramme quantile-quantile"
On range les rendements. Au $k$-ième, on associe la part $p = (k - 0{,}5) \div n$, puis le quantile normal de cette part. Chaque jour devient un point : quantile normal en bas, rendement en hauteur.
:::

:::propriete id=prop-droite titre="La droite"
Si les rendements suivent une loi normale de moyenne $m$ et d'écart type $s$, les points sont proches de la droite $y = m + s\,z$.
:::

:::demonstration de=prop-droite
Un rendement normal s'écrit $r = m + s Z$, où $Z$ suit la loi normale centrée réduite. Cette transformation garde l'ordre des valeurs, car $s$ est positif. Le quantile d'ordre $p$ de $r$ est donc $m + s$ fois le quantile d'ordre $p$ de $Z$.
:::

:::point id=P4 type=nombre reponse="-6" unite=%
Loi normale de moyenne nulle et d'écart type 3 %. Quel rendement se trouve deux écarts types sous la moyenne, en % ?
:::

## Comme un quant {#S6}

Une action imaginaire : calme la plupart du temps, agitée un jour sur dix. Compte ses jours extrêmes, puis regarde son diagramme :

```python
import random
import statistics as st
import matplotlib.pyplot as plt
random.seed(8)
n = 1000
r = []
for j in range(n):
    s = 3 if random.random() < 0.1 else 1
    r.append(random.gauss(0, s))
m, s = st.mean(r), st.stdev(r)
z = sorted((x - m) / s for x in r)
print('au-delà de 3 :',
      sum(abs(x) > 3 for x in z))
print('prévu :', 0.003 * n)
k = sum(x ** 4 for x in z) / n
print('aplatissement', round(k, 1))
q = [st.NormalDist().inv_cdf(
     (j + 0.5) / n) for j in range(n)]
plt.scatter(q, z)
plt.plot([-3, 3], [-3, 3], 'k')
plt.xlabel('loi normale')
plt.ylabel('action')
plt.show()
```

Aucun krach n'a été ajouté à la main. Il suffit que l'agitation change d'un jour à l'autre pour épaissir les bords.

:::exemple titre="« Tes rendements sont-ils normaux ? »"
On te montre un fonds : écart type 2 % par mois, pire mois à −11 %, sur dix ans.

--- solution ---

Le pire mois est à plus de cinq écarts types. Avec une loi normale et 120 mois, on n'en attendrait aucun. Je conclus que la loi normale ne convient pas pour les pertes. Je regarde ensuite l'asymétrie, le diagramme quantile-quantile, et surtout ce qui s'est passé ce mois-là.
:::

## Récapitulatif {#S7}

:::resume
- Répartition : la part des jours à $x$ ou moins.
- Loi normale : 5 % au-delà de deux écarts types, 0,3 % au-delà de trois.
- Asymétrie : le côté des valeurs extrêmes.
- Aplatissement : l'épaisseur des bords, 3 pour la cloche.
- Diagramme : une droite si la forme est normale.
:::

:::references
- [mit-18-05] couvre : loi normale et données ; en anglais.
- [cont-2001] couvre : les formes habituelles des rendements ; article non ouvert.
- [openstax-finance] couvre : statistiques de rendements ; en anglais.
- [matplotlib-debut] couvre : nuages de points ; en anglais.
:::
