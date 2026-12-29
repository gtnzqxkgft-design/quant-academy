## Une dérive empruntée {#S1}

:::presentation
L'équation du chapitre 3 donne un prix, mais comment la résoudre ? Une réponse étonnante : ce prix est une moyenne. Il suffit d'imaginer un monde où l'action rapporte le taux sans risque, d'y calculer le paiement moyen, puis d'actualiser. On retrouve ainsi la formule du call, et une façon de la vérifier par simulation.
:::

:::objectifs
- Trouver la probabilité risque-neutre d'un petit arbre.
- Écrire un prix comme une moyenne actualisée.
- Lire $N(d_1)$ et $N(d_2)$ dans la formule du call.
- Vérifier un prix par simulation.
:::

## Deux mondes {#S2}

:::definition id=def-risque-neutre titre="Probabilité risque-neutre"
Une façon de pondérer les trajectoires, notée $Q$, sous laquelle toute action sans dividende a pour dérive le taux $r$ :

$$\mathrm{d}S = rS\,\mathrm{d}t + \sigma S\,\mathrm{d}W^{Q}$$
:::

On pose $\lambda = \frac{\mu - r}{\sigma}$, le prix du risque, et $W^{Q}_t = W_t + \lambda t$. En remplaçant, $\mu S\,\mathrm{d}t + \sigma S\,\mathrm{d}W$ devient $rS\,\mathrm{d}t + \sigma S\,\mathrm{d}W^{Q}$. Le théorème de Girsanov, admis, dit qu'il existe une probabilité $Q$ sous laquelle $W^{Q}$ est un brownien. La volatilité ne change pas.

:::point id=P1 type=nombre reponse="0.6" forme=probabilite
Action à 100 €. Dans un an, 120 € ou 70 €. Taux nul. Probabilité risque-neutre de hausse ?
:::

## Un prix est une moyenne {#S3}

:::propriete id=prop-fk titre="Formule de Feynman-Kac"
La solution de l'équation de Black-Scholes qui vaut $g(S)$ à l'échéance est, à la date 0 :

$$V(0, S_0) = e^{-rT}\,E^{Q}\left(g(S_T)\right)$$
:::

:::demonstration de=prop-fk
On applique la formule d'Itô à $e^{-rt} V(t, S_t)$, avec la dérive $r$. Le terme en $\mathrm{d}t$ vaut $e^{-rt}\left(V_t + \frac{1}{2}\sigma^2 S^2 V_{SS} + rSV_S - rV\right)$ : c'est zéro, puisque $V$ vérifie l'équation. Sous une condition de taille, le processus est donc une martingale, et sa valeur de départ est égale à sa moyenne finale. À l'échéance, $V = g(S_T)$.
:::

:::point id=P2 type=nombre reponse="9,7" unite=€
Paiement moyen risque-neutre : 10 €. Un euro à l'échéance vaut 0,97 € aujourd'hui. Prix, en € ?
:::

## La formule du call {#S4}

:::propriete id=prop-call titre="Prix d'un call"
$$C = S_0\,N(d_1) - K e^{-rT} N(d_2)$$

$$d_2 = \frac{\ln(S_0 / K) + \left(r - \frac{1}{2}\sigma^2\right)T}{\sigma\sqrt{T}} \qquad d_1 = d_2 + \sigma\sqrt{T}$$
:::

:::demonstration de=prop-call
Le call paie $S_T - K$ quand $S_T > K$. Partie fixe : $S_T > K$ équivaut à $Z > -d_2$, avec $Z$ de loi normale, donc à une probabilité $N(d_2)$. On paie $K$ dans ces cas : $-K e^{-rT} N(d_2)$. Partie action : on calcule la moyenne de $S_T$ sur les mêmes cas. En regroupant les exponentielles, la courbe normale se décale de $\sigma\sqrt{T}$, d'où $S_0\,N(d_1)$ après actualisation.
:::

:::point id=P3 type=nombre reponse="54" unite=€
Un pari paie 200 € si le cours finit au-dessus du strike. $N(d_2) = 0{,}3$. Un euro à l'échéance vaut 0,90 €. Prix, en € ?
:::

## Vérifier par simulation {#S5}

:::methode titre="Un prix par simulation"
1. Simuler $S_T = S_0\,e^{(r - \sigma^2/2)T + \sigma\sqrt{T} Z}$.
2. Contrôler que la moyenne des cours actualisés redonne $S_0$.
3. Calculer chaque paiement, faire la moyenne, actualiser.
4. Donner le prix avec son erreur type.
:::

:::point id=P4 type=nombre reponse="0,2" unite=€
Écart type des paiements : 18 €. 8 100 fins simulées. Erreur type, en € ?
:::

## Comme un quant {#S6}

Le même call, par la formule, puis par simulation avec deux dérives :

```python
import numpy as np
from math import exp, log
from statistics import NormalDist
N = NormalDist().cdf
s, k, r, v, T = 100, 105, 0.03, 0.25, 1
b, w = k * exp(-r * T), v * T ** 0.5
d = log(s / b) / w + w / 2
print('formule :',
      round(s * N(d) - b * N(d - w), 2))
g = np.random.default_rng(4)
z = g.normal(size=1_000_000)
for m in (r, 0.10):
    x = s * np.exp((m - v*v/2) * T + w * z)
    p = exp(-r * T) * np.maximum(x - k, 0)
    e = p.std() / 1000
    print('dérive', m, ': prix',
          round(p.mean(), 2), '±',
          round(2 * e, 2),
          ', exercé', round((x > k).mean(), 3))
print('N(d2) :', round(N(d - w), 3))
```

Avec la dérive $r$, la simulation retrouve la formule. Avec 10 %, le call paraît bien trop cher, et la chance d'exercer dépasse $N(d_2)$.

:::exemple titre="« Le call se paiera plus souvent, pourquoi n'est-il pas plus cher ? »"
Un collègue estime que l'action montera de 15 % par an. Il trouve le call à 9 € ridicule.

--- solution ---

Il a peut-être raison sur la hausse. Mais le call à 9 € se copie avec des actions et une dette : s'il croit à la hausse, il peut acheter les actions elles-mêmes. Le call n'est pas bon marché par rapport à l'action. Le prix risque-neutre ne dit pas ce qui va arriver, il dit combien coûte la copie.
:::

## Récapitulatif {#S7}

:::resume
- Monde du calcul : toute action y rapporte $r$.
- Prix = moyenne des paiements, actualisée.
- $N(d_2)$ : chance d'exercer. $N(d_1)$ : delta.
- Pour un prix, la dérive $r$. Pour un risque, la vraie.
- Contrôle : les cours actualisés redonnent $S_0$.
:::

:::references
- [hull-options] couvre : la valorisation risque-neutre ; ouvrage non ouvert.
- [mit-18-s096] couvre : la valorisation risque-neutre et la formule de Black-Scholes ; en anglais, cours avancé.
- [numpy-debutants] couvre : les tableaux du programme ; en anglais.
- [python-tutoriel-fr] couvre : les fonctions et le module `statistics`.
:::
