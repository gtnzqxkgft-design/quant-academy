## Deux avis, un seul prix {#S1}

:::presentation
Tu sais déjà remonter un arbre. Ici, tu vas comprendre **pourquoi** cela marche, pour n'importe quel dérivé. C'est l'idée la plus importante de la finance quantitative : un prix vient d'une copie, et cette copie se lit aussi comme une moyenne.
:::

:::objectifs
- Construire la copie d'un dérivé quelconque.
- Calculer la probabilité risque-neutre, et dire ce qu'elle n'est pas.
- Démontrer que le prix de la copie est une moyenne actualisée.
- Ajuster la copie sur deux étapes.
:::

## Copier un dérivé {#S2}

:::definition id=def-copie titre="Portefeuille de réplication"
Une action vaut $S_0$ et vaudra $S_u$ ou $S_d$. Un euro placé devient $R$. Un dérivé paiera $V_u$ ou $V_d$. Sa copie contient $\Delta$ actions et un placement qui vaudra $B$ à la fin :
$$\Delta = \frac{V_u - V_d}{S_u - S_d}, \qquad B = V_d - \Delta S_d.$$
Si $B$ est négatif, c'est une dette. La copie coûte $\Delta S_0 + \frac{B}{R}$.
:::

:::attention
La copie n'est exacte qu'aux deux cours prévus par l'arbre.
:::

:::point id=P1 type=nombre reponse="0.5"
Une action finira à 130 € ou 90 €. Un dérivé paiera 20 € ou 0 €. Combien d'actions dans la copie ?
:::

## La probabilité du prix {#S3}

:::definition id=def-q titre="Probabilité risque-neutre"
Si $S_u = u S_0$ et $S_d = d S_0$, on pose
$$q = \frac{R - d}{u - d}.$$
Avec cette probabilité de hausse, l'action rapporte en moyenne autant que le placement : $q S_u + (1 - q) S_d = R S_0$. Il faut $d < R < u$, sinon un gain certain existe.
:::

:::point id=P2 type=nombre reponse="0.6" forme=probabilite
$u = 1{,}1$, $d = 0{,}9$ et $R = 1{,}02$. Quelle est la probabilité risque-neutre d'une hausse ?
:::

## Le prix est une moyenne {#S4}

:::propriete id=prop-prix titre="Prix d'un dérivé sur une étape"
Le coût de la copie est égal à
$$V_0 = \frac{1}{R} \left( q V_u + (1 - q) V_d \right).$$
Avec un taux continu $r$ et une étape de durée $\Delta t$, $\frac{1}{R} = e^{-r \Delta t}$.
:::

:::demonstration de=prop-prix
La copie coûte $\Delta S_0 + \frac{V_d - \Delta d S_0}{R}$. On met $\frac{1}{R}$ en facteur : il reste $\Delta S_0 (R - d) + V_d$. Or $\Delta S_0 = \frac{V_u - V_d}{u - d}$. Le premier terme vaut donc $q (V_u - V_d)$. On obtient $q V_u + (1 - q) V_d$, divisé par $R$.
:::

:::point id=P3 type=nombre reponse="20" unite="€"
$q = 0{,}5$. Un dérivé paie 30 € ou 10,80 €. Un euro placé devient 1,02 €. Quel est son prix ?
:::

## Recopier à chaque étape {#S5}

:::propriete id=prop-auto titre="Copie autofinancée"
Sur plusieurs étapes, on recalcule $\Delta$ à chaque nœud avec les deux cours suivants. L'achat d'actions est payé par l'emprunt, la vente le rembourse. La valeur de la copie ne change pas au moment de l'ajustement. Le prix reste la moyenne actualisée des gains finaux, sous $q$.
:::

:::point id=P4 type=nombre reponse="10" unite="€"
Deux étapes, $q = 0{,}5$ à chaque fois, taux nul. Un dérivé paie 40 € après deux hausses, rien sinon. Quel est son prix ?
:::

## Comme un quant {#S6}

:::exemple titre="Une obligation d'acheter"
Un contrat t'oblige à acheter une action 84 € dans un an. Elle vaut 100 €, un euro placé devient 1,05 €. Que vaut-il ?

--- solution ---

On prend la moyenne sous $q$ de $S_T - 84$, puis on divise par 1,05. La moyenne actualisée de $S_T$ est 100 €. Celle de 84 € est $84 \div 1{,}05 = 80$ €. Le contrat vaut 20 €, sans avoir choisi d'arbre.
:::

:::methode titre="Valoriser un dérivé"
1. Que paie-t-il dans chaque cas ?
2. $d < R < u$ ? Sinon, un gain certain existe.
3. Calcule $q$.
4. Fais la moyenne des gains, puis divise par $R$.
5. Vérifie avec la copie : même prix, et le nombre d'actions en plus.
:::

**Ton tour.** Une action de 100 € vaudra 125 € ou 80 €, taux nul. Copie un droit de la **vendre** 100 €, puis retrouve son prix avec $q$.

## Récapitulatif {#S7}

:::resume
- Un dérivé vaut ce que coûte sa copie.
- $\Delta$ : écart des gains sur écart des cours.
- $q = (R - d) \div (u - d)$ sert au prix, pas à prévoir.
- Prix : moyenne sous $q$, actualisée.
- Sur plusieurs étapes, on ajuste sans ajouter d'argent.
:::

:::references
- [hull-options] couvre : les arbres binomiaux et la valorisation risque-neutre ; ouvrage non vérifié en ligne.
- [mit-18-s096] couvre : la valorisation par absence d'arbitrage ; en anglais.
:::
