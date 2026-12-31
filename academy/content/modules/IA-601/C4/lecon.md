## Un seul essai chacune {#S1}

:::presentation
Deux méthodes, deux résultats, un petit écart. Vient-il de la méthode, ou du hasard de l'entraînement ? Tu apprends à mesurer ce hasard, à calculer un intervalle sur cinq essais, et à dire quand un gain disparaît dans le bruit.
:::

:::objectifs
- Mesurer la dispersion d'une méthode d'une graine à l'autre.
- Calculer un intervalle à 95 % sur cinq essais.
- Dire si l'écart entre deux méthodes dépasse le bruit.
- Repérer un résultat choisi après coup.
:::

## Le hasard d'une graine {#S2}

La **graine** est le nombre qui fixe les tirages au hasard d'un programme : les poids de départ, l'ordre des exemples. La changer donne un autre essai de la même méthode.

:::definition id=def-ecart-type titre="Écart-type des essais"
Pour $n$ essais $x_1, \dots, x_n$ de moyenne $m$ : $s = \sqrt{\frac{(x_1 - m)^2 + \dots + (x_n - m)^2}{n - 1}}$. Il dit de combien un essai s'éloigne d'ordinaire de la moyenne.
:::

Henderson et ses collègues ont lancé dix fois le même algorithme, avec les mêmes réglages. Coupés en deux groupes de cinq, ces essais donnaient des courbes qui semblaient venir de deux méthodes différentes.

:::attention
Fixer la graine permet de refaire un essai. Cela ne dit pas ce que donneraient les autres graines.
:::

:::point id=P1 type=nombre reponse="2"
Trois essais : 78, 80 et 82. Quel est l'écart-type des essais, avec le diviseur $n - 1$ ?
:::

## Un intervalle sur cinq essais {#S3}

:::propriete id=prop-moyenne titre="Le bruit d'une moyenne"
Si $n$ essais indépendants ont chacun un écart-type $\sigma$, leur moyenne a un écart-type $\sigma / \sqrt{n}$.
:::

:::demonstration de=prop-moyenne
Les essais sont indépendants, donc leurs variances s'ajoutent : la somme a une variance $n\sigma^2$. La moyenne est cette somme divisée par $n$, ce qui divise la variance par $n^2$. Il reste $n\sigma^2 / n^2 = \sigma^2 / n$. La racine donne $\sigma / \sqrt{n}$.
:::

On ne connaît pas $\sigma$ : on l'estime par $s$. Avec cinq essais, cette estimation est elle-même incertaine. La loi de Student en tient compte. Sa table se lit au nombre d'essais moins un, appelé **degrés de liberté**. Pour 4 degrés, à 95 %, elle donne 2,776, contre 1,960 pour la loi normale.

:::propriete id=prop-intervalle titre="L'intervalle à 95 %"
Pour cinq essais indépendants, répartis en cloche, de moyenne $m$ et d'écart-type $s$, l'intervalle $m \pm 2{,}776 \times s / \sqrt{5}$ contient la vraie moyenne 95 fois sur 100, quand on refait l'expérience un grand nombre de fois.
:::

:::methode titre="Calculer l'intervalle sur cinq essais"
1. Calcule la moyenne $m$ et l'écart-type $s$.
2. Divise $s$ par $\sqrt{5}$.
3. Multiplie par 2,776 : c'est la demi-largeur $h$, soit environ $1{,}24 \times s$.
4. L'intervalle va de $m - h$ à $m + h$.
:::

:::attention
La règle suppose des essais répartis à peu près en cloche. Avec 90, 90, 90, 90 et 40 % de réussite, elle donne un haut de 107,8 %, ce qui n'a pas de sens. Dans ce cas, montre les cinq résultats.
:::

:::point id=P2 type=nombre reponse="1.388"
Cinq essais. L'écart-type de la moyenne vaut 0,5. Avec 2,776, quelle est la demi-largeur de l'intervalle ?
:::

## L'écart entre deux méthodes {#S4}

:::propriete id=prop-ecart titre="Le bruit d'une différence"
Si deux moyennes indépendantes ont pour écarts-types $a$ et $b$, leur différence a pour écart-type $\sqrt{a^2 + b^2}$.
:::

On ne compare donc pas deux intervalles à l'œil : on calcule celui de l'écart. Avec 82 ± 1 et 80,4 ± 1, les intervalles se chevauchent, et pourtant l'écart vaut 1,6 ± 1,4. Zéro est dehors.

Pour deux groupes de cinq essais, garder 2,776 est un choix prudent : l'intervalle est plutôt trop large que trop étroit.

:::methode titre="Comparer graine par graine"
1. Lance A et B sur les mêmes graines.
2. Calcule l'écart A − B pour chaque graine.
3. Applique la règle des cinq essais à ces cinq écarts.
4. Regarde si zéro est dans l'intervalle.
:::

Quand une graine difficile l'est pour les deux méthodes, la soustraction enlève cette part du bruit. L'intervalle peut devenir bien plus étroit.

:::attention
Zéro dans l'intervalle veut dire « on ne sait pas encore ». Cela ne prouve pas que les méthodes se valent.
:::

:::point id=P3 type=nombre reponse="1"
Deux moyennes indépendantes ont pour écarts-types 0,6 et 0,8. Quel est l'écart-type de leur différence ?
:::

## Choisir après coup {#S5}

:::propriete id=prop-meilleur titre="Le meilleur essai"
Les résultats de A et de B suivent la même loi : même moyenne, même dispersion. On lance A $a$ fois et B $b$ fois, de façon indépendante et sans ex æquo. La chance que le meilleur essai vienne de A vaut $\frac{a}{a + b}$.
:::

:::demonstration de=prop-meilleur
Les $a + b$ résultats suivent la même loi. Aucun n'est favorisé : chacun a la chance $\frac{1}{a + b}$ d'être le premier. Il y en a $a$ qui viennent de A, et deux essais ne peuvent pas être premiers à la fois. On additionne : $\frac{a}{a + b}$.
:::

Essayer beaucoup de variantes pose le même problème. Si chacune a une chance $p$ de sembler gagner par hasard, indépendamment des autres, la chance qu'au moins une de $k$ variantes semble gagner vaut $1 - (1 - p)^k$. Avec $p = 0{,}05$ et vingt variantes, cela fait environ 0,64.

:::propriete id=prop-correction titre="Diviser le seuil"
On teste $k$ variantes, chacune au seuil $\frac{0{,}05}{k}$. La chance qu'au moins une variante inutile semble gagner est au plus de 0,05, même si les tests dépendent les uns des autres.
:::

:::demonstration de=prop-correction
La chance qu'au moins un évènement se produise est au plus la somme de leurs chances. Il y a au plus $k$ variantes inutiles, chacune avec une chance d'au plus $\frac{0{,}05}{k}$. La somme ne dépasse pas 0,05.
:::

Cette règle s'appelle la **correction de Bonferroni**. Avec vingt variantes, chaque test se fait au seuil 0,0025. Elle est sévère : elle laisse passer moins de faux gains, et aussi moins de vrais.

Colas et ses collègues montrent un cas où deux algorithmes semblent différents avec cinq graines, alors que leurs performances sont les mêmes. Le nombre de graines se décide donc avant, selon le bruit et le gain qui serait utile. Le bruit s'estime par quelques essais pilotes, avec une marge, puis la comparaison se fait sur des graines neuves.

:::point id=P4 type=nombre reponse="0.36" forme=probabilite
Deux variantes inutiles et indépendantes. Chacune a 20 % de chances de sembler gagner. Quelle est la chance qu'au moins une semble gagner ?
:::

## Comme en entretien {#S6}

:::exemple titre="« A gagne sur quatre graines sur cinq »"
Les cinq écarts A − B, dans un exemple inventé : 1 ; 3 ; 2 ; −1 ; 5 points. Faut-il annoncer un gain de 2 points ?

--- solution ---

La moyenne vaut 2. Les carrés des écarts à cette moyenne : $1 + 1 + 0 + 9 + 9 = 20$. La variance de la moyenne vaut $20 / 4 / 5 = 1$, donc son écart-type vaut 1. L'intervalle est 2 ± 2,776 : de −0,78 à 4,78.

Quatre victoires sur cinq ne suffisent pas non plus : à qualité égale, A gagne au moins quatre fois sur cinq avec une chance de $6 / 32$, soit environ 19 %.

En deux phrases : « Le gain moyen est de 2 points, mais l'intervalle contient zéro : cinq graines ne suffisent pas pour l'annoncer. Je fixe un nombre de graines plus grand, je relance les deux méthodes, et je publie tous les essais. »
:::

## Récapitulatif {#S7}

:::resume
- Une graine donne un essai, pas une méthode.
- Cinq essais : demi-largeur de 1,24 fois l'écart-type.
- On calcule l'intervalle de l'écart, graine par graine si possible.
- Zéro dedans : on ne sait pas encore.
- Le nombre de graines se fixe avant, et tous les essais se publient.
:::

:::references
- [henderson-2017] couvre : deux moyennes de cinq graines, à réglages identiques, qui semblent venir de lois différentes. En anglais.
- [colas-2018] couvre : le nombre de graines nécessaire pour comparer deux algorithmes. En anglais.
- [purdue-table-t] couvre : les valeurs 2,776 et 1,960 de la table, à 95 %. En anglais.
:::
