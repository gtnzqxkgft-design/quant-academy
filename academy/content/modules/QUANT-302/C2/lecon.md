## Vendre une option, et dormir {#S1}

:::presentation
Une banque vend des options à ses clients sans parier sur le cours. Pour cela, elle détient des actions qui gagnent quand les options lui coûtent. Ce chapitre montre comment choisir ce nombre d'actions, l'ajuster, et tenir les comptes.
:::

:::objectifs
- Trouver la quantité d'actions qui annule le delta d'une position.
- L'ajuster quand le delta change.
- Calculer le résultat d'un pas, intérêts compris.
- Tenir le compte d'argent jusqu'à l'échéance.
:::

## Annuler le delta {#S2}

:::definition id=def-neutre titre="Position neutre en delta"
Une position est **neutre en delta** quand son delta total est nul. Un petit mouvement du cours ne change alors presque pas sa valeur.
:::

:::propriete id=prop-position titre="Combien d'actions ?"
Une action a un delta de 1. Pour annuler le delta d'une position, on détient $-\Delta_{\text{total}}$ actions, où $\Delta_{\text{total}}$ est le delta des options. Une quantité négative est une vente.
:::

:::demonstration de=prop-position
Avec $a$ actions et des options de valeur $V(S)$, la position vaut $a S + V(S)$. Sa dérivée par rapport à $S$ est $a + \Delta_{\text{total}}$. Elle est nulle pour $a = -\Delta_{\text{total}}$, et pour cette valeur seulement.
:::

:::exemple titre="Calls et puts vendus"
100 calls vendus de delta $0{,}6$ et 100 puts vendus de delta $-0{,}4$.

--- solution ---

Le delta des options vaut $-100 \times 0{,}6 + 100 \times 0{,}4 = -20$. On achète 20 actions.
:::

:::attention
Un delta nul ne protège pas contre un grand mouvement : pendant ce mouvement, le delta change.
:::

:::point id=P1 type=nombre reponse="120"
Tu as vendu 300 calls de delta $0{,}4$. Combien d'actions achètes-tu ?
:::

## Ajuster en chemin {#S3}

:::definition id=def-reequilibrage titre="Rééquilibrage"
**Rééquilibrer**, c'est échanger des actions pour revenir à un delta nul. Pour $n$ calls vendus dont le delta passe de $\Delta_0$ à $\Delta_1$, on achète $n (\Delta_1 - \Delta_0)$ actions.
:::

Le vendeur d'options achète après une hausse et vend après une baisse. L'acheteur couvert fait le contraire. À chaque aller-retour, le premier perd, le second gagne.

:::point id=P2 type=nombre reponse="7"
Tu as vendu 100 calls, et tu es couvert. Leur delta passe de $0{,}55$ à $0{,}48$. Combien d'actions vends-tu ?
:::

## Le résultat d'un pas {#S4}

:::propriete id=prop-resultat titre="Résultat d'un vendeur couvert"
Sur un pas, avec $a$ actions et $n$ calls vendus, le résultat vaut
$$a \, \Delta S - n \, \Delta C - \text{intérêts},$$
où $\Delta S$ et $\Delta C$ sont les variations du cours et du call.
:::

:::exemple titre="Une journée"
100 calls vendus, 50 actions, dette de 4 000 € à $3{,}65$ % par an. L'action gagne 1 €, le call $0{,}48$ €.

--- solution ---

$50 - 48 - 0{,}4 = 1{,}6$ €.
:::

:::point id=P3 type=nombre reponse="-4" unite="€"
Tu détiens 50 actions, qui gagnent 2 € chacune. Les calls que tu as vendus montent, en tout, de 104 €. Quel est ton résultat ?
:::

## Le compte d'argent {#S5}

:::definition id=def-compte titre="Couverture autofinancée"
Une couverture est **autofinancée** quand la prime, les achats, les ventes et les intérêts passent par un seul compte, sans autre apport. La dette suit la règle : dette du matin, plus intérêts, plus achats, moins ventes.
:::

À l'échéance, on solde. Si le call est exercé, le client paie le prix d'exercice pour chaque action. Sinon, il ne reste presque plus d'actions à vendre. Ce qui reste après la dette est le gain, ou la perte.

:::point id=P4 type=nombre reponse="2501" unite="€"
Ta dette est de 2 000 €. Elle coûte 1 € d'intérêts, puis tu achètes 5 actions à 100 €. Quelle est ta nouvelle dette ?
:::

## Comme en entretien {#S6}

:::python
```python
from math import log
from statistics import NormalDist
N = NormalDist().cdf
def delta(s, t, k=100, v=0.2):
    e = v * t ** 0.5
    return N(log(s / k) / e + e / 2)
n, prime = 100, 7.97
cours = [100, 104, 101, 107]
actions = n * delta(100, 1)
dette = actions * 100 - n * prime
for i, s in enumerate(cours[1:]):
    t = 1 - (i + 1) / 3
    if t > 0:
        cible = n * delta(s, t)
    else:
        cible = n * (s > 100)
    dette += (cible - actions) * s
    actions = cible
    print(round(actions), round(dette))
print(round(actions * 100 - dette))
```
:::

**Ton tour.** Ce programme couvre 100 calls d'un an en trois pas, avec un taux nul. La dernière ligne donne le résultat du vendeur. Remplace les cours par `[100, 130, 90, 120]` et compare. Lequel des deux chemins coûte le plus cher ?

## Récapitulatif {#S7}

:::resume
- Delta nul : détenir l'opposé du delta des options.
- Calls vendus : acheter $n \Delta$ actions, puis ajuster.
- Résultat d'un pas : actions, moins options, moins intérêts.
- Un seul compte reçoit la prime et paie tout le reste.
- Le vendeur perd quand le cours s'agite, gagne quand il se calme.
:::

:::references
- [hull-options] couvre : la couverture en delta et son suivi dans le temps ; ouvrage non vérifié en ligne.
:::
