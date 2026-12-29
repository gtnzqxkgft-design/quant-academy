## Une fois sur cent {#S1}

:::presentation
Un résultat est-il du talent ou de la chance ? Un test répond ainsi : on suppose qu'il n'y a que du hasard, et l'on mesure si le résultat est étonnant. Ce chapitre apprend à faire ce calcul, et surtout à ne pas se laisser tromper quand quelqu'un a essayé cent fois.
:::

:::objectifs
- Calculer un écart réduit et lire une p-valeur.
- Tester une moyenne quand l'écart-type est estimé.
- Distinguer fausse alerte et oubli.
- Corriger un seuil quand on a fait beaucoup d'essais.
- Séparer un effet significatif et un effet important.
:::

Le fonds Aurélis, les machines et les stratégies de ce chapitre sont fictifs.

## La p-valeur {#S2}

:::definition id=def-pvaleur titre="Hypothèse nulle et p-valeur"
L'hypothèse nulle $H_0$ dit qu'il ne se passe rien : « il devine », « la machine est bien réglée ». La p-valeur est la probabilité, si $H_0$ est vraie, d'obtenir un résultat au moins aussi éloigné que celui observé. On rejette $H_0$ quand la p-valeur est sous un seuil $\alpha$ choisi à l'avance.
:::

Pour une moyenne, avec un écart-type connu, on calcule $z = \frac{\bar{X} - \mu_0}{\sigma/\sqrt{n}}$. Au seuil de $5$ %, on rejette quand $z$ dépasse $1{,}96$ ou passe sous $-1{,}96$.

:::attention
La p-valeur n'est pas la probabilité que $H_0$ soit vraie. Et ne pas rejeter $H_0$ ne la démontre pas.
:::

:::point id=P1 type=nombre reponse="2"
Valeur attendue : $50$. Moyenne observée : $52$, sur $100$ mesures, avec un écart-type connu de $10$. Que vaut $z$ ?
:::

## Avec un écart-type estimé {#S3}

:::propriete id=prop-t titre="Test de Student"
Pour des mesures normales indépendantes, si la vraie moyenne est $\mu_0$, alors $t = \frac{\bar{X} - \mu_0}{S/\sqrt{n}}$ suit une loi de Student à $n - 1$ degrés de liberté. On rejette $H_0$ quand $t$ sort de l'intervalle donné par la table. Ce résultat est admis.
:::

:::propriete id=prop-lien titre="Test et intervalle"
Le test au seuil de $5$ % rejette $\mu_0$ si et seulement si $\mu_0$ est hors de l'intervalle de confiance à $95$ %.
:::

:::demonstration de=prop-lien
Notons $q$ le nombre de la table. On ne rejette pas quand $-q \leq \frac{\bar{X} - \mu_0}{S/\sqrt{n}} \leq q$, ce qui équivaut à $\bar{X} - q\frac{S}{\sqrt{n}} \leq \mu_0 \leq \bar{X} + q\frac{S}{\sqrt{n}}$ : c'est l'intervalle de confiance.
:::

Pour un rendement annuel moyen comparé à zéro, $t = \frac{\bar{X}}{S}\sqrt{n}$ : c'est le ratio de Sharpe, multiplié par la racine du nombre d'années (quand le taux sans risque est nul).

:::point id=P2 type=nombre reponse="2"
Moyenne $4$, écart-type estimé $12$, $36$ mesures. Que vaut $t$ pour l'hypothèse « moyenne nulle » ?
:::

## Deux façons de se tromper {#S4}

:::definition id=def-erreurs titre="Erreurs et puissance"
Erreur de première espèce : rejeter $H_0$ alors qu'elle est vraie, avec une probabilité $\alpha$. Erreur de seconde espèce : ne pas la rejeter alors qu'elle est fausse. La puissance est la probabilité de rejeter $H_0$ quand elle est fausse ; elle augmente avec le nombre de données et avec la taille de l'effet.
:::

## Cent essais {#S5}

:::propriete id=prop-bonferroni titre="Correction de Bonferroni"
Si l'on fait $n$ tests au seuil $\frac{\alpha}{n}$ chacun, la probabilité d'avoir au moins une fausse alerte est au plus $\alpha$.
:::

:::demonstration de=prop-bonferroni
La probabilité d'une réunion d'événements est au plus la somme de leurs probabilités : au plus $n \times \frac{\alpha}{n} = \alpha$. Aucune hypothèse d'indépendance n'est nécessaire.
:::

:::point id=P3 type=nombre reponse="3"
On teste $300$ idées sans aucune valeur, au seuil de $1$ %. Combien paraissent significatives, en moyenne ?
:::

:::point id=P4 type=nombre reponse="0.25" unite="%"
On fait $20$ essais, avec un seuil global de $5$ %. Quel seuil Bonferroni donne-t-il à chacun, en % ?
:::

## Comme un quant {#S6}

:::finance sans_donnees="stratégies fictives, pour montrer le geste"
Avant de croire une stratégie, un quant pose trois questions : combien d'essais avant celle-ci, quel résultat sur des données jamais regardées, et combien reste-t-il après les frais ? Une idée écrite avant de voir les données vaut mieux qu'une courbe choisie parmi mille.
:::

:::resume
- p-valeur : rareté du résultat, si rien ne se passe.
- $z$ ou $t$ : l'écart, compté en erreurs-types.
- Non significatif ne veut pas dire « pas d'effet ».
- Beaucoup d'essais : on partage le seuil, ou l'on prend des données neuves.
- Significatif ne veut pas dire important : compte après les frais.
:::

:::references
- [mit-18-05] couvre : les tests d'hypothèse, la p-valeur et ses pièges ; cours gratuit, en anglais.
- [bertsekas-tsitsiklis] couvre : les tests d'hypothèse ; en anglais.
:::
