## L'argent d'un côté, le risque de l'autre {#S1}

:::presentation
Un portefeuille dépasse sa limite de risque. Que faut-il vendre ? Pour répondre, il faut savoir d'où vient le risque : de quelle ligne, et de quelle cause commune. Ce chapitre partage la VaR en morceaux qui s'additionnent exactement, puis s'en sert pour décider.
:::

:::objectifs
- Calculer la contribution de chaque ligne au risque total.
- Distinguer VaR marginale, contribution et VaR incrémentale.
- Séparer le risque d'un facteur commun et le risque propre.
- Réduire un risque en vendant le moins possible.
:::

Les fonds, les lignes et les montants de ce chapitre sont inventés.

## Partager le risque {#S2}

:::definition id=def-contribution titre="Contribution au risque"
Pour deux lignes de volatilités $a$ et $b$ en euros, de corrélation $\rho$, la volatilité totale vaut $\sigma = \sqrt{a^2 + b^2 + 2\rho ab}$. La contribution de la première est

$$\frac{a^2 + \rho ab}{\sigma}$$

Pour la VaR d'une loi normale, on multiplie par 1,645 (à 95 %) ou 2,326 (à 99 %).
:::

:::propriete id=prop-somme titre="Un partage exact"
La somme des contributions est égale à la volatilité totale.
:::

:::demonstration de=prop-somme
On additionne les deux termes : $a^2 + \rho ab + b^2 + \rho ab = \sigma^2$. Divisé par $\sigma$, cela donne $\sigma$.

Plus généralement, doubler toutes les positions $w_i$ double le risque : la fonction est homogène de degré 1. La formule d'Euler donne alors $\sigma = \sum_i w_i \frac{\partial \sigma}{\partial w_i}$, et chaque terme est une contribution.
:::

:::point id=P1 type=nombre reponse="1.8" unite="k€"
Deux lignes indépendantes ont des volatilités de 3 et 4 k€. L'ensemble a une volatilité de 5 k€. Quelle est la contribution de la première, en k€ ?
:::

## Un euro de plus, une ligne de moins {#S3}

:::definition id=def-marginale titre="VaR marginale et VaR incrémentale"
- La **VaR marginale** est la hausse de la VaR pour un petit achat : une dérivée. Pour des pertes normales, elle vaut $1{,}645 \times \rho \times p$ par euro, à 95 %, où $p$ est la volatilité de l'action et $\rho$ sa corrélation avec le fonds.
- La **VaR incrémentale** est la VaR avec la ligne, moins la VaR sans elle.
- La **contribution** est la VaR marginale, multipliée par la taille de la ligne.
:::

:::attention
La VaR marginale décrit un petit changement. Pour une grosse position, on recalcule la VaR entière.
:::

:::point id=P2 type=nombre reponse="6" unite="k€"
La VaR d'un fonds vaut 40 k€. Sans une ligne, elle vaudrait 34 k€. Quelle est la VaR incrémentale de cette ligne, en k€ ?
:::

## Les facteurs {#S4}

:::definition id=def-facteur titre="Facteur et risque propre"
Un **facteur** est une cause commune à beaucoup d'actifs : le marché, les taux, un secteur. Le **risque propre** ne touche qu'une entreprise. Pour un fonds de bêta $\beta$, avec une volatilité de marché $\sigma_m$ et un risque propre $\sigma_p$ indépendant :

$$\sigma^2 = \beta^2 \sigma_m^2 + \sigma_p^2$$
:::

Le risque propre diminue quand on possède beaucoup d'actions. Celui d'un facteur reste, tant que toutes les actions y sont sensibles.

:::exemple titre="Un fonds défensif"
Un fonds a un bêta de 0,6. La volatilité du marché est de 15 %, le risque propre de 12 %. Quelle part de la variance vient du marché ?

--- solution ---

Le marché apporte $0{,}6 \times 15 = 9$ %. La variance totale vaut $81 + 144 = 225$, donc la volatilité 15 %. La part du marché vaut $81 \div 225 = 36$ %.
:::

:::point id=P3 type=nombre reponse="16" unite="%"
Un fonds a un bêta de 0,8. La volatilité du marché est de 20 %. Quelle volatilité doit-il au marché, en % ?
:::

## Réduire au bon endroit {#S5}

Réduire une ligne de $x$ % baisse la VaR d'environ $x$ % de sa contribution. On compare ensuite ce que chaque ligne rapporte par euro de risque, et on réduit en priorité celles qui rapportent le moins.

:::attention
Une ligne de contribution négative protège le fonds. La vendre augmente le risque.
:::

:::point id=P4 type=nombre reponse="3" unite="k€"
Une ligne contribue pour 30 k€ à la VaR. Tu la réduis de 10 %. De combien de k€ la VaR baisse-t-elle, environ ?
:::

## Comme un quant {#S6}

:::methode titre="Trouver d'où vient le risque"
1. Traduis chaque ligne en euros de volatilité.
2. Calcule les contributions, et vérifie que leur somme donne le total.
3. Regroupe les lignes par facteur : marché, taux, secteur.
4. Compare le gain attendu à la contribution.
5. Recommence avec des corrélations de crise.
:::

**Ton tour.** Prends trois lignes que tu connais. Classe-les selon l'argent placé, puis selon leur contribution au risque. L'ordre est-il le même ?

## Récapitulatif {#S7}

:::resume
- Part de l'argent et part du risque : deux choses.
- Contributions : elles s'additionnent exactement.
- Marginale : un petit achat. Incrémentale : toute la ligne.
- Facteur : une cause commune.
- Réduire là où le gain par euro de risque est le plus faible.
:::

:::references
- [mit-18-s096] couvre : les modèles à facteurs et le risque d'un portefeuille ; en anglais.
- [hull-options] couvre : la VaR marginale, incrémentale et les contributions ; ouvrage non vérifié en ligne.
:::
