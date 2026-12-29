## Couvrir le grand choc {#S1}

:::presentation
Des actions suffisent pour annuler le delta, pas pour annuler la courbure ni l'effet de la volatilité. Pour cela, on couvre des options avec d'autres options. Ce chapitre montre comment choisir les quantités, dans quel ordre agir, et comment vérifier ce qui reste.
:::

:::objectifs
- Annuler le gamma d'une position avec une option cotée.
- Annuler ensuite le delta, dans le bon ordre.
- Annuler gamma et vega avec deux options.
- Remplir et lire une grille de scénarios.
:::

## Annuler le gamma {#S2}

:::propriete id=prop-gamma titre="Quantité d'options"
Une action a un gamma nul. Si le gamma total vaut $\Gamma_{\text{total}}$ et qu'une option cotée a un gamma $\Gamma_o$, il faut en détenir
$$n = - \frac{\Gamma_{\text{total}}}{\Gamma_o}.$$
Un nombre négatif est une vente.
:::

:::demonstration de=prop-gamma
Les gammas s'additionnent, comme toutes les dérivées. Avec $n$ options de plus, le gamma vaut $\Gamma_{\text{total}} + n \Gamma_o$. Comme $\Gamma_o$ n'est pas nul, cette somme est nulle pour une seule valeur de $n$.
:::

:::exemple titre="Un gamma de −50"
Une option cotée a un gamma de $0{,}04$.

--- solution ---

$n = 50 \div 0{,}04 = 1\,250$ options à acheter.
:::

:::point id=P1 type=nombre reponse="800"
Ton gamma vaut $-40$. Une option a un gamma de $0{,}05$. Combien en achètes-tu ?
:::

## Finir par les actions {#S3}

:::methode titre="Annuler gamma, puis delta"
1. Choisir la quantité d'options qui annule le gamma.
2. Recalculer le delta total, options comprises.
3. Échanger des actions pour annuler ce delta. Le gamma ne bouge plus.
:::

:::exemple titre="De bout en bout"
Position : delta 150, gamma $-50$. Option cotée : delta $0{,}4$, gamma $0{,}025$.

--- solution ---

On achète $50 \div 0{,}025 = 2\,000$ options. Le delta devient $150 + 800 = 950$. On vend 950 actions.
:::

:::attention
Commencer par le delta oblige à recommencer : les options achetées ensuite le changent.
:::

:::point id=P2 type=nombre reponse="300"
Ton delta est nul. Tu achètes 1 000 options de delta $0{,}3$. Combien d'actions vends-tu ensuite ?
:::

## Gamma et vega ensemble {#S4}

:::propriete id=prop-systeme titre="Deux options, deux équations"
Pour annuler gamma et vega, on cherche les quantités $a$ et $b$ de deux options A et B :
$$a \, \Gamma_A + b \, \Gamma_B = - \Gamma_{\text{total}}, \qquad a \, \nu_A + b \, \nu_B = - \nu_{\text{total}}.$$
Il y a une solution unique quand $\Gamma_A \nu_B - \Gamma_B \nu_A \neq 0$.
:::

:::propriete id=prop-rapport titre="Pourquoi deux échéances"
Dans le modèle de Black-Scholes, $\nu = \Gamma S^2 \sigma T$. Deux options de même échéance et de même volatilité implicite ont donc le même rapport entre vega et gamma : le système n'a pas, en général, de solution.
:::

:::demonstration de=prop-rapport
On note $\varphi_1$ la densité normale en $d_1$. Alors $\Gamma = \dfrac{\varphi_1}{S \sigma \sqrt{T}}$ et $\nu = S \varphi_1 \sqrt{T}$. Le rapport vaut $\dfrac{\nu}{\Gamma} = S^2 \sigma T$ : le prix d'exercice a disparu. Le déterminant $\Gamma_A \nu_B - \Gamma_B \nu_A$ est alors nul.
:::

:::point id=P3 type=nombre reponse="-50" unite="€"
Ton vega vaut $-250$ € par point. Pour annuler ton gamma, tu achètes 500 options de vega $0{,}4$ € par point. Quel vega te reste-t-il ?
:::

## Et si le marché bouge ? {#S5}

:::propriete id=prop-scenario titre="Résultat approché d'un scénario"
Pour un mouvement du cours $\Delta S$ et de la volatilité $\Delta \sigma$, sur une durée très courte,
$$\Delta \Pi \approx \Delta \cdot \Delta S + \frac{1}{2} \Gamma (\Delta S)^2 + \nu \, \Delta \sigma.$$
:::

:::definition id=def-grille titre="Grille de scénarios"
Une **grille de scénarios** donne le résultat d'un livre pour plusieurs mouvements du cours et de la volatilité. Pour de grands mouvements, on recalcule le prix de chaque option au lieu d'utiliser la formule approchée.
:::

Le livre de la figure a un delta nul, un gamma et un vega négatifs. Voici sa grille, en milliers d'euros.

| Volatilité | Cours −10 % | Cours inchangé | Cours +10 % |
|---|---|---|---|
| −5 points | −10 | +30 | −10 |
| inchangée | −40 | 0 | −40 |
| +5 points | −70 | −30 | −70 |

:::point id=P4 type=nombre reponse="-160" unite="€"
Un livre neutre en delta a un gamma de $-8$ et un vega de $-30$ € par point. Le cours bouge de 5 €, la volatilité monte de 2 points. Quel est le résultat approché ?
:::

## Comme en entretien {#S6}

:::python
```python
from math import log, exp, pi
def grecques(k, t, s=100, v=0.2):
    e = v * t ** 0.5
    d = log(s / k) / e + e / 2
    f = exp(-d * d / 2) / (2 * pi) ** 0.5
    return f / (s * e), s * f * t ** 0.5 / 100
def couvrir(A, B, gamma, vega):
    (ga, va), (gb, vb) = A, B
    det = ga * vb - gb * va
    if abs(det) < 1e-9:
        return 'impossible'
    a = (gamma * vb - gb * vega) / det
    b = (ga * vega - va * gamma) / det
    return round(a), round(b)
court = grecques(100, 1/12)
long = grecques(100, 1)
autre = grecques(110, 1)
print(couvrir(court, long, 50, 400))
print(couvrir(autre, long, 50, 400))
```
:::

**Ton tour.** Ce programme cherche les quantités de deux options qui apportent 50 de gamma et 400 de vega. Pourquoi la deuxième ligne affiche-t-elle « impossible » ? Change une échéance, puis relance.

## Récapitulatif {#S7}

:::resume
- Le gamma et le vega se couvrent avec des options, le delta avec des actions.
- Quantité : le manque, divisé par ce qu'apporte une option.
- Toujours finir par les actions.
- Gamma et vega ensemble : deux options, deux échéances.
- Une grille de scénarios montre la pire case.
:::

:::references
- [hull-options] couvre : la couverture du gamma et du vega, et l'analyse par scénarios ; ouvrage non vérifié en ligne.
:::
