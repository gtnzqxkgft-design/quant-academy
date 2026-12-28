## Une variable bouge, l'autre attend {#S1}

:::presentation
Un drone cherche le point le plus chaud d'un feu souterrain. Il ne connaît que la température sous lui et la façon dont elle varie. Ce chapitre donne l'outil qui lui dit où aller : le gradient. Le même outil estime l'effet de deux petits changements à la fois, sur un prix comme sur une mesure.
:::

:::objectifs
- Calculer une dérivée partielle en bloquant l'autre entrée.
- Écrire un gradient et le lire sur une carte.
- Calculer la pente dans n'importe quelle direction.
- Prouver que le gradient montre la montée la plus raide.
- Estimer une petite variation, et savoir quand l'estimation est fiable.
- Écrire l'équation d'un plan tangent.
:::

:::definition id=def-partielle titre="Dérivée partielle"
La **dérivée partielle** de $f$ par rapport à $x$ en $(a \,; b)$ est la dérivée en $a$ de la fonction d'une variable $x \mapsto f(x \,; b)$. On la note $\partial_x f(a \,; b)$ ou $\frac{\partial f}{\partial x}(a \,; b)$. Même chose pour $y$, avec $x$ bloqué en $a$.
:::

Toutes les règles de dérivation restent valables. Une entrée bloquée se traite comme un nombre : en facteur, elle reste ; seule dans un terme, elle disparaît.

:::exemple titre="Deux dérivées partielles"
Dériver $f(x \,; y) = x^2y + 3y^2$, puis calculer au point $(2 \,; 1)$.

--- solution ---

1. $y$ bloqué : $\partial_x f = 2xy$. Le terme $3y^2$ disparaît.
2. $x$ bloqué : $\partial_y f = x^2 + 6y$.
3. En $(2 \,; 1)$ : $4$ et $10$.
:::

Une dérivée partielle a une unité : celle de $f$ divisée par celle de la variable qui bouge. Ici, des °C par mètre.

:::point id=P1 type=nombre reponse="23"
$f(x \,; y) = xy^2 + 3y$. Combien vaut $\partial_y f(2 \,; 5)$ ?
:::

## Le gradient et toutes les directions {#S2}

:::definition id=def-gradient titre="Gradient"
Le **gradient** de $f$ en $A$ est le vecteur $\nabla f(A) = (\partial_x f(A) \,; \partial_y f(A))$. Avec $n$ variables, il a $n$ coordonnées.
:::

Il se dessine sur la carte, à partir de $A$. Sa longueur n'est pas une distance : c'est une pente.

:::propriete id=prop-directionnelle titre="Pente dans une direction"
Si $f$ est lisse et si $u$ est un vecteur de longueur $1$, la pente de $f$ en $A$ dans la direction de $u$ est $D_u f(A) = \nabla f(A) \cdot u$. On l'appelle la **dérivée directionnelle**.
:::

:::demonstration de=prop-directionnelle
On avance de $t$ dans la direction $u = (u_1 \,; u_2)$. D'après l'approximation affine de la section 4, $f(A + tu) - f(A) = t\,\partial_x f(A)\,u_1 + t\,\partial_y f(A)\,u_2 + t\,\varepsilon(t)$, où $\varepsilon(t)$ tend vers $0$. On divise par $t$, puis $t$ tend vers $0$ : il reste $\nabla f(A) \cdot u$.
:::

:::exemple titre="Une direction qui descend"
$\nabla f(2 \,; 1) = (4 \,; 10)$. Quelle est la pente vers $(3 \,; -4)$ ?

--- solution ---

1. Longueur de la flèche : $\sqrt{9 + 16} = 5$, donc $u = (0{,}6 \,; -0{,}8)$.
2. $4 \times 0{,}6 - 10 \times 0{,}8 = -5{,}6$ : on descend.
:::

:::attention
Sans la division par la longueur, le résultat dépend de la flèche choisie. $(3 \,; 4)$ et $(30 \,; 40)$ indiquent la même direction : la pente doit être la même.
:::

:::point id=P2 type=vecteur reponse="(6 ; 1)"
$f(x \,; y) = x^2 + xy$. Quel est le gradient de $f$ en $(1 \,; 4)$ ?
:::

## Pourquoi lui et pas un autre {#S3}

:::propriete id=prop-plus-forte-pente titre="La montée la plus raide"
Si $f$ est lisse et si $\nabla f(A) \neq (0 \,; 0)$, la pente en $A$ est la plus forte dans la direction et le sens de $\nabla f(A)$. Elle vaut alors $\lVert \nabla f(A) \rVert$. La descente la plus raide est à l'opposé. Dans les deux directions perpendiculaires, la pente est nulle.
:::

:::demonstration de=prop-plus-forte-pente
Soit $u$ de longueur $1$. L'inégalité de Cauchy-Schwarz donne $\nabla f(A) \cdot u \leq \lVert \nabla f(A) \rVert \, \lVert u \rVert = \lVert \nabla f(A) \rVert$. L'égalité a lieu exactement quand $u$ a la direction et le sens de $\nabla f(A)$. C'est ici que sert $\nabla f(A) \neq (0 \,; 0)$ : sinon il y aurait égalité pour toutes les directions. Avec $-u$, on obtient la descente. Si $u$ est perpendiculaire au gradient, le produit scalaire est nul.
:::

:::exemple titre="Le plan de vol"
La température monte de $0{,}05$ °C par mètre vers l'est et de $0{,}12$ vers le nord. Où aller, avec $10$ m de batterie ?

--- solution ---

1. $\nabla T = (0{,}05 \,; 0{,}12)$, de même direction que $(5 \,; 12)$.
2. Sa longueur : $\sqrt{0{,}0025 + 0{,}0144} = 0{,}13$ °C par mètre.
3. En $10$ m : $+1{,}3$ °C, si les pentes ne changent pas en route.
:::

Le gradient ne montre pas le sommet : il montre la meilleure direction **ici**. En le recalculant à chaque petit pas, on obtient la montée de gradient ; dans l'autre sens, la **descente de gradient**.

:::point id=P3 type=nombre reponse="10"
$\nabla f(A) = (5 \,; 10)$. Quelle est la pente vers $(4 \,; 3)$ ?
:::

## Le plan qui remplace le relief {#S4}

:::propriete id=prop-approximation titre="Approximation affine"
Si les dérivées partielles de $f$ existent et sont continues près de $A = (a \,; b)$, alors
$$f(a + h \,; b + k) = f(A) + \partial_x f(A)\,h + \partial_y f(A)\,k + \text{reste},$$
où le reste, divisé par $\sqrt{h^2 + k^2}$, tend vers $0$ quand $(h \,; k)$ tend vers $(0 \,; 0)$.
:::

:::demonstration de=prop-approximation
On va de $(a \,; b)$ à $(a + h \,; b + k)$ en deux pas : vers l'est, puis vers le nord.

1. Vers l'est, seul $x$ bouge. Le théorème des accroissements finis donne un $c$ entre $a$ et $a + h$ tel que $f(a + h \,; b) - f(a \,; b) = \partial_x f(c \,; b)\,h$.
2. Vers le nord, seul $y$ bouge. Il existe $d$ entre $b$ et $b + k$ tel que $f(a + h \,; b + k) - f(a + h \,; b) = \partial_y f(a + h \,; d)\,k$.
3. Les points $(c \,; b)$ et $(a + h \,; d)$ tendent vers $A$. Les dérivées partielles étant **continues**, elles tendent vers leurs valeurs en $A$. Le reste vaut donc $\varepsilon_1 h + \varepsilon_2 k$, où $\varepsilon_1$ et $\varepsilon_2$ tendent vers $0$.
4. Comme $\lvert h \rvert$ et $\lvert k \rvert$ sont inférieurs ou égaux à $\sqrt{h^2 + k^2}$, le reste divisé par cette longueur tend vers $0$.
:::

:::definition id=def-plan-tangent titre="Plan tangent"
Si $f$ est lisse près de $A = (a \,; b)$, le **plan tangent** au graphe de $f$ en $A$ a pour équation $z = f(A) + \partial_x f(A)(x - a) + \partial_y f(A)(y - b)$.
:::

:::exemple titre="Un plan et une estimation"
$f(x \,; y) = x^2y + 3y^2$, au point $(2 \,; 1)$. Écrire le plan tangent, puis estimer $f(2{,}1 \,; 0{,}9)$.

--- solution ---

1. $f(2 \,; 1) = 7$ et $\nabla f(2 \,; 1) = (4 \,; 10)$.
2. $z = 7 + 4(x - 2) + 10(y - 1) = 4x + 10y - 11$.
3. En $(2{,}1 \,; 0{,}9)$ : $7 + 0{,}4 - 1 = 6{,}4$. La vraie valeur est $6{,}399$.
:::

:::finance sans_donnees="titre fictif, pour montrer le geste"
Un titre verse une seule somme et vaut $100\,e^{-rT}$. Avec $r = 3$ % et $T = 10$ ans : $74{,}08$ €. Une année de moins ajoute $2{,}22$ €. Un point de taux en plus enlève $7{,}41$ €. Si l'année passe et que le taux monte d'un demi-point, l'estimation donne $72{,}60$ €, contre $72{,}98$ € exactement.
:::

:::attention
Deux dérivées partielles ne garantissent pas un plan tangent. $\frac{xy}{x^2 + y^2}$, prolongée par $0$ en $(0 \,; 0)$, y a deux dérivées partielles nulles. Pourtant elle n'y est même pas continue. Il faut des dérivées partielles continues.
:::

:::point id=P4 type=nombre reponse="11.2"
$f(A) = 10$ et $\nabla f(A) = (2 \,; 5)$. Estime $f$ après un pas $(0{,}1 \,; 0{,}2)$.
:::

## Comme un quant {#S5}

1. **Deux pentes en oblique** : $5$ vers $\frac15(3 \,; 4)$ et $5$ vers $\frac15(4 \,; -3)$. Deux équations donnent $\nabla f = (7 \,; 1)$, donc une pente maximale de $\sqrt{50} \approx 7{,}07$.
2. $\sqrt{3{,}02^2 + 3{,}97^2}$ **de tête** : près de $(3 \,; 4)$, le gradient de $\sqrt{x^2 + y^2}$ est $(0{,}6 \,; 0{,}8)$. On trouve $5 + 0{,}012 - 0{,}024 = 4{,}988$.
3. **Un cylindre**, rayon $+1$ %, hauteur $-2$ % : le volume varie de $2 \times 1 - 2 = 0$ % au premier ordre ($-0{,}03$ % exactement).
4. **Pente nulle dans deux directions différentes** : le gradient est nul, donc toutes les pentes aussi.
5. $\sqrt{\lvert xy \rvert}$ **en** $(0 \,; 0)$ : dérivées partielles nulles, mais pente $\frac{1}{\sqrt2} \approx 0{,}71$ vers le nord-est. Elle n'est pas lisse : $\nabla f \cdot u$ n'a pas le droit de servir.

:::resume
- Dérivée partielle : une seule entrée bouge, les autres sont des nombres.
- Gradient : les dérivées partielles rangées dans un vecteur, dessiné sur la carte.
- Pente dans une direction : $\nabla f \cdot u$, avec $u$ de longueur $1$.
- Le gradient montre la montée la plus raide ; sa longueur est cette pente.
- Petite variation : $\partial_x f\,h + \partial_y f\,k$. Fiable seulement tout près du point.
- Plan tangent : une hauteur, deux pentes, toutes calculées **au point**.
:::

:::references
- [mit-18-02] couvre : dérivées partielles, gradient, plan tangent ; en anglais.
- [mit-18-02sc] couvre : le même cours, organisé pour apprendre seul ; en anglais.
:::
