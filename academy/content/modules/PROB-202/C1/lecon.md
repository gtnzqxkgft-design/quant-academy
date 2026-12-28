## Douze bons mois {#S1}

:::presentation
En probabilités, on connaît la loi et l'on prévoit les données. En statistique, on part des données et l'on cherche la loi. Première question : quand on calcule une moyenne sur quelques valeurs, de combien le hasard a-t-il pu la déplacer ?
:::

:::objectifs
- Distinguer la population, l'échantillon et l'estimation.
- Calculer l'erreur-type d'une moyenne et d'une proportion.
- Comparer un résultat à ce que le hasard produit seul.
- Reconnaître des données qui se répètent sans rien apprendre.
:::

Aurélis est un fonds fictif.

## Ce qu'on voit, ce qu'on cherche {#S2}

:::definition id=def-echantillon titre="Échantillon et statistique"
La population est l'ensemble dont on veut parler. Un échantillon $X_1, \dots, X_n$ est une suite de variables indépendantes, toutes de la loi de la population. Une statistique est un nombre calculé à partir de l'échantillon, par exemple $\bar{X} = \frac{1}{n}\sum X_i$. Avant de tirer l'échantillon, c'est une variable aléatoire.
:::

:::attention
Ces formules supposent un tirage au hasard. Un échantillon qui ne garde que les fonds encore ouverts, ou que les coureurs d'un marathon, reste trompeur quelle que soit sa taille.
:::

## L'erreur-type {#S3}

:::propriete id=prop-erreur titre="Espérance et erreur-type de la moyenne"
Pour un échantillon indépendant de moyenne $\mu$ et de variance $\sigma^2$, $E(\bar{X}) = \mu$ et $V(\bar{X}) = \frac{\sigma^2}{n}$. L'écart-type de $\bar{X}$, appelé erreur-type, vaut $\frac{\sigma}{\sqrt{n}}$.
:::

:::demonstration de=prop-erreur
Par linéarité, $E(\bar{X}) = \frac1n \sum E(X_i) = \frac{n\mu}{n} = \mu$. Les variables étant indépendantes, les variances s'ajoutent : $V\left(\sum X_i\right) = n\sigma^2$. Diviser par $n$ divise la variance par $n^2$, donc $V(\bar{X}) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n}$.
:::

:::point id=P1 type=nombre reponse="2" unite="%"
Les mois d'un fonds ont un écart-type de $6$ %. On en a $9$, indépendants. Quelle est l'erreur-type de leur moyenne, en % ?
:::

## Talent ou hasard ? {#S4}

:::methode titre="Comparer au hasard"
1. Supposer qu'il ne se passe rien : talent nul, machine bien réglée.
2. Calculer l'erreur-type.
3. Compter à combien d'erreurs-types se trouve le résultat observé : $z = \frac{\bar{x} - \mu_0}{\sigma / \sqrt{n}}$.
4. Lire la probabilité de faire au moins aussi bien par hasard, avec l'approximation normale.
5. Demander combien d'autres essais ont été faits.
:::

:::attention
La probabilité obtenue est calculée **en supposant** l'absence de talent. Elle ne donne pas la probabilité que le gérant ait du talent.
:::

:::point id=P2 type=nombre reponse="100"
L'écart-type d'une mesure est de $5$. Combien de mesures indépendantes faut-il pour une erreur-type de $0{,}5$ ?
:::

## Compter des oui et des non {#S5}

:::propriete id=prop-proportion titre="Erreur-type d'une proportion"
Si chaque réponse vaut $1$ avec la probabilité $p$ et $0$ sinon, la proportion observée sur $n$ réponses indépendantes a pour espérance $p$ et pour erreur-type $\sqrt{\frac{p(1-p)}{n}}$.
:::

:::demonstration de=prop-proportion
Une réponse a pour espérance $p$ et pour variance $p(1-p)$. La proportion est la moyenne des $n$ réponses : on applique la propriété précédente avec $\sigma^2 = p(1-p)$.
:::

La taille de la population n'apparaît pas dans cette formule. Elle ne compte que si l'on interroge une part importante de la population.

:::point id=P3 type=nombre reponse="0.025"
La vraie proportion est de $0{,}5$, et l'on interroge $400$ personnes. Quelle est l'erreur-type de la proportion observée ?
:::

## Beaucoup de données, peu d'informations {#S6}

:::exemple titre="Un an de jours, ou un an tout court"
Les rendements quotidiens d'un fonds sont indépendants, d'écart-type $1$ %. On observe une année de $256$ jours. Quelle est l'erreur-type sur le rendement annuel moyen ?

--- solution ---
Pour un jour, l'erreur-type est $\frac{1}{\sqrt{256}} = \frac{1}{16}$ %. Sur une année, on multiplie par $256$ : $16$ %. Or l'écart-type d'une année vaut $1 \times \sqrt{256} = 16$ %. Découper l'année en jours n'a donc rien apporté pour mesurer la moyenne ; seule la durée compte.
:::

Pour deux moyennes indépendantes, les variances s'ajoutent : l'erreur-type de la différence est $\sqrt{e_1^2 + e_2^2}$.

:::point id=P4 type=nombre reponse="25" unite="ans"
Un placement bouge de $20$ % par an. Combien d'années faut-il pour connaître son rendement moyen avec une erreur-type de $4$ % ?
:::

## Comme un quant {#S7}

:::finance sans_donnees="fonds fictif, pour montrer le geste"
Un fonds qui bouge de $16$ % par an demande $64$ ans pour connaître son rendement moyen à $2$ % près, en erreur-type. C'est pourquoi les professionnels regardent aussi la méthode du gérant, et pas seulement son historique.
:::

:::resume
- Une moyenne calculée sur des données est elle-même un nombre au hasard.
- Erreur-type : $\frac{\sigma}{\sqrt{n}}$. Deux fois plus précis, quatre fois plus de données.
- La taille ne corrige pas un mauvais choix d'échantillon.
- On compare un résultat à ce que ferait le hasard seul.
- Des données qui se copient ne comptent qu'une fois.
:::

:::references
- [mit-18-05] couvre : l'échantillonnage et les statistiques ; cours gratuit, en anglais.
- [cfa-programme] couvre : l'erreur-type et les biais d'échantillon en finance.
:::
