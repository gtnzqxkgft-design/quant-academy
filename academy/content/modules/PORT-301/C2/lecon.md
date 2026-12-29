## Tout dans A, puis tout dans B {#S1}

:::presentation
Le calcul du premier chapitre est exact, mais il part de nombres mal connus. Un rendement espéré estimé sur vingt ans reste très incertain, et l'optimiseur transforme cette incertitude en paris énormes. Ce chapitre mesure l'erreur, montre deux remèdes simples, puis explique comment vérifier qu'ils marchent.
:::

:::objectifs
- Voir de combien les parts bougent pour une petite erreur.
- Calculer la précision d'un rendement et d'une volatilité.
- Rétrécir une covariance et un rendement.
- Comparer deux méthodes hors échantillon.
:::

Les actifs et les résultats de ce chapitre sont inventés.

## Des parts nerveuses {#S2}

Sans règle sur les parts, le portefeuille qui maximise le rendement par unité de risque suit $\Sigma^{-1}\mu$, où $\mu$ contient les rendements au-delà de l'argent sans risque.

:::propriete id=prop-jumeaux titre="Deux actifs de même volatilité"
Pour une corrélation $\rho$ et des rendements $\mu_1$ et $\mu_2$, la part du premier vaut

$$\frac{\mu_1 - \rho\mu_2}{(1 - \rho)(\mu_1 + \mu_2)}$$
:::

:::demonstration de=prop-jumeaux
L'inverse de la matrice de corrélation est proportionnel à la matrice de lignes $(1 \,; -\rho)$ et $(-\rho \,; 1)$. Les parts sont donc proportionnelles à $\mu_1 - \rho\mu_2$ et $\mu_2 - \rho\mu_1$. Leur somme vaut $(1 - \rho)(\mu_1 + \mu_2)$ : on divise par elle.
:::

Avec $\rho = 0{,}8$, passer de (8 % ; 8 %) à (10 % ; 8 %) fait passer la part du premier de 50 % à 100 %.

:::point id=P1 type=nombre reponse="50" unite="%"
Deux actifs ont la même volatilité et le même rendement estimé. Leur corrélation vaut 0,8. Quelle est la part du premier, en % ?
:::

## Ce que l'on sait vraiment {#S3}

:::propriete id=prop-erreur titre="Précision des estimations"
- Rendement moyen annuel, sur $T$ années : erreur type $\frac{\sigma}{\sqrt{T}}$.
- Volatilité, sur $n$ jours : erreur relative d'environ $\frac{1}{\sqrt{2n}}$ pour des rendements normaux.
- Pour $n$ actifs, il y a $\frac{n(n + 1)}{2}$ variances et covariances à estimer.
:::

:::demonstration de=prop-erreur
La moyenne de $T$ rendements annuels indépendants, de variance $\sigma^2$, a pour variance $\frac{\sigma^2}{T}$. Son écart-type est donc $\frac{\sigma}{\sqrt{T}}$. Découper chaque année en jours ne change rien : la somme des rendements logarithmiques ne dépend que du premier et du dernier prix.
:::

:::attention
Quand il y a plus d'actifs que de jours, la matrice de covariance n'est pas inversible. Des portefeuilles semblent alors sans risque, alors qu'ils ne le sont pas.
:::

:::point id=P2 type=nombre reponse="3"
La volatilité d'un actif est de 15 % par an. Tu l'observes pendant 25 ans. Quelle est l'erreur type de son rendement moyen, en points ?
:::

## Rétrécir {#S4}

:::definition id=def-retrecir titre="Rétrécissement"
On mélange la matrice mesurée $S$ avec une cible simple $F$ :

$$\Sigma_{\delta} = \delta F + (1 - \delta) S \qquad 0 \leq \delta \leq 1$$

La cible peut garder les variances et mettre les covariances à zéro, ou donner la même corrélation à toutes les paires. Le même mélange s'applique aux rendements, avec leur moyenne pour cible.
:::

Une cible inversible rend le mélange inversible dès que $\delta > 0$. La méthode de Ledoit et Wolf choisit $\delta$ à partir des données.

:::exemple titre="Une paire adoucie"
Les variances valent 9 et 16, la covariance mesurée 9. La cible a une covariance nulle, et $\delta = 0{,}2$. Que devient la corrélation ?

--- solution ---

Corrélation mesurée : $9 \div (3 \times 4) = 0{,}75$. Covariance rétrécie : $0{,}8 \times 9 = 7{,}2$. Nouvelle corrélation : $7{,}2 \div 12 = 0{,}6$.
:::

:::point id=P3 type=nombre reponse="0.6"
Une corrélation mesurée vaut 0,8. La cible vaut 0,4 et $\delta = 0{,}5$. Quelle corrélation utilises-tu ?
:::

## Juger sur des jours nouveaux {#S5}

:::definition id=def-hors titre="Contrôle hors échantillon"
On estime sur une période, on fixe les parts, puis on mesure le résultat sur la période **suivante**. On avance ensuite la fenêtre, et on recommence.
:::

Sans rétrécissement ni borne, la variance réelle du portefeuille de variance minimale dépasse la variance annoncée d'un facteur d'environ $\frac{1}{(1 - n/T)^2}$, pour $n$ actifs et $T$ jours. Ce résultat est donné sans démonstration, pour des rendements normaux.

:::attention
Une période de test utilisée pour choisir un réglage ne peut plus servir à le juger.
:::

:::point id=P4 type=nombre reponse="50" unite="%"
La volatilité annoncée était de 6 %. Elle a été de 9 %. De combien de % est-elle plus haute que prévu ?
:::

## Comme un quant {#S6}

:::methode titre="Avant de faire confiance à un portefeuille optimisé"
1. Change un rendement d'un point : les parts restent-elles raisonnables ?
2. Compare le nombre d'actifs et le nombre de jours.
3. Rétrécis la covariance, et rapproche les rendements de leur moyenne.
4. Mets des bornes.
5. Compare hors échantillon avec un partage en parts égales.
:::

**Ton tour.** Avec NumPy, simule 60 jours de rendements pour 30 actifs sans lien. Calcule le portefeuille de variance minimale, puis sa variance sur 1 000 nouveaux jours. Recommence avec $\delta = 0{,}5$.

## Récapitulatif {#S7}

:::resume
- L'optimiseur amplifie les erreurs.
- Rendement : $\frac{\sigma}{\sqrt{T}}$, il faut de la durée.
- Plus d'actifs que de jours : matrice non inversible.
- Rétrécir : un peu de biais, bien moins de bruit.
- Juger sur des données jamais vues.
:::

:::references
- [mit-18-s096] couvre : la théorie du portefeuille et l'estimation des paramètres ; en anglais.
:::
