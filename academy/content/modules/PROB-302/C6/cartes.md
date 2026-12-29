## Trop beau pour être vrai {#S1}

:::mission ref=K01 kp=PROB-302.C6:surajustement retour=S7 titre="Trop beau pour être vrai"
Deux modèles. L'un explique presque tout le passé.
--- apres ---
Un modèle se juge sur ce qu'il n'a jamais vu. Tout le reste, graphiques et critères, sert à deviner cette note-là.
:::

:::predire ref=K02 kp=PROB-302.C6:influence figure=un-point-loin titre="Un seul point"
Imagine la droite des moindres carrés.
--- apres ---
Les moindres carrés détestent les grands écarts : ils font beaucoup pour un seul point éloigné.
:::

## Les points qui pèsent {#S2}

:::exemple ref=K03/1 kp=PROB-302.C6:influence pourquoi_apres=1 titre="Le levier d'un point"
50 observations, une distance de 4 au centre, $S = 200$.
--- etape but="La part de tous" ---
$1 \div 50 = 0{,}02$.
--- etape but="La part de la distance" ---
$16 \div 200 = 0{,}08$, donc un levier de 0,10.
:::

:::estompe ref=K04 kp=PROB-302.C6:influence montrer=0 titre="Beaucoup, par rapport à quoi ?"
**L'idée** : comparer à la moyenne des leviers.
--- etape but="La moyenne" ---
$4 \div 40 = 0{,}1$.
--- etape but="Le seuil" ---
$2 \times 0{,}1 = 0{,}2$.
--- etape but="Notre point" ---
$0{,}35 \div 0{,}1 = 3{,}5$ fois la moyenne.
:::

:::classer ref=K05 kp=PROB-302.C6:influence figure=trois-points titre="A, B ou C ?"
Trois points à part, trois effets.
:::

:::carte ref=K06/1 kp=PROB-302.C6:influence lire=prop-standard titre="Un résidu trompeur"
Le point a attiré la droite vers lui.
:::

:::piege ref=K07 kp=PROB-302.C6:influence confiance=oui titre="Le point qui dérange"
Une touche du clavier, et il disparaît.
--- apres ---
Supprimer en silence, c'est décider à la place du lecteur.
:::

:::recap refs=P1,K03/2 kp=PROB-302.C6:influence titre="Deux leviers"
:::

## Les extrêmes {#S3}

:::carte ref=K10/1 kp=PROB-302.C6:graphes titre="Combien de surprises ?"
Un bon modèle se trompe aussi, mais à la bonne fréquence.
:::

:::classer ref=K09 kp=PROB-302.C6:graphes figure=trois-quantiles titre="Trois graphiques des quantiles"
En pointillé : la loi normale.
:::

:::carte ref=K11 kp=PROB-302.C6:graphes lire=def-qq titre="Un bol dans les résidus"
Chaque forme appelle un geste.
:::

:::recap refs=P2,K10/2 kp=PROB-302.C6:graphes titre="Une sur vingt"
:::

## Le prix de la complexité {#S4}

:::carte ref=K12/1 kp=PROB-302.C6:criteres lire=def-aic titre="L'AIC"
Une erreur, plus un prix par coefficient.
:::

:::classer ref=K16 kp=PROB-302.C6:criteres titre="Le podium"
Attention aux signes.
:::

:::estompe ref=K14 kp=PROB-302.C6:criteres montrer=0 titre="A contre B"
**L'idée** : erreur, plus pénalité, pour chaque modèle.
--- etape but="A, selon l'AIC" ---
$100 + 2 \times 3 = 106$.
--- etape but="B, selon l'AIC" ---
$94 + 2 \times 5 = 104$.
--- etape but="B, selon le BIC" ---
$94 + 5 \times 5 = 119$.
:::

:::carte ref=K15 kp=PROB-302.C6:criteres titre="Deux arbitres, deux gagnants"
Le même match, deux règlements.
:::

:::carte ref=K30/1 kp=PROB-302.C6:criteres titre="Une variable de plus"
Vaut-elle son prix ?
:::

:::piege ref=K28 kp=PROB-302.C6:criteres confiance=oui titre="Prix ou logarithme ?"
L'un des deux AIC est bien plus petit.
--- apres ---
Un critère compare des modèles qui répondent à la même question, sur les mêmes données.
:::

:::recap refs=P3,K13/1 kp=PROB-302.C6:criteres titre="AIC, puis BIC"
:::

## Apprendre par cœur {#S5}

:::predire ref=K17 kp=PROB-302.C6:surajustement titre="La courbe qui passe partout"
Zéro erreur sur dix points.
--- apres ---
Un élève qui récite les réponses du livre a tout juste… jusqu'à la question suivante.
:::

:::carte ref=K29/1 kp=PROB-302.C6:surajustement lire=def-surajust titre="Assez de coefficients"
Combien en faut-il pour ne plus se tromper du tout ?
:::

:::manipuler modele=fonction famille=trinome a=0.1 b=-0.8 c=3.6 x=0 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=9 nom_x="variables" nom_y="erreur" sans=formule,racines,delta,sommet ref=K18 kp=PROB-302.C6:surajustement titre="Ni trop, ni trop peu"
Ajoute les variables, une à une.
--- apres ---
Sur le passé, l'erreur descendrait jusqu'au bout. Sur l'avenir, elle remonte.
:::

:::recap refs=P4,K29/2 kp=PROB-302.C6:surajustement titre="Passé et avenir"
:::

## Jamais vu {#S6}

:::carte ref=K20 kp=PROB-302.C6:validation titre="Cinq blocs"
Chacun son tour de côté.
:::

:::carte ref=K19 kp=PROB-302.C6:validation titre="La note honnête"
Cinq erreurs, puis une comparaison.
:::

:::piege ref=K21 kp=PROB-302.C6:validation confiance=oui titre="Mélanger les jours"
Un réflexe courant, une ligne de code.
--- apres ---
Avec le temps, l'ordre est une information. La jeter, c'est tricher sans le vouloir.
:::

:::carte ref=K22/1 kp=PROB-302.C6:validation lire=def-glissant titre="Le test glissant"
On avance dans le temps, comme dans la vraie vie.
:::

:::classer ref=K25 kp=PROB-302.C6:validation titre="Trois blocs, trois métiers"
Apprendre, choisir, vérifier.
:::

:::recap refs=P5,K22/2 kp=PROB-302.C6:validation titre="Compter les tests"
:::

## Comme un quant {#S7}

:::predire ref=K23/1 kp=PROB-302.C6:surajustement titre="Vingt idées sans valeur"
Tu les essaies toutes, un dimanche.
--- apres ---
Presque deux chances sur trois de « trouver » quelque chose. Il faut donc compter ses essais, et les annoncer.
:::

:::carte ref=K26 kp=PROB-302.C6:surajustement titre="Du passé au réel"
Le chiffre du dossier, puis celui des trois années suivantes.
:::

:::carte ref=K24 kp=PROB-302.C6:validation titre="Le meilleur de quarante"
Tout semble fait dans les règles.
:::

:::carte ref=K08 kp=PROB-302.C6:influence titre="Le jour du krach"
Un seul point gâche les graphiques.
:::

:::carte ref=K27 kp=PROB-302.C6:criteres titre="Un million de lignes"
Qui choisira le plus court ?
:::

:::recap refs=K23/2,K29/3 kp=PROB-302.C6:surajustement titre="Le hasard, encore"
:::
