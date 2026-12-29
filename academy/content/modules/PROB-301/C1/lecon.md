## Calme ou agité ? {#S1}

:::presentation
Le marché perd $3$ % en une journée. Est-ce un accident dans un marché calme, ou le signe d'un marché agité ? Pour répondre par un nombre, il faut la loi d'une grandeur quand on sait déjà quelque chose. Ce chapitre part d'un tableau, passe aux densités, puis retourne l'information.
:::

:::objectifs
- Lire une loi conditionnelle dans un tableau.
- Calculer une densité conditionnelle à partir de la densité d'un couple.
- Écrire la loi d'un mélange et calculer sa moyenne et sa variance.
- Retourner l'information avec des densités.
- Reconnaître des queues épaisses et une loi sans mémoire.
:::

L'exemple du chapitre est fictif. Quatre jours sur cinq, le marché est calme : ses variations suivent une loi normale de moyenne $0$ et d'écart-type $1$ %. Un jour sur cinq, il est agité : écart-type $3$ %.

| Sur $1\,000$ jours | Forte baisse | Autre | Total |
|---|---|---|---|
| Calme | $20$ | $780$ | $800$ |
| Agité | $60$ | $140$ | $200$ |
| Total | $80$ | $920$ | $1\,000$ |

Sachant que le jour est en forte baisse, il est agité avec une probabilité de $60 / 80 = 75$ %. Sachant qu'il est agité, il est en forte baisse avec une probabilité de $60 / 200 = 30$ %. La case est la même ; ce qui change, c'est le total par lequel on divise.

## Une ligne devient un monde {#S2}

:::definition id=def-conditionnelle-discrete titre="Loi conditionnelle, cas discret"
Si $P(Y = y) > 0$, la loi de $X$ **sachant** $Y = y$ est donnée par
$$P(X = x \mid Y = y) = \frac{P(X = x \text{ et } Y = y)}{P(Y = y)}.$$
:::

C'est une vraie loi : pour $y$ fixé, la somme sur toutes les valeurs de $x$ vaut $1$. On peut donc en calculer la moyenne, la variance, ou n'importe quelle probabilité.

:::exemple titre="Regonfler une ligne"
Sur l'ensemble des jours, $6$ % sont agités et en forte baisse, $8$ % agités et ordinaires, $6$ % agités et en forte hausse. Quelle est la loi de la variation sachant que le jour est agité ?

--- solution ---

1. Le total de la ligne : $6 + 8 + 6 = 20$ %.
2. On divise chaque case par $20$ % : $30$ %, $40$ %, $30$ %.
3. Contrôle : la somme vaut $100$ %.
:::

:::attention
$P(A \mid B)$ et $P(B \mid A)$ ont le même numérateur et des dénominateurs différents. Les confondre est l'erreur la plus courante du sujet.
:::

:::point id=P1 type=nombre reponse="0.6" forme=probabilite
Une banque a $1\,000$ prêts : $300$ à taux variable, dont $30$ en retard, et $700$ à taux fixe, dont $20$ en retard. Un prêt est en retard. Quelle est la probabilité qu'il soit à taux variable ?
:::

## Couper une densité {#S3}

:::definition id=def-densite-conditionnelle titre="Densité conditionnelle"
Soit $(X \,; Y)$ un couple de densité $f$. Pour tout $y$ tel que $f_Y(y) > 0$, la densité de $X$ **sachant** $Y = y$ est
$$f_{X \mid Y}(x \mid y) = \frac{f(x \,; y)}{f_Y(y)}, \qquad f_Y(y) = \int_{-\infty}^{+\infty} f(x \,; y)\,\mathrm{d}x.$$
:::

L'événement $Y = y$ a une probabilité nulle. On donne un sens à la formule avec une bande de largeur $h$ autour de $y$ : sa probabilité vaut environ $f_Y(y)\,h$, celle de la bande coupée par $X \leq a$ vaut environ $h\int_{-\infty}^a f(x \,; y)\,\mathrm{d}x$. Dans le rapport, $h$ se simplifie.

:::methode titre="Calculer une densité conditionnelle"
1. Fixer $y$ et chercher les valeurs de $x$ encore possibles.
2. Intégrer la coupe en $x$ : on obtient $f_Y(y)$.
3. Diviser la coupe par ce nombre.
4. Contrôler que l'aire vaut $1$.
:::

:::exemple titre="Un triangle"
Densité $2$ sur le triangle $0 < x < y < 1$. Trouver la densité de $X$ sachant $Y = y$.

--- solution ---

1. Pour $y$ fixé, $x$ va de $0$ à $y$.
2. $f_Y(y) = \int_0^y 2\,\mathrm{d}x = 2y$.
3. $f_{X \mid Y}(x \mid y) = \frac{2}{2y} = \frac1y$ sur $[0 \,; y]$ : une loi uniforme.
4. Contrôle : $\frac1y \times y = 1$.
:::

:::exemple titre="Une coupe en pente"
Densité $x + y$ sur le carré de côté $1$. Calculer $P(X < 0{,}5 \mid Y = 1)$.

--- solution ---

1. La coupe est $x + 1$, d'aire $\int_0^1 (x + 1)\,\mathrm{d}x = 1{,}5$.
2. La moitié gauche a pour aire $\int_0^{0{,}5} (x + 1)\,\mathrm{d}x = 0{,}625$.
3. $\frac{0{,}625}{1{,}5} = \frac{5}{12}$, soit environ $42$ %.
:::

$X$ et $Y$ sont indépendantes quand la densité de $X$ sachant $Y = y$ ne dépend pas de $y$ : c'est alors la densité de $X$.

:::point id=P2 type=nombre reponse="4"
Densité $2$ sur le triangle $0 < x < y < 1$. Que vaut la densité de $X$ sachant $Y = 0{,}25$, au point $x = 0{,}1$ ?
:::

## Deux mondes mélangés {#S4}

:::definition id=def-melange titre="Mélange de deux lois"
On choisit le régime $1$ avec la probabilité $p$, le régime $2$ sinon, puis on tire $X$ dans la loi du régime choisi. La loi de $X$ est un **mélange**, de densité
$$f(x) = p\,f_1(x) + (1 - p)\,f_2(x).$$
:::

:::propriete id=prop-moments-melange titre="Moments d'un mélange"
Si le régime $i$ a pour moyenne $m_i$ et pour variance $v_i$, alors
$$E(X) = p\,m_1 + (1 - p)\,m_2, \qquad E(X^2) = p\,(v_1 + m_1^2) + (1 - p)\,(v_2 + m_2^2),$$
et $V(X) = E(X^2) - E(X)^2$.
:::

:::demonstration de=prop-moments-melange
On intègre $x\,f(x)$ : l'intégrale d'une somme est la somme des intégrales, donc $E(X) = p\int x\,f_1(x)\,\mathrm{d}x + (1 - p)\int x\,f_2(x)\,\mathrm{d}x$. Le même calcul avec $x^2$ donne $E(X^2)$, et dans chaque régime $\int x^2 f_i(x)\,\mathrm{d}x = v_i + m_i^2$.
:::

:::exemple titre="Le risque d'un jour quelconque"
Calme $80$ % des jours, d'écart-type $1$ ; agité $20$ % des jours, d'écart-type $3$ ; moyennes nulles.

--- solution ---

1. $V(X) = 0{,}8 \times 1 + 0{,}2 \times 9 = 2{,}6$.
2. L'écart-type vaut $\sqrt{2{,}6} \approx 1{,}61$ %, et non $1{,}4$ %, la moyenne pesée des écarts-types.
:::

:::exemple titre="Deux moyennes différentes"
Une méthode sur deux, au hasard : la première rapporte $6$ en moyenne, la seconde $2$ ; variance $1$ chacune.

--- solution ---

1. $E(X) = 4$.
2. $E(X^2) = 0{,}5 \times 37 + 0{,}5 \times 5 = 21$.
3. $V(X) = 21 - 16 = 5$ : $1$ vient de chaque méthode, $4$ de l'écart entre leurs moyennes.
:::

:::attention
Un mélange n'est pas un portefeuille. Moitié-moitié entre deux fonds indépendants de variance $4$ : variance $2$. Un fonds tiré à pile ou face : variance $4$.
:::

:::point id=P3 type=nombre reponse="0.01"
Un actif rapporte en moyenne $0{,}1$ dans $70$ % des mois et $-0{,}2$ dans les autres. Quelle est sa moyenne sur un mois pris au hasard ?
:::

## Retourner l'information {#S5}

:::propriete id=prop-bayes titre="Formule de Bayes avec des densités"
Le régime $1$ a la probabilité $p$. Après avoir observé $X = x$, sa probabilité devient
$$P(1 \mid x) = \frac{p\,f_1(x)}{p\,f_1(x) + (1 - p)\,f_2(x)}.$$
:::

:::exemple titre="La perte de 3 %"
Au point $-3$, la densité calme vaut $0{,}0044$ et la densité agitée $0{,}0807$.

--- solution ---

1. Calme, pesé : $0{,}8 \times 0{,}0044 = 0{,}00352$.
2. Agité, pesé : $0{,}2 \times 0{,}0807 = 0{,}01614$.
3. $\frac{0{,}01614}{0{,}00352 + 0{,}01614} \approx 82$ %. Avant l'observation, c'était $20$ %.
:::

:::methode titre="De tête, en « contre »"
1. Écrire les chances de départ : $1$ contre $4$.
2. Multiplier le premier nombre par le rapport des densités : $18$ contre $4$.
3. Revenir à une probabilité : $\frac{18}{22} \approx 82$ %.
:::

Ici, le rapport des densités au point $x$ vaut $\frac13 e^{4x^2/9}$. La chance d'un jour agité dépasse $50$ % quand ce rapport dépasse $4$, donc pour $\lvert x \rvert > 1{,}5\sqrt{\ln 12} \approx 2{,}36$ %.

:::point id=P4 type=nombre reponse="0.75" forme=probabilite
Deux groupes ont la même taille. Une observation a une densité de $0{,}1$ dans le premier et de $0{,}3$ dans le second. Quelle est la probabilité qu'elle vienne du second ?
:::

## Des bords plus épais {#S6}

:::propriete id=prop-queues titre="Mélanger épaissit les queues"
Un mélange de deux lois normales de même moyenne et d'écarts-types différents a plus de très grands écarts que la loi normale de même variance, et une densité plus haute au centre.
:::

:::exemple titre="Plus de 6 % en un jour"
Comparer le mélange et la loi normale d'écart-type $1{,}61$ %.

--- solution ---

1. Un jour calme, $6$ % font $6$ écarts-types : on néglige.
2. Un jour agité, $6$ % font $2$ écarts-types : $4{,}55$ %.
3. Mélange : $0{,}2 \times 4{,}55 = 0{,}91$ %, environ un jour sur $110$.
4. Loi normale : environ $0{,}02$ %, un jour sur $5\,000$. C'est $46$ fois moins.
:::

:::propriete id=prop-sans-memoire titre="La loi exponentielle est sans mémoire"
Si $T$ suit une loi exponentielle, alors $P(T > s + t \mid T > s) = P(T > t)$ pour tous $s, t \geq 0$.
:::

:::demonstration de=prop-sans-memoire
Avec $P(T > t) = e^{-\lambda t}$, le rapport $\frac{P(T > s + t)}{P(T > s)}$ vaut $\frac{e^{-\lambda(s + t)}}{e^{-\lambda s}} = e^{-\lambda t}$.
:::

:::point id=P5 type=nombre reponse="0.00455" forme=probabilite
$10$ % des jours sont agités, d'écart-type $4$ % ; les autres sont calmes, d'écart-type $1$ %. Moyennes nulles. Quelle est la probabilité d'une variation de plus de $8$ % ? Une loi normale dépasse $2$ écarts-types dans $4{,}55$ % des cas.
:::

## Comme un quant {#S7}

:::exemple titre="Une somme trop petite"
$X$ et $Y$ sont uniformes sur $[0 \,; 1]$ et indépendantes. Calculer $P(X < a \mid X + Y \leq 1)$.

--- solution ---

1. Le monde permis est un triangle d'aire $\frac12$.
2. La partie où $X \geq a$ est un triangle de côté $1 - a$, d'aire $\frac{(1 - a)^2}{2}$.
3. La réponse est $1 - (1 - a)^2$. Pour $a = 0{,}5$ : $75$ %.
:::

:::point id=P6 type=nombre reponse="0.25" forme=probabilite
$X$ et $Y$ sont uniformes sur $[0 \,; 1]$ et indépendantes. Sachant $X + Y \leq 1$, quelle est la probabilité que $X$ soit supérieure à $0{,}5$ ?
:::

## Récapitulatif {#S8}

:::resume
- Conditionner, c'est rétrécir le monde, puis diviser pour que le total revienne à $1$.
- $f_{X \mid Y}(x \mid y) = \frac{f(x \,; y)}{f_Y(y)}$ : la coupe, divisée par son aire.
- Mélange : $f = p\,f_1 + (1 - p)\,f_2$. On pèse les moyennes et les $E(X^2)$, jamais les écarts-types.
- Un mélange n'est pas un portefeuille : une seule valeur est tirée, rien ne se compense.
- Bayes : peser chaque densité par la fréquence de départ, puis prendre la part.
- Un mélange de normales a des queues épaisses ; l'écart-type ne le montre pas.
- Loi exponentielle : avoir déjà attendu n'apprend rien.
:::

:::references
- [mit-6-041] couvre : les densités conditionnelles et la formule de Bayes continue ; en anglais.
- [bertsekas-tsitsiklis] couvre : le conditionnement de variables continues, avec de nombreux exercices ; en anglais.
:::
