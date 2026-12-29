## Un hôtel complet {#S1}

:::mission ref=K01 kp=MATH-205.C3:infinis retour=S6 titre="Une chambre dans un hôtel plein"
Il n'y a pas de dernière chambre.
--- apres ---
Pour comparer deux ensembles, même infinis, on relie leurs éléments un par un. Si personne ne reste seul, ils ont la même taille.
:::

:::predire ref=K02 kp=MATH-205.C3:fleches titre="Des chaussettes dans le noir"
Imagine le tirage le plus malchanceux.
--- apres ---
Trop d'objets, pas assez de tiroirs : c'est le **principe des tiroirs**, un des outils les plus simples et les plus forts des maths.
:::

## Dedans, dehors {#S2}

:::predire ref=K03/1 kp=MATH-205.C3:parties titre="Combien de pizzas ?"
Chaque garniture : oui, ou non.
--- apres ---
Choisir une pizza, c'est choisir un **sous-ensemble** des garnitures.
:::

:::classer ref=K04 kp=MATH-205.C3:parties titre="Appartenir ou être inclus"
Demande-toi si tu tiens un élément, ou un ensemble.
:::

:::exemple ref=K05/1 kp=MATH-205.C3:parties pourquoi_apres=1 titre="2 entrées, 3 plats"
$A$ : 2 entrées. $B$ : 3 plats.
--- etape but="Fixer le premier choix" ---
Avec la première entrée : 3 repas possibles.
--- etape but="Recommencer pour chaque entrée" ---
$2 \times 3 = 6$ couples.
:::

:::estompe ref=K06 kp=MATH-205.C3:parties montrer=0 titre="Avec ou sans x"
**L'idée** : les sous-ensembles vont par deux.
--- etape but="Tous" ---
Dedans ou dehors, 5 fois.
--- etape but="Sans x" ---
Il reste 4 éléments à choisir.
--- etape but="Avec x" ---
Les autres.
:::

:::piege ref=K07 kp=MATH-205.C3:parties confiance=oui titre="La boîte qui contient une boîte vide"
Compte ce que contient la seconde boîte.
--- apres ---
Combien d'éléments ? Zéro pour l'ensemble vide, un pour l'ensemble qui le contient. Un ensemble peut être l'élément d'un autre.
:::

:::recap refs=P1,K08/1 kp=MATH-205.C3:parties titre="Compter des sous-ensembles"
:::

## Ranger en familles {#S3}

:::predire ref=K09 kp=MATH-205.C3:relations titre="L'horloge oublie"
Où est l'aiguille ?
--- apres ---
Décider que deux choses différentes sont « pareilles », c'est ranger le monde en familles.
:::

:::classer ref=K10 kp=MATH-205.C3:relations titre="Trois tests pour une relation"
Soi-même, les deux sens, de proche en proche.
:::

:::estompe ref=K12 kp=MATH-205.C3:relations montrer=0 titre="Une différence multiple de 5"
**L'idée** : traduire chaque test en une petite égalité.
--- etape but="Soi-même" ---
Calcule $a - a$.
--- etape but="Les deux sens" ---
Change le signe.
--- etape but="De proche en proche" ---
Ajoute les deux égalités.
:::

:::carte ref=K11/1 kp=MATH-205.C3:relations lire=def-classes titre="La taille d'une famille"
Écris les membres, un par un.
:::

:::piege ref=K13 kp=MATH-205.C3:relations confiance=oui titre="Le test inutile ?"
Cherche un élément qui échappe au raisonnement.
--- apres ---
D'où sort le $b$ de la preuve ? On a supposé qu'il existait. Un élément isolé n'a aucun $b$ : le premier test reste obligatoire.
:::

:::recap refs=P2,K14/1 kp=MATH-205.C3:relations titre="Des familles séparées"
:::

## Des flèches {#S4}

:::predire ref=K15 kp=MATH-205.C3:fleches titre="Cinq personnes, quatre chaises"
Cherche ce qui arrive dans **tous** les cas.
--- apres ---
Une fonction, ce sont des flèches : une seule part de chaque point de départ.
:::

:::classer ref=K16 kp=MATH-205.C3:fleches figure=fleches titre="Collision ou oubli ?"
Les flèches vont de gauche à droite.
:::

:::carte ref=K17/1 kp=MATH-205.C3:fleches titre="Un code sans répétition"
Case après case.
:::

:::carte ref=K20/1 kp=MATH-205.C3:fleches titre="Compter toutes les fonctions"
Qui choisit ? Chaque élément de départ.
:::

:::carte ref=K18/1 kp=MATH-205.C3:fleches lire=prop-tiroirs titre="Le tiroir le plus plein"
Range le plus également possible.
:::

:::piege ref=K19 kp=MATH-205.C3:fleches confiance=oui titre="La même formule, deux fonctions"
Compare $f(-3)$ et $f(3)$.
--- apres ---
Quels sont les nombres de départ ? Une fonction, c'est un départ, une arrivée et une règle. Change le départ, et la réponse change.
:::

:::recap refs=P3,K32/1 kp=MATH-205.C3:fleches titre="Être sûr, dans le pire des cas"
:::

## Compter l'infini {#S5}

:::predire ref=K21 kp=MATH-205.C3:infinis titre="Tous, ou un sur deux ?"
Essaie de former des couples.
--- apres ---
Un ensemble infini peut avoir la même taille qu'une de ses parties. C'est impossible avec un ensemble fini.
:::

:::manipuler ref=K33 kp=MATH-205.C3:infinis modele=fonction famille=affine m=2 p=0 x=0 x_min=0 x_max=10 x_pas=1 niveau=14 y_min=0 y_max=22 nom_x="numéro" nom_y="nombre pair" sans=formule,racines masquer=antecedent titre="Un numéro pour chaque pair"
Avance d'un numéro à la fois.
:::

:::carte ref=K22/1 kp=MATH-205.C3:infinis lire=def-denombrable titre="Une liste qui n'oublie personne"
Les positifs et les négatifs, à tour de rôle.
:::

:::carte ref=K23 kp=MATH-205.C3:infinis lire=prop-cantor titre="La diagonale de Cantor"
Une preuve par l'absurde, en quatre temps.
:::

:::carte ref=K25 kp=MATH-205.C3:infinis titre="Fabriquer l'absent"
Descends en diagonale, une décimale par nombre.
:::

:::piege ref=K24 kp=MATH-205.C3:infinis confiance=oui titre="Et si on l'ajoutait ?"
Regarde la nouvelle liste.
--- apres ---
La preuve parlait-elle d'une liste précise ? Non : elle bat **toutes** les listes, même réparées mille fois.
:::

:::recap refs=P4,K26/1 kp=MATH-205.C3:infinis titre="Numéros et chambres"
:::

## Comme en examen {#S6}

:::carte ref=K27/1 kp=MATH-205.C3:parties titre="Un ensemble dans l'autre"
Raisonne sur un seul élément.
:::

:::carte ref=K28 kp=MATH-205.C3:relations titre="Tous les partages de trois personnes"
Classe-les par taille de groupes.
:::

:::carte ref=K29 kp=MATH-205.C3:fleches titre="Six nombres parmi dix"
Fabrique toi-même les tiroirs.
:::

:::carte ref=K30/1 kp=MATH-205.C3:infinis titre="Ranger les couples"
Compte diagonale par diagonale.
:::

:::carte ref=K31 kp=MATH-205.C3:infinis titre="Les limites d'un ordinateur"
Compare deux infinis.
:::

:::recap refs=K18/2,K32/2 kp=MATH-205.C3:fleches titre="Deux derniers contrôles"
:::
