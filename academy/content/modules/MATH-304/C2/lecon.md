## La machine invisible {#S1}

:::presentation
Le chapitre 1 mesurait ce qui sort ou ce qui tourne en un point. Celui-ci additionne ces effets sur un volume entier ou sur une surface entière. Deux théorèmes disent alors la même chose : pour connaître le total à l'intérieur, il suffit de mesurer sur le bord.
:::

:::objectifs
- Calculer une circulation le long d'un chemin.
- Calculer un flux à travers une surface.
- Utiliser et vérifier le théorème de flux-divergence.
- Utiliser et vérifier le théorème de Stokes.
:::

## Le long d'un chemin {#S2}

:::definition id=def-circulation titre="Circulation"
Un chemin $C$ est décrit par une position $\vec{r}(t)$, pour $t$ allant de $a$ à $b$. La circulation du champ $\vec{F}$ le long de $C$ est
$$\int_C \vec{F} \cdot \mathrm{d}\vec{r} = \int_a^b \vec{F}(\vec{r}(t)) \cdot \vec{r}\,'(t) \, \mathrm{d}t.$$
Quand $\vec{F}$ est une force, c'est son travail.
:::

:::exemple titre="Une parabole"
$\vec{F} = (y \,; 2x)$, sur la courbe $(t \,; t^2)$, de $t = 0$ à $t = 3$.

--- solution ---

La vitesse est $(1 \,; 2t)$, et la force $(t^2 \,; 2t)$. Leur produit scalaire vaut $5t^2$, et $\int_0^3 5t^2 \, \mathrm{d}t = 45$.
:::

:::attention
Parcouru à l'envers, un chemin donne la circulation opposée. Et deux chemins différents entre les mêmes points donnent, en général, deux résultats différents.
:::

:::point id=P1 type=nombre reponse="10" unite="J"
$\vec{F} = (3 \,; 2)$ en newtons, déplacement $(4 \,; -1)$ en mètres. Quel est le travail ?
:::

## À travers une surface {#S3}

:::definition id=def-flux titre="Flux"
Le flux d'un champ $\vec{v}$ à travers une surface $S$ est
$$\int_S \vec{v} \cdot \vec{n} \, \mathrm{d}A,$$
où $\vec{n}$ est un vecteur de longueur 1, perpendiculaire à la surface. Pour une surface fermée, $\vec{n}$ pointe vers l'extérieur.
:::

Si $\vec{v}$ est la vitesse d'un fluide, le flux est le volume qui traverse la surface chaque seconde. Un vent constant a un flux total nul à travers une surface fermée : il ressort autant d'air qu'il en entre.

:::point id=P2 type=nombre reponse="10"
$\vec{v} = (2 \,; 3 \,; 5)$ en mètres par seconde. Quel débit traverse une plaque horizontale de 2 mètres carrés, en mètres cubes par seconde ?
:::

## Du volume à son bord {#S4}

:::propriete id=thm-fluxdiv titre="Théorème de flux-divergence"
Soit $V$ un volume borné, de surface $S$, et $\vec{v}$ un champ dont les dérivées sont continues dans $V$ et sur $S$. Alors
$$\int_S \vec{v} \cdot \vec{n} \, \mathrm{d}A = \int_V \operatorname{div} \vec{v} \, \mathrm{d}V.$$
:::

:::demonstration de=thm-fluxdiv
Voici l'idée, pour un volume découpé en petites boîtes. Le flux sortant d'une boîte vaut environ sa divergence fois son volume : c'est la propriété du chapitre 1. On additionne toutes les boîtes. Sur une paroi commune, ce qui sort de l'une entre dans l'autre : ces flux s'annulent. Il ne reste que les parois du bord. Quand les boîtes deviennent minuscules, la somme devient l'intégrale.
:::

:::exemple titre="Vérification sur un cube"
$\vec{v} = (x^2 \,; 0 \,; 0)$, cube de côté 2 avec un sommet à l'origine.

--- solution ---

Par le bord : seule la face $x = 2$ compte, avec $4 \times 4 = 16$. Par l'intérieur : la divergence vaut $2x$, et $4 \times \int_0^2 2x \, \mathrm{d}x = 16$.
:::

:::point id=P3 type=nombre reponse="30"
La divergence de $\vec{v} = (2x \,; 4y \,; 1)$ est constante. Quel flux sort d'un volume de 5 mètres cubes ?
:::

## De la surface à son contour {#S5}

:::propriete id=thm-stokes titre="Théorème de Stokes"
Soit $S$ une surface bordée par une boucle $C$, et $\vec{v}$ un champ dont les dérivées sont continues sur $S$. Alors
$$\int_C \vec{v} \cdot \mathrm{d}\vec{r} = \int_S \operatorname{rot} \vec{v} \cdot \vec{n} \, \mathrm{d}A.$$
Dans un plan, on parcourt $C$ dans le sens inverse des aiguilles d'une montre, et on intègre $\dfrac{\partial v_y}{\partial x} - \dfrac{\partial v_x}{\partial y}$. C'est la formule de Green.
:::

:::demonstration de=thm-stokes
On la montre pour un rectangle du plan, $0 \leq x \leq L$ et $0 \leq y \leq M$. Les deux côtés verticaux donnent $\int_0^M \left(v_y(L, y) - v_y(0, y)\right) \mathrm{d}y$, c'est-à-dire l'intégrale de $\dfrac{\partial v_y}{\partial x}$ sur le rectangle. Les deux côtés horizontaux donnent, de même, celle de $-\dfrac{\partial v_x}{\partial y}$. Pour une autre surface, on la découpe en petits morceaux : les circulations sur les bords communs s'annulent.
:::

:::propriete id=prop-conservatif titre="Forces conservatives"
Si $\vec{F} = \nabla f$, son travail de A à B vaut $f(B) - f(A)$. Il ne dépend pas du chemin, et il est nul sur une boucle.
:::

:::demonstration de=prop-conservatif
Le long du chemin, $\nabla f(\vec{r}(t)) \cdot \vec{r}\,'(t)$ est la dérivée de $f(\vec{r}(t))$, par la règle de la chaîne. Son intégrale est la différence des valeurs aux deux bouts.
:::

:::point id=P4 type=nombre reponse="12"
$\vec{v} = (y \,; 5x)$. Quelle est sa circulation autour d'une surface plane de 3 mètres carrés, dans le sens inverse des aiguilles d'une montre ?
:::

## Comme en examen {#S6}

:::exemple titre="Pourquoi la gravité est en 1/r²"
Une masse est au centre d'une sphère de rayon $r$. Hors de la masse, la divergence du champ de gravité est nulle.

--- solution ---

Le flux est donc le même à travers toutes les sphères centrées sur la masse. Par symétrie, le champ a la même force $g(r)$ sur toute la sphère, dont l'aire est $4 \pi r^2$. Le produit $4 \pi r^2 g(r)$ est constant : $g(r)$ est proportionnel à $\dfrac{1}{r^2}$. Dans une coquille creuse, la sphère n'entoure aucune masse : le champ y est nul.
:::

:::attention
Le théorème de Stokes demande un champ régulier sur **toute** la surface. Autour d'un fil électrique, le champ magnétique n'est pas défini sur le fil : c'est là que se cache la circulation.
:::

## Récapitulatif {#S7}

:::resume
- Circulation : la composante le long du chemin, additionnée.
- Flux : la composante perpendiculaire à la surface, additionnée.
- Flux sortant d'un volume : l'intégrale de la divergence.
- Circulation sur une boucle : l'intégrale du rotationnel.
- Force gradient : seules les extrémités comptent.
:::

:::references
- [mit-18-02] couvre : les circulations, les flux, la formule de Green, le théorème de flux-divergence et celui de Stokes.
- [boas-methods] couvre : les mêmes théorèmes, avec des applications en physique ; ouvrage non vérifié en ligne.
:::
