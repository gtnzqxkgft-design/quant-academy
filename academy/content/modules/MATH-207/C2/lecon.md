## Chercher sans formule {#S1}

:::presentation
Une fonction continue sur un segment a trois qualités. Elle atteint toutes les valeurs entre celles de ses bords. Elle a un maximum et un minimum. Un même delta y sert pour tous les points. Les trois démonstrations suivent la même idée : on fabrique une suite, elle a une limite, et cette limite ne peut pas sortir du segment.
:::

:::objectifs
- Encadrer une solution avec le théorème des valeurs intermédiaires.
- Dire combien de coupes il faut pour une précision donnée.
- Démontrer qu'un maximum existe, et trouver le cas où il manque.
- Expliquer ce que la continuité uniforme ajoute à la continuité.
:::

Un segment est un intervalle $[a ; b]$ : il est borné, et il contient ses deux bords.

## Coincer une solution {#S2}

:::propriete id=prop-tvi titre="Théorème des valeurs intermédiaires"
Si $f$ est continue sur $[a ; b]$, alors $f$ atteint toutes les valeurs comprises entre $f(a)$ et $f(b)$. En particulier, si $f(a)$ et $f(b)$ sont de signes contraires, $f$ s'annule au moins une fois entre $a$ et $b$.
:::

Le théorème donne au moins une solution. Il ne dit ni où elle est, ni s'il y en a d'autres.

:::methode titre="Resserrer par dichotomie"
1. Écris le problème sous la forme $g(x) = 0$, avec $g$ continue.
2. Trouve deux bords où $g$ a des signes contraires.
3. Calcule $g$ au milieu. Si c'est 0, tu as fini.
4. Sinon, garde la moitié où le signe change, et recommence.

Après $n$ coupes, le segment mesure $\frac{b - a}{2^n}$.
:::

:::exemple titre="Deux coupes"
Encadrer une solution de $x^3 + x = 5$.

--- solution ---

1. On pose $g(x) = x^3 + x - 5$, un polynôme, donc une fonction continue.
2. $g(1) = -3$ et $g(2) = 5$ : une solution existe entre 1 et 2.
3. $g(1{,}5) = -0{,}125$ : on garde $[1{,}5 ; 2]$.
4. $g(1{,}75) \approx 2{,}11$ : on garde $[1{,}5 ; 1{,}75]$, de longueur 0,25.
:::

:::point id=P1 type=nombre reponse="0.5"
$f$ est continue et change de signe sur $[0 ; 8]$. On coupe 4 fois en deux. Quelle est la longueur du segment gardé ?
:::

## Pourquoi le zéro existe {#S3}

:::demonstration de=prop-tvi
**Se ramener à zéro.** Soit $v$ une valeur entre $f(a)$ et $f(b)$. On suppose $f(a) \leq v \leq f(b)$ ; dans l'autre cas, on raisonne avec $-f$ et $-v$. On pose $g(x) = f(x) - v$. Elle est continue, et $g(a) \leq 0 \leq g(b)$.

**Construire.** On part de $a_0 = a$ et $b_0 = b$. À chaque étape, on calcule $g$ au milieu $m$ de $[a_n ; b_n]$. Si $g(m) \geq 0$, on garde $[a_n ; m]$. Sinon, on garde $[m ; b_n]$. Ainsi, $g(a_n) \leq 0 \leq g(b_n)$ à chaque étape, et $b_n - a_n = \frac{b - a}{2^n}$.

**Trouver la limite.** La suite $(a_n)$ est croissante et majorée par $b$ : elle converge. La suite $(b_n)$ est décroissante et minorée par $a$ : elle converge. Leur différence tend vers 0, donc elles ont la même limite $c$. Comme $a \leq a_n \leq b$, on a aussi $a \leq c \leq b$.

**Passer aux images.** $g$ est continue en $c$, donc $g(a_n)$ et $g(b_n)$ tendent vers $g(c)$.

**Conclure.** Une inégalité large se conserve à la limite. De $g(a_n) \leq 0$, on tire $g(c) \leq 0$. De $g(b_n) \geq 0$, on tire $g(c) \geq 0$. Donc $g(c) = 0$, c'est-à-dire $f(c) = v$.
:::

Voici ce qui casse quand une hypothèse manque.

- **Sans continuité.** Sur $[0 ; 2]$, $f(x) = -1$ si $x < 1$, et $f(x) = 1$ sinon. Les bords tendent vers 1, mais $f(a_n) = -1$ ne tend pas vers $f(1) = 1$.
- **Avec un trou.** Sur les rationnels de 1 à 2, $x^2 - 2$ change de signe sans s'annuler. La limite des bords est $\sqrt{2}$, hors de l'ensemble.
- **Sans changement de signe.** $x^2 + 1$ sur $[-1 ; 1]$ ne s'annule pas.

:::point id=P2 type=nombre reponse="0"
$f$ est continue. Les suites $a_n$ et $b_n$ tendent vers 1,5, avec $f(a_n) \leq 0 \leq f(b_n)$ pour tout $n$. Que vaut $f(1{,}5)$ ?
:::

## Le point le plus haut {#S4}

La **borne supérieure** d'un ensemble de nombres est le plus petit de ses plafonds. Un **maximum** est une borne supérieure atteinte. Sur $[0 ; 1[$, la fonction $f(x) = x$ a pour borne supérieure 1, et n'a pas de maximum.

:::propriete id=prop-bornes titre="Théorème des bornes atteintes"
Si $f$ est continue sur un segment $[a ; b]$, alors $f$ est bornée, et elle atteint son maximum et son minimum.
:::

Essai : $f(x) = x(6 - x)$ sur $[1 ; 4]$. On a $f(3) = 9$ et $9 - f(x) = (x - 3)^2 \geq 0$ : le maximum est 9, atteint en 3. Le minimum est 5, atteint au bord, en 1.

:::demonstration de=prop-bornes
**$f$ est majorée.** Supposons le contraire. Pour chaque entier $n$, il existe alors $x_n$ dans $[a ; b]$ avec $f(x_n) \geq n$. La suite $(x_n)$ est bornée : par le théorème de Bolzano, on en extrait une suite qui converge vers un nombre $c$. Comme tous les $x_n$ sont entre $a$ et $b$, la limite $c$ l'est aussi. $f$ est continue en $c$, donc les images de la suite extraite tendent vers $f(c)$. Mais ces images dépassent des entiers de plus en plus grands, donc elles tendent vers l'infini. C'est absurde.

**Le maximum est atteint.** $f$ est majorée, donc ses valeurs ont une borne supérieure $M$. Pour chaque $n \geq 1$, le nombre $M - \frac{1}{n}$ n'est pas un plafond : il existe $x_n$ avec $M - \frac{1}{n} < f(x_n) \leq M$. Donc $f(x_n)$ tend vers $M$. On extrait encore une suite qui converge vers un $c$ de $[a ; b]$. Ses images tendent vers $f(c)$ par continuité, et vers $M$ par construction. Une limite est unique, donc $f(c) = M$.

**Le minimum.** On applique ce qui précède à $-f$, qui est continue. Le maximum de $-f$ est l'opposé du minimum de $f$.
:::

Voici ce qui casse quand une hypothèse manque.

- **Un bord exclu.** $\frac{1}{x}$ sur $]0 ; 1]$ : les points $\frac{1}{n}$ ont pour images $n$, et leur limite 0 est hors de l'ensemble.
- **Un ensemble non borné.** $f(x) = x$ sur $[0 ; +\infty[$ : on ne peut plus extraire de suite qui converge des points $x_n = n$.
- **Un saut.** Sur $[0 ; 2]$, $f(x) = x$ si $x < 1$, et 0 sinon : la valeur 1 est approchée, pas atteinte.

:::attention
Le théorème donne des conditions suffisantes. Une fonction peut avoir un maximum sans elles : $1 - x^2$ sur tous les réels a pour maximum 1.
:::

:::point id=P3 type=nombre reponse="9"
$f(x) = x^2$ sur $[-3 ; 2]$. Quel est son maximum ?
:::

## Un seul delta pour tous {#S5}

:::definition id=def-uniforme titre="Continuité uniforme"
$f$ est uniformément continue sur un ensemble $I$ si, pour tout $\varepsilon > 0$, il existe un $\delta > 0$ tel que, pour **tous** les points $x$ et $y$ de $I$, $\lvert x - y \rvert < \delta$ donne $\lvert f(x) - f(y) \rvert < \varepsilon$.
:::

Dans la continuité en un point, $\delta$ peut dépendre de $\varepsilon$ et du point. Ici, il ne dépend plus que de $\varepsilon$.

Essai : $f(x) = x^2$ sur $[0 ; 5]$. On écrit $\lvert x^2 - y^2 \rvert = (x + y)\lvert x - y \rvert$, et $x + y \leq 10$. Donc $\delta = \frac{\varepsilon}{10}$ convient partout.

:::propriete id=prop-heine titre="Théorème de Heine"
Une fonction continue sur un segment y est uniformément continue.
:::

:::demonstration de=prop-heine
Supposons le contraire. Il existe alors un $\varepsilon > 0$ pour lequel aucun $\delta$ ne convient. En particulier, $\delta = \frac{1}{n}$ ne convient pas : pour chaque $n \geq 1$, il existe $x_n$ et $y_n$ dans $[a ; b]$ avec $\lvert x_n - y_n \rvert < \frac{1}{n}$ et $\lvert f(x_n) - f(y_n) \rvert \geq \varepsilon$.

La suite $(x_n)$ est bornée. Par le théorème de Bolzano, on en extrait une suite qui converge vers un $c$, et $c$ est dans $[a ; b]$. Les $y_n$ de mêmes rangs sont à moins de $\frac{1}{n}$ des $x_n$ : ils tendent aussi vers $c$.

$f$ est continue en $c$, donc les images des deux suites extraites tendent vers $f(c)$. Leur écart tend vers 0. Or il est au moins égal à $\varepsilon$ à chaque rang. C'est absurde.
:::

Voici ce qui casse quand une hypothèse manque.

- **Un bord exclu.** $\frac{1}{x}$ sur $]0 ; 1]$ : $\frac{1}{n}$ et $\frac{1}{n+1}$ se rapprochent, leurs images $n$ et $n + 1$ restent à distance 1.
- **Un ensemble non borné.** $x^2$ sur tous les réels : entre $n$ et $n + \frac{1}{n}$, l'image augmente de $2 + \frac{1}{n^2}$, donc de plus de 2.
- **Un saut.** De part et d'autre d'un saut, deux points très proches ont des images éloignées.

:::point id=P4 type=nombre reponse="0.05"
Sur $[0 ; 3]$, on a $\lvert x^2 - y^2 \rvert \leq 6 \lvert x - y \rvert$. Quel est le plus grand $\delta$ que cette inégalité te donne pour $\varepsilon = 0{,}3$ ?
:::

## Comme en entretien {#S6}

:::exemple titre="Un point fixe"
$f$ est continue sur $[0 ; 1]$, et ses valeurs sont entre 0 et 1. Montrer qu'il existe $c$ avec $f(c) = c$.

--- solution ---

1. On pose $g(x) = f(x) - x$. C'est une différence de fonctions continues, donc $g$ est continue.
2. $g(0) = f(0) \geq 0$, et $g(1) = f(1) - 1 \leq 0$.
3. 0 est entre $g(1)$ et $g(0)$. Par le théorème des valeurs intermédiaires, il existe $c$ avec $g(c) = 0$, donc $f(c) = c$.
4. **À dire** : « Je soustrais $x$, et la différence change de signe entre les bords. Elle est continue, donc elle s'annule. »
:::

:::exemple titre="Le taux de la mission, sur un exemple inventé"
L'écart vaut −40 € à 2 % et +25 € à 4 %, et il varie sans saut. Combien de coupes faut-il pour un centième de point ?

--- solution ---

1. **Existence** : l'écart est continu et change de signe, donc il s'annule entre 2 % et 4 %.
2. **Longueur** : le segment mesure 2 points. On veut $\frac{2}{2^n} \leq 0{,}01$, donc $2^n \geq 200$.
3. **Nombre de coupes** : $2^7 = 128$ et $2^8 = 256$, donc 8 coupes.
4. **Limite** : si l'écart sautait pour un certain taux, le changement de signe ne prouverait plus rien.
:::

**Ton tour.** Choisis une équation que tu ne sais pas résoudre, par exemple $x^3 + x = 4$. Trouve deux bords de signes contraires, puis fais trois coupes à la main. Pour chaque ligne, dis quelle hypothèse tu utilises.

## Récapitulatif {#S7}

:::resume
- Continue sur un segment : toutes les valeurs entre celles des bords.
- Dichotomie : $n$ coupes divisent la longueur par $2^n$.
- Un maximum et un minimum, tous deux atteints.
- Continuité uniforme : un même $\delta$ partout.
- Bord exclu : le maximum et le delta commun peuvent manquer.
- Saut : les trois théorèmes peuvent tomber.
:::

:::references
- [exo7-analyse] couvre : les nombres réels, les suites et les fonctions continues ; en français.
- [mit-18-100a] couvre : un cours complet d'analyse réelle, dont les suites et la continuité ; en anglais.
:::
