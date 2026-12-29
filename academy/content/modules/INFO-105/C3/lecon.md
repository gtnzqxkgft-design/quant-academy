## La publicité qui dit vrai et qui trompe {#S1}

:::presentation
Un prix seul ne se compare à rien. Ici, tu passes des prix aux rendements, des rendements à la richesse, puis d'une durée quelconque à l'année. Trois gestes que l'on retrouve dans chaque rapport de fonds, et trois endroits où l'on se trompe souvent.
:::

:::objectifs
- Calculer le rendement d'un jour, d'une période, d'un portefeuille.
- Composer des rendements et mesurer la pire chute.
- Choisir entre rendement simple et rendement logarithmique.
- Ramener un rendement et un risque à l'année.
:::

## Des prix aux rendements {#S2}

:::definition id=def-simple titre="Rendement simple"
D'un prix $a$ à un prix $b$, le rendement est $\frac{b}{a} - 1$. `t.pct_change()` le calcule d'une ligne à l'autre, pour chaque colonne. Sur toute la période : `t.iloc[-1] / t.iloc[0] - 1`.
:::

:::point id=P1 type=nombre reponse="25" unite="%"
Une action passe de 20 € à 25 €. Quel est son rendement, en % ?
:::

## Des rendements à la richesse {#S3}

:::propriete id=prop-compose titre="Composer"
Des rendements $r_1, r_2, \dots, r_n$ multiplient la richesse par $(1 + r_1)(1 + r_2) \cdots (1 + r_n)$. Avec pandas : `(1 + r).cumprod()`.
:::

:::demonstration de=prop-compose
Après une période, une richesse $W$ devient $W + r_1 W = W(1 + r_1)$. La période suivante part de cette nouvelle richesse et la multiplie par $1 + r_2$. On recommence jusqu'à la dernière.
:::

:::definition id=def-perte titre="Perte maximale"
On compare chaque valeur au plus haut atteint jusque-là : `v / v.cummax() - 1`. Le plus petit de ces nombres est la perte maximale.
:::

:::point id=P2 type=nombre reponse="90" unite="€"
100 € gagnent 50 %, puis perdent 40 %. Combien reste-t-il, en euros ?
:::

## Des rendements qui s'additionnent {#S4}

:::definition id=def-log titre="Rendement logarithmique"
D'un prix $a$ à un prix $b$, c'est $\ln\left(\frac{b}{a}\right)$. Il s'additionne dans le temps. Pour revenir au rendement simple : $\mathrm{e}^{x} - 1$.
:::

:::attention
Entre plusieurs actions d'un même jour, on fait la moyenne des rendements **simples**, selon les parts. Les logarithmes ne conviennent pas.
:::

:::point id=P3 type=nombre reponse="0.3"
Les rendements logarithmiques de deux années valent 0,2 et 0,1. Que vaut celui des deux années ensemble ?
:::

## Ramener à l'année {#S5}

:::propriete id=prop-annee titre="Annualiser un rendement"
Une richesse multipliée par $t$ en $n$ périodes, avec $m$ périodes par an, donne un rendement annuel de $t^{m/n} - 1$.
:::

:::demonstration de=prop-annee
Soit $g$ le rendement annuel. La durée est de $\frac{n}{m}$ années, donc $(1 + g)^{n/m} = t$. On élève les deux côtés à la puissance $\frac{m}{n}$ : $1 + g = t^{m/n}$.
:::

:::propriete id=prop-racine titre="Annualiser un risque"
Si les rendements des périodes sont indépendants et de même écart type $\sigma$, l'écart type de leur somme sur $m$ périodes vaut $\sigma \sqrt{m}$.
:::

:::demonstration de=prop-racine
Les variances de variables indépendantes s'additionnent : la variance de la somme vaut $m \sigma^2$. Sa racine est $\sigma \sqrt{m}$.
:::

:::point id=P4 type=nombre reponse="21" unite="%"
Un placement rapporte 10 % par semestre. Quel est son rendement sur une année, en % ?
:::

## Comme un quant {#S6}

:::exemple titre="Présenter une stratégie"
On te demande : « ta stratégie, elle fait combien ? » Que réponds-tu ?

--- solution ---

Je donne quatre nombres et une durée : le rendement annuel composé, la volatilité annuelle, la perte maximale, le temps passé sous le sommet, et la période testée. Je précise si les dividendes et les frais sont comptés.
:::

:::methode titre="Avant d'annoncer un rendement"
1. Les dividendes sont-ils dans la série ?
2. Les rendements sont-ils composés, et non additionnés ?
3. Combien de périodes par an, vraiment ?
4. La durée est-elle assez longue pour parler d'une année ?
5. La perte maximale est-elle écrite à côté ?
:::

**Ton tour.** Calcule ce que devient 100 € avec +10 % puis −10 %, et recommence avec +20 % puis −20 %. Que remarques-tu ?

## Récapitulatif {#S7}

:::resume
- Rendement simple : `pct_change`, une première case vide.
- Richesse : `(1 + r).cumprod()`, jamais une somme.
- Perte maximale : la valeur, comparée à `cummax`.
- Logarithme : il s'additionne dans le temps, pas entre actions.
- Par an : une puissance pour le gain, une racine pour le risque.
:::

:::references
- [pandas-10-minutes] couvre : les opérations sur les tables ; en anglais.
- [openstax-finance] couvre : rendement, composition et risque ; en anglais.
:::
