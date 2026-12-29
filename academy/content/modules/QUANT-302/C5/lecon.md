## Une fois par semaine {#S1}

:::presentation
Dans le modèle de Black-Scholes, on ajuste la couverture sans arrêt et sans frais. Dans la réalité, on ajuste de temps en temps, et chaque échange coûte. Ce chapitre mesure l'erreur qui en résulte, la programme, la compare aux frais, puis passe d'une option à un livre entier.
:::

:::objectifs
- Prévoir l'erreur d'une couverture selon la fréquence des ajustements.
- Simuler une couverture en Python.
- Comparer l'erreur et les frais d'échange.
- Additionner les grecques d'un livre et expliquer son résultat.
:::

## L'erreur et la fréquence {#S2}

:::definition id=def-erreur titre="Erreur de couverture"
L'**erreur de couverture** est le résultat final d'un vendeur qui a vendu au prix du modèle et couvert à intervalles réguliers. Elle vaut zéro en moyenne, mais presque jamais sur un chemin donné.
:::

:::propriete id=prop-erreur titre="La règle de la racine"
Si le gamma reste fixe et si le cours suit le modèle, l'écart type de l'erreur, après $n$ ajustements sur une durée $T$, vaut environ
$$\frac{\Gamma S^2 \sigma^2 T}{\sqrt{2n}}.$$
Pour la diviser par $k$, il faut $k^2$ fois plus d'ajustements.
:::

:::demonstration de=prop-erreur
Sur un pas $\Delta t = T/n$, le cours varie de $\Delta S \approx S \sigma \sqrt{\Delta t} \, Z$, où $Z$ suit la loi normale centrée réduite. Le résultat du vendeur vaut, au taux nul, $\frac{1}{2} \Gamma S^2 \sigma^2 \Delta t \, (1 - Z^2)$. Son espérance est nulle, car $E(Z^2) = 1$. Comme la variance de $Z^2$ vaut 2, celle d'un pas vaut $\frac{1}{2} (\Gamma S^2 \sigma^2 \Delta t)^2$. Les $n$ pas sont indépendants : on additionne, et on obtient $\frac{1}{2n} (\Gamma S^2 \sigma^2 T)^2$. On prend la racine.
:::

:::attention
Cette règle suppose un cours sans saut. Entre une clôture à 100 € et une ouverture à 80 €, aucun ajustement n'est possible.
:::

:::point id=P1 type=nombre reponse="0.2" unite="€"
Avec 4 ajustements, l'erreur typique vaut 2 €. Et avec 400 ?
:::

## Programmer une couverture {#S3}

:::methode titre="Simuler une couverture"
1. Encaisser la prime et acheter la première quantité d'actions.
2. À chaque pas, payer seulement les actions en plus.
3. À la fin, vendre les actions et payer le client.
4. Recommencer sur beaucoup de chemins, puis regarder la moyenne et l'écart type.
:::

:::python
```python
import random
from math import log, exp
from statistics import *
N = NormalDist().cdf
def delta(s, t):
    e = 0.2 * t ** 0.5
    return N(log(s / 100) / e + e / 2)
def essai(n):
    s, a, compte = 100, 0, 7.9656
    h = 1 / n
    for i in range(n):
        b = delta(s, 1 - i * h)
        compte -= (b - a) * s
        a = b
        z = random.gauss(0, 1)
        z = 0.2 * h ** 0.5 * z
        s = s * exp(z - 0.02 * h)
    return compte+a*s-max(s-100,0)
random.seed(1)
for n in [12, 48, 192]:
    r = [essai(n) for _ in range(800)]
    print(n, round(mean(r), 2))
    print('  ', round(stdev(r), 2))
```
:::

**Ton tour.** Chaque ligne donne le nombre d'ajustements, la moyenne, puis l'écart type de l'erreur. L'écart type est-il bien divisé par deux à chaque fois ? Remplace ensuite la prime par 9 € : qu'est-ce qui change, la moyenne ou l'écart type ?

:::point id=P2 type=nombre reponse="6" unite="€"
À l'échéance, ton compte vaut $-50$ €, tu détiens $0{,}6$ action et le cours est de 110 €. Tu as vendu un call de prix d'exercice 100 €. Quel est ton résultat ?
:::

## Ce que coûtent les échanges {#S4}

:::propriete id=prop-frais titre="Les frais suivent aussi une racine"
Si chaque échange coûte une part fixe du montant, les frais d'une couverture ajustée $n$ fois sont à peu près proportionnels à $\sqrt{n}$.
:::

:::demonstration de=prop-frais
À chaque pas, on échange environ $\Gamma |\Delta S|$ actions. Or $|\Delta S|$ est de l'ordre de $S \sigma \sqrt{T/n}$. Les $n$ pas donnent donc un volume de l'ordre de $n \times \Gamma S \sigma \sqrt{T/n} = \Gamma S \sigma \sqrt{T} \, \sqrt{n}$.
:::

:::exemple titre="Quatre fois plus souvent"
Erreur typique de 80 €, frais de 30 €, 50 ajustements. On passe à 200.

--- solution ---

L'erreur tombe à 40 €, les frais montent à 60 €. Les frais sont certains, l'erreur est un hasard autour de zéro.
:::

En pratique, beaucoup de vendeurs utilisent une **bande** : ils n'échangent que si le delta du livre s'écarte assez de zéro.

:::point id=P3 type=nombre reponse="90" unite="€"
Tes frais sont de 30 € avec 10 ajustements. Et avec 90 ?
:::

## Un livre entier {#S5}

:::definition id=def-livre titre="Livre d'options"
Un **livre** est l'ensemble des positions d'un vendeur : options achetées, options vendues, actions.
:::

:::propriete id=prop-livre titre="Les grecques s'additionnent"
Pour une même action, chaque grecque du livre est la somme des quantités multipliées par la grecque de chaque ligne. Une vente compte en négatif. Une action a un delta de 1, un gamma nul et un vega nul.
:::

:::demonstration de=prop-livre
La valeur du livre est $\Pi = \sum_i n_i V_i$. La dérivée d'une somme est la somme des dérivées, et les $n_i$ sont des constantes.
:::

:::attention
Un vega total nul peut cacher un risque : les volatilités implicites à un mois et à deux ans ne bougent pas du même nombre de points. On lit donc un livre échéance par échéance.
:::

:::methode titre="Expliquer le résultat de la veille"
1. Relever les grecques d'hier soir.
2. Ajouter l'effet du delta, du gamma, du vega et de l'usure.
3. Comparer au résultat affiché. Une grosse part inexpliquée doit être comprise avant d'agir.
:::

:::point id=P4 type=nombre reponse="-1"
Un livre : 200 calls vendus de gamma $0{,}03$ et 100 puts achetés de gamma $0{,}05$. Quel est son gamma ?
:::

## Comme en entretien {#S6}

:::exemple titre="Fixer un prix de vente"
Le modèle donne 10 €. Les simulations donnent 0,30 € de frais et une erreur d'écart type 1,2 €.

--- solution ---

On vend au-dessus de 10,30 € : le modèle, les frais, puis une marge pour l'erreur qu'on supporte. Mille calls identiques multiplient l'erreur par mille, car ils suivent tous le même chemin.
:::

## Récapitulatif {#S7}

:::resume
- Erreur : quatre fois plus d'ajustements, deux fois moins d'erreur.
- Frais : quatre fois plus d'ajustements, deux fois plus de frais.
- Un programme juste donne une erreur moyenne proche de zéro.
- Les grecques d'un livre s'additionnent, ligne par ligne.
- Chaque matin, on explique le résultat de la veille.
:::

:::references
- [hull-options] couvre : la couverture à intervalles réguliers, ses coûts et la gestion d'un livre d'options ; ouvrage non vérifié en ligne.
:::
