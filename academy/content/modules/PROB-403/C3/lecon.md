## Provoquer l'accident {#S1}

:::presentation
Une perte qui arrive une fois sur 10 000 ne se montre presque jamais dans une simulation. Plutôt que d'attendre, on la provoque, puis on corrige sa fréquence avec un poids.
:::

:::objectifs
- Prévoir le coût d'un événement rare en simulation simple.
- Calculer un poids d'importance.
- Choisir où placer les tirages.
- Vérifier une estimation pondérée.
:::

## Trop rare pour être vu {#S2}

:::propriete id=prop-rare titre="Erreur relative d'un événement rare"
Avec $n$ tirages et une petite probabilité $p$, on observe environ $n p$ cas, et l'erreur relative vaut environ $\dfrac{1}{\sqrt{n p}}$.
:::

:::demonstration de=prop-rare
L'erreur standard vaut $\sqrt{p (1 - p) / n}$, proche de $\sqrt{p / n}$ quand $p$ est petit. On divise par $p$ : il reste $1 / \sqrt{n p}$.
:::

:::point id=P1 type=nombre reponse="50000"
Un événement a 1 chance sur 500. Combien de tirages faut-il, environ, pour une erreur relative de 10 % ?
:::

## Le poids d'un tirage {#S3}

:::definition id=def-poids titre="Poids d'importance"
$f$ : la vraie probabilité (ou densité) d'un cas. $g$ : celle du simulateur. Le poids du cas $x$ est :

$$w(x) = \frac{f(x)}{g(x)}$$
:::

:::propriete id=prop-sans-biais titre="Une estimation sans biais"
La moyenne des $h(x) \, w(x)$, avec des tirages selon $g$, vise la même valeur que la moyenne des $h(x)$ avec des tirages selon $f$.
:::

:::demonstration de=prop-sans-biais
Chaque cas $x$ arrive avec probabilité $g(x)$ et compte pour $h(x) \, f(x) / g(x)$. En additionnant $g(x) \times h(x) \, f(x) / g(x)$, les $g(x)$ se simplifient : il reste la somme des $h(x) \, f(x)$. Il faut seulement que $g(x)$ ne soit pas nul là où $h(x) f(x)$ compte.
:::

:::point id=P2 type=nombre reponse="0,1"
Un défaut a une probabilité réelle de 0,03. Le simulateur le provoque avec une probabilité de 0,3. Poids d'un défaut simulé ?
:::

## Où tirer ? {#S4}

:::propriete id=prop-normale titre="Décaler une loi normale"
Tirages normaux d'écart-type 1, centrés sur $a$ au lieu de 0 :

$$w(x) = e^{a^2 / 2 - a x}$$

Pour estimer $P(Z > s)$, on prend $a$ proche de $s$.
:::

:::demonstration de=prop-normale
Les deux cloches ont la même hauteur maximale. Leur rapport est $e^{-x^2 / 2} \div e^{-(x - a)^2 / 2}$. On développe le carré : l'exposant devient $-x^2/2 + x^2/2 - a x + a^2/2$.
:::

:::point id=P3 type=nombre reponse="-12"
Tirages recentrés sur 4. Quel est l'exposant du poids de $x = 5$ ?
:::

## Contrôler les poids {#S5}

:::propriete id=met-is titre="Méthode"
1. Déplacer la loi vers la zone cherchée.
2. Tirer selon cette nouvelle loi.
3. Calculer le poids de chaque tirage.
4. Faire la moyenne pondérée.
5. Vérifier : la moyenne de tous les poids est proche de 1, et aucun poids ne domine.
:::

:::definition id=def-utiles titre="Nombre de tirages utiles"
$$\frac{\left(\sum w_i\right)^2}{\sum w_i^2}$$

Il vaut $n$ si tous les poids sont égaux, et s'approche de 1 si un seul domine.
:::

:::point id=P4 type=nombre reponse="20"
Somme des poids : 30. Somme de leurs carrés : 45. Combien de tirages utiles ?
:::

## Comme un quant {#S6}

La probabilité de dépasser 4 écarts-types vaut environ 0,0000317. Avec 5 000 tirages seulement :

```python
from math import exp
from random import gauss, seed

seed(2)
n, a = 5000, 4
simple, pond = 0, 0
for i in range(n):
    z = gauss(0, 1)
    if z > a:
        simple += 1
    x = z + a
    if x > a:
        pond += exp(a*a/2 - a*x)
print(simple / n)
print(round(pond / n, 7))
```

:::exemple titre="Combien de temps gagné ?"
Pour une probabilité de 0,0001 à 10 % près, la simulation simple demande un million de tirages. Avec des tirages décalés, 500 suffisent, deux fois plus lents. Quel gain ?

--- solution ---

$1\,000\,000 \div (500 \times 2) = 1\,000$ fois plus rapide. Plus l'événement est rare, plus le gain est grand.
:::

## Récapitulatif {#S7}

:::resume
- Erreur relative d'un cas rare : $1 / \sqrt{\text{cas observés}}$.
- Poids : vraie probabilité ÷ probabilité simulée.
- Centrer les tirages sur le seuil.
- La nouvelle loi doit couvrir tous les cas qui comptent.
- Contrôler : poids moyens proches de 1, aucun ne domine.
:::

:::references
- [oxford-giles-variance] couvre : échantillonnage préférentiel ; diapositives non ouvertes.
- [hull-options] couvre : échantillonnage préférentiel parmi les techniques de réduction de variance ; ouvrage non vérifié en ligne.
- [python-tutoriel-fr] couvre : les boucles et les fonctions des programmes.
:::
