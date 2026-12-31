## Peser une poussière {#S1}

:::presentation
Pour intégrer en rangeant par valeur, il faut mesurer des ensembles étranges. Ce chapitre dit quels ensembles on a le droit de mesurer, avec quelles règles, lesquels ont une longueur nulle, et pourquoi certains n'ont pas de longueur du tout.
:::

:::objectifs
- Reconnaître une tribu et compter ses ensembles à partir des morceaux.
- Calculer la mesure d'une réunion, d'un contraire, d'une différence.
- Démontrer qu'un ensemble que l'on peut mettre en liste a une longueur nulle.
- Expliquer pourquoi l'on ne peut pas mesurer toutes les parties de la droite.
:::

## Les questions permises {#S2}

:::definition id=def-tribu titre="Tribu"
Une **tribu** sur un ensemble $E$ est une famille de parties de $E$ qui contient $E$, qui contient le contraire de chacun de ses membres, et qui contient la réunion de toute **suite** de ses membres. Ses membres sont dits **mesurables**.
:::

:::propriete id=prop-atomes titre="Compter une tribu finie"
Si les morceaux que l'on sait distinguer sont au nombre de $k$, la tribu contient $2^k$ ensembles : toutes les réunions de ces morceaux.
:::

:::exemple titre="Un dé, deux questions"
On sait dire si le dé montre 1 ou 2, et s'il montre 2 ou 3. Combien d'ensembles dans la tribu ?

--- solution ---

On distingue {1}, {2}, {3} et {4, 5, 6} : quatre morceaux. La tribu contient $2^4 = 16$ ensembles. L'ensemble {4} n'en fait pas partie.
:::

:::attention
Une tribu décrit une **information**. Un capteur plus précis donne une tribu plus grande. En probabilités, la suite des tribus du lundi, du mardi, du mercredi décrit ce que l'on apprend au fil du temps.
:::

:::point id=P1 type=nombre reponse="8"
On sait distinguer trois morceaux, et pas plus. Combien d'ensembles contient la tribu ?
:::

## Additionner sans se tromper {#S3}

:::definition id=def-mesure titre="Mesure"
Une **mesure** associe à chaque ensemble de la tribu un nombre positif, ou l'infini. L'ensemble vide mesure 0. Si des ensembles $A_1, A_2, A_3, \dots$ sont deux à deux séparés, la mesure de leur réunion est la **somme** de leurs mesures. Si l'ensemble entier mesure 1, on parle de **probabilité**.
:::

:::propriete id=prop-reunion titre="Mesure d'une réunion"
Quand les mesures sont finies, $m(A \cup B) = m(A) + m(B) - m(A \cap B)$. Dans tous les cas, la mesure d'une réunion est **au plus** la somme des mesures.
:::

:::demonstration de=prop-reunion
On coupe la réunion en trois morceaux séparés : ce qui est dans $A$ seulement, dans $B$ seulement, et dans les deux. La somme $m(A) + m(B)$ compte le troisième morceau deux fois. On le retire une fois. Pour une suite d'ensembles, on ne garde de chacun que la partie nouvelle : ces parties sont séparées, et chacune mesure au plus autant que l'ensemble dont elle vient.
:::

:::python
```python
def longueur(I):
    total = 0
    fin = min(a for a, b in I)
    for a, b in sorted(I):
        if b > fin:
            total += b - max(a, fin)
            fin = b
    return total

print(longueur([(0, 2), (1, 4)]))
print(longueur([(2, 6), (0, 3), (7, 8)]))
```
```sortie
4
7
```
:::

:::point id=P2 type=nombre reponse="7"
$A$ mesure 5, $B$ mesure 4, leur partie commune mesure 2. Combien mesure leur réunion ?
:::

## La longueur nulle {#S4}

:::propriete id=prop-denombrable titre="Une liste ne pèse rien"
Tout ensemble que l'on peut mettre en liste, $x_1, x_2, x_3, \dots$, a une longueur nulle. C'est le cas de l'ensemble des nombres rationnels.
:::

:::demonstration de=prop-denombrable
Soit $\varepsilon$ un nombre positif, aussi petit que l'on veut. On recouvre $x_1$ par un intervalle de longueur $\frac{\varepsilon}{2}$, $x_2$ par un intervalle de longueur $\frac{\varepsilon}{4}$, $x_n$ par un intervalle de longueur $\frac{\varepsilon}{2^n}$. La réunion contient tout l'ensemble. Sa longueur est au plus $\frac{\varepsilon}{2} + \frac{\varepsilon}{4} + \frac{\varepsilon}{8} + \dots = \varepsilon$. La longueur cherchée est donc plus petite que tout nombre positif : elle est nulle.
:::

:::exemple titre="L'ensemble de Cantor"
On coupe $[0 ; 1]$ en trois et l'on retire le tiers du milieu. On recommence sur chaque morceau, sans fin. Quelle est la longueur de ce qui reste ?

--- solution ---

Après $n$ étapes, il reste $2^n$ morceaux de longueur $\frac{1}{3^n}$, soit $\left(\frac{2}{3}\right)^n$, qui tend vers 0. L'ensemble a une longueur nulle. On peut démontrer qu'il a pourtant autant de points que le segment entier : longueur nulle ne veut pas dire « que l'on peut mettre en liste ».
:::

:::definition id=def-presque titre="Presque partout"
Une propriété est vraie **presque partout** si l'ensemble des points où elle est fausse a une mesure nulle.
:::

:::point id=P3 type=nombre reponse="0.2"
Le premier intervalle a une longueur de 0,1, et chaque intervalle est deux fois plus court que le précédent. Quelle est la longueur totale, sans fin ?
:::

## Un ensemble sans longueur {#S5}

:::definition id=def-boreliens titre="Boréliens"
La tribu des **boréliens** est la plus petite tribu qui contient tous les intervalles. Il existe une mesure sur cette tribu, et une seule, qui donne à chaque intervalle sa longueur. Nous admettons ce résultat. C'est la **mesure de Lebesgue**.
:::

:::propriete id=prop-vitali titre="L'ensemble de Vitali"
Il existe une partie de $[0 ; 1]$ à laquelle on ne peut attribuer aucune longueur, si l'on veut que les morceaux séparés s'additionnent et que déplacer un ensemble ne change pas sa longueur.
:::

:::demonstration de=prop-vitali
On range ensemble les nombres de $[0 ; 1]$ dont la différence est une fraction. Dans chaque groupe, on choisit **un** nombre. Ces nombres forment l'ensemble $V$. On décale $V$ de toutes les fractions comprises entre $-1$ et 1. Ces copies sont séparées, car $V$ n'a qu'un nombre par groupe. Ensemble, elles recouvrent $[0 ; 1]$ et restent dans $[-1 ; 2]$. Si $V$ avait une longueur $m$, le total, entre 1 et 3, serait une somme infinie de $m$. Or cette somme vaut 0 si $m = 0$, et l'infini si $m > 0$. Contradiction.
:::

:::attention
Choisir un nombre dans chaque groupe demande une infinité de choix, sans règle pour les faire. C'est l'**axiome du choix**. Aucun calcul ordinaire ne produit un tel ensemble.
:::

:::point id=P4 type=nombre reponse="0.003"
1 000 copies séparées d'un même ensemble tiennent dans une longueur de 3. Quelle est, au plus, la longueur d'une copie ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Combien pèsent les irrationnels ? »"
On te demande : « Quelle est la longueur de l'ensemble des nombres irrationnels de $[0 ; 1]$ ? »

--- solution ---

« Un. Les rationnels se mettent en liste, donc ils ont une longueur nulle : on recouvre le premier par un intervalle de longueur $\frac{\varepsilon}{2}$, le suivant par $\frac{\varepsilon}{4}$, et ainsi de suite. Les irrationnels sont le contraire. Leur longueur est $1 - 0 = 1$. Si l'on tire un nombre au hasard dans $[0 ; 1]$, il est donc presque sûrement irrationnel. »
:::

## Récapitulatif {#S7}

:::resume
- Tribu : contraires, réunions en liste.
- $k$ morceaux donnent $2^k$ ensembles.
- Des morceaux séparés s'additionnent.
- Une liste a une longueur nulle.
- L'ensemble de Vitali n'a pas de longueur.
:::

:::references
- [mit-18-125] couvre : tribus, mesure de Lebesgue, ensembles de Cantor et non mesurable, séances 1 et 6 à 9.
- [vitali-1905] couvre : l'ensemble qui n'a pas de longueur.
:::
