## Quatre clients, une règle {#S1}

:::presentation
La logique est une grammaire : elle dit quand une phrase est vraie, ce que veut dire son contraire, et quelles preuves sont complètes. Ce chapitre la fait fonctionner sur des tables et des grilles, puis démontre deux résultats célèbres. Si tu veux d'abord t'entraîner à rédiger, le module *Raisonner et rédiger* prend le même sujet plus lentement.
:::

:::objectifs
- Construire une table de vérité et nier « et », « ou », « si… alors ».
- Lire et nier une phrase avec « pour tout » et « il existe ».
- Refaire deux preuves par l'absurde.
- Choisir entre contraposée, absurde, cas et contre-exemple.
:::

## Vrai, faux, et rien d'autre {#S2}

:::definition id=def-tables titre="Les connecteurs"

| $A$ | $B$ | $A$ et $B$ | $A$ ou $B$ | si $A$, alors $B$ |
|---|---|---|---|---|
| V | V | V | V | V |
| V | F | F | V | F |
| F | V | F | V | V |
| F | F | F | F | V |

Avec $n$ propositions, la table a $2^n$ lignes.
:::

:::propriete id=prop-contraires titre="Nier une phrase"
- Le contraire de « $A$ et $B$ » est « non $A$, ou non $B$ ».
- Le contraire de « $A$ ou $B$ » est « non $A$, et non $B$ ».
- Le contraire de « si $A$, alors $B$ » est « $A$, et non $B$ ».
:::

:::demonstration de=prop-contraires
On compare les tables ligne par ligne. « $A$ ou $B$ » n'est fausse que sur la dernière ligne, où $A$ et $B$ sont fausses : c'est la seule ligne où « non $A$, et non $B$ » est vraie. Les deux autres cas se vérifient de la même façon.
:::

:::point id=P1 type=nombre reponse="32"
Combien de lignes compte la table de vérité de 5 propositions ?
:::

## Pour tout, il existe {#S3}

:::definition id=def-ordre titre="L'ordre des quantificateurs"
- « Pour tout $x$, il existe $y$… » : $y$ peut **changer** avec $x$.
- « Il existe $y$ tel que, pour tout $x$… » : le **même** $y$ sert à tous.

La seconde phrase entraîne la première. L'inverse est faux en général.
:::

:::propriete id=prop-negation titre="Nier des quantificateurs"
On lit de gauche à droite : « pour tout » devient « il existe », « il existe » devient « pour tout », et on nie la fin.
:::

:::exemple titre="Nier une phrase longue"
« Dans chaque ville, il existe une rue où toutes les maisons sont bleues. » Quel est le contraire ?

--- solution ---

« Il existe une ville où, dans toutes les rues, au moins une maison n'est pas bleue. »
:::

La définition d'une limite suit ce modèle : pour **tout** écart, il **existe** un rang, après lequel **tous** les termes sont proches. Le rang dépend de l'écart.

:::point id=P2 type=nombre reponse="7"
Une grille a 7 lignes et 3 colonnes. Combien de ronds pleins faut-il au minimum pour que « chaque ligne contient un rond plein » soit vraie ?
:::

## Supposer le contraire {#S4}

:::propriete id=prop-premiers titre="Euclide"
Il existe une infinité de nombres premiers.
:::

:::demonstration de=prop-premiers
Supposons qu'il n'y en ait qu'un nombre fini : $p_1, \dots, p_n$. Posons $N = p_1 \times \dots \times p_n + 1$. Le reste de $N$ dans la division par chaque $p_i$ est 1 : aucun $p_i$ ne divise $N$. Or $N \geq 2$ a au moins un diviseur premier. Ce diviseur n'est pas dans la liste : contradiction.
:::

:::propriete id=prop-racine titre="Un irrationnel"
$\sqrt{2}$ n'est pas une fraction de deux entiers.
:::

:::demonstration de=prop-racine
Supposons $\sqrt{2} = \frac{a}{b}$, avec une fraction simplifiée au maximum. Alors $a^2 = 2 b^2$ est pair, donc $a$ est pair : $a = 2k$. On obtient $4 k^2 = 2 b^2$, donc $b^2 = 2 k^2$ est pair, et $b$ aussi. La fraction pouvait encore se simplifier par 2 : contradiction.
:::

:::attention
Dans la preuve d'Euclide, $N$ n'est pas toujours premier. Par exemple, $2 \times 3 \times 5 \times 7 \times 11 \times 13 + 1 = 59 \times 509$.
:::

:::point id=P3 type=nombre reponse="67"
On prétend que 2, 3 et 11 sont les seuls nombres premiers. Quel nombre construis-tu pour contredire cette phrase ?
:::

## Choisir sa méthode {#S5}

:::definition id=met-choix titre="La forme de la phrase guide la preuve"
- « Il existe » : montrer un exemple.
- « Pour tout » est faux : montrer un contre-exemple.
- « Si $A$, alors $B$ » : partir de $A$, ou partir de « non $B$ » si c'est plus simple.
- « Il n'existe pas » : supposer que cela existe, et chercher une impossibilité.
- Un nombre fini de situations : traiter **tous** les cas.
:::

:::exemple titre="Un carré divisé par 3"
Montre que le reste de $n^2$ dans la division par 3 est 0 ou 1.

--- solution ---

Trois cas. Si $n = 3k$, alors $n^2 = 9k^2$ : reste 0. Si $n = 3k + 1$, alors $n^2 = 9k^2 + 6k + 1$ : reste 1. Si $n = 3k + 2$, alors $n^2 = 9k^2 + 12k + 4$ : reste 1.
:::

:::point id=P4 type=nombre reponse="6"
Tu prouves une phrase en étudiant le reste de $n$ dans la division par 6. Combien de cas dois-tu traiter ?
:::

## Comme en examen {#S6}

:::exemple titre="Une existence sans exemple"
Montre qu'il existe deux irrationnels $x$ et $y$ tels que $x^y$ soit une fraction.

--- solution ---

Posons $x = \sqrt{2}^{\sqrt{2}}$. Si $x$ est une fraction, les deux nombres $\sqrt{2}$ et $\sqrt{2}$ conviennent. Sinon, $x$ est irrationnel et $x^{\sqrt{2}} = \sqrt{2}^{\,2} = 2$ : les nombres $x$ et $\sqrt{2}$ conviennent. Dans les deux cas, l'exemple existe.
:::

## Récapitulatif {#S7}

:::resume
- « Si $A$, alors $B$ » n'est fausse que si $A$ est vraie et $B$ fausse.
- Nier : « et » devient « ou », « pour tout » devient « il existe ».
- L'ordre des quantificateurs change le sens.
- L'absurde : supposer le contraire, trouver l'impossible.
- Des exemples ne prouvent pas un « pour tout ».
:::

:::references
- [mit-6-042j] couvre : la logique, les quantificateurs et les méthodes de preuve ; en anglais.
- [lehman-mcs] couvre : les premiers chapitres sur les preuves et la logique, avec des exercices ; en anglais.
:::
