## Deux chiffres inversés {#S1}

:::presentation
L'arithmétique étudie les entiers : ce qui les divise, et ce qui reste. C'est l'un des plus vieux sujets des mathématiques, et l'un des plus utiles aujourd'hui : il vérifie tes numéros de carte et protège tes messages.
:::

:::objectifs
- Diviser avec un reste, même sous zéro.
- Trouver un PGCD avec l'algorithme d'Euclide, puis remonter.
- Calculer avec des restes, y compris sur des puissances géantes.
- Résoudre une congruence simple.
:::

## Ce qui reste {#S2}

:::definition id=def-division titre="Division euclidienne"
Pour un entier $a$ et un entier $b > 0$, il existe un seul couple d'entiers $(q, r)$ tel que $a = qb + r$ et $0 \leq r < b$. On dit que $b$ **divise** $a$ quand $r = 0$.
:::

:::point id=P1 type=nombre reponse="3"
Quel est le reste de $23$ dans la division par $5$ ?
:::

## La machine d'Euclide {#S3}

:::propriete id=prop-euclide titre="Algorithme d'Euclide"
Si $a = qb + r$, alors $a$ et $b$ ont les mêmes diviseurs communs que $b$ et $r$. On remplace donc $(a, b)$ par $(b, r)$, jusqu'à un reste nul. Le dernier reste non nul est le PGCD.
:::

:::demonstration de=prop-euclide
Soit $d$ un diviseur de $b$ et de $r$ : il divise $qb + r = a$. À l'inverse, si $d$ divise $a$ et $b$, il divise $a - qb = r$. Les deux listes de diviseurs communs sont donc égales. Et les restes diminuent strictement en restant positifs : la machine s'arrête.
:::

:::point id=P2 type=nombre reponse="6"
Quel est le PGCD de $12$ et $18$ ?
:::

## Les atomes {#S4}

:::definition id=def-premier titre="Nombre premier"
Un entier plus grand que $1$, dont les seuls diviseurs positifs sont $1$ et lui-même. Tout entier plus grand que $1$ s'écrit d'une seule façon comme produit de nombres premiers, à l'ordre près (admis).
:::

:::propriete id=prop-racine titre="Où s'arrêter"
Si $n$ n'est pas premier, il a un diviseur premier qui ne dépasse pas $\sqrt{n}$.
:::

:::demonstration de=prop-racine
$n = ab$ avec $1 < a \leq b$. Alors $a^2 \leq ab = n$, donc $a \leq \sqrt{n}$. Un diviseur premier de $a$ convient.
:::

:::propriete id=prop-infini titre="Il existe une infinité de nombres premiers"
Aucune liste finie ne les contient tous.
:::

:::demonstration de=prop-infini
Supposons la liste complète : $p_1, \ldots, p_k$. Posons $N = p_1 \times \cdots \times p_k + 1$. $N$ est plus grand que $1$ : il a un diviseur premier $p$. Mais $N$ laisse $1$ quand on le divise par n'importe quel $p_i$. Donc $p$ n'est pas dans la liste, ce qui contredit l'hypothèse.
:::

:::point id=P3 type=nombre reponse="7"
Quel est le plus petit nombre premier qui divise $91$ ?
:::

## Deux cruches {#S5}

:::propriete id=prop-bezout titre="Identité de Bézout"
Si $d$ est le PGCD de $a$ et $b$, il existe deux entiers $u$ et $v$ tels que $au + bv = d$. Les nombres de la forme $au + bv$ sont exactement les multiples de $d$.
:::

:::demonstration de=prop-bezout
Chaque reste d'Euclide est une combinaison des deux nombres précédents : $r = a - qb$. De proche en proche, le dernier reste non nul, $d$, est une combinaison de $a$ et $b$. En multipliant par $k$, on obtient tous les multiples de $d$. Et comme $d$ divise $a$ et $b$, il divise toujours $au + bv$.
:::

:::point id=P4 type=nombre reponse="-3"
$5u + 3v = 1$, et $u = 2$. Que vaut $v$ ?
:::

## Le cercle des restes {#S6}

:::definition id=def-congru titre="Congruence"
$a \equiv b$ modulo $n$ signifie que $a$ et $b$ ont le même reste dans la division par $n$. C'est la même chose que : $n$ divise $a - b$.
:::

:::propriete id=prop-congru titre="Calculer avec des restes"
Si $a \equiv a'$ et $b \equiv b'$ modulo $n$, alors $a + b \equiv a' + b'$ et $ab \equiv a'b'$ modulo $n$.
:::

:::demonstration de=prop-congru
$a = a' + kn$ et $b = b' + mn$. Alors $a + b = a' + b' + (k + m)n$. Et $ab = a'b' + (a'm + b'k + kmn)n$. Dans les deux cas, la différence est un multiple de $n$.
:::

:::attention
On ajoute, on soustrait, on multiplie. On ne **simplifie** par $c$ que si $c$ et $n$ n'ont aucun diviseur commun, à part $1$.
:::

:::point id=P5 type=nombre reponse="3"
Sur une horloge de $12$ heures, il est $10$ h. Quelle heure marquera-t-elle dans $5$ heures ?
:::

## Des puissances géantes {#S7}

:::methode titre="Trouver le reste d'une puissance"
1. Écris les restes de $a$, $a^2$, $a^3$… en multipliant le reste précédent par $a$.
2. Dès que $1$ apparaît, le tour est complet. Note sa longueur $c$.
3. Divise l'exposant par $c$, et garde le reste.
4. Lis la réponse dans la liste.
:::

:::attention
Le $1$ n'apparaît que si $a$ et $n$ n'ont aucun diviseur commun, à part $1$. Sinon, les restes finissent aussi par tourner, mais sans passer par $1$.
:::

:::point id=P6 type=nombre reponse="2"
Par quel chiffre se termine $2^5$ ?
:::

## Diviser autrement {#S8}

:::definition id=def-inverse titre="Inverse modulo n"
Un entier $x$ est un inverse de $a$ modulo $n$ quand $ax \equiv 1$ modulo $n$.
:::

:::propriete id=prop-inverse titre="Quand existe-t-il ?"
$a$ a un inverse modulo $n$ exactement quand le PGCD de $a$ et $n$ vaut $1$. Dans ce cas, $ax \equiv b$ a une seule solution modulo $n$.
:::

:::demonstration de=prop-inverse
Si le PGCD vaut $1$, Bézout donne $au + nv = 1$ : $u$ est un inverse de $a$. À l'inverse, si $ax = 1 + kn$, tout diviseur commun de $a$ et $n$ divise $1$. Enfin, en multipliant $ax \equiv b$ par l'inverse $u$, on obtient $x \equiv ub$, et cette valeur convient.
:::

:::point id=P7 type=nombre reponse="3"
Quel entier entre $1$ et $4$, multiplié par $2$, laisse $1$ dans la division par $5$ ?
:::

## Comme en examen {#S9}

:::exemple titre="Un problème complet"
Trouve tous les entiers $x$ tels que $23x \equiv 4$ modulo $60$.

--- solution ---

1. Euclide : $60 = 2 \times 23 + 14$, $23 = 14 + 9$, $14 = 9 + 5$, $9 = 5 + 4$, $5 = 4 + 1$. Le PGCD vaut $1$ : il y a une seule solution modulo $60$.
2. On remonte : $1 = 5 - 4 = 2 \times 5 - 9 = 2 \times 14 - 3 \times 9$.
3. Puis $1 = 5 \times 14 - 3 \times 23 = 5 \times 60 - 13 \times 23$.
4. L'inverse de $23$ est donc $-13$, c'est-à-dire $47$.
5. $x \equiv 47 \times 4 = 188 \equiv 8$ modulo $60$.
6. Vérification : $23 \times 8 = 184 = 3 \times 60 + 4$.
:::

**Ton tour.** Cherche la clé de contrôle de ton propre relevé d'identité bancaire : elle vient elle aussi d'un reste par $97$. Fais le calcul pour toi, sans envoyer ce numéro à personne.

## Récapitulatif {#S10}

:::resume
- $a = qb + r$, avec $0 \leq r < b$.
- Euclide : garde le petit, et le reste.
- Premier : essaie jusqu'à la racine.
- Bézout : $au + bv$ donne les multiples du PGCD.
- On réduit avant de multiplier.
- Un inverse existe si le PGCD vaut $1$.
:::

:::references
- [mit-6-042j] couvre : divisibilité, Euclide, Bézout, congruences et chiffrement ; en anglais.
- [lehman-mcs] couvre : le chapitre de théorie des nombres, avec des exercices ; en anglais.
:::
