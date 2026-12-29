## Que des plus, et pourtant {#S1}

:::mission ref=K01 kp=MATH-302.C2:forme retour=S4 titre="Que des signes plus"
Trois termes, trois coefficients positifs. Choisis tes deux nombres.
--- apres ---
Une matrice symétrique cache une surface : une cuvette, un dôme ou un col. Savoir laquelle, c'est savoir si une variance a un sens, et si un point est un minimum.
:::

:::predire ref=K02 kp=MATH-302.C2:signe figure=niveaux titre="Deux cartes de randonnée"
Les nombres sont les altitudes. Le centre est à 0.
--- apres ---
Toutes les formes $ax^2 + bxy + cy^2$ dessinent l'un de ces paysages. Il reste à le lire dans une matrice.
:::

## De la formule à la matrice {#S2}

:::carte ref=K03/1 kp=MATH-302.C2:forme lire=def-forme titre="Un terme pour deux cases"
Le terme $xy$ n'a pas une case à lui : il en a deux.
:::

:::estompe ref=K05 kp=MATH-302.C2:forme montrer=0 titre="Ranger, puis essayer"
**L'idée** : les carrés vont sur la diagonale, le reste se partage.
--- etape but="Le carré de x" ---
3, en haut à gauche.
--- etape but="Le terme du milieu" ---
4, partagé en deux : 2 de chaque côté.
--- etape but="Un essai" ---
$q(1 \,; -2) = 3 - 8 + 4 = -1$.
:::

:::carte ref=K30/1 kp=MATH-302.C2:forme titre="Dans l'autre sens"
De la matrice vers la formule, cette fois.
:::

:::carte ref=K04/1 kp=MATH-302.C2:forme titre="Une flèche bien choisie"
Quand on doute du signe, on commence par cette flèche-là.
:::

:::recap refs=P1,K03/2 kp=MATH-302.C2:forme titre="La moitié, deux fois"
:::

## Cuvette ou col ? {#S3}

:::manipuler modele=fonction famille=trinome a=1 b=-4 c=3 x=0 x_min=0 x_max=4 x_pas=1 y_min=-2 y_max=4 nom_x="x" nom_y="q(x ; 1)" sans=racines,delta,sommet,formule ref=K09 kp=MATH-302.C2:signe titre="Une tranche de la surface"
Avance d'un pas à la fois, et surveille l'axe.
--- apres ---
Un seul point sous l'axe suffit : la surface n'est pas une cuvette.
:::

:::classer ref=K06 kp=MATH-302.C2:signe titre="Lire les valeurs propres"
Trois matrices, connues seulement par leurs valeurs propres.
:::

:::carte ref=K07/1 kp=MATH-302.C2:signe lire=prop-signe titre="Le point le plus bas du tour"
Fais tourner la flèche, et garde la plus petite valeur.
:::

:::piege ref=K08 kp=MATH-302.C2:signe confiance=oui titre="Que des nombres positifs"
Regarde bien le mot **définie**.
--- apres ---
« Définie positive » parle de la **forme**, pour toutes les flèches. Cela ne dit rien du signe des cases.
:::

:::carte ref=K28 kp=MATH-302.C2:signe titre="Un dôme"
Il existe aussi des surfaces qui descendent de tous les côtés.
:::

:::recap refs=P2,K07/2 kp=MATH-302.C2:signe titre="La plus petite valeur propre"
:::

## Trancher sans valeur propre {#S4}

:::estompe ref=K11 kp=MATH-302.C2:sylvester montrer=0 titre="Trois carrés, à partir du coin"
**L'idée** : agrandir le carré, et vérifier un signe à chaque fois.
--- etape but="Taille 1" ---
2.
--- etape but="Taille 2" ---
$2 \times 2 - 1 \times 1 = 3$.
--- etape but="Taille 3" ---
$2 \times 3 - 1 \times 2 = 4$.
:::

:::carte ref=K29/1 kp=MATH-302.C2:sylvester lire=prop-sylvester titre="Le critère, en deux nombres"
Le premier est la case du coin. Voici le second.
:::

:::carte ref=K12 kp=MATH-302.C2:sylvester titre="Au premier coup d'œil"
Parfois, une seule case suffit.
:::

:::carte ref=K10/1 kp=MATH-302.C2:sylvester titre="Jusqu'où peut aller le lien ?"
La diagonale est fixée. On augmente $b$, doucement.
:::

:::carte ref=K27 kp=MATH-302.C2:sylvester titre="Au fond, ou au sommet ?"
C'est ainsi que l'on classe les points plats d'une fonction.
:::

:::recap refs=P3,K29/2 kp=MATH-302.C2:sylvester titre="Le coin, puis le déterminant"
:::

## La racine d'une matrice {#S5}

:::predire ref=K14/1 kp=MATH-302.C2:cholesky titre="Une matrice fois son reflet"
$L^{T}$ est $L$, retournée autour de sa diagonale.
--- apres ---
On peut aussi faire le chemin inverse : partir du produit, et retrouver $L$. C'est la **factorisation de Cholesky**.
:::

:::exemple ref=K15/1 kp=MATH-302.C2:cholesky pourquoi_apres=2 titre="La première colonne"
On cherche $L$ pour $\begin{pmatrix} 16 & 8 \\ 8 & 5 \end{pmatrix}$.
--- etape but="La case du coin" ---
$\sqrt{16} = 4$.
--- etape but="La case du dessous" ---
$8 \div 4 = 2$.
--- etape but="Vérifier" ---
Première ligne fois deuxième ligne : $4 \times 2 = 8$. C'est bien la case de départ.
:::

:::estompe ref=K16 kp=MATH-302.C2:cholesky montrer=0 titre="Les trois nombres"
**L'idée** : une racine, une division, puis une racine de ce qui reste.
--- etape but="Le coin" ---
$\sqrt{4} = 2$.
--- etape but="Le dessous" ---
$2 \div 2 = 1$.
--- etape but="Le reste" ---
$\sqrt{10 - 1^2} = 3$.
:::

:::carte ref=K19 kp=MATH-302.C2:cholesky titre="Dans le bon ordre"
Un ordinateur fait exactement cela, même avec mille lignes.
:::

:::carte ref=K17/1 kp=MATH-302.C2:cholesky lire=prop-cholesky titre="Le dernier nombre"
C'est lui qui peut poser un problème.
:::

:::piege ref=K18 kp=MATH-302.C2:cholesky confiance=oui titre="Le programme s'arrête"
Un message d'erreur, au milieu du calcul.
--- apres ---
On lance souvent Cholesky **pour savoir** : s'il va au bout, la matrice est valable.
:::

:::recap refs=P4,K17/2 kp=MATH-302.C2:cholesky titre="Racine, division, racine"
:::

## Deux hasards liés {#S6}

:::predire ref=K20 kp=MATH-302.C2:simuler titre="Fabriquer une ressemblance"
Un ordinateur ne sait tirer que des nombres sans lien.
--- apres ---
Tout l'art est dans la **dose** : combien de commun, combien de propre.
:::

:::carte ref=K21/1 kp=MATH-302.C2:simuler lire=prop-lies figure=nuages titre="La bonne dose"
À gauche, les tirages de l'ordinateur. À droite, les mêmes, après mélange.
:::

:::carte ref=K22/1 kp=MATH-302.C2:simuler titre="Une journée simulée"
Deux tirages, puis le mélange.
:::

:::estompe ref=K23 kp=MATH-302.C2:simuler montrer=0 titre="Deux actions réalistes"
**L'idée** : Cholesky trouve les doses tout seul.
--- etape but="Sous le coin" ---
$\sqrt{4} = 2$, puis $6 \div 2 = 3$.
--- etape but="Le reste" ---
$\sqrt{25 - 9} = 4$.
--- etape but="Un tirage" ---
$3 \times 1 + 4 \times (-1) = -1$ %.
:::

:::recap refs=P5,K21/2 kp=MATH-302.C2:simuler titre="Commun et propre"
:::

## Comme un quant {#S7}

:::piege ref=K24 kp=MATH-302.C2:simuler confiance=oui titre="Une matrice impossible"
Chaque corrélation est bien calculée. L'ensemble ne tient pas debout.
--- apres ---
Des corrélations estimées séparément peuvent se contredire. On répare la matrice avant de s'en servir.
:::

:::carte ref=K26/1 kp=MATH-302.C2:simuler titre="L'ami de mon ami"
Une question classique d'entretien.
:::

:::carte ref=K25/1 kp=MATH-302.C2:cholesky titre="Un risque, deux carrés"
$L$ sert aussi à calculer une variance, sans jamais se tromper de signe.
:::

:::carte ref=K13/1 kp=MATH-302.C2:sylvester titre="La dernière case"
Selon ce nombre, la matrice reste valable, ou non.
:::

:::recap refs=K26/2,K25/2,K13/2 kp=MATH-302.C2:simuler titre="Trois calculs d'entretien"
:::
