## La flèche qui garde sa direction {#S1}

:::presentation
Une population de cigognes bondit, recule, repart. Derrière ces sauts se cache un rythme simple, invisible dans les chiffres. Ce chapitre t'apprend à le trouver : chercher les directions qu'une matrice ne fait qu'étirer, puis s'en servir pour prédire dix ans, ou cent, en une ligne.
:::

:::objectifs
- Reconnaître un vecteur propre et sa valeur propre.
- Trouver les valeurs propres avec la trace et le déterminant.
- Décrire toutes les directions d'une valeur propre.
- Dire si une matrice est diagonalisable, et écrire $A = PDP^{-1}$.
- Calculer l'effet d'une matrice répétée $n$ fois.
- Trouver l'équilibre d'une matrice de transition et la vitesse à laquelle on s'en approche.
:::

Exemple fictif. Une vallée compte des cigognes femelles, jeunes et adultes. Chaque adulte donne $2$ jeunes par an ; $30$ % des jeunes et $70$ % des adultes sont là l'année suivante, adultes. L'état $(\text{jeunes} \,; \text{adultes})$ est multiplié chaque année par
$$M = \begin{pmatrix} 0 & 2 \\ 0{,}3 & 0{,}7 \end{pmatrix}.$$

Le modèle ignore la place disponible dans la vallée : il ne vaut que pour les premières années.

La plupart des états changent de proportion. Mais $M(5 \,; 3) = (6 \,; 3{,}6) = 1{,}2 \times (5 \,; 3)$ : cette proportion-là se conserve.

:::definition id=def-propre titre="Vecteur propre et valeur propre"
Un vecteur **non nul** $v$ est un **vecteur propre** de la matrice carrée $A$ s'il existe un nombre $\lambda$ tel que
$$Av = \lambda v.$$
Le nombre $\lambda$ est la **valeur propre** associée à $v$.
:::

Tout multiple non nul de $v$ convient aussi. Une valeur propre négative retourne la flèche ; la valeur propre $0$ l'écrase, et $v$ est alors dans le noyau.

:::attention
Le vecteur nul est exclu : $A \times 0 = \lambda \times 0$ est vrai pour tous les nombres et n'apprend rien. La **valeur** propre, elle, peut être nulle.
:::

## Le nombre qui fait tout écraser {#S2}

Comment trouver $\lambda$ sans connaître $v$ ? On écrit $Av = \lambda v$ sous la forme $(A - \lambda I)v = 0$ : la matrice $A - \lambda I$ écrase un vecteur non nul.

:::propriete id=prop-determinant titre="Le test du déterminant"
$\lambda$ est une valeur propre de $A$ si et seulement si $\det(A - \lambda I) = 0$.
:::

:::demonstration de=prop-determinant
$\lambda$ est une valeur propre quand il existe $v \neq 0$ tel que $(A - \lambda I)v = 0$. C'est dire que $\mathrm{Ker}(A - \lambda I)$ contient autre chose que $0$, donc que $A - \lambda I$ n'est pas inversible, donc que son déterminant est nul. Chaque étape se lit dans les deux sens.
:::

:::definition id=def-polynome titre="Polynôme caractéristique"
Le **polynôme caractéristique** de $A$ est $\det(A - tI)$. En taille $2$, il vaut
$$t^2 - (\text{trace de } A)\,t + \det A,$$
où la trace est la somme de la diagonale.
:::

En taille $2$, la somme des valeurs propres est donc la trace, et leur produit le déterminant.

:::exemple titre="Les valeurs propres de la vallée"
Trouver les valeurs propres de $M = \begin{pmatrix} 0 & 2 \\ 0{,}3 & 0{,}7 \end{pmatrix}$.

--- solution ---

1. Trace : $0{,}7$. Déterminant : $0 \times 0{,}7 - 2 \times 0{,}3 = -0{,}6$.
2. $t^2 - 0{,}7t - 0{,}6 = 0$.
3. Discriminant : $0{,}49 + 2{,}4 = 2{,}89 = 1{,}7^2$.
4. $t = \frac{0{,}7 + 1{,}7}{2} = 1{,}2$ ou $t = \frac{0{,}7 - 1{,}7}{2} = -0{,}5$.
:::

:::attention
On ne mène pas le pivot avant de chercher les valeurs propres. $\begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$ a pour valeurs propres $5$ et $2$ ; sa forme échelonnée $\begin{pmatrix} 4 & 1 \\ 0 & 2{,}5 \end{pmatrix}$ a $4$ et $2{,}5$. Le pivot garde le noyau, pas les valeurs propres.
:::

:::point id=P1 type=ensemble reponse="{2 ; 7}"
Quelles sont les valeurs propres de $\begin{pmatrix} 6 & 4 \\ 1 & 3 \end{pmatrix}$ ?
:::

## Toutes les flèches d'une valeur {#S3}

:::definition id=def-espace-propre titre="Sous-espace propre"
Le **sous-espace propre** associé à la valeur propre $\lambda$ est $E_\lambda = \mathrm{Ker}(A - \lambda I)$ : les vecteurs propres de valeur $\lambda$, et le vecteur nul.
:::

:::exemple titre="Une valeur, tout un plan"
$A = \begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}$ a pour valeurs propres $1$ et $4$. Décrire les deux sous-espaces propres.

--- solution ---

1. $A - I$ a trois lignes identiques, $(1 \,; 1 \,; 1)$ : une seule équation, $x + y + z = 0$.
2. $E_1$ est un plan, de dimension $2$ : $(1 \,; -1 \,; 0)$ et $(1 \,; 0 \,; -1)$ en forment une base.
3. $A(1 \,; 1 \,; 1) = (4 \,; 4 \,; 4)$ : $E_4$ est la droite portée par $(1 \,; 1 \,; 1)$.
:::

:::attention
Une valeur qui compte deux fois dans le polynôme n'a pas toujours deux directions. $\begin{pmatrix} 3 & 1 \\ 0 & 3 \end{pmatrix}$ a la valeur $3$ deux fois, et une seule direction.
:::

:::point id=P2 type=vecteur forme=colineaire reponse="(1 ; 2)"
$5$ est une valeur propre de $A = \begin{pmatrix} 1 & 2 \\ 4 & 3 \end{pmatrix}$. Donne un vecteur propre associé. N'importe quel multiple non nul convient.
:::

## Assez de directions ? {#S4}

:::propriete id=prop-independants titre="Des valeurs différentes donnent des directions libres"
Des vecteurs propres associés à des valeurs propres toutes différentes sont libres.
:::

:::demonstration de=prop-independants
Pour deux vecteurs : $Au = \lambda u$, $Av = \mu v$, $\lambda \neq \mu$, et $au + bv = 0$. On applique $A$ : $a\lambda u + b\mu v = 0$. On retire $\lambda$ fois la première égalité : $b(\mu - \lambda)v = 0$. Comme $\mu \neq \lambda$ et $v \neq 0$, on a $b = 0$, puis $a = 0$. Avec plus de vecteurs, on en élimine un de la même façon à chaque étape.
:::

:::definition id=def-diagonalisable titre="Matrice diagonalisable"
$A$ est **diagonalisable** s'il existe une matrice inversible $P$ et une matrice diagonale $D$ telles que
$$A = PDP^{-1}.$$
Les colonnes de $P$ forment une base de vecteurs propres, et la diagonale de $D$ donne leurs valeurs propres, dans le même ordre.
:::

La raison tient en une ligne : $AP = PD$ dit, colonne par colonne, que $A$ multiplie chaque colonne de $P$ par sa valeur propre.

Une matrice de taille $n$ qui a $n$ valeurs propres différentes est donc diagonalisable. L'inverse est faux : $I$ n'a qu'une valeur propre et elle est déjà diagonale.

:::exemple titre="Deux matrices qui résistent"
Dire pourquoi $B = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ et $R = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ ne sont pas diagonalisables avec des nombres réels.

--- solution ---

1. $B$ penche les lettres. Sa seule valeur propre est $1$, et $B - I$ a pour noyau la droite de $(1 \,; 0)$ : il manque une direction.
2. $R$ tourne d'un quart de tour. $\det(R - tI) = t^2 + 1$ n'a pas de racine réelle : aucune direction n'est gardée.
:::

:::point id=P3 type=matrice reponse="1 ; 0 | 0 ; 3"
$A = PDP^{-1}$. Les colonnes de $P$ sont $(1 \,; 2)$, de valeur propre $1$, puis $(1 \,; 1)$, de valeur propre $3$. Écris $D$.
:::

## Répéter cent fois {#S5}

:::propriete id=prop-puissances titre="Puissances d'une matrice diagonalisable"
Si $A = PDP^{-1}$, alors $A^n = PD^nP^{-1}$. Pour élever $D$ à la puissance $n$, on élève chaque nombre de sa diagonale.
:::

:::demonstration de=prop-puissances
C'est vrai pour $n = 1$. Si $A^n = PD^nP^{-1}$, alors $A^{n+1} = PD^nP^{-1} \times PDP^{-1}$. Au milieu, $P^{-1}P = I$ disparaît : $A^{n+1} = PD^{n+1}P^{-1}$.
:::

En pratique, on n'écrit même pas $P^{-1}$ : on décompose le départ sur les vecteurs propres, on multiplie chaque part, on recompose.

:::exemple titre="Dix-sept adultes, dix ans plus tard"
On relâche $17$ adultes. Trouver la population au bout de $n$ années.

--- solution ---

1. $M$ multiplie $(5 \,; 3)$ par $1{,}2$ et $(4 \,; -1)$ par $-0{,}5$.
2. $(0 \,; 17) = 4(5 \,; 3) - 5(4 \,; -1)$.
3. Après $n$ années : $4 \times 1{,}2^n (5 \,; 3) - 5 \times (-0{,}5)^n (4 \,; -1)$.
4. Total : $32 \times 1{,}2^n - 15 \times (-0{,}5)^n$. Pour $n = 1$ : $38{,}4 + 7{,}5 = 45{,}9$. Pour $n = 10$ : environ $198{,}1$.
:::

:::definition id=def-dominante titre="Valeur propre dominante"
La valeur propre **dominante** est celle dont la valeur absolue est la plus grande, quand elle est seule à ce niveau. Après beaucoup de répétitions, elle fixe le rythme, sauf si le départ n'a aucune part sur sa direction.
:::

Dans la vallée, la dominante est $1{,}2$ : $+20$ % par an à la longue. L'autre part s'efface en changeant de signe, d'où les sauts des premières années.

:::attention
$A^n$ ne s'obtient pas en élevant chaque case de $A$ à la puissance $n$. C'est vrai pour une matrice diagonale, et seulement pour elle en général.
:::

:::point id=P4 type=nombre reponse="192"
$A$ multiplie $u$ par $2$ et $v$ par $-1$. On part de $3u + v$. Après $6$ passages, combien de fois $u$ ?
:::

## Vers l'équilibre {#S6}

:::definition id=def-transition titre="Matrice de transition"
Une **matrice de transition** donne les parts qui passent d'un état à un autre. Ici, chaque colonne est un état de départ, ses nombres sont positifs ou nuls, et leur somme vaut $1$.
:::

:::propriete id=prop-equilibre titre="La valeur propre 1"
$1$ est une valeur propre de toute matrice de transition. Un état $x$ tel que $Tx = x$, de somme $1$, est un **équilibre**. En taille $2$, l'autre valeur propre est la trace moins $1$.
:::

:::demonstration de=prop-equilibre
Chaque colonne de $T$ fait $1$, donc chaque colonne de $T - I$ fait $0$ : la somme des lignes de $T - I$ est nulle. Les lignes sont liées, le déterminant est nul, et $1$ est une valeur propre. En taille $2$, la somme des deux valeurs propres est la trace.
:::

:::exemple titre="Deux lacs"
$T = \begin{pmatrix} 0{,}8 & 0{,}3 \\ 0{,}2 & 0{,}7 \end{pmatrix}$. Tous les oiseaux partent du lac $1$. Quelle part s'y trouve après $n$ années ?

--- solution ---

1. Équilibre : ce qui sort est égal à ce qui entre, $0{,}2x = 0{,}3(1 - x)$, donc $x = 0{,}6$.
2. Autre valeur propre : $0{,}8 + 0{,}7 - 1 = 0{,}5$. L'écart à l'équilibre est divisé par deux chaque année.
3. Écart de départ : $1 - 0{,}6 = 0{,}4$. Part après $n$ années : $0{,}6 + 0{,}4 \times 0{,}5^n$.
:::

:::attention
À l'équilibre, les oiseaux continuent de changer de lac : ce sont les totaux qui ne bougent plus. Et certains livres rangent les départs en lignes : regarde toujours ce qui fait $1$.
:::

:::point id=P5 type=nombre unite="%" reponse="20"
Chaque année, $40$ % des abonnés de A passent chez B, et $10$ % des abonnés de B passent chez A. À la longue, quelle part des abonnés est chez A ?
:::

## Comme un quant {#S7}

Trois raisonnements reviennent souvent.

1. **Une équation sur $A$ est une équation sur ses valeurs propres.** Si $A^2 = A$, alors $\lambda^2 = \lambda$ : une projection n'a que $0$ et $1$.
2. **Une matrice de covariance n'a pas de valeur propre négative**, car une variance n'est jamais négative. Quatre titres de même corrélation $\rho$ deux à deux donnent les valeurs $1 - \rho$ et $1 + 3\rho$ : $\rho$ ne peut pas descendre sous $-\frac{1}{3}$.
3. **La plus grande valeur propre, rapportée à la trace, mesure ce que tout le monde fait ensemble.** Cent titres de corrélation $0{,}3$ : $\frac{1 + 99 \times 0{,}3}{100} = 30{,}7$ %.

:::resume
- $Av = \lambda v$ avec $v \neq 0$ : la flèche reste sur sa droite.
- Valeurs propres : $\det(A - \lambda I) = 0$. En taille $2$, leur somme est la trace, leur produit le déterminant.
- Directions d'une valeur : $\mathrm{Ker}(A - \lambda I)$.
- Des valeurs différentes donnent des vecteurs libres. Diagonalisable : une base de vecteurs propres, $A = PDP^{-1}$.
- Répéter : décomposer, multiplier chaque part par $\lambda^n$, recomposer. La plus grande valeur absolue l'emporte.
- Transition : la valeur $1$ donne l'équilibre, l'autre donne la vitesse.
:::

:::references
- [exo7-algebre] couvre : valeurs propres, vecteurs propres, diagonalisation et puissances de matrices ; en français, gratuit.
- [mit-18-06] couvre : valeurs propres, diagonalisation et matrices de transition ; en anglais.
:::
