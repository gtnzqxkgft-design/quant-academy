## Le plan posé par terre {#S1}

:::presentation
Une machine qui rapproche tous les points d'un même facteur laisse un point à sa place, et un seul. Ce chapitre démontre ce théorème de Banach, compte les étapes nécessaires pour une précision donnée, puis l'applique à deux grands problèmes : décider au mieux dans le temps, avec l'équation de Bellman, et résoudre une équation différentielle.
:::

:::objectifs
- Vérifier qu'une application est une contraction.
- Démontrer le théorème du point fixe, et l'utiliser.
- Compter les étapes pour une précision donnée.
- Construire la solution d'une équation différentielle.
:::

## Rapprocher à coup sûr {#S2}

:::definition id=def-contraction titre="Contraction"
Une application $f$ d'un espace métrique $E$ dans **lui-même** est une **contraction** s'il existe un nombre $k$, avec $0 \le k < 1$, tel que $d(f(x),f(y)) \le k\,d(x,y)$ pour tous $x$ et $y$. Un **point fixe** de $f$ est un point tel que $f(x) = x$.
:::

:::propriete id=prop-derivee titre="Avec la dérivée"
Si $f$ est dérivable sur un segment $I$, si $f(I)$ est contenu dans $I$, et si $|f'(x)| \le k < 1$ sur $I$, alors $f$ est une contraction de $I$, de rapport $k$.
:::

:::demonstration de=prop-derivee
Pour $x$ et $y$ dans $I$, le théorème des accroissements finis donne un point $c$ entre les deux avec $f(x) - f(y) = f'(c)(x - y)$. Donc $|f(x) - f(y)| \le k\,|x - y|$.
:::

:::attention
Rapprocher strictement ne suffit pas. Sur $[1 ; +\infty[$, $f(x) = x + \frac1x$ vérifie $|f(x) - f(y)| < |x - y|$ dès que $x \ne y$, car sa dérivée $1 - \frac{1}{x^2}$ est entre 0 et 1. Elle n'a pourtant aucun point fixe.
:::

:::point id=P1 type=nombre reponse="10"
$f(x) = 0{,}6x + 4$. Quel est son point fixe ?
:::

## Un point, et un seul {#S3}

:::propriete id=prop-banach titre="Théorème du point fixe de Banach"
Soit $E$ un espace métrique **complet** non vide, et $f$ une contraction de $E$ de rapport $k$. Alors $f$ a un point fixe $\ell$, et un seul. Pour tout départ $x_0$, la suite $x_{n+1} = f(x_n)$ tend vers $\ell$, et
$d(x_n,\ell) \le \frac{k^n}{1-k}\,d(x_0,x_1)$.
:::

:::demonstration de=prop-banach
**Un au plus.** Si $x$ et $y$ sont deux points fixes, $d(x,y) = d(f(x),f(y)) \le k\,d(x,y)$, donc $(1 - k)\,d(x,y) \le 0$, et $d(x,y) = 0$.

**La suite est de Cauchy.** Par récurrence, $d(x_n,x_{n+1}) \le k^n\,d(x_0,x_1)$. Pour $m > n$, on additionne les pas :
$d(x_n,x_m) \le (k^n + k^{n+1} + \ldots)\,d(x_0,x_1) = \frac{k^n}{1-k}\,d(x_0,x_1)$, qui tend vers 0.

**La limite est fixe.** $E$ est complet, donc $x_n$ tend vers un point $\ell$. Une contraction est continue : $f(x_n)$ tend vers $f(\ell)$. Or $f(x_n) = x_{n+1}$ tend aussi vers $\ell$. Donc $f(\ell) = \ell$.

**L'erreur.** Dans l'inégalité ci-dessus, on fait tendre $m$ vers l'infini.
:::

:::exemple titre="Résoudre x = cos x"
Montrer que cette équation a une seule solution dans $[0 ; 1]$, et la calculer.

--- solution ---

$[0 ; 1]$ est complet. Le cosinus y est compris entre $\cos 1 \approx 0{,}54$ et 1 : il n'en fait pas sortir. Sa dérivée, en valeur absolue, est au plus $\sin 1 \approx 0{,}842$. C'est une contraction de rapport 0,85. Il y a un seul point fixe. En itérant depuis n'importe où, on trouve $0{,}739085\ldots$
:::

:::python
```python
def etapes(d, k, e):
    reste = d / (1 - k)
    n = 0
    while reste > e:
        reste = reste * k
        n = n + 1
    return n

print(etapes(1, 0.5, 0.001))
print(etapes(1, 0.9, 0.001))
```
```sortie
11
88
```
:::

:::point id=P2 type=nombre reponse="1.5"
Une contraction a pour rapport 0,5, et le premier pas mesure 6. Après 3 étapes, à quelle distance du point fixe est-on, au plus ?
:::

## Décider en répétant {#S4}

On décide à chaque étape, dans une situation $s$ parmi un nombre fini. L'action $a$ rapporte $g(s,a)$ et mène à la situation $s'$. Ce qui arrive une étape plus tard est multiplié par un facteur $\gamma$, avec $0 \le \gamma < 1$. On note $v(s)$ la meilleure valeur possible en partant de $s$.

:::definition id=def-bellman titre="Équation de Bellman"
$v(s) = \max_a \left( g(s,a) + \gamma\,v(s') \right)$, pour chaque situation $s$. C'est une équation de point fixe : la liste des valeurs $v$ est laissée à sa place par la machine $B$ qui, à une liste $v$, associe la liste des membres de droite.
:::

:::propriete id=prop-bellman titre="La machine de Bellman contracte"
Pour la norme du plus grand écart, $\lVert B(v) - B(w)\rVert_\infty \le \gamma\,\lVert v - w\rVert_\infty$.
:::

:::demonstration de=prop-bellman
Soit $e = \lVert v - w\rVert_\infty$. Pour chaque action, $g(s,a) + \gamma\,v(s') \le g(s,a) + \gamma\,w(s') + \gamma e$. Le membre de droite est au plus $B(w)(s) + \gamma e$. On prend le maximum à gauche : $B(v)(s) \le B(w)(s) + \gamma e$. En échangeant $v$ et $w$, on obtient $|B(v)(s) - B(w)(s)| \le \gamma e$, pour chaque $s$.
:::

L'espace $\mathbb{R}^n$ est complet : l'équation a donc une seule solution, et l'on peut partir de zéro. Quand la situation suivante est tirée au hasard, on remplace $v(s')$ par sa moyenne, et la preuve reste la même. Cette méthode est un point de départ de l'apprentissage par renforcement.

:::point id=P3 type=nombre reponse="40"
Un choix rapporte 8 à chaque étape, sans fin. Attendre une étape multiplie par 0,8. Quelle est la valeur de cette suite de gains ?
:::

## Construire une solution {#S5}

:::propriete id=prop-cauchy-lipschitz titre="Cauchy-Lipschitz, version simple"
Soit $h$ une fonction telle que $|h(y) - h(z)| \le L\,|y - z|$ pour tous $y$ et $z$. Alors l'équation $y' = h(y)$, avec $y(0) = y_0$, a une solution et une seule sur $[0 ; T]$, pour tout $T > 0$.
:::

:::demonstration de=prop-cauchy-lipschitz
**Changer de problème.** Une fonction continue $y$ est solution si et seulement si $y(t) = y_0 + \int_0^t h(y(u))\,du$ pour tout $t$. On note $P(y)$ le membre de droite.

**Une durée courte.** On prend $T$ avec $LT < 1$. L'espace des fonctions continues sur $[0 ; T]$, avec le plus grand écart, est complet. Pour deux fonctions $y$ et $z$ :
$|P(y)(t) - P(z)(t)| \le \int_0^t L\,|y(u) - z(u)|\,du \le LT\,d(y,z)$.
$P$ est une contraction. Elle a un seul point fixe : c'est l'unique solution.

**Une durée quelconque.** On coupe $[0 ; T]$ en morceaux assez courts, et l'on recommence à partir de la valeur atteinte. La longueur permise est la même à chaque fois, car $L$ ne change pas.
:::

:::exemple titre="L'exponentielle"
Appliquer la méthode à $y' = y$, $y(0) = 1$, en partant de la fonction constante 1.

--- solution ---

$1$, puis $1 + t$, puis $1 + t + \frac{t^2}{2}$, puis $1 + t + \frac{t^2}{2} + \frac{t^3}{6}$. Les fonctions tendent vers $\sum \frac{t^n}{n!} = e^t$. Chaque tour ajoute un terme exact.
:::

:::attention
L'hypothèse sur $h$ compte. $y' = 2\sqrt{y}$, $y(0) = 0$, a pour solutions $y = 0$ et $y = t^2$. Et si $h$ n'a un tel $L$ que sur chaque segment, la solution peut ne vivre qu'un temps : $y' = y^2$, $y(0) = 1$, donne $\frac{1}{1-t}$, qui explose en $t = 1$.
:::

:::point id=P4 type=nombre reponse="0.5"
$h$ agrandit les écarts 5 fois au plus. Sur une durée de 0,1, quel est le facteur de contraction de la machine $P$, au plus ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Un système d'équations »"
On te dit : « $x = Ax + b$, où $A$ est une matrice dont, sur chaque ligne, la somme des valeurs absolues est au plus 0,9. Que savez-vous de cette équation ? »

--- solution ---

« Je pose $f(x) = Ax + b$, et je prends la norme du plus grand écart. Pour deux vecteurs, chaque coordonnée de $A(x - y)$ est au plus la somme des valeurs absolues de sa ligne, fois $\lVert x - y\rVert_\infty$. Donc $f$ est une contraction de rapport 0,9 dans $\mathbb{R}^n$, qui est complet. L'équation a une seule solution, pour tout $b$. Je la calcule en répétant, et l'erreur est divisée par dix tous les 22 tours environ. »
:::

## Récapitulatif {#S7}

:::resume
- Contraction : un même rapport $k < 1$ pour toutes les distances.
- Espace complet : un point fixe, un seul.
- Erreur : au plus $\frac{k^n}{1-k}\,d(x_0,x_1)$.
- Bellman contracte grâce au facteur d'attente.
- Une équation différentielle est un point fixe.
:::

:::references
- [mit-18-100b] couvre : le théorème de Picard-Lindelöf, séance 23.
:::
