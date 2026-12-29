## Au centre du tambour {#S1}

:::presentation
Séparer les variables dans un cylindre ou dans une boule ne donne plus des sinus, mais d'autres fonctions. Elles reviennent si souvent qu'elles ont un nom. Ce chapitre t'apprend à reconnaître leur équation, à lire leurs valeurs et à utiliser leurs propriétés, sans les redémontrer à chaque fois.
:::

:::objectifs
- Reconnaître l'équation de Legendre et celle de Bessel.
- Calculer avec les premiers polynômes de Legendre.
- Utiliser une table de fonctions de Bessel.
- Calculer une intégrale avec la fonction Gamma.
:::

## Quelle équation, quelle fonction ? {#S2}

:::definition id=def-bessel titre="Équation de Bessel"
$$x^2 y'' + x y' + (x^2 - p^2) \, y = 0.$$
Sa solution finie en 0 se note $J_p$. Elle apparaît quand on sépare les variables autour d'un **axe**, avec la distance $r$ à cet axe.
:::

:::definition id=def-legendre titre="Équation de Legendre"
$$(1 - x^2) \, y'' - 2x \, y' + n(n+1) \, y = 0, \qquad -1 \leq x \leq 1.$$
Ses solutions finies en $-1$ et en 1 n'existent que si $n$ est entier. Ce sont les multiples du polynôme $P_n$, choisi avec $P_n(1) = 1$ :
$$P_0 = 1, \quad P_1 = x, \quad P_2 = \frac{3x^2 - 1}{2}, \quad P_3 = \frac{5x^3 - 3x}{2}.$$
Elle apparaît autour d'un **point**, avec $x = \cos \theta$.
:::

| Forme | Variable | Fonction |
|---|---|---|
| Segment | position $x$ | sinus et cosinus |
| Cylindre, disque | distance à l'axe | Bessel |
| Boule | angle depuis l'axe | Legendre |

:::point id=P1 type=nombre reponse="7"
Quel est l'ordre $p$ de l'équation $x^2 y'' + x y' + (x^2 - 49) y = 0$ ?
:::

## Les polynômes de Legendre {#S3}

:::propriete id=prop-legendre titre="Propriétés de P_n"
- $P_n$ a la parité de $n$, et $n$ zéros entre $-1$ et 1.
- Récurrence : $(n+1) \, P_{n+1}(x) = (2n+1) \, x \, P_n(x) - n \, P_{n-1}(x)$.
- Orthogonalité : $\displaystyle\int_{-1}^{1} P_m(x) \, P_n(x) \, \mathrm{d}x = 0$ si $m \neq n$, et $\dfrac{2}{2n+1}$ si $m = n$.
:::

:::demonstration de=prop-legendre
Montrons l'orthogonalité, les autres points sont admis. L'équation s'écrit $\left((1 - x^2) P_n'\right)' = -n(n+1) P_n$. On multiplie par $P_m$ et on intègre par parties. Le crochet est nul, car $1 - x^2 = 0$ aux deux bouts. Il reste $n(n+1) \displaystyle\int P_n P_m \, \mathrm{d}x = \int (1 - x^2) P_n' P_m' \, \mathrm{d}x$. Le membre de droite ne change pas quand on échange $m$ et $n$. Donc $\left(n(n+1) - m(m+1)\right) \displaystyle\int P_n P_m \, \mathrm{d}x = 0$. Si $m \neq n$, le premier facteur n'est pas nul : l'intégrale l'est.
:::

On peut donc décomposer une fonction sur les $P_n$, comme une série de Fourier. Le coefficient de $P_n$ est $\dfrac{2n+1}{2} \displaystyle\int_{-1}^{1} f(x) \, P_n(x) \, \mathrm{d}x$.

:::point id=P2 type=nombre reponse="9"
$\displaystyle\int_{-1}^{1} P_4(x)^2 \, \mathrm{d}x$ vaut 2 divisé par un nombre. Lequel ?
:::

## Les fonctions de Bessel {#S4}

:::propriete id=prop-bessel titre="La fonction J_0"
$$J_0(x) = \sum_{k=0}^{\infty} \frac{(-1)^k}{(k!)^2} \left(\frac{x}{2}\right)^{2k} = 1 - \frac{x^2}{4} + \frac{x^4}{64} - \dots$$
Sa dérivée est $-J_1$. Loin de 0, $J_0(x) \approx \sqrt{\dfrac{2}{\pi x}} \, \cos\left(x - \dfrac{\pi}{4}\right)$.
:::

Une petite table, arrondie :

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| $J_0(x)$ | 1 | 0,77 | 0,22 | −0,26 | −0,40 | −0,18 | 0,15 |
| $J_1(x)$ | 0 | 0,44 | 0,58 | 0,34 | −0,07 | −0,33 | −0,28 |

Les zéros comptent le plus, car ils se placent sur le bord de l'objet. Pour $J_0$ : 2,405 ; 5,520 ; 8,654. Pour $J_1$ : 3,832 ; 7,016.

:::exemple titre="Les notes d'un tambour"
Un tambour rond de rayon $R$ a son bord fixe. Les ondes sur sa peau vont à la vitesse $c$.

--- solution ---

En séparant les variables, l'onde est $J_p(kr)$, multipliée par une oscillation. Le bord impose $J_p(kR) = 0$. La fréquence est $\dfrac{kc}{2\pi}$, donc proportionnelle aux zéros : 2,405 (ordre 0), 3,832 (ordre 1), et ainsi de suite. Leurs rapports ne sont pas entiers : la note est moins claire que celle d'une corde.
:::

:::point id=P3 type=nombre reponse="9,62"
Un disque de rayon 0,25 m a son bord à 0. Son profil est $J_0(kr)$, avec le premier zéro, 2,405, au bord. Combien vaut $k$ ?
:::

## La fonction Gamma {#S5}

:::definition id=def-gamma titre="Fonction Gamma"
Pour $x > 0$,
$$\Gamma(x) = \int_0^{+\infty} t^{x-1} \, \mathrm{e}^{-t} \, \mathrm{d}t.$$
Pour un entier $n \geq 1$, $\Gamma(n) = (n-1)!$
:::

:::propriete id=prop-gamma titre="Règles de calcul"
- $\Gamma(x+1) = x \, \Gamma(x)$, et $\Gamma\left(\dfrac{1}{2}\right) = \sqrt{\pi}$.
- Pour $a > 0$ et $n$ entier, $\displaystyle\int_0^{+\infty} t^n \, \mathrm{e}^{-at} \, \mathrm{d}t = \frac{n!}{a^{n+1}}$.
:::

:::demonstration de=prop-gamma
On intègre $\Gamma(x+1) = \displaystyle\int_0^{+\infty} t^x \, \mathrm{e}^{-t} \, \mathrm{d}t$ par parties. Le crochet $-t^x \mathrm{e}^{-t}$ est nul en 0 et à l'infini. Il reste $x \displaystyle\int_0^{+\infty} t^{x-1} \, \mathrm{e}^{-t} \, \mathrm{d}t = x \, \Gamma(x)$. Avec $t = u^2$, $\Gamma\left(\dfrac{1}{2}\right) = 2 \displaystyle\int_0^{+\infty} \mathrm{e}^{-u^2} \, \mathrm{d}u = \sqrt{\pi}$ : c'est l'aire sous une cloche de Gauss. Enfin, avec $u = at$, on a $\mathrm{d}t = \dfrac{\mathrm{d}u}{a}$ et $t^n = \dfrac{u^n}{a^n}$, ce qui donne la dernière formule.
:::

:::point id=P4 type=nombre reponse="120"
Combien vaut $\Gamma(6)$ ?
:::

## Comme en examen {#S6}

:::exemple titre="Écrire x² avec des polynômes de Legendre"
Trouve $a$ et $b$ tels que $x^2 = a \, P_2(x) + b \, P_0(x)$.

--- solution ---

$a \, \dfrac{3x^2 - 1}{2} + b = x^2$. Devant $x^2$ : $\dfrac{3a}{2} = 1$, donc $a = \dfrac{2}{3}$. Sans $x$ : $-\dfrac{a}{2} + b = 0$, donc $b = \dfrac{1}{3}$. C'est la moyenne de $x^2$ entre $-1$ et 1.
:::

:::exemple titre="La variance d'une loi normale"
Calcule $V = \dfrac{1}{\sqrt{2\pi}} \displaystyle\int_{-\infty}^{+\infty} x^2 \, \mathrm{e}^{-\frac{x^2}{2}} \, \mathrm{d}x$ avec Gamma.

--- solution ---

La fonction est paire : on double l'intégrale de 0 à l'infini. Avec $t = \dfrac{x^2}{2}$, on obtient $V = \dfrac{2}{\sqrt{2\pi}} \times \sqrt{2} \, \Gamma\left(\dfrac{3}{2}\right) = \dfrac{2}{\sqrt{\pi}} \times \dfrac{\sqrt{\pi}}{2} = 1$.
:::

## Récapitulatif {#S7}

:::resume
- Autour d'un axe : Bessel. Autour d'un point : Legendre.
- $P_n$ : $n$ zéros, et $P_n(1) = 1$.
- $J_0$ : premier zéro en 2,405.
- $\Gamma(n) = (n-1)!$
- $\Gamma(x+1) = x \, \Gamma(x)$.
:::

:::references
- [boas-methods] couvre : les équations de Legendre et de Bessel, et la fonction Gamma ; ouvrage non vérifié en ligne.
- [mit-18-03] couvre : les équations différentielles linéaires du second ordre et les séries de Fourier, point de départ de ce chapitre.
:::
