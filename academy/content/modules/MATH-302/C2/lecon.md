## Que des plus, et pourtant {#S1}

:::presentation
Une matrice symétrique $S$ donne un nombre à chaque flèche : $v^{T}Sv$. Ce chapitre montre comment savoir si ce nombre peut être négatif, puis comment écrire $S$ comme un « carré », $LL^{T}$, pour fabriquer des hasards liés.
:::

:::objectifs
- Passer d'une forme quadratique à sa matrice, et inversement.
- Décider du signe avec les valeurs propres, ou avec des déterminants.
- Calculer la factorisation de Cholesky d'une petite matrice.
- Simuler des variables corrélées.
:::

Les entreprises, les actions et les prix de ce chapitre sont inventés.

## De la formule à la matrice {#S2}

:::definition id=def-forme titre="Forme quadratique"
Une forme quadratique de deux variables s'écrit $q(x \,; y) = ax^2 + bxy + cy^2$. Sa matrice symétrique est $S = \begin{pmatrix} a & b/2 \\ b/2 & c \end{pmatrix}$, et $q(v) = v^{T}Sv$.
:::

:::point id=P1 type=nombre reponse="3"
$q(x \,; y) = 2x^2 + 6xy + 5y^2$. Quel nombre se trouve en haut à droite de sa matrice symétrique ?
:::

## Cuvette ou col ? {#S3}

:::definition id=def-definie titre="Définie positive"
$S$ est définie positive si $v^{T}Sv > 0$ pour toute flèche $v$ non nulle. Elle est semi-définie positive si $v^{T}Sv \geq 0$ pour toute flèche.
:::

:::propriete id=prop-signe titre="Le signe se lit dans les valeurs propres"
$S$ est définie positive si, et seulement si, toutes ses valeurs propres sont strictement positives. Sur les flèches de longueur 1, la plus petite valeur de $v^{T}Sv$ est la plus petite valeur propre, et la plus grande est la plus grande valeur propre.
:::

:::demonstration de=prop-signe
Le théorème spectral donne une base de directions propres, perpendiculaires et de longueur 1. Si $X$ et $Y$ sont les coordonnées de $v$ dans cette base, alors $v^{T}Sv = \lambda_1 X^2 + \lambda_2 Y^2$. Quand la longueur vaut 1, $X^2 + Y^2 = 1$ : le résultat est une moyenne de $\lambda_1$ et de $\lambda_2$. Il reste donc entre les deux, et chaque extrémité est atteinte dans une direction propre.
:::

:::point id=P2 type=nombre reponse="3"
$S = \begin{pmatrix} 4 & 1 \\ 1 & 4 \end{pmatrix}$. Quelle est la plus petite valeur de $v^{T}Sv$, pour $v$ de longueur 1 ?
:::

## Trancher sans valeur propre {#S4}

:::propriete id=prop-sylvester titre="Critère de Sylvester"
Une matrice symétrique est définie positive si, et seulement si, les déterminants de tous les carrés qui partent du coin en haut à gauche sont strictement positifs. En dimension 2 : $a > 0$ et $ad - b^2 > 0$.
:::

:::demonstration de=prop-sylvester
En dimension 2, avec $a$ non nul, on complète le carré : $ax^2 + 2bxy + dy^2 = a\left(x + \frac{b}{a}y\right)^2 + \frac{ad - b^2}{a}y^2$. C'est une somme de deux carrés indépendants. Elle est toujours positive exactement quand $a > 0$ et $ad - b^2 > 0$. Si $a = 0$, la flèche $(1 \,; 0)$ donne 0 : la matrice n'est pas définie positive.
:::

:::attention
Des cases toutes positives ne suffisent pas. $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ a pour déterminant −3.
:::

:::point id=P3 type=nombre reponse="6"
$\begin{pmatrix} 2 & b \\ b & 18 \end{pmatrix}$, avec $b$ positif. En dessous de quelle valeur de $b$ est-elle définie positive ?
:::

## La racine d'une matrice {#S5}

:::propriete id=prop-cholesky titre="Factorisation de Cholesky"
Si $S$ est définie positive, il existe une seule matrice $L$, triangulaire inférieure, avec une diagonale positive, telle que $S = LL^{T}$. En dimension 2 : $L = \begin{pmatrix} \sqrt{a} & 0 \\ b/\sqrt{a} & \sqrt{d - b^2/a} \end{pmatrix}$.
:::

:::demonstration de=prop-cholesky
En dimension 2, on cherche $L = \begin{pmatrix} p & 0 \\ m & n \end{pmatrix}$. Le produit $LL^{T}$ vaut $\begin{pmatrix} p^2 & pm \\ pm & m^2 + n^2 \end{pmatrix}$. On identifie case par case : $p = \sqrt{a}$, puis $m = b \div p$, puis $n^2 = d - m^2 = \frac{ad - b^2}{a}$. Ce dernier nombre est positif grâce au critère de Sylvester. Chaque étape n'a qu'une réponse : $L$ est unique.
:::

:::point id=P4 type=nombre reponse="2"
$\begin{pmatrix} 25 & 10 \\ 10 & 8 \end{pmatrix} = LL^{T}$. Quel nombre se trouve en bas à droite de $L$ ?
:::

## Deux hasards liés {#S6}

:::propriete id=prop-lies titre="Fabriquer une corrélation"
$Z_1$ et $Z_2$ sont indépendantes, de moyenne 0 et de variance 1. Alors $X = Z_1$ et $Y = \rho Z_1 + \sqrt{1 - \rho^2}\,Z_2$ ont une variance de 1 et une corrélation de $\rho$. Plus généralement, $LZ$ a pour matrice de covariance $LL^{T}$.
:::

:::demonstration de=prop-lies
La variance de $Y$ est $\rho^2 + (1 - \rho^2) = 1$. La covariance de $X$ et $Y$ est $\rho$ fois la variance de $Z_1$, donc $\rho$ : $Z_2$ n'apporte rien, car elle est indépendante de $Z_1$.
:::

:::point id=P5 type=nombre reponse="0.8" tolerance="0.001"
$Y = 0{,}6Z_1 + cZ_2$, avec $c$ positif. Combien doit valoir $c$ pour que $Y$ ait une variance de 1 ?
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« A et B ont une corrélation de 0,9. B et C aussi. La corrélation entre A et C peut-elle être négative ? »

--- solution ---

1. **Fabriquer.** A et C partent de B : $A = 0{,}9B + cU$ et $C = 0{,}9B + cV$, avec $c^2 = 1 - 0{,}81 = 0{,}19$.
2. **Le pire cas.** Les parts propres $U$ et $V$ sont opposées : leur corrélation vaut −1.
3. **Le calcul.** $0{,}9 \times 0{,}9 - 0{,}19 = 0{,}62$.
4. **La réponse.** Non : elle vaut au moins 0,62. En dessous, la matrice des corrélations aurait une valeur propre négative.
:::

**Ton tour.** Écris une matrice symétrique $2 \times 2$ avec des nombres entiers. Devine si elle est définie positive, vérifie avec le critère, puis calcule $L$ si elle existe.

## Récapitulatif {#S8}

:::resume
- Le coefficient de $xy$ se partage en deux.
- Définie positive : toutes les valeurs propres sont positives.
- Critère rapide : les déterminants depuis le coin sont positifs.
- Cholesky : $S = LL^{T}$ ; racine, division, racine du reste.
- Corrélation : $Y = \rho Z_1 + \sqrt{1 - \rho^2}\,Z_2$.
:::

:::references
- [mit-18-06] couvre : les matrices définies positives et leurs critères ; en anglais.
- [strang-linear-algebra] couvre : les formes quadratiques, les pivots et la factorisation ; en anglais.
:::
