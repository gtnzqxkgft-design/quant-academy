## Deux fins, c'est peu {#S1}

:::mission ref=K01 kp=FIN-301.C6:construire retour=S3 titre="Deux fins, c'est peu"
Une année de bourse ne se joue pas en un seul coup.
--- apres ---
En enchaînant de petits arbres, on donne un prix à des options qu'aucune formule simple ne sait traiter.
:::

:::predire ref=K02 kp=FIN-301.C6:construire titre="Plus vingt, moins vingt"
Réponds vite, puis vérifie avec un vrai calcul.
--- apres ---
C'est la clé de l'arbre : deux chemins différents se rejoignent au même endroit.
:::

## Dessiner l'arbre {#S2}

:::carte ref=K03/1 kp=FIN-301.C6:construire lire=def-arbre titre="Une étape, une multiplication"
Pas à pas, sans sauter d'étape.
:::

:::estompe ref=K04 kp=FIN-301.C6:construire montrer=0 titre="Trois arrivées"
**L'idée** : on multiplie autant de fois qu'il y a d'étapes.
--- etape but="Tout en haut" ---
$100 \times 1{,}1 \times 1{,}1 = 121$ €.
--- etape but="Au milieu" ---
$100 \times 1{,}1 \times 0{,}9 = 99$ €.
--- etape but="Tout en bas" ---
$100 \times 0{,}9 \times 0{,}9 = 81$ €.
:::

:::carte ref=K05/1 kp=FIN-301.C6:construire figure=arbre-forme titre="Compter les arrivées"
Voici un arbre de trois étapes. Le tien est plus long.
:::

:::manipuler modele=fonction famille=exponentielle u0=1 taux=1 x=0 x_min=0 x_max=11 x_pas=1 y_min=0 y_max=2200 nom_x="étapes" nom_y="chemins" niveau=1000 sans=formule masquer=antecedent lettre=n ref=K06 kp=FIN-301.C6:construire titre="L'explosion des chemins"
Ajoute des étapes une par une.
--- apres ---
Heureusement, les chemins se rejoignent : l'ordinateur ne calcule que les nœuds.
:::

:::carte ref=K07/1 kp=FIN-301.C6:construire titre="Arriver au milieu"
Compte d'abord les chemins, puis leur probabilité.
:::

:::recap refs=P1,K05/2 kp=FIN-301.C6:construire titre="Cours et arrivées"
:::

## Remonter vers aujourd'hui {#S3}

:::predire ref=K08 kp=FIN-301.C6:remonter titre="Par quel bout ?"
L'arbre des cours est rempli.
--- apres ---
On remplit donc la dernière colonne, puis on recule : c'est la **récurrence arrière**.
:::

:::estompe ref=K09 kp=FIN-301.C6:remonter figure=arbre-cours montrer=0 titre="Reculer deux fois"
**L'idée** : à chaque nœud, la moyenne des deux valeurs suivantes.
--- etape but="Le nœud à 120 €" ---
$(44 + 0) \div 2 = 22$ €.
--- etape but="Le nœud à 80 €" ---
Rien des deux côtés : 0 €.
--- etape but="Aujourd'hui" ---
$(22 + 0) \div 2 = 11$ €.
:::

:::exemple ref=K11/1 kp=FIN-301.C6:remonter pourquoi_apres=1 titre="Quand l'argent rapporte"
Exemple fictif : × 1,25 ou × 0,85 à chaque étape, taux d'une étape de 5 %.
--- etape but="La croissance sans risque" ---
$1{,}05$.
--- etape but="Sa place dans l'intervalle" ---
$1{,}05 - 0{,}85 = 0{,}20$, sur un écart total de $0{,}40$.
--- etape but="Le poids de la hausse" ---
$0{,}20 \div 0{,}40 = 0{,}5$.
:::

:::carte ref=K10/1 kp=FIN-301.C6:remonter lire=prop-remonter titre="Un nœud, deux gestes"
Mélanger, puis ramener à aujourd'hui.
:::

:::carte ref=K12/1 kp=FIN-301.C6:remonter titre="Le raccourci"
Quand on n'exerce pas en route, on peut sauter les étapes.
:::

:::carte ref=K26 kp=FIN-301.C6:remonter titre="Le programme, en cinq lignes"
C'est presque du Python.
:::

:::recap refs=P2,K10/2 kp=FIN-301.C6:remonter titre="Un nœud à la fois"
:::

## Suivre l'action pas à pas {#S4}

:::carte ref=K13/1 kp=FIN-301.C6:couvrir lire=prop-couvrir titre="La dose, à ce nœud"
Même recette qu'avec une seule période.
:::

:::predire ref=K14 kp=FIN-301.C6:couvrir titre="Le cours a bougé"
Une étape vient de passer.
--- apres ---
On appelle cela une couverture **dynamique** : elle se recalcule sans cesse.
:::

:::estompe ref=K15 kp=FIN-301.C6:couvrir montrer=0 titre="La journée d'un vendeur"
**L'idée** : l'écart entre les valeurs du call, divisé par l'écart entre les cours.
--- etape but="Au départ" ---
$15 \div 40 = 0{,}375$, pour 1 000 calls : 375 actions.
--- etape but="Après une hausse" ---
$30 \div 60 = 0{,}5$ : 500 actions.
--- etape but="Après une baisse" ---
Le call est mort : plus aucune action.
:::

:::piege ref=K16 kp=FIN-301.C6:couvrir confiance=oui titre="Acheter haut, vendre bas"
Un ami observe tes ordres, et il se moque.
--- apres ---
Vendre une option, c'est vendre ce service : suivre l'action, contre une somme connue d'avance.
:::

:::recap refs=P3,K13/2 kp=FIN-301.C6:couvrir titre="Deux écarts"
:::

## Exercer, ou attendre ? {#S5}

:::predire ref=K17 kp=FIN-301.C6:americaine titre="Le propriétaire décide"
L'option américaine ajoute un choix, à chaque nœud.
--- apres ---
Dans le programme, une seule ligne change : on garde le maximum des deux.
:::

:::classer ref=K18 kp=FIN-301.C6:americaine titre="Trois nœuds, trois décisions"
Compare ce que rapportent les deux choix.
:::

:::estompe ref=K19 kp=FIN-301.C6:americaine figure=arbre-put montrer=0 titre="Un put américain, en entier"
**L'idée** : à chaque nœud, calculer l'attente, puis la comparer à l'exercice.
--- etape but="Attendre, en bas" ---
$(0{,}75 \times 20 + 0{,}25 \times 60) \times 0{,}8 = 24$ €.
--- etape but="Choisir, en bas" ---
Exercer rapporte 40 € : on garde 40 €.
--- etape but="Aujourd'hui" ---
$(0{,}75 \times 4 + 0{,}25 \times 40) \times 0{,}8 = 10{,}40$ €.
:::

:::carte ref=K20/1 kp=FIN-301.C6:americaine lire=prop-americaine titre="Le prix de la liberté"
Deux contrats, une seule différence.
:::

:::piege ref=K21 kp=FIN-301.C6:americaine confiance=oui titre="Le raccourci, encore ?"
Il marchait si bien tout à l'heure.
--- apres ---
C'est pour cela que l'arbre reste utile : il s'arrête partout où l'on peut choisir.
:::

:::carte ref=K22 kp=FIN-301.C6:americaine titre="Et pour un call ?"
Souviens-toi du chapitre 4.
:::

:::recap refs=P4,K20/2 kp=FIN-301.C6:americaine titre="Le meilleur des deux"
:::

## Affiner {#S6}

:::predire ref=K24 kp=FIN-301.C6:affiner figure=convergence titre="Toujours plus d'étapes"
Chaque point est le prix du même call, avec une étape de plus.
--- apres ---
Avec quelques centaines d'étapes, le prix ne bouge presque plus. Un ordinateur les calcule en un instant.
:::

:::carte ref=K23/1 kp=FIN-301.C6:affiner lire=prop-agitation titre="Choisir la taille des pas"
Des étapes plus courtes, donc des mouvements plus petits. Mais de combien ?
:::

:::carte ref=K25/1 kp=FIN-301.C6:affiner titre="Revenir au point de départ"
Un choix pratique pour bien centrer l'arbre.
:::

:::recap refs=P5,K23/2 kp=FIN-301.C6:affiner titre="La racine du temps"
:::

## Comme un quant {#S7}

:::carte ref=K27/1 kp=FIN-301.C6:americaine titre="Tout dans un seul nœud"
Choisis d'abord en bas. Calcule ensuite.
:::

:::carte ref=K28/1 kp=FIN-301.C6:remonter titre="Payé au milieu"
Un contrat inventé, un raisonnement connu.
:::

:::carte ref=K29/1 kp=FIN-301.C6:americaine titre="Pourquoi ne plus attendre"
Quand on est sûr de vendre, attendre a un coût.
:::

:::piege ref=K30 kp=FIN-301.C6:affiner confiance=oui titre="Le plus haut du chemin"
Deux chemins se rejoignent. Leur histoire aussi ?
--- apres ---
Ces options « à mémoire » demandent d'autres outils, comme les simulations.
:::

:::carte ref=K31 kp=FIN-301.C6:affiner titre="La question qui départage"
Un recruteur te la posera peut-être.
:::

:::recap refs=K27/2,K28/2,K29/2 kp=FIN-301.C6:americaine titre="Trois calculs de quant"
:::
