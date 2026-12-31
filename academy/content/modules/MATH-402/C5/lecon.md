## Toute mesure linéaire est un produit scalaire {#S1}

:::presentation
Une forme linéaire prend une fonction et rend un nombre. Le théorème de Riesz affirme que, dans un espace de Hilbert, toute forme linéaire continue est un produit scalaire avec un vecteur fixe. Ce chapitre le démontre, puis montre ce qu'il change pour les capteurs, pour l'apprentissage automatique et pour les prix.
:::

:::objectifs
- Trouver le vecteur qui représente une forme linéaire.
- Démontrer le théorème de Riesz avec la projection.
- Dire quand une mesure est continue, et calculer sa norme.
- Utiliser un noyau reproduisant, et un facteur d'actualisation.
:::

## Une mesure est un vecteur {#S2}

:::definition id=def-forme titre="Forme linéaire"
Une **forme linéaire** sur $H$ est une application linéaire $\ell$ de $H$ dans les nombres réels. Elle est **continue** s'il existe $C$ tel que $|\ell(f)| \leq C\lVert f\rVert$ pour toute $f$.
:::

:::propriete id=prop-riesz titre="Théorème de représentation de Riesz"
Soit $H$ un espace de Hilbert, et $\ell$ une forme linéaire continue. Il existe un unique $g$ dans $H$ tel que $\ell(f) = \langle f, g\rangle$ pour toute $f$.
:::

:::demonstration de=prop-riesz
**Existence.** Si $\ell = 0$, on prend $g = 0$. Sinon, soit $N = \mathrm{Ker}\, \ell$. C'est un sous-espace fermé, car $\ell$ est continue, et $N \neq H$. D'après le théorème de projection, il existe $h \neq 0$ orthogonal à $N$. Pour toute $f$, le vecteur $w = \ell(f) h - \ell(h) f$ vérifie $\ell(w) = 0$, donc $w$ est dans $N$, et $\langle w, h\rangle = 0$. Cela s'écrit $\ell(f)\lVert h\rVert^2 = \ell(h)\langle f, h\rangle$. On pose $g = \frac{\ell(h)}{\lVert h\rVert^2} h$.

**Unicité.** Si $\langle f, g\rangle = \langle f, g'\rangle$ pour toute $f$, on choisit $f = g - g'$ : alors $\lVert g - g'\rVert^2 = 0$.
:::

:::exemple titre="Le représentant dépend de l'espace"
Sur les polynômes de degré au plus 1, avec $\langle f, g\rangle = \int_0^1 fg$, trouver le représentant de $\ell(f) = f(0)$.

--- solution ---

On cherche $g(x) = a + bx$ avec $\int_0^1 g = 1$ et $\int_0^1 x\, g = 0$, car $\ell(1) = 1$ et $\ell(x) = 0$. Donc $a + \frac{b}{2} = 1$ et $\frac{a}{2} + \frac{b}{3} = 0$. On trouve $a = 4$ et $b = -6$ : $g(x) = 4 - 6x$. En dimension finie, la lecture en un point est continue. Dans tout $L^2$, elle ne l'est plus.
:::

:::point id=P1 type=nombre reponse="7"
$\ell(u) = 2u_1 + 6u_2 - 3u_3$. Quelle est la norme du vecteur qui représente $\ell$ ?
:::

## Une mesure plus ou moins nerveuse {#S3}

:::propriete id=prop-norme-forme titre="Norme d'une forme"
Si $g$ représente $\ell$, alors $|\ell(f)| \leq \lVert g\rVert\, \lVert f\rVert$, avec égalité pour $f = g$. La norme de $\ell$ est $\lVert g\rVert$.
:::

:::demonstration de=prop-norme-forme
La première partie est l'inégalité de Cauchy-Schwarz. Ensuite, $\ell(g) = \langle g, g\rangle = \lVert g\rVert \times \lVert g\rVert$.
:::

:::propriete id=prop-evaluation titre="La valeur en un point n'est pas continue dans $L^2$"
Aucun nombre $C$ ne vérifie $|f(x_0)| \leq C\lVert f\rVert$ pour toutes les fonctions continues de $L^2([0 ; 1])$.
:::

:::demonstration de=prop-evaluation
Soit $f_n$ le triangle de hauteur 1 centré en $x_0$, de base $\frac{2}{n}$. Alors $f_n(x_0) = 1$, et $\lVert f_n\rVert^2 \leq \frac{2}{n}$ tend vers zéro.
:::

:::attention
La moyenne sur une fenêtre de largeur $h$ est représentée par la fonction qui vaut $\frac{1}{h}$ sur la fenêtre. Sa norme est $\frac{1}{\sqrt{h}}$. Quand $h$ tend vers zéro, on s'approche de la lecture en un point, et la norme tend vers l'infini.
:::

:::point id=P2 type=nombre reponse="3"
Sur $L^2([0 ; 9])$, soit $\ell(f) = \int_0^9 f(x)\, dx$. Quelle est la norme de $\ell$ ?
:::

## Comparer sans écrire les coordonnées {#S4}

:::definition id=def-rkhs titre="Espace à noyau reproduisant"
Un espace de Hilbert de fonctions est à **noyau reproduisant** si, pour chaque $x$, la forme $f \mapsto f(x)$ est continue. On note $k_x$ son représentant : $f(x) = \langle f, k_x\rangle$. Le **noyau** est $k(x, y) = \langle k_x, k_y\rangle$.
:::

:::propriete id=prop-representant titre="La meilleure fonction est une somme finie de noyaux"
On cherche $f$ qui rend minimale la somme d'une erreur, qui ne dépend que de $f(x_1), \dots, f(x_n)$, et de $\lambda\lVert f\rVert^2$, avec $\lambda > 0$. Toute solution s'écrit $f = \sum_{i=1}^{n} c_i\, k_{x_i}$.
:::

:::demonstration de=prop-representant
Soit $V$ l'espace engendré par les $k_{x_i}$, et $f = p + q$, avec $p$ la projection de $f$ sur $V$. Alors $q(x_i) = \langle q, k_{x_i}\rangle = 0$ : $f$ et $p$ ont les mêmes valeurs aux points observés, donc la même erreur. Et $\lVert f\rVert^2 = \lVert p\rVert^2 + \lVert q\rVert^2$. Si $q \neq 0$, remplacer $f$ par $p$ fait mieux.
:::

:::python
```python
def k(u, v):
    s = u[0]*v[0] + u[1]*v[1]
    return (1 + s)**2

a = (1, 2)
for b in ((1, 2), (2, 1), (2, -1)):
    print(b, k(a, b))
```
```sortie
(1, 2) 36
(2, 1) 25
(2, -1) 1
```
:::

:::attention
Toutes les fonctions de deux variables ne sont pas des noyaux. Il faut que $k(x, y) = k(y, x)$, et que $\sum_i \sum_j c_i c_j\, k(x_i, x_j) \geq 0$ pour tous les choix de points et de coefficients : c'est le carré d'une norme.
:::

:::point id=P3 type=nombre reponse="9"
$k(x, y) = (1 + xy)^2$. Combien vaut $k(1, 2)$ ?
:::

## Un prix est un produit scalaire {#S5}

:::propriete id=prop-prix titre="Existence d'un facteur d'actualisation"
Les paiements sont des variables de carré intégrable, avec $\langle X, Y\rangle = E(XY)$. Si le prix est une forme linéaire continue sur un sous-espace fermé de paiements, il existe un unique $m$ dans ce sous-espace tel que le prix de $X$ soit $E(mX)$.
:::

:::demonstration de=prop-prix
Un sous-espace fermé d'un espace de Hilbert est un espace de Hilbert. On y applique le théorème de Riesz.
:::

:::exemple titre="Du facteur à la probabilité risque neutre"
Un placement sûr qui paie 1 coûte $E(m)$, supposé strictement positif, et $m > 0$. Montrer que le prix de $X$ est $E(m)\, E_Q(X)$, pour une certaine probabilité $Q$.

--- solution ---

On pose $Z = \frac{m}{E(m)}$. Alors $Z > 0$ et $E(Z) = 1$ : $Z$ est la densité d'une probabilité $Q$. Et $E(mX) = E(m)\, E(ZX) = E(m)\, E_Q(X)$. Le prix est l'espérance sous $Q$, actualisée au taux sans risque. Les deux écritures disent la même chose : l'une garde les vraies probabilités et pèse les euros, l'autre change les probabilités.
:::

:::attention
Le théorème donne l'existence de $m$, pas son signe. Un facteur strictement positif traduit une condition plus forte : l'absence d'arbitrage. Et si les titres échangés ne couvrent pas tous les états, plusieurs facteurs, hors du sous-espace, donnent les mêmes prix.
:::

:::point id=P4 type=nombre reponse="6" unite="euros"
Un contrat paie 10 euros dans un état de probabilité 0,5, et rien ailleurs. Le facteur vaut 1,2 dans cet état. Quel est son prix ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« À quoi vous sert le théorème de Riesz ? »"
On te demande un énoncé, puis trois usages dans des domaines différents.

--- solution ---

« Il dit que toute forme linéaire continue, sur un espace de Hilbert, est un produit scalaire avec un unique vecteur. Premier usage : le gradient, qui représente la dérivée. Deuxième usage : les méthodes à noyau, où la valeur en un point est un produit scalaire, si bien que la meilleure fonction est une somme finie de noyaux. Troisième usage : les prix. S'ils s'additionnent, il existe un facteur $m$ tel que le prix soit $E(mX)$. À chaque fois, une machine à mesurer est remplacée par un vecteur. »
:::

## Récapitulatif {#S7}

:::resume
- Forme continue : un produit scalaire avec un seul vecteur.
- Sa norme : celle du vecteur.
- Preuve : l'angle droit avec les zéros.
- Valeur en un point : pas continue dans $L^2$.
- Noyau : des ressemblances, pas des coordonnées.
- Prix : $E(mX)$, avec $m$ grand quand l'argent manque.
:::

:::references
- [mit-18-102-notes] couvre : le théorème de Riesz, démontré avec la projection (séance 17).
- [mit-9520-rkhs] couvre : les espaces à noyau reproduisant.
- [lynch-notes-finance] couvre : le théorème de Riesz appliqué aux prix.
- [cochrane-asset-pricing] couvre : le facteur d'actualisation, la loi du prix unique.
:::
