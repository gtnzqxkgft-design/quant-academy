## Doubler jusqu'à gagner {#S1}

:::mission ref=K01 kp=PROB-401.C1:theoreme retour=S7 figure=mises titre="La méthode infaillible"
Les mises grandissent vite. L'argent, lui, a une fin.
--- apres ---
Dans un jeu équitable, aucune façon de miser ou de s'arrêter ne change la moyenne. Ce chapitre montre pourquoi, et quand cela cesse d'être vrai.
:::

:::predire ref=K02 kp=PROB-401.C1:martingale titre="Six points d'avance"
Rien à calculer pour l'instant.
--- apres ---
On garde ce que l'on a, et l'avenir ajoute zéro en moyenne. C'est l'idée d'une martingale.
:::

## Ce que l'on sait {#S2}

:::exemple ref=K03/1 kp=PROB-401.C1:info pourquoi_apres=1 titre="Une moyenne qui se met à jour"
Deux dés. Le premier vient de donner 5.
--- etape but="Avant de regarder" ---
$3{,}5 + 3{,}5 = 7$.
--- etape but="Après le premier dé" ---
Le 5 est certain. Il reste un dé, qui vaut 3,5 en moyenne.
--- etape but="La nouvelle moyenne" ---
$5 + 3{,}5 = 8{,}5$.
:::

:::classer ref=K04 kp=PROB-401.C1:info titre="Connu, ou pas encore ?"
Demande-toi quel est le dernier jour utile.
:::

:::carte ref=K05 kp=PROB-401.C1:info lire=def-filtration titre="L'information du jour"
Chaque soir, on range un cours de plus.
:::

:::carte ref=K06/1 kp=PROB-401.C1:info titre="La moyenne d'une moyenne"
Ana corrigera son annonce. Dans quel sens ?
:::

:::recap refs=P1,K03/2 kp=PROB-401.C1:info titre="Mettre à jour"
:::

## Un jeu équitable {#S3}

:::carte ref=K07/1 kp=PROB-401.C1:martingale titre="Demain, en moyenne"
Compare le résultat à tes 50 € d'aujourd'hui.
:::

:::carte ref=K09 kp=PROB-401.C1:martingale lire=def-martingale titre="Le sens du mot"
Une phrase, et chaque mot compte.
:::

:::classer ref=K08 kp=PROB-401.C1:martingale titre="Juste, pour toi, ou contre toi"
Calcule le gain moyen d'une partie.
:::

:::carte ref=K10/1 kp=PROB-401.C1:martingale titre="Plus loin que demain"
Un jour après l'autre, la même règle.
:::

:::piege ref=K11 kp=PROB-401.C1:martingale confiance=oui titre="Une moyenne constante"
Écris les premières valeurs avant de répondre.
--- apres ---
Une moyenne vue de loin ne suffit pas. On regarde la moyenne vue d'aujourd'hui.
:::

:::predire ref=K22 kp=PROB-401.C1:martingale titre="Équitable et agité"
Pense à deux jeux : gagner ou perdre 1, gagner ou perdre 50.
--- apres ---
Équitable ne veut pas dire tranquille. La moyenne et le risque sont deux mesures séparées.
:::

:::recap refs=P2,K07/2 kp=PROB-401.C1:martingale titre="Jeu équitable ?"
:::

## Rendre un jeu équitable {#S4}

:::exemple ref=K12/1 kp=PROB-401.C1:fabriquer pourquoi_apres=1 titre="Mesurer la pente"
Une marche fait +1 avec une probabilité de 0,9, et −1 sinon.
--- etape but="Les pas vers le haut" ---
Ils apportent $0{,}9 \times 1 = 0{,}9$.
--- etape but="Les pas vers le bas" ---
Ils retirent $0{,}1 \times 1 = 0{,}1$.
--- etape but="La pente" ---
$0{,}9 - 0{,}1 = 0{,}8$ par pas.
:::

:::estompe ref=K13 kp=PROB-401.C1:fabriquer montrer=0 titre="Retirer la pente"
**L'idée** : on enlève ce qui était prévisible, il reste un jeu équitable.
--- etape but="La valeur au pas 5" ---
$3 - 0{,}4 \times 5 = 1$.
--- etape but="La marche au pas 6" ---
$3 + 0{,}4 = 3{,}4$ en moyenne.
--- etape but="La valeur au pas 6" ---
$3{,}4 - 0{,}4 \times 6 = 1$.
:::

:::carte ref=K14/1 kp=PROB-401.C1:fabriquer titre="Et le carré ?"
La pièce est équitable. Son carré l'est-il ?
:::

:::carte ref=K15 kp=PROB-401.C1:fabriquer titre="Corriger le carré"
La même idée : retirer ce qui était prévisible.
:::

:::carte ref=K16/1 kp=PROB-401.C1:fabriquer titre="Quand on multiplie"
Un prix se multiplie plus souvent qu'il ne s'additionne.
:::

:::recap refs=P3,K14/2 kp=PROB-401.C1:fabriquer titre="Pente et carré"
:::

## Décider quand s'arrêter {#S5}

:::classer ref=K18 kp=PROB-401.C1:arret titre="En direct, ou après coup ?"
Imagine-toi devant l'écran, ce jour-là.
:::

:::carte ref=K19 kp=PROB-401.C1:arret lire=def-arret titre="Temps d'arrêt"
Une seule question, posée chaque jour.
:::

:::carte ref=K20/1 kp=PROB-401.C1:arret titre="Suivre la règle"
On vend une fois, puis on ne regarde plus.
:::

:::piege ref=K21 kp=PROB-401.C1:arret confiance=oui titre="Une règle trop belle"
C'est l'erreur la plus fréquente quand on teste une stratégie.
--- apres ---
Pour chaque décision, demande : « le savait-on ce jour-là ? »
:::

:::recap refs=P4,K20/2 kp=PROB-401.C1:arret titre="Le premier passage"
:::

## On ne bat pas un jeu équitable {#S6}

:::estompe ref=K23 kp=PROB-401.C1:theoreme montrer=0 titre="Dix euros, ou rien"
**L'idée** : la moyenne à la fin est celle du début.
--- etape but="La moyenne finale" ---
On part de 3, on finit à 3 en moyenne.
--- etape but="Réussir" ---
$10\,p = 3$, donc $p = 0{,}3$.
--- etape but="Être ruiné" ---
$1 - 0{,}3 = 0{,}7$.
:::

:::carte ref=K24/1 kp=PROB-401.C1:theoreme lire=prop-arret titre="Le théorème d'arrêt"
Deux nombres suffisent.
:::

:::manipuler modele=fonction famille=exponentielle u0=10 taux=1 x=0 x_min=0 x_max=6 x_pas=1 y_min=0 y_max=680 niveau=320 masquer=antecedent sans=formule ref=K27 kp=PROB-401.C1:theoreme nom_x="pertes de suite" nom_y="mise" unite_y="€" titre="La mise qui double"
Ajoute une perte à la fois.
--- apres ---
Une perte de plus, et il faudrait 640 €. Tout cela pour un gain de 10 €.
:::

:::carte ref=K28/1 kp=PROB-401.C1:theoreme titre="Le mauvais soir"
Perdre plusieurs fois de suite, est-ce si rare ?
:::

:::estompe ref=K29 kp=PROB-401.C1:theoreme montrer=0 titre="Le compte exact"
**L'idée** : peser les petits gains fréquents et la grosse perte rare.
--- etape but="Gagner" ---
$1 - \frac{1}{16} = 0{,}9375$.
--- etape but="La grosse perte" ---
$10 + 20 + 40 + 80 = 150$.
--- etape but="La moyenne" ---
$9{,}375 - 9{,}375 = 0$.
:::

:::piege ref=K30 kp=PROB-401.C1:theoreme confiance=oui titre="Attendre d'être gagnant"
Le raisonnement a l'air solide.
--- apres ---
Avec un temps limité ou un argent limité, la moyenne redevient nulle. Dans la vie, l'un des deux l'est.
:::

:::recap refs=P5,K24/2 kp=PROB-401.C1:theoreme titre="Atteindre l'objectif"
:::

## Comme un quant {#S7}

:::carte ref=K25/1 kp=PROB-401.C1:theoreme titre="Vendre à deux limites"
Une limite proche en haut, une autre en bas.
:::

:::carte ref=K17/1 kp=PROB-401.C1:fabriquer titre="La probabilité qui équilibre"
On ne cherche pas la vraie chance de hausse, mais celle qui rend le jeu juste.
:::

:::carte ref=K32/1 kp=PROB-401.C1:theoreme titre="Un jeu qui penche"
Cette fois, chaque mise perd un peu.
:::

:::carte ref=K26/1 kp=PROB-401.C1:theoreme titre="Le prix d'une série noire"
Refais le compte de la première page.
:::

:::predire ref=K31 kp=PROB-401.C1:theoreme titre="La question de l'entretien"
Pense à la pièce qui ne se souvient de rien.
--- apres ---
Pour gagner en moyenne, il faut que le cours **ne soit pas** une martingale, et l'avoir vu avant les autres.
:::

:::recap refs=K25/2,K17/2 kp=PROB-401.C1:theoreme titre="Limites et équilibre"
:::
