## Un bêta ne suffit pas {#S1}

:::mission ref=K01 kp=QUANT-401.C2:lecture retour=S6 titre="Même bêta, sorts opposés"
Qu'ont en commun les fonds d'une même famille ?
--- apres ---
Depuis les travaux de Fama et French, au début des années 1990, on ajoute au marché la **taille** et la **valeur**. Puis on vérifie que la régression ne ment pas.
:::

:::predire ref=K02 kp=QUANT-401.C2:lecture titre="Trois contributions"
Un signe moins compte aussi.
--- apres ---
Le modèle additionne une contribution par facteur.
:::

## Lire le tableau {#S2}

:::classer ref=K03 kp=QUANT-401.C2:lecture titre="Visible, ou pas ?"
Compte en erreurs types.
:::

:::estompe ref=K04 kp=QUANT-401.C2:lecture montrer=0 titre="Du mois à l'année"
**L'idée** : on change d'unité, pas d'information.
--- etape but="L'alpha" ---
Fois douze.
--- etape but="Son erreur" ---
Le même changement d'unité.
--- etape but="La statistique" ---
Alpha annuel ÷ erreur annuelle.
:::

:::piege ref=K05 kp=QUANT-401.C2:lecture confiance=oui titre="Trois points de mieux"
Que peut expliquer le hasard ?
--- apres ---
Un $R^2$ qui monte prouve-t-il un progrès ? Non. Le $R^2$ **ajusté**, lui, fait payer chaque facteur ajouté.
:::

:::carte ref=K06 kp=QUANT-401.C2:lecture titre="Garder les facteurs visibles"
Un coefficient négatif peut être très net.
:::

:::recap refs=P1,K07/1 kp=QUANT-401.C2:lecture titre="Précision et prudence"
:::

## Des facteurs qui bougent ensemble {#S3}

:::estompe ref=K08 kp=QUANT-401.C2:ensemble montrer=0 figure=recouvre titre="À qui appartient l'effet ?"
**L'idée** : rendre à chacun sa part.
--- etape but="Seul" ---
Covariance ÷ variance.
--- etape but="Le système" ---
Deux équations, deux inconnues.
--- etape but="À deux" ---
L'exposition, une fois le second facteur pris en compte.
:::

:::carte ref=K10 kp=QUANT-401.C2:ensemble lire=def-multi titre="Que veut dire 0,5 ?"
Un facteur bouge, les autres non.
:::

:::carte ref=K14 kp=QUANT-401.C2:ensemble titre="Retirer un facteur d'un autre"
Que reste-t-il de propre à x ?
:::

:::piege ref=K12 kp=QUANT-401.C2:ensemble confiance=oui titre="+3,1 et −2,6"
Regarde les erreurs types avant les coefficients.
--- apres ---
De grands coefficients sont-ils de grands paris ? Pas quand deux facteurs disent la même chose.
:::

:::recap refs=P2,K11/1 kp=QUANT-401.C2:ensemble titre="Le prix de la ressemblance"
:::

## Le facteur oublié {#S4}

:::predire ref=K15 kp=QUANT-401.C2:oubli titre="Où va son effet ?"
Le logiciel ne connaît que ta liste.
--- apres ---
Il se glisse dans la **pente** s'il bouge avec le marché, et dans la **hauteur** s'il rapporte.
:::

:::estompe ref=K16 kp=QUANT-401.C2:oubli montrer=0 titre="Le talent qui change de signe"
**L'idée** : l'alpha avale la contribution oubliée.
--- etape but="La bonne décennie" ---
Exposition × rendement du facteur.
--- etape but="La mauvaise" ---
Même calcul, autre signe.
:::

:::exemple ref=K09/1 kp=QUANT-401.C2:oubli pourquoi_apres=1 titre="Un bêta gonflé"
Vraies expositions : 0,9 au marché et 0,5 à la taille. Quand le marché gagne 1 %, la taille gagne 0,4 %.
--- etape but="Ce que le marché emporte" ---
$0{,}5 \times 0{,}4 = 0{,}2$.
--- etape but="Le bêta trouvé" ---
$0{,}9 + 0{,}2 = 1{,}1$.
--- etape but="La lecture" ---
Le fonds paraît plus risqué que le marché. Il l'est moins.
:::

:::manipuler ref=K13 kp=QUANT-401.C2:oubli modele=fonction famille=affine m=0.5 p=0.8 x=0 x_min=0 x_max=1 x_pas=0.1 niveau=1 y_min=0.7 y_max=1.4 nom_x="lien avec le marché" nom_y="bêta trouvé" sans=formule,racines masquer=antecedent titre="Le biais grandit"
Augmente le lien, cran par cran.
:::

:::carte ref=K18 kp=QUANT-401.C2:oubli titre="Et sans aucun lien ?"
Pente, ou hauteur ?
:::

:::piege ref=K20 kp=QUANT-401.C2:oubli confiance=oui titre="Dix ans de pertes"
Compare-le à un robot du même style.
--- apres ---
Perdre, est-ce être mauvais ? Pas toujours : ici, c'est le style qui a perdu.
:::

:::recap refs=P3,K17/1 kp=QUANT-401.C2:oubli titre="Deux alphas apparents"
:::

## Rien n'est fixe {#S5}

:::predire ref=K19 kp=QUANT-401.C2:stabilite titre="Zéro virgule cinq"
Une moyenne peut mélanger deux époques.
--- apres ---
On refait la régression sur des **fenêtres glissantes** : trois ans, puis trois ans décalés d'un mois, et ainsi de suite.
:::

:::carte ref=K21 kp=QUANT-401.C2:stabilite titre="Une fenêtre qui avance"
Où commence-t-elle, où finit-elle ?
:::

:::carte ref=K23 kp=QUANT-401.C2:stabilite titre="Courte ou longue ?"
Pense au nombre de points.
:::

:::carte ref=K24 kp=QUANT-401.C2:stabilite titre="Dans l'ordre"
Ce qui se décide avant, ce qui se regarde après.
:::

:::recap refs=P4,K22/1 kp=QUANT-401.C2:stabilite titre="Compter les fenêtres"
:::

## Comme en entretien {#S6}

:::classer ref=K26 kp=QUANT-401.C2:stabilite titre="Trois maladies"
Cherche le symptôme.
:::

:::carte ref=K25 kp=QUANT-401.C2:stabilite titre="Des mois qui se répètent"
Soixante mois valent-ils toujours soixante mois ?
:::

:::carte ref=K29 kp=QUANT-401.C2:stabilite titre="Une droite devant un coude"
Que fait ce fonds quand rien ne se passe, et quand tout tombe ?
:::

:::carte ref=K27 kp=QUANT-401.C2:stabilite titre="Décrire ou expliquer"
Que voit-on vraiment dans une régression ?
:::

:::carte ref=K30 kp=QUANT-401.C2:stabilite titre="Quarante essais"
Combien de réussites le hasard donne-t-il ?
:::

:::recap refs=K28/1,K28/2 kp=QUANT-401.C2:lecture titre="Différent de 1 ?"
:::
