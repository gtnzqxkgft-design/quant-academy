## Parier sur un pays {#S1}

:::presentation
Un fonds *global macro* part d'un scénario sur l'économie et le transforme en positions sur les taux, les monnaies et les indices. Un suiveur de tendance n'a pas de scénario : il applique une règle aux cours. Ce chapitre calcule les gains des deux, et montre où se cachent leurs risques.
:::

:::objectifs
- Traduire un scénario en positions, en partant de ce que le marché attend.
- Calculer le gain d'un pari sur les taux.
- Calculer un portage de change, et dire ce qui peut le détruire.
- Reconnaître un résultat « petits gains, grosse chute ».
- Expliquer la règle d'un suiveur de tendance, et choisir ses poids.
:::

Les pays, les fonds et les chiffres de ce chapitre sont inventés.

## Du scénario à la position {#S2}

:::definition id=def-macro titre="Global macro"
Une stratégie qui parie sur l'économie de pays entiers : croissance, inflation, banques centrales. Ses instruments sont les taux, les monnaies, les indices et les matières premières.
:::

Un marché bouge avec la **surprise** : l'annonce, moins ce qui était attendu. Un point de pourcentage vaut 100 **points de base**.

:::point id=P1 type=nombre reponse="25"
Le marché attend un taux de 2,50 %. La banque centrale annonce 2,75 %. Quelle est la surprise, en points de base ?
:::

## Parier sur les taux {#S3}

:::propriete id=prop-taux titre="Gain d'un pari sur les taux"
Pour un montant $M$, une sensibilité $D$ et une petite variation $\Delta y$ du taux :
$$\text{variation de valeur} \approx -D \, \Delta y \, M$$
L'acheteur la reçoit telle quelle. Le vendeur à découvert reçoit l'opposé.
:::

:::demonstration de=prop-taux
La sensibilité est, par définition, l'opposé de la dérivée du prix par rapport au taux, divisée par le prix. Pour une petite variation, la courbe du prix se confond avec sa tangente : la variation relative du prix vaut $-D \Delta y$. On la multiplie par le montant $M$.
:::

Pour parier sur l'**écart** entre deux taux, on vend l'un et on achète l'autre, avec des montants qui ont la même sensibilité totale.

:::point id=P2 type=nombre reponse="-3" unite="%"
Une obligation a une sensibilité de 6. Son taux monte de 0,5 point. De combien varie son prix ?
:::

## Emprunter ici, placer là-bas {#S4}

:::propriete id=prop-portage titre="Résultat d'un portage"
On emprunte au taux $i_d$, on place au taux $i_f$ dans une monnaie qui varie de $\Delta S$ :
$$\text{résultat} \approx (i_f - i_d) + \Delta S$$
Si la monnaie ne bouge pas, on gagne l'écart des taux. Si elle baisse de plus que cet écart, on perd.
:::

:::demonstration de=prop-portage
Pour 1 unité empruntée, on reçoit $(1 + i_f)(1 + \Delta S)$ et l'on rend $1 + i_d$. En développant, la différence vaut $i_f - i_d + \Delta S + i_f \Delta S$. Le dernier terme est le produit de deux petits nombres : on le néglige.
:::

:::point id=P3 type=nombre reponse="3" unite="%"
Emprunt à 1 %, placement à 6 %. La monnaie du placement perd 2 % dans l'année. Quel est le résultat, à peu près ?
:::

## L'escalier et la fenêtre {#S5}

:::definition id=def-chute titre="Petits gains, grosse chute"
Le portage gagne un peu presque chaque mois, puis perd beaucoup d'un coup. Beaucoup de fonds empruntent la même monnaie, avec du levier. Quand la peur arrive, tous remboursent en même temps : c'est le **débouclement**.
:::

La volatilité mesurée avant la chute ne la contient pas. Un ratio de Sharpe élevé peut donc cacher un grand risque.

:::point id=P4 type=nombre reponse="6"
Une stratégie gagne 3 % par an, puis chute de 18 %. Combien d'années de gains sont effacées, à peu près ?
:::

## Suivre sans comprendre {#S6}

:::definition id=def-tendance titre="Suivi de tendance"
On achète quand le cours est au-dessus de sa **moyenne mobile**, on vend quand il est en dessous. Les fonds qui le font sur des contrats à terme s'appellent des CTA.

Chaque marché reçoit un poids égal au risque voulu, divisé par sa volatilité.
:::

Le suiveur perd souvent et peu, et gagne rarement et beaucoup. Il souffre dans un marché sans direction.

:::point id=P5 type=nombre reponse="15"
Les quatre derniers cours sont 12, 14, 16 et 18. Quelle est leur moyenne mobile ?
:::

## Comme un quant {#S7}

:::exemple titre="Une idée macro, en une page"
Un pays fictif publie son inflation jeudi. Écris l'idée.

--- solution ---

1. **Attente du marché** : 3,0 %, et deux baisses de taux dans l'année.
2. **Ton avis** : 3,4 %, car les loyers ont été relevés en janvier. Une seule baisse.
3. **Position** : vente d'obligations à 2 ans, sensibilité 2.
4. **Si tu as raison** : le taux monte de 25 points de base. Sur 100 M€, le gain vaut $100 \times 2 \times 0{,}25 \% = 0{,}5$ M€.
5. **Si tu as tort** : le taux baisse de 15 points de base, et tu perds 0,3 M€.
6. **Sortie** : jeudi soir, quel que soit le résultat. L'idée n'a plus d'objet après la publication.
:::

**Ton tour.** Choisis un pays et une date de publication à venir. Écris les six lignes, sans regarder ce que disent les journaux.

## Récapitulatif {#S8}

:::resume
- Un marché bouge avec la surprise.
- Pari sur les taux : $-D \, \Delta y \, M$.
- Portage : écart des taux, plus variation de la monnaie.
- Gains réguliers : cherche la chute cachée.
- Tendance : une règle, beaucoup de petites pertes, quelques grands gains.
- Poids : risque voulu sur volatilité.
:::

:::references
- [cfa-programme] couvre : les stratégies macro et de suivi de tendance, et le portage de change ; en anglais.
- [bkm-investments] couvre : la sensibilité des obligations et la parité des taux ; en anglais.
:::
