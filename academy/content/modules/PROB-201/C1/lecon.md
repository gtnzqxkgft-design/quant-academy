## Un tas au milieu du champ {#S1}

:::presentation
Dans le premier cours de probabilités, on comptait des issues. Ici, il y en a une infinité : une distance, une durée, un prix. On ne peut plus compter, alors on mesure. Ce chapitre répare un robot qui sème mal : il apprend à décrire un hasard qui prend toutes les valeurs, puis à le fabriquer avec une seule ligne de code.
:::

:::objectifs
- Dire pourquoi une valeur exacte a une probabilité nulle, et quand c'est faux.
- Lire une densité, et calculer une probabilité comme une aire.
- Vérifier qu'une fonction est une densité, et trouver sa constante.
- Passer de la densité à la fonction de répartition, et revenir.
- Trouver un quantile, dont la médiane.
- Simuler n'importe quelle loi à partir de `random()`.
:::

Dans un semis régulier, la probabilité de tomber dans une zone est sa part de la surface. Dans un champ de $10$ m de rayon, une graine tombe à moins de $x$ mètres du centre avec la probabilité $\frac{\pi x^2}{\pi \times 10^2} = \frac{x^2}{100}$. À moins de $5$ m : un quart des graines, pas la moitié.

## Un point ne pèse rien {#S2}

:::definition id=def-continue titre="Variable continue"
Une variable aléatoire $X$ est **continue** si $P(X = a) = 0$ pour tout nombre $a$. On ne donne alors une probabilité qu'à des intervalles, et $P(a \leq X \leq b) = P(a < X < b)$.
:::

:::exemple titre="Rétrécir un anneau"
Semis régulier dans un champ de $10$ m de rayon. Montrer que $P(R = 3) = 0$.

--- solution ---

1. Pour tout $h > 0$, $P(R = 3) \leq P(3 \leq R \leq 3 + h) = \frac{(3 + h)^2 - 9}{100} = \frac{6h + h^2}{100}$.
2. Ce nombre tend vers $0$ avec $h$. Donc $P(R = 3) = 0$.
:::

:::attention
- Probabilité nulle ne veut pas dire impossible : chaque graine tombe bien quelque part.
- Une durée n'est pas toujours continue. L'attente à un feu vaut exactement $0$ chaque fois qu'il est vert : c'est un mélange d'un point lourd et d'une densité.
:::

:::point id=P1 type=nombre reponse="0.65" forme=probabilite
$T$ est une variable continue et $P(T < 4) = 0{,}35$. Que vaut $P(T > 4)$ ?
:::

## Des probabilités par mètre {#S3}

:::definition id=def-densite titre="Densité"
Une fonction $f \geq 0$ est une **densité** de $X$ si, pour tous $a \leq b$ :
$$P(a \leq X \leq b) = \int_a^b f(x)\,\mathrm{d}x.$$
Son unité est l'inverse de celle de $X$ : par mètre, par heure, par euro.
:::

Dans ce module, toutes les variables continues ont une densité. Pour une bande mince, $P(x \leq X \leq x + h) \approx f(x)\,h$ : hauteur fois largeur.

:::exemple titre="La densité du semis régulier"
Trouver la densité de la distance $R$ dans un champ de $10$ m de rayon.

--- solution ---

1. $\frac{P(r \leq R \leq r + h)}{h} = \frac{2rh + h^2}{100h} = \frac{2r + h}{100}$.
2. Quand $h$ tend vers $0$ : $f(r) = \frac{r}{50}$ par mètre, entre $0$ et $10$.
3. Contrôle : $\int_0^{10} \frac{r}{50}\,\mathrm{d}r = 1$.
:::

:::attention
$f(x)$ n'est pas une probabilité. Au bord du champ, elle vaut $0{,}2$ par mètre, c'est-à-dire $200$ par kilomètre. Une densité peut dépasser $1$ ; une aire sous sa courbe, jamais.
:::

:::point id=P2 type=nombre reponse="0.4" forme=probabilite
$X$ a pour densité $\frac{2}{x^2}$ sur $[1 \,; 2]$, et $0$ ailleurs. Que vaut $P(X \leq 1{,}25)$ ?
:::

## Le total doit faire un {#S4}

:::propriete id=prop-densite titre="Les deux contrôles"
Une fonction $f$, continue sauf peut-être en quelques points, est la densité d'une variable aléatoire si et seulement si $f(x) \geq 0$ partout où elle est continue, et $\int_{-\infty}^{+\infty} f(x)\,\mathrm{d}x = 1$.
:::

:::demonstration de=prop-densite
Si $f$ est une densité, le total est la probabilité que $X$ prenne une valeur quelconque : $1$. Et si $f$ était négative en un point où elle est continue, elle le serait sur un petit intervalle autour, qui aurait une probabilité négative : impossible. Dans l'autre sens, nous admettons qu'une telle variable existe ; quand la répartition monte sans palier, la dernière section en fabrique une.
:::

:::exemple titre="Trouver la constante"
$f(x) = k\,x(10 - x)$ sur $[0 \,; 10]$, et $0$ ailleurs. Trouver $k$.

--- solution ---

1. $x(10 - x) \geq 0$ sur l'intervalle, donc il faut $k > 0$.
2. $\int_0^{10} (10x - x^2)\,\mathrm{d}x = 500 - \frac{1000}{3} = \frac{500}{3}$.
3. $k = \frac{3}{500} = 0{,}006$.
:::

:::attention
Un total de $1$ ne suffit pas. $1{,}5 - x$ sur $[0 \,; 2]$ a pour intégrale $1$, mais elle est négative après $1{,}5$. Regarde le signe d'abord.
:::

:::point id=P3 type=fraction reponse="3/16"
$f(x) = k\sqrt{x}$ sur $[0 \,; 4]$, et $0$ ailleurs. Quelle valeur de $k$ en fait une densité ?
:::

## Compter depuis le début {#S5}

:::definition id=def-repartition titre="Fonction de répartition"
$F(x) = P(X \leq x) = \int_{-\infty}^{x} f(t)\,\mathrm{d}t$, pour tout nombre $x$. $F$ ne descend jamais, tend vers $0$ en $-\infty$ et vers $1$ en $+\infty$. Et $P(a < X \leq b) = F(b) - F(a)$.
:::

:::propriete id=prop-derivee titre="De la répartition à la densité"
En tout point où $f$ est continue, $F'(x) = f(x)$.
:::

:::demonstration de=prop-derivee
$F(x + h) - F(x) = \int_x^{x+h} f(t)\,\mathrm{d}t$. C'est le théorème fondamental de l'analyse : divisée par $h$, cette aire tend vers la hauteur $f(x)$.
:::

:::exemple titre="Une batterie, morceau par morceau"
La durée d'une batterie, en heures, a pour densité $0{,}05$ sur $[0 \,; 8]$, puis $0{,}3$ sur $[8 \,; 10]$. Écrire $F$.

--- solution ---

1. $F(x) = 0$ si $x < 0$, et $F(x) = 0{,}05x$ entre $0$ et $8$.
2. $F(8) = 0{,}4$. Entre $8$ et $10$ : $F(x) = 0{,}4 + 0{,}3(x - 8) = 0{,}3x - 2$.
3. $F(x) = 1$ après $10$. Par exemple, $F(9) = 0{,}7$.
:::

:::definition id=def-quantile titre="Quantile, médiane"
Si $F$ est continue et monte sans palier, le **quantile d'ordre** $p$ est l'unique nombre $q_p$ tel que $F(q_p) = p$. La **médiane** est $q_{0{,}5}$.
:::

:::exemple titre="La moitié des graines"
À quelle distance du centre trouve-t-on la moitié des graines d'un semis régulier, dans un champ de $10$ m de rayon ?

--- solution ---

$\frac{r^2}{100} = 0{,}5$ donne $r = \sqrt{50} \approx 7{,}07$ m. Ce n'est pas le milieu du rayon.
:::

:::finance sans_donnees="vocabulaire seulement, aucun chiffre de marché"
« La perte dépassée une séance sur vingt » est le quantile d'ordre $0{,}95$ de la perte. Les banques l'appellent *value at risk*. Il dit où commence la mauvaise zone, pas combien on y perd.
:::

:::point id=P4 type=nombre reponse="2"
$F(x) = \frac{x^3}{64}$ pour $x$ entre $0$ et $4$. Quel est le quantile d'ordre $0{,}125$ ?
:::

## Fabriquer n'importe quelle loi {#S6}

`random()` donne un nombre $U$ **uniforme** sur $[0 \,; 1]$ : sa densité vaut $1$ sur cet intervalle, donc $P(U \leq u) = u$ pour $u$ entre $0$ et $1$.

:::propriete id=prop-inverse titre="Lire la répartition à l'envers"
Soit $F$ une fonction de répartition continue, qui monte sans palier de $0$ à $1$. Si $U$ est uniforme sur $[0 \,; 1]$, alors $X = F^{-1}(U)$ a pour fonction de répartition $F$.
:::

:::demonstration de=prop-inverse
Comme $F$ monte sans palier, $F^{-1}(U) \leq x$ équivaut à $U \leq F(x)$. Donc $P(X \leq x) = P(U \leq F(x)) = F(x)$, car $F(x)$ est entre $0$ et $1$.
:::

:::methode titre="Trouver la loi d'une variable transformée"
Pour la loi de $g(X)$, passe toujours par la répartition :
1. écrire $P(g(X) \leq y)$ ;
2. ramener la condition à une condition sur $X$ ;
3. utiliser la répartition de $X$ ;
4. dériver, si on veut la densité.
:::

:::exemple titre="La ligne du stagiaire"
$R = 10\sqrt{U}$. Quelle est la loi de $R$ ?

--- solution ---

1. Pour $r$ entre $0$ et $10$ : $10\sqrt{U} \leq r$ équivaut à $U \leq \frac{r^2}{100}$.
2. $P(R \leq r) = \frac{r^2}{100}$ : c'est le semis régulier. La ligne à écrire est `r = 10 * sqrt(random())`.
:::

:::attention
$U^2$ n'est pas uniforme : $P(U^2 \leq x) = \sqrt{x}$. Sa densité $\frac{1}{2\sqrt{x}}$ devient infinie en $0$, et son aire vaut pourtant $1$.
:::

:::point id=P5 type=expression variables=u reponse="7*racine(u)"
Un champ rond a $7$ m de rayon : $F(x) = \frac{x^2}{49}$ pour $x$ entre $0$ et $7$. On tire $u$ avec `random()`. Quelle distance $x$ faut-il prendre ? Tape une expression en $u$.
:::

## Comme un quant {#S7}

Quatre temps à voix haute : je nomme, j'encadre, je calcule, je contrôle.

1. **La tige coupée au hasard.** Le grand morceau fait au moins trois fois le petit si le point tombe dans le premier ou le dernier quart : une chance sur deux.
2. **$U(1 - U)$ dépasse $\frac{4}{25}$** quand $U$ est entre $\frac15$ et $\frac45$ : probabilité $\frac35$.
3. **Le premier chiffre de $10^U$ est $1$** quand $10^U < 2$ : probabilité $\log 2 \approx 30$ %, bien plus qu'un neuvième.
4. **`10 * max(random(), random())`** est un semis régulier : le maximum est sous $\frac{r}{10}$ quand les deux tirages y sont, soit $\frac{r^2}{100}$.
5. **$F(x) = 1 - \frac1x$** se simule par `1 / (1 - random())`. $P(X > 10) = 0{,}1$. La moyenne de cette loi réserve une surprise, au chapitre suivant.

:::resume
- Variable continue : un point ne pèse rien, on mesure des intervalles.
- Densité : une probabilité **par unité**. La probabilité est l'aire.
- Deux contrôles : jamais négative, total $1$.
- $F$ cumule $f$ ; $f$ est la pente de $F$. Un morceau à la fois, sans oublier ce qui précède.
- Quantile : on résout $F(x) = p$.
- $F^{-1}(U)$ fabrique n'importe quelle loi.
:::

:::references
- [mit-6-041] couvre : variables continues, densités, fonctions de répartition ; en anglais.
- [bertsekas-tsitsiklis] couvre : les mêmes chapitres, avec des exercices corrigés ; en anglais.
- [mit-18-05] couvre : densités, répartitions et quantiles, avec des simulations ; en anglais.
:::
