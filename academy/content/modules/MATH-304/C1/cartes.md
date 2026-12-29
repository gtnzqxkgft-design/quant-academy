## Des flèches partout {#S1}

:::mission ref=K01 kp=MATH-304.C1:divergence retour=S6 figure=trois-champs titre="Trois cartes du vent"
Une flèche en chaque point : c'est un **champ de vecteurs**.
--- apres ---
Souffler, tourner, glisser : trois opérateurs les distinguent, à partir de simples dérivées.
:::

:::predire ref=K02 kp=MATH-304.C1:gradient titre="Chercher le chaud"
Un nombre en chaque point, cette fois : c'est un **champ scalaire**.
--- apres ---
Trois pentes, une par direction : c'est le gradient, dans l'espace.
:::

## Le gradient dans l'espace {#S2}

:::carte ref=K03 kp=MATH-304.C1:gradient lire=def-gradient titre="Trois dérivées à la suite"
Une variable bouge, les autres attendent.
:::

:::piege ref=K04 kp=MATH-304.C1:gradient confiance=oui titre="La chaleur dans un mur"
Deux directions possibles.
--- apres ---
Le gradient monte vers le chaud. La chaleur descend vers le froid.
:::

:::exemple ref=K05/1 kp=MATH-304.C1:gradient pourquoi_apres=1 titre="La meilleure direction"
$T = 8x + 15z + 20$.
--- etape but="Le gradient" ---
$\nabla T = (8 \,; 0 \,; 15)$.
--- etape but="Sa longueur" ---
$\sqrt{64 + 225} = \sqrt{289} = 17$ degrés par mètre.
:::

:::manipuler ref=K11 kp=MATH-304.C1:gradient modele=fonction famille=trinome a=-3 b=12 c=20 x=0 x_min=0 x_max=5 x_pas=0.5 y_min=0 y_max=40 nom_x="position (m)" nom_y="température" sans=formule,racines,delta,sommet titre="Là où la pente s'annule"
Avance le long de la barre.
:::

:::piege ref=K06 kp=MATH-304.C1:gradient confiance=oui titre="Gradient nul, 100 degrés"
Une valeur élevée, une pente nulle.
--- apres ---
Le gradient parle des variations, pas des valeurs.
:::

:::recap refs=P1,K07/1 kp=MATH-304.C1:gradient titre="Une composante à la fois"
:::

## La divergence : ce qui sort {#S3}

:::predire ref=K08 kp=MATH-304.C1:divergence titre="Une boîte dans le vent"
Compte l'air qui entre et l'air qui sort.
--- apres ---
La **divergence** mesure cette différence, pour une boîte minuscule.
:::

:::carte ref=K09/1 kp=MATH-304.C1:divergence lire=def-divergence titre="Un seul nombre"
Chaque composante, selon sa propre direction.
:::

:::estompe ref=K10 kp=MATH-304.C1:divergence montrer=0 titre="En un point précis"
**L'idée** : dériver d'abord, remplacer ensuite.
--- etape but="Selon x" ---
La première composante.
--- etape but="Selon y" ---
La deuxième composante.
--- etape but="La somme" ---
Avec la troisième.
:::

:::piege ref=K12 kp=MATH-304.C1:divergence confiance=oui titre="Une tempête régulière"
Beaucoup d'air, toujours le même vent.
--- apres ---
Une grande vitesse ne fait pas une divergence. Il faut que la vitesse **change** en chemin.
:::

:::recap refs=P2,K13/1 kp=MATH-304.C1:divergence titre="L'eau ne se comprime pas"
:::

## Le rotationnel : ce qui tourne {#S4}

:::predire ref=K14 kp=MATH-304.C1:rotationnel figure=trois-champs titre="Une roue à aubes"
Regarde la carte C.
--- apres ---
Le **rotationnel** mesure cette rotation. Sur les cartes A et B, la roue ne tournerait pas.
:::

:::carte ref=K15/1 kp=MATH-304.C1:rotationnel lire=def-rotationnel titre="Dans un plan, un seul nombre"
Deux dérivées, et une différence.
:::

:::estompe ref=K16 kp=MATH-304.C1:rotationnel montrer=0 titre="Dans l'espace, un vecteur"
**L'idée** : une composante par axe de rotation.
--- etape but="Autour de x" ---
Seules $y$ et $z$ comptent.
--- etape but="Autour de y" ---
Seules $z$ et $x$ comptent.
--- etape but="Autour de z" ---
Seules $x$ et $y$ comptent.
:::

:::piege ref=K17 kp=MATH-304.C1:rotationnel figure=riviere confiance=oui titre="La feuille morte"
Aucune flèche ne tourne.
--- apres ---
Des flèches toutes droites peuvent avoir un rotationnel : il suffit que la vitesse change **de côté**.
:::

:::recap refs=P3,K18/1 kp=MATH-304.C1:rotationnel titre="Le manège"
:::

## Combiner les opérateurs {#S5}

:::predire ref=K19 kp=MATH-304.C1:laplacien titre="Un point froid"
Compare ce point à ses voisins.
--- apres ---
Laplacien positif : le point est plus bas que ses voisins, il va monter. C'est l'équation de la chaleur.
:::

:::carte ref=K20/1 kp=MATH-304.C1:laplacien lire=def-laplacien titre="Le laplacien"
La divergence du gradient : on dérive deux fois.
:::

:::classer ref=K21 kp=MATH-304.C1:laplacien titre="Trois questions, trois outils"
Pour chaque phrase, choisis l'opérateur.
:::

:::carte ref=K22 kp=MATH-304.C1:laplacien lire=prop-identites titre="Reconnaître un gradient"
Une règle, lue à l'envers.
:::

:::piege ref=K23 kp=MATH-304.C1:laplacien confiance=oui titre="Nombre ou vecteur ?"
Demande-toi ce que chaque opérateur reçoit, et ce qu'il rend.
--- apres ---
Gradient : nombre vers vecteur. Divergence : vecteur vers nombre. Rotationnel : vecteur vers vecteur.
:::

:::recap refs=P4,K24/1 kp=MATH-304.C1:laplacien titre="Laplacien nul"
:::

## Comme en examen {#S6}

:::carte ref=K25/1 kp=MATH-304.C1:gradient titre="Remonter à la fonction"
Le gradient est donné. Trouve $f$.
:::

:::carte ref=K28/1 kp=MATH-304.C1:gradient titre="Le flux à travers un mur"
La loi de la chaleur, avec son signe.
:::

:::carte ref=K30/1 kp=MATH-304.C1:rotationnel titre="Un rotationnel qui varie"
Cette fois, il dépend du point.
:::

:::carte ref=K26 kp=MATH-304.C1:laplacien titre="Deux opérateurs à la suite"
Écris les composantes, sans deviner.
:::

:::recap refs=K29/1,K27 kp=MATH-304.C1:divergence titre="Une charge au centre"
:::
