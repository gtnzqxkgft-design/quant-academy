## Dix causes à la fois {#S1}

:::presentation
Avec une variable, on trace une droite. Avec dix, on ne peut plus dessiner, mais on peut encore **projeter**. Ce chapitre écrit la régression avec des matrices : la même ligne de calcul sert à un étudiant, à une banque centrale et à un fonds quantitatif.
:::

:::objectifs
- Écrire un modèle sous la forme $y = X\beta + \varepsilon$.
- Expliquer pourquoi les résidus sont perpendiculaires aux colonnes de $X$.
- Calculer $\hat{\beta}$ sur un petit exemple.
- Lire un coefficient à variables égales, et un $R^2$ ajusté.
:::

Toutes les données de ce chapitre sont inventées.

## Ranger les données {#S2}

:::definition id=def-tableau titre="Le tableau X"
Pour $n$ observations et $k$ variables, $X$ a $n$ lignes et $k + 1$ colonnes : une colonne de 1 pour la constante, puis une colonne par variable. Le modèle s'écrit $y = X\beta + \varepsilon$.
:::

En général, aucune valeur de $\beta$ ne donne exactement $y$. On cherche celle qui rend la plus petite possible la somme des carrés des résidus.

:::point id=P1 type=nombre reponse="4"
Un modèle a 3 variables et une constante. Combien de colonnes a $X$ ?
:::

## Au plus près {#S3}

:::propriete id=prop-orthogonal titre="Le résidu est perpendiculaire"
Si $\hat{y} = X\hat{\beta}$ est la meilleure prévision, le résidu $e = y - \hat{y}$ a un produit scalaire nul avec chaque colonne de $X$ : $X^{T}e = 0$. Avec une constante, la somme des résidus est donc nulle.
:::

:::demonstration de=prop-orthogonal
Prenons une colonne $c$ de $X$, et déplaçons un peu la prévision dans cette direction : $\hat{y} + sc$. La somme des carrés devient
$$S(s) = S(0) - 2s \, (c \cdot e) + s^2 (c \cdot c)$$
C'est un trinôme en $s$. Comme $\hat{y}$ est la meilleure prévision, son minimum est en $s = 0$, ce qui impose $c \cdot e = 0$.
:::

:::point id=P2 type=nombre reponse="2"
Un modèle avec constante, trois points. Deux résidus valent 3 et −5. Combien vaut le troisième ?
:::

## La formule {#S4}

:::propriete id=prop-normales titre="Équations normales"
$\hat{\beta}$ vérifie $X^{T}X\hat{\beta} = X^{T}y$. Si $X^{T}X$ est inversible :
$$\hat{\beta} = (X^{T}X)^{-1}X^{T}y$$
:::

:::demonstration de=prop-normales
On part de $X^{T}e = 0$ et l'on remplace $e$ par $y - X\hat{\beta}$ : $X^{T}y - X^{T}X\hat{\beta} = 0$.
:::

:::exemple titre="Trois points"
$x$ vaut 0, 1, 2 et $y$ vaut 1, 2, 6.

--- solution ---

$X^{T}X = \begin{pmatrix} 3 & 3 \\ 3 & 5 \end{pmatrix}$ et $X^{T}y = (9 \,; 14)$. En résolvant, on trouve $\hat{\beta} = (0{,}5 \,; 2{,}5)$. Les résidus sont $0{,}5$, $-1$ et $0{,}5$.
:::

En pratique, un ordinateur ne calcule pas l'inverse : il résout le système, ou décompose $X$, ce qui est plus précis.

:::point id=P3 type=nombre reponse="2"
$X^{T}X$ est diagonale, avec 4 en deuxième position, et la deuxième valeur de $X^{T}y$ est 8. Que vaut le deuxième coefficient ?
:::

## Plusieurs causes {#S5}

:::propriete id=prop-lecture titre="Lire un coefficient"
$\hat{\beta}_j$ est la variation de $\hat{y}$ quand $x_j$ augmente de 1, les autres variables **du modèle** restant égales. Il dépend donc des variables présentes. Il change aussi avec les unités.
:::

Si une colonne se calcule à partir des autres, $X^{T}X$ n'a pas d'inverse : il y a une infinité de solutions. C'est ce qui arrive avec une constante et une colonne oui ou non pour **chaque** groupe.

:::point id=P4 type=nombre reponse="3"
$\hat{y} = 1 + 2x_1 - x_2$. Que prévoit-on pour $x_1 = 3$ et $x_2 = 4$ ?
:::

## Payer chaque variable {#S6}

:::definition id=def-ajuste titre="R² ajusté"
Ajouter une variable ne fait jamais baisser le $R^2$. Le **$R^2$ ajusté** corrige cet avantage :
$$1 - (1 - R^2) \, \frac{n - 1}{n - k - 1}$$
Il baisse quand la variable ajoutée n'apporte presque rien, et peut devenir négatif.
:::

Le nombre $n - k - 1$ est celui des **degrés de liberté** : ce qui reste d'observations, une fois les coefficients estimés.

:::point id=P5 type=nombre reponse="24"
30 observations, 5 variables et une constante. Combien de degrés de liberté ?
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« Expliquez-moi les moindres carrés, sans écrire de formule. »

--- solution ---

1. **L'image.** Mes observations sont un point. Mon modèle est un plan. Je cherche le point du plan le plus proche.
2. **La règle.** Le plus court chemin arrive à angle droit. Le résidu ne contient donc plus rien que mes variables puissent expliquer.
3. **La limite.** Si deux variables racontent la même chose, le plan est mal défini, et les coefficients deviennent instables.
:::

**Ton tour.** Explique cette image à quelqu'un avec une feuille, un crayon tenu en l'air et une lampe placée au-dessus.

## Récapitulatif {#S8}

:::resume
- $X$ : une ligne par observation, une colonne par coefficient.
- Régression : projection de $y$.
- $X^{T}e = 0$, puis $X^{T}X\hat{\beta} = X^{T}y$.
- Un coefficient dépend de ses voisins.
- $R^2$ ajusté : chaque variable se paie.
:::

:::references
- [mit-18-05] couvre : la régression linéaire simple ; en anglais.
- [mit-18-s096] couvre : la régression à plusieurs variables en finance ; en anglais.
:::
