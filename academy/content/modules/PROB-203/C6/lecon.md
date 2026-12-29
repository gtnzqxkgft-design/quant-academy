## Vingt stratégies sans valeur {#S1}

:::presentation
Un test se trompe rarement. Cent tests se trompent presque à coup sûr. Ce chapitre apprend à compter les essais, à corriger un seuil, puis à poser la question que tout le monde veut poser : quelle est la probabilité que mon idée soit vraie ?
:::

:::objectifs
- Calculer le nombre attendu de fausses alertes.
- Appliquer les corrections de Bonferroni et de Benjamini et Hochberg.
- Calculer la part de vraies découvertes.
- Mettre à jour une croyance sur un taux.
- Mesurer le poids du point de départ.
:::

Tous les exemples de ce chapitre sont fictifs.

## Compter les fausses alertes {#S2}

:::propriete id=prop-alertes titre="Fausses alertes de plusieurs tests"
Avec $m$ tests sans aucun effet réel, au seuil $s$, on attend en moyenne $m \times s$ fausses alertes. Si les tests sont indépendants, la probabilité d'en avoir au moins une est $1 - (1 - s)^m$.
:::

:::point id=P1 type=nombre reponse="5"
On fait 100 tests sans aucun effet réel, au seuil de 5 %. Combien de fausses alertes attend-on en moyenne ?
:::

## Corriger le seuil {#S3}

:::propriete id=prop-bonferroni titre="Correction de Bonferroni"
Pour garder la probabilité d'au moins une fausse alerte sous $s$, on teste chaque hypothèse au seuil $\frac{s}{m}$. C'est vrai même si les tests ne sont pas indépendants.
:::

:::demonstration de=prop-bonferroni
La probabilité qu'au moins un événement se produise ne dépasse pas la somme des probabilités. Avec $m$ tests au seuil $\frac{s}{m}$, cette somme vaut au plus $m \times \frac{s}{m} = s$.
:::

:::methode titre="Benjamini et Hochberg"
1. Ranger les valeurs p, de la plus petite à la plus grande.
2. Donner au rang $k$ le seuil $\frac{k \times s}{m}$.
3. Chercher le plus grand rang dont la valeur p passe sous son seuil.
4. Garder tous les tests jusqu'à ce rang.
:::

Cette méthode limite la part attendue de fausses découvertes **parmi les découvertes**. Elle est démontrée pour des tests indépendants, et le résultat est admis ici.

:::point id=P2 type=nombre reponse="0.005"
On fait 10 tests, avec un seuil global de 5 %. Quel seuil la correction de Bonferroni donne-t-elle à chacun ?
:::

## Renverser la question {#S4}

:::propriete id=prop-bayes titre="Part des vraies découvertes"
Parmi les tests qui sonnent, la part de vraies découvertes est
$$\frac{\text{vraies}}{\text{vraies} + \text{fausses}}$$
Elle dépend de trois nombres : la part de bonnes idées au départ, la puissance du test et son seuil. C'est la formule de Bayes, écrite avec des effectifs.
:::

:::attention
Une valeur p n'est pas la probabilité que l'idée soit fausse. Elle se calcule en supposant que l'idée est fausse.
:::

:::point id=P3 type=nombre reponse="0.25"
Sur 40 découvertes, 10 sont fausses. Quelle part des découvertes est fausse ?
:::

## Mettre à jour une croyance {#S5}

:::propriete id=prop-beta titre="Mise à jour d'un taux"
On représente la croyance de départ par $a$ succès et $b$ échecs imaginés : c'est la loi bêta de paramètres $a$ et $b$, dont la moyenne est $\frac{a}{a + b}$. Après $s$ succès et $f$ échecs observés, la croyance devient la loi bêta de paramètres $a + s$ et $b + f$.
:::

La croyance d'arrivée garde la même forme : on dit que la loi bêta est **conjuguée** à la loi binomiale. Le cas $a = b = 1$ correspond à tous les taux également possibles au départ.

:::point id=P4 type=nombre reponse="0.8"
Départ : 1 succès et 1 échec. Données : 7 succès et 1 échec. Quel taux estimes-tu ?
:::

## Départ ou données : qui gagne ? {#S6}

:::propriete id=prop-poids titre="Poids des données"
Avec un départ de $d$ essais imaginés et $n$ essais observés, l'estimation est une moyenne pondérée : les données pèsent $\frac{n}{d + n}$, le départ $\frac{d}{d + n}$.
:::

Un **intervalle de crédibilité** à 95 % contient le paramètre avec une probabilité de 95 %, vu le départ et les données. Un intervalle de confiance décrit la réussite d'une méthode, si l'on répétait l'étude.

:::point id=P5 type=nombre reponse="0.9"
Le départ vaut 10 essais imaginés. On observe 90 essais. Quel est le poids des données ?
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« J'ai testé 200 stratégies. La meilleure a une valeur p de 0,0004. J'investis ? » (exemple fictif)

--- solution ---

1. **Les essais.** Avec 200 tests, le seuil de Bonferroni est de 0,05 ÷ 200 = 0,00025. La stratégie ne passe pas.
2. **Le hasard.** Sans aucune bonne stratégie, la meilleure atteindrait 0,0004 environ 8 fois sur 100.
3. **Le départ.** Très peu de stratégies testées au hasard ont de la valeur. Je garde donc une croyance prudente.
4. **La suite.** Je teste cette stratégie seule, sur des données jamais regardées, avec les frais.
5. **La question gênante.** Les 200, est-ce bien le compte complet ? Combien d'essais ont été oubliés ?
:::

**Ton tour.** Choisis un article qui annonce une découverte. Cherche combien de choses ont été testées. Est-ce écrit ?

## Récapitulatif {#S8}

:::resume
- Fausses alertes attendues : tests × seuil.
- Bonferroni : seuil ÷ nombre de tests.
- Benjamini et Hochberg : un seuil par rang.
- Vraies découvertes : à compter parmi celles qui passent.
- Croyance : succès sur succès, échecs sur échecs.
- Beaucoup de données effacent le départ.
:::

:::references
- [mit-18-05] couvre : la mise à jour bayésienne, les lois conjuguées et les intervalles de crédibilité ; en anglais.
- [bertsekas-tsitsiklis] couvre : l'inférence bayésienne ; en anglais.
:::
