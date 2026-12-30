## La machine à fabriquer un marché {#S1}

:::presentation
Avec six nombres, tu peux fabriquer un marché qui alterne calme et tempêtes. Tu apprends ce que chaque nombre raconte, puis le chemin inverse : partir des rendements et retrouver la recette.
:::

:::objectifs
- Écrire un modèle à deux régimes et le simuler.
- Passer de la chance de rester à la durée moyenne.
- Calculer la part du temps passée dans chaque régime.
- Expliquer comment un ordinateur estime le modèle, et ses pièges.
:::

## Deux lois et une porte {#S2}

:::definition id=def-modele titre="Modèle à changement de régime"
Chaque soir, le marché reste dans son régime ou bascule, avec des chances qui dépendent seulement du régime présent. Le rendement du jour suit une loi normale, dont la moyenne et l'écart type sont ceux du régime.
:::

:::point id=P1 type=nombre reponse="45" unite=%
Ce soir : 50 % de chances d'être agité. Rester agité : 80 %. Devenir agité : 10 %. Et demain, en % ?
:::

## Combien de temps cela dure ? {#S3}

:::propriete id=prop-duree titre="Durée moyenne"
Si la chance de rester vaut $p$ chaque soir, le régime dure en moyenne $\frac{1}{1 - p}$ jours.
:::

:::demonstration de=prop-duree
Appelle $D$ la durée moyenne. Le premier jour compte toujours : 1 jour. Ensuite, avec la chance $p$, on reste, et tout recommence comme au début : encore $D$ jours en moyenne. Donc $D = 1 + p \times D$. On regroupe : $D(1 - p) = 1$, d'où $D = \frac{1}{1 - p}$.
:::

:::point id=P2 type=nombre reponse="25"
Chance de rester : 96 %. Durée moyenne, en jours ?
:::

## La part du temps {#S4}

:::propriete id=prop-equilibre titre="Équilibre à deux régimes"
Si $p_c$ et $p_a$ sont les chances de rester calme et de rester agité, la part du temps agitée vaut $\frac{1 - p_c}{(1 - p_c) + (1 - p_a)}$.
:::

:::demonstration de=prop-equilibre
Appelle $a$ la part agitée. À l'équilibre, autant de marchés s'agitent que se calment : $(1 - a)(1 - p_c) = a(1 - p_a)$. On développe : $1 - p_c = a(1 - p_c) + a(1 - p_a)$. On divise par la somme des deux portes, et on trouve la formule.
:::

:::point id=P3 type=nombre reponse="25" unite=%
Du calme à l'agité : 2 %. De l'agité au calme : 6 %. Part du temps agitée, en % ?
:::

## Retrouver la recette {#S5}

:::definition id=def-vraisemblance titre="Vraisemblance"
Le produit des densités de tous les jours, calculé avec une recette donnée. La meilleure recette est celle qui le rend le plus grand. On travaille avec son logarithme, qui transforme le produit en somme.
:::

:::definition id=def-em titre="Algorithme EM"
1. Partir d'une recette au hasard.
2. Calculer, pour chaque jour, la chance d'être agité.
3. Corriger la recette avec ces chances.
4. Comparer le score au précédent.
5. S'arrêter quand il ne monte plus.
:::

Le programme fabrique un marché, oublie la recette, puis la cherche. Pour rester court, il ne retrouve que les écarts types et la part agitée :

:::python
```python
import numpy as np

g = np.random.default_rng(3)
e, t = 0, []
for i in range(2000):
    if g.random() > [0.98, 0.94][e]:
        e = 1 - e
    t.append(e)
t = np.array(t)
r = g.normal(0, np.where(t, 2, 0.6))

def d(s):
    return np.exp(-r*r/2/s**2) / s

sc, sa, q = 1.0, 1.5, 0.5
for k in range(200):
    a = q * d(sa)
    p = a / (a + (1-q) * d(sc))
    q = p.mean()
    x = (p*r*r).sum() / p.sum()
    sa = np.sqrt(x)
    x = ((1-p)*r*r).sum()
    sc = np.sqrt(x / (1-p).sum())
print('vraie part ', t.mean().round(2))
print('part agitée', q.round(2))
print('calme', sc.round(2))
print('agité', sa.round(2))
```
:::

Il retrouve 0,62 et 2,04 : la vraie recette disait 0,6 et 2. La part agitée est presque exacte, 0,26 au lieu de 0,27.

Remplace maintenant le départ `1.0, 1.5` par `1.0, 1.0`. L'algorithme reste bloqué : les deux régimes sont identiques au départ, rien ne les sépare jamais. Voilà pourquoi on essaie plusieurs départs.

:::point id=P4 type=nombre reponse="10"
Rendements au carré : 4, puis 12. Chances d'être agité : 0,25, puis 0,75. Variance pondérée du régime agité ?
:::

## Comme un quant {#S6}

:::exemple titre="« Votre modèle a-t-il compris le marché ? »"
Une question d'entretien sur un modèle à deux régimes.

--- solution ---

Non, il le résume. Il suppose que chaque régime a une loi normale, que la chance de basculer ne change jamais, et qu'une tempête n'a pas de mémoire. Je vérifie trois choses : les durées estimées sont-elles raisonnables, un autre départ donne-t-il la même recette, et les réglages tiennent-ils sur une autre période ? S'ils changent beaucoup, je ne m'en sers pas.
:::

## Récapitulatif {#S7}

:::resume
- Six nombres : deux moyennes, deux écarts types, deux chances de rester.
- Durée moyenne : $\frac{1}{1 - p}$.
- Part du temps : une porte divisée par la somme des deux.
- EM : deviner les régimes, corriger la recette, recommencer.
:::

:::references
- [mit-6-041] couvre : chaînes de Markov et loi stationnaire ; en anglais.
- [mit-16-410] couvre : chaînes de Markov cachées ; en anglais.
- [numpy-debutants] couvre : tableaux et tirages utilisés dans le programme ; en anglais.
:::
