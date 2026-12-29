## Avoir raison trop tard {#S1}

:::mission ref=K01 kp=PORT-501.C6:spirale retour=S6 figure=detour titre="Un an de détour"
Le titre finit là où il a commencé.
--- apres ---
Avec un fort levier, le chemin compte plus que l'arrivée. Les grandes chutes de fonds se jouent pendant le détour.
:::

:::predire ref=K02 kp=PORT-501.C6:spirale titre="Garder un levier de 5"
Refais le bilan après la perte.
--- apres ---
Ventes = (levier − 1) × perte. Plus le levier est fort, plus une petite perte fait vendre.
:::

## Perdre, puis vendre {#S2}

:::estompe ref=K03 kp=PORT-501.C6:spirale montrer=0 titre="Un levier de 10"
**L'idée** : la perte réduit d'abord les fonds propres.
--- etape but="Ce qui reste au fonds" ---
Avant, puis après.
--- etape but="Ce qu'il peut garder" ---
Dix fois sa part.
--- etape but="Ce qu'il vend" ---
Compare avec ses actifs du moment.
:::

:::piege ref=K05 kp=PORT-501.C6:spirale confiance=oui titre="Et quand tout monte ?"
Calcule le levier après un gain.
--- apres ---
Un levier constant calme-t-il les marchés ? Non : il fait acheter en haut et vendre en bas.
:::

:::carte ref=K06 kp=PORT-501.C6:spirale lire=def-spirale titre="La vente forcée, en Python"
Ce qu'il a, moins ce qu'il a le droit d'avoir.
:::

:::exemple ref=K07/1 kp=PORT-501.C6:spirale pourquoi_apres=1 titre="Vendre sans avoir perdu"
Fonds propres : 25 M€. Le prêteur passe le levier permis de 12 à 9.
--- etape but="Avant" ---
$25 \times 12 = 300$ M€ d'actifs.
--- etape but="Après" ---
$25 \times 9 = 225$ M€ permis.
--- etape but="La vente" ---
75 M€, sans aucune perte au départ.
:::

:::recap refs=P1,K04/1 kp=PORT-501.C6:spirale titre="Deux ventes forcées"
:::

## La boucle {#S3}

:::predire ref=K08 kp=PORT-501.C6:impact titre="Après la vente"
Regarde ce que valent les titres restants.
--- apres ---
Perte, vente, baisse, perte : c'est la **spirale de marge**.
:::

:::estompe ref=K09 kp=PORT-501.C6:impact montrer=0 titre="Une spirale qui s'éteint"
**L'idée** : une suite géométrique de pertes.
--- etape but="Le tour suivant" ---
La moitié.
--- etape but="Trois tours" ---
Additionne.
--- etape but="Tous les tours" ---
Première perte ÷ (1 − facteur).
:::

:::piege ref=K11 kp=PORT-501.C6:impact figure=boucle confiance=oui titre="Une boucle qui grossit"
Fais deux tours de boucle.
--- apres ---
Un marché retrouve-t-il toujours son calme tout seul ? Pas quand chaque tour est plus fort que le précédent.
:::

:::estompe ref=K12 kp=PORT-501.C6:impact montrer=0 titre="Le levier décide"
**L'idée** : une perte, des ventes, une nouvelle perte.
--- etape but="Levier modéré" ---
Combien vend-il, pour 1 M€ perdu ?
--- etape but="Levier fort" ---
Même calcul.
--- etape but="Le point de bascule" ---
Cherche un facteur égal à 1.
:::

:::manipuler ref=K15 kp=PORT-501.C6:impact modele=fonction famille=affine m=-0.1 p=1.1 x=1 x_min=1 x_max=15 x_pas=1 y_min=-0.5 y_max=1.2 nom_x="levier" nom_y="frein" sans=formule masquer=racines titre="Quand le frein lâche"
Augmente le levier, cran par cran.
:::

:::carte ref=K14 kp=PORT-501.C6:impact titre="Tour après tour"
Que devient la perte au tour suivant ?
:::

:::recap refs=P2,K10/1 kp=PORT-501.C6:impact titre="Deux factures totales"
:::

## Les mêmes titres que les autres {#S4}

:::predire ref=K16 kp=PORT-501.C6:foule titre="Un voisin fragile"
Le prix de tes titres ne dépend pas que de toi.
--- apres ---
Une position partagée par des fonds endettés est fragile, même pour celui qui n'emprunte pas.
:::

:::estompe ref=K17 kp=PORT-501.C6:foule montrer=0 titre="Vingt petits vendeurs"
**L'idée** : additionner avant de comparer.
--- etape but="Le total" ---
Tous les fonds.
--- etape but="Face au marché" ---
En part d'un jour de volume.
--- etape but="La durée" ---
À un quart du volume.
:::

:::piege ref=K18 kp=PORT-501.C6:foule confiance=oui titre="Tout va à l'envers"
Pas une seule nouvelle ce matin-là.
--- apres ---
Une stratégie qui perd est-elle forcément mauvaise ? Non : quelqu'un d'autre peut être en train d'en sortir de force.
:::

:::classer ref=K19 kp=PORT-501.C6:foule titre="Trois baisses, trois causes"
Cherche qui a agi en premier.
:::

:::recap refs=P3,K20/1 kp=PORT-501.C6:foule titre="Deux sorties générales"
:::

## Ce que les crises ont appris {#S5}

:::predire ref=K21 kp=PORT-501.C6:regles titre="1998 : des paris raisonnables"
Pense aux appels de marge pendant l'attente.
--- apres ---
**Première règle** : une position doit survivre à un écart bien plus grand que ceux du passé.
:::

:::piege ref=K22 kp=PORT-501.C6:regles confiance=oui titre="2020 : vendre le plus sûr"
De quoi avait-on besoin, cette semaine-là ?
--- apres ---
Un actif sûr est-il à l'abri d'une vente en masse ? Non. **Deuxième règle** : garder une vraie réserve d'argent.
:::

:::estompe ref=K23 kp=PORT-501.C6:regles montrer=0 titre="La réserve suffit-elle ?"
**L'idée** : deux factures la même semaine.
--- etape but="La somme à trouver" ---
Perte et garantie.
--- etape but="Ce qui manque" ---
Après la réserve.
--- etape but="Vendre dans l'urgence" ---
Pour 1 € de valeur, il reçoit 0,70 €.
:::

:::carte ref=K25 kp=PORT-501.C6:regles titre="Le film d'une crise"
Qui agit, et pourquoi ?
:::

:::recap refs=P4,K24/1 kp=PORT-501.C6:regles titre="Deux tests de survie"
:::

## Comme un quant {#S6}

:::carte ref=K13/1 kp=PORT-501.C6:impact titre="Mesurer la fragilité"
Levier et impact, ensemble.
:::

:::carte ref=K27 kp=PORT-501.C6:regles titre="Presque certain"
Que se passe-t-il avant d'avoir raison ?
:::

:::carte ref=K28 kp=PORT-501.C6:regles titre="De l'autre côté de la vente"
Qui peut encore acheter ?
:::

:::carte ref=K29/1 kp=PORT-501.C6:regles titre="Acheter à un vendeur forcé"
Rapporte le gain à ce que tu as payé.
:::

:::carte ref=K30 kp=PORT-501.C6:spirale titre="Le mauvais moment"
Mets-toi à la place du prêteur.
:::

:::recap refs=K26/1,K26/2 kp=PORT-501.C6:regles titre="Deux leviers de trop"
:::
