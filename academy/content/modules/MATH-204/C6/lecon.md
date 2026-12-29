## Un temps de retard {#S1}

:::presentation
Deux bassins, deux banques, une proie et son prédateur : les grandeurs du monde se poussent entre elles. On les décrit par une matrice de quatre nombres. Ses valeurs propres disent tout : si le système rentre, s'enfuit ou tourne, et à quelle vitesse.
:::

:::objectifs
- Lire un système et calculer la flèche en un point.
- Trouver les directions propres et leurs valeurs.
- Couper un départ en deux parts, et suivre chacune.
- Reconnaître un nœud, un col ou une spirale.
:::

## Lire quatre nombres {#S2}

:::definition id=def-systeme titre="Système linéaire"
$x' = ax + by$ et $y' = cx + dy$. On le range dans la matrice $M = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$. En chaque point, elle donne une **flèche** : la direction et la vitesse du mouvement. $a$ et $d$ disent ce que chacun se fait à lui-même ; $b$ et $c$, ce que chacun reçoit de l'autre.
:::

:::point id=P1 type=nombre reponse="4"
$x' = -2x + y$. Que vaut $x'$ au point $(3 ; 10)$ ?
:::

## Les routes droites {#S3}

:::propriete id=prop-directe titre="Solution sur une direction propre"
Si $Mv = \lambda v$, alors la solution qui part de $v$ est $e^{\lambda t}v$. Elle reste sur la droite de $v$.
:::

:::demonstration de=prop-directe
La dérivée de $e^{\lambda t}v$ est $\lambda e^{\lambda t}v$. Et $M(e^{\lambda t}v) = e^{\lambda t}Mv = \lambda e^{\lambda t}v$. Les deux sont égales, et en $t = 0$ on trouve bien $v$.
:::

:::methode titre="Trouver les valeurs propres d'une matrice 2 sur 2"
1. Somme : $T = a + d$.
2. Produit : $D = ad - bc$.
3. Résous $\lambda^2 - T\lambda + D = 0$.
4. Direction : cherche $v$ tel que $(a - \lambda)v_1 + bv_2 = 0$.
:::

:::point id=P2 type=nombre reponse="-6"
Matrice $\begin{pmatrix} -4 & 1 \\ 2 & -5 \end{pmatrix}$. Une valeur propre est $-3$. Quelle est l'autre ?
:::

## Partir d'ailleurs {#S4}

:::propriete id=prop-solution titre="Solution générale"
Avec deux valeurs propres différentes $\lambda$ et $\mu$, de vecteurs $v$ et $w$, toute solution s'écrit $\alpha e^{\lambda t}v + \beta e^{\mu t}w$. Les nombres $\alpha$ et $\beta$ se trouvent en $t = 0$.
:::

:::demonstration de=prop-solution
Chaque terme est une solution, et le système est linéaire : leur somme aussi. Les vecteurs $v$ et $w$ ne sont pas alignés, donc tout départ s'écrit $\alpha v + \beta w$. Et une seule solution part d'un point donné.
:::

:::point id=P3 type=nombre reponse="1"
$x = 5e^{-t} + 2e^{-6t}$. Laquelle des deux exponentielles domine à la fin : la première ou la seconde ? Réponds $1$ ou $2$.
:::

## Le dessin d'un système {#S5}

:::definition id=def-portrait titre="Portrait de phase"
Le dessin des trajectoires dans le plan. Deux valeurs négatives : un **nœud**, tout rentre. Deux valeurs positives : tout s'éloigne. Deux signes contraires : un **col**, presque tout s'éloigne.
:::

:::propriete id=prop-verdict titre="Le verdict sans résoudre"
- $D < 0$ : un col.
- $D > 0$ et $T < 0$ : tout rentre.
- $D > 0$ et $T > 0$ : tout s'éloigne.
- $T^2 - 4D < 0$ : ça tourne.
:::

:::demonstration de=prop-verdict
$D$ est le produit des valeurs propres et $T$ leur somme. Un produit négatif veut dire deux signes contraires. Un produit positif, deux signes égaux, que la somme révèle. Et si le discriminant $T^2 - 4D$ est négatif, les valeurs sont $\frac{T}{2} \pm i\beta$ : le signe de $T$ dit encore si l'on rentre.
:::

:::point id=P4 type=nombre reponse="-10"
Quel est le déterminant de $\begin{pmatrix} 1 & 3 \\ 4 & 2 \end{pmatrix}$ ?
:::

## Quand ça tourne {#S6}

:::propriete id=prop-spirale titre="Valeurs propres complexes"
Avec $\alpha \pm i\beta$, les trajectoires tournent. Un tour dure $\frac{2\pi}{\beta}$. À chaque instant, la taille est multipliée par $e^{\alpha t}$ : $\alpha < 0$, spirale qui rentre ; $\alpha = 0$, boucle fermée ; $\alpha > 0$, spirale qui sort.
:::

:::demonstration de=prop-spirale
$e^{(\alpha + i\beta)t} = e^{\alpha t}(\cos\beta t + i\sin\beta t)$. Le premier facteur change la taille. Le second revient à sa valeur dès que $\beta t = 2\pi$.
:::

:::point id=P5 type=nombre reponse="1.57" tolerance="0.02"
Les valeurs propres sont $-1 \pm 4i$. Combien de temps dure un tour ?
:::

## Un ressort est un système {#S7}

:::propriete id=prop-ordre titre="Second ordre en système"
$x'' + bx' + cx = 0$ équivaut, avec $v = x'$, à $x' = v$ et $v' = -cx - bv$. La matrice est $\begin{pmatrix} 0 & 1 \\ -c & -b \end{pmatrix}$.
:::

:::demonstration de=prop-ordre
On isole $x''$ : $x'' = -cx - bx'$. Comme $x'' = v'$ et $x' = v$, c'est la seconde ligne. La somme de la diagonale est $-b$ et le déterminant est $c$ : on retrouve $\lambda^2 + b\lambda + c = 0$.
:::

:::point id=P6 type=nombre reponse="-20"
$x'' + 6x' + 8x = 0$, avec $v = x'$. Que vaut $v'$ quand $x = 1$ et $v = 2$ ?
:::

## Comme en examen {#S8}

:::exemple titre="Roméo et Juliette, avec un peu de prudence"
$R' = -R + 2J$ et $J' = -2R - J$. Au départ, $R = 3$ et $J = 0$. Que devient l'histoire ?

--- solution ---

1. $T = -2$ et $D = 1 + 4 = 5$. $T^2 - 4D = -16$ : ça tourne.
2. Les valeurs propres sont $-1 \pm 2i$ : une spirale qui rentre.
3. Un tour dure $\frac{2\pi}{2} \approx 3{,}14$.
4. En un tour, la taille est multipliée par $e^{-3{,}14} \approx 0{,}043$.
5. $R = 3e^{-t}\cos 2t$ et $J = -3e^{-t}\sin 2t$ : ils se tournent autour, puis se calment.
:::

**Ton tour.** Choisis quatre nombres au hasard entre $-5$ et $5$, et écris la matrice. Calcule $T$ et $D$, puis annonce le dessin **avant** de chercher les valeurs propres. Recommence jusqu'à trouver une spirale.

## Récapitulatif {#S9}

:::resume
- Une matrice, une flèche en chaque point.
- $T = a + d$, $D = ad - bc$, puis $\lambda^2 - T\lambda + D = 0$.
- Départ : deux parts, deux exponentielles.
- La plus lente finit seule.
- $D < 0$ : col. Un $i$ : ça tourne.
- Second ordre : pose $v = x'$.
:::

:::references
- [mit-18-03] couvre : les systèmes linéaires, les valeurs propres et les portraits de phase ; en anglais.
:::
