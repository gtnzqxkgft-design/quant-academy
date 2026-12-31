## La mouche sur le banc {#S1}

:::presentation
Une infinité de points dans un segment ne peut pas s'éparpiller : elle s'accumule quelque part. Ce chapitre démontre cette idée, en fait une définition, et l'utilise pour garantir l'existence d'un maximum. Il montre enfin pourquoi elle cesse d'être vraie dans les espaces de fonctions, et ce que l'on met à la place.
:::

:::objectifs
- Extraire une suite qui converge.
- Reconnaître un compact de la droite ou du plan.
- Démontrer qu'une fonction continue atteint son maximum.
- Montrer qu'en dimension infinie, fermé et borné ne suffit plus.
:::

## Il revient toujours quelque part {#S2}

:::definition id=def-extraite titre="Suite extraite"
Une **suite extraite** de $x_n$ s'obtient en ne gardant que certains rangs $n_1 < n_2 < n_3 < \ldots$, dans l'ordre. Si $x_n$ tend vers $\ell$, toutes ses extraites tendent vers $\ell$.
:::

:::propriete id=prop-bw titre="Bolzano-Weierstrass"
Toute suite bornée de nombres réels a une extraite qui converge.
:::

:::demonstration de=prop-bw
La suite est dans un segment $[a_0 ; b_0]$. On le coupe en deux. L'une des moitiés contient $x_n$ pour une infinité de rangs $n$, sinon il n'y aurait qu'un nombre fini de rangs en tout. On la garde, on l'appelle $[a_1 ; b_1]$, et l'on recommence.

On obtient des segments emboîtés, de longueur $(b_0 - a_0)/2^k$. Les $a_k$ montent et sont bornés, les $b_k$ descendent et sont bornés, et leur écart tend vers 0 : ils ont la même limite $\ell$.

On choisit $n_1$ tel que $x_{n_1}$ soit dans $[a_1 ; b_1]$, puis $n_2 > n_1$ tel que $x_{n_2}$ soit dans $[a_2 ; b_2]$, et ainsi de suite. C'est possible, car il reste chaque fois une infinité de rangs. Comme $a_k \le x_{n_k} \le b_k$, l'extraite tend vers $\ell$.
:::

Dans le plan, on extrait d'abord pour que les premières coordonnées convergent, puis encore pour les secondes. Le même argument marche avec un nombre **fini** quelconque de coordonnées.

:::point id=P1 type=nombre reponse="0.5"
Un segment a une longueur de 16. On le coupe en deux cinq fois, en gardant une moitié à chaque fois. Quelle longueur reste-t-il ?
:::

## Fermé, borné, et pourquoi {#S3}

:::definition id=def-compact titre="Compact"
Une partie $K$ d'un espace métrique est **compacte** si toute suite de points de $K$ a une extraite qui converge vers un point **de** $K$.
:::

:::propriete id=prop-ferme-borne titre="Fermé et borné"
Dans tout espace métrique, un compact est fermé et borné. Dans $\mathbb{R}^n$, l'inverse est vrai : une partie fermée et bornée est compacte.
:::

:::demonstration de=prop-ferme-borne
**Fermé.** Si $x_n$ est une suite de $K$ qui tend vers $x$, une extraite converge vers un point de $K$. Elle tend aussi vers $x$, donc $x$ est dans $K$.

**Borné.** Sinon, on fixe $a$ et l'on choisit $x_n$ dans $K$ avec $d(a,x_n) > n$. Une extraite convergente serait bornée, ce qui est impossible.

**L'inverse dans $\mathbb{R}^n$.** Une suite d'une partie bornée a une extraite qui converge, par Bolzano-Weierstrass sur chaque coordonnée. La partie est fermée, donc la limite y est.
:::

:::propriete id=prop-heine-borel titre="Heine-Borel sur la droite"
Si des intervalles ouverts recouvrent $[a ; b]$, un nombre fini d'entre eux suffit à le recouvrir.
:::

:::demonstration de=prop-heine-borel
Supposons que non. On coupe le segment en deux. L'une des moitiés ne peut pas être recouverte par un nombre fini de ces intervalles, sinon le segment entier le serait. On la garde, et l'on recommence. On obtient des segments emboîtés, dont aucun n'est recouvert par un nombre fini d'intervalles, et qui enferment un point $x$.

Or $x$ est dans l'un des intervalles ouverts, qui contient donc une boule de centre $x$ et de rayon $s > 0$. Dès que la longueur d'un segment emboîté est plus petite que $s$, il est contenu dans cette boule, donc recouvert par **un seul** intervalle. C'est une contradiction.
:::

Dans tout espace métrique, on peut prendre cette phrase comme définition : une partie est compacte si et seulement si, de tout recouvrement par des ouverts, on peut garder un nombre fini d'ouverts qui recouvrent encore. On l'admet ici.

:::attention
Compact ne veut pas dire petit. $]0 ; 0{,}001[$ est minuscule et laisse fuir une suite. $[0 ; 10^{9}]$ est immense et n'en laisse fuir aucune.
:::

:::point id=P2 type=nombre reponse="5"
Combien d'intervalles ouverts de longueur 2 faut-il, au moins, pour recouvrir $[0 ; 8]$ ?
:::

## Le maximum existe {#S4}

:::propriete id=prop-bornes titre="Théorème des bornes"
Soit $f$ une fonction continue sur un compact $K$ non vide. L'image $f(K)$ est compacte. Si $f$ est à valeurs réelles, elle atteint un maximum et un minimum.
:::

:::demonstration de=prop-bornes
**L'image est compacte.** Soit $y_n = f(x_n)$ une suite de $f(K)$. Une extraite de $x_n$ tend vers $x$ dans $K$. Par continuité, l'extraite correspondante de $y_n$ tend vers $f(x)$, qui est dans $f(K)$.

**Le maximum.** Soit $M$ la borne supérieure de $f(K)$, et $x_n$ des points de $K$ tels que $f(x_n)$ tende vers $M$. Une extraite tend vers un point $x$ de $K$, et la continuité donne $f(x) = M$. En particulier, $M$ est un nombre, pas l'infini. Pour le minimum, on prend $-f$.
:::

:::propriete id=prop-heine titre="Théorème de Heine"
Une fonction continue sur un compact y est **uniformément continue** : pour chaque $\varepsilon > 0$, un même $\delta > 0$ convient à tous les points.
:::

:::demonstration de=prop-heine
Sinon, il existe $\varepsilon > 0$ et, pour chaque $n$, deux points $x_n$ et $y_n$ avec $d(x_n,y_n) < 1/n$ et $d(f(x_n),f(y_n)) \ge \varepsilon$. Une extraite de $x_n$ tend vers un point $x$, et la même extraite de $y_n$ aussi. Par continuité, $f(x_n)$ et $f(y_n)$ tendent toutes les deux vers $f(x)$ le long de cette extraite : leur écart tend vers 0, ce qui est impossible.
:::

:::exemple titre="Toutes les normes se valent, enfin la preuve"
Montrer que toute norme $N$ sur $\mathbb{R}^n$ est équivalente à la norme du taxi.

--- solution ---

Soit $C$ le plus grand des $N(e_i)$, où les $e_i$ sont les vecteurs de base. Alors $N(x) \le \sum |x_i|\,N(e_i) \le C\,\lVert x\rVert_1$. Donc $|N(x) - N(y)| \le N(x - y) \le C\,\lVert x - y\rVert_1$ : $N$ est continue. L'ensemble des $x$ tels que $\lVert x\rVert_1 = 1$ est fermé et borné, donc compact. $N$ y atteint un minimum $c$, qui n'est pas nul, car $x \ne 0$. En divisant un vecteur quelconque par sa norme, on obtient $c\,\lVert x\rVert_1 \le N(x)$.
:::

:::point id=P3 type=nombre reponse="6"
Quel est le maximum de $f(x) = 7 - (x - 4)^2$ sur le segment $[0 ; 3]$ ?
:::

## Quand il y a trop de place {#S5}

:::propriete id=prop-riesz titre="Théorème de Riesz"
Dans un espace vectoriel normé, la boule unité fermée est compacte si et seulement si l'espace est de dimension finie.
:::

On démontre ici un cas parlant. Dans l'espace des suites de carré sommable, avec la norme de l'oiseau, les vecteurs $e_1, e_2, e_3, \ldots$ sont dans la boule unité, et $\lVert e_i - e_j\rVert = \sqrt{2}$ dès que $i \ne j$. Aucune extraite ne converge, car deux termes proches d'une même limite seraient proches entre eux. Le cas général est admis.

:::exemple titre="Des fonctions qui se redressent"
$f_n(x) = x^n$ sur $[0 ; 1]$, avec le plus grand écart comme distance. Une extraite peut-elle converger ?

--- solution ---

Si une extraite convergeait vers $f$, alors $f$ serait continue, car une limite uniforme de fonctions continues l'est. Mais $f(x) = 0$ pour $x < 1$ et $f(1) = 1$ : $f$ a un saut. C'est impossible. La boule unité de cet espace n'est pas compacte.
:::

:::propriete id=prop-ascoli titre="Un cas du théorème d'Ascoli"
Soit $f_n$ une suite de fonctions dérivables sur $[0 ; 1]$, avec $|f_n(x)| \le A$ et $|f_n'(x)| \le B$ pour tous $n$ et $x$. Alors une extraite converge uniformément.
:::

:::demonstration de=prop-ascoli
**Extraire sur les fractions.** On range les fractions de $[0 ; 1]$ dans une liste $q_1, q_2, \ldots$ On extrait pour que $f_n(q_1)$ converge, puis encore pour que $f_n(q_2)$ converge, et ainsi de suite. On garde le premier terme de la première extraite, le deuxième de la deuxième, et ainsi de suite : cette suite « diagonale » converge en toutes les fractions.

**Passer partout.** Soit $\varepsilon > 0$. On choisit un nombre fini de fractions, telles que tout $x$ soit à moins de $\varepsilon/B$ de l'une d'elles. À partir d'un certain rang, deux termes $f_n$ et $f_m$ de la suite diagonale diffèrent de moins de $\varepsilon$ en chacune de ces fractions. Pour $x$ quelconque, et $q$ la fraction voisine :
$|f_n(x) - f_m(x)| \le |f_n(x) - f_n(q)| + |f_n(q) - f_m(q)| + |f_m(q) - f_m(x)| \le 3\varepsilon$.

L'écart entre $f_n$ et $f_m$ devient donc aussi petit que l'on veut, partout à la fois. Le chapitre 4 montre que cela suffit pour converger.
:::

:::point id=P4 type=nombre reponse="1024"
Un cube de dimension 10 a un côté de 2. Combien de cubes de côté 1 faut-il pour le remplir ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Le point le plus proche »"
On te dit : « $F$ est une partie fermée non vide du plan, et $a$ un point. Montrez que $F$ contient un point le plus proche de $a$. »

--- solution ---

« $F$ n'est pas forcément bornée, donc je me ramène à un compact. Je prends un point $b$ de $F$, et je garde seulement les points de $F$ à distance au plus $d(a,b)$ de $a$. Cette partie est fermée et bornée dans le plan, donc compacte, et elle contient $b$. La distance à $a$ est continue : elle y atteint un minimum. Tous les autres points de $F$ sont plus loin que $b$, donc ce minimum vaut pour $F$ tout entière. »
:::

## Récapitulatif {#S7}

:::resume
- Toute suite bornée de réels a une extraite qui converge.
- Compact : aucune suite ne s'enfuit.
- Dans $\mathbb{R}^n$ : fermé et borné.
- Continue sur un compact : maximum atteint.
- En dimension infinie, il faut une condition de plus.
:::

:::references
- [mit-18-100b] couvre : recouvrements et compacité, séances 13 et 14.
- [mit-18-901] couvre : les espaces compacts, séances 11 à 14.
:::
