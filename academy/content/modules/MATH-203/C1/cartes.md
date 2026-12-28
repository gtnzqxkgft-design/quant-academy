## Le robot dans le noir {#S1}

:::mission ref=K01 kp=MATH-203.C1:global retour=S6 titre="Tout au fond, vraiment ?"
Un robot cherche une épave au point le plus profond d'un lac. Il ne voit rien : il sent seulement la pente sous ses roues.
--- apres ---
Dans une seule grande cuvette, un creux est forcément **le** fond. Cette forme s'appelle **convexe**, et tu sais maintenant la reconnaître. C'est elle qui fait la différence entre « j'ai trouvé un creux » et « j'ai trouvé la réponse ».
:::

:::predire ref=K02 kp=MATH-203.C1:global confiance=oui titre="Deux creux"
Le robot ne sait que descendre.
--- apres ---
Un creux **local** peut cacher un creux plus profond. Descendre ne suffit pas : il faut connaître la forme du terrain.
:::

## Un segment qui reste dedans {#S2}

:::classer ref=K03 kp=MATH-203.C1:ensemble titre="Dedans, ou dehors ?"
Imagine une corde tendue entre deux points de la forme.
--- apres ---
Une forme sans creux ni trou est dite **convexe**.
:::

:::carte ref=K04/1 kp=MATH-203.C1:ensemble lire=def-ensemble figure=formes titre="Mélanger deux points"
Un point du segment est un **mélange** : $(1 - t)A + tB$, avec $t$ entre 0 et 1. À $t = 0$, tu es en $A$ ; à $t = 1$, en $B$.
:::

:::estompe ref=K05 kp=MATH-203.C1:ensemble montrer=1 parties=b,c titre="Sous la parabole"
L'ensemble $y \leq x^2$ contient $A = (-1 \,; 1)$ et $B = (1 \,; 1)$. Et leur milieu ?
--- etape but="Trouver le milieu" ---
Abscisse : $\frac{-1 + 1}{2} = 0$. Hauteur : $1$.
--- etape but="Regarder la parabole au même endroit" ---
Quelle est sa hauteur ?
--- etape but="Conclure" ---
Le milieu est-il dessous ?
:::

:::piege ref=K06 kp=MATH-203.C1:ensemble confiance=oui titre="Deux formes, une nouvelle"
--- apres ---
Chaque contrainte d'un problème découpe un ensemble. Si tous sont convexes, ce qu'il reste l'est aussi.
:::

:::carte ref=K07 kp=MATH-203.C1:ensemble titre="Des portefeuilles en triangle"
Un point peut aussi être une liste de poids : 50 %, 30 %, 20 %.
:::

:::recap refs=K04/2,P1 kp=MATH-203.C1:ensemble titre="Sans regarder"
:::

## La corde et la tangente {#S3}

:::predire ref=K08 kp=MATH-203.C1:corde confiance=oui titre="Tends une corde"
On passe des formes aux courbes. Même geste : on relie deux points.
--- apres ---
Une fonction est convexe quand **toutes** ses cordes passent au-dessus d'elle.
:::

:::exemple ref=K09 kp=MATH-203.C1:corde pourquoi_apres=1 titre="Au quart du chemin"
$f(x) = x^2$, de 1 à 5. On se place en 2.
--- etape but="Mélanger les hauteurs" ---
La corde part de la hauteur 1 et va vers 25. Au quart du chemin, on a fait un quart de la montée.
--- etape but="Lire la courbe" ---
On calcule $f$ au même endroit.
:::

:::manipuler ref=K10 kp=MATH-203.C1:corde modele=secante f="exp(x)" a=0 h=1 h_crans=-1.5,-1,-0.5,0.5,1,1.5 x_min=-2 x_max=2 y_min=-1 y_max=8 approximation=oui titre="La droite qui touche"
Change $h$, à gauche puis à droite, et regarde l'écart.
:::

:::carte ref=K11/1 kp=MATH-203.C1:corde lire=def-convexe figure=corde titre="Un plancher gratuit"
$$f(y) \geq f(x) + f'(x)(y - x)$$
Une seule tangente donne un **plancher** pour toute la courbe.
:::

:::carte ref=K12 kp=MATH-203.C1:corde titre="À toi : la tangente plate"
Un seul renseignement, pris en un seul point.
:::

:::recap refs=K11/2,P2 kp=MATH-203.C1:corde titre="Sans regarder"
:::

## La pente qui grandit {#S4}

:::predire ref=K13 kp=MATH-203.C1:critere confiance=oui titre="Marche vers la droite"
Tu traverses une cuvette de gauche à droite.
--- apres ---
Une pente qui grandit, c'est une dérivée seconde positive.
:::

:::classer ref=K14 kp=MATH-203.C1:critere titre="Convexe, concave, ou aucun ?"
Dérive deux fois, puis regarde le signe **partout**.
--- apres ---
Concave, c'est la même chose à l'envers : une bosse.
:::

:::estompe ref=K15 kp=MATH-203.C1:critere montrer=1 parties=b titre="Où commence la cuvette ?"
$f(x) = x^3 - 6x^2 + 5$, donc $f''(x) = 6x - 12$.
--- etape but="Essayer un point" ---
$f''(1) = -6$ : ici, c'est une bosse.
--- etape but="Trouver la frontière" ---
Cherche où $f''$ change de signe.
:::

:::carte ref=K16/1 kp=MATH-203.C1:critere lire=prop-seconde titre="Le test à une variable"
Si $f'' \geq 0$ sur tout l'intervalle, $f$ y est convexe.
:::

:::piege ref=K17 kp=MATH-203.C1:critere confiance=oui titre="Additionner, soustraire"
--- apres ---
Construis une fonction compliquée avec des morceaux convexes et des additions : elle est convexe, sans calcul.
:::

:::piege ref=K18 kp=MATH-203.C1:critere confiance=oui titre="Une pointe"
--- apres ---
Les fonctions à pointe sont partout en finance : une option en a une, juste au prix d'exercice.
:::

:::recap refs=K16/2,P3 kp=MATH-203.C1:critere titre="Sans regarder"
:::

## Deux variables {#S5}

:::predire ref=K19 kp=MATH-203.C1:hessienne confiance=oui titre="Deux cuvettes font-elles un bol ?"
On teste la direction des $x$, puis celle des $y$. Est-ce assez ?
--- apres ---
Il y a une infinité de directions. Le terme en $xy$ agit justement en diagonale.
:::

:::carte ref=K20 kp=MATH-203.C1:hessienne figure=deux-coupes titre="La matrice des dérivées secondes"
Elle contient tout ce qu'il faut pour juger **toutes** les directions d'un coup :
$$H = \begin{pmatrix} \alpha & \beta \\ \beta & \gamma \end{pmatrix}$$
:::

:::carte ref=K21/1 kp=MATH-203.C1:hessienne lire=prop-hessienne titre="Le test à deux variables"
$f$ est convexe quand, en **tout** point, $\alpha \geq 0$, $\gamma \geq 0$ et $\det H = \alpha\gamma - \beta^2 \geq 0$.
:::

:::estompe ref=K22 kp=MATH-203.C1:hessienne montrer=1 parties=b,c titre="Un bol penché"
$f(x \,; y) = 2x^2 + 2xy + 5y^2$.
--- etape but="Dériver deux fois en x" ---
$\alpha = 4$.
--- etape but="Le déterminant" ---
Il te faut aussi $\gamma$ et $\beta$.
--- etape but="Conclure" ---
Deux signes à regarder.
:::

:::manipuler ref=K23 kp=MATH-203.C1:hessienne modele=fonction famille=trinome a=1 b=0 b_min=0 b_max=4 b_pas=1 c=1 x_min=-4 x_max=2 y_min=-4 y_max=8 sans=racines,delta titre="Le terme croisé tire vers le bas"
Augmente $b$, cran par cran, et suis le point le plus bas.
:::

:::carte ref=K24/1 kp=MATH-203.C1:hessienne titre="À toi : la limite exacte"
Le bol tient tant que le terme croisé n'est pas trop fort.
:::

:::piege ref=K25 kp=MATH-203.C1:hessienne confiance=oui titre="Un déterminant positif, et alors ?"
--- apres ---
Deux questions, toujours : même sens partout ? et quel sens ?
:::

:::recap refs=K24/2,P4 kp=MATH-203.C1:hessienne titre="Sans regarder"
:::

## Un creux, donc le fond {#S6}

:::carte ref=K26 kp=MATH-203.C1:global lire=prop-global titre="La preuve tient en une corde"
Le résultat le plus utile du chapitre se démontre en quatre lignes. Remets-les dans l'ordre.
:::

:::piege ref=K27 kp=MATH-203.C1:global confiance=oui titre="Un seul fond ?"
--- apres ---
**Strictement** convexe : la corde ne touche la courbe qu'à ses deux bouts. Alors le minimum, s'il existe, est unique.
:::

:::recap refs=K11/3,K21/2 kp=MATH-203.C1:global titre="Sans regarder"
:::

## Comme un quant {#S7}

:::exemple ref=K28 kp=MATH-203.C1:melange pourquoi_apres=1 titre="Moitié, moitié"
Deux actifs non corrélés, de volatilité 20 % chacun.
--- etape but="Additionner les variances" ---
Sans corrélation, les variances s'additionnent, chacune avec le **carré** de son poids.
--- etape but="Revenir à la volatilité" ---
On prend la racine, puis on compare à 20 %.
:::

:::carte ref=K29 kp=MATH-203.C1:melange figure=melange titre="La courbe du risque"
Le risque d'un mélange se lit comme une courbe sous sa corde. C'est cela, la diversification.
:::

:::carte ref=K30 kp=MATH-203.C1:melange lire=prop-jensen titre="Pourquoi le hasard vaut cher"
Attention à l'ordre : la moyenne des paiements, ou le paiement de la moyenne ?
:::

:::pont ref=K32 kp=MATH-203.C1:global domaine=ia titre="Descendre sans voir"
Un réseau de neurones apprend en descendant une pente, comme le robot. Son terrain n'est **pas** convexe : c'est une des raisons pour lesquelles l'entraîner est un métier.
:::

:::carte ref=K31 kp=MATH-203.C1:global titre="Relis ce candidat"
Trois phrases, une seule erreur.
:::

:::recap refs=K16/3,P5 kp=MATH-203.C1:melange titre="Sans regarder"
:::
