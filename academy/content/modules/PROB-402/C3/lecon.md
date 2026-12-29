## Le départ finit-il par s'effacer ? {#S1}

:::presentation
Laisse tourner une chaîne très longtemps : souvent, elle oublie d'où elle vient. Ce chapitre montre comment trouver cet équilibre, ce qu'il signifie en jours et en euros, et dans quels cas on ne le rejoint jamais.
:::

:::objectifs
- Vérifier qu'une loi est stationnaire.
- La calculer par les départs et les arrivées.
- L'interpréter comme une part du temps.
- Dire si la chaîne la rejoint, et à quelle vitesse.
:::

## L'équilibre {#S2}

:::definition id=def-stationnaire titre="Loi stationnaire"
Une loi $\pi$ telle que $\pi P = \pi$ : après un pas, elle est la même. Chaque individu continue de bouger, mais dans chaque état, les arrivées compensent les départs.
:::

:::exemple titre="Vérifier en un pas"
Lignes : $(0{,}7 \,; 0{,}3)$ et $(0{,}6 \,; 0{,}4)$. La loi $(0{,}5 \,; 0{,}5)$ est-elle stationnaire ?

--- solution ---

Premier état demain : $0{,}5 \times 0{,}7 + 0{,}5 \times 0{,}6 = 0{,}65$. Elle a bougé : non.
:::

:::point id=P1 type=nombre reponse="60"
Régime stationnaire : 500 clients sont actifs, et 12 % d'entre eux deviennent inactifs chaque mois. Combien d'inactifs redeviennent actifs chaque mois, en moyenne ?
:::

## Le calculer {#S3}

:::propriete id=prop-deux titre="Deux états"
On quitte l'état 1 avec probabilité $a$, l'état 2 avec probabilité $b$. Alors :

$$\pi_1 = \frac{b}{a + b} \qquad \pi_2 = \frac{a}{a + b}$$
:::

:::demonstration de=prop-deux
À l'équilibre, les passages de 1 vers 2 compensent ceux de 2 vers 1 : $\pi_1 a = \pi_2 b$. Comme $\pi_2 = 1 - \pi_1$, on obtient $\pi_1 (a + b) = b$.
:::

:::methode titre="Plusieurs états"
1. Écrire $\pi P = \pi$, une équation par colonne.
2. En retirer une : elle répète les autres.
3. Ajouter : la somme des probabilités vaut 1.
4. Résoudre, puis vérifier en avançant d'un pas.
:::

:::propriete id=prop-vp titre="Valeur propre 1"
$\pi$ est un vecteur propre à gauche de $P$, pour la valeur propre 1. Une matrice de transition possède toujours cette valeur propre, car chaque ligne fait 1.
:::

:::point id=P2 type=nombre reponse="0.4" forme=probabilite
On quitte l'état 1 avec probabilité 0,3 et l'état 2 avec probabilité 0,2. Quelle est la probabilité stationnaire de l'état 1 ?
:::

## Ce qu'elle raconte {#S4}

:::propriete id=prop-temps titre="Part du temps"
Dans une chaîne irréductible, la part du temps passée dans l'état $i$ tend vers $\pi_i$. L'écart moyen entre deux visites vaut $\dfrac{1}{\pi_i}$.
:::

:::point id=P3 type=nombre reponse="8"
Un état a une probabilité stationnaire de 0,125. Combien de pas, en moyenne, entre deux visites ?
:::

## Y arrive-t-on toujours ? {#S5}

:::propriete id=prop-converge titre="Convergence"
Si une chaîne finie est irréductible et de période 1, sa loi tend vers $\pi$, quel que soit le départ.
- Période supérieure à 1 : la loi oscille.
- Plusieurs classes fermées : l'arrivée dépend du départ.
:::

:::propriete id=prop-vitesse titre="Vitesse, avec deux états"
À chaque pas, l'écart à l'équilibre est multiplié par $1 - a - b$. C'est l'autre valeur propre de $P$.
:::

:::demonstration de=prop-vitesse
Soit $x$ la probabilité d'être en 1. Au pas suivant : $x(1 - a) + (1 - x) b = b + (1 - a - b) x$. À l'équilibre, $\pi_1 = b + (1 - a - b) \pi_1$. En retirant la seconde égalité à la première, l'écart $x - \pi_1$ est multiplié par $1 - a - b$.
:::

:::point id=P4 type=nombre reponse="0,5"
On quitte l'état 1 avec probabilité 0,2 et l'état 2 avec probabilité 0,3. Par combien l'écart à l'équilibre est-il multiplié à chaque pas ?
:::

## Comme un quant {#S6}

:::exemple titre="Des durées vers une part, exemple fictif"
Un épisode calme dure en moyenne 60 jours, un épisode agité 20. Quelle part du temps le marché est-il agité ?

--- solution ---

Un cycle dure 80 jours, dont 20 agités : 25 %. On retrouve la formule, avec $a = 1/60$ et $b = 1/20$.
:::

:::attention
Une loi stationnaire estimée sur peu de passages est très fragile. Compte les passages observés, pas les jours.
:::

## Récapitulatif {#S7}

:::resume
- Stationnaire : la loi ne change pas après un pas.
- Autant d'arrivées que de départs dans chaque état.
- Deux états : $\pi_1 = b / (a + b)$.
- Part du temps : $\pi$ ; écart entre visites : $1 / \pi$.
- Une classe et période 1 : on la rejoint toujours.
:::

:::references
- [mit-6-041] couvre : comportement à long terme, équations d'équilibre, chaînes en file.
- [bertsekas-tsitsiklis] couvre : loi stationnaire et théorème de convergence ; ouvrage non ouvert.
:::
