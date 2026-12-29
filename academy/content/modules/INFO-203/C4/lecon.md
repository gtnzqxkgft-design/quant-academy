## Deux actions, un seul mauvais jour {#S1}

:::presentation
Une banque doit savoir combien elle peut perdre demain. La méthode la plus souple consiste à simuler des milliers de demains, à calculer la valeur du portefeuille dans chacun, puis à regarder les pires. Tout se joue dans deux détails : la façon dont les actions bougent ensemble, et la façon de résumer les pires cas.
:::

:::objectifs
- Fabriquer deux tirages normaux de corrélation donnée.
- Simuler la valeur finale d'un portefeuille.
- Lire la VaR dans les scénarios, et dire ce qu'elle ne mesure pas.
- Calculer la perte moyenne au-delà de la VaR.
:::

Les actions, les prêts et les montants de ce chapitre sont inventés.

## Lier deux hasards {#S2}

:::propriete id=prop-lier titre="Deux normales corrélées"
Si $z_1$ et $z_2$ sont deux tirages normaux centrés réduits indépendants, alors

$$x = \rho\,z_1 + \sqrt{1 - \rho^2}\;z_2$$

suit aussi une loi normale centrée réduite, et sa corrélation avec $z_1$ vaut $\rho$.
:::

:::demonstration de=prop-lier
Une somme de normales indépendantes est normale, et sa moyenne est nulle. Sa variance vaut $\rho^2 + (1 - \rho^2) = 1$. La covariance de $x$ et $z_1$ vaut $\rho\,\mathrm{Var}(z_1) + \sqrt{1 - \rho^2}\,\mathrm{Cov}(z_2, z_1) = \rho + 0$. Les deux écarts-types valent 1, donc la corrélation est $\rho$.
:::

:::point id=P1 type=nombre reponse="0.8"
La corrélation voulue est 0,6. Par quel nombre multiplies-tu $z_2$ ?
:::

## La valeur du portefeuille {#S3}

On calcule la valeur finale de chaque ligne, puis on additionne des **euros**. Avec des rendements logarithmiques $x$ et $y$, la valeur finale est $a\,e^x + b\,e^y$.

:::attention
La moyenne des rendements logarithmiques de deux actions n'est pas le rendement logarithmique du portefeuille.
:::

La volatilité d'un portefeuille a une formule exacte, qui sert de contrôle. Si les deux lignes apportent $a$ et $b$ de volatilité, le total vaut $\sqrt{a^2 + b^2 + 2\rho ab}$.

:::point id=P2 type=nombre reponse="9900" unite="€"
Tu places 3 000 € dans une action qui gagne 20 %, et 7 000 € dans une autre qui perd 10 %. Combien vaut le tout, en € ?
:::

## La VaR {#S4}

:::definition id=def-var titre="VaR"
La **VaR** de niveau 95 % est la perte dépassée dans 5 % des scénarios. En Python, avec les gains `g` : `-np.quantile(g, 0.05)`.
:::

:::attention
La VaR n'est pas la perte maximale. Elle marque l'entrée de la zone des mauvais scénarios, sans dire ce qu'on y trouve.
:::

Pour des gains normaux, la VaR à 95 % vaut $1{,}645\,\sigma - \mu$. Une VaR à 99,9 % demande beaucoup de scénarios : avec 2 000 tirages, elle ne repose que sur deux d'entre eux.

:::point id=P3 type=nombre reponse="500"
Sur 10 000 scénarios, combien sont pires que la VaR à 95 % ?
:::

## Au-delà de la VaR {#S5}

:::definition id=def-audela titre="Perte moyenne au-delà"
La **perte moyenne au-delà de la VaR** est la moyenne des pertes dans les pires scénarios : `-g[g <= q].mean()`, où `q` est le quantile. Elle est toujours au moins aussi grande que la VaR.
:::

:::exemple titre="Deux prêts"
Un prêt fait tout perdre dans 4 % des cas, et rien sinon. Que vaut sa VaR à 95 % ? Et pour deux prêts indépendants ?

--- solution ---

Pour un seul prêt, la perte arrive dans moins de 5 % des cas : la VaR à 95 % est nulle.

Pour deux prêts, on perd au moins l'un des deux avec une probabilité de $1 - 0{,}96^2 = 7{,}84$ %. La VaR à 95 % n'est plus nulle. Mélanger deux risques semble donc en créer un, alors que la perte moyenne au-delà n'a pas ce défaut.
:::

:::point id=P4 type=nombre reponse="50" unite="€"
Les trois scénarios au-delà de la VaR perdent 30, 40 et 80 €. Quelle est la perte moyenne au-delà, en € ?
:::

## Comme un quant {#S6}

:::methode titre="Une mesure de risque honnête"
1. Écris les hypothèses : moyennes, volatilités, corrélation, durée.
2. Vérifie la corrélation et la volatilité simulées.
3. Donne la VaR **et** la perte moyenne au-delà.
4. Recommence avec une corrélation plus forte, comme pendant une crise.
5. Compte les dépassements, une fois les vrais gains connus.
:::

**Ton tour.** Deux actions, moitié-moitié, volatilité 20 % chacune. Simule un an avec une corrélation de 0,2, puis de 0,9. De combien la VaR change-t-elle ?

## Récapitulatif {#S7}

:::resume
- Lier : $\rho z_1 + \sqrt{1 - \rho^2}\,z_2$.
- On additionne des euros, scénario par scénario.
- VaR : un seuil, pas un maximum.
- Au-delà : la moyenne des pires cas.
- En crise, les actions tombent souvent ensemble.
:::

:::references
- [mit-6-041] couvre : la covariance, la corrélation et les sommes de variables ; en anglais.
- [hull-options] couvre : la simulation de variables corrélées ; ouvrage non vérifié en ligne.
:::
