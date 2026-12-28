## Le plus près possible {#S1}

:::presentation
On remet en eau un vieux canal. Trois mesures soignées se contredisent, et il faut pourtant écrire deux hauteurs sur le plan. Ce chapitre t'apprend à partager une erreur au plus juste, avec un seul outil : l'angle droit. Le même calcul trace une droite à travers des points et couvre un risque.
:::

:::objectifs
- Projeter un vecteur sur une droite, puis sur un sous-espace.
- Prouver que le point le plus proche se reconnaît à un angle droit.
- Redresser une base avec la méthode de Gram-Schmidt.
- Résoudre au mieux un système sans solution : $A^\top A\hat{x} = A^\top b$.
- Reconnaître une matrice de projection.
- Ajuster une droite et lire ses résidus.
:::

On appelle **reste** ce qui sépare un point $b$ du point choisi. Sur la droite de $v$, le meilleur choix laisse un reste perpendiculaire à $v$.

:::definition id=def-projection titre="Projection orthogonale"
La **projection orthogonale** de $b$ sur un sous-espace $F$ est le point $p$ de $F$ dont le reste $b - p$ est perpendiculaire à tous les vecteurs de $F$. Sur la droite engendrée par $v \neq 0$ :
$$p = \dfrac{b \cdot v}{v \cdot v}\,v.$$
:::

Pour vérifier l'angle droit avec tout $F$, il suffit de le tester sur chaque vecteur d'une famille qui engendre $F$.

:::propriete id=prop-proche titre="Le point le plus proche"
La projection orthogonale de $b$ sur $F$ est le point de $F$ le plus proche de $b$, et c'est le seul.
:::

:::demonstration de=prop-proche
Soit $y$ un point de $F$. On écrit $b - y = (b - p) + (p - y)$. Le vecteur $p - y$ est dans $F$, donc perpendiculaire à $b - p$. D'après Pythagore,
$$\lVert b - y \rVert^2 = \lVert b - p \rVert^2 + \lVert p - y \rVert^2.$$
Le dernier terme est positif, et nul seulement si $y = p$.
:::

:::exemple titre="Une droite du plan"
Projeter $b = (4 \,; 7)$ sur la droite de $v = (2 \,; 1)$.

--- solution ---

1. $b \cdot v = 15$ et $v \cdot v = 5$.
2. $p = 3v = (6 \,; 3)$.
3. Reste : $(-2 \,; 4)$, et $(-2 \,; 4) \cdot (2 \,; 1) = 0$.
4. Distance : $\sqrt{20}$.
:::

:::point id=P1 type=vecteur reponse="(3 ; 6)"
Quelle est la projection de $(1 \,; 7)$ sur la droite de $(1 \,; 2)$ ?
:::

## Des directions bien rangées {#S2}

:::definition id=def-orthonormee titre="Base orthogonale, base orthonormée"
Une base est **orthogonale** si ses vecteurs sont perpendiculaires deux à deux. Elle est **orthonormée** si, de plus, chacun est de longueur $1$.
:::

Des vecteurs non nuls perpendiculaires deux à deux sont libres : dans une combinaison nulle, le produit scalaire avec l'un d'eux ne garde que son coefficient, qui est donc nul.

:::propriete id=prop-ombres titre="Additionner les ombres"
Si $u_1, \dots, u_k$ est une base orthogonale de $F$, la projection de $b$ sur $F$ est la somme des projections de $b$ sur chaque $u_i$.
:::

:::demonstration de=prop-ombres
Soit $p$ cette somme. Le produit scalaire de $p$ avec $u_i$ ne garde que l'ombre sur $u_i$, et vaut $b \cdot u_i$. Donc $(b - p) \cdot u_i = 0$ pour chaque $i$ : le reste est perpendiculaire à $F$.
:::

:::attention
Dans une base **oblique**, c'est faux. $b = (3 \,; 1)$ a pour ombres $(3 \,; 0)$ sur $(1 \,; 0)$ et $(2 \,; 2)$ sur $(1 \,; 1)$ ; leur somme est $(5 \,; 2)$.
:::

La méthode de **Gram-Schmidt** redresse une base : on garde le premier vecteur, puis on enlève à chacun des suivants ses ombres sur les vecteurs **déjà redressés**. L'espace engendré ne change pas.

:::exemple titre="Redresser trois vecteurs"
Redresser $(1 \,; 2 \,; 2)$, $(3 \,; 0 \,; 3)$, $(5 \,; 1 \,; 1)$.

--- solution ---

1. $u = (1 \,; 2 \,; 2)$.
2. $(3 \,; 0 \,; 3) - u = (2 \,; -2 \,; 1) = w$.
3. $(5 \,; 1 \,; 1) - u - w = (2 \,; 1 \,; -2)$.
4. Les trois sont perpendiculaires et de longueur $3$. En divisant par $3$, la base devient orthonormée.
:::

:::point id=P2 type=vecteur reponse="(2 ; -1)"
Enlève à $(4 \,; 3)$ son ombre sur $(1 \,; 2)$.
:::

## Le système qui n'a pas de solution {#S3}

Quand il y a plus d'équations que d'inconnues, $Ax = b$ n'a en général pas de solution : $b$ n'est pas dans l'image de $A$. On vise alors le point de l'image le plus proche.

:::definition id=def-moindres-carres titre="Résidu et moindres carrés"
Le **résidu** est $e = b - A\hat{x}$ : mesuré moins calculé. $\hat{x}$ est une **solution des moindres carrés** si elle rend $\lVert b - A\hat{x} \rVert^2$, la somme des carrés des résidus, la plus petite possible.
:::

:::propriete id=prop-normales titre="Équations normales"
$\hat{x}$ est une solution des moindres carrés si et seulement si
$$A^\top A\hat{x} = A^\top b.$$
:::

:::demonstration de=prop-normales
$A\hat{x}$ est le point de l'image le plus proche de $b$ si et seulement si le reste $b - A\hat{x}$ est perpendiculaire à l'image, donc à chaque colonne de $A$. Empiler ces produits scalaires nuls donne $A^\top(b - A\hat{x}) = 0$.
:::

:::propriete id=prop-noyau titre="Quand la réponse est unique"
Si les colonnes de $A$ sont libres, $A^\top A$ est inversible et $\hat{x}$ est unique.
:::

:::demonstration de=prop-noyau
Si $A^\top A x = 0$, alors $x^\top A^\top A x = \lVert Ax \rVert^2 = 0$, donc $Ax = 0$. Les colonnes étant libres, $x = 0$. $A^\top A$ est carrée et n'écrase que $0$ : elle est inversible.
:::

Si les colonnes sont liées, il y a une infinité de réglages $\hat{x}$, mais toujours une seule projection $A\hat{x}$.

:::exemple titre="Les hauteurs du canal"
$x_1 = 12$, $x_2 = 20$, $x_2 - x_1 = 11$.

--- solution ---

1. $A = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ -1 & 1 \end{pmatrix}$ et $b = (12 \,; 20 \,; 11)$.
2. $A^\top A = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$ et $A^\top b = (1 \,; 31)$.
3. $\hat{x} = (11 \,; 21)$.
4. Résidus : $1$, $-1$, $1$. Somme des carrés : $3$.
:::

:::attention
On ne simplifie pas par $A^\top$ : elle n'est pas inversible. Et $\hat{x} = A^{-1}b$ n'a pas de sens quand $A$ n'est pas carrée.
:::

:::point id=P3 type=vecteur reponse="(5 ; 6)"
Deux caisses pesées seules donnent $4$ et $5$ kg. Ensemble, la balance indique $12$ kg. Donne les deux masses au sens des moindres carrés.
:::

## Projeter deux fois {#S4}

:::definition id=def-matrice-projection titre="Matrice de projection"
Si les colonnes de $A$ sont libres, la projection de $b$ sur l'image de $A$ est $p = \Pi b$, avec
$$\Pi = A(A^\top A)^{-1}A^\top.$$
Beaucoup de livres la notent $P$. Pour une seule colonne $v$ : $\Pi = \dfrac{v\,v^\top}{v^\top v}$.
:::

:::propriete id=prop-matrice-projection titre="Deux égalités qui la reconnaissent"
$\Pi^2 = \Pi$ et $\Pi^\top = \Pi$.
:::

:::demonstration de=prop-matrice-projection
Dans $\Pi^2 = A(A^\top A)^{-1}A^\top A(A^\top A)^{-1}A^\top$, le morceau $(A^\top A)^{-1}A^\top A$ vaut $I$ : il reste $\Pi$. La matrice $A^\top A$ est symétrique, donc son inverse aussi, et $\Pi^\top = A(A^\top A)^{-1}A^\top = \Pi$.
:::

La première égalité dit que projeter deux fois ne change rien. La seconde dit que l'angle est droit : $\begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix}$ vérifie la première, pas la seconde, et projette de travers.

:::point id=P4 type=matrice reponse="0.9 ; 0.3 | 0.3 ; 0.1"
Écris, en décimales, la matrice qui projette à angle droit sur la droite de $(3 \,; 1)$.
:::

## Une droite à travers des points {#S5}

:::definition id=def-droite titre="Droite des moindres carrés"
On cherche $a + bx$ au plus près des mesures $y$. Chaque mesure donne une ligne : $A$ a une colonne de $1$ et une colonne des $x$. Avec $n$ mesures :
$$\begin{pmatrix} n & \text{somme des } x \\ \text{somme des } x & \text{somme des } x^2 \end{pmatrix} \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} \text{somme des } y \\ \text{somme des } xy \end{pmatrix}.$$
:::

Les écarts sont **verticaux** : mesuré moins calculé, au même $x$. Si la somme des $x$ est nulle, les deux équations se séparent, et $a$ est la moyenne des mesures.

:::exemple titre="Quatre niveaux d'eau"
Jours $0$, $1$, $2$, $3$ ; niveaux $11$, $7$, $5$, $5$ cm.

--- solution ---

1. $4a + 6b = 28$ et $6a + 14b = 32$.
2. $a = 10$ et $b = -2$.
3. Résidus : $1$, $-1$, $-1$, $1$. Somme des carrés : $4$.
:::

:::attention
Sans la colonne de $1$, la droite est obligée de passer par zéro. Ici, sa pente deviendrait $\frac{32}{14} \approx 2{,}29$, alors que l'eau baisse.
:::

:::point id=P5 type=vecteur reponse="(5 ; 4)"
Positions $-1$, $0$, $1$ ; mesures $2$, $3$, $10$. Donne $(a \,; b)$ pour la droite $a + bx$ des moindres carrés.
:::

## Faire parler les restes {#S6}

:::propriete id=prop-residus titre="Somme des résidus"
Si $A$ contient une colonne de $1$, la somme des résidus est nulle.
:::

:::demonstration de=prop-residus
Le vecteur des résidus est perpendiculaire à chaque colonne de $A$. Son produit scalaire avec la colonne de $1$ est la somme des résidus.
:::

Une somme nulle ne prouve donc rien. C'est l'**ordre** des résidus qui parle : un creux ou une bosse suggère une courbe, une alternance suggère un rythme oublié.

:::attention
Un résidu nul n'est pas une preuve de qualité. $11 - 5x + x^2$ passe par les quatre niveaux du canal et annonce $61$ cm pour le jour $10$. Avec autant de réglages que de mesures, on passe par n'importe quels points.
:::

:::finance sans_donnees="exemple fictif, pour montrer le geste"
**Couvrir, c'est projeter.** Exemple fictif. Un portefeuille porte quatre risques, $b = (6 \,; -2 \,; 0 \,; -4)$. Deux instruments perpendiculaires, $(1 \,; 1 \,; -1 \,; -1)$ et $(1 \,; -1 \,; 1 \,; -1)$, en copient la part $2$ et $3$. Il reste $(1 \,; -1 \,; -1 \,; 1)$ : la somme des carrés passe de $56$ à $4$.
:::

## Comme un quant {#S7}

1. **Distance à un plan** : projeter sur la direction perpendiculaire. Pour $x + 2y + 2z = 0$ et $(7 \,; 4 \,; 6)$ : $\frac{27}{3} = 9$.
2. **Une mesure répétée compte double** : l'écart de A à B mesuré deux fois donne $(10{,}8 \,; 21{,}2)$ au lieu de $(11 \,; 21)$.
3. **Deux instruments presque alignés** : la part couverte est fiable, sa répartition entre les deux ne l'est pas.

:::resume
- Le point le plus proche laisse un reste perpendiculaire.
- Sur des directions perpendiculaires, on additionne les ombres. Sinon, on redresse d'abord.
- Moindres carrés : $A^\top A\hat{x} = A^\top b$ ; réponse unique si les colonnes sont libres.
- $\Pi^2 = \Pi$ : projection. $\Pi^\top = \Pi$ : à angle droit.
- Droite : une colonne de $1$, une colonne des $x$.
- Les résidus se lisent dans l'ordre. Zéro résidu ne prouve rien.
:::

:::references
- [mit-18-06] couvre : projections, moindres carrés, bases orthonormées et méthode de Gram-Schmidt ; en anglais.
- [strang-linear-algebra] couvre : les mêmes thèmes, avec de nombreux exercices ; en anglais.
:::
