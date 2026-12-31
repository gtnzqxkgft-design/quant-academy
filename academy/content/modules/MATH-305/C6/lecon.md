## Entre midi et minuit {#S1}

:::presentation
Une fonction continue ne peut pas sauter par-dessus une valeur, parce que son point de départ est d'un seul morceau. Ce chapitre définit les ensembles connexes, en déduit le théorème des valeurs intermédiaires, compare « d'un seul morceau » et « relié par un chemin », puis se sert du nombre de morceaux pour prouver que deux formes sont différentes.
:::

:::objectifs
- Montrer qu'un ensemble est d'un seul morceau.
- Déduire le théorème des valeurs intermédiaires.
- Construire un chemin entre deux points.
- Distinguer deux formes avec un invariant.
:::

## Impossible à couper en deux {#S2}

:::definition id=def-connexe titre="Connexe"
Un espace métrique $E$ est **connexe** s'il n'est pas la réunion de deux ouverts non vides et sans point commun. De façon équivalente : les seules parties de $E$ à la fois ouvertes et fermées sont le vide et $E$. Une partie $A$ est connexe si, prise comme un espace à elle seule, elle l'est.
:::

:::propriete id=prop-segment titre="Le segment est connexe"
Tout segment $[a ; b]$ est connexe.
:::

:::demonstration de=prop-segment
Supposons $[a ; b]$ partagé en deux ouverts $U$ et $V$, non vides et sans point commun. On choisit $u$ dans $U$ et $v$ dans $V$, par exemple avec $u < v$. Soit $c$ la borne supérieure des points de $U$ situés dans $[u ; v]$.

$U$ est fermé, car son complémentaire $V$ est ouvert. Comme $c$ est limite de points de $U$, $c$ est dans $U$. En particulier $c < v$. Or $U$ est aussi ouvert : il contient des points un peu plus grands que $c$, et plus petits que $v$. Cela contredit la définition de $c$.
:::

:::propriete id=prop-intervalles titre="Les connexes de la droite"
Une partie non vide de $\mathbb{R}$ est connexe si et seulement si c'est un intervalle.
:::

:::demonstration de=prop-intervalles
**Un intervalle est connexe.** S'il se partageait en deux ouverts, on prendrait un point dans chacun. Le segment qui les joint est contenu dans l'intervalle, et il serait partagé lui aussi : impossible.

**Un connexe est un intervalle.** Si $A$ contient $x < y$, mais pas un point $z$ entre les deux, alors les points de $A$ plus petits que $z$ et ceux plus grands que $z$ forment deux ouverts non vides de $A$.
:::

:::point id=P1 type=nombre reponse="4"
On retire trois points de la droite. En combien de morceaux est-elle coupée ?
:::

## Passer par toutes les valeurs {#S3}

:::propriete id=prop-image titre="L'image d'un connexe"
Si $E$ est connexe et $f$ continue sur $E$, alors $f(E)$ est connexe.
:::

:::demonstration de=prop-image
Supposons $f(E)$ partagée en deux ouverts $U$ et $V$, non vides et sans point commun. Les départs de $U$ et les départs de $V$ sont ouverts, car $f$ est continue. Ils sont non vides, sans point commun, et leur réunion est $E$. C'est impossible, puisque $E$ est connexe.
:::

:::propriete id=prop-tvi titre="Théorème des valeurs intermédiaires"
Si $f$ est continue sur $[a ; b]$, elle prend toutes les valeurs comprises entre $f(a)$ et $f(b)$.
:::

:::demonstration de=prop-tvi
L'image de $[a ; b]$ est connexe, donc c'est un intervalle. Il contient $f(a)$ et $f(b)$ : il contient tout ce qui est entre les deux.
:::

:::exemple titre="Deux points opposés à la même température"
$T$ est la température le long de l'équateur, continue. Montrer que deux points opposés ont la même.

--- solution ---

On repère un point par son angle $t$, et l'on pose $g(t) = T(t) - T(t + \pi)$. Alors $g(t + \pi) = T(t + \pi) - T(t + 2\pi) = -g(t)$. Donc $g(0)$ et $g(\pi)$ sont de signes contraires, ou nuls. Il existe un $t$ avec $g(t) = 0$, c'est-à-dire $T(t) = T(t + \pi)$.
:::

:::point id=P2 type=nombre reponse="0.125"
On cherche un zéro dans un intervalle de longueur 1, en le coupant en deux à chaque étape. Quelle longueur reste-t-il après trois étapes ?
:::

## Aller d'un point à l'autre {#S4}

:::definition id=def-arcs titre="Connexe par arcs"
Un **chemin** de $x$ à $y$ dans $E$ est une fonction continue $c$ de $[0 ; 1]$ dans $E$, avec $c(0) = x$ et $c(1) = y$. $E$ est **connexe par arcs** si deux points quelconques sont reliés par un chemin.
:::

:::propriete id=prop-arcs titre="Un chemin suffit"
Un espace connexe par arcs est connexe.
:::

:::demonstration de=prop-arcs
Supposons $E$ partagé en deux ouverts $U$ et $V$, non vides et sans point commun. On prend $x$ dans $U$, $y$ dans $V$, et un chemin $c$ de $x$ à $y$. Les instants où $c$ est dans $U$ et ceux où il est dans $V$ sont deux ouverts de $[0 ; 1]$, non vides, sans point commun, qui le recouvrent. C'est impossible, car $[0 ; 1]$ est connexe.
:::

:::exemple titre="Le plan sans un point"
Montrer que le plan privé de l'origine est connexe.

--- solution ---

Soit $x$ et $y$ deux points non nuls. Si le segment de $x$ à $y$ évite l'origine, c'est un chemin. Sinon, on choisit un point $z$ hors de la droite qui passe par $x$ et $y$ : les segments de $x$ à $z$ et de $z$ à $y$ évitent l'origine. Mis bout à bout, ils forment un chemin.
:::

:::attention
L'inverse est faux. La courbe de $\sin\frac1x$ pour $x > 0$, avec le segment vertical de $(0 ; -1)$ à $(0 ; 1)$, est connexe, sans être connexe par arcs. Pour un ouvert du plan, en revanche, les deux notions coïncident.
:::

:::point id=P3 type=nombre reponse="2"
Combien de morceaux a l'ensemble des nombres $x$ tels que $x^2 > 9$ ?
:::

## Dire que deux formes diffèrent {#S5}

:::definition id=def-homeo titre="Homéomorphisme"
Un **homéomorphisme** entre $E$ et $F$ est une fonction continue de $E$ dans $F$, qui a un inverse, lui aussi continu. Deux espaces reliés par un homéomorphisme ont la même forme, au sens de la topologie. Un **invariant** est une quantité qu'aucun homéomorphisme ne change.
:::

Le nombre de morceaux est un invariant : une fonction continue envoie un morceau dans un morceau, et l'inverse aussi. Compact, connexe et connexe par arcs sont aussi des propriétés invariantes. La longueur, l'aire et le fait d'être borné n'en sont pas.

:::propriete id=prop-droite-plan titre="La droite et le plan"
Il n'existe pas d'homéomorphisme entre $\mathbb{R}$ et $\mathbb{R}^2$.
:::

:::demonstration de=prop-droite-plan
Supposons que $f$ en soit un, de la droite vers le plan. On retire le point 0 au départ, et $f(0)$ à l'arrivée : $f$ reste un homéomorphisme entre ce qui reste. Or la droite sans un point a deux morceaux, et le plan sans un point n'en a qu'un. C'est impossible.
:::

:::exemple titre="Un cercle n'est pas un segment"
Montrer qu'aucun homéomorphisme ne va du segment $[0 ; 1]$ au cercle.

--- solution ---

On retire 0,5 du segment : il reste deux morceaux. On retire n'importe quel point du cercle : il reste un seul arc. Le nombre de morceaux devrait être le même. Il ne l'est pas. On ne sait donc pas seulement que l'on n'a pas trouvé : on sait que c'est impossible.
:::

:::attention
Un invariant ne sert que dans un sens. Le cercle et le disque ont tous les deux un seul morceau, et ce ne sont pas les mêmes formes. Pour distinguer le plan de l'espace, il faut des invariants plus fins, qui comptent les boucles et les trous : c'est la topologie algébrique.
:::

:::point id=P4 type=nombre reponse="4"
Deux droites du plan se croisent. On garde seulement ces deux droites, et l'on retire leur point commun. Combien de morceaux reste-t-il ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Pourquoi la pente nulle entraîne-t-elle constante ? »"
On te dit : « $f$ est une fonction sur un espace connexe, et chaque point a une petite boule sur laquelle $f$ est constante. Montrez que $f$ est constante partout. »

--- solution ---

« Je fixe un point $a$, et je regarde l'ensemble $A$ des points où $f$ vaut $f(a)$. Il n'est pas vide, il contient $a$. Il est ouvert : si $x$ est dans $A$, $f$ vaut encore $f(a)$ sur une petite boule autour de $x$. Son complémentaire est ouvert pour la même raison : si $f(x)$ est différent de $f(a)$, il le reste sur une petite boule. Donc $A$ est ouvert, fermé et non vide dans un espace connexe : c'est l'espace tout entier. »
:::

## Récapitulatif {#S7}

:::resume
- Connexe : aucun partage en deux ouverts non vides.
- Sur la droite : les intervalles.
- L'image continue d'un connexe est connexe.
- Un chemin entre deux points suffit.
- Un invariant prouve que deux formes diffèrent.
:::

:::references
- [mit-18-901] couvre : les espaces connexes, séances 11 et 12.
- [mit-18-100b] couvre : le théorème des valeurs intermédiaires, séance 11.
:::
