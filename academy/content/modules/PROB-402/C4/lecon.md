## Tout, ou rien {#S1}

:::presentation
Une entreprise finira-t-elle rachetée ou en défaut ? Un joueur, riche ou ruiné ? Et dans combien de temps ? Une seule idée suffit : regarder où mène le premier pas, puis recommencer.
:::

:::objectifs
- Écrire une équation par état de passage.
- Calculer une probabilité de ruine.
- Calculer un temps moyen, avec ou sans retours.
:::

## Un pas, puis on recommence {#S2}

:::methode titre="Les probabilités d'absorption"
1. Nommer $h$ la probabilité de finir dans l'état voulu.
2. $h = 1$ dans cet état, $h = 0$ dans les autres états sans sortie.
3. Ailleurs, $h$ est la moyenne des $h$ des états suivants, pondérée par les probabilités du premier pas.
4. Résoudre.
:::

:::propriete id=met-pas titre="Équation du premier pas"
Pour un état de passage $i$ :

$$h_i = \sum_j P_{ij} \, h_j$$
:::

:::demonstration de=met-pas
On sépare selon le premier pas. Arrivé en $j$, la chaîne repart sans mémoire : la probabilité de finir au bon endroit est alors $h_j$. On additionne sur tous les $j$, chacun avec sa probabilité $P_{ij}$.
:::

:::point id=P1 type=nombre reponse="0.2" forme=probabilite
Chaque année, une entreprise fait défaut avec probabilité 0,1, est sauvée pour toujours avec probabilité 0,4, sinon rien ne change. Probabilité de finir en défaut ?
:::

## La ruine du joueur {#S3}

:::propriete id=prop-ruine titre="Pièce équitable"
Avec $a$ euros et un objectif de $n$ euros, la probabilité d'atteindre l'objectif avant la ruine vaut $\dfrac{a}{n}$.
:::

:::demonstration de=prop-ruine
$h_0 = 0$, $h_n = 1$, et chaque valeur est la moyenne de ses deux voisines. Une suite où chaque terme est la moyenne de ses voisins augmente toujours du même pas : c'est une ligne droite de 0 à 1, donc $h_a = a / n$.
:::

:::propriete id=prop-biais titre="Pièce truquée"
Si la chance de perdre vaut $\rho$ fois celle de gagner, avec $\rho \neq 1$, la probabilité vaut $\dfrac{\rho^a - 1}{\rho^n - 1}$.
:::

:::point id=P2 type=nombre reponse="0.25" forme=probabilite
Pièce équitable, 1 € par manche. Tu as 15 € et tu vises 60 €. Probabilité de réussir ?
:::

## Combien de temps ? {#S4}

:::propriete id=prop-attente titre="Attente simple"
Un événement de probabilité $a$ à chaque pas arrive en moyenne après $\dfrac{1}{a}$ pas. Les durées d'étapes successives s'additionnent.
:::

:::attention
La moyenne n'est pas un cas typique. Avec 5 % de risque par an, l'attente moyenne est de 20 ans, mais près de deux entreprises sur trois font défaut avant.
:::

:::point id=P3 type=nombre reponse="25"
Chaque jour, un événement arrive avec probabilité 0,04. Combien de jours faut-il attendre, en moyenne ?
:::

## Avec des retours en arrière {#S5}

:::propriete id=met-temps titre="Équation d'un temps moyen"
$m = 0$ à l'arrivée. Ailleurs, on compte le pas que l'on fait, puis le temps qui reste :

$$m_i = 1 + \sum_j P_{ij} \, m_j$$
:::

:::exemple titre="Un détour possible"
On reste avec probabilité 0,2, on finit avec probabilité 0,6, sinon on fait un détour de 3 pas, qui termine. Combien de pas en moyenne ?

--- solution ---

$m = 1 + 0{,}2 m + 0{,}2 \times 3$, donc $0{,}8 m = 1{,}6$ et $m = 2$.
:::

:::point id=P4 type=nombre reponse="7,5"
Chaque mois, on reste en A avec probabilité 0,6. Sinon, on passe en B, d'où il reste en moyenne 5 mois. Combien de mois en moyenne depuis A ?
:::

## Comme en entretien {#S6}

:::exemple titre="Pile, puis face"
Combien de lancers en moyenne avant de voir la suite « pile, face » ?

--- solution ---

On attend un premier pile : 2 lancers. Puis on attend un premier face : 2 lancers. En tout, 4. Un nouveau pile entre-temps ne fait rien perdre, contrairement à « pile, pile ».
:::

## Récapitulatif {#S7}

:::resume
- Premier pas : une équation par état de passage.
- Bords : 1 dans l'état voulu, 0 dans les autres.
- Pièce équitable : $a / n$.
- Attente simple : $1 / a$ pas.
- Temps moyen : 1, plus la moyenne de ce qui reste.
:::

:::references
- [mit-6-041] couvre : probabilités d'absorption et temps moyen avant absorption.
- [bertsekas-tsitsiklis] couvre : les mêmes notions et la ruine du joueur ; ouvrage non ouvert.
:::
