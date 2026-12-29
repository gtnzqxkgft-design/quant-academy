## Deux actions qui ne se parlaient pas {#S1}

:::presentation
Tout portefeuille repose sur une question : que font les autres quand l'une chute ? La corrélation répond avec un seul nombre. Ce chapitre apprend à le calculer, à le suivre, et surtout à s'en méfier.
:::

:::objectifs
- Calculer une covariance et une corrélation, à la main et en Python.
- Lire une matrice de corrélation.
- Suivre une corrélation dans le temps.
- Reconnaître une corrélation trompeuse.
:::

## Mesurer un lien {#S2}

:::definition id=def-corr titre="Covariance et corrélation"
$$c_{xy} = \frac{1}{n-1} \sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y}) \qquad \rho = \frac{c_{xy}}{s_x\, s_y}$$

$s_x$ et $s_y$ sont les écarts types.
:::

:::propriete id=prop-borne titre="Toujours entre −1 et 1"
$-1 \leq \rho \leq 1$. Les extrêmes sont atteints quand les points sont exactement sur une droite.
:::

:::demonstration de=prop-borne
Range les écarts dans deux vecteurs $u = (x_i - \bar{x})$ et $v = (y_i - \bar{y})$. Les facteurs $n - 1$ se simplifient :

$$\rho = \frac{u \cdot v}{\lVert u \rVert\, \lVert v \rVert}$$

C'est le cosinus de l'angle entre $u$ et $v$. Un cosinus est entre −1 et 1. Il vaut 1 ou −1 quand les deux vecteurs sont sur la même droite : alors $y_i - \bar{y}$ est proportionnel à $x_i - \bar{x}$.
:::

:::point id=P1 type=nombre reponse="0.6"
Covariance 1,5. Écarts types 2 et 1,25. Corrélation ?
:::

## Toutes les paires d'un coup {#S3}

:::definition id=def-matrice titre="Matrice de corrélation"
Un tableau carré, une ligne et une colonne par action. La case $(i, j)$ contient la corrélation entre les actions $i$ et $j$. La diagonale vaut 1, et la matrice est symétrique.
:::

:::propriete id=prop-melange titre="Le risque d'un mélange"
Avec des parts $w_1$ et $w_2$ : variance $= w_1^2 s_1^2 + w_2^2 s_2^2 + 2 w_1 w_2\, c_{12}$.
:::

En Python : `np.corrcoef(x, y)`, `np.cov(x, y)`, ou `df.corr()` pour toutes les colonnes d'un tableau.

:::point id=P2 type=nombre reponse="15"
Six actions. Combien de paires différentes ?
:::

## Une fenêtre qui avance {#S4}

:::definition id=def-glissante titre="Corrélation glissante"
À la date $t$, on calcule la corrélation des $w$ derniers jours seulement. Avec $n$ jours, on obtient $n - w + 1$ valeurs.
:::

Une fenêtre courte réagit vite et tremble beaucoup. Une fenêtre longue est calme et en retard. Repère utile : sans aucun lien, une corrélation calculée sur $n$ jours s'écarte de zéro d'environ $1 \div \sqrt{n}$.

:::point id=P3 type=nombre reponse="241"
300 jours, fenêtre de 60 jours. Combien de corrélations glissantes ?
:::

## Ce que le nombre ne dit pas {#S5}

:::attention
- **Zéro** ne veut pas dire « aucun lien » : seulement aucune droite.
- **Un seul jour** extrême peut fabriquer une forte corrélation.
- **Deux cours** qui montent sont presque toujours corrélés : prends les rendements.
- **Beaucoup de paires** testées : quelques-unes ressortent par hasard.
- **Une corrélation** ne dit jamais laquelle cause l'autre.
:::

:::point id=P4 type=nombre reponse="15"
25 actions sans aucun lien. Tu testes toutes les paires, avec 5 % de fausses alertes. Combien de faux liens ?
:::

## Comme un quant {#S6}

Deux actions imaginaires, peu liées en temps normal, très liées pendant 60 jours de crise :

```python
import random
from statistics import correlation
import matplotlib.pyplot as plt
random.seed(11)
x, y = [], []
for j in range(600):
    crise = 400 <= j < 460
    k = 0.9 if crise else 0.2
    s = 3 if crise else 1
    m = random.gauss(0, 1)
    e = random.gauss(0, 1)
    x.append(s * m)
    y.append(s * (k * m
             + (1 - k * k) ** 0.5 * e))
def lien(a, b):
    return round(
        correlation(x[a:b], y[a:b]), 2)
print('600 jours :', lien(0, 600))
print('avant :', lien(0, 400))
print('crise :', lien(400, 460))
w = 60
g = [lien(i - w, i)
     for i in range(w, 601)]
plt.plot(range(w, 601), g)
plt.xlabel('jour')
plt.ylabel('corrélation')
plt.show()
```

Le nombre calculé sur toute la période ne décrit ni le calme, ni la crise.

:::exemple titre="« Ces deux fonds se protègent-ils ? »"
On te montre une corrélation de 0,1 sur dix ans.

--- solution ---

Je demande d'abord si elle vient des rendements, aux mêmes dates et aux mêmes heures. Je trace ensuite la corrélation glissante. Je regarde enfin les pires mois du premier fonds : que faisait le second ? C'est la réponse qui compte.
:::

## Récapitulatif {#S7}

:::resume
- Corrélation : covariance divisée par les deux écarts types.
- Matrice : symétrique, des 1 sur la diagonale.
- Fenêtre courte : vive et bruitée. Longue : calme et en retard.
- Zéro : aucune droite, pas « aucun lien ».
- En crise, les corrélations montent.
:::

:::references
- [mit-18-05] couvre : covariance et corrélation ; en anglais.
- [pandas-10-minutes] couvre : calculs sur les colonnes d'un tableau ; en anglais.
- [cont-2001] couvre : le comportement des rendements ; article non ouvert.
- [matplotlib-debut] couvre : tracer une courbe ; en anglais.
:::
