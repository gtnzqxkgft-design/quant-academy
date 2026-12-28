## L'ordre « quart de tour » {#S1}

:::presentation
Une carte au trésor inutilisable, un robot qui tourne, un circuit électrique, un fonds qui corrige toujours un jour trop tard. Un seul outil les traite tous : un nombre qui fait tourner. Ce chapitre le construit à partir d'un geste, apprend à calculer avec lui, puis s'en sert pour résoudre des équations que le lycée déclarait sans solution. Il sert en électricité, en robotique, en traitement du signal, et partout où une grandeur oscille.
:::

:::objectifs
- Voir $i$ comme un quart de tour, et en déduire $i^2 = -1$ sans l'apprendre par cœur.
- Additionner, multiplier et diviser des nombres complexes, puis contrôler ses résultats.
- Calculer un module et un argument, et savoir quand un croquis sauve la réponse.
- Résoudre une équation du second degré dont le discriminant est négatif.
- Mettre une inconnue dans un calcul et constater qu'elle s'efface.
:::

L'île, le robot, les circuits et le fonds sont des exemples fictifs. La carte au trésor est une énigme célèbre : le chêne est en $(0 ; 0)$, le pin en $(60 ; 0)$, et la potence a disparu.

Sur une droite graduée, multiplier par $-1$ fait un demi-tour autour de $0$. Quel ordre, donné deux fois, ferait ce demi-tour ? Aucun nombre réel ne convient, car un carré de nombre réel n'est jamais négatif. Dans le plan, en revanche, la réponse est un geste : le quart de tour vers la gauche, qui envoie $(x ; y)$ sur $(-y ; x)$. Fait deux fois, il envoie $(x ; y)$ sur $(-x ; -y)$.

:::definition id=def-i titre="Le nombre i"
Le point $(1 ; 0)$ se note $1$, et le point $(0 ; 1)$ se note $i$. **Multiplier par $i$**, c'est tourner d'un quart de tour vers la gauche autour de $0$. Deux quarts de tour font un demi-tour : $i^2 = -1$.
:::

:::definition id=def-complexe titre="Nombre complexe"
Un **nombre complexe** est un nombre $z = a + bi$, où $a$ et $b$ sont réels. Il désigne le point $(a ; b)$ du plan. $a$ est sa **partie réelle**, $b$ sa **partie imaginaire**. Deux nombres complexes sont égaux quand ils ont la même partie réelle et la même partie imaginaire. On les ajoute partie par partie :
$$(a + bi) + (c + di) = (a + c) + (b + d)i.$$
:::

:::attention
La partie imaginaire de $4 - 7i$ est $-7$, pas $-7i$ : c'est un nombre réel, qui compte des pas vers la gauche. Le mot « imaginaire » est un accident de l'histoire. $i$ n'est ni plus ni moins imaginaire que $-1$.
:::

Un robot garde deux nombres : sa position et sa direction. Avancer de $p$, c'est ajouter $p$ fois la direction ; tourner à gauche, c'est multiplier la direction par $i$. Les directions successives sont $1$, $i$, $-1$, $-i$, puis de nouveau $1$ : les puissances de $i$ se répètent de quatre en quatre.

:::exemple titre="Une grande puissance"
Calcule $i^{2\,026}$.

--- solution ---

1. $i^4 = 1$ : quatre quarts de tour ramènent au départ.
2. $2\,026 = 4 \times 506 + 2$ : les $506$ tours complets ne changent rien.
3. Il reste $i^2 = -1$.
:::

:::point id=P1 type=expression variables=i forme=reduite reponse="-i"
Calcule $i^{103}$. Réponds par $1$, $i$, $-1$ ou $-i$.
:::

## Multiplier, c'est tourner et agrandir {#S2}

Que fait l'ordre « par $2 + i$ » à une flèche $w$ ? Il donne deux fois $w$, plus une fois $w$ tournée d'un quart de tour. Pour $w = 1 + 3i$ : $(2 + 6i) + (-3 + i) = -1 + 7i$. Appliqué à tout le plan, il tourne et agrandit chaque figure sans la déformer.

:::definition id=def-produit titre="Produit de deux nombres complexes"
$(a + bi)(c + di) = (ac - bd) + (ad + bc)i.$ On n'apprend pas cette formule : on distribue comme avec des lettres, puis on remplace $i^2$ par $-1$.
:::

Avec ces définitions, toutes les règles habituelles restent vraies : on peut changer l'ordre des termes et des facteurs, distribuer, utiliser les identités remarquables. Un produit est nul seulement si l'un des facteurs est nul.

:::exemple titre="Un produit, un carré"
Calcule $(4 - i)(2 + 3i)$, puis $(1 + 2i)^2$.

--- solution ---

1. $8 + 12i - 2i - 3i^2 = 8 + 10i + 3 = 11 + 10i$.
2. $1^2 + 2 \times 1 \times 2i + (2i)^2 = 1 + 4i - 4 = -3 + 4i$.
:::

:::attention
$(2i)^2 = -4$, et non $4$. Et $(1 + 2i)^2$ n'est pas $1 + (2i)^2$ : le double produit $4i$ compte.
:::

Tourner à droite défait un quart de tour à gauche. L'ordre est $-i$, car $-i \times i = 1$. De la potence $10 + 20i$ au chêne $0$, le déplacement est $-10 - 20i$. Après un virage à droite, il devient $-i(-10 - 20i) = -20 + 10i$.

:::python
```python
lieu = 0
cap = 1
for pas in [3, 2, 4]:
    lieu = lieu + pas * cap
    cap = cap * 1j
print(int(lieu.real))
print(int(lieu.imag))
```
```sortie
-1
2
```
:::

Python écrit `1j` pour $i$ : en électricité, la lettre $i$ désigne déjà le courant. `real` et `imag` donnent les deux parties.

:::point id=P2 type=expression variables=i forme=reduite reponse="8-i"
Calcule $(3 - 2i)(2 + i)$. Écris $a + bi$.
:::

## Diviser, c'est défaire {#S3}

$(3 + i)(3 - i) = 9 - i^2 = 10$ : les termes en $i$ ont disparu. Changer un seul signe suffit à rendre un produit réel.

:::definition id=def-conjugue titre="Conjugué"
Le **conjugué** de $z = a + bi$ est $\overline z = a - bi$. C'est le reflet du point $z$ dans l'axe horizontal. On a
$$z\overline z = a^2 + b^2.$$
:::

En effet, $(a + bi)(a - bi) = a^2 - abi + abi - b^2i^2 = a^2 + b^2$. Ce nombre est réel, et strictement positif si $z \neq 0$.

:::propriete id=prop-quotient titre="Quotient"
Si $w \neq 0$, alors $\dfrac{z}{w} = \dfrac{z\overline w}{w\overline w}$, et le bas est un nombre réel.
:::

:::exemple titre="Une division, puis son contrôle"
Calcule $\dfrac{3 + i}{2 - i}$.

--- solution ---

1. Le conjugué du bas est $2 + i$. On multiplie en haut et en bas : la fraction ne change pas.
2. Bas : $2^2 + 1^2 = 5$. Haut : $(3 + i)(2 + i) = 6 + 5i + i^2 = 5 + 5i$.
3. $\dfrac{5 + 5i}{5} = 1 + i$.
4. Contrôle : $(1 + i)(2 - i) = 2 + i - i^2 = 3 + i$.
:::

:::attention
On ne divise pas « étage par étage » : $\dfrac{1 + 8i}{2 + i}$ n'est pas $\dfrac{1}{2} + 8i$. Le contrôle par la multiplication le montre en une ligne.
:::

:::point id=P3 type=expression variables=i forme=reduite reponse="2+3i"
Calcule $\dfrac{1 + 8i}{2 + i}$. Écris $a + bi$.
:::

## Longueur et direction {#S4}

:::definition id=def-module titre="Module"
Le **module** de $z = a + bi$ est sa distance à $0$ : $\lvert z \rvert = \sqrt{a^2 + b^2}$. Donc $\lvert z \rvert^2 = z\overline z$.
:::

C'est le théorème de Pythagore, avec les longueurs $\lvert a \rvert$ et $\lvert b \rvert$. Pour un nombre réel, le module est la valeur absolue.

:::propriete id=prop-module titre="Module d'un produit, d'une somme"
Pour tous $z$ et $w$ : $\lvert zw \rvert = \lvert z \rvert \lvert w \rvert$. Si $w \neq 0$, $\left\lvert \dfrac{z}{w} \right\rvert = \dfrac{\lvert z \rvert}{\lvert w \rvert}$. Et
$$\left\lvert \lvert z \rvert - \lvert w \rvert \right\rvert \leq \lvert z + w \rvert \leq \lvert z \rvert + \lvert w \rvert.$$
:::

:::demonstration de=prop-module
**Idée.** Développer, et voir deux doubles produits s'annuler.

1. Avec $z = a + bi$ et $w = c + di$ : $\lvert zw \rvert^2 = (ac - bd)^2 + (ad + bc)^2$.
2. Les termes $-2abcd$ et $+2abcd$ s'annulent. Il reste $a^2c^2 + b^2d^2 + a^2d^2 + b^2c^2 = (a^2 + b^2)(c^2 + d^2)$.
3. Donc $\lvert zw \rvert^2 = \lvert z \rvert^2 \lvert w \rvert^2$. Un module est positif : on prend la racine.
4. Pour le quotient, on pose $q = \dfrac{z}{w}$. Alors $qw = z$, donc $\lvert q \rvert \lvert w \rvert = \lvert z \rvert$.
5. Pour la somme : $0$, $z$ et $z + w$ sont les sommets d'un triangle, peut-être aplati. Un côté ne dépasse jamais la somme des deux autres, et n'est jamais plus court que leur différence.
:::

:::attention
Il n'y a pas d'ordre entre nombres complexes qui respecte les règles de calcul habituelles. Si $i$ était positif, son carré $-1$ le serait aussi ; si $i$ était négatif, $-i$ serait positif, et son carré vaut encore $-1$. On compare des modules, pas des nombres complexes.
:::

Une longueur ne suffit pas pour viser : il faut une direction. Pour $-1 + i$, la pente vaut $-1$, et $\operatorname{arctan}(-1) = -45$°. Cet angle vise en bas à droite, alors que le point est en haut à gauche : $1 - i$ a la même pente.

:::definition id=def-argument titre="Argument"
Soit $z = a + bi$ non nul. Son **argument**, noté $\operatorname{arg}(z)$, est l'angle $\theta$ de $\left]-\pi ; \pi\right]$ dont il faut tourner depuis la direction de $1$ pour viser $z$. On a $\cos\theta = \dfrac{a}{\lvert z \rvert}$ et $\sin\theta = \dfrac{b}{\lvert z \rvert}$. Le nombre $0$ n'a pas d'argument.
:::

En pratique : si $b \geq 0$, $\theta = \operatorname{arccos}\left(\dfrac{a}{\lvert z \rvert}\right)$ ; si $b < 0$, on met un signe moins devant. Le croquis dit dans quel cas on est.

:::exemple titre="Un point en bas à gauche"
Trouve le module et l'argument de $z = -\sqrt 3 - i$.

--- solution ---

1. Croquis : en bas à gauche. L'angle est entre $-\pi$ et $-\dfrac{\pi}{2}$.
2. $\lvert z \rvert = \sqrt{3 + 1} = 2$.
3. $\cos\theta = -\dfrac{\sqrt 3}{2}$ : c'est $\dfrac{5\pi}{6}$ ou $-\dfrac{5\pi}{6}$. Le point est en bas : $\theta = -\dfrac{5\pi}{6}$.
:::

En courant alternatif, une bobine de $8$ ohms en série avec une résistance de $6$ ohms se compte « sur le côté » : $6 + 8i$ ohms. Son module vaut $10$ ohms, pas $14$. Sous $50$ volts, le courant vaut donc $5$ ampères.

:::point id=P4 type=nombre reponse="25"
Calcule $\lvert 7 - 24i \rvert$.
:::

:::point id=P5 type=expression reponse="5pi/6"
Quel est l'argument de $-\sqrt 3 + i$, dans $\left]-\pi ; \pi\right]$ ? Valeur exacte, en radians.
:::

## Quand Δ est négatif {#S5}

$x^2 - 4x + 13 = 0$ a pour discriminant $-36$. Or $(6i)^2 = -36$. La démonstration du lycée tient toujours : $(2x - 4)^2 = -36$, donc $2x - 4 = 6i$ ou $2x - 4 = -6i$. Les solutions sont $2 + 3i$ et $2 - 3i$.

:::propriete id=prop-delta titre="Second degré, discriminant négatif"
Soit $a$, $b$, $c$ **réels**, avec $a \neq 0$ et $\Delta = b^2 - 4ac < 0$. L'équation $ax^2 + bx + c = 0$ a exactement deux solutions complexes, conjuguées l'une de l'autre :
$$\dfrac{-b + i\sqrt{-\Delta}}{2a} \quad\text{et}\quad \dfrac{-b - i\sqrt{-\Delta}}{2a}.$$
:::

:::demonstration de=prop-delta
**Idée.** Refaire le carré complété, et reconnaître $\Delta$ comme un carré.

1. En multipliant par $4a$, l'équation devient $(2ax + b)^2 = \Delta$.
2. Comme $-\Delta > 0$, $\left(i\sqrt{-\Delta}\right)^2 = -(-\Delta) = \Delta$.
3. Donc $\left(2ax + b - i\sqrt{-\Delta}\right)\left(2ax + b + i\sqrt{-\Delta}\right) = 0$. Un des facteurs est nul : on isole $x$.
:::

Si $z$ et $\overline z$ sont ces solutions, $z + \overline z = -\dfrac{b}{a}$ et $z\overline z = \lvert z \rvert^2 = \dfrac{c}{a}$. On lit donc leur module dans l'équation, sans la résoudre.

:::attention
N'écris pas $\sqrt{-36}$. Deux nombres ont pour carré $-36$, $6i$ et $-6i$, et aucun des deux n'est « le positif ». Et la règle des solutions conjuguées demande des coefficients réels : $x^2 = 2i$ a pour solutions $1 + i$ et $-1 - i$.
:::

:::finance sans_donnees="exemple fictif : un fonds qui corrige sa position avec un jour de retard"
L'écart de demain vaut celui d'aujourd'hui moins la moitié de celui d'hier. En partant de $16$ et $16$, on obtient $8$, $0$, $-4$, $-4$, $-2$, $0$, $1$ : l'écart oscille et s'éteint. Chercher des écarts de la forme $x^n$ donne $x^{n+1} = x^n - 0{,}5\,x^{n-1}$, donc $x^2 - x + 0{,}5 = 0$. Les solutions sont $0{,}5 + 0{,}5i$ et $0{,}5 - 0{,}5i$, de module $\sqrt{0{,}5} \approx 0{,}71$. Un module inférieur à $1$ annonce l'extinction. Le lien entre solutions complexes et oscillation est expliqué au chapitre suivant.
:::

:::point id=P6 type=expression variables=i forme=reduite reponse="-2+4i"
Résous $x^2 + 4x + 20 = 0$. Donne la solution dont la partie imaginaire est positive.
:::

## Comme un quant {#S6}

**La potence.** On l'appelle $z$. Le chêne est en $0$, le pin en $d$.

1. Au chêne, à droite : premier piquet en $0 - i(0 - z) = iz$.
2. Au pin, à gauche : second piquet en $d + i(d - z)$.
3. Leur somme vaut $d + id$. Le milieu est $\dfrac{d + id}{2}$, sans aucun $z$.

Avec $d = 60$, le trésor est en $30 + 30i$, où que soit la potence. Si les deux virages étaient à droite, le milieu serait $30 - 30i + iz$ : il faudrait retrouver la potence.

**La spirale.** Un robot avance de $1$, tourne à gauche, avance de $2$, tourne, et ainsi de suite jusqu'à $100$. Quatre avances de suite donnent $1 + 2i - 3 - 4i = -2 - 2i$, et les quatre suivantes aussi. Vingt-cinq groupes : $-50 - 50i$.

**Un module sans résoudre.** Les solutions de $x^2 - 1{,}1x + 0{,}64 = 0$ ne sont pas réelles. Elles sont conjuguées, leur produit est $0{,}64$, donc leur module est $0{,}8$.

**Deux carrés.** $5 = \lvert 2 + i \rvert^2$ et $29 = \lvert 5 + 2i \rvert^2$. Or $(2 + i)(5 + 2i) = 8 + 9i$, donc $145 = 8^2 + 9^2$. Avec un conjugué, $(2 + i)(5 - 2i) = 12 + i$, donc $145 = 12^2 + 1^2$.

:::resume
- $i$ est un quart de tour vers la gauche. Deux quarts de tour : $i^2 = -1$. Quatre : $i^4 = 1$.
- $a + bi$ : $a$ pas devant, $b$ pas à gauche. On ajoute partie par partie.
- On multiplie en distribuant, puis on remplace $i^2$ par $-1$.
- $\overline z = a - bi$ et $z\overline z = a^2 + b^2$. Pour diviser, on multiplie en haut et en bas par le conjugué du bas, puis on contrôle.
- $\lvert z \rvert = \sqrt{a^2 + b^2}$ et $\lvert zw \rvert = \lvert z \rvert \lvert w \rvert$. La somme, elle, se borne.
- L'argument est un angle de $\left]-\pi ; \pi\right]$ : croquis d'abord, cosinus ensuite, signe selon le haut ou le bas.
- Coefficients réels et $\Delta < 0$ : deux solutions conjuguées, dont le produit est le carré du module.
:::

:::references
- [exo7-algebre] couvre : nombres complexes, conjugué, module, argument, équations du second degré ; en français.
:::
