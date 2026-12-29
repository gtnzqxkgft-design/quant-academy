## Neuf euros pour attendre {#S1}

:::mission ref=K01 kp=FIN-208.C2:decider retour=S4 titre="Neuf euros pour attendre"
Même blé, même acheteur, trois mois plus tard.
--- apres ---
Le blé de demain a son prix dès aujourd'hui. Le négociant le compare à ce que l'attente lui coûte, puis il décide.
:::

:::predire ref=K02 kp=FIN-208.C2:courbe figure=courbe-monte titre="Quatre dates, quatre prix"
Le même blé, à quatre dates de livraison.
--- apres ---
C'est une **courbe à terme** : tous ces prix existent aujourd'hui, et l'on peut signer pour chacun d'eux.
:::

## Lire la courbe {#S2}

:::classer ref=K03 kp=FIN-208.C2:courbe titre="Trois formes"
De la livraison la plus proche à la plus lointaine.
:::

:::carte ref=K04/1 kp=FIN-208.C2:courbe lire=def-courbe titre="L'écart entre deux dates"
C'est le nombre que le négociant regarde en premier.
:::

:::exemple ref=K05/1 kp=FIN-208.C2:courbe pourquoi_apres=1 titre="Payé au mois"
Blé à 230 € aujourd'hui, à 242 € dans trois mois.
--- etape but="L'écart" ---
$242 - 230 = 12$ €.
--- etape but="Par mois" ---
$12 \div 3 = 4$ € par mois d'attente.
:::

:::piege ref=K06 kp=FIN-208.C2:courbe confiance=oui titre="Une journée noire"
Tous les prix tombent ensemble.
--- apres ---
Le niveau des prix et la forme de la courbe racontent deux histoires différentes.
:::

:::recap refs=P1,K04/2 kp=FIN-208.C2:courbe titre="Lointain moins proche"
:::

## Ce que coûte l'attente {#S3}

:::estompe ref=K07 kp=FIN-208.C2:porter montrer=0 titre="Trois mois au silo"
**L'idée** : le blé attend, et ton argent aussi.
--- etape but="Le silo" ---
$3 \times 1{,}50 = 4{,}50$ €.
--- etape but="L'argent" ---
$5$ % de 200 € par an, donc $10 \div 4 = 2{,}50$ €.
--- etape but="Le total" ---
$4{,}50 + 2{,}50 = 7$ €.
:::

:::carte ref=K08/1 kp=FIN-208.C2:porter lire=def-attente titre="À toi de compter"
Deux coûts, une seule durée.
:::

:::piege ref=K09 kp=FIN-208.C2:porter confiance=oui titre="Sans banque, sans intérêts ?"
Il paie tout avec son argent.
--- apres ---
On parle de **coût d'opportunité** : ce que l'on ne gagne pas, parce que l'argent est occupé ailleurs.
:::

:::carte ref=K10/1 kp=FIN-208.C2:porter titre="Le grain qui disparaît"
Un silo n'est pas un coffre-fort : le grain sèche, et les souris existent.
:::

:::recap refs=P2,K08/2 kp=FIN-208.C2:porter titre="Le coût de l'attente"
:::

## Vendre, ou stocker ? {#S4}

:::predire ref=K11 kp=FIN-208.C2:decider titre="Neuf contre sept"
Le marché paie 9 €. L'attente en coûte 7.
--- apres ---
Le prix de vente est signé le premier jour. C'est ce qui sépare le négociant du joueur.
:::

:::estompe ref=K12 kp=FIN-208.C2:decider montrer=0 titre="Un seul nombre décide"
**L'idée** : ce que le marché paie, moins ce que l'attente coûte.
--- etape but="Écart de 9 €" ---
$9 - 7 = 2$ € de gain.
--- etape but="Écart de 6 €" ---
$6 - 7 = -1$ € : on vend tout de suite.
--- etape but="Le point d'équilibre" ---
Un écart égal au coût : 7 €.
:::

:::carte ref=K13 kp=FIN-208.C2:decider lire=met-stocker titre="Deux mois, ou quatre ?"
Compare les gains, date par date.
:::

:::manipuler modele=fonction famille=affine m=0.5 p=4.5 x=0 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=12 nom_x="taux annuel, en %" nom_y="coût, en €" niveau=7.5 sans=formule,racines masquer=antecedent ref=K14 kp=FIN-208.C2:decider titre="Quand les taux montent"
Augmente le taux, et surveille le coût de l'attente.
--- apres ---
Une décision de banque centrale peut donc vider des silos à l'autre bout du monde.
:::

:::recap refs=P3,K15/1 kp=FIN-208.C2:decider titre="Le résultat du silo"
:::

## Quand la courbe descend {#S5}

:::predire ref=K16 kp=FIN-208.C2:deport titre="Avril, silos presque vides"
Le blé immédiat est le plus cher de tous.
--- apres ---
Un marché en **déport** est un marché pressé : il demande de vider les silos.
:::

:::classer ref=K17 kp=FIN-208.C2:deport titre="Trop de blé, ou pas assez ?"
Demande-toi ce qui devient rare.
:::

:::carte ref=K18 kp=FIN-208.C2:deport lire=prop-limite titre="Trente euros pour attendre"
Un écart énorme, et des silos libres.
:::

:::piege ref=K19 kp=FIN-208.C2:deport confiance=oui titre="Et dans l'autre sens ?"
Trente euros aussi, mais la courbe descend.
--- apres ---
C'est une différence profonde entre une matière première et l'or, que l'on trouve toujours en stock.
:::

:::carte ref=K20/1 kp=FIN-208.C2:deport titre="Le prix de la tranquillité"
Un moulin à l'arrêt coûte bien plus cher qu'une tonne de blé.
:::

:::recap refs=P4,K20/2 kp=FIN-208.C2:deport titre="Une courbe pressée"
:::

## Un prix n'est pas une prévision {#S6}

:::piege ref=K21 kp=FIN-208.C2:prevision confiance=oui titre="Le titre du journal"
Lis-le comme un négociant.
--- apres ---
Pour un produit que l'on stocke facilement, la courbe parle du présent : combien de blé, combien de place, quel taux.
:::

:::estompe ref=K22 kp=FIN-208.C2:prevision montrer=0 titre="Deux métiers, un seul silo"
**L'idée** : le prix de vente est-il signé, ou espéré ?
--- etape but="Vendu à terme" ---
$209 - 200 - 7 = 2$ €.
--- etape but="Rien de vendu" ---
$190 - 200 - 7 = -17$ €.
--- etape but="Si le blé monte" ---
Le second gagne davantage. Il a pris un pari.
:::

:::carte ref=K23/1 kp=FIN-208.C2:prevision lire=prop-prevision titre="Avoir raison ne suffit pas"
Tu prévois une hausse, et elle arrive.
:::

:::carte ref=K24 kp=FIN-208.C2:prevision titre="Le fonds qui fond"
Rien ne bouge, sauf les échéances.
:::

:::recap refs=P5,K23/2 kp=FIN-208.C2:prevision titre="Battre la courbe"
:::

## Comme en entretien {#S7}

:::carte ref=K25 kp=FIN-208.C2:decider titre="La décision, étape par étape"
L'ordre compte plus que le calcul.
:::

:::carte ref=K28 kp=FIN-208.C2:courbe figure=courbe-marche titre="La marche d'escalier"
Une courbe étrange, que tous les négociants connaissent.
:::

:::carte ref=K26 kp=FIN-208.C2:decider titre="Louer un silo entier"
Un loyer fixe, et une question de remplissage.
:::

:::carte ref=K27/1 kp=FIN-208.C2:decider titre="Le taux caché dans la courbe"
Le calcul à l'envers, très demandé.
:::

:::carte ref=K30 kp=FIN-208.C2:decider titre="La réponse en une phrase"
Courte, exacte, et sans pari.
:::

:::recap refs=K29/1,K27/2,K15/2 kp=FIN-208.C2:decider titre="Trois décisions"
:::
