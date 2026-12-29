## Un an ou seize ans {#S1}

:::presentation
Un backtest se résume en quelques nombres : un gain annuel, une volatilité, un ratio de Sharpe, une pire baisse. Chacun est mesuré sur un échantillon, donc avec une erreur. Ce chapitre calcule ces nombres, puis la marge d'erreur du plus célèbre d'entre eux.
:::

:::objectifs
- Annualiser un gain et une volatilité, et savoir quand c'est faux.
- Calculer un ratio de Sharpe et l'effet du levier.
- Mesurer la profondeur et la durée d'une baisse.
- Donner l'erreur type d'un Sharpe.
:::

## Du jour à l'année {#S2}

:::propriete id=prop-racine titre="Annualiser"
Avec $n$ périodes **indépendantes** par an, un gain moyen $m$ et une volatilité $s$ par période :
$$\text{gain annuel} = n \, m, \qquad \text{volatilité annuelle} = \sqrt{n} \; s.$$
:::

:::demonstration de=prop-racine
Le rendement additionné vaut $R_1 + \dots + R_n$. Son espérance est $n \, m$. Les périodes étant indépendantes, les variances s'additionnent : la variance vaut $n \, s^2$, et l'écart-type $\sqrt{n} \; s$.
:::

On prend souvent 252 jours de bourse par an, et $\sqrt{252} \approx 15{,}9$. De tête, 256 jours donnent exactement 16.

:::exemple titre="Quand la racine du temps se trompe"
Deux mois ont chacun une volatilité de 1 %, avec une corrélation $\rho$. Quelle est la volatilité sur deux mois ?

--- solution ---

La variance de la somme est $1 + 1 + 2\rho = 2(1 + \rho)$. Sans corrélation, on trouve $\sqrt{2} \approx 1{,}41$ %. Avec $\rho = 0{,}62$, on trouve $\sqrt{3{,}24} = 1{,}8$ %. Annualiser par la racine du temps sous-estimerait le risque, et gonflerait le Sharpe.
:::

:::point id=P1 type=nombre reponse="24" unite=%
La volatilité d'un jour est de 1,5 %. Quelle est la volatilité sur 256 jours indépendants, en % ?
:::

## Le ratio de Sharpe {#S3}

:::definition id=def-sharpe titre="Ratio de Sharpe"
$$S = \frac{G - r_f}{\sigma},$$
avec $G$ le gain annuel, $r_f$ le taux sans risque et $\sigma$ la volatilité annuelle. Le Sharpe annuel vaut $\sqrt{n}$ fois le Sharpe d'une période, si les périodes sont indépendantes.
:::

Emprunter au taux sans risque pour augmenter la mise ne change pas le Sharpe : le gain excédentaire et la volatilité sont multipliés par le même nombre.

:::attention
Le Sharpe ignore la forme des pertes. Une stratégie qui gagne un peu très souvent, et perd énormément très rarement, peut avoir un Sharpe magnifique jusqu'à l'accident.
:::

:::point id=P2 type=nombre reponse="0,5"
Gain annuel : 11 %. Taux sans risque : 3 %. Volatilité : 16 %. Quel est le ratio de Sharpe ?
:::

## Les baisses {#S4}

:::definition id=def-baisse titre="Baisse depuis le sommet (drawdown)"
$$D_t = \frac{V_t}{\max_{u \leq t} V_u} - 1.$$
La **baisse maximale** est la plus forte de ces baisses. On regarde aussi sa durée : le temps passé avant de revoir le sommet.
:::

:::exemple titre="Remonter la pente"
Après une perte de 60 %, quel gain ramène au départ ?

--- solution ---

Il reste 40 € sur 100. Il faut gagner 60 € à partir de 40, soit 150 %.
:::

La baisse maximale est un record : elle ne peut que s'aggraver quand on ajoute des années. Celle du futur peut dépasser celle du test.

:::point id=P3 type=nombre reponse="20" unite=%
Un portefeuille atteint 250 €, puis redescend à 200 €. Quelle est la baisse, en % ?
:::

## La marge d'erreur {#S5}

:::propriete id=prop-erreur titre="Erreur type d'un Sharpe"
Pour $T$ rendements indépendants de loi normale, et un Sharpe **par période** $S$ :
$$\text{erreur type} \approx \sqrt{\frac{1 + S^2/2}{T}}.$$
Pour un Sharpe annuel, cela donne environ $\dfrac{1}{\sqrt{\text{nombre d'années}}}$.
:::

:::demonstration de=prop-erreur
La moyenne estimée a pour variance $\sigma^2 / T$. L'écart-type estimé a pour variance environ $\sigma^2 / (2T)$, et les deux erreurs sont indépendantes pour une loi normale. Une petite erreur $a$ sur $\mu$ et $b$ sur $\sigma$ change $S = \mu / \sigma$ de
$$\frac{a}{\sigma} - \frac{\mu}{\sigma^2} \, b.$$
La variance de cette somme est $\dfrac{1}{T} + \dfrac{\mu^2}{\sigma^4} \cdot \dfrac{\sigma^2}{2T} = \dfrac{1 + S^2/2}{T}$.
:::

Des données plus fréquentes ne réduisent presque pas cette erreur : seule la durée compte. Un vrai Sharpe de 0,5 demande environ 16 ans pour dépasser deux erreurs types.

:::point id=P4 type=nombre reponse="0,2"
Quelle est environ l'erreur type d'un Sharpe annuel mesuré sur 25 ans ?
:::

## Comme un quant {#S6}

:::exemple titre="La meilleure de cent"
On teste 100 stratégies sans valeur, un an chacune. La meilleure affiche un Sharpe de 2,5. Faut-il la croire ?

--- solution ---

Non. Chaque Sharpe mesuré se disperse autour de 0 avec une erreur type d'environ 1. Le plus grand de cent tirages indépendants d'une loi normale vaut en moyenne 2,5. Ce résultat est exactement ce que le hasard produit.
:::

Présente toujours quatre informations ensemble : le Sharpe, la durée, l'erreur type et le nombre d'essais.

## Récapitulatif {#S7}

:::resume
- Gain : fois le temps. Volatilité : fois sa racine, si les périodes sont indépendantes.
- Sharpe : gain excédentaire sur volatilité.
- Baisse : depuis le dernier sommet.
- Erreur type du Sharpe : un sur racine des années.
- Le levier ne change pas le Sharpe.
:::

:::references
- [lo-2002] couvre : l'erreur type du ratio de Sharpe et l'effet des rendements corrélés sur l'annualisation ; résumé lu, article non ouvert.
- [bailey-2014] couvre : le lien entre nombre d'essais et Sharpe du meilleur ; notice et résumé lus, article non ouvert.
- [mit-18-05] couvre : l'erreur type d'une moyenne et les intervalles de confiance.
:::
