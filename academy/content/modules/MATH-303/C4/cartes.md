## Une fusée, quatre relevés {#S1}

:::mission ref=K01 kp=MATH-303.C4:trapezes retour=S8 titre="La distance d'une fusée"
Tu as un tableau de vitesses, et rien d'autre.
--- apres ---
Quand la formule manque, ou qu'elle est trop dure, on coupe l'aire en petits morceaux simples.
:::

:::predire ref=K02/1 kp=MATH-303.C4:polynome titre="Le taux qui manque"
Aucune banque ne cote 3 ans, ce matin.
--- apres ---
Lire une valeur **entre** deux points connus, c'est interpoler.
:::

## Passer par les points {#S2}

:::carte ref=K03 kp=MATH-303.C4:polynome lire=prop-unique titre="Combien de courbes ?"
Pense au nombre d'inconnues.
:::

:::estompe ref=K04 kp=MATH-303.C4:polynome montrer=0 titre="Trois points, une parabole"
**L'idée** : chaque point donne une équation.
--- etape but="Le point le plus simple" ---
En $x = 0$ : $c = 1$.
--- etape but="Les deux autres" ---
$4a + 2b - 2(a + b) = 8 - 4$, donc $a = 2$.
--- etape but="Lire la courbe" ---
$2 \times 1{,}5^2 + 1 = 5{,}5$.
:::

:::carte ref=K05/1 kp=MATH-303.C4:polynome titre="Le poids d'un point"
Une droite est une moyenne, avec des poids qui changent.
:::

:::carte ref=K06 kp=MATH-303.C4:polynome lire=def-lagrange titre="Tous les poids à la fois"
Le même principe, avec autant de points que tu veux.
:::

:::recap refs=P1,K05/2 kp=MATH-303.C4:polynome titre="Entre deux points"
:::

## Les bords qui dérapent {#S3}

:::predire ref=K07 kp=MATH-303.C4:bords figure=runge titre="Onze points, deux courbes"
Au centre, tout va bien.
--- apres ---
Un polynôme de grand degré est très libre entre ses points.
:::

:::carte ref=K08 kp=MATH-303.C4:bords titre="Trop loin"
Trois taux courts, et une parabole qui passe par les trois.
:::

:::carte ref=K09 kp=MATH-303.C4:bords titre="Des morceaux"
Comment font les logiciels de dessin ?
:::

:::manipuler modele=fonction famille=trinome a=1 b=0 c=0 x=0 x_min=0 x_max=4 x_pas=1 y_min=0 y_max=17 compare=affine compare_m=4 compare_p=0 nom_a="courbe" nom_b="corde" sans=formule,racines,delta,sommet ref=K11 kp=MATH-303.C4:bords nom_x="x" nom_y="valeur" titre="La courbe et sa corde"
Les deux partent du même point, et arrivent au même point.
--- apres ---
Coupe l'intervalle en deux : l'écart maximal est divisé par quatre.
:::

:::carte ref=K10/1 kp=MATH-303.C4:bords lire=prop-corde titre="L'écart au pire"
Une formule, pour choisir le pas à l'avance.
:::

:::recap refs=P2,K10/2 kp=MATH-303.C4:bords titre="Rester près de la courbe"
:::

## Des trapèzes {#S4}

:::exemple ref=K12/1 kp=MATH-303.C4:trapezes pourquoi_apres=1 titre="Un seul trapèze"
Largeur : 2. Hauteurs : 5 et 9.
--- etape but="La hauteur moyenne" ---
$(5 + 9) \div 2 = 7$.
--- etape but="L'aire" ---
$2 \times 7 = 14$.
:::

:::carte ref=K13 kp=MATH-303.C4:trapezes titre="La fusée, enfin"
Trois trapèzes, posés côte à côte.
:::

:::predire ref=K15 kp=MATH-303.C4:trapezes figure=trapezes titre="Trop, ou pas assez ?"
Regarde le haut de chaque trapèze.
--- apres ---
La forme de la courbe donne le signe de l'erreur, sans aucun calcul.
:::

:::carte ref=K14 kp=MATH-303.C4:trapezes lire=met-trapezes titre="Le programme des trapèzes"
Pense au nombre de fois que chaque hauteur sert.
:::

:::recap refs=P3,K16/1 kp=MATH-303.C4:trapezes titre="Hauteur moyenne"
:::

## Des paraboles {#S5}

:::carte ref=K17 kp=MATH-303.C4:simpson titre="Ajouter la courbure"
Le segment est raide. La courbe ne l'est pas.
:::

:::exemple ref=K18/1 kp=MATH-303.C4:simpson pourquoi_apres=1 titre="Un, quatre, un"
Hauteurs : 2, 3 et 7. Écart : 6.
--- etape but="La parenthèse" ---
$2 + 4 \times 3 + 7 = 21$.
--- etape but="Multiplier" ---
$\frac{6}{3} \times 21 = 42$.
:::

:::carte ref=K19 kp=MATH-303.C4:simpson titre="Une bonne surprise"
Un cube, trois points, deux méthodes.
:::

:::carte ref=K20 kp=MATH-303.C4:simpson lire=met-simpson titre="Le programme de Simpson"
Une ligne de plus que les trapèzes.
:::

:::piege ref=K21 kp=MATH-303.C4:simpson confiance=oui titre="Cinq intervalles"
Le programme tourne, et il affiche un nombre.
--- apres ---
Un programme sérieux refuse un nombre impair d'intervalles, avec un message clair.
:::

:::recap refs=P4,K22 kp=MATH-303.C4:simpson titre="Les bons poids"
:::

## À quelle vitesse ? {#S6}

:::carte ref=K23/1 kp=MATH-303.C4:ordre lire=def-ordre titre="Deux fois plus de travail"
Et combien de précision en échange ?
:::

:::carte ref=K24/1 kp=MATH-303.C4:ordre titre="Simpson accélère"
Le même effort, une autre récompense.
:::

:::carte ref=K25 kp=MATH-303.C4:ordre titre="L'enquête"
Tu ne connais que deux erreurs. Trouve la méthode.
:::

:::carte ref=K28 kp=MATH-303.C4:ordre titre="Un détecteur d'ordre"
Le même raisonnement, en trois lignes.
:::

:::piege ref=K27 kp=MATH-303.C4:ordre confiance=oui titre="Un milliard de morceaux"
Le pas devient minuscule.
--- apres ---
Mieux vaut une meilleure méthode que beaucoup plus de points.
:::

:::recap refs=P5,K23/2 kp=MATH-303.C4:ordre titre="Diviser l'erreur"
:::

## Choisir sa méthode {#S7}

:::carte ref=K29 kp=MATH-303.C4:choisir titre="L'angle caché"
Une fonction très simple, un résultat décevant.
:::

:::predire ref=K30/1 kp=MATH-303.C4:choisir titre="Dix points, six variables"
Une grille, comme un quadrillage, dans six directions.
--- apres ---
Au-delà de quelques variables, aucune grille ne suit.
:::

:::carte ref=K31 kp=MATH-303.C4:choisir titre="Cinquante actions"
Un vrai produit de banque : son gain dépend d'un panier entier.
:::

:::carte ref=K32 kp=MATH-303.C4:choisir titre="Jusqu'à l'infini"
La courbe ne touche jamais l'axe.
:::

:::recap refs=P6,K30/2 kp=MATH-303.C4:choisir titre="Compter la grille"
:::

## Comme un quant {#S8}

:::estompe ref=K33 kp=MATH-303.C4:choisir montrer=0 titre="Le prix d'une option"
**L'idée** : chaque gain, pesé par ses chances.
--- etape but="Un produit" ---
$10 \times 0{,}02 = 0{,}2$.
--- etape but="L'aire" ---
$10 \times (0 + 0{,}2 + 0{,}2 + 0) = 4$.
--- etape but="Ramener à aujourd'hui" ---
$4 \times 0{,}95 = 3{,}8$.
:::

:::carte ref=K26/1 kp=MATH-303.C4:ordre titre="Deux résultats faux, un juste"
Combine-les.
:::

:::piege ref=K35 kp=MATH-303.C4:bords confiance=oui titre="Zéro erreur"
Le stagiaire est très fier de son graphique.
--- apres ---
Les salles de marché utilisent plutôt des morceaux raccordés, ou des formules à peu de paramètres.
:::

:::carte ref=K34 kp=MATH-303.C4:ordre titre="La question de l'entretien"
On te demande une preuve, pas une impression.
:::

:::recap refs=K24/2,K26/2 kp=MATH-303.C4:ordre titre="Vitesse et raccourci"
:::
