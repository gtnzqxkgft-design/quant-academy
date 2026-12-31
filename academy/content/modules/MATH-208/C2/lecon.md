## Douze œufs, des boîtes de cinq {#S1}

:::presentation
On ne range pas douze œufs dans des boîtes de cinq toutes pleines. Un groupe de douze éléments ne contient pas non plus de sous-groupe à cinq éléments, et la raison est la même : un groupe se découpe en paquets égaux. C'est le **théorème de Lagrange**. On en tire le petit théorème de Fermat, qui permet de calculer des puissances énormes à la main.
:::

:::objectifs
- Reconnaître un sous-groupe, avec un seul test.
- Découper un groupe en classes, et les compter.
- Démontrer le théorème de Lagrange, et l'utiliser pour interdire.
- Calculer une grande puissance avec le petit théorème de Fermat.
:::

## Un groupe dans un groupe {#S2}

:::definition id=def-sousgroupe titre="Sous-groupe"
Une partie $H$ d'un groupe $G$ est un **sous-groupe** si c'est un groupe pour la même loi. Autrement dit : $H$ contient $e$, et si $a$ et $b$ sont dans $H$, alors $ab$ et $a^{-1}$ aussi.
:::

:::propriete id=prop-test titre="Le test en une ligne"
Une partie non vide $H$ de $G$ est un sous-groupe si et seulement si, pour tous $a$ et $b$ de $H$, l'élément $ab^{-1}$ est dans $H$.
:::

:::demonstration de=prop-test
Si $H$ est un sous-groupe, $b^{-1}$ est dans $H$, donc $ab^{-1}$ aussi.

Réciproquement, supposons le test vérifié. $H$ n'est pas vide : prenons $a$ dans $H$. Avec $b = a$, on obtient $aa^{-1} = e$ dans $H$. Avec $e$ et $b$, on obtient $eb^{-1} = b^{-1}$ dans $H$, pour tout $b$ de $H$. Enfin, si $a$ et $b$ sont dans $H$, alors $b^{-1}$ aussi, et le test appliqué à $a$ et $b^{-1}$ donne $a(b^{-1})^{-1} = ab$ dans $H$.
:::

:::definition id=def-engendre titre="Sous-groupe engendré par un élément"
Les puissances de $a$, positives, nulles et négatives, forment un sous-groupe, noté $\langle a \rangle$. Si $a$ est d'ordre fini $n$, il a exactement $n$ éléments : $e, a, a^2, \ldots, a^{n-1}$.
:::

Ces $n$ éléments sont bien différents. Si $a^i = a^j$ avec $0 \le j < i < n$, alors $a^{i-j} = e$ avec $0 < i - j < n$, ce qui contredit la définition de l'ordre.

:::point id=P1 type=nombre reponse="3" unite="éléments"
Horloge à 18 heures, avec l'addition. Combien d'éléments a le sous-groupe des multiples de 6 ?
:::

## Des paquets de même taille {#S3}

:::definition id=def-classe titre="Classe à gauche"
Soit $H$ un sous-groupe de $G$, et $a$ un élément de $G$. La **classe** de $a$ est l'ensemble $aH$ des produits $ah$, où $h$ parcourt $H$. Avec une addition, elle s'écrit $a + H$. Le nombre de classes différentes s'appelle l'**indice** de $H$, noté $[G : H]$.
:::

:::exemple titre="Quatre étages"
$G$ est l'horloge à 12 heures, et $H = \{0, 4, 8\}$. Donner toutes les classes.

--- solution ---

$H = \{0, 4, 8\}$, $1 + H = \{1, 5, 9\}$, $2 + H = \{2, 6, 10\}$, $3 + H = \{3, 7, 11\}$. Ensuite, $4 + H = \{4, 8, 0\} = H$, et tout recommence. Il y a quatre classes de trois éléments, et $4 \times 3 = 12$.
:::

:::propriete id=prop-classes titre="Les classes rangent le groupe"
Les classes de $H$ couvrent $G$. Deux classes sont égales ou n'ont aucun élément commun. Chaque classe a autant d'éléments que $H$.
:::

:::demonstration de=prop-classes
**Elles couvrent.** Comme $e$ est dans $H$, l'élément $a = ae$ est dans $aH$.

**Elles ne se chevauchent pas.** Supposons que $aH$ et $bH$ ont un élément commun : $ah = bk$, avec $h$ et $k$ dans $H$. Alors $a = b(kh^{-1})$. Pour tout $x$ de $H$, $ax = b(kh^{-1}x)$, et $kh^{-1}x$ est dans $H$ : donc $aH$ est contenu dans $bH$. En échangeant les rôles, $bH$ est contenu dans $aH$. Les deux classes sont égales.

**Même taille.** L'application qui envoie $h$ sur $ah$ va de $H$ vers $aH$, et atteint tout $aH$. Si $ah = ah'$, on simplifie : $h = h'$. C'est donc une bijection.
:::

:::attention
Une classe autre que $H$ ne contient pas $e$ : ce n'est pas un sous-groupe. Et dans un groupe non commutatif, la classe à gauche $aH$ et la classe à droite $Ha$ peuvent être différentes.
:::

:::point id=P2 type=nombre reponse="5" unite="classes"
Un groupe a 20 éléments, et un de ses sous-groupes en a 4. Combien y a-t-il de classes ?
:::

## La taille divise {#S4}

:::propriete id=prop-lagrange titre="Théorème de Lagrange"
Si $H$ est un sous-groupe d'un groupe fini $G$, le nombre d'éléments de $H$ divise celui de $G$.
:::

:::demonstration de=prop-lagrange
Les classes de $H$ couvrent $G$, sans se chevaucher, et chacune a $|H|$ éléments. En comptant classe par classe : $|G| = [G : H] \times |H|$.
:::

Trois conséquences, chacune en une ligne :

- L'ordre d'un élément divise la taille du groupe, car c'est la taille de $\langle a \rangle$.
- Si $G$ a $N$ éléments, alors $a^N = e$ pour tout $a$, car l'ordre de $a$ divise $N$.
- Un groupe dont la taille est un nombre premier est cyclique : un élément $a \ne e$ a un ordre qui divise $p$ et qui n'est pas 1.

:::attention
Le théorème interdit, il ne promet rien. Les 12 rotations d'un tétraèdre forment un groupe qui n'a pas de sous-groupe à 6 éléments, alors que 6 divise 12.
:::

:::point id=P3 type=nombre reponse="4" unite="tailles"
Un groupe a 15 éléments. Combien de tailles différentes le théorème de Lagrange autorise-t-il pour un sous-groupe ?
:::

## Une puissance énorme, sans calculer {#S5}

:::propriete id=prop-multiplicatif titre="Le groupe des nombres non nuls"
Si $p$ est premier, les nombres $1, 2, \ldots, p-1$ forment un groupe pour la multiplication sur l'horloge à $p$ heures.
:::

:::demonstration de=prop-multiplicatif
**On reste dedans.** Si $p$ divisait $ab$, il diviserait $a$ ou $b$, car il est premier. Or $a$ et $b$ sont entre 1 et $p - 1$. Donc le reste de $ab$ n'est pas 0.

**Associativité et neutre.** Ils viennent des entiers : le neutre est 1.

**Inverse.** L'application qui envoie $x$ sur $ax$ va de l'ensemble $\{1, \ldots, p-1\}$ dans lui-même. Si $ax$ et $ay$ ont le même reste, $p$ divise $a(x - y)$, donc $p$ divise $x - y$, donc $x = y$. Cette application ne confond jamais deux éléments d'un ensemble fini : elle atteint tout, et en particulier 1.
:::

:::propriete id=prop-fermat titre="Petit théorème de Fermat"
Si $p$ est premier et ne divise pas $a$, alors $a^{p-1}$ a pour reste 1 dans la division par $p$.
:::

:::demonstration de=prop-fermat
Le reste de $a$ est un élément du groupe précédent, qui a $p - 1$ éléments. D'après Lagrange, un élément élevé à la puissance $p - 1$ donne le neutre, c'est-à-dire 1.
:::

:::exemple titre="$2^{100}$, sur 13 heures"
Calculer le reste de $2^{100}$ dans la division par 13.

--- solution ---

1. Fermat : $2^{12}$ a pour reste 1.
2. On range l'exposant : $100 = 8 \times 12 + 4$, donc $2^{100} = (2^{12})^8 \times 2^4$.
3. Il reste $2^4 = 16$, dont le reste est 3.
:::

:::attention
La réciproque est fausse. $2^{340}$ a pour reste 1 dans la division par 341, et pourtant $341 = 11 \times 31$.
:::

:::point id=P4 type=nombre reponse="2"
Que vaut $3^{20}$ sur l'horloge à 7 heures, avec la multiplication ?
:::

## Comme à l'oral {#S6}

:::exemple titre="Un groupe où chaque carré vaut $e$"
Dans un groupe, $a^2 = e$ pour tout $a$. Montre qu'il est commutatif.

--- solution ---

Soit $a$ et $b$ deux éléments. L'élément $ab$ vérifie aussi $(ab)^2 = e$, c'est-à-dire $abab = e$. On multiplie à gauche par $a$ : $bab = a$. On multiplie à droite par $b$ : $ba = ab$. Si le groupe est fini, on peut même montrer que son nombre d'éléments est une puissance de 2. Le matelas en a quatre.
:::

## Récapitulatif {#S7}

:::resume
- Test : $H$ non vide, et $ab^{-1}$ reste dans $H$.
- Les classes ont toutes la taille de $H$.
- Lagrange : la taille de $H$ divise celle de $G$.
- L'ordre d'un élément divise la taille du groupe.
- Taille première : groupe cyclique.
- Fermat : $a^{p-1}$ donne 1. On range l'exposant par $p - 1$.
:::

:::references
- [conrad-coset] couvre : les classes, le théorème de Lagrange et ses applications.
- [mit-18-703] couvre : sous-groupes et classes, avec exercices.
:::
