## Laquelle est la Bourse ? {#S1}

:::mission ref=K01 kp=PROB-303.C1:stable retour=S7 figure=deux titre="Action, ou pile ou face ?"
Prends dix secondes pour regarder.
--- apres ---
Le hasard seul dessine de très belles tendances. Pour ne pas s'y tromper, on mesure les liens au lieu de les regarder.
:::

:::predire ref=K02 kp=PROB-303.C1:stable titre="Une moyenne qui sert à quelque chose"
On peut toujours calculer une moyenne. Est-elle toujours utile ?
--- apres ---
Une moyenne sert quand la série revient autour d'elle. On dit alors que la série est stable dans le temps, ou **stationnaire**.
:::

## Ce qui ne change pas {#S2}

:::classer ref=K03 kp=PROB-303.C1:stable titre="Qu'est-ce qui bouge ?"
Pour chaque série, demande-toi : le niveau, ou l'agitation ?
:::

:::exemple ref=K04/1 kp=PROB-303.C1:stable pourquoi_apres=1 titre="Couper la série en deux"
D'abord 1, 3 et 2. Puis 6, 8 et 7.
--- etape but="Une moyenne par moitié" ---
$2$, puis $7$.
--- etape but="Comparer" ---
$7 - 2 = 5$ : le niveau a bougé.
:::

:::carte ref=K05 kp=PROB-303.C1:stable lire=def-stationnaire titre="La troisième condition"
Même niveau, même agitation, et aussi…
:::

:::piege ref=K06 kp=PROB-303.C1:stable confiance=oui titre="Le prix normal"
On entend cette phrase tous les jours.
--- apres ---
Avant de parler de retour à la moyenne, il faut prouver qu'il y a une moyenne où revenir.
:::

:::recap refs=P1,K04/2 kp=PROB-303.C1:stable titre="Stable, ou pas ?"
:::

## Se ressembler à soi-même {#S3}

:::predire ref=K10 kp=PROB-303.C1:lien figure=acf titre="La série mystère"
En bas : le nombre de mois de décalage.
--- apres ---
On lit une série dans ce graphique comme un médecin lit une radio.
:::

:::estompe ref=K07 kp=PROB-303.C1:lien montrer=0 titre="Hier et aujourd'hui"
**L'idée** : on multiplie chaque valeur par sa voisine, puis on compare aux carrés.
--- etape but="En bas : les carrés" ---
$4 + 1 + 1 + 4 = 10$.
--- etape but="En haut : les voisins" ---
$2 - 1 + 2 = 3$.
--- etape but="Le rapport" ---
$3 \div 10 = 0{,}3$.
:::

:::carte ref=K08/1 kp=PROB-303.C1:lien lire=def-autocorrelation titre="À toi, en entier"
Trois produits, quatre carrés.
:::

:::carte ref=K11 kp=PROB-303.C1:lien titre="Pour n'importe quel retard"
Le même calcul, décalé de `k` jours.
:::

:::recap refs=P2,K08/2 kp=PROB-303.C1:lien titre="Autocorrélation"
:::

## Un lien, ou du bruit ? {#S4}

:::exemple ref=K12/1 kp=PROB-303.C1:bruit pourquoi_apres=1 titre="La bande du hasard"
Une série de 1 600 valeurs, sans aucun lien.
--- etape but="La racine" ---
$\sqrt{1\,600} = 40$.
--- etape but="Deux divisé par la racine" ---
$2 \div 40 = 0{,}05$ : presque toutes les barres restent entre −0,05 et 0,05.
:::

:::piege ref=K13 kp=PROB-303.C1:bruit confiance=oui titre="Le cycle de dix-sept jours"
Une seule barre dépasse, et l'histoire est belle.
--- apres ---
Quand on teste vingt choses à la fois, l'une d'elles finit par sembler vraie.
:::

:::classer ref=K14 kp=PROB-303.C1:bruit titre="Trois radios à lire"
Imagine le graphique, puis la série.
:::

:::carte ref=K15/1 kp=PROB-303.C1:bruit lire=prop-ljung titre="Un seul jugement pour toutes"
Un nombre pour toutes les barres, un seul seuil.
:::

:::carte ref=K16 kp=PROB-303.C1:bruit titre="Le lien caché"
Regarde la série, puis ses carrés.
:::

:::recap refs=P3,K12/2,K09 kp=PROB-303.C1:bruit titre="Bruit ou lien"
:::

## La marche au hasard {#S5}

:::predire ref=K18 kp=PROB-303.C1:marche titre="Et demain ?"
Chaque jour, un hasard s'ajoute à la position d'hier.
--- apres ---
La meilleure prévision est la position actuelle. Seule l'incertitude grandit avec le temps.
:::

:::manipuler modele=fonction famille=affine m=4 p=0 x=5 x_min=0 x_max=40 x_pas=1 y_min=0 y_max=170 compare=affine compare_m=0 compare_p=40 nom_a="marche" nom_b="bruit" sans=formule,racines ref=K19 kp=PROB-303.C1:marche nom_x="pas" nom_y="variance" titre="L'incertitude qui grandit"
Le bruit garde son agitation. La marche accumule la sienne.
--- apres ---
La variance grandit en ligne droite. L'écart-type grandit comme la racine du temps.
:::

:::carte ref=K17/1 kp=PROB-303.C1:marche lire=prop-marche titre="Racine du temps"
Cent jours ne font pas cent fois plus de risque.
:::

:::carte ref=K20 kp=PROB-303.C1:marche titre="Construire la marche"
Trois lignes, et tu peux fabriquer de faux cours de Bourse.
:::

:::piege ref=K21 kp=PROB-303.C1:marche confiance=oui titre="Quatre mois de hausse"
Regarde encore les deux courbes du début.
--- apres ---
Une longue montée ne prouve pas une cause. Il faut comparer à ce que fait le hasard.
:::

:::recap refs=P4,K17/2 kp=PROB-303.C1:marche titre="Mesurer l'incertitude"
:::

## Des prix aux rendements {#S6}

:::predire ref=K22 kp=PROB-303.C1:differences titre="Défaire la marche"
La position mélange tous les hasards passés. Peut-on les retrouver ?
--- apres ---
Une simple soustraction transforme une série qui erre en une série stable.
:::

:::carte ref=K23/1 kp=PROB-303.C1:differences lire=met-differences titre="Trois différences"
Il y a un raccourci.
:::

:::estompe ref=K24 kp=PROB-303.C1:marche montrer=0 titre="Dérive contre hasard"
**L'idée** : la dérive s'additionne, le hasard se compense en partie.
--- etape but="La dérive" ---
$100 \times 0{,}5 = 50$.
--- etape but="Le hasard" ---
$2 \times \sqrt{100} = 20$.
--- etape but="À court terme" ---
$2 \times \sqrt{4} = 4$, contre $4 \times 0{,}5 = 2$ de dérive.
:::

:::carte ref=K25 kp=PROB-303.C1:differences titre="Que donner au modèle ?"
Deux colonnes dans ton fichier : prix et rendements.
:::

:::carte ref=K26 kp=PROB-303.C1:differences titre="Une fois de trop"
La série était déjà stable, et tu soustrais encore.
:::

:::recap refs=P5,K23/2 kp=PROB-303.C1:differences titre="Différencier"
:::

## Comme un quant {#S7}

:::estompe ref=K27 kp=PROB-303.C1:differences montrer=0 titre="Du jour à l'année"
**L'idée** : les variances s'ajoutent, et les liens aussi.
--- etape but="Un an" ---
$1 \times \sqrt{256} = 16$.
--- etape but="Deux jours sans lien" ---
$1 + 1 = 2$.
--- etape but="Deux jours liés" ---
$1 + 1 + 2 \times 0{,}28 = 2{,}56$.
:::

:::carte ref=K28/1 kp=PROB-303.C1:differences titre="Le rapport de variances"
Un seul nombre pour savoir si les mouvements se prolongent.
:::

:::piege ref=K29 kp=PROB-303.C1:differences confiance=oui titre="Quatre-vingt-dix-neuf pour cent"
Un camarade a passé la nuit sur son modèle.
--- apres ---
Compare toujours un modèle à la règle la plus simple : demain comme aujourd'hui.
:::

:::carte ref=K31 kp=PROB-303.C1:bruit titre="Visible, et après ?"
La barre dépasse nettement.
:::

:::carte ref=K30 kp=PROB-303.C1:differences titre="La question de l'entretien"
Elle paraît facile. Elle trie les candidats.
:::

:::recap refs=K28/3,K15/2 kp=PROB-303.C1:differences titre="Deux tests rapides"
:::
