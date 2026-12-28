## La base de secours {#S1}

:::presentation
Pour trouver le meilleur choix quand plusieurs variables bougent librement, on cherche les points où toutes les pentes sont nulles, puis on regarde comment la fonction se courbe. Un cas revient partout, la forme quadratique : la minimiser revient à résoudre un système linéaire.
:::

:::objectifs
- Trouver les points critiques d'une fonction de plusieurs variables.
- Conclure avec le signe des valeurs propres de la hessienne.
- Minimiser une forme quadratique en résolvant $AX = B$.
- Reconnaître une fonction sans minimum, ou avec une infinité de minimums.
:::

## Toutes les pentes à zéro {#S2}

:::definition id=def-critique titre="Point critique"
Un point critique de $f$ est un point où toutes les dérivées partielles sont nulles : $\nabla f = 0$. Si $f$ est dérivable et a un minimum ou un maximum local à l'intérieur de son domaine, ce point est critique. La réciproque est fausse.
:::

:::exemple titre="Trois refuges"
Minimiser la somme des carrés des distances à $(0 \,; 0)$, $(6 \,; 0)$ et $(0 \,; 9)$.

--- solution ---
$f(x \,; y) = 3x^2 - 12x + 3y^2 - 18y + 117$. Le gradient est $(6x - 12 \,; 6y - 18)$, nul en $(2 \,; 3)$, la moyenne des trois points. Comme $f$ est convexe, c'est le minimum : $f(2 \,; 3) = 78$.
:::

:::point id=P1 type=vecteur reponse="(3 ; 2)"
$f(x \,; y) = x^2 + 2y^2 - 6x - 8y$. En quel point son gradient est-il nul ?
:::

## Creux, bosse ou selle ? {#S3}

:::propriete id=prop-ordre2 titre="Condition du second ordre"
Soit $f$ deux fois dérivable, à dérivées secondes continues, et $x^*$ un point critique. Notons $H$ sa hessienne en $x^*$ : c'est une matrice symétrique.

- Toutes les valeurs propres de $H$ sont strictement positives : minimum local.
- Toutes sont strictement négatives : maximum local.
- Il y en a des deux signes : point de selle.
- Sinon, une valeur propre est nulle et les autres ont le même signe : le test ne conclut pas.
:::

:::demonstration de=prop-ordre2
Près de $x^*$, $f(x^* + h) = f(x^*) + \frac12 h^\top H h + r(h)$, où le reste $r(h)$ est négligeable devant $h^\top h$. Dans une base orthonormée de vecteurs propres, $h^\top H h = \lambda_1 h_1^2 + \dots + \lambda_n h_n^2$. Si toutes les valeurs propres sont au moins égales à $\lambda > 0$, cette somme vaut au moins $\lambda h^\top h$ : pour $h$ assez petit, elle l'emporte sur le reste, et $f(x^* + h) > f(x^*)$. Les autres cas se traitent de même, direction par direction.
:::

Pour une matrice $\begin{pmatrix} a & b \\ b & a \end{pmatrix}$, les valeurs propres sont $a + b$ et $a - b$, dans les directions $(1 \,; 1)$ et $(1 \,; -1)$.

:::attention
En dimension $3$ ou plus, un déterminant positif ne suffit pas : c'est le produit des valeurs propres, et deux signes moins se compensent.
:::

:::point id=P2 type=nombre reponse="2"
Quelle est la plus petite valeur propre de $\begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$ ?
:::

## La forme qui revient partout {#S4}

:::definition id=def-quadratique titre="Forme quadratique"
$q(X) = \frac12 X^\top A X - B^\top X$, où $A$ est une matrice symétrique et $B$ un vecteur. Son gradient est $AX - B$ et sa hessienne est $A$.
:::

:::propriete id=prop-quadratique titre="Minimum d'une forme quadratique"
Si toutes les valeurs propres de $A$ sont strictement positives, $q$ a un minimum unique $X^*$, solution de $AX^* = B$. De plus, $q(X^*) = -\frac12 B^\top X^*$ et, pour tout $h$ :
$$q(X^* + h) - q(X^*) = \frac12 h^\top A h.$$
:::

:::demonstration de=prop-quadratique
On développe : $q(X^* + h) = q(X^*) + h^\top (AX^* - B) + \frac12 h^\top A h$. Le terme du milieu est nul puisque $AX^* = B$. Le dernier est strictement positif dès que $h \neq 0$. Enfin $q(X^*) = \frac12 X^{*\top} B - B^\top X^* = -\frac12 B^\top X^*$.
:::

:::point id=P3 type=vecteur reponse="(1 ; 3)"
$A = \begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix}$ et $B = (5 \,; 10)$. En quel point $\frac12 X^\top A X - B^\top X$ est-elle minimale ?
:::

## La droite la plus proche {#S5}

:::propriete id=prop-moindres titre="Moindres carrés, droite passant par l'origine"
La pente $m$ qui minimise $\sum (y_i - mx_i)^2$ est
$$m = \frac{\sum x_i y_i}{\sum x_i^2},$$
dès que l'un des $x_i$ n'est pas nul.
:::

:::demonstration de=prop-moindres
C'est un trinôme en $m$, de dérivée seconde $2\sum x_i^2 > 0$. Sa dérivée, $-2\sum x_i(y_i - mx_i)$, s'annule pour la valeur annoncée.
:::

Avec plusieurs variables explicatives, on obtient de même un système $AX = B$, où $A$ rassemble les sommes de produits. Un point très éloigné pèse lourd, puisque son erreur est au carré.

:::point id=P4 type=nombre reponse="2.4"
On ajuste $y = mx$ sur les points $(1 \,; 2)$ et $(2 \,; 5)$, par les moindres carrés. Quelle est la pente ?
:::

## Quand il n'y a pas un seul fond {#S6}

:::exemple titre="Trois comportements"
Étudier $(x - y)^2$, $e^x + y^2$ et $(x - y)^2 + x + y$.

--- solution ---
$(x - y)^2$ est minimale sur toute la droite $y = x$ : la hessienne a une valeur propre nulle.

$e^x + y^2$ est convexe, mais son gradient ne s'annule jamais : pas de minimum.

$(x - y)^2 + x + y$ descend sans fin le long de $y = x$, vers les nombres négatifs.
:::

## Comme un quant {#S7}

:::finance sans_donnees="rendements et risques fictifs, pour montrer le geste"
Un investisseur de prudence $\gamma$ maximise $\mu^\top w - \frac{\gamma}{2} w^\top \Sigma w$. Le meilleur portefeuille vérifie $\gamma \Sigma w = \mu$ : encore un système. Avec des actifs non corrélés, chaque poids vaut $\frac{\mu_i}{\gamma\sigma_i^2}$. Le résultat dépend beaucoup des rendements espérés, qui sont très incertains.
:::

:::point id=P5 type=nombre reponse="30" unite="%"
Rendement espéré $6$ %, volatilité $20$ %, prudence $\gamma = 5$. Quel est le meilleur poids, en % ?
:::

:::resume
- Gradient nul : un candidat, pas encore une réponse.
- Valeurs propres toutes positives : creux ; toutes négatives : bosse ; des deux signes : selle.
- Fonction convexe : le gradient nul suffit.
- Forme quadratique : on résout $AX = B$.
- Une valeur propre nulle annonce une direction plate.
:::

:::references
- [mit-18-02] couvre : les points critiques et le test du second ordre à deux variables ; cours gratuit, en anglais.
- [mit-18-06] couvre : les matrices symétriques, les valeurs propres et les moindres carrés ; cours gratuit, en anglais.
- [bkm-investments] couvre : le choix du poids d'un actif risqué selon la prudence de l'investisseur.
:::
