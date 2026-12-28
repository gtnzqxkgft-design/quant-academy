## Plus vingt-cinq pour cent {#S1}

:::presentation
Quand une société cotée en rachète une autre, on demande tout de suite : le bénéfice par action va-t-il monter ? Le calcul est simple, et ce chapitre l'apprend. Il montre aussi ce que ce calcul ne dit pas : si le prix payé est le bon.
:::

:::objectifs
- Calculer un bénéfice par action après un achat payé en actions, puis en dette.
- Prévoir le sens du résultat en comparant deux PER.
- Distinguer un bénéfice par action qui monte et une valeur créée.
- Calculer les synergies nécessaires pour compenser une baisse.
:::

Vantérel, Ormadis et Karvelis sont des sociétés fictives.

## Partager autrement {#S2}

:::definition id=def-relutif titre="Relutif, dilutif"
Une opération est relutive pour l'acheteur si son bénéfice par action monte, et dilutive s'il baisse. Pour un achat payé en actions :
$$\text{nouveau bénéfice par action} = \frac{\text{bénéfice de l'acheteur} + \text{bénéfice de la cible}}{\text{actions de l'acheteur} + \text{actions nouvelles}}.$$
Le nombre d'actions nouvelles est le prix payé divisé par le cours de l'acheteur.
:::

:::point id=P4 type=nombre reponse="50" unite="millions"
Un achat de $1\,200$ M€ est payé en actions, au cours de $24$ €. Combien d'actions nouvelles faut-il créer, en millions ?
:::

:::point id=P1 type=nombre reponse="5.2" unite="€"
L'acheteur gagne $500$ M€, avec $100$ millions d'actions. Il en crée $25$ millions pour acheter une société qui gagne $150$ M€. Quel est le nouveau bénéfice par action, en € ?
:::

## Deux PER, une règle {#S3}

:::propriete id=prop-regle titre="Le sens, en une comparaison"
Pour un achat payé en actions, sans synergies, le bénéfice par action de l'acheteur monte si et seulement si le PER payé est inférieur au PER de l'acheteur.
:::

:::demonstration de=prop-regle
Notons $B$ le bénéfice de l'acheteur, $N$ ses actions, $C$ son cours, $b > 0$ le bénéfice de la cible et $P$ le prix. Le bénéfice par action monte quand $\frac{B + b}{N + P/C} > \frac{B}{N}$. On multiplie par les dénominateurs, positifs : $bN > \frac{BP}{C}$, c'est-à-dire $\frac{P}{b} < \frac{NC}{B}$. À gauche, le PER payé ; à droite, celui de l'acheteur.
:::

## Payer avec de la dette {#S4}

:::exemple titre="Six milliards empruntés"
L'acheteur gagne $1\,000$ M€, avec $1\,000$ millions d'actions. Il emprunte $6\,000$ M€ à $5$ % pour une cible qui gagne $400$ M€. L'impôt est de $25$ %.

--- solution ---
Intérêts après impôt : $6\,000 \times 0{,}05 \times 0{,}75 = 225$ M€. Bénéfice : $1\,000 + 400 - 225 = 1\,175$ M€. Aucune action n'est créée : $1{,}175$ € par action. L'achat est relutif, car la cible rapporte $\frac{400}{6\,000} \approx 6{,}7$ %, plus que les $3{,}75$ % de la dette.
:::

:::attention
L'exemple suppose que tous les intérêts réduisent l'impôt. En pratique, beaucoup de pays limitent cette déduction.
:::

:::point id=P2 type=nombre reponse="6" unite="%"
Une société emprunte à $8$ %, et son taux d'impôt est de $25$ %. Quel est le coût de cette dette après impôt, en % ?
:::

## Et la valeur, dans tout ça ? {#S5}

:::definition id=def-valeur titre="Valeur créée pour l'acheteur"
Valeur de la cible seule, plus valeur des synergies, moins prix payé.
:::

Sans synergies et à un prix juste, réunir deux sociétés ne crée rien : la valeur totale est la somme des deux. Le bénéfice par action peut monter, mais le PER du groupe baisse d'autant, et le cours ne bouge pas.

:::point id=P3 type=nombre reponse="200" unite="M€"
Une cible vaut $2\,000$ M€ seule, et ses synergies valent $300$ M€. L'acheteur la paie $2\,100$ M€. Quelle valeur crée-t-il, en M€ ?
:::

## Ce qu'il faudrait trouver {#S6}

:::methode titre="Synergies nécessaires"
1. Compter toutes les actions après l'achat.
2. Multiplier par le bénéfice par action d'avant : c'est le bénéfice à atteindre.
3. Retirer les bénéfices des deux sociétés, et ajouter les intérêts après impôt s'il y a de la dette.
4. Le reste est à trouver, chaque année, après impôt.
:::

## Comme en entretien {#S7}

:::finance sans_donnees="sociétés fictives, pour montrer le geste"
Le tableau qui compare le bénéfice par action avant et après l'achat fait partie des premiers calculs demandés à un analyste en fusions-acquisitions. Les bons analystes montrent toujours, à côté, la valeur créée.
:::

:::resume
- Nouveau bénéfice par action : tous les bénéfices, divisés par toutes les actions.
- En actions, sans synergies : relutif si le PER payé est plus petit que celui de l'acheteur.
- En dette : on compare le rendement de la cible et le coût après impôt.
- Relutif ne veut pas dire bon marché.
- Valeur créée : cible, plus synergies, moins prix.
:::

:::references
- [macabacus-fusion] couvre : le calcul complet d'une fusion, pas à pas ; en anglais.
- [vernimmen-operations] couvre : des notes sur de vraies opérations financières.
:::
