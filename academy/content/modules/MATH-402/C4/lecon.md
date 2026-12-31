## Des matrices sans fin {#S1}

:::presentation
Une matrice transforme un vecteur en un autre. Un opérateur fait la même chose avec des fonctions. Ce chapitre mesure sa taille, lui donne un adjoint, puis montre la grande nouveauté de la dimension infinie : des opérateurs utiles, comme la dérivation, ne sont pas continus.
:::

:::objectifs
- Calculer ou majorer la norme d'un opérateur simple.
- Écrire un opérateur à noyau et son adjoint.
- Relier noyau, image et moindres carrés.
- Expliquer pourquoi la dérivation et l'inverse d'un flou amplifient le bruit, et comment on y remédie.
:::

## Le plus grand allongement {#S2}

:::definition id=def-norme-op titre="Opérateur borné, norme"
Un opérateur linéaire $A$ est **borné** s'il existe un nombre $C$ tel que $\lVert Af\rVert \leq C\lVert f\rVert$ pour **toute** $f$. Le plus petit de ces nombres est sa **norme**, notée $\lVert A\rVert$.
:::

:::propriete id=prop-continu titre="Borné équivaut à continu"
Un opérateur linéaire est continu si et seulement s'il est borné. De plus, $\lVert AB\rVert \leq \lVert A\rVert\, \lVert B\rVert$.
:::

:::demonstration de=prop-continu
Si $A$ est borné, $\lVert Af - Ag\rVert = \lVert A(f - g)\rVert \leq \lVert A\rVert\, \lVert f - g\rVert$ : il est continu. Réciproquement, si $A$ est continu en 0, il existe $\delta > 0$ tel que $\lVert h\rVert \leq \delta$ entraîne $\lVert Ah\rVert \leq 1$. Pour $f$ non nulle, on prend $h = \frac{\delta}{\lVert f\rVert} f$. Il vient $\lVert Af\rVert \leq \frac{1}{\delta}\lVert f\rVert$. Enfin, $\lVert ABf\rVert \leq \lVert A\rVert\, \lVert Bf\rVert \leq \lVert A\rVert\, \lVert B\rVert\, \lVert f\rVert$.
:::

:::exemple titre="Multiplier par une fonction"
Sur $L^2([0 ; 1])$, soit $(Af)(x) = m(x) f(x)$, avec $m$ continue. Quelle est la norme de $A$ ?

--- solution ---

$\lVert Af\rVert^2 = \int m^2 f^2 \leq M^2\lVert f\rVert^2$, où $M$ est la plus grande valeur de $|m|$. Donc $\lVert A\rVert \leq M$. En prenant $f$ concentrée près du point où $|m|$ vaut $M$, on s'approche de $M$ autant que l'on veut. La norme vaut $M$. C'est une matrice diagonale, avec une infinité de cases.
:::

:::point id=P1 type=nombre reponse="5"
Sur $[0 ; 1]$, $A$ multiplie chaque fonction par $2 + 3x$. Quelle est sa norme ?
:::

## Une matrice avec une infinité de lignes {#S3}

:::definition id=def-noyau titre="Opérateur à noyau"
Soit $k$ une fonction de deux variables. L'**opérateur à noyau** $k$ est $(Kf)(x) = \int k(x, y)\, f(y)\, dy$. C'est la version continue du produit d'une matrice par un vecteur.
:::

:::propriete id=prop-hilbert-schmidt titre="Borne de Hilbert-Schmidt"
Si $\int\int k(x, y)^2\, dx\, dy$ est finie, $K$ est borné, et $\lVert K\rVert^2 \leq \int\int k(x, y)^2\, dx\, dy$.
:::

:::demonstration de=prop-hilbert-schmidt
À $x$ fixé, Cauchy-Schwarz donne $|(Kf)(x)|^2 \leq \int k(x, y)^2\, dy \times \lVert f\rVert^2$. On intègre en $x$.
:::

:::exemple titre="Un noyau de rang 1"
Calculer la norme de $K$ pour $k(x, y) = 6xy$ sur le carré de côté 1.

--- solution ---

$(Kf)(x) = 6x\,\langle y, f\rangle$. Le facteur $\langle y, f\rangle$ vaut au plus $\frac{\lVert f\rVert}{\sqrt{3}}$, et $\lVert 6x\rVert = \frac{6}{\sqrt{3}}$. Donc $\lVert Kf\rVert \leq 2\lVert f\rVert$, avec égalité pour $f(y) = y$. La norme est 2. La borne de Hilbert-Schmidt donne $\sqrt{36 \times \frac{1}{9}} = 2$ : ici, elle est exacte.
:::

:::attention
Des coefficients tous petits ne suffisent pas. Une ligne de matrice infinie remplie de 0,01 n'est même pas définie sur tout $\ell^2$ : la somme $0{,}01 \sum u_n$ peut diverger.
:::

:::point id=P2 type=nombre reponse="2"
Quelle est la norme de l'opérateur de noyau $6xy$ sur $[0 ; 1]$ ?
:::

## Passer de l'autre côté {#S4}

:::definition id=def-adjoint titre="Adjoint"
Si $A$ est borné, son **adjoint** est l'unique opérateur $A^*$ tel que $\langle Af, g\rangle = \langle f, A^* g\rangle$ pour tous $f$ et $g$. Si $A^* = A$, on dit que $A$ est **autoadjoint**.
:::

:::propriete id=prop-adjoint titre="Propriétés de l'adjoint"
$(AB)^* = B^* A^*$, $\lVert A^*\rVert = \lVert A\rVert$, et $\lVert A^* A\rVert = \lVert A\rVert^2$. L'adjoint d'une matrice réelle est sa transposée. Celui du noyau $k(x, y)$ est le noyau $k(y, x)$.
:::

:::demonstration de=prop-adjoint
$\langle ABf, g\rangle = \langle Bf, A^*g\rangle = \langle f, B^*A^*g\rangle$. Pour les normes : $\lVert Af\rVert^2 = \langle f, A^*Af\rangle \leq \lVert A^*A\rVert\, \lVert f\rVert^2$, donc $\lVert A\rVert^2 \leq \lVert A^*A\rVert \leq \lVert A^*\rVert\, \lVert A\rVert$. On en tire $\lVert A\rVert \leq \lVert A^*\rVert$, puis l'égalité, en échangeant les rôles. Toutes les inégalités deviennent des égalités. Pour un noyau, on échange l'ordre des deux intégrales.
:::

:::propriete id=prop-noyau-image titre="Noyau et image"
L'orthogonal de l'image de $A$ est le noyau de $A^*$. Si $u$ rend $\lVert b - Au\rVert$ minimale, alors $A^*(b - Au) = 0$.
:::

:::demonstration de=prop-noyau-image
$g$ est orthogonal à l'image quand $\langle Af, g\rangle = 0$ pour tout $f$, c'est-à-dire $\langle f, A^*g\rangle = 0$ pour tout $f$, soit $A^*g = 0$. Le second point est le théorème de projection : le reste est orthogonal à l'image.
:::

:::attention
En dimension infinie, un opérateur peut ne rien confondre sans tout atteindre. Le décalage $S(u_1, u_2, \dots) = (0, u_1, u_2, \dots)$ conserve toutes les longueurs, et aucune suite n'est envoyée sur $(1, 0, 0, \dots)$. On a $S^*S = I$, mais $SS^* \neq I$.
:::

:::point id=P3 type=nombre reponse="9"
$\lVert A\rVert = 3$. Combien vaut $\lVert A^*A\rVert$ ?
:::

## Quand un petit bruit devient énorme {#S5}

:::propriete id=prop-derivation titre="La dérivation n'est pas bornée"
Sur les fonctions dérivables de $L^2([-\pi ; \pi])$ dont la dérivée est dans $L^2$, la dérivation est linéaire, mais aucun nombre $C$ ne vérifie $\lVert f'\rVert \leq C\lVert f\rVert$ pour toute $f$.
:::

:::demonstration de=prop-derivation
Pour $f(x) = \sin(nx)$, $f'(x) = n\cos(nx)$. Le rapport des normes vaut $n$, aussi grand que l'on veut.
:::

:::python
```python
from math import cos

h = 0.0001
def pente(b, w, x):
    s = cos(x)
    return s + b * w * cos(w * x)

for w in (1, 100, 10000):
    print(w, round(pente(h, w, 0), 4))
```
```sortie
1 1.0001
100 1.01
10000 2.0
```
:::

:::propriete id=prop-regulariser titre="Inverser avec un frein"
Soit $A$ borné, et $\lambda > 0$. La quantité $\lVert Au - b\rVert^2 + \lambda\lVert u\rVert^2$ est minimale pour $u = (A^*A + \lambda I)^{-1}A^*b$. Si $A$ multiplie un coefficient par $d$, on le remultiplie alors par $\frac{d}{d^2 + \lambda}$, qui ne dépasse jamais $\frac{1}{2\sqrt{\lambda}}$.
:::

:::demonstration de=prop-regulariser
On annule la dérivée dans chaque direction $v$ : $\langle Au - b, Av\rangle + \lambda\langle u, v\rangle = 0$, soit $A^*(Au - b) + \lambda u = 0$. L'opérateur $A^*A + \lambda I$ s'inverse, car $\langle (A^*A + \lambda I)u, u\rangle \geq \lambda\lVert u\rVert^2$ : ce point est admis ici en dimension infinie. Pour le plafond, $d^2 + \lambda \geq 2d\sqrt{\lambda}$, puisque $(d - \sqrt{\lambda})^2 \geq 0$.
:::

:::point id=P4 type=nombre reponse="49"
On dérive deux fois $\sin(7x)$. Par combien sa norme est-elle multipliée ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Pourquoi la dimension infinie est-elle plus délicate ? »"
On te demande deux différences avec les matrices, et une conséquence pratique.

--- solution ---

« Première différence : une application linéaire n'est plus automatiquement continue. La dérivation multiplie la fréquence $n$ par $n$, sans plafond. Deuxième différence : ne rien confondre ne suffit plus pour tout atteindre, et le décalage d'une suite le montre. La conséquence se voit quand on inverse un flou. L'inverse existe sur le papier, mais il amplifie le bruit de mesure. On choisit donc une réponse stable, un peu biaisée, avec un terme $\lambda$. C'est exactement la régression ridge. »
:::

## Récapitulatif {#S7}

:::resume
- Norme : le plus grand allongement.
- Borné et continu : la même chose.
- Noyau : une matrice à deux variables continues.
- Adjoint : la transposée.
- Reste des moindres carrés : dans le noyau de $A^*$.
- Dérivation : pas bornée.
- Inverser un lissage : amplifier le bruit, sauf avec un frein.
:::

:::references
- [mit-18-102-notes] couvre : les opérateurs bornés (séance 2), l'adjoint (séance 18), les opérateurs de rang fini (séance 19).
- [mit-18-102] couvre : la page du cours, avec les vidéos des séances.
:::
