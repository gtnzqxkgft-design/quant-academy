## La machine au carré {#S1}

:::mission ref=K01 kp=PROB-301.C3:repartition retour=S7 titre="Un jeu presque honnête"
Une machine tire un nombre au hasard, le transforme, et ne montre que le résultat. À toi de dire si tu joues. Réponds au jugé.
--- apres ---
Transformer un nombre au hasard change sa loi. Pour la retrouver, on remonte de l'écran jusqu'au nombre tiré.
:::

:::predire ref=K02 kp=PROB-301.C3:repartition titre="Où tombent les points ?"
Imagine mille points affichés, posés sur une règle de $0$ à $1$.
--- apres ---
Pas un seul tirage n'a changé. Seule la **règle** a été déformée.
:::

## Remonter jusqu'au tirage {#S2}

:::estompe ref=K03 kp=PROB-301.C3:repartition montrer=0 titre="Une question sur Y, une réponse sur X"
**L'idée** : on ne connaît que $X$. Alors on traduit chaque question sur $Y$ en question sur $X$.
--- etape but="Traduire" ---
$X^2 \le 0{,}49$ revient à $X \le 0{,}7$.
--- etape but="Lire la probabilité" ---
$X$ est uniforme : $P(X \le 0{,}7) = 0{,}7$.
--- etape but="Écrire pour tout y" ---
$P(Y \le y) = \sqrt{y}$.
:::

:::carte ref=K04/1 kp=PROB-301.C3:repartition lire=met-repartition titre="La méthode qui marche toujours"
Écris $P(g(X) \le y)$, puis isole $X$. Tu obtiens la **fonction de répartition** de $Y$. En la dérivant, tu as sa densité.
:::

:::carte ref=K05/1 kp=PROB-301.C3:repartition titre="Quand la fonction descend"
Avec $\frac{1}{X}$, un petit $X$ donne un grand $Y$. Regarde bien de quel côté tu te trouves.
:::

:::piege ref=K06 kp=PROB-301.C3:repartition confiance=oui titre="La ligne du camarade"
Une ligne de calcul, propre et rapide. La signerais-tu ?
--- apres ---
En cas de doute, essaie **un** nombre facile, comme $X = 0$. Il tranche en deux secondes.
:::

:::recap refs=P1,K04/2,K05/2 titre="Sans regarder"
:::

## L'étirement {#S3}

:::manipuler modele=secante f="x^2" a=0.2 a_min=0 a_max=0.9 a_pas=0.1 h=0.1 h_crans=0.01,0.1 x_min=0 x_max=1 nom_x="nombre tiré" nom_y="nombre affiché" sans=derivee,formule ref=K07 kp=PROB-301.C3:densite titre="Combien de fois plus long ?"
Le taux dit combien de fois l'intervalle est étiré. Place $a$ en $0{,}8$, puis réduis $h$.
--- apres ---
L'étirement change d'un endroit à l'autre : c'est la **pente**.
:::

:::carte ref=K08/1 kp=PROB-301.C3:densite lire=prop-densite figure=etire titre="Étiré, donc moins serré"
Les mêmes points, sur plus de place : la densité est **divisée** par l'étirement.
$$f_Y(y) = \frac{f_X(x)}{\lvert g'(x) \rvert} \quad \text{avec } y = g(x)$$
:::

:::carte ref=K09 kp=PROB-301.C3:densite titre="Une densité de cinq"
Tout près de $0$, les points s'entassent, et la densité monte très haut.
:::

:::exemple ref=K11/1 kp=PROB-301.C3:densite pourquoi_apres=2 titre="Une droite qui monte"
Exemple : la densité de $X$ vaut $0{,}9$ en $x = 2$, et $Y = 3X + 1$. Tu feras ensuite une droite qui descend.
--- etape but="Trouver le point" ---
$y = 3 \times 2 + 1 = 7$.
--- etape but="Mesurer la pente" ---
La pente vaut $3$.
--- etape but="Diviser" ---
$0{,}9 / 3 = 0{,}3$ : c'est la densité de $Y$ en $7$.
:::

:::estompe ref=K10 kp=PROB-301.C3:densite montrer=0 titre="Remonter, lire, diviser"
**L'idée** : trois gestes, toujours dans cet ordre.
--- etape but="Remonter" ---
$4x + 1 = 3$ donne $x = 0{,}5$.
--- etape but="Lire" ---
$f_X(0{,}5) = 1$.
--- etape but="Diviser" ---
$1 / 4 = 0{,}25$.
:::

:::predire ref=K12 kp=PROB-301.C3:branches titre="Un carré oublie le signe"
Jusqu'ici, $X$ restait positif. Laissons-le devenir négatif.
--- apres ---
Quand plusieurs $x$ donnent le même $y$, chacun apporte sa part. On les **additionne**.
:::

:::carte ref=K13/1 kp=PROB-301.C3:branches lire=prop-branches titre="Une part par antécédent"
$$f_Y(y) = \sum_{x \,:\, g(x) = y} \frac{f_X(x)}{\lvert g'(x) \rvert}$$
Compte d'abord les $x$ possibles. Ensuite seulement, calcule.
:::

:::recap refs=P2,P3,K14/1 kp=PROB-301.C3:branches titre="Pente et antécédents"
:::

## Fabriquer du hasard {#S4}

:::predire ref=K15 kp=PROB-301.C3:simuler titre="Une seule source de hasard"
Les banques simulent des millions de prix. Pourtant, la source est toujours la même : un nombre entre $0$ et $1$.
--- apres ---
Tu connais déjà l'idée : la machine du début transformait un tirage uniforme. Cette fois, on choisit la fonction **exprès**.
:::

:::carte ref=K16 kp=PROB-301.C3:simuler lire=prop-inversion titre="La recette"
La fonction de répartition $F$ transforme une valeur en nombre entre $0$ et $1$. On la prend **à l'envers** : d'un nombre entre $0$ et $1$, on revient à une valeur.
:::

:::estompe ref=K17 kp=PROB-301.C3:simuler montrer=0 titre="Des pertes énormes, sur commande"
**L'idée** : résoudre $F(x) = u$ une fois pour toutes, puis laisser la machine tirer $u$.
--- etape but="Isoler x" ---
$\frac{1}{x} = 1 - u$, donc $x = \frac{1}{1 - u}$.
--- etape but="Un tirage banal" ---
$u = 0{,}75$ donne $4$.
--- etape but="Un tirage rare" ---
$u = 0{,}99$ donne $100$.
:::

:::carte ref=K18/1 kp=PROB-301.C3:simuler titre="Simuler une attente"
Pour la loi exponentielle de moyenne $m$, $F(x) = 1 - e^{-x/m}$. On isole $x$ : $x = -m\ln(1 - u)$.
:::

:::python kp=PROB-301.C3:simuler titre="Cent mille attentes"
```python
from math import log
from random import random, seed
seed(1)

n = 100000
total, longues = 0, 0
for essai in range(n):
    u = random()
    x = -10 * log(1 - u)
    total = total + x
    if x > 30:
        longues = longues + 1

print(round(total / n, 2))
print(round(longues / n, 3))
```
```sortie
10.04
0.051
```
--- apres ---
Moyenne visée : $10$. Part au-delà de $30$ : $e^{-3} \approx 0{,}050$. Une seule ligne de maths a suffi.
:::

:::recap refs=P4,K18/2 titre="La recette, de tête"
:::

## Deux nombres à la fois {#S5}

:::predire ref=K19 kp=PROB-301.C3:jacobien titre="Un carré étiré"
Avec deux nombres au hasard, on ne regarde plus une longueur, mais une **aire**.
--- apres ---
Même règle qu'avant : aire multipliée par $6$, densité divisée par $6$.
:::

:::estompe ref=K20 kp=PROB-301.C3:jacobien montrer=0 titre="Somme et différence"
**L'idée** : le déterminant dit combien de fois les aires grandissent.
--- etape but="Écrire la matrice" ---
$\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$, de déterminant $-2$.
--- etape but="Prendre la taille" ---
Les aires doublent.
--- etape but="Diviser" ---
$0{,}1 / 2 = 0{,}05$.
:::

:::carte ref=K21/1 kp=PROB-301.C3:jacobien lire=prop-jacobien titre="Le mot : jacobien"
Le **jacobien** $J$ est le déterminant des dérivées partielles. Près d'un point, il joue le rôle de la pente :
$$f_{U,V}(u, v) = \frac{f_{X,Y}(x, y)}{\lvert J(x, y) \rvert}$$
:::

:::carte ref=K22/1 kp=PROB-301.C3:jacobien figure=cases titre="Des cases qui grandissent"
Un angle et une distance repèrent un point aussi bien que $x$ et $y$. Mais les cases n'ont pas toutes la même taille.
:::

:::piege ref=K24 kp=PROB-301.C3:jacobien confiance=oui titre="La distance la plus fréquente"
Mille fléchettes, toutes attirées par le centre. On mesure chaque distance.
--- apres ---
Deux forces se battent : la densité baisse, la **place** augmente. Le facteur $\rho$ tient compte de la seconde.
:::

:::recap refs=P5,K21/2,K23/1 titre="Deux dimensions"
:::

## Sommes et maximums {#S6}

:::carte ref=K26 kp=PROB-301.C3:somme lire=prop-convolution titre="Toutes les façons de faire cinq"
$$f_{X+Y}(s) = \int f_X(x)\,f_Y(s - x)\,\mathrm{d}x$$
Fixe la somme, puis fais varier $x$. L'autre nombre n'a plus le choix.
:::

:::estompe ref=K27 kp=PROB-301.C3:somme montrer=0 titre="Attendre deux fois"
**L'idée** : sur la ligne $x + y = 2$, le produit des deux densités ne change pas.
--- etape but="Les bornes" ---
$x$ va de $0$ à $2$.
--- etape but="Le produit" ---
$e^{-x} \times e^{-(2 - x)} = e^{-2}$.
--- etape but="L'intégrale" ---
Hauteur $e^{-2}$, longueur $2$ : $2e^{-2}$.
:::

:::carte ref=K25/1 kp=PROB-301.C3:somme lire=prop-extremes titre="Le plus grand des deux"
Pour un maximum, pas d'intégrale : demande-toi quand **tous** sont en dessous.
:::

:::carte ref=K28/1 kp=PROB-301.C3:somme titre="La première panne"
Pour un minimum, demande-toi quand **tous** sont encore debout. Avec des lois exponentielles, les rythmes s'additionnent.
:::

:::recap refs=P6,K28/2 titre="Avant les questions d'entretien"
:::

## Comme un quant {#S7}

:::estompe ref=K29 kp=PROB-301.C3:lognormale montrer=0 titre="Du rendement au prix"
**L'idée** : le hasard est dans $X$. Pour chaque prix, demande quel $X$ l'a produit.
--- etape but="Le prix de départ" ---
$100\,e^X \le 100$ revient à $X \le 0$ : une chance sur deux.
--- etape but="Un prix plus haut" ---
$\ln(1{,}22) \approx 0{,}2$.
--- etape but="La chance de le dépasser" ---
$1 - 0{,}84 = 0{,}16$.
:::

:::carte ref=K33/1 kp=PROB-301.C3:lognormale titre="Compter en écarts-types"
Un prix, puis son logarithme, puis un nombre d'écarts-types. Ce chemin mène au prix des options.
:::

:::piege ref=K34 kp=PROB-301.C3:lognormale confiance=oui titre="Autant de hauts que de bas ?"
La même chance de monter que de descendre. Et la moyenne ?
--- apres ---
La moyenne des images n'est pas l'image de la moyenne. Tu retrouveras cette idée dans tout le reste du parcours.
:::

:::carte ref=K30 kp=PROB-301.C3:simuler titre="Question d'entretien, un"
Une question courte, posée debout. Commence par écrire $P(-\ln X > t)$.
:::

:::carte ref=K31 kp=PROB-301.C3:somme titre="Question d'entretien, deux"
Tu connais déjà la fonction de répartition. Dérive-la, puis fais la moyenne.
:::

:::carte ref=K32 kp=PROB-301.C3:simuler titre="Question d'entretien, trois"
La plus élégante des trois. Elle tient en une ligne.
:::
