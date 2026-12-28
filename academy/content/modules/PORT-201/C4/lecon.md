## Le duel {#S1}

:::presentation
Deux fonds veulent l'argent d'une mutuelle de marins-pêcheurs. L'un rapporte plus, l'autre s'agite moins. Tant qu'on les compare tels quels, impossible de trancher. Ajoute un simple compte rémunéré, et tout devient mesurable : un seul nombre désigne le meilleur fonds. Puis un mélange des deux bat le gagnant. Ce chapitre raconte ce duel, et la règle qui en sort.
:::

:::objectifs
- Mélanger un fonds risqué avec un placement sans risque, et prévoir rendement et volatilité.
- Calculer un ratio de Sharpe et dire ce qu'il ne montre pas.
- Mesurer ce que l'emprunt ajoute au gain, et à la perte.
- Trouver le portefeuille tangent de deux fonds, et prouver que c'est le meilleur.
- Répartir un capital entre ce portefeuille et le compte.
:::

Partout, impôts et frais sont ignorés, et les nombres des fonds sont inventés. Ce sont des prévisions, pas des promesses.

:::definition id=def-sans-risque titre="L'actif sans risque"
Un **actif sans risque** (*risk-free asset*) est un placement dont le rendement est connu d'avance, pour une durée et une monnaie données. Ce rendement est le **taux sans risque**, noté $r_f$. Sa **volatilité** (*volatility*) est nulle, et sa covariance avec n'importe quel titre aussi.

L'exemple habituel est un prêt court à un État jugé très solide, gardé jusqu'au remboursement. « Sans risque » ne dit rien des prix des magasins : l'inflation peut manger ce rendement.
:::

:::propriete id=prop-droite titre="Doser le risque"
On place une part $y \geq 0$ de son capital dans un portefeuille risqué, de rendement $R_A$ et de volatilité $\sigma_A$. Le reste, $1 - y$, va au taux sans risque. Alors :

- $E(R) = r_f + y\,(E(R_A) - r_f)$ ;
- $\sigma = y\,\sigma_A$.
:::

:::demonstration de=prop-droite
Le rendement de l'ensemble est $R = y\,R_A + (1 - y)\,r_f$. Le terme $(1 - y)\,r_f$ est une constante $b$ : il ne dépend pas du hasard.

1. Moyenne : $E(R) = y\,E(R_A) + (1 - y)\,r_f = r_f + y\,(E(R_A) - r_f)$.
2. Variance : $V(y\,R_A + b) = y^2\,V(R_A)$, donc $\sigma = y\,\sigma_A$ puisque $y \geq 0$.

Le rendement et la volatilité suivent tous deux $y$ en ligne droite. Rien ne se courbe.
:::

:::exemple titre="Un quart dans le fonds"
Exemple fictif. Un fonds a un rendement espéré de $11$ % et une volatilité de $24$ %. On y place $25$ % de son capital, le reste à $3$ %. Que peut-on attendre de l'ensemble ?

--- solution ---

1. Rendement espéré : $3 + 0{,}25 \times (11 - 3) = 5$ %.
2. Volatilité : $0{,}25 \times 24 = 6$ %. Le compte ne l'augmente pas : il ne bouge pas.
:::

:::point id=P1 type=nombre reponse="6.3" unite="%"
Exemple fictif. Une association place $35$ % de son capital dans un fonds dont la volatilité est de $18$ %. Le reste va sur un compte à $3$ %. Quelle est la volatilité de l'ensemble, en % ?
:::

## Une droite, une pente {#S2}

:::definition id=def-sharpe titre="Le ratio de Sharpe"
Le **rendement excédentaire** d'un portefeuille est son rendement espéré moins le taux sans risque. Le **ratio de Sharpe** compte ces points gagnés par point de volatilité :

$$S = \frac{E(R_A) - r_f}{\sigma_A}$$

C'est la pente de la droite qui part du taux sans risque et passe par le point du portefeuille.
:::

:::propriete id=prop-pente titre="À chaque risque, son rendement"
En mélangeant un portefeuille $A$ et le taux sans risque, on obtient tous les couples $(\sigma ; E)$ de la droite $E = r_f + S_A\,\sigma$.
:::

:::demonstration de=prop-pente
De $\sigma = y\,\sigma_A$, on tire $y = \dfrac{\sigma}{\sigma_A}$. On reporte dans $E = r_f + y\,(E(R_A) - r_f)$ :

$$E = r_f + \frac{E(R_A) - r_f}{\sigma_A}\,\sigma = r_f + S_A\,\sigma$$
:::

À volatilité égale, c'est donc la plus grande pente qui rapporte le plus, et non le plus grand rendement.

:::point id=P2 type=nombre reponse="0.4"
Exemple fictif. Un fonds a un rendement espéré de $7{,}8$ % et une volatilité de $14$ %. Le taux sans risque est de $2{,}2$ %. Quel est son ratio de Sharpe, en nombre décimal ?
:::

:::definition id=def-levier titre="L'effet de levier"
Placer une part $y > 1$, c'est **emprunter** $y - 1$ fois son capital pour investir davantage : l'**effet de levier** (*leverage*). Les mêmes formules restent vraies si l'on emprunte au taux $r_f$. Si l'emprunt coûte $r_e > r_f$, la partie de la droite au-delà de $y = 1$ devient moins raide : $E = r_e + y\,(E(R_A) - r_e)$.
:::

:::exemple titre="Emprunter plus cher qu'on ne prête"
Exemple fictif. Un fonds rapporte $8$ % en moyenne, pour $12$ % de volatilité. On prête à $3$ %, on emprunte à $5$ %. Quel rendement espérer avec $18$ % de volatilité ?

--- solution ---

1. $y = 18 / 12 = 1{,}5$ : on emprunte la moitié de son capital.
2. Rendement espéré : $1{,}5 \times 8 - 0{,}5 \times 5 = 9{,}5$ %.
3. Avec un emprunt à $3$ %, on aurait eu $1{,}5 \times 8 - 0{,}5 \times 3 = 10{,}5$ %.
:::

:::attention
L'emprunt agrandit aussi les pertes, et les intérêts se paient toujours. Avec $y = 1{,}5$ et un emprunt à $5$ %, une baisse de $20$ % du fonds fait perdre $1{,}5 \times 20 + 0{,}5 \times 5 = 32{,}5$ % du capital.
:::

:::point id=P3 type=nombre reponse="9" unite="%"
Exemple fictif. Une société possède $12$ M€ et en emprunte $6$ à $3$ %. Elle place les $18$ M€ dans un fonds dont le rendement espéré est de $7$ %. Quel rendement espère-t-elle sur ses $12$ M€, en % ?
:::

## La droite la plus raide {#S3}

:::definition id=def-tangent titre="Le portefeuille tangent"
Parmi tous les mélanges de titres risqués, le **portefeuille tangent** (*tangency portfolio*), noté $T$, est celui dont le ratio de Sharpe est le plus grand. Sa droite touche la **frontière efficiente** (*efficient frontier*), la courbe des meilleurs mélanges, sans la couper.
:::

:::propriete id=prop-domine titre="Le meilleur à tout risque"
Avec un taux sans risque commun au prêt et à l'emprunt, la droite de $T$ donne, à chaque volatilité, le plus grand rendement espéré possible.
:::

:::demonstration de=prop-domine
Prends deux mélanges, de pentes $S < S_T$. Leurs droites partent du même point $(0 ; r_f)$. À la volatilité $\sigma > 0$, l'écart de rendement est $(S_T - S)\,\sigma$ : il est positif, et il grandit avec $\sigma$. Les deux droites ne se recroisent donc pas. Celle de $T$ est au-dessus de toutes les autres, à tout risque.
:::

:::exemple titre="Le perdant améliore le gagnant"
Exemple fictif, taux sans risque de $2$ %. Fonds $A$ : $6$ % espérés, volatilité $10$ %. Fonds $B$ : $5$ % espérés, volatilité $12$ %. Leurs rendements sont sans lien. Que vaut un mélange $60$ % de $A$, $40$ % de $B$ ?

--- solution ---

1. Seuls : $S_A = 4 / 10 = 0{,}40$ et $S_B = 3 / 12 = 0{,}25$.
2. Excédent du mélange : $0{,}6 \times 4 + 0{,}4 \times 3 = 3{,}6$ points.
3. Volatilité : $\sqrt{6^2 + 4{,}8^2} = \sqrt{59{,}04} \approx 7{,}68$ %.
4. Pente : $3{,}6 / 7{,}68 \approx 0{,}47$. Mieux que $A$ seul, grâce à la diversification.
:::

:::attention
Le portefeuille tangent n'est pas le mélange le moins risqué. Le moins risqué ne regarde que les volatilités et les corrélations. Le tangent regarde aussi ce que chaque risque rapporte.
:::

:::point id=P4 type=nombre reponse="0.47" tolerance="0.005"
Exemple fictif. Deux fonds sans lien ont des rendements excédentaires de $4$ % et $5$ %, et des volatilités de $12$ % et $15$ %. Quel est le ratio de Sharpe du mélange moitié-moitié, arrondi au centième ?
:::

## La preuve par la goutte {#S4}

:::propriete id=prop-test titre="Le test du tangent"
Un portefeuille est tangent si et seulement si le rapport

$$\frac{E(R_i) - r_f}{\mathrm{Cov}(R_i, R_T)}$$

est le même pour chacun de ses titres. On a alors, pour chaque titre $i$ :

$$E(R_i) - r_f = \frac{\mathrm{Cov}(R_i, R_T)}{\sigma_T^2}\,(E(R_T) - r_f)$$

(Poids libres, prêt et emprunt au même taux, et $E(R_T) > r_f$.)
:::

:::demonstration de=prop-test
**Si $T$ est tangent.** On ajoute à $T$ une petite dose $h$ du titre $i$, payée en empruntant au taux $r_f$.

1. Le rendement excédentaire bouge de $h\,(E(R_i) - r_f)$.
2. La variance bouge de $2h\,\mathrm{Cov}(R_i, R_T) + h^2\sigma_i^2$. Pour $h$ très petit, le terme en $h^2$ ne compte presque plus, et la volatilité bouge d'environ $h\,\dfrac{\mathrm{Cov}(R_i, R_T)}{\sigma_T}$.
3. Compare le gain $h\,(E(R_i) - r_f)$ au prix demandé par la droite de $T$ : $S_T \times h\,\dfrac{\mathrm{Cov}(R_i, R_T)}{\sigma_T}$. Si l'un dépassait l'autre, une petite dose du bon signe ($h > 0$ pour acheter, $h < 0$ pour vendre) mettrait le portefeuille au-dessus de la droite de $T$. Impossible : $T$ a la plus grande pente.
4. Donc $E(R_i) - r_f = S_T\,\dfrac{\mathrm{Cov}(R_i, R_T)}{\sigma_T}$. Comme $S_T = \dfrac{E(R_T) - r_f}{\sigma_T}$, on obtient l'égalité annoncée.

**Dans l'autre sens.** Suppose que chaque titre vérifie $E(R_i) - r_f = k\,\mathrm{Cov}(R_i, R_P)$, avec $k > 0$. En additionnant avec les poids d'un portefeuille quelconque $Q$, on a $E(R_Q) - r_f = k\,\mathrm{Cov}(R_Q, R_P)$. Une covariance vaut au plus le produit des volatilités, donc $S_Q \leq k\,\sigma_P$. Avec $Q = P$, il y a égalité : $S_P = k\,\sigma_P$. Aucun portefeuille ne fait mieux que $P$.
:::

:::definition id=def-methode titre="Calculer le tangent"
On note $\Sigma$ le tableau des variances et covariances. Pour trouver $T$ :

1. résoudre $\Sigma z = $ colonne des rendements excédentaires ;
2. diviser chaque $z_i$ par la somme des $z_i$ (si elle est positive).

Les nombres obtenus sont les poids du tangent.
:::

Pourquoi cela marche : $\Sigma w$ contient les covariances de chaque titre avec le portefeuille. Le test demande qu'elles soient proportionnelles aux excédents. On impose l'égalité, puis on ramène la somme des poids à $1$.

:::exemple titre="Le tangent par le pivot"
Exemple fictif. Deux fonds : volatilités $10$ % et $20$ %, corrélation $-0{,}25$, excédents $3{,}5$ % et $2$ %. En points : variances $100$ et $400$, covariance $-50$. Quel est le tangent ?

--- solution ---

1. Système : $100z_1 - 50z_2 = 3{,}5$ et $-50z_1 + 400z_2 = 2$.
2. On double la seconde ligne et on l'ajoute à la première : $750z_2 = 7{,}5$, donc $z_2 = 0{,}01$, puis $z_1 = 0{,}04$.
3. On divise par $0{,}05$ : $80$ % et $20$ %.
4. Test, en points : covariances avec le mélange $0{,}8 \times 100 - 0{,}2 \times 50 = 70$ et $-0{,}8 \times 50 + 0{,}2 \times 400 = 40$. Rapports : $3{,}5 / 70 = 2 / 40 = 0{,}05$.
:::

:::point id=P5 type=nombre reponse="9" unite="%"
Exemple fictif. Un portefeuille de deux fonds est tangent. Le premier a un rendement excédentaire de $4$ % et une covariance de $0{,}008$ avec le portefeuille. La covariance du second est de $0{,}018$. Quel est le rendement excédentaire du second, en % ?
:::

## Tout le monde, le même panier {#S5}

:::propriete id=prop-separation titre="Deux fonds suffisent"
Avec les mêmes prévisions et un taux sans risque commun, chaque investisseur choisit le même panier risqué, $T$. Son goût du risque ne règle que la part $y$ placée dans ce panier. C'est la **séparation** en deux fonds (*two-fund separation*).
:::

:::demonstration de=prop-separation
La droite de $T$ est au-dessus des autres à **toutes** les volatilités. Quelle que soit celle que l'on accepte, on prend donc $T$, puis $y = \dfrac{\sigma}{\sigma_T}$. Seul $y$ dépend de la personne.
:::

:::definition id=def-cml titre="La droite de marché des capitaux"
La droite $E = r_f + S_T\,\sigma$ s'appelle la **droite de marché des capitaux** (*capital market line*). Avant $T$, on prête une partie de son argent. Après $T$, on emprunte.
:::

:::exemple titre="Deux épargnants, un seul panier"
Exemple fictif. Le tangent contient $60$ % d'un fonds et $40$ % d'un autre ; sa volatilité est de $8$ %. Léa place $50\,000$ € et accepte $2$ % de volatilité. Marc place la même somme et accepte $8$ %. Que détiennent-ils ?

--- solution ---

1. Léa : $y = 2 / 8 = 0{,}25$, soit $12\,500$ € dans le panier : $7\,500$ € et $5\,000$ €. Le reste, $37\,500$ €, au compte.
2. Marc : $y = 1$, soit $30\,000$ € et $20\,000$ €.
3. Chez les deux, le premier fonds pèse une fois et demie le second.
:::

:::finance faits="spy_var_2025_pct,spy_2025_vol_annualisee_pct"
Le fonds SPY suit cinq cents grandes sociétés américaines. En 2025, il a gagné $17{,}72$ % en dollars, avec une volatilité annualisée de $19{,}49$ %. En supposant un taux sans risque de $4$ %, son ratio de Sharpe sur l'année est $(17{,}72 - 4) / 19{,}49 \approx 0{,}70$. C'est le bulletin d'une année, calculé après coup. Il ne dit pas ce que vaudra la suivante.
:::

:::attention
Ce modèle suppose que l'on prête et emprunte au même taux, sans limite ; que l'on connaît les moyennes, les volatilités et les corrélations ; et que la volatilité dit tout du risque. Aucune de ces trois phrases n'est tout à fait vraie. La dernière est la plus dangereuse : un placement qui gagne un peu chaque mois et s'effondre une fois tous les dix ans affiche longtemps un ratio de Sharpe flatteur.
:::

:::point id=P6 type=nombre reponse="9000" unite="€"
Exemple fictif. Le tangent contient $70$ % d'un premier fonds et $30$ % d'un second ; sa volatilité est de $12$ %. Une épargnante place $90\,000$ € et accepte $4$ % de volatilité. Combien d'euros place-t-elle dans le second fonds ?
:::

## Comme en entretien {#S6}

Devant deux placements, trois réflexes dans l'ordre : retirer le taux sans risque, comparer à risque égal, demander ce que la mesure ne voit pas.

:::exemple titre="« Le mien a fait neuf pour cent »"
Exemple fictif. Un client compare deux fonds : $9$ % espérés pour $20$ % de volatilité, ou $6$ % pour $10$ %. Il prête et emprunte à $2$ %. Que lui répondre ?

--- solution ---

1. **Comment y penser.** On retire $2$ % : $7 / 20 = 0{,}35$ contre $4 / 10 = 0{,}40$. À $20$ % de volatilité, le second fonds, doublé par l'emprunt, donne $2 + 0{,}40 \times 20 = 10$ %.
2. **À voix haute.** « Neuf contre six, ce n'est pas une comparaison : les risques sont différents. Au même risque, le second laisse espérer dix pour cent, à condition de pouvoir emprunter à deux. »
:::

:::resume
- Mélanger avec un placement sans risque : le rendement excédentaire et la volatilité sont multipliés par la même part $y$. On se déplace sur une droite.
- Ratio de Sharpe : $S = \dfrac{E(R) - r_f}{\sigma}$, la pente de cette droite.
- $y > 1$ : on emprunte. Gains, pertes et volatilité grandissent ensemble.
- Portefeuille tangent : le mélange de pente maximale. Un fonds moins bon peut y avoir sa place, s'il suit mal les autres.
- Test : au tangent, chaque titre a le même rapport entre son excédent et sa covariance avec le portefeuille.
- Dans ce modèle, le goût du risque règle la part placée, pas le contenu du panier.
- Un ratio de Sharpe est une estimation. Il ignore les pertes rares.
:::

:::references
- [bkm-investments] couvre : l'actif sans risque, le ratio de Sharpe et le portefeuille optimal, en anglais.
- [mit-15-401] couvre : le lien entre risque et rendement et la théorie du portefeuille, en anglais.
:::
