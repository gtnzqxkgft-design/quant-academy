## L'élastique {#S1}

:::mission ref=K01 kp=PROB-303.C2:ar retour=S7 figure=retour titre="Et demain ?"
Rien à calculer pour l'instant : fie-toi au dessin.
--- apres ---
Une série stable garde une part de son écart à la moyenne. Connaître cette part, c'est savoir prévoir.
:::

:::predire ref=K02 kp=PROB-303.C2:memoire titre="La part gardée"
Deux jours suffisent pour deviner le troisième.
--- apres ---
Une seule part, répétée chaque jour : c'est le modèle **AR(1)**, le plus utilisé de tous.
:::

## Une part d'hier {#S2}

:::exemple ref=K03/1 kp=PROB-303.C2:ar pourquoi_apres=1 titre="Prévoir demain"
$x_t = 4 + 0{,}6\,x_{t-1} + e_t$. Hier : 20.
--- etape but="La part d'hier" ---
$0{,}6 \times 20 = 12$.
--- etape but="La constante" ---
$4 + 12 = 16$. Le hasard vaut zéro en moyenne.
:::

:::carte ref=K04/1 kp=PROB-303.C2:ar lire=prop-ar titre="Le niveau où l'on revient"
Il ne se lit pas directement dans l'équation.
:::

:::classer ref=K05 kp=PROB-303.C2:ar titre="Trois destins"
Un seul nombre décide de tout.
:::

:::carte ref=K07 kp=PROB-303.C2:ar lire=def-ar titre="Fabriquer une série"
Une ligne de calcul, répétée.
:::

:::carte ref=K08/1 kp=PROB-303.C2:ar titre="L'agitation totale"
Les hasards s'accumulent, mais ils fondent aussi.
:::

:::recap refs=P1,K04/2,K06 kp=PROB-303.C2:ar titre="Moyenne d'un AR(1)"
:::

## Combien de temps se souvient-elle ? {#S3}

:::predire ref=K12 kp=PROB-303.C2:memoire titre="Un coefficient négatif"
Au-dessus un jour, en dessous le lendemain.
--- apres ---
Le signe donne le zigzag, la taille donne la durée de la mémoire.
:::

:::manipuler modele=fonction famille=exponentielle u0=16 taux=-0.5 x=0 x_min=0 x_max=6 x_pas=1 y_min=0 y_max=18 niveau=2 masquer=antecedent sans=formule ref=K10 kp=PROB-303.C2:memoire nom_x="jours" nom_y="écart prévu" titre="L'écart qui fond"
Avance d'un jour à la fois.
--- apres ---
La chute est rapide au début, puis de plus en plus lente. L'écart prévu n'atteint pas zéro.
:::

:::carte ref=K09/1 kp=PROB-303.C2:memoire lire=prop-memoire titre="La mémoire, jour après jour"
Chaque jour de plus, un même facteur.
:::

:::carte ref=K11/1 kp=PROB-303.C2:memoire titre="La demi-vie"
Le nombre que tout le monde demande dans une salle de marché.
:::

:::recap refs=P2,K09/2 kp=PROB-303.C2:memoire titre="Puissance d'un coefficient"
:::

## L'écho {#S4}

:::predire ref=K17 kp=PROB-303.C2:ma titre="Une nouvelle qui résonne"
Le marché met deux jours à digérer l'information.
--- apres ---
Une mémoire peut s'éteindre peu à peu, ou s'arrêter net. Ce sont deux modèles différents.
:::

:::estompe ref=K13 kp=PROB-303.C2:ma montrer=0 titre="Le choc d'hier"
**L'idée** : deux dates sont liées quand elles partagent un choc.
--- etape but="La variance" ---
$1 + 0{,}5625 = 1{,}5625$.
--- etape but="Le choc commun" ---
$0{,}75 \times 1 = 0{,}75$.
--- etape but="Le rapport" ---
$0{,}75 \div 1{,}5625 = 0{,}48$.
:::

:::carte ref=K14/1 kp=PROB-303.C2:ma lire=prop-ma titre="La formule de l'écho"
Même calcul, avec une lettre à la place du nombre.
:::

:::carte ref=K15 kp=PROB-303.C2:ma lire=def-ma titre="Deux jours plus tard"
Écris les chocs contenus dans chaque valeur.
:::

:::piege ref=K16 kp=PROB-303.C2:ma confiance=oui titre="Deux modèles jumeaux"
Les données ne peuvent pas les départager.
--- apres ---
Quand deux modèles décrivent aussi bien les données, on garde celui qui permet de prévoir.
:::

:::recap refs=P3,K14/2 kp=PROB-303.C2:ma titre="Autocorrélation d'un écho"
:::

## Quel modèle choisir ? {#S5}

:::carte ref=K19 kp=PROB-303.C2:ordre lire=def-partielle titre="Le lien direct"
Un ami t'apprend une nouvelle qu'il tient d'un autre.
:::

:::classer ref=K18 kp=PROB-303.C2:ordre titre="Reconnaître la signature"
Cherche laquelle des deux se coupe net.
:::

:::estompe ref=K20 kp=PROB-303.C2:ordre montrer=0 titre="Estimer la part gardée"
**L'idée** : une régression, où la variable explicative s'appelle « hier ».
--- etape but="En haut" ---
$1 \times 2 + 1 \times 1 + 0 \times 1 = 3$.
--- etape but="En bas" ---
$2^2 + 1^2 + 1^2 = 6$.
--- etape but="Le rapport" ---
$3 \div 6 = 0{,}5$.
:::

:::carte ref=K21 kp=PROB-303.C2:ordre titre="Le programme d'estimation"
Deux sommes, une division.
:::

:::carte ref=K22 kp=PROB-303.C2:ordre titre="Payer chaque coefficient"
Un modèle plus gros colle toujours mieux au passé.
:::

:::recap refs=P4,K33/1 kp=PROB-303.C2:ordre titre="Estimer, puis douter"
:::

## Prévoir, et vérifier {#S6}

:::carte ref=K24 kp=PROB-303.C2:prevoir titre="La méthode, de A à Z"
Cinq gestes, valables pour toutes les séries.
:::

:::carte ref=K23/1 kp=PROB-303.C2:prevoir lire=met-prevoir titre="Prévoir plus loin"
Travaille sur l'écart, pas sur la valeur.
:::

:::estompe ref=K25 kp=PROB-303.C2:prevoir montrer=0 titre="Se tromper de combien ?"
**L'idée** : chaque jour de plus ajoute un hasard, et fait fondre les précédents.
--- etape but="Demain" ---
Un seul hasard : 5.
--- etape but="Après-demain, en variance" ---
$25 + 0{,}5625 \times 25 = 39{,}0625$.
--- etape but="La racine" ---
$\sqrt{39{,}0625} = 6{,}25$.
:::

:::predire ref=K26 kp=PROB-303.C2:prevoir titre="Dans mille jours"
Plus personne ne se souviendra d'aujourd'hui.
--- apres ---
À long terme, un modèle stationnaire prévoit sa moyenne. Il ne sait rien de plus.
:::

:::piege ref=K27 kp=PROB-303.C2:prevoir confiance=oui titre="Le reste du calcul"
Valeur observée moins valeur prévue, jour après jour.
--- apres ---
On regarde les restes avant de croire la prévision.
:::

:::recap refs=P5,K23/2 kp=PROB-303.C2:prevoir titre="Prévoir à deux jours"
:::

## Comme un quant {#S7}

:::estompe ref=K28 kp=PROB-303.C2:prevoir montrer=0 titre="L'écart de taux"
**L'idée** : prévoir où il va, puis dire s'il est vraiment rare.
--- etape but="Demain" ---
$1{,}2 + 0{,}8 \times 0{,}5 = 1{,}6$.
--- etape but="Après-demain" ---
$1{,}2 + 0{,}64 \times 0{,}5 = 1{,}52$.
--- etape but="L'agitation normale" ---
$\sqrt{0{,}09 \div (1 - 0{,}64)} = 0{,}5$.
:::

:::carte ref=K29/1 kp=PROB-303.C2:ar titre="Loin, mais loin comment ?"
Une distance se mesure en écarts-types de la série.
:::

:::carte ref=K32/1 kp=PROB-303.C2:memoire titre="À l'envers"
Le gérant te donne la durée, tu retrouves le coefficient.
:::

:::piege ref=K30 kp=PROB-303.C2:ordre confiance=oui titre="Le meilleur de cent"
Le graphique du passé est très beau.
--- apres ---
On choisit sur une partie des données, et l'on juge sur une autre.
:::

:::carte ref=K31 kp=PROB-303.C2:ma titre="La question de l'entretien"
Une phrase, pas une formule.
:::

:::recap refs=K29/2,K32/2 kp=PROB-303.C2:ar titre="Distance et mémoire"
:::
