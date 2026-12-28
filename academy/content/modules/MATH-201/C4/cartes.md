## Le plus près possible {#S1}

:::mission ref=K01 kp=MATH-201.C4:normales retour=S7 titre="Trois mesures qui ne s'accordent pas"
On remet en eau un vieux canal. Une géomètre et son apprenti mesurent depuis le seuil de l'écluse. Les trois mesures sont soignées, et pourtant elles se contredisent. Il faut écrire deux hauteurs sur le plan.
--- apres ---
Jeter une mesure, c'est décider qu'elle porte toute la faute. Partager au plus juste demande une règle. Tu vas la construire avec un seul outil : l'angle droit.
:::

:::predire ref=K02 kp=MATH-201.C4:projection titre="Le point le plus proche"
Commençons petit : une droite, et un point $b$ en dehors. Fie-toi à ton œil, puis calcule les trois distances.
--- apres ---
Le plus proche n'est pas juste en dessous. Est-ce vraiment le meilleur de **toute** la droite, ou seulement des trois ?
:::

:::manipuler modele=fonction famille=trinome a=5 b=-30 c=65 x=0 x_min=0 x_max=6 x_pas=0.5 y_min=0 y_max=70 lettre=t sans=sommet,delta,racines nom_y="distance au carré" ref=K03 kp=MATH-201.C4:projection titre="Avancer sur la droite"
Tu avances sur la droite : le point est $t(2 \,; 1)$. La courbe donne le carré de sa distance à $(4 \,; 7)$. Règle $t$ et cherche le creux.
--- apres ---
Au creux, le point est $(6 \,; 3)$ et ce qui reste de $b$ est $(-2 \,; 4)$. Calcule son produit scalaire avec $(2 \,; 1)$ : $-4 + 4 = 0$. Un angle droit.
:::

:::carte ref=K04/1 kp=MATH-201.C4:projection lire=def-projection titre="Le mot : projection orthogonale"
La **projection orthogonale** de $b$ sur la droite de $v$ est le point $p$ de la droite dont le **reste** $b - p$ est perpendiculaire à $v$ :
$$p = \dfrac{b \cdot v}{v \cdot v}\,v.$$
:::

:::estompe ref=K05 kp=MATH-201.C4:projection montrer=0 titre="Pourquoi l'angle droit gagne"
**L'idée** : aller de $b$ à un autre point $y$ en passant par $p$, puis utiliser Pythagore.
--- etape but="Comparer avec un autre point" ---
$b - y = (b - p) + (p - y)$, et ces deux morceaux sont perpendiculaires.
--- etape but="Pythagore" ---
$\lVert b - y \rVert^2 = \lVert b - p \rVert^2 + \lVert p - y \rVert^2$.
--- etape but="Conclure" ---
Le dernier terme n'est jamais négatif. La distance est la plus petite quand $y = p$, et seulement là.
:::

:::piege ref=K06 kp=MATH-201.C4:projection confiance=oui titre="Un angle droit, ça suffit ?"
L'apprenti projette sur un **plan**. Il teste un angle, il est droit, il range sa règle.
--- apres ---
Pour un plan, le reste doit être perpendiculaire à **chaque** vecteur d'une famille qui l'engendre. Un seul test oublié, et on peut encore s'approcher.
:::

## Des directions bien rangées {#S2}

:::predire ref=K07 kp=MATH-201.C4:orthonormee titre="Deux ombres pour un plan"
Le plan est donné par deux directions perpendiculaires. Projette $b$ sur chacune, puis additionne.
--- apres ---
Aucun système à résoudre : chaque direction s'occupe de sa part sans gêner l'autre. C'est le grand avantage des angles droits.
:::

:::carte ref=K08/1 kp=MATH-201.C4:orthonormee lire=def-orthonormee titre="Les mots : orthogonale, orthonormée"
Une base est **orthogonale** si ses vecteurs sont perpendiculaires deux à deux. Elle est **orthonormée** si, en plus, chacun est de longueur $1$. On passe de l'une à l'autre en divisant chaque vecteur par sa longueur.
:::

:::carte ref=K20 kp=MATH-201.C4:orthonormee titre="La page du livre"
« Soit $F$ un sous-espace et $(e_1, \dots, e_k)$ une base orthonormée de $F$. La projection de $b$ sur $F$ est $\sum (b \cdot e_i)\,e_i$. »

Traduis : une ombre par direction, et on additionne. Longueurs $1$, donc rien à diviser.
:::

:::piege ref=K09 kp=MATH-201.C4:orthonormee confiance=oui titre="Des ombres qui se marchent dessus"
Même recette, mais les deux directions ne sont plus perpendiculaires.
--- apres ---
$(1 \,; 0)$ et $(1 \,; 1)$ vont en partie dans le même sens. Cette part commune est comptée deux fois. Il faut d'abord redresser la base.
:::

:::predire ref=K10 kp=MATH-201.C4:gram-schmidt titre="Redresser une direction"
Pour rendre deux directions perpendiculaires, garde la première et enlève à la seconde ce qui lui ressemble : son ombre.
--- apres ---
$(2 \,; -2 \,; 1)$ est perpendiculaire à $u$, et le plan n'a pas changé : on a seulement retiré un multiple de $u$.
:::

:::exemple ref=K11 kp=MATH-201.C4:gram-schmidt pourquoi_apres=3 titre="Trois directions, l'une après l'autre"
Base de départ : $(1 \,; 2 \,; 2)$, $(3 \,; 0 \,; 3)$, $(5 \,; 1 \,; 1)$.
--- etape but="Garder la première" ---
$u = (1 \,; 2 \,; 2)$.
--- etape but="Redresser la deuxième" ---
$w = (3 \,; 0 \,; 3) - u = (2 \,; -2 \,; 1)$.
--- etape but="Redresser la troisième" ---
Ombres sur $u$ et sur $w$ : coefficients $1$ et $1$. Il reste $(5 \,; 1 \,; 1) - u - w = (2 \,; 1 \,; -2)$.
--- etape but="Contrôler" ---
Trois produits scalaires nuls, trois longueurs égales à $3$. C'est la méthode de **Gram-Schmidt**.
:::

:::estompe ref=K12 kp=MATH-201.C4:gram-schmidt montrer=1 parties=b,c titre="À toi de redresser"
$u = (1 \,; 1 \,; 1)$, $a = (4 \,; 1 \,; 1)$, $c = (3 \,; 3 \,; -3)$.
--- etape but="La deuxième direction" ---
$a - 2u = (2 \,; -1 \,; -1) = w$.
--- etape but="Les deux ombres de c" ---
$\frac{c \cdot u}{u \cdot u} = 1$ et $\frac{c \cdot w}{w \cdot w} = 1$.
--- etape but="Ce qui reste" ---
$c - u - w = (0 \,; 3 \,; -3)$.
:::

:::recap refs=P1,K04/2 titre="Sans regarder"
:::

## Le système qui n'a pas de solution {#S3}

:::predire ref=K13 kp=MATH-201.C4:normales figure=plan-ombre titre="Viser à côté, mais au plus près"
Retour au canal. $x_1$ et $x_2$ sont les hauteurs des quais A et B. Trois équations : $x_1 = 12$, $x_2 = 20$, $x_2 - x_1 = 11$. Les mesures forment un vecteur $b$, hors du plan des réponses possibles.
--- apres ---
Résoudre « au mieux », c'est donc projeter $b$ sur le plan fabriqué par les colonnes. Et tu sais ce qui trahit une projection : l'angle droit.
:::

:::carte ref=K14/1 kp=MATH-201.C4:normales lire=def-moindres-carres titre="Les mots : résidu, moindres carrés"
Le **résidu** est ce qui sépare la mesure du calcul : $e = b - A\hat{x}$. La solution des **moindres carrés**, notée $\hat{x}$ (« x chapeau »), rend la somme des carrés des résidus la plus petite possible.
:::

:::carte ref=K15 kp=MATH-201.C4:normales lire=prop-normales titre="La preuve, à remonter"
Il n'y a qu'une idée, l'angle droit, écrite une fois par colonne puis empilée. Remets les lignes dans l'ordre.
:::

:::exemple ref=K16 kp=MATH-201.C4:normales pourquoi_apres=3 titre="Les hauteurs du canal"
$$A = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ -1 & 1 \end{pmatrix}, \quad b = \begin{pmatrix} 12 \\ 20 \\ 11 \end{pmatrix}$$
--- etape but="Construire" ---
$A^\top A = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$ et $A^\top b = \begin{pmatrix} 1 \\ 31 \end{pmatrix}$.
--- etape but="Résoudre" ---
$2x_1 - x_2 = 1$ et $-x_1 + 2x_2 = 31$ : $\hat{x} = (11 \,; 21)$.
--- etape but="Lire les résidus" ---
$12 - 11 = 1$, $20 - 21 = -1$, $11 - 10 = 1$.
:::

:::piege ref=K17 kp=MATH-201.C4:normales confiance=oui titre="Simplifier des deux côtés"
$A^\top$ apparaît à gauche et à droite. La tentation est grande.
--- apres ---
On simplifie par une matrice seulement si elle est inversible. $A^\top$ écrase le résidu : c'est même tout son rôle.
:::

:::estompe ref=K18 kp=MATH-201.C4:normales montrer=0 titre="Pourquoi il n'y a qu'une réponse"
**L'idée** : si $A^\top A$ écrase $x$, alors $A$ l'écrase déjà. Une longueur nulle le montre.
--- etape but="Reconnaître une longueur" ---
$(Ax)^\top (Ax) = \lVert Ax \rVert^2$.
--- etape but="Multiplier par x transposé" ---
$A^\top A x = 0$ donne $x^\top A^\top A x = \lVert Ax \rVert^2 = 0$, donc $Ax = 0$.
--- etape but="Utiliser les colonnes" ---
Les colonnes sont libres : $x = 0$. Donc $A^\top A$ est inversible, et $\hat{x}$ est unique.
:::

:::python kp=MATH-201.C4:normales titre="La machine est-elle d'accord ?"
```python
import numpy as np
A = np.array([[1, 0], [0, 1], [-1, 1]])
b = np.array([12, 20, 11])
x, carres, rang, _ = np.linalg.lstsq(A, b, rcond=None)
print(x.round(6), carres.round(6), rang)
print((b - A @ x).round(6))
```
```sortie
[11. 21.] [3.] 2
[ 1. -1.  1.]
```
--- apres ---
`lstsq` veut dire « moindres carrés ». Elle rend la solution, la somme des carrés des résidus et le rang de $A$. Un rang plus petit que le nombre de colonnes signale des colonnes liées.
:::

:::recap refs=P2,K08/2 titre="Sans regarder"
:::

## Projeter deux fois {#S4}

:::manipuler modele=matrice a=0.8 b=0.4 c=0.4 d=0.2 vx=1 vy=2 vy_min=-3 vy_max=3 vy_pas=0.5 sans=aire masquer=image_v ref=K19 kp=MATH-201.C4:matrice-projection titre="La machine à projeter"
Cette matrice projette tout le plan sur la droite de $(2 \,; 1)$. Règle $v_2$ et cherche deux flèches spéciales : celle qui disparaît, et celle qui ne bouge pas.
--- apres ---
Ce qui est perpendiculaire à la droite disparaît. Ce qui est déjà sur la droite ne bouge plus : projeter deux fois ne change rien.
:::

:::carte ref=K21 kp=MATH-201.C4:matrice-projection lire=def-matrice-projection titre="Le mot : matrice de projection"
$p = A\hat{x}$ s'écrit $p = \Pi b$, avec, si les colonnes de $A$ sont libres :
$$\Pi = A(A^\top A)^{-1}A^\top.$$
Beaucoup de livres la notent $P$. Montre que $\Pi^2 = \Pi$ et $\Pi^\top = \Pi$.
:::

:::classer ref=K22 kp=MATH-201.C4:matrice-projection titre="Projection, ou pas ?"
Trois matrices. Deux tests rapides suffisent : l'appliquer deux fois, puis comparer les cases hors de la diagonale.
:::

:::recap refs=P3,K14/2 titre="Sans regarder"
:::

## Une droite à travers des points {#S5}

:::predire ref=K23 kp=MATH-201.C4:droite titre="Quatre niveaux, une droite"
L'écluse est fermée, l'eau descend. Une droite doit résumer quatre relevés. Calcule les résidus de chaque candidate.
--- apres ---
La meilleure ne passe par **aucun** des quatre points. Elle partage l'erreur entre tous. Reste à la trouver sans deviner.
:::

:::carte ref=K24/1 kp=MATH-201.C4:droite lire=def-droite titre="Une droite, deux colonnes"
Chercher $a + bx$, c'est chercher deux nombres. Chaque mesure donne une équation $a + bx = y$. La première colonne de $A$ ne contient que des $1$, la seconde les jours. Puis on projette, comme pour le canal.
:::

:::exemple ref=K25 kp=MATH-201.C4:droite pourquoi_apres=1 figure=niveaux titre="La droite des niveaux"
Jours $0$ à $3$, niveaux $11$, $7$, $5$, $5$.
--- etape but="Écrire les colonnes" ---
$A = \begin{pmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \\ 1 & 3 \end{pmatrix}$
--- etape but="Construire" ---
$A^\top A = \begin{pmatrix} 4 & 6 \\ 6 & 14 \end{pmatrix}$ et $A^\top b = \begin{pmatrix} 28 \\ 32 \end{pmatrix}$.
--- etape but="Résoudre" ---
$a = 10$ et $b = -2$ : la droite est $10 - 2x$.
:::

:::estompe ref=K26 kp=MATH-201.C4:droite montrer=1 parties=b,c titre="Un autre bassin"
Jours $0$, $1$, $2$ ; niveaux $4$, $3$, $8$ cm.
--- etape but="Le tableau des colonnes" ---
$A^\top A = \begin{pmatrix} 3 & 3 \\ 3 & 5 \end{pmatrix}$.
--- etape but="Le second membre" ---
$A^\top b = (15 \,; 19)$.
--- etape but="Les deux réglages" ---
$3a + 3b = 15$ et $3a + 5b = 19$ : $a = 3$, $b = 2$.
:::

:::piege ref=K27 kp=MATH-201.C4:droite confiance=oui titre="La colonne oubliée"
Mêmes niveaux, même calcul, mais une seule colonne : celle des jours.
--- apres ---
Sans la colonne de $1$, la droite est forcée de passer par zéro. Elle grimpe pour rejoindre des niveaux positifs, et se trompe de sens.
:::

:::pont ref=K28 kp=MATH-201.C4:droite domaine=finance titre="La moyenne est une projection"
Données réelles. Avec la seule colonne de $1$, la meilleure réponse est la moyenne. Mais la moyenne de quatre années dit-elle ce que l'indice a vraiment fait ?
--- apres ---
La moyenne des variations dépasse la croissance réelle : une perte de $19$ % demande plus de $19$ % pour être effacée. Et quatre années passées ne prédisent pas la suivante.
:::

:::recap refs=P4,K24/2 titre="Sans regarder"
:::

## Faire parler les restes {#S6}

:::predire ref=K29 kp=MATH-201.C4:residus figure=niveaux titre="Ce que la droite n'a pas vu"
La droite est la meilleure possible. Regarde maintenant ce qu'elle laisse, **dans l'ordre**.
--- apres ---
Des résidus sans forme sont bon signe. Une forme nette (creux, bosse, alternance) dit que le modèle ignore quelque chose.
:::

:::carte ref=K30/1 kp=MATH-201.C4:residus lire=prop-residus titre="Pourquoi leur somme est nulle"
Le vecteur des résidus est perpendiculaire à chaque colonne de $A$. La colonne de $1$ en fait partie, et un produit scalaire avec elle est une somme. La somme des résidus est donc **toujours** nulle : elle ne prouve rien.
:::

:::predire ref=K31 kp=MATH-201.C4:residus titre="Zéro résidu, modèle sans défaut ?"
L'apprenti ajoute une colonne, celle des $x^2$. Sa courbe passe exactement par les quatre niveaux. Il veut prédire le jour $10$ avec.
--- apres ---
Zéro résidu, et une prédiction absurde : le bassin déborderait. Suivre les points connus et prévoir les suivants sont deux choses différentes.
:::

:::pont ref=K32 kp=MATH-201.C4:orthonormee domaine=finance titre="Couvrir, c'est projeter"
Tu portes quatre risques et tu disposes de deux instruments. Copier au mieux tes risques avec eux, c'est projeter $b$ sur leur plan.
--- apres ---
Prends la position inverse de $2u + 3v$ : il ne te reste que le résidu. C'est le risque que ces instruments ne savent pas fabriquer.
:::

:::travail duree=40 titre="Préparer le projet, sans le résoudre"
Choisis une action et un indice. Écris sur papier les deux colonnes de $A$ pour expliquer les variations de l'action par celles de l'indice. Dis ce que mesurent les deux nombres cherchés. Ne calcule rien.
--- grille ---
- La colonne de $1$ est là, et son rôle est expliqué.
- Les unités des deux colonnes sont écrites.
- Un résidu est raconté en une phrase, avec une cause possible.
- Une raison de se méfier du résultat est donnée.
--- apres ---
Garde cette feuille : le projet du module commence exactement là.
:::

:::recap refs=P5,K30/2 titre="Sans regarder"
:::

## Comme un quant {#S7}

:::carte ref=K33 kp=MATH-201.C4:projection titre="À toi : la distance à un plan"
On peut chercher deux vecteurs du plan, les redresser et projeter. Il existe un chemin d'une ligne.
:::

:::carte ref=K34 kp=MATH-201.C4:normales titre="À toi : une mesure de plus"
La même mesure, faite deux fois, donne deux fois le même nombre. A-t-on appris quelque chose ?
:::

:::carte ref=K35 kp=MATH-201.C4:matrice-projection titre="À toi : l'autre moitié"
Une projection garde une part et jette l'autre. Une seule soustraction échange les rôles.
:::

:::carte ref=K36 kp=MATH-201.C4:orthonormee titre="À toi : deux instruments presque jumeaux"
Les données bougent d'un centième. Regarde ce qui bouge avec elles, et ce qui ne bouge presque pas.
:::

:::carte ref=K37 kp=MATH-201.C4:residus confiance=oui titre="À toi : le modèle sans faute"
Un collègue te montre un ajustement sans aucun résidu et te demande de signer.
:::
