## Demain, vu d'aujourd'hui {#S1}

:::presentation
Une définition ne suffit pas : il faut un nombre, chaque matin. Trois méthodes se partagent le métier. La première suppose une loi, la deuxième rejoue le passé, la troisième fabrique des scénarios. Elles ne donnent pas le même résultat, et l'écart entre elles t'apprend souvent plus que chaque nombre pris seul.
:::

:::objectifs
- Calculer une VaR avec une formule, avec le passé, ou avec un simulateur.
- Expliquer pourquoi les trois résultats diffèrent.
- Passer d'un jour à dix jours, et dire quand la règle échoue.
- Mettre à jour une volatilité chaque soir.
:::

Les portefeuilles, les rendements et les montants de ce chapitre sont inventés.

## Avec une formule {#S2}

La méthode **paramétrique** suppose que la perte suit une loi normale. Avec un gain moyen négligeable, la VaR à 95 % vaut $1{,}645\,\sigma$, et celle à 99 % vaut $2{,}326\,\sigma$.

:::propriete id=prop-deux-lignes titre="La volatilité de deux lignes"
Si deux lignes ont des volatilités $a$ et $b$ en euros, et une corrélation $\rho$, celle de l'ensemble vaut

$$\sigma = \sqrt{a^2 + b^2 + 2\rho ab}$$
:::

:::demonstration de=prop-deux-lignes
La variance d'une somme est la somme des variances, plus deux fois la covariance. Et la covariance vaut $\rho ab$, par définition de la corrélation.
:::

Avec beaucoup de lignes, on range les variances et les covariances dans une matrice $\Sigma$. Si $w$ contient les montants placés, la variance vaut $w^{T} \Sigma w$.

:::attention
La formule suppose une cloche et des gains en ligne droite. Elle sous-estime les jours extrêmes, et traite mal les options.
:::

:::point id=P1 type=nombre reponse="32.9" unite="k€" tolerance="0.05"
Un portefeuille de 2 000 k€ a une volatilité de 1 % par jour. Quelle est sa VaR à 95 % sur un jour, en k€ ?
:::

## Avec le passé {#S3}

:::definition id=def-historique titre="Simulation historique"
On applique les rendements de chacun des $n$ derniers jours au portefeuille d'**aujourd'hui**. On obtient $n$ pertes, que l'on range. La VaR à 99 % est la perte que 1 % des jours dépassent.
:::

Cette méthode garde les vrais extrêmes et les vrais liens entre les actions. En échange, elle ne connaît que sa fenêtre : trop courte, elle oublie les crises ; trop longue, elle réagit lentement.

:::point id=P2 type=nombre reponse="5"
Tu rejoues 400 jours. Quel est le rang de la perte qui donne la VaR à 99 %, quand la pire porte le rang 1 ?
:::

## Trois méthodes, un choix {#S4}

:::propriete id=met-choisir titre="Quelle méthode, et quand ?"
| Méthode | Atout | Faiblesse |
|---|---|---|
| Formule | immédiate | suppose une cloche |
| Passé rejoué | garde les vrais extrêmes | dépend de la fenêtre |
| Simulateur | traite tous les produits | dépend du modèle, demande du calcul |
:::

Le simulateur utilise la méthode de Monte-Carlo : on tire des milliers de scénarios, on recalcule la valeur du portefeuille dans chacun, puis on lit la VaR et l'ES.

:::point id=P3 type=nombre reponse="8" unite="%"
Dans une fenêtre de 250 jours, le pire rendement est −8 %. Quelle est la plus grosse perte que le passé rejoué peut montrer, en % ?
:::

## Un jour, dix jours {#S5}

:::propriete id=prop-racine titre="La racine du temps"
Si les rendements des jours sont indépendants, de même volatilité $\sigma$, alors la volatilité sur $T$ jours vaut $\sigma\sqrt{T}$. Avec un gain moyen négligeable et des pertes normales, la VaR suit la même règle.
:::

:::demonstration de=prop-racine
Les variances de jours indépendants s'ajoutent : $\sigma^2 + \dots + \sigma^2 = T\sigma^2$. On prend la racine. Si les jours sont liés positivement, des covariances s'ajoutent, et la vraie volatilité est plus grande.
:::

:::point id=P4 type=nombre reponse="150" unite="k€"
La VaR d'un jour vaut 50 k€. Quelle est celle de 9 jours, avec la racine du temps, en k€ ?
:::

## Une volatilité qui se met à jour {#S6}

:::definition id=def-ponderee titre="Pondération exponentielle"
Chaque soir, la nouvelle variance mélange l'ancienne et le carré du rendement du jour :

$$v_{t} = \lambda\,v_{t-1} + (1 - \lambda)\,x_{t}^2$$

Un jour vieux de $n$ jours garde le poids $(1 - \lambda)\lambda^{n}$. Une valeur souvent choisie pour des données quotidiennes est $\lambda = 0{,}94$.
:::

:::exemple titre="Après un choc"
La variance vaut 4 (en %²), donc la volatilité 2 %. L'action perd 7 %. Avec $\lambda = 0{,}9$, combien vaut la nouvelle volatilité ?

--- solution ---

$0{,}9 \times 4 + 0{,}1 \times 49 = 3{,}6 + 4{,}9 = 8{,}5$. La volatilité passe à $\sqrt{8{,}5} \approx 2{,}92$ %. La VaR monte donc d'environ 46 % en un soir.
:::

:::point id=P5 type=nombre reponse="5"
L'ancienne variance vaut 4, et le carré du rendement du jour 14. Avec les poids 0,9 et 0,1, quelle est la nouvelle variance ?
:::

## Comme un quant {#S7}

:::methode titre="Le rapport du matin"
1. Calcule la VaR avec au moins deux méthodes.
2. Explique l'écart : extrêmes, options, fenêtre, volatilité récente.
3. Donne la durée, le niveau, et l'ES à côté.
4. Note les remplacements de données et les hypothèses.
5. Compare à la limite, et propose une décision.
:::

**Ton tour.** Prends les rendements quotidiens d'un fichier que tu connais. Calcule la VaR à 99 % par la formule, puis en rejouant le passé. Laquelle est la plus grande ?

## Récapitulatif {#S8}

:::resume
- Formule : rapide, suppose une cloche.
- Passé rejoué : vrais extrêmes, fenêtre limitée.
- Simulateur : tous les produits, un modèle à défendre.
- Durée : la racine, si les jours sont indépendants.
- Pondération : les jours récents pèsent plus.
:::

:::references
- [hull-options] couvre : les trois méthodes de calcul de la VaR et la pondération exponentielle ; ouvrage non vérifié en ligne.
- [mit-18-s096] couvre : la mesure du risque de marché ; en anglais.
:::
