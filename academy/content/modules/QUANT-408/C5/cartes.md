## Remonter le temps {#S1}

:::mission ref=K01 kp=QUANT-408.C5:grille retour=S6 titre="Remonter le temps"
Que sais-tu déjà, et à quelle date ?
--- apres ---
On connaît le dernier jour, on recule jusqu'à aujourd'hui. C'est ainsi qu'une salle de marché valorise un contrat **sans formule**.
:::

:::predire ref=K02 kp=QUANT-408.C5:schema figure=molecule titre="Trois cases, une moyenne"
Pèse chaque valeur.
--- apres ---
Une case d'aujourd'hui = **moyenne pondérée** de trois cases de demain.
:::

## La grille {#S2}

:::estompe ref=K03 kp=QUANT-408.C5:grille montrer=0 titre="Compter les cases"
**L'idée** : des cours en lignes, des dates en colonnes.
--- etape but="Les cours" ---
Les deux bouts comptent.
--- etape but="Les dates" ---
Un an, découpé.
--- etape but="Le travail" ---
Sans les bords.
:::

:::piege ref=K04 kp=QUANT-408.C5:grille confiance=oui titre="Une grille trop courte ?"
Que vaut un call très au-dessus du strike ?
--- apres ---
Couper la grille fausse-t-il le prix ? Presque pas, si l'on met la bonne valeur sur le bord.
:::

:::carte ref=K06 kp=QUANT-408.C5:grille titre="Le bord du haut"
Le strike n'est pas encore payé.
:::

:::recap refs=P1,K05/1 kp=QUANT-408.C5:grille titre="Deux grilles"
:::

## Un pas en arrière {#S3}

:::predire ref=K07 kp=QUANT-408.C5:schema titre="Voir une courbure"
De combien la pente change-t-elle ?
--- apres ---
Chaque dérivée devient une **différence** entre cases voisines.
:::

:::classer ref=K12 kp=QUANT-408.C5:schema titre="Trois dérivées, trois différences"
Combien de cases, et lesquelles ?
:::

:::estompe ref=K08 kp=QUANT-408.C5:schema montrer=0 titre="Une case, de A à Z"
**L'idée** : l'équation donne les poids, demain donne les valeurs.
--- etape but="Les voisins" ---
Un demi, le pas de temps, 4.
--- etape but="Le milieu" ---
Le reste, pour faire 1.
--- etape but="La moyenne" ---
Trois produits.
:::

:::carte ref=K11 kp=QUANT-408.C5:schema titre="Une colonne, en Python"
Les deux voisins, à la bonne date.
:::

:::exemple ref=K10/3 kp=QUANT-408.C5:schema pourquoi_apres=1 titre="Une case de plus"
Cases de demain : 5, 8 et 14 €. Poids des voisins : 0,3.
--- etape but="Les voisins" ---
$0{,}3 \times (5 + 14) = 5{,}7$ €.
--- etape but="Le milieu" ---
$0{,}4 \times 8 = 3{,}2$ €.
--- etape but="La case" ---
$5{,}7 + 3{,}2 = 8{,}9$ €.
:::

:::recap refs=P2,K09/1 kp=QUANT-408.C5:schema titre="Une moyenne, un poids"
:::

## Quand tout explose {#S4}

:::predire ref=K13 kp=QUANT-408.C5:stabilite titre="Trois millions en dessous de zéro"
Le programme est pourtant juste.
--- apres ---
Pas de temps trop grand : le schéma devient **instable**.
:::

:::estompe ref=K14 kp=QUANT-408.C5:stabilite montrer=0 titre="Une erreur qui double"
**L'idée** : un poids négatif renvoie l'erreur, plus grosse.
--- etape but="Le poids" ---
1 moins 1,5.
--- etape but="La même case" ---
Garde le signe.
--- etape but="Le total" ---
Trois tailles.
:::

:::manipuler ref=K17 kp=QUANT-408.C5:stabilite modele=fonction famille=affine m=-16 p=1 x=0 x_min=0 x_max=0.1 x_pas=0.0125 y_min=-0.8 y_max=1.2 nom_x="pas (années)" nom_y="poids du milieu" sans=formule masquer=racines titre="Jusqu'à la limite"
Agrandis le pas, cran par cran.
:::

:::carte ref=K15 kp=QUANT-408.C5:stabilite titre="La zone fragile"
Que devient $i$ quand on monte ?
:::

:::piege ref=K18 kp=QUANT-408.C5:stabilite confiance=oui titre="Toujours plus fin"
Compte les mailles.
--- apres ---
Affiner le prix suffit-il ? Non : le temps doit suivre, au carré.
:::

:::recap refs=P3,K16/1 kp=QUANT-408.C5:stabilite titre="Deux pas permis"
:::

## L'erreur {#S5}

:::predire ref=K20 kp=QUANT-408.C5:erreur titre="Le prix de la précision"
Des lignes et des colonnes.
--- apres ---
Mailles deux fois plus fines : **huit fois** plus de calculs.
:::

:::estompe ref=K21 kp=QUANT-408.C5:erreur montrer=0 titre="Deux grilles comparées"
**L'idée** : l'erreur dit comment elle va continuer à baisser.
--- etape but="Le facteur" ---
Une erreur, divisée par l'autre.
--- etape but="La suite" ---
Le même facteur, encore.
--- etape but="La règle" ---
Compare avec la maille.
:::

:::carte ref=K24 kp=QUANT-408.C5:erreur titre="Exercer avant la fin"
Que peut faire le détenteur, chaque jour ?
:::

:::recap refs=P4,K22/1 kp=QUANT-408.C5:erreur titre="Deux erreurs qui fondent"
:::

## Comme un quant {#S6}

:::carte ref=K26 kp=QUANT-408.C5:grille lire=def-grille titre="Quatre étapes"
La fin vient au début.
:::

:::carte ref=K23 kp=QUANT-408.C5:erreur titre="Pourquoi une grille ?"
Le call n'est qu'un test.
:::

:::carte ref=K25 kp=QUANT-408.C5:schema titre="Un air de famille"
Trois branches, trois poids.
:::

:::piege ref=K28 kp=QUANT-408.C5:stabilite confiance=oui titre="Deux centimes sous zéro"
Une moyenne peut-elle faire cela ?
--- apres ---
Une petite valeur négative est-elle sans gravité ? Elle annonce souvent l'explosion.
:::

:::carte ref=K27 kp=QUANT-408.C5:erreur titre="Stable, mais à quel prix ?"
Que fait-on quand trois inconnues se tiennent ?
:::

:::carte ref=K29 kp=QUANT-408.C5:erreur titre="Dix actions à la fois"
Compte les cases.
:::

:::recap refs=K30/1,K30/2 kp=QUANT-408.C5:schema titre="Le poids du milieu"
:::
