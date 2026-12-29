## La part du marché {#S1}

:::presentation
Quand le marché monte, presque tout monte. Pour savoir ce qu'une action ou un fonds a vraiment de particulier, on retire la part du marché avec une droite. Sa pente est le bêta, sa hauteur est l'alpha.
:::

:::objectifs
- Estimer bêta et alpha d'une action.
- Séparer le risque de marché du risque spécifique.
- Dire si un bêta ou un alpha estimé est fiable.
- Calculer une couverture avec des contrats sur indice.
:::

## Une droite dans un nuage {#S2}

:::definition id=def-modele titre="Modèle de marché"
Chaque période :

$$y = \alpha + \beta x + \varepsilon$$

$x$ est le rendement du marché et $y$ celui de l'action, tous deux au-dessus du taux sans risque. $\varepsilon$ est la surprise propre à l'action, nulle en moyenne.
:::

:::propriete id=prop-beta titre="Bêta des moindres carrés"
La droite qui rend la somme des carrés des écarts la plus petite a pour pente et hauteur :

$$\beta = \frac{\mathrm{Cov}(x, y)}{\mathrm{Var}(x)} \qquad \alpha = \bar{y} - \beta \bar{x}$$
:::

:::demonstration de=prop-beta
On cherche $\alpha$ et $\beta$ qui minimisent $\sum (y - \alpha - \beta x)^2$. La dérivée par rapport à $\alpha$ est nulle quand $\sum (y - \alpha - \beta x) = 0$, donc $\alpha = \bar{y} - \beta \bar{x}$. On remplace, et on dérive par rapport à $\beta$ : $\sum (x - \bar{x})\left((y - \bar{y}) - \beta (x - \bar{x})\right) = 0$. D'où $\beta$, rapport de la covariance à la variance.
:::

:::point id=P1 type=nombre reponse="1,5"
Covariance avec le marché : 6. Variance du marché : 4. Bêta ?
:::

## Deux sortes de risque {#S3}

:::propriete id=prop-variance titre="Découper une variance"
Comme $\varepsilon$ n'est pas corrélé au marché :

$$\mathrm{Var}(y) = \beta^2 \, \mathrm{Var}(x) + \mathrm{Var}(\varepsilon)$$

Le premier terme est le risque **de marché**, le second le risque **spécifique**. Le $R^2$ est la part du premier dans le total.
:::

Le risque spécifique de $n$ titres sans lien fond comme $1 / \sqrt{n}$. Celui du marché ne fond pas.

:::point id=P2 type=nombre reponse="10" unite=%
Volatilité due au marché : 8 %. Volatilité spécifique : 6 %. Volatilité totale, en % ?
:::

## Peut-on s'y fier ? {#S4}

:::definition id=def-erreur titre="Précision d'un bêta et d'un alpha"
Un bêta est estimé avec une erreur type. On garde deux erreurs types de chaque côté.

Pour un alpha annuel, l'erreur type vaut environ la volatilité spécifique divisée par $\sqrt{n}$, avec $n$ années.
:::

:::attention
Prendre des données quotidiennes améliore beaucoup le bêta, mais presque pas l'alpha : seule la **durée** totale compte pour une moyenne.
:::

:::point id=P3 type=nombre reponse="2"
Bêta estimé : 1,4. Erreur type : 0,2. À combien d'erreurs types de 1 se trouve-t-il ?
:::

## À quoi ça sert {#S5}

:::methode titre="Effacer le marché d'un portefeuille"
1. Exposition au marché : valeur × bêta.
2. Contrats à vendre : exposition ÷ taille d'un contrat.
3. Recalculer régulièrement : la valeur et le bêta changent.
4. Garder en tête ce qui reste : le risque spécifique et l'erreur sur le bêta.
:::

:::point id=P4 type=nombre reponse="6"
Portefeuille : 200 000 €, bêta 1,5. Un contrat représente 50 000 €. Combien de contrats vendre ?
:::

## Comme en entretien {#S6}

Une action dont le vrai bêta est 1,2, observée plus ou moins longtemps :

```python
import numpy as np
g = np.random.default_rng(5)
for n in [12, 60, 600]:
    x = g.normal(0, 4, n)
    y = 1.2 * x
    y = y + g.normal(0, 8, n)
    d = x - x.mean()
    v = (d ** 2).sum()
    b = (d * y).sum() / v
    e = y - y.mean() - b * d
    s = (e ** 2).sum() / (n - 2)
    t = (s / v) ** 0.5
    print(n, 'mois :',
          round(float(b), 2), '±',
          round(float(2 * t), 2))
```

Le second nombre est la marge : deux erreurs types. Un an de données ne dit presque rien, et cinq ans laissent encore un large doute.

:::exemple titre="« Quel est le bêta de cette action ? »"
Estimé sur soixante mois : 1,8, avec une erreur type de 0,3. Le portefeuille vaut 1 million d'euros. Combien couvrir ?

--- solution ---

L'intervalle va de 1,2 à 2,4 : très large. Rapproché de 1 : $(2 \times 1{,}8 + 1) \div 3 \approx 1{,}53$. On vend donc environ 1,5 million d'euros de contrats, en disant à voix haute que la couverture peut se tromper de plusieurs centaines de milliers d'euros.
:::

## Récapitulatif {#S7}

:::resume
- Bêta : covariance ÷ variance du marché.
- Alpha : la hauteur de la droite.
- Les variances s'ajoutent, pas les volatilités.
- Le risque spécifique se diversifie, pas celui du marché.
- Un alpha demande des années pour être prouvé.
- Couvrir : vendre valeur × bêta.
:::

:::references
- [mit-18-s096] couvre : la régression et les modèles de facteurs ; en anglais, cours avancé.
- [bkm-investments] couvre : le modèle à un indice et le bêta ajusté ; en anglais, ouvrage non ouvert.
- [numpy-debutants] couvre : les tableaux et les tirages du programme ; en anglais.
:::
