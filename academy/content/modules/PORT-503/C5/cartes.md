## Style ou talent ? {#S1}

:::mission ref=K01 kp=PORT-503.C5:facteurs retour=S6 titre="Quatre points de mieux"
Pouvait-on faire pareil sans choisir ?
--- apres ---
Beaucoup d'avances viennent d'un **style** : petites sociétés, titres bon marché, titres qui montent. On le mesure, puis on regarde ce qui reste.
:::

:::predire ref=K02 kp=PORT-503.C5:facteurs titre="La moitié d'un facteur"
C'est le même calcul qu'avec un bêta.
--- apres ---
Contribution = exposition × rendement du facteur.
:::

## Des habitudes d'achat {#S2}

:::classer ref=K03 kp=PORT-503.C5:facteurs titre="Trois styles"
Grosseur, prix, ou passé du cours.
:::

:::carte ref=K04 kp=PORT-503.C5:facteurs lire=def-facteur titre="Acheter et vendre à la fois"
Que reste-t-il quand tout le marché monte ?
:::

:::piege ref=K05 kp=PORT-503.C5:facteurs confiance=oui titre="Une exposition négative"
Pense à l'inverse du facteur.
--- apres ---
Un nombre négatif est-il une erreur ? Non : le fonds penche de l'autre côté.
:::

:::carte ref=K06 kp=PORT-503.C5:facteurs titre="Ce que les facteurs expliquent"
Une contribution par facteur.
:::

:::recap refs=P1,K07/1 kp=PORT-503.C5:facteurs titre="Deux contributions"
:::

## Découper un rendement {#S3}

:::estompe ref=K08 kp=PORT-503.C5:decoupe montrer=0 figure=pile titre="Douze pour cent, en morceaux"
**L'idée** : retirer une couche après l'autre.
--- etape but="Le taux" ---
Ce que l'on gagne sans risque.
--- etape but="Les facteurs" ---
Deux contributions.
--- etape but="Le reste" ---
C'est l'alpha.
:::

:::manipuler ref=K12 kp=PORT-503.C5:decoupe modele=fonction famille=affine m=5 p=0 x=0 x_min=0 x_max=1 x_pas=0.1 niveau=3 y_min=0 y_max=5.5 nom_x="exposition" nom_y="points expliqués" sans=formule,racines masquer=antecedent titre="Tout expliquer"
Augmente l'exposition, cran par cran.
:::

:::piege ref=K10 kp=PORT-503.C5:decoupe confiance=oui titre="Trois points et demi envolés"
Le client les a-t-il touchés ?
--- apres ---
Un petit alpha veut-il dire un petit gain ? Non : le gain vient d'expositions que l'on peut acheter ailleurs.
:::

:::exemple ref=K29/1 kp=PORT-503.C5:decoupe pourquoi_apres=1 titre="Après les frais"
Gain au-dessus du taux : 7 points. Facteurs : 4,5. Frais : 1,8.
--- etape but="Alpha avant frais" ---
$7 - 4{,}5 = 2{,}5$.
--- etape but="Alpha après frais" ---
$2{,}5 - 1{,}8 = 0{,}7$.
--- etape but="La lecture" ---
Le gérant garde l'essentiel de ce qu'il crée.
:::

:::recap refs=P2,K09/1 kp=PORT-503.C5:decoupe titre="Deux alphas"
:::

## Un alpha solide ? {#S4}

:::predire ref=K13 kp=PORT-503.C5:preuve titre="2 %, plus ou moins 2 %"
De combien l'estimation peut-elle se tromper ?
--- apres ---
On compte l'alpha en erreurs types : c'est la **statistique t**. Autour de 2, on commence à y croire.
:::

:::estompe ref=K14 kp=PORT-503.C5:preuve montrer=0 titre="Un intervalle autour de l'alpha"
**L'idée** : deux erreurs types de chaque côté.
--- etape but="La statistique" ---
Un rapport.
--- etape but="La marge" ---
Le double de l'erreur type.
--- etape but="Le bas" ---
Est-il au-dessus de zéro ?
:::

:::piege ref=K16 kp=PORT-503.C5:preuve confiance=oui titre="Mille fonds sans talent"
Le hasard aussi produit de beaux chiffres.
--- apres ---
Un $t$ supérieur à 2 prouve-t-il un talent ? Pas quand on a choisi ce fonds parmi mille.
:::

:::carte ref=K18 kp=PORT-503.C5:preuve titre="Trouver une exposition"
Bougent-ils ensemble, et de combien ?
:::

:::recap refs=P3,K15/1 kp=PORT-503.C5:preuve titre="Deux statistiques"
:::

## Ce que la régression cache {#S5}

:::predire ref=K19 kp=PORT-503.C5:pieges titre="L'alpha qui fond"
Le fonds est le même, la liste a changé.
--- apres ---
Un facteur oublié se déguise en talent.
:::

:::piege ref=K22 kp=PORT-503.C5:pieges confiance=oui titre="Prudent, en moyenne"
Que vaut l'exposition les mauvais jours ?
--- apres ---
Une exposition moyenne de 0,3 protège-t-elle ? Pas si elle grimpe pendant les chutes.
:::

:::carte ref=K23 kp=PORT-503.C5:pieges titre="Une analyse, dans l'ordre"
Du choix des facteurs au verdict.
:::

:::carte ref=K20 kp=PORT-503.C5:pieges titre="95 % expliqués"
Que reste-t-il de personnel ?
:::

:::recap refs=P4,K24/1 kp=PORT-503.C5:pieges titre="Deux parts expliquées"
:::

## Comme en entretien {#S6}

:::classer ref=K25 kp=PORT-503.C5:pieges titre="Lire une régression"
Le nombre d'abord, son $t$ ensuite.
:::

:::estompe ref=K21 kp=PORT-503.C5:pieges montrer=0 titre="Un talent trop cher"
**L'idée** : le client compare deux solutions, frais compris.
--- etape but="Le fonds" ---
Alpha moins frais.
--- etape but="La copie" ---
Elle ne rapporte aucun alpha, et coûte un peu.
:::

:::carte ref=K28 kp=PORT-503.C5:pieges titre="Sept années calmes"
Quel jour manque dans ces données ?
:::

:::carte ref=K27 kp=PORT-503.C5:pieges titre="Le mauvais continent"
Le facteur décrit-il son terrain ?
:::

:::carte ref=K30 kp=PORT-503.C5:pieges titre="Quinze facteurs"
Compte les mois.
:::

:::recap refs=K17/1,K17/2 kp=PORT-503.C5:preuve titre="Plus de données"
:::
