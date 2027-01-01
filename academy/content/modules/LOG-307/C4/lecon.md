## Un entrepôt à douze millions {#S1}

:::presentation
Un entrepôt se paie aujourd'hui et rapporte pendant dix ans. Peut-on additionner ces gains ? Non, pas sans tenir compte du temps. Ce chapitre ramène les gains futurs à aujourd'hui, calcule la valeur actuelle nette d'un projet, puis cherche l'hypothèse qui pourrait tout faire basculer. Les données sont fictives, sauf celles qui portent une source.
:::

:::objectifs
- Calculer la valeur d'aujourd'hui d'un gain futur.
- Calculer la valeur actuelle nette d'un projet.
- Trouver l'hypothèse fragile et son seuil.
- Décider sans se laisser tromper par l'argent déjà dépensé.
:::

## Demain, compté aujourd'hui {#S2}

:::definition id=def-actuelle titre="La valeur actuelle"
La **valeur actuelle** d'un gain futur est la somme qui, placée aujourd'hui au taux demandé, donnerait ce gain à la même date. Le **taux** est ce que cet argent rapporterait ailleurs, à risque égal.
:::

:::propriete id=prop-actuelle titre="Une division par année"
Un gain $F$ reçu dans $n$ années, au taux annuel $t$, vaut aujourd'hui $\frac{F}{(1+t)^n}$.
:::

:::demonstration de=prop-actuelle
Une somme $V$ placée un an au taux $t$ devient $V + tV = V(1+t)$. La deuxième année, on part de ce nouveau montant, et l'on multiplie encore par $1+t$. Après $n$ années, on a donc $V(1+t)^n$. On veut que ce soit $F$ : $V(1+t)^n = F$, et donc $V = \frac{F}{(1+t)^n}$.
:::

:::exemple titre="Près, puis loin"
À 10 %, que vaut aujourd'hui un gain de 100 000 € reçu dans un an ? Et dans dix ans ?

--- solution ---

Dans un an : $100\,000 \div 1{,}10$, soit environ 90 900 €. Dans dix ans : $100\,000 \div 1{,}10^{10}$, soit environ 38 600 €. Le même chèque a perdu plus de la moitié de son poids.
:::

:::attention
Le risque se compte une seule fois. Soit l'on prend un taux plus élevé, soit l'on montre de mauvais scénarios. Baisser les gains, monter le taux et raccourcir la durée en même temps fait refuser de bons projets.
:::

:::point id=P1 type=nombre unite="€" reponse="100000"
Un gain de 121 000 € arrivera dans deux ans. Le taux est de 10 % par an. Que vaut-il aujourd'hui ?
:::

## La valeur actuelle nette {#S3}

:::definition id=def-van titre="La valeur actuelle nette"
C'est la somme des gains ramenés à aujourd'hui, moins le prix du projet. Positive, le projet fait mieux que le taux demandé. Négative, il fait moins bien.
:::

:::methode titre="Calculer une valeur actuelle nette"
1. Écrire les billets qui entrent et qui sortent, année par année.
2. Laisser l'amortissement de côté : le prix est déjà compté.
3. Diviser chaque somme par $(1+t)$ autant de fois qu'il y a d'années.
4. Additionner, avec une valeur de revente modeste à la fin.
5. Retirer le prix payé aujourd'hui.
:::

:::python
```python
def van(taux, prix, gains):
    v = -prix
    d = 1
    for g in gains:
        d = d * (1 + taux)
        v = v + g / d
    return v

gains = [2000000] * 10
for taux in (0, 0.05, 0.10, 0.15):
    v = van(taux, 12000000, gains)
    print(taux, round(v / 1e6, 2))
```
```sortie
0 8.0
0.05 3.44
0.1 0.29
0.15 -1.96
```
:::

:::exemple titre="Vingt moins douze"
Un entrepôt coûte 12 000 000 € et rapporte 2 000 000 € par an pendant dix ans. Le taux est de 10 %. Combien rapporte-t-il vraiment ?

--- solution ---

Un euro par an pendant dix ans, à 10 %, vaut environ 6,14 € aujourd'hui. Les gains valent donc $2\,000\,000 \times 6{,}14 = 12\,280\,000$ €. Il reste 280 000 €, et non 8 millions. À 15 %, le même entrepôt perd presque 2 millions.
:::

:::attention
Entre deux projets, la plus grande valeur nette ne gagne pas à tous les coups. Si l'argent est limité, regarde aussi ce que l'on pourrait faire avec ce qui reste.
:::

:::point id=P2 type=nombre unite="€" reponse="100000"
Un projet coûte 900 000 €. Il rapporte 550 000 € dans un an et 605 000 € dans deux ans. Le taux est de 10 %. Quelle est sa valeur actuelle nette ?
:::

## L'hypothèse fragile {#S4}

:::definition id=def-seuil titre="Le seuil d'une hypothèse"
C'est la valeur pour laquelle la valeur actuelle nette vaut zéro. D'un côté du seuil, le projet vaut le coup. De l'autre, non.
:::

:::methode titre="Chercher le point fragile"
1. Calculer la valeur nette prévue.
2. Changer un seul nombre, de 10 %, puis le remettre.
3. Recommencer avec chacun des autres.
4. Pour celui qui fait le plus bouger le résultat, calculer le seuil.
5. Aller demander, sur le terrain, si ce seuil est crédible.
:::

:::exemple titre="Dix-huit pour cent"
Un entrepôt à 12 000 000 € doit rapporter 2 400 000 € par an pendant dix ans, à 10 %. De combien le gain peut-il baisser ?

--- solution ---

Il faut au moins $12\,000\,000 \div 6{,}14$, soit environ 1 954 000 € par an. Le gain peut donc baisser de 18,6 %. On cherche alors quel événement ferait perdre 18,6 % : souvent, c'est un seul client.
:::

:::attention
Un tableur peut donner le résultat que l'on veut, si l'on choisit l'hypothèse qui convient. Écris à côté de chaque nombre d'où il vient : mesuré, promis, ou deviné.
:::

:::point id=P3 type=nombre unite="€" reponse="500000"
Un projet coûte 3 070 000 € et dure dix ans. Un euro par an pendant dix ans vaut 6,14 € aujourd'hui. Quel gain annuel faut-il au moins ?
:::

## Avant de signer {#S5}

:::definition id=def-passe titre="Le coût déjà dépensé"
C'est une somme que l'on ne récupérera pas, quel que soit le choix. Elle ne doit donc pas entrer dans la comparaison. On ne compare que ce qui reste à payer et ce qui reste à gagner.
:::

:::exemple titre="Regarder les autres chantiers"
Des chercheurs ont comparé les coûts prévus et réels de grands projets de transport. Les dépassements moyens étaient d'environ 45 % pour le rail, 34 % pour les ponts et les tunnels, et 20 % pour les routes. Que faire de ces nombres pour un entrepôt ?

--- solution ---

Ils ne donnent pas le dépassement d'un entrepôt. Ils donnent une habitude : chercher des projets semblables au sien, et regarder ce qui leur est arrivé. Si dix entrepôts comparables ont dépassé de 15 %, on refait le calcul avec 15 % de plus.
:::

:::attention
Construire en deux étapes coûte parfois un peu plus cher. Mais cela donne le droit de s'arrêter. Ce droit a une valeur, et il n'apparaît dans aucune case si personne ne l'écrit.
:::

:::point id=P4 type=nombre unite="€" reponse="-400000"
Un projet à 12 000 000 € a une valeur actuelle nette de 2 000 000 €. Le chantier dépasse son prix de 20 %. Que devient cette valeur ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le carnet de la boulangerie"
Mon père voulait ouvrir une boulangerie. Il a fait ses comptes dans un carnet, tous les soirs, pendant onze ans. Il manquait toujours un peu. Il n'a jamais ouvert. J'ai retrouvé le carnet. Qu'y avait-il à la dernière page ?

--- solution ---

Plus de nombres. Une liste. « Faire du pain le dimanche. Apprendre aux petits. » Chaque dimanche, pendant toute mon enfance, la maison sentait le pain. J'ai cru longtemps qu'il avait renoncé. Il avait seulement trouvé une boulangerie qui tenait dans une cuisine.
:::

## Récapitulatif {#S7}

:::resume
Un gain futur se divise par un plus le taux, une fois par année. La valeur actuelle nette est la somme de ces gains, moins le prix. On cherche ensuite le nombre le plus fragile et son seuil. Avant de signer, on regarde des projets semblables, on envisage des étapes, et l'on oublie l'argent déjà dépensé.
:::

:::references
- [flyvbjerg-2006] couvre : les dépassements de coûts et la comparaison avec des projets semblables.
- [mit-15-762j] couvre : la planification des chaînes logistiques.
:::
