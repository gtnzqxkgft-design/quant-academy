## Sept sur dix {#S1}

:::presentation
On a des données et un modèle, avec un nombre inconnu dedans : une probabilité, un rythme, un centre. Le maximum de vraisemblance choisit la valeur qui rend les données les moins étonnantes. C'est la recette la plus utilisée en statistique, et celle qui entraîne la plupart des IA.
:::

:::objectifs
- Calculer la vraisemblance d'une valeur.
- Trouver la valeur la plus vraisemblable avec un logarithme et une dérivée.
- Reconnaître les résultats classiques : proportion, rythme, centre d'une cloche.
- Dire ce que cette recette ne garantit pas.
:::

La fusée, les pompes et le bus sont fictifs.

## La vraisemblance {#S2}

:::definition id=def-vraisemblance titre="Vraisemblance"
Pour des observations indépendantes $x_1, \dots, x_n$ et un paramètre $\theta$, la vraisemblance est la probabilité (ou la densité) des observations, vue comme une fonction de $\theta$ :
$$L(\theta) = f_\theta(x_1) \times \dots \times f_\theta(x_n).$$
L'estimateur du maximum de vraisemblance est la valeur de $\theta$ qui rend $L(\theta)$ la plus grande.
:::

Le logarithme est croissant : $L$ et $\ln L$ ont leur maximum au même endroit. On travaille presque toujours avec $\ln L$, qui est une somme.

:::attention
$L(\theta)$ n'est pas la probabilité que $\theta$ soit la bonne valeur. C'est la probabilité des données si $\theta$ était la bonne valeur.
:::

:::point id=P1 type=nombre reponse="0.144" forme=probabilite
Une fusée enchaîne réussite, réussite, échec. Quelle est la vraisemblance de $p = 0{,}6$ ?
:::

## Le sommet {#S3}

:::propriete id=prop-proportion titre="Proportion"
Pour $k$ réussites sur $n$ essais indépendants, avec $0 < k < n$, la probabilité de réussite la plus vraisemblable est $\frac{k}{n}$.
:::

:::demonstration de=prop-proportion
$\ln L(p) = k \ln p + (n - k)\ln(1 - p)$, de dérivée $\frac{k}{p} - \frac{n-k}{1-p}$. Elle s'annule quand $k(1 - p) = (n - k)p$, donc $p = \frac{k}{n}$. Elle est positive avant et négative après : c'est bien un maximum.
:::

Pour $k = 0$ ou $k = n$, la formule reste vraie : le maximum est alors au bord.

:::point id=P2 type=nombre reponse="0.75" forme=probabilite
On observe $18$ réussites sur $24$ essais. Quelle probabilité de réussite est la plus vraisemblable ?
:::

## Des durées, des cloches {#S4}

:::propriete id=prop-duree titre="Rythme d'une loi exponentielle"
Pour des durées $t_1, \dots, t_n$ de densité $\lambda e^{-\lambda t}$, de somme $T$, le rythme le plus vraisemblable est $\frac{n}{T}$.
:::

:::demonstration de=prop-duree
$\ln L(\lambda) = n \ln\lambda - \lambda T$, de dérivée $\frac{n}{\lambda} - T$. Elle est positive avant $\frac{n}{T}$, nulle en ce point et négative après.
:::

Si certains appareils marchent encore à la fin de l'essai, on ajoute leurs heures à $T$, mais $n$ ne compte que les pannes.

:::point id=P3 type=nombre reponse="0.3"
Trois pannes, après $1$, $4$ et $5$ ans. Quel rythme est le plus vraisemblable, en pannes par an ?
:::

:::propriete id=prop-cloche titre="Centre et variance d'une loi normale"
Pour des mesures $x_1, \dots, x_n$ de loi normale, le centre le plus vraisemblable est la moyenne $\bar{x}$, et la variance la plus vraisemblable est $\frac{1}{n}\sum (x_i - \bar{x})^2$.
:::

:::demonstration de=prop-cloche
À une constante près, $\ln L(\mu, v) = -\frac{n}{2}\ln v - \frac{1}{2v}\sum (x_i - \mu)^2$. Pour tout $v$, il faut rendre $\sum (x_i - \mu)^2$ la plus petite possible : sa dérivée $-2\sum (x_i - \mu)$ s'annule en $\mu = \bar{x}$. On note $S$ la somme obtenue. La dérivée selon $v$ vaut $-\frac{n}{2v} + \frac{S}{2v^2}$ : elle est positive avant $v = \frac{S}{n}$ et négative après.
:::

Cette variance divise par $n$ : elle est biaisée, mais convergente.

## Une recette plus rapide {#S5}

:::definition id=def-moments titre="Méthode des moments"
On choisit le paramètre pour lequel la moyenne du modèle est égale à la moyenne observée. S'il y a deux paramètres, on égale aussi les variances.
:::

:::exemple titre="Une attente uniforme"
Attentes : $1$, $2$ et $9$ minutes, uniformes sur $[0 ; \theta]$.

--- solution ---
Par les moments : $\frac{\theta}{2} = 4$, donc $\theta = 8$, ce qui est impossible puisqu'une attente vaut $9$. Par la vraisemblance : $L(\theta) = \frac{1}{\theta^3}$ si $\theta \geq 9$, et $0$ sinon. Elle diminue avec $\theta$ : le maximum est en $\theta = 9$.
:::

:::point id=P4 type=nombre reponse="12"
Des attentes uniformes sur $[0 ; \theta]$ ont une moyenne observée de $6$ minutes. Quel $\theta$ la méthode des moments donne-t-elle ?
:::

## Comme un quant {#S6}

:::finance sans_donnees="méthode générale, sans chiffres de marché"
Beaucoup de modèles de marché, comme ceux qui font bouger la volatilité dans le temps, s'ajustent par maximum de vraisemblance. On compare ensuite plusieurs familles de modèles sur des données qui n'ont pas servi à les ajuster.
:::

:::resume
- Vraisemblance : la probabilité des données, vue comme une fonction du paramètre.
- On prend le logarithme, on dérive, on cherche le sommet.
- Proportion : $\frac{k}{n}$. Rythme : $\frac{n}{T}$. Centre d'une cloche : la moyenne.
- Plus de données, courbe plus pointue.
- On trouve le meilleur modèle d'une famille, pas la preuve que la famille est bonne.
:::

:::references
- [mit-18-05] couvre : le maximum de vraisemblance, avec des exemples ; cours gratuit, en anglais.
- [bertsekas-tsitsiklis] couvre : l'estimation classique ; en anglais.
:::
