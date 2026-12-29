## Classer pour comparer {#S1}

:::mission ref=K01 kp=QUANT-401.C3:tri retour=S6 titre="Une rumeur à vérifier"
Il te faut une règle que n'importe qui puisse refaire.
--- apres ---
Un facteur, c'est un **tri** : acheter un bout du classement, vendre l'autre. Le plus dur est de ne pas tricher avec les dates.
:::

:::predire ref=K02 kp=QUANT-401.C3:tri titre="Acheter un bout, vendre l'autre"
Que se passe-t-il quand un titre vendu monte ?
--- apres ---
Rendement du facteur = groupe acheté − groupe vendu.
:::

## Former les deux groupes {#S2}

:::classer ref=K03 kp=QUANT-401.C3:tri titre="Quel côté ?"
Un seul côté s'achète.
:::

:::carte ref=K30 kp=QUANT-401.C3:tri figure=tri titre="Pourquoi vendre aussi ?"
Imagine un jour où tout monte.
:::

:::estompe ref=K04 kp=QUANT-401.C3:tri montrer=0 titre="Cinq actions, un facteur"
**L'idée** : trier sur le ratio, mesurer le rendement.
--- etape but="Le haut" ---
Les deux plus grands ratios.
--- etape but="Le bas" ---
Les deux plus petits.
--- etape but="Le facteur" ---
Une différence.
:::

:::piege ref=K05 kp=QUANT-401.C3:tri confiance=oui titre="Trois euros l'action"
Bon marché, par rapport à quoi ?
--- apres ---
Un petit prix est-il un bon prix ? Il faut le rapporter à ce que l'on achète.
:::

:::carte ref=K06 kp=QUANT-401.C3:tri lire=def-facteur titre="Le tri, en Python"
Où sont les plus grands, après `sorted` ?
:::

:::recap refs=P1,K07/1 kp=QUANT-401.C3:tri titre="Deux facteurs"
:::

## La prime {#S3}

:::estompe ref=K08 kp=QUANT-401.C3:prime montrer=0 titre="Douze ans de facteur"
**L'idée** : une moyenne, puis sa précision.
--- etape but="À l'année" ---
Un gain s'additionne.
--- etape but="L'erreur" ---
Volatilité ÷ racine du nombre de mois.
--- etape but="Le verdict" ---
Compte la prime en erreurs types.
:::

:::exemple ref=K09/1 kp=QUANT-401.C3:prime pourquoi_apres=1 titre="Trente-trois ans de données"
Prime de 0,3 % par mois, volatilité de 3 %, sur 400 mois.
--- etape but="La racine" ---
$\sqrt{400} = 20$.
--- etape but="L'erreur type" ---
$3 \div 20 = 0{,}15$ %.
--- etape but="La statistique" ---
$0{,}3 \div 0{,}15 = 2$ : tout juste visible.
:::

:::carte ref=K10 kp=QUANT-401.C3:prime titre="Cent contre cent"
Compte en risque, pas en euros.
:::

:::piege ref=K12 kp=QUANT-401.C3:prime confiance=oui titre="Une décennie perdue"
Calcule l'erreur type sur dix ans.
--- apres ---
Dix ans suffisent-ils pour enterrer une prime ? Non, ni pour la confirmer.
:::

:::carte ref=K14 kp=QUANT-401.C3:prime titre="La statistique, en Python"
Que vaut l'erreur type d'une moyenne ?
:::

:::recap refs=P2,K11/1 kp=QUANT-401.C3:prime titre="Précision et bêta"
:::

## Ne pas lire l'avenir {#S4}

:::predire ref=K15 kp=QUANT-401.C3:dates titre="Le 31 décembre"
Qui a lu ces comptes ce jour-là ?
--- apres ---
On ne trie qu'avec ce qui est déjà **publié**. Beaucoup d'études attendent six mois après la clôture.
:::

:::carte ref=K16 kp=QUANT-401.C3:dates titre="Dans l'ordre"
Le rendement se mesure en dernier.
:::

:::carte ref=K20 kp=QUANT-401.C3:dates figure=calendrier titre="Le dernier chiffre connu"
Deux dates par compte : une seule compte.
:::

:::piege ref=K18 kp=QUANT-401.C3:dates confiance=oui titre="Des comptes plus justes"
Mets-toi à la place de l'investisseur d'alors.
--- apres ---
Une donnée corrigée est-elle meilleure ? Pas pour rejouer le passé.
:::

:::predire ref=K19 kp=QUANT-401.C3:dates titre="Les sociétés disparues"
De quel côté du tri étaient-elles ?
--- apres ---
Il faut garder les sociétés disparues, avec leur dernier rendement, souvent terrible.
:::

:::recap refs=P3,K17/1 kp=QUANT-401.C3:dates titre="Des mois et des comptes"
:::

## Une prime qui résiste {#S5}

:::estompe ref=K21 kp=QUANT-401.C3:qualite montrer=0 titre="Quatre cases"
**L'idée** : comparer des bon marché et des chères de même taille.
--- etape but="La valeur" ---
Deux moyennes, une différence.
--- etape but="La taille" ---
Les mêmes cases, dans l'autre sens.
--- etape but="Où vit la prime ?" ---
Reste chez les petites.
:::

:::carte ref=K23 kp=QUANT-401.C3:qualite titre="Le même poids pour toutes"
Combien de toutes petites sociétés dans une liste ?
:::

:::manipuler ref=K13 kp=QUANT-401.C3:qualite modele=fonction famille=affine m=-1.5 p=6 x=0 x_min=0 x_max=6 x_pas=0.5 y_min=-3.5 y_max=6.5 nom_x="tours par an" nom_y="prime nette (%)" sans=formule masquer=racines titre="Les frais mangent la prime"
Augmente le nombre de tours.
:::

:::carte ref=K24 kp=QUANT-401.C3:qualite titre="Deux facteurs opposés"
Pense à deux parapluies différents.
:::

:::recap refs=P4,K22/1 kp=QUANT-401.C3:qualite titre="Après les frais"
:::

## Comme en entretien {#S6}

:::classer ref=K26 kp=QUANT-401.C3:qualite titre="Trois études trop belles"
Le futur, les absents, ou la chance.
:::

:::carte ref=K25/1 kp=QUANT-401.C3:qualite titre="Moitié, moitié"
Que devient le risque d'un mélange ?
:::

:::carte ref=K29 kp=QUANT-401.C3:qualite titre="Un titre que personne ne prête"
Comment vend-on à découvert ?
:::

:::carte ref=K28 kp=QUANT-401.C3:qualite titre="Après la publication"
Qui lit ces articles ?
:::

:::recap refs=K27/1,K27/2 kp=QUANT-401.C3:qualite titre="Les découvertes du hasard"
:::
