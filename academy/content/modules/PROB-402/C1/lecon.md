## Impossible en un an, et en deux ? {#S1}

:::presentation
Une note de crédit, un régime de marché, un client qui part et revient : beaucoup de choses passent d'un état à un autre, au hasard. Ce chapitre range ces passages dans un tableau, puis s'en sert pour prévoir plusieurs étapes d'avance.
:::

:::objectifs
- Écrire et vérifier une matrice de transition.
- Calculer la loi de l'étape suivante.
- Calculer la probabilité d'un trajet.
- Calculer une probabilité en plusieurs étapes.
:::

:::definition id=def-markov titre="Propriété de Markov"
Une suite d'états est une **chaîne de Markov** si la loi de l'état suivant ne dépend que de l'état présent, et pas du chemin suivi pour y arriver.
:::

## Un tableau de départs et d'arrivées {#S2}

:::definition id=def-matrice titre="Matrice de transition"
Un tableau carré $P$. La case de la ligne $i$ et de la colonne $j$ est la probabilité de passer de $i$ à $j$ en un pas.
- Aucun nombre négatif.
- Chaque **ligne** fait 1.
- Les colonnes, elles, sont libres.
:::

:::exemple titre="Estimer une ligne"
Sur 400 passages dans un état, 300 sont suivis d'un séjour, 80 d'un départ vers le voisin, 20 d'une sortie. Quelle est la ligne ?

--- solution ---

$300 \div 400 = 0{,}75$, puis $0{,}2$, puis $0{,}05$. Le total fait 1.
:::

:::point id=P1 type=nombre reponse="0.2" forme=probabilite
Une ligne d'une matrice de transition contient 0,7, puis 0,1, puis un nombre caché. Lequel ?
:::

## Une étape de plus {#S3}

:::propriete id=prop-loi titre="Loi de l'étape suivante"
La loi du jour s'écrit en ligne : $(a \,; b)$. La loi de demain est le produit de cette ligne par la matrice. Pour chaque état d'arrivée, on additionne sur tous les départs.
:::

:::exemple titre="Un produit à la main"
Loi du jour : $(0{,}5 \,; 0{,}5)$. Lignes : $(0{,}6 \,; 0{,}4)$ et $(0{,}1 \,; 0{,}9)$. Loi de demain ?

--- solution ---

Premier état : $0{,}5 \times 0{,}6 + 0{,}5 \times 0{,}1 = 0{,}35$. Second état : $0{,}65$.
:::

:::point id=P2 type=nombre reponse="0.32" forme=probabilite
Loi du jour : 0,4 dans l'état 1 et 0,6 dans l'état 2. On reste en 1 avec probabilité 0,5. On passe de 2 à 1 avec probabilité 0,2. Quelle est la probabilité d'être en 1 demain ?
:::

## Un trajet {#S4}

:::propriete id=prop-trajet titre="Probabilité d'un trajet"
On multiplie les probabilités de chaque pas, en changeant de ligne à chaque changement d'état.
:::

:::attention
Une longue série calme ne rend pas l'agitation plus probable demain. Dans une chaîne de Markov, seul l'état d'aujourd'hui compte.
:::

:::point id=P3 type=nombre reponse="0.08" forme=probabilite
Trois pas de probabilités 0,8, puis 0,2, puis 0,5. Quelle est la probabilité du trajet ?
:::

## Plusieurs étapes {#S5}

:::propriete id=prop-ck titre="Équations de Chapman-Kolmogorov"
La matrice des probabilités en $n$ pas est la puissance $P^n$. Et pour deux durées $m$ et $n$ :

$$P^{m+n} = P^m \times P^n$$

On additionne sur tous les états possibles à l'étape intermédiaire.
:::

:::demonstration de=prop-ck
Pour aller de $i$ à $j$ en $m + n$ pas, on est forcément dans un état $k$ après $m$ pas. La probabilité de passer par $k$ est celle d'aller de $i$ à $k$ en $m$ pas, multipliée par celle d'aller de $k$ à $j$ en $n$ pas : la seconde ne dépend pas du début du chemin, par la propriété de Markov. En additionnant sur $k$, on obtient la règle du produit de matrices.
:::

:::methode titre="Calculer en plusieurs pas"
1. Choisir une étape intermédiaire.
2. Lister les états possibles à cette étape.
3. Multiplier les deux morceaux de chaque trajet.
4. Additionner.
:::

:::point id=P4 type=nombre reponse="0.55" forme=probabilite
On reste dans l'état 1 avec probabilité 0,5. De l'état 2, on revient en 1 avec probabilité 0,6. Partant de 1, quelle est la probabilité d'être en 1 deux pas plus tard ?
:::

## Comme un quant {#S6}

:::exemple titre="Une matrice de notes, exemple fictif"
Notes A, B, D. Lignes : A $(0{,}95 \,; 0{,}05 \,; 0)$, B $(0{,}1 \,; 0{,}7 \,; 0{,}2)$, D $(0 \,; 0 \,; 1)$. Probabilité qu'une A soit en défaut dans deux ans ?

--- solution ---

Par A : $0{,}95 \times 0 = 0$. Par B : $0{,}05 \times 0{,}2 = 0{,}01$. Par D : $0 \times 1 = 0$. Au total, 0,01.
:::

## Récapitulatif {#S7}

:::resume
- Demain ne dépend que d'aujourd'hui.
- Ligne : départ. Colonne : arrivée. Chaque ligne fait 1.
- Un trajet : on multiplie ses pas.
- Plusieurs trajets : on additionne.
- En $n$ pas : la matrice $P^n$.
:::

:::references
- [mit-6-041] couvre : chaînes de Markov à états finis, matrice de transition, probabilités en plusieurs étapes.
- [bertsekas-tsitsiklis] couvre : le chapitre sur les chaînes de Markov ; ouvrage non ouvert.
:::
