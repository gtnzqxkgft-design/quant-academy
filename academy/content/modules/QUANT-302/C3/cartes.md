## Parier sans choisir le sens {#S1}

:::mission ref=K01 kp=QUANT-302.C3:bilan retour=S6 titre="Ni hausse, ni baisse"
Une option achetée, un delta annulé. Il reste deux forces.
--- apres ---
La courbure, le gamma, te paie à chaque mouvement. Le temps, le thêta, te coûte chaque jour.
:::

:::predire ref=K02 kp=QUANT-302.C3:bilan titre="Une chute de 5 €"
Ton delta est nul. Reste la courbure.
--- apres ---
$+5$ ou $-5$ : même gain. Un carré ne connaît pas le sens.
:::

## Gamma contre thêta {#S2}

:::exemple ref=K03/1 kp=QUANT-302.C3:bilan pourquoi_apres=1 titre="Le bilan d'un jour"
Gamma 0,06, usure de 0,1 € par jour. L'action bouge de 3 €.
--- etape but="La courbure" ---
$\frac{1}{2} \times 0{,}06 \times 9 = 0{,}27$ €.
--- etape but="Moins l'usure" ---
$0{,}27 - 0{,}1 = 0{,}17$ €.
:::

:::piege ref=K04 kp=QUANT-302.C3:bilan confiance=oui titre="Le meilleur jour"
Tu détiens un call. Méfie-toi de ton instinct.
--- apres ---
Une fois couvert, un call aime les chutes autant que les hausses.
:::

:::carte ref=K05/1 kp=QUANT-302.C3:bilan lire=prop-bilan titre="Pour toute une position"
Un call, puis tous les autres.
:::

:::recap refs=P1,K06/1 kp=QUANT-302.C3:bilan titre="Des deux côtés"
:::

## Le mouvement qui équilibre {#S3}

:::manipuler ref=K07 kp=QUANT-302.C3:seuil modele=fonction famille=trinome a=0.02 b=0 c=-0.32 x=0 x_min=-8 x_max=8 x_pas=1 y_min=-0.4 y_max=1 nom_x="variation du cours" nom_y="résultat du jour" unite_x=€ unite_y=€ sans=formule,delta,sommet masquer=racines titre="La zone de perte"
Au centre, tu paies une journée pour rien.
--- apres ---
Entre $-4$ et $+4$ €, tu perds. Au-delà, des deux côtés, tu gagnes.
:::

:::predire ref=K08 kp=QUANT-302.C3:seuil titre="Exactement le seuil"
Ni plus, ni moins.
--- apres ---
Ce mouvement est déjà dans le prix : tu l'as payé avec la prime.
:::

:::estompe ref=K09 kp=QUANT-302.C3:seuil montrer=0 titre="Trouver le seuil"
**L'idée** : la courbure doit payer l'usure.
--- etape but="Le montant à payer" ---
L'usure d'un jour.
--- etape but="Le carré du mouvement" ---
Divise par la moitié du gamma.
--- etape but="Le mouvement" ---
Prends la racine.
:::

:::carte ref=K10/1 kp=QUANT-302.C3:seuil lire=prop-seize titre="La règle du 16"
D'une volatilité annuelle à un mouvement quotidien.
:::

:::piege ref=K11 kp=QUANT-302.C3:seuil confiance=oui titre="2 % par jour"
Une action très agitée. Une option très chère.
--- apres ---
Une action agitée n'enrichit pas l'acheteur d'option. Il faut qu'elle le soit **plus que prévu**.
:::

:::recap refs=P2,K12/1 kp=QUANT-302.C3:seuil titre="En pour cent, puis en euros"
:::

## Réalisée contre implicite {#S4}

:::predire ref=K13 kp=QUANT-302.C3:volatilite titre="Vendu à 20, vécu à 30"
Deux personnes couvertes, un seul contrat.
--- apres ---
L'**implicite** est le mouvement payé. La **réalisée**, le mouvement reçu. L'acheteur gagne la différence.
:::

:::carte ref=K14/1 kp=QUANT-302.C3:volatilite lire=prop-volatilites titre="La formule du pari"
Un écart entre deux carrés.
:::

:::estompe ref=K15 kp=QUANT-302.C3:volatilite montrer=0 titre="Trois mois plus tard"
**L'idée** : trois facteurs à multiplier.
--- etape but="L'effet de la courbure" ---
Moitié du gamma, fois le cours au carré.
--- etape but="L'écart des volatilités" ---
Un carré moins un autre.
--- etape but="Le résultat" ---
Les deux, fois la durée en années.
:::

:::piege ref=K16 kp=QUANT-302.C3:volatilite confiance=oui titre="Sûr de la hausse"
Deux décisions prises en même temps.
--- apres ---
Couvert, tu ne paries plus sur la direction. Tu paries sur l'agitation.
:::

:::recap refs=P3,K17/1 kp=QUANT-302.C3:volatilite titre="Du côté du vendeur"
:::

## Additionner les jours {#S5}

:::predire ref=K18 kp=QUANT-302.C3:cumul figure=chemins titre="Deux chemins agités"
L'un reste près de la ligne, l'autre est loin au-dessus.
--- apres ---
Loin du prix d'exercice, il n'y a presque plus de courbure à exploiter.
:::

:::carte ref=K19/1 kp=QUANT-302.C3:cumul lire=prop-cumul titre="Trois soirs de suite"
Tu te couvres de nouveau chaque soir.
:::

:::predire ref=K20 kp=QUANT-302.C3:cumul titre="Un seul grand jour"
Vingt jours calmes, un jour de tempête.
--- apres ---
Quelques journées font presque tout le résultat. En attendant, il faut payer l'usure.
:::

:::classer ref=K21 kp=QUANT-302.C3:cumul titre="Trois semaines d'acheteur"
Compare chaque fois au mouvement payé.
:::

:::recap refs=P4,K22/1 kp=QUANT-302.C3:cumul titre="Le mois d'un vendeur"
:::

## Comme en entretien {#S6}

:::carte ref=K23 kp=QUANT-302.C3:bilan titre="La démonstration, dans l'ordre"
Quatre lignes mélangées.
:::

:::carte ref=K24 kp=QUANT-302.C3:volatilite titre="Un pari sans direction"
Ton opinion porte sur l'agitation, pas sur le sens.
:::

:::carte ref=K26/1 kp=QUANT-302.C3:seuil titre="Le seuil, d'un seul coup"
Sans les étapes, cette fois.
:::

:::carte ref=K30 kp=QUANT-302.C3:seuil titre="Acheter ou vendre ?"
Ta prévision contre le prix.
:::

:::carte ref=K25 kp=QUANT-302.C3:cumul titre="23 mois sans perte"
Une belle courbe de résultats.
:::

:::recap refs=K29/1,K27 kp=QUANT-302.C3:volatilite titre="Avant de continuer"
:::
