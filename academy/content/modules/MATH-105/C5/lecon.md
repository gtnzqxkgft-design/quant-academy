## L'aire d'un parallélogramme {#S1}

:::presentation
Un message codé, deux sons mélangés par deux micros, une flèche dont on ne connaît que l'arrivée : chaque fois, une matrice a agi, et l'on veut revenir au départ. Ce chapitre construit la matrice du retour, l'inverse. Et il t'apprend à calculer un seul nombre, le déterminant, qui dit d'avance si le retour est possible, et si la réponse mérite ta confiance.
:::

:::objectifs
- Calculer un déterminant de taille 2 et de taille 3, et le lire comme une aire ou un volume.
- Démontrer la formule $ad - bc$ par découpage.
- Dire si une matrice est inversible, et calculer son inverse.
- Résoudre un système avec l'inverse, en multipliant du bon côté.
- Inverser un produit de matrices.
- Reconnaître un système fragile, où une petite erreur de mesure change tout.
:::

Les mesures, titres et commandes de ce chapitre sont des exemples fictifs.

Deux flèches, $(4\,; 1)$ et $(1\,; 3)$, portent un parallélogramme. Quelle est son aire ? On l'enferme dans un rectangle de $5$ sur $4$, d'aire $20$, et l'on retire ce qui dépasse : deux petits rectangles de $1$ et quatre triangles, $9$ en tout. Il reste $11$. C'est aussi $4 \times 3 - 1 \times 1$.

:::definition id=def-determinant titre="Déterminant d'une matrice de taille 2"
Le **déterminant** de $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ est le nombre
$$\det A = \begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc.$$
:::

:::propriete id=prop-aires titre="Déterminant et aire"
L'aire du parallélogramme porté par les deux colonnes de $A$ est la valeur de $\det A$ **sans son signe**. Plus généralement, la matrice $A$ multiplie toutes les aires par ce nombre. Le signe est négatif quand le dessin est retourné, comme dans un miroir.
:::

:::demonstration de=prop-aires
**Idée.** On mesure un rectangle qui contient le parallélogramme, et l'on retire les morceaux en trop. On le fait quand les flèches $(a\,; c)$ et $(b\,; d)$ ont des coordonnées positives et que la première est la plus basse.

1. Le rectangle a pour largeur $a + b$ et pour hauteur $c + d$. Son aire est $ac + ad + bc + bd$.
2. On retire deux rectangles de $b$ sur $c$, soit $2bc$.
3. On retire quatre triangles, égaux deux à deux : ensemble, ils font un rectangle d'aire $ac$ et un rectangle d'aire $bd$.
4. Il reste $ac + ad + bc + bd - 2bc - ac - bd = ad - bc$.

Si l'on échange les deux flèches, l'aire est la même et le calcul donne $bc - ad$ : c'est pourquoi le signe change.
:::

Déterminant de $\begin{pmatrix} 5 & 2 \\ 3 & 4 \end{pmatrix}$ : $5 \times 4 - 2 \times 3 = 14$. Et pour $\begin{pmatrix} 7 & -3 \\ 2 & 1 \end{pmatrix}$ : $7 - (-6) = 13$. Le signe du second produit est l'endroit où l'on se trompe le plus.

:::point id=P1 type=nombre reponse="28"
Calcule le déterminant de $\begin{pmatrix} 6 & -2 \\ 5 & 3 \end{pmatrix}$.
:::

Que se passe-t-il quand l'aire est nulle ? Les deux colonnes sont sur une même droite, et tout le plan est écrasé dessus. Plusieurs points de départ ont alors la même arrivée.

:::propriete id=prop-inversible titre="Le nombre qui décide"
- Si $\det A \neq 0$, chaque arrivée vient d'un départ et d'un seul : la matrice est **inversible**.
- Si $\det A = 0$, on ne peut pas revenir en arrière : elle n'est pas inversible.
:::

Seules les matrices **carrées** ont un déterminant. Une matrice de deux lignes et trois colonnes n'en a pas.

## Revenir en arrière {#S2}

La matrice $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ a envoyé une flèche sur $(5\,; 4)$. D'où venait-elle ? De $(2\,; 1)$, et de nulle part ailleurs. Le tableau qui fait ce trajet en sens inverse, pour toutes les arrivées, est l'inverse.

:::definition id=def-inverse titre="Matrice inverse"
Une matrice carrée $A$ est **inversible** s'il existe une matrice, notée $A^{-1}$, telle que
$$A^{-1}A = AA^{-1} = I.$$
$A^{-1}$ est l'**inverse** de $A$ : elle défait ce que $A$ a fait.
:::

:::propriete id=prop-inverse titre="Inverse d'une matrice de taille 2"
Si $ad - bc \neq 0$ :
$$\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \frac{1}{ad - bc} \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}.$$
:::

:::demonstration de=prop-inverse
**Idée.** Revenir en arrière, c'est résoudre $\begin{cases} ax + by = p \\ cx + dy = q \end{cases}$ pour toutes les arrivées $(p\,; q)$ à la fois.

1. $dL_1 - bL_2$ élimine $y$ : $(ad - bc)x = dp - bq$.
2. $aL_2 - cL_1$ élimine $x$ : $(ad - bc)y = -cp + aq$.
3. Si $ad - bc \neq 0$, on divise. Les coefficients de $p$ et de $q$ forment la matrice annoncée.
4. Contrôle : $\begin{pmatrix} a & b \\ c & d \end{pmatrix} \begin{pmatrix} d & -b \\ -c & a \end{pmatrix} = \begin{pmatrix} ad - bc & 0 \\ 0 & ad - bc \end{pmatrix}$. Après division, on trouve bien $I$.
:::

:::methode titre="Trois gestes et un contrôle"
1. Calcule le déterminant. S'il est nul, arrête-toi : il n'y a pas d'inverse.
2. Échange les deux nombres de la diagonale, $a$ et $d$.
3. Change le signe des deux autres, $b$ et $c$, sans les déplacer.
4. Divise les quatre cases par le déterminant.
5. Contrôle : multiplie par la matrice de départ. Tu dois trouver $I$.
:::

:::exemple titre="Une inverse, de bout en bout"
Calcule l'inverse de $A = \begin{pmatrix} 4 & 3 \\ 2 & 2 \end{pmatrix}$.

--- solution ---

1. $\det A = 4 \times 2 - 3 \times 2 = 2$.
2. Échange et signes : $\begin{pmatrix} 2 & -3 \\ -2 & 4 \end{pmatrix}$.
3. Division par $2$ : $A^{-1} = \begin{pmatrix} 1 & -1{,}5 \\ -1 & 2 \end{pmatrix}$.
4. Contrôle : $4 \times 1 + 3 \times (-1) = 1$ et $4 \times (-1{,}5) + 3 \times 2 = 0$ pour la première ligne.
:::

:::attention
L'inverse ne se calcule **pas** case par case. Pour $\begin{pmatrix} 1 & 2 \\ 4 & 5 \end{pmatrix}$, remplacer chaque nombre par son inverse donne $\begin{pmatrix} 1 & 0{,}5 \\ 0{,}25 & 0{,}2 \end{pmatrix}$. Or $1 \times 1 + 2 \times 0{,}25 = 1{,}5$ : le produit n'est pas $I$.
:::

:::point id=P2 type=matrice reponse="5 ; -2 | -7 ; 3"
Calcule l'inverse de $\begin{pmatrix} 3 & 2 \\ 7 & 5 \end{pmatrix}$, une matrice $2 \times 2$.
:::

## Résoudre avec l'inverse {#S3}

:::propriete id=prop-resoudre titre="Résoudre avec l'inverse"
Si $A$ est inversible, le système $AX = B$ a une solution et une seule :
$$X = A^{-1}B.$$
Si l'inconnue est à gauche, $XA = B$ donne $X = BA^{-1}$.
:::

:::demonstration de=prop-resoudre
**Idée.** On multiplie les deux membres par $A^{-1}$, du côté où elle touche $A$.

1. $A^{-1}(AX) = A^{-1}B$. À gauche, $A^{-1}A = I$ et $IX = X$.
2. Donc, s'il y a une solution, c'est $A^{-1}B$. Et c'en est une : $A(A^{-1}B) = B$.
:::

:::exemple titre="Un système, une multiplication"
Résous $\begin{cases} 4x + 3y = 10 \\ 2x + 2y = 6 \end{cases}$.

--- solution ---

1. Le tableau des coefficients est celui de l'exemple précédent : $A^{-1} = \begin{pmatrix} 1 & -1{,}5 \\ -1 & 2 \end{pmatrix}$.
2. $X = \begin{pmatrix} 1 & -1{,}5 \\ -1 & 2 \end{pmatrix} \begin{pmatrix} 10 \\ 6 \end{pmatrix} = \begin{pmatrix} 10 - 9 \\ -10 + 12 \end{pmatrix} = \begin{pmatrix} 1 \\ 2 \end{pmatrix}$.
3. Contrôle : $4 + 6 = 10$ et $2 + 4 = 6$.
:::

L'inverse est utile quand le même tableau sert à de nombreux seconds membres. Pour un seul système, le pivot est plus court. Les ordinateurs, eux, résolvent directement : moins de calculs, moins d'erreurs d'arrondi.

:::point id=P3 type=vecteur reponse="(-4 ; 3)"
L'inverse de $\begin{pmatrix} 2 & 3 \\ 3 & 5 \end{pmatrix}$ est $\begin{pmatrix} 5 & -3 \\ -3 & 2 \end{pmatrix}$. Résous $2x + 3y = 1$ et $3x + 5y = 3$. Donne $(x\,; y)$.
:::

:::propriete id=prop-inverse-produit titre="Inverse d'un produit"
Si $A$ et $B$ sont inversibles et de même taille :
$$(AB)^{-1} = B^{-1}A^{-1}.$$
:::

:::demonstration de=prop-inverse-produit
**Idée.** On multiplie, et l'on regarde ce qui se simplifie au centre.

1. $(AB)(B^{-1}A^{-1}) = A(BB^{-1})A^{-1} = AIA^{-1} = AA^{-1} = I$.
2. De même, $(B^{-1}A^{-1})(AB) = B^{-1}(A^{-1}A)B = B^{-1}B = I$.
:::

On met ses chaussettes, puis ses chaussures ; on les retire dans l'ordre inverse. La somme, elle, n'a pas de règle de ce genre : $(A + B)^{-1}$ ne se déduit pas de $A^{-1}$ et $B^{-1}$.

:::propriete id=prop-det-produit titre="Déterminant d'un produit"
Pour deux matrices carrées de même taille, $\det(AB) = \det A \times \det B$. En particulier, si $A$ est inversible, $\det A^{-1} = \dfrac{1}{\det A}$.
:::

$B$ multiplie les aires par un nombre, puis $A$ par un autre : ces deux nombres se multiplient. En taille $2$, on peut aussi le vérifier en développant.

**Un résultat fragile.** Le système $\begin{cases} x + y = 2 \\ x + 1{,}01y = 2{,}01 \end{cases}$ a pour solution $(1\,; 1)$. Avec $2{,}02$ au lieu de $2{,}01$, la solution devient $(0\,; 2)$. Le déterminant vaut $0{,}01$ : diviser par lui multiplie les erreurs par cent. Les deux droites sont presque parallèles, et leur point commun file au loin au moindre mouvement.

Ce programme résout deux fois le système. `q` est la seconde mesure :

:::python
```python
a, b, c, d = 1, 1, 1, 1.01
det = a*d - b*c
for q in 2.01, 2.02:
    y = (a*q - c*2) / det
    print(round(y, 2))
```
```sortie
1.0
2.0
```
:::

Remplace `1.01` par `3` et recommence : cette fois, le résultat ne bouge presque plus.

Un déterminant petit n'est pas un déterminant nul. $\begin{pmatrix} 0{,}001 & 0 \\ 0 & 0{,}001 \end{pmatrix}$ a pour déterminant un millionième, et pourtant son inverse est $\begin{pmatrix} 1000 & 0 \\ 0 & 1000 \end{pmatrix}$, sans aucune difficulté. Ce qui rend un résultat fragile, ce sont des colonnes **presque alignées**.

:::finance sans_donnees="exemple fictif : deux titres inventés, chiffres choisis pour le calcul"
Pour répartir un portefeuille, un modèle célèbre inverse le tableau des covariances. Prenons deux titres très semblables : $\Sigma = \begin{pmatrix} 0{,}040 & 0{,}036 \\ 0{,}036 & 0{,}040 \end{pmatrix}$, de déterminant $0{,}000304$. Si l'on espère $5$ % de chacun, le modèle conseille moitié-moitié. Si l'on espère $6$ % du premier, il conseille $136$ % du premier et $-36$ % du second, c'est-à-dire vendre le second pour acheter plus du premier. Un point de prévision, et tout change. Les gérants posent donc des limites aux parts, ou corrigent le tableau avant de l'inverser.
:::

## En trois dimensions {#S4}

Trois flèches de l'espace portent une boîte penchée. Son volume, avec un signe, est un déterminant de taille $3$. Si les trois flèches sont dans un même plan, la boîte est plate et le volume est nul.

:::definition id=def-determinant-3 titre="Déterminant d'une matrice de taille 3"
On développe suivant la première ligne. Chaque nombre multiplie le petit déterminant obtenu en cachant sa ligne et sa colonne, avec les signes $+$, $-$, $+$ :
$$\begin{vmatrix} a & b & c \\ d & e & f \\ g & h & i \end{vmatrix} = a \begin{vmatrix} e & f \\ h & i \end{vmatrix} - b \begin{vmatrix} d & f \\ g & i \end{vmatrix} + c \begin{vmatrix} d & e \\ g & h \end{vmatrix}.$$
:::

Le signe moins du milieu vient des échanges : pour amener la deuxième colonne en tête, il faut un échange, et chaque échange change le signe.

:::exemple titre="Un déterminant de taille 3"
Calcule $\begin{vmatrix} 2 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 2 & 4 \end{vmatrix}$.

--- solution ---

1. Premier nombre : $2 \times (3 \times 4 - 1 \times 2) = 20$.
2. Deuxième, avec le signe moins : $-1 \times (1 \times 4 - 1 \times 0) = -4$.
3. Troisième : $0$.
4. Total : $16$. La boîte a un vrai volume : la matrice est inversible, et ses trois colonnes forment une base de l'espace.
:::

:::attention
$\det(A + B)$ n'est **pas** $\det A + \det B$. Et $\det(2A)$ n'est pas $2\det A$ : en taille $3$, doubler les trois arêtes multiplie le volume par $2^3 = 8$.
:::

:::exemple titre="Inverser une matrice de taille 3"
Calcule l'inverse de $A = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix}$.

--- solution ---

1. On résout $AX = B$ avec des lettres à droite : $\begin{cases} x + y = p \\ y + z = q \\ z = r \end{cases}$.
2. On remonte : $z = r$, puis $y = q - r$, puis $x = p - q + r$.
3. On range les coefficients de $p$, $q$ et $r$, une ligne par inconnue : $A^{-1} = \begin{pmatrix} 1 & -1 & 1 \\ 0 & 1 & -1 \\ 0 & 0 & 1 \end{pmatrix}$.
4. Contrôle : première ligne de $A$ fois deuxième colonne de $A^{-1}$, $-1 + 1 + 0 = 0$.
:::

:::point id=P4 type=nombre reponse="14"
Calcule le déterminant de $\begin{pmatrix} 1 & 2 & 0 \\ 0 & 3 & 1 \\ 4 & 0 & 2 \end{pmatrix}$.
:::

## Comme un quant {#S5}

Avant de développer un déterminant, regarde les lignes et les colonnes. Une ligne qui se déduit des autres, un zéro bien placé, une symétrie : le calcul tient souvent en une phrase.

:::exemple titre="Les nombres de un à neuf"
Quel est le déterminant de $\begin{pmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 9 \end{pmatrix}$ ?

--- solution ---

1. **Comment y penser.** On passe d'une ligne à la suivante en ajoutant toujours $(3\,; 3\,; 3)$.
2. Donc $L_3 = 2L_2 - L_1$ : les trois lignes sont liées, il manque un pivot.
3. Le déterminant est nul.
:::

:::exemple titre="Inverser sans connaître les coefficients"
Une matrice carrée vérifie $A^2 = 3A - 2I$. Que vaut $A^{-1}$ ?

--- solution ---

1. **Comment y penser.** On cherche à écrire $A \times (\dots) = I$.
2. $2I = 3A - A^2 = A(3I - A)$.
3. Donc $A^{-1} = \dfrac{1}{2}(3I - A)$.
:::

:::exemple titre="Trois corrélations qui se tiennent"
A et B ont une corrélation de $0{,}9$, B et C aussi. Le déterminant du tableau des corrélations n'est jamais négatif. Jusqu'où peut descendre la corrélation $x$ de A et C ?

--- solution ---

1. **Comment y penser.** On développe, puis on complète le carré.
2. Le déterminant vaut $1 + 2 \times 0{,}81x - x^2 - 2 \times 0{,}81 = -x^2 + 1{,}62x - 0{,}62$.
3. Il est positif ou nul quand $(x - 0{,}81)^2 \leq 0{,}19^2$, donc quand $x$ est compris entre $0{,}62$ et $1$.
:::

Retour à la mission. Une mesure passe de $2{,}01$ à $2{,}02$, et la réponse saute de $(1\,; 1)$ à $(0\,; 2)$. Le déterminant $0{,}01$ l'annonçait. Avant de croire un résultat, demande-toi si les équations de départ disaient vraiment deux choses différentes.

:::resume
- $\det \begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc$ : l'aire du parallélogramme porté par les colonnes, avec un signe qui dit si le dessin est retourné.
- Déterminant non nul : inversible. Déterminant nul : colonnes liées, retour impossible.
- Inverse en taille $2$ : échanger $a$ et $d$, changer le signe de $b$ et $c$, diviser par le déterminant, contrôler par un produit.
- $AX = B$ donne $X = A^{-1}B$, du bon côté.
- $(AB)^{-1} = B^{-1}A^{-1}$ et $\det(AB) = \det A \times \det B$. Rien de tel pour une somme.
- Taille $3$ : trois petits déterminants, signes $+$, $-$, $+$. C'est un volume.
- Des colonnes presque alignées rendent le résultat fragile, même si le calcul est juste.
:::

:::references
- [exo7-algebre] couvre : l'inverse d'une matrice et les déterminants ; en français, gratuit.
- [mit-18-06] couvre : l'inverse, le déterminant et le volume, en vidéo ; en anglais.
- [strang-linear-algebra] couvre : les déterminants, leurs propriétés et leurs usages ; en anglais.
:::
