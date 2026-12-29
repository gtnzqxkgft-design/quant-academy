## Deux boutons, deux cadrans {#S1}

:::presentation
Une dérivée dit de combien une sortie change, pour un petit pas en entrée. Avec plusieurs entrées et plusieurs sorties, il faut un tableau de dérivées. Ce chapitre apprend à le remplir, à s'en servir pour prévoir, et à enchaîner deux tableaux.
:::

:::objectifs
- Calculer la matrice jacobienne d'une fonction à plusieurs sorties.
- Prévoir l'effet d'un petit pas, et estimer l'erreur.
- Enchaîner deux fonctions avec un produit de matrices.
- Ajouter la correction d'ordre 2.
:::

## Le tableau des effets {#S2}

:::definition id=def-jacobienne titre="Matrice jacobienne"
Soit $f$ une fonction à $n$ entrées et $m$ sorties. Sa jacobienne $J_f(x)$ est la matrice à $m$ lignes et $n$ colonnes dont la case (ligne $i$, colonne $j$) est la dérivée partielle de la sortie $i$ par rapport à l'entrée $j$.
:::

Une ligne raconte une sortie, une colonne raconte une entrée. Quand il n'y a qu'une sortie, la jacobienne est le gradient, écrit en ligne.

:::point id=P1 type=nombre reponse="1"
On donne $f(x \,; y) = (x y^2 \,; x + y^2)$. Quelle est la case ligne 2, colonne 1 de la jacobienne, au point $(3 \,; 4)$ ?
:::

## Prévoir un petit pas {#S3}

:::definition id=def-differentielle titre="Différentielle"
$f$ est **différentiable** en $x$ si, pour un petit pas $h$,
$$f(x + h) = f(x) + J_f(x) \, h + \text{erreur}$$
avec une erreur négligeable devant la longueur de $h$. La différentielle est l'application linéaire $h \mapsto J_f(x) \, h$.
:::

:::propriete id=prop-condition titre="Condition suffisante"
Si toutes les dérivées partielles existent et sont **continues** autour d'un point, alors la fonction est différentiable en ce point.
:::

L'existence des dérivées partielles ne suffit pas : $\frac{xy}{x^2 + y^2}$, prolongée par 0 à l'origine, a deux dérivées partielles nulles, et vaut pourtant $\frac{1}{2}$ sur toute la diagonale. La propriété ci-dessus est admise.

:::point id=P2 type=nombre reponse="0.2"
Une ligne de jacobienne est $(4 \,; -1)$. On avance de 0,1 dans la première entrée, et de 0,2 dans la seconde. Quel changement annonce-t-on ?
:::

## Enchaîner deux machines {#S4}

:::propriete id=prop-chaine titre="Règle de la chaîne matricielle"
Si $f$ est différentiable en $x$, et $g$ en $f(x)$, alors
$$J_{g \circ f}(x) = J_g(f(x)) \, J_f(x)$$
:::

:::demonstration de=prop-chaine
On avance de $h$. Alors $f$ change de $k = J_f(x) \, h$, à une erreur négligeable près. Ensuite, $g$ change de $J_g(f(x)) \, k$, encore à une erreur négligeable près. En remplaçant $k$, l'ensemble change de $J_g(f(x)) \, J_f(x) \, h$. La matrice placée devant $h$ est donc la jacobienne de l'ensemble.
:::

:::attention
On calcule $J_g$ au point $f(x)$, pas au point $x$. Et l'ordre compte : la fonction appliquée en premier est à droite.
:::

:::point id=P3 type=nombre reponse="13"
$x$ agit sur $u$ (×2) et sur $v$ (×3). Puis $u$ agit sur $z$ (×5) et $v$ sur $z$ (×1). Quelle est la dérivée de $z$ par rapport à $x$ ?
:::

## Corriger avec l'ordre 2 {#S5}

:::propriete id=prop-taylor titre="Développement d'ordre 2"
Pour une fonction à une seule sortie, deux fois dérivable avec des dérivées continues,
$$f(x + h) \approx f(x) + J_f(x) \, h + \frac{1}{2} \, h^{T} H \, h$$
où $H$ est la **hessienne**, la matrice des dérivées secondes. L'erreur d'ordre 1 ressemble au carré du pas, celle d'ordre 2 à son cube.
:::

Avec deux entrées et des pas $h$ et $k$, la correction vaut $\frac{1}{2} \left( f_{xx} h^2 + 2 f_{xy} h k + f_{yy} k^2 \right)$.

:::point id=P4 type=nombre reponse="0.03"
Une fonction d'une variable a une dérivée seconde de 6. On avance de 0,1. Quelle correction d'ordre 2 ajoute-t-on ?
:::

## Comme un quant {#S6}

:::exemple titre="La question d'entretien"
« Votre option a un delta de 0,5 et un gamma de 0,04. L'action monte de 5 €. Combien gagnez-vous ? » (exemple fictif)

--- solution ---

1. **Ordre 1.** 0,5 × 5 = 2,50 €.
2. **Ordre 2.** La moitié de 0,04 × 25 = 0,50 €.
3. **Total.** Environ 3 €.
4. **La limite.** C'est une approximation de près. Pour un saut de 30 €, je recalcule le prix entier.
5. **Le lien.** Le delta est une ligne de jacobienne, le gamma une case de hessienne.
:::

**Ton tour.** Choisis une machine de ta cuisine. Quelles sont ses entrées, et ses sorties ? Remplis son tableau d'effets, au moins avec des signes.

## Récapitulatif {#S7}

:::resume
- Jacobienne : une ligne par sortie, une colonne par entrée.
- Petit pas : chaque effet, fois son pas, puis on ajoute.
- Chaîne : multiplier le long d'une route, ajouter les routes.
- Premier appliqué, à droite dans le produit.
- Ordre 2 : la moitié, fois la courbure, fois le carré du pas.
:::

:::references
- [mit-18-02] couvre : les dérivées partielles, l'approximation linéaire et la règle de la chaîne ; en anglais.
- [mit-18-06] couvre : les matrices comme applications linéaires ; en anglais.
:::
