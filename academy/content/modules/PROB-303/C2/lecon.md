## L'élastique {#S1}

:::presentation
Certaines séries reviennent vers leur moyenne comme tirées par un élastique : un écart de taux, une température, un stock. Ce chapitre apprend à mesurer la force de cet élastique, à choisir le bon modèle, puis à prévoir en disant de combien l'on peut se tromper.
:::

:::objectifs
- Trouver la moyenne et la variance d'un AR(1).
- Calculer une autocorrélation et une demi-vie.
- Distinguer une mémoire qui s'éteint d'un écho qui s'arrête.
- Choisir un modèle, l'estimer et vérifier ses restes.
- Prévoir à plusieurs jours, avec une marge d'erreur.
:::

## Une part d'hier {#S2}

:::definition id=def-ar titre="Modèle AR(1)"
$x_t = c + f\,x_{t-1} + e_t$ : une constante, une part $f$ de la valeur d'hier, et un hasard $e_t$ de moyenne nulle, sans lien avec le passé. Avec $p$ jours de mémoire directe, on parle d'AR(p).
:::

:::propriete id=prop-ar titre="Moyenne et variance d'un AR(1)"
Si $-1 < f < 1$, la série est stationnaire. Sa moyenne vaut $\frac{c}{1 - f}$ et sa variance $\frac{\sigma^2}{1 - f^2}$, où $\sigma^2$ est la variance de chaque hasard.
:::

:::demonstration de=prop-ar
La moyenne $m$ ne change pas d'un jour à l'autre : $m = c + fm$, donc $m = \frac{c}{1 - f}$. La variance $V$ non plus. Comme $e_t$ est sans lien avec $x_{t-1}$, on a $V = f^2 V + \sigma^2$, donc $V = \frac{\sigma^2}{1 - f^2}$.
:::

:::point id=P1 type=nombre reponse="30"
$x_t = 6 + 0{,}8\,x_{t-1} + e_t$. Autour de quelle moyenne cette série varie-t-elle ?
:::

## Combien de temps se souvient-elle ? {#S3}

:::propriete id=prop-memoire titre="Mémoire d'un AR(1)"
L'autocorrélation de retard $k$ vaut $f^k$. La **demi-vie** est le nombre de jours au bout duquel l'écart prévu est divisé par 2 : $\frac{\ln 0{,}5}{\ln f}$, pour $f$ entre 0 et 1.
:::

:::demonstration de=prop-memoire
Notons $y_t$ l'écart à la moyenne : $y_t = f y_{t-1} + e_t$. On multiplie par $y_{t-k}$ et l'on prend l'espérance. Le hasard $e_t$ est sans lien avec le passé, donc la covariance de retard $k$ vaut $f$ fois celle de retard $k - 1$. On part de la variance et l'on multiplie $k$ fois par $f$.
:::

:::point id=P2 type=nombre reponse="0.81"
Un AR(1) a un coefficient de 0,9. Que vaut son autocorrélation de retard 2 ?
:::

## L'écho {#S4}

:::definition id=def-ma titre="Modèle MA(1)"
$x_t = m + e_t + b\,e_{t-1}$ : le choc du jour, et une part $b$ du choc d'hier. Après un jour, le choc a disparu. On choisit $-1 < b < 1$, pour pouvoir retrouver les chocs à partir des valeurs.
:::

:::propriete id=prop-ma titre="Autocorrélation d'un MA(1)"
Elle vaut $\frac{b}{1 + b^2}$ au retard 1, et 0 à tous les retards suivants.
:::

:::demonstration de=prop-ma
Les chocs sont sans lien entre eux. La variance vaut $\sigma^2 + b^2 \sigma^2$. Entre $x_t$ et $x_{t-1}$, le seul choc commun est $e_{t-1}$ : la covariance vaut $b\sigma^2$. Entre $x_t$ et $x_{t-2}$, aucun choc n'est commun : la covariance est nulle.
:::

:::point id=P3 type=nombre reponse="0.4"
$x_t = e_t + 0{,}5\,e_{t-1}$. Que vaut l'autocorrélation de retard 1 ?
:::

## Quel modèle choisir ? {#S5}

:::definition id=def-partielle titre="Autocorrélation partielle"
Le lien entre $x_t$ et $x_{t-k}$ quand on tient déjà compte des dates situées entre les deux. On l'appelle souvent PACF.
:::

| Modèle | Autocorrélation totale | Partielle |
|---|---|---|
| AR(p) | descend peu à peu | s'arrête après p |
| MA(q) | s'arrête après q | descend peu à peu |
| ARMA(p, q) | descend peu à peu | descend peu à peu |

Un AR s'estime par moindres carrés : on régresse aujourd'hui sur hier. Un MA demande le maximum de vraisemblance, car on ne voit pas les chocs. L'erreur-type du coefficient d'un AR(1) vaut à peu près $\sqrt{\frac{1 - f^2}{n}}$. Pour départager deux modèles, on compare leur AIC : le plus petit gagne.

:::point id=P4 type=nombre reponse="0.6"
Série de moyenne nulle. Somme des produits d'aujourd'hui par hier : 12. Somme des carrés d'hier : 20. Coefficient estimé ?
:::

## Prévoir, et vérifier {#S6}

:::propriete id=met-prevoir titre="Prévision à plusieurs jours"
Pour un AR(1) de moyenne $m$, la prévision à $h$ jours vaut $m + f^h (x - m)$. La variance de l'erreur vaut $\sigma^2(1 + f^2 + \dots + f^{2(h-1)})$. Un intervalle à 95 % prend environ 1,96 écart-type de chaque côté, si les hasards sont normaux.
:::

:::attention
Cette marge suppose que le modèle est juste et que son coefficient est connu. En vrai, on l'a estimé : l'erreur réelle est un peu plus grande.
:::

:::point id=P5 type=nombre reponse="12"
Moyenne : 10. Coefficient : 0,5. La série vaut 18 aujourd'hui. Que prévois-tu pour dans deux jours ?
:::

## Comme un quant {#S7}

:::exemple titre="Lire une sortie de logiciel"
AR(1) estimé sur 500 jours : constante 0,6, coefficient 0,85, erreur-type 0,02, variance des hasards 0,37. Dernière valeur : 6.

--- solution ---

1. **Moyenne** : $0{,}6 \div 0{,}15 = 4$.
2. **Écart-type de la série** : $1 - 0{,}85^2 = 0{,}2775$, puis $\sqrt{0{,}37 \div 0{,}2775} \approx 1{,}15$.
3. **Distance** : $(6 - 4) \div 1{,}15 \approx 1{,}7$ écart-type. C'est haut, sans être rare.
4. **Demi-vie** : $\ln 0{,}5 \div \ln 0{,}85 \approx 4{,}3$ jours.
5. **Prévision** : $4 + 0{,}85 \times 2 = 5{,}7$ demain.
:::

**Ton tour.** Prends la température de ta ville à midi pendant dix jours. Retire la moyenne, puis estime le coefficient avec deux sommes.

## Récapitulatif {#S8}

:::resume
- AR(1) : une part d'hier, plus un hasard.
- Moyenne $\frac{c}{1 - f}$, autocorrélation $f^k$.
- MA(1) : un écho d'un jour, puis rien.
- AR : la partielle se coupe. MA : la totale se coupe.
- Prévision : l'écart fond, la moyenne reste.
- Les restes doivent être du bruit.
:::

:::references
- [mit-18-s096] couvre : les modèles AR, MA et ARMA, leur estimation et leur usage en finance ; en anglais.
- [hyndman-prevision] couvre : le choix d'un modèle ARIMA, l'autocorrélation partielle et la prévision ; en anglais.
:::
