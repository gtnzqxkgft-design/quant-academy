## Puissances d'exposant entier positif {#S1}

:::presentation
Une puissance écrit de façon compacte une multiplication répétée : $2^5$ remplace $2 \times 2 \times 2 \times 2 \times 2$. Une racine fait le chemin inverse : elle retrouve le nombre de départ quand on connaît son carré, son cube ou, plus généralement, sa puissance $n$-ième.

En finance, ces deux opérations sont partout. Un capital qui gagne $t$ par an pendant $n$ ans est multiplié par $(1+t)^n$ : c'est la capitalisation. Pour savoir ce que vaut aujourd'hui une somme promise dans $n$ ans, on la multiplie par $(1+t)^{-n}$ : c'est l'actualisation, et l'exposant négatif y prend tout son sens. Pour résumer dix ans de performance d'un placement par un seul taux annuel, on utilise l'exposant $\dfrac{1}{10}$, c'est-à-dire une racine dixième. Enfin, le risque d'un actif sur une longue durée s'estime souvent avec une racine carrée.

Ce chapitre reprend tout depuis la définition, démontre chaque règle, puis l'applique à ces calculs.
:::

:::objectifs
- Calculer $a^n$ pour $n$ entier positif, nul ou négatif, et savoir démontrer les règles de calcul.
- Utiliser $a^m \times a^n = a^{m+n}$ et $(a^m)^n = a^{mn}$ sans les confondre.
- Écrire un nombre en notation scientifique.
- Définir la racine carrée, simplifier une racine carrée et résoudre une équation $x^2 = a$.
- Définir la racine $n$-ième et l'exposant $\dfrac{1}{n}$.
- Calculer une valeur acquise, une valeur actuelle et un taux annuel moyen.
:::

Multiplier plusieurs fois un nombre par lui-même revient à compter des facteurs. Toute la première partie de la leçon repose sur cette idée : les règles sur les exposants ne sont que des comptages de facteurs.

:::definition id=def-puissance titre="Puissance d'exposant entier positif"
Pour un réel $a$ et un entier $n \geq 1$ : $a^n = \underbrace{a \times a \times \dots \times a}_{n \text{ facteurs}}$.

Le nombre $a$ s'appelle la **base** et $n$ l'**exposant**. On lit $a^n$ « $a$ puissance $n$ » ; $a^2$ se lit aussi « $a$ au carré » et $a^3$ « $a$ au cube ». En particulier, $a^1 = a$.
:::

Quelques valeurs à connaître : $2^5 = 32$, $10^3 = 1\,000$, $\left(\dfrac{1}{2}\right)^3 = \dfrac{1}{8}$, $(-3)^2 = 9$.

**Priorité.** Une puissance se calcule avant une multiplication, une division, une addition ou une soustraction, et elle ne porte que sur ce qui est écrit juste avant elle, un nombre, une lettre ou une parenthèse : $2 \times 3^2 = 2 \times 9 = 18$, et non $6^2 = 36$. Pour élever un produit ou un nombre négatif à une puissance, il faut des parenthèses.

:::attention
$-3^2$ et $(-3)^2$ sont deux nombres différents. Dans $-3^2$, l'exposant porte seulement sur $3$ : $-3^2 = -(3^2) = -9$. Dans $(-3)^2$, il porte sur $-3$ : $(-3)^2 = (-3) \times (-3) = 9$.
:::

:::propriete id=prop-produit titre="Produit de deux puissances"
Pour tout réel $a$ et tous entiers $m \geq 1$ et $n \geq 1$ : $a^m \times a^n = a^{m+n}$.
:::

:::demonstration de=prop-produit
L'idée : compter les facteurs.

$a^m \times a^n$ est un produit de $m$ facteurs $a$ suivi de $n$ facteurs $a$. Au total, il y a $m+n$ facteurs égaux à $a$ : c'est $a^{m+n}$ par définition.
:::

:::point id=P1 type=nombre reponse="32"
Sans calculatrice : que vaut $2^2 \times 2^3$ ?
:::

:::propriete id=prop-quotient titre="Quotient de deux puissances"
Pour tout réel $a \neq 0$ et tous entiers $m$ et $n$ tels que $m > n \geq 1$ : $\dfrac{a^m}{a^n} = a^{m-n}$.
:::

:::demonstration de=prop-quotient
L'idée : simplifier les facteurs communs au numérateur et au dénominateur.

Comme $m > n$, l'entier $m - n$ est au moins égal à $1$, et la propriété du produit donne $a^{m-n} \times a^n = a^{(m-n)+n} = a^m$.

Donc $\dfrac{a^m}{a^n} = \dfrac{a^{m-n} \times a^n}{a^n}$. Le nombre $a^n$ n'est pas nul, car un produit de facteurs non nuls n'est jamais nul. On peut donc simplifier par $a^n$ : $\dfrac{a^m}{a^n} = a^{m-n}$.
:::

:::propriete id=prop-puissance-de-puissance titre="Puissance d'une puissance"
Pour tout réel $a$ et tous entiers $m \geq 1$ et $n \geq 1$ : $(a^m)^n = a^{mn}$.
:::

:::demonstration de=prop-puissance-de-puissance
L'idée : $(a^m)^n$ est un produit de $n$ blocs identiques, chacun formé de $m$ facteurs.

$(a^m)^n = \underbrace{a^m \times a^m \times \dots \times a^m}_{n \text{ blocs}}$. Chaque bloc contient $m$ facteurs $a$ et il y a $n$ blocs : on compte $m \times n$ facteurs $a$ en tout. Donc $(a^m)^n = a^{mn}$.
:::

:::propriete id=prop-meme-exposant titre="Produit et quotient de même exposant"
Pour tous réels $a$ et $b$ et tout entier $n \geq 1$ : $(ab)^n = a^n b^n$. Si de plus $b \neq 0$ : $\left(\dfrac{a}{b}\right)^n = \dfrac{a^n}{b^n}$.
:::

:::demonstration de=prop-meme-exposant
L'idée : dans un produit, on peut changer l'ordre des facteurs et les regrouper comme on veut.

$(ab)^n = (ab) \times (ab) \times \dots \times (ab)$, avec $n$ facteurs $ab$. En regroupant les $n$ facteurs $a$ d'un côté et les $n$ facteurs $b$ de l'autre, on obtient $a^n \times b^n$.

Pour le quotient, on écrit $\dfrac{a}{b} = a \times \dfrac{1}{b}$, donc $\left(\dfrac{a}{b}\right)^n = a^n \times \left(\dfrac{1}{b}\right)^n$ d'après ce qui précède. Or $\left(\dfrac{1}{b}\right)^n$ est un produit de $n$ fractions de numérateur $1$ et de dénominateur $b$ : son numérateur vaut $1 \times 1 \times \dots \times 1 = 1$ et son dénominateur $b^n$. D'où $\left(\dfrac{a}{b}\right)^n = a^n \times \dfrac{1}{b^n} = \dfrac{a^n}{b^n}$.
:::

:::attention
$(a^3)^2 = a^6$ mais $a^3 \times a^2 = a^5$ : on multiplie les exposants dans le premier cas, on les additionne dans le second.

Il n'existe aucune règle pour une somme : $a^m + a^n$ ne se simplifie pas en une seule puissance, et $(a+b)^2$ n'est pas égal à $a^2 + b^2$ (par exemple $(1+2)^2 = 9$ alors que $1^2 + 2^2 = 5$). Le chapitre 3 traite le développement de $(a+b)^2$.
:::

:::exemple titre="Simplifier un quotient de puissances"
Simplifie $\dfrac{3^7 \times 3^2}{3^6}$ et donne le résultat sous forme d'un entier.

--- solution ---

Au numérateur, même base : $3^7 \times 3^2 = 3^{7+2} = 3^{9}$.

Puis $\dfrac{3^9}{3^6} = 3^{9-6} = 3^3$ (propriété du quotient, avec $9 > 6$).

Enfin, $3^3 = 3 \times 3 \times 3 = 27$.
:::

:::exemple titre="Des bases différentes mais un même exposant"
Calcule sans calculatrice $2^6 \times 5^6$.

--- solution ---

Les bases sont différentes : on ne peut pas additionner les exposants. En revanche, les exposants sont égaux, et la propriété $(ab)^n = a^n b^n$, lue de droite à gauche, donne :

$2^6 \times 5^6 = (2 \times 5)^6 = 10^6 = 1\,000\,000$.
:::

## Exposant nul, exposants négatifs et notation scientifique {#S2}

On voudrait que la règle du quotient $\dfrac{a^m}{a^n} = a^{m-n}$ reste vraie quand $m = n$ et quand $m < n$. Regardons ce qu'elle imposerait, pour $a \neq 0$.

- Si $m = n$ : $\dfrac{a^n}{a^n} = 1$, et la règle donnerait $a^{n-n} = a^0$. Il faut donc poser $a^0 = 1$.
- Si $m = 0$ : $\dfrac{a^0}{a^n} = \dfrac{1}{a^n}$, et la règle donnerait $a^{0-n} = a^{-n}$. Il faut donc poser $a^{-n} = \dfrac{1}{a^n}$.

Ces définitions ne sont pas arbitraires : ce sont les seules qui prolongent les règles déjà démontrées.

:::definition id=def-exposant-entier titre="Exposant nul et exposant négatif"
Pour tout réel $a \neq 0$ et tout entier $n \geq 1$ : $a^0 = 1$ et $a^{-n} = \dfrac{1}{a^n}$.

En particulier, $a^{-1} = \dfrac{1}{a}$ est l'inverse de $a$. Les écritures $0^0$ et $0^{-n}$ ne sont pas définies dans ce cours : $\dfrac{1}{0^n}$ n'a pas de sens.
:::

Exemples : $5^0 = 1$, $2^{-3} = \dfrac{1}{2^3} = \dfrac{1}{8}$, $10^{-2} = \dfrac{1}{100} = 0{,}01$, $\left(\dfrac{2}{3}\right)^{-1} = \dfrac{3}{2}$.

:::attention
Un exposant négatif ne rend pas le nombre négatif : $2^{-3} = \dfrac{1}{8}$ est positif. Le signe $-$ placé dans l'exposant signifie « prendre l'inverse », pas « prendre l'opposé ».
:::

:::propriete id=prop-regles-entieres titre="Les règles restent vraies pour tous les exposants entiers"
Pour tous réels $a \neq 0$ et $b \neq 0$ et tous entiers relatifs $m$ et $n$ (positifs, nuls ou négatifs) :

- $a^m \times a^n = a^{m+n}$ ;
- $\dfrac{a^m}{a^n} = a^{m-n}$ ;
- $(a^m)^n = a^{mn}$ ;
- $(ab)^n = a^n b^n$ et $\left(\dfrac{a}{b}\right)^n = \dfrac{a^n}{b^n}$.
:::

:::demonstration de=prop-regles-entieres
L'idée : se ramener aux exposants positifs, déjà traités, grâce à $a^{-p} = \dfrac{1}{a^p}$. Tout exposant négatif s'écrit $-p$ avec $p \geq 1$.

**Une remarque d'abord.** Pour tout entier relatif $k$, $\dfrac{1}{a^k} = a^{-k}$. Si $k \geq 1$, c'est la définition. Si $k = 0$, les deux membres valent $1$. Si $k = -p$ avec $p \geq 1$, alors $\dfrac{1}{a^{-p}} = \dfrac{1}{1/a^p} = a^p = a^{-k}$.

**Produit.** On distingue les signes de $m$ et de $n$.

1. $m \geq 0$ et $n \geq 0$ : c'est la propriété du produit déjà démontrée ; si l'un des deux est nul, par exemple $n = 0$, on a directement $a^m \times 1 = a^m = a^{m+0}$.
2. $m = -p$ et $n = -q$ avec $p \geq 1$ et $q \geq 1$ : $a^{-p} \times a^{-q} = \dfrac{1}{a^p} \times \dfrac{1}{a^q} = \dfrac{1}{a^p a^q} = \dfrac{1}{a^{p+q}} = a^{-(p+q)} = a^{m+n}$.
3. $m = p \geq 0$ et $n = -q$ avec $q \geq 1$ : $a^p \times a^{-q} = \dfrac{a^p}{a^q}$. Si $p > q$, c'est $a^{p-q}$ par la propriété du quotient. Si $p = q$, c'est $1 = a^0 = a^{p-q}$. Si $p < q$, en simplifiant par $a^p$, c'est $\dfrac{1}{a^{q-p}} = a^{-(q-p)} = a^{p-q}$. Dans les trois cas, on obtient $a^{p-q} = a^{m+n}$.
4. $m < 0 \leq n$ : c'est le cas 3 en échangeant les rôles de $m$ et de $n$.

**Quotient.** D'après la remarque, $\dfrac{a^m}{a^n} = a^m \times \dfrac{1}{a^n} = a^m \times a^{-n}$, puis la règle du produit qu'on vient d'établir donne $a^{m+(-n)} = a^{m-n}$.

**Puissance d'une puissance.** Si $n \geq 1$, $(a^m)^n$ est un produit de $n$ facteurs égaux à $a^m$ ; la règle du produit, appliquée de proche en proche, donne $a^{m+m+\dots+m} = a^{mn}$. Si $n = 0$, les deux membres valent $1$. Si $n = -q$ avec $q \geq 1$ : $(a^m)^{-q} = \dfrac{1}{(a^m)^q} = \dfrac{1}{a^{mq}} = a^{-mq} = a^{mn}$.

**Même exposant.** Pour $n \geq 1$, c'est la propriété déjà démontrée. Pour $n = 0$, les deux membres valent $1$. Pour $n = -q$ avec $q \geq 1$ : $(ab)^{-q} = \dfrac{1}{(ab)^q} = \dfrac{1}{a^q b^q} = \dfrac{1}{a^q} \times \dfrac{1}{b^q} = a^{-q} b^{-q}$. Pour le quotient, on écrit $\dfrac{a}{b} = a \times b^{-1}$ : $\left(\dfrac{a}{b}\right)^n = a^n \times \left(b^{-1}\right)^n = a^n \times b^{-n} = \dfrac{a^n}{b^n}$, en utilisant la règle du même exposant, puis celle de la puissance d'une puissance, puis la remarque.
:::

:::propriete id=prop-signe titre="Signe d'une puissance d'un nombre négatif"
Pour tout réel $a$ et tout entier $n \geq 1$ : $(-a)^n = a^n$ si $n$ est pair, et $(-a)^n = -a^n$ si $n$ est impair. En particulier, $(-1)^n$ vaut $1$ si $n$ est pair et $-1$ si $n$ est impair.
:::

:::demonstration de=prop-signe
L'idée : $-a = (-1) \times a$, et les facteurs $-1$ se neutralisent deux par deux.

D'après la règle du même exposant, $(-a)^n = \left((-1) \times a\right)^n = (-1)^n \times a^n$.

Dans $(-1)^n$, on regroupe les facteurs par paires ; chaque paire vaut $(-1) \times (-1) = 1$. Si $n$ est pair, tous les facteurs sont appariés et $(-1)^n = 1$. Si $n$ est impair, il reste un facteur $-1$ isolé et $(-1)^n = -1$. D'où le résultat.
:::

:::exemple titre="Exposants négatifs et changement de base"
Écris $A = \dfrac{2^{-3} \times 4^2}{8^{-1}}$ sous la forme d'une puissance de $2$, puis donne sa valeur entière.

--- solution ---

On écrit chaque base comme une puissance de $2$ : $4 = 2^2$ et $8 = 2^3$. Donc $4^2 = (2^2)^2 = 2^4$ et $8^{-1} = (2^3)^{-1} = 2^{-3}$.

Numérateur : $2^{-3} \times 2^4 = 2^{-3+4} = 2^1$.

Quotient : $A = \dfrac{2^1}{2^{-3}} = 2^{1-(-3)} = 2^{4} = 16$.
:::

:::exemple titre="Puissance négative d'une fraction"
Calcule $\left(\dfrac{2}{5}\right)^{-3}$ et donne une fraction irréductible.

--- solution ---

Par définition, $\left(\dfrac{2}{5}\right)^{-3} = \dfrac{1}{\left(\dfrac{2}{5}\right)^3}$.

Règle du même exposant : $\left(\dfrac{2}{5}\right)^3 = \dfrac{2^3}{5^3} = \dfrac{8}{125}$.

Diviser par une fraction revient à multiplier par son inverse : $\dfrac{1}{\dfrac{8}{125}} = \dfrac{125}{8}$.

Raccourci à retenir : $\left(\dfrac{a}{b}\right)^{-n} = \left(\dfrac{b}{a}\right)^{n}$. On inverse la fraction, puis on l'élève à la puissance $n$.
:::

Python calcule exactement avec des fractions grâce au module `fractions` de la bibliothèque standard. L'opérateur `**` est la puissance ; avec un exposant négatif, il donne l'inverse. Le programme ci-dessous vérifie les deux exemples précédents et celui de la section *Puissances d'exposant entier positif*.

:::python
```python
from fractions import Fraction

print(f"{Fraction(2, 5) ** -3}")
print(f"{Fraction(2) ** -3 * Fraction(4) ** 2 / Fraction(8) ** -1}")
print(f"{3 ** 7 * 3 ** 2 // 3 ** 6}")
```
```sortie
125/8
16
27
```
:::

:::point id=P2 type=fraction reponse="1/25"
Écris $5^{-2}$ sous la forme d'une fraction irréductible.
:::

:::point id=P3 type=nombre reponse="1"
Donne l'entier $n$ tel que $\dfrac{2^5 \times 2^{-8}}{2^{-4}} = 2^n$.
:::

Les puissances de $10$ servent à écrire les très grands et les très petits nombres. Pour $n \geq 1$, $10^n$ s'écrit avec un $1$ suivi de $n$ zéros, et $10^{-n} = \dfrac{1}{10^n}$ s'écrit avec le chiffre $1$ à la $n$-ième place après la virgule : $10^{-4} = 0{,}0001$. Multiplier par $10^n$ décale la virgule de $n$ rangs vers la droite ; multiplier par $10^{-n}$ la décale de $n$ rangs vers la gauche.

En finance, l'unité de mesure des petits écarts de taux est le point de base : un point de base vaut $0{,}01\,\%$, c'est-à-dire $0{,}0001 = 10^{-4}$.

:::definition id=def-notation-scientifique titre="Notation scientifique"
La notation scientifique d'un réel $x > 0$ est son écriture $x = a \times 10^n$, où $a$ est un réel tel que $1 \leq a < 10$ et $n$ un entier relatif. Cette écriture existe et elle est unique. Pour un réel négatif, on écrit $x = -a \times 10^n$ avec le même $a$ et le même $n$ que pour $-x$.
:::

:::exemple titre="Écrire en notation scientifique"
Écris $0{,}00037$ et $58\,200\,000$ en notation scientifique.

--- solution ---

Pour $0{,}00037$ : on place la virgule juste après le premier chiffre non nul, ce qui donne $a = 3{,}7$. Pour passer de $3{,}7$ à $0{,}00037$, on décale la virgule de $4$ rangs vers la gauche, ce qui revient à multiplier par $10^{-4}$. Donc $0{,}00037 = 3{,}7 \times 10^{-4}$.

Pour $58\,200\,000$ : $a = 5{,}82$, et l'on décale la virgule de $7$ rangs vers la droite. Donc $58\,200\,000 = 5{,}82 \times 10^{7}$.

Contrôle : dans les deux cas, $a$ est bien compris entre $1$ et $10$.
:::

## Racines carrées {#S3}

Un carré n'est jamais négatif. Si $x \geq 0$, alors $x^2 = x \times x \geq 0$. Si $x < 0$, alors $x^2 = (-x)^2$ (propriété du signe, $2$ est pair) avec $-x > 0$, donc $x^2 > 0$. Par conséquent, aucun réel n'a un carré strictement négatif.

Inversement, pour un nombre $a \geq 0$, on cherche les nombres dont le carré vaut $a$. Par exemple, $3^2 = 9$ et $(-3)^2 = 9$ : il y en a deux, opposés l'un de l'autre. La racine carrée désigne celui qui est positif.

:::definition id=def-racine-carree titre="Racine carrée"
Pour tout réel $a \geq 0$, la racine carrée de $a$, notée $\sqrt{a}$, est l'unique réel **positif ou nul** dont le carré vaut $a$ :

$$\sqrt{a} \geq 0 \quad \text{et} \quad \left(\sqrt{a}\right)^2 = a.$$

Pour $a < 0$, $\sqrt{a}$ n'est pas défini dans $\mathbb{R}$.
:::

Le mot « unique » cache deux affirmations. L'existence d'un tel nombre (par exemple d'un réel positif dont le carré vaut $2$) est admise : elle repose sur la construction des nombres réels, étudiée en analyse. L'unicité, elle, se démontre en quelques lignes.

:::propriete id=prop-unicite-racine titre="Unicité de la racine carrée"
Si $b \geq 0$, $c \geq 0$ et $b^2 = c^2$, alors $b = c$.
:::

:::demonstration de=prop-unicite-racine
L'idée : transformer l'égalité des carrés en un produit nul.

En développant par double distributivité (règle que le chapitre 3 démontre), $(b - c)(b + c) = b^2 + bc - cb - c^2 = b^2 - c^2$. Comme $b^2 = c^2$, on obtient $(b - c)(b + c) = 0$.

Un produit de deux réels n'est nul que si l'un des facteurs est nul (règle du produit nul, démontrée au chapitre 4). Donc $b - c = 0$ ou $b + c = 0$.

- Si $b - c = 0$, alors $b = c$.
- Si $b + c = 0$ : une somme de deux nombres positifs ou nuls n'est nulle que si les deux sont nuls, donc $b = c = 0$.

Dans les deux cas, $b = c$.
:::

Exemples : $\sqrt{0} = 0$, $\sqrt{1} = 1$, $\sqrt{49} = 7$, $\sqrt{0{,}25} = 0{,}5$, $\sqrt{\dfrac{9}{16}} = \dfrac{3}{4}$. Chaque fois, on vérifie que le candidat est positif et que son carré redonne le nombre sous la racine. En revanche, $\sqrt{2} \approx 1{,}414$ n'est pas un nombre décimal : dans un calcul exact, on le garde sous la forme $\sqrt{2}$.

:::propriete id=prop-racine-produit titre="Racine d'un produit et d'un quotient"
Pour tous réels $a \geq 0$ et $b \geq 0$ : $\sqrt{ab} = \sqrt{a} \times \sqrt{b}$. Si de plus $b > 0$ : $\sqrt{\dfrac{a}{b}} = \dfrac{\sqrt{a}}{\sqrt{b}}$.
:::

:::demonstration de=prop-racine-produit
L'idée : pour montrer qu'un nombre est la racine carrée de $ab$, il suffit de vérifier qu'il est positif ou nul et que son carré vaut $ab$ ; l'unicité fait le reste.

Le nombre $\sqrt{a} \times \sqrt{b}$ est positif ou nul, comme produit de deux nombres positifs ou nuls. Son carré vaut $\left(\sqrt{a} \times \sqrt{b}\right)^2 = \left(\sqrt{a}\right)^2 \times \left(\sqrt{b}\right)^2 = a \times b$, par la règle du même exposant. Le nombre $\sqrt{ab}$ est, lui aussi, positif ou nul et de carré $ab$. Par unicité, $\sqrt{a} \times \sqrt{b} = \sqrt{ab}$.

Pour le quotient, $\sqrt{b} > 0$ : il est positif ou nul, et il n'est pas nul, sinon on aurait $b = 0^2 = 0$. Le nombre $\dfrac{\sqrt{a}}{\sqrt{b}}$ est donc positif ou nul, et son carré vaut $\dfrac{\left(\sqrt{a}\right)^2}{\left(\sqrt{b}\right)^2} = \dfrac{a}{b}$. Par unicité, c'est $\sqrt{\dfrac{a}{b}}$.
:::

:::propriete id=prop-racine-du-carre titre="Racine d'un carré"
Pour tout réel $a$ : $\sqrt{a^2} = \lvert a \rvert$, où la valeur absolue $\lvert a \rvert$ vaut $a$ si $a \geq 0$ et $-a$ si $a < 0$. Pour tout réel $a \geq 0$ : $\left(\sqrt{a}\right)^2 = a$.
:::

:::demonstration de=prop-racine-du-carre
L'idée : $\lvert a \rvert$ est positif ou nul et a le même carré que $a$.

Si $a \geq 0$, alors $\lvert a \rvert = a$ et $\lvert a \rvert^2 = a^2$. Si $a < 0$, alors $\lvert a \rvert = -a$ et $\lvert a \rvert^2 = (-a)^2 = a^2$ (propriété du signe, $2$ est pair). Dans les deux cas, $\lvert a \rvert \geq 0$ et $\lvert a \rvert^2 = a^2$ : par unicité, $\lvert a \rvert = \sqrt{a^2}$.

La seconde égalité est la définition même de $\sqrt{a}$.
:::

:::attention
$\sqrt{a + b}$ n'est pas égal à $\sqrt{a} + \sqrt{b}$ en général : $\sqrt{9 + 16} = \sqrt{25} = 5$, alors que $\sqrt{9} + \sqrt{16} = 3 + 4 = 7$. Les seules règles concernent le produit et le quotient.

De même, $\sqrt{(-5)^2} = \sqrt{25} = 5$, et non $-5$ : une racine carrée n'est jamais négative.
:::

:::methode titre="Simplifier une racine carrée"
Pour écrire $\sqrt{N}$, avec $N$ entier positif, sous la forme $a\sqrt{b}$ avec $b$ entier le plus petit possible :

1. cherche le plus grand carré d'entier $a^2$ (parmi $4, 9, 16, 25, 36, 49, 64, 81, 100, \dots$) qui divise $N$ ;
2. écris $N = a^2 \times b$ ;
3. applique la règle du produit : $\sqrt{N} = \sqrt{a^2} \times \sqrt{b} = a\sqrt{b}$.

Si le carré choisi n'est pas le plus grand, recommence sur le nouveau nombre sous la racine : $\sqrt{72} = \sqrt{4 \times 18} = 2\sqrt{18} = 2\sqrt{9 \times 2} = 2 \times 3\sqrt{2} = 6\sqrt{2}$.

Pour supprimer une racine au dénominateur, multiplie le numérateur et le dénominateur par cette racine : $\dfrac{1}{\sqrt{2}} = \dfrac{\sqrt{2}}{\sqrt{2} \times \sqrt{2}} = \dfrac{\sqrt{2}}{2}$.
:::

:::exemple titre="Réduire une somme de racines"
Écris $\sqrt{28} + \sqrt{63} - \sqrt{7}$ sous la forme $c\sqrt{7}$, avec $c$ entier.

--- solution ---

On simplifie chaque racine séparément :

- $28 = 4 \times 7$, donc $\sqrt{28} = \sqrt{4} \times \sqrt{7} = 2\sqrt{7}$ ;
- $63 = 9 \times 7$, donc $\sqrt{63} = \sqrt{9} \times \sqrt{7} = 3\sqrt{7}$ ;
- $\sqrt{7} = 1 \times \sqrt{7}$.

Les trois termes sont des multiples de $\sqrt{7}$ : on les regroupe comme on écrirait $2x + 3x - x = 4x$. Donc $\sqrt{28} + \sqrt{63} - \sqrt{7} = 4\sqrt{7}$.
:::

On sait maintenant résoudre les équations où l'inconnue apparaît seulement au carré.

:::propriete id=prop-equation-carre titre="Équation dont l'inconnue est au carré"
Soit $a$ un réel. L'équation $x^2 = a$, d'inconnue réelle $x$ :

- a deux solutions, $-\sqrt{a}$ et $\sqrt{a}$, si $a > 0$ ;
- a une seule solution, $0$, si $a = 0$ ;
- n'a aucune solution si $a < 0$.
:::

:::demonstration de=prop-equation-carre
L'idée : passer par la valeur absolue, qui est positive, pour pouvoir utiliser l'unicité de la racine carrée.

Si $a < 0$ : un carré n'est jamais strictement négatif, donc aucun réel ne vérifie $x^2 = a$.

Si $a \geq 0$ : pour tout réel $x$, $\lvert x \rvert^2 = x^2$ (propriété précédente) et $a = \left(\sqrt{a}\right)^2$. L'équation $x^2 = a$ s'écrit donc $\lvert x \rvert^2 = \left(\sqrt{a}\right)^2$. Les nombres $\lvert x \rvert$ et $\sqrt{a}$ sont positifs ou nuls ; par unicité, cette égalité équivaut à $\lvert x \rvert = \sqrt{a}$, c'est-à-dire à $x = \sqrt{a}$ ou $x = -\sqrt{a}$. Si $a > 0$, ces deux nombres sont distincts ; si $a = 0$, ils valent tous deux $0$.
:::

:::point id=P4 type=ensemble reponse="{-9 ; 9}"
Résous dans $\mathbb{R}$ l'équation $x^2 = 81$. Écris l'ensemble des solutions entre accolades, avec « ; » entre les éléments.
:::

:::point id=P5 type=nombre reponse="6"
Sans calculatrice, calcule $\sqrt{12} \times \sqrt{3}$.
:::

## Racines n-ièmes et exposant fractionnaire {#S4}

La racine carrée répond à la question « quel nombre positif a pour carré $a$ ? ». On pose la même question avec un cube, une puissance quatrième, et ainsi de suite. Par exemple, $2^3 = 8$ : le nombre positif dont le cube vaut $8$ est $2$.

Pour que cette question ait au plus une réponse, il faut savoir que l'élévation à la puissance $n$ conserve l'ordre des nombres positifs.

:::propriete id=prop-croissance titre="Les puissances conservent l'ordre des nombres positifs"
Pour tous réels $x$ et $y$ tels que $0 \leq x < y$, et pour tout entier $n \geq 1$ : $x^n < y^n$.
:::

:::demonstration de=prop-croissance
L'idée : raisonner de proche en proche, on dit « par récurrence ». On vérifie la propriété pour $n = 1$, puis on montre que si elle est vraie pour un entier $n$, elle l'est aussi pour $n + 1$. Elle est alors vraie pour $n = 1$, donc pour $n = 2$, donc pour $n = 3$, et ainsi de suite pour tout $n$.

Pour $n = 1$ : $x^1 = x < y = y^1$.

Supposons $x^n < y^n$ pour un certain entier $n \geq 1$. Alors :

- $x^{n+1} = x^n \times x \leq x^n \times y$, car $x \leq y$ et $x^n \geq 0$ : multiplier les deux membres d'une inégalité par un nombre positif ou nul conserve son sens ;
- $x^n \times y < y^n \times y = y^{n+1}$, car $x^n < y^n$ et $y > 0$ : multiplier par un nombre strictement positif conserve une inégalité stricte.

En enchaînant les deux lignes, $x^{n+1} < y^{n+1}$ : c'est la propriété pour l'entier $n + 1$.
:::

Conséquence : si $b \geq 0$, $c \geq 0$ et $b^n = c^n$, alors $b = c$. En effet, si l'on avait $b < c$ ou $c < b$, les puissances $n$-ièmes seraient elles aussi différentes. Le nombre positif ou nul dont la puissance $n$-ième vaut $a$ est donc unique ; son existence est admise, comme pour la racine carrée.

:::definition id=def-racine-nieme titre="Racine n-ième et exposant 1/n"
Soit $n \geq 2$ un entier et $a \geq 0$ un réel. La racine $n$-ième de $a$ est l'unique réel $b \geq 0$ tel que $b^n = a$. On la note $a^{1/n}$ ou $\sqrt[n]{a}$.

Pour $n = 2$, c'est la racine carrée : $a^{1/2} = \sqrt{a}$. Pour $n = 3$, on parle de racine cubique.
:::

Pourquoi la notation $a^{1/n}$ ? Si l'on veut que la règle $(a^m)^n = a^{mn}$ reste vraie pour l'exposant $\dfrac{1}{n}$, on doit avoir $\left(a^{1/n}\right)^n = a^{\frac{1}{n} \times n} = a^1 = a$. Le nombre $a^{1/n}$ doit donc avoir $a$ pour puissance $n$-ième : c'est exactement la racine $n$-ième. La notation est choisie pour que les règles de calcul continuent de fonctionner.

De même, pour un entier $m \geq 1$, on pose $a^{m/n} = \left(a^{1/n}\right)^m$ ; par exemple, $8^{2/3} = \left(8^{1/3}\right)^2 = 2^2 = 4$. Les exposants réels quelconques seront étudiés avec les fonctions exponentielles, dans le module MATH-102.

:::attention
$a^{1/n}$ n'est pas $\dfrac{a}{n}$ : $8^{1/3} = 2$, alors que $\dfrac{8}{3} \approx 2{,}67$.

Dans ce cours, $a^{1/n}$ n'est défini que pour $a \geq 0$. Python lui-même ne donne pas $-2$ pour `(-8) ** (1/3)` : il renvoie un nombre complexe.
:::

:::exemple titre="Calculer des racines n-ièmes"
Calcule $32^{1/5}$, $0{,}0016^{1/4}$ et $1{,}21^{1/2}$.

--- solution ---

Chaque fois, on propose un candidat positif et on vérifie que sa puissance $n$-ième redonne le nombre de départ ; l'unicité garantit alors que c'est le bon.

- $2^5 = 2 \times 2 \times 2 \times 2 \times 2 = 32$ et $2 \geq 0$, donc $32^{1/5} = 2$.
- $0{,}2^4 = 0{,}2 \times 0{,}2 \times 0{,}2 \times 0{,}2 = 0{,}0016$ et $0{,}2 \geq 0$, donc $0{,}0016^{1/4} = 0{,}2$.
- $1{,}1^2 = 1{,}21$ et $1{,}1 \geq 0$, donc $1{,}21^{1/2} = \sqrt{1{,}21} = 1{,}1$.
:::

:::point id=P6 type=nombre reponse="3"
Que vaut $81^{1/4}$ ?
:::

## Capitaliser et actualiser {#S5}

Rappel du chapitre 1 : augmenter une valeur de $t$, écrit en décimal ($4\,\%$ s'écrit $t = 0{,}04$), revient à la multiplier par le coefficient multiplicateur $1 + t$.

Un capital placé à intérêts composés rapporte chaque année des intérêts au taux $t$, et ces intérêts restent placés : l'année suivante, ils rapportent à leur tour des intérêts. On note :

- $C_0$ le capital placé au départ ;
- $t$ le taux annuel, en écriture décimale ;
- $n$ le nombre d'années de placement ;
- $C_n$ la valeur du capital au bout de $n$ années, appelée valeur acquise.

:::propriete id=prop-capitalisation titre="Valeur acquise à intérêts composés"
Avec ces notations, pour tout entier $n \geq 0$ : $C_n = C_0 \times (1+t)^n$.
:::

:::demonstration de=prop-capitalisation
L'idée : chaque année, le capital est multiplié par le même coefficient $1 + t$ ; au bout de $n$ années, on l'a multiplié $n$ fois. C'est le cas particulier de $n$ variations successives toutes égales à $t$ (chapitre 1).

Pour $n = 0$ : $C_0 = C_0 \times (1+t)^0$, car $(1+t)^0 = 1$.

Pendant l'année qui suit l'année $n$, le capital $C_n$ rapporte $t \times C_n$ d'intérêts, donc $C_{n+1} = C_n + t\,C_n = C_n \times (1+t)$.

De proche en proche : si $C_n = C_0 (1+t)^n$, alors $C_{n+1} = C_0 (1+t)^n \times (1+t) = C_0 (1+t)^{n+1}$ par la règle du produit. La formule, vraie pour $n = 0$, est donc vraie pour $n = 1$, puis pour $n = 2$, et pour tout $n$.
:::

:::finance sans_donnees="exemple fictif : capital et taux choisis pour illustrer le calcul"
Exemple fictif. On place $10\,000$ euros au taux annuel de $4\,\%$. Au bout de $10$ ans, la valeur acquise est

$$C_{10} = 10\,000 \times 1{,}04^{10} \approx 14\,802{,}44 \text{ euros}.$$

Si les intérêts étaient retirés chaque année au lieu d'être replacés (intérêts simples), on gagnerait $400$ euros par an, soit $10 \times 400 = 4\,000$ euros, et l'on aurait $14\,000$ euros au total. L'écart de $802{,}44$ euros vient des intérêts produits par les intérêts. Il grandit très vite avec la durée : au bout de $30$ ans, $10\,000 \times 1{,}04^{30} \approx 32\,433{,}98$ euros, contre $22\,000$ euros en intérêts simples.
:::

:::python
```python
capital = 10_000
taux = 0.04
for annees in [0, 5, 10, 20, 30]:
    valeur = capital * (1 + taux) ** annees
    print(f"{annees} ans : {valeur:.2f} euros")
```
```sortie
0 ans : 10000.00 euros
5 ans : 12166.53 euros
10 ans : 14802.44 euros
20 ans : 21911.23 euros
30 ans : 32433.98 euros
```
:::

Le calcul inverse répond à une autre question : combien faut-il placer aujourd'hui pour disposer d'une somme $C_n$ dans $n$ ans ? De $C_n = C_0 (1+t)^n$, on tire, en divisant par $(1+t)^n$, qui n'est pas nul car $1 + t > 0$ :

$$C_0 = \dfrac{C_n}{(1+t)^n} = C_n \times (1+t)^{-n}.$$

$C_0$ s'appelle la **valeur actuelle** de $C_n$ ; multiplier par $(1+t)^{-n}$, c'est **actualiser**. L'exposant négatif traduit l'idée que l'on remonte le temps de $n$ années. La valorisation des actifs financiers (obligations, actions, projets d'entreprise) repose sur cette opération, que tu retrouveras en finance d'entreprise.

:::exemple titre="Valeur actuelle d'une somme future"
Exemple fictif. Combien faut-il placer aujourd'hui, à intérêts composés au taux annuel de $5\,\%$, pour disposer de $20\,000$ euros dans $8$ ans ? Arrondis au centime.

--- solution ---

On cherche $C_0$ tel que $C_0 \times 1{,}05^8 = 20\,000$. Donc

$$C_0 = 20\,000 \times 1{,}05^{-8} = \dfrac{20\,000}{1{,}05^{8}} \approx \dfrac{20\,000}{1{,}477455} \approx 13\,536{,}79 \text{ euros}.$$

Vérification : $13\,536{,}79 \times 1{,}05^8 \approx 20\,000$.

Remarque : retirer $5\,\%$ par an pendant $8$ ans, c'est-à-dire calculer $20\,000 \times 0{,}95^8$, ne donne pas le bon résultat, car une baisse de $5\,\%$ n'annule pas une hausse de $5\,\%$ : $1{,}05 \times 0{,}95 = 0{,}9975$, et non $1$.
:::

:::point id=P7 type=nombre reponse="1210"
Exemple fictif. On place $1\,000$ euros à intérêts composés au taux annuel de $10\,\%$. Quelle est la valeur acquise, en euros, au bout de $2$ ans ?
:::

## Taux annuel moyen et racine du temps {#S6}

Problème inverse : on connaît la valeur de départ $V_0$, la valeur d'arrivée $V_n$ et la durée $n$ en années, et l'on cherche le taux annuel constant $t$ qui aurait produit la même évolution. Ce taux s'appelle le **taux annuel moyen** (on dit aussi taux de croissance annuel composé). On cherche $t > -1$, car une baisse de $100\,\%$ ou plus ramènerait la valeur à zéro ou en dessous.

Le taux $t$ vérifie $V_0 (1+t)^n = V_n$, donc $(1+t)^n = \dfrac{V_n}{V_0}$. Comme $1 + t > 0$ et $\dfrac{V_n}{V_0} > 0$, l'unicité de la racine $n$-ième donne :

$$1 + t = \left(\dfrac{V_n}{V_0}\right)^{1/n}, \quad \text{donc} \quad t = \left(\dfrac{V_n}{V_0}\right)^{1/n} - 1.$$

:::exemple titre="Pourquoi on ne divise pas la hausse totale par le nombre d'années"
Exemple fictif. Un placement passe de $1\,000$ euros à $1\,210$ euros en $2$ ans. Calcule son taux annuel moyen, puis compare-le à la hausse totale divisée par $2$.

--- solution ---

$t = \left(\dfrac{1\,210}{1\,000}\right)^{1/2} - 1 = \sqrt{1{,}21} - 1 = 1{,}1 - 1 = 0{,}1$, soit $10\,\%$ par an. Vérification : $1\,000 \times 1{,}1 \times 1{,}1 = 1\,210$.

La hausse totale est de $21\,\%$ ; la diviser par $2$ donne $10{,}5\,\%$, ce qui est trop élevé : $1\,000 \times 1{,}105^2 = 1\,221{,}025$ euros, et non $1\,210$. La division ignore que les gains de la première année produisent eux-mêmes des gains la deuxième année.
:::

:::finance faits="spy_cagr_2015_2025_pct,spy_cours_2015_12_31,spy_cours_2025_12_31"
Données réelles, figées dans les fichiers de l'académie. SPY est un fonds indiciel coté (ETF) qui réplique l'indice S&P 500. Son cours ajusté était de 172,32 dollars le 31 décembre 2015 et de 680,06 dollars le 31 décembre 2025. Un cours ajusté n'est pas le cours coté ce jour-là : il est recalculé pour tenir compte des dividendes, comptés comme réinvestis, et des divisions d'actions, de sorte que son évolution mesure la performance totale du fonds. Sur $n = 10$ ans, le taux annuel moyen $t$ vérifie $172{,}32 \times (1+t)^{10} = 680{,}06$, donc

$$t = \left(\dfrac{680{,}06}{172{,}32}\right)^{1/10} - 1 \approx 14{,}72\,\%,$$

soit environ 14,72 % par an.

Ce chiffre résume dix années très différentes les unes des autres : il ne dit pas que chaque année a rapporté 14,72 %, ni que les dix années suivantes rapporteront autant. Il décrit le passé d'un seul actif ; il ne prédit rien.
:::

Une seconde application des racines concerne le risque.

:::finance sans_donnees="exemple fictif : écart-type quotidien choisi pour illustrer la règle de la racine du temps"
Exemple fictif. Le risque d'un actif se mesure souvent par l'écart-type de ses rendements, c'est-à-dire l'ampleur typique de leurs écarts à la moyenne ; tu le définiras précisément dans le module FIN-101. Supposons un écart-type quotidien de $1\,\%$.

En première approximation, le rendement sur $T$ jours est la somme des $T$ rendements quotidiens. Si l'on suppose ces rendements indépendants (le rendement d'un jour ne renseigne pas sur celui des autres jours) et de même loi (chaque jour, le hasard suit le même mécanisme, avec le même écart-type), l'écart-type de leur somme est multiplié par $\sqrt{T}$, et non par $T$ ; tu le démontreras en probabilités. Avec la convention usuelle de $252$ séances de bourse par an, l'écart-type annuel vaut environ

$$1\,\% \times \sqrt{252} \approx 15{,}87\,\%.$$

C'est la volatilité annualisée. Ce calcul n'est qu'un modèle : quand les rendements de jours successifs ne sont pas indépendants, par exemple pendant une crise, la règle de la racine du temps n'est qu'une approximation.
:::

:::python
```python
v0, v1, n = 172.32, 680.06, 10
taux = (v1 / v0) ** (1 / n) - 1
print(f"Taux annuel moyen : {taux * 100:.2f} %")
print(f"Volatilité annualisée : {1 * 252 ** 0.5:.2f} %")
```
```sortie
Taux annuel moyen : 14.72 %
Volatilité annualisée : 15.87 %
```
:::

:::point id=P8 type=nombre reponse="30" unite="%"
Exemple fictif. Un placement passe de $100$ euros à $169$ euros en $2$ ans. Quel est son taux annuel moyen, en % ?
:::

:::resume
- $a^n$ est le produit de $n$ facteurs égaux à $a$ ; pour $a \neq 0$, $a^0 = 1$ et $a^{-n} = \dfrac{1}{a^n}$.
- Même base : $a^m a^n = a^{m+n}$, $\dfrac{a^m}{a^n} = a^{m-n}$, $(a^m)^n = a^{mn}$. Même exposant : $(ab)^n = a^n b^n$. Aucune règle pour une somme.
- $-a^2 = -(a^2)$ ; $(-a)^n$ vaut $a^n$ si $n$ est pair et $-a^n$ si $n$ est impair.
- Pour $a \geq 0$, $\sqrt{a}$ est l'unique nombre positif ou nul de carré $a$ ; $\sqrt{ab} = \sqrt{a}\sqrt{b}$ et $\sqrt{a^2} = \lvert a \rvert$, mais $\sqrt{a+b} \neq \sqrt{a} + \sqrt{b}$ en général.
- $x^2 = a$ a deux solutions $-\sqrt{a}$ et $\sqrt{a}$ si $a > 0$, une seule si $a = 0$, aucune si $a < 0$.
- Pour $a \geq 0$, $a^{1/n}$ est l'unique nombre positif ou nul dont la puissance $n$-ième vaut $a$.
- Valeur acquise $C_n = C_0(1+t)^n$ ; valeur actuelle $C_0 = C_n(1+t)^{-n}$ ; taux annuel moyen $t = \left(\dfrac{V_n}{V_0}\right)^{1/n} - 1$.
:::

:::references
- [openstax-college-algebra] couvre : les exposants entiers, la notation scientifique, les racines carrées et n-ièmes et les exposants rationnels, en anglais ; à lire après ce chapitre, pas à sa place.
- [openstax-finance] couvre : la valeur temps de l'argent, c'est-à-dire la capitalisation et l'actualisation d'une somme unique, en anglais ; utile pour prolonger les sections *Capitaliser et actualiser* et *Taux annuel moyen et racine du temps*.
:::
