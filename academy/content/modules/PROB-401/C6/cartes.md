## Huit mois de calme {#S1}

:::mission ref=K01 kp=PROB-401.C6:attente retour=S7 figure=escalier titre="Le prochain défaut"
Le compteur monte d'une marche à chaque défaut.
--- apres ---
Quand les événements sont indépendants, l'attente n'a pas de mémoire. C'est le modèle des défauts, des sinistres, des pannes et des krachs.
:::

:::predire ref=K02 kp=PROB-401.C6:compter titre="Qui arrive au hasard ?"
Cherche des arrivées une par une, sans lien.
--- apres ---
Les événements en groupe ou à heure fixe demandent un autre modèle.
:::

## Compter {#S2}

:::carte ref=K03/1 kp=PROB-401.C6:compter lire=def-poisson titre="Un rythme"
Le **rythme** se note $\lambda$.
:::

:::exemple ref=K04/1 kp=PROB-401.C6:compter pourquoi_apres=1 titre="Ne rien voir"
2 pannes par an, en moyenne. On regarde un an.
--- etape but="Le nombre moyen" ---
$2 \times 1 = 2$.
--- etape but="Aucune panne" ---
$e^{-2} \approx 0{,}135$.
--- etape but="La lecture" ---
Environ une année sur sept se passe sans panne.
:::

:::estompe ref=K05 kp=PROB-401.C6:compter montrer=0 titre="Zéro, un, ou plus"
**L'idée** : calculer les petits cas, puis retirer.
--- etape but="Zéro" ---
$e^{-2} \approx 0{,}135$.
--- etape but="Un" ---
$2 \times 0{,}135 = 0{,}27$.
--- etape but="Deux ou plus" ---
$1 - 0{,}405 = 0{,}595$.
:::

:::carte ref=K06/1 kp=PROB-401.C6:compter titre="Exactement deux"
Le même calcul, avec un autre nombre moyen.
:::

:::carte ref=K07/1 kp=PROB-401.C6:compter lire=prop-loi titre="Plus ou moins combien ?"
Un seul nombre donne la moyenne et la variance.
:::

:::piege ref=K08 kp=PROB-401.C6:compter confiance=oui titre="Une variance étrange"
Compare les deux nombres.
--- apres ---
Moyenne et variance très différentes : le modèle de Poisson est à rejeter.
:::

:::recap refs=P1,K07/2 kp=PROB-401.C6:compter titre="Compter"
:::

## Attendre {#S3}

:::carte ref=K09/1 kp=PROB-401.C6:attente titre="Entre deux événements"
Le rythme, vu de l'autre côté.
:::

:::manipuler modele=fonction famille=exponentielle u0=100 taux=-0.5 x=0 x_min=0 x_max=6 x_pas=1 y_min=0 y_max=112 niveau=12.5 masquer=antecedent sans=formule ref=K10 kp=PROB-401.C6:attente nom_x="heures" nom_y="personne encore (%)" titre="Toujours personne"
Avance d'une heure à la fois.
--- apres ---
Chaque heure retire la même **part**, quel que soit le temps déjà attendu. Voilà l'absence de mémoire.
:::

:::carte ref=K11/1 kp=PROB-401.C6:attente lire=prop-exp titre="Attendre plus longtemps"
« Attendre plus de $t$ » et « aucun événement avant $t$ » disent la même chose.
:::

:::piege ref=K12 kp=PROB-401.C6:attente confiance=oui titre="Un appareil sans mémoire"
Lis bien les deux mots en gras.
--- apres ---
Avant d'utiliser ce modèle, demande-toi si le passé compte vraiment pour rien.
:::

:::estompe ref=K13 kp=PROB-401.C6:attente montrer=0 titre="Les quatre prochains mois"
**L'idée** : on repart d'aujourd'hui, comme si de rien n'était.
--- etape but="Le nombre moyen" ---
$3 \times \frac{4}{12} = 1$.
--- etape but="Aucun défaut" ---
$e^{-1} \approx 0{,}37$.
--- etape but="Au moins un" ---
$1 - 0{,}37 = 0{,}63$.
:::

:::classer ref=K18 kp=PROB-401.C6:attente titre="Trois questions, trois lois"
Regarde ce que l'on mesure.
:::

:::recap refs=P2,K11/2 kp=PROB-401.C6:attente titre="Attendre"
:::

## Réunir et trier {#S4}

:::carte ref=K15/1 kp=PROB-401.C6:melange lire=prop-flux titre="Deux flux en un"
Achats et ventes arrivent sans lien.
:::

:::carte ref=K16/1 kp=PROB-401.C6:melange titre="Garder les bons"
Chaque message passe un tri au hasard.
:::

:::estompe ref=K17 kp=PROB-401.C6:melange montrer=0 titre="Un carnet d'ordres"
**L'idée** : réunir, puis partager.
--- etape but="Le total" ---
$6 + 4 = 10$.
--- etape but="L'attente" ---
$60 \div 10 = 6$ secondes.
--- etape but="Une vente ?" ---
$4 \div 10 = 0{,}4$.
:::

:::recap refs=P3,K16/2 kp=PROB-401.C6:melange titre="Flux"
:::

## Additionner des montants {#S5}

:::carte ref=K19/1 kp=PROB-401.C6:compose titre="Le coût moyen"
Chaque événement a maintenant un prix.
:::

:::predire ref=K22 kp=PROB-401.C6:compose titre="Cent petits, ou un gros ?"
Même moyenne. Et le pire des cas ?
--- apres ---
Un risque rare et énorme se cache derrière une moyenne tranquille.
:::

:::estompe ref=K20 kp=PROB-401.C6:compose montrer=0 titre="Combien, et de quelle taille"
**L'idée** : la moyenne des carrés, pas le carré de la moyenne.
--- etape but="La moyenne" ---
$5 \times 3 = 15$.
--- etape but="Les carrés" ---
$\frac{4 + 16}{2} = 10$.
--- etape but="La variance" ---
$5 \times 10 = 50$.
:::

:::carte ref=K21/1 kp=PROB-401.C6:compose lire=prop-compose titre="La formule générale"
Deux sources de hasard dans une seule formule.
:::

:::recap refs=P4,K19/2 kp=PROB-401.C6:compose titre="Coût total"
:::

## Des sauts dans un cours {#S6}

:::carte ref=K24/1 kp=PROB-401.C6:sauts lire=prop-comp titre="Un compteur équitable"
Un compteur ne descend jamais. Comment le rendre équitable ?
:::

:::carte ref=K25/1 kp=PROB-401.C6:sauts titre="Le prix d'une chute"
On ajoute des chutes brutales à un cours continu.
:::

:::carte ref=K26 kp=PROB-401.C6:compter titre="Compter, en Python"
Des attentes au hasard, puis un compte.
:::

:::recap refs=P5,K24/2 kp=PROB-401.C6:sauts titre="Sauts et dérive"
:::

## Comme un quant {#S7}

:::carte ref=K27 kp=PROB-401.C6:compose titre="Le capital d'un assureur"
Une simulation en quatre gestes.
:::

:::piege ref=K28 kp=PROB-401.C6:attente confiance=oui titre="La question des bus"
Un classique. Ne réponds pas trop vite.
--- apres ---
La réponse 5 minutes est juste pour des bus réguliers. Sans mémoire, c'est 10.
:::

:::carte ref=K29/1 kp=PROB-401.C6:attente titre="La suite de la question"
Tu attends 10 minutes. Et combien de temps depuis le dernier bus ?
:::

:::carte ref=K23/1 kp=PROB-401.C6:compose titre="Le risque d'une année"
Des sinistres tous de la même taille.
:::

:::predire ref=K30 kp=PROB-401.C6:sauts titre="Sans lien, vraiment ?"
Pense à une mauvaise année pour tout le pays.
--- apres ---
On corrige en laissant le rythme varier lui-même au hasard. Tu as maintenant les outils pour l'écrire.
:::

:::recap refs=K23/2,K29/2 kp=PROB-401.C6:compose titre="Risque et attente"
:::
