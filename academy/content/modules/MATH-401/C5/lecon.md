## Quelle erreur préfères-tu ? {#S1}

:::presentation
Quand on sait intégrer, on peut mesurer la taille d'une fonction. Ce chapitre construit les espaces $L^p$, démontre les deux inégalités qui les font tenir, et montre qu'ils sont complets. Au passage, il explique pourquoi une corrélation reste entre −1 et 1, et pourquoi une erreur au carré conduit à la moyenne.
:::

:::objectifs
- Calculer les normes 1, 2 et infinie d'une fonction étagée.
- Énoncer et démontrer Cauchy-Schwarz et Hölder.
- Dire si $x^{-a}$ appartient à $L^p$, près de 0 et à l'infini.
- Distinguer convergence en norme et convergence en chaque point.
:::

## Trois façons de mesurer {#S2}

:::definition id=def-normes titre="Normes et espaces L p"
Pour $p \ge 1$, la **norme $p$** de $f$ est $\lVert f \rVert_p = \left(\int |f|^p\right)^{1/p}$. La **norme infinie** est le plus petit nombre que $|f|$ ne dépasse presque nulle part. L'espace $L^p$ réunit les fonctions mesurables dont la norme $p$ est finie. Deux fonctions égales presque partout y sont **le même élément**.
:::

:::exemple titre="Sept et un"
Sur $[0 ; 1]$, $f$ vaut 7 sur une moitié et 1 sur l'autre. Quelles sont ses trois normes ?

--- solution ---

Norme 1 : $3{,}5 + 0{,}5 = 4$. Norme 2 : $\sqrt{24{,}5 + 0{,}5} = 5$. Norme infinie : 7.
:::

:::attention
Une norme doit doubler quand la fonction double. C'est le rôle de la puissance $\frac{1}{p}$ à la fin. L'intégrale de $f^2$, sans racine, n'est pas une norme.
:::

:::point id=P1 type=nombre reponse="1.5"
Une fonction vaut 3 sur une longueur de 0,25, et 0 ailleurs. Quelle est sa norme 2 ?
:::

## Un produit sous contrôle {#S3}

:::propriete id=prop-cs titre="Inégalité de Hölder"
Si $\frac{1}{p} + \frac{1}{q} = 1$, avec $p$ et $q$ strictement supérieurs à 1, alors $\int |f g| \le \lVert f \rVert_p\, \lVert g \rVert_q$. Le cas $p = q = 2$ est l'inégalité de **Cauchy-Schwarz**.
:::

:::demonstration de=prop-cs
Si l'une des normes est nulle, la fonction est nulle presque partout et les deux côtés valent 0. Sinon, on divise $f$ et $g$ par leurs normes : on peut supposer $\lVert f \rVert_p = \lVert g \rVert_q = 1$. Pour deux nombres positifs $a$ et $b$, on a $a b \le \frac{a^p}{p} + \frac{b^q}{q}$ : c'est la convexité de l'exponentielle, appliquée à $a = e^{s/p}$ et $b = e^{t/q}$. On prend $a = |f(x)|$ et $b = |g(x)|$, puis on intègre : $\int |f g| \le \frac{1}{p} + \frac{1}{q} = 1$.
:::

:::exemple titre="Une corrélation est entre −1 et 1"
Pourquoi ?

--- solution ---

On note $X$ et $Y$ les deux variables, une fois leurs moyennes retirées. La covariance est $E(XY)$, et sa valeur absolue est au plus $\lVert X \rVert_2\, \lVert Y \rVert_2$, le produit des écarts types. En divisant, on obtient un nombre entre −1 et 1.
:::

:::point id=P2 type=nombre reponse="3"
Quel est l'exposant conjugué de $p = 1{,}5$ ?
:::

## Qui entre dans l'espace ? {#S4}

:::propriete id=prop-puissances titre="Les puissances de x"
Sur $]0 ; 1]$, $x^{-a}$ est dans $L^p$ si et seulement si $a p < 1$. Sur $[1 ; +\infty[$, si et seulement si $a p > 1$.
:::

:::demonstration de=prop-puissances
Posons $b = a p$. Une primitive de $x^{-b}$ est $\frac{x^{1 - b}}{1 - b}$ si $b \ne 1$, et $\ln x$ si $b = 1$. Près de 0, elle reste bornée exactement quand $1 - b > 0$. À l'infini, exactement quand $1 - b < 0$. Le logarithme n'est borné dans aucun des deux cas. On passe à la limite par convergence monotone.
:::

:::propriete id=prop-minkowski titre="Inégalité de Minkowski"
Pour $p \ge 1$, $\lVert f + g \rVert_p \le \lVert f \rVert_p + \lVert g \rVert_p$.
:::

:::demonstration de=prop-minkowski
On l'écrit pour $p = 2$. En développant, $\lVert f + g \rVert_2^2 = \lVert f \rVert_2^2 + 2 \int f g + \lVert g \rVert_2^2$. Par Cauchy-Schwarz, c'est au plus $\lVert f \rVert_2^2 + 2 \lVert f \rVert_2 \lVert g \rVert_2 + \lVert g \rVert_2^2$, le carré de la somme des normes. On prend la racine. Le cas général se démontre avec Hölder.
:::

:::attention
Si la longueur totale est finie, $L^2$ est contenu dans $L^1$ : on applique Cauchy-Schwarz à $|f|$ et à la constante 1. Sur une longueur infinie, c'est faux : $\frac{1}{x}$ sur $[1 ; +\infty[$ est dans $L^2$ et pas dans $L^1$.
:::

:::point id=P3 type=nombre reponse="2.5"
Que vaut l'intégrale de $x^{-0{,}6}$ entre 0 et 1 ?
:::

## Un espace sans trou {#S5}

:::propriete id=prop-riesz-fischer titre="Théorème de Riesz-Fischer"
Pour $p \ge 1$, l'espace $L^p$ est **complet** : toute suite de Cauchy y converge. De plus, toute suite qui converge en norme $p$ possède une suite extraite qui converge presque partout.
:::

:::demonstration de=prop-riesz-fischer
On l'écrit pour $p = 1$. D'une suite de Cauchy, on extrait des fonctions $h_1, h_2, \dots$ telles que $\lVert h_{k+1} - h_k \rVert_1 \le \frac{1}{2^k}$. La somme des $|h_{k+1} - h_k|$ est positive : par convergence monotone, son intégrale est au plus 1. Elle est donc finie presque partout, et la suite $h_k(x)$ converge pour presque tout $x$, vers $h(x)$. Le couvercle $|h_1| + \sum |h_{k+1} - h_k|$ permet d'appliquer la convergence dominée : $h_k$ tend vers $h$ en norme. Une suite de Cauchy dont une partie converge converge tout entière.
:::

:::exemple titre="La fenêtre qui balaie"
Une fenêtre de hauteur 1 parcourt $[0 ; 1]$, en 1 position, puis 2, puis 4, puis 8. Converge-t-elle ?

--- solution ---

Sa norme 1 est sa largeur : 1, puis $\frac{1}{2}$ deux fois, puis $\frac{1}{4}$ quatre fois. Elle tend vers 0. Mais chaque point est touché une fois par passage, donc une infinité de fois : la suite ne converge en aucun point. La première position de chaque passage forme une suite extraite qui tend vers 0 pour tout $x > 0$.
:::

:::python
```python
def norme(L, p):
    s = 0
    for x in L:
        s += abs(x) ** p
    m = s / len(L)
    return round(m ** (1 / p), 3)

for p in (1, 2, 10, 100):
    print(p, norme([1, 2, 9], p))
```
```sortie
1 4.0
2 5.354
10 8.064
100 8.902
```
:::

:::point id=P4 type=nombre reponse="0.04"
La distance entre $f_n$ et $f$ vaut 0,2 en norme 2. Sur quelle longueur, au plus, l'écart atteint-il 1 ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Quelle fonction de coût choisiriez-vous ? »"
On te demande : « Vous prévoyez un délai de livraison. Erreur absolue, ou erreur au carré ? »

--- solution ---

« Cela dépend de ce que l'on fera du nombre. L'erreur au carré donne la moyenne : c'est utile pour un budget, car les moyennes s'additionnent. L'erreur absolue donne la médiane : une livraison sur deux arrivera avant, et un seul très gros retard ne la déplace pas. Pour une promesse au client, je ne prendrais ni l'une ni l'autre, mais une erreur qui punit davantage le retard que l'avance. »
:::

## Récapitulatif {#S7}

:::resume
- Norme 1 : le total. Norme 2 : la taille typique. Norme infinie : le pire.
- Hölder : les inverses des exposants font 1.
- Près de 0, $ap < 1$ ; à l'infini, $ap > 1$.
- $L^p$ est complet.
- Norme et points : deux convergences.
:::

:::references
- [mit-18-125] couvre : Hölder, Minkowski et les espaces $L^p$, séances 14 à 17.
- [mit-18-102] couvre : les espaces $L^p$ comme espaces complets.
:::
