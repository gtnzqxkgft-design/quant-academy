## Avant de payer {#S1}

:::mission ref=K01 kp=IA-404.C6:vraisemblance retour=S2 titre="La meilleure note"
Le contrat est sur la table, la brochure aussi. Il manque une chose.
--- apres ---
**Une note mesure une seule chose, et reste muette sur les autres.** La vraisemblance peut être très haute alors que 99 images sur 100 sont du bruit. On regarde donc des tirages sans tri, leur variété, puis leur ressemblance avec les exemples.
:::

:::predire ref=K02 kp=IA-404.C6:recopie titre="Un poème superbe"
Seize vers, pas une rature.
--- apres ---
**Une belle production ne prouve pas la création.** Un modèle peut ressortir ses exemples. Pour le savoir, il faut comparer ce qu'il produit à ce qu'il a vu.
:::

## Une bonne note, de mauvaises images {#S2}

:::predire ref=K04 kp=IA-404.C6:vraisemblance titre="Ce que la note regarde"
Un examen où le modèle ne dessine rien.
--- apres ---
**La vraisemblance part du réel et va vers le modèle.** Elle demande : « Cette vraie image, l'attendais-tu ? » Elle ne demande pas : « Que sais-tu dessiner ? »
:::

:::exemple ref=K03/3 kp=IA-404.C6:vraisemblance pourquoi_apres=1 titre="La densité d'un mélange"
Bon modèle : une fois sur quatre, densité 8. Bruit : le reste, densité 4.
--- etape but="La part du bon modèle" ---
$0{,}25 \times 8 = 2$.
--- etape but="La part du bruit, puis la somme" ---
$0{,}75 \times 4 = 3$, donc $2 + 3 = 5$. Le mélange garde au moins la part du bon modèle, même si le bruit ne donne rien.
:::

:::estompe ref=K05 kp=IA-404.C6:vraisemblance montrer=0 titre="99 % de bruit, combien de points perdus ?"
**L'idée** : garder un petit morceau du bon modèle suffit à protéger la note.
--- etape but="Le plancher" ---
Que reste-t-il si le bruit donne zéro ?
--- etape but="Le logarithme" ---
Un produit devient une somme.
--- etape but="Le partage" ---
La perte se répartit sur toute l'image.
--- etape but="À l'écran" ---
On quitte la note, on regarde les tirages.
:::

:::manipuler ref=K09 kp=IA-404.C6:vraisemblance modele=fonction famille=affine m=0.005 p=0 x=200 x_min=0 x_max=2000 x_pas=20 y_min=0 y_max=10 niveau=4.6 nom_x="nombres par image" nom_y="gain en nats" sans=formule,racines masquer=antecedent titre="Un gain minuscule"
Agrandis l'image. Quand le gain total atteint-il la ligne ?
--- apres ---
**La taille de l'image grossit tout.** Une image en couleurs de 32 sur 32 compte 3 072 nombres. Un avantage de 0,005 nat par nombre y dépasse largement ce que coûtent 99 % de bruit.
:::

:::carte ref=K06 kp=IA-404.C6:vraisemblance lire=prop-melange titre="La perte, en code"
Le même calcul, pour n'importe quel mélange.
:::

:::carte ref=K07 kp=IA-404.C6:vraisemblance titre="Une table d'images"
Il n'a rien appris. Il a tout gardé.
:::

:::piege ref=K08 kp=IA-404.C6:vraisemblance confiance=oui titre="« 2 nats de mieux »"
La diapositive suivante annonce déjà le prix.
--- apres ---
Que disent Theis, van den Oord et Bethge en 2015 ? **En grande dimension, vraisemblance et qualité visible sont largement indépendantes.** On mesure donc ce dont on a besoin, et non ce qui est facile à calculer.
:::

:::recap refs=P1,K03/1 kp=IA-404.C6:vraisemblance titre="La note et les images"
:::

## Comparer deux nuages {#S3}

:::predire ref=K10 kp=IA-404.C6:nuages titre="Même centre"
Deux poignées de sable jetées sur la même cible.
--- apres ---
**Un nuage se résume au moins par son centre et sa largeur.** On mesure des traits sur chaque image, vraie ou fabriquée. Puis on compare les deux résumés.
:::

:::exemple ref=K11/3 kp=IA-404.C6:nuages pourquoi_apres=1 titre="Centre et largeur"
Vraies : moyenne 1, écart type 3. Fabriquées : 6 et 5.
--- etape but="Les centres" ---
$(1 - 6)^2 = 25$.
--- etape but="Les largeurs, puis la somme" ---
$(3 - 5)^2 = 4$, donc $25 + 4 = 29$. Le défaut principal est le centre : c'est lui qu'il faut corriger d'abord.
:::

:::carte ref=K12 kp=IA-404.C6:nuages lire=def-distance titre="La distance, en code"
Deux listes entrent, un seul nombre sort.
:::

:::estompe ref=K13 kp=IA-404.C6:nuages montrer=0 titre="Quand la distance ne voit rien"
**L'idée** : fabriquer deux nuages différents avec le même résumé.
--- etape but="Les vrais points" ---
Tous sont à la même distance du centre.
--- etape but="Les points fabriqués" ---
Peu de points loin, beaucoup au centre.
--- etape but="La distance" ---
Compare les deux résumés.
--- etape but="Ce qui manque" ---
Dessine les deux nuages sur une ligne.
:::

:::carte ref=K15 kp=IA-404.C6:nuages titre="La bonne loi, et pourtant pas zéro"
Tu ne vois du modèle qu'une poignée de points.
:::

:::piege ref=K14 kp=IA-404.C6:nuages confiance=oui titre="3,17 ou 5,24 ?"
Les deux notes sont exactes. Une seule répond au client.
--- apres ---
L'écart prouve-t-il une recopie ? **Non.** Les deux ensembles d'images diffèrent, et leur taille peut jouer sur la note. Mais un modèle qui recopie aurait lui aussi une très bonne première note.
:::

:::recap refs=P2,K11/1 kp=IA-404.C6:nuages titre="Deux nuages"
:::

## Réussir, et varier {#S4}

:::predire ref=K16 kp=IA-404.C6:variete titre="10 sur 10, à chaque fois"
Le jury est ravi, et un peu fatigué.
--- apres ---
**Réussir et varier sont deux qualités.** L'une se voit sur une image, l'autre sur l'ensemble. Il faut donc deux mesures.
:::

:::exemple ref=K17/3 kp=IA-404.C6:variete pourquoi_apres=1 titre="Deux questions, deux parts"
100 fabriqués, dont 80 proches d'un vrai. 50 vrais, dont 15 ont un voisin.
--- etape but="La précision" ---
$80 / 100 = 80\,\%$. Ses images sont souvent réalistes.
--- etape but="La couverture" ---
$15 / 50 = 30\,\%$. Il ignore pourtant 70 % des cas réels. La précision seule l'aurait caché.
:::

:::carte ref=K18 kp=IA-404.C6:variete lire=def-couverture titre="La couverture, en code"
Une seule ligne manque. Tout est dans l'ordre des deux listes.
:::

:::classer ref=K19 kp=IA-404.C6:variete titre="Trois caractères"
Leurs auteurs en sont tous contents.
:::

:::carte ref=K21 kp=IA-404.C6:variete lire=prop-jumelles titre="Les jumelles"
Deux images identiques dans un petit tirage : est-ce un hasard ?
:::

:::piege ref=K20 kp=IA-404.C6:variete confiance=oui titre="La faute qui coûte cher"
Un oubli, ou des déchets.
--- apres ---
Pourquoi cette différence ? **La note ne passe que par de vraies images.** Elle voit l'endroit où le modèle manque. Elle voit mal ce qu'il ajoute ailleurs. La précision fait l'inverse.
:::

:::recap refs=P3,K17/1 kp=IA-404.C6:variete titre="Précision et couverture"
:::

## Créer, ou recopier {#S5}

:::predire ref=K22 kp=IA-404.C6:recopie titre="Une distance de 2"
Deux images côte à côte, un air de famille.
--- apres ---
**Il faut un repère.** Les vraies images de test n'ont pas servi à l'entraînement. Leur distance à l'exemple le plus proche dit ce qui est normal pour une image neuve.
:::

:::exemple ref=K23/3 kp=IA-404.C6:recopie pourquoi_apres=1 titre="Proche par rapport à quoi ?"
Ton image : distance 2. Images de test : 40 en moyenne.
--- etape but="Le rapport" ---
$2 / 40 = 0{,}05$.
--- etape but="La lecture" ---
Vingt fois plus proche qu'une image neuve ordinaire : elle est suspecte. Ce n'est pas encore une preuve, il reste à regarder les deux images.
:::

:::carte ref=K25 kp=IA-404.C6:recopie titre="La chasse aux copies"
Un million d'images, et une seule paire d'yeux.
:::

:::carte ref=K24 kp=IA-404.C6:recopie titre="Compter les suspectes"
Chaque image est ici un seul nombre. Le principe reste le même.
:::

:::piege ref=K26 kp=IA-404.C6:recopie confiance=oui titre="« Plus aucun risque »"
Le nettoyage a pris trois semaines. Tout le monde veut y croire.
--- apres ---
Que garder de cette affirmation ? **La cause principale, sans le « que ».** Retirer les doublons aide. La recherche de copies reste à faire après.
:::

:::recap refs=P4,K23/1 kp=IA-404.C6:recopie titre="La recopie"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-404.C6:vraisemblance titre="« Pourquoi la calculer ? »"
Elle a lu les mêmes articles que toi.
--- apres ---
Le raisonnement : dire de quelles images part la mesure. En deux phrases : **« Elle part des vraies images, donc elle voit les oublis. Elle voit mal les déchets, donc j'ajoute des tirages. »**
:::

:::predire ref=K28 kp=IA-404.C6:nuages titre="« De 14 à 12 »"
Il montre la courbe du doigt.
--- apres ---
Ajoute une mesure du hasard : **refaire le calcul sur plusieurs tirages du même modèle.** Si la note varie déjà de 2 d'un tirage à l'autre, le progrès n'est pas établi.
:::

:::carte ref=K29 kp=IA-404.C6:variete titre="« Et la variété ? »"
On te laisse le tableau et une minute.
:::

:::carte ref=K30 kp=IA-404.C6:recopie titre="« Recopie-t-il nos données ? »"
La question vient de la juriste, au bout de la table.
:::

:::recap refs=K11/2,K17/2 kp=IA-404.C6:nuages titre="Avant de partir"
:::
