## Le départ finit-il par s'effacer ? {#S1}

:::mission ref=K01 kp=PROB-402.C3:converge retour=S6 figure=etats titre="Deux groupes, un même destin ?"
Laisse passer des centaines de jours.
--- apres ---
La plupart des chaînes oublient d'où elles viennent. Leur loi rejoint un équilibre, toujours le même.
:::

:::predire ref=K02 kp=PROB-402.C3:equilibre titre="75 calmes aujourd'hui"
Compte les départs et les arrivées.
--- apres ---
Une loi qui ne bouge plus est **stationnaire**.
:::

## L'équilibre {#S2}

:::manipuler ref=K03 kp=PROB-402.C3:equilibre modele=fonction famille=affine m=0.6 p=30 x=0 x_min=0 x_max=100 x_pas=5 y_min=0 y_max=100 nom_x="calmes ce jour" nom_y="calmes demain" unite_x=% unite_y=% sans=formule,racines titre="Trouve la part qui ne bouge pas"
Compare le nombre du bas et celui du point.
:::

:::estompe ref=K04 kp=PROB-402.C3:equilibre montrer=0 titre="Vérifier une loi"
**L'idée** : avance d'un pas, puis compare.
--- etape but="La première place" ---
Une ligne fois une colonne.
--- etape but="La seconde place" ---
Le total fait 1.
--- etape but="Plus tard" ---
Refais le calcul avec les mêmes nombres.
:::

:::classer ref=K05 kp=PROB-402.C3:equilibre titre="Trois candidates"
Regarde la somme, puis avance d'un pas.
:::

:::piege ref=K06 kp=PROB-402.C3:equilibre confiance=oui titre="Un calme trompeur"
Suis un seul marché, puis les cent.
--- apres ---
Qui ne bouge plus : chaque marché, ou la proportion ? Seulement la proportion.
:::

:::recap refs=P1,K07/1 kp=PROB-402.C3:equilibre titre="Autant d'entrées que de sorties"
:::

## Le calculer {#S3}

:::predire ref=K08 kp=PROB-402.C3:calcul titre="L'état que l'on quitte vite"
Compare les deux portes de sortie.
--- apres ---
Un état se remplit quand on le quitte **rarement**.
:::

:::exemple ref=K10/1 kp=PROB-402.C3:calcul pourquoi_apres=1 titre="Deux états, un calcul"
On quitte 1 avec probabilité 0,1 et 2 avec probabilité 0,9.
--- etape but="Écrire l'équilibre" ---
$\pi_1 \times 0{,}1 = \pi_2 \times 0{,}9$ : autant de départs que d'arrivées.
--- etape but="Utiliser le total" ---
$\pi_1 + \pi_2 = 1$.
--- etape but="Résoudre" ---
$\pi_1 = 0{,}9 \div (0{,}1 + 0{,}9) = 0{,}9$.
:::

:::carte ref=K12 kp=PROB-402.C3:calcul lire=prop-deux titre="À toi, avec un tableau"
Lis d'abord les deux probabilités de départ.
:::

:::estompe ref=K11 kp=PROB-402.C3:calcul montrer=0 titre="Trois états en file"
**L'idée** : équilibre chaque paire de voisins.
--- etape but="Le voisin de 1" ---
Autant de passages dans les deux sens.
--- etape but="Le suivant" ---
Repars du poids trouvé.
--- etape but="Des poids aux probabilités" ---
Divise par le total.
:::

:::carte ref=K09 kp=PROB-402.C3:calcul titre="Avec plus d'états"
Une équation de trop, une équation qui manque.
:::

:::piege ref=K13 kp=PROB-402.C3:calcul confiance=oui titre="Deux équations, deux inconnues"
Écris-les pour le marché.
--- apres ---
Disent-elles deux choses différentes ? Non, une seule. Le total égal à 1 apporte la seconde.
:::

:::carte ref=K14 kp=PROB-402.C3:calcul lire=prop-vp titre="Un vieil ami : la valeur propre"
Quel facteur laisse un vecteur inchangé ?
:::

:::recap refs=P2,K10/2 kp=PROB-402.C3:calcul titre="Deux équilibres"
:::

## Ce qu'elle raconte {#S4}

:::predire ref=K16 kp=PROB-402.C3:temps titre="Mille jours de marché"
Une probabilité, vue comme une durée.
--- apres ---
La loi stationnaire donne aussi la **part du temps** passée dans chaque état.
:::

:::estompe ref=K17 kp=PROB-402.C3:temps montrer=0 titre="Un nombre, trois lectures"
**L'idée** : 0,2, c'est une visite sur cinq.
--- etape but="Compter" ---
Une part de 1 000.
--- etape but="Attendre" ---
L'écart entre deux visites.
--- etape but="Gagner" ---
Une moyenne pondérée.
:::

:::piege ref=K19 kp=PROB-402.C3:temps confiance=oui titre="Et demain ?"
Tu connais l'état d'aujourd'hui.
--- apres ---
Que sais-tu de plus que la moyenne ? L'état du jour. Il compte beaucoup pour demain, et presque plus dans un an.
:::

:::carte ref=K20/1 kp=PROB-402.C3:temps titre="Un rendement selon le régime"
Une moyenne pondérée par le temps.
:::

:::recap refs=P3,K18/1 kp=PROB-402.C3:temps titre="Deux attentes"
:::

## Y arrive-t-on toujours ? {#S5}

:::predire ref=K22 kp=PROB-402.C3:converge titre="Gauche, droite, sans fin"
Écris ta loi après un, deux, trois pas.
--- apres ---
Avoir un équilibre ne suffit pas : encore faut-il le **rejoindre**.
:::

:::classer ref=K23 kp=PROB-402.C3:converge titre="Rejoint-elle toujours la même loi ?"
Compte les classes, puis cherche la période.
:::

:::estompe ref=K21 kp=PROB-402.C3:converge montrer=0 titre="L'écart fond"
**L'idée** : regarde l'écart à 75, pas la part.
--- etape but="Au départ" ---
La distance à l'équilibre.
--- etape but="Un jour après" ---
La même distance, plus petite.
--- etape but="Le facteur" ---
Un écart divisé par le précédent.
:::

:::carte ref=K24/1 kp=PROB-402.C3:converge figure=converge lire=prop-vitesse titre="Le facteur, sans attendre"
Deux départs, un même niveau.
:::

:::piege ref=K25 kp=PROB-402.C3:converge confiance=oui titre="Dix pas, est-ce long ?"
Combien de fois changes-tu d'état en dix pas ?
--- apres ---
La chaîne converge-t-elle ? Oui. En dix pas ? Non. Un équilibre lointain ne dit rien du court terme.
:::

:::recap refs=P4,K26/1 kp=PROB-402.C3:converge titre="Un facteur, un écart"
:::

## Comme un quant {#S6}

:::carte ref=K27/1 kp=PROB-402.C3:temps titre="Des durées à la part du temps"
Dessine un cycle.
:::

:::carte ref=K28 kp=PROB-402.C3:converge titre="Classer des pages web"
Pense aux pages sans sortie.
:::

:::carte ref=K29 kp=PROB-402.C3:calcul titre="Deux passages observés"
D'où vient cette case de la matrice ?
:::

:::carte ref=K30/1 kp=PROB-402.C3:calcul titre="Un taux d'équilibre"
Deux états, deux portes de sortie.
:::

:::carte ref=K15/1 kp=PROB-402.C3:calcul titre="Quand les colonnes font 1 aussi"
Teste la loi la plus simple.
:::

:::recap refs=K26/2,K24/2 kp=PROB-402.C3:converge titre="Deux derniers calculs"
:::
