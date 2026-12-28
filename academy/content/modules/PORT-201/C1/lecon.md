## Il manque un nombre {#S1}

:::presentation
Un titre à $16$ % de volatilité, un autre à $24$ %. Moitié-moitié, l'ensemble en a parfois $20$ %, parfois $4$ %, et ici $12$ %. Les deux fiches ne suffisent pas : il manque un nombre, qui n'est écrit sur aucune des deux. Ce chapitre t'apprend à le calculer, puis à t'en servir pour deux titres, trois titres, et autant qu'on veut.
:::

:::objectifs
- Calculer le rendement d'un portefeuille à partir de ses poids.
- Calculer une covariance sur quelques années possibles, puis une corrélation.
- Calculer la volatilité d'un mélange de deux titres, et repérer une réponse impossible.
- Développer une covariance comme un produit.
- Ranger variances et covariances dans une matrice $\Sigma$, puis calculer $\sigma_p^2 = w^\top\Sigma w$.
:::

Le portefeuille est celui d'une pilote à la retraite. **Altavol** est une compagnie aérienne, **Brumor** un producteur de pétrole, **Cabas** une chaîne de supermarchés. Tout est fictif. On raisonne sur un an, sans frais ni impôts. La **volatilité** (*volatility*) est l'écart-type du rendement.

:::definition id=def-poids titre="Poids et rendement du portefeuille"
Le **poids** (*weight*) $w_i$ d'un titre est la somme placée sur lui, divisée par le total. Les poids font $1$ à eux tous. Rendement du portefeuille : $R_p = w_1R_1 + w_2R_2$. En moyenne : $E(R_p) = w_1E(R_1) + w_2E(R_2)$.
:::

L'égalité est exacte, parce qu'on additionne des euros gagnés la même année. Un titre à $+100$ % et un titre à $-50$ %, moitié-moitié, font $+25$ %. Le **même** titre qui double puis perd la moitié fait $0$ % : dans le temps, on multiplie.

Trois années possibles, en % :

| L'année | Probabilité | Altavol | Brumor | Moitié-moitié |
|---|---|---|---|---|
| le pétrole flambe | $0{,}25$ | $-8$ | $+50$ | $+21$ |
| le pétrole est stable | $0{,}5$ | $+24$ | $+2$ | $+13$ |
| récession | $0{,}25$ | $-8$ | $-14$ | $-11$ |
| espérance | | $8$ | $10$ | $9$ |
| volatilité | | $16$ | $24$ | $12$ |

L'espérance du mélange est la moyenne des deux. Sa volatilité ne l'est pas.

## Mesurer deux mouvements ensemble {#S2}

:::definition id=def-covariance titre="La covariance"
Pour chaque année, on multiplie les deux **écarts à la moyenne**. La covariance est la moyenne de ces produits : $\mathrm{Cov}(X, Y) = E\big((X - E(X))(Y - E(Y))\big)$. Positive : les deux titres vont plutôt ensemble. Négative : ils s'opposent. Avec lui-même, un titre donne sa variance.
:::

On note $\sigma_{12}$ la covariance des titres $1$ et $2$. Autre écriture, souvent plus rapide : $\mathrm{Cov}(X, Y) = E(XY) - E(X)E(Y)$.

:::exemple titre="La covariance d'Altavol et de Brumor"
Calcule-la avec le tableau des trois années.

--- solution ---

1. Écarts d'Altavol à $8$ : $-16$, $+16$, $-16$. Écarts de Brumor à $10$ : $+40$, $-8$, $-24$.
2. Produits : $-640$, $-128$, $+384$.
3. Moyenne : $0{,}25 \times (-640) + 0{,}5 \times (-128) + 0{,}25 \times 384 = -128$ points$^2$.
4. Un point vaut $0{,}01$, un point$^2$ vaut $0{,}0001$. En décimal : $-128 / 10\,000 = -0{,}0128$.
:::

En récession, les deux titres baissent ensemble, et la covariance est pourtant négative. Une année ne fait pas la loi : les deux autres pèsent davantage.

:::definition id=def-correlation titre="La corrélation"
Une covariance dépend de l'agitation des titres. On la rapporte à son maximum : $\rho_{12} = \dfrac{\sigma_{12}}{\sigma_1\sigma_2}$. Ce nombre reste entre $-1$ et $1$. À $1$, les écarts sont proportionnels et de même signe ; à $-1$, de signes contraires.
:::

Ici : $\rho = -0{,}0128 / (0{,}16 \times 0{,}24) = -\frac{1}{3}$. Une opposition réelle, mais molle. Dans l'autre sens, $\sigma_{12} = \rho_{12}\,\sigma_1\sigma_2$.

:::attention
La corrélation compare des écarts, pas des niveaux : deux titres corrélés à $1$ peuvent l'un gagner et l'autre perdre chaque année. Et une corrélation nulle ne prouve pas l'absence de lien : si $X$ vaut $-1$, $0$ ou $1$ à chances égales, $X$ et $X^2$ ont une corrélation nulle.
:::

:::point id=P1 type=nombre reponse="-0.003" tolerance="0.00005"
Exemple fictif. Deux années aussi probables l'une que l'autre. Première : un titre fait $+16$ %, l'autre $-1$ %. Seconde : $-4$ % et $+5$ %. Quelle est leur covariance, en nombre décimal ?
:::

## Le risque du mélange {#S3}

:::propriete id=prop-variance-deux titre="La variance de deux titres"
$\sigma_p^2 = w_1^2\sigma_1^2 + w_2^2\sigma_2^2 + 2w_1w_2\sigma_{12}$. Trois morceaux : un par titre, un pour le couple. Le troisième porte tout ce que les fiches ne disent pas. S'il est négatif, il reprend du risque.
:::

:::exemple titre="La pilote passe à 75 / 25"
Trois quarts sur Altavol, un quart sur Brumor. Quelle volatilité ?

--- solution ---

1. Altavol : $0{,}75^2 \times 0{,}0256 = 0{,}0144$.
2. Brumor : $0{,}25^2 \times 0{,}0576 = 0{,}0036$.
3. Le couple : $2 \times 0{,}75 \times 0{,}25 \times (-0{,}0128) = -0{,}0048$.
4. Total : $0{,}0132$. Racine : $\sigma_p \approx 11{,}5$ %.
:::

Avec des poids positifs et $\rho = 1$, la variance est le carré d'une somme, et $\sigma_p = w_1\sigma_1 + w_2\sigma_2$ : la moyenne des volatilités est le **pire** cas. Dès que $\rho < 1$, le mélange fait mieux que cette moyenne : c'est la **diversification**.

Ajouter un titre plus agité peut calmer l'ensemble, mais pas toujours. Moitié-moitié, avec $16$ % et $24$ %, il faut $\rho < 0{,}25$ pour passer sous $16$ %.

:::attention
Trois erreurs reviennent sans cesse. Prendre la moyenne des volatilités. Oublier le morceau du couple, ou ne le compter qu'une fois. Mélanger $16^2 = 256$ points$^2$ et $-0{,}0128$ dans la même addition.
:::

:::point id=P2 type=nombre reponse="13" tolerance="0.05" unite="%"
Exemple fictif. Moitié sur un titre à $30$ % de volatilité, moitié sur un titre à $14$ %, corrélation $-0{,}5$. Quelle est la volatilité de l'ensemble, en % ?
:::

D'où vient la formule ? D'une règle de calcul qui servira dans tout le module.

:::propriete id=prop-bilineaire titre="Une covariance se développe comme un produit"
Pour tous nombres $a$ et $b$ : $\mathrm{Cov}(aX + bY, Z) = a\,\mathrm{Cov}(X, Z) + b\,\mathrm{Cov}(Y, Z)$. De même à droite, puisque $\mathrm{Cov}(X, Y) = \mathrm{Cov}(Y, X)$.
:::

:::demonstration de=prop-bilineaire
**Idée.** L'espérance est linéaire, et la covariance n'est faite que d'espérances.

1. $\mathrm{Cov}(aX + bY, Z) = E\big((aX + bY)Z\big) - E(aX + bY)E(Z)$.
2. Par linéarité : $aE(XZ) + bE(YZ) - aE(X)E(Z) - bE(Y)E(Z)$.
3. On regroupe les termes en $a$, puis ceux en $b$ : $a\,\mathrm{Cov}(X, Z) + b\,\mathrm{Cov}(Y, Z)$.
:::

Deux conséquences. $\mathrm{Cov}(2X, 3Y) = 6\,\mathrm{Cov}(X, Y)$ : les coefficients sortent en se multipliant. Et $V(X - Y) = V(X) + V(Y) - 2\,\mathrm{Cov}(X, Y)$ : vendre un titre n'efface pas sa variance, seul le terme du couple change de signe.

:::point id=P3 type=nombre reponse="0.009" tolerance="0.00005"
$\mathrm{Cov}(X, Z) = 0{,}006$ et $\mathrm{Cov}(Y, Z) = 0{,}001$. Que vaut $\mathrm{Cov}(2X - 3Y, Z)$ ?
:::

## Trois titres, un tableau {#S4}

Avec trois titres, il y a trois couples. Avec cent titres, $4\,950$. On range tout dans un tableau.

:::definition id=def-sigma titre="La matrice de covariance"
$\Sigma$ (sigma majuscule) est le tableau des covariances : ligne $i$, colonne $j$, la case $\sigma_{ij}$. Sur la diagonale, les variances. Ailleurs, $\sigma_{ij} = \rho_{ij}\,\sigma_i\sigma_j$. Il est symétrique. Avec la colonne des poids $w$ : $\sigma_p^2 = w^\top\Sigma w$.
:::

Dans le module sur les matrices, cette colonne s'appelait $W$, les poids s'appelaient des « parts », et $\Sigma$ était donné. Ici, tu le construis.

:::propriete id=prop-sigma titre="La variance d'un portefeuille de n titres"
$\sigma_p^2 = \displaystyle\sum_{i}\sum_{j} w_iw_j\sigma_{ij} = w^\top\Sigma w$. De plus, la case $i$ de $\Sigma w$ est la covariance du titre $i$ avec **tout le portefeuille**.
:::

:::demonstration de=prop-sigma
**Idée.** Une variance est une covariance avec soi-même, et une covariance se développe.

1. $\sigma_p^2 = \mathrm{Cov}(R_p, R_p)$, avec $R_p = w_1R_1 + \dots + w_nR_n$.
2. On développe à gauche : $\sigma_p^2 = w_1\mathrm{Cov}(R_1, R_p) + \dots + w_n\mathrm{Cov}(R_n, R_p)$.
3. On développe chaque terme à droite : $\mathrm{Cov}(R_i, R_p) = \sigma_{i1}w_1 + \dots + \sigma_{in}w_n$. C'est la ligne $i$ de $\Sigma$ fois la colonne $w$.
4. Ces nombres forment donc la colonne $\Sigma w$. La somme de l'étape $2$ est la ligne $w^\top$ fois cette colonne.
5. En écrivant tout : une somme de $w_iw_j\sigma_{ij}$ sur toutes les cases. Pour deux titres, $\sigma_{12} = \sigma_{21}$ donne le facteur $2$.
:::

:::exemple titre="La pilote ajoute des supermarchés"
Volatilités $16$, $24$ et $10$ %. Corrélations : $-\frac{1}{3}$ (Altavol, Brumor), $0{,}3$ (Altavol, Cabas), $-0{,}1$ (Brumor, Cabas). Poids $0{,}4$, $0{,}4$, $0{,}2$. Quelle volatilité ?

--- solution ---

1. $\Sigma = \begin{pmatrix} 0{,}0256 & -0{,}0128 & 0{,}0048 \\ -0{,}0128 & 0{,}0576 & -0{,}0024 \\ 0{,}0048 & -0{,}0024 & 0{,}01 \end{pmatrix}$.
2. $\Sigma w = \begin{pmatrix} 0{,}00608 \\ 0{,}01744 \\ 0{,}00296 \end{pmatrix}$.
3. $w^\top\Sigma w = 0{,}4 \times 0{,}00608 + 0{,}4 \times 0{,}01744 + 0{,}2 \times 0{,}00296 = 0{,}01$.
4. $\sigma_p = 10$ %, alors que la moyenne des trois volatilités vaut $18$ %.
:::

Garde cinq décimales dans $\Sigma w$. Une case négative signale un titre qui va, en moyenne, **contre** le portefeuille : en remettre un peu le calme, même si ce titre est agité.

:::point id=P4 type=nombre reponse="0.022" tolerance="0.00005"
Exemple fictif. $\Sigma = \begin{pmatrix} 0{,}04 & -0{,}02 \\ -0{,}02 & 0{,}09 \end{pmatrix}$ et $w = \begin{pmatrix} 0{,}7 \\ 0{,}3 \end{pmatrix}$. Que vaut la première case de $\Sigma w$ ?
:::

:::methode
Trois contrôles avant de croire une matrice $\Sigma$ : aucune variance négative, un tableau symétrique, et chaque covariance plus petite en taille que $\sigma_i\sigma_j$. Pour trois titres ou plus, ces contrôles ne suffisent pas toujours : si $w^\top\Sigma w$ sort négatif pour certains poids, le tableau est faux.
:::

:::finance sans_donnees="limites du modèle, sur l'exemple fictif du chapitre"
Que vaut le $12$ % de la pilote ? Il repose sur quatre hypothèses.

- **Une seule période.** On regarde un an, d'un bloc.
- **Des poids fixés au départ.** L'année où le pétrole flambe, Brumor passe de $50$ à $62$ % du total. Il faut alors recalculer.
- **Une loi connue.** En vrai, on estime $\Sigma$ sur le passé, et les corrélations montent souvent quand les marchés chutent ensemble.
- **Un risque réduit à l'écart-type.** $+12$ points de surprise comptent autant que $-12$.

La volatilité est donc une taille d'écart typique, pas une perte maximale.
:::

## Comme en entretien {#S5}

:::exemple titre="Retrouver la corrélation cachée"
Un gérant tient moitié-moitié deux titres à $20$ % de volatilité (exemple fictif). Son fonds affiche $10$ %. Quelle corrélation cela suppose-t-il ?

--- solution ---

1. **Comment y penser.** Deux morceaux sont connus, le couple est ce qui manque.
2. En points$^2$ : $10^2 + 10^2 + 2 \times 10 \times 10 \times \rho = 200 + 200\rho$.
3. Mesuré : $100$. Donc $200\rho = -100$ et $\rho = -0{,}5$.
4. **À voix haute.** « Il faut deux titres qui s'opposent nettement. J'aimerais savoir si cette corrélation tient depuis longtemps. »
:::

:::exemple titre="Une petite dose d'un titre agité"
Un portefeuille à $14$ % de volatilité reçoit une toute petite dose $h$ d'un titre à $28$ % (exemple fictif). Quand le risque baisse-t-il ?

--- solution ---

1. **Comment y penser.** Si $h$ est petit, $h^2$ est négligeable.
2. $(1 - h)^2\sigma_p^2 + 2h(1 - h)\rho\,\sigma_p\sigma + h^2\sigma^2 \approx \sigma_p^2 - 2h\,\sigma_p(\sigma_p - \rho\,\sigma)$.
3. Le risque baisse si $\rho\,\sigma < \sigma_p$, donc si $\rho < 14/28 = 0{,}5$.
4. **À voix haute.** « Je ne regarde pas la volatilité du titre seule, mais sa volatilité fois sa corrélation avec ce que j'ai déjà. »
:::

:::resume
- $R_p = w_1R_1 + w_2R_2$ : on fait la moyenne des rendements, jamais celle des volatilités.
- Covariance : moyenne des produits des écarts. $1$ point$^2 = 0{,}0001$.
- Corrélation : $\rho_{12} = \sigma_{12} / (\sigma_1\sigma_2)$, entre $-1$ et $1$.
- Deux titres : $\sigma_p^2 = w_1^2\sigma_1^2 + w_2^2\sigma_2^2 + 2w_1w_2\sigma_{12}$.
- $n$ titres : $\sigma_p^2 = w^\top\Sigma w$. La case $i$ de $\Sigma w$ est $\mathrm{Cov}(R_i, R_p)$.
- Poids fixés, une période, loi supposée connue : hors de là, on recalcule.
:::

:::references
- [bkm-investments] couvre : le rendement et le risque d'un portefeuille, la covariance et la corrélation.
- [mit-15-401] couvre : le risque et le rendement, avec le début de la théorie du portefeuille (cours en anglais).
:::
