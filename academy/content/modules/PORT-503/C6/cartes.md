## Un chiffre exact qui trompe {#S1}

:::mission ref=K01 kp=PORT-503.C6:tromperie retour=S6 figure=creux titre="« +60 % »"
Suis la courbe depuis le premier jour.
--- apres ---
On peut tromper avec des nombres exacts : il suffit de choisir la date, les comptes ou l'échelle. Des normes existent pour l'empêcher.
:::

:::predire ref=K02 kp=PORT-503.C6:rapport titre="Avant ou après les frais ?"
Que touche vraiment le client ?
--- apres ---
**Brut** : avant frais. **Net** : après frais. On précise toujours lequel.
:::

## Montrer tout le monde {#S2}

:::piege ref=K03 kp=PORT-503.C6:composite confiance=oui titre="Le meilleur compte"
Mets-toi à la place du prochain client.
--- apres ---
Un vrai compte est-il un exemple honnête ? Pas quand on l'a choisi pour son résultat.
:::

:::estompe ref=K04 kp=PORT-503.C6:composite montrer=0 titre="Trois comptes, un seul chiffre"
**L'idée** : le gros compte pèse plus.
--- etape but="Les gains" ---
En millions d'euros, compte par compte.
--- etape but="Le composite" ---
Rapporte au total investi.
:::

:::carte ref=K06 kp=PORT-503.C6:composite lire=def-composite titre="Le composite, en Python"
Que pèse chaque compte ?
:::

:::classer ref=K08 kp=PORT-503.C6:composite titre="Dedans ou dehors ?"
Réel, payant, géré librement.
:::

:::recap refs=P1,K07/1 kp=PORT-503.C6:composite titre="Deux composites"
:::

## Écrire un rapport honnête {#S3}

:::predire ref=K09 kp=PORT-503.C6:rapport titre="Trois mois, puis dix-sept pour cent"
Qu'a-t-il vraiment vécu ?
--- apres ---
**Annualiser**, c'est prolonger. En dessous d'un an, on prolonge ce qui n'a pas eu lieu.
:::

:::estompe ref=K10 kp=PORT-503.C6:rapport montrer=0 titre="Total et rythme annuel"
**L'idée** : une puissance dans un sens, une racine dans l'autre.
--- etape but="En euros" ---
Trois fois le même coefficient.
--- etape but="En pourcentage" ---
Compare avec le départ.
--- etape but="Le retour" ---
Une racine cubique.
:::

:::piege ref=K11 kp=PORT-503.C6:rapport confiance=oui titre="Écrit en petit"
Qui paie les frais ?
--- apres ---
« 9 % par an » est-il un mensonge ? Non, mais ce n'est pas ce que touche le client.
:::

:::manipuler ref=K19 kp=PORT-503.C6:rapport modele=fonction famille=affine m=-1 p=10 x=0 x_min=0 x_max=3 x_pas=0.5 niveau=8.5 y_min=0 y_max=11 nom_x="frais (%)" nom_y="rendement net" unite_y=% sans=formule,racines masquer=antecedent titre="Quand les frais mangent l'avance"
Augmente les frais, cran par cran.
:::

:::carte ref=K14 kp=PORT-503.C6:rapport titre="Combien d'années ?"
On ne choisit pas ses années.
:::

:::recap refs=P2,K12/1 kp=PORT-503.C6:rapport titre="Rythme et frais"
:::

## Repérer la tromperie {#S4}

:::predire ref=K16 kp=PORT-503.C6:tromperie figure=axe titre="Deux barres"
Regarde où commence l'axe.
--- apres ---
Le dessin dit « trois fois plus », les nombres disent « 2 % de plus ».
:::

:::piege ref=K17 kp=PORT-503.C6:tromperie confiance=oui titre="Quinze ans, vraiment ?"
Compare les deux dates.
--- apres ---
Une simulation est-elle un résultat ? Non : personne n'a gagné ni perdu cet argent.
:::

:::classer ref=K18 kp=PORT-503.C6:tromperie titre="Trois façons de choisir"
La date, les comptes, ou l'invention.
:::

:::carte ref=K26 kp=PORT-503.C6:tromperie titre="« C'est exact, non ? »"
Que croira celui qui lit vite ?
:::

:::recap refs=P3,K20/1 kp=PORT-503.C6:tromperie titre="Depuis le creux"
:::

## Lire comme un client {#S5}

:::carte ref=K13 kp=PORT-503.C6:lecture titre="Dix belles années"
Belles, par rapport à quoi ?
:::

:::estompe ref=K21 kp=PORT-503.C6:lecture montrer=0 titre="Trois années, une ligne"
**L'idée** : composer le fonds, puis comparer.
--- etape but="Le coefficient" ---
Trois multiplications.
--- etape but="Le total" ---
Retire la somme de départ.
--- etape but="L'avance" ---
Fonds moins indice.
:::

:::carte ref=K22 kp=PORT-503.C6:lecture titre="Le rythme annuel, en Python"
Quelle racine pour autant d'années ?
:::

:::carte ref=K25 kp=PORT-503.C6:lecture titre="Construire le tableau"
Des comptes jusqu'à l'indice.
:::

:::recap refs=P4,K23/1 kp=PORT-503.C6:lecture titre="Deux totaux"
:::

## Comme en entretien {#S6}

:::estompe ref=K15 kp=PORT-503.C6:rapport montrer=0 titre="Deux sortes de frais"
**L'idée** : la commission se prend sur ce qui reste.
--- etape but="Les frais fixes" ---
D'abord.
--- etape but="La commission" ---
20 % du reste.
--- etape but="Le client" ---
Ce qui n'est pas parti.
:::

:::carte ref=K27 kp=PORT-503.C6:composite titre="Une moyenne qui cache"
Regarde le compte le plus malchanceux.
:::

:::carte ref=K28 kp=PORT-503.C6:composite titre="Un passé dans les valises"
À qui appartient un résultat ?
:::

:::carte ref=K24 kp=PORT-503.C6:lecture titre="La phrase que tout le monde saute"
Que dit-elle, et que ne dit-elle pas ?
:::

:::exemple ref=K29/1 kp=PORT-503.C6:rapport pourquoi_apres=1 titre="Du brut au net"
Gain brut : 18 points. Frais fixes : 2. Commission : 20 % du reste.
--- etape but="Après les frais fixes" ---
16 points.
--- etape but="La commission" ---
$0{,}2 \times 16 = 3{,}2$.
--- etape but="Le client" ---
12,8 points, sur 18.
:::

:::carte ref=K30 kp=PORT-503.C6:rapport titre="Deux points, trente ans"
Que rapportait l'argent parti en frais ?
:::

:::recap refs=K20/2,K20/3 kp=PORT-503.C6:tromperie titre="Deux publicités"
:::
