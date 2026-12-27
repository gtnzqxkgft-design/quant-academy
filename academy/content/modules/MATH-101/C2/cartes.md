## Puissances d'exposant entier positif {#S1}

:::mission ref=K01 kp=MATH-101.C2:taux-moyen retour=S6 titre="Doubler un capital en dix ans"
Avant de commencer, une estimation rapide, sans calculatrice. Indique aussi ta confiance. On ne corrige pas tout de suite : tu feras le calcul exact à la fin du chapitre, avec le taux annuel moyen.
--- apres ---
Il faut $(1+t)^{10} = 2$, donc $1 + t = 2^{1/10} \approx 1{,}0718$ : environ $7{,}2\,\%$ par an, et non $10\,\%$. À $10\,\%$ par an, le capital serait multiplié par $1{,}1^{10} \approx 2{,}59$ en dix ans : les intérêts des intérêts accélèrent la croissance.
:::

:::predire ref=K02/1 kp=MATH-101.C2:puissance-signe confiance=oui titre="Dix pliages"
Une feuille de papier pliée en deux devient deux fois plus épaisse. On la plie encore, et encore. Prédis par combien l'épaisseur est multipliée après dix pliages.
--- apres ---
Chaque pliage double l'épaisseur du moment : $2 \times 2 \times \dots \times 2$, avec dix facteurs, soit $2^{10} = 1\,024$. Compter $2$ de plus à chaque pliage donnerait $20$ : une puissance compte des facteurs, pas des termes.
:::

:::carte kp=MATH-101.C2:puissance-signe lire=def-puissance ref=K03 titre="Base et exposant"
Pour un entier $n \geq 1$, $a^n$ est le produit de $n$ facteurs égaux à $a$. Le nombre $a$ est la base, $n$ l'exposant : $2^5 = 2 \times 2 \times 2 \times 2 \times 2 = 32$. En particulier, $a^1 = a$.
:::

:::carte kp=MATH-101.C2:puissance-signe ref=K04 titre="La puissance passe en premier"
Une puissance se calcule avant les multiplications et les additions, et elle ne porte que sur ce qui est écrit juste avant elle : un nombre, une lettre ou une parenthèse. Ainsi $5 \times 2^3 = 5 \times 8 = 40$, et non $10^3$.
:::

:::piege ref=K05 kp=MATH-101.C2:puissance-signe confiance=oui titre="Un signe moins devant le carré"
--- apres ---
Le carré ne porte que sur le nombre écrit juste avant lui, pas sur le signe moins : $10 - 3^2 = 10 - 9 = 1$. Pour élever $-3$ au carré, il faut des parenthèses : $(-3)^2 = 9$.
:::

:::python kp=MATH-101.C2:puissance-signe
```python
print(2 ** 10)
print(-2 ** 2)
print((-2) ** 2)
```
```sortie
1024
-4
4
```
--- apres ---
En Python, `**` est la puissance. Comme en mathématiques, elle passe avant le signe moins : `-2 ** 2` se lit `-(2 ** 2)` et vaut `-4`. Attention, le symbole `^` n'est pas une puissance en Python : il désigne une autre opération, sur les chiffres binaires.
:::

:::carte kp=MATH-101.C2:regles-puissances lire=prop-produit ref=P1 titre="Même base : on additionne"
Pour tout réel $a$ et tous entiers $m \geq 1$ et $n \geq 1$ : $a^m \times a^n = a^{m+n}$. Les exposants s'additionnent quand on multiplie deux puissances d'une même base.
:::

:::exemple kp=MATH-101.C2:regles-puissances ref=K06 pourquoi_apres=2 titre="Pourquoi la règle du produit est vraie"
On compte les facteurs de $a^3 \times a^2$.
--- etape but="Écrire les facteurs" ---
$a^3 = a \times a \times a$ et $a^2 = a \times a$.
--- etape but="Les mettre bout à bout" ---
$a^3 \times a^2 = a \times a \times a \times a \times a$.
--- etape but="Compter" ---
On compte $3 + 2 = 5$ facteurs : $a^3 \times a^2 = a^5$. En général, $m$ facteurs suivis de $n$ facteurs font $m + n$ facteurs.
:::

:::carte kp=MATH-101.C2:regles-puissances lire=prop-quotient ref=K07 titre="Même base : on soustrait"
Pour $a \neq 0$ et $m > n \geq 1$ : $\dfrac{a^m}{a^n} = a^{m-n}$. On simplifie les $n$ facteurs $a$ communs au numérateur et au dénominateur ; il en reste $m - n$ en haut.
:::

:::carte kp=MATH-101.C2:regles-puissances lire=prop-puissance-de-puissance ref=K08 titre="Puissance d'une puissance"
$(a^m)^n = a^{mn}$ : on multiplie $n$ blocs, chacun formé de $m$ facteurs $a$, soit $m \times n$ facteurs en tout. Exemple : $(2^3)^2 = 2^3 \times 2^3 = 2^6$.
:::

:::piege ref=K09 kp=MATH-101.C2:regles-puissances confiance=oui titre="Additionner ou multiplier ?"
--- apres ---
On traite d'abord la parenthèse, puissance d'une puissance : on multiplie les exposants. Puis le produit de deux puissances de même base : on additionne. Exemple : $2^3 \times (2^2)^4 = 2^3 \times 2^8 = 2^{11}$.
:::

:::carte kp=MATH-101.C2:regles-puissances lire=prop-meme-exposant ref=K10 titre="Même exposant, bases différentes"
$(ab)^n = a^n b^n$ et $\left(\dfrac{a}{b}\right)^n = \dfrac{a^n}{b^n}$. Lue à l'envers : $2^6 \times 5^6 = (2 \times 5)^6 = 10^6$. Pour une somme, aucune règle : $(1 + 2)^2 = 9$, mais $1^2 + 2^2 = 5$.
:::

:::exemple kp=MATH-101.C2:regles-puissances ref=K11 pourquoi_apres=1 titre="Un quotient de puissances, résolu"
Calcule $\dfrac{3^7 \times 3^2}{3^6}$ et donne un entier.
--- etape but="Le numérateur" ---
Même base : $3^7 \times 3^2 = 3^{7+2} = 3^9$.
--- etape but="Le quotient" ---
$\dfrac{3^9}{3^6} = 3^{9-6} = 3^3$, car $9 > 6$.
--- etape but="La valeur" ---
$3^3 = 3 \times 3 \times 3 = 27$.
:::

:::estompe ref=K12/1 kp=MATH-101.C2:regles-puissances montrer=1 parties=b titre="À toi, avec de l'aide"
Même méthode sur $\dfrac{5^4 \times 5^3}{5^5}$. Le numérateur est fait ; termine.
--- etape but="Le numérateur" ---
$5^4 \times 5^3 = 5^{4+3} = 5^7$.
--- etape but="Le quotient" ---
$\dfrac{5^7}{5^5} = 5^{7-5} = 5^2$.
--- etape but="La valeur" ---
$5^2 = 25$.
:::

:::carte ref=K13 kp=MATH-101.C2:regles-puissances titre="À toi, sans aide"
Sans aide : regroupe le numérateur en une seule puissance, soustrais l'exposant du dénominateur, puis calcule la valeur.
:::

:::memo ref=K14 kp=MATH-101.C2:regles-puissances titre="À retenir : puissance d'une puissance"
:::

:::pont ref=K15 kp=MATH-101.C2:puissance-signe domaine=info titre="Bits et octets"
Un ordinateur range tout en chiffres binaires, les bits, qui valent $0$ ou $1$. Huit bits forment un octet : c'est en octets que l'on compte la taille d'un fichier ou d'une mémoire.
--- apres ---
Un seul bit de plus double tout : $9$ bits donnent $512$ suites, $10$ bits $1\,024$. Les tailles de mémoire suivent elles aussi les puissances de $2$.
:::

:::recap refs=K03,K08,K13 titre="Sans regarder"
:::

## Exposant nul, exposants négatifs et notation scientifique {#S2}

:::predire ref=K16/1 kp=MATH-101.C2:exposant-negatif confiance=oui titre="Plus de facteurs en bas"
La règle $\dfrac{a^m}{a^n} = a^{m-n}$ a été démontrée quand $m > n$. Ici, le dénominateur a plus de facteurs que le numérateur. Écris les facteurs et prédis le résultat.
--- apres ---
$\dfrac{2^3}{2^5} = \dfrac{2 \times 2 \times 2}{2 \times 2 \times 2 \times 2 \times 2} = \dfrac{1}{2^2} = \dfrac{1}{4}$. La règle donnerait $2^{3-5} = 2^{-2}$ : pour qu'elle reste vraie, il faut que $2^{-2}$ soit égal à $\dfrac{1}{2^2}$.
:::

:::carte kp=MATH-101.C2:exposant-negatif lire=def-exposant-entier ref=K17 titre="L'inverse, pas l'opposé"
Pour $a \neq 0$ et $n \geq 1$ : $a^0 = 1$ et $a^{-n} = \dfrac{1}{a^n}$. Ce sont les seules définitions qui prolongent la règle du quotient. Un exposant négatif donne un inverse, jamais un nombre négatif : $2^{-3} = \dfrac{1}{8}$.
:::

:::piege ref=K18 kp=MATH-101.C2:exposant-negatif confiance=oui titre="Une fraction à une puissance négative"
--- apres ---
Pour toute fraction non nulle, $\left(\dfrac{a}{b}\right)^{-n} = \left(\dfrac{b}{a}\right)^{n}$ : on retourne, puis on élève. Le même geste fait remonter une puissance : $\dfrac{1}{2^{-3}} = 2^3 = 8$.
:::

:::python kp=MATH-101.C2:exposant-negatif
```python
print(2 ** -1, 10 ** -3, 5 ** 0)
```
```sortie
0.5 0.001 1
```
--- apres ---
Avec un exposant négatif, `**` donne un inverse, écrit comme un nombre à virgule : `2 ** -1` vaut `0.5`. Et `5 ** 0` vaut `1`. Le module `fractions` garde le calcul exact : `Fraction(2, 5) ** -3` vaut `125/8`.
:::

:::carte kp=MATH-101.C2:exposant-negatif lire=prop-regles-entieres ref=K19 titre="Les mêmes règles, pour tous les entiers"
Avec ces définitions, les règles $a^m a^n = a^{m+n}$, $\dfrac{a^m}{a^n} = a^{m-n}$, $(a^m)^n = a^{mn}$ et $(ab)^n = a^n b^n$ restent vraies pour tous les exposants entiers. Seul piège : retrancher un exposant négatif. Garde ses parenthèses : $a^{2 - (-3)} = a^5$.
:::

:::exemple kp=MATH-101.C2:exposant-negatif ref=K20 pourquoi_apres=1 titre="Changer de base, résolu"
Écris $A = \dfrac{2^{-3} \times 4^2}{8^{-1}}$ sous la forme $2^n$, puis donne sa valeur.
--- etape but="Tout écrire en base 2" ---
$4^2 = (2^2)^2 = 2^4$ et $8^{-1} = (2^3)^{-1} = 2^{-3}$.
--- etape but="Le numérateur" ---
$2^{-3} \times 2^4 = 2^{-3+4} = 2^1$.
--- etape but="Le quotient" ---
$A = \dfrac{2^1}{2^{-3}} = 2^{1-(-3)} = 2^4 = 16$.
:::

:::estompe ref=K21/1 kp=MATH-101.C2:exposant-negatif montrer=1 titre="À toi, avec de l'aide"
Même méthode sur $C = \dfrac{16^{-1} \times 32^2}{4^2}$. Les bases sont converties ; termine.
--- etape but="Tout écrire en base 2" ---
$16^{-1} = (2^4)^{-1} = 2^{-4}$, $32^2 = (2^5)^2 = 2^{10}$ et $4^2 = 2^4$.
--- etape but="Le numérateur" ---
$2^{-4} \times 2^{10} = 2^{6}$.
--- etape but="Le quotient" ---
$C = \dfrac{2^6}{2^4} = 2^2 = 4$.
:::

:::carte ref=K22 kp=MATH-101.C2:exposant-negatif titre="À toi, sans aide"
Sans aide : regroupe les exposants, puis écris le résultat sous forme de fraction.
:::

:::piege ref=K23 kp=MATH-101.C2:puissance-signe confiance=oui titre="Un nombre négatif à une puissance"
--- apres ---
Les facteurs négatifs se neutralisent deux par deux : $(-a)^n$ vaut $a^n$ si $n$ est pair, et $-a^n$ si $n$ est impair. Ainsi $(-2)^5 = -32$, mais $(-2)^6 = 64$.
:::

:::pont ref=K24 kp=MATH-101.C2:notation-scientifique domaine=finance titre="Le point de base"
En finance, les petits écarts de taux se comptent en points de base : un point de base vaut $0{,}01\,\%$. Un taux qui passe de $3\,\%$ à $3{,}25\,\%$ monte de $25$ points de base.
--- apres ---
$0{,}01\,\% = \dfrac{0{,}01}{100} = 0{,}0001 = 10^{-4}$ : un point de base vaut un dix-millième. Multiplier par $10^{-4}$ décale la virgule de quatre rangs vers la gauche.
:::

:::carte kp=MATH-101.C2:notation-scientifique lire=def-notation-scientifique ref=K25 titre="Notation scientifique"
Tout réel $x > 0$ s'écrit d'une seule façon $x = a \times 10^n$, avec $1 \leq a < 10$ et $n$ entier relatif. On place la virgule juste après le premier chiffre non nul, puis on compte les rangs. Exemple : $0{,}00037 = 3{,}7 \times 10^{-4}$.
:::

:::pont ref=K26 kp=MATH-101.C2:notation-scientifique domaine=physique titre="L'année-lumière"
L'année-lumière est la distance parcourue par la lumière dans le vide en une année julienne. Elle vaut exactement $9\,460\,730\,472\,580\,800$ m : seize chiffres, difficiles à lire.
--- apres ---
La virgule se place après le premier chiffre et se déplace de $15$ rangs : une année-lumière vaut environ $9{,}46 \times 10^{15}$ m. Le module de physique « L'Univers en ordres de grandeur » compare ainsi les distances, des planètes aux étoiles.
:::

:::memo ref=K27 kp=MATH-101.C2:notation-scientifique titre="À retenir : la notation scientifique"
:::

:::recap refs=P2,P3,K22 titre="Sans regarder"
:::

## Racines carrées {#S3}

:::predire ref=K28 kp=MATH-101.C2:racine-carree confiance=oui titre="Deux nombres, un seul symbole"
$7^2 = 49$ et $(-7)^2 = 49$ : deux nombres ont $49$ pour carré. Prédis lequel le symbole $\sqrt{49}$ désigne.
--- apres ---
Le symbole $\sqrt{49}$ désigne un seul nombre : celui des deux qui est positif, $\sqrt{49} = 7$. Les deux nombres $7$ et $-7$ restent les solutions de l'équation $x^2 = 49$.
:::

:::carte kp=MATH-101.C2:racine-carree lire=def-racine-carree ref=K29 titre="Le nombre positif dont le carré vaut a"
Pour $a \geq 0$, $\sqrt{a}$ est l'unique réel positif ou nul dont le carré vaut $a$. Pour la trouver, propose un candidat positif, puis vérifie que son carré redonne $a$. Si $a < 0$, $\sqrt{a}$ n'existe pas dans $\mathbb{R}$ : un carré n'est jamais négatif.
:::

:::piege ref=K30/1 kp=MATH-101.C2:racine-carree confiance=oui titre="La racine d'une somme"
--- apres ---
Additionner les racines donnerait $8 + 15 = 23$, mais $23^2 = 529$, loin de $289$ : la racine ne se distribue pas sur une somme. Sur un dessin : un triangle rectangle de côtés $8$ et $15$ a pour hypoténuse $17$, pas $23$.
:::

:::carte kp=MATH-101.C2:racine-carree lire=prop-racine-produit ref=P5 titre="Racine d'un produit"
Pour $a \geq 0$ et $b \geq 0$ : $\sqrt{ab} = \sqrt{a} \times \sqrt{b}$, et pour $b > 0$, $\sqrt{\dfrac{a}{b}} = \dfrac{\sqrt{a}}{\sqrt{b}}$. Pourquoi : $\sqrt{a}\sqrt{b}$ est positif et son carré vaut $ab$ ; l'unicité fait le reste.
:::

:::exemple kp=MATH-101.C2:racine-carree ref=K31 pourquoi_apres=1 titre="La racine d'un carré, résolu"
Calcule $\sqrt{(-5)^2}$.
--- etape but="Le carré" ---
$(-5)^2 = (-5) \times (-5) = 25$.
--- etape but="La racine" ---
$\sqrt{25} = 5$, car $5 \geq 0$ et $5^2 = 25$.
--- etape but="La règle" ---
Pour tout réel $a$, $\sqrt{a^2} = \lvert a \rvert$ : c'est $a$ si $a \geq 0$, et $-a$ si $a < 0$.
:::

:::carte kp=MATH-101.C2:racine-carree ref=K32 titre="Sortir un carré de la racine"
Pour écrire $\sqrt{N}$ sous la forme $a\sqrt{b}$ : cherche le plus grand carré d'entier $a^2$ qui divise $N$, écris $N = a^2 \times b$, puis $\sqrt{N} = \sqrt{a^2} \times \sqrt{b} = a\sqrt{b}$. Exemple : $\sqrt{50} = \sqrt{25 \times 2} = 5\sqrt{2}$.
:::

:::exemple kp=MATH-101.C2:racine-carree ref=K33 pourquoi_apres=1 titre="Une somme de racines, résolu"
Écris $\sqrt{28} + \sqrt{63} - \sqrt{7}$ sous la forme $c\sqrt{7}$.
--- etape but="Simplifier chaque racine" ---
$\sqrt{28} = \sqrt{4 \times 7} = 2\sqrt{7}$ et $\sqrt{63} = \sqrt{9 \times 7} = 3\sqrt{7}$.
--- etape but="Regrouper" ---
$2\sqrt{7} + 3\sqrt{7} - \sqrt{7} = (2 + 3 - 1)\sqrt{7} = 4\sqrt{7}$.
:::

:::estompe ref=K34/1 kp=MATH-101.C2:racine-carree montrer=1 titre="À toi, avec de l'aide"
Même méthode sur $\sqrt{20} + \sqrt{45} - \sqrt{5}$, à écrire sous la forme $c\sqrt{5}$. La première racine est simplifiée ; termine.
--- etape but="La première racine" ---
$\sqrt{20} = \sqrt{4 \times 5} = 2\sqrt{5}$.
--- etape but="La deuxième racine" ---
$\sqrt{45} = \sqrt{9 \times 5} = 3\sqrt{5}$.
--- etape but="Regrouper" ---
$2\sqrt{5} + 3\sqrt{5} - \sqrt{5} = 4\sqrt{5}$.
:::

:::carte ref=K35 kp=MATH-101.C2:racine-carree titre="À toi, sans aide"
Sans aide : simplifie chaque racine, garde les coefficients, puis regroupe les multiples d'une même racine.
:::

:::carte kp=MATH-101.C2:racine-carree lire=prop-equation-carre ref=P4 titre="L'équation x² = a"
L'équation $x^2 = a$ a deux solutions, $-\sqrt{a}$ et $\sqrt{a}$, si $a > 0$ ; une seule, $0$, si $a = 0$ ; aucune si $a < 0$, car un carré n'est jamais négatif.
:::

:::piege ref=K36 kp=MATH-101.C2:racine-carree confiance=oui titre="Une solution oubliée"
--- apres ---
On isole d'abord $x^2$, puis on n'oublie pas la solution négative : $3x^2 = 75$ donne $x^2 = 25$, donc $x = -5$ ou $x = 5$. Le symbole $\sqrt{25}$ ne désigne que $5$, mais l'équation a deux solutions.
:::

:::python kp=MATH-101.C2:racine-carree
```python
import math
print(math.sqrt(49), 49 ** 0.5)
```
```sortie
7.0 7.0
```
--- apres ---
`math.sqrt` et `** 0.5` calculent tous deux une racine carrée et renvoient un nombre à virgule, d'où `7.0`. Avec un nombre négatif, `math.sqrt(-4)` s'arrête sur une erreur : la racine n'existe pas dans les réels.
:::

:::memo ref=K37 kp=MATH-101.C2:racine-carree titre="À retenir : produit, pas somme"
:::

:::recap refs=K29,K32,K36 titre="Sans regarder"
:::

## Racines n-ièmes et exposant fractionnaire {#S4}

:::predire ref=K38/1 kp=MATH-101.C2:racine-nieme confiance=oui titre="Le cube qui donne 64"
Le cube d'un nombre, c'est ce nombre multiplié trois fois par lui-même. Prédis le nombre positif dont le cube vaut $64$.
--- apres ---
$4^3 = 4 \times 4 \times 4 = 64$ : c'est $4$, la racine cubique de $64$. Attention, $8$ a pour carré $64$, pas pour cube : $8^3 = 512$.
:::

:::carte kp=MATH-101.C2:racine-nieme lire=def-racine-nieme ref=K39 titre="Racine n-ième"
Pour $n \geq 2$ et $a \geq 0$, $a^{1/n}$, aussi noté $\sqrt[n]{a}$, est l'unique réel $b \geq 0$ tel que $b^n = a$. La notation garde la règle $(a^m)^n = a^{mn}$ : $\left(a^{1/n}\right)^n = a^1 = a$.
:::

:::piege ref=K40/1 kp=MATH-101.C2:racine-nieme confiance=oui titre="Un exposant en fraction"
--- apres ---
$a^{m/n} = \left(a^{1/n}\right)^m$ : on prend d'abord la racine $n$-ième, puis la puissance $m$. Ainsi $27^{2/3} = 3^2 = 9$. L'exposant $\dfrac{2}{3}$ n'est pas un coefficient : $27 \times \dfrac{2}{3} = 18$ est faux.
:::

:::exemple kp=MATH-101.C2:racine-nieme ref=K41 pourquoi_apres=1 titre="Proposer, puis vérifier, résolu"
Calcule $32^{1/5}$, puis $0{,}0016^{1/4}$.
--- etape but="Proposer un candidat" ---
On cherche un nombre positif dont la puissance cinquième vaut $32$. On essaie $2$.
--- etape but="Vérifier" ---
$2^5 = 2 \times 2 \times 2 \times 2 \times 2 = 32$ et $2 \geq 0$ : par unicité, $32^{1/5} = 2$.
--- etape but="Même méthode" ---
$0{,}2^4 = 0{,}0016$ et $0{,}2 \geq 0$, donc $0{,}0016^{1/4} = 0{,}2$.
:::

:::estompe ref=K42/1 kp=MATH-101.C2:racine-nieme montrer=1 titre="À toi, avec de l'aide"
Même méthode pour $0{,}0625^{1/4}$. La puissance de dix est séparée ; termine.
--- etape but="Séparer la puissance de dix" ---
$0{,}0625 = 625 \times 10^{-4}$.
--- etape but="Deux puissances quatrièmes" ---
$625 = 5^4$ et $10^{-4} = \left(10^{-1}\right)^4$.
--- etape but="Conclure" ---
$0{,}0625 = \left(5 \times 10^{-1}\right)^4 = 0{,}5^4$, donc $0{,}0625^{1/4} = 0{,}5$.
:::

:::carte ref=P6 kp=MATH-101.C2:racine-nieme titre="À toi, sans aide"
Sans aide : propose un candidat positif, puis vérifie sa puissance quatrième.
:::

:::python kp=MATH-101.C2:racine-nieme
```python
print(16 ** 0.25, 8 ** (1 / 3))
```
```sortie
2.0 2.0
```
--- apres ---
`** 0.25` calcule une racine quatrième et `** (1 / 3)` une racine cubique, avec un résultat à virgule. Avec une base négative, `(-8) ** (1 / 3)` ne renvoie pas `-2` : Python donne un nombre complexe, que ce cours ne traite pas.
:::

:::pont ref=K43/1 kp=MATH-101.C2:racine-nieme domaine=physique titre="La troisième loi de Kepler"
Pour les planètes et les astéroïdes qui tournent autour du Soleil, la période $T$, en années, et le demi-grand axe $a$ de l'orbite, en unités astronomiques, vérifient en bonne approximation $T^2 = a^3$ : c'est la troisième loi de Kepler.
--- apres ---
$T^2 = a^3$ et $T > 0$, donc $T = \left(a^3\right)^{1/2} = a^{3/2}$. Pour $a = 4$ : $4^3 = 64$ et $T = \sqrt{64} = 8$ ans. Pour la Terre, à $1$ ua du Soleil, la loi redonne bien $T = 1$ an.
:::

:::memo ref=K44 kp=MATH-101.C2:racine-nieme titre="À retenir : la racine n-ième"
:::

:::recap refs=K39,K40,K42 titre="Sans regarder"
:::

## Capitaliser et actualiser {#S5}

:::predire ref=K45 kp=MATH-101.C2:capitaliser confiance=oui titre="Des intérêts sur les intérêts"
Exemple fictif. $10\,000$ euros placés $10$ ans à $4\,\%$ par an rapportent $400$ euros par an si l'on retire les intérêts chaque année : $14\,000$ euros au bout de dix ans. Prédis ce qui se passe si les intérêts restent placés.
--- apres ---
$10\,000 \times 1{,}04^{10} \approx 14\,802{,}44$ euros. Les $802{,}44$ euros d'écart sont des intérêts produits par les intérêts. Sur trente ans, l'écart devient énorme : environ $32\,433{,}98$ euros, contre $22\,000$.
:::

:::carte kp=MATH-101.C2:capitaliser lire=prop-capitalisation figure=capital-compose ref=P7 titre="Valeur acquise"
Chaque année, le capital est multiplié par le coefficient $1 + t$. Au bout de $n$ années, il l'a été $n$ fois : $C_n = C_0 (1+t)^n$. La courbe des intérêts composés s'écarte de plus en plus de la droite des intérêts simples.
:::

:::exemple kp=MATH-101.C2:capitaliser ref=K46 pourquoi_apres=2 titre="Pourquoi une puissance, résolu"
On suit le capital $C_0$ année après année, au taux $t$.
--- etape but="La première année" ---
Le capital rapporte $t\,C_0$ : $C_1 = C_0 + t\,C_0 = C_0(1+t)$.
--- etape but="La deuxième année" ---
Les intérêts portent sur $C_1$ : $C_2 = C_1(1+t) = C_0(1+t)^2$.
--- etape but="De proche en proche" ---
Chaque année multiplie encore par $1 + t$ : $C_n = C_0(1+t)^n$.
:::

:::estompe ref=K47/1 kp=MATH-101.C2:capitaliser montrer=1 parties=b titre="À toi, avec de l'aide"
Exemple fictif : $2\,000$ euros placés $3$ ans à $5\,\%$ par an. Le coefficient est trouvé ; termine.
--- etape but="Le coefficient" ---
Chaque année, le capital est multiplié par $1 + 0{,}05 = 1{,}05$.
--- etape but="La puissance" ---
En $3$ ans : $1{,}05^3 = 1{,}157\,625$.
--- etape but="La valeur acquise" ---
$2\,000 \times 1{,}157\,625 = 2\,315{,}25$ euros.
:::

:::carte ref=K48 kp=MATH-101.C2:capitaliser titre="À toi, sans aide"
Sans aide : trouve le coefficient annuel, élève-le à la puissance du nombre d'années, puis multiplie par le capital.
:::

:::python kp=MATH-101.C2:capitaliser
```python
capital = 1000
for annee in [1, 2, 3]:
    capital = capital * 1.1
    print(annee, round(capital))
```
```sortie
1 1100
2 1210
3 1331
```
--- apres ---
Chaque passage dans la boucle multiplie le capital par $1{,}1$, soit $10\,\%$ d'intérêts. Les intérêts de la deuxième année, $110$ euros, portent sur $1\,100$ euros et non sur $1\,000$ : c'est la capitalisation.
:::

:::carte kp=MATH-101.C2:capitaliser ref=K49 titre="Remonter le temps"
Pour disposer de $C_n$ dans $n$ ans, il faut placer aujourd'hui $C_0 = \dfrac{C_n}{(1+t)^n} = C_n (1+t)^{-n}$ : c'est la valeur actuelle. L'exposant négatif remonte le temps de $n$ années. On dit qu'on actualise.
:::

:::piege ref=K50 kp=MATH-101.C2:capitaliser confiance=oui titre="Retirer 10 % par an ?"
--- apres ---
$1\,000 \times 1{,}1^2 = 1\,210$ : il faut placer $1\,000$ euros. Retirer $10\,\%$ par an ne défait pas une hausse de $10\,\%$, car $1{,}1 \times 0{,}9 = 0{,}99$ et non $1$. Pour remonter le temps, on divise par $1{,}1^2$.
:::

:::pont ref=K51/1 kp=MATH-101.C2:capitaliser domaine=finance titre="Presque le double"
Une règle de calcul mental, la règle de $72$, dit qu'un capital placé à $t\,\%$ par an double en environ $72 / t$ années. À $7\,\%$, cela fait une dizaine d'années : vérifie-le.
--- apres ---
$1{,}07^{10} \approx 1{,}97$ : à $7\,\%$ par an, un capital double presque en dix ans. À intérêts simples, il ne serait multiplié que par $1 + 10 \times 0{,}07 = 1{,}7$.
:::

:::memo ref=K52 kp=MATH-101.C2:capitaliser titre="À retenir : la valeur actuelle"
:::

:::recap refs=K48,K49 titre="Sans regarder"
:::

## Taux annuel moyen et racine du temps {#S6}

:::predire ref=K53/1 kp=MATH-101.C2:taux-moyen confiance=oui titre="Plus 21 % en deux ans"
Exemple fictif. Un placement passe de $1\,000$ euros à $1\,210$ euros en deux ans. Prédis le taux annuel constant qui produit la même évolution.
--- apres ---
$1\,000 \times 1{,}1 \times 1{,}1 = 1\,210$ : le taux annuel moyen est $10\,\%$. Diviser $21\,\%$ par $2$ donne $10{,}5\,\%$, trop haut : $1\,000 \times 1{,}105^2 = 1\,221{,}025$. Les gains de la première année ont eux-mêmes rapporté.
:::

:::carte kp=MATH-101.C2:taux-moyen ref=K54 titre="La formule du taux moyen"
Le taux annuel moyen $t$ est le taux constant qui produit la même évolution : $V_0(1+t)^n = V_n$. Comme $1 + t > 0$, l'unicité de la racine $n$-ième donne $t = \left(\dfrac{V_n}{V_0}\right)^{1/n} - 1$.
:::

:::exemple kp=MATH-101.C2:taux-moyen ref=K55 pourquoi_apres=1 titre="Dix ans d'un fonds indiciel, résolu"
SPY est un fonds coté qui suit l'indice S&P 500. Son cours ajusté, dividendes réinvestis, valait $172{,}32$ dollars le 31 décembre 2015 et $680{,}06$ dollars le 31 décembre 2025. Calcule son taux annuel moyen sur ces dix ans.
--- etape but="Le rapport" ---
$\dfrac{680{,}06}{172{,}32} \approx 3{,}9465$ : la valeur a été multipliée par près de $4$.
--- etape but="La racine dixième" ---
$3{,}9465^{1/10} \approx 1{,}1472$.
--- etape but="Le taux" ---
$t \approx 0{,}1472$, soit environ $14{,}72\,\%$ par an. Ce chiffre résume le passé d'un seul fonds ; il ne prédit rien.
:::

:::estompe ref=K56/1 kp=MATH-101.C2:taux-moyen montrer=1 parties=b titre="À toi, avec de l'aide"
Exemple fictif : $8\,000$ euros deviennent $11\,000$ euros en $5$ ans. Le rapport est calculé ; termine.
--- etape but="Le rapport" ---
$\dfrac{11\,000}{8\,000} = 1{,}375$.
--- etape but="La racine cinquième" ---
$1{,}375^{1/5} \approx 1{,}065\,76$.
--- etape but="Le taux" ---
$t \approx 0{,}065\,76$, soit $6{,}58\,\%$ par an, arrondi au centième.
:::

:::carte ref=K57 kp=MATH-101.C2:taux-moyen titre="À toi, sans aide"
Sans aide : le rapport, puis la racine $n$-ième, puis on retranche $1$.
:::

:::python kp=MATH-101.C2:taux-moyen
```python
v0, v1, n = 1000, 1331, 3
taux = (v1 / v0) ** (1 / n) - 1
print(round(taux * 100, 2))
```
```sortie
10.0
```
--- apres ---
`(v1 / v0) ** (1 / n)` calcule la racine cubique de $1{,}331$, qui vaut $1{,}1$. Le taux vaut donc $0{,}1$, soit $10\,\%$ par an : `round` arrondit à deux décimales, et Python affiche `10.0`.
:::

:::pont ref=K58/1 kp=MATH-101.C2:taux-moyen domaine=finance titre="Le risque et la racine du temps"
Le risque d'un actif se mesure par l'écart-type de ses rendements. Un résultat de probabilités, que tu démontreras plus tard, dit : si les rendements quotidiens sont indépendants et de même loi, l'écart-type sur $T$ jours est multiplié par $\sqrt{T}$, et non par $T$.
--- apres ---
$1\,\% \times \sqrt{25} = 5\,\%$, et non $25\,\%$. Avec la convention de $252$ séances de bourse par an, un écart-type quotidien de $1\,\%$ donne $1\,\% \times \sqrt{252} \approx 15{,}87\,\%$ par an : c'est la volatilité annualisée.
:::

:::memo ref=K59 kp=MATH-101.C2:taux-moyen titre="À retenir : le taux annuel moyen"
:::

:::recap refs=K54,P8 titre="Sans regarder"
:::
