## Ce que la VaR ne voit pas {#S1}

:::presentation
Une VaR résume les mauvais jours ordinaires, ceux de son échantillon. Les fonds disparaissent pour d'autres raisons : un jour jamais vu, une protection qui lâche, une vente impossible. Le stress test pose ces questions une par une, en euros, et oblige à décider avant la crise.
:::

:::objectifs
- Appliquer les chocs d'une ancienne crise au portefeuille actuel.
- Construire un scénario imaginé qui se tient.
- Chercher la baisse qui efface le capital.
- Transformer le résultat en décision.
:::

:::finance faits="dow_jones_1987_10_19_pct,sp500_baisse_2007_2009_pct,sp500_pic_2007_10_09,sp500_creux_2009_03_09"
Le 19 octobre 1987, l'indice américain Dow Jones a perdu 22,6 % en une seule séance. Entre le 9 octobre 2007 et le 9 mars 2009, l'indice S&P 500 est passé de 1 565,15 à 676,53, soit −56,78 %. Une crise peut durer un jour, ou un an et demi : on teste les deux.
:::

Les fonds et les scénarios des exercices sont inventés.

## Rejouer une crise {#S2}

:::definition id=def-stress titre="Stress test"
On choisit un **scénario** : une liste de chocs sur les prix. On l'applique au portefeuille **d'aujourd'hui**, et on additionne :

$$\text{perte} = -\sum_i V_i \times c_i$$

$V_i$ est la valeur de la ligne, négative pour une vente à découvert, et $c_i$ sa variation. Dans un scénario **historique**, les $c_i$ viennent d'une vraie crise.
:::

:::attention
Un actif trop récent pour avoir connu la crise reçoit le choc d'un actif ressemblant. Le laisser à zéro cacherait un risque.
:::

:::point id=P1 type=nombre reponse="50" unite="k€"
Tu possèdes 200 k€ d'actions. Le scénario leur fait perdre 25 %. Quelle est la perte, en k€ ?
:::

## Imaginer un scénario {#S3}

:::definition id=def-coherent titre="Scénario cohérent"
On part d'une cause, puis on fixe **ensemble** tous les prix qu'elle touche. Pour une action, le choc du marché passe par son bêta : $c_i = \beta_i \times c_{\text{marché}}$.
:::

Un scénario utile attaque les points sur lesquels le fonds compte : une couverture, une corrélation, un financement.

:::attention
Avec des options, la perte n'est pas proportionnelle à la baisse. On recalcule leur prix dans le scénario.
:::

:::point id=P2 type=nombre reponse="13" unite="k€"
Un fonds de 100 k€ a un bêta de 1,3. Le marché perd 10 %. Quelle est la perte, en k€ ?
:::

## Le test à l'envers {#S4}

:::definition id=def-inverse titre="Stress test inverse"
On fixe une perte insupportable, puis on cherche les scénarios qui la produisent.
:::

:::propriete id=prop-fatale titre="Baisse fatale"
Un fonds dont les positions valent $L$ fois le capital perd tout son capital quand elles baissent de $\frac{1}{L}$.
:::

:::demonstration de=prop-fatale
Pour un capital $K$, les positions valent $LK$. Une baisse de $x$ fait perdre $LKx$. Cette perte est égale à $K$ quand $x = \frac{1}{L}$.
:::

:::exemple titre="Un levier de 4"
Un fonds a 80 k€ de capital et 320 k€ d'actions, qui perdent 10 %. Que devient son levier ?

--- solution ---

La perte vaut 32 k€. Le capital tombe à 48 k€, les actions à 288 k€. Le levier passe de 4 à $288 \div 48 = 6$.
:::

:::point id=P3 type=nombre reponse="10" unite="%"
Un fonds a 30 k€ de capital et 300 k€ de positions. Quelle baisse, en %, efface son capital ?
:::

## Décider {#S5}

Un scénario n'a pas de probabilité. On ne l'ajoute donc pas à la VaR : on le lit à côté.

:::propriete id=met-decider titre="Après le calcul"
Trois réponses possibles, toujours écrites : **accepter** la perte, **réduire** la position, ou **acheter une protection**. Pour choisir, on compare la perte évitée au prix payé, ou au gain perdu.
:::

:::attention
En crise, on vend plus lentement et moins cher. Le délai de sortie fait partie du scénario.
:::

:::point id=P4 type=nombre reponse="4"
Tu détiens 80 000 actions et tu peux en vendre 20 000 par jour. Combien de jours faut-il pour tout vendre ?
:::

## Comme un quant {#S6}

:::methode titre="Un stress test utile"
1. Liste les plus gros risques du portefeuille.
2. Rejoue une crise, imagine un scénario qui attaque ta protection, puis teste à l'envers.
3. Ajoute le temps de vente et l'effet du levier.
4. Présente une perte, une cause et une décision.
5. Change les scénarios quand le portefeuille change.
:::

**Ton tour.** Imagine un fonds de trois lignes. Écris en deux phrases l'événement qui lui ferait le plus de mal, puis chiffre-le.

## Récapitulatif {#S7}

:::resume
- Chocs d'hier, positions d'aujourd'hui.
- Un scénario se tient : tout bouge ensemble.
- Levier $L$ : une baisse de $\frac{1}{L}$ efface le capital.
- Un scénario n'a pas de probabilité.
- Le test finit par une décision.
:::

:::references
- [fed-histoire-1987] couvre : la chute du 19 octobre 1987 ; en anglais.
- [hull-options] couvre : les stress tests et l'analyse de scénarios ; ouvrage non vérifié en ligne.
:::
