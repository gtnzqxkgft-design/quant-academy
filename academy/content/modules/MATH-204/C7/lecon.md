## D'un coup {#S1}

:::presentation
La plupart des équations du monde réel ne se résolvent pas. On peut pourtant savoir comment elles finissent : où le système s'arrête, s'il y tient, et à partir de quand il cède. Trois outils suffisent : un signe, une pente, une matrice.
:::

:::objectifs
- Trouver les équilibres d'une équation non linéaire.
- Dire lesquels attirent et lesquels repoussent.
- Calculer un point de rupture.
- Linéariser un système de deux équations.
:::

Les modèles de pêche, d'animaux et d'épidémie sont volontairement simples, avec des nombres inventés.

## Là où plus rien ne bouge {#S2}

:::definition id=def-equilibre titre="Équilibre"
Pour $x' = f(x)$, un équilibre est une valeur $x^*$ telle que $f(x^*) = 0$. Si l'on part de là, on y reste. La **vitesse** est nulle, pas forcément la quantité.
:::

:::point id=P1 type=nombre reponse="7"
$x' = x(7 - x)$. Quel est l'équilibre qui n'est pas $0$ ?
:::

## Suivre la flèche {#S3}

:::propriete id=prop-signe titre="Le signe décide"
Là où $f(x) > 0$, $x$ augmente. Là où $f(x) < 0$, $x$ diminue. On ne traverse jamais un équilibre : on s'en approche, ou on s'en éloigne.
:::

:::demonstration de=prop-signe
Le signe de $x' = f(x)$ donne le sens de variation. Et si une solution atteignait $x^*$, elle devrait coïncider avec la solution qui y reste depuis toujours, puisqu'un départ ne donne qu'une solution (dès que $f$ est dérivable, de dérivée continue).
:::

:::point id=P2 type=nombre reponse="4"
$x' = x(4 - x)$, et on part de $1$. Vers quelle valeur va-t-on ?
:::

## Le test de la pente {#S4}

:::propriete id=prop-pente titre="Stabilité par la pente"
À un équilibre $x^*$ : si $f'(x^*) < 0$, il attire ; si $f'(x^*) > 0$, il repousse. Un petit écart $u$ suit à peu près $u' = f'(x^*)u$. Si $f'(x^*) = 0$, ce test ne dit rien.
:::

:::demonstration de=prop-pente
On pose $x = x^* + u$. Alors $u' = f(x^* + u) \approx f(x^*) + f'(x^*)u = f'(x^*)u$. La solution est $u(0)e^{f'(x^*)t}$ : elle s'éteint si la pente est négative, grandit si elle est positive.
:::

:::point id=P3 type=nombre reponse="-5"
$x' = 5x - x^2$. Que vaut la pente en $x = 5$ ?
:::

## Le point de rupture {#S5}

:::definition id=def-seuil titre="Point de rupture"
La valeur d'un réglage à partir de laquelle un équilibre **disparaît**. Pour $x' = g(x) - h$, c'est le maximum de $g$ : au-delà, la vitesse est négative partout. Les mathématiciens disent *bifurcation*.
:::

Juste avant la rupture, la pente à l'équilibre s'approche de $0$ : après un choc, le système revient de plus en plus lentement. C'est un signal d'alerte.

:::point id=P4 type=nombre reponse="16"
$x' = x(8 - x) - h$. Quelle est la plus grande valeur de $h$ qui laisse un équilibre ?
:::

## Lièvres et lynx {#S6}

:::propriete id=prop-jacobienne titre="Linéariser un système"
Pour $x' = f(x, y)$ et $y' = g(x, y)$, on calcule à l'équilibre la matrice des dérivées partielles : $f_x$ et $f_y$ sur la première ligne, $g_x$ et $g_y$ sur la seconde. Ses valeurs propres jugent l'équilibre, **sauf** si une partie réelle est nulle.
:::

:::attention
Pour les lièvres et les lynx de ce modèle, la matrice donne $\pm i\beta$ : elle ne tranche pas. Un autre calcul montre que les boucles se ferment vraiment. Il suffirait d'un petit terme de plus pour en faire une spirale.
:::

:::point id=P5 type=nombre reponse="-2"
$x' = x(3 - y)$. Que vaut la dérivée par rapport à $y$, au point $(2 ; 3)$ ?
:::

## Le pendule, en bas et en haut {#S7}

:::propriete id=prop-petits titre="Petits angles"
Pour $\theta'' = -\omega^2\sin\theta$ : près du bas, $\theta'' \approx -\omega^2\theta$, et une oscillation dure $\frac{2\pi}{\omega}$. Près du haut, l'écart $u$ suit $u'' \approx \omega^2 u$ : il grandit comme $e^{\omega t}$.
:::

:::demonstration de=prop-petits
La pente du sinus en $0$ vaut $1$ : $\sin\theta \approx \theta$. En haut, $\theta = \pi + u$ et $\sin(\pi + u) = -\sin u \approx -u$ : le signe change. Les valeurs propres sont $\pm i\omega$ en bas, $\pm\omega$ en haut.
:::

:::point id=P6 type=nombre reponse="3"
$\theta'' = -9\sin\theta$. Que vaut $\omega$ ?
:::

## Comme en examen {#S8}

:::exemple titre="La bille et les deux creux"
Une bille roule sans frottement dans un paysage à deux creux : $x'' = x - x^3$. Où peut-elle s'arrêter, et où tient-elle ?

--- solution ---

1. On pose $v = x'$. À l'équilibre, $v = 0$ et $x - x^3 = 0$ : $x = 0$, $1$ ou $-1$.
2. La matrice est $\begin{pmatrix} 0 & 1 \\ 1 - 3x^2 & 0 \end{pmatrix}$.
3. En $0$ : $\lambda^2 = 1$, donc $\pm 1$. Un col : c'est la bosse entre les creux.
4. En $1$ et $-1$ : $\lambda^2 = -2$, donc $\pm i\sqrt{2}$. La matrice seule ne tranche pas. L'énergie, elle, se conserve : la bille oscille au fond du creux.
5. Une petite oscillation y dure $\frac{2\pi}{\sqrt{2}} \approx 4{,}44$.
:::

**Ton tour.** Pense à quelque chose qui tient depuis longtemps : une amitié, un budget, une association. Qu'est-ce qui le ramène à l'équilibre après un choc ? Qu'est-ce qui, augmenté un peu chaque année, pourrait un jour le faire céder ?

## Récapitulatif {#S9}

:::resume
- Équilibre : la vitesse est nulle.
- Le signe donne la flèche.
- Pente négative : il attire. Positive : il repousse.
- Rupture : l'équilibre disparaît.
- À deux dimensions : la matrice des dérivées.
- Loin de l'équilibre, la loupe ment.
:::

:::references
- [mit-18-03] couvre : les systèmes non linéaires, les équilibres et la linéarisation ; en anglais.
:::
