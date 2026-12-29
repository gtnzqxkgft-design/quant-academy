## Cinq cents opérations, vingt comptes {#S1}

:::mission ref=K01 kp=INFO-103.C3:regrouper retour=S5 titre="Cinq cents opérations, vingt comptes"
Le total de chaque compte, pour ce soir.
--- apres ---
Un dictionnaire range chaque valeur sous une étiquette. Compter, additionner, regrouper : tout se fait en une seule boucle.
:::

:::predire ref=K02 kp=INFO-103.C3:cle titre="Des noms, plus des numéros"
Une liste s'ouvre avec un numéro. Ici, on ouvre avec un nom.
--- apres ---
C'est un **dictionnaire** : on cherche un mot, on trouve ce qui est écrit à côté.
:::

## Une étiquette, une valeur {#S2}

:::classer ref=K04 kp=INFO-103.C3:cle figure=deux-cases titre="Valeur, taille ou question ?"
Deux cases, deux étiquettes.
:::

:::carte ref=K03 kp=INFO-103.C3:cle lire=def-dico titre="Ajouter, corriger"
La même écriture fait les deux.
:::

:::exemple ref=K07/1 kp=INFO-103.C3:cle pourquoi_apres=1 titre="Augmenter une case"
`p = {"A": 50}`, puis `p["A"] = p["A"] + 20`.
--- etape but="Lire à droite" ---
`p["A"]` vaut 50, donc $50 + 20 = 70$.
--- etape but="Ranger à gauche" ---
La case A contient maintenant 70.
:::

:::piege ref=K05 kp=INFO-103.C3:cle confiance=oui titre="L'action que tu n'as pas"
Elle n'est pas dans le portefeuille. Zéro, alors ?
--- apres ---
Mieux vaut une erreur bruyante qu'un zéro silencieux, quand le nom est mal écrit.
:::

:::carte ref=K06 kp=INFO-103.C3:cle titre="Une valeur de secours"
Quand l'absence a un sens, on le dit.
:::

:::carte ref=K08 kp=INFO-103.C3:cle titre="Que cherche « in » ?"
Cinquante est bien là. Oui, mais où ?
:::

:::recap refs=P1,K07/2 kp=INFO-103.C3:cle titre="Lire et remplacer"
:::

## Compter sans se tromper {#S3}

:::predire ref=K10 kp=INFO-103.C3:compter titre="Lettre après lettre"
Une ligne étrange, au milieu de la boucle.
--- apres ---
Ces quatre lignes comptent n'importe quoi : des mots, des ordres, des erreurs.
:::

:::estompe ref=K09 kp=INFO-103.C3:compter montrer=2 titre="Le compteur universel"
**L'idée** : une case par élément différent, et un de plus à chaque rencontre.
--- etape but="Partir de rien" ---
`d = {}` : aucune case.
--- etape but="Parcourir" ---
`x` est un élément, l'un après l'autre.
--- etape but="Avancer d'un" ---
L'ancien compte, ou zéro. Puis un de plus.
:::

:::piege ref=K13 kp=INFO-103.C3:compter confiance=oui titre="Le premier tour"
Une écriture plus courte, et plus tentante.
--- apres ---
Beaucoup d'erreurs se cachent au premier tour d'une boucle. Joue-le toujours à la main.
:::

:::carte ref=K11 kp=INFO-103.C3:compter titre="Remets en ordre"
Cinq lignes, une seule place pour chacune.
:::

:::carte ref=K12/1 kp=INFO-103.C3:compter titre="Combien de cases ?"
Des éléments, et des valeurs différentes.
:::

:::recap refs=P2,K12/2 kp=INFO-103.C3:compter titre="Comptes et cases"
:::

## Passer sur chaque case {#S4}

:::predire ref=K14 kp=INFO-103.C3:parcourir titre="Une boucle sur des cases"
Que voit-on passer ?
--- apres ---
Avec la clé, on peut toujours ouvrir la case. L'inverse n'est pas vrai.
:::

:::classer ref=K16 kp=INFO-103.C3:parcourir titre="Trois façons de parcourir"
Les étiquettes, le contenu, ou les deux.
:::

:::estompe ref=K15 kp=INFO-103.C3:parcourir montrer=2 titre="La valeur du portefeuille"
**L'idée** : le nom fait le lien entre deux dictionnaires.
--- etape but="Passer sur les lignes" ---
`p.items()` donne un nom et une quantité.
--- etape but="Trouver le cours" ---
`c[n]` ouvre la case du même nom, dans l'autre dictionnaire.
--- etape but="Calculer la ligne" ---
La quantité, fois le cours.
:::

:::carte ref=K17 kp=INFO-103.C3:parcourir titre="La plus grosse ligne"
On veut un nom, pas un nombre.
:::

:::carte ref=K19 kp=INFO-103.C3:parcourir lire=prop-parcours titre="Des poids"
La première question que pose un gérant.
:::

:::recap refs=P3,K18/1 kp=INFO-103.C3:parcourir titre="Additionner les valeurs"
:::

## Regrouper {#S5}

:::carte ref=K21 kp=INFO-103.C3:regrouper titre="À la main, d'abord"
Quatre dépenses, deux catégories.
:::

:::carte ref=K20 kp=INFO-103.C3:regrouper lire=prop-regrouper titre="La mission, en une boucle"
Tu sais déjà compter. Change un seul mot.
:::

:::carte ref=K22 kp=INFO-103.C3:regrouper titre="Des listes dans les cases"
On ne veut plus un total, mais les noms.
:::

:::recap refs=P4,K23/1 kp=INFO-103.C3:regrouper titre="La bonne case"
:::

## Des fiches {#S6}

:::predire ref=K24 kp=INFO-103.C3:fiches titre="Une fiche d'ordre"
Une quantité, un prix : chacun a son nom.
--- apres ---
C'est sous cette forme que les données arrivent d'internet, le plus souvent.
:::

:::classer ref=K25 kp=INFO-103.C3:fiches titre="Une pile de fiches"
La fiche d'abord, le champ ensuite.
:::

:::carte ref=K26 kp=INFO-103.C3:fiches lire=def-fiche titre="Le montant total"
Une ligne de tableur, fiche après fiche.
:::

:::carte ref=K28/1 kp=INFO-103.C3:fiches titre="Une case dans une case"
Deux paires de crochets, deux portes.
:::

:::recap refs=P5,K28/2 kp=INFO-103.C3:fiches titre="Fiche et champ"
:::

## Comme un quant {#S7}

:::carte ref=K29 kp=INFO-103.C3:parcourir titre="Les ordres du matin"
Du portefeuille que tu as, à celui que tu veux.
:::

:::carte ref=K27 kp=INFO-103.C3:fiches titre="Cent mille ordres"
Un numéro arrive. Il faut la fiche, tout de suite.
:::

:::carte ref=K32 kp=INFO-103.C3:cle titre="L'étiquette en double"
Aucune erreur affichée. Et pourtant.
:::

:::piege ref=K31 kp=INFO-103.C3:cle confiance=oui titre="Une copie ?"
Tu as déjà vu ce piège, avec les listes.
--- apres ---
Listes, ensembles, dictionnaires : tout ce qui peut changer peut aussi changer dans ton dos.
:::

:::carte ref=K30 kp=INFO-103.C3:cle titre="Une bonne étiquette"
Tout ne peut pas servir de clé.
:::

:::recap refs=K23/2,K23/3 kp=INFO-103.C3:regrouper titre="Deux regroupements rapides"
:::
