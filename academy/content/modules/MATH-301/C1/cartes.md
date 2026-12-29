## Deux boutons, deux cadrans {#S1}

:::mission ref=K01 kp=MATH-301.C1:tableau retour=S2 figure=boutons-cadrans titre="Deux boutons, deux cadrans"
Une machine. Tu ne connais que l'effet d'un petit cran.
--- apres ---
Quatre nombres suffisent pour prévoir la machine, tant que les gestes restent petits. Rangés en tableau, ils forment une dérivée à plusieurs entrées et plusieurs sorties.
:::

:::predire ref=K02 kp=MATH-301.C1:tableau titre="Un côté s'allonge"
Un rectangle de 5 sur 3, et un dixième de plus.
--- apres ---
Quand une entrée bouge, les autres restent fixes. C'est l'idée de la dérivée partielle.
:::

## Le tableau des effets {#S2}

:::estompe ref=K03 kp=MATH-301.C1:tableau montrer=0 titre="Aire et périmètre"
**L'idée** : une ligne par sortie, une colonne par entrée.
--- etape but="L'aire, quand x bouge" ---
$xy$ devient $y = 3$.
--- etape but="L'aire, quand y bouge" ---
$xy$ devient $x = 5$.
--- etape but="Le périmètre, quand x bouge" ---
$2x + 2y$ devient 2.
:::

:::carte ref=K04 kp=MATH-301.C1:tableau lire=def-jacobienne titre="À toi de remplir le tableau"
Dérive une sortie à la fois.
:::

:::carte ref=K05 kp=MATH-301.C1:tableau titre="La taille du tableau"
Avant de calculer, compte les cases.
:::

:::classer ref=K06 kp=MATH-301.C1:tableau titre="Lire dans les deux sens"
Descendre, ou aller vers la droite ?
:::

:::carte ref=K23 kp=MATH-301.C1:tableau titre="Une fonction déjà droite"
Un cas très particulier, et très utile.
:::

:::recap refs=P1,K29/1 kp=MATH-301.C1:tableau titre="Lire et remplir"
:::

## Prévoir un petit pas {#S3}

:::estompe ref=K07 kp=MATH-301.C1:approcher montrer=0 titre="Le rectangle change des deux côtés"
**L'idée** : effet du premier pas, plus effet du second.
--- etape but="Ce que l'on annonce" ---
$3 \times 0{,}1 + 5 \times (-0{,}2) = -0{,}7$.
--- etape but="Ce qui arrive" ---
$5{,}1 \times 2{,}8 - 15 = -0{,}72$.
--- etape but="L'écart" ---
$0{,}72 - 0{,}70 = 0{,}02$.
:::

:::predire ref=K30 kp=MATH-301.C1:approcher titre="Chaleur et pluie"
Deux entrées bougent le même jour.
--- apres ---
On ajoute les effets, avec leurs signes. C'est la même idée que pour le rectangle.
:::

:::carte ref=K08/1 kp=MATH-301.C1:approcher lire=def-differentielle titre="Annoncer un changement"
Chaque pas a sa propre sensibilité.
:::

:::manipuler modele=fonction famille=trinome a=1 b=0 c=0 x=0 x_min=0 x_max=5 x_pas=1 y_min=0 y_max=28 niveau=4 nom_x="pas h" nom_y="erreur" sans=formule,racines,delta,sommet masquer=antecedent ref=K09 kp=MATH-301.C1:approcher titre="L'erreur se réveille"
Agrandis le pas, et regarde l'erreur.
--- apres ---
Petit pas, erreur minuscule. Grand pas, erreur énorme : l'approximation est un outil de près.
:::

:::piege ref=K10 kp=MATH-301.C1:approcher confiance=oui titre="Calme sur les axes, saut en diagonale"
Les deux dérivées partielles valent 0 à l'origine. Tout va bien ?
--- apres ---
Les axes ne sont que deux directions, parmi une infinité.
:::

:::carte ref=K11 kp=MATH-301.C1:approcher lire=prop-condition titre="La condition qui rassure"
Exister ne suffit pas.
:::

:::recap refs=P2,K08/2 kp=MATH-301.C1:approcher titre="Un petit pas, plusieurs entrées"
:::

## Enchaîner deux machines {#S4}

:::predire ref=K12 kp=MATH-301.C1:chaine figure=deux-routes titre="Deux routes vers la sortie"
Pars de $x$, et rejoins $z$.
--- apres ---
C'est toute la règle de la chaîne. Les matrices ne font que ranger ces routes.
:::

:::estompe ref=K13 kp=MATH-301.C1:chaine montrer=0 titre="Le produit fait le travail"
**L'idée** : chaque case du produit multiplie le long des routes, puis les ajoute.
--- etape but="Première case" ---
$4 \times 1 + 1 \times 0 = 4$.
--- etape but="Deuxième case" ---
$4 \times 2 + 1 \times 3 = 11$.
--- etape but="Le changement final" ---
$4 \times 0{,}1 + 11 \times 0{,}1 = 1{,}5$.
:::

:::piege ref=K14 kp=MATH-301.C1:chaine confiance=oui titre="Dans quel ordre ?"
D'abord $f$, ensuite $g$.
--- apres ---
On lit un produit de matrices de droite à gauche, comme $g(f(x))$.
:::

:::carte ref=K15/1 kp=MATH-301.C1:chaine lire=prop-chaine titre="Toutes les routes"
Multiplier, puis ajouter.
:::

:::carte ref=K16 kp=MATH-301.C1:chaine titre="Le radar et la fusée"
Un centième de radian. Est-ce grave ?
:::

:::recap refs=P3,K15/2 kp=MATH-301.C1:chaine titre="Suivre un effet"
:::

## Corriger avec l'ordre 2 {#S5}

:::exemple ref=K17/1 kp=MATH-301.C1:ordre2 pourquoi_apres=1 titre="La moitié de la courbure"
Dérivée seconde 12, pas de 0,5.
--- etape but="Le carré du pas" ---
$0{,}5^2 = 0{,}25$.
--- etape but="La correction" ---
$\frac{1}{2} \times 12 \times 0{,}25 = 1{,}5$.
:::

:::estompe ref=K18 kp=MATH-301.C1:ordre2 montrer=0 titre="Deux entrées, trois courbures"
**L'idée** : l'ordre 1 donne la pente, l'ordre 2 corrige le virage.
--- etape but="Ordre 1" ---
$5 \times 0{,}1 + 3 \times 0{,}2 = 1{,}1$.
--- etape but="Ordre 2" ---
$\frac{1}{2} \times (0{,}02 + 0{,}12) = 0{,}07$.
--- etape but="Le vrai changement" ---
$5{,}17 - 4 = 1{,}17$.
:::

:::predire ref=K20 kp=MATH-301.C1:ordre2 titre="Un pas deux fois plus petit"
Que gagne-t-on vraiment ?
--- apres ---
Voilà pourquoi les ordinateurs avancent à petits pas : l'erreur fond plus vite que le pas.
:::

:::classer ref=K25 kp=MATH-301.C1:ordre2 titre="Gradient, jacobienne, hessienne"
Compte les sorties, puis les dérivations.
:::

:::recap refs=P4,K17/2 kp=MATH-301.C1:ordre2 titre="Une moitié à ne pas perdre"
:::

## Comme un quant {#S6}

:::carte ref=K19/1 kp=MATH-301.C1:ordre2 lire=prop-taylor titre="Delta et gamma"
Un trader annonce son gain, avant de rouvrir son logiciel.
:::

:::piege ref=K27 kp=MATH-301.C1:ordre2 confiance=oui titre="L'action double"
Deux approximations, un très grand saut.
--- apres ---
Une approximation a une zone de confiance : le voisinage du point de départ.
:::

:::carte ref=K21 kp=MATH-301.C1:chaine titre="Trois obligations, deux taux"
Des quantités, une jacobienne, deux nombres.
:::

:::carte ref=K24 kp=MATH-301.C1:approcher titre="Le bras du robot"
La question à l'envers : quel pas, pour ce résultat ?
:::

:::carte ref=K28 kp=MATH-301.C1:chaine titre="Comment une IA apprend"
Cent couches à la suite.
:::

:::carte ref=K22 kp=MATH-301.C1:chaine titre="La démonstration, en cinq phrases"
Tu connais déjà toutes les idées.
:::

:::recap refs=K26/1,K15/3 kp=MATH-301.C1:chaine titre="Deux enchaînements"
:::
