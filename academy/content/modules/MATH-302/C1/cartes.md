## Deux directions qui tiennent {#S1}

:::mission ref=K01 kp=MATH-302.C1:angle retour=S4 titre="Tout tourne, sauf deux flèches"
Une matrice tord l'écran. Au milieu du désordre, deux directions restent en place.
--- apres ---
Une matrice symétrique ne fait qu'étirer, dans des directions perpendiculaires. Trouve-les, et le calcul le plus lourd devient simple. En finance, ces directions sont celles du risque.
:::

:::predire ref=K02 kp=MATH-302.C1:symetrique titre="Air et Bio"
Les tableaux de risque ont tous la même particularité.
--- apres ---
Toute matrice de covariance est **symétrique**. Tu vas en croiser partout : portefeuilles, statistiques, apprentissage automatique.
:::

## Le même des deux côtés {#S2}

:::classer ref=K03 kp=MATH-302.C1:symetrique titre="Le pli de la diagonale"
Imagine que tu plies la page le long de la diagonale.
:::

:::carte ref=K04/1 kp=MATH-302.C1:symetrique lire=def-symetrique titre="La case manquante"
On note cela $S^{T} = S$.
:::

:::estompe ref=K05 kp=MATH-302.C1:symetrique montrer=0 titre="Changer de côté"
**L'idée** : faire passer $S$ d'une flèche à l'autre, sans changer le produit scalaire.
--- etape but="Transformer la première" ---
$Su = (4 \,; 7)$, et $(4 \,; 7)\cdot(3 \,; -1) = 5$.
--- etape but="Transformer la seconde" ---
$Sv = (5 \,; 0)$, et $(1 \,; 2)\cdot(5 \,; 0) = 5$.
--- etape but="Conclure" ---
Pour toutes les flèches : $(Su)\cdot v = u\cdot(Sv)$.
:::

:::recap refs=P1,K04/2 kp=MATH-302.C1:symetrique titre="En face"
:::

## Toujours deux nombres {#S3}

:::carte ref=K07/1 kp=MATH-302.C1:reelles figure=ellipse titre="Le grand rayon"
Un cercle de rayon 1 devient une ellipse. La plus grande valeur propre mesure son grand rayon.
:::

:::piege ref=K08 kp=MATH-302.C1:reelles confiance=oui titre="Un quart de tour"
Certaines matrices font tout tourner, sans exception.
--- apres ---
Une matrice symétrique ne cache donc jamais de rotation. Elle étire, écrase ou retourne : rien d'autre.
:::

:::estompe ref=K09 kp=MATH-302.C1:reelles montrer=0 titre="Une direction qui disparaît"
**L'idée** : somme et produit suffisent, sans équation à écrire.
--- etape but="La somme" ---
La trace : $4 + 1 = 5$.
--- etape but="Le produit" ---
Le déterminant : $4 \times 1 - 2 \times 2 = 0$.
--- etape but="Les deux nombres" ---
Somme 5, produit 0 : ce sont 5 et 0.
:::

:::carte ref=K10/1 kp=MATH-302.C1:reelles titre="L'autre valeur"
Une soustraction, et c'est fini.
:::

:::recap refs=P2,K07/2 kp=MATH-302.C1:reelles titre="La plus grande"
:::

## L'angle droit {#S4}

:::manipuler modele=matrice a=2.5 b=1 c=1 d=1 vx=1 vy=0 vy_min=-3 vy_max=3 vy_pas=0.5 sans=aire ref=K06 kp=MATH-302.C1:angle titre="La chasse aux directions"
Monte et descends la flèche $v$. Regarde quand son image s'aligne avec elle.
--- apres ---
$(1 \,; 0{,}5)$ et $(1 \,; -2)$ : leur produit scalaire vaut $1 - 1 = 0$. C'est l'angle droit du début.
:::

:::carte ref=K11/1 kp=MATH-302.C1:angle lire=prop-angle titre="La deuxième est offerte"
Tu en as trouvé une ? L'autre lui est perpendiculaire.
:::

:::piege ref=K12 kp=MATH-302.C1:angle confiance=oui titre="Un zéro mal placé"
Regarde bien les cases hors de la diagonale.
--- apres ---
Deux conditions : une matrice symétrique, et deux valeurs propres différentes. S'il en manque une, l'angle droit n'est plus garanti.
:::

:::carte ref=K13 kp=MATH-302.C1:angle titre="Le cas trop facile"
Ici, les deux valeurs propres sont égales.
:::

:::carte ref=K14/1 kp=MATH-302.C1:angle titre="En trois dimensions"
Trois directions, comme les arêtes au coin d'une boîte.
:::

:::recap refs=P3,K11/2 kp=MATH-302.C1:angle titre="Zéro au total"
:::

## Une base de longueur 1 {#S5}

:::predire ref=K16 kp=MATH-302.C1:normer titre="La table des angles droits"
Imagine un repère, simplement tourné.
--- apres ---
$Q^{T}Q = I$ : l'inverse est donc $Q^{T}$. Une matrice de ce genre est dite **orthogonale**.
:::

:::carte ref=K15/1 kp=MATH-302.C1:normer lire=def-orthogonale titre="Ramener à 1"
La direction ne change pas. Seule la longueur change.
:::

:::carte ref=K17/1 kp=MATH-302.C1:normer titre="L'inverse le plus rapide du monde"
Pas de pivot, pas de déterminant.
:::

:::carte ref=K18/1 kp=MATH-302.C1:normer titre="Lire une coordonnée"
Dans une base orthonormée, chaque coordonnée se lit seule.
:::

:::recap refs=P4,K18/2 kp=MATH-302.C1:normer titre="Mesurer et projeter"
:::

## Démonter la machine {#S6}

:::exemple ref=K20/1 kp=MATH-302.C1:spectral pourquoi_apres=1 titre="Remonter à partir des morceaux"
$S$ multiplie $(1 \,; 1)$ par 3 et $(1 \,; -1)$ par 1.
--- etape but="Longueur 1" ---
On divise par $\sqrt{2}$ : les carrés des coordonnées valent $\frac{1}{2}$.
--- etape but="Le premier morceau" ---
$3 \times \frac{1}{2}\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ : quatre fois 1,5.
--- etape but="Le second morceau" ---
$1 \times \frac{1}{2}\begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$ : 0,5 et −0,5.
--- etape but="On additionne" ---
$S = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$.
:::

:::estompe ref=K23 kp=MATH-302.C1:spectral montrer=0 titre="Démonter une matrice"
**L'idée** : les valeurs, puis une direction, puis l'autre sans effort.
--- etape but="Les valeurs propres" ---
Somme 9, produit 14 : 7 et 2.
--- etape but="Une première direction" ---
$S - 7I$ donne $-x + 2y = 0$ : $(2 \,; 1)$.
--- etape but="La perpendiculaire" ---
$(1 \,; -2)$, car $2 - 2 = 0$.
:::

:::carte ref=K21 kp=MATH-302.C1:spectral lire=prop-spectral titre="Le théorème spectral"
Toute matrice symétrique s'écrit $S = Q\Lambda Q^{T}$, avec $\Lambda$ diagonale.
:::

:::carte ref=K22/1 kp=MATH-302.C1:spectral titre="Une puissance sans effort"
Étirer deux fois, c'est multiplier deux fois chaque direction.
:::

:::recap refs=P5,K20/2 kp=MATH-302.C1:spectral titre="Case par case"
:::

## Le relief du risque {#S7}

:::predire ref=K24 kp=MATH-302.C1:variance figure=nuage titre="Un nuage penché"
Chaque point est une journée de Bourse.
--- apres ---
La direction propre de la plus grande valeur suit l'allongement du nuage. Sa valeur propre est la **variance** dans cette direction.
:::

:::carte ref=K25/1 kp=MATH-302.C1:variance lire=prop-variance titre="La variance d'un portefeuille"
Les poids dans $w$, les covariances dans $\Sigma$.
:::

:::carte ref=K26/1 kp=MATH-302.C1:variance titre="Qui fait bouger le tout ?"
La variance totale se partage entre les directions.
:::

:::piege ref=K27 kp=MATH-302.C1:variance confiance=oui titre="Moins zéro virgule quatre"
Cela arrive vraiment, sur de vraies données.
--- apres ---
Causes courantes : des jours manquants, ou des covariances calculées sur des dates différentes. On corrige le tableau **avant** de s'en servir.
:::

:::recap refs=P6,K26/2 kp=MATH-302.C1:variance titre="La part du premier"
:::

## Comme un quant {#S8}

:::carte ref=K28/1 kp=MATH-302.C1:variance titre="Deux actions jumelles"
La petite valeur propre mesure ce qui les sépare encore.
:::

:::carte ref=K31 kp=MATH-302.C1:variance titre="Le tableau impossible"
Chaque nombre, pris seul, semble correct.
:::

:::carte ref=K29/1 kp=MATH-302.C1:variance titre="Le facteur marché"
Quand tout monte ensemble, une direction domine toutes les autres.
:::

:::carte ref=K30/1 kp=MATH-302.C1:variance titre="Personne ne peut fuir tout le monde"
Une vraie question d'entretien.
:::

:::carte ref=K19/1 kp=MATH-302.C1:variance titre="Le pari sur l'écart"
Acheter l'une, vendre l'autre : seul l'écart compte.
:::

:::recap refs=K29/2,K30/2,K19/2 kp=MATH-302.C1:variance titre="Trois réflexes"
:::
