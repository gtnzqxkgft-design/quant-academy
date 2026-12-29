## Sans formule {#S1}

:::presentation
Presque aucune équation du monde réel n'a de solution écrite. On les résout quand même, en avançant à petits pas. La méthode d'Euler tient en une ligne. Tu vas l'appliquer à la main, mesurer ce qu'elle rate, et voir comment les logiciels font mieux.
:::

:::objectifs
- Faire quelques pas d'Euler à la main.
- Comparer à la solution exacte, et prévoir l'erreur.
- Choisir un pas qui n'explose pas.
- Avancer une position et une vitesse ensemble.
:::

## Un pas {#S2}

:::definition id=def-euler titre="Méthode d'Euler"
Pour $x' = f(t, x)$, avec un pas $h$ : $x_{n+1} = x_n + h\,f(t_n, x_n)$ et $t_{n+1} = t_n + h$. On suit la **tangente** pendant un pas, puis on recommence depuis le point d'arrivée.
:::

:::point id=P1 type=nombre reponse="3.6"
$x' = 2x$, et on est en $x = 3$. Où arrive-t-on après un pas de $0{,}1$ ?
:::

## Enchaîner {#S3}

:::propriete id=prop-chaine titre="Euler sur une équation proportionnelle"
Pour $x' = ax$, chaque pas multiplie par $1 + ah$. Après $n$ pas : $x_n = x_0(1 + ah)^n$.
:::

:::demonstration de=prop-chaine
$x_{n+1} = x_n + h \times ax_n = (1 + ah)x_n$ : une suite géométrique. Avec $h = \frac{t}{n}$ et un grand nombre de pas, $\left(1 + \frac{at}{n}\right)^n$ tend vers $e^{at}$ : on retrouve la vraie solution.
:::

:::point id=P2 type=nombre reponse="2.25"
$x' = x$ et $x(0) = 1$. Où est-on après deux pas de $0{,}5$ ?
:::

## L'erreur {#S4}

:::propriete id=prop-erreur titre="Deux erreurs à ne pas confondre"
Quand la solution est assez régulière : l'erreur d'**un** pas suit $h^2$ ; l'erreur **à l'arrivée** suit $h$. Diviser le pas par deux divise l'erreur finale par deux, environ.
:::

:::demonstration de=prop-erreur
Le développement de Taylor donne $x(t + h) = x(t) + hx'(t) + \frac{h^2}{2}x''(c)$. Euler garde les deux premiers termes : il rate donc environ $\frac{h^2}{2}x''$ à chaque pas. Pour aller jusqu'à $T$, il faut $\frac{T}{h}$ pas : $\frac{T}{h} \times h^2$ suit $h$. Une preuve complète vérifie que les erreurs passées ne grossissent pas trop en route.
:::

:::point id=P3 type=nombre reponse="0.47"
La vraie valeur est $2{,}72$, et Euler trouve $2{,}25$. Combien lui manque-t-il ?
:::

## Le pas de trop {#S5}

:::propriete id=prop-stable titre="Le pas limite"
Pour $x' = -kx$ avec $k > 0$, chaque pas multiplie par $1 - kh$. La simulation s'éteint comme la vraie solution si $h < \frac{2}{k}$. Au-delà, elle explose.
:::

:::demonstration de=prop-stable
$(1 - kh)^n$ tend vers $0$ si $-1 < 1 - kh < 1$. La seconde inégalité est toujours vraie. La première donne $kh < 2$.
:::

:::point id=P4 type=nombre reponse="0.5"
$x' = -4x$. À partir de quel pas Euler explose-t-il ?
:::

## Deux grandeurs à la fois {#S6}

:::definition id=def-systeme-euler titre="Euler pour une position et une vitesse"
Avec une accélération $a$ : $x_{n+1} = x_n + hv_n$ et $v_{n+1} = v_n + ha_n$. Les deux calculs utilisent les valeurs du **début** du pas.
:::

:::attention
Au chapitre 5 du module de mouvement, tu calculais la vitesse d'abord, puis la position avec la **nouvelle** vitesse. C'est une variante, bien meilleure pour les orbites : son énergie ne dérive pas.
:::

:::point id=P5 type=nombre reponse="12" unite="m"
Une fusée est à $10$ m et monte à $4$ m/s. Où Euler la place-t-il après un pas de $0{,}5$ s ?
:::

## Regarder devant soi {#S7}

:::propriete id=prop-heun titre="Euler corrigé (méthode de Heun)"
1. Un essai : $e = x_n + h\,f(t_n, x_n)$.
2. Une seconde pente : $f(t_n + h, e)$.
3. On repart de $x_n$ avec la **moyenne** des deux pentes.

L'erreur à l'arrivée suit alors $h^2$.
:::

:::demonstration de=prop-heun
Vérifions-le sur $x' = ax$. Un pas corrigé multiplie par $1 + ah + \frac{(ah)^2}{2}$. La vraie solution multiplie par $e^{ah} = 1 + ah + \frac{(ah)^2}{2} + \frac{(ah)^3}{6} + \ldots$ : un pas rate un terme en $h^3$, et $\frac{T}{h}$ pas donnent une erreur en $h^2$.
:::

:::point id=P6 type=nombre reponse="3"
La pente vaut $2$ au départ et $4$ à l'essai. Quelle pente moyenne utilises-tu ?
:::

## Comme en examen {#S8}

:::exemple titre="Trois façons de calculer la même chose"
$x' = -2x$ et $x(0) = 1$. On cherche $x(1)$ avec un pas de $0{,}5$. Compare à la vraie valeur.

--- solution ---

1. Vraie valeur : $e^{-2} \approx 0{,}135$.
2. Euler : le facteur est $1 - 2 \times 0{,}5 = 0$. Il trouve $0$, dès le premier pas.
3. Euler corrigé : le facteur est $1 - 1 + 0{,}5 = 0{,}5$. En deux pas : $0{,}25$.
4. Avec un pas de $0{,}1$, Euler trouve $0{,}8^{10} \approx 0{,}107$. La version corrigée trouve $0{,}82^{10} \approx 0{,}137$.
5. Un grand pas trompe tout le monde. Un pas raisonnable montre qui est le meilleur.
:::

**Ton tour.** Ouvre un tableur. Trois colonnes : le temps, $x$, la pente. Simule un café qui passe de $80$ °C à la température d'une pièce à $20$ °C, avec $x' = -0{,}1(x - 20)$ par minute. Change le pas : $1$, $5$, puis $25$ minutes. Que se passe-t-il ?

## Récapitulatif {#S9}

:::resume
- Un pas : $x + h \times$ la pente.
- Relis la pente à chaque arrêt.
- L'erreur finale suit le pas.
- Pour $x' = -kx$ : $h < \frac{2}{k}$.
- Deux grandeurs : les deux anciennes valeurs.
- Deux pentes moyennées : l'erreur suit $h^2$.
:::

:::references
- [mit-18-03] couvre : la méthode d'Euler, son erreur et ses améliorations ; en anglais.
:::
