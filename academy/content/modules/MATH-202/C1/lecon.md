## Deux entrées, un nombre {#S1}

:::presentation
Une équipe de secours doit choisir un tracé sur une carte. La carte est plate, la montagne ne l'est pas. Ce chapitre t'apprend à lire un relief à plat : où c'est haut, où c'est raide, où c'est interdit. La même lecture servira pour un prix qui dépend de deux entrées.
:::

:::objectifs
- Calculer une fonction de deux variables, et en faire une coupe.
- Trouver un domaine et le dessiner.
- Tracer une ligne de niveau et reconnaître une fonction à ses lignes.
- Lire une pente sur une carte.
- Distinguer un sommet, un creux et un col.
- Prouver, avec deux chemins, qu'une limite n'existe pas.
:::

:::definition id=def-fonction titre="Fonction de deux variables"
Une **fonction de deux variables** associe à chaque couple $(x \,; y)$ de son domaine un seul nombre, noté $f(x \,; y)$. Son **graphe** est l'ensemble des points $(x \,; y \,; f(x \,; y))$ : un relief au-dessus de la feuille.
:::

Beaucoup de livres écrivent $f(x, y)$. Le point-virgule évite la confusion avec la virgule des décimales.

On appelle **coupe** la fonction d'une variable obtenue en bloquant l'autre entrée. Pour $f(x \,; y) = -x^2 + xy + 5$, bloquer $y = 6$ donne $-x^2 + 6x + 5$.

:::definition id=def-domaine titre="Domaine"
Le **domaine** de $f$ est l'ensemble des points $(x \,; y)$ où la formule se calcule : pas de division par zéro, pas de racine d'un nombre négatif, pas de logarithme d'un nombre négatif ou nul.
:::

:::exemple titre="Trois domaines"
Trouver les domaines de $\sqrt{9 - x^2 - y^2}$, $\dfrac{1}{x - y}$ et $\ln(x + y)$.

--- solution ---

1. $x^2 + y^2 \leq 9$ : le disque de centre $(0 \,; 0)$ et de rayon $3$, bord compris.
2. $x \neq y$ : toute la feuille, sauf la droite $y = x$.
3. $x + y > 0$ : tout ce qui est au-dessus de la droite $y = -x$, bord exclu.
:::

Avec plus de deux variables, le graphe ne se dessine plus. L'astuce reste : on bloque toutes les entrées sauf une. Pour $V = 2x + 3y + 4z$, bloquer $y = 10$ et $z = 5$ donne $2x + 50$.

:::point id=P1 type=nombre reponse="9"
$f(x \,; y) = xy - 2x$. Combien vaut $f(3 \,; 5)$ ?
:::

## Le relief à plat {#S2}

:::definition id=def-ligne titre="Ligne de niveau"
La **ligne de niveau** $k$ de $f$ est l'ensemble des points $(x \,; y)$ du domaine où $f(x \,; y) = k$. On dit aussi « courbe de niveau ».
:::

Elle se trouve **sur la carte**, pas sur la montagne. Avec trois variables, l'équation $f(x \,; y \,; z) = k$ donne une surface : pour $x^2 + y^2 + z^2$, des sphères.

:::propriete id=prop-croisement titre="Deux niveaux ne se croisent pas"
Deux lignes de niveaux **différents** n'ont aucun point commun.
:::

:::demonstration de=prop-croisement
Un point commun $P$ aurait à la fois $f(P) = k$ et $f(P) = c$, avec $k \neq c$. Une fonction ne donne qu'un nombre par point.
:::

Deux morceaux d'un **même** niveau peuvent se croiser : la ligne $0$ de $xy$ est formée des deux axes.

:::exemple titre="Quelques familles de lignes"
Décrire les lignes de niveau de $x^2 + y^2$, de $2x + y$ et de $y - x^2$.

--- solution ---

1. $x^2 + y^2 = k$ : des cercles de rayon $\sqrt{k}$, de plus en plus serrés.
2. $2x + y = k$ : des droites parallèles, également espacées.
3. $y = x^2 + k$ : la même parabole, décalée vers le haut.
:::

:::finance sans_donnees="exemple fictif, pour montrer le geste"
Un titre qui verse $100$ € dans $T$ années vaut $100\,e^{-rT}$ au taux continu $r$. Ses lignes de niveau sont $rT = $ constante. Cinq ans à $4$ % et dix ans à $2$ % donnent le même prix, $81{,}87$ €.
:::

En Python, la fonction `contour` de la bibliothèque `matplotlib` trace ces lignes.

:::point id=P2 type=nombre reponse="12"
$f(x \,; y) = x^2y$. Une ligne de niveau passe par $(2 \,; 3)$. Quel est son $y$ en $x = 1$ ?
:::

## Lire la pente sans calcul {#S3}

:::definition id=def-pente titre="Pente entre deux lignes"
La **pente moyenne** entre deux lignes de niveau voisines est l'écart d'altitude, divisé par la distance mesurée sur la carte. On l'écrit souvent en %.
:::

On suppose le terrain régulier entre deux lignes voisines : la carte ne dit rien de plus fin.

:::exemple titre="Le tracé B"
Lignes tous les $20$ m. Distances entre deux lignes : $130$, $120$, $100$, $110$, $120$, $120$, $120$, $110$ m. Le véhicule refuse plus de $30$ %.

--- solution ---

1. Moyenne : $\frac{160}{930} \approx 17{,}2$ %.
2. Pire tronçon : $\frac{20}{100} = 20$ %.
3. Le véhicule passe.
:::

:::attention
Une moyenne ne bloque pas un véhicule, le pire tronçon si. Et haut ne veut pas dire raide : l'altitude se lit **sur** une ligne, la pente **entre** deux lignes.
:::

Quand on longe une ligne de niveau, l'altitude ne change pas : la pente est nulle dans cette direction, même au milieu d'une paroi.

:::point id=P3 type=nombre reponse="12.5" unite="%"
Lignes tous les $20$ m, écartées de $160$ m sur la carte. Quelle est la pente ?
:::

## Sommets, creux, cols, et une déchirure {#S4}

:::definition id=def-remarquables titre="Sommet, creux, col"
Un point est un **sommet** si $f$ y est plus grande que partout autour, un **creux** si elle y est plus petite. C'est un **col** si le terrain y est plat, et si l'on monte dans certaines directions et descend dans d'autres.
:::

Autour d'un sommet ou d'un creux, les lignes font des boucles : seuls les nombres disent lequel. À un col, deux morceaux du même niveau se croisent.

:::exemple titre="Un creux, variable par variable"
Trouver le point le plus bas de $x^2 - 6x + y^2 + 4y + 20$.

--- solution ---

1. $x^2 - 6x = (x - 3)^2 - 9$ et $y^2 + 4y = (y + 2)^2 - 4$.
2. $f = (x - 3)^2 + (y + 2)^2 + 7$.
3. Le point est $(3 \,; -2)$, à la hauteur $7$.
:::

:::definition id=def-limite titre="Limite et continuité"
$f$ a pour **limite** $\ell$ en $A$ si $f(x \,; y)$ est aussi proche de $\ell$ qu'on veut dès que $(x \,; y)$ est assez proche de $A$, sans être $A$. $f$ est **continue** en $A$ si cette limite existe et vaut $f(A)$.
:::

:::propriete id=prop-chemins titre="Deux chemins suffisent pour dire non"
Si $f$ tend vers deux valeurs différentes le long de deux chemins qui mènent à $A$, elle n'a pas de limite en $A$.
:::

:::demonstration de=prop-chemins
Une limite $\ell$ serait la même le long de tout chemin. Elle devrait être égale aux deux valeurs à la fois.
:::

:::exemple titre="Une déchirure"
$g(x \,; y) = \dfrac{xy}{x^2 + y^2}$ a-t-elle une limite en $(0 \,; 0)$ ?

--- solution ---

1. Sur les deux axes, $g = 0$.
2. Sur $y = x$, $g = \frac12$. Sur $y = 2x$, $g = \frac25$.
3. Pas de limite.
:::

:::methode titre="Prouver qu'une limite existe"
Des chemins d'accord ne prouvent rien. On majore $\lvert f - \ell \rvert$ par une quantité simple qui tend vers $0$. Pour $\frac{x^2y}{x^2 + y^2}$ : le quotient $\frac{x^2}{x^2 + y^2}$ est entre $0$ et $1$, donc $\lvert f \rvert \leq \lvert y \rvert$. La limite en $(0 \,; 0)$ est $0$.
:::

:::point id=P4 type=fraction reponse="-3/5"
Que vaut $\dfrac{x^2 - y^2}{x^2 + y^2}$ le long de la droite $y = 2x$, sauf en $0$ ?
:::

## Comme un quant {#S5}

1. **Un minimum sans dériver** : écrire une somme de carrés. $x^2 + 2xy + 2y^2 - 6y + 10 = (x + y)^2 + (y - 3)^2 + 1$, donc $1$, en $(-3 \,; 3)$.
2. **Deux lignes de niveaux différents se touchent** : une falaise verticale. Une fonction ne la décrit pas.
3. **Aire de** $\lvert x \rvert + \lvert y \rvert \leq 2$ : quatre triangles rectangles, $8$.
4. **Deux fois plus loin de** $(0 \,; 0)$ **que de** $(3 \,; 0)$ : le cercle de centre $(4 \,; 0)$ et de rayon $2$.
5. $\dfrac{x^2y}{x^4 + y^2}$ : $0$ le long de toute droite, $\frac12$ le long de $y = x^2$. Pas de limite.

:::resume
- Deux entrées, un seul nombre ; l'ordre du couple compte.
- Bloquer une entrée donne une coupe, que l'on sait étudier.
- Ligne de niveau : les points de même valeur, dessinés à plat.
- Lignes serrées, pente forte. Le long d'une ligne, pente nulle.
- Sommet et creux font des boucles ; à un col, on monte et on descend.
- Deux chemins en désaccord : pas de limite. Des chemins d'accord ne prouvent rien.
:::

:::references
- [mit-18-02] couvre : fonctions de plusieurs variables et lignes de niveau ; en anglais.
- [mit-18-02sc] couvre : le même cours, organisé pour apprendre seul ; en anglais.
:::
