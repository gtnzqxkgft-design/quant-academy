## Deux boîtes, un seul écran {#S1}

:::presentation
Un scanner pèse des colis sans les ouvrir. Que sait-il vraiment, et que ne verra-t-il jamais ? Ce chapitre répond avec deux espaces, le noyau et l'image, et un nombre, le rang. À la fin, tu sauras décrire toutes les solutions d'un système, et souvent les compter sans le résoudre.
:::

:::objectifs
- Tester si un vecteur est dans le noyau d'une matrice.
- Écrire une base du noyau, un vecteur par inconnue libre.
- Trouver le rang, une base de l'image et la règle des seconds membres possibles.
- Donner toutes les solutions d'un système à partir d'une seule.
- Compter les solutions et repérer une mesure fausse avec le théorème du rang.
:::

Une boîte a quatre cases, $a, b$ en haut et $c, d$ en bas. Quatre capteurs affichent les totaux des deux lignes et des deux colonnes. Le contenu est un vecteur $x = (a \,; b \,; c \,; d)$, l'écran un vecteur $b$, et la machine une matrice $A$ : une ligne par capteur, une colonne par case. On écrit $Ax = b$, là où le cours de matrices écrivait $AX = B$.

Ajouter $1$ à $a$ et $d$, retirer $1$ à $b$ et $c$ : l'écran ne bouge pas. Un tel changement est un **fantôme**.

:::definition id=def-noyau titre="Noyau"
Le **noyau** d'une matrice $A$ à $n$ colonnes, noté $\mathrm{Ker}\, A$, est l'ensemble des vecteurs $x$ de $\mathbb{R}^n$ tels que $Ax = 0$.
:::

:::propriete id=prop-noyau titre="Le noyau est un sous-espace"
$\mathrm{Ker}\, A$ contient $0$. Si $Au = 0$ et $Av = 0$, alors $A(u + v) = 0$ et $A(\lambda u) = 0$ pour tout nombre $\lambda$.
:::

Deux contenus $x$ et $y$ donnent le même écran quand $A(x - y) = 0$, c'est-à-dire quand leur différence est un fantôme. Si $\mathrm{Ker}\, A = \{0\}$, deux contenus différents ne se confondent jamais.

:::attention
« Même mesure, donc même objet » est faux dès que le noyau contient autre chose que $0$.
:::

:::point id=P1 type=vecteur reponse="(2 ; -5)"
Une machine n'a qu'un capteur, qui affiche $5a + 2b$. Quel fantôme $(a \,; b)$ commence par $a = 2$ ?
:::

## Autant de fantômes que de cases libres {#S2}

Pour décrire **tout** le noyau, on mène le pivot. Une inconnue dont la colonne porte un pivot est calculée ; les autres sont **libres**.

:::propriete id=prop-base-noyau titre="Une base du noyau"
Pour chaque inconnue libre, on la met à $1$, on met les autres inconnues libres à $0$, et l'on calcule le reste. Les vecteurs obtenus forment une base de $\mathrm{Ker}\, A$. Sa dimension est donc le nombre de colonnes sans pivot.
:::

:::exemple titre="Deux fantômes pour une machine à quatre cases"
Décrire le noyau de $\begin{pmatrix} 1 & 2 & 0 & 1 \\ 0 & 0 & 1 & 3 \end{pmatrix}$.

--- solution ---

1. Pivots en colonnes $1$ et $3$. Inconnues libres : $y$ et $t$.
2. $y = 1$, $t = 0$ : $x = -2$ et $z = 0$. Premier vecteur : $(-2 \,; 1 \,; 0 \,; 0)$.
3. $y = 0$, $t = 1$ : $x = -1$ et $z = -3$. Second vecteur : $(-1 \,; 0 \,; -3 \,; 1)$.
4. Tout fantôme s'écrit $y(-2 \,; 1 \,; 0 \,; 0) + t(-1 \,; 0 \,; -3 \,; 1)$.
:::

:::attention
Mettre toutes les inconnues libres à $1$ en même temps donne **un** fantôme, pas une base.
:::

:::point id=P2 type=nombre reponse="3"
Une matrice a $5$ lignes et $7$ colonnes. Sa forme échelonnée porte $4$ pivots. Combien de vecteurs dans une base de son noyau ?
:::

## Ce que les mesures disent vraiment {#S3}

Le noyau parle des contenus. Regardons les écrans.

:::definition id=def-rang titre="Rang"
Le **rang** de $A$, noté $\mathrm{rg}\, A$, est le nombre de pivots de sa forme échelonnée. C'est le nombre de lignes utiles, celles qui ne se déduisent pas des autres.
:::

:::definition id=def-image titre="Image"
L'**image** de $A$, notée $\mathrm{Im}\, A$, est l'ensemble des vecteurs $Ax$. C'est l'espace engendré par les colonnes de $A$, et sa dimension est $\mathrm{rg}\, A$.
:::

Une base de l'image s'obtient en gardant les colonnes **de $A$** dont le numéro porte un pivot. Le pivot modifie les colonnes, mais il conserve les solutions de $Ax = 0$, donc toutes les relations entre colonnes : une colonne qui se déduisait des précédentes s'en déduit encore.

:::exemple titre="Base et règle de l'image"
$A = \begin{pmatrix} 1 & 2 & 0 \\ 2 & 4 & 1 \\ 1 & 2 & 1 \end{pmatrix}$. Quels écrans $(p \,; q \,; r)$ peuvent apparaître ?

--- solution ---

1. $L_2 - 2L_1$ donne $(0 \,; 0 \,; 1)$ avec le second membre $q - 2p$.
2. $L_3 - L_1$ donne $(0 \,; 0 \,; 1)$ avec le second membre $r - p$.
3. Ces deux lignes sont égales, il faut donc $r - p = q - 2p$, soit $p - q + r = 0$.
4. Pivots en colonnes $1$ et $3$ : $(1 \,; 2 \,; 1)$ et $(0 \,; 1 \,; 1)$ forment une base de l'image.
:::

:::attention
Les colonnes se prennent dans la matrice **de départ**. Celles de la forme échelonnée engendrent en général un autre espace.
:::

:::point id=P3 type=droite reponse="4p - 2q - r = 0" variables="p,q,r"
Les écrans d'une machine sont les mélanges de $(1 \,; 0 \,; 4)$ et de $(0 \,; 1 \,; -2)$. Quelle règle respectent `p`, `q` et `r` pour tout écran possible ?
:::

## Une solution, plus le noyau {#S4}

:::propriete id=prop-solutions titre="Toutes les solutions de Ax = b"
Si $x_0$ est une solution de $Ax = b$, l'ensemble des solutions est $x_0 + \mathrm{Ker}\, A$ : tous les vecteurs $x_0 + v$, où $v$ est dans le noyau.
:::

:::demonstration de=prop-solutions
1. Si $v$ est dans le noyau, $A(x_0 + v) = Ax_0 + Av = b + 0 = b$ : c'est une solution.
2. Si $x$ est une solution, $A(x - x_0) = b - b = 0$ : $x - x_0$ est dans le noyau, et $x = x_0 + (x - x_0)$ est de la forme annoncée.
:::

Avec la matrice précédente et $b = (3 \,; 7 \,; 4)$, une solution est $(3 \,; 0 \,; 1)$ et le noyau a pour base $(-2 \,; 1 \,; 0)$. Toutes les solutions sont $(3 \,; 0 \,; 1) + t(-2 \,; 1 \,; 0)$. Avec $b = (3 \,; 7 \,; 5)$, il n'y en a aucune : $3 - 7 + 5 \neq 0$.

:::attention
Si $b \neq 0$, l'ensemble des solutions n'est pas un sous-espace : le vecteur nul n'en est pas une.
:::

:::point id=P4 type=vecteur reponse="(8 ; -1 ; 2)"
$(4 \,; 1 \,; 0)$ est une solution de $Ax = b$, et $(2 \,; -1 \,; 1)$ est une base de $\mathrm{Ker}\, A$. Quelle solution a $2$ dans sa dernière case ?
:::

## Compter avant de calculer {#S5}

:::propriete id=prop-rang titre="Théorème du rang"
Si $A$ a $n$ **colonnes**, alors $\mathrm{rg}\, A + \mathrm{dim}\, \mathrm{Ker}\, A = n$.
:::

La raison tient en une phrase : chaque colonne porte un pivot ou donne une inconnue libre, jamais les deux.

- Moins de lignes que de colonnes : le rang ne dépasse pas le nombre de lignes, donc le noyau contient toujours autre chose que $0$.
- Matrice carrée de taille $n$ : le noyau est $\{0\}$ exactement quand le rang vaut $n$, et alors $Ax = b$ a une seule solution pour chaque $b$.
- Boîte de neuf cases, avec trois lignes, trois colonnes, deux diagonales et le total : le rang est $7$, il reste $2$ fantômes indépendants.

:::propriete id=prop-lignes titre="Les lignes"
Les quantités connues à coup sûr sont les mélanges des lignes de $A$. La dimension de l'espace qu'elles engendrent est aussi $\mathrm{rg}\, A$. Toute relation entre les lignes est vérifiée par chaque écran possible.
:::

La dernière phrase sert à détecter une panne : si l'écran ne vérifie pas une relation que les lignes vérifient, au moins un capteur se trompe.

:::point id=P5 type=nombre reponse="4"
Une matrice a $9$ lignes et $6$ colonnes. Son noyau est de dimension $2$. Quel est son rang ?
:::

:::point id=P6 type=nombre reponse="10"
Les lignes d'une machine vérifient $L_3 = 2L_1 - L_2$. Les deux premiers capteurs affichent $7$ et $4$. Que doit afficher le troisième ?
:::

## Comme un quant {#S6}

Cinq réflexes reviennent en entretien : compter les colonnes, pas les lignes ; retirer du compte ce qui se déduit ; chercher la quantité demandée comme un mélange de lignes, sans tout résoudre ; vérifier que le second membre est possible avant de parler du nombre de solutions ; lire $AB = 0$ comme « l'image de $B$ est contenue dans le noyau de $A$ ».

:::resume
- Noyau : ce que la matrice envoie sur $0$. Un vecteur de base par colonne sans pivot.
- Image : les seconds membres possibles. Base : les colonnes de $A$ qui portent un pivot.
- $\mathrm{rg}\, A + \mathrm{dim}\, \mathrm{Ker}\, A = n$, le nombre de colonnes.
- Solutions de $Ax = b$ : aucune, ou une solution plus le noyau.
- Une relation entre les lignes ne mesure rien de neuf, mais elle dénonce un capteur faux.
:::

:::references
- [exo7-algebre] couvre : systèmes linéaires, noyau, image, rang et théorème du rang ; en français, gratuit.
- [mit-18-06] couvre : les quatre espaces d'une matrice et toutes les solutions d'un système ; en anglais.
:::
