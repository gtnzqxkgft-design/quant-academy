## Deux chemins, une arrivée {#S1}

:::presentation
Un rendement moyen cache le voyage. Ce chapitre mesure la partie la plus dure du voyage : la baisse depuis le dernier sommet, sa durée, et la règle qui la limite.
:::

:::objectifs
- Calculer un creux, le pire creux et sa durée.
- Trouver la hausse nécessaire pour revenir au sommet.
- Estimer le creux normal d'une stratégie.
- Écrire et tester une règle de réduction du risque.
:::

## Mesurer un creux {#S2}

:::definition id=def-creux titre="Creux (drawdown)"
Valeur $V_t$ et plus haut atteint $H_t = \max(V_0, \dots, V_t)$ :

$$D_t = 1 - \frac{V_t}{H_t}$$

Le **pire creux** est le plus grand des $D_t$. La **durée sous le sommet** va d'un plus haut au jour où il est retrouvé.
:::

:::point id=P1 type=nombre reponse="20" unite=%
Un fonds a atteint 150. Il vaut 120. Creux, en % ?
:::

## Revenir au sommet {#S3}

:::propriete id=prop-retour titre="Hausse nécessaire"
Après un creux $D$, il faut gagner

$$\frac{D}{1 - D}$$

| Creux | Hausse nécessaire |
|---|---|
| 10 % | 11 % |
| 20 % | 25 % |
| 50 % | 100 % |
| 80 % | ? |
:::

:::demonstration de=prop-retour
Il reste $H(1 - D)$. Il faut $g$ tel que $H (1 - D)(1 + g) = H$. Donc $1 + g = \dfrac{1}{1 - D}$ et $g = \dfrac{D}{1 - D}$.
:::

:::point id=P2 type=nombre reponse="400" unite=%
Un fonds perd 80 %. Hausse nécessaire pour revenir au sommet, en % ?
:::

## À quoi s'attendre {#S4}

:::propriete id=prop-moyen titre="Le creux d'un modèle simple"
Gains non réinvestis, rendement $\mu$, volatilité $\sigma$, ratio de Sharpe $S = \mu / \sigma$. Après un temps assez long, le creux suit une loi exponentielle :

$$P(D > d) = e^{-d/m} \qquad m = \frac{\sigma^2}{2 \mu} = \frac{\sigma}{2 S}$$
:::

:::demonstration de=prop-moyen
Le creux est un mouvement brownien de tendance $-\mu$, repoussé en 0. Quand sa densité $f$ ne change plus, elle vérifie $\dfrac{\sigma^2}{2} f'' + \mu f' = 0$. La solution d'aire 1, nulle à l'infini, est $f(x) = \dfrac{1}{m} e^{-x/m}$ avec $m = \dfrac{\sigma^2}{2 \mu}$. Sa moyenne est $m$.
:::

:::attention
Les vrais marchés ont des chutes plus brutales que ce modèle. Le creux réel est souvent plus profond : la formule donne un minimum raisonnable, pas une limite.
:::

:::point id=P3 type=nombre reponse="10" unite=%
Volatilité : 18 %. Ratio de Sharpe : 0,9. Creux moyen selon le modèle, en % ?
:::

## Réduire après une perte {#S5}

:::definition id=def-regle titre="Règle de réduction"
On fixe un creux maximal $L$. La part investie vaut

$$\max\left(0, 1 - \frac{D}{L}\right)$$

Le fonds se rapproche de sa limite sans l'atteindre, tant que les cours ne sautent pas. En échange, il profite moins des rebonds.
:::

:::point id=P4 type=nombre reponse="75" unite=%
Creux de 4 %, limite de 16 %. Part investie, en % ?
:::

## Comme un quant {#S6}

Quatre siècles simulés pour chaque stratégie, avec 10 % de volatilité :

```python
from random import gauss, seed

seed(3)
s, h, n = 0.1, 1 / 250, 100000
for sharpe in [0.5, 1, 2]:
    x = haut = t = bas = 0
    for i in range(n):
        z = gauss(0, 1)
        x += sharpe * s * h
        x += s * h ** 0.5 * z
        haut = max(haut, x)
        t += haut - x
        bas += x < haut
    m = round(100 * t / n, 1)
    j = round(100 * bas / n)
    print(sharpe, m, '%', j, '%')
```

Première colonne : le ratio de Sharpe. Deuxième : le creux moyen, un peu plus petit que la formule, car on ne regarde qu'une fois par jour. Troisième : la part des jours passés sous le sommet.

:::exemple titre="Présenter un creux à un client"
Une stratégie a 12 % de volatilité et un Sharpe de 0,75. Que dire avant de l'ouvrir aux clients ?

--- solution ---

Creux moyen : $12 \div 1{,}5 = 8$ %. Un creux de 16 %, deux fois plus profond, occupe environ 13 % du temps. Il faut donc l'annoncer, et fixer une limite nettement plus loin, avec une règle de réduction écrite.
:::

## Récapitulatif {#S7}

:::resume
- Creux : baisse depuis le plus haut atteint.
- Remontée nécessaire : $D/(1 - D)$.
- Creux moyen d'un modèle simple : $\sigma/(2S)$.
- Le pire creux grandit avec le temps.
- Une règle de réduction s'écrit à froid et se teste.
:::

:::references
- [magdon-ismail-2004] couvre : lien entre creux maximal, rendement, volatilité et durée ; en anglais, résumé lu.
- [cfa-programme] couvre : mesures de risque et de performance ; en anglais.
- [python-tutoriel-fr] couvre : les boucles et les conditions des programmes.
:::
