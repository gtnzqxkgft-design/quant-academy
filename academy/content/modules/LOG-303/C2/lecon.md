## Quatre cartons derrière les balais {#S1}

:::presentation
Réunir des stocks de sécurité permet souvent d'en garder moins. Ce chapitre montre pourquoi, calcule combien, et cherche les cas où le gain disparaît : des magasins qui manquent ensemble, des clients pressés, un géant parmi des petits, des commandes énormes et rares. Les entreprises sont fictives, sauf quand une source est citée.
:::

:::objectifs
- Calculer le gain d'une mise en commun.
- Voir l'effet d'une corrélation.
- Comparer ce gain au coût des trajets et des ventes perdues.
- Reconnaître les demandes pour lesquelles la règle de la racine se trompe.
:::

## Les hasards se compensent {#S2}

:::definition id=def-commun titre="Mise en commun"
La **mise en commun** réunit plusieurs stocks de sécurité en un seul, qui sert le premier qui en a besoin. Le produit choisit sa destination plus tard : un surplus ici couvre un manque là.
:::

:::propriete id=prop-racine titre="La règle de la racine"
Si $n$ magasins ont des demandes indépendantes, de même écart-type $s$, leur total a pour écart-type $\sqrt{n}\, s$. Un stock de sécurité proportionnel à l'écart-type passe donc de $n$ parts à $\sqrt{n}$ parts.
:::

:::demonstration de=prop-racine
La variance d'une somme de variables indépendantes est la somme des variances : $n s^2$. On prend la racine : $\sqrt{n}\, s$. Séparés, les stocks de sécurité valent $n \times z s$. Réunis, $z \sqrt{n}\, s$. Le rapport est $\frac{1}{\sqrt{n}}$.
:::

:::exemple titre="Quatre magasins de gourdes"
Quatre magasins indépendants ont chacun un écart-type de 30 gourdes par semaine. On garde 1,65 écart-type de sécurité. Quel est le gain ?

--- solution ---

Séparés : $4 \times 1{,}65 \times 30 = 198$. Réunis : $1{,}65 \times \sqrt{4} \times 30 = 99$. On garde 99 gourdes de moins. Les gourdes qui servent les ventes moyennes, elles, restent nécessaires.
:::

:::attention
Seul le stock de sécurité diminue. Et la racine ralentit : il faut 4 réserves réunies pour diviser par 2, et 16 pour diviser par 4.
:::

:::point id=P1 type=nombre reponse="26"
Deux magasins indépendants ont des écarts-types de 10 et de 24. Quel est l'écart-type de leurs ventes totales ?
:::

## Quand tout monte en même temps {#S3}

:::definition id=def-correlation titre="Corrélation entre deux demandes"
La **corrélation** $c$ mesure, entre $-1$ et $1$, si deux demandes montent et descendent ensemble. Pour deux magasins d'écarts-types $a$ et $b$, la variance du total vaut $a^2 + b^2 + 2cab$.
:::

:::propriete id=prop-extremes titre="Les deux extrêmes"
Si $c = 1$, l'écart-type du total vaut $a + b$ : réunir ne fait rien gagner. Si $c = -1$, il vaut $a - b$, pour $a \geq b$ : les surprises se compensent le plus possible.
:::

:::demonstration de=prop-extremes
Pour $c = 1$, $a^2 + b^2 + 2ab = (a + b)^2$. Pour $c = -1$, $a^2 + b^2 - 2ab = (a - b)^2$. On prend la racine dans chaque cas.
:::

:::python
```python
def ecart(a, b, c):
    v = a*a + b*b
    v = v + 2*c*a*b
    return v ** 0.5

for c in (-1, 0, 0.5, 1):
    print(c, round(ecart(30, 40, c), 1))
```
```sortie
-1 10.0
0 50.0
0.5 60.8
1 70.0
```
:::

:::attention
Quatre vendeurs de crème solaire sur la même plage ne sont pas indépendants. Cherche la cause commune : la météo, le jour de paie, une fête, une publicité.
:::

:::point id=P2 type=nombre reponse="70"
Deux magasins ont des écarts-types de 30 et de 40, et une corrélation de 1. Quel est l'écart-type du total ?
:::

## Ce que coûte la distance {#S4}

:::definition id=def-virtuel titre="Mise en commun virtuelle"
Une mise en commun est **virtuelle** quand chacun garde son stock, mais que tous le voient et peuvent s'en servir, grâce à des transferts rapides. On partage l'information avant de partager un bâtiment.
:::

:::methode titre="Décider en euros par an"
1. Calculer les pièces évitées, et leur valeur.
2. Multiplier par le coût annuel de possession du stock.
3. Retirer les trajets ajoutés.
4. Retirer la marge perdue sur les clients qui n'attendent pas.
:::

:::exemple titre="Le projet vaut-il la peine ?"
On évite 200 gourdes à 15 €. Le stock coûte 20 % de sa valeur par an. Il faut 50 livraisons de plus, à 8 €. Que rapporte le projet ?

--- solution ---

Économie : $200 \times 15 \times 0{,}2 = 600$ € par an. Livraisons : $50 \times 8 = 400$ €. Le gain net est de 200 € par an. À partir de 75 livraisons, il n'y en a plus.
:::

:::attention
La valeur du stock évité n'est récupérée qu'une fois. Ce qui revient chaque année, c'est son coût de possession.
:::

:::point id=P3 type=nombre unite="€" reponse="300"
Une mise en commun économise 1 200 € par an sur le stock, et ajoute 900 € de trajets par an. Quel est le gain net ?
:::

## Quand la racine se trompe {#S5}

:::definition id=def-extreme titre="Demande à valeurs extrêmes"
Une demande est à **valeurs extrêmes** quand de très grosses commandes, rares, comptent autant que toutes les petites réunies. Le total est alors décidé par la plus grosse, et elle ne se laisse pas compenser.
:::

:::exemple titre="Un grand et un petit"
Deux magasins indépendants ont des écarts-types de 120 et de 50. Que gagne-t-on à les réunir ?

--- solution ---

$\sqrt{120^2 + 50^2} = 130$, au lieu de $170$. La baisse est de 40, soit environ 24 %. Avec deux magasins égaux, elle serait de 29 %. Plus les tailles sont inégales, plus le grand décide seul.
:::

:::exemple titre="Le cas des commandes géantes"
Chaque semaine, chacun de quatre magasins a 1 % de chances de recevoir une commande de plus de 100 pièces, et 0,25 % de chances d'en recevoir une de plus de 400. Que gagne-t-on à les réunir, pour un risque de 1 % ?

--- solution ---

Réunis, la probabilité qu'au moins une commande dépasse 400 est d'environ $4 \times 0{,}25 = 1$ %. Il faut donc environ 400 pièces en commun. Séparés, il en fallait $4 \times 100 = 400$. Dans ce cas extrême et fictif, réunir ne fait rien gagner. Bimpikis et Markakis ont étudié ce phénomène : avec des valeurs extrêmes fréquentes, le gain est plus faible que la racine ne l'annonce.
:::

:::attention
Quand tu as les ventes passées, additionne les magasins semaine par semaine, et mesure l'écart-type du total. La formule explique ; les données décident.
:::

:::point id=P4 type=nombre reponse="40"
Deux magasins indépendants ont des écarts-types de 80 et de 60. De combien l'écart-type total baisse-t-il quand on les réunit ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Les clés de l'immeuble"
Dans mon immeuble, chacun avait confié un double de ses clés à un ami. Un ami différent, souvent loin. Un dimanche, Madame Roy est restée deux heures sur le palier, en chaussons, avec un plat de lasagnes. Que proposer ?

--- solution ---

Un tableau, chez Ismaël, au rez-de-chaussée. Il ne sort presque jamais. Douze crochets, douze doubles, des rubans de couleur. Chacun dormait mieux. Puis Ismaël est parti trois semaines, en septembre. Nous avons découvert que le double d'Ismaël était, lui aussi, sur le tableau. Madame Roy avait un escabeau, et la fenêtre était entrouverte. Elle est entrée la première, à soixante-seize ans, par la cuisine. Depuis, il y a deux tableaux. Elle garde le second. Elle a mis ses chaussons sur le crochet du bas.
:::

## Récapitulatif {#S7}

:::resume
Réunir des stocks de sécurité compense les surprises : les variances s'ajoutent, et l'on prend la racine. Le gain fond si les demandes montent ensemble, si un géant domine, ou si des commandes énormes décident du total. Compare-le aux trajets et aux clients perdus, et mesure.
:::

:::references
- [eppen-1979] couvre : la mise en commun de plusieurs points de vente, avec corrélations.
- [bimpikis-markakis-2016] couvre : le gain plus faible avec des demandes à valeurs extrêmes.
- [mit-15-762j] couvre : la planification de chaînes à plusieurs étages.
:::
