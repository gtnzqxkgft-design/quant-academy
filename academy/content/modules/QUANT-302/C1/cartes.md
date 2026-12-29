## Demain matin, en un coup d'œil {#S1}

:::mission ref=K01 kp=QUANT-302.C1:delta retour=S6 titre="Tout bouge en même temps"
Le cours, la volatilité, la date : trois raisons de changer de prix.
--- apres ---
Ces nombres s'appellent les **grecques** : une dérivée du prix pour chaque grandeur qui bouge.
:::

:::predire ref=K02 kp=QUANT-302.C1:delta titre="Deux euros de plus"
Tu connais l'effet d'un euro.
--- apres ---
Ce 0,60 est le **delta** : la pente du prix, quand le cours bouge.
:::

## Le delta : suivre le cours {#S2}

:::exemple ref=K03/1 kp=QUANT-302.C1:delta pourquoi_apres=1 titre="Une baisse de 3 €"
Un call vaut 15 €, son delta 0,5.
--- etape but="Ce que perd le call" ---
$0{,}5 \times 3 = 1{,}5$ €.
--- etape but="Le nouveau prix" ---
$15 - 1{,}5 = 13{,}5$ €.
:::

:::predire ref=K04 kp=QUANT-302.C1:delta titre="Et le put ?"
La parité suffit, sans aucune formule.
--- apres ---
Delta du put = delta du call − 1. Il reste entre −1 et 0.
:::

:::carte ref=K05/1 kp=QUANT-302.C1:delta lire=prop-delta titre="Lu dans la formule"
Le delta du call, tu l'as déjà calculé : c'est $N(d_1)$.
:::

:::piege ref=K06 kp=QUANT-302.C1:delta confiance=oui titre="Un exercice presque sûr"
Un call dont le cours est loin au-dessus du prix d'exercice.
--- apres ---
Le delta d'un call va de 0 à 1 : près de 0 loin en dessous du prix d'exercice, près de 1 loin au-dessus.
:::

:::recap refs=P1,K07/1 kp=QUANT-302.C1:delta titre="Du delta aux euros"
:::

## Le gamma : la courbure {#S3}

:::predire ref=K09 kp=QUANT-302.C1:gamma figure=courbe titre="La droite et la courbe"
Le delta suppose que la pente ne change pas.
--- apres ---
La droite se trompe toujours du même côté : trop bas.
:::

:::manipuler ref=K10 kp=QUANT-302.C1:gamma modele=fonction famille=trinome a=0.02 b=0.5 c=10 x=0 x_min=-10 x_max=10 x_pas=2 y_min=0 y_max=20 compare=affine compare_m=0.5 compare_p=10 nom_a="prix" nom_b="delta seul" sans=formule,racines,delta,sommet nom_x="variation du cours" nom_y="prix du call" unite_x=€ unite_y=€ titre="De combien se trompe-t-on ?"
Essaie aussi une baisse de 10 €.
--- apres ---
Deux fois plus loin, quatre fois plus d'écart. C'est l'effet de la courbure.
:::

:::estompe ref=K11 kp=QUANT-302.C1:gamma montrer=0 titre="La droite, puis la courbure"
**L'idée** : partir de la droite, puis corriger.
--- etape but="Suivre la droite" ---
Delta, fois la variation du cours.
--- etape but="Ajouter la courbure" ---
Moitié du gamma, fois la variation au carré.
--- etape but="Le nouveau prix" ---
Prix de départ, droite, courbure.
:::

:::carte ref=K12/1 kp=QUANT-302.C1:gamma lire=def-gamma titre="Le delta bouge aussi"
Le gamma dit de combien, pour 1 €.
:::

:::predire ref=K13 kp=QUANT-302.C1:gamma figure=cloches titre="Deux échéances, deux cloches"
Le même prix d'exercice, une durée différente.
--- apres ---
Près de l'échéance, le gamma se concentre autour du prix d'exercice.
:::

:::piege ref=K14 kp=QUANT-302.C1:gamma confiance=oui titre="La courbure du put"
Son delta est négatif. Et son gamma ?
--- apres ---
Call et put de mêmes caractéristiques ont le même gamma. C'est vrai aussi pour le vega.
:::

:::recap refs=P2,K15/1 kp=QUANT-302.C1:gamma titre="Gagner avec la courbure"
:::

## Le temps et la volatilité {#S4}

:::predire ref=K16 kp=QUANT-302.C1:temps titre="Un mois de calme plat"
Le cours reste collé au prix d'exercice.
--- apres ---
Le temps use l'option. C'est le **thêta**, en euros par jour, négatif pour qui la détient.
:::

:::classer ref=K18 kp=QUANT-302.C1:temps titre="Trois nouvelles, trois grecques"
Le **vega** mesure l'effet de la volatilité.
:::

:::carte ref=K17/1 kp=QUANT-302.C1:temps lire=def-temps titre="Le temps contre la volatilité"
L'un use le prix, l'autre le soutient.
:::

:::piege ref=K19 kp=QUANT-302.C1:temps confiance=oui titre="Un vega de 37,5"
La formule compte la volatilité en nombre, pas en points.
--- apres ---
La formule donne l'effet d'une volatilité qui prendrait **100 points**. Pour un point, divise par 100.
:::

:::estompe ref=K20 kp=QUANT-302.C1:temps montrer=0 titre="Ton call, lundi matin"
**L'idée** : un effet à la fois, puis on additionne.
--- etape but="Le temps" ---
Le thêta, fois le nombre de jours.
--- etape but="La volatilité" ---
Le vega, fois le nombre de points.
--- etape but="Le nouveau prix" ---
Prix de départ, plus les trois effets, celui du cours compris.
:::

:::recap refs=P3,K21/1 kp=QUANT-302.C1:temps titre="Vega, et rho pour le taux"
:::

## Mesurer sans formule {#S5}

:::predire ref=K23 kp=QUANT-302.C1:calcul titre="Seulement un programme"
Tu lui donnes un cours, il rend un prix.
--- apres ---
Deux prix suffisent : un peu au-dessus, un peu en dessous.
:::

:::carte ref=K24/1 kp=QUANT-302.C1:calcul lire=prop-differences titre="Une pente entre deux prix"
Le cours est au milieu des deux.
:::

:::carte ref=K26/1 kp=QUANT-302.C1:calcul titre="Le gamma, avec trois prix"
La pente de la pente.
:::

:::piege ref=K25 kp=QUANT-302.C1:calcul confiance=oui titre="Plus petit, plus précis ?"
Un écart de cours presque nul.
--- apres ---
Trop grand, l'écart déforme. Trop petit, l'arrondi domine. En pratique, on prend souvent 1 % du cours.
:::

:::recap refs=P4,K27/1 kp=QUANT-302.C1:calcul titre="La même idée pour tout"
:::

## Comme en entretien {#S6}

:::carte ref=K08 kp=QUANT-302.C1:delta titre="La question classique"
Une bonne réponse tient en deux phrases.
:::

:::carte ref=K22 kp=QUANT-302.C1:temps titre="500 € par jour"
Un revenu sans risque ?
:::

:::carte ref=K29 kp=QUANT-302.C1:calcul titre="Le programme se trompe"
Quatre nombres, un seul est impossible.
:::

:::carte ref=K28 kp=QUANT-302.C1:gamma titre="Du côté du vendeur"
Il doit au détenteur la vraie valeur de l'option.
:::

:::recap refs=K30/1,K31 kp=QUANT-302.C1:gamma titre="Avant de se couvrir"
:::
