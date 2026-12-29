## Le café qui explose {#S1}

:::mission ref=K01 kp=MATH-303.C6:facteur retour=S7 titre="Moins 540 degrés"
Un café ne descend jamais sous la température de la pièce.
--- apres ---
Une méthode juste peut exploser si le pas est trop grand. La limite se calcule avant de lancer le programme.
:::

:::predire ref=K02 kp=MATH-303.C6:facteur figure=explosion titre="De pire en pire"
Les deux partent du même point.
--- apres ---
Tout se joue dans un seul nombre : celui par lequel chaque pas multiplie $x$.
:::

## Le facteur de chaque pas {#S2}

:::exemple ref=K03/1 kp=MATH-303.C6:facteur pourquoi_apres=1 titre="Trouver le facteur"
$x' = -2x$, avec un pas de 0,2.
--- etape but="Écrire un pas d'Euler" ---
$x - 0{,}2 \times 2x = x - 0{,}4x$.
--- etape but="Mettre x en facteur" ---
$(1 - 0{,}4)\,x = 0{,}6\,x$.
:::

:::classer ref=K04 kp=MATH-303.C6:facteur titre="Trois destins"
Multiplie plusieurs fois de suite, et regarde.
:::

:::manipuler modele=fonction famille=affine m=-4 p=1 x=0 x_min=0 x_max=1 x_pas=0.05 y_min=-3.5 y_max=1.5 niveau=-1 masquer=antecedent sans=formule ref=K06 kp=MATH-303.C6:facteur nom_x="pas" nom_y="facteur" titre="La ligne rouge"
Allonge le pas, et surveille le facteur.
--- apres ---
Sous −1, chaque pas agrandit l'erreur. Ici, la limite est un demi.
:::

:::carte ref=K05/1 kp=MATH-303.C6:facteur lire=prop-limite titre="La limite, en général"
Plus le rythme est rapide, plus le pas doit être court.
:::

:::carte ref=K07 kp=MATH-303.C6:facteur titre="Prévoir l'explosion"
Un test de deux lignes, avant de lancer mille pas.
:::

:::piege ref=K08 kp=MATH-303.C6:facteur confiance=oui titre="Il n'explose pas, donc ?"
Le zigzag se calme peu à peu.
--- apres ---
D'abord la stabilité, puis la précision : il faut vérifier les deux.
:::

:::recap refs=P1,K05/2 kp=MATH-303.C6:facteur titre="Facteur et limite"
:::

## Deux vitesses à la fois {#S3}

:::predire ref=K09 kp=MATH-303.C6:raide figure=raide titre="La chute est finie"
Il ne se passe presque plus rien.
--- apres ---
On appelle **raide** une équation où une partie très rapide oblige à de tout petits pas.
:::

:::estompe ref=K10 kp=MATH-303.C6:raide montrer=0 titre="Payer pour un fantôme"
**L'idée** : la partie la plus rapide fixe le pas pour tout le monde.
--- etape but="Le pas permis" ---
$2 \div 1000 = 0{,}002$.
--- etape but="Le nombre de pas" ---
$10 \div 0{,}002 = 5\,000$.
--- etape but="Sans la partie rapide" ---
Pas de $2 \div 1 = 2$ : $10 \div 2 = 5$ pas.
:::

:::classer ref=K12 kp=MATH-303.C6:raide titre="Raide, ou pas ?"
Cherche les durées cachées dans chaque situation.
:::

:::carte ref=K11/1 kp=MATH-303.C6:raide lire=def-raide titre="Le prix en pas"
Le plus grand pas, puis une division.
:::

:::carte ref=K13 kp=MATH-303.C6:raide titre="Appeler le champion ?"
Runge-Kutta 4 a brillé au chapitre précédent.
:::

:::recap refs=P2,K11/2 kp=MATH-303.C6:raide titre="Compter les pas"
:::

## La pente d'arrivée {#S4}

:::predire ref=K14 kp=MATH-303.C6:implicite titre="Regarder où l'on va"
Euler regarde la pente là où il se trouve. Et s'il regardait là où il arrive ?
--- apres ---
Un peu plus de travail à chaque pas, et la limite de stabilité disparaît sur ces équations.
:::

:::estompe ref=K15 kp=MATH-303.C6:implicite montrer=0 titre="Un pas énorme, sans danger"
**L'idée** : l'inconnue est des deux côtés, on la rassemble.
--- etape but="Rassembler" ---
$y + 5y = 6y$.
--- etape but="Diviser" ---
$6y = 6$, donc $y = 1$.
--- etape but="Comparer" ---
Euler ordinaire : $6 - 0{,}5 \times 60 = -24$.
:::

:::carte ref=K16/1 kp=MATH-303.C6:implicite lire=met-implicite titre="La formule"
Une seule division par pas.
:::

:::carte ref=K17 kp=MATH-303.C6:implicite titre="Le programme implicite"
Une ligne change, tout le reste demeure.
:::

:::carte ref=K19 kp=MATH-303.C6:implicite titre="Quand ce n'est plus une division"
L'équation du pas devient vraiment difficile.
:::

:::recap refs=P3,K16/2,K18 kp=MATH-303.C6:implicite titre="Implicite : calcul et prix"
:::

## Mesurer sans connaître la réponse {#S5}

:::predire ref=K20 kp=MATH-303.C6:estimer figure=comete titre="Le voyage de la comète"
Le même temps sépare deux points voisins.
--- apres ---
Un pas fixe est toujours trop court quelque part, et trop long ailleurs. Il faut un pas qui s'adapte.
:::

:::carte ref=K21 kp=MATH-303.C6:estimer lire=met-estimer titre="La boucle du pas adaptatif"
Quatre gestes, répétés à chaque pas.
:::

:::estompe ref=K22 kp=MATH-303.C6:estimer montrer=0 titre="Deux chemins, un écart"
**L'idée** : si deux calculs s'accordent, on peut leur faire confiance.
--- etape but="Un grand pas" ---
$1 + 0{,}4 = 1{,}4$.
--- etape but="Deux petits pas" ---
$1{,}2 + 0{,}2 \times 1{,}2 = 1{,}44$.
--- etape but="L'écart" ---
$1{,}44 - 1{,}4 = 0{,}04$.
:::

:::carte ref=K24 kp=MATH-303.C6:estimer titre="Accepter, ou refuser ?"
Le programme n'a droit qu'à une décision.
:::

:::recap refs=P4,K23/1 kp=MATH-303.C6:estimer titre="Calculer l'écart"
:::

## Régler le pas {#S6}

:::exemple ref=K25/1 kp=MATH-303.C6:regler pourquoi_apres=1 titre="Le pas juste assez court"
Pas de 0,3, erreur de 0,09, tolérance de 0,01.
--- etape but="Le rapport" ---
$0{,}01 \div 0{,}09 = \frac{1}{9}$.
--- etape but="La racine carrée" ---
$\frac{1}{3}$ : le pas passe de 0,3 à 0,1.
:::

:::carte ref=K27 kp=MATH-303.C6:regler lire=met-regler titre="Trois lignes de réglage"
Trop d'erreur : on raccourcit. Très peu : on allonge.
:::

:::carte ref=K26 kp=MATH-303.C6:regler titre="Le petit 0,9"
Tous les bons programmes ont une marge de ce genre.
:::

:::carte ref=K28/1 kp=MATH-303.C6:regler titre="Puissance cinq"
Le pas change à peine, l'erreur s'effondre.
:::

:::piege ref=K29 kp=MATH-303.C6:regler confiance=oui titre="Mille pas acceptés"
Aucun n'a dépassé la tolérance.
--- apres ---
On contrôle un pas à la fois. L'erreur du voyage entier se vérifie en relançant.
:::

:::recap refs=P5,K25/2 kp=MATH-303.C6:regler titre="Régler un pas"
:::

## Comme un quant {#S7}

:::estompe ref=K30 kp=MATH-303.C6:facteur montrer=0 titre="Le taux qui revient"
**L'idée** : l'écart à la moyenne suit $x' = -8x$.
--- etape but="La pente" ---
$8 \times (3 - 5) = -16$.
--- etape but="Un pas court" ---
$5 + 0{,}1 \times (-16) = 3{,}4$.
--- etape but="Un pas trop long" ---
$1 - 8 \times 0{,}3 = -1{,}4$ : l'écart grandit.
:::

:::carte ref=K31/1 kp=MATH-303.C6:implicite titre="Le même taux, sans explosion"
Rassemble les $y$, puis divise.
:::

:::piege ref=K32 kp=MATH-303.C6:raide confiance=oui titre="Le programme immobile"
Il calcule toujours, mais le temps n'avance plus.
--- apres ---
Un pas qui s'effondre est un message : l'équation est difficile à cet endroit.
:::

:::carte ref=K34 kp=MATH-303.C6:raide titre="Le tableau des options"
Un tableau deux fois plus fin.
:::

:::carte ref=K33 kp=MATH-303.C6:facteur titre="La question de l'entretien"
L'examinateur montre une courbe en dents de scie.
:::

:::recap refs=K28/2,K23/2 kp=MATH-303.C6:regler titre="Écart et réglage"
:::
