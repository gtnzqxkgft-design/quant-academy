## Un jeu gagnant {#S1}

:::presentation
Deux gérants ont les mêmes idées. L'un double sa fortune, l'autre se ruine. La différence tient à la taille de leurs positions. Ce chapitre donne trois façons de la choisir.
:::

:::objectifs
- Régler une position sur une volatilité visée.
- Partir d'une perte acceptée pour trouver une taille.
- Démontrer et appliquer le critère de Kelly.
- Expliquer ce que coûte une mise trop forte.
:::

## Le même risque pour chacun {#S2}

:::propriete id=prop-cible titre="Volatilité cible"
Capital $C$, volatilité visée $\sigma_c$, volatilité de l'actif $\sigma$ :

$$\text{position} = C \times \frac{\sigma_c}{\sigma}$$

En pratique, on ajoute un levier maximal.
:::

:::demonstration de=prop-cible
Une position $X$ sur un actif de volatilité $\sigma$ fait bouger le fonds de $X \sigma \div C$. On veut que ce nombre soit égal à $\sigma_c$.
:::

:::point id=P1 type=nombre reponse="32"
Capital : 80 M€. Volatilité visée : 12 %. Volatilité de l'actif : 30 %. Montant de la position, en M€ ?
:::

## Partir de la perte {#S3}

:::definition id=def-budget titre="Budget de perte"
Nombre d'actions = perte acceptée ÷ (prix d'achat − prix de sortie prévu).

Pour plusieurs positions, les risques s'additionnent avec leurs corrélations : presque sans diversification quand elles bougent ensemble.
:::

:::attention
Un ordre de vente automatique ne garantit pas le prix. Après une annonce, le cours peut ouvrir bien plus bas.
:::

:::point id=P2 type=nombre reponse="500"
Capital : 300 000 €. Perte acceptée : 1 %. Achat à 60 €, sortie prévue à 54 €. Combien d'actions ?
:::

## La mise de Kelly {#S4}

:::propriete id=prop-kelly titre="Critère de Kelly"
On gagne $b$ € pour 1 € misé avec probabilité $p$, on perd sa mise sinon. La part qui fait croître l'argent le plus vite, à long terme :

$$f^* = p - \frac{1 - p}{b}$$

Si $f^*$ est négatif, on ne joue pas.
:::

:::demonstration de=prop-kelly
Après un tour, l'argent est multiplié par $1 + b f$ ou par $1 - f$. Sur de nombreux tours, la croissance moyenne par tour est $g(f) = p \ln(1 + b f) + (1 - p) \ln(1 - f)$. Sa dérivée s'annule quand $\dfrac{p b}{1 + b f} = \dfrac{1 - p}{1 - f}$, donc $p b (1 - f) = (1 - p)(1 + b f)$, soit $b f = p b - (1 - p)$. Et $g$ est concave : c'est un maximum.
:::

:::propriete id=prop-kelly-continu titre="Kelly pour un actif financier"
Rendement au-dessus du taux $\mu$, volatilité $\sigma$, levier $L$. La croissance au-dessus du taux vaut environ $\mu L - \dfrac{\sigma^2 L^2}{2}$, maximale pour $L^* = \dfrac{\mu}{\sigma^2}$.
:::

:::demonstration de=prop-kelly-continu
Pour un mouvement brownien géométrique, le logarithme de la valeur croît en moyenne du rendement, moins la moitié de la variance. Avec un levier $L$, cela donne $\mu L - \sigma^2 L^2 / 2$. La dérivée $\mu - \sigma^2 L$ s'annule en $L^*$.
:::

:::point id=P3 type=nombre reponse="25" unite=%
Chance de gagner : 0,55. Gain pour 1 € misé : 1,50 €. Mise de Kelly, en % ?
:::

## Miser trop {#S5}

:::propriete id=prop-exces titre="Le double de Kelly"
Au double du levier de Kelly, la croissance au-dessus du taux est nulle. Au-delà, elle est négative. À la moitié, il reste les trois quarts de la croissance maximale.
:::

:::demonstration de=prop-exces
On remplace $L$ dans $\mu L - \sigma^2 L^2 / 2$. Avec $L = 2 \mu / \sigma^2$ : $2 \mu^2/\sigma^2 - 2 \mu^2/\sigma^2 = 0$. Avec $L = \mu / (2 \sigma^2)$ : $\mu^2/(2\sigma^2) - \mu^2/(8\sigma^2) = 3\mu^2/(8\sigma^2)$. Le maximum vaut $\mu^2/(2\sigma^2)$ : le rapport est $3/4$.
:::

:::point id=P4 type=nombre reponse="5,5" unite=%
Rendement au-dessus du taux : 10 %. Volatilité : 30 %. Levier : 1. Croissance au-dessus du taux, en % ?
:::

## Comme un quant {#S6}

Le jeu à 60 %, joué 500 fois, par 200 joueurs. Voici la fortune du joueur du milieu, avec 100 € au départ :

```python
from random import random, seed
from statistics import median

def partie(f):
    c = 100
    for i in range(500):
        gagne = random() < 0.6
        c *= 1 + f if gagne else 1 - f
    return c

seed(5)
for f in [0.05, 0.1, 0.2, 0.4, 0.5]:
    x = [partie(f) for i in range(200)]
    print(f, round(median(x), 2))
```

Le sommet est à 0,2. À 0,5, le joueur du milieu a presque tout perdu, dans un jeu pourtant gagnant.

:::exemple titre="Une stratégie à dimensionner"
Rendement estimé au-dessus du taux : 5 %. Volatilité : 10 %. Limite de levier : 3. Quel levier prendre ?

--- solution ---

Levier de Kelly : $0{,}05 \div 0{,}01 = 5$. L'estimation est fragile : on en garde la moitié, soit 2,5. C'est sous la limite de 3. Volatilité du fonds : 25 %, à comparer avec ce que les clients acceptent.
:::

## Récapitulatif {#S7}

:::resume
- Volatilité cible : capital × visée ÷ volatilité de l'actif.
- Budget de perte : perte acceptée ÷ perte par action.
- Kelly : $p - (1 - p)/b$, ou $\mu/\sigma^2$.
- Au double de Kelly, plus de croissance.
- Demi-Kelly : deux fois moins de risque, trois quarts de la croissance.
:::

:::references
- [thorp-2006] couvre : taux de croissance et critère de Kelly ; en anglais, chapitre non ouvert.
- [cfa-programme] couvre : budget de risque et taille des positions ; en anglais.
- [python-tutoriel-fr] couvre : les boucles et les fonctions des programmes.
:::
