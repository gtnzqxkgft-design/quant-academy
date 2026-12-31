## Le taxi et l'oiseau {#S1}

:::presentation
Un taxi et un oiseau ne mesurent pas le même trajet de la même façon, et tous les deux ont raison. Ce chapitre donne les trois règles qu'une distance doit respecter, puis s'en sert pour mesurer des écarts entre des points, des mots et des fonctions. On dessine des boules carrées, et l'on compare deux longueurs entre elles. On suppose connues les limites de suites et les vecteurs du plan.
:::

:::objectifs
- Vérifier les trois règles d'une distance.
- Calculer avec le taxi, l'oiseau et le roi.
- Dessiner une boule, et compter ses points.
- Comparer deux normes, et s'en servir pour une limite.
:::

## Trois règles, pas une de plus {#S2}

:::definition id=def-distance titre="Distance"
Une **distance** sur un ensemble $E$ associe à deux points $x$ et $y$ un nombre $d(x,y)$, avec :

1. **Nulle sur soi seulement** : $d(x,y) = 0$ exactement quand $x = y$.
2. **Symétrique** : $d(x,y) = d(y,x)$.
3. **Sans détour gagnant** : $d(x,z) \le d(x,y) + d(y,z)$.

La troisième règle s'appelle l'**inégalité triangulaire**. L'ensemble $E$ muni de $d$ est un **espace métrique**.
:::

:::propriete id=prop-positive titre="Deux conséquences"
Pour tous $x$, $y$ et $z$ : $d(x,y) \ge 0$, et $|d(x,z) - d(y,z)| \le d(x,y)$.
:::

:::demonstration de=prop-positive
**Positive.** On va de $x$ à $x$ en passant par $y$ : $0 = d(x,x) \le d(x,y) + d(y,x) = 2\,d(x,y)$.

**La deuxième inégalité.** Le détour par $y$ donne $d(x,z) \le d(x,y) + d(y,z)$, donc $d(x,z) - d(y,z) \le d(x,y)$. On échange les rôles de $x$ et $y$ : $d(y,z) - d(x,z) \le d(x,y)$. Un nombre et son opposé sont au plus $d(x,y)$ : sa valeur absolue aussi.
:::

:::exemple titre="Le carré de l'écart échoue"
$(x - y)^2$ est-il une distance entre deux nombres ?

--- solution ---

Il est nul seulement si $x = y$, et il est symétrique. Mais de 0 à 2, il vaut 4, alors que par 1 on trouve $1 + 1 = 2$. Le détour gagne : ce n'est pas une distance.
:::

:::point id=P1 type=nombre reponse="12" unite="km"
De A à B, il y a 7 km. De B à C, 5 km. Quelle est la plus grande distance possible entre A et C ?
:::

## Le taxi, l'oiseau et le roi {#S3}

:::definition id=def-trois titre="Trois distances du plan"
Entre $(a ; b)$ et $(c ; d)$, on note $u = |a - c|$ et $v = |b - d|$.

- **Le taxi** : $u + v$.
- **L'oiseau** : $\sqrt{u^2 + v^2}$. C'est la distance ordinaire, dite euclidienne.
- **Le roi** : $\max(u ; v)$.
:::

:::exemple titre="Une distance entre deux fonctions"
On mesure l'écart entre $f(x) = 5x + 2$ et $g(x) = x$ sur $[0 ; 1]$ par le plus grand écart. Combien vaut-il ?

--- solution ---

$f(x) - g(x) = 4x + 2$, qui grandit avec $x$. Le plus grand écart est en 1 : il vaut 6.
:::

Cette distance entre fonctions s'appelle la **distance de la convergence uniforme** : $d(f,g) = \sup |f(x) - g(x)|$. On peut aussi mesurer l'aire entre les deux courbes. Les deux choix ne répondent pas à la même question.

:::attention
Une moyenne cache un accident rare. Le plus grand écart ne voit que lui. Avant de choisir, demande-toi quelle erreur coûte le plus cher.
:::

:::point id=P2 type=nombre reponse="7" unite="rues"
Un taxi va de $(1 ; 2)$ à $(4 ; 6)$ dans une ville en damier. Combien de rues longe-t-il, au moins ?
:::

## Dessiner une boule {#S4}

:::definition id=def-boule titre="Boule"
La **boule ouverte** de centre $a$ et de rayon $s > 0$ est l'ensemble des points $x$ tels que $d(a,x) < s$. Pour la **boule fermée**, on prend $d(a,x) \le s$.
:::

Pour l'oiseau, c'est un disque. Pour le roi, un carré posé à plat. Pour le taxi, un carré posé sur la pointe. Avec la distance discrète, qui vaut 0 ou 1, une boule ouverte est soit un seul point, soit l'espace entier.

:::propriete id=prop-disjointes titre="Deux boules séparées"
Si $d(a,b) \ge 2s$, les boules ouvertes de rayon $s$ et de centres $a$ et $b$ n'ont aucun point commun.
:::

:::demonstration de=prop-disjointes
Supposons qu'un point $z$ soit dans les deux. Alors $d(a,z) < s$ et $d(z,b) < s$. L'inégalité triangulaire donne $d(a,b) \le d(a,z) + d(z,b) < 2s$, ce qui contredit l'hypothèse.
:::

Conséquence : dans un espace métrique, deux points différents ont toujours deux boules qui les séparent. Une suite ne peut donc pas avoir deux limites.

:::point id=P3 type=nombre reponse="16"
On dessine sur un plan la boule de rayon 2 pour le roi. Quelle est son aire ?
:::

## Comparer deux longueurs {#S5}

:::definition id=def-norme titre="Norme"
Sur un espace vectoriel, une **norme** associe à chaque vecteur un nombre $\lVert x\rVert$, avec : $\lVert x\rVert = 0$ exactement quand $x = 0$ ; $\lVert \lambda x\rVert = |\lambda|\,\lVert x\rVert$ ; et $\lVert x + y\rVert \le \lVert x\rVert + \lVert y\rVert$. Alors $\lVert x - y\rVert$ est une distance.
:::

:::definition id=def-equivalentes titre="Normes équivalentes"
Deux normes $N$ et $M$ sont **équivalentes** s'il existe deux nombres $c > 0$ et $C > 0$ tels que $c\,N(x) \le M(x) \le C\,N(x)$ pour tout $x$. Elles ont alors les mêmes suites convergentes, avec les mêmes limites.
:::

:::propriete id=prop-comparer titre="Le roi, l'oiseau et le taxi"
Pour un vecteur à $n$ coordonnées : $\lVert x\rVert_\infty \le \lVert x\rVert_2 \le \lVert x\rVert_1 \le n\,\lVert x\rVert_\infty$.
:::

:::demonstration de=prop-comparer
**Roi et oiseau.** Le carré de la plus grande coordonnée est l'un des termes de la somme des carrés, et les autres sont positifs.

**Oiseau et taxi.** $\lVert x\rVert_1^2 = (|x_1| + \ldots + |x_n|)^2$. En développant, on retrouve la somme des carrés, plus des produits positifs. Donc $\lVert x\rVert_1^2 \ge \lVert x\rVert_2^2$.

**Taxi et roi.** Chacun des $n$ termes de $\lVert x\rVert_1$ est au plus $\lVert x\rVert_\infty$.
:::

En dimension finie, toutes les normes sont équivalentes. On l'admet ici : la preuve utilise la compacité, qui arrive au chapitre 3.

:::exemple titre="En dimension infinie, c'est faux"
$f_k$ est une pointe de hauteur 1 et de base $2/k$, nulle ailleurs. Que valent ses deux longueurs ?

--- solution ---

Le plus grand écart à zéro vaut toujours 1. L'aire vaut $1/k$. S'il existait $C$ avec $1 \le C/k$ pour tout $k$, on aurait $k \le C$ pour tout $k$, ce qui est impossible. Les deux normes ne sont pas équivalentes.
:::

:::point id=P4 type=nombre reponse="10"
Dans le plan, la norme du roi d'un vecteur vaut 5. Quelle est la plus grande valeur possible de sa norme du taxi ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Une distance entre deux mots ? »"
On te dit : « Montrez que le nombre de lettres différentes, entre deux mots de même longueur, est une distance. »

--- solution ---

« Elle est nulle seulement si aucune lettre ne diffère, donc si les mots sont égaux. Elle est symétrique : on compte les mêmes places dans les deux sens. Pour le détour, je regarde une place où $x$ et $z$ diffèrent. Alors $y$ ne peut pas être égal aux deux à la fois : cette place est comptée au moins une fois dans $d(x,y)$ ou dans $d(y,z)$. En ajoutant sur toutes les places, j'obtiens l'inégalité. »
:::

## Récapitulatif {#S7}

:::resume
- Trois règles : nulle sur soi seul, symétrique, sans détour gagnant.
- Taxi : somme. Roi : maximum. Oiseau : racine des carrés.
- Une boule dépend de sa distance.
- Une norme suit les agrandissements.
- En dimension finie, les normes sont équivalentes.
:::

:::references
- [mit-18-100b] couvre : les espaces métriques, séances 11 et 12.
- [mit-18-901] couvre : les topologies venues d'une distance, séances 8 et 9.
:::
