## Des listes qui s'additionnent {#S1}

:::presentation
Un portefeuille, une vitesse, une couleur d'écran, un moteur qui pousse : autant de choses qu'un seul nombre ne décrit pas. Il faut une liste. Ce chapitre répond à la question suivante : avec quelques listes de départ, que peut-on fabriquer ? Tu vas additionner des vecteurs, les mélanger, chercher les bons dosages, puis découvrir ce qui reste hors d'atteinte. À la fin, deux mots de première année d'université te seront familiers : famille libre et base.
:::

:::objectifs
- Additionner des vecteurs, les multiplier par un nombre, calculer une norme et une distance.
- Trouver les coefficients d'une combinaison linéaire, et lire un portefeuille comme une combinaison de titres.
- Dire ce qu'une famille de deux ou trois vecteurs permet d'atteindre.
- Décider si une famille est libre, et démontrer que l'écriture dans une base est unique.
:::

Tous les fonds, comptes, moteurs et images de ce chapitre sont des exemples fictifs.

Deux fonds sont en vente. Pour $100$ €, le fonds X contient $80$ € d'actions, $10$ € d'obligations et $10$ € d'or ; le fonds Y en contient $30$, $40$ et $30$. Un client veut $60$ € d'actions, $22$ € d'obligations et $18$ € d'or ; un autre veut $60$, $20$ et $20$. Les deux commandes se ressemblent. Une seule est possible, et ce chapitre explique pourquoi.

:::definition id=def-vecteur titre="Vecteur"
Un **vecteur** à $n$ coordonnées est une liste de $n$ nombres réels rangés dans un ordre fixé : $\vec u = (u_1\,; u_2\,; \dots\,; u_n)$. L'ensemble de ces listes se note $\mathbb{R}^n$. On additionne deux vecteurs de même longueur case par case, et on multiplie un vecteur par un nombre $k$ en multipliant toutes ses cases par $k$. Le vecteur nul $\vec 0$ n'a que des zéros.
:::

Pour $n = 2$, un vecteur se dessine comme une flèche du plan : la première coordonnée avance vers la droite, la seconde vers le haut. Additionner deux flèches, c'est les mettre bout à bout. Pour $n = 3$, la flèche vit dans l'espace. Pour $n = 50$, on ne dessine plus, mais le calcul reste le même.

:::exemple titre="Un calcul avec des signes"
On donne $\vec u = (2\,; -1\,; 4)$ et $\vec v = (1\,; 3\,; 0)$. Calcule $3\vec u - 2\vec v$.

--- solution ---

1. $3\vec u = (6\,; -3\,; 12)$ et $2\vec v = (2\,; 6\,; 0)$ : chaque case est multipliée.
2. $3\vec u - 2\vec v = (6 - 2\,; -3 - 6\,; 12 - 0) = (4\,; -9\,; 12)$.
:::

:::python
```python
u = [2, -1, 4]
v = [1, 3, 0]
w = []
for i in range(3):
    w.append(3*u[i] - 2*v[i])
print(w)
print([1, 2] + [3, 4])
```
```sortie
[4, -9, 12]
[1, 2, 3, 4]
```
:::

La dernière ligne rappelle un piège : entre deux listes Python, le signe `+` les colle bout à bout. Il n'additionne pas les cases.

:::attention
Additionner une liste de trois cases et une liste de quatre n'a pas de sens. Ajouter soi-même un zéro est une décision : elle demande de savoir quelle case manque.
:::

:::definition id=def-norme titre="Norme et distance"
La **norme** de $\vec u = (u_1\,; \dots\,; u_n)$ est sa longueur : $\lVert \vec u \rVert = \sqrt{u_1^2 + u_2^2 + \dots + u_n^2}$. La **distance** entre deux points est la norme de la différence de leurs coordonnées.
:::

Cette formule vient de Pythagore, utilisé plusieurs fois. Dans une boîte de $2$ sur $3$ sur $6$, la diagonale du fond mesure $\sqrt{2^2 + 3^2}$. Avec la hauteur, elle forme un second triangle rectangle : la grande diagonale vaut $\sqrt{2^2 + 3^2 + 6^2} = \sqrt{49} = 7$.

:::propriete id=prop-norme titre="Norme d'un multiple"
Pour tout nombre $k$ et tout vecteur $\vec u$ : $\lVert k\vec u \rVert = |k| \times \lVert \vec u \rVert$.
:::

:::demonstration de=prop-norme
**Idée.** Le facteur $k$ apparaît au carré dans chaque terme : on le sort de la racine.

1. $\lVert k\vec u \rVert = \sqrt{(ku_1)^2 + \dots + (ku_n)^2} = \sqrt{k^2(u_1^2 + \dots + u_n^2)}$.
2. La racine de $k^2$ est $|k|$, et non $k$ : une longueur n'est jamais négative. Donc $\lVert k\vec u \rVert = |k| \times \lVert \vec u \rVert$.
:::

La norme d'une somme, elle, n'est pas la somme des normes. Avec $\vec u = (3\,; 4)$ et $\vec v = (-3\,; 4)$, chacun de norme $5$, la somme $(0\,; 8)$ a pour norme $8$, et non $10$.

:::point id=P1 type=nombre reponse="7"
On donne $\vec u = (4\,; 1\,; 4)$ et $\vec v = (1\,; 2\,; -1)$. Que vaut la norme de $\vec u - 2\vec v$ ?
:::

## Mélanger deux flèches {#S2}

Un module spatial fictif a deux moteurs. Une seconde du premier le déplace de $(2\,; 1)$, une seconde du second de $(-1\,; 2)$. Pour un déplacement de $(1\,; 8)$, il faut allumer le premier deux secondes et le second trois : $2(2\,; 1) + 3(-1\,; 2) = (1\,; 8)$.

:::definition id=def-combinaison titre="Combinaison linéaire"
Une **combinaison linéaire** de $\vec u$ et de $\vec v$ est un vecteur de la forme $a\vec u + b\vec v$, où $a$ et $b$ sont des nombres réels quelconques, appelés **coefficients**. La définition s'étend à trois vecteurs et plus.
:::

:::exemple titre="Trouver les coefficients"
Trouve $a$ et $b$ tels que $a(1\,; 2) + b(3\,; -1) = (5\,; 3)$.

--- solution ---

1. Deux vecteurs sont égaux quand toutes leurs coordonnées le sont : $a + 3b = 5$ et $2a - b = 3$.
2. La seconde équation donne $b = 2a - 3$. On reporte dans la première : $a + 6a - 9 = 5$, donc $a = 2$, puis $b = 1$.
3. Contrôle : $2(1\,; 2) + (3\,; -1) = (2 + 3\,; 4 - 1) = (5\,; 3)$.
:::

Un coefficient peut être négatif. Pour atteindre $(5\,; 2)$ avec $(2\,; 1)$ et $(1\,; 1)$, il faut $3(2\,; 1) - (1\,; 1)$ : on avance dans une direction et on recule dans l'autre.

:::finance sans_donnees="exemple fictif : deux actions et deux avenirs inventés"
Exemple fictif. On imagine deux avenirs, croissance puis récession. Une action A y gagne $(12\,; -4)$ €, une action B $(4\,; 2)$ €. Trois actions A et deux actions B vendues à découvert forment la combinaison $3(12\,; -4) - 2(4\,; 2) = (28\,; -16)$ : un gain de $28$ € en cas de croissance, une perte de $16$ € en cas de récession. Vendre à découvert, c'est vendre un titre emprunté, que l'on devra rendre : son coefficient est négatif, et on perd quand il monte.
:::

:::point id=P2 type=vecteur reponse="(-1 ; 4)"
Trouve $a$ et $b$ tels que $a(3\,; 1) + b(-2\,; 1) = (-11\,; 3)$. Donne le couple : $a$, puis $b$.
:::

## Ce qu'on peut atteindre {#S3}

:::definition id=def-colineaires titre="Vecteurs colinéaires"
Deux vecteurs sont **colinéaires** quand l'un est un multiple de l'autre : $\vec u = k\vec v$ ou $\vec v = k\vec u$ pour un certain nombre $k$. Le vecteur nul est colinéaire à tous les vecteurs, avec $k = 0$.
:::

$(2\,; -6)$ et $(-1\,; 3)$ sont colinéaires, avec le facteur $-2$. $(4\,; 6)$ et $(6\,; 4)$ ne le sont pas : la première case demande le facteur $1{,}5$, la seconde un autre.

Avec $(2\,; 1)$ et $(-4\,; -2)$, toutes les combinaisons ont une première coordonnée double de la seconde. On reste sur une droite, et le point $(3\,; 3)$ est inaccessible quels que soient les coefficients.

:::definition id=def-engendrer titre="Famille génératrice"
Une famille de vecteurs du plan **engendre** le plan, ou est **génératrice** du plan, quand tout vecteur du plan est une combinaison linéaire de cette famille. La définition est la même dans l'espace.
:::

:::propriete id=prop-engendre titre="Deux vecteurs qui engendrent le plan"
Les vecteurs $(2\,; 1)$ et $(1\,; 1)$ engendrent le plan. Plus généralement, deux vecteurs du plan l'engendrent si et seulement s'ils ne sont pas colinéaires.
:::

:::demonstration de=prop-engendre
**Idée.** Prendre un point quelconque et trouver ses coefficients ; s'ils existent pour lui, ils existent pour tous.

1. On cherche $a(2\,; 1) + b(1\,; 1) = (x\,; y)$, donc $2a + b = x$ et $a + b = y$.
2. En soustrayant : $a = x - y$. Puis $b = y - a = 2y - x$.
3. Ces nombres existent pour tous $x$ et $y$ : aucun point n'échappe à la famille.
4. Pour $(p\,; q)$ et $(r\,; s)$ quelconques, le même calcul mène à diviser par $ps - qr$. Ce nombre est nul exactement quand les deux vecteurs sont colinéaires : on reste alors sur une droite.
:::

Dans l'espace, deux vecteurs non colinéaires engendrent un plan qui passe par l'origine. Les combinaisons de $(1\,; 0\,; 1)$ et de $(0\,; 1\,; 1)$ s'écrivent $(a\,; b\,; a + b)$ : ce sont les points qui vérifient $z = x + y$. Le point $(2\,; 3\,; 5)$ en fait partie, $(1\,; 1\,; 1)$ non.

:::attention
Trois vecteurs de l'espace n'engendrent pas toujours l'espace. $(2\,; -1\,; 1) = 2(1\,; 0\,; 1) - (0\,; 1\,; 1)$ reste dans le plan des deux autres : il n'apporte rien.
:::

:::point id=P3 type=nombre reponse="-7"
Pour quelle valeur de $k$ le point $(4\,; -3\,; k)$ est-il dans le plan engendré par $(1\,; 0\,; 2)$ et $(0\,; 1\,; 5)$ ?
:::

## Un de trop {#S4}

Dans la famille $(1\,; 1\,; 0)$, $(0\,; 1\,; 1)$, $(1\,; 2\,; 1)$, le troisième vecteur est la somme des deux premiers. Mais le premier est aussi la différence des deux autres. Plutôt que de désigner un vecteur « de trop », on dit que toute la famille est liée.

:::definition id=def-liee titre="Famille liée"
Une famille $\vec u$, $\vec v$, $\vec w$ est **liée** quand il existe des nombres $a$, $b$, $c$ **non tous nuls** tels que $a\vec u + b\vec v + c\vec w = \vec 0$. L'un des vecteurs est alors une combinaison linéaire des autres.
:::

:::definition id=def-libre titre="Famille libre"
Une famille $\vec u$, $\vec v$, $\vec w$ est **libre** quand elle n'est pas liée : quels que soient les nombres $a$, $b$, $c$, si $a\vec u + b\vec v + c\vec w = \vec 0$, alors $a = b = c = 0$. En symboles : $\forall a, b, c \in \mathbb{R}$, $a\vec u + b\vec v + c\vec w = \vec 0 \Rightarrow a = b = c = 0$. Pour deux vecteurs, libre veut dire non colinéaires.
:::

Les coefficients nuls donnent toujours le vecteur nul, pour toutes les familles. La question est de savoir s'il existe une **autre** façon de l'obtenir.

:::exemple titre="Libre ou liée ?"
La famille $(1\,; 1\,; 0)$, $(0\,; 1\,; 1)$, $(1\,; 0\,; 1)$ est-elle libre ?

--- solution ---

1. On suppose $a(1\,; 1\,; 0) + b(0\,; 1\,; 1) + c(1\,; 0\,; 1) = (0\,; 0\,; 0)$. Les coordonnées donnent $a + c = 0$, $a + b = 0$ et $b + c = 0$.
2. Les deux premières donnent $c = -a$ et $b = -a$. La troisième devient $-2a = 0$, donc $a = 0$, puis $b = 0$ et $c = 0$.
3. Les coefficients nuls sont la seule solution : la famille est libre.
:::

:::propriete id=prop-unicite titre="Unicité de l'écriture"
Si $\vec u$ et $\vec v$ ne sont pas colinéaires, un vecteur s'écrit d'au plus une façon sous la forme $a\vec u + b\vec v$.
:::

:::demonstration de=prop-unicite
**Idée.** La différence de deux écritures différentes fabriquerait le vecteur nul.

1. Supposons $a\vec u + b\vec v = c\vec u + d\vec v$. Alors $(a - c)\vec u + (b - d)\vec v = \vec 0$.
2. Si $a - c$ n'était pas nul, on pourrait diviser : $\vec u$ serait un multiple de $\vec v$. C'est exclu, donc $a = c$.
3. Il reste $(b - d)\vec v = \vec 0$. Le vecteur $\vec v$ n'est pas nul, sinon il serait colinéaire à $\vec u$. Donc $b = d$.
:::

:::definition id=def-base titre="Base et coordonnées"
Une **base** du plan est une famille de vecteurs à la fois libre et génératrice du plan. Tout vecteur du plan s'écrit alors d'une façon et d'une seule comme combinaison des vecteurs de la base ; ses coefficients, dans l'ordre, sont ses **coordonnées** dans cette base.
:::

Une base du plan contient toujours deux vecteurs, une base de l'espace toujours trois. On admet ce résultat ; tu disposeras bientôt d'une méthode de calcul pour le vérifier sur chaque exemple.

:::exemple titre="Ensemble et écart"
Quelles sont les coordonnées de $(7\,; 3)$ dans la base formée de $(1\,; 1)$ puis $(1\,; -1)$ ?

--- solution ---

1. On cherche $a + b = 7$ et $a - b = 3$. En additionnant : $2a = 10$, donc $a = 5$ et $b = 2$.
2. Le point ne bouge pas : $(7\,; 3)$ dans la base habituelle, $(5\,; 2)$ dans la nouvelle.
3. En finance, cette base sépare ce que deux titres font **ensemble** de ce qui les **écarte**. Acheter l'un et vendre l'autre à découvert ne garde que l'écart.
:::

:::point id=P4 type=nombre reponse="2"
Pour quelle valeur de $k$ la famille $(1\,; 0\,; 2)$, $(0\,; 1\,; -1)$, $(3\,; k\,; 4)$ est-elle liée ?
:::

## Comme un quant {#S5}

Trois réflexes de ce chapitre servent partout : deviner le signe des coefficients avant de calculer, chercher une relation à l'œil avant de poser un système, et se servir de l'unicité pour dire « c'est impossible » sans tout essayer.

:::exemple titre="Plus d'actions que le fonds le plus risqué"
Le fonds A contient $60$ % d'actions, le fonds B $20$ %. Comment obtenir $90$ % d'actions, les parts des deux fonds ayant pour somme $1$ ?

--- solution ---

1. **Comment y penser.** $90$ % est au-delà de A. Pour y aller, il faut s'éloigner de B, donc le vendre à découvert.
2. $60a + 20(1 - a) = 90$ donne $a = 1{,}75$ ; la part de B est $-0{,}75$.
3. **Contrôle.** $1{,}75 \times 60 - 0{,}75 \times 20 = 105 - 15 = 90$.
:::

:::exemple titre="Quatre titres, trois avenirs"
On imagine trois avenirs possibles. Quatre titres ont chacun une liste de trois gains. L'un des quatre est-il forcément une combinaison des trois autres ?

--- solution ---

1. **Comment y penser.** Chaque titre est un vecteur de l'espace. Trois vecteurs suffisent pour engendrer l'espace, quand ils sont bien choisis.
2. Si les trois premiers engendrent l'espace, le quatrième est une combinaison d'eux. Sinon, ils sont liés, et l'un des trois est une combinaison des deux autres.
3. Dans tous les cas, un titre peut être fabriqué avec les autres. Sur un marché idéal, son prix devrait donc être celui du mélange.
:::

Retour aux deux commandes. $0{,}6 \times (80\,; 10\,; 10) + 0{,}4 \times (30\,; 40\,; 30) = (60\,; 22\,; 18)$ : la première est possible. Pour la seconde, l'or et les obligations devraient être égaux ; or X en contient autant de chaque et Y toujours $10$ € d'écart : il ne faudrait aucune part de Y, et X seul ne donne pas $(60\,; 20\,; 20)$. Deux vecteurs n'engendrent qu'un plan, et la seconde commande est juste à côté.

:::resume
- Un vecteur est une liste de nombres dans un ordre fixé. On additionne case par case, et un facteur multiplie toutes les cases.
- $\lVert \vec u \rVert = \sqrt{u_1^2 + \dots + u_n^2}$ ; la distance entre deux points est la norme de leur différence ; $\lVert k\vec u \rVert = |k| \times \lVert \vec u \rVert$.
- Combinaison linéaire : $a\vec u + b\vec v$. Pour trouver les coefficients, une équation par coordonnée.
- Colinéaires : un même facteur dans toutes les cases. Deux vecteurs non colinéaires engendrent le plan ; dans l'espace, ils n'engendrent qu'un plan.
- Famille liée : une combinaison donne $\vec 0$ avec des coefficients non tous nuls. Famille libre : la seule façon d'obtenir $\vec 0$ est de tout prendre nul.
- Base : libre et génératrice. L'écriture y est unique, et les coefficients sont les coordonnées.
:::

:::references
- [exo7-algebre] couvre : les vecteurs, les combinaisons linéaires, les familles libres, génératrices et les bases ; en français, gratuit.
- [mit-18-06] couvre : les combinaisons de vecteurs et l'indépendance, en vidéo ; en anglais.
- [strang-linear-algebra] couvre : les vecteurs, les combinaisons linéaires et les bases ; en anglais.
:::
