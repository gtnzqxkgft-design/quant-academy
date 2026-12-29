## La machine au carré {#S1}

:::presentation
Un prix est une exponentielle de rendement. Une distance est une racine de somme de carrés. Un simulateur part toujours d'un nombre entre $0$ et $1$. Dans les trois cas, on transforme du hasard, et sa loi change. Ce chapitre apprend à la retrouver.
:::

:::objectifs
- Trouver la loi de $g(X)$ en remontant jusqu'à $X$.
- Transformer une densité avec la pente, même quand il y a plusieurs antécédents.
- Simuler une loi à partir d'un nombre uniforme.
- Transformer un couple avec le jacobien.
- Trouver la loi d'une somme, d'un maximum ou d'un minimum.
:::

L'exemple qui sert de fil : $X$ est uniforme sur $[0 \,; 1]$ et $Y = X^2$. La moitié des valeurs de $Y$ sont sous $0{,}25$.

## Remonter jusqu'au tirage {#S2}

:::methode titre="Passer par la fonction de répartition"
1. Écrire $P(Y \le y) = P(g(X) \le y)$.
2. Isoler $X$. Si $g$ descend, l'inégalité se retourne.
3. Lire la probabilité avec la loi de $X$.
4. Dériver en $y$ pour obtenir la densité de $Y$.
:::

:::propriete id=met-repartition titre="Fonction croissante, fonction décroissante"
Si $g$ est continue et strictement croissante : $P(g(X) \le y) = P(X \le g^{-1}(y))$. Si elle est strictement décroissante : $P(g(X) \le y) = P(X \ge g^{-1}(y))$.
:::

:::exemple titre="Le carré et l'inverse"
$X$ est uniforme sur $[0 \,; 1]$. Trouver $P(X^2 \le y)$ et $P\left(\frac{1}{X} \le y\right)$.

--- solution ---

1. $X^2 \le y$ revient à $X \le \sqrt{y}$ : probabilité $\sqrt{y}$, pour $y$ entre $0$ et $1$.
2. $\frac{1}{X} \le y$ revient à $X \ge \frac{1}{y}$ : probabilité $1 - \frac{1}{y}$, pour $y \ge 1$.
:::

:::point id=P1 type=nombre reponse="0.4" forme=probabilite
$X$ est uniforme sur $[0 \,; 1]$. Que vaut $P(X^2 \le 0{,}16)$ ?
:::

## L'étirement {#S3}

:::propriete id=prop-densite titre="Densité d'une transformation"
Si $g$ est dérivable, strictement monotone, de dérivée non nulle, alors pour $y = g(x)$ :
$$f_Y(y) = \frac{f_X(x)}{\lvert g'(x) \rvert}$$
:::

:::demonstration de=prop-densite
Si $g$ est croissante, $F_Y(y) = F_X(g^{-1}(y))$. On dérive cette composée : $f_Y(y) = f_X(g^{-1}(y)) \times \frac{1}{g'(g^{-1}(y))}$. Si $g$ est décroissante, $F_Y(y) = 1 - F_X(g^{-1}(y))$ : un signe moins apparaît, et $g'$ est négative. Les deux cas donnent la formule avec la valeur absolue.
:::

:::propriete id=prop-branches titre="Plusieurs antécédents"
Si plusieurs $x$ donnent le même $y$, avec une pente non nulle à chaque fois, on additionne :
$$f_Y(y) = \sum_{x \,:\, g(x) = y} \frac{f_X(x)}{\lvert g'(x) \rvert}$$
:::

:::exemple titre="Le carré d'une normale"
$X$ est normale centrée réduite. Quelle est la densité de $Y = X^2$ en $y > 0$ ?

--- solution ---

1. Deux antécédents : $\sqrt{y}$ et $-\sqrt{y}$, avec une pente de taille $2\sqrt{y}$.
2. La densité de $X$ est la même aux deux points : $\frac{1}{\sqrt{2\pi}}e^{-y/2}$.
3. $f_Y(y) = 2 \times \frac{1}{2\sqrt{y}} \times \frac{1}{\sqrt{2\pi}}e^{-y/2} = \frac{1}{\sqrt{2\pi y}}e^{-y/2}$. C'est la loi du **khi-deux** à un degré de liberté.
:::

:::attention
Une densité peut dépasser $1$. Seule son aire totale vaut $1$.
:::

:::point id=P2 type=nombre reponse="0.2"
$X$ a pour densité $1$ sur $[0 \,; 1]$, et $Y = 5X$. Quelle est la densité de $Y$ en $y = 2$ ?
:::

:::point id=P3 type=nombre reponse="0.05"
La densité de $X$ vaut $0{,}1$ en $x = 3$ et $0{,}2$ en $x = -3$. Quelle est la densité de $X^2$ en $9$ ?
:::

## Fabriquer du hasard {#S4}

:::propriete id=prop-inversion titre="Simulation par inversion"
Soit $F$ une fonction de répartition continue et strictement croissante, et $U$ uniforme sur $[0 \,; 1]$. Alors $X = F^{-1}(U)$ a pour fonction de répartition $F$. À l'inverse, si $X$ a pour fonction de répartition $F$, alors $F(X)$ est uniforme.
:::

:::demonstration de=prop-inversion
$P(F^{-1}(U) \le x) = P(U \le F(x)) = F(x)$, car $U$ est uniforme et $F(x)$ est entre $0$ et $1$. Dans l'autre sens, $P(F(X) \le u) = P(X \le F^{-1}(u)) = F(F^{-1}(u)) = u$.
:::

:::exemple titre="Un temps d'attente"
Simuler une loi exponentielle de moyenne $m$.

--- solution ---

1. $F(x) = 1 - e^{-x/m}$.
2. $1 - e^{-x/m} = u$ donne $e^{-x/m} = 1 - u$.
3. $x = -m\ln(1 - u)$. Avec $m = 10$ et $u = 0{,}5$ : environ $6{,}9$.
:::

:::point id=P4 type=nombre reponse="0.5"
Une loi a pour fonction de répartition $F(x) = x^3$ sur $[0 \,; 1]$. La machine tire $u = 0{,}125$. Quelle valeur de $x$ fabrique-t-elle ?
:::

## Deux nombres à la fois {#S5}

:::propriete id=prop-jacobien titre="Le jacobien (admis)"
Soit $(U, V) = g(X, Y)$, où $g$ est dérivable, à dérivées continues, et relie un à un les points de départ et d'arrivée. On note $J$ le déterminant des dérivées partielles :
$$J = \frac{\partial u}{\partial x}\frac{\partial v}{\partial y} - \frac{\partial u}{\partial y}\frac{\partial v}{\partial x}.$$
Là où $J$ n'est pas nul : $f_{U,V}(u, v) = \frac{f_{X,Y}(x, y)}{\lvert J(x, y) \rvert}$.
:::

La raison est la même qu'avec une seule variable. Près d'un point, $g$ ressemble à une transformation linéaire, qui multiplie les aires par $\lvert J \rvert$. Les mêmes points occupent plus de place : la densité est divisée d'autant.

:::exemple titre="La distance au centre"
$X$ et $Y$ sont normales centrées réduites, indépendantes. Quelle est la densité de la distance $R$ au centre ?

--- solution ---

1. Densité du couple : $\frac{1}{2\pi}e^{-\rho^2/2}$, où $\rho$ est la distance.
2. En coordonnées polaires, $\mathrm{d}x\,\mathrm{d}y$ devient $\rho\,\mathrm{d}\rho\,\mathrm{d}\theta$.
3. On additionne sur l'angle, de $0$ à $2\pi$ : $f_R(\rho) = \rho\,e^{-\rho^2/2}$, pour $\rho \ge 0$.
4. Sa dérivée, $(1 - \rho^2)e^{-\rho^2/2}$, s'annule en $1$ : c'est la distance la plus fréquente.
:::

:::attention
Le jacobien se prend dans un sens précis : ici, les nouvelles variables dérivées par rapport aux anciennes, et on **divise**. Dans l'autre sens, on multiplie. Un doute ? Vérifie sur $U = 2X$.
:::

:::point id=P5 type=nombre reponse="0.1"
$U = 4X + Y$ et $V = 3X + 2Y$. En un point, la densité de $(X, Y)$ vaut $0{,}5$. Que vaut celle de $(U, V)$ au point correspondant ?
:::

## Sommes et maximums {#S6}

:::propriete id=prop-convolution titre="Densité d'une somme"
Si $X$ et $Y$ sont indépendantes, avec des densités :
$$f_{X+Y}(s) = \int_{-\infty}^{+\infty} f_X(x)\,f_Y(s - x)\,\mathrm{d}x$$
:::

:::demonstration de=prop-convolution
On pose $S = X + Y$ et $T = X$. Le jacobien vaut $1 \times 0 - 1 \times 1 = -1$, de taille $1$. La densité de $(S, T)$ en $(s, x)$ est donc $f_X(x)\,f_Y(s - x)$. On additionne sur $x$ pour ne garder que $S$.
:::

:::propriete id=prop-extremes titre="Maximum et minimum"
Si $X_1, \dots, X_n$ sont indépendantes, de même fonction de répartition $F$ :
$$P(\max \le m) = F(m)^n, \qquad P(\min > m) = (1 - F(m))^n.$$
:::

:::demonstration de=prop-extremes
Le maximum est sous $m$ quand **tous** sont sous $m$ ; le minimum dépasse $m$ quand **tous** dépassent $m$. L'indépendance permet de multiplier.
:::

:::exemple titre="Deux attentes et la première panne"
$X$ et $Y$ sont exponentielles, indépendantes, de moyenne $1$. Trouver la densité de leur somme, puis la loi de leur minimum.

--- solution ---

1. Pour $s \ge 0$ : $\int_0^s e^{-x}e^{-(s - x)}\,\mathrm{d}x = s\,e^{-s}$.
2. $P(\min > t) = e^{-t} \times e^{-t} = e^{-2t}$ : une loi exponentielle de moyenne $\frac12$.
:::

:::point id=P6 type=nombre reponse="0.49" forme=probabilite
Deux nombres uniformes sur $[0 \,; 1]$, indépendants. Quelle est la chance que le plus grand soit sous $0{,}7$ ?
:::

## Comme un quant {#S7}

:::propriete id=prop-lognormale titre="Densité d'un prix log-normal"
Si $X$ est normale de moyenne $\mu$ et d'écart-type $\sigma$, alors $S = e^X$ a pour densité, pour $s > 0$ :
$$f_S(s) = \frac{1}{s\,\sigma\sqrt{2\pi}}\,e^{-\frac{(\ln s - \mu)^2}{2\sigma^2}}$$
:::

:::demonstration de=prop-lognormale
La pente de $e^x$ est $e^x = s$. On divise la densité de $X$, lue en $x = \ln s$, par $s$.
:::

:::exemple titre="Un prix au-dessus de 122"
$S = 100\,e^X$, avec $X$ normale de moyenne $0$ et d'écart-type $0{,}2$. Quelle est la chance que $S$ dépasse $122$ ?

--- solution ---

1. $S > 122$ revient à $X > \ln(1{,}22) \approx 0{,}2$.
2. C'est un écart-type au-dessus de la moyenne.
3. Environ $16$ %. La médiane de $S$ est $100$, mais sa moyenne est $100\,e^{0{,}02} \approx 102$.
:::

:::exemple titre="Trois questions d'entretien"
$X$ et $Y$ sont uniformes sur $[0 \,; 1]$, indépendantes. Loi de $-\ln X$ ? Moyenne du maximum ? Loi de $F(Z)$, si $F$ est la fonction de répartition continue de $Z$ ?

--- solution ---

1. $P(-\ln X > t) = P(X < e^{-t}) = e^{-t}$ : exponentielle de moyenne $1$.
2. Densité du maximum : $2m$. Moyenne : $\int_0^1 2m^2\,\mathrm{d}m = \frac{2}{3}$.
3. Uniforme sur $[0 \,; 1]$.
:::

## Récapitulatif {#S8}

:::resume
- Pour la loi de $g(X)$, traduis chaque question sur $Y$ en question sur $X$.
- Densité : $f_Y(y) = \frac{f_X(x)}{\lvert g'(x) \rvert}$, une part par antécédent.
- Simuler : résoudre $F(x) = u$, puis tirer $u$ entre $0$ et $1$.
- Deux variables : la taille du jacobien remplace celle de la pente.
- Somme : fixer $s$, puis additionner sur tous les $x$.
- Maximum : tous en dessous. Minimum : tous au-dessus.
- La moyenne des images n'est pas l'image de la moyenne.
:::

:::references
- [mit-6-041] couvre : la loi d'une fonction d'une variable aléatoire et la convolution ; en anglais.
- [bertsekas-tsitsiklis] couvre : les mêmes résultats, avec de nombreux exercices corrigés ; en anglais.
:::
