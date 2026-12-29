## Une inconnue qui bouge {#S1}

:::presentation
On connaît souvent la règle qui fait changer une grandeur avant de connaître la grandeur elle-même : une population grandit en proportion de sa taille, un café refroidit d'autant plus vite qu'il est chaud. Une équation différentielle écrit cette règle. Ce chapitre apprend à la lire, à la résoudre quand elle se sépare, et à voir où va la solution sans la calculer.
:::

:::objectifs
- Vérifier qu'une fonction est solution.
- Résoudre $y' = ky$, puis toute équation séparable.
- Fixer la constante avec une condition initiale.
- Lire un champ de directions.
- Trouver les équilibres et dire s'ils attirent.
:::

## Vérifier avant de résoudre {#S2}

:::definition id=def-solution titre="Équation différentielle du premier ordre"
Une équation différentielle du premier ordre relie une fonction inconnue $y$, sa dérivée $y'$ et la variable $x$ : $y' = f(x, y)$. Une **solution** est une fonction dérivable sur un intervalle, qui vérifie l'égalité en tout point de cet intervalle.
:::

Pour vérifier une solution, on la dérive, puis on compare avec $f(x, y)$. Ce contrôle vaut pour toute méthode.

:::point id=P1 type=nombre reponse="-4"
$y = e^{-4x}$ vérifie $y' = ky$. Que vaut $k$ ?
:::

## Croître en proportion {#S3}

:::propriete id=prop-exponentielle titre="Solutions de y' = ky"
Les solutions de $y' = ky$ sur $\mathbb{R}$ sont les fonctions $y = Ce^{kx}$, où $C$ est une constante. Et $C = y(0)$.
:::

:::demonstration de=prop-exponentielle
Si $y = Ce^{kx}$, alors $y' = kCe^{kx} = ky$. Réciproquement, soit $y$ une solution, et $z = y\,e^{-kx}$. Alors $z' = y'e^{-kx} - ky\,e^{-kx} = (y' - ky)e^{-kx} = 0$. Donc $z$ est constante sur $\mathbb{R}$ : $z = C$, et $y = Ce^{kx}$.
:::

Si $k > 0$, $y$ double tous les $\frac{\ln 2}{k}$. Si $k < 0$, elle est divisée par deux tous les $\frac{\ln 2}{|k|}$ : c'est la demi-vie.

:::point id=P2 type=nombre reponse="10"
$y' = 0{,}02\,y$ et $y(0) = 500$. Que vaut $y'(0)$ ?
:::

## Séparer {#S4}

:::propriete id=prop-separation titre="Équations à variables séparables"
Soit $y' = f(x)\,g(y)$, avec $f$ et $g$ continues. Là où $g(y) \ne 0$, l'équation s'écrit $\frac{y'}{g(y)} = f(x)$. Si $H$ est une primitive de $\frac{1}{g}$ et $F$ une primitive de $f$, alors $H(y) = F(x) + K$. De plus, chaque nombre $c$ tel que $g(c) = 0$ donne une solution constante $y = c$.
:::

:::demonstration de=prop-separation
La dérivée de $H(y(x))$ est $H'(y)\,y' = \frac{y'}{g(y)}$. Elle est égale à $f(x)$, la dérivée de $F$. Sur un intervalle, deux fonctions de même dérivée diffèrent d'une constante. Enfin, si $g(c) = 0$, la fonction constante $c$ a une dérivée nulle, égale à $f(x)\,g(c)$.
:::

:::methode titre="Résoudre une équation séparable"
1. Chercher les solutions constantes.
2. Mettre les $y$ d'un côté et les $x$ de l'autre.
3. Prendre une primitive de chaque côté, avec une seule constante.
4. Trouver la constante avec la condition de départ.
5. Isoler $y$, donner l'intervalle, vérifier en dérivant.
:::

:::exemple titre="Multiplier par y"
$y' = \frac{8x}{y}$, avec $y > 0$ et $y(0) = 1$.

--- solution ---

1. $y\,y' = 8x$, donc $\frac{y^2}{2} = 4x^2 + K$.
2. En $x = 0$ : $K = \frac{1}{2}$, donc $y^2 = 8x^2 + 1$.
3. $y = \sqrt{8x^2 + 1}$, et $y(1) = 3$.
:::

:::attention
Diviser par $y$ fait disparaître la solution $y = 0$. On cherche les solutions constantes avant de diviser.
:::

:::point id=P3 type=nombre reponse="8"
$\frac{y'}{y} = 3x^2$, avec $y > 0$ et $y(0) = 1$. Que vaut $\ln y$ en $x = 2$ ?
:::

## Choisir une courbe {#S5}

:::definition id=def-condition titre="Condition initiale"
Une condition initiale est la valeur de $y$ en un point : $y(x_0) = y_0$. L'équation seule donne une famille de courbes ; la condition en choisit une.
:::

De $\ln y = kx + K$, on tire $y = e^{kx + K} = e^K e^{kx}$ : la constante additive devient un facteur $A = e^K$.

:::exemple titre="Une solution qui s'arrête"
$y' = y^2$ et $y(0) = 1$.

--- solution ---

1. $\frac{y'}{y^2} = 1$, donc $-\frac{1}{y} = x + K$.
2. En $x = 0$ : $K = -1$, donc $y = \frac{1}{1 - x}$.
3. Quand $x$ tend vers $1$, $y$ tend vers l'infini. La solution qui part de $0$ vit sur $]-\infty\,; 1[$.
:::

:::point id=P4 type=nombre reponse="4"
$y = 3x + C$ passe par le point $(2\,; 10)$. Que vaut $C$ ?
:::

## Voir sans résoudre {#S6}

:::definition id=def-champ titre="Champ de directions"
En chaque point $(x\,; y)$, l'équation $y' = f(x, y)$ donne une pente. Le champ de directions est le dessin de petits traits qui ont ces pentes. Une solution est une courbe qui suit les traits.
:::

:::propriete id=prop-cauchy titre="Existence et unicité (admis)"
Si $f$ et sa dérivée par rapport à $y$ sont continues, alors, par chaque point du plan, il passe une solution et une seule. Deux solutions différentes ne se croisent donc jamais.
:::

Si $y'$ ne dépend que de $y$, les pentes sont égales sur chaque ligne horizontale. Si $y'$ ne dépend que de $x$, elles sont égales sur chaque ligne verticale.

:::point id=P5 type=nombre reponse="5"
$y' = x^2 - y$. Quelle est la pente de la solution qui passe par $(3\,; 4)$ ?
:::

## Où va-t-on ? {#S7}

:::definition id=def-equilibre titre="Équilibre"
Pour $y' = g(y)$, un équilibre est un nombre $c$ tel que $g(c) = 0$ : la fonction constante $c$ est alors solution. Il est **stable** si les solutions voisines s'en rapprochent, **instable** si elles s'en éloignent.
:::

:::methode titre="Lire le signe"
1. Trouver les équilibres : $g(y) = 0$.
2. Entre deux équilibres, chercher le signe de $g(y)$.
3. Positif : la solution monte. Négatif : elle descend. Elle ne traverse jamais un équilibre.
:::

Le modèle logistique $y' = ky\left(1 - \frac{y}{M}\right)$, avec $k > 0$, a deux équilibres : $0$, instable, et $M$, stable. La vitesse est la plus grande en $y = \frac{M}{2}$, le sommet du trinôme.

:::point id=P6 type=nombre reponse="4"
$y' = 12 - 3y$. Quel est l'équilibre ?
:::

## Comme en examen {#S8}

:::methode titre="Écrire l'équation à partir d'une phrase"
1. Nommer la grandeur et son unité.
2. « La vitesse de… » devient $y'$.
3. « Proportionnelle à… » devient une constante, multipliée par la grandeur citée.
4. Contrôler le signe, puis l'équilibre : sont-ils réalistes ?
:::

Un café à la température $T$, dans une pièce à $20$ °C, suit $T' = -k(T - 20)$ avec $k > 0$ : il refroidit quand $T > 20$, et l'équilibre est $20$ °C. Le chapitre suivant résout ce type d'équation, même quand la pièce change de température.

## Récapitulatif {#S9}

:::resume
- Vérifier : dériver, comparer.
- $y' = ky$ : $y = Ce^{kx}$.
- Séparer : un produit, puis deux primitives, une constante.
- Solutions constantes : avant de diviser.
- Champ : une pente en chaque point.
- Équilibre : $y' = 0$ ; le signe dit où l'on va.
:::

:::references
- [mit-18-03] couvre : les équations séparables, les champs de directions et la stabilité ; en anglais.
:::
