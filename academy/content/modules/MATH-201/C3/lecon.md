## Deux flèches suffisent {#S1}

:::presentation
Une graphiste étire un logo de travers. Dans le repère de sa feuille, le calcul est pénible ; dans le bon repère, il se réduit à une multiplication. Ce chapitre t'apprend à lire une transformation dans une matrice, à changer de repère, et à savoir en un seul nombre si l'on peut revenir en arrière.
:::

:::objectifs
- Reconnaître une application linéaire et la reconstruire à partir de ses images sur une base.
- Écrire sa matrice, colonne par colonne.
- Traduire des coordonnées d'une base à une autre, dans les deux sens.
- Écrire la matrice du même geste dans une autre base.
- Calculer un déterminant de toute taille par le pivot, et décider si une matrice est inversible.
:::

Le logo est posé sur un quadrillage. Étirer, pencher, retourner : chaque retouche envoie un point sur un autre. Certaines respectent les mélanges, et elles sont bien plus faciles à connaître que les autres.

:::definition id=def-lineaire titre="Application linéaire"
Une application $f$, de $\mathbb{R}^n$ vers $\mathbb{R}^m$, est **linéaire** quand, pour tous vecteurs $u$ et $v$ et tout nombre $\lambda$ :
$$f(u + v) = f(u) + f(v) \quad \text{et} \quad f(\lambda u) = \lambda f(u).$$
:::

En prenant $\lambda = 0$, on obtient $f(0) = 0$. Une application qui déplace l'origine n'est donc pas linéaire.

:::propriete id=prop-images-base titre="Connue sur une base, connue partout"
Si $(e_1, \dots, e_n)$ est une base de l'espace de départ, une application linéaire $f$ est entièrement déterminée par $f(e_1), \dots, f(e_n)$.
:::

:::demonstration de=prop-images-base
Tout vecteur s'écrit d'une seule façon $x = x_1 e_1 + \dots + x_n e_n$. La linéarité donne $f(x) = x_1 f(e_1) + \dots + x_n f(e_n)$. Les images de la base suffisent donc à calculer toutes les autres.
:::

:::attention
Au lycée, on appelle « affine » $y = 2x + 3$, et parfois « linéaire » par abus. Avec le $+3$, l'image de $0$ est $3$ : ce n'est pas une application linéaire.
:::

:::point id=P1 type=vecteur reponse="(12 ; -3)"
$f$ est linéaire et $f(1 \,; 2) = (4 \,; -1)$. Combien vaut $f(3 \,; 6)$ ?
:::

## La matrice se lit en colonnes {#S2}

:::definition id=def-matrice-application titre="Matrice d'une application linéaire"
La **matrice** de $f$ a pour colonnes les images des vecteurs de base, dans l'ordre. Si $f$ va de $\mathbb{R}^n$ vers $\mathbb{R}^m$, elle a $m$ lignes et $n$ colonnes, et $f(x) = Ax$.
:::

:::exemple titre="Dessiner une boîte sur une feuille"
Écrire la matrice de $(x \,; y \,; z) \mapsto \left(x + \frac{z}{2} \,; y + \frac{z}{2}\right)$ et trouver son noyau.

--- solution ---

1. Images de la base : $(1 \,; 0)$, $(0 \,; 1)$ et $\left(\frac{1}{2} \,; \frac{1}{2}\right)$.
2. En colonnes : $\begin{pmatrix} 1 & 0 & \frac{1}{2} \\ 0 & 1 & \frac{1}{2} \end{pmatrix}$, deux lignes et trois colonnes.
3. Noyau : $x = -\frac{z}{2}$ et $y = -\frac{z}{2}$. Avec $z = -2$, on trouve $(1 \,; 1 \,; -2)$.
4. C'est la direction du regard : tout ce qui s'y aligne se superpose sur le dessin.
:::

Faire une retouche $f$ puis une retouche $g$, c'est multiplier leurs matrices : $g(f(x)) = B(Ax) = (BA)x$. Le premier geste est écrit **à droite**.

:::attention
Les images se rangent en colonnes. En cas de doute, multiplie ta matrice par $(1 \,; 0)$ : tu dois retrouver la première image.
:::

:::point id=P2 type=matrice reponse="3 ; -1 | 0 ; 2"
$f(x \,; y) = (3x - y \,; 2y)$. Écris sa matrice $2 \times 2$.
:::

## Traduire d'un repère à l'autre {#S3}

Un même point a une adresse sur la feuille et une autre le long des rails d'une machine. Le point ne bouge pas : seule son adresse change.

:::definition id=def-passage titre="Matrice de passage"
La **matrice de passage** $P$ a pour colonnes les vecteurs de la nouvelle base, écrits dans l'ancienne. Si $x$ est l'ancienne adresse d'un point et $x'$ la nouvelle :
$$x = Px' \quad \text{et} \quad x' = P^{-1}x.$$
:::

:::exemple titre="L'adresse d'un coin dans le repère des rails"
La nouvelle base est $(1 \,; 2)$, $(-2 \,; 1)$. Trouver la nouvelle adresse du point $(4 \,; 3)$.

--- solution ---

1. $P = \begin{pmatrix} 1 & -2 \\ 2 & 1 \end{pmatrix}$, de déterminant $1 + 4 = 5$.
2. $P^{-1} = \frac{1}{5}\begin{pmatrix} 1 & 2 \\ -2 & 1 \end{pmatrix}$.
3. $x' = \frac{1}{5}(4 + 6 \,; -8 + 3) = (2 \,; -1)$.
4. Contrôle : $2(1 \,; 2) - (-2 \,; 1) = (4 \,; 3)$.
:::

:::attention
$P$ contient la **nouvelle** base, mais elle multiplie les **nouvelles** coordonnées pour rendre les anciennes. Pour aller de l'ancien vers le nouveau, il faut $P^{-1}$.
:::

:::point id=P3 type=vecteur reponse="(1 ; 12)"
La nouvelle base est $(3 \,; 1)$, $(-1 \,; 2)$. Un point y a pour adresse $(2 \,; 5)$. Quelle est son adresse dans l'ancienne base ?
:::

## Le même geste, deux tableaux {#S4}

:::propriete id=prop-changement titre="Changement de base"
Soit $A$ la matrice d'un geste dans l'ancienne base, $A'$ celle du même geste dans la nouvelle, et $P$ la matrice de passage. Alors :
$$A' = P^{-1}AP \quad \text{et} \quad A = PA'P^{-1}.$$
:::

:::demonstration de=prop-changement
Soit $y = Ax$. On remplace $x$ par $Px'$ et $y$ par $Py'$ : $Py' = APx'$. On multiplie à gauche par $P^{-1}$ : $y' = P^{-1}AP\,x'$. C'est vrai pour tout $x'$, donc $A' = P^{-1}AP$.
:::

:::exemple titre="Étirer trois fois suivant une direction oblique"
Trouver la matrice qui étire trois fois suivant $(1 \,; 2)$ et ne change rien suivant $(-2 \,; 1)$.

--- solution ---

1. Dans la base $(1 \,; 2)$, $(-2 \,; 1)$, le geste est simple : $A' = \begin{pmatrix} 3 & 0 \\ 0 & 1 \end{pmatrix}$.
2. $PA' = \begin{pmatrix} 3 & -2 \\ 6 & 1 \end{pmatrix}$.
3. $A = PA'P^{-1} = \frac{1}{5}\begin{pmatrix} 7 & 4 \\ 4 & 13 \end{pmatrix} = \begin{pmatrix} 1{,}4 & 0{,}8 \\ 0{,}8 & 2{,}6 \end{pmatrix}$.
4. Le coin $(4 \,; 3)$ arrive en $(5{,}6 + 2{,}4 \,; 3{,}2 + 7{,}8) = (8 \,; 11)$.
:::

:::attention
Un produit de matrices se lit de droite à gauche, comme le vecteur le rencontre. $PAP^{-1}$ et $P^{-1}AP$ sont en général deux matrices différentes.
:::

:::point id=P4 type=matrice reponse="1 ; 0 | 1 ; 2"
$A = \begin{pmatrix} 2 & 0 \\ 1 & 1 \end{pmatrix}$ et $P = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$. Quelle est la matrice $2 \times 2$ du même geste dans la base des colonnes de $P$ ?
:::

## L'encre se multiplie {#S5}

En taille $2$, le déterminant est le nombre par lequel une matrice multiplie les aires, avec un signe qui dit si le dessin a été retourné. En taille $3$, il multiplie les volumes. Au-delà de la taille $2$, on le calcule par le pivot.

:::propriete id=prop-regles titre="Trois règles sur les lignes"
- **Échanger** deux lignes change le signe du déterminant.
- **Multiplier** une ligne par $k$ multiplie le déterminant par $k$.
- **Ajouter** à une ligne un multiple d'une autre ligne ne change pas le déterminant.

Si tous les nombres sous la diagonale sont nuls, le déterminant est le produit de la diagonale. Ces règles sont admises à partir de la taille $3$.
:::

:::exemple titre="Un déterminant de taille 3"
Calculer $\begin{vmatrix} 2 & 4 & 2 \\ 1 & 3 & 5 \\ 3 & 8 & 10 \end{vmatrix}$.

--- solution ---

1. On sort $2$ de la première ligne, qui devient $(1 \,; 2 \,; 1)$.
2. $L_2 - L_1 = (0 \,; 1 \,; 4)$ et $L_3 - 3L_1 = (0 \,; 2 \,; 7)$.
3. $L_3 - 2L_2 = (0 \,; 0 \,; -1)$.
4. Le déterminant vaut $2 \times 1 \times 1 \times (-1) = -2$.
:::

:::propriete id=prop-produit titre="Produit, inverse et multiple"
Pour deux matrices carrées de taille $n$ : $\det(AB) = \det A \times \det B$. Si $A$ est inversible, $\det(A^{-1}) = \frac{1}{\det A}$. Enfin $\det(kA) = k^n \det A$, car chacune des $n$ lignes est multipliée par $k$.
:::

:::attention
Remplacer $L_2$ par $2L_2 - L_1$ **double** le déterminant : la ligne a d'abord été multipliée par $2$. Et en général, $\det(A + B)$ n'est pas $\det A + \det B$.
:::

:::point id=P5 type=nombre reponse="-7"
$\det A = 7$. On échange deux lignes, puis on ajoute $5$ fois la première ligne à la deuxième. Combien vaut le nouveau déterminant ?
:::

## Inversible ou écrasé {#S6}

:::propriete id=prop-equivalences titre="Une matrice carrée qu'on peut défaire"
Pour une matrice carrée $A$ de taille $n$, ces phrases sont toutes vraies ou toutes fausses :
- $\det A \neq 0$ ;
- $A$ a $n$ pivots ;
- $\mathrm{Ker}\, A = \{0\}$ ;
- les colonnes de $A$ forment une base de $\mathbb{R}^n$ ;
- $A$ est inversible.
:::

:::propriete id=prop-det-repere titre="Le déterminant ne dépend pas du repère"
$\det(P^{-1}AP) = \det A$.
:::

:::demonstration de=prop-det-repere
$\det(P^{-1}AP) = \frac{1}{\det P} \times \det A \times \det P$. Ce sont des nombres : on les range dans l'ordre qu'on veut, et $\det P$ se simplifie.
:::

L'étirement du logo a donc pour déterminant $3 \times 1 = 3$ dans tous les repères : l'encre triple.

:::attention
Un petit déterminant ne veut pas dire « presque impossible à inverser ». La matrice $0{,}1 \times I$ de taille $3$ a pour déterminant $0{,}001$, et son inverse est simplement $10 \times I$. À l'inverse, un ordinateur arrondit : il ne faut jamais tester si un déterminant calculé est exactement égal à $0$.
:::

:::point id=P6 type=nombre reponse="7"
Pour quelle valeur de $k$ la matrice $\begin{pmatrix} 1 & 1 & 3 \\ 1 & 3 & 4 \\ 2 & 4 & k \end{pmatrix}$ n'est-elle pas inversible ?
:::

## Comme un quant {#S7}

Trois réflexes répondent à beaucoup de questions rapides.

1. **Une surface suit le carré, un volume le cube.** Agrandir une affiche de $40$ % dans les deux sens multiplie la surface par $1{,}4^2 = 1{,}96$ : $+96$ %.
2. **Compter les lignes avant de sortir un nombre.** Si $\det A = 3$ en taille $4$, alors $\det(2A^{-1}) = \frac{2^4}{3} = \frac{16}{3}$.
3. **Passer au déterminant pour prouver une impossibilité.** En taille $3$, aucune matrice réelle ne vérifie $A^2 = -I$ : il faudrait $(\det A)^2 = -1$.

:::resume
- Une application linéaire respecte sommes et multiples. Ses images sur une base la déterminent entièrement.
- Sa matrice a ces images pour colonnes.
- $x = Px'$ : $P$ porte la nouvelle base en colonnes et rend les anciennes coordonnées.
- $A' = P^{-1}AP$ : traduire, agir, retraduire, en lisant de droite à gauche.
- Déterminant par le pivot : un échange change le signe, un multiple multiplie, un ajout ne change rien.
- $\det A \neq 0$ équivaut à inversible, à $\mathrm{Ker}\, A = \{0\}$ et à des colonnes qui forment une base.
:::

:::references
- [exo7-algebre] couvre : applications linéaires, matrices, changement de base et déterminants ; en français, gratuit.
- [mit-18-06] couvre : déterminants, transformations linéaires et changement de base ; en anglais.
:::
