## Gagner dans la chute {#S1}

:::presentation
Un marché qui monte depuis un an a un peu plus de chances de continuer que de s'arrêter. Suivre cette tendance, dans les deux sens et sur beaucoup de marchés, est le métier de fonds entiers. Tout tient en trois choix : le sens, la taille, le nombre de marchés.
:::

:::objectifs
- Construire un signal de tendance sans utiliser le futur.
- Régler chaque position sur la volatilité.
- Comprendre l'effet du nombre de marchés.
- Juger la stratégie sur plusieurs périodes.
:::

## Lire une tendance {#S2}

:::definition id=def-tendance titre="Momentum en séries temporelles"
Chaque marché est comparé à **son propre passé** : on parie sur la hausse si son rendement des derniers mois est positif, sur la baisse sinon. On peut aussi comparer deux moyennes mobiles, une courte et une longue.
:::

Moskowitz, Ooi et Pedersen (2012) étudient 58 contrats à terme, sur des indices, des monnaies, des matières premières et des obligations. Ils trouvent un effet de tendance sur chacun, dans leurs données.

:::point id=P1 type=nombre reponse="104"
Prix des trois derniers jours : 100, 103 et 109. Moyenne ?
:::

## Régler la taille {#S3}

:::definition id=def-ciblage titre="Ciblage de volatilité"
$$\text{part du capital} = \frac{\text{volatilité voulue}}{\text{volatilité estimée du marché}}$$

On ajoute un plafond, pour les marchés très calmes.
:::

L'estimation la plus courante donne plus de poids aux jours récents : $s_{t+1}^2 = \lambda s_t^2 + (1 - \lambda) r_t^2$, avec $\lambda$ proche de 0,94.

:::point id=P2 type=nombre reponse="0,4"
Volatilité voulue : 10 %. Marché : 25 %. Part du capital à engager ?
:::

## Beaucoup de marchés {#S4}

:::propriete id=prop-nombre titre="L'effet du nombre"
$n$ paris de même ratio de Sharpe $S$ et de corrélation $\rho$ deux à deux, à risque égal, donnent ensemble

$$\frac{S \sqrt{n}}{\sqrt{1 + (n - 1) \rho}}$$
:::

:::demonstration de=prop-nombre
Prenons des paris de volatilité 1 et de gain moyen $S$. Leur somme gagne $n S$ en moyenne. Sa variance vaut $n + n(n - 1) \rho$. Le ratio est donc $n S / \sqrt{n (1 + (n - 1) \rho)}$, que l'on simplifie par $\sqrt{n}$.
:::

:::point id=P3 type=nombre reponse="1"
16 marchés sans lien, ratio de Sharpe 0,25 sur chacun. Ratio de l'ensemble ?
:::

## Mettre à l'épreuve {#S5}

:::methode titre="Quatre épreuves"
1. Couper l'histoire en périodes : le gain revient-il ?
2. Retirer le meilleur marché : que reste-t-il ?
3. Changer un peu les réglages : le résultat tient-il ?
4. Regarder les retournements brutaux : combien perd-on ?
:::

:::attention
Le suivi de tendance a souvent aidé pendant les longues crises. Il ne protège pas d'une chute d'un seul jour : la veille, il était encore acheteur.
:::

:::point id=P4 type=nombre reponse="3" unite=%
Six paris perdent 1 % chacun, un pari gagne 9 %. Total, en % ?
:::

## Comme en entretien {#S6}

Vingt marchés simulés, chacun avec une petite tendance qui change lentement :

```python
import numpy as np
g = np.random.default_rng(5)
T, N, L = 5000, 20, 100
m = np.zeros((T, N))
for t in range(1, T):
    m[t] = 0.99 * m[t - 1]
    m[t] += g.normal(0, 0.008, N)
r = m + g.normal(0, 1, (T, N))
p = r.cumsum(0)
s = np.sign(p[L:-1] - p[:-L - 1])
h = s * r[L + 1:]
def sharpe(x):
    a = x.mean(0) / x.std(0)
    return a * 252 ** 0.5
u = sharpe(h).mean()
v = sharpe(h.mean(1))
print('un marché :', round(float(u), 2))
print('vingt :', round(float(v), 2))
```

Seul, chaque marché donne un avantage à peine visible. Réunis, ils donnent un ratio plusieurs fois plus grand, parce que leurs tendances simulées n'ont aucun lien. Dans la réalité, elles en ont : le bénéfice est plus petit.

:::exemple titre="« Pourquoi avez-vous perdu en mars ? »"
Fonds de tendance, 40 marchés, 10 % de volatilité voulue. En mars, le marché des actions, haussier depuis un an, chute de 12 % en trois semaines. Le fonds y avait engagé 0,6 fois son capital.

--- solution ---

Perte sur les actions : $0{,}6 \times 12 = 7{,}2$ % au plus, moins si la taille a été réduite en route. Le signal était acheteur, et il lui faut des semaines pour changer. C'est le comportement prévu, pas une panne. Je montrerais les autres marchés du mois et les retournements passés, de taille comparable.
:::

## Récapitulatif {#S7}

:::resume
- Chaque marché contre son propre passé.
- Taille = volatilité voulue ÷ volatilité du marché.
- Beaucoup de marchés peu liés : la racine du nombre.
- Souvent de petites pertes, parfois un grand gain.
- Bon dans les longues crises, mauvais dans les chocs soudains.
:::

:::references
- [moskowitz-ooi-pedersen-2012] couvre : le momentum en séries temporelles ; en anglais, article non ouvert.
- [mit-18-s096] couvre : les séries temporelles et la volatilité ; en anglais, cours avancé.
- [bkm-investments] couvre : le ratio de Sharpe et la diversification ; en anglais, ouvrage non ouvert.
- [numpy-debutants] couvre : les tableaux du programme ; en anglais.
:::
