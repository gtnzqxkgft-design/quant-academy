## Mille fois le même calcul {#S1}

:::mission ref=K01 kp=INFO-104.C1:tableau retour=S8 titre="Deux secondes de trop"
Le même calcul, écrit de deux façons.
--- apres ---
NumPy calcule sur des milliers de nombres en une seule ligne. Presque tous les outils de données en Python reposent dessus.
:::

:::predire ref=K02 kp=INFO-104.C1:tableau titre="Fois deux"
Les mêmes nombres, la même opération.
--- apres ---
`np.array` transforme une liste en **tableau**. À l'écran, un tableau n'a pas de virgules.
:::

## Un tableau calcule {#S2}

:::carte ref=K03 kp=INFO-104.C1:tableau lire=def-tableau titre="Case par case"
Avec un tableau, puis avec un nombre seul.
:::

:::carte ref=K04 kp=INFO-104.C1:tableau titre="Retirer les frais"
Tous les prix d'un coup.
:::

:::classer ref=K05 kp=INFO-104.C1:tableau titre="Le bon rangement"
Trois besoins, trois outils.
:::

:::recap refs=P1,K06/1 kp=INFO-104.C1:tableau titre="Lire une case"
:::

## Sans boucle {#S3}

:::carte ref=K08 kp=INFO-104.C1:calcul titre="Aujourd'hui moins hier"
Deux morceaux du même tableau, décalés d'un jour.
:::

:::exemple ref=K10/1 kp=INFO-104.C1:calcul pourquoi_apres=1 titre="Un rendement, sans boucle"
`p = np.array([40, 50])`.
--- etape but="Décaler" ---
`p[1:]` contient 50, `p[:-1]` contient 40.
--- etape but="Diviser, puis retirer 1" ---
$50 \div 40 - 1 = 0{,}25$, soit 25 %.
:::

:::estompe ref=K09 kp=INFO-104.C1:calcul montrer=2 figure=decalage titre="Tous les rendements"
**L'idée** : poser chaque prix sur celui de la veille, puis diviser.
--- etape but="Prendre aujourd'hui" ---
`p[1:]` : tous les prix, sauf le premier.
--- etape but="Prendre hier" ---
`p[:-1]` : tous les prix, sauf le dernier.
--- etape but="Assembler" ---
Le rapport des deux, moins 1.
:::

:::piege ref=K11 kp=INFO-104.C1:calcul confiance=oui titre="Un oubli de deux signes"
On a oublié `[:-1]`.
--- apres ---
Avant de calculer, compte les cases de chaque côté.
:::

:::carte ref=K12 kp=INFO-104.C1:calcul titre="Tout le portefeuille"
Des quantités, des prix, un seul nombre à la fin.
:::

:::carte ref=K13 kp=INFO-104.C1:calcul titre="Remets en ordre"
Quatre lignes, un seul ordre possible.
:::

:::recap refs=P2,K10/2 kp=INFO-104.C1:calcul titre="Un de moins"
:::

## Fabriquer un tableau {#S4}

:::carte ref=K14 kp=INFO-104.C1:creer lire=def-creer titre="Sans rien taper à la main"
Le cousin de `range`, et des cases vides.
:::

:::carte ref=K07 kp=INFO-104.C1:creer titre="Un seul type"
Deux nombres qui ne se ressemblent pas.
:::

:::piege ref=K17 kp=INFO-104.C1:creer confiance=oui titre="La décimale disparue"
Aucun message d'erreur.
--- apres ---
C'est l'une des erreurs les plus discrètes de NumPy. Pour des prix, écris au moins un nombre avec un point.
:::

:::carte ref=K18 kp=INFO-104.C1:creer titre="Une grille de prix"
Utile pour tracer une courbe.
:::

:::recap refs=P3,K15/1,K16/1 kp=INFO-104.C1:creer titre="Compter les cases"
:::

## Le masque {#S5}

:::predire ref=K19 kp=INFO-104.C1:masque titre="Une question à chaque prix"
Quatre prix, une seule comparaison.
--- apres ---
Ce tableau de `True` et de `False` s'appelle un **masque**.
:::

:::carte ref=K21 kp=INFO-104.C1:masque lire=def-masque titre="Compter les « oui »"
Pas de boucle, pas de compteur.
:::

:::piege ref=K22 kp=INFO-104.C1:masque confiance=oui titre="Entre 90 et 110"
Dans un `if`, on écrit `and`.
--- apres ---
Retiens l'écriture : une parenthèse par comparaison, et `&` au milieu.
:::

:::estompe ref=K23 kp=INFO-104.C1:masque montrer=2 titre="Choisir case par case"
**L'idée** : un test, une valeur si oui, une valeur si non.
--- etape but="Le test" ---
`r > 0` répond pour chaque séance.
--- etape but="Les deux valeurs" ---
1 après une hausse, −1 sinon.
--- etape but="Assembler" ---
`np.where`, avec ces trois morceaux dans l'ordre.
:::

:::classer ref=K24 kp=INFO-104.C1:masque titre="Et, ou, non"
Trois signes à reconnaître.
:::

:::recap refs=P4,K20/1 kp=INFO-104.C1:masque titre="La part des hausses"
:::

## Fenêtre ou copie ? {#S6}

:::predire ref=K25 kp=INFO-104.C1:vue titre="Le morceau modifié"
Seul `v` est touché. Vraiment ?
--- apres ---
NumPy évite de recopier un million de cases pour rien. Il faut le savoir avant d'écrire dedans.
:::

:::carte ref=K26 kp=INFO-104.C1:vue lire=prop-vue figure=fenetre titre="Protéger l'original"
La fonction nettoie, sans rien casser chez celui qui l'appelle.
:::

:::carte ref=K27 kp=INFO-104.C1:vue titre="Et avec un masque ?"
Les cases gardées ne se suivent pas.
:::

:::recap refs=P5,K28/1 kp=INFO-104.C1:vue titre="Retrouver la case"
:::

## Lignes et colonnes {#S7}

:::carte ref=K29 kp=INFO-104.C1:forme lire=def-forme titre="Une table de nombres"
D'abord la ligne, ensuite la colonne.
:::

:::predire ref=K32 kp=INFO-104.C1:forme titre="Deux facteurs"
Quatre cases, mais deux facteurs seulement.
--- apres ---
NumPy répète la ligne `f` autant de fois qu'il le faut. On appelle cela la **diffusion** (*broadcasting*).
:::

:::carte ref=K31 kp=INFO-104.C1:forme lire=prop-diffusion titre="Trois contre quatre"
Une colonne rencontre une ligne.
:::

:::classer ref=K33 kp=INFO-104.C1:forme titre="Quatre actions, 250 jours"
Tout se joue sur le nombre de droite.
:::

:::carte ref=K34 kp=INFO-104.C1:forme titre="Toutes au départ à 100"
Le graphique que l'on voit dans tous les journaux.
:::

:::recap refs=P6,K30/1 kp=INFO-104.C1:forme titre="Compter les rendements"
:::

## Comme un quant {#S8}

:::carte ref=K35 kp=INFO-104.C1:calcul titre="La position d'hier"
Un petit test de stratégie, en une ligne.
:::

:::carte ref=K38 kp=INFO-104.C1:calcul titre="Le test entier"
Six lignes, du prix au gain.
:::

:::piege ref=K37 kp=INFO-104.C1:masque confiance=oui titre="Dix ans sans une perte"
Le programme tourne sans erreur.
--- apres ---
Utiliser une donnée du futur sans le voir est l'erreur la plus courante d'un test de stratégie. Un résultat trop beau se vérifie d'abord.
:::

:::carte ref=K36/1 kp=INFO-104.C1:masque titre="Retrouver les hausses"
Une somme de 1 et de −1.
:::

:::recap refs=K36/2,K20/2 kp=INFO-104.C1:masque titre="Compter les séances"
:::
