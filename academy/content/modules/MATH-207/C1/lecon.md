## Quelle précision acheter ? {#S1}

:::presentation
Une machine découpe des carrés. Une erreur sur le côté devient une erreur sur l'aire. Peut-on tenir n'importe quelle tolérance du client, en réglant assez finement la machine ? Si la réponse est oui, l'aire dépend du côté de façon **continue**. Ce chapitre transforme cette idée en une définition que l'on peut démontrer, tester et réfuter.
:::

:::objectifs
- Trouver un $\delta$ pour un $\varepsilon$ donné, puis pour un $\varepsilon$ quelconque.
- Démontrer qu'une fonction n'est pas continue, avec une suite.
- Démontrer que la somme, le produit, le quotient et la composée gardent la continuité, et dire à quelles conditions.
- Construire une fonction continue en un seul point.
:::

Dans tout le chapitre, $\lvert x - a \rvert$ est la distance entre $x$ et $a$.

## Répondre à une tolérance {#S2}

:::definition id=def-continue titre="Continuité en un point"
Soit $f$ une fonction définie sur un ensemble $E$ de nombres réels, et $a$ un point de $E$. $f$ est **continue en $a$** si, pour chaque $\varepsilon > 0$, il existe un $\delta > 0$ tel que, pour tout $x$ de $E$ : si $\lvert x - a \rvert < \delta$, alors $\lvert f(x) - f(a) \rvert < \varepsilon$.
:::

L'ordre des mots compte. $\varepsilon$ est donné d'abord, $\delta$ est choisi ensuite, et $x$ arrive en dernier. Donc $\delta$ peut dépendre de $\varepsilon$ et de $a$, mais pas de $x$.

:::exemple titre="Une droite"
$f(x) = 7x + 2$ au point 1, avec $\varepsilon = 0{,}7$.

--- solution ---

1. **L'écart** : $f(x) - f(1) = 7x + 2 - 9 = 7(x - 1)$.
2. **La condition** : $7\lvert x - 1 \rvert < 0{,}7$ dès que $\lvert x - 1 \rvert < 0{,}1$.
3. **La réponse** : $\delta = 0{,}1$ convient, et tout $\delta$ positif plus petit aussi.
:::

:::methode titre="Trouver un delta"
1. Écris $\lvert f(x) - f(a) \rvert$ et fais apparaître $\lvert x - a \rvert$.
2. S'il reste un autre facteur, impose d'abord $\delta \le c$, avec un nombre $c > 0$ choisi pour que ce facteur soit borné par un nombre $M > 0$.
3. Prends pour $\delta$ le plus petit des nombres $c$ et $\frac{\varepsilon}{M}$.
4. Récris la preuve dans l'ordre : $\varepsilon$, puis $\delta$, puis $x$, puis l'inégalité.
:::

Le choix de $c$ dépend de la fonction. Pour $x^2$, $c = 1$ suffit. Pour $\frac{1}{x}$ en $a > 0$, l'écart vaut $\lvert x - a \rvert \times \frac{1}{ax}$ si $x > 0$, et le second facteur grandit sans limite quand $x$ s'approche de 0. On prend $c = \frac{a}{2}$ : alors $x > \frac{a}{2}$, donc $\frac{1}{ax} < \frac{2}{a^2}$, et $M = \frac{2}{a^2}$ convient.

:::propriete id=prop-carre titre="Le carré est continu"
La fonction $f(x) = x^2$ est continue en tout point $a$.
:::

:::demonstration de=prop-carre
Soit $\varepsilon > 0$. On pose $M = 2\lvert a \rvert + 1$, qui est positif, et $\delta$ égal au plus petit des nombres $1$ et $\frac{\varepsilon}{M}$.

Soit $x$ tel que $\lvert x - a \rvert < \delta$. On écrit $x + a = (x - a) + 2a$. L'inégalité triangulaire donne $\lvert x + a \rvert \le \lvert x - a \rvert + 2\lvert a \rvert$. Comme $\lvert x - a \rvert < 1$, on obtient $\lvert x + a \rvert < M$.

On factorise : $\lvert x^2 - a^2 \rvert = \lvert x - a \rvert \times \lvert x + a \rvert \le M \lvert x - a \rvert$. Comme $\lvert x - a \rvert < \delta$ et $M > 0$, ce nombre est strictement plus petit que $M\delta$. Enfin $M\delta \le \varepsilon$, par le choix de $\delta$.
:::

:::attention
On ne cherche pas le plus grand $\delta$ possible, sauf si la question le demande. Un $\delta$ qui convient suffit, et tout $\delta$ positif plus petit convient aussi.
:::

:::point id=P1 type=nombre reponse="0.05"
$f(x) = 6x - 1$, au point 2, avec $\varepsilon = 0{,}3$. Quel est le plus grand $\delta$ possible ?
:::

## Des suites qui testent {#S3}

Dire que $f$ n'est **pas** continue en $a$, c'est dire : il existe un $\varepsilon > 0$ pour lequel chaque $\delta > 0$ échoue. Échouer veut dire qu'un point $x$ de $E$ vérifie $\lvert x - a \rvert < \delta$ et $\lvert f(x) - f(a) \rvert \ge \varepsilon$.

:::propriete id=prop-suites titre="La continuité par les suites"
$f$ est continue en $a$ si et seulement si, pour **toute** suite $(x_n)$ de points de $E$ qui tend vers $a$, la suite $f(x_n)$ tend vers $f(a)$.
:::

:::demonstration de=prop-suites
**Premier sens.** On suppose $f$ continue en $a$, et $x_n \to a$. Soit $\varepsilon > 0$. La continuité donne un $\delta > 0$. Comme $x_n \to a$, il existe un rang à partir duquel $\lvert x_n - a \rvert < \delta$. À partir de ce rang, $\lvert f(x_n) - f(a) \rvert < \varepsilon$. C'est la définition de $f(x_n) \to f(a)$.

**Deuxième sens.** On montre que si $f$ n'est pas continue en $a$, une suite le révèle. Il existe un $\varepsilon > 0$ pour lequel chaque $\delta$ échoue. Pour chaque entier $n \ge 1$, le réglage $\delta = \frac{1}{n}$ échoue : il existe $x_n$ dans $E$ avec $\lvert x_n - a \rvert < \frac{1}{n}$ et $\lvert f(x_n) - f(a) \rvert \ge \varepsilon$. La première inégalité donne $x_n \to a$. La seconde empêche $f(x_n)$ de tendre vers $f(a)$.
:::

:::exemple titre="Un saut, vu par une suite"
$f(x) = 3$ si $x \le 1$, et $f(x) = 5x$ si $x > 1$. $f$ est-elle continue en 1 ?

--- solution ---

1. **Une suite** : $x_n = 1 + \frac{1}{n}$ tend vers 1.
2. **Son image** : $x_n > 1$, donc $f(x_n) = 5 + \frac{5}{n}$, qui tend vers 5.
3. **La comparaison** : $f(1) = 3$. Les deux nombres diffèrent, donc $f$ n'est pas continue en 1.
4. **Le mauvais epsilon** : à droite de 1, l'écart avec $f(1)$ dépasse 2. Pour $\varepsilon = 2$, aucun $\delta$ ne convient.
:::

Une fonction peut aussi être discontinue sans saut. Près de 0, $\sin\left(\frac{1}{x}\right)$ prend une infinité de fois la valeur 0 et une infinité de fois la valeur $-1$. Deux suites donnent deux limites différentes : aucune valeur en 0 ne la rend continue.

:::attention
Le mot « toute » est indispensable. Une suite où tout se passe bien ne démontre pas la continuité. Une seule suite où cela se passe mal suffit à la réfuter.
:::

:::point id=P2 type=nombre reponse="9"
$f(x) = x + 5$ si $x > 4$, et $f(x) = x$ sinon. Vers quoi tend $f\left(4 + \frac{1}{n}\right)$ ?
:::

## Assembler sans casser {#S4}

:::propriete id=prop-operations titre="Somme, produit, quotient"
Si $f$ et $g$ sont continues en $a$, alors $f + g$ et $f \times g$ sont continues en $a$. Si de plus $g(a) \ne 0$, alors $\frac{f}{g}$ est continue en $a$.
:::

:::demonstration de=prop-operations
Soit $\varepsilon > 0$.

**Somme.** La continuité de $f$, avec la tolérance $\frac{\varepsilon}{2}$, donne $\delta_1$. Celle de $g$, avec la même tolérance, donne $\delta_2$. Soit $\delta$ le plus petit des deux. Si $\lvert x - a \rvert < \delta$, l'inégalité triangulaire donne un écart de $f + g$ plus petit que $\frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon$.

**Produit.** On ajoute et on retire $f(x)g(a)$ :

$f(x)g(x) - f(a)g(a) = f(x)\,(g(x) - g(a)) + g(a)\,(f(x) - f(a))$.

- La continuité de $f$, avec la tolérance 1, donne $\delta_0$. Près de $a$, on a donc $\lvert f(x) \rvert < M$, avec $M = \lvert f(a) \rvert + 1$.
- La continuité de $g$, avec la tolérance $\frac{\varepsilon}{2M}$, donne $\delta_1$. Le premier morceau est alors plus petit que $\frac{\varepsilon}{2}$.
- La continuité de $f$, avec la tolérance $\frac{\varepsilon}{2(\lvert g(a) \rvert + 1)}$, donne $\delta_2$. Le second morceau est alors plus petit que $\frac{\varepsilon}{2}$.

Avec le plus petit des trois réglages, l'écart total est plus petit que $\varepsilon$.

**Quotient.** Il suffit de traiter $\frac{1}{g}$, puis d'utiliser le produit. Comme $g(a) \ne 0$, le nombre $\frac{\lvert g(a) \rvert}{2}$ est une tolérance permise. Elle donne un $\delta_0$ tel que $\lvert g(x) \rvert > \frac{\lvert g(a) \rvert}{2}$. En particulier, $g(x)$ n'est pas nul. Alors

$\left\lvert \frac{1}{g(x)} - \frac{1}{g(a)} \right\rvert = \frac{\lvert g(a) - g(x) \rvert}{\lvert g(x) \rvert \times \lvert g(a) \rvert} \le \frac{2}{g(a)^2} \lvert g(x) - g(a) \rvert$.

La continuité de $g$, avec la tolérance $\frac{\varepsilon\, g(a)^2}{2}$, donne $\delta_1$. Le plus petit des deux réglages convient.
:::

:::propriete id=prop-composee titre="Composée"
Si $f$ est continue en $a$, si $g$ est continue en $f(a)$, et si $g(f(x))$ est définie sur $E$, alors la fonction $g(f(x))$ est continue en $a$.
:::

:::demonstration de=prop-composee
Soit $\varepsilon > 0$. La continuité de $g$ en $f(a)$ donne un $t > 0$ : si $\lvert y - f(a) \rvert < t$, alors $\lvert g(y) - g(f(a)) \rvert < \varepsilon$. La continuité de $f$ en $a$, avec la tolérance $t$, donne un $\delta > 0$. Si $\lvert x - a \rvert < \delta$, alors $\lvert f(x) - f(a) \rvert < t$. On applique la première phrase à $y = f(x)$ : l'écart final est plus petit que $\varepsilon$.
:::

:::exemple titre="Ce qui casse sans chaque hypothèse"
On retire une hypothèse à la fois.

--- solution ---

1. **Sans la continuité de $g$, pour la somme** : $f = 0$, et $g$ vaut 0 si $x \le 0$ et 1 si $x > 0$. La somme est $g$, qui saute en 0.
2. **Sans la continuité de $g$, pour le produit** : la même $g$, avec $f = 1$. Le produit est encore $g$.
3. **Sans $g(a) \ne 0$, pour le quotient** : $\frac{1}{x}$ en 0. Pour $x_n = \frac{1}{n}$, l'image vaut $n$ : aucune valeur en 0 ne convient.
4. **Avec $g$ continue en $a$ mais pas en $f(a)$, pour la composée** : $f(x) = x + 1$ et $a = 0$. $g(y)$ vaut 0 si $y \le 1$ et 1 si $y > 1$. $g$ est continue en 0, mais $g(f(x))$ vaut 0 si $x \le 0$ et 1 si $x > 0$ : elle saute en 0.
5. **Sans la continuité de $f$, pour la composée** : prends $g(y) = y$. La composée est $f$ elle-même.
:::

Conséquence : les constantes et la fonction $x$ sont continues, donc tout polynôme est continu en tout point. Un quotient de polynômes est continu partout où son dénominateur n'est pas nul.

:::attention
Ces théorèmes vont dans un seul sens. $f + g$ peut être continue alors que $f$ et $g$ ne le sont pas : deux sauts opposés se compensent.
:::

:::point id=P3 type=nombre reponse="0.02"
Pour chaque $\varepsilon$, $f$ demande $\delta = \frac{\varepsilon}{2}$ et $g$ demande $\delta = \frac{\varepsilon}{5}$. On veut $f + g$ à 0,2 près, avec la moitié de la tolérance pour chacune. Quel est le plus grand $\delta$ obtenu ainsi ?
:::

## Un seul point qui tient {#S5}

:::propriete id=prop-densite titre="Des rationnels et des irrationnels partout (admis)"
Entre deux nombres réels différents, il y a au moins un rationnel et au moins un irrationnel. Donc, pour tout réel $a$, il existe une suite de rationnels qui tend vers $a$, et une suite d'irrationnels qui tend vers $a$.
:::

La fonction qui vaut 1 sur les rationnels et 0 ailleurs n'est donc continue nulle part : près de chaque point, elle prend les deux valeurs. En multipliant par $x$, on répare un point, et un seul.

:::propriete id=prop-unpoint titre="Une fonction continue en un seul point"
Soit $f(x) = x$ si $x$ est rationnel, et $f(x) = 0$ sinon. $f$ est continue en 0, et n'est continue en aucun autre point.
:::

:::demonstration de=prop-unpoint
**En 0.** $f(0) = 0$, car 0 est rationnel. Pour tout $x$, $f(x)$ vaut $x$ ou 0, donc $\lvert f(x) \rvert \le \lvert x \rvert$. Soit $\varepsilon > 0$. On prend $\delta = \varepsilon$. Si $\lvert x \rvert < \delta$, alors $\lvert f(x) - f(0) \rvert \le \lvert x \rvert < \varepsilon$.

**En $a \ne 0$.** On suppose $f$ continue en $a$. Soit $(x_n)$ une suite de rationnels et $(y_n)$ une suite d'irrationnels, qui tendent toutes les deux vers $a$. La continuité par les suites donne $f(x_n) \to f(a)$ et $f(y_n) \to f(a)$. Or $f(x_n) = x_n \to a$, et $f(y_n) = 0 \to 0$. Une suite a une seule limite, donc $f(a) = a$ et $f(a) = 0$. On obtient $a = 0$, ce qui est exclu. Donc $f$ n'est pas continue en $a$.
:::

:::exemple titre="Déplacer le point"
$f(x) = 6x$ si $x$ est rationnel, et $f(x) = x + 10$ sinon. Où est-elle continue ?

--- solution ---

1. **Condition nécessaire** : en un point $a$, les rationnels donnent la limite $6a$, et les irrationnels donnent $a + 10$. Il faut $6a = a + 10$, donc $a = 2$.
2. **Elle suffit** : en 2, les deux formules valent 12. $f(x) - 12$ vaut $6(x - 2)$ ou $x - 2$, donc $\lvert f(x) - 12 \rvert \le 6\lvert x - 2 \rvert$.
3. **Le réglage** : $\delta = \frac{\varepsilon}{6}$ convient. $f$ est continue en 2, et seulement en 2.
:::

:::point id=P4 type=nombre reponse="2"
$f(x) = 3x$ si $x$ est rationnel, et $f(x) = 8 - x$ sinon. En quel point $f$ est-elle continue ?
:::

## Comme en entretien {#S6}

:::exemple titre="Passer à la limite dans une formule"
$x_1 = 1$ et $x_{n+1} = \sqrt{x_n + 30}$. On sait que la suite a une limite $L$. Laquelle ?

--- solution ---

1. **Le théorème** : la fonction $\sqrt{x + 30}$ est continue en $L$ (la continuité de la racine carrée est admise ici). Donc $\sqrt{x_n + 30}$ tend vers $\sqrt{L + 30}$.
2. **L'équation** : $x_{n+1}$ tend aussi vers $L$, donc $L = \sqrt{L + 30}$.
3. **Le calcul** : $L^2 - L - 30 = 0$, de solutions 6 et $-5$.
4. **Le tri** : les termes sont positifs, donc $L \ge 0$ et $L = 6$.
5. **À dire** : « La continuité me permet de passer à la limite dans la formule. Je garde la solution positive, parce que les termes le sont. »
:::

Une question d'entretien sur la continuité demande souvent un exemple. Cherche d'abord où deux formules se rejoignent, puis dis ce qui se passe ailleurs avec deux suites.

:::exemple titre="Le côté qui décide"
$f(x) = \frac{1}{x}$ au point 1, avec $\varepsilon = 1$. Quel est le plus grand $\delta$ possible, pour $x > 0$ ?

--- solution ---

1. **La bande** : $f(1) = 1$, donc $f(x)$ doit rester entre 0 et 2.
2. **À gauche** : $\frac{1}{x} < 2$ demande $x > 0{,}5$. La place disponible est 0,5.
3. **À droite** : $\frac{1}{x} > 0$ est vrai pour tout $x > 0$. Aucune contrainte.
4. **La réponse** : le côté gauche décide, $\delta = 0{,}5$.
:::

**Ton tour.** Reprends la machine à découper avec un côté de 5 m et une tolérance de 0,1 m² sur l'aire. Trouve une précision qui convient, puis écris la preuve pour une tolérance quelconque. Pourquoi faut-il une machine plus fine que pour un côté de 2 m ?

## Récapitulatif {#S7}

:::resume
- Continue en $a$ : à chaque $\varepsilon$ donné, on répond par un $\delta$ qui convient.
- Trouver $\delta$ : faire apparaître $\lvert x - a \rvert$, borner le reste, diviser.
- Réfuter : une suite $x_n \to a$ dont l'image ne tend pas vers $f(a)$.
- Le quotient demande $g(a) \ne 0$.
- La composée demande $g$ continue en $f(a)$.
- Deux formules continues mélangées : continue là où elles sont égales.
:::

:::references
- [exo7-analyse] couvre : les limites et les fonctions continues, avec des exercices corrigés ; en français.
- [mit-18-100a] couvre : les suites et la continuité dans un cours complet d'analyse réelle ; en anglais.
:::
