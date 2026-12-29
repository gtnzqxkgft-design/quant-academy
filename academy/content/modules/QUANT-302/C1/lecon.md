## Demain matin, en un coup d'œil {#S1}

:::presentation
Le prix d'une option change avec le cours, la volatilité, la date et le taux. Recalculer tout à chaque instant prend du temps. Les grecques donnent l'effet de chaque petit changement. Une salle de marché les regarde en permanence.
:::

:::objectifs
- Estimer le prix d'une option après un mouvement du cours, avec le delta et le gamma.
- Suivre l'effet du temps, de la volatilité et du taux.
- Calculer une grecque avec la formule, ou avec deux ou trois prix.
- Dire quand chaque grecque est grande.
:::

## Le delta : suivre le cours {#S2}

:::definition id=def-grecques titre="Grecques"
Les **grecques** d'une option sont les dérivées partielles de son prix. Le **delta** est la dérivée par rapport au cours : $\Delta = \frac{\partial C}{\partial S}$.
:::

:::propriete id=prop-delta titre="Delta d'un call et d'un put"
Sans dividende, dans le modèle de Black-Scholes, le delta du call vaut $N(d_1)$ et celui du put $N(d_1) - 1$. Le premier va de 0 à 1, le second de −1 à 0.
:::

:::demonstration de=prop-delta
On note $S$ le cours et $N'$ la hauteur de la cloche : $N'(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2}$.

**Une égalité utile.** Comme $d_1 = d_2 + \sigma\sqrt{T}$, on a $d_1^2 - d_2^2 = 2 d_2 \sigma\sqrt{T} + \sigma^2 T = 2\left[\ln(S/K) + rT\right]$. Donc $\frac{N'(d_2)}{N'(d_1)} = e^{(d_1^2 - d_2^2)/2} = \frac{S}{K} e^{rT}$, c'est-à-dire $S N'(d_1) = K e^{-rT} N'(d_2)$.

**La dérivée.** $d_1$ et $d_2$ ont la même dérivée par rapport à $S$, car leur différence ne dépend pas de $S$. En dérivant $C = S N(d_1) - K e^{-rT} N(d_2)$, on trouve $N(d_1)$, plus cette dérivée commune multipliée par $S N'(d_1) - K e^{-rT} N'(d_2)$, qui est nul. Il reste $N(d_1)$.

**Le put.** La parité donne $P = C - S + K e^{-rT}$. On dérive : $N(d_1) - 1$.
:::

:::exemple titre="Une position de 100 calls"
100 calls de delta $0{,}6$. L'action monte de $1{,}5$ €.

--- solution ---

$100 \times 0{,}6 \times 1{,}5 = 90$ € de gain, environ.
:::

:::point id=P1 type=nombre reponse="1.2" unite="€"
Un call a un delta de $0{,}6$. L'action gagne 2 €. De combien le call monte-t-il, environ ?
:::

## Le gamma : la courbure {#S3}

:::definition id=def-gamma titre="Gamma"
Le **gamma** est la dérivée du delta par rapport au cours : $\Gamma = \frac{\partial^2 C}{\partial S^2}$. Il dit de combien le delta change quand le cours prend 1 €.
:::

:::propriete id=prop-estimation titre="Estimer un nouveau prix"
Si le cours varie de $\Delta S$, et si rien d'autre ne bouge, le prix varie d'environ $\Delta \cdot \Delta S + \frac{1}{2} \Gamma (\Delta S)^2$. C'est le développement de Taylor à l'ordre 2.
:::

:::propriete id=prop-gamma titre="Formule du gamma"
$$\Gamma = \frac{N'(d_1)}{S \sigma \sqrt{T}}.$$
Il est positif, et le même pour un call et un put de mêmes caractéristiques. Il est grand quand le cours est proche du prix d'exercice et l'échéance proche.
:::

:::attention
La lettre $\Delta$ sert deux fois : $\Delta$ seul est le delta, $\Delta S$ est une variation du cours.
:::

:::point id=P2 type=nombre reponse="0.7"
Un call a un delta de $0{,}5$ et un gamma de $0{,}04$. L'action gagne 5 €. Que vaut le nouveau delta, environ ?
:::

## Le temps et la volatilité {#S4}

:::definition id=def-temps titre="Thêta, vega, rho"
- Le **thêta** mesure l'effet du temps qui passe. On le donne souvent par jour.
- Le **vega** mesure l'effet de la volatilité. On le donne souvent par point : de 20 % à 21 %, par exemple.
- Le **rho** mesure l'effet du taux sans risque, souvent par point lui aussi.
:::

:::propriete id=prop-formules titre="Formules pour un call sans dividende"
$$\text{vega} = S \sqrt{T} N'(d_1), \qquad \text{rho} = K T e^{-rT} N(d_2),$$
$$\theta = - \frac{S N'(d_1) \sigma}{2 \sqrt{T}} - r K e^{-rT} N(d_2).$$
Elles sont données par an, et pour une volatilité ou un taux qui prendrait 100 points. On divise le thêta par 365 pour un jour, le vega et le rho par 100 pour un point.
:::

:::attention
Le thêta d'un call sans dividende est négatif. Celui d'un put européen très au-dessus de sa valeur d'exercice actualisée peut être positif : son détenteur attend un paiement presque certain, qui se rapproche.
:::

:::exemple titre="Trois jours plus tard"
Un call à 8 € : delta $0{,}5$, thêta $-0{,}04$ € par jour, vega $0{,}2$ € par point. En trois jours, l'action gagne 1 € et la volatilité perd 2 points.

--- solution ---

$8 + 0{,}5 - 0{,}12 - 0{,}4 = 7{,}98$ €.
:::

:::point id=P3 type=nombre reponse="1.2" unite="€"
Une option gagne $0{,}3$ € par point de volatilité. La volatilité passe de 20 % à 24 %. De combien l'option monte-t-elle ?
:::

## Mesurer sans formule {#S5}

:::propriete id=prop-differences titre="Différences finies"
Pour un petit écart $h$, on estime
$$\Delta \approx \frac{C(S+h) - C(S-h)}{2h}, \qquad \Gamma \approx \frac{C(S+h) - 2C(S) + C(S-h)}{h^2}.$$
La même idée donne le vega et le rho : on change la volatilité ou le taux, et rien d'autre.
:::

Prendre un point de chaque côté rend l'erreur proportionnelle à $h^2$, au lieu de $h$. Un écart trop petit laisse dominer l'arrondi de l'ordinateur.

:::point id=P4 type=nombre reponse="0.6"
Un call vaut 9,40 € quand l'action vaut 99 €, et 10,60 € quand elle vaut 101 €. Quel delta estimes-tu ?
:::

## Comme en entretien {#S6}

:::python
```python
from math import log, exp
from statistics import NormalDist
N = NormalDist().cdf
def call(s, v=0.2, t=1):
    k, r = 100, 0.05
    e = v * t ** 0.5
    m = (r + v * v / 2) * t
    d = (log(s / k) + m) / e
    a = k * exp(-r * t)
    return s * N(d) - a * N(d - e)
haut, bas = call(101), call(99)
p = call(100)
jour = call(100, t=364 / 365)
point = call(100, v=0.21)
print((haut - bas) / 2)
print(haut - 2 * p + bas)
print(jour - p)
print(point - p)
```
:::

**Ton tour.** Lis les quatre nombres affichés : delta, gamma, thêta par jour, vega par point. Puis change le cours en 150 €. Avant de lancer, prévois ce que deviennent le delta et le gamma.

## Récapitulatif {#S7}

:::resume
- Delta : effet de 1 € sur le cours. Call : $N(d_1)$. Put : $N(d_1) - 1$.
- Gamma : effet de 1 € sur le delta. Le même pour les deux.
- Prix : delta $\times \Delta S$, plus $\frac{1}{2} \Gamma (\Delta S)^2$.
- Thêta : le temps. Vega : la volatilité. Rho : le taux.
- Sans formule : deux ou trois prix voisins.
:::

:::references
- [hull-options] couvre : les grecques d'une option, leurs formules et leur usage ; ouvrage non vérifié en ligne.
:::
