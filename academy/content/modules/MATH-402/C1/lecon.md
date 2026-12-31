## Deux courbes et un zéro {#S1}

:::presentation
Une flèche a une longueur, et deux flèches font un angle. Ce chapitre donne une longueur et des angles aux fonctions. Il explique ensuite pourquoi il faut un espace sans trou, et lui donne son nom : espace de Hilbert. Les cinq chapitres suivants s'y déroulent.
:::

:::objectifs
- Calculer un produit scalaire, une norme et un angle entre deux fonctions.
- Utiliser Cauchy-Schwarz, Pythagore et l'identité du parallélogramme.
- Relier corrélation, risque et géométrie.
- Dire ce que la complétude garantit, et citer un espace qui ne l'a pas.
:::

## Multiplier, puis additionner {#S2}

:::definition id=def-produit-scalaire titre="Produit scalaire"
Un **produit scalaire** associe à deux éléments $f$ et $g$ un nombre $\langle f, g\rangle$, avec trois règles : il est **symétrique**, il est **linéaire** en chaque élément, et $\langle f, f\rangle > 0$ dès que $f$ n'est pas nul. Sur les fonctions de carré intégrable, on prend $\langle f, g\rangle = \int f g$. On se limite ici aux nombres réels.
:::

:::exemple titre="Un même calcul, trois habits"
Écrire le produit scalaire pour deux flèches, deux fonctions et deux variables aléatoires.

--- solution ---

Pour deux flèches du plan : $x_1 y_1 + x_2 y_2$. Pour deux fonctions sur $[0 ; 1]$ : $\int_0^1 f(x) g(x)\, dx$. Pour deux variables aléatoires : $E(XY)$. Dans les trois cas, on multiplie ce qui se correspond, puis on additionne, avec les poids voulus.
:::

:::attention
Dans $L^2$, deux fonctions égales presque partout sont **une seule** fonction. Sans cette convention, une fonction nulle partout sauf en un point aurait une longueur nulle sans être nulle, et la troisième règle tomberait.
:::

:::point id=P1 type=nombre reponse="0.25"
Sur $[0 ; 1]$, combien vaut $\langle x, x^2\rangle$ ?
:::

## Longueurs et angles {#S3}

:::definition id=def-norme titre="Norme, distance, angle"
La **norme** de $f$ est $\lVert f\rVert = \sqrt{\langle f, f\rangle}$, et la **distance** entre $f$ et $g$ est $\lVert f - g\rVert$. L'**angle** $\theta$ entre deux éléments non nuls vérifie $\cos\theta = \frac{\langle f, g\rangle}{\lVert f\rVert\, \lVert g\rVert}$. On dit que $f$ et $g$ sont **orthogonaux** quand $\langle f, g\rangle = 0$.
:::

:::propriete id=prop-cauchy-schwarz titre="Inégalité de Cauchy-Schwarz"
Pour tous $f$ et $g$ : $|\langle f, g\rangle| \leq \lVert f\rVert\, \lVert g\rVert$. Il y a égalité seulement si l'un des deux est un multiple de l'autre.
:::

:::demonstration de=prop-cauchy-schwarz
Si $g$ est nul, tout vaut zéro. Sinon, regardons le nombre $N(t) = \lVert f - t g\rVert^2$, qui n'est négatif pour aucun $t$. On développe : $N(t) = \lVert f\rVert^2 - 2t\langle f, g\rangle + t^2\lVert g\rVert^2$. Choisissons $t = \frac{\langle f, g\rangle}{\lVert g\rVert^2}$, la valeur qui rend $N$ le plus petit possible. On trouve $N = \lVert f\rVert^2 - \frac{\langle f, g\rangle^2}{\lVert g\rVert^2}$. Ce nombre est positif ou nul, d'où l'inégalité. S'il est nul, $f = t g$.
:::

:::propriete id=prop-triangle titre="Inégalité triangulaire"
Pour tous $f$ et $g$ : $\lVert f + g\rVert \leq \lVert f\rVert + \lVert g\rVert$.
:::

:::demonstration de=prop-triangle
$\lVert f + g\rVert^2 = \lVert f\rVert^2 + 2\langle f, g\rangle + \lVert g\rVert^2$. Par Cauchy-Schwarz, le terme du milieu vaut au plus $2\lVert f\rVert\, \lVert g\rVert$. Le total est donc au plus $(\lVert f\rVert + \lVert g\rVert)^2$.
:::

:::python
```python
def scalaire(F, G):
    n = len(F)
    s = 0
    for i in range(n):
        s += F[i] * G[i]
    return s / n

n = 1000
X = [(i + 0.5) / n for i in range(n)]
U = [1] * n
c = scalaire(U, X)
c = c / scalaire(X, X) ** 0.5
print(round(c, 3))
```
```sortie
0.866
```
:::

:::point id=P2 type=nombre reponse="10"
Une fonction vaut 5 partout, sur un intervalle de longueur 4. Quelle est sa norme ?
:::

## Pythagore, sans dessin {#S4}

:::propriete id=prop-pythagore titre="Pythagore"
Si $\langle f, g\rangle = 0$, alors $\lVert f + g\rVert^2 = \lVert f\rVert^2 + \lVert g\rVert^2$.
:::

:::demonstration de=prop-pythagore
On développe $\langle f + g, f + g\rangle$. Il vient $\lVert f\rVert^2 + 2\langle f, g\rangle + \lVert g\rVert^2$, et le terme du milieu est nul. La même preuve marche pour une somme de $n$ éléments orthogonaux deux à deux.
:::

:::propriete id=prop-parallelogramme titre="Identité du parallélogramme"
Pour tous $f$ et $g$ : $\lVert f + g\rVert^2 + \lVert f - g\rVert^2 = 2\lVert f\rVert^2 + 2\lVert g\rVert^2$.
:::

:::demonstration de=prop-parallelogramme
On développe les deux carrés. Les termes $2\langle f, g\rangle$ et $-2\langle f, g\rangle$ se détruisent, et le reste apparaît deux fois.
:::

:::attention
Une norme qui ne vérifie pas cette identité ne vient d'aucun produit scalaire. C'est le cas de la plus grande valeur : pour $f = 1$ et $g = x$ sur $[0 ; 1]$, on trouve $4 + 1$ à gauche et $2 + 2$ à droite. Inversement, une norme qui la vérifie vient toujours d'un produit scalaire. Ce second résultat, dû à Jordan et von Neumann, est admis ici.
:::

:::point id=P3 type=nombre reponse="5"
$f$ et $g$ sont orthogonales, de normes 3 et 4. Combien vaut $\lVert f + g\rVert$ ?
:::

## Un espace sans trou {#S5}

:::definition id=def-hilbert titre="Espace de Hilbert"
Un **espace de Hilbert** est un espace muni d'un produit scalaire, et **complet** pour la distance qui en vient : toute suite de Cauchy y a une limite.
:::

:::exemple titre="Trois espaces de Hilbert, un intrus"
Lesquels sont complets : le plan, $L^2([0 ; 1])$, les suites de carré sommable, les fonctions continues sur $[0 ; 1]$ avec $\int fg$ ?

--- solution ---

Les trois premiers le sont. Pour $L^2$, c'est le théorème de Riesz-Fischer, vu dans le module sur l'intégrale de Lebesgue. Les fonctions continues ne le sont pas. Une rampe de largeur $h$ est à une distance $\sqrt{\frac{h}{3}}$ d'une marche. Quand $h$ tend vers 0, ces rampes forment une suite de Cauchy, et leur limite est la marche, qui n'est égale presque partout à aucune fonction continue.
:::

:::propriete id=prop-suites titre="Les suites de carré sommable"
L'espace $\ell^2$ des suites $(u_n)$ telles que $\sum u_n^2$ est finie, avec $\langle u, v\rangle = \sum u_n v_n$, est un espace de Hilbert.
:::

:::demonstration de=prop-suites
La somme $\sum u_n v_n$ a un sens, car $|u_n v_n| \leq \frac{1}{2}(u_n^2 + v_n^2)$. Soit une suite de Cauchy d'éléments de $\ell^2$. Pour chaque place $n$, les $n$-ièmes coordonnées forment une suite de Cauchy de nombres : elle a une limite, que l'on note $w_n$. Dès que deux éléments de la suite sont à distance au plus $\varepsilon$, la somme des carrés de leurs écarts sur les $N$ premières places est au plus $\varepsilon^2$. On fait tendre le second vers sa limite, à $N$ fixé, puis $N$ vers l'infini. L'écart avec $w$ est donc au plus $\varepsilon$. Ainsi $w$ est dans $\ell^2$, et la suite converge vers $w$.
:::

:::attention
Une convergence dépend de la distance choisie. Les rampes tendent vers la marche dans $L^2$. Leur plus grand écart avec elle reste pourtant égal à 1.
:::

:::point id=P4 type=nombre reponse="2"
Combien vaut la somme $1 + 0{,}5 + 0{,}25 + 0{,}125 + \dots$ ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Qu'est-ce qu'un espace de Hilbert ? »"
On te demande une réponse en une minute, avec une image et un exemple.

--- solution ---

« C'est un espace où l'on peut faire de la géométrie, même en dimension infinie. Il a un produit scalaire, donc des longueurs et des angles. Et il est complet, donc sans trou : une suite d'approximations de plus en plus serrées a toujours une limite. L'exemple de base est $L^2$, les fonctions dont le carré a une intégrale finie. La constante 1 et $x$ y font un angle de 30 degrés sur $[0 ; 1]$. On y travaille parce que les projections y existent toujours, et c'est l'objet du chapitre suivant. »
:::

## Récapitulatif {#S7}

:::resume
- $\langle f, g\rangle = \int fg$ : un nombre.
- $\lVert f\rVert = \sqrt{\langle f, f\rangle}$ : une énergie, sous une racine.
- Corrélation : un cosinus.
- Orthogonal : les carrés s'additionnent.
- Hilbert : produit scalaire, et complet.
- Les fonctions continues ont des trous, $L^2$ n'en a pas.
:::

:::references
- [mit-18-102-notes] couvre : les espaces préhilbertiens et l'inégalité de Cauchy-Schwarz (séance 13), les espaces de Hilbert (séance 14).
- [mit-18-102] couvre : la page du cours d'analyse fonctionnelle, avec les vidéos des séances.
- [mit-18-103] couvre : pourquoi l'étude des séries de Fourier demande l'intégrale de Lebesgue, dans le plan du cours.
:::
