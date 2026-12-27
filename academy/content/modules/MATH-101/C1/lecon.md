## Nombres et priorités opératoires {#S1}

:::presentation
Avant d'étudier des rendements, des valorisations ou des probabilités, il faut savoir calculer juste avec des nombres exacts. Ce chapitre reprend trois outils dont tu te serviras chaque semaine pendant tout le cursus : l'ordre dans lequel on effectue les opérations, le calcul avec des fractions et les pourcentages. Le dernier est central en finance : un rendement est un pourcentage, et deux rendements successifs se combinent par une multiplication, pas par une addition. Les priorités opératoires sont une convention d'écriture ; toutes les règles sur les fractions et les pourcentages, en revanche, sont démontrées à partir de quelques définitions, pour que tu saches non seulement les appliquer, mais aussi pourquoi elles sont vraies.
:::

:::objectifs
- Calculer une expression en respectant les priorités opératoires, y compris avec des signes moins et des carrés.
- Simplifier une fraction, puis additionner, soustraire, multiplier et diviser des fractions en sachant justifier chaque règle.
- Passer d'un taux de variation en % à un coefficient multiplicateur, et inversement.
- Calculer l'effet de plusieurs variations successives et la variation qui en annule une autre.
:::

Les nombres que tu manipules appartiennent à des familles emboîtées. Les nommer précisément évite des confusions plus tard, par exemple quand une réponse doit être « un entier » ou « une fraction irréductible ».

:::definition id=def-ensembles titre="Les ensembles de nombres"
- $\mathbb{N}$ est l'ensemble des entiers naturels : $0, 1, 2, 3, \dots$
- $\mathbb{Z}$ est l'ensemble des entiers relatifs : $\dots, -2, -1, 0, 1, 2, \dots$
- $\mathbb{Q}$ est l'ensemble des nombres rationnels : les quotients $\dfrac{a}{b}$ d'un entier relatif $a$ par un entier relatif $b$ non nul. Un décimal comme $0{,}75 = \dfrac{75}{100}$ est un rationnel.
- $\mathbb{R}$ est l'ensemble des nombres réels : tous les nombres de la droite graduée, y compris ceux qui ne s'écrivent pas comme quotient de deux entiers, comme $\sqrt{2}$ ou $\pi$.

On a $\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$, où le symbole $\subset$ se lit « est contenu dans ».
:::

Une expression comme $2 + 3 \times 4$ n'a qu'une seule valeur parce que tout le monde applique la même convention : la multiplication passe avant l'addition, donc $2 + 3 \times 4 = 2 + 12 = 14$, et non $5 \times 4 = 20$. Cette convention n'est pas un théorème, c'est une règle d'écriture partagée, exactement comme les règles de Python que tu verras dans le module INFO-101.

:::definition id=def-priorites titre="Priorités opératoires"
Pour calculer une expression, on effectue dans cet ordre :

1. les calculs entre parenthèses, en commençant par les plus intérieures ;
2. les puissances (par exemple les carrés) ;
3. les multiplications et les divisions, de gauche à droite ;
4. les additions et les soustractions, de gauche à droite.

Une barre de fraction joue le rôle de parenthèses : dans $\dfrac{8 + 4}{2 + 1}$, on calcule le numérateur et le dénominateur avant de diviser, ce qui donne $\dfrac{12}{3} = 4$.
:::

Pour les nombres négatifs, tu as besoin de la règle des signes. Le produit de deux nombres de même signe est positif, le produit de deux nombres de signes contraires est négatif : $(-4) \times (-6) = 24$ et $(-4) \times 6 = -24$. Soustraire un nombre revient à ajouter son opposé : $5 - (-3) = 5 + 3 = 8$. Enfin, on écrit souvent $ab$ au lieu de $a \times b$ quand $a$ et $b$ sont des lettres : $2x$ signifie $2 \times x$.

:::attention
$-3^2 = -9$ et non $9$. La puissance passe avant le signe moins : on calcule $3^2 = 9$, puis on prend l'opposé. Pour élever $-3$ au carré, il faut des parenthèses : $(-3)^2 = (-3) \times (-3) = 9$.

$12 \div 4 \times 3 = 3 \times 3 = 9$, car on va de gauche à droite. Calculer d'abord $4 \times 3 = 12$ donnerait $12 \div 12 = 1$, ce qui est faux.
:::

:::exemple titre="Un calcul qui mobilise toutes les priorités"
Calcule $A = 7 - 2 \times (1 - 4)^2 + 18 \div 3 \times 2$. Donne un entier.

--- solution ---

1. Parenthèses : $1 - 4 = -3$, donc $A = 7 - 2 \times (-3)^2 + 18 \div 3 \times 2$.
2. Puissance : $(-3)^2 = (-3) \times (-3) = 9$, donc $A = 7 - 2 \times 9 + 18 \div 3 \times 2$.
3. Multiplications et divisions, de gauche à droite : $2 \times 9 = 18$, puis $18 \div 3 = 6$ et $6 \times 2 = 12$. Donc $A = 7 - 18 + 12$.
4. Additions et soustractions, de gauche à droite : $7 - 18 = -11$, puis $-11 + 12 = 1$.

Donc $A = 1$.
:::

:::point id=P1 type=nombre reponse="-10"
Calcule $-2^2 + 3 \times (5 - 7)$. Donne un entier.
:::

## Fractions : définition et simplification {#S2}

Toutes les règles sur les fractions découlent d'une seule définition, celle du quotient. Si tu retiens cette définition, tu peux retrouver chaque règle au lieu de l'apprendre par cœur.

:::definition id=def-quotient titre="Quotient et fraction"
Soit $a$ et $b$ deux nombres réels avec $b \neq 0$. Le quotient de $a$ par $b$, noté $a \div b$ ou $\dfrac{a}{b}$, est l'unique nombre $x$ tel que $b \times x = a$.

Quand $a$ et $b$ sont des entiers, on dit que $\dfrac{a}{b}$ est une fraction : $a$ est le numérateur et $b$ le dénominateur.
:::

Par exemple, $\dfrac{3}{4}$ est le nombre qui, multiplié par $4$, donne $3$ : c'est $0{,}75$. L'existence et l'unicité de ce nombre sont une propriété fondamentale des réels, que l'on admet : tout réel non nul $b$ possède un inverse $\dfrac{1}{b}$, et $x = a \times \dfrac{1}{b}$ est la seule solution de $b \times x = a$. La condition $b \neq 0$ est indispensable : $0 \times x = 0$ pour tout $x$, donc aucun nombre ne vérifie $0 \times x = 3$, et tous les nombres vérifient $0 \times x = 0$. Diviser par zéro n'a donc aucun sens.

:::propriete id=prop-simplification titre="Simplification d'une fraction"
Pour tous réels $a$, $b$, $k$ avec $b \neq 0$ et $k \neq 0$ :
$$\dfrac{k \times a}{k \times b} = \dfrac{a}{b}.$$
On peut multiplier ou diviser le numérateur et le dénominateur par un même nombre non nul sans changer la valeur de la fraction.
:::

:::demonstration de=prop-simplification
**Idée.** Pour montrer qu'un nombre est égal à un quotient, on vérifie qu'il satisfait la définition de ce quotient ; l'unicité fait le reste.

1. Pose $x = \dfrac{a}{b}$. Par définition du quotient, $b \times x = a$.
2. On multiplie les deux membres par $k$ : $k \times (b \times x) = k \times a$.
3. La multiplication est associative, donc $k \times (b \times x) = (k \times b) \times x$. On obtient $(k \times b) \times x = k \times a$.
4. Le nombre $k \times b$ n'est pas nul, car c'est un produit de deux nombres non nuls (un tel produit n'est jamais nul : c'est la règle du produit nul, démontrée au chapitre 4). L'égalité de l'étape 3 dit donc exactement que $x$ est le quotient de $k \times a$ par $k \times b$ : $x = \dfrac{k \times a}{k \times b}$.
5. Comme $x = \dfrac{a}{b}$, on a bien $\dfrac{k \times a}{k \times b} = \dfrac{a}{b}$.
:::

:::definition id=def-irreductible titre="PGCD et fraction irréductible"
Le PGCD de deux entiers naturels non nuls est leur plus grand diviseur commun. Une fraction $\dfrac{a}{b}$ d'entiers, avec $b > 0$, est irréductible quand le seul diviseur commun positif de $a$ et de $b$ est $1$.
:::

Pour rendre une fraction irréductible, on divise son numérateur et son dénominateur par leur PGCD : c'est la propriété de simplification avec $k$ égal au PGCD. Le plus sûr moyen de trouver ce PGCD est la décomposition en nombres premiers ($2, 3, 5, 7, 11, 13, \dots$, les entiers supérieurs à $1$ qui n'ont pas d'autre diviseur positif que $1$ et eux-mêmes).

:::methode titre="Simplifier avec les facteurs premiers"
1. Décompose le numérateur et le dénominateur en produits de nombres premiers.
2. Le PGCD est le produit des facteurs premiers communs, chacun pris avec le plus petit exposant.
3. Divise le numérateur et le dénominateur par ce PGCD.
4. Vérifie qu'il ne reste aucun facteur premier commun.
:::

:::exemple titre="Rendre une fraction irréductible"
Rends irréductible la fraction $\dfrac{252}{360}$.

--- solution ---

On décompose : $252 = 2 \times 2 \times 3 \times 3 \times 7 = 2^2 \times 3^2 \times 7$ et $360 = 2 \times 2 \times 2 \times 3 \times 3 \times 5 = 2^3 \times 3^2 \times 5$.

Les facteurs communs sont $2$ (au plus petit exposant, $2^2$) et $3$ (au plus petit exposant, $3^2$). Donc $\text{PGCD}(252 ; 360) = 2^2 \times 3^2 = 36$.

On écrit $252 = 36 \times 7$ et $360 = 36 \times 10$, puis on simplifie par $36$ : $\dfrac{252}{360} = \dfrac{36 \times 7}{36 \times 10} = \dfrac{7}{10}$.

$7$ et $10 = 2 \times 5$ n'ont aucun facteur premier commun : $\dfrac{7}{10}$ est irréductible.
:::

:::attention
On ne simplifie que des facteurs, jamais des termes d'une somme. $\dfrac{2 + 3}{2}$ ne vaut pas $3$ : le $2$ du numérateur est un terme de la somme $2 + 3$, pas un facteur du numérateur. On calcule d'abord le numérateur : $\dfrac{2 + 3}{2} = \dfrac{5}{2}$.
:::

:::point id=P2 type=fraction reponse="5/7"
Rends irréductible la fraction $\dfrac{150}{210}$. Écris ta réponse sous la forme p/q.
:::

## Opérations sur les fractions {#S3}

Les trois règles qui suivent se démontrent toutes de la même façon : on pose $x = \dfrac{a}{b}$ et $y = \dfrac{c}{d}$, ce qui donne $b x = a$ et $d y = c$, puis on vérifie que le résultat annoncé satisfait la définition du quotient.

:::propriete id=prop-produit-fractions titre="Produit de deux fractions"
Pour tous réels $a$, $b$, $c$, $d$ avec $b \neq 0$ et $d \neq 0$ :
$$\dfrac{a}{b} \times \dfrac{c}{d} = \dfrac{a \times c}{b \times d}.$$
On multiplie les numérateurs entre eux et les dénominateurs entre eux.
:::

:::demonstration de=prop-produit-fractions
**Idée.** On montre que $x y$, multiplié par $b d$, redonne $a c$.

1. Pose $x = \dfrac{a}{b}$ et $y = \dfrac{c}{d}$ : par définition, $b x = a$ et $d y = c$.
2. La multiplication est commutative et associative, donc on peut regrouper les facteurs comme on veut : $(b d)(x y) = (b x)(d y)$.
3. On remplace : $(b x)(d y) = a c$. Donc $(b d)(x y) = a c$.
4. Comme $b d \neq 0$, l'étape 3 dit que $x y$ est le quotient de $a c$ par $b d$ : $x y = \dfrac{a c}{b d}$.
:::

Conséquence utile : prendre une fraction d'une quantité revient à multiplier. Les $\dfrac{2}{3}$ de $\dfrac{9}{10}$ d'un portefeuille représentent $\dfrac{2}{3} \times \dfrac{9}{10} = \dfrac{18}{30} = \dfrac{3}{5}$ du portefeuille.

:::propriete id=prop-somme-fractions titre="Somme de deux fractions"
Pour tous réels $a$, $b$, $c$, $d$ avec $b \neq 0$ et $d \neq 0$ :
$$\dfrac{a}{b} + \dfrac{c}{d} = \dfrac{a d + b c}{b d}.$$
En particulier, avec un même dénominateur : $\dfrac{a}{b} + \dfrac{c}{b} = \dfrac{a + c}{b}$.
:::

:::demonstration de=prop-somme-fractions
**Idée.** On ne sait additionner directement que des parts de même taille. On vérifie donc que $x + y$, multiplié par $b d$, donne $a d + b c$.

Pose $x = \dfrac{a}{b}$ et $y = \dfrac{c}{d}$, de sorte que $b x = a$ et $d y = c$. Alors :

$$
\begin{aligned}
(b d)(x + y) &= b d x + b d y && \text{(distributivité)} \\
&= d (b x) + b (d y) && \text{(on regroupe les facteurs)} \\
&= d a + b c && \text{(car } b x = a \text{ et } d y = c \text{)}
\end{aligned}
$$

Comme $b d \neq 0$, cette égalité dit que $x + y$ est le quotient de $a d + b c$ par $b d$ : $x + y = \dfrac{a d + b c}{b d}$.

Cas d'un même dénominateur : la formule donne $\dfrac{a b + b c}{b b} = \dfrac{b (a + c)}{b \times b}$, et on simplifie par $b \neq 0$ (propriété de simplification) : on obtient $\dfrac{a + c}{b}$.
:::

La différence suit la même règle, car soustraire $\dfrac{c}{d}$ revient à ajouter $\dfrac{-c}{d}$ : $\dfrac{a}{b} - \dfrac{c}{d} = \dfrac{a d - b c}{b d}$.

:::methode titre="Choisir le plus petit dénominateur commun"
La formule $\dfrac{a d + b c}{b d}$ est toujours juste, mais elle fabrique souvent de grands nombres qu'il faut ensuite simplifier. On peut prendre comme dénominateur commun le plus petit multiple commun de $b$ et $d$, c'est-à-dire le plus petit entier strictement positif divisible à la fois par $b$ et par $d$ ; pour $6$ et $4$, c'est $12$ : $\dfrac{5}{6} + \dfrac{3}{4} = \dfrac{10}{12} + \dfrac{9}{12} = \dfrac{19}{12}$, au lieu de $\dfrac{5 \times 4 + 6 \times 3}{6 \times 4} = \dfrac{38}{24}$, qu'il faudrait encore simplifier par $2$.
:::

:::attention
$\dfrac{a}{b} + \dfrac{c}{d}$ n'est pas égal à $\dfrac{a + c}{b + d}$. Un contre-exemple suffit à le voir : $\dfrac{1}{2} + \dfrac{1}{2} = 1$, alors que $\dfrac{1 + 1}{2 + 2} = \dfrac{1}{2}$.
:::

:::propriete id=prop-quotient-fractions titre="Diviser par une fraction"
Pour tous réels $a$, $b$, $c$, $d$ avec $b \neq 0$, $c \neq 0$ et $d \neq 0$ :
$$\dfrac{a}{b} \div \dfrac{c}{d} = \dfrac{a}{b} \times \dfrac{d}{c}.$$
Diviser par une fraction non nulle revient à multiplier par son inverse.
:::

:::demonstration de=prop-quotient-fractions
**Idée.** Diviser $x$ par $y$, c'est trouver le nombre $z$ tel que $y \times z = x$. On vérifie que $z = x \times \dfrac{d}{c}$ convient.

1. Pose $x = \dfrac{a}{b}$ et $y = \dfrac{c}{d}$. Le nombre $y$ n'est pas nul, car $c \neq 0$.
2. Par la propriété du produit, $\dfrac{c}{d} \times \dfrac{d}{c} = \dfrac{c d}{d c} = 1$, car un nombre non nul divisé par lui-même vaut $1$.
3. On calcule, en regroupant les facteurs : $y \times \left(x \times \dfrac{d}{c}\right) = x \times \left(\dfrac{c}{d} \times \dfrac{d}{c}\right) = x \times 1 = x$.
4. Par définition du quotient, qui est unique, $x \div y = x \times \dfrac{d}{c}$.
:::

:::exemple titre="Enchaîner les opérations sur des fractions"
Calcule $B = \left(\dfrac{2}{3} - \dfrac{5}{4}\right) \div \dfrac{7}{6} + \dfrac{3}{4}$. Donne une fraction irréductible.

--- solution ---

1. Parenthèses, avec le dénominateur commun $12$ : $\dfrac{2}{3} - \dfrac{5}{4} = \dfrac{8}{12} - \dfrac{15}{12} = \dfrac{-7}{12}$.
2. Division, prioritaire sur l'addition : diviser par $\dfrac{7}{6}$, c'est multiplier par $\dfrac{6}{7}$. Donc $\dfrac{-7}{12} \times \dfrac{6}{7} = \dfrac{-7 \times 6}{12 \times 7} = \dfrac{-6}{12} = -\dfrac{1}{2}$ (on a simplifié par $7$, puis par $6$).
3. Addition : $-\dfrac{1}{2} + \dfrac{3}{4} = -\dfrac{2}{4} + \dfrac{3}{4} = \dfrac{1}{4}$.

Donc $B = \dfrac{1}{4}$.
:::

:::exemple titre="Une fraction d'une fraction"
Exemple fictif. Les $\dfrac{3}{4}$ d'un portefeuille sont investis en actions, et les $\dfrac{2}{5}$ de ces actions sont des actions européennes. Quelle fraction du portefeuille est investie en actions européennes ? Quelle fraction est investie en actions non européennes ?

--- solution ---

Prendre les $\dfrac{2}{5}$ d'une quantité, c'est la multiplier par $\dfrac{2}{5}$ : les actions européennes représentent $\dfrac{2}{5} \times \dfrac{3}{4} = \dfrac{6}{20} = \dfrac{3}{10}$ du portefeuille.

Les actions non européennes sont le reste des actions : $\dfrac{3}{4} - \dfrac{3}{10} = \dfrac{15}{20} - \dfrac{6}{20} = \dfrac{9}{20}$ du portefeuille.

Vérification : $\dfrac{3}{10} + \dfrac{9}{20} = \dfrac{6}{20} + \dfrac{9}{20} = \dfrac{15}{20} = \dfrac{3}{4}$, la part totale des actions.
:::

:::point id=P3 type=fraction reponse="1/12"
Calcule $\dfrac{5}{6} - \dfrac{3}{4}$. Donne une fraction irréductible, sous la forme p/q.
:::

Python sait calculer exactement avec des fractions grâce au module `fractions` de la bibliothèque standard. C'est un bon moyen de vérifier un calcul fait à la main. Tu n'as pas encore besoin de comprendre chaque ligne : tu pourras exécuter ce code dès le chapitre 1 du module INFO-101.

:::python
```python
from fractions import Fraction

# Exemple B : (2/3 - 5/4) ÷ 7/6 + 3/4, calculé en fractions exactes
b = (Fraction(2, 3) - Fraction(5, 4)) / Fraction(7, 6) + Fraction(3, 4)
print(f"B = {b}")

# Avec des nombres à virgule, Python donne une valeur approchée
print(f"2/3 vaut environ {2 / 3}")
```
```sortie
B = 1/4
2/3 vaut environ 0.6666666666666666
```
:::

## Pourcentages et coefficient multiplicateur {#S4}

« Pour cent » signifie « sur cent ». Un pourcentage n'est donc rien d'autre qu'une fraction de dénominateur $100$, et tout ce que tu viens d'apprendre sur les fractions s'applique.

:::definition id=def-pourcentage titre="Pourcentage"
Pour un nombre $p$, l'écriture $p\,\%$ désigne le nombre $\dfrac{p}{100}$. Ainsi $15\,\% = \dfrac{15}{100} = 0{,}15$ et $2{,}5\,\% = 0{,}025$. Prendre $p\,\%$ d'une quantité $Q$, c'est calculer $\dfrac{p}{100} \times Q$.
:::

:::definition id=def-taux-variation titre="Variation absolue et taux de variation"
Une grandeur positive passe d'une valeur de départ $V_0 > 0$ à une valeur d'arrivée $V_1$.

- La variation absolue est $V_1 - V_0$. Elle s'exprime dans l'unité de la grandeur, par exemple en EUR pour un prix.
- Le taux de variation, ou variation relative, est $t = \dfrac{V_1 - V_0}{V_0}$. C'est un nombre sans unité, que l'on écrit souvent en % : $t = 0{,}15$ s'écrit $15\,\%$.

Si $t > 0$, la grandeur a augmenté ; si $t < 0$, elle a diminué. En finance, quand $V_0$ et $V_1$ sont les valeurs d'un placement à deux dates, sans dividende ni versement entre les deux, $t$ s'appelle le rendement simple sur la période.
:::

:::propriete id=prop-coefficient titre="Coefficient multiplicateur"
Avec les notations précédentes, passer de $V_0$ à $V_1$ avec le taux de variation $t$ revient à multiplier par le coefficient multiplicateur $c = 1 + t$ :
$$V_1 = (1 + t) \times V_0 \quad \text{et} \quad c = 1 + t = \dfrac{V_1}{V_0}.$$
Une hausse de $p\,\%$ correspond au coefficient $c = 1 + \dfrac{p}{100}$, une baisse de $p\,\%$ au coefficient $c = 1 - \dfrac{p}{100}$.
:::

:::demonstration de=prop-coefficient
**Idée.** On isole $V_1$ dans la définition du taux de variation.

1. Par définition, $t = \dfrac{V_1 - V_0}{V_0}$, c'est-à-dire $V_0 \times t = V_1 - V_0$ (définition du quotient).
2. On ajoute $V_0$ aux deux membres : $V_1 = V_0 + t V_0$.
3. On met $V_0$ en facteur (distributivité lue de droite à gauche) : $V_1 = (1 + t) V_0$.
4. Comme $V_0 \neq 0$, l'étape 3 dit aussi que $1 + t$ est le quotient de $V_1$ par $V_0$ : $1 + t = \dfrac{V_1}{V_0}$.
5. Une hausse de $p\,\%$ signifie $t = \dfrac{p}{100}$, une baisse de $p\,\%$ signifie $t = -\dfrac{p}{100}$, d'où les deux formules annoncées.
:::

:::exemple titre="Dans les deux sens"
Exemple fictif. a) Une action passe de 250 EUR à 285 EUR. Quel est son taux de variation ? b) Après une baisse de 20 %, une autre action cote 76 EUR. Quel était son cours avant la baisse ?

--- solution ---

a) $t = \dfrac{285 - 250}{250} = \dfrac{35}{250} = \dfrac{14}{100} = 0{,}14$, soit une hausse de $14\,\%$. Vérification avec le coefficient : $\dfrac{285}{250} = 1{,}14 = 1 + 0{,}14$.

b) Une baisse de $20\,\%$ correspond au coefficient $c = 1 - 0{,}2 = 0{,}8$. On a donc $76 = 0{,}8 \times V_0$, d'où $V_0 = \dfrac{76}{0{,}8} = 95$ EUR. Vérification : $95 \times 0{,}8 = 76$.

L'erreur fréquente est d'ajouter $20\,\%$ à $76$ : $76 \times 1{,}2 = 91{,}2$, ce qui est faux, car les $20\,\%$ de baisse portaient sur le cours de départ, pas sur le cours d'arrivée.
:::

:::attention
Pour retrouver une valeur de départ, on divise la valeur d'arrivée par le coefficient multiplicateur. On n'applique pas le pourcentage « à l'envers » sur la valeur d'arrivée.

Ne confonds pas pourcentage et point de pourcentage. Si un taux d'intérêt passe de $2\,\%$ à $3\,\%$, il augmente de $1$ point de pourcentage, mais sa variation relative est $\dfrac{3 - 2}{2} = 50\,\%$.
:::

:::point id=P4 type=nombre reponse="15" unite="%"
Exemple fictif : un prix passe de 40 EUR à 46 EUR. Quel est son taux de variation, en % ?
:::

## Variations successives et variation réciproque {#S5}

En finance, les variations s'enchaînent : un cours varie chaque jour, un fonds a un rendement chaque année. La question naturelle est : quelle est la variation globale ? La réponse tient en une phrase : les coefficients multiplicateurs se multiplient.

:::propriete id=prop-successives titre="Variations successives"
Si une grandeur subit un taux de variation $t_1$, puis un taux de variation $t_2$, son coefficient multiplicateur global est le produit $(1 + t_1)(1 + t_2)$, et son taux de variation global est
$$T = (1 + t_1)(1 + t_2) - 1 = t_1 + t_2 + t_1 t_2.$$
Pour $n$ variations successives, on multiplie les $n$ coefficients. Si les $n$ taux sont tous égaux à $t$, le coefficient global est $(1 + t)^n$, le produit de $n$ facteurs égaux à $1 + t$.
:::

:::demonstration de=prop-successives
**Idée.** Chaque variation multiplie la valeur du moment par son propre coefficient ; il suffit d'enchaîner les deux multiplications.

1. Note $V_0$ la valeur de départ, $V_1$ la valeur après la première variation et $V_2$ la valeur après la seconde.
2. Par la propriété du coefficient multiplicateur : $V_1 = (1 + t_1) V_0$ et $V_2 = (1 + t_2) V_1$.
3. On remplace $V_1$ par son expression : $V_2 = (1 + t_2)(1 + t_1) V_0$. Le coefficient global est donc $\dfrac{V_2}{V_0} = (1 + t_1)(1 + t_2)$.
4. La même propriété, appliquée entre $V_0$ et $V_2$, donne le taux global : $T = \dfrac{V_2}{V_0} - 1 = (1 + t_1)(1 + t_2) - 1$.
5. On développe : chaque terme du premier facteur multiplie chaque terme du second, donc $(1 + t_1)(1 + t_2) = 1 + t_2 + t_1 + t_1 t_2$. Il reste $T = t_1 + t_2 + t_1 t_2$.
6. Pour $n$ variations, on répète l'étape 3 : chaque nouvelle variation multiplie le coefficient global par un facteur de plus. Si tous les taux valent $t$, on obtient $n$ facteurs égaux à $1 + t$, ce que l'on note $(1 + t)^n$. Les puissances sont étudiées en détail au chapitre 2.
:::

Le terme $t_1 t_2$ explique pourquoi les pourcentages ne s'additionnent pas. Il est petit quand les taux sont petits, mais il n'est nul que si l'un des deux taux est nul, et il devient important pour de grandes variations ou sur de nombreuses périodes.

:::exemple titre="Une hausse puis une baisse de même taux"
Exemple fictif. Un cours augmente de 10 %, puis baisse de 10 %. Revient-il à sa valeur de départ ?

--- solution ---

Les coefficients sont $1{,}1$ et $0{,}9$. Le coefficient global vaut $1{,}1 \times 0{,}9 = 0{,}99$, donc $T = 0{,}99 - 1 = -0{,}01$ : le cours a baissé de $1\,\%$.

Avec la formule : $T = 0{,}1 + (-0{,}1) + 0{,}1 \times (-0{,}1) = -0{,}01$.

Explication : la baisse de $10\,\%$ s'applique à un cours qui a déjà monté. Elle retire donc plus que ce que la hausse avait ajouté.
:::

:::propriete id=prop-reciproque titre="Variation réciproque"
Si une grandeur a subi un taux de variation $t$, avec $t > -1$, le taux $t'$ qui la ramène exactement à sa valeur de départ est
$$t' = \dfrac{1}{1 + t} - 1 = \dfrac{-t}{1 + t}.$$
Après une baisse de $p\,\%$, avec $0 < p < 100$, la hausse nécessaire est de $\dfrac{100\,p}{100 - p}\,\%$, ce qui est toujours plus que $p\,\%$.
:::

:::demonstration de=prop-reciproque
**Idée.** Revenir au point de départ, c'est obtenir un coefficient global égal à $1$.

1. D'après la propriété des variations successives, le coefficient global vaut $(1 + t)(1 + t')$. On cherche $t'$ tel que $(1 + t)(1 + t') = 1$.
2. Comme $t > -1$, on a $1 + t > 0$, donc $1 + t \neq 0$. Par définition du quotient, $1 + t' = \dfrac{1}{1 + t}$, d'où $t' = \dfrac{1}{1 + t} - 1$.
3. Au même dénominateur : $t' = \dfrac{1}{1 + t} - \dfrac{1 + t}{1 + t} = \dfrac{1 - (1 + t)}{1 + t} = \dfrac{-t}{1 + t}$.
4. Pour une baisse de $p\,\%$, $t = -\dfrac{p}{100}$, donc $t' = \dfrac{\dfrac{p}{100}}{1 - \dfrac{p}{100}}$. On multiplie le numérateur et le dénominateur par $100$ (propriété de simplification) : $t' = \dfrac{p}{100 - p}$, soit $\dfrac{100\,p}{100 - p}\,\%$.
5. Enfin $0 < 100 - p < 100$ : on divise $100$ par un nombre positif plus petit que $100$, donc $\dfrac{100}{100 - p} > 1$, et en multipliant par $p > 0$ on obtient $\dfrac{100\,p}{100 - p} > p$.
:::

:::exemple titre="Effacer une perte"
Exemple fictif. Un portefeuille perd 25 %. De combien doit-il progresser ensuite pour revenir à sa valeur de départ ? Arrondis au centième de %.

--- solution ---

Le coefficient de la baisse est $0{,}75$. On cherche $c'$ tel que $0{,}75 \times c' = 1$, donc $c' = \dfrac{1}{0{,}75} = \dfrac{4}{3} \approx 1{,}3333$.

La hausse nécessaire est donc $t' = \dfrac{4}{3} - 1 = \dfrac{1}{3} \approx 33{,}33\,\%$. Avec la formule de la propriété : $\dfrac{100 \times 25}{100 - 25} = \dfrac{2\,500}{75} \approx 33{,}33$.

Perdre $25\,\%$ puis gagner $25\,\%$ ne suffit pas : $0{,}75 \times 1{,}25 = 0{,}9375$, il manque encore $6{,}25\,\%$ de la valeur de départ.
:::

:::finance faits="sp500_baisse_2007_2009_pct,sp500_hausse_pour_effacer_pct"
Le S&P 500 est un indice de prix qui suit 500 grandes entreprises cotées aux États-Unis. Entre son plus haut de clôture du 2007-10-09 et son plus bas de clôture du 2009-03-09, il a baissé de 56,78 % : son taux de variation sur cette période est de -56,78 %. Le coefficient multiplicateur correspondant vaut $1 - 0{,}5678 = 0{,}4322$ : il restait moins de la moitié de la valeur de départ.

Pour effacer cette baisse, la propriété de la variation réciproque donne $t' = \dfrac{0{,}5678}{0{,}4322} \approx 1{,}3137$, soit environ $131{,}37\,\%$ si l'on part du taux de baisse arrondi. Calculée sur les niveaux de clôture exacts, la hausse nécessaire est de 131,35 % : l'écart de $0{,}02$ point vient seulement de l'arrondi de 56,78 %. Deux leçons pour un investisseur : une perte de plus de la moitié exige plus qu'un doublement pour être effacée, et l'on garde toutes les décimales jusqu'au résultat final. Ces chiffres décrivent le passé ; ils ne disent rien des variations futures.
:::

:::finance sans_donnees="exemple fictif : frais d'entrée et capitalisation"
Exemple fictif. Tu verses 1 000 EUR dans un fonds qui prélève 2 % de frais d'entrée, puis le fonds progresse de 5 % par an pendant 3 ans. Le coefficient global est $0{,}98 \times 1{,}05 \times 1{,}05 \times 1{,}05 = 0{,}98 \times 1{,}05^3 = 1{,}1344725$. Ton placement vaut donc environ $1\,134{,}47$ EUR au bout de 3 ans, soit une hausse d'environ $13{,}45\,\%$, et non $3 \times 5 - 2 = 13\,\%$.

Deux effets jouent en sens contraires. D'une part, chaque année, le gain porte aussi sur les gains des années précédentes : c'est la capitalisation, ou intérêts composés, que tu retrouveras dans tout le cursus avec le coefficient $(1 + t)^n$. Ici $1{,}05^3 = 1{,}157625$ : les trois années rapportent $15{,}7625\,\%$, et non $3 \times 5 = 15\,\%$. D'autre part, les frais réduisent dès le départ la base sur laquelle tous les gains se calculent : ils retirent $2\,\%$ du capital, mais aussi $2\,\%$ de tous les gains futurs, soit $0{,}02 \times 1{,}157625 = 0{,}0231525$, environ $2{,}32$ points au lieu de $2$. Au total, $15{,}7625 - 2{,}31525 = 13{,}44725$ points, soit environ $13{,}45\,\%$ : la capitalisation l'emporte ici sur l'effet des frais.
:::

Le petit programme suivant applique la propriété des variations successives à une liste de taux. Tu peux changer les taux et observer le résultat une fois Python installé.

:::python
```python
# Variations successives : on multiplie les coefficients multiplicateurs
taux = [0.10, -0.10]
coefficient = 1.0
for t in taux:
    coefficient = coefficient * (1 + t)
print(f"Coefficient global : {coefficient:.4f}")
print(f"Variation globale : {(coefficient - 1) * 100:.2f} %")
```
```sortie
Coefficient global : 0.9900
Variation globale : -1.00 %
```
:::

:::point id=P5 type=nombre reponse="-4" unite="%"
Exemple fictif : un cours monte de 20 %, puis baisse de 20 %. Quelle est sa variation globale, en % ? Un nombre négatif indique une baisse.
:::

:::point id=P6 type=nombre reponse="100" unite="%"
Exemple fictif : une action perd 50 % de sa valeur. De combien, en %, doit-elle ensuite monter pour revenir à son cours de départ ?
:::

## Ce qu'il faut retenir {#S6}

:::resume
- Priorités : parenthèses, puissances, multiplications et divisions de gauche à droite, additions et soustractions de gauche à droite. Attention : $-3^2 = -9$ et $(-3)^2 = 9$.
- $\dfrac{a}{b}$, avec $b \neq 0$, est l'unique nombre $x$ tel que $b x = a$. Toutes les règles sur les fractions se démontrent à partir de cette définition.
- $\dfrac{k a}{k b} = \dfrac{a}{b}$ ; $\dfrac{a}{b} \times \dfrac{c}{d} = \dfrac{a c}{b d}$ ; $\dfrac{a}{b} + \dfrac{c}{d} = \dfrac{a d + b c}{b d}$ ; diviser par $\dfrac{c}{d}$, c'est multiplier par $\dfrac{d}{c}$.
- Taux de variation : $t = \dfrac{V_1 - V_0}{V_0}$ ; coefficient multiplicateur : $1 + t = \dfrac{V_1}{V_0}$.
- Variations successives : les coefficients se multiplient, $T = (1 + t_1)(1 + t_2) - 1$ ; les taux ne s'additionnent pas.
- Pour effacer un taux $t$, il faut $t' = \dfrac{-t}{1 + t}$ ; après une baisse, la hausse nécessaire est toujours plus grande que la baisse.
:::

:::references
- [openstax-college-algebra] couvre : les rappels sur les nombres réels, les nombres rationnels et l'ordre des opérations, en anglais ; à lire après ce chapitre, pas à sa place.
- [openstax-finance] couvre : la valeur temps de l'argent et la capitalisation d'un placement, qui prolongent les variations successives de ce chapitre ; en anglais, à garder pour les modules de finance.
:::
