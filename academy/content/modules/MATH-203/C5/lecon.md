## Dans le brouillard {#S1}

:::presentation
La plupart des problèmes réels n'ont pas de solution écrite à la main : trop de variables, ou des équations trop compliquées. Un ordinateur avance alors pas à pas, en ne connaissant que la pente, et parfois la courbure, à l'endroit où il se trouve. Ce chapitre explique comment, à quelle vitesse, et comment vérifier sa réponse.
:::

:::objectifs
- Faire un pas de descente de gradient.
- Choisir un pas qui converge.
- Relier la vitesse aux courbures de la fonction.
- Utiliser la méthode de Newton, et connaître ses limites.
- Décider quand s'arrêter, et contrôler le résultat.
:::

:::definition id=def-descente titre="Descente de gradient"
On part d'un point $x_0$ et l'on répète
$$x_{n+1} = x_n - h \nabla f(x_n),$$
où $h > 0$ est le pas. On s'arrête quand la taille du gradient passe sous un seuil choisi à l'avance.
:::

:::point id=P2 type=nombre reponse="5"
$f(x) = (x - 2)^2$. On part de $x = 7$ avec un pas $h = 0{,}2$. Où est-on après un pas de descente ?
:::

## La taille du pas {#S2}

:::propriete id=prop-pas titre="Convergence sur une parabole"
Soit $f(x) = \frac{a}{2}(x - x^*)^2$ avec $a > 0$. Un pas de descente multiplie la distance à $x^*$ par $1 - ah$. La descente converge exactement quand $0 < h < \frac{2}{a}$, et arrive en un pas quand $h = \frac1a$.
:::

:::demonstration de=prop-pas
$f'(x) = a(x - x^*)$, donc $x_{n+1} - x^* = (1 - ah)(x_n - x^*)$. La distance après $n$ pas est $|1 - ah|^n$ fois la distance de départ. Elle tend vers $0$ exactement quand $|1 - ah| < 1$, c'est-à-dire $0 < ah < 2$.
:::

:::point id=P1 type=nombre reponse="0.25"
$f(x) = 4x^2$. À partir de quel pas $h$ la descente ne se rapproche-t-elle plus du fond ?
:::

## La forme de la vallée {#S3}

:::propriete id=prop-vallee titre="Cuvette à deux courbures"
Soit $f(x \,; y) = \frac{ax^2 + by^2}{2}$ avec $0 < a \leq b$. La descente converge exactement quand $0 < h < \frac2b$. Le meilleur pas est $\frac{2}{a + b}$ ; il multiplie la distance, dans chaque direction, par un facteur de taille $\frac{b - a}{b + a}$.
:::

:::demonstration de=prop-vallee
Les deux directions sont multipliées par $1 - ah$ et $1 - bh$. Il faut les deux tailles sous $1$ : la condition la plus dure est $h < \frac2b$. La plus grande des deux tailles est la plus petite possible quand elles sont égales, avec des signes opposés : $1 - ah = bh - 1$, donc $h = \frac{2}{a + b}$ et la taille commune est $1 - \frac{2a}{a + b} = \frac{b - a}{b + a}$.
:::

Pour une fonction quelconque, $a$ et $b$ sont les valeurs propres de la hessienne près du minimum. Plus elles sont différentes, plus la descente est lente ; mettre les variables à la même échelle les rapproche.

## Newton {#S4}

:::definition id=def-newton titre="Méthode de Newton"
À une variable, on répète
$$x_{n+1} = x_n - \frac{f'(x_n)}{f''(x_n)}.$$
À plusieurs variables, on résout $H \, d = \nabla f(x_n)$, où $H$ est la hessienne, puis on pose $x_{n+1} = x_n - d$.
:::

:::exemple titre="Une fonction qui n'est pas une parabole"
$f(x) = x - \ln x$, avec $x > 0$ : $f'(x) = 1 - \frac1x$ et $f''(x) = \frac{1}{x^2}$.

--- solution ---
$x_{n+1} = x_n - \left(1 - \frac{1}{x_n}\right)x_n^2 = 2x_n - x_n^2$. Donc $1 - x_{n+1} = (1 - x_n)^2$ : la distance au fond est élevée au carré à chaque pas. Depuis $0{,}5$ : $0{,}75$, puis $0{,}9375$, puis environ $0{,}996$. Depuis $3$, on tombe en $-3$, hors du domaine.
:::

:::attention
Newton cherche un point où la pente est nulle : ce peut être un sommet. Loin du minimum, il peut s'éloigner ou sortir du domaine.
:::

:::point id=P3 type=nombre reponse="5"
En $x = 8$, la pente vaut $12$ et la courbure $4$. Où mène un pas de Newton ?
:::

## Savoir s'arrêter {#S5}

:::methode titre="Lire la réponse d'un solveur"
1. Pourquoi s'est-il arrêté : pente presque nulle, ou nombre maximal de pas ?
2. Le point respecte-t-il les limites, et les conditions KKT ?
3. Les voisins permis sont-ils moins bons ?
4. La fonction est-elle convexe ? Sinon, relancer depuis plusieurs départs.
:::

:::point id=P4 type=nombre reponse="1"
La distance au fond est de $16$. Chaque pas la multiplie par $0{,}5$. Combien vaut-elle après quatre pas ?
:::

## Sur la machine {#S6}

Avec le meilleur pas, une vallée de courbures $1$ et $999$ demande environ dix fois plus de pas qu'une vallée de courbures $1$ et $99$. Quand il y a des limites simples, comme des poids positifs, on ramène le point au bord permis après chaque pas : c'est le gradient projeté.

## Comme un quant {#S7}

:::finance sans_donnees="nombres fictifs, pour montrer le geste"
Ajuster un modèle à des prix, chercher un portefeuille ou entraîner un réseau de neurones revient à la même chose : réduire une erreur pas à pas. Le métier ne consiste pas à écrire le solveur, mais à poser le bon problème, à le mettre à la bonne échelle et à contrôler la réponse.
:::

:::resume
- Position suivante : position moins pas fois pente.
- Pas trop grand : la descente s'envole. Il faut $h < \frac{2}{\text{plus grande courbure}}$.
- Une vallée longue et étroite ralentit tout : on change d'échelle.
- Newton utilise la courbure : très rapide près du fond, imprudent loin de lui.
- On s'arrête quand la pente est presque nulle, puis on contrôle.
:::

:::references
- [mit-18-02] couvre : le gradient et les lignes de niveau ; cours gratuit, en anglais.
- [mit-18-06] couvre : les valeurs propres des matrices symétriques ; cours gratuit, en anglais.
:::
