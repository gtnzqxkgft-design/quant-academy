## Combien de colliers différents ? {#S1}

:::presentation
Avec quatre perles noires ou blanches, on peut faire 16 dessins, mais seulement 6 colliers différents, parce qu'un collier tourne. Compter des objets « à une symétrie près » est une question qui revient partout : molécules, parties de jeu, circuits. Il faut faire agir un groupe sur les dessins, puis compter ses orbites. La formule tient en une ligne : le nombre d'orbites est une moyenne.
:::

:::objectifs
- Trouver l'orbite d'un point sous l'action d'un groupe.
- Relier la taille d'une orbite à celle du stabilisateur.
- Démontrer et utiliser la formule de Burnside.
- Compter des colliers, et retrouver le théorème de Fermat.
:::

## Le même, vu autrement {#S2}

:::definition id=def-action titre="Action d'un groupe"
Un groupe $G$ **agit** sur un ensemble $X$ si, à chaque $g$ de $G$ et chaque $x$ de $X$, on associe un point $g \cdot x$ de $X$, de sorte que $e \cdot x = x$ et $g \cdot (h \cdot x) = (gh) \cdot x$.
:::

:::definition id=def-orbite titre="Orbite"
L'**orbite** de $x$ est l'ensemble des points $g \cdot x$, quand $g$ parcourt $G$. Si $X$ n'a qu'une seule orbite, l'action est **transitive**.
:::

:::propriete id=prop-partition titre="Les orbites rangent l'ensemble"
« Être dans la même orbite » est une relation d'équivalence. Les orbites couvrent donc $X$, et deux orbites sont égales ou sans point commun.
:::

:::demonstration de=prop-partition
$x = e \cdot x$ : chaque point est dans sa propre orbite. Si $y = g \cdot x$, alors $g^{-1} \cdot y = (g^{-1}g) \cdot x = x$ : la relation est symétrique. Si $y = g \cdot x$ et $z = h \cdot y$, alors $z = (hg) \cdot x$ : elle est transitive.
:::

:::exemple titre="Le morpion"
Les 8 symétries du carré agissent sur les 9 cases du morpion. Quelles sont les orbites ?

--- solution ---

Les quatre coins, les quatre milieux de bord, et le centre. Trois orbites, de tailles 4, 4 et 1. Il y a donc trois premiers coups, à une symétrie près.
:::

:::attention
À la différence des classes d'un sous-groupe, les orbites n'ont pas toutes la même taille.
:::

:::point id=P1 type=nombre reponse="3" unite="orbites"
Sur l'horloge à 12 heures, on peut avancer de 3, de 6 ou de 9 heures, ou ne pas bouger. En combien d'orbites les heures se rangent-elles ?
:::

## Ceux qui ne bougent pas {#S3}

:::definition id=def-stabilisateur titre="Stabilisateur"
Le **stabilisateur** de $x$ est l'ensemble $S_x$ des $g$ de $G$ tels que $g \cdot x = x$. C'est un sous-groupe de $G$ : si $g$ et $h$ laissent $x$ en place, $gh^{-1}$ aussi.
:::

:::propriete id=prop-orbite titre="Orbite et stabilisateur"
Si $G$ est fini, la taille de $G$ est le produit de la taille de l'orbite de $x$ par la taille de son stabilisateur. En particulier, la taille d'une orbite divise celle de $G$.
:::

:::demonstration de=prop-orbite
$g \cdot x = h \cdot x$ équivaut à $(h^{-1}g) \cdot x = x$, donc à : $h^{-1}g$ est dans $S_x$, donc à : $g$ et $h$ sont dans la même classe $hS_x$. À chaque point de l'orbite correspond ainsi une classe de $S_x$, et une seule. Le nombre de points de l'orbite est le nombre de classes, c'est-à-dire $\dfrac{|G|}{|S_x|}$, d'après Lagrange.
:::

:::exemple titre="Les rotations du cube"
Combien de rotations ramènent un cube à sa place ?

--- solution ---

On regarde un coin. Son orbite a 8 points. Son stabilisateur a 3 éléments : les rotations autour de la grande diagonale. Il y a donc $8 \times 3 = 24$ rotations. On vérifie avec les faces : $6 \times 4 = 24$, et avec les arêtes : $12 \times 2 = 24$.
:::

:::point id=P2 type=nombre reponse="4" unite="gestes"
Un groupe a 24 éléments. L'orbite de $x$ a 6 points. Combien de gestes laissent $x$ en place ?
:::

## Une moyenne qui compte {#S4}

:::propriete id=prop-burnside titre="Formule de Burnside"
Soit $G$ un groupe fini qui agit sur un ensemble fini $X$. On note $F_g$ le nombre de points que $g$ laisse en place. Le nombre d'orbites est la moyenne des $F_g$ : $\dfrac{1}{|G|} \sum_{g} F_g$.
:::

:::demonstration de=prop-burnside
On compte de deux façons les couples $(g, x)$ tels que $g \cdot x = x$.

**Geste par geste** : pour $g$ fixé, il y en a $F_g$. Le total est $\sum_g F_g$.

**Point par point** : pour $x$ fixé, il y en a $|S_x|$, c'est-à-dire $|G|$ divisé par la taille de l'orbite de $x$. Dans une orbite à $t$ points, chacun donne donc $\dfrac{|G|}{t}$, et l'orbite entière donne $|G|$.

Le total est donc $|G|$ fois le nombre d'orbites. On divise par $|G|$.
:::

Le nom est trompeur. Burnside a mis la formule dans son livre de 1897 en l'attribuant à Frobenius, et Cauchy en avait déjà une version en 1845. Un article de 1979 porte ce titre : « Un lemme qui n'est pas de Burnside ».

:::exemple titre="Quatre perles, deux couleurs"
Vérifier qu'il y a 6 colliers.

--- solution ---

Zéro cran laisse 16 dessins en place. Un cran : 2. Deux crans : 4. Trois crans : 2. La somme est 24, et $24 \div 4 = 6$.
:::

:::point id=P3 type=nombre reponse="5" unite="orbites"
Un groupe à 6 éléments agit sur des dessins. La somme de tous les points fixes est 30. Combien y a-t-il d'orbites ?
:::

## Des perles sur un fil {#S5}

:::propriete id=prop-colliers titre="Ce qu'une rotation laisse en place"
Un collier a $n$ perles, et chaque perle a l'une de $c$ couleurs. La rotation de $k$ crans laisse en place $c^d$ dessins, où $d$ est le plus grand diviseur commun de $n$ et $k$.
:::

:::demonstration de=prop-colliers
Un dessin est inchangé si chaque perle a la couleur de celle qui vient prendre sa place, $k$ crans plus loin. Toutes les perles d'une même orbite de la rotation ont donc la même couleur, et deux orbites sont libres l'une de l'autre. Sur l'horloge à $n$ heures, l'ordre de $k$ est $\dfrac{n}{d}$ : chaque orbite a $\dfrac{n}{d}$ perles, et il y a $d$ orbites. Cela fait $c^d$ choix.
:::

:::propriete id=prop-premier titre="Un nombre premier de perles"
Si $p$ est premier, le nombre de colliers à $p$ perles et $c$ couleurs, à une rotation près, est $\dfrac{c^p + (p-1)c}{p}$. En particulier, $p$ divise $c^p - c$.
:::

:::demonstration de=prop-premier
La rotation nulle laisse $c^p$ dessins. Pour $k$ entre 1 et $p-1$, le diviseur commun de $p$ et $k$ est 1 : il reste $c$ dessins. La formule de Burnside donne le premier résultat. Ce nombre est entier, donc $p$ divise $c^p + (p-1)c = (c^p - c) + pc$, et $p$ divise $c^p - c$. C'est le petit théorème de Fermat.
:::

:::python
```python
from math import gcd

def colliers(n, c):
    s = 0
    for k in range(n):
        s = s + c ** gcd(n, k)
    return s // n

print([colliers(n, 2) for n in range(1, 9)])
```
```sortie
[2, 3, 4, 6, 8, 14, 20, 36]
```
:::

:::point id=P4 type=nombre reponse="9" unite="dessins"
Un collier de 10 perles, 3 couleurs. Combien de dessins ne changent pas quand on tourne de 4 crans ?
:::

## Comme à l'oral {#S6}

:::exemple titre="Un geste sans point fixe"
Un groupe agit sur un ensemble d'au moins deux points, avec une seule orbite. Montre qu'un geste déplace tous les points.

--- solution ---

La moyenne des points fixes est le nombre d'orbites : 1. Le neutre laisse en place au moins deux points. Si tous les autres gestes en laissaient au moins un, la moyenne dépasserait 1. Donc un geste au moins n'en laisse aucun.
:::

## Récapitulatif {#S7}

:::resume
- Orbite : les points atteints. Stabilisateur : les gestes sans effet.
- Groupe = orbite × stabilisateur.
- Les orbites n'ont pas toutes la même taille.
- Nombre d'orbites = moyenne des points fixes.
- Tourner de $k$ crans laisse $c^d$ dessins.
- $p$ premier : on retrouve Fermat.
:::

:::references
- [burnside-eom] couvre : la formule, et son histoire.
- [mit-18-703] couvre : les actions de groupe.
:::
