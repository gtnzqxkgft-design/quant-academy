## Deux actions, un seul mauvais jour {#S1}

:::mission ref=K01 kp=INFO-203.C4:correle retour=S6 titre="Un risque sous-estimé"
Chaque action est bien simulée. Et les deux ensemble ?
--- apres ---
Le risque d'un portefeuille dépend surtout de ce que ses lignes font **ensemble**, les mauvais jours.
:::

:::predire ref=K02 kp=INFO-203.C4:var titre="Le mauvais bout du tableau"
Quatre scénarios, rangés.
--- apres ---
Mesurer un risque, c'est regarder les pires scénarios : combien ils sont, et ce qu'ils coûtent.
:::

## Lier deux hasards {#S2}

:::exemple ref=K03/1 kp=INFO-203.C4:correle pourquoi_apres=2 titre="Un mélange bien dosé"
$\rho = 0{,}6$, avec $z_1 = 2$ et $z_2 = -1$.
--- etape but="La part commune" ---
$0{,}6 \times 2 = 1{,}2$.
--- etape but="Le second poids" ---
$\sqrt{1 - 0{,}36} = 0{,}8$.
--- etape but="Le total" ---
$1{,}2 + 0{,}8 \times (-1) = 0{,}4$.
:::

:::carte ref=K04 kp=INFO-203.C4:correle lire=prop-lier titre="Le même mélange, pour un tableau"
Il manque le second poids.
:::

:::classer ref=K05 kp=INFO-203.C4:correle titre="Trois cas limites"
Une formule se vérifie d'abord sur ses extrêmes.
:::

:::piege ref=K06 kp=INFO-203.C4:correle confiance=oui titre="Moitié-moitié"
Deux poids qui font 1.
--- apres ---
Une moyenne calme toujours le hasard. Pour garder la dispersion, ce sont les **carrés** des poids qui doivent faire 1.
:::

:::recap refs=P1,K03/2 kp=INFO-203.C4:correle titre="Des poids"
:::

## La valeur du portefeuille {#S3}

:::classer ref=K12 kp=INFO-203.C4:valeur titre="Perte, gain, rendement"
Le signe compte autant que le nombre.
:::

:::carte ref=K08 kp=INFO-203.C4:valeur titre="Une part, et le reste"
Des rendements simples, sur une période.
:::

:::piege ref=K10 kp=INFO-203.C4:valeur confiance=oui titre="Plus 0,4, moins 0,4"
La moitié de l'argent dans chaque action.
--- apres ---
Les rendements logarithmiques s'ajoutent d'un **jour** à l'autre, pas d'une **action** à l'autre.
:::

:::estompe ref=K11 kp=INFO-203.C4:valeur montrer=2 titre="Additionner des euros"
**L'idée** : chaque ligne suit son propre rendement, puis on fait les comptes.
--- etape but="Le hasard" ---
Deux tableaux de rendements logarithmiques, déjà liés.
--- etape but="Le départ" ---
`a` euros d'un côté, `b` de l'autre.
--- etape but="L'arrivée" ---
La valeur finale de chaque ligne, et leur total.
:::

:::recap refs=P2,K09/1,K07/1 kp=INFO-203.C4:valeur titre="Le tout"
:::

## La VaR {#S4}

:::predire ref=K16 kp=INFO-203.C4:var titre="Un quart du chemin"
Cinq gains en désordre.
--- apres ---
Un **quantile** est une place dans le classement. La VaR est un quantile, écrit comme une perte.
:::

:::carte ref=K15 kp=INFO-203.C4:var figure=queue lire=def-var titre="La VaR, en Python"
Le seuil où commencent les mauvais scénarios.
:::

:::piege ref=K13 kp=INFO-203.C4:var confiance=oui titre="Mille euros, à 95 %"
La phrase la plus mal comprise de la finance.
--- apres ---
La VaR n'est pas une perte maximale. C'est la **plus petite** des grosses pertes.
:::

:::carte ref=K19 kp=INFO-203.C4:var titre="Quatre-vingt-dix-neuf virgule neuf"
Un niveau très exigeant, deux mille scénarios.
:::

:::recap refs=P3,K14/1,K17/1 kp=INFO-203.C4:var titre="Combien, et à partir d'où"
:::

## Au-delà de la VaR {#S5}

:::predire ref=K20/1 kp=INFO-203.C4:audela titre="Dans la zone rouge"
Cinq mauvais scénarios, un seul très mauvais.
--- apres ---
Cette moyenne porte aussi le nom anglais *expected shortfall*. Elle voit ce que la VaR laisse de côté.
:::

:::estompe ref=K21 kp=INFO-203.C4:audela montrer=2 titre="La moyenne des pires"
**L'idée** : trouver le seuil, garder ce qui est pire, faire la moyenne.
--- etape but="Le seuil" ---
Le quantile du bas.
--- etape but="Le masque" ---
Les gains au seuil, ou en dessous.
--- etape but="Le résultat" ---
Leur moyenne, écrite comme une perte.
:::

:::piege ref=K22 kp=INFO-203.C4:audela confiance=oui titre="Même VaR, même risque ?"
Deux portefeuilles, un seul nombre.
--- apres ---
On donne les deux mesures ensemble : le seuil, et ce qu'on trouve derrière.
:::

:::classer ref=K24 kp=INFO-203.C4:audela titre="Quelle mesure ?"
Un seuil, une moyenne, un maximum.
:::

:::recap refs=P4,K23/1 kp=INFO-203.C4:audela titre="Des pertes qui se cachent"
:::

## Comme un quant {#S6}

:::carte ref=K30 kp=INFO-203.C4:audela titre="Du modèle au risque"
Cinq gestes, dans l'ordre.
:::

:::carte ref=K25 kp=INFO-203.C4:correle titre="Fabriquer, puis mesurer"
La corrélation demandée est-elle bien là ?
:::

:::carte ref=K28 kp=INFO-203.C4:correle titre="Deux années calmes"
Et demain ?
:::

:::carte ref=K26 kp=INFO-203.C4:var titre="Un an après"
Les vrais gains contre la VaR annoncée.
:::

:::carte ref=K27 kp=INFO-203.C4:var titre="Neuf dépassements"
Est-ce trop ?
:::

:::recap refs=K18/1,K29/1 kp=INFO-203.C4:var titre="Des jours et des euros"
:::
