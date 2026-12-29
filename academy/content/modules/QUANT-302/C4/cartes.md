## Couvrir le grand choc {#S1}

:::mission ref=K01 kp=QUANT-302.C4:gamma retour=S6 titre="Le risque qui reste"
Tes actions annulent les petits mouvements. Reste le grand choc.
--- apres ---
On couvre des options avec d'autres options, puis on termine avec des actions.
:::

:::predire ref=K02 kp=QUANT-302.C4:gamma titre="Combien de calls ?"
Il te manque 60 de gamma.
--- apres ---
Chaque call acheté en apporte un peu. C'est une simple division.
:::

## Annuler le gamma {#S2}

:::exemple ref=K03/1 kp=QUANT-302.C4:gamma pourquoi_apres=1 titre="Un gamma de −50"
Une option cotée a un gamma de 0,04.
--- etape but="Le manque" ---
Il faut apporter $+50$ de gamma.
--- etape but="La quantité" ---
$50 \div 0{,}04 = 1\,250$ options à acheter.
:::

:::manipuler ref=K12 kp=QUANT-302.C4:gamma modele=fonction famille=affine m=0.02 p=-40 x=0 x_min=0 x_max=3000 x_pas=100 y_min=-50 y_max=30 nom_x="calls achetés" nom_y="gamma total" sans=formule masquer=racines titre="Vers le gamma nul"
La droite monte à chaque call acheté.
:::

:::carte ref=K04 kp=QUANT-302.C4:gamma lire=prop-gamma titre="Et si le gamma est positif ?"
Le même raisonnement, dans l'autre sens.
:::

:::piege ref=K05 kp=QUANT-302.C4:gamma confiance=oui titre="1 000 actions de plus"
L'idée semble prudente.
--- apres ---
Une action a un gamma nul et un vega nul. Elle ne règle que le delta.
:::

:::recap refs=P1,K07/1 kp=QUANT-302.C4:gamma titre="Des puts pour des calls"
:::

## Finir par les actions {#S3}

:::predire ref=K08 kp=QUANT-302.C4:ordre titre="Un effet secondaire"
Le gamma est réglé. Et le delta ?
--- apres ---
Les options achetées ont apporté du delta. On vend des actions pour l'annuler.
:::

:::carte ref=K09/1 kp=QUANT-302.C4:ordre titre="Le delta à annuler"
Celui d'avant, plus celui qui vient d'arriver.
:::

:::estompe ref=K10 kp=QUANT-302.C4:ordre montrer=0 titre="Les deux couvertures"
**L'idée** : les options d'abord, les actions à la fin.
--- etape but="Le gamma" ---
Divise le gamma manquant par celui d'une option.
--- etape but="Le delta" ---
Ajoute celui des options.
--- etape but="La vérification" ---
Que changent les actions vendues ?
:::

:::piege ref=K11 kp=QUANT-302.C4:ordre confiance=oui titre="Dans le mauvais ordre"
Les deux grecques ont été annulées. Vraiment ?
--- apres ---
D'abord les options, ensuite les actions. Sinon, on couvre le delta deux fois.
:::

:::recap refs=P2,K13/1 kp=QUANT-302.C4:ordre titre="De bout en bout"
:::

## Gamma et vega ensemble {#S4}

:::predire ref=K14 kp=QUANT-302.C4:systeme titre="Une seule option ?"
Deux grecques à annuler.
--- apres ---
Deux conditions demandent deux quantités, donc deux options. C'est un **système** de deux équations.
:::

:::carte ref=K15/1 kp=QUANT-302.C4:systeme titre="Le vega qui reste"
Le gamma est annulé. Regarde l'autre grecque.
:::

:::estompe ref=K16 kp=QUANT-302.C4:systeme montrer=0 titre="Deux options, deux équations"
**L'idée** : éliminer une inconnue.
--- etape but="Préparer" ---
Le même coefficient devant $a$, dans les deux équations.
--- etape but="Soustraire" ---
Il ne reste que $b$.
--- etape but="Revenir" ---
Remplace $b$, puis trouve $a$.
:::

:::piege ref=K17 kp=QUANT-302.C4:systeme confiance=oui titre="Même échéance"
Deux options différentes, donc deux équations. Regarde mieux.
--- apres ---
Avec une seule échéance, les deux équations se ressemblent trop. Il faut une option courte et une longue.
:::

:::recap refs=P3,K18/1 kp=QUANT-302.C4:systeme titre="Une courte, une longue"
:::

## Et si le marché bouge ? {#S5}

:::predire ref=K19 kp=QUANT-302.C4:scenarios figure=grille titre="Neuf avenirs possibles"
Une colonne par mouvement du cours, une ligne par volatilité.
--- apres ---
Le centre ne perd rien. Les coins du bas perdent le plus : un choc, et la peur qui l'accompagne.
:::

:::carte ref=K20/1 kp=QUANT-302.C4:scenarios lire=prop-scenario titre="Remplir une case"
Trois grecques, deux mouvements.
:::

:::classer ref=K21 kp=QUANT-302.C4:scenarios titre="À chacun sa crainte"
Regarde l'échéance, puis le sens de l'opération.
:::

:::predire ref=K22 kp=QUANT-302.C4:scenarios figure=grille titre="La limite est dépassée"
Il faut agir sur la bonne grecque.
--- apres ---
Une limite sur la pire case oblige à réduire le risque avant le choc, pas après.
:::

:::recap refs=P4,K23/1 kp=QUANT-302.C4:scenarios titre="La pire case"
:::

## Comme en entretien {#S6}

:::carte ref=K25 kp=QUANT-302.C4:ordre titre="Les quatre étapes"
Du calcul des risques au dernier ordre passé.
:::

:::carte ref=K24 kp=QUANT-302.C4:gamma titre="Pourquoi pas tous les jours ?"
Pense à ce que coûte chaque échange.
:::

:::carte ref=K26 kp=QUANT-302.C4:systeme titre="Un mois plus tard"
Deux échéances dans le même livre.
:::

:::carte ref=K30 kp=QUANT-302.C4:scenarios titre="Trois zéros"
Un livre qui semble sans risque.
:::

:::recap refs=K29/1,K27 kp=QUANT-302.C4:systeme titre="Gamma et vega, reliés"
:::
