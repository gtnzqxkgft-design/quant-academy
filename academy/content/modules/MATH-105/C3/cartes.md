## Un tableau qui agit {#S1}

:::mission ref=K01 kp=MATH-105.C3:puissances retour=S5 figure=flux-clients titre="Où vont les clients ?"
Chaque mois, des clients changent d'application, toujours dans les mêmes proportions. Réponds avec ton intuition, puis dis si tu en es sûr.
--- apres ---
A s'arrête à trois clients sur quatre. La même règle, appliquée mois après mois, c'est un tableau multiplié par lui-même. À la fin du chapitre, tu sauras le faire, et tu sauras aussi pourquoi le départ à égalité ne compte pas.
:::

:::predire ref=K02 kp=MATH-105.C3:matrice-vecteur titre="Le mois prochain"
Commence par un seul mois. Une fraction reste, une autre arrive.
--- apres ---
Le calcul de B est du même genre : $0{,}1$ fois les clients de A, plus $0{,}7$ fois ceux de B. Quatre nombres suffisent donc à décrire toute la règle. Rangeons-les.
:::

:::carte ref=K03 kp=MATH-105.C3:transposee lire=def-matrice titre="Le mot : matrice"
Une **matrice** est un tableau de nombres. Celle des clients a deux lignes et deux colonnes :
$$A = \begin{pmatrix} 0{,}9 & 0{,}3 \\ 0{,}1 & 0{,}7 \end{pmatrix}.$$
On écrit $a_{12}$ pour la ligne $1$, colonne $2$. Ici, $a_{12} = 0{,}3$. **Les lignes d'abord.**
:::

:::carte ref=K04 kp=MATH-105.C3:matrice-vecteur lire=def-matrice-vecteur titre="Chaque ligne interroge le vecteur"
On écrit le vecteur debout, en **colonne**. Chaque ligne fait avec lui un produit scalaire :
$$\begin{pmatrix} 0{,}9 & 0{,}3 \\ 0{,}1 & 0{,}7 \end{pmatrix} \begin{pmatrix} 400 \\ 600 \end{pmatrix} = \begin{pmatrix} 540 \\ 460 \end{pmatrix}.$$
Les mêmes nombres que tout à l'heure, sans phrase.
:::

:::manipuler modele=matrice a=1 a_min=-1 a_max=1 a_pas=1 b=0 b_min=-1 b_max=1 b_pas=1 c=0 c_min=-1 c_max=1 c_pas=1 d=1 d_min=-1 d_max=1 d_pas=1 sans=aire ref=K05 kp=MATH-105.C3:matrice-vecteur titre="Un quart de tour"
Une matrice déplace tous les points du plan. Règle les quatre nombres pour que la première flèche de base vienne pointer vers le haut et la seconde vers la gauche.
--- apres ---
Les colonnes de la matrice sont les images des deux flèches de base. C'est la phrase la plus utile du chapitre.
:::

:::carte ref=K06 kp=MATH-105.C3:matrice-vecteur lire=prop-colonnes figure=colonnes-images titre="Deux flèches décident de tout"
Tout vecteur est un mélange de $\vec{e_1} = (1\,; 0)$ et de $\vec{e_2} = (0\,; 1)$. La matrice garde le mélange et change seulement les ingrédients : le quadrillage penche, mais ses lignes restent droites.
:::

:::classer ref=K07 kp=MATH-105.C3:matrice-vecteur titre="Que fait ce tableau ?"
Lis chaque matrice par ses colonnes : où va la première flèche, où va la seconde ?
:::

:::pont ref=K08 kp=MATH-105.C3:matrice-vecteur domaine=ia titre="Une couche d'un réseau de neurones"
Un réseau de neurones est une pile de matrices. Entre deux matrices, un seuil arrête les nombres négatifs.
--- apres ---
**Apprendre**, pour un réseau, c'est changer peu à peu les nombres de ses matrices. Les plus gros modèles en règlent des centaines de milliards.
:::

## Enchaîner deux tableaux {#S2}

:::predire ref=K09 kp=MATH-105.C3:produit titre="Deux gestes, un seul tableau"
Deux gestes à la suite font un nouveau geste. Il a donc sa propre matrice. Tu sais la trouver : suis les deux flèches de base.
--- apres ---
Tu viens de multiplier deux matrices sans connaître la règle. La voici.
:::

:::carte ref=K10 kp=MATH-105.C3:produit lire=def-produit figure=ligne-colonne titre="Le mot : produit de matrices"
Dans $AB$, la case de la ligne $i$ et de la colonne $j$ est le **produit scalaire** de la ligne $i$ de $A$ et de la colonne $j$ de $B$. Une ligne à gauche, une colonne à droite.
:::

:::exemple kp=MATH-105.C3:produit ref=K11 pourquoi_apres=2 titre="Un produit complet, résolu"
$$AB = \begin{pmatrix} 1 & 2 \\ 3 & 0 \end{pmatrix} \begin{pmatrix} 0 & 1 \\ 2 & -1 \end{pmatrix}$$
--- etape but="Première colonne de B" ---
$\begin{pmatrix} 1 & 2 \\ 3 & 0 \end{pmatrix} \begin{pmatrix} 0 \\ 2 \end{pmatrix} = \begin{pmatrix} 4 \\ 0 \end{pmatrix}$.
--- etape but="Seconde colonne de B" ---
$\begin{pmatrix} 1 & 2 \\ 3 & 0 \end{pmatrix} \begin{pmatrix} 1 \\ -1 \end{pmatrix} = \begin{pmatrix} -1 \\ 3 \end{pmatrix}$.
--- etape but="Ranger les deux colonnes" ---
$AB = \begin{pmatrix} 4 & -1 \\ 0 & 3 \end{pmatrix}$. Multiplier par $B$, c'est faire agir $A$ sur chaque colonne de $B$.
:::

:::estompe ref=K12 kp=MATH-105.C3:produit montrer=1 titre="Un produit, avec un peu d'aide"
**L'idée** : garde un doigt sur une ligne du premier tableau, l'autre sur une colonne du second.
--- etape but="Première ligne, première colonne" ---
$2 \times 1 + (-1) \times 2 = 0$.
--- etape but="Première ligne, seconde colonne" ---
$2 \times 4 + (-1) \times 0 = 8$.
--- etape but="Seconde ligne" ---
$1 \times 1 + 3 \times 2 = 7$ et $1 \times 4 + 3 \times 0 = 4$.
:::

:::carte ref=K13 kp=MATH-105.C3:produit titre="À toi, sans aide"
Quatre cases, quatre produits scalaires. Contrôle : la première colonne du résultat est l'image de la première colonne du second tableau.
:::

:::carte ref=K14 kp=MATH-105.C3:produit titre="Des tableaux qui s'emboîtent"
Une ligne de $A$ et une colonne de $B$ doivent avoir **le même nombre de cases**. Sinon, le produit scalaire n'existe pas, et le produit non plus.
:::

:::piege ref=K15 kp=MATH-105.C3:ordre confiance=oui titre="Chaussette, puis chaussure"
--- apres ---
Pour les matrices, $AB$ et $BA$ sont en général différents. Attention, « jamais égaux » serait faux aussi : deux rotations autour du même point **commutent**, dans un ordre ou dans l'autre.
:::

:::carte ref=K16 kp=MATH-105.C3:ordre titre="Le premier geste est à droite"
$$(AB)X = A(BX)$$
Le vecteur $X$ rencontre d'abord $B$, puis $A$. L'écriture se lit donc **de droite à gauche**, à l'inverse d'une phrase.
:::

:::python kp=MATH-105.C3:produit titre="Un produit, ligne par ligne"
```python
A = [[1, 2], [3, 4]]
B = [[0, 1], [1, 0]]
for L in A:
    for j in range(2):
        x = L[0] * B[0][j]
        y = L[1] * B[1][j]
        print(x + y)
```
```sortie
2
1
4
3
```
--- apres ---
`L` parcourt les lignes de `A`, `j` les colonnes de `B` : une case par tour, soit $\begin{pmatrix} 2 & 1 \\ 4 & 3 \end{pmatrix}$. Les gens du métier utilisent NumPy, un outil de Python : `A @ B` fait ce produit. `A * B` y multiplie case par case, ce n'est pas le même calcul.
:::

:::manipuler modele=matrice a=0.9 b=0.3 c=0.1 d=0.7 vx=1 vx_min=0 vx_max=4 vx_pas=0.5 vy=1 sans=aire ref=K17 kp=MATH-105.C3:puissances titre="La répartition qui ne bouge plus"
C'est la matrice des clients. Fais varier la part de A et cherche la flèche que la matrice laisse exactement en place.
--- apres ---
Trois clients chez A pour un chez B : c'est la répartition de la mission. Quand on l'atteint, plus rien ne change, même si des clients continuent de passer de l'une à l'autre.
:::

:::recap refs=P1 kp=MATH-105.C3:produit titre="Sans regarder"
:::

## Retourner, répéter {#S3}

:::predire ref=K18 kp=MATH-105.C3:transposee titre="Le même tableau, tourné"
Un collègue veut les mois en lignes. Aucun nombre ne change ; chacun change de place.
--- apres ---
Tu as fait basculer le tableau autour de sa diagonale. Ce geste a un nom.
:::

:::carte ref=K19 kp=MATH-105.C3:transposee lire=def-transposee titre="Le mot : transposée"
La **transposée** $A^\top$ échange lignes et colonnes : la ligne $1$ devient la colonne $1$. Les livres français l'écrivent aussi ${}^tA$. Une matrice égale à sa transposée est dite **symétrique**.
:::

:::estompe ref=K20 kp=MATH-105.C3:transposee montrer=1 titre="La démonstration : transposer un produit"
**L'idée** : prouver que $(AB)^\top = B^\top A^\top$ en suivant **une seule** case. Les autres se traitent de la même façon.
--- etape but="Retrouver la case de départ" ---
Transposer échange ligne et colonne : la case $(1,2)$ de $(AB)^\top$ est la case $(2,1)$ de $AB$.
--- etape but="La calculer" ---
Ligne $2$ de $A$, colonne $1$ de $B$ : $a_{21}b_{11} + a_{22}b_{21}$.
--- etape but="Regarder l'autre côté" ---
La ligne $1$ de $B^\top$ est $(b_{11}\,; b_{21})$, la colonne $2$ de $A^\top$ est $(a_{21}\,; a_{22})$ : même somme.
:::

:::piege ref=K21 kp=MATH-105.C3:transposee confiance=oui titre="Une formule trop belle"
--- apres ---
La transposée **retourne l'ordre**, comme quand on enlève chaussure puis chaussette. Et les tailles sont un contrôle gratuit : écris-les avant tout calcul.
:::

:::pont ref=K22 kp=MATH-105.C3:puissances domaine=physique titre="Le satellite qui tourne"
La matrice qui ne change rien s'appelle l'**identité** : $I = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$. Un geste répété peut y revenir. C'est le cas ici.
--- apres ---
Pour un satellite, une caméra ou un personnage de jeu vidéo, tourner veut dire multiplier par une matrice de rotation, des dizaines de fois par seconde.
:::

:::predire ref=K23 kp=MATH-105.C3:puissances titre="Une matrice au carré"
Les clients dans dix mois, c'est la matrice à la puissance dix. Avant dix, essaie deux.
--- apres ---
Le carré d'une matrice n'est pas le tableau des carrés. Dans le bas à gauche, le zéro reste zéro. En haut à droite, il se passe quelque chose de régulier.
:::

:::carte ref=K24 kp=MATH-105.C3:puissances titre="Trois puissances, puis une règle"
Dix produits à la main, c'est long. Calcule $A^2$ et $A^3$, regarde **ce qui change** d'une puissance à la suivante, puis saute directement à la fin.
:::

:::exemple kp=MATH-105.C3:puissances ref=K25 pourquoi_apres=2 titre="Prouver la règle, résolu"
Pour $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, trois calculs suggèrent $A^n = \begin{pmatrix} 1 & n \\ 0 & 1 \end{pmatrix}$.
--- etape but="Le départ" ---
Pour $n = 1$, la formule donne bien $A$.
--- etape but="Ce qu'il reste à craindre" ---
Les premiers rangs sont justes. Rien ne dit encore que la règle tient au centième.
--- etape but="Le passage au rang suivant" ---
$\begin{pmatrix} 1 & n \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 1 & n + 1 \\ 0 & 1 \end{pmatrix}$ : la formule passe du rang $n$ au rang $n + 1$, donc elle tient partout.
:::

:::piege ref=K26 kp=MATH-105.C3:ordre confiance=oui titre="Une identité remarquable, vraiment ?"
--- apres ---
Avant d'employer une formule apprise avec des nombres, cherche où elle a utilisé $ab = ba$. Avec des matrices, ce passage est interdit.
:::

:::recap refs=P2,P3 kp=MATH-105.C3:puissances titre="Sans regarder"
:::

## Un portefeuille en une ligne {#S4}

:::predire ref=K27 kp=MATH-105.C3:portefeuille confiance=oui titre="La moitié sur chacun"
Un titre calme, un titre agité. On dit qu'il « secoue » de $20$ % quand son gain s'écarte souvent de $20$ points de sa moyenne.
--- apres ---
Pour le gain moyen, on fait une moyenne. Pour les secousses, non. Voici les deux calculs, écrits avec des matrices.
:::

:::carte ref=K28 kp=MATH-105.C3:portefeuille lire=prop-gain titre="Le gain moyen"
On range les parts dans une colonne $W$ et les gains moyens dans une colonne $R$. Couchée, $R$ devient une ligne :
$$R^\top W = r_1w_1 + r_2w_2.$$
Avec cinquante titres, la formule ne change pas.
:::

:::carte ref=K29 kp=MATH-105.C3:portefeuille lire=def-covariance titre="Le tableau des covariances"
$\Sigma$ se lit « sigma ». Sur sa diagonale, la **variance** de chaque titre : le carré de sa secousse. Ailleurs, la **covariance** de deux titres, positive s'ils vont plutôt dans le même sens. Ici, ces nombres sont donnés.
:::

:::estompe ref=K30 kp=MATH-105.C3:portefeuille montrer=1 titre="De la variance à la secousse"
**L'idée** : la variance du portefeuille est $W^\top \Sigma W$, une ligne, un tableau, une colonne. Le résultat est un seul nombre.
--- etape but="Partir de la droite" ---
$\Sigma W = \begin{pmatrix} 0{,}028 \\ 0{,}042 \end{pmatrix}$ : c'est fait.
--- etape but="Multiplier par la ligne des parts" ---
$0{,}6 \times 0{,}028 + 0{,}4 \times 0{,}042 = 0{,}0336$.
--- etape but="Revenir à une secousse" ---
$\sqrt{0{,}0336} \approx 0{,}183$, soit $18{,}3$ %. La moyenne des deux secousses, $20$ % et $30$ %, aurait donné $24$ %.
:::

:::carte ref=K31 kp=MATH-105.C3:portefeuille lire=prop-variance titre="Comme une identité remarquable"
En développant $W^\top \Sigma W$ pour deux titres :
$$w_1^2\sigma_{11} + w_2^2\sigma_{22} + 2w_1w_2\sigma_{12}.$$
Le même dessin que $(a + b)^2$. Le dernier terme peut être négatif : c'est lui qui calme.
:::

:::piege ref=K32 kp=MATH-105.C3:portefeuille confiance=oui titre="Un pourcentage au carré"
--- apres ---
Passe **toujours** en nombre décimal avant d'élever au carré. Et relis l'unité : une variance ne se compare jamais directement à une secousse.
:::

:::pont ref=K33 kp=MATH-105.C3:portefeuille domaine=finance titre="Le vrai coût d'un gros portefeuille"
Un gérant doit remplir le tableau des covariances avant de calculer quoi que ce soit. Combien de nombres doit-il estimer ?
--- apres ---
Ces nombres se devinent sur le passé, avec des erreurs. Plus le tableau est grand, plus il y a d'erreurs. C'est l'une des vraies difficultés du métier.
:::

:::carte ref=K34 kp=MATH-105.C3:portefeuille titre="Pourquoi mélanger calme"
Deux titres sans aucun lien, aussi agités l'un que l'autre. Devine d'abord : plus, moins ou autant de secousses que chacun ?
--- apres ---
Rien n'a été prédit, aucun titre n'a changé. La baisse vient seulement de ce qu'ils ne se trompent pas le même jour.
:::

:::recap refs=P4 kp=MATH-105.C3:portefeuille titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K35 kp=MATH-105.C3:puissances titre="À toi : deux mille fois le même geste"
Personne ne fait deux mille produits à la main. Demande-toi ce que le geste finit par faire.
--- apres ---
Chercher le cycle avant de calculer : ce réflexe marche aussi pour les jours de la semaine, les horloges et les restes de divisions.
:::

:::carte ref=K36 kp=MATH-105.C3:produit titre="À toi : la place des parenthèses"
Les deux calculs donnent le même résultat. L'un prend beaucoup plus de temps que l'autre.
--- apres ---
$(AB)C = A(BC)$ est une règle de calcul, mais aussi un choix. Commence toujours par le côté qui fabrique le plus petit objet.
:::

:::carte ref=K37 kp=MATH-105.C3:puissances titre="À toi : une suite cachée dans un tableau"
Ne calcule pas dix produits. Trois suffisent, si tu regardes bien.
--- apres ---
Prévisions de ventes, populations, circuits : beaucoup de modèles « demain dépend d'aujourd'hui et d'hier » se rangent ainsi dans une matrice.
:::

:::carte ref=K38 kp=MATH-105.C3:portefeuille titre="À toi : la limite de la diversification"
On ajoute des titres, encore et encore. La secousse baisse, puis s'arrête. Où ?
--- apres ---
Dans une crise, tous les titres baissent ensemble : le lien commun grandit. C'est le jour où l'on compte sur la diversification qu'elle protège le moins.
:::

:::carte ref=K39 kp=MATH-105.C3:ordre titre="À toi : un produit nul sans rien de nul"
Avec les nombres, tu l'utilises sans y penser pour résoudre une équation produit. Cherche si elle survit.
--- apres ---
Certaines matrices perdent de l'information, et rien ne permet de la retrouver. Le dernier chapitre du module dira lesquelles.
:::
