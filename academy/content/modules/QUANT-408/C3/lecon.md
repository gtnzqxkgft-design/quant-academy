## Un hasard contre l'autre {#S1}

:::presentation
Une option et son action dépendent du même hasard. En les combinant, on l'efface. Il reste une position sans risque, qui doit rapporter le taux sans risque : cette égalité est l'équation de Black-Scholes. Elle vaut pour toute option sur cette action. Seule la valeur à l'échéance change.
:::

:::objectifs
- Couvrir une option en delta.
- Tenir un portefeuille autofinancé.
- Écrire l'équation de Black-Scholes et vérifier une solution.
- Donner les conditions finales et aux bords.
:::

## Effacer le hasard {#S2}

:::definition id=def-couverture titre="Position couverte en delta"
On détient une option de valeur $V(t, S)$ et on vend $V_S$ actions. La position vaut $\Pi = V - V_S\,S$.
:::

:::point id=P1 type=nombre reponse="0,2" unite=€
Tu détiens un call et tu as vendu 0,7 action. Le cours monte de 3 €, le call de 2,30 €. Ton gain, en € ?
:::

## Sans argent de l'extérieur {#S3}

:::definition id=def-autofinance titre="Portefeuille autofinancé"
$\Delta_t$ actions et un liquide $B_t$, placé ou emprunté au taux $r$. Sa valeur $X = \Delta S + B$ ne change que par les cours et les intérêts :

$$\mathrm{d}X = \Delta\,\mathrm{d}S + rB\,\mathrm{d}t$$
:::

:::attention
On suppose que l'on ajuste sans arrêt, sans frais, et que l'on emprunte au même taux que l'on place. En pratique, aucune de ces trois hypothèses n'est tout à fait vraie.
:::

:::point id=P2 type=nombre reponse="-20" unite=€
Un call vaut 8 €. Delta : 0,4. Action : 70 €. Quel liquide faut-il pour le copier, en € ?
:::

## L'équation {#S4}

:::propriete id=prop-edp titre="Équation de Black-Scholes"
$$V_t + \frac{1}{2}\sigma^2 S^2 V_{SS} + rSV_S - rV = 0$$
:::

:::demonstration de=prop-edp
La formule d'Itô donne $\mathrm{d}V = \left(V_t + \frac{1}{2}\sigma^2 S^2 V_{SS}\right)\mathrm{d}t + V_S\,\mathrm{d}S$. On vend $V_S$ actions : le terme $V_S\,\mathrm{d}S$ disparaît, et avec lui le hasard et la dérive $\mu$. Il reste $\left(V_t + \frac{1}{2}\sigma^2 S^2 V_{SS}\right)\mathrm{d}t$, sans risque. Ce gain doit être égal à $r(V - V_S S)\,\mathrm{d}t$, sinon on gagnerait de l'argent sans risque. On met tout du même côté.
:::

Les traders la lisent avec les lettres grecques : thêta, plus la courbure du gamma, plus les intérêts sur la couverture, égale zéro.

:::point id=P3 type=nombre reponse="2" unite=€
$\sigma S = 10$ € et $\Gamma = 0{,}04$. Courbure, en € par an ?
:::

## Les bords {#S5}

:::methode titre="Vérifier une solution"
1. Calculer $V_t$, $V_S$ et $V_{SS}$.
2. Les remplacer dans l'équation : on doit trouver zéro.
3. Vérifier la valeur à l'échéance.
4. Vérifier les bords : cours nul, cours immense.
:::

| | Call | Put |
|---|---|---|
| Échéance, $S \geq K$ | $S - K$ | 0 |
| Échéance, $S \leq K$ | 0 | $K - S$ |
| Cours nul | 0 | $K e^{-r(T - t)}$ |
| Cours immense | proche de $S - K e^{-r(T - t)}$ | proche de 0 |

:::point id=P4 type=nombre reponse="15" unite=€
Contrat à terme, 50 € à payer à l'échéance. Cours : 60 €. Un euro à l'échéance vaut 0,90 € aujourd'hui. Valeur du contrat, en € ?
:::

## Comme un quant {#S6}

On vend 2 000 fois le même call, on le copie, et l'on regarde ce qui reste à l'échéance. Deux dérives très différentes :

```python
import numpy as np
from math import erf, exp, log
N = np.vectorize(
    lambda x: (1 + erf(x / 2**0.5)) / 2)
K, r, v, T = 100, 0.03, 0.2, 1
def d1(s, t):
    a = np.log(s / K) + (r + v*v/2) * t
    return a / (v * t ** 0.5)
def essai(mu, n, g):
    h = T / n
    s = np.full(2000, 100.0)
    d = N(d1(s, T))
    p = 100 * d - K * exp(-r * T) * N(
        d1(s, T) - v)
    c = p - d * s
    for i in range(1, n + 1):
        z = g.normal(size=2000)
        s = s * np.exp((mu - v*v/2) * h
                       + v * h**0.5 * z)
        c = c * exp(r * h)
        if i < n:
            e = N(d1(s, T - i * h))
            c, d = c - (e - d) * s, e
    x = c + d * s - np.maximum(s - K, 0)
    return x.mean(), x.std()
g = np.random.default_rng(1)
for mu in (-0.2, 0.3):
    for n in (12, 250):
        m, e = essai(mu, n, g)
        print('dérive', mu, ', pas', n,
              ': reste', round(m, 1) + 0,
              ', écart type', round(e, 1))
```

Que l'action monte ou s'effondre, il ne reste presque rien en moyenne. Ajuster tous les jours au lieu de tous les mois réduit nettement l'erreur.

:::exemple titre="« Pourquoi la dérive n'est-elle pas dans la formule ? »"
C'est l'une des questions les plus fréquentes sur les options.

--- solution ---

Parce que le vendeur se couvre. Il détient delta actions : si le cours monte, ses actions paient ce qu'il doit sur l'option. Son coût ne dépend que de la taille des mouvements, pas de leur sens. La dérive compte quand même, mais elle est déjà dans le prix de l'action, dont le prix de l'option se déduit.
:::

## Récapitulatif {#S7}

:::resume
- Vendre $V_S$ actions efface le hasard et la dérive.
- Autofinancé : rien n'entre, rien ne sort.
- Sans risque, donc payé au taux : c'est l'équation.
- La condition finale choisit le contrat.
- Un saut du cours casse la couverture.
:::

:::references
- [hull-options] couvre : l'équation de Black-Scholes-Merton ; ouvrage non ouvert.
- [mit-18-s096] couvre : la formule de Black-Scholes ; en anglais, cours avancé.
- [numpy-debutants] couvre : les tableaux du programme ; en anglais.
- [python-tutoriel-fr] couvre : les fonctions et les boucles.
:::
