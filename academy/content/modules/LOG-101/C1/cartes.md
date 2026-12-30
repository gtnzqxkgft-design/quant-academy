## Un mois de stock {#S1}

:::mission ref=K01 kp=LOG-101.C1:jours retour=S2 titre="437 millions qui dorment"
Les entrepôts sont pleins. L'entreprise perd de l'argent. On te laisse choisir la première décision.
--- apres ---
Un an plus tard, il restait **78 millions de dollars** de stock : **six jours**. Fin 1998, **deux jours** dans ses usines. **Un stock se compte en jours, et c'est le délai qui le remplit.**
:::

:::predire ref=K02 kp=LOG-101.C1:cout titre="Cinq jours contre soixante"
Même ordinateur, même rue, deux façons d'acheter.
--- apres ---
Quand les prix baissent, **le stock le plus court achète le moins cher.** Chaque jour gagné est un rabais.
:::

## Le stock en jours {#S2}

:::estompe ref=K03 kp=LOG-101.C1:jours montrer=0 titre="900 000 € de vélos"
**L'idée** : combien de jours pourrait-on vendre sans rien racheter ?
--- etape but="Une journée de ventes" ---
L'année, coupée en 365.
--- etape but="Combien de journées en stock" ---
Le stock, coupé en journées.
--- etape but="Le bon diviseur" ---
Le stock est noté à son coût.
:::

:::exemple ref=K04/3 kp=LOG-101.C1:jours pourquoi_apres=1 titre="Six jours, pour de vrai"
240 000 € de stock. Dans l'année, les produits vendus ont coûté 14 600 000 €.
--- etape but="Un jour" ---
$14600000 \div 365 = 40000$ €.
--- etape but="Les jours" ---
$240000 \div 40000 = 6$ jours. Le camion d'aujourd'hui est vendu dans la semaine.
:::

:::carte ref=K05 kp=LOG-101.C1:jours titre="Un stock qui tourne"
Certains comptent en tours, toi en jours. C'est la même chose.
:::

:::carte ref=K06 kp=LOG-101.C1:jours titre="Deux ou dix millions"
Un chiffre rond, et tout le monde a un avis.
:::

:::piege ref=K07 kp=LOG-101.C1:jours confiance=oui titre="Vingt jours en moyenne"
Le tableau de bord est vert.
--- apres ---
Où regarder quand la moyenne est bonne ? **Aux deux bouts : ce qui manque demain, et ce qui dort depuis trois mois.**
:::

:::recap refs=P1,K04/1 kp=LOG-101.C1:jours titre="En jours"
:::

## Ce que coûte un stock {#S3}

:::classer ref=K12 kp=LOG-101.C1:cout titre="D'où vient ce coût ?"
Range chaque situation avec le coût qu'elle crée.
:::

:::carte ref=K08 kp=LOG-101.C1:cout titre="Le loyer du stock"
Il se paie même quand rien ne bouge.
:::

:::exemple ref=K09/3 kp=LOG-101.C1:cout pourquoi_apres=1 titre="Quatre semaines d'attente"
500 000 € de puces. Elles perdent 1 % de leur valeur de départ par semaine.
--- etape but="Une semaine" ---
$500000 \times 0.01 = 5000$ €.
--- etape but="Quatre semaines" ---
$4 \times 5000 = 20000$ €. Personne ne les a volés : ils ont fondu sur l'étagère.
:::

:::carte ref=K10 kp=LOG-101.C1:cout titre="Lequel vieillit le plus vite ?"
Deux mois de trop, pour trois produits très différents.
:::

:::carte ref=K11 kp=LOG-101.C1:cout titre="Ce que rapporte un jour en moins"
Un jour enlevé, c'est un petit loyer en moins, chaque année.
:::

:::piege ref=K13 kp=LOG-101.C1:cout confiance=oui titre="« Le stock, c'est de la richesse »"
Le comptable l'a bien écrit dans la colonne de ce que l'on possède.
--- apres ---
Quand un stock devient-il de l'argent ? **Le jour où un client paie, pas avant.** D'ici là, il coûte.
:::

:::recap refs=P2,K08/2 kp=LOG-101.C1:cout titre="Le coût"
:::

## Le délai fait le stock {#S4}

:::exemple ref=K14/3 kp=LOG-101.C1:delai pourquoi_apres=1 titre="Huit cents pièces par jour"
800 pièces entrent chaque jour. Chacune reste 5 jours.
--- etape but="Les pièces d'aujourd'hui" ---
800, qui viennent d'arriver.
--- etape but="Et celles d'avant" ---
Celles des quatre jours précédents sont encore là : $800 \times 5 = 4000$ pièces. **En cours = débit × délai.**
:::

:::estompe ref=K15 kp=LOG-101.C1:delai montrer=0 titre="Quinze jours, dont deux de travail"
**L'idée** : si tu connais deux des trois nombres, tu as le troisième.
--- etape but="Le délai" ---
Combien de journées de machines sont là ?
--- etape but="L'attente" ---
Tout ce qui n'est pas du travail.
--- etape but="Aller plus vite" ---
Garde le débit. Change ce qui est en cours.
:::

:::manipuler ref=K16 kp=LOG-101.C1:delai modele=fonction famille=affine m=25 p=0 x=0 x_min=0 x_max=40 x_pas=1 y_min=0 y_max=1000 nom_x="délai (jours)" nom_y="vélos en cours" niveau=500 sans=formule,racines masquer=antecedent titre="L'atelier se remplit"
Le trait marque la place disponible. Allonge le délai, jour après jour.
:::

:::carte ref=K17 kp=LOG-101.C1:delai titre="Plus de travail, plus vite ?"
Le chef lance tout, tout de suite.
:::

:::carte ref=K18 kp=LOG-101.C1:delai titre="Ce qui flotte sur la mer"
Une pièce en route est déjà payée, mais pas encore vendue.
:::

:::piege ref=K19 kp=LOG-101.C1:delai confiance=oui titre="« Chez nous, c'est différent »"
On te montre une pièce passée en deux jours, et une autre en quarante.
--- apres ---
Quand cette règle se trompe-t-elle ? **Quand il entre toujours plus de pièces qu'il n'en sort** : le stock gonfle, et aucune moyenne ne tient.
:::

:::recap refs=P3,K14/1 kp=LOG-101.C1:delai titre="Le délai"
:::

## L'argent libéré {#S5}

:::estompe ref=K24 kp=LOG-101.C1:liberer figure=trois montrer=0 titre="Apple, un an plus tard"
**L'idée** : ce qui n'est plus sur l'étagère est revenu à la banque.
--- etape but="Ce qui est parti" ---
Avant, moins après.
--- etape but="Un jour, en 1998" ---
Six jours valent 78 millions.
--- etape but="Le rapport" ---
Combien de fois 78 dans 437 ?
:::

:::carte ref=K20 kp=LOG-101.C1:liberer titre="Combien reviennent à la banque ?"
Des jours en moins, au prix d'un jour.
:::

:::manipuler ref=K22 kp=LOG-101.C1:liberer modele=fonction famille=affine m=15 p=0 x=0 x_min=0 x_max=30 x_pas=1 y_min=0 y_max=450 nom_x="jours de stock" nom_y="argent bloqué (k€)" niveau=90 sans=formule,racines masquer=antecedent titre="La limite de la banque"
Le trait marque ce que la banque accepte de payer. Au-dessus, c'est ton argent.
:::

:::exemple ref=K21/3 kp=LOG-101.C1:liberer pourquoi_apres=1 titre="Quand la croissance mange tout"
De 50 à 40 jours. Une journée coûtait 20 000 €. Les ventes grandissent de 25 %.
--- etape but="Avant" ---
$50 \times 20000 = 1000000$ €.
--- etape but="Après" ---
Une journée coûte 25 000 €. $40 \times 25000 = 1000000$ €. Dix jours de moins, et pas un euro libéré : une entreprise qui grandit doit réduire ses jours pour rester sur place.
:::

:::carte ref=K23 kp=LOG-101.C1:liberer titre="Et l'an prochain ?"
Le directeur a déjà écrit le même chiffre dans la colonne d'à côté.
:::

:::carte ref=K25 kp=LOG-101.C1:liberer titre="Trop près du bord"
Un jour de stock. Un camion en panne.
:::

:::piege ref=K26 kp=LOG-101.C1:liberer confiance=oui titre="« Apple l'a fait »"
L'exemple est vrai. L'objectif est écrit au tableau.
--- apres ---
Que copie-t-on d'une entreprise célèbre ? **Sa méthode, pas son chiffre.** Six jours est un résultat ; un délai plus court en est la cause.
:::

:::recap refs=P4,K20/2 kp=LOG-101.C1:liberer titre="L'argent"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=LOG-101.C1:jours titre="« Six jours, c'est-à-dire ? »"
On vérifie que tu comprends ce que tu calcules.
--- apres ---
Une phrase simple rassure plus qu'une formule : **« si l'on n'achetait plus rien, on tiendrait six jours. »**
:::

:::predire ref=K28 kp=LOG-101.C1:cout titre="« Pourquoi réduire ? »"
Pense au produit, pas seulement à l'argent.
--- apres ---
Donne la raison générale, puis celle du métier : **un téléphone vieillit, une vis non.**
:::

:::carte ref=K29 kp=LOG-101.C1:delai titre="« Et sans rupture ? »"
La question sépare ceux qui coupent de ceux qui comprennent.
:::

:::carte ref=K30 kp=LOG-101.C1:liberer titre="« Et alors ? »"
Un million libéré n'est pas encore une décision.
:::

:::recap refs=K09/1,K18/2 kp=LOG-101.C1:delai titre="Avant de partir"
:::
