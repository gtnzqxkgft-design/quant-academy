## Zéro faute, est-ce bon signe ? {#S1}

:::presentation
Une VaR est une prévision, et une prévision se vérifie. Chaque jour, la vraie perte dépasse la VaR annoncée, ou non. En comptant ces dépassements, on peut juger un modèle. La difficulté est de séparer une malchance passagère d'une vraie faute, et c'est exactement le travail d'une loi de probabilité.
:::

:::objectifs
- Compter les dépassements sans utiliser d'information future.
- Calculer leur probabilité avec la loi binomiale.
- Lire le feu tricolore du Comité de Bâle.
- Conclure avec prudence sur la validité d'un modèle.
:::

Les banques, les pertes et les modèles de ce chapitre sont inventés. Les seuils du feu tricolore sont ceux des règles bancaires.

## Compter sans tricher {#S2}

:::definition id=def-controle titre="Contrôle après coup"
On compare la perte de chaque jour à la VaR annoncée **la veille**. Un **dépassement** est un jour où la perte est strictement plus grande. On dit aussi une exception, et le contrôle s'appelle en anglais un *backtest*.
:::

Un modèle juste de niveau 99 % donne en moyenne 1 dépassement pour 100 jours.

:::attention
Recalculer la VaR plus tard, avec des informations que personne n'avait la veille, fausse tout le contrôle.
:::

:::point id=P1 type=nombre reponse="10"
Une VaR à 95 % est suivie 200 jours. Combien de dépassements attends-tu ?
:::

## La part du hasard {#S3}

:::propriete id=prop-binomiale titre="La loi des dépassements"
Si le modèle est juste et si les jours sont indépendants, le nombre de dépassements $X$ sur $n$ jours suit une loi binomiale, avec $p = 1 - $ niveau. Alors $X$ a pour moyenne $np$ et pour écart-type $\sqrt{np(1 - p)}$.
:::

:::demonstration de=prop-binomiale
Chaque jour est un essai à deux issues : dépassement, avec la probabilité $p$, ou non. Compter les succès de $n$ essais indépendants de même probabilité donne la loi binomiale. Un essai a pour moyenne $p$ et pour variance $p(1 - p)$ ; on additionne les $n$ essais.
:::

Pour une VaR à 99 % sur 250 jours, avec un modèle juste :

| Dépassements | Probabilité |
|---|---|
| 0 | 8,1 % |
| 1 | 20,5 % |
| 2 | 25,7 % |
| 3 | 21,5 % |
| 4 | 13,4 % |
| 5 à 9 | 10,8 % |
| 10 ou plus | 0,03 % |

:::point id=P2 type=nombre reponse="0.81" forme=probabilite
Une VaR à 90 % est suivie deux jours. Le modèle est juste. Quelle est la probabilité de n'avoir aucun dépassement ?
:::

## Le feu tricolore {#S4}

:::definition id=def-feu titre="Feu tricolore"
Pour une VaR à 99 % sur un jour, suivie environ 250 jours :

- **vert** : 4 dépassements ou moins ;
- **orange** : de 5 à 9 ;
- **rouge** : 10 ou plus.
:::

:::finance faits="bale_test_nb_jours,bale_test_niveau,bale_zone_verte_max,bale_zone_rouge_min"
Ce test vient du Comité de Bâle, qui fixe des règles communes pour les banques. Plus le résultat est mauvais, plus la banque doit garder de capital. Il compare la VaR à 99 % d'un jour aux résultats de 250 jours environ, avec une zone verte jusqu'à 4 dépassements et une zone rouge à partir de 10.
:::

:::point id=P3 type=nombre reponse="5"
VaR à 99 %, 250 jours. À partir de combien de dépassements quitte-t-on la zone verte ?
:::

## Juger un modèle {#S5}

Un test peut se tromper dans les deux sens. Il accuse parfois un bon modèle : environ 11 % des bons modèles sortent de la zone verte chaque année. Il laisse aussi passer de mauvais modèles : avec 2 % de dépassements au lieu de 1 %, on reste vert 44 % du temps.

:::definition id=def-kupiec titre="Test de Kupiec"
On note $q$ le taux observé, soit $x$ dépassements sur $n$ jours, et $p$ le taux annoncé. Le score vaut

$$S = -2\left[(n - x)\ln\frac{1 - p}{1 - q} + x\,\ln\frac{p}{q}\right]$$

Il est nul quand $q = p$, et grandit quand les deux s'éloignent, **dans les deux sens**. On rejette le modèle quand $S > 3{,}84$. Un bon modèle est alors rejeté à tort environ 5 fois sur 100. Cette formule est donnée ici sans démonstration.
:::

:::exemple titre="Six, puis sept"
VaR à 99 %, 250 jours. Que décide le test pour 6 dépassements ? Et pour 7 ?

--- solution ---

Pour 6 : $q = 2{,}4$ %. Le score vaut 3,56, sous 3,84 : on ne rejette pas.

Pour 7 : $q = 2{,}8$ %. Le score vaut 5,50 : on rejette.
:::

:::attention
Des dépassements groupés dans la même semaine montrent une VaR trop lente à réagir, même si leur nombre est normal.
:::

:::point id=P4 type=nombre reponse="2" unite="%"
Tu comptes 8 dépassements en 400 jours. Quel est le taux observé, en % ?
:::

## Comme un quant {#S6}

:::methode titre="Contrôler une VaR"
1. Garde chaque soir la VaR annoncée.
2. Compare la perte du lendemain, avec les **mêmes** positions.
3. Compte, puis calcule la probabilité d'en avoir autant ou plus.
4. Regarde les dates.
5. Cherche la cause avant de changer le modèle, et juge le nouveau sur de nouveaux jours.
:::

**Ton tour.** Simule 250 jours de pertes normales, et une VaR à 99 % trop basse de 10 %. Combien de dépassements comptes-tu ? Recommence dix fois : combien d'années finissent en vert ?

## Récapitulatif {#S7}

:::resume
- Comparer à la VaR de la veille.
- Le nombre de dépassements suit une loi binomiale.
- Vert jusqu'à 4, rouge à partir de 10.
- Trop peu de dépassements est aussi un défaut.
- Regarder le nombre et les dates.
:::

:::references
- [bale-mar32] couvre : le feu tricolore et ses trois zones ; en anglais.
- [hull-options] couvre : le contrôle après coup d'une VaR ; ouvrage non vérifié en ligne.
:::
