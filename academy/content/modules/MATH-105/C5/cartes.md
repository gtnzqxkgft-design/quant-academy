## L'aire d'un parallélogramme {#S1}

:::mission ref=K01 kp=MATH-105.C5:inversible retour=S5 titre="Une erreur d'un demi pour cent"
Une mesure a très légèrement changé. Réponds avec ton intuition, puis dis si tu en es sûr.
--- apres ---
Un seul nombre l'annonçait avant tout calcul : $1 \times 1{,}01 - 1 \times 1 = 0{,}01$, presque nul. C'est le **déterminant**. Quand il est tout petit devant les nombres de départ, méfie-toi de la réponse : un rien la fait basculer.
:::

:::predire ref=K02 kp=MATH-105.C5:determinant figure=decoupage titre="Une aire sans hauteur"
Deux flèches portent un parallélogramme. Personne ne te donne sa hauteur, et tu n'en as pas besoin. Regarde les morceaux en trop.
--- apres ---
Tu viens de calculer $4 \times 3 - 1 \times 1$ sans le savoir. Toujours ? C'est ce qu'on va prouver.
:::

:::carte ref=K03 kp=MATH-105.C5:determinant lire=def-determinant titre="Le mot : déterminant"
$$\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc$$
Ce nombre est le **déterminant** de la matrice, noté $\det A$. La diagonale qui descend, **moins** celle qui monte. Range les deux flèches en colonnes : il donne l'aire de leur parallélogramme.
:::

:::estompe ref=K04 kp=MATH-105.C5:determinant montrer=1 figure=decoupage-lettres titre="La démonstration, par découpage"
**L'idée** : l'aire cherchée est celle du rectangle, moins celle des morceaux. Refais le calcul de tout à l'heure avec des lettres.
--- etape but="Le rectangle" ---
Largeur $a + b$, hauteur $c + d$.
--- etape but="Les morceaux" ---
Deux rectangles $b$ sur $c$ : $2bc$. Les triangles, deux par deux : $ac$ et $bd$.
--- etape but="La différence" ---
$ac + ad + bc + bd - 2bc - ac - bd = ad - bc$.
:::

:::manipuler modele=matrice a=2 b=0 b_min=0 b_max=6 b_pas=1 c=3 d=6 ref=K05 kp=MATH-105.C5:inversible titre="L'aire qui disparaît"
Déplace la seconde flèche et surveille le parallélogramme gris. À un moment, il n'y a plus rien.
--- apres ---
Quand les deux colonnes sont alignées, tout le plan tombe sur une droite. Après $4$, l'aire revient, mais négative : les deux flèches ont échangé leurs places.
:::

:::carte ref=K06 kp=MATH-105.C5:inversible lire=prop-inversible titre="Un seul nombre décide"
Si $\det A \neq 0$, chaque arrivée a un départ et un seul : $A$ est **inversible**. Si $\det A = 0$, le plan est écrasé, et on ne peut plus revenir en arrière.
:::

:::carte ref=K07 kp=MATH-105.C5:determinant lire=prop-aires titre="À quoi sert le signe"
Une matrice multiplie **toutes** les aires par le même nombre : la valeur de son déterminant, sans le signe. Le signe dit autre chose : si le dessin a été retourné.
:::

:::pont ref=K08 kp=MATH-105.C5:inversible domaine=ia titre="Flouter, c'est oublier"
Peut-on toujours retrouver l'image nette derrière une image floue ? Prends le flou le plus simple : deux points, une moyenne.
--- apres ---
Un programme qui « restaure » une telle image ne retrouve pas l'information : elle n'existe plus. Il invente la plus vraisemblable. La différence compte, sur une photo de famille comme sur une radio.
:::

## Revenir en arrière {#S2}

:::predire ref=K09 kp=MATH-105.C5:inverse titre="Défaire un geste"
Quand la matrice n'a que deux nombres, sur la diagonale, défaire est facile. Essaie.
--- apres ---
Chaque direction était étirée séparément, on la réduit séparément. Dès que les deux directions se mélangent, il faut mieux.
:::

:::manipuler modele=matrice a=2 b=1 c=1 d=2 vx=0 vx_min=-1 vx_max=3 vx_pas=1 vy=0 vy_min=-1 vy_max=3 vy_pas=1 ref=K10 kp=MATH-105.C5:inverse titre="D'où vient cette flèche ?"
Tu connais l'arrivée, tu cherches le départ. Règle la flèche de départ jusqu'à ce que son image soit la bonne.
--- apres ---
Pour chaque arrivée, un seul départ. Si l'on recommençait avec toutes les arrivées possibles, on obtiendrait un nouveau tableau, qui revient en arrière.
:::

:::carte ref=K11 kp=MATH-105.C5:inverse lire=def-inverse titre="Le mot : inverse"
L'**inverse** de $A$, notée $A^{-1}$, est la matrice qui défait $A$ :
$$A^{-1}A = AA^{-1} = I.$$
Pour contrôler une inverse, une seule chose à faire : **multiplier**.
:::

:::estompe ref=K12 kp=MATH-105.C5:inverse montrer=1 titre="La formule, trouvée par le pivot"
**L'idée** : revenir en arrière, c'est résoudre un système. On le fait une fois avec des lettres, et la formule servira toujours.
--- etape but="Préparer l'élimination de y" ---
$d L_1$ : $adx + bdy = dp$. $b L_2$ : $bcx + bdy = bq$.
--- etape but="Éliminer y" ---
En soustrayant : $(ad - bc)x = dp - bq$.
--- etape but="Éliminer x" ---
Avec $aL_2 - cL_1$ : $(ad - bc)y = aq - cp$. Il reste à diviser par $ad - bc$, s'il n'est pas nul.
:::

:::carte ref=K13 kp=MATH-105.C5:inverse lire=prop-inverse titre="Trois gestes"
$$\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \frac{1}{ad - bc} \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$$
**Échanger** les deux nombres de la diagonale. **Changer le signe** des deux autres. **Diviser** par le déterminant.
:::

:::exemple kp=MATH-105.C5:inverse ref=K14 pourquoi_apres=3 titre="Une inverse, résolue"
$$A = \begin{pmatrix} 4 & 3 \\ 2 & 2 \end{pmatrix}$$
--- etape but="Le déterminant" ---
$4 \times 2 - 3 \times 2 = 2$. Il n'est pas nul : $A$ est inversible.
--- etape but="L'échange et les signes" ---
$\begin{pmatrix} 2 & -3 \\ -2 & 4 \end{pmatrix}$.
--- etape but="La division, puis le contrôle" ---
$A^{-1} = \begin{pmatrix} 1 & -1{,}5 \\ -1 & 2 \end{pmatrix}$. Contrôle : $\begin{pmatrix} 4 & 3 \\ 2 & 2 \end{pmatrix} \begin{pmatrix} 1 & -1{,}5 \\ -1 & 2 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$.
:::

:::carte ref=K15 kp=MATH-105.C5:inverse titre="À toi, sans aide"
Trois gestes, puis un contrôle : multiplie ta réponse par la matrice de départ avant de valider.
:::

:::piege ref=K16 kp=MATH-105.C5:inverse confiance=oui titre="Case par case"
--- apres ---
L'inverse d'un nombre se prend case par case ; celle d'une matrice, non. Seule exception : les matrices qui n'ont de nombres que sur la diagonale.
:::

:::recap refs=P1,P2 kp=MATH-105.C5:inverse titre="Sans regarder"
:::

## Résoudre avec l'inverse {#S3}

:::predire ref=K17 kp=MATH-105.C5:resoudre titre="Vingt commandes, un seul tableau"
Un atelier reçoit vingt commandes. Le tableau des recettes ne change jamais, seuls les totaux changent. Faut-il refaire vingt pivots ?
--- apres ---
Une inverse calculée une fois, puis une multiplication par commande. Pour **un seul** système, en revanche, le pivot est plus court : les ordinateurs ne calculent presque jamais l'inverse.
:::

:::carte ref=K18 kp=MATH-105.C5:resoudre lire=prop-resoudre titre="Du bon côté"
Si $AX = B$ et si $A$ est inversible, on multiplie **à gauche** par $A^{-1}$ :
$$A^{-1}AX = A^{-1}B, \quad \text{donc} \quad X = A^{-1}B.$$
On ne « divise » jamais par une matrice : on choisit un côté.
:::

:::predire ref=K19 kp=MATH-105.C5:inverse-produit titre="Chaussettes, puis chaussures"
Deux gestes à défaire. Par lequel commences-tu ?
--- apres ---
La transposée d'un produit retournait déjà l'ordre. L'inverse aussi, pour une autre raison : on ne peut pas retirer la chaussette avant la chaussure.
:::

:::estompe ref=K20 kp=MATH-105.C5:inverse-produit montrer=1 titre="La démonstration, en une ligne"
**L'idée** : pour prouver qu'une matrice est l'inverse d'une autre, on les multiplie et on espère $I$.
--- etape but="Écrire le produit" ---
$(AB)(B^{-1}A^{-1}) = ABB^{-1}A^{-1}$.
--- etape but="Simplifier au centre" ---
$BB^{-1} = I$, et $I$ ne change rien : il reste $AA^{-1}$.
--- etape but="Conclure" ---
$AA^{-1} = I$. L'inverse de $AB$ est bien $B^{-1}A^{-1}$.
:::

:::carte ref=K21 kp=MATH-105.C5:inverse-produit lire=prop-inverse-produit titre="Un calcul, pas deux"
$$(AB)^{-1} = B^{-1}A^{-1}$$
Si tu connais déjà les deux inverses, inutile de calculer $AB$. Attention, $(A + B)^{-1}$ n'a **aucune** formule de ce genre.
:::

:::carte ref=K22 kp=MATH-105.C5:inverse-produit lire=prop-det-produit titre="Les agrandissements se multiplient"
$B$ multiplie les aires par $\det B$, puis $A$ par $\det A$. Donc
$$\det(AB) = \det A \times \det B.$$
En particulier, $\det A \times \det A^{-1} = 1$.
:::

:::python kp=MATH-105.C5:resoudre titre="La mission, en Python"
```python
a, b, c, d = 1, 1, 1, 1.01
det = a*d - b*c
print(round(det, 2))
for q in 2.01, 2.02:
    y = (a*q - c*2) / det
    print(round(y, 2))
```
```sortie
0.01
1.0
2.0
```
--- apres ---
`q` est la seconde mesure. Elle bouge de $0{,}01$, le résultat de $1$ : diviser par $0{,}01$, c'est multiplier par cent, les erreurs comprises.
:::

:::carte ref=K23 kp=MATH-105.C5:inversible figure=presque-paralleles titre="Petit, mais pas nul"
Deux équations presque pareilles donnent deux droites presque parallèles. Déplace l'une d'un cheveu : leur point commun file au loin. Le calcul est juste, c'est la **réponse** qui est fragile.
:::

:::piege ref=K24 kp=MATH-105.C5:inversible confiance=oui titre="Un millionième"
--- apres ---
Un déterminant minuscule ne suffit pas pour s'inquiéter. Demande-toi plutôt : les deux colonnes sont-elles **presque alignées** ? C'est cela qui rend un résultat fragile.
:::

:::pont ref=K25 kp=MATH-105.C5:determinant domaine=finance titre="Deux titres presque jumeaux"
Pour répartir un portefeuille, un modèle célèbre inverse le tableau des liens entre les titres. Mesure d'abord ce que devient son déterminant quand deux titres se ressemblent.
--- apres ---
Avec deux titres jumeaux, une prévision changée d'un point peut faire passer les parts de $50$/$50$ à $136$/$-36$. C'est la mission, avec de l'argent. L'exercice de niveau $4$ te le fait calculer.
:::

:::recap refs=P3 kp=MATH-105.C5:resoudre titre="Sans regarder"
:::

## En trois dimensions {#S4}

:::predire ref=K26 kp=MATH-105.C5:determinant-3 titre="Une boîte penchée"
Trois flèches de l'espace portent une boîte. Celle-ci penche. Deux des trois coordonnées qui la font pencher ne servent à rien : lesquelles ?
--- apres ---
Avec des zéros bien placés, le volume se lit. Sans eux, il faut un déterminant de taille trois.
:::

:::carte ref=K27 kp=MATH-105.C5:determinant-3 lire=def-determinant-3 figure=boite-plate titre="Trois petits déterminants"
Chaque nombre de la première ligne multiplie le petit déterminant obtenu en **cachant** sa ligne et sa colonne. On les ajoute avec les signes $+$, $-$, $+$. Le résultat est le volume de la boîte, au signe près.
:::

:::exemple kp=MATH-105.C5:determinant-3 ref=K28 pourquoi_apres=3 titre="Un déterminant de taille 3, résolu"
$$\begin{vmatrix} 2 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 2 & 4 \end{vmatrix}$$
--- etape but="Le premier nombre, 2" ---
$+2 \times (3 \times 4 - 1 \times 2) = 20$.
--- etape but="Le deuxième, 1" ---
$-1 \times (1 \times 4 - 1 \times 0) = -4$.
--- etape but="Le troisième, 0, puis le total" ---
$0$ : inutile de calculer. Total : $20 - 4 = 16$.
:::

:::estompe ref=K29 kp=MATH-105.C5:determinant-3 montrer=1 titre="Un déterminant, avec un peu d'aide"
**L'idée** : trois petits déterminants, trois signes. Écris-les séparément avant d'additionner.
--- etape but="Le premier nombre, 2" ---
$4 \times 5 - 6 \times 0 = 20$, donc $+40$.
--- etape but="Le deuxième, 1" ---
$1 \times 5 - 6 \times 2 = -7$. Avec le signe moins de la règle : $+7$.
--- etape but="Le troisième, 3" ---
$1 \times 0 - 4 \times 2 = -8$, donc $-24$. Total : $23$.
:::

:::carte ref=K30 kp=MATH-105.C5:determinant-3 titre="À toi, sans aide"
Un conseil de métier : si une ligne contient un zéro, place-la mentalement en haut. Un zéro, c'est un petit déterminant de moins. Mais chaque échange de lignes change le signe.
:::

:::piege ref=K31 kp=MATH-105.C5:determinant confiance=oui titre="Et la somme ?"
--- apres ---
Le déterminant aime les **produits**, pas les sommes. Quand une règle te paraît évidente, essaie-la sur $I$ et $-I$ : dix secondes suffisent souvent à la faire tomber.
:::

:::pont ref=K32 kp=MATH-105.C5:determinant-3 domaine=physique titre="Le volume d'un cristal"
Dans un métal, les atomes se répètent sur un réseau régulier. Le motif de base est une boîte portée par trois flèches, et son volume est un déterminant.
--- apres ---
L'or, l'argent et l'aluminium se rangent de la même façon. Connaître ce volume et la masse d'un atome suffit pour retrouver la masse d'un litre de métal.
:::

:::estompe ref=K33 kp=MATH-105.C5:inverse montrer=1 titre="Inverser une matrice de taille 3"
**L'idée** : en taille $3$, pas de formule courte. On résout le système avec des lettres à droite, et l'inverse apparaît dans les coefficients.
--- etape but="Remonter" ---
$z = r$, puis $y = q - r$.
--- etape but="Finir la remontée" ---
$x = p - y = p - q + r$.
--- etape but="Ranger les coefficients" ---
Ligne de $x$ : $(1\,; -1\,; 1)$. Ligne de $y$ : $(0\,; 1\,; -1)$. Ligne de $z$ : $(0\,; 0\,; 1)$.
:::

:::recap refs=P4 kp=MATH-105.C5:determinant-3 titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K34 kp=MATH-105.C5:determinant-3 titre="À toi : agrandir une boîte"
Ne cherche pas les coefficients : personne ne te les donnera. Pense à la boîte.
--- apres ---
Le même réflexe sert partout : doubler la taille d'un objet multiplie son volume, donc sa masse, par huit.
:::

:::carte ref=K35 kp=MATH-105.C5:determinant-3 titre="À toi : de un à neuf"
Tu peux développer. Tu peux aussi regarder les lignes dix secondes.
--- apres ---
Ajouter à une ligne un multiple d'une autre ne change pas un déterminant. C'est pourquoi le pivot sert aussi à calculer les grands déterminants.
:::

:::carte ref=K36 kp=MATH-105.C5:inverse titre="À toi : une inverse sans un seul nombre"
On ne te dit rien de la matrice, sauf une égalité. Cherche où se cache l'identité.
--- apres ---
C'est une technique classique des concours : transformer une égalité en $A \times (\dots) = I$. La parenthèse est l'inverse.
:::

:::carte ref=K37 kp=MATH-105.C5:determinant titre="À toi : le robot sur le damier"
Avec des coefficients quelconques, deux flèches non alignées atteignent tout le plan. Ici, on ne compte que des pas entiers.
--- apres ---
Une aire répond à une question d'arithmétique. Ce lien entre géométrie et nombres entiers sert jusque dans le chiffrement des messages.
:::

:::carte ref=K38 kp=MATH-105.C5:determinant-3 titre="À toi : trois liens qui se tiennent"
A suit B, B suit C. Jusqu'où A et C peuvent-ils s'ignorer ?
--- apres ---
Quand quelqu'un invente un scénario de crise en changeant une seule corrélation, c'est ce contrôle qu'il oublie : le tableau peut devenir impossible.
:::
