## L'écart qui fond {#S1}

:::presentation
Une tasse qui refroidit, un condensateur qui se charge, une cuve qui se remplit d'eau salée : trois phénomènes, une seule équation, $y' + p\,y = q$. Ce chapitre apprend à la reconnaître, à la résoudre dans tous les cas, puis à l'écrire soi-même.
:::

:::objectifs
- Reconnaître une équation linéaire du premier ordre.
- La résoudre avec un facteur intégrant.
- Décrire toutes les solutions à partir d'une seule.
- Modéliser un refroidissement, un circuit RC, un mélange.
:::

## Reconnaître {#S2}

:::definition id=def-lineaire titre="Équation linéaire du premier ordre"
Elle s'écrit $y' + p(x)\,y = q(x)$, où $p$ et $q$ sont continues. Si $q = 0$, l'équation est dite **homogène**. Les fonctions $p$ et $q$ peuvent être compliquées : seules comptent les places de $y$ et de $y'$.
:::

:::point id=P1 type=nombre reponse="3"
$x\,y' + 3x\,y = 6x$, avec $x > 0$. Sous la forme $y' + p\,y = q$, que vaut $p$ ?
:::

## Le facteur qui répare {#S3}

:::propriete id=prop-facteur titre="Facteur intégrant"
Soit $P$ une primitive de $p$. Alors $e^P(y' + p\,y) = (y\,e^P)'$. L'équation $y' + p\,y = q$ équivaut donc à $(y\,e^P)' = q\,e^P$, et ses solutions sont $y = e^{-P}(Q + C)$, où $Q$ est une primitive de $q\,e^P$ et $C$ une constante.
:::

:::demonstration de=prop-facteur
$(y\,e^P)' = y'e^P + y\,P'e^P = e^P(y' + p\,y)$, car $P' = p$. Comme $e^P$ n'est jamais nul, multiplier l'équation par $e^P$ ne change pas ses solutions. Sur un intervalle, $(y\,e^P)' = q\,e^P$ équivaut à $y\,e^P = Q + C$. On isole $y$ en multipliant par $e^{-P}$.
:::

:::methode titre="Résoudre une équation linéaire"
1. Écrire $y' + p\,y = q$.
2. Calculer $P$, une primitive de $p$. Une seule suffit.
3. Multiplier par $e^P$ et reconnaître $(y\,e^P)'$.
4. Prendre une primitive, avec sa constante.
5. Isoler $y$, puis utiliser la condition de départ.
:::

:::exemple titre="Un facteur déjà là"
$x\,y' + y = 10x$, avec $x > 0$ et $y(1) = 8$.

--- solution ---

1. À gauche : $(x\,y)'$.
2. $x\,y = 5x^2 + K$, et $8 = 5 + K$, donc $K = 3$.
3. $y = 5x + \frac{3}{x}$, et $y(3) = 16$.
:::

:::point id=P2 type=nombre reponse="5"
$y' + 5y = 3$. Le facteur intégrant s'écrit $e^{kx}$. Que vaut $k$ ?
:::

## Une solution, plus toutes les autres {#S4}

:::propriete id=prop-structure titre="Structure des solutions"
Si $y_p$ est une solution de $y' + p\,y = q$, toutes les solutions sont $y = y_p + Ce^{-P}$. De plus, si $u$ est solution avec le second membre $q_1$ et $v$ avec $q_2$, alors $u + v$ est solution avec $q_1 + q_2$.
:::

:::demonstration de=prop-structure
Soit $y$ une solution, et $d = y - y_p$. Alors $d' + p\,d = q - q = 0$. Donc $(d\,e^P)' = 0$, et $d = Ce^{-P}$. Réciproquement, $y_p + Ce^{-P}$ vérifie l'équation. Pour la somme : $(u + v)' + p(u + v) = q_1 + q_2$.
:::

Pour $y' + a\,y = q$, avec $a$ constant et non nul, on cherche $y_p$ en imitant $q$ :

| Second membre | Forme à essayer |
|---|---|
| un nombre $b$ | le nombre $\frac{b}{a}$ |
| une droite | une droite |
| $b\,e^{mx}$, avec $m \ne -a$ | $k\,e^{mx}$, avec $k = \frac{b}{a + m}$ |
| $b\,e^{-ax}$ | $k\,x\,e^{-ax}$, avec $k = b$ |

:::point id=P3 type=nombre reponse="6"
$y = Ce^{-2x} + 4$, et $y(0) = 10$. Que vaut $C$ ?
:::

## Refroidir {#S5}

:::propriete id=prop-relaxation titre="Loi de Newton"
Un objet à la température $T$, dans un milieu à la température constante $A$, suit $T' = -k(T - A)$ avec $k > 0$. Alors $T = A + (T_0 - A)e^{-kt}$ : l'**écart** avec le milieu est divisé par deux tous les $\frac{\ln 2}{k}$.
:::

:::demonstration de=prop-relaxation
Soit $d = T - A$. Comme $A$ est constante, $d' = T' = -k\,d$. Donc $d = d_0e^{-kt}$, avec $d_0 = T_0 - A$. L'écart est divisé par deux quand $e^{-kt} = \frac{1}{2}$, soit $t = \frac{\ln 2}{k}$.
:::

Cette loi est une approximation : elle décrit bien les petits écarts, dans un air qui circule.

:::point id=P4 type=nombre reponse="-10"
$T' = -0{,}2\,(T - 20)$. Que vaut $T'$ quand $T = 70$ ?
:::

## Charger {#S6}

:::definition id=def-tau titre="Constante de temps"
Un condensateur $C$, une résistance $R$ et une pile $E$ en série donnent $RC\,u' + u = E$. La durée $\tau = RC$ est la constante de temps. Condensateur vide au départ : $u = E(1 - e^{-t/\tau})$.
:::

Au bout de $\tau$, la charge est faite à $63$ % ; au bout de $5\tau$, à plus de $99$ %. Avec des kΩ et des mF, $\tau$ est directement en secondes.

:::point id=P5 type=nombre reponse="6" unite="s"
$R = 2$ kΩ et $C = 3$ mF. Combien vaut $\tau$ ?
:::

## Ce qui entre, ce qui sort {#S7}

:::methode titre="Écrire un bilan"
1. Nommer la quantité $q$ et son unité.
2. Écrire ce qui entre par minute.
3. Écrire ce qui sort par minute : une fraction de $q$.
4. $q'$ est la différence. Contrôler l'équilibre.
:::

Un compte vide qui reçoit $v$ euros par an, au taux continu $k$, suit $y' = k\,y + v$. Sa solution est $y = \frac{v}{k}(e^{kt} - 1)$.

:::point id=P6 type=nombre reponse="30" unite="kg"
Il entre $3$ kg de sel par minute dans une cuve. Chaque minute, un dixième du sel présent s'en va. Vers combien de kilos va-t-on ?
:::

## Comme en examen {#S8}

:::exemple titre="La pièce se réchauffe"
$T' = -0{,}1\,(T - 20 - t)$, et $T(0) = 80$.

--- solution ---

1. $T' + 0{,}1\,T = 2 + 0{,}1\,t$ : linéaire, avec un second membre en droite.
2. On essaie $T = t + k$ : $1 + 0{,}1\,t + 0{,}1\,k = 2 + 0{,}1\,t$, donc $k = 10$.
3. $T = t + 10 + Ce^{-0{,}1t}$, et $80 = 10 + C$, donc $C = 70$.
4. À la longue, $T \approx t + 10$, alors que la pièce est à $t + 20$ : le café suit, avec $10$ °C de retard.
:::

:::attention
Avant tout calcul, cherche la solution constante. Si la condition de départ tombe dessus, l'exercice est fini.
:::

## Récapitulatif {#S9}

:::resume
- Linéaire : $y' + p\,y = q$.
- Facteur : $e^P$, avec $P' = p$.
- Solutions : une particulière, plus $Ce^{-P}$.
- Refroidir : c'est l'écart qui fond.
- Circuit : $\tau = RC$ ; $63$ % après $\tau$.
- Bilan : ce qui entre, moins ce qui sort.
:::

:::references
- [mit-18-03] couvre : les équations linéaires, le facteur intégrant et les modèles de refroidissement et de mélange ; en anglais.
:::
