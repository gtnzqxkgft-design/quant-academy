## Un euro de publicité {#S1}

:::mission ref=K01 kp=PROB-203.C4:droite retour=S5 titre="Un euro de publicité"
Un an de données, une seule question.
--- apres ---
Une droite résume un nuage de points. Sa pente répond à la question, à condition de savoir si elle vient du hasard.
:::

:::predire ref=K02 kp=PROB-203.C4:droite figure=trois-droites titre="Trois droites, un nuage"
Chaque point est une semaine : publicité vers la droite, ventes vers le haut.
--- apres ---
Ton œil fait déjà le travail. Il reste à écrire la règle qui choisit la meilleure droite.
:::

## Lire une droite {#S2}

:::classer ref=K03 kp=PROB-203.C4:droite titre="Que dit chaque nombre ?"
Imagine le magasin sans aucune publicité.
:::

:::carte ref=K04/1 kp=PROB-203.C4:droite lire=def-droite titre="Une prévision"
La multiplication d'abord.
:::

:::exemple ref=K05/1 kp=PROB-203.C4:droite pourquoi_apres=1 titre="Le résidu"
Droite : $y = 10 + 2x$. Un point : $x = 6$, $y = 25$.
--- etape but="Prévoir" ---
$10 + 2 \times 6 = 22$.
--- etape but="Comparer" ---
$25 - 22 = 3$ : le point est au-dessus de la droite.
:::

:::carte ref=K25/1 kp=PROB-203.C4:droite titre="Un fonds et son marché"
La même droite, avec des rendements.
:::

:::recap refs=P1,K05/2 kp=PROB-203.C4:droite titre="Prévoir et comparer"
:::

## Trouver la meilleure {#S3}

:::predire ref=K06 kp=PROB-203.C4:moindres titre="Se tromper le moins possible"
Chaque droite a ses erreurs. Il faut une règle pour choisir.
--- apres ---
Cette idée a plus de deux siècles. Elle sert encore dans presque tous les modèles d'apprentissage automatique.
:::

:::manipuler modele=fonction famille=trinome a=14 b=-56 c=62 x=0 x_min=0 x_max=4 x_pas=0.5 y_min=0 y_max=70 nom_x="pente b" nom_y="erreur totale" sans=racines,delta,sommet,formule ref=K07 kp=PROB-203.C4:moindres titre="Le fond de la vallée"
Change la pente, et surveille l'erreur totale.
--- apres ---
Un ordinateur fait la même chose, avec des milliers de nombres à la place d'un seul.
:::

:::estompe ref=K08 kp=PROB-203.C4:moindres montrer=0 titre="Trois points, une droite"
**L'idée** : quand $x$ dépasse sa moyenne, de combien $y$ dépasse-t-il la sienne ?
--- etape but="Les produits" ---
$(-1)(-2) + 0 \times (-1) + 1 \times 3 = 5$.
--- etape but="La pente" ---
$5 \div 2 = 2{,}5$.
--- etape but="Le départ" ---
$6 - 2{,}5 \times 2 = 1$.
:::

:::carte ref=K09/1 kp=PROB-203.C4:moindres lire=prop-moindres titre="La formule de la pente"
Une covariance, divisée par une variance.
:::

:::carte ref=K10/1 kp=PROB-203.C4:moindres titre="Reculer depuis la moyenne"
La droite passe par le centre du nuage.
:::

:::recap refs=P2,K10/2,K09/2 kp=PROB-203.C4:moindres titre="Pente et départ"
:::

## Ce que la droite explique {#S4}

:::estompe ref=K11 kp=PROB-203.C4:r2 montrer=0 titre="Que reste-t-il ?"
**L'idée** : comparer les erreurs avec la droite, et les erreurs sans elle.
--- etape but="Un résidu" ---
$5 - 6 = -1$.
--- etape but="Avec la droite" ---
$0{,}5^2 + (-1)^2 + 0{,}5^2 = 1{,}5$.
--- etape but="La part expliquée" ---
$1 - 1{,}5 \div 14 \approx 0{,}89$.
:::

:::carte ref=K12/1 kp=PROB-203.C4:r2 lire=def-r2 titre="Un nombre entre 0 et 1"
La part des variations que la droite explique.
:::

:::piege ref=K13 kp=PROB-203.C4:r2 confiance=oui titre="0,98 !"
Un nombre qui fait rêver.
--- apres ---
Un $R^2$ de 0,98 sur le passé peut donner de très mauvaises prévisions.
:::

:::carte ref=K14/1 kp=PROB-203.C4:r2 titre="Le carré de la corrélation"
Un raccourci, valable avec une seule variable.
:::

:::recap refs=P3,K12/2 kp=PROB-203.C4:r2 titre="Expliqué, ou non"
:::

## La pente est-elle réelle ? {#S5}

:::predire ref=K15 kp=PROB-203.C4:pente titre="Une droite dans le bruit"
Aucun lien, et pourtant on trace une droite.
--- apres ---
Toute pente calculée contient du hasard. La question devient : est-elle **assez loin** de zéro ?
:::

:::estompe ref=K16 kp=PROB-203.C4:pente montrer=0 titre="La pente et sa marge"
**L'idée** : traiter la pente comme une moyenne, avec son erreur-type.
--- etape but="La statistique" ---
$0{,}8 \div 0{,}25 = 3{,}2$.
--- etape but="La marge" ---
$2{,}02 \times 0{,}25 = 0{,}505$.
--- etape but="Le bas de l'intervalle" ---
$0{,}8 - 0{,}505 = 0{,}295$.
:::

:::carte ref=K17/1 kp=PROB-203.C4:pente lire=prop-pente titre="Compter en erreurs-types"
Le même geste qu'avec deux moyennes.
:::

:::classer ref=K18 kp=PROB-203.C4:pente titre="Grande pente, petite preuve"
Ne regarde pas la pente seule.
:::

:::piege ref=K19 kp=PROB-203.C4:pente confiance=oui titre="Où placer tes mesures ?"
Tu peux choisir les valeurs de $x$.
--- apres ---
Avec trois ou quatre valeurs réparties entre les deux bouts, on peut aussi vérifier que le lien est bien droit.
:::

:::recap refs=P4,K17/2 kp=PROB-203.C4:pente titre="Tester une pente"
:::

## Ce qu'une droite cache {#S6}

:::piege ref=K20 kp=PROB-203.C4:limites confiance=oui titre="Et avec un budget de 1 000 ?"
La formule accepte n'importe quel nombre.
--- apres ---
On appelle cela **extrapoler** : prolonger la droite là où personne n'a jamais mesuré.
:::

:::predire ref=K21 kp=PROB-203.C4:limites figure=point-levier titre="Le onzième point"
Regarde qui tient la droite.
--- apres ---
On refait le calcul sans ce point, et l'on donne les deux résultats.
:::

:::carte ref=K22 kp=PROB-203.C4:limites figure=residus-courbes lire=prop-residus titre="Écouter les résidus"
Ils devraient ressembler à du bruit.
:::

:::piege ref=K23 kp=PROB-203.C4:limites confiance=oui titre="Trop de pompiers"
Une pente nette, et une conclusion étrange.
--- apres ---
Une droite décrit un lien. Seule une expérience, ou un raisonnement solide, peut montrer une cause.
:::

:::recap refs=P5 kp=PROB-203.C4:limites titre="Jusqu'où croire la droite ?"
:::

## Comme un quant {#S7}

:::carte ref=K30 kp=PROB-203.C4:limites titre="Une régression sérieuse"
Cinq étapes, du dessin à la conclusion.
:::

:::carte ref=K26 kp=PROB-203.C4:pente titre="Le gérant a-t-il du talent ?"
Deux nombres, l'alpha et le bêta.
:::

:::carte ref=K27/1 kp=PROB-203.C4:r2 titre="Le risque qui reste"
On retire le marché. Que reste-t-il ?
:::

:::carte ref=K24 kp=PROB-203.C4:limites titre="La prime maudite"
Les dix meilleurs, un mois plus tard.
:::

:::carte ref=K28 kp=PROB-203.C4:limites titre="Cent variables pour la bourse"
Cinq sont significatives. Une bonne nouvelle ?
:::

:::recap refs=K29/1,K25/2,K27/2 kp=PROB-203.C4:pente titre="Trois calculs de quant"
:::
