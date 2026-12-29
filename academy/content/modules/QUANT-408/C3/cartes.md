## Un hasard contre l'autre {#S1}

:::mission ref=K01 kp=QUANT-408.C3:couverture retour=S6 titre="Un hasard contre l'autre"
Ils montent ensemble, ils baissent ensemble.
--- apres ---
On achète l'un et on vend l'autre : le hasard s'efface. Le prix d'une option sort de cette seule idée.
:::

:::predire ref=K02 kp=QUANT-408.C3:couverture titre="Combien d'actions ?"
Pas une entière.
--- apres ---
Ce nombre est le **delta**, $V_S$.
:::

## Effacer le hasard {#S2}

:::estompe ref=K03 kp=QUANT-408.C3:couverture montrer=0 titre="Une hausse, une baisse"
**L'idée** : une couverture se teste dans les deux sens.
--- etape but="La hausse" ---
Le call gagne, les actions vendues perdent.
--- etape but="La baisse" ---
L'inverse.
--- etape but="Ce qui reste" ---
Compare les deux.
:::

:::piege ref=K04 kp=QUANT-408.C3:couverture confiance=oui titre="La dérive a disparu"
Qui n'a plus de risque, exactement ?
--- apres ---
Une option vaut-elle plus quand on croit à la hausse ? Pas pour celui qui se couvre.
:::

:::carte ref=K06 kp=QUANT-408.C3:couverture titre="Ce qui reste, pas à pas"
Le delta est choisi au début du pas.
:::

:::recap refs=P1,K05/2 kp=QUANT-408.C3:couverture titre="Deux positions couvertes"
:::

## Sans argent de l'extérieur {#S3}

:::predire ref=K07 kp=QUANT-408.C3:financement titre="Qui paie les 10 € ?"
Personne d'autre que toi.
--- apres ---
**Autofinancé** : la valeur ne change que par les cours et les intérêts.
:::

:::estompe ref=K08 kp=QUANT-408.C3:financement montrer=0 titre="Copier un call"
**L'idée** : le call vaut les actions, moins une dette.
--- etape but="Les actions" ---
Delta × cours.
--- etape but="Le liquide" ---
Ce qui manque pour faire 10 €.
--- etape but="Les intérêts" ---
Taux × durée.
:::

:::manipuler ref=K11 kp=QUANT-408.C3:financement modele=fonction famille=affine m=0.5 p=-40 x=80 x_min=80 x_max=140 x_pas=10 niveau=20 y_min=-5 y_max=35 nom_x="cours" nom_y="valeur" unite_x=€ unite_y=€ sans=formule,racines masquer=antecedent titre="Des actions et une dette"
Fais monter le cours.
:::

:::carte ref=K10 kp=QUANT-408.C3:financement titre="Le compte en banque"
On n'achète que la différence.
:::

:::carte ref=K12 kp=QUANT-408.C3:financement titre="Une fois par jour"
Que devient le delta pendant la journée ?
:::

:::recap refs=P2,K09/1 kp=QUANT-408.C3:financement titre="Deux dettes"
:::

## L'équation {#S4}

:::predire ref=K13 kp=QUANT-408.C3:equation titre="Sans risque, combien ?"
Pense à un compte en banque.
--- apres ---
La position couverte rapporte le **taux sans risque**. Cette égalité est l'équation.
:::

:::estompe ref=K14 kp=QUANT-408.C3:equation montrer=0 titre="L'équation, en euros"
**L'idée** : ce que gagne la position = ce que rapporte la banque.
--- etape but="La courbure" ---
Un demi, gamma, un carré.
--- etape but="Le gain" ---
Courbure, moins temps.
--- etape but="La banque" ---
Le taux, sur la valeur de la position.
:::

:::classer ref=K15 kp=QUANT-408.C3:equation titre="Solution, ou pas ?"
Calcule les dérivées, puis remplace.
:::

:::carte ref=K18 kp=QUANT-408.C3:equation titre="Un détecteur d'erreurs"
Zéro, ou pas zéro.
:::

:::piege ref=K19 kp=QUANT-408.C3:equation confiance=oui titre="Deux pour cent, ou vingt ?"
Relis l'équation, lettre par lettre.
--- apres ---
Une forte hausse attendue rend-elle le call plus cher ? Non : la couverture l'efface.
:::

:::exemple ref=K16/3 kp=QUANT-408.C3:equation pourquoi_apres=1 titre="Le prix du temps"
Call 8 €, actions de couverture 40 €, taux 0,05, courbure 3 € par an.
--- etape but="La position" ---
$8 - 40 = -32$ €.
--- etape but="La banque" ---
$0{,}05 \times (-32) = -1{,}6$ € par an.
--- etape but="Le temps" ---
$-1{,}6 - 3 = -4{,}6$ € par an.
:::

:::recap refs=P3,K17/1 kp=QUANT-408.C3:equation titre="Deux courbures"
:::

## Les bords {#S5}

:::predire ref=K20 kp=QUANT-408.C3:bords titre="Une équation, mille solutions"
Quand les contrats sont-ils enfin différents ?
--- apres ---
La **condition finale** choisit le contrat.
:::

:::estompe ref=K21 kp=QUANT-408.C3:bords figure=domaine montrer=0 titre="Trois bords d'un call"
**L'idée** : aux bords, on connaît la réponse sans calcul.
--- etape but="L'échéance" ---
Le paiement.
--- etape but="Le bas" ---
Une action à zéro ne remonte pas.
--- etape but="Le haut" ---
On exercera, c'est presque sûr.
:::

:::carte ref=K23 kp=QUANT-408.C3:bords titre="Un put, action à zéro"
Quand l'argent arrive-t-il ?
:::

:::carte ref=K24 kp=QUANT-408.C3:bords titre="Un contrat étrange"
Qu'est-ce qui change, au juste ?
:::

:::recap refs=P4,K22/2 kp=QUANT-408.C3:bords titre="Deux contrats à terme"
:::

## Comme un quant {#S6}

:::carte ref=K26 kp=QUANT-408.C3:equation lire=prop-edp titre="Le raisonnement, sans formule"
Une question classique d'entretien.
:::

:::carte ref=K27 kp=QUANT-408.C3:couverture titre="Un client très sûr de lui"
Où est ton risque ?
:::

:::piege ref=K28 kp=QUANT-408.C3:couverture confiance=oui titre="Un saut dans la nuit"
Personne n'ajuste rien à trois heures du matin.
--- apres ---
Une position couverte est-elle sans danger ? Seulement si le cours bouge par petits pas.
:::

:::carte ref=K29 kp=QUANT-408.C3:equation titre="Plus agitée que prévu"
Compare la courbure et le temps.
:::

:::carte ref=K25 kp=QUANT-408.C3:bords titre="Deux solutions ?"
Même paiement, même prix ?
:::

:::recap refs=K30/1,K30/2 kp=QUANT-408.C3:equation titre="Le taux, tout simplement"
:::
