## Le robot dans le noir {#S1}

:::presentation
Optimiser, c'est chercher le meilleur choix : le coût le plus bas, le risque le plus faible. Une descente mène toujours à un creux ; mais ce creux est-il le plus bas de tous ? Pour une classe de fonctions, la réponse est oui. Ce chapitre apprend à reconnaître cette classe : les fonctions convexes.
:::

:::objectifs
- Reconnaître un ensemble convexe et une fonction convexe.
- Utiliser la corde, la tangente et la dérivée seconde.
- Vérifier la convexité d'une fonction de deux variables par sa hessienne.
- Démontrer qu'un creux d'une fonction convexe est son minimum.
:::

Notations du module *Calcul multivarié* : $\alpha = \partial_{xx} f$, $\beta = \partial_{xy} f$, $\gamma = \partial_{yy} f$ et $\det H = \alpha\gamma - \beta^2$.

## Un segment qui reste dedans {#S2}

:::definition id=def-ensemble titre="Ensemble convexe"
Un ensemble $E$ est convexe si, pour tous points $A$ et $B$ de $E$ et tout $t$ entre $0$ et $1$, le point $(1 - t)A + tB$ est encore dans $E$.
:::

Un seul segment qui sort prouve que l'ensemble n'est pas convexe. L'intersection de deux ensembles convexes est convexe ; leur réunion ne l'est pas toujours.

:::exemple titre="L'ensemble des portefeuilles"
Montrer que les poids $(p \,; q \,; r)$ positifs ou nuls, de somme $1$, forment un ensemble convexe.

--- solution ---
Prenons deux portefeuilles $A$ et $B$. Chaque poids de $(1 - t)A + tB$ est un mélange de deux nombres positifs ou nuls : il est positif ou nul. La somme des poids vaut $(1 - t) \times 1 + t \times 1 = 1$.
:::

:::point id=P1 type=vecteur reponse="(4 ; 6)"
$A = (2 \,; 8)$ et $B = (10 \,; 0)$. Quel point est au quart du chemin de $A$ vers $B$ ?
:::

## La corde et la tangente {#S3}

:::definition id=def-convexe titre="Fonction convexe"
$f$, définie sur un ensemble convexe, est convexe si, pour tous $x$, $y$ et tout $t$ entre $0$ et $1$ :
$$f((1 - t)x + ty) \leq (1 - t)f(x) + tf(y).$$

La courbe est sous ses cordes. $f$ est concave si $-f$ est convexe. Si $f$ est dérivable, être convexe revient à être au-dessus de toutes ses tangentes :
$$f(y) \geq f(x) + f'(x)(y - x).$$
:::

:::exemple titre="Le carré est convexe"
Montrer que $f(x) = x^2$ est au-dessus de ses tangentes.

--- solution ---
$y^2 - x^2 - 2x(y - x) = y^2 - 2xy + x^2 = (y - x)^2 \geq 0$.
:::

:::point id=P2 type=nombre reponse="13"
$f$ est convexe, $f(2) = 1$ et $f'(2) = 4$. Quelle est la plus petite valeur possible de $f(5)$ ?
:::

## La pente qui grandit {#S4}

:::propriete id=prop-seconde titre="Critère à une variable"
Si $f$ est deux fois dérivable sur un intervalle, elle y est convexe si et seulement si $f'' \geq 0$ sur tout l'intervalle.
:::

La somme de deux fonctions convexes, le produit par un nombre positif et le maximum de deux fonctions convexes restent convexes. La différence, non. Une fonction peut être convexe sans être dérivable partout : $|x|$ l'est.

:::point id=P3 type=nombre reponse="-3"
À partir de quel $x$ la fonction $f(x) = x^3 + 9x^2$ est-elle convexe ?
:::

## Deux variables {#S5}

:::propriete id=prop-hessienne titre="Critère à deux variables"
Soit $f$ deux fois dérivable, à dérivées secondes continues, sur un ensemble convexe ouvert du plan. $f$ est convexe si et seulement si, en tout point : $\alpha \geq 0$, $\gamma \geq 0$ et $\alpha\gamma - \beta^2 \geq 0$.
:::

:::demonstration de=prop-hessienne
Fixons un point et une direction $(u \,; v)$. Le long de cette droite, $f$ devient une fonction d'une variable, de dérivée seconde $\alpha u^2 + 2\beta uv + \gamma v^2$. $f$ est convexe quand cette expression est positive ou nulle pour toutes les directions, en tout point. Si $\alpha > 0$, elle s'écrit $\alpha\left(u + \frac{\beta}{\alpha}v\right)^2 + \frac{\alpha\gamma - \beta^2}{\alpha}v^2$ : elle est toujours positive ou nulle exactement quand $\alpha\gamma - \beta^2 \geq 0$. Si $\alpha = 0$, elle vaut $v(2\beta u + \gamma v)$ : il faut $\beta = 0$ et $\gamma \geq 0$, ce que disent aussi les trois conditions.
:::

En dimension plus grande, la condition devient : toutes les valeurs propres de $H$ sont positives ou nulles.

:::exemple titre="Deux coupes ne suffisent pas"
$f(x \,; y) = x^2 + 3xy + y^2$ est-elle convexe ?

--- solution ---
$\alpha = \gamma = 2$ et $\beta = 3$ : $\det H = 4 - 9 = -5 < 0$. Non. D'ailleurs $f(1 \,; -1) = -1 < f(0 \,; 0)$.
:::

:::point id=P4 type=nombre reponse="15"
$f(x \,; y) = 2x^2 + 3xy + 3y^2$. Combien vaut $\det H$ ?
:::

## Un creux, donc le fond {#S6}

:::propriete id=prop-global titre="Minimum local, minimum global"
Si $f$ est convexe, tout minimum local de $f$ est un minimum global. Si de plus $f$ est dérivable, tout point où sa pente, ou son gradient, est nul est un minimum global.
:::

:::demonstration de=prop-global
Soit $x$ un minimum local. Supposons $f(y) < f(x)$ pour un certain $y$. Pour tout $t$ entre $0$ et $1$, $t \neq 0$ :
$$f((1 - t)x + ty) \leq (1 - t)f(x) + tf(y) < f(x).$$
Pour $t$ très petit, ce point est aussi près que l'on veut de $x$, et plus bas que lui : contradiction. Pour la seconde partie, la tangente est horizontale : $f(y) \geq f(x) + 0$ pour tout $y$.
:::

:::attention
Convexe ne veut pas dire « a un minimum » : $e^x$ est convexe et n'en a pas. Et un minimum peut être atteint en plusieurs points, quand le fond est plat.
:::

## Comme un quant {#S7}

:::propriete id=prop-jensen titre="Inégalité de Jensen"
Si $f$ est convexe et si $X$ et $f(X)$ ont une espérance :
$$\mathbb{E}[f(X)] \geq f(\mathbb{E}[X]).$$
:::

:::demonstration de=prop-jensen
Notons $m = \mathbb{E}[X]$. Une fonction convexe reste au-dessus d'une droite qui la touche en $m$ : $f(X) \geq f(m) + p(X - m)$, où $p$ est la pente de cette droite. On prend l'espérance : le dernier terme disparaît, car $\mathbb{E}[X - m] = 0$.
:::

:::finance sans_donnees="actifs fictifs, pour montrer le geste"
Le paiement d'une option d'achat est convexe : avec le même prix moyen, un actif plus agité donne un paiement moyen plus élevé. La volatilité d'un portefeuille est une fonction convexe de ses poids : mélanger ne donne jamais plus que la moyenne des risques.
:::

:::point id=P5 type=nombre reponse="15" unite="€"
Un actif vaudra $80$ ou $120$ €, avec la même probabilité. Une option paie ce qui dépasse $90$ €. Quel est son paiement moyen, en € ?
:::

:::resume
- Ensemble convexe : le segment entre deux points reste dedans.
- Fonction convexe : sous ses cordes, au-dessus de ses tangentes.
- Une variable : $f'' \geq 0$. Deux variables : $\alpha, \gamma \geq 0$ et $\det H \geq 0$.
- Pour une fonction convexe, un creux est le point le plus bas de tous.
- Jensen : la moyenne des images dépasse l'image de la moyenne.
:::

:::references
- [mit-18-02] couvre : la hessienne et les extremums à deux variables ; cours gratuit, en anglais.
- [mit-18-06] couvre : les matrices définies positives et leurs valeurs propres ; cours gratuit, en anglais.
- [bkm-investments] couvre : la diversification et le risque d'un mélange de deux actifs.
:::
