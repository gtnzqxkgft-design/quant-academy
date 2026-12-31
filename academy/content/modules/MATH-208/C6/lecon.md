## Un disque rayé {#S1}

:::presentation
Un disque rayé joue encore, à la note près, tant que la rayure n'est pas trop longue. Avant de le graver, on a ajouté à la musique quelques nombres, calculés dans un **corps fini** : un monde qui n'a que quelques éléments, et où l'on sait pourtant diviser. Ce chapitre construit ces mondes, dit lesquels existent, puis répare avec le plus petit d'entre eux un message abîmé.
:::

:::objectifs
- Construire un corps à quatre, puis à huit éléments.
- Dire quelles tailles sont possibles, et pourquoi.
- Remplacer les multiplications par des additions d'exposants.
- Trouver et corriger une erreur dans un message.
:::

## Quatre, puis huit {#S2}

On note $\mathbb{F}_2$ le corps à deux éléments, 0 et 1, où $1 + 1 = 0$. Dans tout anneau construit à partir de lui, $a + a = 0$, donc $-a = a$.

:::definition id=def-quatre titre="Le corps à quatre éléments"
Sur $\mathbb{F}_2$, le polynôme $X^2 + X + 1$ vaut 1 en 0 et 1 en 1. Il est de degré 2 et n'a pas de racine, donc il est irréductible. Le quotient $\mathbb{F}_2[X]/(X^2 + X + 1)$ est un corps à quatre éléments : 0, 1, $X$ et $X + 1$, avec $X^2 = X + 1$.
:::

:::definition id=def-huit titre="Le corps à huit éléments"
Sur $\mathbb{F}_2$, $X^3 + X + 1$ ne s'annule ni en 0 ni en 1. S'il se factorisait, un facteur serait de degré 1, et il aurait une racine. Il est donc irréductible, et $\mathbb{F}_2[X]/(X^3 + X + 1)$ est un corps. Ses huit éléments sont les $aX^2 + bX + c$. On donne à chacun le nom $4a + 2b + c$, un nombre de 0 à 7.
:::

Dans ce « monde à huit », 2 est le nom de $X$, 4 celui de $X^2$, et la règle $X^3 = X + 1$ se lit : 8 devient 3. On ajoute sans retenue.

:::attention
Ces noms sont des étiquettes. Ici, $1 + 1 = 0$, et $2 \times 4 = 3$. Ce monde n'est pas l'horloge à 8 heures, où $2 \times 4 = 0$.
:::

:::exemple titre="Un produit"
Calculer $6 \times 3$ dans le monde à huit.

--- solution ---

$6 = X^2 + X$ et $3 = X + 1$. Le produit est $X^3 + X^2 + X^2 + X = X^3 + X$, puisque $X^2 + X^2 = 0$. Or $X^3 = X + 1$, donc il reste $X + 1 + X = 1$. Ainsi, $6 \times 3 = 1$ : 6 est l'inverse de 3.
:::

:::point id=P1 type=nombre reponse="16" unite="éléments"
On part de 0 et 1, et l'on oublie un polynôme irréductible de degré 4. Combien d'éléments a le corps obtenu ?
:::

## Les tailles permises {#S3}

:::propriete id=prop-taille titre="La taille d'un corps fini"
Soit $K$ un corps fini. Le plus petit nombre $p$ de fois 1 dont la somme est 0 est un nombre premier, et la taille de $K$ est une puissance de $p$.
:::

:::demonstration de=prop-taille
**$p$ est premier.** Comme $K$ est fini, deux sommes de 1 sont égales, et leur différence donne 0 : $p$ existe. Si $p = ab$, avec $a$ et $b$ plus petits que $p$, alors ($a$ fois 1) multiplié par ($b$ fois 1) vaut 0. Dans un corps, l'un des deux est nul, ce qui contredit le choix de $p$.

**La taille.** Les sommes de 1 forment une copie de $\mathbb{Z}/p\mathbb{Z}$, qui est un corps, notée $k$. On choisit dans $K$ une famille $e_1, \ldots, e_n$ la plus petite possible, telle que tout élément s'écrive $c_1 e_1 + \ldots + c_n e_n$, avec les $c_i$ dans $k$. Cette écriture est unique : sinon, une différence donnerait $d_1 e_1 + \ldots + d_n e_n = 0$, avec un $d_i$ non nul, on pourrait exprimer $e_i$ avec les autres, et la famille ne serait pas la plus petite. Il y a $p$ choix pour chaque $c_i$, donc $p^n$ éléments.
:::

Réciproquement, pour chaque puissance $q$ d'un nombre premier, il existe un corps à $q$ éléments, et deux corps de même taille sont isomorphes. Nous l'admettons. On le note $\mathbb{F}_q$.

:::point id=P2 type=nombre reponse="2" unite="fois"
Un corps a 32 éléments. Combien de fois faut-il ajouter 1 à lui-même pour obtenir 0 ?
:::

## Un nombre les fait tous {#S4}

:::propriete id=prop-cyclique titre="Le groupe des éléments non nuls"
Dans un corps à $q$ éléments, il existe $\alpha$ dont les puissances $1, \alpha, \alpha^2, \ldots, \alpha^{q-2}$ sont tous les éléments non nuls. En particulier, $\alpha^{q-1} = 1$.
:::

:::demonstration de=prop-cyclique
Les éléments non nuls forment un groupe commutatif à $q - 1$ éléments. Soit $\alpha$ un élément dont l'ordre $N$ est le plus grand possible.

**L'ordre de tout $x$ divise $N$.** Sinon, il existe un nombre premier $p$ qui figure dans l'ordre de $x$ avec un exposant $u$ plus grand que son exposant $v$ dans $N$. Une puissance de $x$ est d'ordre $p^u$, et $\alpha^{p^v}$ est d'ordre $\dfrac{N}{p^v}$, qui n'est pas divisible par $p$. Dans un groupe commutatif, le produit de deux éléments dont les ordres n'ont pas de diviseur commun a pour ordre le produit des ordres. On obtiendrait un élément d'ordre $p^{u-v}N$, plus grand que $N$.

**On compte.** Tous les éléments non nuls sont donc des racines de $X^N - 1$, qui en a au plus $N$ : $q - 1 \le N$. Et $N$ divise $q - 1$, d'après Lagrange. Donc $N = q - 1$.
:::

Dans le monde à huit, $\alpha = 2$ convient. Voici ses puissances, calculées par un programme : doubler, puis remplacer 8 par 3. Le symbole `^` est l'addition sans retenue, et $11 = 8 + 3$.

:::python
```python
x = 1
liste = []
for k in range(7):
    liste.append(x)
    x = 2 * x
    if x >= 8:
        x = x ^ 11
print(liste)
```
```sortie
[1, 2, 4, 3, 6, 7, 5]
```
:::

:::exemple titre="Multiplier avec la liste"
Calculer $6 \times 7$.

--- solution ---

$6 = \alpha^4$ et $7 = \alpha^5$. Le produit est $\alpha^9 = \alpha^2 = 4$, puisque $\alpha^7 = 1$.
:::

:::point id=P3 type=nombre reponse="3"
Dans un corps à 8 éléments, $\alpha^{10} = \alpha^k$, avec $k$ entre 0 et 6. Que vaut $k$ ?
:::

## Retrouver ce qui est perdu {#S5}

On envoie sept nombres du monde à huit, $c_0, c_1, \ldots, c_6$. Cinq portent le message. Les deux derniers sont choisis pour que deux sommes soient nulles :

$c_0 + c_1 + \ldots + c_6 = 0$ et $c_0 + \alpha c_1 + \alpha^2 c_2 + \ldots + \alpha^6 c_6 = 0$.

:::propriete id=prop-code titre="Corriger une erreur"
Si un seul des sept nombres a changé en chemin, on peut retrouver lequel, et sa valeur de départ.
:::

:::demonstration de=prop-code
Supposons que $c_i$ soit devenu $c_i + e$, avec $e \ne 0$. À l'arrivée, la première somme vaut $A = e$, et la seconde $B = \alpha^i e$. On calcule $\dfrac{B}{A} = \alpha^i$, ce qui est possible, car on est dans un corps et $A \ne 0$. Les nombres $1, \alpha, \ldots, \alpha^6$ sont tous différents, donc $\alpha^i$ donne $i$. On ajoute alors $A$ à la case $i$ : $c_i + e + e = c_i$.
:::

:::exemple titre="Une réparation"
On reçoit un message pour lequel $A = 3$ et $B = 7$. La case 2 contient 6. Répare.

--- solution ---

$3 = \alpha^3$ et $7 = \alpha^5$, donc $\dfrac{B}{A} = \alpha^2$ : c'est bien la case 2. On lui ajoute 3, sans retenue : $6 + 3 = 5$. La case contenait 5.
:::

C'est un petit code de Reed-Solomon. Avec $2t$ nombres de contrôle, ces codes corrigent $t$ erreurs dont on ignore la place, ou $2t$ trous dont on connaît la place. Le disque compact en croise deux, de tailles (32, 28) et (28, 24), sur un corps à 256 éléments, un par octet. Quand la rayure est trop longue, le lecteur n'a plus assez d'équations : il se contente alors d'imiter les sons voisins.

:::point id=P4 type=nombre reponse="3"
Avec ce code, on reçoit $A = \alpha^2$ et $B = \alpha^5$. Quel est le numéro de la case abîmée ?
:::

## Comme à l'oral {#S6}

:::exemple titre="La faute devenue théorème"
Montre que, dans un corps à $2^n$ éléments, $(a + b)^2 = a^2 + b^2$. Que peut-on en déduire pour la fonction $x \mapsto x^2$ ?

--- solution ---

$(a + b)^2 = a^2 + ab + ab + b^2$, et $ab + ab = 0$. La fonction respecte donc l'addition, et aussi la multiplication : $(ab)^2 = a^2b^2$. C'est un morphisme. Son noyau, pour l'addition, est formé des $x$ tels que $x^2 = 0$ : seul 0 convient. Elle ne confond donc jamais deux éléments, et comme le corps est fini, elle les atteint tous : dans un tel corps, tout nombre est un carré, d'une seule façon.
:::

## Récapitulatif {#S7}

:::resume
- Oublier un polynôme irréductible donne un corps.
- La taille d'un corps fini est $p^n$.
- Un seul $\alpha$ fabrique tous les éléments non nuls.
- Le tour fait $q - 1$ pas.
- Une erreur cachée : deux contrôles. Un trou : un seul.
- $\dfrac{B}{A}$ donne la place, $A$ la correction.
:::

:::references
- [mit-18-703] couvre : anneaux de polynômes et corps finis.
- [reed-solomon-wiki] couvre : l'histoire et le principe des codes.
- [circ-wiki] couvre : les deux codes du disque compact.
:::
