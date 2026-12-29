## Sans formule {#S1}

:::mission ref=K01 kp=MATH-204.C8:systeme retour=S8 titre="La trajectoire que personne ne sait écrire"
Trois, deux, un. L'ordinateur, lui, sait déjà où elle sera.
--- apres ---
**Un tout petit pas** à la fois. C'est ainsi qu'on calcule une fusée, la météo ou le prix d'une option compliquée. L'idée a plus de deux siècles et demi.
:::

:::predire ref=K02 kp=MATH-204.C8:erreur titre="Tout droit, les yeux fermés"
Tu regardes ta vitesse une fois. Puis tu fermes les yeux.
--- apres ---
Chaque ligne droite rate un peu le virage. Il faudra mesurer **de combien**.
:::

## Un pas {#S2}

:::carte ref=K03/1 kp=MATH-204.C8:pas lire=def-euler titre="Regarder, puis avancer"
L'équation te donne la pente là où tu es. Suis-la un instant.
:::

:::carte ref=K05 kp=MATH-204.C8:pas titre="La recette en quatre gestes"
Remets-les dans l'ordre.
:::

:::carte ref=K04/1 kp=MATH-204.C8:pas titre="Quand le temps s'en mêle"
La pente dépend maintenant de deux nombres.
:::

:::recap refs=P1,K06/1,K30/1 kp=MATH-204.C8:pas titre="Un pas, et puis un autre"
:::

## Enchaîner {#S3}

:::predire ref=K09 kp=MATH-204.C8:chaine titre="Le deuxième pas"
Tu as bougé. Le paysage aussi.
--- apres ---
À chaque arrêt, on **relit** la pente. C'est tout le secret, et c'est l'oubli le plus fréquent.
:::

:::estompe ref=K08 kp=MATH-204.C8:chaine montrer=0 titre="Trois pas vers l'équilibre"
**L'idée** : une pente neuve à chaque arrêt.
--- etape but="Depuis 0" ---
$0 + 0{,}5 \times (4 - 0) = 2$.
--- etape but="Depuis 2" ---
$2 + 0{,}5 \times (4 - 2) = 3$.
--- etape but="Depuis 3" ---
$3 + 0{,}5 \times (4 - 3) = 3{,}5$.
:::

:::carte ref=K07/1 kp=MATH-204.C8:chaine figure=euler titre="Toujours le même facteur"
Des segments droits, sous une courbe qui s'envole.
:::

:::recap refs=P2,K10/1,K07/2 kp=MATH-204.C8:chaine titre="Avancer sans se perdre"
:::

## L'erreur {#S4}

:::manipuler modele=secante f="exp(x)" a=0 h=1 h_crans=0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1 x_min=0 x_max=1.2 y_min=0 y_max=3.5 approximation=oui masquer=taux ref=K12 kp=MATH-204.C8:erreur titre="L'écart entre la droite et la courbe"
Rapproche $a + h$ de $a$. Lis l'erreur.
--- apres ---
Un pas deux fois plus petit se trompe **quatre** fois moins, environ. Mais il en faut deux fois plus : il reste un gain de deux.
:::

:::carte ref=K11/1 kp=MATH-204.C8:erreur titre="Combien lui manque-t-il ?"
On connaît la vraie réponse : c'est le moment de le noter.
:::

:::carte ref=K13/1 kp=MATH-204.C8:erreur lire=prop-erreur titre="Prévoir sans refaire"
L'erreur à l'arrivée suit le pas.
:::

:::piege ref=K14 kp=MATH-204.C8:erreur confiance=oui titre="Mille fois plus précis"
Un ordinateur va vite. Mais pas infiniment vite.
--- apres ---
Avec Euler, la précision se paie au prix fort. D'où l'idée de la section 7 : mieux **choisir** la pente.
:::

:::recap refs=P3,K13/2,K11/2 kp=MATH-204.C8:erreur titre="L'erreur en chiffres"
:::

## Le pas de trop {#S5}

:::predire ref=K17 kp=MATH-204.C8:stable titre="Un café à moins 70 degrés"
Le programme tourne. Il n'y a aucun message d'erreur.
--- apres ---
Un mauvais pas ne donne pas toujours un résultat un peu faux. Il peut donner n'importe quoi.
:::

:::carte ref=K15/1 kp=MATH-204.C8:stable titre="Le facteur d'un pas"
Tout le destin de la simulation tient dans ce nombre.
:::

:::classer ref=K16 kp=MATH-204.C8:stable titre="Trois écrans possibles"
Regarde le signe, puis la taille.
:::

:::carte ref=K18/1 kp=MATH-204.C8:stable figure=zigzag lire=prop-stable titre="La limite à ne pas franchir"
Plus le phénomène est rapide, plus le pas doit être petit.
:::

:::recap refs=P4,K15/2,K18/2 kp=MATH-204.C8:stable titre="Tenir, ou exploser"
:::

## Deux grandeurs à la fois {#S6}

:::carte ref=K19/1 kp=MATH-204.C8:systeme titre="La position"
La vitesse est la pente de la position.
:::

:::carte ref=K20/1 kp=MATH-204.C8:systeme lire=def-systeme-euler titre="La vitesse"
Une poussée vers le haut. Un poids vers le bas.
:::

:::estompe ref=K21 kp=MATH-204.C8:systeme montrer=0 titre="Deux secondes de vol"
**L'idée** : une photo au début de chaque pas, puis on avance.
--- etape but="Vitesse à 1 s" ---
$0 + 1 \times 6 = 6$ m/s.
--- etape but="Vitesse à 2 s" ---
$6 + 1 \times 8 = 14$ m/s.
--- etape but="Altitude à 2 s" ---
$0 + 1 \times 0 + 1 \times 6 = 6$ m.
:::

:::piege ref=K22 kp=MATH-204.C8:systeme confiance=oui titre="La planète qui s'échappe"
Le programme est juste, le pas est petit.
--- apres ---
Même toute petite, une erreur qui va toujours dans le **même sens** finit par gagner.
:::

:::carte ref=K28 kp=MATH-204.C8:systeme titre="Une ligne échangée"
Un même programme. Deux lignes dans l'autre ordre.
:::

:::recap refs=P5,K19/2,K20/2 kp=MATH-204.C8:systeme titre="Une fusée, un pas"
:::

## Regarder devant soi {#S7}

:::exemple ref=K29/1 kp=MATH-204.C8:corriger pourquoi_apres=3 titre="Deux pentes valent mieux qu'une"
Exemple : pente $1$ au départ, $4$ à l'essai, pas de $0{,}2$. À toi ensuite.
--- etape but="La moyenne" ---
$\frac{1 + 4}{2} = 2{,}5$.
--- etape but="Le pas" ---
$0{,}2 \times 2{,}5 = 0{,}5$.
--- etape but="Sans correction" ---
On aurait ajouté $0{,}2$ seulement.
:::

:::carte ref=K23 kp=MATH-204.C8:corriger lire=prop-heun titre="Un pas corrigé, en entier"
L'essai ne sert qu'à lire la seconde pente. Puis on repart du début.
:::

:::carte ref=K25/1 kp=MATH-204.C8:corriger titre="Le carré du pas"
Le gain n'est plus le même.
:::

:::piege ref=K26 kp=MATH-204.C8:corriger confiance=oui titre="Courir, ou réfléchir ?"
Même budget de calcul pour les deux.
--- apres ---
Les logiciels vont encore plus loin : **quatre** pentes par pas, et une erreur qui suit la puissance quatre.
:::

:::recap refs=P6,K29/2,K25/2 kp=MATH-204.C8:corriger titre="Corriger"
:::

## Comme en examen {#S8}

:::carte ref=K24/1 kp=MATH-204.C8:corriger titre="Le pas corrigé"
Essai, deux pentes, moyenne, départ.
:::

:::carte ref=K10/2 kp=MATH-204.C8:chaine titre="Deux pas, avec le temps"
Note $t$ et $x$ à chaque ligne.
:::

:::carte ref=K27/1 kp=MATH-204.C8:systeme titre="L'orbite après cent pas"
Un petit facteur, répété cent fois.
:::

:::carte ref=K18/3 kp=MATH-204.C8:stable titre="Un phénomène très rapide"
Quel pas oses-tu ?
:::

:::recap refs=K07/3,K13/3,K04/2 kp=MATH-204.C8:chaine titre="Trois calculs d'examen"
:::
