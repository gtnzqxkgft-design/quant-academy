## Cinquante actions, un nombre {#S1}

:::mission ref=K01 kp=QUANT-401.C5:composantes retour=S6 titre="Un seul nombre par jour"
Que font presque toutes les actions, un même jour ?
--- apres ---
Cette fois, on ne choisit aucun facteur : on laisse les **données** les trouver. C'est puissant, et facile à mal lire.
:::

:::predire ref=K02 kp=QUANT-401.C5:composantes titre="Six, trois, un"
Rapporte au total.
--- apres ---
Une composante se juge à sa part de la variance totale.
:::

## Trouver les grands axes {#S2}

:::classer ref=K03 kp=QUANT-401.C5:composantes titre="Importance ou recette ?"
Un nombre seul, ou un nombre par action.
:::

:::estompe ref=K04 kp=QUANT-401.C5:composantes montrer=0 figure=axes titre="Deux actions, deux axes"
**L'idée** : remplacer deux actions liées par deux axes sans lien.
--- etape but="Le grand axe" ---
Ce qu'elles ont en commun.
--- etape but="Le total" ---
Rien ne se perd.
--- etape but="La part" ---
Le grand axe, rapporté au total.
:::

:::manipuler ref=K13 kp=QUANT-401.C5:composantes modele=fonction famille=affine m=50 p=50 x=0 x_min=0 x_max=1 x_pas=0.1 niveau=80 y_min=0 y_max=105 nom_x="corrélation" nom_y="part du 1er axe" unite_y=% sans=formule,racines masquer=antecedent titre="Resserre les deux actions"
Augmente la corrélation, cran par cran.
:::

:::piege ref=K05 kp=QUANT-401.C5:composantes confiance=oui titre="L'action qui crie"
Que cherche l'ACP, exactement ?
--- apres ---
Une composante trouvée sans préparation est-elle « le marché » ? Vérifie d'abord que chaque série a la même échelle.
:::

:::carte ref=K06 kp=QUANT-401.C5:composantes titre="La part cumulée"
Chaque composante s'ajoute aux précédentes.
:::

:::recap refs=P1,K07/1 kp=QUANT-401.C5:composantes titre="Deux parts"
:::

## Lire une composante {#S3}

:::estompe ref=K08 kp=QUANT-401.C5:lecture montrer=0 titre="Niveau, pente, courbure"
**L'idée** : trois mouvements simples au lieu de trois taux.
--- etape but="Tout monte" ---
Une moyenne.
--- etape but="Un bout monte plus" ---
Une différence.
--- etape but="Le milieu se bombe" ---
Le milieu contre les deux bouts.
:::

:::carte ref=K10 kp=QUANT-401.C5:lecture titre="Que des signes moins"
Un axe a-t-il un avant et un arrière ?
:::

:::carte ref=K14 kp=QUANT-401.C5:lecture titre="Trouver le grand axe"
Même direction, longueur 1.
:::

:::piege ref=K12 kp=QUANT-401.C5:lecture confiance=oui titre="Un beau nom"
Qui a donné ce nom, l'ordinateur ou l'analyste ?
--- apres ---
Un nom convaincant prouve-t-il quelque chose ? Il faut le tester, avec les taux eux-mêmes par exemple.
:::

:::carte ref=K26 kp=QUANT-401.C5:lecture titre="Se protéger d'une composante"
À quoi ressemblent ses poids ?
:::

:::recap refs=P2,K09/1 kp=QUANT-401.C5:lecture titre="Deux scores"
:::

## Signal ou bruit ? {#S4}

:::predire ref=K15 kp=QUANT-401.C5:choix titre="Cent séries au hasard"
Que fabrique le hasard quand on a peu de mois ?
--- apres ---
Même sans facteur, l'ACP trouve toujours une « première composante ».
:::

:::estompe ref=K16 kp=QUANT-401.C5:choix montrer=0 titre="Un seuil pour le bruit"
**L'idée** : comparer à ce que donnerait le hasard.
--- etape but="La racine" ---
Actions ÷ mois.
--- etape but="Le seuil" ---
Ajoute 1, puis mets au carré.
--- etape but="Le tri" ---
Compte celles qui dépassent.
:::

:::piege ref=K18 kp=QUANT-401.C5:choix confiance=oui figure=eboulis titre="Cent pour cent"
À quoi sert un résumé aussi long que le texte ?
--- apres ---
Expliquer 100 %, est-ce mieux ? Non : on garde alors tout le bruit.
:::

:::carte ref=K19 kp=QUANT-401.C5:choix titre="Plus d'actions que de jours"
Combien de points pour combien de directions ?
:::

:::recap refs=P3,K17/1 kp=QUANT-401.C5:choix titre="Deux seuils"
:::

## Ce que l'ACP ne dit pas {#S5}

:::predire ref=K20 kp=QUANT-401.C5:stabilite titre="Quand tout le monde vend"
Que deviennent les corrélations ?
--- apres ---
Les composantes bougent avec l'époque : on les recalcule, et on les compare.
:::

:::carte ref=K25 kp=QUANT-401.C5:stabilite lire=def-acp titre="Dans l'ordre"
Préparer, calculer, vérifier.
:::

:::carte ref=K21 kp=QUANT-401.C5:stabilite titre="Se ressemblent-elles ?"
Pense au signe arbitraire.
:::

:::carte ref=K23 kp=QUANT-401.C5:stabilite titre="Bouger n'est pas rapporter"
Que regarde une matrice de corrélation ?
:::

:::recap refs=P4,K22/1 kp=QUANT-401.C5:stabilite titre="Avant, après"
:::

## Comme en entretien {#S6}

:::classer ref=K24 kp=QUANT-401.C5:stabilite titre="Tri ou ACP ?"
Qui choisit, toi ou les données ?
:::

:::exemple ref=K28/1 kp=QUANT-401.C5:composantes pourquoi_apres=1 titre="De la part à la corrélation"
Quatre actions. La première composante explique 55 %.
--- etape but="La valeur propre" ---
$0{,}55 \times 4 = 2{,}2$.
--- etape but="Ce qui dépasse 1" ---
$2{,}2 - 1 = 1{,}2$.
--- etape but="La corrélation" ---
$1{,}2 \div 3 = 0{,}4$.
:::

:::carte ref=K30 kp=QUANT-401.C5:stabilite titre="Deux jumelles instables"
Quel est le grand axe d'un cercle ?
:::

:::carte ref=K29 kp=QUANT-401.C5:stabilite titre="Quatre-vingt-quinze pour cent"
Prix, ou rendements ?
:::

:::carte ref=K27 kp=QUANT-401.C5:stabilite titre="Ce qui reste"
Que reste-t-il quand on a retiré tout ce qui est commun ?
:::

:::recap refs=K11/1,K11/2 kp=QUANT-401.C5:composantes titre="Parts de variance"
:::
