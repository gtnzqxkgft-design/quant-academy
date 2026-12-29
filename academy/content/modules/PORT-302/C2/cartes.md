## Demain, vu d'aujourd'hui {#S1}

:::mission ref=K01 kp=PORT-302.C2:parametrique retour=S7 titre="Le rapport de demain matin"
Un portefeuille, une question, une nuit.
--- apres ---
Une VaR a besoin d'une **distribution** des pertes. On peut la supposer, la recopier du passé, ou la fabriquer.
:::

:::predire ref=K02/1 kp=PORT-302.C2:historique titre="Et si ça recommençait ?"
Dix jours, dont un très mauvais.
--- apres ---
Appliquer d'anciens rendements au portefeuille d'aujourd'hui : c'est déjà une méthode complète.
:::

## Avec une formule {#S2}

:::exemple ref=K03/1 kp=PORT-302.C2:parametrique pourquoi_apres=1 titre="Une seule ligne"
600 k€, volatilité de 1 % par jour, niveau 95 %.
--- etape but="La volatilité en euros" ---
$600 \times 0{,}01 = 6$ k€.
--- etape but="La VaR" ---
$1{,}645 \times 6 = 9{,}87$ k€.
:::

:::estompe ref=K04 kp=PORT-302.C2:parametrique montrer=0 titre="Deux lignes corrélées"
**L'idée** : la formule a besoin de la volatilité de l'**ensemble**.
--- etape but="Chaque ligne" ---
La volatilité, en euros.
--- etape but="Le mélange" ---
Les deux carrés, plus le terme de corrélation.
--- etape but="La VaR" ---
La racine, puis le multiplicateur.
:::

:::piege ref=K05 kp=PORT-302.C2:parametrique confiance=oui titre="Une cloche trop sage"
La formule a une opinion sur les extrêmes.
--- apres ---
On dit que les rendements ont des **queues épaisses** : les jours extrêmes y sont plus fréquents que dans une cloche.
:::

:::classer ref=K06 kp=PORT-302.C2:parametrique titre="Quel est le problème ?"
Trois portefeuilles, une formule.
:::

:::recap refs=P1,K07/1 kp=PORT-302.C2:parametrique titre="Changer de niveau"
:::

## Avec le passé {#S3}

:::carte ref=K08 kp=PORT-302.C2:historique lire=def-historique titre="Rejouer cinq cents jours"
Quatre gestes, aucune loi.
:::

:::estompe ref=K32 kp=PORT-302.C2:historique montrer=0 titre="De la liste à la VaR"
**L'idée** : la VaR est la première perte qui **n'est pas** dans les pires cas.
--- etape but="Au-delà" ---
Le nombre de jours dans les pires cas.
--- etape but="Le rang" ---
La perte juste après ceux-là.
--- etape but="En euros" ---
Ce rendement, appliqué au portefeuille.
:::

:::piege ref=K10 kp=PORT-302.C2:historique confiance=oui titre="Une année tranquille"
De vraies données, et pourtant.
--- apres ---
Une méthode sans hypothèse en cache une grande : demain ressemblera à la fenêtre choisie.
:::

:::predire ref=K11 kp=PORT-302.C2:historique figure=fenetre titre="Le jour qui sort"
La fenêtre glisse d'un cran chaque soir.
--- apres ---
Quand une VaR change, demande d'abord ce qui est entré dans la fenêtre, et ce qui en est sorti.
:::

:::recap refs=P2,K12/1,K30/1 kp=PORT-302.C2:historique titre="Lire dans la liste"
:::

## Trois méthodes, un choix {#S4}

:::classer ref=K13 kp=PORT-302.C2:choisir titre="Qui parle ?"
Une phrase par méthode.
:::

:::carte ref=K16 kp=PORT-302.C2:choisir lire=met-choisir titre="Des chocs jamais vus"
Des options, et beaucoup d'imagination.
:::

:::piege ref=K15 kp=PORT-302.C2:choisir confiance=oui titre="Vingt-trois ou trente et un ?"
Même portefeuille, même niveau.
--- apres ---
Un professionnel donne les deux nombres, et explique l'écart.
:::

:::recap refs=P3,K14/1 kp=PORT-302.C2:choisir titre="Des scénarios"
:::

## Un jour, dix jours {#S5}

:::manipuler ref=K31 kp=PORT-302.C2:duree modele=fonction famille=affine m=30 p=0 x=1 x_min=0 x_max=6 x_pas=0.5 y_min=0 y_max=190 niveau=120 nom_x="racine de la durée" nom_y="VaR (k€)" sans=racines masquer=antecedent titre="La racine fait une droite"
En bas, la **racine** du nombre de jours, pas le nombre de jours.
:::

:::piege ref=K19 kp=PORT-302.C2:duree confiance=oui titre="Jamais un jour sans l'autre"
Les mauvais jours arrivent en groupe.
--- apres ---
En période de crise, la racine du temps devient **optimiste**, au pire moment.
:::

:::classer ref=K20 kp=PORT-302.C2:duree titre="Règle sûre, ou pas ?"
Trois conditions à vérifier.
:::

:::recap refs=P4,K17/1,K18/1 kp=PORT-302.C2:duree titre="Dans les deux sens"
:::

## Une volatilité qui se met à jour {#S6}

:::predire ref=K22 kp=PORT-302.C2:ponderee titre="Qui se réveille en premier ?"
Une chute de 5 %, après un mois calme.
--- apres ---
C'est la **pondération exponentielle** : le poids d'un jour diminue à mesure qu'il vieillit.
:::

:::exemple ref=K21/1 kp=PORT-302.C2:ponderee pourquoi_apres=2 titre="La mise à jour du soir"
Ancienne variance : 1. Rendement du jour : 10 %.
--- etape but="Le carré du jour" ---
$10^2 = 100$.
--- etape but="Les deux poids" ---
$0{,}94 \times 1 + 0{,}06 \times 100 = 6{,}94$.
--- etape but="La volatilité" ---
$\sqrt{6{,}94} \approx 2{,}63$ %, contre 1 % la veille.
:::

:::carte ref=K23/1 kp=PORT-302.C2:ponderee lire=def-ponderee titre="Le passé s'efface"
Le poids d'un vieux jour.
:::

:::piege ref=K24 kp=PORT-302.C2:ponderee confiance=oui titre="Une mémoire de poisson rouge"
Oublier plus vite, est-ce mieux ?
--- apres ---
Mémoire courte : rapide et nerveuse. Mémoire longue : calme et en retard.
:::

:::recap refs=P5,K25/1 kp=PORT-302.C2:ponderee titre="De la variance à la VaR"
:::

## Comme un quant {#S7}

:::carte ref=K26 kp=PORT-302.C2:parametrique titre="L'option déguisée"
Aujourd'hui, elle ressemble à cent actions.
:::

:::carte ref=K27 kp=PORT-302.C2:historique titre="Trois mois d'histoire"
Il manque des jours dans la liste.
:::

:::carte ref=K28/1 kp=PORT-302.C2:choisir titre="Au-dessus de la limite"
Trois méthodes, une décision.
:::

:::carte ref=K29/1 kp=PORT-302.C2:duree titre="Niveau et durée ensemble"
Une règle demande les deux.
:::

:::recap refs=K07/2,K09/1,K12/2 kp=PORT-302.C2:historique titre="Deux méthodes de tête"
:::
