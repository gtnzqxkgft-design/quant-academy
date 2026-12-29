## Mille inconnues {#S1}

:::mission ref=K01 kp=MATH-303.C3:gauss retour=S8 titre="Mille équations d'un coup"
Une météo, un pont, un portefeuille : partout, le même calcul.
--- apres ---
Un système de mille équations se résout en un tiers de seconde, si on l'organise bien.
:::

:::predire ref=K02 kp=MATH-303.C3:remontee titre="Le plus facile des trois"
Regarde chaque système, sans rien calculer.
--- apres ---
Toute la méthode tient là : transformer un système quelconque en système triangulaire.
:::

## Remonter {#S2}

:::estompe ref=K03 kp=MATH-303.C3:remontee montrer=0 titre="De bas en haut"
**L'idée** : une seule inconnue nouvelle à chaque ligne.
--- etape but="La dernière ligne" ---
$z = 4 \div 2 = 2$.
--- etape but="Celle du milieu" ---
$y = (11 - 2) \div 3 = 3$.
--- etape but="La première" ---
$x = (3 - 3 + 2) \div 2 = 1$.
:::

:::carte ref=K05 kp=MATH-303.C3:remontee lire=met-remontee titre="Le programme qui remonte"
`U` est une liste de lignes, `b` la liste des seconds membres.
:::

:::carte ref=K06/1 kp=MATH-303.C3:remontee titre="Presque gratuit"
Combien d'opérations pour remonter ?
:::

:::recap refs=P1,K04/1 kp=MATH-303.C3:remontee titre="Remonter, encore"
:::

## Éliminer {#S3}

:::carte ref=K09 kp=MATH-303.C3:gauss figure=triangle lire=met-gauss titre="Fabriquer des zéros"
Le but tient en une image.
:::

:::exemple ref=K07/1 kp=MATH-303.C3:gauss pourquoi_apres=1 titre="Le bon multiplicateur"
Le pivot vaut 4. On veut effacer 3.
--- etape but="Combien de fois ?" ---
$3 \div 4 = 0{,}75$.
--- etape but="Vérifier" ---
$3 - 0{,}75 \times 4 = 0$.
:::

:::carte ref=K08 kp=MATH-303.C3:gauss titre="Effacer x"
Toute la ligne change, second membre compris.
:::

:::carte ref=K10 kp=MATH-303.C3:gauss titre="Une ligne en moins"
La même opération, écrite pour une machine.
:::

:::carte ref=K11/1 kp=MATH-303.C3:gauss titre="Deux fois plus grand"
Et le temps de calcul ?
:::

:::recap refs=P2,K07/2 kp=MATH-303.C3:gauss titre="Multiplicateurs"
:::

## Choisir le pivot {#S4}

:::carte ref=K12 kp=MATH-303.C3:pivot titre="Une machine à deux chiffres"
Suis-la pas à pas, sans la corriger.
:::

:::carte ref=K13 kp=MATH-303.C3:pivot titre="Les mêmes lignes, à l'envers"
On n'a rien changé d'autre.
:::

:::piege ref=K14 kp=MATH-303.C3:pivot confiance=oui titre="Le petit pivot"
Le pivot n'est pas nul. Alors, où est le problème ?
--- apres ---
On ne vérifie donc pas seulement que le pivot n'est pas nul : on prend le plus grand.
:::

:::carte ref=K16 kp=MATH-303.C3:pivot lire=def-pivot-partiel titre="Trouver le meilleur"
Une boucle, et une comparaison.
:::

:::recap refs=P3,K15/1 kp=MATH-303.C3:pivot titre="Quel pivot ?"
:::

## Garder le travail {#S5}

:::predire ref=K17 kp=MATH-303.C3:lu titre="Un nouveau second membre"
La matrice décrit le pont. Le second membre décrit le vent du jour.
--- apres ---
On range les multiplicateurs dans une matrice $L$, et le système triangulaire dans $U$.
:::

:::exemple ref=K18/1 kp=MATH-303.C3:lu pourquoi_apres=1 titre="Une factorisation"
Première ligne : 2 et 3. Seconde ligne : 8 et 7.
--- etape but="Le multiplicateur" ---
$8 \div 2 = 4$. Il va dans $L$.
--- etape but="Le dernier nombre de U" ---
$7 - 4 \times 3 = -5$.
:::

:::carte ref=K19 kp=MATH-303.C3:lu lire=prop-lu titre="Descendre, puis remonter"
Deux systèmes triangulaires de suite.
:::

:::piege ref=K21 kp=MATH-303.C3:lu confiance=oui titre="La formule du cours"
$x = A^{-1} b$ : la formule est juste.
--- apres ---
En pratique, « inverser » veut presque toujours dire « résoudre ».
:::

:::recap refs=P4,K18/2 kp=MATH-303.C3:lu titre="Descendre d'un cran"
:::

## Le système fragile {#S6}

:::predire ref=K22 kp=MATH-303.C3:fragile figure=paralleles titre="Un cheveu d'écart"
La solution est le point de croisement.
--- apres ---
La faute ne vient pas du programme. C'est la question posée qui est fragile.
:::

:::carte ref=K23 kp=MATH-303.C3:fragile titre="De 2,01 à 2,02"
Une donnée bouge d'un demi pour cent.
:::

:::carte ref=K24/1 kp=MATH-303.C3:fragile lire=def-amplification titre="Le coefficient d'amplification"
Un seul nombre résume la fragilité.
:::

:::piege ref=K26 kp=MATH-303.C3:fragile confiance=oui titre="Presque zéro"
Le programme vérifie sa réponse : écart de 0,000001.
--- apres ---
Un petit écart dans les équations ne garantit pas une petite erreur sur la solution.
:::

:::recap refs=P5,K25/1 kp=MATH-303.C3:fragile titre="Ce qu'il reste de juste"
:::

## Avancer pas à pas {#S7}

:::manipuler modele=fonction famille=affine m=0.5 p=3 x=0 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=11 compare=affine compare_m=1 compare_p=0 nom_a="g(x)" nom_b="x" sans=formule,racines ref=K28 kp=MATH-303.C3:iterer nom_x="x" nom_y="valeur" titre="Le point qui ne bouge plus"
Les deux droites se croisent quelque part.
--- apres ---
Avec une pente plus grande que 1, chaque pas éloignerait au contraire du croisement.
:::

:::carte ref=K29 kp=MATH-303.C3:iterer lire=met-jacobi titre="Chacun son inconnue"
On part d'une réponse fausse, et on l'améliore.
:::

:::carte ref=K30 kp=MATH-303.C3:iterer titre="Quand cela marche"
Regarde les nombres de la diagonale : ici, 4 et 5.
:::

:::carte ref=K31 kp=MATH-303.C3:iterer titre="Presque que des zéros"
Un réseau immense, où chacun n'a que quelques voisins.
:::

:::recap refs=P6,K27/1 kp=MATH-303.C3:iterer titre="Deux pas"
:::

## Comme un quant {#S8}

:::estompe ref=K32 kp=MATH-303.C3:gauss montrer=0 titre="Annuler deux risques"
**L'idée** : deux risques, deux options, deux équations.
--- etape but="Éliminer" ---
$8 - 20 \times 0{,}2 = 4$.
--- etape but="La seconde option" ---
$(1400 - 1000) \div 4 = 100$.
--- etape but="La première" ---
$(50 - 20) \div 0{,}5 = 60$.
:::

:::carte ref=K33 kp=MATH-303.C3:fragile titre="Trois millions contre trois millions"
Le programme n'affiche aucune erreur.
:::

:::carte ref=K35 kp=MATH-303.C3:iterer titre="Jacobi en huit lignes"
Tu as fait deux pas à la main. La machine fera les autres.
:::

:::carte ref=K34 kp=MATH-303.C3:lu titre="La question de l'entretien"
Trois candidats lèvent la main.
:::

:::recap refs=K11/2,K07/3 kp=MATH-303.C3:gauss titre="Éliminer, encore"
:::
