## Des scores, et après ? {#S1}

:::presentation
Tu sais maintenant repérer un écart et mesurer sa rareté. Il reste à en faire un portefeuille : combien acheter, combien vendre, avec quelle taille. Ce chapitre passe des scores aux positions, retire les paris involontaires, puis répartit le risque.
:::

:::objectifs
- Changer des scores en positions de somme nulle.
- Calculer l'exposition brute, l'exposition nette et le levier.
- Retirer un facteur par projection.
- Choisir la taille d'une position selon son risque.
:::

## Du score à la position {#S2}

:::definition id=met-poids titre="Des scores aux positions"
Avec des scores $z_i$ (élevé = trop cher) et leur moyenne $\bar{z}$ :
$$w_i = \frac{\bar{z} - z_i}{\sum_j \lvert \bar{z} - z_j \rvert}.$$
La somme des positions est nulle, et la somme de leurs tailles vaut 1. On multiplie ensuite par le montant voulu.
:::

:::exemple titre="Trois scores"
Scores : 0, 3 et 9. Quelles positions ?

--- solution ---

Moyenne : 4. Écarts : $4$, $1$ et $-5$. Tailles : 10 au total. Positions : 40 %, 10 % et −50 %.
:::

Les **rangs** remplacent souvent les scores : une valeur folle ne prend alors pas toute la place.

:::point id=P1 type=nombre reponse="-3"
Trois actions ont pour scores 1, 2 et 6. Position = moyenne − score. Quelle est la position sur la troisième ?
:::

## Brute et nette {#S3}

:::definition id=def-brute titre="Exposition brute et nette"
- Nette : achats − ventes. Elle mesure le pari sur la direction.
- Brute : achats + ventes. Elle mesure la taille.
- Levier brut : brute ÷ capital.
:::

:::exemple titre="Un petit mouvement, une grosse perte"
Capital 100 €. Achats 200 €, ventes 200 €. Les achats perdent 3 %, les ventes montent de 2 %.

--- solution ---

Perte : $6 + 4 = 10$ €, soit 10 % du capital, avec une exposition nette nulle.
:::

:::point id=P2 type=nombre reponse="130" unite=€
Un portefeuille contient 80 € d'achats et 50 € de ventes. Quelle est son exposition brute, en € ?
:::

## Retirer un facteur {#S4}

:::propriete id=prop-projection titre="Neutraliser par projection"
Pour des positions $w$ et des sensibilités $b$ :
$$w' = w - c\,b, \qquad c = \frac{w \cdot b}{b \cdot b}.$$
Alors $w' \cdot b = 0$ : le portefeuille ne suit plus ce facteur.
:::

:::demonstration de=prop-projection
$w' \cdot b = w \cdot b - c\,(b \cdot b)$. En remplaçant $c$, les deux termes sont égaux : il reste 0.
:::

:::attention
Avec plusieurs facteurs, les retirer l'un après l'autre ne suffit pas toujours : retirer le second peut ramener un peu du premier. On les retire ensemble, par une régression de $w$ sur tous les facteurs.
:::

:::point id=P3 type=nombre reponse="2"
On a $w \cdot b = 6$ et $b \cdot b = 3$. Quel coefficient $c$ faut-il retirer ?
:::

## La bonne taille {#S5}

:::definition id=met-risque titre="Taille selon le risque"
Montant $= \dfrac{\text{risque voulu, en euros}}{\text{volatilité}}$. Une action deux fois plus agitée reçoit deux fois moins d'argent.
:::

:::propriete id=prop-racine titre="Paris indépendants"
$n$ risques indépendants de même taille $s$ donnent un risque total de $s\sqrt{n}$, et non $n\,s$.
:::

:::demonstration de=prop-racine
Les variances s'ajoutent : $n\,s^2$. La racine carrée donne $s\sqrt{n}$.
:::

:::point id=P4 type=nombre reponse="50" unite=€
Tu veux risquer 10 € par an sur une action de volatilité 20 %. Quel montant faut-il y mettre, en € ?
:::

## Comme un quant {#S6}

:::exemple titre="La loi fondamentale"
Un signal a une corrélation de 0,03 avec les résultats. Il donne 1 600 paris indépendants par an. Quel ratio gain sur risque espérer ?

--- solution ---

$0{,}03 \times \sqrt{1\,600} = 1{,}2$, avant les coûts. Le mot important est « indépendants » : 1 600 paris qui dépendent d'un même facteur n'en font qu'un.
:::

## Récapitulatif {#S7}

:::resume
- Un score se compare aux autres scores du jour.
- La nette mesure la direction, la brute la taille.
- Un facteur se retire par projection.
- Montant : risque voulu divisé par volatilité.
- Toute retouche oblige à recontrôler la neutralité.
:::

:::references
- [avellaneda-lee-2010] couvre : des portefeuilles neutres au marché construits à partir de résidus ; notice et résumé lus, article non ouvert.
- [mit-18-s096] couvre : les modèles à facteurs et la construction de portefeuilles ; en anglais.
- [numpy-debutants] couvre : les produits de tableaux utilisés dans les programmes ; en anglais.
:::
