## La lame tournée {#S1}

:::mission ref=K01 kp=IA-507.C2:deux retour=S2 titre="La lame tournée"
Un laboratoire inventé, un microscope, une seule cellule.
--- apres ---
**Une symétrie est une décision sur le monde.** Si tourner la lame ne change pas la maladie, on peut l'écrire dans la forme du réseau, au lieu d'espérer qu'il le découvre. Il faut alors vérifier que c'est vrai, et compter ce que cela économise.
:::

:::predire ref=K02 kp=IA-507.C2:limite titre="Des chiffres dans tous les sens"
Dix chiffres écrits sur des bouts de papier, jetés sur la table.
--- apres ---
**Une symétrie fausse efface de l'information.** Pour une cellule, le sens est du bruit. Pour un chiffre, il compte parfois. Avant d'imposer une symétrie, demande si la bonne réponse la respecte.
:::

## Ne pas bouger, ou bouger avec {#S2}

:::exemple ref=K03/3 kp=IA-507.C2:deux pourquoi_apres=1 titre="Suivre le défaut"
Case 30, puis 5 vers la droite, puis 12 vers la gauche.
--- etape but="Le premier décalage" ---
$30 + 5 = 35$.
--- etape but="Le second" ---
$35 - 12 = 23$. Le détecteur n'a pas besoin de réapprendre : sa réponse suit l'image. S'il comptait seulement les défauts, sa réponse n'aurait pas bougé : il serait **invariant**.
:::

:::classer ref=K04 kp=IA-507.C2:deux titre="Reste, ou tourne ?"
Trois demandes, un même quart de tour.
:::

:::carte ref=K06 kp=IA-507.C2:deux lire=def-deux titre="Deux chemins, une arrivée"
Bouger puis calculer, ou calculer puis bouger.
:::

:::estompe ref=K07 kp=IA-507.C2:deux montrer=0 titre="Suivre, puis oublier"
**L'idée** : une étape suit le mouvement, la dernière l'oublie.
--- etape but="Une case" ---
Elle et sa voisine.
--- etape but="On décale" ---
Calcule toute la nouvelle sortie, puis cherche.
--- etape but="On additionne" ---
L'ordre des cases compte-t-il encore ?
:::

:::carte ref=K08 kp=IA-507.C2:deux titre="La moyenne au milieu"
Un collègue veut simplifier le réseau.
:::

:::piege ref=K05 kp=IA-507.C2:deux confiance=oui titre="« Il ne bouge pas »"
Cent lames, quatre sens, aucune réponse qui change.
--- apres ---
Que mesures-tu en plus ? **L'exactitude.** L'invariance dit que deux réponses sont égales. Elle ne dit pas qu'elles sont justes.
:::

:::recap refs=P1,K03/1 kp=IA-507.C2:deux titre="Reste ou suit"
:::

## Un même motif partout {#S3}

:::predire ref=K09 kp=IA-507.C2:partage titre="Une tache à droite"
Mille images d'entraînement, mille taches à gauche.
--- apres ---
**Une couche dense apprend chaque place séparément.** Si une tache a le même sens partout, on peut utiliser les mêmes poids partout. Ce qui est appris à gauche sert alors à droite.
:::

:::exemple ref=K10/3 kp=IA-507.C2:partage pourquoi_apres=1 titre="Le compte des poids"
90 cases vers 90 cases, un motif de 9 poids.
--- etape but="La couche dense" ---
$90 \times 90 = 8\,100$ poids.
--- etape but="Le rapport" ---
$8\,100 / 9 = 900$ fois moins. Deux économies se cumulent : le motif ne regarde que 9 cases voisines, et il garde les mêmes poids à chaque place.
:::

:::carte ref=K12 kp=IA-507.C2:partage titre="Faire glisser le motif"
Deux poids, une liste, une boucle.
:::

:::estompe ref=K11 kp=IA-507.C2:partage montrer=0 titre="Pourquoi une colonne suffit"
**L'idée** : une case allumée en dit assez pour toutes les autres.
--- etape but="Déplacer la case" ---
La réponse glisse comme l'entrée, puis grandit comme elle.
--- etape but="Ajouter deux cases" ---
La couche est linéaire.
--- etape but="Compter" ---
Combien de nombres faut-il connaître, et combien en avait-on ?
:::

:::carte ref=K14 kp=IA-507.C2:partage titre="De tête"
Pas de calculatrice, juste des puissances de dix.
:::

:::carte ref=K13 kp=IA-507.C2:partage titre="Au bord de l'image"
Le motif dépasse d'une case.
:::

:::recap refs=P2,K10/1 kp=IA-507.C2:partage titre="Le partage"
:::

## Les quatre quarts de tour {#S4}

:::predire ref=K15 kp=IA-507.C2:quart titre="Quatre avis, une moyenne"
Tu poses la photo, tu la tournes, tu notes. Quatre fois.
--- apres ---
**Essayer tous les sens rend la réponse invariante**, même si le modèle de départ ne l'est pas. Cela marche parce que quatre quarts de tour ramènent au départ.
:::

:::estompe ref=K17 kp=IA-507.C2:quart montrer=0 titre="La preuve, avec des nombres"
**L'idée** : tourner l'image échange les scores entre eux.
--- etape but="Un quart de tour" ---
La case qui compte double a changé.
--- etape but="La moyenne" ---
Quatre sens, quatre scores.
--- etape but="On part d'ailleurs" ---
Écris les scores dans leur nouvel ordre.
:::

:::carte ref=K19 kp=IA-507.C2:quart lire=prop-moyenne titre="Le meilleur sens"
On peut aussi garder le plus grand score.
:::

:::exemple ref=K16/3 kp=IA-507.C2:quart pourquoi_apres=1 titre="Le prix des quatre sens"
10 cartes en 4 sens, 20 motifs de taille 5 × 5.
--- etape but="Un motif" ---
Il lit $10 \times 4 = 40$ cartes, avec 25 poids chacune : $1\,000$ poids.
--- etape but="Tous les motifs" ---
$20 \times 1\,000 = 20\,000$. Pour chaque sens de sortie, on tourne les carrés de poids et on décale d'un cran les sens reçus. Aucun poids nouveau.
:::

:::manipuler modele=fonction famille=affine ref=K21 kp=IA-507.C2:quart titre="Ton budget de poids" m=288 p=720 x=4 x_min=0 x_max=20 x_pas=1 y_min=0 y_max=6500 nom_x="motifs" nom_y="poids" niveau=5040 sans=formule,racines masquer=antecedent
Ajoute des motifs. Où finit le budget ?
--- apres ---
**Le budget se dépense comme on veut.** À poids égaux, une symétrie permet d'avoir plus de cartes en sortie. On peut aussi garder les mêmes cartes, et payer moins.
:::

:::estompe ref=K20 kp=IA-507.C2:quart montrer=0 titre="À taille égale"
**L'idée** : pour comparer honnêtement, on garde autant de poids.
--- etape but="Sans rotation" ---
Entrée, sortie, taille du motif.
--- etape but="Avec rotation" ---
Que lit chaque motif, maintenant ?
--- etape but="Revenir au même total" ---
On réduit l'entrée et la sortie. Leur produit compte.
:::

:::carte ref=K18 kp=IA-507.C2:quart lire=prop-couche titre="De l'image à la réponse"
Cinq étiquettes tombées du schéma.
:::

:::recap refs=P3,K16/1 kp=IA-507.C2:quart titre="Les quatre sens"
:::

## Quand la symétrie trompe {#S5}

:::carte ref=K22 kp=IA-507.C2:limite titre="Deux images, un seul score"
L'une a une case très claire. L'autre est toute grise.
:::

:::carte ref=K25 kp=IA-507.C2:limite titre="Une case sur deux"
Le réseau va deux fois plus vite. À quel prix ?
:::

:::piege ref=K26 kp=IA-507.C2:limite confiance=oui titre="« C'est pareil »"
Une ligne de code tourne les images d'entraînement. Aucun réseau spécial.
--- apres ---
Comment le vérifies-tu ? **Tu tournes des images neuves, et tu comptes les réponses qui changent.** Cette méthode garde un avantage : elle accepte tous les angles, pas seulement les quarts de tour.
:::

:::exemple ref=K23/3 kp=IA-507.C2:limite pourquoi_apres=1 titre="Combien d'images d'écart ?"
6,4 % contre 6,1 %, sur 10 000 images.
--- etape but="L'écart" ---
$6{,}4 - 6{,}1 = 0{,}3$ point.
--- etape but="En images" ---
$10\,000 \times 0{,}3 / 100 = 30$. Le premier fait 640 erreurs. Avec d'autres images de test, ce compte bougerait d'environ 25, la racine de 640. Un écart de 30 mérite donc un second essai.
:::

:::piege ref=K24 kp=IA-507.C2:limite confiance=oui titre="« Le concurrent gagne »"
Deux lignes d'un tableau, et un gagnant en gras.
--- apres ---
Que demandes-tu avant de conclure ? **Plusieurs entraînements de chaque réseau.** Un même réseau, relancé avec un autre départ au hasard, ne refait pas exactement la même erreur.
:::

:::recap refs=P4,K23/1 kp=IA-507.C2:limite titre="Les limites"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-507.C2:deux titre="« Quelle différence ? »"
Elle a écrit les deux mots au tableau.
--- apres ---
Ajoute la formule en une phrase : **« Équivariant : tourner puis calculer, ou calculer puis tourner, donne le même résultat. »** Puis cite une tâche pour chaque mot.
:::

:::carte ref=K28 kp=IA-507.C2:partage titre="« Si peu de poids ? »"
Il compare deux schémas de réseaux.
:::

:::predire ref=K29 kp=IA-507.C2:quart titre="« Et le maximum ? »"
Le schéma a six couches. Elle te tend le feutre.
--- apres ---
Une phrase de plus montre que tu as compris : **les couches équivariantes peuvent garder le sens de chaque partie, le maximum sur les sens l'efface.** On le place donc le plus tard possible.
:::

:::carte ref=K30 kp=IA-507.C2:limite titre="« Quand dites-vous non ? »"
La dernière question, posée debout.
:::

:::recap refs=K10/2,K16/2 kp=IA-507.C2:partage titre="Avant de partir"
:::
