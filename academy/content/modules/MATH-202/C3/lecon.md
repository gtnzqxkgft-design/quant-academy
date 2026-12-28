## Deux choses bougent en même temps {#S1}

:::presentation
Le prix d'une option change parce que l'action bouge, parce que le marché s'agite, et parce que le temps passe. Tout arrive en même temps. Ce chapitre apprend à démêler ces effets, puis à les additionner. La même règle explique pourquoi le gradient est à angle droit avec les lignes de niveau.
:::

:::objectifs
- Dériver une fonction le long d'un chemin.
- Distinguer l'effet direct du temps et la variation totale.
- Trouver la direction d'une ligne de niveau.
- Dériver une composée, une route à la fois.
- Additionner des taux de croissance, et savoir quand c'est interdit.
- Borner l'écart entre deux points.
:::

:::propriete id=prop-chaine titre="Règle de la chaîne"
Si $f$ est lisse et si le point $M(t) = (x(t) \,; y(t))$ a une vitesse $M'(t)$, alors $g(t) = f(M(t))$ est dérivable et
$$g'(t) = \nabla f(M(t)) \cdot M'(t) = \partial_x f\,x'(t) + \partial_y f\,y'(t).$$
:::

:::demonstration de=prop-chaine
Entre $t$ et $t + s$, le point avance de $\Delta$. Comme $f$ est lisse, $f(M + \Delta) - f(M) = \nabla f(M) \cdot \Delta + \lVert \Delta \rVert\,\varepsilon(\Delta)$, où $\varepsilon(\Delta)$ tend vers $0$ avec $\Delta$. On divise par $s$. Quand $s$ tend vers $0$, $\frac{\Delta}{s}$ tend vers $M'(t)$ et $\frac{\lVert \Delta \rVert}{\lvert s \rvert}$ reste borné, donc le reste tend vers $0$. Il reste $\nabla f(M(t)) \cdot M'(t)$.
:::

:::exemple titre="Vérifier sur un cas simple"
$f(x \,; y) = x^2y$, avec $x = 2t$ et $y = t + 1$. Quelle est la vitesse de $f$ en $t = 1$ ?

--- solution ---

1. Le point est en $(2 \,; 2)$ et sa vitesse est $(2 \,; 1)$.
2. $\nabla f = (2xy \,; x^2) = (8 \,; 4)$ en ce point.
3. $8 \times 2 + 4 \times 1 = 20$.
4. Autre chemin : $f = 4t^2(t + 1)$, de dérivée $12t^2 + 8t = 20$ en $t = 1$.
:::

:::propriete id=prop-temps-direct titre="Effet direct du temps"
Si $f$ dépend aussi directement de $t$, alors $g(t) = f(t \,; x(t) \,; y(t))$ vérifie
$$g'(t) = \partial_t f + \partial_x f\,x'(t) + \partial_y f\,y'(t).$$
:::

C'est la règle de la chaîne avec trois entrées, dont la première avance à la vitesse $1$. $\partial_t f$ garde $x$ et $y$ bloqués ; $g'(t)$ laisse tout bouger.

:::finance sans_donnees="contrats fictifs, pour montrer le geste"
Une option bouge de $0{,}50$ € par euro de cours, de $0{,}15$ € par point de volatilité (l'agitation du marché), et perd $0{,}06$ € par jour. L'action monte de $0{,}20$ € par jour, la volatilité baisse de $0{,}4$ point. Variation : $0{,}10 - 0{,}06 - 0{,}06 = -0{,}02$ € par jour.
:::

:::point id=P1 type=nombre reponse="5"
En $M(t)$, $\nabla f = (4 \,; 1)$ et $M'(t) = (2 \,; -3)$. À quelle vitesse $f$ varie-t-elle ?
:::

## Rester sur une ligne {#S2}

:::propriete id=prop-perpendiculaire titre="Gradient et ligne de niveau"
Si $f$ est lisse et $\nabla f(A) \neq (0 \,; 0)$, le gradient en $A$ est perpendiculaire à la ligne de niveau qui passe par $A$. Si $\partial_y f(A) \neq 0$, la pente de cette ligne sur la carte est $-\dfrac{\partial_x f(A)}{\partial_y f(A)}$.
:::

:::demonstration de=prop-perpendiculaire
On parcourt la ligne avec un point $M(t)$ de vitesse non nulle. (Un théorème plus avancé garantit que c'est possible quand le gradient n'est pas nul.) $g(t) = f(M(t))$ est constante, donc $0 = g'(t) = \nabla f \cdot M'(t)$. Avec une vitesse $(1 \,; m)$ : $\partial_x f + m\,\partial_y f = 0$, d'où $m$.
:::

:::exemple titre="Toucher une ligne"
Relief $f(x \,; y) = 20 - x^2 - 2y^2$, chemin $(t \,; 3 - t)$. Quand le chemin est-il à plat ?

--- solution ---

1. $\nabla f = (-2x \,; -4y) = (-2t \,; -12 + 4t)$ et $M'(t) = (1 \,; -1)$.
2. $g'(t) = -2t + 12 - 4t = 12 - 6t$, nul en $t = 2$.
3. En $(2 \,; 1)$, le chemin touche la ligne de niveau $14$. Il montait avant, il descend après.
:::

:::attention
Une pente nulle à un instant ne veut pas dire que l'on suit la ligne de niveau. Il faudrait une pente nulle à tout instant.
:::

:::point id=P2 type=nombre reponse="0.2"
La pente de $f$ par rapport à $x$ vaut $30$, $x$ avance à la vitesse $0{,}02$, et l'effet direct du temps est $-0{,}4$. À quelle vitesse $f$ varie-t-elle ?
:::

## Des fonctions dans des fonctions {#S3}

:::propriete id=prop-composee titre="Composée à deux étages"
Si $z = f(u \,; v)$, avec $u$ et $v$ fonctions de $x$ et $y$, toutes lisses, alors
$$\partial_x z = \partial_u f\,\partial_x u + \partial_v f\,\partial_x v, \qquad \partial_y z = \partial_u f\,\partial_y u + \partial_v f\,\partial_y v.$$
:::

:::demonstration de=prop-composee
On bloque $y$. Il ne reste qu'une entrée, $x$, qui joue le rôle du temps : on applique la règle de la chaîne au point $(u \,; v)$. De même en bloquant $x$.
:::

:::exemple titre="Deux routes"
$z = u^2v$, $u = x + 2y$, $v = xy$. Calculer $\nabla z$ en $(1 \,; 1)$.

--- solution ---

1. En $(1 \,; 1)$ : $u = 3$, $v = 1$, $\partial_u z = 2uv = 6$, $\partial_v z = u^2 = 9$.
2. $\partial_x z = 6 \times 1 + 9 \times 1 = 15$.
3. $\partial_y z = 6 \times 2 + 9 \times 1 = 21$.
:::

:::propriete id=prop-taux titre="Taux de croissance d'un produit"
Si $x$ et $y$ sont positifs et dérivables, le **taux de croissance** de $P = x^a y^b$ est
$$\frac{P'}{P} = a\,\frac{x'}{x} + b\,\frac{y'}{y}.$$
:::

:::demonstration de=prop-taux
$\ln P = a\ln x + b\ln y$. On dérive les deux côtés : la dérivée de $\ln x(t)$ est $\frac{x'(t)}{x(t)}$.
:::

:::finance faits="spy_var_2025_pct,eurusd_var_2025_pct,spy_var_2025_eur_pct"
En 2025, dividendes réinvestis, le fonds SPY a gagné $17{,}72$ % en dollars et l'euro a gagné $12{,}89$ % face au dollar. En euros, le gain n'est pas la différence : $\frac{1{,}1772}{1{,}1289} - 1 \approx 4{,}28$ %. Avec les logarithmes, en revanche, la soustraction est exacte. Un résultat passé ne dit rien de la suite.
:::

:::point id=P3 type=nombre reponse="8"
$z = u^2 + v$, avec $u = x + y$ et $v = xy$. Combien vaut $\partial_x z$ en $(1 \,; 2)$ ?
:::

## Du premier point au dernier {#S4}

:::propriete id=prop-segment titre="Accroissements finis le long d'un segment"
Soit $f$ lisse sur un domaine qui contient tout le segment de $A$ à $B$. On note $h = B - A$ le déplacement de $A$ à $B$. Il existe un point $C$ du segment tel que $f(B) - f(A) = \nabla f(C) \cdot h$. Si $\lVert \nabla f \rVert \leq m$ sur le segment, alors $\lvert f(B) - f(A) \rvert \leq m\,\lVert h \rVert$.
:::

:::demonstration de=prop-segment
1. On pose $g(t) = f(A + th)$ pour $t$ entre $0$ et $1$. C'est une fonction d'une seule variable.
2. Règle de la chaîne : $g'(t) = \nabla f(A + th) \cdot h$.
3. Accroissements finis à une variable : il existe $c$ entre $0$ et $1$ tel que $g(1) - g(0) = g'(c)$. On prend $C = A + ch$.
4. Cauchy-Schwarz : $\lvert \nabla f(C) \cdot h \rvert \leq m\,\lVert h \rVert$.
:::

:::exemple titre="Une marge garantie"
La température d'une plaque ne varie jamais de plus de $1{,}5$ °C par cm. Il fait $40$ °C en $(0 \,; 0)$. Que peut-on dire en $(6 \,; 8)$, à $10$ cm de là ?

--- solution ---

L'écart est d'au plus $1{,}5 \times 10 = 15$ °C : la température est entre $25$ et $55$ °C.
:::

:::attention
Si le gradient est nul partout, $f$ est constante **sur chaque morceau** du domaine. Sur deux îles séparées, elle peut prendre deux valeurs.
:::

:::point id=P4 type=nombre reponse="30"
$\lVert \nabla f \rVert \leq 3$ partout. Quel est l'écart maximal entre $f(0 \,; 0)$ et $f(6 \,; 8)$ ?
:::

## Comme un quant {#S5}

1. **L'échelle** : $x^2 + y^2 = 25$, donc $x\,x' + y\,y' = 0$. Avec $x = 3$, $y = 4$ et $x' = 0{,}8$ : $y' = -0{,}6$ m/s.
2. $(1 + t)^{t^2}$ **en** $1$ : dériver la base, puis l'exposant, et additionner. $1 + 4\ln 2 \approx 3{,}77$.
3. **Suivre le gradient** : si $M' = \nabla f$, alors $g' = \lVert \nabla f \rVert^2$. Pour $x^2 + y^2$ en $(1 \,; 2)$ : $20$.
4. $f(tx \,; ty) = t^2 f(x \,; y)$ : en dérivant en $t = 1$, $x\,\partial_x f + y\,\partial_y f = 2f$. D'où $f(3 \,; 1) = 7$.
5. **Gradient nul partout** : $f$ est constante si deux points quelconques se relient par des segments du domaine. Sinon, elle ne l'est que par morceaux.

:::resume
- Le long d'un chemin : $g'(t) = \nabla f(M(t)) \cdot M'(t)$, gradient pris au point $M(t)$.
- L'effet direct du temps s'ajoute.
- Le gradient est perpendiculaire à la ligne de niveau.
- Composée : multiplier le long d'une route, additionner les routes.
- Les taux instantanés d'un produit s'ajoutent ; les pourcentages d'une longue période, non.
- Pente bornée par $m$ : écart d'au plus $m$ fois la distance, si le segment est dans le domaine.
:::

:::references
- [mit-18-02] couvre : règle de la chaîne, gradient et lignes de niveau ; en anglais.
- [mit-18-02sc] couvre : le même cours, organisé pour apprendre seul ; en anglais.
:::
