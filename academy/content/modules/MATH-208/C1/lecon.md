## Retourner un matelas {#S1}

:::presentation
Retourner un matelas, tourner un carré, avancer sur une horloge : dans les trois cas, on enchaîne des gestes et on peut les défaire. Quatre règles décrivent tout cela. Un ensemble qui les respecte s'appelle un **groupe**. Ce chapitre construit la définition à partir d'un morceau de carton, puis démontre les premiers résultats. Les groupes servent ensuite aux codes secrets, à la physique des particules et à la théorie des équations.
:::

:::objectifs
- Composer deux mouvements, dans le bon ordre.
- Vérifier les quatre règles, et trouver celle qui casse.
- Calculer l'ordre d'un élément, et démontrer qu'il divise.
- Reconnaître un groupe cyclique, et compter ses générateurs.
:::

## Faire un geste, puis un autre {#S2}

:::definition id=def-composer titre="Composer"
Si $a$ et $b$ sont deux mouvements, $ab$ est le mouvement « d'abord $b$, puis $a$ ». C'est la composition des fonctions : $(ab)(x) = a(b(x))$. On écrit $a^2$ pour $aa$, $a^3$ pour $aaa$, et $a^0 = e$ pour le mouvement qui ne fait rien.
:::

Prends un carré en carton. Les mouvements qui le reposent exactement à sa place sont au nombre de **huit** : le coin 1 a quatre places possibles, et son voisin n'en a plus que deux. Ce sont les quatre rotations $e, t, t^2, t^3$, où $t$ est un quart de tour, et quatre miroirs $m, mt, mt^2, mt^3$.

:::exemple titre="L'ordre des gestes"
$t$ est un quart de tour dans le sens des aiguilles, $m$ échange la gauche et la droite. A-t-on $mt = tm$ ?

--- solution ---

1. On suit le coin en haut à gauche. $mt$ : le quart de tour l'envoie en haut à droite, puis le miroir en haut à gauche.
2. $tm$ : le miroir l'envoie en haut à droite, puis le quart de tour en bas à droite.
3. Les deux places diffèrent, donc $mt \ne tm$. Un seul point suffit pour le voir. On a en fait $mt = t^{-1}m$ : passer le miroir change le sens de rotation.
:::

:::point id=P1 type=nombre reponse="3" unite="quarts"
On fait 11 quarts de tour. Cela revient à combien de quarts de tour, entre 0 et 3 ?
:::

## Quatre règles {#S3}

:::definition id=def-groupe titre="Groupe"
Un **groupe** est un ensemble $G$ avec une loi, qui à deux éléments $a$ et $b$ associe $ab$, telle que :

1. **On reste dedans** : $ab$ est dans $G$, pour tous $a$ et $b$ de $G$.
2. **On peut regrouper** : $(ab)c = a(bc)$. La loi est associative.
3. **Il y a un neutre** $e$ : $ea = ae = a$ pour tout $a$.
4. **On peut défaire** : chaque $a$ a un inverse $a^{-1}$, avec $aa^{-1} = a^{-1}a = e$.

Si de plus $ab = ba$ pour tous $a$ et $b$, le groupe est **commutatif**, ou abélien.
:::

La composition des fonctions est toujours associative. C'est pourquoi, pour des mouvements, on ne vérifie que les trois autres règles.

L'horloge à $n$ heures est l'ensemble $\{0, 1, \ldots, n-1\}$, où l'on ne garde que le reste dans la division par $n$. Avec l'addition, c'est un groupe commutatif, noté $\mathbb{Z}/n\mathbb{Z}$. L'inverse de $a$ y est $n - a$, si $a$ n'est pas 0. Quand la loi est une addition, $a^k$ s'écrit $ka$, et le neutre s'écrit 0.

:::propriete id=prop-inverse titre="Conséquences immédiates"
Dans un groupe : le neutre est unique ; chaque élément a un seul inverse ; si $ab = ac$, alors $b = c$ ; et $(ab)^{-1} = b^{-1}a^{-1}$.
:::

:::demonstration de=prop-inverse
**Le neutre.** Si $e$ et $f$ sont deux neutres, alors $ef = f$, car $e$ est neutre, et $ef = e$, car $f$ est neutre. Donc $e = f$.

**Simplifier.** Si $ab = ac$, on multiplie à gauche par un inverse de $a$ : $a^{-1}(ab) = a^{-1}(ac)$. L'associativité donne $(a^{-1}a)b = (a^{-1}a)c$, donc $b = c$.

**L'inverse.** Si $x$ et $y$ sont deux inverses de $a$, alors $ax = e = ay$. On simplifie par $a$ : $x = y$.

**Le produit.** $(ab)(b^{-1}a^{-1}) = a(bb^{-1})a^{-1} = aa^{-1} = e$, et de même dans l'autre sens. Donc $b^{-1}a^{-1}$ est l'inverse de $ab$.
:::

:::attention
Sur une horloge à 6 heures, avec la multiplication, enlever 0 ne suffit pas : $2 \times 3$ donne 0, et l'on sort de l'ensemble. La première règle est celle que l'on oublie le plus souvent de vérifier.
:::

:::point id=P2 type=nombre reponse="7" unite="heures"
Sur une horloge à 12 heures, avec l'addition, quel est l'inverse de 5, entre 0 et 11 ?
:::

## Combien de fois avant de revenir ? {#S4}

:::definition id=def-ordre titre="Ordre d'un élément"
L'**ordre** de $a$ est le plus petit entier $n \ge 1$ tel que $a^n = e$. Si aucun entier ne convient, $a$ est d'ordre infini. L'**ordre d'un groupe** fini est son nombre d'éléments.
:::

:::propriete id=prop-ordre titre="L'ordre divise"
Soit $a$ un élément d'ordre $n$, et $k$ un entier. Alors $a^k = e$ si et seulement si $n$ divise $k$.
:::

:::demonstration de=prop-ordre
Si $k = nq$, alors $a^k = (a^n)^q = e^q = e$.

Réciproquement, supposons $a^k = e$. On divise $k$ par $n$ : $k = qn + s$, avec $0 \le s < n$. Alors $a^k = (a^n)^q\,a^s = a^s$, donc $a^s = e$. Si $s$ était positif, ce serait un exposant plus petit que $n$ qui convient, ce qui contredit la définition de $n$. Donc $s = 0$, et $n$ divise $k$.
:::

:::propriete id=prop-pas titre="L'ordre d'un pas"
Sur l'horloge à $n$ heures, avec l'addition, l'ordre de $k$ est $\dfrac{n}{d}$, où $d$ est le plus grand diviseur commun de $n$ et de $k$.
:::

:::demonstration de=prop-pas
On écrit $n = dn'$ et $k = dk'$. Alors $n'$ et $k'$ n'ont pas de diviseur commun, à part 1. Après $j$ pas, on est à 0 si et seulement si $n$ divise $jk$, c'est-à-dire si $n'$ divise $jk'$. Comme $n'$ et $k'$ sont premiers entre eux, le lemme de Gauss dit que $n'$ divise $j$. Le plus petit $j \ge 1$ qui convient est donc $n' = \dfrac{n}{d}$.
:::

:::point id=P3 type=nombre reponse="5" unite="sauts"
Horloge à 20 heures, sauts de 12 heures. Au bout de combien de sauts retombe-t-on sur 0 ?
:::

## Tout faire avec un seul geste {#S5}

:::definition id=def-cyclique titre="Groupe cyclique"
Un groupe fini est **cyclique** s'il contient un élément $a$ dont les puissances donnent tout le groupe. On dit que $a$ **engendre** le groupe, ou que c'est un **générateur**. Dans un groupe à $n$ éléments, $a$ engendre si et seulement si son ordre est $n$.
:::

Les générateurs de l'horloge à $n$ heures sont donc les $k$ qui n'ont pas de diviseur commun avec $n$, à part 1. Leur nombre s'appelle l'**indicatrice d'Euler** de $n$. Pour 12, ce sont 1, 5, 7 et 11 : il y en a quatre.

:::exemple titre="Le matelas n'est pas cyclique"
Les quatre gestes du matelas sont : ne rien faire, le demi-tour à plat, rouler, basculer. Pourquoi aucun ne suffit-il ?

--- solution ---

Chacun des trois gestes utiles, fait deux fois, revient au départ : il est d'ordre 2. Le groupe a quatre éléments, il faudrait un élément d'ordre 4. Il n'y en a pas. Ce groupe, commutatif et non cyclique, porte le nom de Felix Klein.
:::

:::python
```python
def ordre(a, n):
    x = a % n
    k = 1
    while x != 1:
        x = x * a % n
        k = k + 1
    return k

print([ordre(a, 7) for a in range(1, 7)])
```
```sortie
[1, 3, 6, 3, 6, 2]
```
:::

:::point id=P4 type=nombre reponse="4" unite="pas"
Horloge à 8 heures. Combien de pas, entre 1 et 7, visitent toutes les heures ?
:::

## Comme à l'oral {#S6}

:::exemple titre="Un élément revient-il toujours ?"
Montre que, dans un groupe fini, tout élément a un ordre fini.

--- solution ---

La liste $a, a^2, a^3, \ldots$ est infinie, et le groupe est fini : deux puissances sont égales. Disons $a^i = a^j$, avec $i > j$. On multiplie par l'inverse de $a^j$ : $a^{i-j} = e$, avec $i - j \ge 1$. L'ensemble des exposants positifs qui conviennent n'est pas vide, donc il a un plus petit élément. C'est l'ordre de $a$.
:::

## Récapitulatif {#S7}

:::resume
- $ab$ : d'abord $b$, puis $a$. L'ordre compte.
- Quatre règles : rester dedans, regrouper, un neutre, défaire.
- $(ab)^{-1} = b^{-1}a^{-1}$.
- $a^k = e$ si et seulement si l'ordre divise $k$.
- Sur l'horloge, un pas de $k$ est d'ordre $\frac{n}{d}$.
- Cyclique : un seul élément donne tout.
:::

:::references
- [mit-18-703] couvre : groupes, sous-groupes et groupes cycliques, avec exercices.
- [hayes-matelas] couvre : le matelas et ses quatre positions.
:::
