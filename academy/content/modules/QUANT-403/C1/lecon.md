## Cinq, ou six ? {#S1}

:::presentation
Peut-on prévoir un rendement avec les précédents ? Avant de construire une stratégie, on mesure le lien entre les jours, on le teste, et on le compare aux frais. Beaucoup de liens existent. Très peu rapportent.
:::

:::objectifs
- Calculer une autocorrélation et un ratio de variance.
- Lire un ratio : ça continue, ou ça revient.
- Conclure un test sans confondre certitude et importance.
- Repérer les liens trompeurs et ceux que les frais effacent.
:::

## Un lien d'un jour à l'autre {#S2}

:::definition id=def-auto titre="Autocorrélation"
Pour des rendements $r_t$ de moyenne nulle, l'autocorrélation de retard $k$ est

$$\rho_k = \frac{\sum r_t \, r_{t+k}}{\sum r_t^2}$$

Si le lien ne passe que par la veille, la meilleure prévision est $\rho_1 r_t$.
:::

:::point id=P1 type=nombre reponse="-0,4" unite=%
Autocorrélation : 0,1. Aujourd'hui : −4 %. Moyenne nulle. Prévision pour demain, en % ?
:::

## Un jour, ou plusieurs {#S3}

:::definition id=def-ratio titre="Ratio de variance"
Variance du rendement sur $q$ jours, divisée par $q$ fois la variance d'un jour :

$$VR(q) = \frac{\mathrm{Var}(r_1 + \cdots + r_q)}{q \, \mathrm{Var}(r_1)}$$
:::

:::propriete id=prop-ratio titre="Le ratio et les autocorrélations"
$$VR(q) = 1 + 2 \sum_{k=1}^{q-1} \left(1 - \frac{k}{q}\right) \rho_k$$

Pour une marche aléatoire, $VR(q) = 1$ à tous les horizons.
:::

:::demonstration de=prop-ratio
Notons $s^2$ la variance d'un jour. La variance d'une somme est la somme des variances et de toutes les covariances. Il y a $q$ variances, et, pour chaque retard $k$, $q - k$ couples de jours, comptés deux fois, de covariance $\rho_k s^2$. Donc

$$\mathrm{Var}(r_1 + \cdots + r_q) = q s^2 + 2 \sum_{k=1}^{q-1} (q - k) \rho_k s^2$$

On divise par $q s^2$.
:::

:::point id=P2 type=nombre reponse="1,2"
Variance d'un jour : 4. Variance de cinq jours : 24. Ratio de variance ?
:::

## Ce que dit un test {#S4}

:::definition id=def-ljung titre="Test de Ljung-Box"
Avec $n$ jours et $m$ retards :

$$Q = n(n + 2) \sum_{k=1}^{m} \frac{\rho_k^2}{n - k}$$

Sans aucun lien, $Q$ suit à peu près une loi du khi-deux à $m$ degrés de liberté. Un $Q$ trop grand fait rejeter l'absence de lien.
:::

:::attention
Un rejet dit : « il y a sans doute un lien ». Il ne dit ni sa taille, ni son sens, ni qu'il durera, ni qu'il paiera les frais.
:::

:::point id=P3 type=nombre reponse="3"
400 jours. Autocorrélation : 0,15. Combien d'erreurs types au-dessus de zéro ?
:::

## Du lien à l'argent {#S5}

:::methode titre="Quatre questions avant d'y croire"
1. Les prix étaient-ils vraiment disponibles, au moment dit ?
2. Le lien vient-il du va-et-vient entre prix d'achat et de vente ?
3. Reste-t-il quelque chose après les frais ?
4. Le lien existe-t-il encore sur les années les plus récentes ?
:::

:::point id=P4 type=nombre reponse="0,1" unite=%
Autocorrélation : 0,1. Hier : +3 %. Frais d'un aller-retour : 0,2 %. Gain attendu, en % ?
:::

## Comme en entretien {#S6}

Une série avec un petit lien, puis les mêmes jours mélangés au hasard :

```python
import numpy as np
g = np.random.default_rng(4)
n, f = 10000, 0.12
u = g.normal(0, 1, n)
r = np.zeros(n)
for i in range(1, n):
    r[i] = f * r[i - 1] + u[i]
def ratio(x, q):
    s = x.reshape(-1, q).sum(1)
    return s.var() / (q * x.var())
m = g.permutation(r)
for q in (2, 5, 20):
    print(q, 'jours :',
          round(float(ratio(r, q)), 2),
          'mélangés :',
          round(float(ratio(m, q)), 2))
```

Mélanger les jours garde les mêmes rendements et détruit leur ordre : le ratio revient près de 1. C'est une bonne façon de savoir ce que donnerait le hasard.

:::exemple titre="« J'ai trouvé une action prévisible »"
Petite société, prix de clôture, autocorrélation 0,25 sur 900 jours. Volatilité quotidienne 2 %. Frais d'un aller-retour : 1 %.

--- solution ---

Erreur type : $1 \div 30 \approx 0{,}033$. Le lien fait plus de sept erreurs types : il existe. Mais après un jour ordinaire de 2 %, le gain attendu est de 0,5 %, moitié moins que les frais. Et une petite société affiche souvent un prix en retard. Je vérifierais l'heure des échanges avant toute chose.
:::

## Récapitulatif {#S7}

:::resume
- Ratio au-dessus de 1 : ça continue. En dessous : ça revient.
- Un ratio de 1 peut cacher des liens contraires.
- Significatif ne veut pas dire important.
- Prix en retard, achat-vente : des liens trompeurs.
- Un lien doit encore payer ses frais.
:::

:::references
- [lo-mackinlay-1988] couvre : le ratio de variance et le rejet de la marche aléatoire ; en anglais, article non ouvert.
- [mit-18-s096] couvre : l'analyse des séries temporelles ; en anglais, cours avancé.
- [bkm-investments] couvre : l'efficience des marchés et les anomalies ; en anglais, ouvrage non ouvert.
- [numpy-debutants] couvre : les tableaux du programme ; en anglais.
:::
