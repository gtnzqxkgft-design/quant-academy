## Là où tout est plat {#S1}

:::presentation
Un atelier cherche le meilleur réglage d'une machine à deux boutons. Essayer bouton par bouton ne suffit pas. Ce chapitre donne une méthode complète : trouver les points candidats, puis décider si chacun est un minimum, un maximum ou une selle. Il se termine par la question la plus délicate : le meilleur ici est-il le meilleur partout ?
:::

:::objectifs
- Trouver les points critiques d'une fonction de deux variables.
- Écrire une hessienne et un développement d'ordre 2.
- Compléter un carré pour lire le signe d'une forme quadratique.
- Décider : minimum, maximum, selle, ou pas de conclusion.
- Minimiser un coût à deux facteurs.
- Distinguer un minimum local d'un minimum global.
:::

:::definition id=def-critique titre="Point critique, extremum"
Un **point critique** de $f$ est un point où $\nabla f = (0 \,; 0)$. $f$ a un **minimum local** en $A$ si $f(M) \geq f(A)$ pour tout $M$ assez proche de $A$ ; il est **global** si c'est vrai dans tout le domaine. De même pour un maximum. Le mot **extremum** désigne l'un ou l'autre.
:::

:::propriete id=prop-critique titre="Les candidats"
Si $f$ est lisse et a un extremum local en un point intérieur $A$, alors $A$ est un point critique.
:::

:::demonstration de=prop-critique
La coupe $x \mapsto f(x \,; b)$ a un extremum en $a$, donc sa dérivée y est nulle : $\partial_x f(A) = 0$. De même pour $y$.
:::

:::exemple titre="Un système à résoudre"
Quels sont les points critiques de $f(x \,; y) = x^2 + xy + y^2 - 4x - 5y$ ?

--- solution ---

1. $\partial_x f = 2x + y - 4$ et $\partial_y f = x + 2y - 5$.
2. $2x + y = 4$ et $x + 2y = 5$ : $x = 1$, $y = 2$.
3. Un seul candidat : $(1 \,; 2)$.
:::

:::attention
Un point critique n'est pas toujours un extremum : $x^2 - y^2$ a une selle en $(0 \,; 0)$. Et sur le **bord** d'un domaine, un extremum peut avoir un gradient non nul.
:::

:::point id=P1 type=vecteur reponse="(3 ; -2)"
Quel est le point critique de $f(x \,; y) = x^2 + y^2 - 6x + 4y$ ?
:::

## Plus fin que le plan {#S2}

:::definition id=def-hessienne titre="Hessienne"
Les **dérivées secondes** de $f$ sont $\alpha = \partial_{xx} f$, $\beta = \partial_{xy} f$ et $\gamma = \partial_{yy} f$. La **hessienne** est la matrice
$$H = \begin{pmatrix} \alpha & \beta \\ \beta & \gamma \end{pmatrix}.$$
:::

Théorème de Schwarz (admis) : si les dérivées secondes sont continues, dériver par $x$ puis $y$, ou par $y$ puis $x$, donne le même résultat. Dans ce module, c'est toujours le cas.

:::propriete id=prop-ordre-2 titre="Développement d'ordre 2"
Si $f$ a des dérivées secondes continues près de $A$, alors pour un petit pas $(h \,; k)$ :
$$f(A + (h \,; k)) = f(A) + \nabla f(A) \cdot (h \,; k) + \tfrac12 Q(h \,; k) + \text{reste},$$
avec $Q(h \,; k) = \alpha h^2 + 2\beta hk + \gamma k^2$. Le reste, divisé par $h^2 + k^2$, tend vers $0$.
:::

:::demonstration de=prop-ordre-2
1. **À une variable.** Par parties : $\int_0^1 (1 - t)g''(t)\,\mathrm{d}t = -g'(0) + g(1) - g(0)$. Donc $g(1) = g(0) + g'(0) + \int_0^1 (1 - t)g''(t)\,\mathrm{d}t$.
2. **Se ramener à une variable.** On pose $g(t) = f(a + th \,; b + tk)$. Règle de la chaîne : $g'(t) = h\,\partial_x f + k\,\partial_y f$. Une seconde fois : $g''(t) = h^2\partial_{xx} f + 2hk\,\partial_{xy} f + k^2\partial_{yy} f$, pris au point $A + t(h \,; k)$.
3. **Conclure.** $g'(0) = \nabla f(A) \cdot (h \,; k)$ et $g''(0) = Q(h \,; k)$. Comme $\int_0^1 (1 - t)\,\mathrm{d}t = \frac12$, remplacer $g''(t)$ par $g''(0)$ donne $\frac12 Q$. L'erreur commise est petite devant $h^2 + k^2$, car les dérivées secondes sont continues.
:::

:::exemple titre="Une estimation plus fine"
$f(A) = 10$, $\nabla f(A) = (2 \,; -1)$, $\alpha = 4$, $\beta = 2$, $\gamma = 6$. Estimer $f$ après un pas $(0{,}1 \,; 0{,}2)$.

--- solution ---

1. Ordre $1$ : $10 + 0{,}2 - 0{,}2 = 10$.
2. $Q = 4 \times 0{,}01 + 4 \times 0{,}02 + 6 \times 0{,}04 = 0{,}36$.
3. Ordre $2$ : $10 + 0{,}18 = 10{,}18$.
:::

:::point id=P2 type=nombre reponse="6.04"
$A$ est un point critique, $f(A) = 6$, $\alpha = 2$, $\beta = 1$, $\gamma = 4$. Estime $f$ après un pas $(0{,}1 \,; 0{,}1)$.
:::

## Le carré qui tranche {#S3}

:::propriete id=prop-carre titre="Compléter le carré"
Si $\alpha \neq 0$, alors $\alpha h^2 + 2\beta hk + \gamma k^2 = \alpha\left(h + \dfrac{\beta}{\alpha}k\right)^2 + \dfrac{\det H}{\alpha}\,k^2$, avec $\det H = \alpha\gamma - \beta^2$.
:::

:::demonstration de=prop-carre
On développe le carré : $\alpha h^2 + 2\beta hk + \frac{\beta^2}{\alpha}k^2$. Il manque $\left(\gamma - \frac{\beta^2}{\alpha}\right)k^2 = \frac{\alpha\gamma - \beta^2}{\alpha}k^2$.
:::

:::propriete id=prop-nature titre="Nature d'un point critique"
En un point critique où les dérivées secondes sont continues :
- $\det H > 0$ et $\alpha > 0$ : minimum local ;
- $\det H > 0$ et $\alpha < 0$ : maximum local ;
- $\det H < 0$ : selle ;
- $\det H = 0$ : l'ordre $2$ ne permet pas de conclure.
:::

:::demonstration de=prop-nature
1. $\det H > 0$ oblige $\alpha\gamma > \beta^2 \geq 0$, donc $\alpha \neq 0$. Les deux carrés ont le signe de $\alpha$ : $Q$ garde ce signe, hors de $(0 \,; 0)$.
2. $\det H < 0$ et $\alpha \neq 0$ : les deux carrés ont des signes contraires, $Q$ prend les deux signes. Si $\alpha = 0$, alors $\beta \neq 0$ et $Q = k(2\beta h + \gamma k)$ change de signe aussi.
3. **Le reste ne change pas le verdict.** Supposons $\det H > 0$ et $\alpha > 0$. Si l'on ôte à $\alpha$ et à $\gamma$ un nombre $m > 0$ assez petit, les deux signes ne changent pas. Donc $Q(h \,; k) \geq m(h^2 + k^2)$. Le reste, petit devant $h^2 + k^2$, ne peut pas compenser. Même argument pour le maximum. Pour la selle, on l'applique le long d'une direction où $Q > 0$, puis d'une direction où $Q < 0$.
:::

Quand $\beta = 0$, les signes de $\alpha$ et $\gamma$ suffisent. Le module d'algèbre linéaire montre qu'on peut toujours tourner les axes pour s'y ramener : les deux nombres obtenus sont les valeurs propres de $H$, et leur produit vaut $\det H$.

:::exemple titre="Tous les coefficients positifs, et pourtant"
Quel est le signe de $Q = 2h^2 + 8hk + 7k^2$ ?

--- solution ---

1. $Q = 2(h + 2k)^2 - 8k^2 + 7k^2 = 2(h + 2k)^2 - k^2$.
2. En $(1 \,; 0)$ : $2$. En $(-2 \,; 1)$ : $-1$.
3. $Q$ change de signe : une selle.
:::

:::attention
$\beta$ est la case de la hessienne : $\partial_{xy} f$. Dans $Q$, le coefficient de $hk$ est $2\beta$. Ne mets pas $2\beta$ dans $\det H$.
:::

:::point id=P3 type=nombre reponse="3"
$h^2 + 4hk + 7k^2 = (h + 2k)^2 + \ldots k^2$. Quel nombre manque ?
:::

## Le meilleur, vraiment ? {#S4}

:::exemple titre="L'imprimante, de bout en bout"
$N(x \,; y) = 70 - x^2 - y^2 + 3xy - \frac{x^2y^2}{8}$. Étudier ses points critiques.

--- solution ---

1. $\partial_x N = -2x + 3y - \frac{xy^2}{4}$ et $\partial_y N = -2y + 3x - \frac{x^2y}{4}$. Elles s'annulent ensemble en $(0 \,; 0)$, $(2 \,; 2)$ et $(-2 \,; -2)$.
2. En $(0 \,; 0)$ : $\alpha = \gamma = -2$, $\beta = 3$, $\det H = -5$ : selle.
3. En $(2 \,; 2)$ : $\alpha = \gamma = -3$, $\beta = 1$, $\det H = 8$ : maximum local, de note $72$. Même chose en $(-2 \,; -2)$.
:::

:::propriete id=prop-termes titre="Trois termes égaux"
Soit $C(x \,; y) = ax + by + \frac{c}{xy}$, avec $a, b, c, x, y$ strictement positifs. En son unique point critique, $ax = by = \frac{c}{xy}$.
:::

:::demonstration de=prop-termes
$\partial_x C = a - \frac{c}{x^2y} = 0$ donne $ax = \frac{c}{xy}$. $\partial_y C = 0$ donne $by = \frac{c}{xy}$. Alors $y = \frac{a}{b}x$ et $\frac{a^2}{b}x^3 = c$ : une seule solution positive.
:::

:::exemple titre="Un coût à deux facteurs"
Minimiser $C(x \,; y) = x + 4y + \frac{128}{xy}$ pour $x, y > 0$.

--- solution ---

1. $\partial_x C = 1 - \frac{128}{x^2y}$ et $\partial_y C = 4 - \frac{128}{xy^2}$.
2. Pentes nulles : $x = \frac{128}{xy}$ et $4y = \frac{128}{xy}$. Les trois termes sont égaux, donc $x = 4y$ et $16y^3 = 128$ : $(8 \,; 2)$.
3. $\alpha = \frac{256}{x^3y} = \frac14$, $\gamma = \frac{256}{xy^3} = 4$, $\beta = \frac{128}{x^2y^2} = \frac12$. $\det H = \frac34 > 0$ : minimum local, de coût $24$.
4. $C$ devient très grand près des bords et très loin. Le minimum global existe donc à l'intérieur ; c'est un point critique, et il n'y en a qu'un : c'est lui.
:::

:::finance sans_donnees="atelier fictif, pour montrer le geste"
Au meilleur point, un euro de plus sur le travail économise autant qu'un euro de plus sur les machines. Sinon, on déplacerait cet euro et le coût baisserait.
:::

:::exemple titre="La droite la plus proche de trois points"
Quelle droite $y = mx + p$ est la plus proche de $(0 \,; 1)$, $(1 \,; 2)$ et $(2 \,; 6)$, au sens de la somme des carrés des écarts ?

--- solution ---

1. $E(m \,; p) = (p - 1)^2 + (m + p - 2)^2 + (2m + p - 6)^2$.
2. Pentes nulles : $5m + 3p = 14$ et $m + p = 3$. Donc $m = \frac52$ et $p = \frac12$.
3. $\alpha = 10$, $\beta = 6$, $\gamma = 6$, $\det H = 24 > 0$ : minimum.
:::

:::attention
Un seul point critique, même s'il est un minimum local, ne prouve rien pour tout le plan : $x^2 + y^2(1 + x)^3$ a un minimum local en $(0 \,; 0)$, et vaut $-23$ en $(-3 \,; 2)$. Il faut regarder les bords et l'infini.
:::

:::point id=P4 type=nombre reponse="-10"
En un point critique, $\alpha = 2$, $\beta = 4$ et $\gamma = 3$. Combien vaut $\det H$ ?
:::

## Comme un quant {#S5}

1. $\alpha > 0$ **et** $\gamma < 0$ : $\alpha\gamma - \beta^2 < 0$ pour tout $\beta$. Toujours une selle.
2. $3h^2 + 2\beta hk + 12k^2$ n'est jamais négative tant que $\beta^2 \leq 36$, donc $\lvert \beta \rvert \leq 6$.
3. **Un minimum sur toute une droite** : $(x + y)^2$. Une vallée, avec $\det H = 0$.
4. **Un seul point critique, minimum local, pas global** : $x^2 + y^2(1 + x)^3$, qui vaut $-23$ en $(-3 \,; 2)$. À une variable, c'est impossible.
5. $(y - x^2)(y - 2x^2)$ : minimum en $(0 \,; 0)$ sur chaque droite, mais $-\frac{x^4}{4}$ le long de $y = \frac32x^2$. Ce n'est pas un minimum.

:::resume
- Extremum intérieur : gradient nul. La réciproque est fausse.
- Hessienne : $\alpha$, $\beta$, $\gamma$. Ordre 2 : le plan, plus la moitié de $Q$.
- Compléter le carré montre deux signes.
- $\det H < 0$ : selle. $\det H > 0$ : minimum si $\alpha > 0$, maximum si $\alpha < 0$. Nul : regarder autrement.
- Local n'est pas global : vérifier les bords et l'infini.
:::

:::references
- [mit-18-02] couvre : points critiques, dérivées secondes, moindres carrés ; en anglais.
- [mit-18-02sc] couvre : le même cours, organisé pour apprendre seul ; en anglais.
:::
