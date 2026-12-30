## Tout, ou un peu chaque jour {#S1}

:::presentation
Commander souvent coûte des livraisons. Commander gros coûte du stock. Ce chapitre cherche le lot où la somme est la plus basse, prouve pourquoi c'est celui-là, puis montre qu'un petit écart coûte peu. Articles et montants sont des exemples fictifs.
:::

:::objectifs
- Calculer le coût annuel des commandes et de la garde.
- Trouver la quantité la moins chère, sur une courbe puis par la formule.
- Mesurer ce que coûte un écart.
- Juger une remise, et repérer quand la formule ne convient pas.
:::

## Deux coûts qui se battent {#S2}

:::definition id=def-couts titre="Les deux coûts annuels"
Pour une demande $D$ par an, un lot $Q$, un coût $K$ par commande et une garde $h$ par pièce et par an :

$$\text{commandes} = \frac{D}{Q} \times K \qquad \text{garde} = \frac{Q}{2} \times h$$

Le stock descend de $Q$ à $0$ à vitesse constante : sa moyenne vaut $\frac{Q}{2}$.
:::

:::point id=P1 type=nombre reponse="500" unite="€"
Tu utilises 1 200 pièces par an, par lots de 300. Une commande coûte 50 €. Garder une pièce un an coûte 2 €. Quel est le coût total, commandes et garde, par an ?
:::

## La quantité la moins chère {#S3}

:::propriete id=prop-qee titre="Quantité économique"
Le coût total est le plus bas quand les deux coûts sont égaux. Le lot vaut alors

$$Q^* = \sqrt{\frac{2 D K}{h}}$$
:::

:::demonstration de=prop-qee
Notons $x = \frac{DK}{Q}$ le coût des commandes et $y = \frac{hQ}{2}$ celui de la garde. Leur produit vaut $xy = \frac{DKh}{2}$ : il ne dépend pas de $Q$.

Pour deux nombres positifs, $(\sqrt{x} - \sqrt{y})^2 \geq 0$, donc $x + y \geq 2\sqrt{xy}$, avec égalité seulement si $x = y$. Le membre de droite est fixe : la somme est donc la plus petite quand $x = y$.

Cette égalité s'écrit $\frac{DK}{Q} = \frac{hQ}{2}$, soit $Q^2 = \frac{2DK}{h}$.
:::

:::point id=P2 type=nombre reponse="300"
La demande vaut 4 500 pièces par an. Une commande coûte 40 €. Garder une pièce un an coûte 4 €. Quel est le meilleur lot ?
:::

## Se tromper un peu {#S4}

:::propriete id=prop-plat titre="Le coût d'un écart"
Si l'on commande $t$ fois le meilleur lot, le coût total est multiplié par

$$\frac{1}{2}\left(t + \frac{1}{t}\right)$$

Pour $t = 1.2$, cela donne environ $1.017$. Pour $t = 2$, exactement $1.25$.
:::

:::demonstration de=prop-plat
Au meilleur lot, chaque coût vaut $C$. Avec un lot $t$ fois plus gros, les commandes valent $\frac{C}{t}$ et la garde $tC$. Le nouveau total est $C\left(t + \frac{1}{t}\right)$, à comparer à $2C$.
:::

:::point id=P3 type=nombre reponse="1000" unite="€"
Au meilleur lot, les commandes coûtent 400 € par an et la garde 400 €. Tu commandes le double de ce lot. Quel est le coût total, par an ?
:::

## Remises et vraie vie {#S5}

:::methode titre="Juger une remise"
1. Ce qu'elle rapporte : remise par pièce, fois les pièces de l'année.
2. Ce qu'elle ajoute : commandes et garde avec le gros lot, moins commandes et garde au meilleur lot.
3. Compare. Vérifie ensuite la date de péremption, la place et l'argent disponible.
:::

:::point id=P4 type=nombre reponse="300" unite="€"
Une remise rapporte 1 000 € par an. Pour l'obtenir, commandes et garde augmentent de 700 € par an. Combien gagnes-tu, au net ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment choisissez-vous une quantité à commander ? »"
Deux coûts, un creux, une limite.

--- solution ---

« Je mets face à face le coût annuel des commandes et celui de la garde. Le meilleur lot les rend égaux. Pour 1 600 filtres par an, 50 € par commande et 4 € de garde, c'est 200. Je prendrais ensuite le carton le plus proche, parce que le coût est presque plat autour de ce point. Ma limite : la formule suppose une demande régulière. Pour un produit de saison, je changerais de méthode. »
:::

## Récapitulatif {#S7}

:::resume
- Commandes : demande divisée par le lot, fois le coût d'une commande.
- Garde : la moitié du lot, fois la garde d'une pièce.
- Meilleur lot : racine de deux fois la demande, fois la commande, divisé par la garde.
- Un lot double coûte 25 % de plus, sur ces deux coûts seulement.
- Demande irrégulière, péremption, remise : on corrige la formule.
:::

:::references
- [mit-esd-260j] couvre : la quantité économique et ses variantes. En anglais.
- [mit-15-761] couvre : la gestion des opérations et des stocks. En anglais.
:::
