## Trois grammes de trop {#S1}

:::presentation
Tout varie : un poids, un trajet, des ventes. Une carte de contrôle sépare la variation de tous les jours de celle qui a une raison. Elle sert donc à deux choses : agir quand il le faut, et laisser tranquille ce qui va bien. L'idée vaut pour une machine comme pour un standard ou un tableau de bord. Les relevés sont des exemples fictifs.
:::

:::objectifs
- Mesurer la variation habituelle avec un écart-type.
- Calculer les limites d'une carte de contrôle.
- Reconnaître un point hors limites et une série étrange.
- Dire quand agir, et quand ne pas toucher au réglage.
:::

## Ce qui varie toujours {#S2}

:::definition id=def-ecart-type titre="Écart-type des relevés"
Pour $n$ relevés $x_1, \dots, x_n$ de moyenne $m$ :

$$s = \sqrt{\frac{(x_1 - m)^2 + \dots + (x_n - m)^2}{n}}$$

Il mesure de combien les relevés s'éloignent d'habitude de leur moyenne. Un relevé $x$ est à $(x - m)/s$ écarts-types de la moyenne.
:::

:::attention
Quand on estime l'écart-type d'une machine avec peu de relevés, on divise souvent par $n - 1$ au lieu de $n$. Avec plus de vingt relevés, la différence est petite. Ici, on garde $n$.
:::

:::point id=P1 type=nombre reponse="2.5"
La moyenne est de 50 mm, l'écart-type de 2 mm. Un relevé donne 55 mm. À combien d'écarts-types de la moyenne est-il ?
:::

## Tracer les limites {#S3}

:::definition id=def-carte titre="Carte de contrôle"
Des relevés dans l'ordre du temps, avec trois traits : la moyenne $m$ au centre, une limite haute $m + 3s$ et une limite basse $m - 3s$. On les calcule sur une période calme, puis on les garde pour la suite.
:::

:::propriete id=prop-limites titre="Quel écart-type utiliser"
Pour une pièce seule : $s$. Pour la moyenne de $n$ pièces : $s / \sqrt{n}$. Pour un taux $t$ mesuré sur $n$ pièces : $\sqrt{t(1 - t)/n}$.
:::

:::attention
Une limite de contrôle dit ce que la machine fait. Une tolérance dit ce que le client accepte. On n'écrit pas l'une à la place de l'autre.
:::

:::point id=P2 type=nombre reponse="92"
La moyenne est de 80, l'écart-type de 4. Où est la limite haute, à trois écarts-types ?
:::

## Lire la carte {#S4}

:::methode titre="Deux lectures"
1. **Point par point** : un relevé hors des limites est un signal.
2. **En suivant la ligne** : huit relevés de suite du même côté du centre, ou une montée régulière, sont aussi un signal, même dans les limites.
:::

:::propriete id=prop-fausses-alertes titre="Fausses alertes"
Si les relevés suivent une loi normale et que rien n'a changé, un relevé sort des limites à trois écarts-types avec une probabilité d'environ 0,27 %. Cela fait une fausse alerte tous les 370 relevés en moyenne. À deux écarts-types, c'est environ une sur vingt.
:::

:::point id=P3 type=nombre reponse="37" unite="jours"
Une fausse alerte arrive tous les 370 relevés en moyenne. Tu fais 10 relevés par jour. Tous les combien de jours en attends-tu une ?
:::

## Agir, ou ne pas toucher {#S5}

:::propriete id=prop-correction titre="Corriger un hasard l'agrandit"
Une machine bien réglée varie avec un écart-type $s$. Si, après chaque relevé, on déplace le réglage de l'écart opposé, le relevé suivant contient deux hasards indépendants : le sien et celui qu'on a corrigé. L'écart-type devient

$$\sqrt{s^2 + s^2} = s\sqrt{2}$$
:::

:::methode titre="Quand un point sort"
1. Note l'heure, le lot, la personne, la température. Tout de suite.
2. Mets de côté ce qui a été fait depuis le relevé d'avant.
3. Cherche ce qui a changé. Corrige cette cause, pas seulement le réglage.
4. Sans signal, ne touche à rien.
:::

:::point id=P4 type=nombre reponse="0" unite="g"
Le réglage vise 100 g. Les limites sont 94 et 106. Un relevé tombe à 103. De combien de grammes corriges-tu le réglage ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Les retards ont augmenté de 5 % ce mois-ci. Que faites-vous ? »"
On montre qu'on sait attendre, et qu'on sait aussi réagir.

--- solution ---

« Je regarde d'abord les vingt-quatre derniers mois. Si les retards bougent souvent de 8 % d'un mois à l'autre, 5 % ne m'apprend rien : je continue à suivre. S'ils bougent de 1 %, c'est un signal, et je cherche ce qui a changé ce mois-là. Dans les deux cas, je ne convoque personne avant d'avoir regardé la courbe. Ma limite : si le niveau habituel est déjà mauvais, une courbe calme ne suffit pas. Il faut alors changer la façon de travailler. »
:::

## Récapitulatif {#S7}

:::resume
- Tout varie. On mesure d'abord de combien, d'habitude.
- Limites de contrôle : la moyenne, plus ou moins trois écarts-types.
- Un point dehors ou une série étrange sont des signaux.
- Corriger un hasard ajoute du hasard.
- Une carte calme dit « stable ». Elle ne dit pas « bon ».
:::

:::references
- [nist-cartes-controle] couvre : la construction et la lecture des cartes de contrôle. En anglais.
- [mit-16-660j] couvre : l'amélioration d'un système de production ou de service. En anglais.
- [openclassrooms-amelioration] couvre : les méthodes d'amélioration continue. En français.
:::
