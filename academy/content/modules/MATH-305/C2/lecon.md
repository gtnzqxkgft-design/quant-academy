## Un jardin sans clôture {#S1}

:::presentation
Un ensemble peut posséder son bord, n'en rien posséder, ou n'en avoir qu'un morceau. Ce chapitre met des mots précis sur ces trois cas. On définit les ouverts et les fermés à partir des boules du chapitre 1, on mesure la distance à un ensemble, puis on réécrit la continuité en une seule phrase, sans aucun epsilon.
:::

:::objectifs
- Décider si un ensemble est ouvert, fermé, les deux ou aucun.
- Trouver la limite qui manque à un ensemble.
- Calculer un intérieur, une adhérence, une distance à un ensemble.
- Reconnaître la continuité avec les ensembles de départ.
:::

## De la place tout autour {#S2}

:::definition id=def-ouvert titre="Ouvert"
Une partie $U$ d'un espace métrique $E$ est **ouverte** si, pour chaque point $x$ de $U$, il existe un rayon $s > 0$ tel que la boule ouverte de centre $x$ et de rayon $s$ soit contenue dans $U$. Le rayon peut dépendre du point.
:::

:::propriete id=prop-boule titre="Une boule ouverte est ouverte"
Dans tout espace métrique, une boule ouverte est un ensemble ouvert.
:::

:::demonstration de=prop-boule
Soit $x$ dans la boule de centre $a$ et de rayon $s$. On pose $t = s - d(a,x)$, qui est strictement positif. Si $d(x,y) < t$, alors $d(a,y) \le d(a,x) + d(x,y) < d(a,x) + t = s$. Donc la boule de centre $x$ et de rayon $t$ est contenue dans la grande.
:::

:::propriete id=prop-stable titre="Réunir et croiser"
Toute réunion d'ouverts est ouverte, même infinie. La partie commune d'un nombre **fini** d'ouverts est ouverte.
:::

:::demonstration de=prop-stable
**Réunion.** Un point de la réunion est dans l'un des ouverts. La boule qui tient dans celui-ci tient aussi dans la réunion.

**Partie commune.** Si $x$ est dans $U_1, \ldots, U_k$, il a dans chacun une boule, de rayons $s_1, \ldots, s_k$. Le plus petit de ces $k$ rayons est positif, et sa boule tient dans tous. Avec une infinité de rayons, il pourrait n'y avoir aucun plus petit rayon positif.
:::

:::point id=P1 type=nombre reponse="3"
Quel est le rayon de la plus grande boule ouverte de centre 7 contenue dans $]2 ; 10[$ ?
:::

## Personne ne s'échappe {#S3}

:::definition id=def-ferme titre="Fermé"
Une partie $F$ est **fermée** si toute suite de points de $F$ qui converge a sa limite dans $F$.
:::

:::propriete id=prop-complementaire titre="Le complémentaire"
$F$ est fermée si et seulement si son complémentaire est ouvert.
:::

:::demonstration de=prop-complementaire
**Si $F$ est fermée.** Soit $x$ hors de $F$. Supposons qu'aucune boule de centre $x$ n'évite $F$. Alors, pour chaque $n$, la boule de rayon $1/n$ contient un point $x_n$ de $F$. La suite $x_n$ tend vers $x$, donc $x$ est dans $F$ : contradiction. Une boule de centre $x$ évite donc $F$.

**Si le complémentaire est ouvert.** Soit $x_n$ une suite de $F$ qui tend vers $x$. Si $x$ était hors de $F$, une boule autour de $x$ éviterait $F$. Or $x_n$ y entre à partir d'un certain rang : contradiction.
:::

:::exemple titre="Ni l'un ni l'autre"
$[2 ; 5[$ est-il ouvert ? Est-il fermé ?

--- solution ---

Autour de 2, toute boule contient des nombres plus petits que 2 : il n'est pas ouvert. La suite $5 - 1/n$ reste dedans et tend vers 5, qui est dehors : il n'est pas fermé.
:::

:::attention
« Ouvert » et « fermé » ne sont pas des contraires. L'espace entier est les deux. $[2 ; 5[$ n'est aucun des deux. Et la réponse dépend de l'espace : $[0 ; 1[$ est ouvert dans $[0 ; 2]$.
:::

:::point id=P2 type=nombre reponse="2"
L'ensemble des nombres $2 + \frac{1}{n}$, pour $n \ge 1$, n'est pas fermé. Quel nombre lui manque-t-il ?
:::

## Tout contre l'ensemble {#S4}

:::definition id=def-adherence titre="Intérieur, adhérence, bord"
- L'**intérieur** de $A$ est l'ensemble des points qui ont une boule contenue dans $A$. C'est le plus grand ouvert contenu dans $A$.
- L'**adhérence** de $A$ est l'ensemble des limites de suites de points de $A$. C'est le plus petit fermé qui contient $A$.
- Le **bord** est ce qui reste de l'adhérence quand on retire l'intérieur.

$A$ est **dense** dans $E$ si son adhérence est $E$ tout entier.
:::

:::propriete id=prop-distance titre="La distance à un ensemble"
On note $d(x,A)$ la borne inférieure des $d(x,a)$, pour $a$ dans $A$ non vide. Alors $x$ est dans l'adhérence de $A$ si et seulement si $d(x,A) = 0$. De plus, $|d(x,A) - d(y,A)| \le d(x,y)$ : cette distance est continue.
:::

:::demonstration de=prop-distance
**Distance nulle.** Pour chaque $n$, il existe $a_n$ dans $A$ avec $d(x,a_n) < 1/n$. La suite $a_n$ tend vers $x$. Dans l'autre sens, si $a_n$ tend vers $x$, alors $d(x,A) \le d(x,a_n)$, qui tend vers 0.

**Continuité.** Pour tout $a$ de $A$ : $d(x,A) \le d(x,a) \le d(x,y) + d(y,a)$. On prend la borne inférieure sur $a$ : $d(x,A) \le d(x,y) + d(y,A)$. On échange $x$ et $y$ pour l'autre inégalité.
:::

:::exemple titre="Les fractions"
Quels sont l'intérieur et l'adhérence de l'ensemble $\mathbb{Q}$ des fractions, dans la droite ?

--- solution ---

Tout intervalle ouvert contient des nombres qui ne sont pas des fractions : l'intérieur est vide. Tout nombre est limite de fractions, par exemple ses écritures décimales coupées : l'adhérence est la droite. Le bord des fractions est donc la droite entière.
:::

:::point id=P3 type=nombre reponse="5"
Quelle est la distance de 9 à l'intervalle ouvert $]1 ; 4[$ ?
:::

## La continuité sans epsilon {#S5}

:::definition id=def-continue titre="Continuité par les ouverts"
Pour une fonction $f$ de $E$ dans $F$ et une partie $V$ de $F$, l'**image réciproque** $f^{-1}(V)$ est l'ensemble des $x$ de $E$ tels que $f(x)$ soit dans $V$ : tous les départs qui arrivent dans la cible $V$. On n'a pas besoin que $f$ ait un inverse.
:::

:::propriete id=prop-continue titre="Trois façons de dire la même chose"
Pour $f$ de $E$ dans $F$, ces trois phrases sont équivalentes :

1. Pour tout $x$ et tout $\varepsilon > 0$, il existe $\delta > 0$ tel que $d(x,y) < \delta$ entraîne $d(f(x),f(y)) < \varepsilon$.
2. Pour tout ouvert $V$ de $F$, $f^{-1}(V)$ est ouvert dans $E$.
3. Pour toute suite $x_n$ qui tend vers $x$, $f(x_n)$ tend vers $f(x)$.
:::

:::demonstration de=prop-continue
**1 donne 2.** Soit $x$ dans $f^{-1}(V)$. Comme $V$ est ouvert, il contient une boule de centre $f(x)$ et de rayon $\varepsilon$. Le $\delta$ correspondant donne une boule de centre $x$ dont tous les points arrivent dans $V$.

**2 donne 3.** Soit $V$ la boule de centre $f(x)$ et de rayon $\varepsilon$. $f^{-1}(V)$ est un ouvert qui contient $x$ : $x_n$ y entre à partir d'un certain rang, et alors $f(x_n)$ est dans $V$.

**3 donne 1.** Si 1 est faux en $x$, il existe $\varepsilon$ tel que, pour chaque $n$, un point $x_n$ vérifie $d(x,x_n) < 1/n$ et $d(f(x),f(x_n)) \ge \varepsilon$. Alors $x_n$ tend vers $x$, mais $f(x_n)$ ne tend pas vers $f(x)$ : 3 est faux.
:::

:::exemple titre="La composée, en deux lignes"
$f$ va de $E$ dans $F$, $g$ de $F$ dans $G$, toutes les deux continues. Montrer que $g(f(x))$ est continue.

--- solution ---

Soit $V$ un ouvert de $G$. Les départs dans $F$ qui arrivent dans $V$ forment un ouvert $W$, car $g$ est continue. Les départs dans $E$ qui arrivent dans $W$ forment un ouvert, car $f$ est continue. Ce sont exactement les départs de la composée.
:::

:::attention
Rien de tel pour les images. Avec $f(x) = x^2$, l'image de l'ouvert $]-1 ; 1[$ est $[0 ; 1[$, qui n'est pas ouvert. Avec $f(x) = 1/x$, l'image du fermé $[1 ; +\infty[$ est $]0 ; 1]$, qui n'est pas fermé.
:::

:::point id=P4 type=nombre reponse="2"
$f(x) = 3x + 2$. Quelle est la longueur de l'ensemble des $x$ tels que $f(x)$ soit dans $]5 ; 11[$ ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Les solutions forment-elles un fermé ? »"
On te dit : « $f$ est une fonction continue sur la droite. Montrez que l'ensemble des solutions de $f(x) = 0$ est fermé. »

--- solution ---

« Je prends une suite de solutions $x_n$ qui converge vers $x$. Comme $f$ est continue, $f(x_n)$ tend vers $f(x)$. Or $f(x_n) = 0$ pour tout $n$, donc $f(x) = 0$ : la limite est encore une solution. L'ensemble est fermé. Je peux aussi le dire en une ligne : c'est l'image réciproque du fermé réduit à 0. »
:::

## Récapitulatif {#S7}

:::resume
- Ouvert : une boule autour de chaque point.
- Fermé : il garde les limites de ses suites.
- Ces mots ne sont pas des contraires.
- Adhérence : les points à distance nulle.
- Continue : une cible ouverte a des départs ouverts.
:::

:::references
- [mit-18-100b] couvre : les ouverts et les fermés, séance 13.
- [mit-18-901] couvre : fermés et fonctions continues, séances 4 à 7.
:::
