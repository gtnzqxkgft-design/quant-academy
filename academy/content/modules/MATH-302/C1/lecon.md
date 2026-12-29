## Deux directions qui tiennent {#S1}

:::presentation
Une matrice symétrique étire l'espace dans des directions perpendiculaires, sans jamais le faire tourner. Ce résultat, le théorème spectral, permet de démonter la matrice, de calculer ses puissances et de lire le risque d'un portefeuille.
:::

:::objectifs
- Reconnaître une matrice symétrique.
- Trouver ses valeurs propres et ses directions.
- Construire une base orthonormée et écrire $S = Q\Lambda Q^{T}$.
- Interpréter les valeurs propres d'une matrice de covariance.
:::

Toutes les matrices de risque de ce chapitre sont inventées.

## Le même des deux côtés {#S2}

:::definition id=def-symetrique titre="Matrice symétrique"
Une matrice carrée $S$ est symétrique si $S^{T} = S$ : la case de la ligne $i$ et de la colonne $j$ est égale à celle de la ligne $j$ et de la colonne $i$.
:::

:::propriete id=prop-passage titre="Changer de côté"
Si $S$ est symétrique, alors $(Su)\cdot v = u\cdot(Sv)$ pour toutes les flèches $u$ et $v$.
:::

:::demonstration de=prop-passage
Un produit scalaire s'écrit $x\cdot y = x^{T}y$. Donc $(Su)\cdot v = (Su)^{T}v = u^{T}S^{T}v$. Comme $S^{T} = S$, c'est $u^{T}Sv = u\cdot(Sv)$.
:::

:::point id=P1 type=nombre reponse="3"
Pour quelle valeur de $x$ la matrice $\begin{pmatrix} 4 & 2x \\ 6 & 1 \end{pmatrix}$ est-elle symétrique ?
:::

## Toujours deux nombres {#S3}

:::propriete id=prop-reelles titre="Valeurs propres réelles"
Toutes les valeurs propres d'une matrice symétrique réelle sont réelles.
:::

:::demonstration de=prop-reelles
En taille 2, avec $S = \begin{pmatrix} a & b \\ b & d \end{pmatrix}$, les valeurs propres sont les racines de $\lambda^2 - (a+d)\lambda + ad - b^2$. Le discriminant vaut $(a+d)^2 - 4(ad - b^2) = (a-d)^2 + 4b^2$. C'est une somme de carrés : il n'est jamais négatif, et les racines sont réelles. Le résultat reste vrai en toute taille ; on l'admet ici.
:::

:::point id=P2 type=nombre reponse="4"
Quelle est la plus grande valeur propre de $\begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$ ?
:::

## L'angle droit {#S4}

:::propriete id=prop-angle titre="Directions perpendiculaires"
Deux directions propres d'une matrice symétrique, pour deux valeurs propres différentes, sont perpendiculaires.
:::

:::demonstration de=prop-angle
Soit $Su = \lambda u$ et $Sv = \mu v$, avec $\lambda \neq \mu$. D'un côté, $(Su)\cdot v = \lambda(u\cdot v)$. De l'autre, $u\cdot(Sv) = \mu(u\cdot v)$. Ces deux nombres sont égaux, car $S$ est symétrique. Donc $(\lambda - \mu)(u\cdot v) = 0$. Le premier facteur n'est pas nul : $u\cdot v = 0$.
:::

:::point id=P3 type=nombre reponse="-2"
$(1 \,; 4)$ et $(8 \,; y)$ sont deux directions propres d'une matrice symétrique, pour deux valeurs différentes. Combien vaut $y$ ?
:::

## Une base de longueur 1 {#S5}

:::definition id=def-orthogonale titre="Matrice orthogonale"
Une matrice carrée $Q$ est orthogonale si ses colonnes ont toutes la longueur 1 et sont perpendiculaires deux à deux. Cela revient à écrire $Q^{T}Q = I$, donc $Q^{-1} = Q^{T}$.
:::

Dans une telle base, la coordonnée d'une flèche $x$ le long de $q$ est simplement $q\cdot x$.

:::point id=P4 type=nombre reponse="3"
Quelle est la longueur de la flèche $(1 \,; 2 \,; 2)$ ?
:::

## Démonter la machine {#S6}

:::propriete id=prop-spectral titre="Théorème spectral"
Toute matrice symétrique réelle s'écrit $S = Q\Lambda Q^{T}$, où $\Lambda$ est diagonale et contient les valeurs propres, et où $Q$ est orthogonale et contient les directions propres en colonnes, dans le même ordre. De façon équivalente, $S = \lambda_1 q_1 q_1^{T} + \dots + \lambda_n q_n q_n^{T}$.
:::

:::demonstration de=prop-spectral
En taille 2. Si les deux valeurs propres sont différentes, leurs directions sont perpendiculaires. On les ramène à la longueur 1, et on les range dans $Q$. Alors $SQ = Q\Lambda$, et $Q^{-1} = Q^{T}$ donne $S = Q\Lambda Q^{T}$. Si elles sont égales, le discriminant $(a-d)^2 + 4b^2$ est nul : donc $b = 0$ et $a = d$. La matrice est $aI$, et toute base orthonormée convient. En taille plus grande, on admet le résultat.
:::

:::methode titre="Diagonaliser une matrice symétrique"
1. Les valeurs propres : somme et produit en taille 2.
2. Une direction pour chacune ; en taille 2, la seconde est perpendiculaire à la première.
3. Chaque flèche est divisée par sa longueur.
4. Les flèches en colonnes dans $Q$, les valeurs dans le même ordre dans $\Lambda$.
:::

:::point id=P5 type=nombre reponse="3"
$S$, symétrique, multiplie $(1 \,; 1)$ par 4 et $(1 \,; -1)$ par 2. Quel nombre se trouve en haut à gauche de $S$ ?
:::

## Le relief du risque {#S7}

:::propriete id=prop-variance titre="Matrice de covariance"
La variance d'un portefeuille de poids $w$ est $w^{T}\Sigma w$. Les valeurs propres de $\Sigma$ sont donc positives ou nulles : chacune est la variance dans sa direction. Leur somme est la variance totale.
:::

:::demonstration de=prop-variance
Le rendement du portefeuille est $w_1X_1 + \dots + w_nX_n$. En développant sa variance, on trouve la somme des $w_i w_j \Sigma_{ij}$, qui est $w^{T}\Sigma w$. Une variance n'est jamais négative. Si $q$ est une direction propre de longueur 1, alors $q^{T}\Sigma q = \lambda q^{T}q = \lambda$ : donc $\lambda \geq 0$. La somme des valeurs propres est la trace, qui est la somme des variances.
:::

:::point id=P6 type=nombre reponse="80" unite="%"
$\Sigma = \begin{pmatrix} 5 & 3 \\ 3 & 5 \end{pmatrix}$. Quelle part de la variance totale la première direction porte-t-elle ? (exemple fictif)
:::

## Comme un quant {#S8}

:::exemple titre="La question d'entretien"
« Trois actions ont toutes la même corrélation deux à deux. Peut-elle valoir −0,8 ? »

--- solution ---

1. **La matrice.** Des 1 sur la diagonale, et $\rho$ partout ailleurs.
2. **Une direction facile.** Sur $(1 \,; 1 \,; 1)$, chaque ligne donne $1 + 2\rho$ : c'est une valeur propre.
3. **La contrainte.** Une valeur propre d'une matrice de corrélation n'est jamais négative : $1 + 2\rho \geq 0$.
4. **La réponse.** Non : $\rho$ ne peut pas descendre sous $-0{,}5$.
5. **L'intuition.** Si A fuit B et si B fuit C, alors A et C se retrouvent du même côté.
:::

**Ton tour.** Prends trois actions que tu connais. Devine leurs corrélations deux à deux, puis calcule $1 + 2\rho$ avec la moyenne. Quelle part de la variance la direction du marché porterait-elle ?

## Récapitulatif {#S9}

:::resume
- Symétrique : $S^{T} = S$.
- Ses valeurs propres sont réelles, ses directions perpendiculaires.
- $Q$ orthogonale : $Q^{-1} = Q^{T}$.
- Théorème spectral : $S = Q\Lambda Q^{T}$.
- Pour une covariance, chaque valeur propre est une variance.
:::

:::references
- [mit-18-06] couvre : les matrices symétriques et leur diagonalisation ; en anglais.
- [strang-linear-algebra] couvre : les mêmes thèmes, avec des applications ; en anglais.
:::
