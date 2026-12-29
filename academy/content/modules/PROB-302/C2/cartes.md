## Mille mondes possibles {#S1}

:::mission ref=K01 kp=PROB-302.C2:biais retour=S7 titre="Mille mondes possibles"
Ta régression donne un nombre. Avec d'autres données, il aurait été différent.
--- apres ---
On ne voit qu'un seul monde. Mais quatre conditions suffisent pour savoir si la méthode vise juste, et de combien elle tremble.
:::

:::predire ref=K02 kp=PROB-302.C2:hypotheses titre="Le mètre trop court"
Dix mille mesures, très soignées.
--- apres ---
Il y a deux sortes d'erreurs : le hasard, que l'on réduit en répétant, et le **biais**, que l'on ne réduit pas.
:::

## Quatre conditions {#S2}

:::classer ref=K03 kp=PROB-302.C2:hypotheses figure=trois-nuages titre="Trois nuages, trois défauts"
Chaque point est un résidu.
:::

:::classer ref=K04 kp=PROB-302.C2:hypotheses titre="Les défauts de la finance"
Trois études que tu croiseras vraiment.
:::

:::carte ref=K31/1 kp=PROB-302.C2:hypotheses titre="Des calculs qui se chevauchent"
Un classique des graphiques de rendement.
:::

:::carte ref=K05 kp=PROB-302.C2:hypotheses lire=def-conditions titre="Un mot savant : exogène"
Qui a choisi la valeur de $x$, et pourquoi ?
:::

:::piege ref=K06 kp=PROB-302.C2:hypotheses confiance=oui titre="Mille fois plus de données"
Le patron paie. Le problème est-il réglé ?
--- apres ---
Les données massives rendent les erreurs types minuscules. Elles ne corrigent aucun biais.
:::

:::recap refs=P1,K31/2 kp=PROB-302.C2:hypotheses titre="Ce que deux calculs partagent"
:::

## Juste en moyenne {#S3}

:::carte ref=K09 kp=PROB-302.C2:biais titre="Quatre estimations"
La vérité est connue : c'est l'ordinateur qui l'a choisie.
:::

:::exemple ref=K10/1 kp=PROB-302.C2:biais pourquoi_apres=1 titre="Mesurer un biais"
Une montre affiche en moyenne 58 s pour une course de 60 s.
--- etape but="La règle" ---
Moyenne des mesures, moins la vraie valeur.
--- etape but="Le calcul" ---
$58 - 60 = -2$ s : elle donne trop peu.
:::

:::carte ref=K07 kp=PROB-302.C2:biais lire=prop-sansbiais titre="La preuve, en cinq lignes"
Une substitution, une simplification, une moyenne.
:::

:::carte ref=K08 kp=PROB-302.C2:biais titre="Où a-t-elle servi ?"
Une seule condition, dans toute la preuve.
:::

:::piege ref=K11 kp=PROB-302.C2:biais confiance=oui titre="Sans biais, donc juste ?"
Une phrase que l'on entend souvent en réunion.
--- apres ---
Un archer peut entourer le centre sans jamais le toucher.
:::

:::recap refs=P2,K10/2 kp=PROB-302.C2:biais titre="Centre et écart"
:::

## La marge {#S4}

:::predire ref=K12 kp=PROB-302.C2:variance titre="Où mesurer ?"
Six mesures, à placer où tu veux.
--- apres ---
C'est le principe du levier : loin du centre, chaque point tient mieux la droite.
:::

:::carte ref=K13/1 kp=PROB-302.C2:variance lire=prop-variance titre="Le bruit, divisé par l'écart"
Une fraction très parlante.
:::

:::estompe ref=K14 kp=PROB-302.C2:variance montrer=0 titre="Jusqu'à l'erreur type"
**L'idée** : l'écartement des $x$, la variance, puis la racine.
--- etape but="L'écartement" ---
Moyenne 4. $S = 9 + 1 + 1 + 9 = 20$.
--- etape but="La variance" ---
$4 \div 20 = 0{,}2$.
--- etape but="L'erreur type" ---
$\sqrt{0{,}2} \approx 0{,}447$.
:::

:::carte ref=K16 kp=PROB-302.C2:variance titre="Le prix de la précision"
Deux fois mieux. Combien de données en plus ?
:::

:::carte ref=K17 kp=PROB-302.C2:variance titre="Toutes les marges à la fois"
Une seule matrice les contient.
:::

:::recap refs=P3,K15/1 kp=PROB-302.C2:variance titre="Variance et racine"
:::

## Le bruit {#S5}

:::predire ref=K18 kp=PROB-302.C2:bruit titre="Mesurer l'invisible"
Il manque un nombre dans la formule.
--- apres ---
On remplace ce que l'on ne voit pas, l'erreur, par ce que l'on voit, le résidu.
:::

:::carte ref=K20 kp=PROB-302.C2:bruit lire=def-sigma titre="Un drôle de diviseur"
Pense à une droite qui passe par deux points.
:::

:::estompe ref=K28 kp=PROB-302.C2:bruit montrer=0 titre="Comme le logiciel"
**L'idée** : le bruit, puis la variance, puis la racine.
--- etape but="Le bruit" ---
$90 \div (12 - 2) = 9$.
--- etape but="La variance" ---
$9 \div 36 = 0{,}25$.
--- etape but="L'erreur type" ---
$\sqrt{0{,}25} = 0{,}5$.
:::

:::recap refs=P4,K19/1 kp=PROB-302.C2:bruit titre="Estimer le bruit"
:::

## Pourquoi ceux-là ? {#S6}

:::classer ref=K21 kp=PROB-302.C2:meilleur figure=trois-cibles titre="Trois tireurs"
Le centre du groupe, et sa taille.
:::

:::carte ref=K22 kp=PROB-302.C2:meilleur titre="La méthode paresseuse"
Relier le premier point au dernier.
:::

:::carte ref=K23 kp=PROB-302.C2:meilleur titre="Avec un point de plus"
Qui utilise le mieux les données ?
:::

:::carte ref=K24 kp=PROB-302.C2:meilleur lire=prop-gm titre="Le théorème"
Deux adjectifs, à ne pas oublier.
:::

:::recap refs=P5,K29/1 kp=PROB-302.C2:meilleur titre="Comparer deux estimateurs"
:::

## Comme un quant {#S7}

:::carte ref=K26 kp=PROB-302.C2:variance titre="Talent ou chance ?"
Combien de temps pour le savoir ?
:::

:::piege ref=K25 kp=PROB-302.C2:hypotheses confiance=oui titre="« Ce n'est pas une loi normale »"
L'objection préférée du fond de la salle.
--- apres ---
Quatre conditions, et la cloche n'en fait pas partie.
:::

:::carte ref=K27 kp=PROB-302.C2:variance titre="Deux jumeaux dans le modèle"
Deux indices boursiers presque identiques.
:::

:::carte ref=K30 kp=PROB-302.C2:meilleur titre="Un peu de biais ?"
Deux estimateurs, une seule partie.
:::

:::manipuler modele=fonction famille=trinome a=12 b=-18 c=9 x=1 x_min=0 x_max=1.25 x_pas=0.05 y_min=0 y_max=10 nom_x="c" nom_y="erreur quadratique" sans=formule,racines,delta,sommet ref=K32 kp=PROB-302.C2:meilleur titre="Rétrécir pour mieux viser"
Tu pars de $c = 1$ : l'estimation sans biais.
--- apres ---
Le sans-biais n'est pas le plus bas. C'est l'idée qui a donné le *ridge*.
:::

:::recap refs=K15/2,K13/2 kp=PROB-302.C2:variance titre="Deux marges"
:::
