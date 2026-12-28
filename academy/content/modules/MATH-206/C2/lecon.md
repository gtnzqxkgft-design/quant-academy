## Un écart suspect {#S1}

:::presentation
Cinq cents tickets arrondis, un écart de $3{,}20$ € en fin de journée, et un développeur pressé de rentrer. Personne ne connaît les erreurs une par une. On connaît seulement leur plafond, et cela suffit pour trancher. Ce chapitre apprend à lire une valeur absolue comme une distance, à additionner des erreurs inconnues, à prouver que deux nombres n'en font qu'un, et à glisser une fraction n'importe où sur la droite.
:::

:::objectifs
- Lire $\lvert x - a \rvert \leq \varepsilon$ comme une distance, et passer à l'intervalle dans les deux sens.
- Majorer l'erreur d'une somme, d'une différence, d'une moyenne.
- Conclure que deux réels sont égaux parce que leur écart est plus petit que tout.
- Encadrer un réel avec une partie entière ou des décimales, y compris un réel négatif.
- Construire une fraction entre deux réels, aussi proches soient-ils.
:::

L'avenue, les trottinettes, les tickets et les relevés sont des exemples fictifs.

Un prix arrondi au centime **le plus proche** bouge d'un demi-centime au plus. Vers le haut ou vers le bas : on l'ignore. Si l'on ajoute les erreurs avec leur signe, elles peuvent s'annuler sur deux tickets et s'empiler sur cinq cents. Pour garantir quelque chose, il faut mesurer leur **taille**, sans le signe.

## Une distance, pas un signe {#S2}

:::definition id=def-distance titre="Valeur absolue"
La **valeur absolue** d'un réel $x$ est le plus grand des deux nombres $x$ et $-x$ : $\lvert x \rvert = x$ si $x \geq 0$, et $\lvert x \rvert = -x$ si $x < 0$. C'est la distance de $x$ à $0$.

$\lvert x - a \rvert$ est la **distance** entre $x$ et $a$. Pour une marge $\varepsilon > 0$ :
$$\lvert x - a \rvert \leq \varepsilon \quad \text{équivaut à} \quad a - \varepsilon \leq x \leq a + \varepsilon.$$
:::

La lettre $\varepsilon$ se lit « epsilon ». Dans tout le module, elle désigne une marge **strictement positive**, aussi petite que l'on veut.

Trois conséquences utiles : $\lvert -x \rvert = \lvert x \rvert$ ; $\lvert xy \rvert = \lvert x \rvert \times \lvert y \rvert$ ; $\sqrt{x^2} = \lvert x \rvert$.

:::methode titre="Résoudre |kx + b| ≤ m"
1. Mets $k$ en facteur : $kx + b = k\left(x + \dfrac{b}{k}\right)$.
2. Divise la marge par $\lvert k \rvert$.
3. Écris un **moins** : $x + 2 = x - (-2)$. Le centre est $-2$.
4. Lis l'intervalle : centre moins marge, centre plus marge.
5. Contrôle : au bout de l'intervalle, l'expression doit valoir exactement $m$.
:::

:::exemple titre="Du plus vers le moins"
Résoudre $\lvert 3x + 12 \rvert \leq 6$.

--- solution ---

1. $3x + 12 = 3(x + 4)$, donc $3 \lvert x + 4 \rvert \leq 6$, puis $\lvert x - (-4) \rvert \leq 2$.
2. $x$ est à $2$ au plus de $-4$ : l'ensemble des solutions est $[-6 ; -2]$.
3. Contrôle : $3 \times (-2) + 12 = 6$.
:::

:::exemple titre="De l'intervalle vers la distance"
Écrire $[-1 ; 6]$ sous la forme $\lvert x - a \rvert \leq m$.

--- solution ---

1. Le centre est le milieu : $\dfrac{-1 + 6}{2} = 2{,}5$.
2. La marge va du centre à un bout : $6 - 2{,}5 = 3{,}5$. Ce n'est pas la largeur, qui vaut $7$.
3. L'intervalle s'écrit $\lvert x - 2{,}5 \rvert \leq 3{,}5$.
:::

:::attention
**Le centre annule l'expression.** $\lvert x + 3 \rvert$ mesure la distance à $-3$, pas à $3$ : c'est en $-3$ qu'elle vaut $0$.

**$-a$ n'est pas forcément négatif.** Si $a = -5$, alors $-a = 5$. L'égalité $\lvert -a \rvert = a$ est fausse pour tout $a < 0$.
:::

:::point id=P1 type=ensemble reponse="[-4 ; -1]"
Quel est l'ensemble des réels $x$ tels que $\lvert 2x + 5 \rvert \leq 3$ ?
:::

## Au pire, les erreurs s'ajoutent {#S3}

:::propriete id=prop-triangle titre="Inégalité triangulaire"
Pour tous réels $x$ et $y$, $\lvert x + y \rvert \leq \lvert x \rvert + \lvert y \rvert$.

Il y a égalité si et seulement si $xy \geq 0$, c'est-à-dire quand $x$ et $y$ ne sont pas de signes contraires. En distances : $\lvert a - b \rvert \leq \lvert a - c \rvert + \lvert c - b \rvert$.
:::

:::demonstration de=prop-triangle
$x$ vaut $\lvert x \rvert$ ou $-\lvert x \rvert$, donc $-\lvert x \rvert \leq x \leq \lvert x \rvert$. De même, $-\lvert y \rvert \leq y \leq \lvert y \rvert$. On ajoute :
$$-(\lvert x \rvert + \lvert y \rvert) \leq x + y \leq \lvert x \rvert + \lvert y \rvert.$$
Le nombre $x + y$ est à $\lvert x \rvert + \lvert y \rvert$ au plus de $0$ : c'est l'inégalité annoncée.

**Égalité.** Les deux membres sont positifs, on compare leurs carrés. La différence $(\lvert x \rvert + \lvert y \rvert)^2 - (x + y)^2$ vaut $2(\lvert xy \rvert - xy)$. Elle est nulle exactement quand $xy = \lvert xy \rvert$, donc quand $xy \geq 0$.

**Avec les distances.** On applique le résultat à $x = a - c$ et $y = c - b$.
:::

En l'appliquant plusieurs fois, on majore autant de termes que l'on veut : la taille d'une somme ne dépasse pas la somme des tailles. Si $n$ nombres sont faux de $e$ au plus, leur somme est fausse de $n \times e$ au plus, et leur moyenne de $e$ au plus.

:::propriete id=prop-ecart titre="Écart entre deux tailles"
Pour tous réels $x$ et $y$, $\big\lvert \lvert x \rvert - \lvert y \rvert \big\rvert \leq \lvert x - y \rvert$.
:::

:::demonstration de=prop-ecart
On écrit $x = (x - y) + y$. L'inégalité triangulaire donne $\lvert x \rvert \leq \lvert x - y \rvert + \lvert y \rvert$, donc $\lvert x \rvert - \lvert y \rvert \leq \lvert x - y \rvert$. En échangeant $x$ et $y$, on obtient $\lvert y \rvert - \lvert x \rvert \leq \lvert x - y \rvert$. La différence des tailles et son opposée sont toutes deux majorées : sa valeur absolue aussi.
:::

:::exemple titre="Deux positions, chacune à 5 m près"
Une carte affiche deux trottinettes à $40$ m l'une de l'autre. Chaque position est fausse de $5$ m au plus. Que peut-on garantir sur la vraie distance ?

--- solution ---

1. Les deux erreurs s'ajoutent au pire : $5 + 5 = 10$ m.
2. La vraie distance est à $10$ m au plus de $40$ m : entre $30$ m et $50$ m.
3. Les deux bouts sont possibles : vraies positions l'une vers l'autre, ou dos à dos. On ne peut pas resserrer.
:::

:::attention
**On soustrait les mesures, jamais les erreurs.** L'inégalité $\lvert x - y \rvert \leq \lvert x \rvert - \lvert y \rvert$ est fausse : avec $x = 1$ et $y = -1$, elle dirait $2 \leq 0$.

**« Ça se compense » n'est pas une garantie.** Souvent, des erreurs se compensent en partie. Mais tant que rien ne l'interdit, elles peuvent toutes pencher du même côté.
:::

:::finance sans_donnees="exemple fictif : une journée de 500 tickets"
Un contrôleur ne vérifie pas cinq cents arrondis. Il calcule leur plafond : $500 \times 0{,}005 = 2{,}50$ €. Un écart de $3{,}20$ € dépasse ce plafond de $0{,}70$ € : une autre cause existe, et il la cherche. Un écart de $2$ €, lui, est **compatible** avec l'arrondi, ce qui ne prouve pas que l'arrondi soit coupable.
:::

:::point id=P2 type=nombre reponse="2.5"
$x$ est à $0{,}3$ au plus de $5$, et $y$ à $0{,}2$ au plus de $2$. Quelle est la plus petite valeur possible de $x - y$ ?
:::

## Plus petit que tout {#S4}

:::propriete id=prop-nul titre="Plus petit que tout, donc nul"
Soit $a$ et $b$ deux réels. Si $\lvert a - b \rvert \leq \varepsilon$ pour **tout** $\varepsilon > 0$, alors $a = b$.

Il suffit que $\lvert a - b \rvert \leq \dfrac{1}{n}$ pour tout entier $n \geq 1$.
:::

:::demonstration de=prop-nul
Par l'absurde, supposons $a \neq b$. Alors $d = \lvert a - b \rvert$ est strictement positif, et $\varepsilon = \dfrac{d}{2}$ aussi. L'hypothèse, appliquée à cet $\varepsilon$, donne $d \leq \dfrac{d}{2}$. C'est impossible pour $d > 0$. Donc $a = b$.

**Avec les $\dfrac{1}{n}$.** Soit $\varepsilon > 0$. Comme $\mathbb{R}$ est archimédien, un entier $n \geq 1$ vérifie $\dfrac{1}{n} < \varepsilon$ (vu au chapitre *Le trou à la place de racine de 2*). Donc $\lvert a - b \rvert \leq \varepsilon$, et l'on est ramené au premier cas.
:::

:::exemple titre="0,999… avec une infinité de 9"
Prouver que ce nombre est égal à $1$.

--- solution ---

1. Notons-le $x$. Il est au moins égal à chacune de ses coupures $0{,}9$ ; $0{,}99$ ; $0{,}999$… et ne dépasse pas $1$.
2. La coupure à $n$ chiffres est à $\dfrac{1}{10^n}$ de $1$. Donc $0 \leq 1 - x \leq \dfrac{1}{10^n}$ pour tout $n \geq 1$.
3. Or $10^n \geq n$, donc $0 \leq 1 - x \leq \dfrac{1}{n}$ pour tout $n \geq 1$. L'écart est plus petit que tout : $x = 1$.
:::

:::attention
**Très petit n'est pas nul.** $\dfrac{1}{3}$ et $0{,}3333333333$ sont à moins d'un milliardième l'un de l'autre, et ils sont différents : $\varepsilon = 10^{-11}$ les sépare. Tester quelques $\varepsilon$ ne prouve rien ; il faut les couvrir **tous**.
:::

:::python
```python
# == : « sont-ils égaux ? »
# True : oui    False : non
print(0.1 + 0.2 == 0.3)
# abs : la valeur absolue
# 1e-9 : un milliardième
ecart = abs(0.1 + 0.2 - 0.3)
print(ecart < 1e-9)
```
```sortie
False
True
```
:::

La machine range la plupart des nombres à virgule à peu près. Entre deux résultats de calcul, teste une distance, pas une égalité.

:::point id=P3 type=nombre reponse="3.5"
Un réel $a$ vérifie $\lvert 2a - 7 \rvert \leq \varepsilon$ pour tout $\varepsilon > 0$. Combien vaut $a$ ?
:::

## Couper, puis glisser une fraction {#S5}

:::definition id=def-entiere titre="Partie entière"
La **partie entière** de $x$, notée $E(x)$, est le plus grand entier au plus égal à $x$. C'est le seul entier qui vérifie
$$E(x) \leq x < E(x) + 1.$$
:::

Les livres l'écrivent aussi $\lfloor x \rfloor$. Sur la règle, c'est la graduation entière juste à gauche de $x$, ou $x$ lui-même s'il est entier : $E(7{,}9) = 7$, $E(7) = 7$, $E(-2{,}3) = -3$.

:::propriete id=prop-decimales titre="Encadrement décimal"
Pour tout réel $x$ et tout entier naturel $n$, on pose $d_n = \dfrac{E(10^n x)}{10^n}$. Alors
$$d_n \leq x < d_n + \frac{1}{10^n}.$$
:::

:::demonstration de=prop-decimales
Par définition, $E(10^n x) \leq 10^n x < E(10^n x) + 1$. On divise par $10^n$, qui est strictement positif : le sens des inégalités ne change pas.
:::

:::exemple titre="Couper un nombre négatif"
Encadrer $x = -1{,}273$ au dixième.

--- solution ---

1. $10x = -12{,}73$, et $E(-12{,}73) = -13$.
2. $d_1 = -1{,}3$. L'encadrement est $-1{,}3 \leq -1{,}273 < -1{,}2$.
3. Effacer les chiffres donnerait $-1{,}2$, qui est **au-dessus** de $x$.
:::

:::propriete id=prop-densite titre="Densité des rationnels"
Entre deux réels $a < b$, il existe toujours une fraction : des entiers $p$ et $q \geq 1$ tels que $a < \dfrac{p}{q} < b$. On dit que $\mathbb{Q}$ est **dense** dans $\mathbb{R}$.
:::

:::demonstration de=prop-densite
**Choisir le pas.** $b - a > 0$ et $\mathbb{R}$ est archimédien : il existe un entier $q \geq 1$ tel que $\dfrac{1}{q} < b - a$.

**Poser le pied.** Soit $p = E(qa) + 1$. Alors $p - 1 \leq qa < p$.

**Conclure.** On divise par $q$ : $a < \dfrac{p}{q} \leq a + \dfrac{1}{q} < b$.
:::

L'image à garder : on avance depuis $0$ par pas égaux. Des pas plus courts que le fossé ne peuvent pas l'enjamber.

:::methode titre="Fabriquer une fraction entre a et b"
1. Mesure le fossé $b - a$.
2. Choisis un entier $q$ tel que $\dfrac{1}{q}$ soit strictement plus court.
3. Calcule $p = E(qa) + 1$, le premier entier **après** $qa$.
4. Contrôle : $a < \dfrac{p}{q} < b$.
:::

:::exemple titre="Entre racine de 2 et 1,42"
Trouver une fraction strictement entre $\sqrt{2}$ et $1{,}42$.

--- solution ---

1. $1{,}42 - \sqrt{2} \approx 0{,}0058$. Avec $q = 200$, le pas vaut $0{,}005$ : assez court.
2. $200\sqrt{2} \approx 282{,}84$, donc $p = 283$.
3. $\dfrac{283}{200} = 1{,}415$ est bien entre les deux. La recette ne donne pas la fraction la plus simple : $\dfrac{17}{12}$ convient aussi. Elle ne rate jamais, c'est son seul mérite.
:::

:::attention
**Dense ne veut pas dire « seul ».** Entre $1{,}41$ et $1{,}42$, il y a une infinité de fractions, et aussi $\sqrt{2}$, qui n'en est pas une (vu dans le cours sur les démonstrations).
:::

:::point id=P4 type=nombre reponse="-0.8"
On coupe $x = -0{,}74$ à une décimale : que vaut $d_1$, le plus grand multiple de $\dfrac{1}{10}$ au plus égal à $x$ ?
:::

:::point id=P5 type=nombre reponse="794"
On cherche une fraction entre $\sqrt{7} \approx 2{,}64575$ et $2{,}65$, de dénominateur $q = 300$. Quel numérateur $p$ la recette donne-t-elle ?
:::

## Comme un quant {#S6}

Quatre questions qui demandent une idée plus qu'un calcul. Dans chacune, une valeur absolue se lit comme une distance, ou une garantie remplace une valeur inconnue.

:::methode titre="Ce qu'on attend de toi"
1. Traduis chaque valeur absolue par une phrase : « la distance entre… et… ».
2. Cherche le pire cas, puis demande-toi s'il peut vraiment arriver.
3. Déplace un peu la réponse : qu'est-ce qui augmente, qu'est-ce qui diminue ?
4. Finis par deux phrases sans symbole. Si tu n'y arrives pas, tu n'as pas fini.
:::

:::exemple titre="Deux distances comparées"
Résoudre $\lvert x - 5 \rvert \leq \lvert x + 1 \rvert$ sans séparer de cas.

--- solution ---

1. À gauche, la distance à $5$. À droite, la distance à $-1$.
2. On cherche les points au moins aussi près de $5$ que de $-1$. La frontière est le milieu, $\dfrac{5 + (-1)}{2} = 2$.
3. L'ensemble des solutions est $[2 ; +\infty[$.
:::

:::exemple titre="Deux bornes, puis trois"
Où se placer sur une droite pour que la somme des distances aux points $0$, $4$ et $10$ soit la plus petite ?

--- solution ---

1. Entre $0$ et $10$, la somme des distances à ces deux points vaut $10$, partout.
2. Il reste la distance à $4$ : on la rend nulle en se plaçant à $4$.
3. Le total vaut $10$. Le point du milieu gagne, même si on éloigne le dernier : c'est la **médiane**.
:::

:::resume
- $\lvert x - a \rvert$ est une distance. $\lvert x - a \rvert \leq \varepsilon$ équivaut à $a - \varepsilon \leq x \leq a + \varepsilon$.
- Inégalité triangulaire : $\lvert x + y \rvert \leq \lvert x \rvert + \lvert y \rvert$. Au pire, les erreurs s'ajoutent, même dans une différence.
- $\big\lvert \lvert x \rvert - \lvert y \rvert \big\rvert \leq \lvert x - y \rvert$.
- Si $\lvert a - b \rvert \leq \varepsilon$ pour tout $\varepsilon > 0$, alors $a = b$.
- $E(x) \leq x < E(x) + 1$, et $E(-2{,}3) = -3$.
- Entre deux réels, toujours une fraction : $\dfrac{1}{q}$ plus court que le fossé, puis $p = E(qa) + 1$.
:::

:::references
- [exo7-analyse] couvre : nombres réels, valeur absolue, partie entière, densité des rationnels ; exercices corrigés, en français.
:::
