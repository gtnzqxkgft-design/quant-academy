## Quatre solutions au lieu de deux {#S1}

:::presentation
Sur l'horloge à 8 heures, l'équation $x^2 = 1$ a quatre solutions. Une règle que l'on croyait universelle ne l'était pas. Ce chapitre ajoute la multiplication à l'addition : on obtient un **anneau**. On y apprend à diviser des polynômes comme des nombres, à reconnaître les ensembles que l'on a le droit d'oublier, les **idéaux**, et à fabriquer de nouveaux nombres en les oubliant.
:::

:::objectifs
- Trouver des diviseurs de zéro et des inverses sur une horloge.
- Faire une division euclidienne de polynômes.
- Reconnaître un idéal, et trouver son générateur.
- Calculer dans un quotient, et dire si c'est un corps.
:::

## Deux lois à la fois {#S2}

:::definition id=def-anneau titre="Anneau"
Un **anneau** est un ensemble muni de deux lois : une addition, qui en fait un groupe commutatif, et une multiplication associative, qui a un neutre noté 1, et telle que $a(b + c) = ab + ac$ et $(b + c)a = ba + ca$. Dans tout le chapitre, sauf pour les matrices, la multiplication est commutative.
:::

:::definition id=def-corps titre="Inversible, diviseur de zéro, corps"
Un élément $a$ est **inversible** s'il existe $b$ tel que $ab = 1$. Un élément $a \ne 0$ est un **diviseur de zéro** s'il existe $b \ne 0$ tel que $ab = 0$. Un **corps** est un anneau commutatif, où $1 \ne 0$, et où tout élément non nul est inversible.
:::

:::propriete id=prop-corps titre="Quand une horloge est un corps"
$\mathbb{Z}/n\mathbb{Z}$ est un corps si et seulement si $n$ est premier.
:::

:::demonstration de=prop-corps
Un inversible n'est jamais un diviseur de zéro : si $ab = 0$ et si $a$ a un inverse, alors $b = a^{-1}ab = 0$.

Si $n = ab$ avec $a$ et $b$ entre 2 et $n - 1$, alors $a$ et $b$ sont des diviseurs de zéro, donc ils n'ont pas d'inverse : ce n'est pas un corps.

Si $n$ est premier et si $a$ est entre 1 et $n - 1$, le plus grand diviseur commun de $a$ et $n$ est 1. L'algorithme d'Euclide donne $u$ et $v$ tels que $au + nv = 1$. Sur l'horloge, $au = 1$.
:::

:::exemple titre="Quatre racines de 1"
Résoudre $x^2 = 1$ sur l'horloge à 8 heures, puis à 7 heures.

--- solution ---

Sur 8 heures : $1$, $9 = 1$, $25 = 1$, $49 = 1$. Les solutions sont 1, 3, 5 et 7.

Sur 7 heures, c'est un corps : $(x - 1)(x + 1) = 0$ donne $x = 1$ ou $x = -1 = 6$. Deux solutions seulement.
:::

:::point id=P1 type=nombre reponse="3" unite="nombres"
Sur l'horloge à 12 heures, combien de nombres non nuls $a$ vérifient $4a = 0$ ?
:::

## Diviser un polynôme {#S3}

On note $K[X]$ l'anneau des polynômes à coefficients dans un corps $K$.

:::propriete id=prop-division titre="Division euclidienne"
Soit $P$ et $D$ dans $K[X]$, avec $D \ne 0$. Il existe un unique couple $(Q, R)$ de polynômes tel que $P = DQ + R$, avec $R$ nul ou de degré plus petit que celui de $D$.
:::

:::demonstration de=prop-division
**Existence.** Si $P$ est nul ou de degré plus petit que $D$, on prend $Q = 0$ et $R = P$. Sinon, soit $aX^n$ le terme de plus haut degré de $P$, et $bX^m$ celui de $D$. Comme $K$ est un corps, on peut former $P - \dfrac{a}{b}X^{n-m}D$, dont le degré est plus petit que $n$. On recommence avec ce polynôme. Le degré baisse à chaque étape, donc on s'arrête.

**Unicité.** Si $DQ + R = DQ' + R'$, alors $D(Q - Q') = R' - R$. À droite, le degré est plus petit que celui de $D$. À gauche, si $Q \ne Q'$, il est au moins égal à celui de $D$. Donc $Q = Q'$, puis $R = R'$.
:::

:::propriete id=prop-reste titre="Reste et racines"
Le reste de la division de $P$ par $X - a$ est $P(a)$. Donc $X - a$ divise $P$ si et seulement si $P(a) = 0$. Un polynôme non nul de degré $n$, à coefficients dans un corps, a au plus $n$ racines.
:::

:::demonstration de=prop-reste
$P = (X - a)Q + R$, avec $R$ constant. En $a$, on lit $P(a) = R$.

Pour les racines, on raisonne par récurrence sur $n$. Un polynôme constant non nul n'a pas de racine. Si $P$, de degré $n$, a une racine $a$, alors $P = (X - a)Q$, avec $Q$ de degré $n - 1$. Une autre racine $b$ vérifie $(b - a)Q(b) = 0$, et $b - a \ne 0$. Comme il n'y a pas de diviseur de zéro, $Q(b) = 0$. Or $Q$ a au plus $n - 1$ racines.
:::

:::exemple titre="Une division posée"
Diviser $X^3 + 4X^2 - 3X + 2$ par $X - 2$.

--- solution ---

1. $X^2(X - 2) = X^3 - 2X^2$. Il reste $6X^2 - 3X + 2$.
2. $6X(X - 2) = 6X^2 - 12X$. Il reste $9X + 2$.
3. $9(X - 2) = 9X - 18$. Il reste 20.

$Q = X^2 + 6X + 9$ et $R = 20$. En 2, le polynôme vaut $8 + 16 - 6 + 2 = 20$.
:::

:::point id=P2 type=nombre reponse="9"
Quel est le reste de la division de $X^3 - 2X + 5$ par $X - 2$ ?
:::

## Ce qui absorbe tout {#S4}

:::definition id=def-ideal titre="Idéal"
Un **idéal** $I$ d'un anneau commutatif $A$ est un sous-groupe pour l'addition tel que, pour tout $x$ de $I$ et tout $a$ de $A$, le produit $ax$ est dans $I$. Les multiples d'un élément $d$ forment un idéal, noté $(d)$.
:::

:::propriete id=prop-principal titre="Un seul générateur"
Tout idéal de $\mathbb{Z}$ est l'ensemble des multiples d'un entier. Tout idéal de $K[X]$ est l'ensemble des multiples d'un polynôme.
:::

:::demonstration de=prop-principal
Soit $I$ un idéal non nul de $K[X]$. On y choisit un polynôme non nul $D$ de plus petit degré. Soit $P$ dans $I$. On écrit $P = DQ + R$. Alors $R = P - DQ$ est dans $I$. S'il n'était pas nul, son degré serait plus petit que celui de $D$, ce qui contredit le choix de $D$. Donc $R = 0$, et $P$ est un multiple de $D$.

Pour $\mathbb{Z}$, on remplace « de plus petit degré » par « strictement positif, le plus petit ».
:::

En particulier, les nombres $ax + by$, avec $x$ et $y$ entiers, sont les multiples du plus grand diviseur commun de $a$ et $b$.

:::attention
Ce théorème utilise la division avec reste. Dans l'anneau des polynômes à coefficients entiers, l'idéal formé des polynômes dont le terme constant est pair n'est pas l'ensemble des multiples d'un seul polynôme.
:::

:::point id=P3 type=nombre reponse="6"
Les nombres $12x + 18y$, avec $x$ et $y$ entiers, sont les multiples de quel nombre ?
:::

## Décider que $X^2 = -1$ {#S5}

:::definition id=def-quotient titre="Anneau quotient"
Soit $I$ un idéal de $A$. Les classes $a + I$ forment un anneau, noté $A/I$, avec $(a + I) + (b + I) = (a + b) + I$ et $(a + I)(b + I) = ab + I$.
:::

La multiplication ne dépend pas du choix des représentants : si $x$ et $y$ sont dans $I$, alors $(a + x)(b + y) = ab + (ay + xb + xy)$, et la parenthèse est dans $I$, parce que $I$ absorbe les produits.

:::propriete id=prop-irreductible titre="Quand le quotient est un corps"
Soit $D$ un polynôme de $K[X]$, de degré au moins 1. L'anneau $K[X]/(D)$ est un corps si et seulement si $D$ est **irréductible**, c'est-à-dire s'il ne s'écrit pas comme un produit de deux polynômes de degrés plus petits.
:::

:::demonstration de=prop-irreductible
Si $D = AB$, avec $A$ et $B$ de degrés plus petits que $D$, leurs classes ne sont pas nulles, et leur produit l'est. Il y a des diviseurs de zéro : ce n'est pas un corps.

Si $D$ est irréductible, soit $P$ un polynôme qui n'est pas un multiple de $D$. L'idéal formé des $PU + DV$ est l'ensemble des multiples d'un polynôme $E$. Comme $E$ divise $D$, qui est irréductible, $E$ est une constante, ou une constante fois $D$. Le second cas est exclu, car $E$ divise $P$. Donc $E$ est une constante non nulle, et il existe $U$ et $V$ tels que $PU + DV = 1$. Dans le quotient, la classe de $U$ est l'inverse de celle de $P$.
:::

:::exemple titre="Les nombres complexes"
Que donne $\mathbb{R}[X]/(X^2 + 1)$ ?

--- solution ---

$X^2 + 1$ n'a pas de racine réelle. Il est de degré 2, donc il est irréductible, et le quotient est un corps. Chaque classe contient un seul polynôme $a + bX$, le reste de la division. Comme $X^2 = -1$, on a $(a + bX)(c + dX) = (ac - bd) + (ad + bc)X$. C'est le corps des nombres complexes, où $i$ est la classe de $X$.
:::

:::python
```python
def produit(p, q):
    a, b = p
    c, d = q
    return [a * c - b * d, a * d + b * c]

print(produit([3, 2], [1, 4]))
print(produit([0, 1], [0, 1]))
```
```sortie
[-5, 14]
[-1, 0]
```
:::

:::point id=P4 type=nombre reponse="-4"
On oublie les multiples de $X^2 + 1$. Dans $(2 + 3X)(1 + 2X)$, quel est le terme sans $X$ ?
:::

## Comme à l'oral {#S6}

:::exemple titre="Un corps à neuf éléments"
Construis un corps à neuf éléments.

--- solution ---

On part de l'horloge à 3 heures, qui est un corps. $X^2 + 1$ y prend les valeurs 1, 2 et 2 : il n'a pas de racine. Étant de degré 2, il est irréductible. Le quotient est donc un corps. Ses éléments sont les $a + bX$, avec trois choix pour $a$ et trois pour $b$ : il y en a neuf.
:::

## Récapitulatif {#S7}

:::resume
- Anneau : deux lois. Corps : on peut diviser.
- Une horloge est un corps quand $n$ est premier.
- Reste par $X - a$ : c'est $P(a)$.
- Dans un corps, pas plus de racines que le degré.
- Un idéal absorbe les produits.
- $K[X]/(D)$ est un corps quand $D$ est irréductible.
:::

:::references
- [mit-18-703] couvre : anneaux, idéaux, anneaux euclidiens et anneaux de polynômes.
:::
