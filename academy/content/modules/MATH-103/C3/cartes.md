## Une vitesse entre deux instants {#S1}

:::mission ref=K01 kp=MATH-103.C3:definition retour=S5 titre="Moteurs coupés à la quatrième seconde"
Après l'arrêt des moteurs, la hauteur atteinte ne dépendra plus que d'une chose : la vitesse à cet instant. Personne ne l'a mesurée. On n'a que la formule de la hauteur.
--- apres ---
Entre $4$ et $4 + h$, la vitesse moyenne vaut $24 + 3h$. Quand $h$ rétrécit, elle se rapproche d'un nombre et d'un seul : la vitesse **à cet instant**. Elle s'appelle un **nombre dérivé**.
:::

:::predire ref=K02 kp=MATH-103.C3:taux titre="Deux horloges, un train"
Deux gares notent l'heure de passage. C'est tout ce que l'on a.
--- apres ---
Avec deux mesures, on obtient une moyenne. Pour approcher la vitesse d'un instant, une seule solution : rapprocher la seconde mesure de la première.
:::

:::carte ref=K03 kp=MATH-103.C3:taux lire=def-taux titre="Le taux d'accroissement"
Le **taux d'accroissement** de $f$ entre $a$ et $b$ est $\dfrac{f(b) - f(a)}{b - a}$ : de combien $f$ change, **par unité** de $x$. Sur un dessin, c'est la pente de la **corde**, la droite qui joint les deux points de la courbe.
:::

:::classer ref=K04 kp=MATH-103.C3:taux titre="Un calcul, trois métiers"
Regarde l'unité de $f$, puis celle de $x$.
:::

:::piege ref=K05 kp=MATH-103.C3:taux confiance=oui titre="Reculer pour mesurer"
--- apres ---
$h$ peut être négatif : on compare alors avec un point **avant** $a$. Les deux signes moins se compensent. Le taux dit si la courbe monte, pas dans quel sens tu marches.
:::

:::manipuler modele=secante f="x^2/2 - x" a=3 h=2 h_crans=-2,-1,-0.5,-0.1,-0.01,0.01,0.1,0.5,1,2 x_min=-1 x_max=6 sans=derivee ref=K06 kp=MATH-103.C3:definition titre="La corde qui se raccourcit"
Rapproche le second point du premier, par la droite puis par la gauche. Surveille la pente de la corde.
--- apres ---
La corde disparaît, mais sa pente, elle, se stabilise. C'est une limite, exactement comme au chapitre précédent : un trou que l'on rebouche.
:::

:::recap refs=P1,K03 titre="Sans regarder"
:::

## La vitesse d'un instant {#S2}

:::predire ref=K07 kp=MATH-103.C3:definition titre="Pourquoi pas zéro tout de suite ?"
Si l'on veut l'instant exact, il semble naturel de poser $h = 0$. Essaie.
--- apres ---
On ne peut pas arriver en $h = 0$, mais on peut voir où l'on va. La limite fait ce que le calcul direct ne sait pas faire.
:::

:::carte ref=K08 kp=MATH-103.C3:definition lire=def-derivee figure=corde-tangente titre="Le nombre dérivé"
Le **nombre dérivé** de $f$ en $a$, noté $f'(a)$ (« f prime de a »), est la limite du taux d'accroissement entre $a$ et $a + h$ quand $h$ tend vers $0$. C'est la pente de la courbe **au point** $a$.
:::

:::exemple ref=K09 kp=MATH-103.C3:definition pourquoi_apres=3 titre="La pente de x au carré en 5"
Calcule $f'(5)$ pour $f(x) = x^2$. Trois gestes, toujours les mêmes.
--- etape but="Écrire la différence et développer" ---
$(5 + h)^2 - 25 = 25 + 10h + h^2 - 25 = 10h + h^2$.
--- etape but="Diviser par h et simplifier" ---
$\dfrac{10h + h^2}{h} = 10 + h$.
--- etape but="Faire tendre h vers zéro" ---
$10 + h$ tend vers $10$ : $f'(5) = 10$.
:::

:::estompe ref=K10 kp=MATH-103.C3:definition montrer=0 titre="Un calcul pour tous les points : la preuve"
**L'idée** : remplacer $5$ par une lettre, et ne plus jamais refaire ce calcul.
--- etape but="Développer la différence" ---
$(a + h)^2 - a^2 = 2ah + h^2$.
--- etape but="Simplifier par h" ---
$\dfrac{2ah + h^2}{h} = 2a + h$.
--- etape but="Passer à la limite" ---
$2a + h$ tend vers $2a$. La dérivée de $x^2$ en $a$ est $2a$.
:::

:::carte ref=K11 kp=MATH-103.C3:definition titre="À toi, sans aide : une autre pente"
Les trois gestes, seul : la différence, la division par $h$, la limite.
:::

:::estompe ref=K12 kp=MATH-103.C3:definition montrer=0 titre="La pente de un sur x : la preuve"
**L'idée** : une différence de fractions se met d'abord sur un seul dénominateur.
--- etape but="Une seule fraction" ---
$\dfrac{1}{a+h} - \dfrac{1}{a} = \dfrac{-h}{a(a+h)}$.
--- etape but="Simplifier par h" ---
$\dfrac{-1}{a(a+h)}$.
--- etape but="Passer à la limite" ---
La dérivée de $\dfrac{1}{x}$ en $a$ est $-\dfrac{1}{a^2}$.
:::

:::carte ref=K13 kp=MATH-103.C3:definition titre="La racine, un trou déjà rebouché"
Tu as déjà levé une limite de ce genre, avec $\sqrt{x + 4} - 2$. C'était une pente cachée : celle de la racine en $4$.
:::

:::predire ref=K14 kp=MATH-103.C3:interpreter titre="Un nombre, mais de quoi ?"
Un nombre sans unité ne veut rien dire. Retrouve la phrase cachée derrière l'écriture.
--- apres ---
$f'(a)$ se compte en **unité de** $f$ **par unité de** $x$. Avant tout calcul, dis la phrase à voix haute.
:::

:::classer ref=K15 kp=MATH-103.C3:interpreter titre="À chacun son unité"
Divise l'unité de $f$ par l'unité de $x$.
:::

:::piege ref=K16/1 kp=MATH-103.C3:interpreter confiance=oui titre="La pièce de trop"
--- apres ---
Coût **marginal** : ce que coûte la pièce suivante. Coût **moyen** : ce qu'ont coûté toutes les autres. Pour décider d'un pas de plus, c'est le premier qu'il faut regarder.
:::

:::pont ref=K17 kp=MATH-103.C3:interpreter domaine=finance titre="L'inflation baisse, et les prix ?"
Ces trois nombres sont réels. On les lit souvent de travers.
--- apres ---
Prix, inflation : une hauteur et sa pente. « L'inflation ralentit » parle même de la pente de la pente. Retiens la question : de quelle courbe parle cette phrase ?
:::

:::recap refs=P2,K05 titre="Sans regarder"
:::

## La droite qui colle {#S3}

:::predire ref=K18 kp=MATH-103.C3:tangente titre="La bonne pente, au bon endroit"
Près d'un point, une courbe ressemble à une droite. Laquelle ?
--- apres ---
Cette droite s'appelle la **tangente**. Deux nombres suffisent : la hauteur du point et la pente de la courbe en ce point.
:::

:::carte ref=K19 kp=MATH-103.C3:tangente lire=def-tangente figure=zoom titre="La tangente"
La **tangente** à la courbe de $f$ au point d'abscisse $a$ est la droite qui passe par $(a \, ; f(a))$ avec la pente $f'(a)$ : $y = f(a) + f'(a)(x - a)$. Agrandis la courbe autour du point : tu ne la distingues plus de sa tangente.
:::

:::piege ref=K20 kp=MATH-103.C3:tangente confiance=oui titre="Tangente à un drôle d'endroit"
--- apres ---
« Une tangente touche la courbe en un seul point » est vrai pour un cercle, pas pour une courbe quelconque. Une seule chose définit la tangente : la bonne pente au bon point.
:::

:::estompe ref=K21 kp=MATH-103.C3:tangente montrer=0 titre="Une tangente en trois nombres"
Hauteur, pente, équation. Toujours dans cet ordre.
--- etape but="La hauteur du point" ---
$f(2) = \dfrac{1}{2}$.
--- etape but="La pente en ce point" ---
La dérivée de $\dfrac{1}{x}$ en $a$ est $-\dfrac{1}{a^2}$ : en $2$, $-\dfrac{1}{4}$.
--- etape but="L'équation" ---
$y = \dfrac{1}{2} - \dfrac{1}{4}(x - 2) = -\dfrac{x}{4} + 1$.
:::

:::carte ref=K22 kp=MATH-103.C3:tangente titre="À toi, sans aide : une tangente"
Vérifie à la fin en remplaçant $x$ par l'abscisse du point : tu dois retomber sur sa hauteur.
:::

:::pont ref=K23 kp=MATH-103.C3:interpreter domaine=physique titre="Position, vitesse, accélération"
La vitesse est la dérivée de la position. L'accélération est la dérivée de la vitesse.
--- apres ---
Une hauteur en $t^2$ donne une vitesse en $t$ et une accélération constante. C'est exactement ce que fait une chute libre, et c'est pour cela que la dérivée a été inventée.
:::

:::recap refs=P3,K13 titre="Sans regarder"
:::

## Là où il n'y a pas de tangente {#S4}

:::manipuler modele=secante f="abs(x - 2)" a=2 h=1 h_crans=-1,-0.5,-0.1,-0.01,0.01,0.1,0.5,1 x_min=0 x_max=4 masquer=derivee ref=K24 kp=MATH-103.C3:non-derivable titre="Par la gauche, par la droite"
Approche-toi du point d'un côté, puis de l'autre. La pente se décide-t-elle ?
--- apres ---
De chaque côté, tout est simple. C'est au milieu que rien ne va : deux pentes pour un seul point. On dit que la fonction n'est **pas dérivable** en ce point.
:::

:::carte ref=K25 kp=MATH-103.C3:non-derivable lire=def-derivable titre="Le mot pour le dire : « dérivable »"
$f$ est **dérivable en** $a$ si son taux d'accroissement entre $a$ et $a + h$ a une limite, et si cette limite est un **nombre**. Une pointe, un saut, une tangente verticale : dans ces trois cas, elle ne l'est pas.
:::

:::piege ref=K26 kp=MATH-103.C3:non-derivable confiance=oui titre="Une courbe toute lisse, et pourtant"
--- apres ---
Ni pointe, ni saut. Mais en $0$, la courbe de $\sqrt{x}$ part tout droit vers le haut. Une pente infinie n'est pas un nombre : la fonction n'est pas dérivable en $0$.
:::

:::estompe ref=K27 kp=MATH-103.C3:non-derivable montrer=0 titre="Dérivable, donc continue : la preuve"
**L'idée** : si la pente est un nombre, un petit pas ne peut pas produire un grand saut.
--- etape but="Retrouver la différence" ---
$f(a + h) - f(a) = T \times h$.
--- etape but="Passer à la limite" ---
$T$ tend vers un nombre, $h$ tend vers $0$ : le produit tend vers $0$. Donc $f(a+h)$ tend vers $f(a)$.
--- etape but="Regarder la phrase inverse" ---
Elle est fausse : $\lvert x \rvert$ est continue en $0$ et n'y est pas dérivable.
:::

:::pont ref=K28 kp=MATH-103.C3:non-derivable domaine=finance titre="Une pointe à cinquante euros"
Une **option d'achat** est un droit, pas une obligation. Son gain est une courbe faite de deux droites.
--- apres ---
Pour se protéger, le vendeur de l'option détient une part du titre égale à la pente. À la pointe, cette pente hésite entre $0$ et $1$ : il ne sait plus combien en garder.
:::

:::predire ref=K29 kp=MATH-103.C3:fonction-derivee titre="Dessiner une vitesse"
Tu vois la hauteur. Imagine le compteur de vitesse, instant après instant.
--- apres ---
En chaque point, la courbe a une pente. En notant toutes ces pentes, on obtient une **nouvelle fonction**, notée $f'$.
:::

:::manipuler modele=secante f="x^3/3 - 4*x" a=0 a_min=-3 a_max=3 a_pas=0.5 h=0.1 h_crans=-0.1,0.01,0.1 x_min=-3.5 x_max=3.5 ref=K30 kp=MATH-103.C3:fonction-derivee titre="Où la pente s'annule"
Déplace le point le long de la courbe, d'un bout à l'autre. Suis le nombre dérivé.
--- apres ---
Là où la pente s'annule, la courbe est plate un instant : un sommet ou un creux. Le chapitre sur les variations en fera un outil.
:::

:::carte ref=K31 kp=MATH-103.C3:fonction-derivee lire=def-fonction-derivee figure=f-et-pente titre="La fonction dérivée"
La **fonction dérivée** $f'$ donne, pour chaque $x$, la pente de la courbe de $f$ en ce point. Là où $f$ monte, $f'$ est positive ; là où $f$ descend, elle est négative.
:::

:::piege ref=K32 kp=MATH-103.C3:fonction-derivee confiance=oui titre="Haut et bas, montée et descente"
--- apres ---
Prochain écran, un programme estime la pente de $x^3$ en $1$. Son taux vaut $3 + 3h + h^2$ : de quoi prévoir chaque ligne de tête.
:::

:::python kp=MATH-103.C3:definition titre="La machine s'approche"
```python
for h in [1, 0.1, 0.01]:
    taux = ((1 + h)**3 - 1) / h
    print(round(taux, 4))
```
```sortie
7.0
3.31
3.0301
```
:::

:::piege ref=K33 kp=MATH-103.C3:definition confiance=oui titre="Plus petit, donc meilleur ?"
--- apres ---
Un programme prend souvent $h$ autour d'un cent-millième : assez petit pour la limite, assez grand pour la machine. Un résultat affiché n'est pas forcément un résultat juste.
:::

:::recap refs=P4,K16/2 titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K34 kp=MATH-103.C3:non-derivable confiance=oui titre="Une valeur absolue suspecte"
La valeur absolue fait souvent une pointe. Souvent.
:::

:::carte ref=K35 kp=MATH-103.C3:tangente titre="Deux tangentes par un même point"
Fais un dessin : la parabole, le point en dessous, et deux droites qui la frôlent.
:::

:::carte ref=K36 kp=MATH-103.C3:tangente titre="Un triangle qui change de forme"
Quand le point glisse sur la courbe, le triangle s'étire. Et son aire ?
:::

:::carte ref=K37 kp=MATH-103.C3:non-derivable titre="Un programme trop sûr de lui"
Cette formule symétrique est très employée, car elle est plus précise que l'autre. Presque toujours.
:::

:::classer ref=K38 kp=MATH-103.C3:fonction-derivee titre="Une phrase de journal"
Deux dérivées se cachent dans une seule phrase.
:::
