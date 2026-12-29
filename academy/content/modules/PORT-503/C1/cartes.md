## Le fonds gagne, tu perds {#S1}

:::mission ref=K01 kp=PORT-503.C1:capitaux retour=S6 titre="Entrer au mauvais moment"
Suis ton argent, année par année.
--- apres ---
Un fonds peut gagner pendant que son client perd. Il faut deux mesures : une pour le **gérant**, une pour l'**argent du client**.
:::

:::predire ref=K02 kp=PORT-503.C1:temps titre="Deux fois 10 %"
La deuxième année part de plus haut.
--- apres ---
Des rendements s'enchaînent en multipliant leurs coefficients.
:::

## Juger le gérant {#S2}

:::predire ref=K03 kp=PORT-503.C1:temps titre="De 100 à 135"
D'où vient l'argent en plus ?
--- apres ---
Un versement gonfle le fonds sans que personne ait rien gagné.
:::

:::estompe ref=K04 kp=PORT-503.C1:temps montrer=0 figure=flux titre="Couper au versement"
**L'idée** : une période avant, une période après.
--- etape but="Avant le versement" ---
Fin, sur début.
--- etape but="Après le versement" ---
Attention au point de départ.
--- etape but="Le total" ---
Multiplie les coefficients.
:::

:::piege ref=K06 kp=PORT-503.C1:temps confiance=oui titre="Par an, ça fait combien ?"
Vérifie en recomposant deux années.
--- apres ---
Un rendement annuel est-il une moyenne simple ? Non : c'est le taux qui, répété, redonne le total.
:::

:::carte ref=K07 kp=PORT-503.C1:temps lire=def-temps titre="Le calcul en Python"
D'où repart la période suivante ?
:::

:::recap refs=P1,K05/1 kp=PORT-503.C1:temps titre="Deux enchaînements"
:::

## Juger l'argent du client {#S3}

:::carte ref=K09 kp=PORT-503.C1:capitaux titre="Qui décide des versements ?"
Une mesure juste ne punit personne pour le choix d'un autre.
:::

:::estompe ref=K13 kp=PORT-503.C1:capitaux montrer=0 titre="Le relevé du client"
**L'idée** : reprendre la mission, en euros.
--- etape but="Fin de la première année" ---
Seulement 1 000 € au travail.
--- etape but="Fin de la seconde" ---
Tout l'argent subit la baisse.
--- etape but="Le bilan" ---
Compare avec ce qu'il a versé.
:::

:::estompe ref=K10 kp=PORT-503.C1:capitaux montrer=0 titre="Deux versements, un seul taux"
**L'idée** : chaque euro travaille depuis sa date d'arrivée.
--- etape but="Le premier" ---
Deux années.
--- etape but="Le second" ---
Une année.
--- etape but="Ensemble" ---
Additionne.
:::

:::piege ref=K12 kp=PORT-503.C1:capitaux confiance=oui titre="Qui dit vrai ?"
Deux relevés, deux questions différentes.
--- apres ---
Deux chiffres différents : l'un est-il faux ? Non. L'un pèse les années de la même façon, l'autre pèse les euros.
:::

:::recap refs=P2,K11/1 kp=PORT-503.C1:capitaux titre="Deux valeurs finales"
:::

## Le prix du risque {#S4}

:::predire ref=K14 kp=PORT-503.C1:ratios titre="A ou B ?"
Retire d'abord ce que l'on gagne sans risque.
--- apres ---
Sharpe = (rendement − taux sans risque) ÷ volatilité.
:::

:::estompe ref=K15 kp=PORT-503.C1:ratios montrer=0 titre="Un gain, trois risques"
**L'idée** : le haut ne change pas, le bas change.
--- etape but="Tout ce qui bouge" ---
Sharpe.
--- etape but="Seulement les baisses" ---
Sortino.
--- etape but="Seulement le marché" ---
Treynor.
:::

:::piege ref=K18 kp=PORT-503.C1:ratios confiance=oui titre="Puni pour ses hausses"
Qu'est-ce qui rend ce fonds volatil ?
--- apres ---
La volatilité est-elle toujours un défaut ? Non : elle compte aussi les bonnes surprises.
:::

:::carte ref=K19 kp=PORT-503.C1:ratios lire=def-ratios titre="Sortino en Python"
Que vaut l'écart d'un bon mois ?
:::

:::exemple ref=K17/1 kp=PORT-503.C1:ratios pourquoi_apres=1 titre="Le ratio de Treynor"
Rendement : 9 %. Taux sans risque : 3 %. Bêta : 0,75.
--- etape but="Le gain au-dessus du taux" ---
$9 - 3 = 6$ %.
--- etape but="Divisé par le bêta" ---
$6 \div 0{,}75 = 8$ %.
--- etape but="La lecture" ---
8 % de gain pour chaque unité de risque de marché.
:::

:::recap refs=P3,K16/1 kp=PORT-503.C1:ratios titre="Deux ratios de Sharpe"
:::

## Le marché ou le talent {#S5}

:::predire ref=K21 kp=PORT-503.C1:alpha titre="Sans aucun talent"
Le bêta agit sur le gain au-dessus du taux.
--- apres ---
C'est le rendement attendu par le MEDAF. Tout ce qui dépasse mérite une explication.
:::

:::estompe ref=K22 kp=PORT-503.C1:alpha montrer=0 titre="Un alpha, pas à pas"
**L'idée** : retirer la part du marché.
--- etape but="La prime du marché" ---
Au-dessus du taux.
--- etape but="Ce que l'on attendait" ---
Taux, plus bêta fois la prime.
--- etape but="Ce qui reste" ---
Le rendement moins l'attendu.
:::

:::manipuler ref=K26 kp=PORT-503.C1:alpha modele=fonction famille=affine m=25 p=0 x=0 x_min=0 x_max=1 x_pas=0.1 niveau=15 y_min=0 y_max=28 nom_x="part investie" nom_y="volatilité" unite_y=% sans=formule,racines masquer=antecedent titre="Ramener au même risque"
Augmente la part, cran par cran.
:::

:::estompe ref=K24 kp=PORT-503.C1:alpha montrer=0 titre="Le M²"
**L'idée** : comparer deux rendements au même risque.
--- etape but="La qualité du fonds" ---
Son ratio de Sharpe.
--- etape but="Au risque du marché" ---
Taux, plus Sharpe fois 16 %.
--- etape but="L'avance" ---
Compare avec le marché.
:::

:::piege ref=K27 kp=PORT-503.C1:alpha confiance=oui titre="Cinq points de mieux"
Regarde le bêta avant d'applaudir.
--- apres ---
Battre le marché prouve-t-il un talent ? Pas si l'on a simplement pris plus de marché.
:::

:::recap refs=P4,K23/1 kp=PORT-503.C1:alpha titre="Deux alphas"
:::

## Comme en entretien {#S6}

:::classer ref=K28 kp=PORT-503.C1:temps titre="Trois questions, trois mesures"
Qui pose la question ?
:::

:::carte ref=K29 kp=PORT-503.C1:alpha titre="Du relevé à l'alpha"
Quatre gestes.
:::

:::carte ref=K20 kp=PORT-503.C1:ratios titre="Une ligne parmi cent"
Que reste-t-il de son risque propre ?
:::

:::carte ref=K31/1 kp=PORT-503.C1:ratios titre="D'un jour à une année"
Le gain et le risque ne grandissent pas pareil.
:::

:::carte ref=K30 kp=PORT-503.C1:ratios titre="Classer des perdants"
Imagine choisir entre les deux.
:::

:::recap refs=K25/1,K25/2 kp=PORT-503.C1:alpha titre="Deux M²"
:::
