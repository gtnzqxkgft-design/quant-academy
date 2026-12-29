## Cher, ou pas cher ? {#S1}

:::presentation
La formule de Black-Scholes demande cinq nombres. Quatre se lisent sur le marché ou dans le contrat. Le cinquième, la volatilité à venir, ne se lit nulle part. Ce chapitre montre deux façons de l'approcher : la mesurer sur le passé, ou la lire dans les prix.
:::

:::objectifs
- Estimer une volatilité à partir de rendements, et l'annualiser.
- Retrouver la volatilité implicite par bissection ou par la méthode de Newton.
- Lire un sourire de volatilité, et dire ce qu'il révèle.
:::

## Mesurer la volatilité passée {#S2}

:::definition id=def-historique titre="Volatilité historique"
C'est l'écart-type des rendements logarithmiques passés, ramené à l'année. Avec $n$ rendements quotidiens $x_1, \dots, x_n$ de moyenne $m$ :
$$s = \sqrt{\frac{1}{n - 1} \sum (x_i - m)^2}, \qquad \sigma \approx s \sqrt{\text{nombre de séances par an}}.$$
Une année de Bourse compte environ 250 séances. On prend souvent 256, dont la racine est 16.
:::

:::point id=P1 type=nombre reponse="0.12"
Une volatilité quotidienne de 0,0075, une année de 256 séances. Quelle est la volatilité annuelle ?
:::

## Lire la volatilité dans un prix {#S3}

:::definition id=def-implicite titre="Volatilité implicite"
C'est la valeur de $\sigma$ qui, placée dans la formule de Black-Scholes, redonne le prix observé de l'option. Le prix monte toujours avec $\sigma$ : quand le prix respecte les bornes d'arbitrage, il y a **une seule** solution.
:::

:::methode titre="Bissection"
1. Pars d'un intervalle qui encadre la solution.
2. Calcule le prix au milieu.
3. Trop haut ? Garde la moitié basse. Trop bas ? Garde la moitié haute.
4. Recommence. Après $n$ étapes, l'intervalle est divisé par $2^n$.
:::

:::point id=P2 type=nombre reponse="0.25"
Taux nul, $S_0 = K = 50$ €, un an. Un call cote 5 €. Quelle volatilité implicite donne la règle $C \approx 0{,}4 \, S_0 \, \sigma \sqrt{T}$ ?
:::

## Viser juste, plus vite {#S4}

:::propriete id=prop-newton titre="Méthode de Newton et vega"
**Vega** est la dérivée du prix par rapport à $\sigma$. Pour un essai $\sigma$, l'essai suivant est
$$\sigma + \frac{\text{prix du marché} - \text{prix calculé}}{\text{vega}}.$$
La méthode est très rapide près de la monnaie. Loin d'elle, vega est presque nulle, et le pas peut devenir absurde.
:::

:::exemple titre="Trois essais suffisent"
Taux nul, $S_0 = K = 100$ €, un an. Le call cote 9 €. À 20 %, la formule donne 7,97 €, et un point vaut 0,40 €.

--- solution ---

Il manque $1{,}03$ €, soit environ 2,6 points. On essaie 22,6 % : la formule donne 9,00 €. Un seul pas a suffi, là où la bissection en demande plusieurs.
:::

:::point id=P3 type=nombre reponse="24"
Essai à 20 %. La formule donne 8 €, le marché cote 9 €, un point vaut 0,25 €. Quel est l'essai suivant, en pour cent ?
:::

## Le sourire de volatilité {#S5}

:::definition id=def-sourire titre="Sourire de volatilité"
On calcule la volatilité implicite d'options de même échéance et de prix d'exercice différents. Si le modèle était exact, on trouverait une ligne plate. On observe souvent une courbe : un **sourire**, ou une pente descendante sur les indices actions. Les prix d'exercice bas y ont une volatilité implicite plus haute.
:::

:::attention
Deux volatilités implicites différentes ne prouvent pas un arbitrage. Elles prouvent que l'hypothèse de volatilité constante est trop simple.
:::

:::point id=P4 type=nombre reponse="25"
Volatilité implicite : 30 % à 80 €, 20 % à 100 €. En ligne droite, combien lis-tu à 90 €, en pour cent ?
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
    d = (log(s / k) + m) / e
    a = k * exp(-r * t)
    return s * N(d + e) - a * N(d)
def implicite(c, s, k, r, t):
    a, b = 0.0001, 5
    for i in range(60):
        m = (a + b) / 2
        if call(s, k, r, m, t) > c:
            b = m
        else:
            a = m
    return m
print(implicite(9, 100, 100, 0, 1))
```
:::

**Ton tour.** Change le prix d'exercice en 120 et le prix coté en 7,28. Quelle volatilité implicite trouves-tu ? Puis essaie un prix coté de 0. Que se passe-t-il ?

## Récapitulatif {#S7}

:::resume
- Historique : écart-type des rendements, fois la racine du temps.
- Implicite : la volatilité qui redonne le prix du marché.
- Bissection : lente et sûre. Newton : rapide, si vega n'est pas trop petite.
- Le sourire montre que la volatilité constante est une simplification.
:::

:::references
- [hull-options] couvre : la volatilité implicite et les sourires ; ouvrage non vérifié en ligne.
- [mit-18-s096] couvre : la volatilité dans le modèle de Black-Scholes ; en anglais.
:::
