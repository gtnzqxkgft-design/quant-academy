## En route pour Mars {#S1}

:::mission ref=K01 kp=MATH-303.C5:euler retour=S8 titre="Prédire sans formule"
Le moteur est éteint. Seule la gravité agit, et elle change tout le temps.
--- apres ---
Suivre une pente, la recalculer, recommencer : toute simulation repose sur cette boucle.
:::

:::predire ref=K06 kp=MATH-303.C5:milieu figure=pentes titre="Quelle pente suivre ?"
On doit traverser tout le pas d'un seul trait.
--- apres ---
Euler prend celle du départ. On peut faire mieux, avec un seul calcul de plus.
:::

## Un pas, puis un autre {#S2}

:::exemple ref=K02/1 kp=MATH-303.C5:euler pourquoi_apres=1 titre="Un pas d'Euler"
$x' = -3x$, on est en 2, le pas vaut 0,1.
--- etape but="La pente ici" ---
$-3 \times 2 = -6$.
--- etape but="Avancer" ---
$2 + 0{,}1 \times (-6) = 1{,}4$.
:::

:::carte ref=K03 kp=MATH-303.C5:euler lire=met-euler titre="Cinq lignes à ranger"
Une boucle, une pente, un pas.
:::

:::carte ref=K04 kp=MATH-303.C5:euler titre="Euler pour toute équation"
Il suffit de changer `f`.
:::

:::manipuler modele=fonction famille=trinome a=1 b=0 c=0 x=1 x_min=1 x_max=5 x_pas=1 y_min=0 y_max=26 compare=affine compare_m=2 compare_p=-1 nom_a="courbe" nom_b="Euler" sans=formule,racines,delta,sommet ref=K32 kp=MATH-303.C5:euler nom_x="temps" nom_y="valeur" titre="Trop longtemps tout droit"
Au départ, les deux se confondent.
--- apres ---
Deux fois plus loin, quatre fois plus d'écart : mieux vaut s'arrêter tôt et recalculer.
:::

:::piege ref=K05 kp=MATH-303.C5:euler confiance=oui titre="Une ligne trop haut"
Même programme, même nombre de lignes.
--- apres ---
Un programme peut tourner sans erreur et donner un résultat faux. On le teste sur une équation connue.
:::

:::recap refs=P1,K02/2 kp=MATH-303.C5:euler titre="Pente, puis pas"
:::

## La pente du milieu {#S3}

:::estompe ref=K08 kp=MATH-303.C5:milieu montrer=0 titre="Reconnaître, puis traverser"
**L'idée** : un demi-pas pour regarder, un pas entier pour avancer.
--- etape but="La pente au départ" ---
$1^2 = 1$.
--- etape but="Aller voir au milieu" ---
$1 + 0{,}1 \times 1 = 1{,}1$.
--- etape but="Repartir du départ" ---
$1 + 0{,}2 \times 1{,}1^2 = 1{,}242$.
:::

:::carte ref=K07/1 kp=MATH-303.C5:milieu lire=met-milieu titre="À toi, en entier"
Trois petits calculs, dans l'ordre.
:::

:::carte ref=K09 kp=MATH-303.C5:milieu titre="Le programme du milieu"
Une ligne de plus que chez Euler.
:::

:::recap refs=P2,K07/2 kp=MATH-303.C5:milieu titre="Demi-pas, pas entier"
:::

## Quatre pentes {#S4}

:::carte ref=K10 kp=MATH-303.C5:rk4 lire=met-rk4 titre="L'ordre des pentes"
Chacune sert à trouver la suivante.
:::

:::exemple ref=K11/1 kp=MATH-303.C5:rk4 pourquoi_apres=1 titre="La moyenne pesée"
Pentes : 2, 5, 4 et 4. Pas : 0,3.
--- etape but="La somme pesée" ---
$2 + 2 \times 5 + 2 \times 4 + 4 = 24$.
--- etape but="Le pas" ---
$0{,}3 \times 24 \div 6 = 1{,}2$.
:::

:::carte ref=K12 kp=MATH-303.C5:rk4 titre="Un air connu"
Tu as déjà vu ces poids, ou presque.
:::

:::carte ref=K13 kp=MATH-303.C5:rk4 titre="Le programme le plus utilisé"
Lis bien où est prise chaque pente.
:::

:::carte ref=K14 kp=MATH-303.C5:rk4 titre="Un seul pas, trois méthodes"
Le même grand pas pour toutes.
:::

:::recap refs=P3,K11/2 kp=MATH-303.C5:rk4 titre="Un, deux, deux, un"
:::

## À travail égal {#S5}

:::carte ref=K15/1 kp=MATH-303.C5:comparer lire=prop-ordres titre="Deux fois plus de pas"
Et combien d'erreur en moins ?
:::

:::carte ref=K16 kp=MATH-303.C5:comparer titre="Quatre cents calculs"
Même budget pour les deux.
:::

:::piege ref=K31 kp=MATH-303.C5:comparer confiance=oui titre="Un calcul de plus, est-ce utile ?"
Le raisonnement paraît solide.
--- apres ---
On ne compare pas le prix d'un pas, mais la précision obtenue pour le même prix.
:::

:::carte ref=K17 kp=MATH-303.C5:comparer titre="Le mauvais élève"
Le résultat est presque juste. Presque.
:::

:::recap refs=P4,K15/2 kp=MATH-303.C5:comparer titre="Diviser par seize"
:::

## Plusieurs nombres à la fois {#S6}

:::predire ref=K22 kp=MATH-303.C5:systeme titre="Une dérivée de trop"
Un ressort, une planète, une fusée : l'équation parle d'accélération.
--- apres ---
On range la position et la vitesse dans une même liste, et l'on avance la liste.
:::

:::carte ref=K19 kp=MATH-303.C5:systeme titre="Une pierre qui tombe"
Calcule avec les valeurs du **début** de chaque pas.
:::

:::carte ref=K21 kp=MATH-303.C5:systeme lire=met-systeme titre="Le ressort"
Deux nombres, deux pentes.
:::

:::carte ref=K20/1 kp=MATH-303.C5:systeme titre="Avancer la position"
Une fusée, une demi-seconde.
:::

:::recap refs=P5,K18/1 kp=MATH-303.C5:systeme titre="Position et vitesse"
:::

## Le détecteur d'erreur {#S7}

:::predire ref=K23 kp=MATH-303.C5:energie figure=orbite titre="Le satellite qui s'enfuit"
Le moteur est éteint, et pourtant.
--- apres ---
Quand une quantité doit rester fixe, on la surveille : elle dit si le calcul dérive.
:::

:::estompe ref=K24 kp=MATH-303.C5:energie montrer=0 titre="Un pour cent de trop"
**L'idée** : calculer avant et après le pas un nombre qui devrait rester le même.
--- etape but="Avant" ---
$3^2 + 4^2 = 25$.
--- etape but="Le pas" ---
$3 + 0{,}1 \times 4 = 3{,}4$, et $4 - 0{,}1 \times 3 = 3{,}7$.
--- etape but="Après" ---
$3{,}4^2 + 3{,}7^2 = 25{,}25$.
:::

:::carte ref=K25/2 kp=MATH-303.C5:energie lire=prop-energie titre="Pas après pas"
Un petit gain, répété.
:::

:::carte ref=K26 kp=MATH-303.C5:energie titre="Une seule ligne déplacée"
Aucun calcul de plus.
:::

:::recap refs=P6,K25/3 kp=MATH-303.C5:energie titre="Mesurer la dérive"
:::

## Comme un quant {#S8}

:::estompe ref=K27 kp=MATH-303.C5:systeme montrer=0 titre="Une dette qui fond"
**L'idée** : les intérêts tirent vers le haut, les remboursements vers le bas.
--- etape but="La pente" ---
$0{,}05 \times 100 - 10 = -5$.
--- etape but="Deux ans avec Euler" ---
$95 + (0{,}05 \times 95 - 10) = 89{,}75$.
--- etape but="Un an avec le milieu" ---
$100 + (0{,}05 \times 97{,}5 - 10) = 94{,}875$.
:::

:::carte ref=K29 kp=MATH-303.C5:comparer titre="Quand le hasard s'en mêle"
Le prochain cours dépend d'un tirage.
:::

:::piege ref=K30 kp=MATH-303.C5:energie confiance=oui titre="Une grande découverte"
La courbe est nette, et le résultat spectaculaire.
--- apres ---
Un résultat étonnant vient plus souvent du programme que du monde.
:::

:::carte ref=K28 kp=MATH-303.C5:comparer titre="La question de l'entretien"
Trois réponses, une seule qui interroge le problème.
:::

:::recap refs=K15/3,K25/1 kp=MATH-303.C5:comparer titre="Ordre et dérive"
:::
