## La calculette et le trou {#S1}

:::presentation
Certaines suites se serrent de plus en plus, et n'ont pourtant pas de limite : il manque un point à l'espace. Ce chapitre définit les suites de Cauchy et les espaces complets, démontre que l'espace des fonctions continues est complet pour le plus grand écart, et montre comment boucher les trous d'un espace qui en a.
:::

:::objectifs
- Reconnaître une suite de Cauchy, sans connaître sa limite.
- Décider si un espace est complet.
- Démontrer la complétude d'un espace de fonctions.
- Expliquer comment on complète un espace.
:::

## Se rapprocher entre soi {#S2}

:::definition id=def-cauchy titre="Suite de Cauchy"
Une suite $x_n$ d'un espace métrique est **de Cauchy** si, pour tout $\varepsilon > 0$, il existe un rang $N$ tel que $d(x_n,x_m) \le \varepsilon$ dès que $n \ge N$ et $m \ge N$. Les deux rangs $n$ et $m$ sont quelconques, pas forcément voisins.
:::

:::propriete id=prop-cauchy titre="Trois faits"
1. Une suite qui converge est de Cauchy.
2. Une suite de Cauchy est bornée.
3. Une suite de Cauchy qui a une extraite convergente converge, vers la même limite.
:::

:::demonstration de=prop-cauchy
**1.** Si $d(x_n,\ell) \le \varepsilon/2$ à partir du rang $N$, alors $d(x_n,x_m) \le d(x_n,\ell) + d(\ell,x_m) \le \varepsilon$.

**2.** À partir d'un rang $N$, tous les termes sont à distance au plus 1 de $x_N$. Les $N$ premiers sont en nombre fini.

**3.** Soit $\varepsilon > 0$, et $N$ un rang tel que $d(x_n,x_m) \le \varepsilon/2$ au-delà. Il existe dans l'extraite un terme $x_k$, avec $k \ge N$ et $d(x_k,\ell) \le \varepsilon/2$. Pour $n \ge N$ : $d(x_n,\ell) \le d(x_n,x_k) + d(x_k,\ell) \le \varepsilon$.
:::

:::exemple titre="Des pas qui rétrécissent assez vite"
On suppose que $d(x_n,x_{n+1}) \le c\,q^n$, avec $0 \le q < 1$. La suite est-elle de Cauchy ?

--- solution ---

Pour $m > n$, on passe par tous les intermédiaires : $d(x_n,x_m) \le c\,(q^n + q^{n+1} + \ldots) = \frac{c\,q^n}{1 - q}$. Ce nombre ne dépend pas de $m$, et tend vers 0. Oui, elle est de Cauchy.
:::

:::attention
Des pas qui tendent vers 0 ne suffisent pas. $\sqrt{n+1} - \sqrt n$ tend vers 0, et $\sqrt n$ dépasse tout.
:::

:::point id=P1 type=nombre reponse="8" unite="mètres"
Un robot avance de 4 mètres, puis chaque pas vaut la moitié du précédent. Quelle distance parcourt-il au plus, en tout ?
:::

## Un espace sans trou {#S3}

:::definition id=def-complet titre="Espace complet"
Un espace métrique est **complet** si toute suite de Cauchy y converge. Un espace vectoriel normé complet s'appelle un **espace de Banach**.
:::

:::propriete id=prop-r titre="La droite est complète"
$\mathbb{R}$ est complet, et $\mathbb{R}^n$ aussi. Tout compact est complet.
:::

:::demonstration de=prop-r
Une suite de Cauchy de $\mathbb{R}$ est bornée, donc elle a une extraite convergente, par Bolzano-Weierstrass. D'après le fait 3, elle converge. Dans $\mathbb{R}^n$, chaque coordonnée est une suite de Cauchy de $\mathbb{R}$. Dans un compact, l'extraite est fournie par la définition.
:::

:::propriete id=prop-ferme-complet titre="Fermé dans un complet"
Soit $E$ un espace complet, et $F$ une partie de $E$. $F$ est complète si et seulement si $F$ est fermée dans $E$.
:::

:::demonstration de=prop-ferme-complet
**Si $F$ est fermée.** Une suite de Cauchy de $F$ converge dans $E$, et sa limite est dans $F$.

**Si $F$ est complète.** Soit $x_n$ une suite de $F$ qui tend vers $x$ dans $E$. Elle est de Cauchy, donc elle converge dans $F$. La limite est unique : $x$ est dans $F$.
:::

:::exemple titre="Les fractions ont des trous"
Montrer que $\mathbb{Q}$ n'est pas complet.

--- solution ---

La méthode de Héron, $x_{n+1} = \frac12\left(x_n + \frac{2}{x_n}\right)$ avec $x_1 = 1$, ne donne que des fractions. Dans $\mathbb{R}$, cette suite tend vers $\sqrt2$ : elle est donc de Cauchy. Si elle avait une limite dans $\mathbb{Q}$, ce serait aussi $\sqrt2$, qui n'est pas une fraction. Elle n'en a pas.
:::

:::point id=P2 type=nombre reponse="3"
Dans l'espace $]0 ; 3[$, la suite $3 - \frac{1}{n}$ est de Cauchy, et ne converge pas. Quel nombre manque à cet espace, au bout de cette suite ?
:::

## L'espace des fonctions continues {#S4}

:::propriete id=prop-c01 titre="Un espace de Banach de fonctions"
L'espace des fonctions continues sur $[0 ; 1]$, avec la distance $d(f,g) = \max |f(x) - g(x)|$, est complet.
:::

:::demonstration de=prop-c01
Soit $f_n$ une suite de Cauchy.

**Le candidat.** Pour chaque $x$ : $|f_n(x) - f_m(x)| \le d(f_n,f_m)$. Les nombres $f_n(x)$ forment une suite de Cauchy de $\mathbb{R}$, donc ils tendent vers un nombre $f(x)$.

**La convergence.** Soit $\varepsilon > 0$, et $N$ tel que $d(f_n,f_m) \le \varepsilon$ pour $n, m \ge N$. Pour tout $x$, $|f_n(x) - f_m(x)| \le \varepsilon$. On fixe $n$ et l'on fait tendre $m$ vers l'infini : $|f_n(x) - f(x)| \le \varepsilon$. Le rang $N$ ne dépend pas de $x$ : la convergence est uniforme.

**L'appartenance.** Une limite uniforme de fonctions continues est continue. Donc $f$ est dans l'espace, et $d(f_n,f) \le \varepsilon$ pour $n \ge N$.
:::

:::exemple titre="Avec l'aire, tout change"
On prend maintenant pour distance l'aire $\int_0^1 |f(x) - g(x)|\,dx$. Soit $g_n$ la fonction qui vaut 0 jusqu'à $\frac12$, monte avec une pente $n$, puis reste à 1. Que se passe-t-il ?

--- solution ---

L'aire entre $g_n$ et le saut vaut $\frac{1}{2n}$. Donc l'aire entre $g_n$ et $g_m$ est au plus $\frac{1}{2n} + \frac{1}{2m}$ : la suite est de Cauchy. Si elle tendait vers une fonction continue $g$, alors $g$ vaudrait 0 avant $\frac12$ et 1 après, ce qui est impossible sans saut. L'espace n'est pas complet pour cette distance.
:::

:::point id=P3 type=nombre reponse="0.2"
$f(x) = x/4$ et $g(x) = x/20$ sur $[0 ; 1]$. Quelle est leur distance, pour le plus grand écart ?
:::

## Boucher tous les trous {#S5}

:::definition id=def-complete titre="Complété"
Un **complété** de $E$ est un espace complet qui contient $E$, avec les mêmes distances, et où $E$ est dense.
:::

:::propriete id=prop-complete titre="Il existe toujours"
Tout espace métrique a un complété, et un seul à une correspondance près qui conserve les distances.
:::

**L'idée de la construction.** On prend toutes les suites de Cauchy de $E$. Si $x_n$ et $y_n$ en sont deux, $|d(x_n,y_n) - d(x_m,y_m)| \le d(x_n,x_m) + d(y_n,y_m)$ : les distances $d(x_n,y_n)$ forment une suite de Cauchy de nombres, et ont une limite. On décide que c'est la distance entre les deux suites, et que deux suites à distance nulle représentent le même point. On admet que l'espace obtenu est complet.

Avec $\mathbb{Q}$, on obtient $\mathbb{R}$. Avec les fonctions continues et l'aire, on obtient l'espace des fonctions intégrables de Lebesgue.

:::propriete id=prop-series titre="Séries dans un espace de Banach"
Dans un espace de Banach, si la somme des $\lVert u_k\rVert$ est finie, alors la série des $u_k$ converge.
:::

:::demonstration de=prop-series
On note $s_n = u_0 + \ldots + u_n$. Pour $m > n$ : $\lVert s_m - s_n\rVert \le \lVert u_{n+1}\rVert + \ldots + \lVert u_m\rVert$. Ce nombre est au plus le reste d'une série convergente de nombres positifs, qui tend vers 0. Les $s_n$ forment une suite de Cauchy dans un espace complet : elles convergent.
:::

:::attention
Il faut un espace complet. Dans $\mathbb{Q}$, la somme des $\frac{1}{k!}$ ne contient que des termes positifs et ne dépasse pas 3. Elle n'y a pourtant pas de limite : dans $\mathbb{R}$, c'est $e$.
:::

:::point id=P4 type=nombre reponse="4"
$x_n = 6 + \frac{1}{n}$ et $y_n = 2 - \frac{2}{n}$. Vers quoi tend la distance entre $x_n$ et $y_n$ ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« 0,999… et 1 »"
On te dit : « Mon petit frère dit que 0,999… est plus petit que 1. Que lui répondez-vous ? »

--- solution ---

« Je lui demande ce que veut dire l'écriture 0,999… C'est la limite de 0,9 ; 0,99 ; 0,999. L'écart avec 1 vaut 0,1 puis 0,01 puis 0,001 : il passe sous n'importe quel nombre positif. La limite est donc 1. Les deux écritures désignent le même point, comme 1/2 et 2/4. Ce qui le gêne, c'est que chaque nombre de la liste est plus petit que 1. C'est vrai, et la limite n'est pas dans la liste. »
:::

## Récapitulatif {#S7}

:::resume
- Cauchy : tous les termes finissent proches entre eux.
- Complet : ces suites ont toujours une limite.
- Fermé dans un complet : complet.
- Fonctions continues : complet pour le plus grand écart, pas pour l'aire.
- Tout espace se complète.
:::

:::references
- [mit-18-100b] couvre : les suites de Cauchy, séances 6 et 7, et la convergence uniforme, séance 20.
- [mit-18-102] couvre : les espaces de Banach, séances 1 et 2.
:::
