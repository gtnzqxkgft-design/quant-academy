## Huit élèves, aucune formule {#S1}

:::presentation
Les formules demandent des conditions : une cloche, assez de données, une statistique simple. Ce chapitre donne deux méthodes qui remplacent la formule par du calcul : mélanger des étiquettes pour tester une différence, et rejouer son échantillon pour obtenir une marge d'erreur.
:::

:::objectifs
- Conduire un test de permutation et compter une valeur p.
- Rejouer un échantillon avec remise.
- Lire un intervalle de confiance dans des tirages.
- Reconnaître les cas où ces méthodes échouent.
:::

Tous les exemples de ce chapitre sont fictifs.

## Mélanger les étiquettes {#S2}

:::definition id=def-permutation titre="Test de permutation"
On suppose que le groupe ne change rien. Les étiquettes sont alors interchangeables : on les redistribue au hasard, on recalcule l'écart, et l'on recommence. On obtient ainsi les écarts que le hasard seul peut produire.
:::

Avec $n$ personnes dont $k$ dans le premier groupe, le nombre de partages est le nombre de façons de choisir $k$ personnes parmi $n$. Quand il est trop grand, quelques milliers de mélanges au hasard suffisent.

:::point id=P1 type=nombre reponse="6"
Combien de façons de partager 4 personnes en un groupe A de 2 et un groupe B de 2 ?
:::

## Compter la valeur p {#S3}

:::definition id=def-valeur-p titre="Valeur p par comptage"
C'est la part des arrangements au moins aussi extrêmes que l'observé. Si l'on tire $M$ mélanges au hasard et que $k$ sont au moins aussi extrêmes, on écrit $\frac{k + 1}{M + 1}$, car l'observé est lui aussi un arrangement possible.
:::

Avec beaucoup de mélanges, ajouter 1 ne change presque rien. Avec peu de mélanges, cela évite d'écrire une valeur p nulle.

:::point id=P2 type=nombre reponse="0.03"
Sur 1 000 mélanges, 30 sont au moins aussi extrêmes que l'observé. Quelle est la valeur p, sans ajouter 1 ?
:::

## Rejouer son échantillon {#S4}

:::definition id=def-bootstrap titre="Bootstrap"
On pioche dans l'échantillon, **avec remise**, autant de valeurs que l'original. On calcule la statistique voulue sur cet échantillon rejoué, et l'on recommence des milliers de fois. La façon dont elle bouge imite l'erreur d'échantillonnage.
:::

Un client précis manque à un échantillon rejoué avec la probabilité $\left(1 - \frac{1}{n}\right)^n$, proche de 0,37 quand $n$ est grand.

:::point id=P3 type=nombre reponse="25"
Un échantillon contient 25 valeurs. On fait 1 000 tirages bootstrap. Combien de valeurs contient **chaque** échantillon rejoué ?
:::

## L'intervalle, sans formule {#S5}

:::propriete id=met-quantiles titre="Intervalle par les quantiles"
On range les statistiques rejouées de la plus petite à la plus grande. Pour un intervalle à 95 %, on laisse 2,5 % des tirages de chaque côté. L'écart-type des statistiques rejouées estime directement l'erreur-type.
:::

:::attention
Plus de tirages rend le calcul plus stable. Seules de nouvelles données rendent l'intervalle plus étroit.
:::

:::point id=P4 type=nombre reponse="25"
On range 1 000 médianes rejouées. Pour un intervalle à 95 %, quel est le rang de la borne basse ?
:::

## Quand cela échoue {#S6}

:::propriete id=prop-limites titre="Trois limites"
- **Les extrêmes** : le bootstrap ne montre aucune valeur jamais vue.
- **La dépendance** : si les données se suivent dans le temps, piocher une à une détruit leur ordre. On pioche des blocs voisins.
- **Le biais de départ** : un mauvais échantillon reste mauvais, même rejoué 100 000 fois.
:::

:::point id=P5 type=nombre reponse="8"
On a 8 mesures, et l'on fait 10 000 tirages bootstrap. Sur combien de mesures réelles repose le résultat ?
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« Ce fonds affiche un ratio de Sharpe de 0,70 sur cinq ans. Comment donnez-vous une marge à ce chiffre ? » (exemple fictif)

--- solution ---

1. **La difficulté.** Le Sharpe est un rapport : sa formule d'erreur-type demande des conditions que les rendements respectent mal.
2. **Le tirage.** Je pioche 60 mois avec remise, par blocs de quelques mois, pour garder les périodes agitées.
3. **La répétition.** Je calcule le Sharpe annuel de chaque échantillon rejoué, 10 000 fois.
4. **La lecture.** Je range les valeurs, et je prends la 250ᵉ et la 9 750ᵉ. Ici, environ −0,16 et 1,60.
5. **La conclusion.** Zéro est dans l'intervalle. Cinq ans ne suffisent pas pour parler de talent.
:::

**Ton tour.** Prends dix pièces de monnaie, note leurs valeurs, puis pioche dix fois avec remise. Combien de pièces n'es-tu jamais allé chercher ?

## Récapitulatif {#S8}

:::resume
- Permutation : mélanger les étiquettes, pour tester.
- Valeur p : la part des mélanges aussi extrêmes.
- Bootstrap : rejouer l'échantillon avec remise, pour une marge.
- Intervalle à 95 % : laisser 2,5 % de chaque côté.
- Plus de tirages ne remplace pas plus de données.
- Ni extrêmes, ni échantillon biaisé.
:::

:::references
- [mit-18-05] couvre : le bootstrap et les intervalles de confiance ; en anglais.
:::
