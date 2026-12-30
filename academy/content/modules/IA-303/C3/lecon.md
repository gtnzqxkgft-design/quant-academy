## « Merci l'IA ! » {#S1}

:::presentation
Un essai court répond à une question : que se passe-t-il **à cause** de l'outil ? Il lui faut un groupe de comparaison, une règle d'arrêt et assez de demandes. Sans cela, on mesure la météo.
:::

:::objectifs
- Comparer deux groupes de façon juste.
- Écrire une règle d'arrêt avant de commencer.
- Calculer la durée d'un essai.
- Continuer, corriger ou arrêter, avec des raisons.
:::

## Comparer à quoi ? {#S2}

:::definition id=def-groupes titre="Deux groupes"
Le groupe **avec** reçoit l'outil. Le groupe **témoin** travaille comme avant, au même moment. On tire au sort qui va où. La part de l'outil est le gain du premier, moins le gain du second.
:::

:::point id=P1 type=nombre reponse="3" unite="minutes"
Avec l'outil, on gagne 4 minutes par demande. Dans le groupe sans l'outil, on en gagne 1 au même moment. Combien de minutes viennent de l'outil ?
:::

:::python
```python
import random

random.seed(4)
vitesses = [random.choice([10, 12, 14, 16, 18, 20]) for _ in range(40)]


def moyenne(v):
    return sum(v) / len(v)


def ecart(avec, sans, gain):
    return round(moyenne(sans) - moyenne([x - gain for x in avec]), 1)


ordonnes = sorted(vitesses)
print('volontaires rapides, outil inutile :', ecart(ordonnes[:20], ordonnes[20:], 0))

essais = []
for _ in range(200):
    random.shuffle(vitesses)
    essais.append(ecart(vitesses[:20], vitesses[20:], 0))
print('au sort, outil inutile, en moyenne :', abs(round(moyenne(essais))))

essais = []
for _ in range(200):
    random.shuffle(vitesses)
    essais.append(ecart(vitesses[:20], vitesses[20:], 3))
print('au sort, outil qui gagne 3 minutes :', round(moyenne(essais)))
```
:::

Avec des volontaires rapides, un outil inutile semble faire gagner plusieurs minutes. Le tirage au sort enlève cette illusion.

## La règle écrite d'avance {#S3}

:::methode titre="La page de l'essai"
1. Une seule mesure principale.
2. Le minimum à atteindre, et la date de fin.
3. Deux mesures de surveillance : erreurs, plaintes.
4. Ce qui arrête tout, tout de suite.
5. Qui décide, le dernier jour.
:::

:::point id=P2 type=nombre reponse="2"
La règle dit : « moins de 10 % de gain au bout de quatre semaines, on arrête ». Le gain est de 9 %. Que fait-on ? Réponds par un numéro : 1. on continue ; 2. on arrête ; 3. on baisse le minimum à 8 %.
:::

## Assez de monde, assez longtemps {#S4}

:::propriete id=prop-taille titre="Un effet plus petit coûte plus cher"
Pour repérer un effet deux fois plus petit avec la même confiance, il faut environ quatre fois plus de cas.
:::

:::demonstration de=prop-taille
L'erreur d'une moyenne diminue comme $\dfrac{1}{\sqrt{n}}$. Pour la diviser par 2, il faut multiplier $n$ par $2^2 = 4$.
:::

:::point id=P3 type=nombre reponse="4" unite="semaines"
12 personnes participent. Chacune traite 10 demandes par semaine. Il faut 480 demandes. Combien de semaines dure l'essai ?
:::

## Continuer, corriger, arrêter {#S5}

:::attention
Regarde les groupes avant la moyenne : débutants et anciens, matin et soir, cas simples et cas difficiles. Une moyenne positive peut cacher des gens que l'outil ralentit.
:::

:::point id=P4 type=nombre reponse="6"
20 personnes ont reçu l'outil. 70 % s'en servent. Combien de personnes ne s'en servent pas ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment avez-vous prouvé que cela marchait ? »"
Deux groupes, une règle, une durée, une décision.

--- solution ---

« Douze personnes, tirées au sort en deux groupes. Une seule mesure : le temps par demande. Nous avions écrit que sous 10 % de gain après quatre semaines, on arrêtait. Le groupe avec l'outil a gagné 16 %, le groupe sans en a gagné 3. Cela fait 13 % pour l'outil. Les débutants gagnaient beaucoup, les anciens presque rien. Nous l'avons donc donné aux débutants, et nous avons demandé aux anciens ce qui les gênait. »
:::

## Récapitulatif {#S7}

:::resume
- Deux groupes, tirés au sort, au même moment.
- La part de l'outil : un gain moins l'autre.
- Une mesure, un minimum, une date, écrits avant.
- Un effet deux fois plus petit : quatre fois plus de cas.
- Continuer, corriger, arrêter : trois bonnes issues.
:::

:::references
- [brynjolfsson-ia-travail] couvre : outil donné par vagues à des conseillers, gain moyen de 15 %, plus fort chez les débutants ; article lu en extrait. En anglais.
- [metr-developpeurs-ia] couvre : un gain ressenti contredit par la mesure. En anglais.
:::
