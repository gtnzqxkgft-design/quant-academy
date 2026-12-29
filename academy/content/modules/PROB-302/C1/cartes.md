## Dix causes à la fois {#S1}

:::mission ref=K01 kp=PROB-302.C1:tableau retour=S7 titre="Dix causes à la fois"
Le marché, les taux, le pétrole, l'euro… Comment les démêler ?
--- apres ---
Une régression à plusieurs variables est une projection. Une seule ligne de matrices la calcule, et la géométrie dit pourquoi.
:::

:::predire ref=K02 kp=PROB-302.C1:tableau titre="Une colonne de 1"
Elle a l'air inutile. Tous les logiciels l'ajoutent pourtant.
--- apres ---
Grâce à elle, la constante n'est plus un cas particulier.
:::

## Ranger les données {#S2}

:::estompe ref=K03 kp=PROB-302.C1:tableau montrer=0 titre="Ton premier tableau X"
**L'idée** : une ligne par observation, une colonne par coefficient.
--- etape but="Les lignes" ---
Trois observations : 3 lignes.
--- etape but="Les colonnes" ---
La constante et la pente : 2 colonnes.
--- etape but="Le tableau" ---
Des 1, puis les valeurs 0, 1 et 2.
:::

:::exemple ref=K04/1 kp=PROB-302.C1:tableau pourquoi_apres=2 titre="Du grand au petit"
500 observations, 6 variables et une constante. Quelle est la taille de $X^{T}X$ ?
--- etape but="La taille de X" ---
500 lignes, $6 + 1 = 7$ colonnes.
--- etape but="Le produit" ---
$(7 \times 500)$ fois $(500 \times 7)$ : il reste $7 \times 7$.
:::

:::piege ref=K08 kp=PROB-302.C1:tableau confiance=oui titre="Diviser par X ?"
Avec des nombres, on diviserait. Avec un tableau…
--- apres ---
On ne cherche pas la solution exacte, qui n'existe pas. On cherche celle qui se trompe le moins.
:::

:::recap refs=P1,K04/2 kp=PROB-302.C1:tableau titre="Lignes et colonnes"
:::

## Au plus près {#S3}

:::predire ref=K11 kp=PROB-302.C1:proche figure=au-plus-pres titre="Le chemin le plus court"
Trois points de la ligne. Lequel choisis-tu ?
--- apres ---
$\hat{y}$ est l'ombre de $y$ sur ce que le modèle peut produire. Le résidu est ce qui dépasse.
:::

:::manipuler modele=fonction famille=trinome a=5 b=-22 c=25 x=0 x_min=0 x_max=4 x_pas=0.2 y_min=0 y_max=29 nom_x="b" nom_y="distance au carré" sans=formule,racines,delta,sommet ref=K32 kp=PROB-302.C1:proche titre="Approche-toi"
La distance, au carré, entre $y$ et $b \times (1 \,; 2)$.
--- apres ---
Au point le plus bas, le résidu forme un angle droit avec la colonne. Ce n'est pas un hasard.
:::

:::carte ref=K10 kp=PROB-302.C1:proche titre="Ajusté, observé, résidu"
Trois points, une droite.
:::

:::carte ref=K12 kp=PROB-302.C1:proche lire=prop-orthogonal titre="Deux angles droits"
Avec chaque colonne du tableau.
:::

:::piege ref=K14 kp=PROB-302.C1:proche confiance=oui titre="Sans la constante"
Une case à décocher dans le logiciel.
--- apres ---
Retirer la constante, c'est forcer le modèle à passer par zéro. Il faut une vraie raison.
:::

:::recap refs=P2,K13/1 kp=PROB-302.C1:proche titre="Le résidu qui manque"
:::

## La formule {#S4}

:::carte ref=K09 kp=PROB-302.C1:normales lire=prop-normales titre="De l'angle droit à la formule"
Cinq lignes, une seule idée.
:::

:::carte ref=K05 kp=PROB-302.C1:normales titre="Deux petits tableaux"
Tout ce qu'il faut savoir des données.
:::

:::classer ref=K07 kp=PROB-302.C1:normales titre="Que contient chaque case ?"
On multiplie une colonne par une autre, puis on additionne.
:::

:::estompe ref=K06 kp=PROB-302.C1:normales montrer=0 titre="Jusqu'à la prévision"
**L'idée** : deux équations, deux inconnues, puis on s'en sert.
--- etape but="La pente" ---
On soustrait les deux équations : $2\beta_1 = 5$.
--- etape but="La constante" ---
$3\beta_0 = 9 - 7{,}5$.
--- etape but="La prévision" ---
$0{,}5 + 2{,}5 \times 4 = 10{,}5$.
:::

:::recap refs=P3,K28/1 kp=PROB-302.C1:normales titre="Quand la matrice est diagonale"
:::

## Plusieurs causes {#S5}

:::carte ref=K15 kp=PROB-302.C1:multiple titre="Quatre essais bien choisis"
Trois coefficients, sans résoudre de système.
:::

:::carte ref=K16 kp=PROB-302.C1:multiple lire=prop-lecture titre="Lire un coefficient"
Une phrase, dont la fin compte plus que le début.
:::

:::carte ref=K17 kp=PROB-302.C1:multiple titre="Un fonds, deux facteurs"
D'où vient son rendement ?
:::

:::carte ref=K26 kp=PROB-302.C1:multiple titre="Seul, ou à deux"
Le même $x_1$, et deux coefficients.
:::

:::carte ref=K23 kp=PROB-302.C1:multiple titre="La même longueur, deux fois"
En mètres, puis en centimètres.
:::

:::piege ref=K24 kp=PROB-302.C1:multiple confiance=oui titre="Quatre saisons"
Quatre colonnes oui ou non, et une constante.
--- apres ---
C'est l'erreur la plus classique avec des catégories. Une de moins que le nombre de groupes, et tout rentre dans l'ordre.
:::

:::recap refs=P4,K18/1 kp=PROB-302.C1:multiple titre="Prévoir avec deux variables"
:::

## Payer chaque variable {#S6}

:::predire ref=K19 kp=PROB-302.C1:ajuste titre="Des nombres au hasard"
Une colonne sans aucun sens.
--- apres ---
Avec assez de colonnes absurdes, on « explique » tout. Il faut donc faire payer chaque variable.
:::

:::exemple ref=K20/1 kp=PROB-302.C1:ajuste pourquoi_apres=1 titre="Le prix à payer"
$R^2 = 0{,}70$, avec 16 observations et 5 variables.
--- etape but="La fraction" ---
$\frac{15}{10} = 1{,}5$.
--- etape but="Le R² ajusté" ---
$1 - 0{,}30 \times 1{,}5 = 0{,}55$.
:::

:::carte ref=K22 kp=PROB-302.C1:ajuste lire=def-ajuste titre="Deux modèles en concurrence"
L'un est léger, l'autre un peu plus savant.
:::

:::piege ref=K21 kp=PROB-302.C1:ajuste confiance=oui titre="Un R² négatif"
Le logiciel est-il en panne ?
--- apres ---
Le nom est trompeur : le $R^2$ ajusté est une note, pas une part.
:::

:::recap refs=P5,K20/2 kp=PROB-302.C1:ajuste titre="Libertés et pénalité"
:::

## Comme un quant {#S7}

:::carte ref=K25 kp=PROB-302.C1:multiple titre="De la régression à la couverture"
Deux coefficients, puis un ordre de vente.
:::

:::carte ref=K27 kp=PROB-302.C1:multiple titre="Deux bêtas pour un fonds"
Deux analystes, deux nombres, aucun calcul faux.
:::

:::carte ref=K30 kp=PROB-302.C1:ajuste titre="Deux cents variables"
Le vendeur du modèle est très fier.
:::

:::carte ref=K29/1 kp=PROB-302.C1:multiple titre="Changer d'unité"
Rien ne change, sauf un nombre.
:::

:::recap refs=K31/1,K31/2 kp=PROB-302.C1:ajuste titre="Degrés de liberté"
:::
