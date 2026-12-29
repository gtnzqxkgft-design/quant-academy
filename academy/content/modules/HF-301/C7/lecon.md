## Quatorze pour cent {#S1}

:::presentation
Un gérant annonce un gain. Ce chapitre apprend à le découper : ce que le marché a donné, ce que le risque explique, ce que le rapport embellit, et ce que la chance suffit à produire. Tous les fonds cités sont inventés.
:::

:::objectifs
- Estimer l'alpha et le bêta d'un fonds.
- Comparer deux fonds par leur ratio de Sharpe et leur chute maximale.
- Corriger une volatilité lissée.
- Corriger une moyenne qui oublie les fonds disparus.
- Dire si un bon passé peut venir du hasard.
:::

## Le marché et le gérant {#S2}

:::definition id=def-alpha-beta titre="Alpha et bêta"
On trace le résultat du fonds en face de celui du marché, tous deux comptés au-dessus du taux sans risque. La pente de la droite est le **bêta** : de combien le fonds suit le marché. Sa hauteur en zéro est l'**alpha** : ce qu'il gagne quand le marché ne donne rien.
:::

:::propriete id=prop-alpha titre="Calculer l'alpha"
Alpha = rendement du fonds − [taux sans risque + bêta × (rendement du marché − taux sans risque)]. Le crochet est le gain d'un mélange d'indice et de placement sans risque, de même bêta.
:::

:::demonstration de=prop-alpha
On place une part $\beta$ dans l'indice, et $1 - \beta$ au taux sans risque $r$. Le mélange rapporte $\beta m + (1 - \beta) r = r + \beta (m - r)$. Son bêta vaut $\beta$. L'alpha est ce que le fonds rapporte de plus que ce mélange.
:::

:::point id=P1 type=nombre reponse="3" unite="%"
Un fonds a fait 9 %, le marché 11 %, le placement sans risque 1 %. Son bêta est de 0,5. Quel est son alpha ?
:::

## Le prix du risque {#S3}

:::definition id=def-mesures titre="Sharpe et chute maximale"
**Ratio de Sharpe** : rendement au-dessus du taux sans risque, divisé par la volatilité. **Chute maximale** : la plus grande perte entre un sommet et le creux qui le suit, en pourcentage du sommet.
:::

Après une perte de 20 %, il reste 80. Pour revenir à 100, il faut gagner 25 %.

:::point id=P2 type=nombre reponse="0.5"
Rendement : 12 %. Taux sans risque : 3 %. Volatilité : 18 %. Quel est le ratio de Sharpe ?
:::

## Trop lisse {#S4}

:::propriete id=prop-lissage titre="L'effet d'un lissage"
Si le rendement publié est la moyenne de la période et de la précédente, et si les vrais rendements sont indépendants, la volatilité publiée est la vraie divisée par $\sqrt{2}$. Le ratio de Sharpe est donc multiplié par $\sqrt{2}$.
:::

:::demonstration de=prop-lissage
Soit $\sigma^2$ la variance d'un vrai rendement. Pour deux rendements indépendants $a$ et $b$, la variance de $\frac{a + b}{2}$ est $\frac{\sigma^2 + \sigma^2}{4} = \frac{\sigma^2}{2}$. L'écart-type est donc $\frac{\sigma}{\sqrt{2}}$. Le gain moyen, lui, ne change pas.
:::

:::attention
Un bêta calculé sur des valeurs lissées est lui aussi trop petit. Une partie du marché passe alors pour de l'alpha.
:::

:::point id=P3 type=nombre reponse="3" unite="%"
Vrais rendements : 8 %, puis −2 %. Le fonds publie la moyenne des deux. Qu'affiche-t-il le second mois ?
:::

## Les disparus {#S5}

:::definition id=def-survivants titre="Survivants et passé ajouté"
**Biais du survivant** : on calcule la moyenne sans les fonds fermés. **Passé ajouté** : un fonds entre dans une base de données après de bonnes années, et ces années sont comptées. Les deux tirent la moyenne vers le haut.
:::

:::point id=P4 type=nombre reponse="2" unite="%"
La moitié des fonds survit, avec 10 % par an. L'autre moitié perdait 6 % par an avant de fermer. Quelle est la vraie moyenne ?
:::

## La part de chance {#S6}

:::propriete id=prop-preuve titre="Combien de temps pour prouver un alpha"
Si l'alpha annuel moyen est $a$ et bouge de $s$ d'une année à l'autre, son erreur type après $T$ années est $\frac{s}{\sqrt{T}}$. Il atteint 2 erreurs types quand $T = \left(\frac{2s}{a}\right)^2$.
:::

:::demonstration de=prop-preuve
On veut $a = 2 \times \frac{s}{\sqrt{T}}$. Donc $\sqrt{T} = \frac{2s}{a}$, et l'on élève au carré.
:::

:::attention
Ce calcul vaut pour un fonds choisi d'avance. Pour le meilleur de mille fonds, le seuil doit monter.
:::

:::point id=P5 type=nombre reponse="2" unite="%"
Un alpha bouge de 8 % d'une année à l'autre. On a 16 années. Quelle est l'erreur type de la moyenne ?
:::

## Comme un quant {#S7}

:::exemple titre="Lire le rapport d'un fonds"
Un fonds annonce 10 % par an, 4 % de volatilité et un bêta presque nul, depuis cinq ans. Que vérifies-tu ?

--- solution ---

1. **Les prix** : qui évalue les positions, et à quel rythme ? Quatre pour cent de volatilité peuvent cacher un lissage.
2. **Le risque caché** : que fait le fonds un très mauvais mois ? On demande la chute maximale.
3. **Les absents** : combien de fonds la société a-t-elle fermés ?
4. **Le hasard** : cinq années, c'est court. On calcule le nombre d'erreurs types.
5. **Les frais** : le rendement annoncé est-il avant ou après frais ?
:::

**Ton tour.** Choisis un fonds dont le rapport est public. Écris les cinq questions que tu poserais, dans l'ordre.

## Récapitulatif {#S8}

:::resume
- Alpha : ce que le marché n'explique pas.
- Bêta nul ne veut pas dire sans risque.
- Sharpe : gain au-dessus du sans risque, sur volatilité.
- Lissage : volatilité trop basse.
- Survivants : moyenne trop haute.
- Un alpha se prouve en années, souvent en dizaines.
:::

:::references
- [cfa-programme] couvre : la mesure de performance, l'alpha, le bêta et les biais des bases de données de fonds ; en anglais.
- [bkm-investments] couvre : l'évaluation de la performance et les hedge funds ; en anglais.
:::
