## Un seul nombre pour deux listes {#S1}

:::presentation
Tu as deux listes : des quantités et des prix, une force et un déplacement, deux titres jour après jour. Ce chapitre les résume par un seul nombre, le produit scalaire. Ce nombre donne une facture, puis une longueur, puis un angle, et enfin la corrélation dont parlent tous les gérants. Tu démontreras aussi pourquoi il ne peut jamais dépasser une certaine borne, avec un outil que tu connais déjà : le discriminant.
:::

:::objectifs
- Calculer un produit scalaire et le développer sans passer par les coordonnées.
- Relier produit scalaire et longueur, et reconnaître un angle droit sans dessin.
- Trouver l'ombre d'un vecteur sur un autre, puis le cosinus de leur angle.
- Démontrer l'inégalité de Cauchy-Schwarz et lire une corrélation comme un cosinus.
:::

Les titres, forces, textes et terrains de ce chapitre sont des exemples fictifs.

En quatre jours, ton titre a fait $+2$, $-1$, $-2$, $+1$ (en %). Tu peux lui ajouter un autre titre, dans la même quantité, pour calmer les secousses. B a fait $+1$, $+2$, $-1$, $-2$ ; C a fait $-2$, $+1$, $+1$, $0$ ; D a fait $+4$, $-2$, $-4$, $+2$. Il existe un calcul d'une ligne qui répond.

:::definition id=def-produit-scalaire titre="Produit scalaire"
Le **produit scalaire** de $\vec u = (u_1\,; \dots\,; u_n)$ et de $\vec v = (v_1\,; \dots\,; v_n)$ est le nombre $\vec u \cdot \vec v = u_1v_1 + u_2v_2 + \dots + u_nv_n$.
:::

« Scalaire » veut dire « nombre » : on part de deux listes, on arrive à un nombre. L'écriture $(\vec u \cdot \vec v) + \vec w$ n'a donc aucun sens, alors que $(\vec u \cdot \vec v)\,\vec w$ en a un : c'est $\vec w$ multiplié par un nombre.

:::propriete id=prop-regles titre="Règles de calcul"
Pour tous vecteurs de même longueur et tout nombre $k$ : $\vec u \cdot \vec v = \vec v \cdot \vec u$ ; $\vec u \cdot (\vec v + \vec w) = \vec u \cdot \vec v + \vec u \cdot \vec w$ ; $\vec u \cdot (k\vec v) = k(\vec u \cdot \vec v)$.
:::

:::exemple titre="Développer sans connaître les coordonnées"
On sait que $\vec u \cdot \vec v = 2$ et $\vec u \cdot \vec w = 7$. Que vaut $\vec u \cdot (5\vec v - 2\vec w)$ ?

--- solution ---

1. On distribue : $5(\vec u \cdot \vec v) - 2(\vec u \cdot \vec w)$.
2. On remplace : $10 - 14 = -4$.
:::

:::python
```python
u = [2, -1, -2, 1]
v = [-2, 1, 1, 0]
s = 0
for i in range(4):
    s = s + u[i] * v[i]
print(s)
```
```sortie
-7
```
:::

Ce sont ton titre et C. Le résultat négatif dit qu'ils se compensent.

En physique, le **travail** d'une force constante est son produit scalaire avec le déplacement. Le poids d'un sac, $(0\,; -200)$ N, ne travaille pas quand on avance de $(10\,; 0)$ m. Il fournit $-400$ J quand on monte de $(5\,; 2)$ m : seule la hauteur compte.

Sur un écran, la clarté d'une couleur est le produit scalaire de ses intensités (rouge ; vert ; bleu) avec les poids $(0{,}2126\,; 0{,}7152\,; 0{,}0722)$, fixés par les règles d'accessibilité du web.

:::point id=P1 type=nombre reponse="0"
On donne $\vec u = (5\,; -2\,; 3)$, $\vec v = (2\,; -1\,; 4)$ et $\vec w = (-1\,; 5\,; -3)$. Que vaut $\vec u \cdot (\vec v + \vec w)$ ?
:::

## Longueur et ombre {#S2}

Le produit scalaire d'un vecteur avec lui-même est $u_1^2 + \dots + u_n^2$, c'est-à-dire le carré de sa norme : $\vec u \cdot \vec u = \lVert \vec u \rVert^2$. On peut donc développer une longueur.

:::propriete id=prop-norme-carree titre="Norme d'une somme"
$\lVert \vec u + \vec v \rVert^2 = \lVert \vec u \rVert^2 + \lVert \vec v \rVert^2 + 2\,\vec u \cdot \vec v$, et $\lVert \vec u - \vec v \rVert^2 = \lVert \vec u \rVert^2 + \lVert \vec v \rVert^2 - 2\,\vec u \cdot \vec v$.
:::

:::demonstration de=prop-norme-carree
**Idée.** Une norme au carré est un produit scalaire ; il se développe comme une identité remarquable.

1. $\lVert \vec u + \vec v \rVert^2 = (\vec u + \vec v) \cdot (\vec u + \vec v)$.
2. On distribue : $\vec u \cdot \vec u + \vec u \cdot \vec v + \vec v \cdot \vec u + \vec v \cdot \vec v$.
3. Les deux termes du milieu sont égaux. On obtient la première égalité ; la seconde vient en remplaçant $\vec v$ par $-\vec v$.
:::

:::definition id=def-orthogonaux titre="Vecteurs orthogonaux"
Deux vecteurs sont **orthogonaux** quand leur produit scalaire est nul. Dans le plan et dans l'espace, cela veut dire que les flèches sont perpendiculaires, ou que l'une est nulle.
:::

C'est exactement le cas où Pythagore est vrai, puisque le terme $2\,\vec u \cdot \vec v$ disparaît. Dans le plan, $(-b\,; a)$ est toujours orthogonal à $(a\,; b)$ : $-ba + ab = 0$.

:::propriete id=prop-ombre titre="Ombre d'un vecteur sur un autre"
Soit $\vec v$ non nul. L'**ombre** de $\vec u$ sur $\vec v$, que les livres appellent « projection orthogonale », est le vecteur $\dfrac{\vec u \cdot \vec v}{\vec v \cdot \vec v}\,\vec v$. Sa longueur, comptée positive dans le sens de $\vec v$, est $\dfrac{\vec u \cdot \vec v}{\lVert \vec v \rVert}$.
:::

:::demonstration de=prop-ombre
**Idée.** L'ombre est le multiple de $\vec v$ qui laisse un reste perpendiculaire.

1. On cherche $k$ tel que $\vec u - k\vec v$ soit orthogonal à $\vec v$, donc $(\vec u - k\vec v) \cdot \vec v = 0$.
2. En développant : $\vec u \cdot \vec v - k(\vec v \cdot \vec v) = 0$, donc $k = \dfrac{\vec u \cdot \vec v}{\vec v \cdot \vec v}$.
3. La longueur de $k\vec v$ est $k\lVert \vec v \rVert$. Comme $\vec v \cdot \vec v = \lVert \vec v \rVert^2$, il reste $\dfrac{\vec u \cdot \vec v}{\lVert \vec v \rVert}$.
:::

:::exemple titre="La part utile du vent"
Un vent de force $(10\,; 5)$ pousse un bateau qui avance dans la direction $(3\,; 4)$. Quelle part du vent l'aide ?

--- solution ---

1. $\vec u \cdot \vec v = 30 + 20 = 50$ et $\lVert \vec v \rVert = 5$ : l'ombre mesure $10$.
2. Le coefficient est $\dfrac{50}{25} = 2$, donc l'ombre est $(6\,; 8)$.
3. Le reste, $(10\,; 5) - (6\,; 8) = (4\,; -3)$, pousse le bateau de côté. Contrôle : $4 \times 3 - 3 \times 4 = 0$.
:::

:::attention
$\lVert \vec u + \vec v \rVert$ n'est presque jamais $\lVert \vec u \rVert + \lVert \vec v \rVert$, et $\lVert \vec u + \vec v \rVert^2 = \lVert \vec u \rVert^2 + \lVert \vec v \rVert^2$ n'est vrai que si l'angle est droit.
:::

:::point id=P2 type=nombre reponse="2"
Pour quelle valeur de $k$ les vecteurs $(2\,; 3\,; 1)$ et $(k\,; k - 1\,; -7)$ sont-ils orthogonaux ?
:::

:::point id=P3 type=vecteur reponse="(1 ; -2)"
Quel vecteur est l'ombre de $(7\,; 1)$ sur la direction $(2\,; -4)$ ?
:::

## L'angle {#S3}

:::definition id=def-cosinus titre="Cosinus d'un angle"
Le **cosinus** de l'angle $\theta$ entre deux vecteurs non nuls est la longueur de l'ombre du premier sur le second, divisée par la longueur du premier : $\cos\theta = \dfrac{\vec u \cdot \vec v}{\lVert \vec u \rVert \times \lVert \vec v \rVert}$.
:::

Ce nombre ne dépend que des directions : allonger l'une des flèches multiplie le haut et le bas par le même nombre. Son signe suffit à classer l'angle : positif pour un angle aigu, nul pour un angle droit, négatif pour un angle obtus.

Les six cosinus à connaître :

| 0° | 45° | 60° | 90° | 120° | 180° |
|---|---|---|---|---|---|
| $1$ | $\frac{\sqrt{2}}{2}$ | $\frac{1}{2}$ | $0$ | $-\frac{1}{2}$ | $-1$ |

Celui de $60$° se lit dans un triangle équilatéral : l'ombre d'un côté sur un autre s'arrête au milieu. Celui de $45$° se lit dans un carré : l'ombre de la diagonale est un côté.

:::exemple titre="L'angle entre deux listes"
Quel est l'angle entre $(2\,; 1)$ et $(1\,; 3)$ ?

--- solution ---

1. $\vec u \cdot \vec v = 2 + 3 = 5$. Les normes sont $\sqrt{5}$ et $\sqrt{10}$.
2. $\cos\theta = \dfrac{5}{\sqrt{50}} = \dfrac{5}{5\sqrt{2}} = \dfrac{\sqrt{2}}{2}$.
3. L'angle est de $45$°.
:::

Un moteur de recherche fait ce calcul des millions de fois. Chaque texte devient une liste de nombres, et le texte retenu est celui dont la direction est la plus proche de celle de ta question. Un texte qui répète le même mot cent fois a une grande norme, mais pas forcément une bonne direction.

## Jamais plus que le produit des longueurs {#S4}

:::propriete id=prop-cauchy-schwarz titre="Inégalité de Cauchy-Schwarz"
Pour tous vecteurs de même longueur : $|\vec u \cdot \vec v| \leq \lVert \vec u \rVert \times \lVert \vec v \rVert$. Il y a égalité si et seulement si les deux vecteurs sont colinéaires.
:::

:::demonstration de=prop-cauchy-schwarz
**Idée.** Une norme au carré n'est jamais négative ; on l'écrit pour toute une famille de vecteurs, et un trinôme apparaît.

1. Si $\vec v = \vec 0$, les deux côtés sont nuls. Sinon, pour tout nombre $t$ : $\lVert \vec u + t\vec v \rVert^2 = \lVert \vec v \rVert^2t^2 + 2(\vec u \cdot \vec v)t + \lVert \vec u \rVert^2 \geq 0$.
2. Ce trinôme ne devient jamais négatif : son discriminant est négatif ou nul, donc $4(\vec u \cdot \vec v)^2 - 4\lVert \vec u \rVert^2\lVert \vec v \rVert^2 \leq 0$.
3. On divise par $4$ et on prend les racines carrées, qui gardent l'ordre des nombres positifs : c'est l'inégalité.
4. En cas d'égalité, le discriminant est nul : le trinôme a une racine $t$, pour laquelle $\vec u + t\vec v = \vec 0$. Les vecteurs sont colinéaires. L'inverse se vérifie en remplaçant $\vec u$ par $k\vec v$.
:::

:::propriete id=prop-triangulaire titre="Inégalité triangulaire"
Pour tous vecteurs de même longueur : $\lVert \vec u + \vec v \rVert \leq \lVert \vec u \rVert + \lVert \vec v \rVert$. Le détour n'est jamais plus court que la ligne droite.
:::

Tu la démontreras dans un exercice, à partir de Cauchy-Schwarz.

:::definition id=def-correlation titre="Corrélation"
**Centrer** une série, c'est retirer sa moyenne à chacun de ses nombres. La **corrélation** de deux séries est le cosinus de l'angle entre les deux séries centrées. D'après Cauchy-Schwarz, elle est toujours entre $-1$ et $1$.
:::

:::exemple titre="Une corrélation à la main"
Calcule la corrélation de $x = (2\,; 6\,; 7)$ et de $y = (4\,; 3\,; 8)$.

--- solution ---

1. Les deux moyennes valent $5$. Séries centrées : $(-3\,; 1\,; 2)$ et $(-1\,; -2\,; 3)$.
2. Produit scalaire : $3 - 2 + 6 = 7$. Les deux normes valent $\sqrt{14}$.
3. Corrélation : $\dfrac{7}{14} = 0{,}5$.
:::

:::attention
Une corrélation nulle dit qu'il n'y a pas d'accord **en ligne droite**. Si $x$ vaut $-2$, $-1$, $0$, $1$, $2$ et $y = x^2$, la corrélation est nulle, alors que $x$ fixe entièrement $y$. Et une corrélation forte ne dit jamais qui est la cause de quoi.
:::

:::finance sans_donnees="exemple fictif : deux titres et leurs secousses inventés"
Exemple fictif. On mesure les secousses d'un titre par la norme de sa série centrée : $3$ pour A, $4$ pour C, avec une corrélation de $-0{,}5$. Alors $A \cdot C = 3 \times 4 \times (-0{,}5) = -6$ et $\lVert A + C \rVert^2 = 9 + 16 - 12 = 13$. L'ensemble a une norme d'environ $3{,}6$ : moins que C tout seul. C'est le calcul qui se cache derrière le mot « diversification ».
:::

:::point id=P4 type=nombre reponse="-0.93" tolerance="0.005"
Calcule la corrélation des séries $(1\,; 2\,; 6)$ et $(5\,; 6\,; 1)$. Arrondis au centième.
:::

## Comme un quant {#S5}

Trois réflexes : une somme pondérée est un produit scalaire ; une borne se cherche avec Cauchy-Schwarz avant de dériver ; le meilleur approchant est une ombre, et ce qui reste est perpendiculaire.

:::exemple titre="Un maximum sans dériver"
$x$ et $y$ vérifient $x^2 + y^2 = 25$. Quelle est la plus grande valeur de $6x + 8y$ ?

--- solution ---

1. **Comment y penser.** $6x + 8y = (6\,; 8) \cdot (x\,; y)$ : un vecteur de norme $10$ et un vecteur de norme $5$.
2. **Le calcul.** Cauchy-Schwarz donne $6x + 8y \leq 50$.
3. **À vérifier.** L'égalité demande des vecteurs colinéaires de même sens : $(3\,; 4)$ convient, et $18 + 32 = 50$. La borne est atteinte.
:::

:::exemple titre="Combien d'indices vendre ?"
En trois jours, ta position a fait $+4$, $-2$, $-2$ et un indice $+1$, $-1$, $0$. Combien de fois faut-il vendre l'indice pour que le reste bouge le moins possible ?

--- solution ---

1. **Comment y penser.** On cherche le multiple de l'indice le plus proche de la position : c'est son ombre.
2. $\vec u \cdot \vec v = 4 + 2 = 6$ et $\vec v \cdot \vec v = 2$ : il faut $3$ fois l'indice.
3. Le reste est $(1\,; 1\,; -2)$, orthogonal à l'indice. Dans le métier, ce coefficient s'appelle un « bêta », et sa recherche sur beaucoup de jours une régression.
:::

Retour au parapluie. Le produit scalaire de ton titre avec B vaut $0$, avec C $-7$, avec D $20$. Avec C, les jours réunis donnent $0$, $0$, $-1$, $+1$. Mais quatre jours passés ne garantissent rien : une corrélation mesurée change avec le temps, souvent au pire moment.

:::resume
- $\vec u \cdot \vec v = u_1v_1 + \dots + u_nv_n$ : deux listes entrent, un nombre sort. Il se développe comme un produit.
- $\vec u \cdot \vec u = \lVert \vec u \rVert^2$, donc $\lVert \vec u + \vec v \rVert^2 = \lVert \vec u \rVert^2 + \lVert \vec v \rVert^2 + 2\,\vec u \cdot \vec v$.
- Orthogonaux : produit scalaire nul. Dans le plan, $(-b\,; a)$ est orthogonal à $(a\,; b)$.
- Ombre de $\vec u$ sur $\vec v$ : longueur $\dfrac{\vec u \cdot \vec v}{\lVert \vec v \rVert}$, vecteur $\dfrac{\vec u \cdot \vec v}{\vec v \cdot \vec v}\,\vec v$.
- $\cos\theta = \dfrac{\vec u \cdot \vec v}{\lVert \vec u \rVert \times \lVert \vec v \rVert}$, toujours entre $-1$ et $1$ grâce à Cauchy-Schwarz.
- Corrélation : le cosinus de deux séries centrées. Elle mesure un accord en ligne droite, pas une cause.
:::

:::references
- [exo7-algebre] couvre : les vecteurs et le calcul dans le plan et l'espace ; en français, gratuit.
- [w3c-wcag-22] couvre : la clarté relative d'une couleur et le contraste d'un texte ; en anglais.
- [strang-linear-algebra] couvre : le produit scalaire, l'inégalité de Cauchy-Schwarz et les projections ; en anglais.
- [mit-18-06] couvre : l'orthogonalité et les projections, en vidéo ; en anglais.
:::
