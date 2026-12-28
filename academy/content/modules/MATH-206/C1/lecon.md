## Qui dit mieux ? {#S1}

:::presentation
Une vente aux enchères que personne ne peut gagner : voilà par où commence l'analyse. On y voit qu'il manque des nombres parmi les fractions, exactement aux endroits où l'on en aurait besoin. Dans ce chapitre, tu apprends à nommer le bord d'un ensemble, même quand ce bord n'est pas dedans, et à prouver que tu ne t'es pas trompé.
:::

:::objectifs
- Montrer qu'il manque un nombre parmi les fractions, et dire lequel.
- Distinguer un majorant, un maximum et une borne supérieure.
- Reconnaître une borne supérieure avec $\varepsilon$, un écart choisi par un adversaire.
- Calculer une borne en deux temps : majorer, puis s'approcher.
- Démontrer que tout réel est dépassé par un entier.
:::

La vente, la fourmi, le contrat, la peinture et le robinet de ce chapitre sont des exemples fictifs.

Voici le règlement de la vente. On ne mise que des **fractions** strictement positives. Le carré d'une offre doit rester strictement inférieur à $2$. La plus grande offre gagne.

Avec deux décimales au plus, la vente se termine : $1{,}41^2 = 1{,}9881$ est permis, $1{,}42^2 = 2{,}0164$ ne l'est pas. Avec trois décimales, $1{,}414$ passe devant. Avec quatre, $1{,}4142$. Et sans limite de décimales ?

Une offre peut aussi s'écrire $\dfrac{p}{q}$. Elle est permise quand $p^2 < 2q^2$ : on la juge avec des entiers. $\dfrac{24}{17}$ est permise, car $576 < 578$. $\dfrac{17}{12}$ ne l'est pas, car $289 > 288$.

:::definition id=def-q titre="Rationnels et réels"
$\mathbb{Q}$ est l'ensemble des **rationnels** : les quotients $\dfrac{p}{q}$, avec $p$ et $q$ entiers et $q \neq 0$. $\mathbb{R}$ est l'ensemble des **réels** : tous les points de la règle graduée.
:::

Le cours sur les démonstrations a prouvé que $\sqrt{2}$ n'est pas une fraction. Pourtant, ce nombre a sa place sur la règle : c'est la diagonale d'un carré de côté $1$. Vu de $\mathbb{Q}$, cette place est vide.

Entre deux fractions, il y en a toujours une autre : leur milieu, par exemple. On en trouve donc aussi près de $\sqrt{2}$ que l'on veut. Cela n'empêche pas la place d'être vide. **Serré ne veut pas dire complet.**

:::exemple titre="Lequel est rationnel ?"
Parmi $1{,}41421356$, $\sqrt{2} + 1$ et $\sqrt{\dfrac{9}{4}}$, lesquels sont dans $\mathbb{Q}$ ?

--- solution ---

1. $1{,}41421356 = \dfrac{141\,421\,356}{100\,000\,000}$ : un nombre qui s'arrête après la virgule est rationnel.
2. $\sqrt{\dfrac{9}{4}} = \dfrac{3}{2}$ : rationnel. Une racine peut tomber juste.
3. Si $\sqrt{2} + 1$ était rationnel, en retirant $1$ on obtiendrait que $\sqrt{2}$ l'est aussi. Il ne l'est pas.
:::

Un ordinateur ne range que des fractions. À la place de $\sqrt{2}$, il garde une voisine. La plus courante s'affiche $1{,}4142135623730951$, un cheveu au-dessus de $\sqrt{2} = 1{,}41421356237309504880\dots$ : à la vente, elle serait refusée.

:::point id=P1 type=nombre reponse="2.6"
Nouveau règlement : fractions strictement positives, de carré strictement inférieur à $7$. Quelle est la plus grande offre permise qui s'écrit avec **une** décimale au plus ?
:::

## Le plafond le plus bas {#S2}

Le commissaire veut écrire au mur : « aucune offre ne dépassera… ». Avec $100$, il dit vrai. Avec $\dfrac{3}{2}$ aussi. Avec $1{,}42$ encore. Le panneau le plus utile serait le plus bas de tous ceux qui disent vrai.

:::definition id=def-borne titre="Majorant, maximum, borne supérieure"
Soit $A$ une partie de $\mathbb{R}$.

- $M$ est un **majorant** de $A$ si $a \leq M$ pour tout $a \in A$. On l'appellera aussi un plafond. $A$ est **majorée** si elle a au moins un majorant.
- $M$ est le **maximum** de $A$ si c'est un majorant de $A$ et si $M \in A$. On le note $\max A$.
- La **borne supérieure** de $A$ est le plus petit de ses majorants, s'il existe. On la note $\sup A$.
:::

Le maximum est le « plus grand élément » vu dans le cours sur les démonstrations. S'il existe, il est aussi la borne supérieure. Mais une borne supérieure peut exister sans maximum : les nombres $4 - \dfrac{1}{n}$, pour $n \geq 1$, montent vers $4$ sans y être jamais. Le plus bas des plafonds est $4$, et $4$ n'est pas dans l'ensemble.

:::propriete id=prop-borne titre="Propriété de la borne supérieure" admis="exo7-analyse"
Toute partie de $\mathbb{R}$ **non vide** et **majorée** a une borne supérieure dans $\mathbb{R}$.
:::

Nous l'admettons : c'est la propriété qui sépare $\mathbb{R}$ de $\mathbb{Q}$. Les deux conditions servent. L'ensemble $\mathbb{N}$ n'a pas de plafond, donc pas de plus bas plafond. Et l'ensemble vide en a trop : aucun élément ne dépasse $-1\,000$, ni $-1\,000\,000$. Tous les réels le majorent, et il n'y a pas de plus petit réel.

:::exemple titre="Un maximum au milieu"
Quelle est la borne supérieure des nombres $\dfrac{n}{n^2 + 4}$, pour $n$ entier, $n \geq 1$ ?

--- solution ---

1. Les premières valeurs : $\dfrac{1}{5}$ ; $\dfrac{1}{4}$ ; $\dfrac{3}{13}$ ; $\dfrac{1}{5}$. Elles montent, puis descendent.
2. On soupçonne $\dfrac{1}{4}$. Pour tout $n$, $(n - 2)^2 \geq 0$, donc $n^2 + 4 \geq 4n$, et $\dfrac{n}{n^2 + 4} \leq \dfrac{1}{4}$.
3. $\dfrac{1}{4}$ est un majorant, et il est atteint pour $n = 2$ : c'est le maximum, donc la borne supérieure.
:::

:::definition id=def-inf titre="Minorant, minimum, borne inférieure"
$m$ est un **minorant** de $A$ si $m \leq a$ pour tout $a \in A$ : c'est un plancher. Le **minimum** de $A$ est un minorant qui est dans $A$. La **borne inférieure**, notée $\inf A$, est le plus grand des minorants.
:::

Toute partie non vide et minorée de $\mathbb{R}$ a une borne inférieure : on change tous les nombres de signe, et le plancher devient un plafond.

:::attention
« Tous les éléments sont plus petits que $5$ » ne donne pas $\sup A < 5$. Avec $A = [0\,; 5[$, chaque élément est inférieur à $5$, et la borne supérieure est $5$. On peut seulement écrire $\sup A \leq 5$.
:::

:::finance sans_donnees="exemple fictif : un contrat qui limite la perte à 500 € et 250 jours observés dont le pire a coûté 312 €"
« Perte limitée à $500$ € » annonce un majorant. « La pire perte observée est de $312$ € » donne un maximum, celui des jours déjà passés. Le second ne dit rien des jours à venir, et le premier peut être plus haut que nécessaire.
:::

:::point id=P2 type=nombre reponse="5"
Quelle est la borne supérieure de l'ensemble des **entiers** $x$ tels que $x^2 < 30$ ?
:::

## À epsilon du plafond {#S3}

Les nombres $5 - \dfrac{3}{n}$ sont tous sous $5$. On en calcule vingt : aucun ne dépasse $4{,}9$. Peut-on accrocher le panneau à $4{,}9$ ? Non. Pour $n = 31$, il manque $\dfrac{3}{31}$, moins de $0{,}1$ : le panneau tombe. À $4{,}99$, il tomberait pour $n = 301$. C'est ce qui désigne $5$ : tout panneau accroché plus bas finit par tomber.

:::propriete id=prop-epsilon titre="Reconnaître une borne supérieure"
Soit $A$ une partie non vide de $\mathbb{R}$. Un réel $M$ est la borne supérieure de $A$ exactement quand :

1. $a \leq M$ pour tout $a \in A$ ;
2. pour tout $\varepsilon > 0$, il existe $a \in A$ tel que $a > M - \varepsilon$.
:::

:::demonstration de=prop-epsilon
**Idée.** Sous le plus bas des plafonds, il n'y a plus aucun plafond.

1. Supposons $M = \sup A$. C'est un majorant : premier signe. Soit $\varepsilon > 0$. $M - \varepsilon$ est plus petit que le plus petit des majorants, donc ce n'est pas un majorant : un élément $a$ de $A$ vérifie $a > M - \varepsilon$. Second signe.
2. Réciproquement, supposons les deux signes. $M$ est un majorant. S'il existait un majorant $P < M$, on poserait $\varepsilon = M - P$, strictement positif.
3. Le second signe donnerait un élément $a > M - \varepsilon = P$ : $P$ ne serait pas un majorant. Contradiction. $M$ est donc le plus petit des majorants.
:::

L'ordre des mots compte : l'adversaire choisit $\varepsilon$, puis on lui montre $a$. Rien ne dit qu'il y ait beaucoup d'éléments près de $M$. Dans $\{1 ; 5\}$, le seul élément $5$ répond à tous les $\varepsilon$. En revanche, si la borne n'est pas dans $A$, il y a une infinité d'éléments au-dessus de $M - \varepsilon$ : sinon, le plus grand d'entre eux serait un majorant plus bas.

Pour calculer une borne, on travaille en deux temps. **Majorer** : trouver un plafond. **S'approcher** : montrer que l'on peut faire mieux que $M - \varepsilon$, ou que $M$ est atteint.

:::exemple titre="La part de bleu"
On mélange $1$ litre de blanc et $x$ litres de bleu, $x \geq 0$. Quelle est la borne supérieure de la part de bleu, $\dfrac{x}{x + 1}$ ?

--- solution ---

1. Majorer : $x < x + 1$, donc $\dfrac{x}{x + 1} < 1$.
2. S'approcher : il manque $1 - \dfrac{x}{x + 1} = \dfrac{1}{x + 1}$. Soit $\varepsilon > 0$. Dès que $x + 1 > \dfrac{1}{\varepsilon}$, il manque moins que $\varepsilon$.
3. La borne supérieure est $1$. Elle n'est pas atteinte.
:::

:::exemple titre="Des carrés dans une boîte"
Quel est l'ensemble des valeurs de $x^2$ quand $x$ parcourt $]{-3}\,; 2]$ ?

--- solution ---

1. En bas : $x^2 \geq 0$, avec égalité pour $x = 0$, qui est permis.
2. En haut : tous les $x$ de l'intervalle vérifient $\lvert x \rvert < 3$, donc $x^2 < 9$. Avec $x$ proche de $-3$, on s'approche de $9$ autant que l'on veut.
3. L'ensemble est $[0\,; 9[$. Élever les deux bouts au carré donnerait $4$ et $9$, et ferait oublier $0$.
:::

En physique, deux résistances en parallèle, $10$ et $x$ ohms, se comportent comme $R = \dfrac{10x}{x + 10}$. On a $R < 10$, et il manque $\dfrac{100}{x + 10}$ : la borne supérieure est $10$, jamais atteinte.

:::point id=P3 type=nombre reponse="21"
Quel est le plus petit entier $n \geq 1$ tel que $10 - \dfrac{4}{n^2} > 9{,}99$ ?
:::

## La machine qui bat toutes les offres {#S4}

Retour à la vente. Ajouter un millième à la dernière offre marche quatorze fois à partir de $1{,}4$, puis échoue : $1{,}415^2 = 2{,}002225$. Un pas fixe finit par sauter par-dessus le trou. Il faut un pas qui rétrécit quand l'offre est bonne.

:::definition id=def-machine titre="La machine"
À une fraction $x > 0$, la machine associe $y = x + \dfrac{2 - x^2}{x + 2}$. Elle ajoute à $x$ une part de ce qui manque à $x^2$ pour faire $2$.
:::

À partir de $1$, elle donne $\dfrac{4}{3}$ ; $\dfrac{7}{5}$ ; $\dfrac{24}{17}$ ; $\dfrac{41}{29}$ ; $\dfrac{140}{99}$ : des offres permises, de plus en plus grandes. À partir de $\dfrac{3}{2}$, trop grande, elle donne $\dfrac{10}{7}$ ; $\dfrac{17}{12}$ ; $\dfrac{58}{41}$ : des plafonds, de plus en plus bas.

:::python
```python
from fractions import Fraction
# Fraction(1) : le nombre 1,
# gardé en fraction exacte
x = Fraction(1)
for i in range(3):
    x = x + (2 - x*x) / (x + 2)
    print(x, x*x < 2)
```
```sortie
4/3 True
7/5 True
24/17 True
```
:::

:::propriete id=prop-machine titre="La machine s'approche sans traverser"
Soit $x > 0$ une fraction, et $y$ la fraction que rend la machine. Si $x^2 < 2$, alors $y > x$ et $y^2 < 2$. Si $x^2 > 2$, alors $y < x$ et $y^2 > 2$.
:::

:::demonstration de=prop-machine
**Idée.** Comparer $y$ à $x$, puis $y^2$ à $2$.

1. $y = \dfrac{x(x + 2) + 2 - x^2}{x + 2} = \dfrac{2x + 2}{x + 2}$ : c'est une fraction strictement positive.
2. $y - x = \dfrac{2 - x^2}{x + 2}$ : ce nombre a le signe de $2 - x^2$.
3. $y^2 - 2 = \dfrac{(2x + 2)^2 - 2(x + 2)^2}{(x + 2)^2} = \dfrac{2(x^2 - 2)}{(x + 2)^2}$ : ce nombre a le signe de $x^2 - 2$.
:::

:::propriete id=prop-trou titre="Le trou est là"
Dans $\mathbb{Q}$, l'ensemble des fractions $x > 0$ telles que $x^2 < 2$ est non vide et majoré, mais il n'a pas de borne supérieure.
:::

:::demonstration de=prop-trou
**Idée.** Si quelqu'un annonce la borne $M$, donner $M$ à la machine.

1. $1$ est une offre et $\dfrac{3}{2}$ les majore toutes. Supposons que la borne supérieure soit une fraction $M$. Alors $M \geq 1$, donc la machine accepte $M$.
2. $M^2 = 2$ est impossible, car $\sqrt{2}$ n'est pas une fraction.
3. Si $M^2 < 2$, la machine rend une offre plus grande que $M$ : $M$ n'est pas un majorant.
4. Si $M^2 > 2$, elle rend $y < M$ avec $y^2 > 2$. Toute offre $x$ vérifie $x^2 < 2 < y^2$, donc $x < y$ : $y$ est un majorant plus petit que $M$.
5. Dans les deux cas, $M$ n'est pas la borne supérieure : contradiction.
:::

Un ordinateur qui essaie un milliard de fractions sans trouver la gagnante n'a rien prouvé : il en reste une infinité. La machine, elle, répond à **toutes** les offres, même à celles que personne n'a écrites.

:::propriete id=prop-racine titre="Dans ℝ, la place est prise"
Dans $\mathbb{R}$, la borne supérieure de l'ensemble des offres est $\sqrt{2}$.
:::

:::demonstration de=prop-racine
**Idée.** Couper $\sqrt{2}$ assez loin après la virgule.

1. Toute offre $x$ vérifie $x > 0$ et $x^2 < 2$, donc $x < \sqrt{2}$ : $\sqrt{2}$ est un majorant.
2. Soit $\varepsilon > 0$. Choisissons $n$ tel que $\dfrac{1}{10^n} < \varepsilon$.
3. Coupons $\sqrt{2}$ après $n$ décimales. Le nombre obtenu est une fraction, inférieure à $\sqrt{2}$ : c'est une offre.
4. Il manque moins de $\dfrac{1}{10^n}$ à cette offre, donc moins que $\varepsilon$ : elle dépasse $\sqrt{2} - \varepsilon$.
:::

La même machine donnera plus loin dans ce module des encadrements de $\sqrt{2}$.

:::point id=P4 type=fraction reponse="41/29"
La machine reçoit $\dfrac{24}{17}$. Que vaut $\dfrac{2x + 2}{x + 2}$ ? Donne une fraction irréductible.
:::

## Dépasser n'importe quel réel {#S5}

« Tout réel est dépassé par un entier. » On a envie de répondre : prends l'entier juste après. Mais cet entier existe-t-il ? C'est la question. Et $S + 1$ dépasse bien $S$, sans être un entier en général.

:::propriete id=prop-archimede titre="ℝ est archimédien"
Pour tout réel $x$, il existe un entier $n$ tel que $n > x$.
:::

:::demonstration de=prop-archimede
**Idée.** Si les entiers avaient un plafond, reculer d'un pas sous le plus bas.

1. Supposons qu'un réel majore tous les entiers. L'ensemble $\mathbb{N}$ est non vide et majoré : il a une borne supérieure $S$.
2. $S - 1 < S$, donc $S - 1$ n'est pas un majorant de $\mathbb{N}$ : il existe un entier $n > S - 1$.
3. Alors $n + 1$ est un entier, et $n + 1 > S$ : $S$ n'est pas un majorant. Contradiction.
:::

Première conséquence : un pas strictement positif, même minuscule, répété assez souvent, dépasse tout. Des gouttes de $0{,}07$ mL finissent par faire plus de $100$ mL : il en faut $1\,429$.

Seconde conséquence : pour tout $\varepsilon > 0$, il existe un entier $n \geq 1$ tel que $\dfrac{1}{n} < \varepsilon$. Il suffit de prendre $n > \dfrac{1}{\varepsilon}$. Aucun réel strictement positif n'est donc plus petit que tous les $\dfrac{1}{n}$. C'est ce qui autorisait, plus haut, à choisir $n$ avec $\dfrac{1}{10^n} < \varepsilon$, car $10^n > n$.

:::exemple titre="Des boîtes emboîtées"
Quels réels sont dans tous les intervalles $\left[3\,; 3 + \dfrac{1}{n}\right[$, pour $n \geq 1$ ?

--- solution ---

1. $3$ est dans chacun d'eux.
2. Soit $x > 3$. L'écart $x - 3$ est strictement positif : il existe $n$ tel que $\dfrac{1}{n} < x - 3$. Alors $x$ n'est pas dans l'intervalle de rang $n$.
3. L'ensemble cherché est $\{3\}$. Avec $\left]3\,; 3 + \dfrac{1}{n}\right[$, crochet ouvert à gauche, il serait vide.
:::

:::point id=P5 type=nombre reponse="3334"
Quel est le plus petit entier $n$ tel que $0{,}3 \times n > 1\,000$ ?
:::

## Comme un quant {#S6}

**Séparer les paquets.** Les nombres $(-1)^n + \dfrac{1}{n}$ mélangent deux listes. Les pairs donnent $1 + \dfrac{1}{n}$, qui descend à partir de $\dfrac{3}{2}$. Les impairs donnent $-1 + \dfrac{1}{n}$, qui descend vers $-1$. La borne supérieure est $\dfrac{3}{2}$, atteinte ; la borne inférieure est $-1$, non atteinte.

**Le plus grand écart.** Si $\sup A = 5$ et $\inf B = 1$, la borne supérieure des différences $a - b$ est $4$ : le haut de l'un contre le bas de l'autre. Pour s'approcher, on partage $\varepsilon$ en deux.

**L'ordre des annonces.** Dans un jeu où l'autre veut te laisser le moins possible, parler en premier rapporte au plus autant que parler en second : en second, on peut toujours rejouer la ligne qu'on aurait annoncée. En notation de bornes, $\sup \inf \leq \inf \sup$.

**Une courbe qui saute, un point qui reste.** Une fonction croissante de $[0\,; 1]$ dans $[0\,; 1]$, même avec des sauts, laisse au moins un nombre en place : $s = \sup \{x : x \leq f(x)\}$. On montre $s \leq f(s)$, puis $f(s) \leq s$.

:::resume
- Majorant : un plafond. Maximum : un plafond qui est dans l'ensemble. Borne supérieure : le plus bas des plafonds, dedans ou non.
- Dans $\mathbb{R}$, toute partie non vide et majorée a une borne supérieure (admis). Dans $\mathbb{Q}$, c'est faux.
- $M = \sup A$ exactement quand $M$ majore $A$ et que, pour tout $\varepsilon > 0$, un élément de $A$ dépasse $M - \varepsilon$.
- Pour calculer : majorer, puis s'approcher.
- Tous les éléments inférieurs à $5$ : on conclut $\sup A \leq 5$, pas mieux.
- Tout réel est dépassé par un entier, et tout écart strictement positif est plus grand qu'un certain $\dfrac{1}{n}$.
:::

:::references
- [exo7-analyse] couvre : les nombres réels, majorants, borne supérieure et sa caractérisation ; en français.
:::
