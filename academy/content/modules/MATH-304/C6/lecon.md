## Une barre dans la glace {#S1}

:::presentation
Une température dépend du lieu et du temps. Son équation contient donc des dérivées partielles. La même équation décrit une goutte d'encre, l'humidité d'un mur, et le prix d'une option : l'équation de Black-Scholes se ramène à celle de la chaleur. On la résout avec une idée simple, séparer les variables, puis avec les séries de Fourier.
:::

:::objectifs
- Reconnaître les équations de la chaleur, des ondes et de Laplace.
- Résoudre l'équation de la chaleur sur un segment par séparation des variables.
- Relier la taille d'un objet et son temps de refroidissement.
- Résoudre l'équation de Laplace dans un rectangle.
:::

## Trois équations à reconnaître {#S2}

:::definition id=def-edp titre="Chaleur, ondes, Laplace"
En une dimension d'espace :
- chaleur : $\dfrac{\partial T}{\partial t} = \alpha \dfrac{\partial^2 T}{\partial x^2}$, où $\alpha > 0$ est la diffusivité ;
- ondes : $\dfrac{\partial^2 u}{\partial t^2} = c^2 \dfrac{\partial^2 u}{\partial x^2}$, où $c$ est la vitesse.

À l'équilibre, sans source, l'équation de Laplace est $\Delta u = \dfrac{\partial^2 u}{\partial x^2} + \dfrac{\partial^2 u}{\partial y^2} = 0$.
:::

D'où vient l'équation de la chaleur ? Le flux de chaleur suit la pente, du chaud vers le froid. Un petit morceau de barre se réchauffe s'il entre plus de chaleur qu'il n'en sort : si la pente change, donc si la dérivée seconde n'est pas nulle.

Pour prédire l'avenir, il faut aussi une **condition initiale** (le profil de départ) et des **conditions aux limites** (ce qui se passe aux bouts). Un bout dans la glace impose $T = 0$. Un bout isolé impose $\dfrac{\partial T}{\partial x} = 0$.

:::point id=P1 type=nombre reponse="12"
$T = \mathrm{e}^{-kt} \sin(2x)$ vérifie $\dfrac{\partial T}{\partial t} = 3 \dfrac{\partial^2 T}{\partial x^2}$. Combien vaut $k$ ?
:::

## Séparer les variables {#S3}

:::methode titre="Séparation des variables"
1. Chercher une solution de la forme $T(x, t) = X(x) \, G(t)$.
2. Diviser pour mettre $t$ d'un côté et $x$ de l'autre. Les deux côtés sont égaux à une constante, notée $-\lambda$.
3. Les conditions aux limites choisissent les valeurs permises de $\lambda$.
4. Additionner les solutions obtenues, avec des coefficients.
5. La condition initiale fixe ces coefficients : c'est une série de Fourier.
:::

:::propriete id=prop-ondes titre="Les ondes permises"
Si $X'' = -\lambda X$, avec $X(0) = X(L) = 0$ et $X$ non nulle, alors
$$\lambda_n = \left(\frac{n\pi}{L}\right)^2, \qquad X_n(x) = \sin\left(\frac{n\pi x}{L}\right), \qquad n = 1, 2, 3, \dots$$
:::

:::demonstration de=prop-ondes
Si $\lambda < 0$, on pose $\lambda = -\mu^2$, avec $\mu > 0$. Les solutions sont $A \mathrm{e}^{\mu x} + B \mathrm{e}^{-\mu x}$. $X(0) = 0$ donne $B = -A$, et $X(L) = 0$ donne $A(\mathrm{e}^{\mu L} - \mathrm{e}^{-\mu L}) = 0$, donc $A = 0$. Si $\lambda = 0$, $X$ est affine et s'annule deux fois : elle est nulle. Si $\lambda = m^2$, avec $m > 0$, alors $X = A \cos(mx) + B \sin(mx)$. $X(0) = 0$ donne $A = 0$. $X(L) = 0$ donne $\sin(mL) = 0$, donc $m = \dfrac{n\pi}{L}$.
:::

Pour une corde de guitare, les mêmes ondes vibrent aux fréquences $\dfrac{nc}{2L}$ : la note, puis ses harmoniques.

:::point id=P2 type=nombre reponse="0,25"
Une barre de longueur 4 a ses deux bouts à 0. Pour l'onde de rang 2, $\lambda = \pi^2$ fois un nombre. Lequel ?
:::

## La chaleur qui s'étale {#S4}

:::propriete id=thm-chaleur titre="Solution sur un segment"
Si $T(0, t) = T(L, t) = 0$ et $T(x, 0) = f(x)$, alors
$$T(x, t) = \sum_{n=1}^{\infty} b_n \, \sin\left(\frac{n\pi x}{L}\right) \mathrm{e}^{-\alpha \left(\frac{n\pi}{L}\right)^2 t}, \qquad b_n = \frac{2}{L} \int_0^L f(x) \sin\left(\frac{n\pi x}{L}\right) \mathrm{d}x.$$
:::

:::demonstration de=thm-chaleur
On cherche $T = X(x) \, G(t)$. L'équation donne $X G' = \alpha X'' G$, donc $\dfrac{G'}{\alpha G} = \dfrac{X''}{X}$. Le côté gauche ne dépend que de $t$, le droit que de $x$ : ils sont égaux à une constante $-\lambda$. Les bouts imposent $\lambda = \lambda_n = \left(\dfrac{n\pi}{L}\right)^2$ et $X = X_n$. Alors $G' = -\alpha \lambda_n G$, donc $G(t) = \mathrm{e}^{-\alpha \lambda_n t}$. L'équation est linéaire : une somme de solutions, avec des coefficients $b_n$, est encore une solution. En $t = 0$, il faut $f(x) = \sum b_n \sin\left(\dfrac{n\pi x}{L}\right)$. C'est la série de Fourier en sinus de $f$, et l'orthogonalité des sinus donne $b_n$. La convergence de la série et l'unicité de la solution sont admises.
:::

Deux conséquences. Les ondes de rang élevé s'éteignent très vite : le profil devient lisse. Et le temps de refroidissement suit $\dfrac{L^2}{\alpha}$ : deux fois plus long, quatre fois plus de temps.

:::attention
On ne peut pas remonter le temps en pratique. Avec $t < 0$, chaque onde est multipliée par une exponentielle énorme : la moindre erreur de mesure explose.
:::

:::point id=P3 type=nombre reponse="18"
Barre de longueur $\pi$, bouts à 0, $\alpha = 2$. À quel taux $k$ s'éteint l'onde $\sin(3x)$ ?
:::

## L'équilibre de Laplace {#S5}

:::propriete id=prop-moyenne titre="Règle de la moyenne"
Si $\Delta u = 0$, la valeur de $u$ en un point est la moyenne de ses valeurs sur tout cercle centré en ce point, contenu dans le domaine avec son intérieur. Sur une grille fine, elle est proche de la moyenne des quatre voisins.
:::

:::propriete id=thm-max titre="Principe du maximum"
Sur un domaine borné, une solution de $\Delta u = 0$, continue jusqu'au bord, atteint son maximum et son minimum sur le bord. La solution est donc unique quand on connaît ses valeurs au bord.
:::

:::exemple titre="Un rectangle, un bord chaud"
Plaque $0 \leq x \leq \pi$, $0 \leq y \leq h$. Trois bords sont à 0. Sur celui du haut, $u(x, h) = \sin(2x)$.

--- solution ---

On cherche $u = \sin(2x) \, Y(y)$. Alors $\Delta u = \sin(2x) \, (Y'' - 4Y) = 0$, donc $Y'' = 4Y$. Avec $Y(0) = 0$, on a $Y = C(\mathrm{e}^{2y} - \mathrm{e}^{-2y})$. Avec $Y(h) = 1$ :
$$u(x, y) = \sin(2x) \, \frac{\mathrm{e}^{2y} - \mathrm{e}^{-2y}}{\mathrm{e}^{2h} - \mathrm{e}^{-2h}}.$$
Pour un bord quelconque, on le décompose en série de sinus, et on additionne.
:::

:::point id=P4 type=nombre reponse="25"
Sur une grille à l'équilibre, un point a pour voisins 10, 20, 30 et 40 °C. Quelle est sa température, en °C ?
:::

## Comme en examen {#S6}

:::exemple titre="La barre chaude plongée dans la glace"
Barre de longueur $\pi$, à 50 °C partout, bouts à 0 dès l'instant initial, $\alpha = 1$.

--- solution ---

$b_n = \dfrac{2}{\pi} \displaystyle\int_0^{\pi} 50 \sin(nx) \, \mathrm{d}x$ : $\dfrac{200}{n\pi}$ si $n$ est impair, 0 sinon. Donc $T(x, t) = \dfrac{200}{\pi} \left(\sin x \, \mathrm{e}^{-t} + \dfrac{\sin(3x)}{3} \, \mathrm{e}^{-9t} + \dots\right)$. En $t = 1$, le deuxième terme est déjà près de 9 000 fois plus petit que le premier : $T \approx 63{,}7 \, \mathrm{e}^{-1} \sin x$, soit environ 23 °C au milieu.
:::

:::exemple titre="Une corde pincée"
L'équation des ondes sur une très longue corde, lâchée sans vitesse avec le profil $f$.

--- solution ---

$u(x, t) = \dfrac{f(x - ct) + f(x + ct)}{2}$. Chaque moitié avance sans se déformer, dans un sens et dans l'autre. En $t = 0$, on retrouve bien $f$, et la vitesse est nulle.
:::

## Récapitulatif {#S7}

:::resume
- Chaleur : une dérivée en temps. Ondes : deux. Laplace : aucune.
- Séparer : $X(x) \, G(t)$, puis une constante $-\lambda$.
- Les bouts choisissent les ondes.
- Rang $n$ : taux $\alpha \left(\frac{n\pi}{L}\right)^2$.
- Laplace : la moyenne des voisins.
:::

:::references
- [boas-methods] couvre : la séparation des variables pour les équations de Laplace, de la chaleur et des ondes ; ouvrage non vérifié en ligne.
- [mit-18-03] couvre : les séries de Fourier et l'équation de la chaleur sur un segment.
:::
