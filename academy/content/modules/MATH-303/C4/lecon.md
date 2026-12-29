## Une fusée, quatre relevés {#S1}

:::presentation
Souvent, on ne connaît une fonction qu'en quelques points : des relevés, des cours de bourse, des mesures. Ce chapitre apprend à lire entre les points, puis à calculer une aire sans primitive, et à dire de combien on se trompe.
:::

:::objectifs
- Faire passer une droite ou un polynôme par des points.
- Expliquer pourquoi un grand degré est dangereux.
- Programmer les méthodes des trapèzes et de Simpson.
- Mesurer l'ordre d'une méthode.
- Choisir une méthode selon la fonction et le nombre de variables.
:::

## Passer par les points {#S2}

:::propriete id=prop-unique titre="Un seul polynôme"
Par $n + 1$ points d'abscisses différentes, il passe un seul polynôme de degré $n$ au plus.
:::

:::demonstration de=prop-unique
Supposons que deux polynômes conviennent. Leur différence a un degré au plus $n$, et s'annule en $n + 1$ points. Un polynôme non nul de degré $n$ a au plus $n$ racines. La différence est donc nulle : les deux polynômes sont égaux. La formule de Lagrange en donne un.
:::

:::definition id=def-lagrange titre="Formule de Lagrange"
Chaque valeur $y_i$ reçoit un poids, qui vaut 1 en $x_i$ et 0 en tous les autres points : le produit des $\frac{x - x_j}{x_i - x_j}$, pour $j \neq i$. Le polynôme est la somme des valeurs multipliées par leurs poids.
:::

:::point id=P1 type=nombre reponse="5"
Une droite passe par $(0 \,; 3)$ et $(2 \,; 7)$. Que vaut-elle en $x = 1$ ?
:::

## Les bords qui dérapent {#S3}

:::propriete id=prop-corde titre="Écart entre une courbe et sa corde"
Si la dérivée seconde de $f$ reste entre $-M$ et $M$ sur un intervalle de largeur $h$, l'écart entre $f$ et sa corde ne dépasse pas $\frac{M h^2}{8}$.
:::

:::demonstration de=prop-corde
Soit $x$ entre les bouts $a$ et $b$. On choisit le nombre $K$ pour que $g(t) = f(t) - \text{corde}(t) - K(t - a)(t - b)$ soit nul en $t = x$. Alors $g$ s'annule trois fois : en $a$, $x$ et $b$. Sa dérivée s'annule donc deux fois, et sa dérivée seconde une fois, en un point $c$ : $f''(c) = 2K$. L'écart en $x$ vaut $K(x - a)(x - b)$, dont la taille est au plus $\frac{M}{2} \times \frac{h^2}{4}$.
:::

:::point id=P2 type=nombre reponse="0.25"
Avec $M = 8$ et $h = 0{,}5$, quel est l'écart maximal $\frac{M h^2}{8}$ ?
:::

## Des trapèzes {#S4}

:::propriete id=met-trapezes titre="Méthode des trapèzes"
On coupe l'intervalle en $n$ morceaux de largeur $h$. L'aire est $h$ fois la somme des hauteurs, où la première et la dernière ne comptent qu'à moitié.
:::

:::propriete id=prop-erreur-trapezes titre="Erreur des trapèzes"
Si la dérivée seconde reste entre $-M$ et $M$, l'erreur sur $[a \,; b]$ ne dépasse pas $\frac{M (b - a) h^2}{12}$.
:::

:::demonstration de=prop-erreur-trapezes
Sur un morceau, l'écart à la corde est au plus $\frac{M}{2}(x - x_i)(x_i + h - x)$. L'aire sous cette parabole vaut $\frac{M}{2} \times \frac{h^3}{6} = \frac{M h^3}{12}$. Il y a $n = \frac{b - a}{h}$ morceaux : le total est au plus $\frac{M (b - a) h^2}{12}$.
:::

:::point id=P3 type=nombre reponse="8"
Un trapèze a une largeur de 2, et des hauteurs de 3 et 5. Quelle est son aire ?
:::

## Des paraboles {#S5}

:::propriete id=met-simpson titre="Méthode de Simpson"
On pose une parabole sur chaque paire d'intervalles. L'aire d'une paire est $\frac{h}{3}(f_0 + 4 f_1 + f_2)$. Le nombre d'intervalles est pair.
:::

:::demonstration de=met-simpson
On place le milieu en 0. Pour $y = \alpha x^2 + \beta x + \gamma$, l'aire de $-h$ à $h$ est $\frac{2 \alpha h^3}{3} + 2 \gamma h$. Or $f_1 = \gamma$ et $f_0 + f_2 = 2 \alpha h^2 + 2 \gamma$. Donc $\frac{h}{3}(f_0 + 4 f_1 + f_2) = \frac{h}{3}(2 \alpha h^2 + 6 \gamma)$ : c'est la même aire.
:::

Un terme en $x^3$ ajoute zéro des deux côtés, par symétrie. Simpson est donc exact jusqu'au degré 3.

:::point id=P4 type=nombre reponse="26"
Trois hauteurs, 2, 5 et 4, sont espacées de 3. Quelle aire donne Simpson ?
:::

## À quelle vitesse ? {#S6}

:::definition id=def-ordre titre="Ordre d'une méthode"
Une méthode est d'ordre $p$ si son erreur suit $h^p$. Quand on double le nombre d'intervalles, l'erreur est divisée par $2^p$ : 4 pour les trapèzes, 16 pour Simpson, si la fonction est assez lisse.
:::

:::attention
L'ordre annoncé suppose une fonction lisse. Un angle ou un saut le fait chuter.
:::

:::point id=P5 type=nombre reponse="0.02"
Avec 10 trapèzes, l'erreur est de 0,08. Quelle erreur attends-tu avec 20 trapèzes ?
:::

## Choisir sa méthode {#S7}

Une fonction lisse d'une variable : Simpson. Un angle : on coupe à cet endroit. Un intervalle infini : on s'arrête quand la fonction est négligeable. Beaucoup de variables : des tirages au hasard.

:::point id=P6 type=nombre reponse="10000"
Une grille a 10 points par dimension, et la fonction a 4 variables. Combien de points faut-il calculer ?
:::

## Comme un quant {#S8}

:::exemple titre="Vérifier son propre programme"
Tu viens d'écrire une méthode d'intégration. Comment convaincre un collègue qu'elle est juste ?

--- solution ---

1. On choisit une aire connue : $\int_0^1 x^4 \,\mathrm{d}x = 0{,}2$.
2. On lance le programme avec 10, 20, puis 40 intervalles, et l'on note les trois erreurs.
3. On calcule les rapports. Pour Simpson, ils doivent être proches de 16.
4. S'ils valent 4, on cherche un poids faux. S'ils baissent d'un coup, on a atteint les arrondis.
:::

**Ton tour.** Fais ce test sur ton programme des trapèzes. Quel rapport attends-tu ?

## Récapitulatif {#S9}

:::resume
- $n + 1$ points, un seul polynôme de degré $n$.
- Grand degré : vagues près des bords.
- Trapèzes : les bouts à moitié, ordre 2.
- Simpson : 1, 4, 2, 4, 1, ordre 4.
- Un angle : on coupe.
- Beaucoup de variables : le hasard.
:::

:::references
- [driscoll-braun-fnc] couvre : l'interpolation, les trapèzes, l'extrapolation et l'ordre d'une méthode ; en anglais.
- [mit-18-330] couvre : l'intégration numérique et la convergence ; en anglais.
:::
