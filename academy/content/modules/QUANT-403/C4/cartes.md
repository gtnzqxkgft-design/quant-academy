## Le prix de la hâte {#S1}

:::mission ref=K01 kp=QUANT-403.C4:prevoir retour=S6 titre="Huit pour cent, sans raison"
Qui a vendu, et pourquoi si vite ?
--- apres ---
Celui qui achète à un vendeur pressé est payé pour ce service : une petite partie de la chute est rendue. L'effet est **petit**, et les frais peuvent tout manger.
:::

:::predire ref=K02 kp=QUANT-403.C4:prevoir titre="Quatre-vingts pour cent"
L'écart, pas le prix.
--- apres ---
Écart de demain = part gardée × écart d'aujourd'hui, en moyenne.
:::

## Prévoir le retour {#S2}

:::estompe ref=K03 kp=QUANT-403.C4:prevoir montrer=0 titre="28, puis combien ?"
**L'idée** : l'écart rétrécit, la moyenne ne bouge pas.
--- etape but="L'écart" ---
Prix moins moyenne.
--- etape but="Demain" ---
Moyenne + moitié de l'écart.
--- etape but="Après-demain" ---
Encore la moitié.
:::

:::classer ref=K05 kp=QUANT-403.C4:prevoir figure=vitesses titre="Trois vitesses"
Laquelle revient le plus vite ?
:::

:::piege ref=K04 kp=QUANT-403.C4:prevoir confiance=oui titre="Calculé, donc certain ?"
Que représente 24 € ?
--- apres ---
Une prévision dit-elle ce qui va arriver ? Elle dit ce qui arrive **en moyenne**, sur beaucoup de jours semblables.
:::

:::carte ref=K06 kp=QUANT-403.C4:prevoir titre="Plusieurs jours, en Python"
L'écart passe d'un jour à l'autre.
:::

:::recap refs=P1,K07/1 kp=QUANT-403.C4:prevoir titre="Deux prix attendus"
:::

## La vitesse du retour {#S3}

:::predire ref=K08 kp=QUANT-403.C4:demivie titre="Dix pour cent par jour"
Attention au deuxième jour.
--- apres ---
La **demi-vie** : le temps pour fermer la moitié de l'écart.
:::

:::estompe ref=K09 kp=QUANT-403.C4:demivie montrer=0 titre="Cent, puis…"
**L'idée** : 80 % de ce qui reste, à chaque fois.
--- etape but="Un jour" ---
80 % de 100.
--- etape but="Deux jours" ---
80 % du résultat.
--- etape but="Trois jours" ---
Encore une fois.
:::

:::manipuler ref=K11 kp=QUANT-403.C4:demivie modele=fonction famille=exponentielle u0=10 taux=-0.2 x=0 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=11 niveau=5 nom_x="jours" nom_y="écart" unite_y=€ sans=formule masquer=antecedent lettre=t titre="Passe sous la moitié"
Avance jour par jour.
:::

:::carte ref=K13 kp=QUANT-403.C4:demivie titre="La demi-vie, en Python"
Deux logarithmes, une division.
:::

:::exemple ref=K10/2 kp=QUANT-403.C4:demivie pourquoi_apres=1 titre="Avec la calculatrice"
Un écart garde 97 % de sa taille chaque jour.
--- etape but="Le premier logarithme" ---
$\ln 0{,}5 \approx -0{,}693$.
--- etape but="Le second" ---
$\ln 0{,}97 \approx -0{,}0305$.
--- etape but="La division" ---
$0{,}693 \div 0{,}0305 \approx 22{,}7$ jours : un mois de bourse.
:::

:::recap refs=P2,K12/2 kp=QUANT-403.C4:demivie titre="Plusieurs demi-vies"
:::

## Entrer et sortir {#S4}

:::predire ref=K15 kp=QUANT-403.C4:regle titre="Souvent, ou rarement ?"
Compte ce qui reste après les frais.
--- apres ---
Le seuil d'entrée se choisit d'abord avec les **frais**.
:::

:::estompe ref=K16 kp=QUANT-403.C4:regle montrer=0 titre="Une demi-vie, puis dehors"
**L'idée** : une moitié d'écart, moins les frais.
--- etape but="Avant frais" ---
La moitié.
--- etape but="Net" ---
Retire l'aller-retour.
--- etape but="Par jour" ---
Divise par l'attente.
:::

:::manipuler ref=K17 kp=QUANT-403.C4:regle modele=fonction famille=affine m=0.6 p=-0.9 x=0 x_min=0 x_max=4 x_pas=0.25 y_min=-1 y_max=2 nom_x="écart (€)" nom_y="gain net (€)" sans=formule masquer=racines titre="Le plus petit écart utile"
Agrandis l'écart, cran par cran.
:::

:::carte ref=K19 kp=QUANT-403.C4:regle titre="Tenir jusqu'à zéro"
Entrer et sortir n'ont pas le même seuil.
:::

:::piege ref=K20 kp=QUANT-403.C4:regle confiance=oui titre="Encore plus fort !"
Pourquoi le prix s'éloigne-t-il ?
--- apres ---
Un écart qui grandit est-il une occasion plus belle ? Parfois. Parfois, c'est le modèle qui vient de casser.
:::

:::recap refs=P3,K18/2 kp=QUANT-403.C4:regle titre="Deux gains nets"
:::

## Vrai retour, ou hasard ? {#S5}

:::predire ref=K22 kp=QUANT-403.C4:preuve titre="Soixante jours de hasard"
Aucun retour n'existe. Le mesures-tu quand même ?
--- apres ---
Sur peu de jours, le hasard **ressemble** à un retour rapide.
:::

:::estompe ref=K24 kp=QUANT-403.C4:preuve montrer=0 titre="Loin de 1, ou pas ?"
**L'idée** : comparer à 1, le nombre du hasard.
--- etape but="La mesure" ---
Covariance ÷ variance.
--- etape but="La distance" ---
En erreurs types, jusqu'à 1.
--- etape but="Le verdict" ---
Un seuil plus exigeant que d'habitude.
:::

:::classer ref=K23 kp=QUANT-403.C4:preuve titre="Une semaine, un an, cinq ans"
Tout dépend de la durée.
:::

:::piege ref=K26 kp=QUANT-403.C4:preuve confiance=oui titre="Un retour sans faute"
À quel prix peux-tu vraiment acheter ?
--- apres ---
Un prix qui oscille est-il un prix qui revient ? Ici, seul le côté de l'échange change.
:::

:::recap refs=P4,K25/1 kp=QUANT-403.C4:preuve titre="Deux mesures"
:::

## Comme en entretien {#S6}

:::carte ref=K21 kp=QUANT-403.C4:regle lire=def-demivie titre="Écrire la règle d'avance"
Trois sorties possibles.
:::

:::piege ref=K14 kp=QUANT-403.C4:demivie confiance=oui titre="Cinq jours sur soixante"
Combien l'écart se ferme-t-il en une semaine ?
--- apres ---
Un signal vrai suffit-il ? Non : il faut rester assez longtemps pour le voir payer.
:::

:::carte ref=K27 kp=QUANT-403.C4:preuve titre="Un refus, moins 40 %"
Pourquoi le prix a-t-il chuté ?
:::

:::carte ref=K28 kp=QUANT-403.C4:preuve titre="Onze sur deux cents"
Combien en attendais-tu par hasard ?
:::

:::carte ref=K29 kp=QUANT-403.C4:regle titre="Deux signaux, deux durées"
L'un choisit l'action. Et l'autre ?
:::

:::recap refs=K30/1,K30/2 kp=QUANT-403.C4:prevoir titre="Ce qui reste demain"
:::
