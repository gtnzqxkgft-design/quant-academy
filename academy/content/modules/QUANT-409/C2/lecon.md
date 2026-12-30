## Mille avenirs {#S1}

:::presentation
Deuxième projet : un calculateur de prix d'options. Il fabrique des avenirs, calcule les gains, fait la moyenne et annonce sa marge d'erreur. Tu le vérifies contre une formule, puis tu l'emmènes là où il n'y en a plus.
:::

:::objectifs
- Simuler des prix finaux avec la bonne tendance.
- Obtenir un prix et son erreur type.
- Vérifier le programme sur des cas connus.
- Traiter une option qui dépend du chemin.
:::

:::attention
Les prix et les options de ce chapitre sont inventés.
:::

## Fabriquer un avenir {#S2}

:::definition id=def-final titre="Prix final simulé"
$S_T = S_0 \, \exp\left( \left(r - \dfrac{\sigma^2}{2}\right) T + \sigma \sqrt{T} \, Z \right)$, où $Z$ suit une loi normale centrée réduite et $r$ est le taux sans risque.
:::

:::point id=P1 type=nombre reponse="0.6"
Volatilité 30 %, durée 4 ans. Poids du hasard, $\sigma \sqrt{T}$ ?
:::

## Du gain au prix {#S3}

:::definition id=def-prix titre="Prix par simulation"
$\hat{C} = e^{-rT} \, \dfrac{1}{n} \sum_{i=1}^{n} \max(S_T^{(i)} - K, \, 0)$ pour un droit d'achat de prix d'exercice $K$.
:::

:::point id=P2 type=nombre reponse="5" unite=€
Quatre avenirs : 85, 98, 106 et 114 €. Droit d'achat à 100 €, taux nul. Prix, en € ?
:::

## À combien près ? {#S4}

:::propriete id=prop-erreur titre="Marge d'un prix simulé"
Si les gains actualisés ont un écart type $s$, l'erreur type du prix vaut $\dfrac{s}{\sqrt{n}}$. Environ 95 fois sur 100, le vrai prix du modèle est à moins de deux erreurs types.
:::

Voici le programme assemblé, face à la formule.

:::python
```python
import math
import numpy as np

s, k, r, v, t = 100, 100, 0.05, 0.2, 1
g = np.random.default_rng(3)
z = g.standard_normal(100000)
a = (r - v**2 / 2) * t
p = s * np.exp(a + v * t**0.5 * z)
c = np.exp(-r*t) * np.maximum(p - k, 0)
e = c.std() / len(c) ** 0.5
print('simulé ', round(c.mean(), 3))
print('marge  ', round(2 * e, 3))

def nd(x):
    return 0.5 * (1 + math.erf(x / 2**0.5))

d = (math.log(s / k) + (r + v**2 / 2) * t)
d = d / (v * t**0.5)
f = s * nd(d)
f = f - k * math.exp(-r*t) * nd(d - v * t**0.5)
print('formule', round(f, 3))
```
:::

Enlève `- v**2 / 2` : le prix simulé s'envole loin de la formule. Ton arbitre a sifflé.

:::point id=P3 type=nombre reponse="0.4" unite=€
2 500 avenirs, écart type des gains : 20 €. Erreur type du prix, en € ?
:::

## Le chemin compte aussi {#S5}

:::methode titre="Une option qui dépend du chemin"
1. Découpe la durée en pas : un jour, une semaine.
2. Avance le prix pas à pas, avec un nouveau tirage à chaque pas.
3. Garde ce dont l'option a besoin : la moyenne, ou le plus haut.
4. Calcule le gain, la moyenne, la marge.
5. Double le nombre de pas : le prix bouge-t-il encore ?
:::

:::point id=P4 type=nombre reponse="4" unite=€
Chemin : 100, 134, 108 €. Droit sur la moyenne, exercice à 110 €. Gain, en € ?
:::

## Comme un quant {#S6}

:::exemple titre="« Comment savez-vous que votre prix est juste ? »"
Une question d'entretien.

--- solution ---

Quatre contrôles. Avec une volatilité nulle, je retrouve le résultat évident. La moyenne des prix finaux colle au taux sans risque. Le droit d'achat simple est à moins de deux erreurs types de la formule. Et la parité entre achat et vente tient. Ensuite seulement, je fais confiance au programme pour l'option sans formule, et je donne toujours sa marge.
:::

## Récapitulatif {#S7}

:::resume
- Gains d'abord, moyenne ensuite, puis aujourd'hui.
- Tendance : le taux, moins la moitié de la variance.
- Marge : écart type sur racine du nombre de tirages.
- Vérifier là où l'on connaît la réponse.
:::

:::references
- [oxford-giles-monte-carlo] couvre : prix d'options par simulation et erreur ; en anglais.
- [numpy-debutants] couvre : tableaux et tirages ; en anglais.
:::
