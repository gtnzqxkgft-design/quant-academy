## Un tableau qui agit {#S1}

:::presentation
Un tableau de nombres peut servir à ranger. Il peut aussi **agir** : faire tourner une image, prévoir où seront des clients dans un an, faire passer une information dans un réseau de neurones, mesurer le risque d'un portefeuille. Ce chapitre commence par l'action, puis donne la règle de calcul. Tu apprendras à lire une matrice par ses colonnes, à enchaîner deux gestes en un seul tableau, et à répéter un geste mille fois sans le calculer mille fois.
:::

:::objectifs
- Multiplier une matrice par un vecteur, et lire ses colonnes comme les images des vecteurs de base.
- Calculer un produit de matrices, en vérifiant les tailles et en respectant l'ordre.
- Transposer une matrice, démontrer la règle du produit transposé, trouver une puissance par son motif.
- Écrire le gain moyen et la variance d'un portefeuille avec des matrices.
:::

Les applications, ateliers, réseaux et portefeuilles de ce chapitre sont des exemples fictifs.

Deux applications de paiement se partagent une ville. Chaque mois, $10$ % des clients de A passent chez B, et $30$ % des clients de B passent chez A. Avec $400$ milliers de clients chez A et $600$ chez B, A en aura $0{,}9 \times 400 + 0{,}3 \times 600 = 540$ le mois suivant, et B $0{,}1 \times 400 + 0{,}7 \times 600 = 460$. Quatre nombres décrivent toute la règle.

:::definition id=def-matrice titre="Matrice"
Une **matrice** de taille $m \times n$ est un tableau de nombres à $m$ lignes et $n$ colonnes. Le nombre de la ligne $i$ et de la colonne $j$ se note $a_{ij}$ : la ligne d'abord, la colonne ensuite.
:::

Un vecteur s'écrit aussi debout, comme une matrice d'une seule colonne. On le note alors par une lettre capitale sans flèche : $X = \begin{pmatrix} x \\ y \end{pmatrix}$.

:::definition id=def-matrice-vecteur titre="Produit d'une matrice et d'un vecteur"
Soit $A$ une matrice à $n$ colonnes et $X$ une colonne de $n$ nombres. $AX$ est la colonne dont chaque case est le produit scalaire d'une ligne de $A$ et de $X$. Pour deux lignes et deux colonnes : $\begin{pmatrix} a & b \\ c & d \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} ax + by \\ cx + dy \end{pmatrix}$.
:::

La règle des clients s'écrit donc $\begin{pmatrix} 0{,}9 & 0{,}3 \\ 0{,}1 & 0{,}7 \end{pmatrix} \begin{pmatrix} 400 \\ 600 \end{pmatrix} = \begin{pmatrix} 540 \\ 460 \end{pmatrix}$.

:::propriete id=prop-colonnes titre="Les colonnes sont les images"
La première colonne de $A$ est l'image de $\vec{e_1} = (1\,; 0)$, la seconde est l'image de $\vec{e_2} = (0\,; 1)$. L'image de $(x\,; y)$ est $x$ fois la première colonne plus $y$ fois la seconde.
:::

:::demonstration de=prop-colonnes
**Idée.** Il suffit de faire le calcul, puis de regrouper autrement.

1. $\begin{pmatrix} a & b \\ c & d \end{pmatrix} \begin{pmatrix} 1 \\ 0 \end{pmatrix} = \begin{pmatrix} a \\ c \end{pmatrix}$ et $\begin{pmatrix} a & b \\ c & d \end{pmatrix} \begin{pmatrix} 0 \\ 1 \end{pmatrix} = \begin{pmatrix} b \\ d \end{pmatrix}$.
2. Pour $(x\,; y)$, on obtient $\begin{pmatrix} ax + by \\ cx + dy \end{pmatrix} = x \begin{pmatrix} a \\ c \end{pmatrix} + y \begin{pmatrix} b \\ d \end{pmatrix}$.
3. C'est la même combinaison que $(x\,; y) = x\vec{e_1} + y\vec{e_2}$, avec les images à la place des flèches de base.
:::

:::exemple titre="La matrice d'un quart de tour"
Quelle matrice fait tourner le plan d'un quart de tour, dans le sens contraire des aiguilles d'une montre ?

--- solution ---

1. $\vec{e_1} = (1\,; 0)$ se retrouve vers le haut, en $(0\,; 1)$. $\vec{e_2} = (0\,; 1)$ se retrouve vers la gauche, en $(-1\,; 0)$.
2. On range ces images **en colonnes** : $R = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$.
3. Contrôle avec $(2\,; 1)$ : $R$ l'envoie en $(-1\,; 2)$, perpendiculaire à $(2\,; 1)$ et de même longueur.
:::

Dans un réseau de neurones, une couche multiplie son entrée par une matrice, puis remplace les nombres négatifs par zéro. Apprendre, pour ce réseau, c'est modifier peu à peu les nombres de ses matrices.

## Enchaîner deux tableaux {#S2}

Tourner d'un quart de tour, puis doubler toutes les premières coordonnées : ce sont deux gestes, mais on peut les résumer. $\vec{e_1}$ va en $(0\,; 1)$ et y reste ; $\vec{e_2}$ va en $(-1\,; 0)$, puis en $(-2\,; 0)$. Une seule matrice fait les deux : $\begin{pmatrix} 0 & -2 \\ 1 & 0 \end{pmatrix}$.

:::definition id=def-produit titre="Produit de deux matrices"
Soit $A$ une matrice $m \times n$ et $B$ une matrice $n \times p$. Le produit $AB$ est la matrice $m \times p$ dont la case de la ligne $i$ et de la colonne $j$ est le produit scalaire de la ligne $i$ de $A$ et de la colonne $j$ de $B$. Il n'existe que si une ligne de $A$ a autant de nombres qu'une colonne de $B$.
:::

Cette règle n'est pas arbitraire : elle est faite pour que $(AB)X = A(BX)$. Appliquer $AB$, c'est appliquer d'abord $B$, puis $A$. L'écriture se lit de droite à gauche.

:::exemple titre="Ligne par colonne"
Calcule $\begin{pmatrix} 2 & 1 \\ 0 & -1 \end{pmatrix} \begin{pmatrix} 3 & 0 \\ 1 & 2 \end{pmatrix}$.

--- solution ---

1. Première ligne : $2 \times 3 + 1 \times 1 = 7$, puis $2 \times 0 + 1 \times 2 = 2$.
2. Seconde ligne : $0 \times 3 - 1 \times 1 = -1$, puis $0 \times 0 - 1 \times 2 = -2$.
3. Le produit est $\begin{pmatrix} 7 & 2 \\ -1 & -2 \end{pmatrix}$. Dans l'autre ordre, on trouverait $\begin{pmatrix} 6 & 3 \\ 2 & -1 \end{pmatrix}$.
:::

:::attention
En général, $AB \neq BA$. Mais « toujours différent » est faux aussi : l'identité commute avec toutes les matrices carrées de même taille, et deux rotations autour du même point commutent. Et $AB = 0$ n'oblige ni $A$ ni $B$ à être nulle : $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ multipliée par elle-même donne la matrice nulle.
:::

:::python
```python
A = [[1, 2], [3, 4]]
B = [[0, 1], [1, 0]]
C = [[0, 0], [0, 0]]
for i in range(2):
    for j in range(2):
        for k in range(2):
            C[i][j] = C[i][j] + A[i][k] * B[k][j]
print(C)
```
```sortie
[[2, 1], [4, 3]]
```
:::

NumPy, un outil très utilisé en Python, écrit ce produit `A @ B`. Il y multiplie case par case quand on écrit `A * B` : ce n'est pas le même calcul.

:::point id=P1 type=matrice reponse="5 ; 14 | -4 ; 2"
Calcule la matrice $2 \times 2$ suivante : $\begin{pmatrix} 1 & 3 \\ -2 & 0 \end{pmatrix} \begin{pmatrix} 2 & -1 \\ 1 & 5 \end{pmatrix}$.
:::

## Retourner, répéter {#S3}

:::definition id=def-transposee titre="Transposée, matrice symétrique"
La **transposée** de $A$, notée $A^\top$ (ou ${}^tA$ dans beaucoup de livres français), est la matrice dont les lignes sont les colonnes de $A$. Une matrice est **symétrique** quand $A^\top = A$.
:::

La transposée de $\begin{pmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{pmatrix}$ est $\begin{pmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{pmatrix}$ : une matrice $2 \times 3$ devient $3 \times 2$. Le produit scalaire de deux colonnes s'écrit alors $U^\top V$ : une ligne fois une colonne.

:::propriete id=prop-transposee titre="Transposée d'un produit"
Quand le produit $AB$ existe, $(AB)^\top = B^\top A^\top$. L'ordre est retourné.
:::

:::demonstration de=prop-transposee
**Idée.** On suit une case quelconque des deux côtés.

1. La case de la ligne $i$ et de la colonne $j$ de $(AB)^\top$ est la case de la ligne $j$ et de la colonne $i$ de $AB$ : le produit scalaire de la ligne $j$ de $A$ et de la colonne $i$ de $B$.
2. Dans $B^\top A^\top$, à la même place, on trouve le produit scalaire de la ligne $i$ de $B^\top$ et de la colonne $j$ de $A^\top$.
3. La ligne $i$ de $B^\top$ est la colonne $i$ de $B$, la colonne $j$ de $A^\top$ est la ligne $j$ de $A$. Les deux nombres sont égaux.
:::

:::definition id=def-identite titre="Identité et puissances"
La matrice **identité** $I$ a des $1$ sur la diagonale et des $0$ ailleurs. Elle ne change rien : $IA = AI = A$. Pour une matrice carrée, $A^2 = A \times A$, $A^3 = A \times A \times A$, et ainsi de suite.
:::

Attention : $A^2$ n'est pas le tableau des carrés. Le quart de tour vérifie $R^2 = -I$, un demi-tour, et $R^4 = I$, un tour complet. Un satellite qui tourne d'un quart de tour par heure revient à sa position toutes les quatre heures.

:::exemple titre="Trouver le motif, puis le prouver"
Calcule $A^n$ pour $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$.

--- solution ---

1. $A^2 = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ et $A^3 = \begin{pmatrix} 1 & 3 \\ 0 & 1 \end{pmatrix}$. On devine $A^n = \begin{pmatrix} 1 & n \\ 0 & 1 \end{pmatrix}$.
2. La formule est vraie pour $n = 1$.
3. Si elle est vraie au rang $n$, alors $A^{n + 1} = \begin{pmatrix} 1 & n \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 1 & n + 1 \\ 0 & 1 \end{pmatrix}$ : elle est vraie au rang suivant. Elle est donc vraie pour tous les rangs. C'est un raisonnement **par récurrence**.
:::

:::attention
$(A + B)^2 = A^2 + AB + BA + B^2$. On n'a le droit d'écrire $2AB$ que si les deux matrices commutent.
:::

:::point id=P2 type=nombre reponse="5"
Pour quelle valeur de $k$ la matrice $\begin{pmatrix} 1 & 4 & 2k - 1 \\ 4 & 0 & 3 \\ 9 & 3 & 7 \end{pmatrix}$ est-elle symétrique ?
:::

:::point id=P3 type=nombre reponse="100"
On donne $A = \begin{pmatrix} 1 & 4 \\ 0 & 1 \end{pmatrix}$. Quel nombre se trouve en haut à droite de $A^{25}$ ?
:::

## Un portefeuille en une ligne {#S4}

On range les parts d'un portefeuille dans une colonne $W$, de somme $1$, et les gains moyens des titres dans une colonne $R$.

:::propriete id=prop-gain titre="Gain moyen d'un portefeuille"
Le gain moyen du portefeuille est $R^\top W = r_1w_1 + r_2w_2 + \dots + r_nw_n$.
:::

:::definition id=def-covariance titre="Variance, écart-type, covariance"
L'**écart-type** d'un titre dit de combien son gain s'écarte habituellement de sa moyenne : on dit ici qu'il « secoue ». Sa **variance** est le carré de l'écart-type. La **covariance** de deux titres est positive s'ils vont plutôt dans le même sens, négative s'ils s'opposent. Le tableau $\Sigma$ range les variances sur la diagonale et les covariances ailleurs ; il est symétrique.
:::

Dans ce chapitre, $\Sigma$ est donné. Apprendre à l'estimer sur des données est le travail d'un autre module.

:::propriete id=prop-variance titre="Variance d'un portefeuille"
La variance du portefeuille est $W^\top \Sigma W$. Pour deux titres, c'est $w_1^2\sigma_{11} + w_2^2\sigma_{22} + 2w_1w_2\sigma_{12}$.
:::

:::finance sans_donnees="exemple fictif : deux titres et leurs covariances inventés"
Exemple fictif. Deux titres rapportent en moyenne $5$ % et $10$ %, et secouent de $20$ % et $30$ %. Leur covariance est $0{,}01$. Avec $60$ % sur le premier et $40$ % sur le second, le gain moyen est $0{,}6 \times 5 + 0{,}4 \times 10 = 7$ %. Pour la variance : $\Sigma W = \begin{pmatrix} 0{,}04 & 0{,}01 \\ 0{,}01 & 0{,}09 \end{pmatrix} \begin{pmatrix} 0{,}6 \\ 0{,}4 \end{pmatrix} = \begin{pmatrix} 0{,}028 \\ 0{,}042 \end{pmatrix}$, puis $W^\top \Sigma W = 0{,}6 \times 0{,}028 + 0{,}4 \times 0{,}042 = 0{,}0336$. L'écart-type est $\sqrt{0{,}0336} \approx 18{,}3$ %, alors que la moyenne des deux secousses serait $24$ %.
:::

Sans aucun lien entre les titres, le terme croisé disparaît : deux titres qui secouent de $20$ %, moitié-moitié, donnent une secousse d'environ $14$ %. S'ils bougeaient exactement ensemble, on retrouverait $20$ %. Tout l'intérêt du mélange est dans le terme croisé.

:::attention
Passe en nombre décimal avant d'élever au carré : un écart-type de $20$ % donne une variance de $0{,}04$, et non de $400$.
:::

:::point id=P4 type=nombre reponse="0.037"
Un portefeuille met la moitié sur chacun de deux titres, de covariances $\begin{pmatrix} 0{,}05 & 0{,}014 \\ 0{,}014 & 0{,}07 \end{pmatrix}$. Quelle est sa variance ?
:::

## Comme un quant {#S5}

Devant une grande puissance, cherche un cycle ou un motif. Devant un long produit, choisis les parenthèses. Devant beaucoup de titres, compte les cases du tableau.

:::exemple titre="La place des parenthèses"
$A$ est une matrice $10 \times 1000$, $B$ une matrice $1000 \times 10$ et $X$ une colonne de $10$ nombres. Combien de multiplications pour $(AB)X$ et pour $A(BX)$ ?

--- solution ---

1. **Comment y penser.** Une matrice $m \times n$ fois une matrice $n \times p$ demande $m \times n \times p$ multiplications.
2. $(AB)X$ : $10 \times 1000 \times 10 = 100\,000$, puis $10 \times 10 = 100$. Total : $100\,100$.
3. $A(BX)$ : $1000 \times 10 = 10\,000$, puis $10 \times 1000 = 10\,000$. Total : $20\,000$, cinq fois moins.
:::

:::exemple titre="Vingt-cinq titres sans lien, puis avec"
On répartit également son argent entre $25$ titres qui secouent chacun de $20$ %. Quelle est la secousse totale s'ils n'ont aucun lien ? Et si chaque covariance vaut $0{,}01$ ?

--- solution ---

1. **Comment y penser.** Chaque part est $\dfrac{1}{25}$ : il suffit de compter les cases du tableau, $25$ sur la diagonale et $600$ ailleurs.
2. Sans lien : $25 \times \dfrac{0{,}04}{625} = 0{,}0016$, soit une secousse de $4$ %.
3. Avec lien : on ajoute $600 \times \dfrac{0{,}01}{625} = 0{,}0096$. La variance devient $0{,}0112$, la secousse environ $10{,}6$ %. Le lien commun pèse bien plus que les titres eux-mêmes.
:::

Retour aux clients. Une répartition ne bouge plus quand $\begin{pmatrix} 0{,}9 & 0{,}3 \\ 0{,}1 & 0{,}7 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} x \\ y \end{pmatrix}$, donc $0{,}3y = 0{,}1x$ et $x = 3y$ : trois clients sur quatre chez A, soit $75$ %. En partant de l'égalité, on passe à $60$ % le premier mois, puis à $66$ %, puis à $69{,}6$ % : chaque mois rapproche de $75$ %.

:::resume
- $AX$ : chaque ligne de $A$ fait un produit scalaire avec $X$. Les colonnes de $A$ sont les images des vecteurs de base.
- $AB$ : ligne de $A$ par colonne de $B$. $AB$ applique d'abord $B$, puis $A$ ; en général, $AB \neq BA$.
- Une matrice $m \times n$ fois une matrice $n \times p$ donne une matrice $m \times p$.
- $A^\top$ échange lignes et colonnes ; $(AB)^\top = B^\top A^\top$ ; symétrique : $A^\top = A$.
- Puissances : quelques calculs, un motif, puis une preuve par récurrence.
- Portefeuille : gain moyen $R^\top W$, variance $W^\top \Sigma W$, avec deux fois chaque terme croisé.
:::

:::references
- [exo7-algebre] couvre : les matrices, leur produit, la transposée et les puissances ; en français, gratuit.
- [mit-18-06] couvre : quatre façons de lire un produit de matrices, en vidéo ; en anglais.
- [strang-linear-algebra] couvre : les matrices et leurs produits, avec des applications ; en anglais.
:::
