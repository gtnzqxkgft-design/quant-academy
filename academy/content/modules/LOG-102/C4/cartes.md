## Cinquante tables pour un hôtel {#S1}

:::mission ref=K01 kp=LOG-102.C4:eclater retour=S2 titre="Combien de vis ?"
Le client parle de tables. Le fournisseur, lui, attend un nombre de vis.
--- apres ---
**Une table finie cache des dizaines de pièces.** On part de ce que le client demande, et on descend.
:::

:::predire ref=K02 kp=LOG-102.C4:donnees titre="L'écran et l'étagère"
Quelqu'un a pris un carton, un vendredi, sans le noter.
--- apres ---
**Un calcul exact sur un stock faux donne une commande fausse.** On apprend d'abord le calcul, puis à s'en méfier.
:::

## De la table à la vis {#S2}

:::estompe ref=K03 kp=LOG-102.C4:eclater montrer=0 titre="Trois étages"
**L'idée** : descendre un étage à la fois.
--- etape but="Les pieds" ---
Combien par table ?
--- etape but="Les vis" ---
Combien par pied ?
--- etape but="Une seule table" ---
Le même calcul, pour une.
:::

:::carte ref=K05 kp=LOG-102.C4:eclater figure=recette titre="La recette d'une table"
Chaque étage dépend de celui du dessus.
:::

:::exemple ref=K04/3 kp=LOG-102.C4:eclater pourquoi_apres=1 titre="Vingt-cinq produits"
4 blocs par produit, 6 pièces par bloc.
--- etape but="Les blocs" ---
$25 \times 4 = 100$.
--- etape but="Les pièces" ---
$100 \times 6 = 600$. Les étages se multiplient.
:::

:::classer ref=K06 kp=LOG-102.C4:eclater titre="Prévoir ou calculer"
L'un comporte du hasard. L'autre, non.
:::

:::piege ref=K07 kp=LOG-102.C4:eclater confiance=oui titre="Chacun ses vis"
Deux bons de commande, le même numéro de vis en bas.
--- apres ---
Dans quel ordre calculer quand une pièce sert partout ? **On finit tous les produits du dessus, puis on additionne**, et on ne commande qu'une fois.
:::

:::recap refs=P1,K04/1 kp=LOG-102.C4:eclater titre="Descendre"
:::

## Retirer ce que l'on a {#S3}

:::estompe ref=K08 kp=LOG-102.C4:net montrer=0 titre="Dix tables sont déjà là"
**L'idée** : à chaque étage, retirer le stock avant de descendre.
--- etape but="Les tables" ---
Combien en reste-t-il à faire ?
--- etape but="Les pieds" ---
Pour ces tables-là seulement, moins les pieds montés.
--- etape but="Les vis" ---
Pour ces pieds-là seulement, moins la boîte.
:::

:::carte ref=K10 kp=LOG-102.C4:net titre="Pourquoi étage par étage"
Retourne une table finie, et regarde dessous.
:::

:::exemple ref=K09/3 kp=LOG-102.C4:net pourquoi_apres=1 titre="Deux cents vélos"
50 sont prêts. 120 roues attendent.
--- etape but="Les vélos à faire" ---
$200 - 50 = 150$.
--- etape but="Les roues" ---
$150 \times 2 - 120 = 180$ roues.
:::

:::carte ref=K11 kp=LOG-102.C4:net titre="Ce qu'un produit fini t'évite"
Il a déjà mangé ses pièces.
:::

:::carte ref=K12 kp=LOG-102.C4:net titre="Trente de trop"
Le tableau affiche un nombre avec un signe moins.
:::

:::piege ref=K13 kp=LOG-102.C4:net confiance=oui titre="On sera tranquilles"
La boîte n'est pas chère, la place ne manque pas.
--- apres ---
Quand a-t-on le droit d'en prendre plus ? **Quand on l'a décidé** : une réserve écrite, avec son coût, plutôt qu'une habitude.
:::

:::recap refs=P2,K09/1 kp=LOG-102.C4:net titre="Moins le stock"
:::

## Remonter le temps {#S4}

:::estompe ref=K14 kp=LOG-102.C4:delais montrer=0 titre="De la livraison à la vis"
**L'idée** : partir de la date du client, et reculer.
--- etape but="Le montage" ---
Il se termine la semaine de la livraison.
--- etape but="Les pieds" ---
Ils doivent être prêts quand le montage commence.
--- etape but="Les vis" ---
Elles doivent être là quand les pieds commencent.
:::

:::exemple ref=K15/3 kp=LOG-102.C4:delais pourquoi_apres=1 titre="Dix-sept semaines"
Livraison en semaine 30. Étapes de 8, 6 et 3 semaines.
--- etape but="La durée" ---
$8 + 6 + 3 = 17$ semaines.
--- etape but="Le départ" ---
$30 - 17 = 13$ : on commence en semaine 13.
:::

:::manipuler ref=K16 kp=LOG-102.C4:delais modele=fonction famille=affine m=-1 p=7 niveau=2 x=0 x_min=0 x_max=7 x_pas=1 y_min=0 y_max=8 nom_x="délai (semaines)" nom_y="semaine de commande" sans=formule,racines masquer=antecedent titre="Jusqu'où attendre ?"
Plus le délai est long, plus il faut commander tôt.
:::

:::carte ref=K17 kp=LOG-102.C4:delais titre="Le plateau ou les pieds"
Ils arrivent ensemble à l'atelier de montage.
:::

:::carte ref=K18 kp=LOG-102.C4:delais titre="La toute première commande"
Deux chemins, une seule date de fin.
:::

:::piege ref=K19 kp=LOG-102.C4:delais confiance=oui titre="Une semaine trop tard"
La case du planning est déjà rouge.
--- apres ---
Où chercher une semaine ? **Sur le chemin le plus long seulement.** Raccourcir une autre étape ne change pas la date.
:::

:::recap refs=P3,K15/2 kp=LOG-102.C4:delais titre="À rebours"
:::

## Quand l'écran se trompe {#S5}

:::estompe ref=K20 kp=LOG-102.C4:donnees montrer=0 titre="Cent soixante vis de trop"
**L'idée** : suivre le logiciel, puis suivre l'atelier.
--- etape but="Le logiciel" ---
Il commande ce qui manque, selon lui.
--- etape but="L'atelier" ---
Il pose ce qu'il a vraiment.
--- etape but="Les clients" ---
Combien de tables ne partent pas ?
:::

:::classer ref=K23 kp=LOG-102.C4:donnees titre="Quelle donnée ment ?"
Le symptôme ne suffit pas. Cherche la source.
:::

:::carte ref=K21 kp=LOG-102.C4:donnees titre="Vendues par boîtes"
Le fournisseur n'ouvre pas les boîtes.
:::

:::exemple ref=K24/3 kp=LOG-102.C4:donnees pourquoi_apres=1 titre="Quatre vis sur cent"
Il faut 480 vis bonnes. L'atelier en perd 4 %.
--- etape but="La part de bonnes" ---
96 sur 100.
--- etape but="La commande" ---
$480 \div 0.96 = 500$. Vérifie : 4 % de 500 font 20, il en reste 480.
:::

:::carte ref=K22 kp=LOG-102.C4:donnees titre="Le plan qui bouge la nuit"
Le chef d'atelier a trois feuilles différentes dans la poche.
:::

:::carte ref=K25 kp=LOG-102.C4:donnees titre="La vis et le moteur"
Ton temps aussi a un prix.
:::

:::piege ref=K26 kp=LOG-102.C4:donnees confiance=oui titre="C'est l'ordinateur"
La phrase arrête souvent la discussion.
--- apres ---
Quelle question la relance ? **« Avec quelles données ? »** Puis va compter une étagère.
:::

:::recap refs=P4,K24/1 kp=LOG-102.C4:donnees titre="Vérifier"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=LOG-102.C4:eclater titre="« Prévoir ou calculer ? »"
Prends l'objet le plus proche de toi comme exemple.
--- apres ---
**La table se prévoit, la vis se calcule.** Une phrase courte, facile à retenir pour celui qui t'écoute.
:::

:::predire ref=K28 kp=LOG-102.C4:net titre="« Trop de vis »"
Tous les mois, le même carton en trop.
--- apres ---
Une erreur qui revient chaque mois a **une cause fixe** : un étage, une recette, un réglage.
:::

:::carte ref=K29 kp=LOG-102.C4:delais titre="« Deux semaines plus tôt »"
Il veut une méthode, pas un oui.
:::

:::carte ref=K30 kp=LOG-102.C4:donnees titre="« Plus personne n'y croit »"
Commence petit, et visible.
:::

:::recap refs=K11/2,K21/2 kp=LOG-102.C4:donnees titre="Avant de partir"
:::
