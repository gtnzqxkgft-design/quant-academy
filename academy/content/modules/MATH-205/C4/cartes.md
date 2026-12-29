## Deux chiffres inversés {#S1}

:::mission ref=K01 kp=MATH-205.C4:congru retour=S9 titre="La carte refusée en une seconde"
Aucun appel, aucune base de données. Et pourtant, il sait.
--- apres ---
Les **restes** surveillent les cartes bancaires, les codes-barres et les numéros officiels. Ils servent aussi à chiffrer les messages.
:::

:::predire ref=K02 kp=MATH-205.C4:division titre="Dans cent jours"
Pas de calendrier. Juste ta tête.
--- apres ---
Tu viens de jeter $98$ jours sans hésiter. Seul le **reste** comptait.
:::

## Ce qui reste {#S2}

:::carte ref=K03/1 kp=MATH-205.C4:division lire=def-division titre="Enlever les paquets"
On retire autant de paquets entiers que possible.
:::

:::classer ref=K06 kp=MATH-205.C4:division titre="Trois restes possibles"
Par $3$, un nombre laisse $0$, $1$ ou $2$. Rien d'autre.
:::

:::piege ref=K05 kp=MATH-205.C4:division confiance=oui titre="Sous zéro"
La règle est la même qu'au-dessus de zéro.
--- apres ---
Un reste ne descend **jamais** sous zéro. On prend le multiple juste en dessous, puis on remonte.
:::

:::recap refs=P1,K04/1,K03/2 kp=MATH-205.C4:division titre="Quotient et reste"
:::

## La machine d'Euclide {#S3}

:::predire ref=K07 kp=MATH-205.C4:euclide titre="Le plus grand carreau"
Aucune coupe permise.
--- apres ---
C'est le **PGCD** : le plus grand diviseur commun. Avec de gros nombres, il faut une méthode.
:::

:::estompe ref=K08 kp=MATH-205.C4:euclide montrer=0 titre="Diviser, encore et encore"
**L'idée** : garder le plus petit nombre, et le reste.
--- etape but="Première division" ---
$252 = 2 \times 105 + 42$.
--- etape but="Deuxième" ---
$105 = 2 \times 42 + 21$.
--- etape but="La fin" ---
$42 = 2 \times 21 + 0$.
:::

:::carte ref=K10 kp=MATH-205.C4:euclide figure=carreaux lire=prop-euclide titre="Pourquoi ça marche"
On découpe les plus grands carrés possibles. Puis on recommence dans ce qui reste.
:::

:::recap refs=P2,K09/1,K11/1 kp=MATH-205.C4:euclide titre="Euclide au travail"
:::

## Les atomes {#S4}

:::piege ref=K12 kp=MATH-205.C4:premiers confiance=oui titre="Il a l'air premier"
Regarde-le bien.
--- apres ---
Un nombre **premier** a exactement deux diviseurs : $1$ et lui-même. Un air innocent ne suffit pas.
:::

:::carte ref=K13/1 kp=MATH-205.C4:premiers lire=prop-racine titre="Quand s'arrêter ?"
Un grand diviseur va toujours avec un petit.
:::

:::carte ref=K14 kp=MATH-205.C4:premiers lire=prop-infini titre="Il y en a une infinité"
Cette preuve a plus de deux mille ans.
:::

:::exemple ref=K15/1 kp=MATH-205.C4:premiers pourquoi_apres=3 titre="Compter sans écrire"
Exemple : les diviseurs de $2^2 \times 5$. À toi ensuite.
--- etape but="Combien de facteurs 2 ?" ---
$0$, $1$ ou $2$ : trois choix.
--- etape but="Combien de facteurs 5 ?" ---
$0$ ou $1$ : deux choix.
--- etape but="On combine" ---
$3 \times 2 = 6$ diviseurs.
:::

:::recap refs=P3,K13/2,K15/2 kp=MATH-205.C4:premiers titre="Premiers et diviseurs"
:::

## Deux cruches {#S5}

:::predire ref=K17 kp=MATH-205.C4:bezout titre="Quatre litres, sans graduation"
L'énigme des films d'action. Une bombe, deux cruches.
--- apres ---
En ajoutant et en retirant des $5$ et des $3$, on atteint **tous** les entiers. Reste à trouver comment.
:::

:::manipuler modele=combinaison ux=5 uy=1 vx=-3 vy=1 wx=4 wy=4 a=0 a_min=0 a_max=4 a_pas=1 b=0 b_min=0 b_max=4 b_pas=1 ref=K21 kp=MATH-205.C4:bezout titre="Verser, retirer"
Le premier curseur verse, le second retire. Atteins la cible.
--- apres ---
$2 \times 5 - 2 \times 3 = 4$. Deux nombres sans diviseur commun permettent de tout fabriquer.
:::

:::carte ref=K18/1 kp=MATH-205.C4:bezout lire=prop-bezout titre="La plus petite goutte"
Cette fois, les deux cruches ont un diviseur commun.
:::

:::estompe ref=K19 kp=MATH-205.C4:bezout montrer=0 titre="Remonter Euclide"
**L'idée** : isoler le reste, puis remplacer.
--- etape but="Descendre" ---
$17 = 3 \times 5 + 2$.
--- etape but="Isoler 1" ---
$1 = 5 - 2 \times 2$.
--- etape but="Remplacer" ---
$1 = 5 - 2 \times (17 - 3 \times 5) = 7 \times 5 - 2 \times 17$.
:::

:::recap refs=P4,K20,K18/2 kp=MATH-205.C4:bezout titre="Possible, ou non"
:::

## Le cercle des restes {#S6}

:::classer ref=K24 kp=MATH-205.C4:congru titre="Même place sur le cercle"
Chaque pas de $5$ ramène au même endroit.
:::

:::carte ref=K22/1 kp=MATH-205.C4:congru figure=cercle lire=prop-congru titre="Réduire d'abord"
On remplace chaque nombre par sa place sur le cercle. Ensuite seulement, on calcule.
:::

:::piege ref=K23 kp=MATH-205.C4:congru confiance=oui titre="Simplifier trop vite"
Le geste est si naturel qu'on ne le voit plus.
--- apres ---
On ne simplifie que par un nombre **sans diviseur commun** avec $10$. Or $6$ et $10$ partagent $2$.
:::

:::recap refs=P5,K26/1,K25/1 kp=MATH-205.C4:congru titre="Calculer sur le cercle"
:::

## Des puissances géantes {#S7}

:::predire ref=K27 kp=MATH-205.C4:puissances titre="Le dernier chiffre"
Ce nombre a $85$ chiffres. Tu n'en veux qu'un.
--- apres ---
Les restes d'une puissance finissent toujours par **tourner**. Trouve le tour, et l'exposant ne fait plus peur.
:::

:::carte ref=K28 kp=MATH-205.C4:puissances titre="Où tombe-t-on dans le tour ?"
La liste des restes est donnée. Sers-t'en.
:::

:::carte ref=K30 kp=MATH-205.C4:puissances titre="Réduire en route"
C'est le secret des calculs de chiffrement.
:::

:::recap refs=P6,K29/1 kp=MATH-205.C4:puissances titre="Le bon reste"
:::

## Diviser autrement {#S8}

:::carte ref=K31/1 kp=MATH-205.C4:inverse lire=def-inverse titre="Un nombre qui défait l'autre"
Ici, pas de fractions. On cherche un **entier** qui ramène à $1$.
:::

:::carte ref=K32/1 kp=MATH-205.C4:inverse titre="Résoudre"
L'inverse fait le travail de la division.
:::

:::carte ref=K34 kp=MATH-205.C4:inverse titre="Quand il n'y en a pas"
Regarde pair, impair.
:::

:::carte ref=K33 kp=MATH-205.C4:inverse titre="Ni zéro, ni une"
$4$ et $6$ ont un diviseur commun. Voilà ce que cela change.
:::

:::recap refs=P7,K31/2,K32/2 kp=MATH-205.C4:inverse titre="Inverser"
:::

## Comme en examen {#S9}

:::carte ref=K35/1 kp=MATH-205.C4:inverse titre="L'énigme de Sunzi"
Deux comptages, une seule réponse.
:::

:::carte ref=K16 kp=MATH-205.C4:premiers titre="Relire la preuve d'Euclide"
On lui fait souvent dire plus qu'elle ne dit.
:::

:::carte ref=K09/2 kp=MATH-205.C4:euclide titre="De gros nombres"
Trois divisions suffisent.
:::

:::carte ref=K29/3 kp=MATH-205.C4:puissances titre="Une puissance, un reste"
Cherche le tour.
:::

:::recap refs=K22/2,K26/2,K35/2 kp=MATH-205.C4:congru titre="Trois calculs d'examen"
:::
