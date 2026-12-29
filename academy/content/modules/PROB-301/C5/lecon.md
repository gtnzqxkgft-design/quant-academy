## Deux hasards liés {#S1}

:::presentation
Deux actions, une taille et celle d'un fils, un prix et l'annonce d'un analyste : deux hasards souvent liés. Quand ils forment un vecteur gaussien, tout tient dans deux espérances et une petite matrice. Ce chapitre apprend à les lire, à les combiner, et à prévoir l'un à partir de l'autre.
:::

:::objectifs
- Lire une matrice de covariance et vérifier qu'elle est possible.
- Trouver la loi d'une combinaison linéaire.
- Dire quand une covariance nulle prouve l'indépendance.
- Prévoir une composante à partir de l'autre, avec sa marge d'erreur.
- Fabriquer deux normales de corrélation choisie.
:::

:::definition id=def-sigma titre="Matrice de covariance"
La matrice de covariance de $(X, Y)$ est
$$\Sigma = \begin{pmatrix} \text{Var}(X) & \text{Cov}(X, Y) \\ \text{Cov}(X, Y) & \text{Var}(Y) \end{pmatrix}.$$
Elle est symétrique, et $|\text{Cov}(X, Y)| \le \sigma_X\sigma_Y$.
:::

## Le vecteur gaussien {#S2}

:::definition id=def-gaussien titre="Vecteur gaussien"
$(X, Y)$ est un vecteur gaussien si toute combinaison $aX + bY$ suit une loi normale (une constante compte comme une loi normale de variance nulle).
:::

:::propriete id=prop-suffit titre="Deux espérances et une matrice suffisent"
La loi d'un vecteur gaussien est connue dès qu'on donne ses espérances et sa matrice $\Sigma$.
:::

:::demonstration de=prop-suffit
La fonction génératrice commune est $E(e^{aX + bY})$. Comme $aX + bY$ est normale, elle vaut $e^{m + \frac{v}{2}}$, où $m = a\mu_X + b\mu_Y$ et où $v$ est la variance de $aX + bY$. Les deux ne dépendent que des espérances et de $\Sigma$. Une fonction génératrice détermine la loi (admis).
:::

En pratique, des combinaisons linéaires de normales indépendantes forment toujours un vecteur gaussien.

:::attention
« $X$ normale et $Y$ normale » ne suffit pas. On lance une pièce, et $Y$ vaut $X$ ou $-X$ : $Y$ est normale, mais $X + Y$ vaut $0$ une fois sur deux.
:::

:::point id=P1 type=nombre reponse="0.6"
Matrice $\begin{pmatrix} 25 & 6 \\ 6 & 4 \end{pmatrix}$. Quelle est la corrélation ?
:::

## Combiner {#S3}

:::propriete id=prop-affine titre="Combinaison linéaire"
Si $(X, Y)$ est gaussien, $pX + qY$ est normale, d'espérance $p\mu_X + q\mu_Y$ et de variance $p^2\,\text{Var}(X) + q^2\,\text{Var}(Y) + 2pq\,\text{Cov}(X, Y)$. En matrices, avec $w = (p, q)$ : $w^T\Sigma w$.
:::

Plus généralement, si $U = AV + b$ avec $V$ gaussien de matrice $\Sigma$, alors $U$ est gaussien, de matrice $A\Sigma A^T$.

:::exemple titre="Une combinaison avec un signe moins"
Espérances $3$ et $1$, matrice $\begin{pmatrix} 4 & 3 \\ 3 & 9 \end{pmatrix}$, et $Z = 2X - Y$.

--- solution ---

1. Espérance : $2 \times 3 - 1 = 5$.
2. Variance : $4 \times 4 + 9 - 4 \times 3 = 13$.
3. $Z$ suit la loi normale d'espérance $5$ et de variance $13$.
:::

:::point id=P2 type=nombre reponse="4"
Matrice $\begin{pmatrix} 5 & 2 \\ 2 & 3 \end{pmatrix}$. Quelle est la variance de $X - Y$ ?
:::

## Zéro covariance {#S4}

:::propriete id=prop-independance titre="Covariance nulle et indépendance"
Dans un vecteur gaussien, $X$ et $Y$ sont indépendantes si, et seulement si, leur covariance est nulle.
:::

:::demonstration de=prop-independance
Si la covariance est nulle, la variance de $aX + bY$ est $a^2\,\text{Var}(X) + b^2\,\text{Var}(Y)$. La fonction $E(e^{aX + bY})$ se coupe donc en un facteur en $a$ et un facteur en $b$ : c'est celle de deux variables indépendantes. L'autre sens est toujours vrai.
:::

:::exemple titre="La somme et l'écart"
$(X, Y)$ gaussien, deux variances de $4$, covariance $1$. $S = X + Y$ et $D = X - Y$.

--- solution ---

1. $\text{Var}(S) = 10$ et $\text{Var}(D) = 6$.
2. $\text{Cov}(S, D) = \text{Var}(X) - \text{Var}(Y) = 0$.
3. $(S, D)$ est gaussien, donc $S$ et $D$ sont indépendantes.
:::

:::point id=P3 type=nombre reponse="5"
$\text{Var}(X) = 9$ et $\text{Var}(Y) = 4$. Que vaut $\text{Cov}(X + Y, X - Y)$ ?
:::

## Prévoir {#S5}

:::propriete id=prop-conditionnelle titre="Loi de Y sachant X"
Si $(X, Y)$ est gaussien et $\sigma_X > 0$, alors, sachant $X = x$, $Y$ est normale, avec
$$E(Y \mid X = x) = \mu_Y + \rho\frac{\sigma_Y}{\sigma_X}(x - \mu_X) \quad \text{et un écart-type de} \quad \sigma_Y\sqrt{1 - \rho^2}.$$
:::

:::demonstration de=prop-conditionnelle
Posons $\beta = \rho\frac{\sigma_Y}{\sigma_X}$ et $R = Y - \beta X$. Alors $\text{Cov}(R, X) = \rho\sigma_X\sigma_Y - \beta\sigma_X^2 = 0$. Le couple $(R, X)$ est gaussien, donc $R$ est indépendante de $X$. Sachant $X = x$, $Y = \beta x + R$ : une normale d'espérance $\beta x + \mu_Y - \beta\mu_X$, et de variance $\text{Var}(R) = \sigma_Y^2 - \beta^2\sigma_X^2 = \sigma_Y^2(1 - \rho^2)$.
:::

La largeur ne dépend pas de $x$. Et la part de variance expliquée est $\rho^2$ : une corrélation de $0{,}5$ n'explique que $25$ %.

:::exemple titre="Le fils d'un père très grand (exemple fictif)"
Pères : $176 \pm 5$ cm. Fils : $177 \pm 5$ cm. Corrélation $0{,}6$. Un père mesure $186$ cm.

--- solution ---

1. Prévision : $177 + 0{,}6 \times 10 = 183$ cm.
2. Écart-type : $5 \times 0{,}8 = 4$ cm.
3. Le fils est attendu grand, mais moins à part que son père : c'est la régression vers la moyenne.
:::

:::point id=P4 type=nombre reponse="0.6"
$X$ et $Y$ sont centrées réduites, de corrélation $0{,}3$. On observe $X = 2$. Que prévois-tu pour $Y$ ?
:::

## Fabriquer {#S6}

:::propriete id=prop-construction titre="Deux normales de corrélation choisie"
Si $X$ et $Z$ sont centrées réduites et indépendantes, $Y = \rho X + \sqrt{1 - \rho^2}\,Z$ est centrée réduite, et sa corrélation avec $X$ est $\rho$.
:::

:::demonstration de=prop-construction
$\text{Var}(Y) = \rho^2 + (1 - \rho^2) = 1$, et $\text{Cov}(X, Y) = \rho\,\text{Var}(X) = \rho$. $Y$ est normale comme combinaison de normales indépendantes.
:::

Pour une espérance $\mu$ et un écart-type $\sigma$, on prend $\mu + \sigma Y$. Avec plus de deux variables, on suit la même idée ligne par ligne : c'est la décomposition de Cholesky.

:::point id=P5 type=nombre reponse="0.28"
On veut une corrélation de $0{,}96$. Quel coefficient faut-il devant $Z$ ?
:::

## Signal et bruit {#S7}

:::propriete id=prop-signal titre="Corriger une estimation"
La vraie valeur $V$ est normale, d'espérance $m$ et de variance $v$. On mesure $M = V + B$, où l'erreur $B$ est normale, centrée, de variance $w$, indépendante de $V$. Alors
$$E(V \mid M = y) = m + \frac{v}{v + w}(y - m).$$
:::

:::demonstration de=prop-signal
$(M, V)$ est gaussien, $\text{Var}(M) = v + w$ et $\text{Cov}(V, M) = v$. La pente de la prévision est donc $\frac{v}{v + w}$.
:::

:::propriete id=prop-couverture titre="Couverture de moindre risque"
Pour couvrir un portefeuille $X$ avec un contrat $Y$, on vend $h = \rho\frac{\sigma_X}{\sigma_Y}$ contrats. L'écart-type restant est $\sigma_X\sqrt{1 - \rho^2}$.
:::

:::demonstration de=prop-couverture
La variance de $X - hY$ est $\sigma_X^2 - 2h\rho\sigma_X\sigma_Y + h^2\sigma_Y^2$ : un trinôme en $h$, minimal en $h = \rho\frac{\sigma_X}{\sigma_Y}$. En remplaçant, il reste $\sigma_X^2(1 - \rho^2)$.
:::

:::point id=P6 type=nombre reponse="2"
Avant toute mesure : espérance $0$, variance $1$. On mesure $8$, avec une erreur de variance $3$. Quelle est la nouvelle estimation ?
:::

## Comme un quant {#S8}

:::exemple titre="Ce qui ne se dilue pas"
$10$ actions de variance $400$, de covariance $100$ deux à deux, à parts égales.

--- solution ---

1. Diagonale : $10$ cases de $400$. Ailleurs : $90$ cases de $100$.
2. Variance : $\frac{4\,000 + 9\,000}{100} = 130$.
3. Avec beaucoup d'actions, elle tend vers $100$ : la covariance. Le risque commun reste.
:::

:::attention
Dans un vecteur gaussien de corrélation plus petite que $1$, les chutes les plus extrêmes sont presque indépendantes. Les crises réelles montrent souvent le contraire. Un modèle gaussien est un point de départ, pas une assurance.
:::

## Récapitulatif {#S9}

:::resume
- $\Sigma$ : variances sur la diagonale, covariance à côté.
- Vecteur gaussien : toute combinaison est normale.
- Variance de $pX + qY$ : quatre cases, deux poids chacune.
- Gaussien et covariance nulle : indépendance.
- Prévision : pente $\rho\frac{\sigma_Y}{\sigma_X}$, largeur $\sigma_Y\sqrt{1 - \rho^2}$.
- Fabriquer : $\rho X + \sqrt{1 - \rho^2}\,Z$.
:::

:::references
- [mit-6-041] couvre : la loi normale à deux variables, la covariance et l'estimation ; en anglais.
- [bertsekas-tsitsiklis] couvre : le couple normal et la prévision linéaire ; en anglais.
:::
