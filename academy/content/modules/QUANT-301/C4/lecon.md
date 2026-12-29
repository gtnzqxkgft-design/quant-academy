## Une ligne contre un million de tirages {#S1}

:::presentation
Tu sais trouver le prix d'une option avec un arbre ou une simulation. Quand la loi du cours final est lognormale, la moyenne se calcule exactement. Le résultat tient sur une ligne. Ici, tu apprends à la calculer, à la lire et à la démontrer.
:::

:::objectifs
- Calculer le prix d'un call et d'un put européens.
- Dire ce que mesurent $N(d_1)$ et $N(d_2)$.
- Adapter la formule à un dividende continu.
- Prévoir le sens de variation du prix.
:::

## Calculer avec la formule {#S2}

:::propriete id=prop-bs titre="Formule de Black-Scholes"
Pour un call européen sans dividende,
$$C = S_0 N(d_1) - K e^{-rT} N(d_2),$$
$$d_2 = \frac{\ln(S_0 / K) + (r - \sigma^2/2) T}{\sigma \sqrt{T}}, \qquad d_1 = d_2 + \sigma \sqrt{T}.$$
:::

:::demonstration de=prop-bs
Le prix est $e^{-rT} E\left[(S_T - K)^{+}\right]$, sous la probabilité risque-neutre. On coupe le gain : recevoir $S_T$ et payer $K$, seulement si $S_T > K$.

**Quand exerce-t-on ?** Avec $S_T = S_0 e^{(r - \sigma^2/2)T + \sigma \sqrt{T} Z}$, la condition $S_T > K$ s'écrit $Z > -d_2$. Par symétrie de la cloche, sa probabilité est $N(d_2)$. Le second morceau vaut donc $K e^{-rT} N(d_2)$.

**Et l'action reçue ?** Il faut la moyenne de $S_0 e^{-\sigma^2 T/2 + \sigma \sqrt{T} Z}$ sur les cas $Z > -d_2$. En notant $s = \sigma \sqrt{T}$, la densité de $Z$ fait apparaître l'exposant $-\frac{z^2}{2} + s z - \frac{s^2}{2} = -\frac{(z - s)^2}{2}$. C'est la même cloche, décalée de $s$. La probabilité devient $N(d_2 + s) = N(d_1)$. Le premier morceau vaut $S_0 N(d_1)$.
:::

:::exemple titre="Un call d'un an"
$S_0 = K = 100$ €, $r = 5$ %, $\sigma = 20$ %. On donne $K e^{-rT} \approx 95{,}12$ €.

--- solution ---

$d_2 = 0{,}03 \div 0{,}2 = 0{,}15$ et $d_1 = 0{,}35$. La table donne $N(0{,}35) \approx 0{,}6368$ et $N(0{,}15) \approx 0{,}5596$. Donc $C \approx 63{,}68 - 53{,}23 = 10{,}45$ €.
:::

:::point id=P1 type=nombre reponse="0.4"
$\ln(S_0/K) = 0{,}06$, $r - \sigma^2/2 = 0{,}02$, $\sigma = 0{,}2$ et $T = 1$. Combien vaut $d_2$ ?
:::

## Lire chaque terme {#S3}

:::propriete id=prop-termes titre="Le sens des termes"
- $N(d_2)$ est la probabilité **risque-neutre** que l'option soit exercée. Un billet qui paie 1 € dans ce cas vaut $e^{-rT} N(d_2)$.
- $N(d_1)$ est le nombre d'actions de la copie du call. L'emprunt de cette copie vaut $K e^{-rT} N(d_2)$.
:::

:::attention
Ni l'un ni l'autre n'est une prévision : le rendement attendu de l'action n'y figure pas.
:::

:::point id=P2 type=nombre reponse="36" unite="€"
$K e^{-rT} = 90$ € et $N(d_2) = 0{,}4$. Combien vaut aujourd'hui le paiement possible du prix d'exercice ?
:::

## Put, parité, dividende {#S4}

:::propriete id=prop-put titre="Put et dividende continu"
$$P = K e^{-rT} N(-d_2) - S_0 N(-d_1) = C - S_0 + K e^{-rT}.$$
Si l'action verse un dividende continu $\delta$, on remplace $S_0$ par $S_0 e^{-\delta T}$ partout, y compris dans $d_1$ et $d_2$.
:::

:::point id=P3 type=nombre reponse="5" unite="€"
Un call vaut 9 €, l'action 100 € et le prix d'exercice actualisé 96 €. Combien vaut le put ?
:::

## Comment le prix réagit {#S5}

:::propriete id=prop-echelle titre="Sens de variation et échelle"
Le call monte avec le cours, la volatilité et le taux ; il baisse quand le prix d'exercice ou le dividende monte. Le put monte aussi avec la volatilité. Si $S_0$ et $K$ sont multipliés par un même nombre, le prix l'est aussi.
:::

:::methode titre="La règle des 0,4"
Taux nul, $S_0 = K$ : le call vaut environ $0{,}4 \, S_0 \, \sigma \sqrt{T}$. En effet, $d_1 = -d_2 = \frac{\sigma \sqrt{T}}{2}$, et la cloche a une hauteur de $0{,}4$ environ au centre. Le prix est donc à peu près la largeur $\sigma \sqrt{T}$, fois cette hauteur.
:::

:::point id=P4 type=nombre reponse="10" unite="€"
Taux nul, $S_0 = K = 100$ €, $\sigma = 25$ %, un an. Que donne la règle des 0,4 ?
:::

## Comme un quant {#S6}

:::python
```python
from math import log, sqrt, exp
from statistics import NormalDist
N = NormalDist().cdf
def call(s, k, r, v, t):
    e = v * sqrt(t)
    m = (r - v * v / 2) * t
    d2 = (log(s / k) + m) / e
    d1 = d2 + e
    a = k * exp(-r * t)
    return s * N(d1) - a * N(d2)
print(call(100, 100, 0.05, 0.2, 1))
```
:::

**Ton tour.** Retrouve de tête le prix d'un call à trois mois : $S_0 = K = 50$ €, volatilité 40 %, taux nul. Puis vérifie avec le programme.

## Récapitulatif {#S7}

:::resume
- $C = S_0 N(d_1) - K e^{-rT} N(d_2)$, et $d_1 = d_2 + \sigma \sqrt{T}$.
- $N(d_2)$ : probabilité risque-neutre d'exercer.
- $N(d_1)$ : nombre d'actions de la copie.
- Put : par la parité.
- Dividende : $S_0 e^{-\delta T}$ remplace $S_0$.
:::

:::references
- [hull-options] couvre : la formule de Black-Scholes et ses propriétés ; ouvrage non vérifié en ligne.
- [mit-18-s096] couvre : la formule de Black-Scholes et l'évaluation risque-neutre ; en anglais.
:::
