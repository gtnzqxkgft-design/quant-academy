## Un seul soir {#S1}

:::presentation
Des repas pour une fête, des affiches pour un concert, des doses pour une journée de vaccination : on commande une fois, avant de connaître la demande, et les restes ne valent presque plus rien ensuite. Ce chapitre donne une règle pour choisir la quantité, puis montre ce qu'elle ne compte pas. Tous les nombres sont inventés.
:::

:::objectifs
- Chiffrer un coût de manque et un coût de surplus.
- Dire si une unité de plus vaut la peine.
- Trouver la quantité à commander à partir des deux coûts.
- Appliquer la règle à des repas, des affiches, un vaccin, et en dire les limites.
:::

## Deux erreurs, deux prix {#S2}

:::definition id=def-manque titre="Coût de manque"
Ce que l'on perd quand il manque une unité pour un client : le prix de vente, moins le coût d'achat. On y ajoute, si on peut l'estimer, ce que le client déçu n'achètera plus.
:::

:::definition id=def-surplus titre="Coût de surplus"
Ce que l'on perd quand une unité reste : le coût d'achat, moins ce que l'on récupère, plus ce qu'il faut payer pour s'en débarrasser.
:::

:::exemple titre="Un repas de fête"
Un repas coûte 2 € et se vend 8 €. Invendu, il est jeté, sans frais. Quels sont les deux coûts ?

--- solution ---

Manque : $8 - 2 = 6$ €. Surplus : 2 €. Manquer un client coûte trois fois plus que jeter un repas.
:::

:::attention
Si le reste se revend plus tard au même prix, ce n'est pas une vente unique. Le garder coûte alors surtout de la place et de l'argent immobilisé.
:::

:::point id=P1 type=nombre reponse="2" unite="€"
Un sandwich est acheté 3 € et vendu 7 €. Le soir, chaque reste est repris 1 €. Combien perds-tu par sandwich en trop ?
:::

## Une unité de plus {#S3}

:::propriete id=prop-unite titre="Quand ajouter une unité"
On ajoute une unité tant que son gain attendu dépasse sa perte attendue. Le gain attendu est la chance de la vendre, multipliée par le coût de manque. La perte attendue est la chance qu'elle reste, multipliée par le coût de surplus.
:::

:::exemple titre="Le point d'équilibre"
Un manque coûte 6 €, un surplus 2 €. À quelle chance d'être vendue une unité de plus ne fait-elle ni gagner ni perdre ?

--- solution ---

Appelons $p$ cette chance. On veut $6p = 2(1 - p)$, donc $8p = 2$ et $p = 0{,}25$. Au-dessus de 25 %, on ajoute. En dessous, on s'arrête.
:::

:::attention
Le bénéfice moyen des unités déjà prévues ne dit pas ce que rapportera la suivante. Elle a moins de chances d'être vendue que les premières.
:::

:::point id=P2 type=nombre reponse="1.2" unite="€"
Un manque coûte 10 €, un surplus 1 €. L'unité ajoutée a 20 % de chances d'être vendue. Combien rapporte-t-elle en moyenne, perte attendue déduite ?
:::

## La quantité au bon centile {#S4}

:::propriete id=prop-centile titre="Le niveau à viser"
Avec un coût de manque $m$ et un coût de surplus $s$, on choisit la plus petite quantité qui suffit avec une chance d'au moins $\frac{m}{m + s}$. Cette quantité est un **centile** des demandes possibles : le 75e centile suffit 75 fois sur 100.
:::

:::exemple titre="Pourquoi cette fraction"
D'où vient $\frac{m}{m + s}$ ?

--- solution ---

La chance de vendre la dernière unité baisse quand la quantité monte. Appelons-la $p$. L'équilibre est atteint quand $p \times m = (1 - p) \times s$, donc quand $p = \frac{s}{m + s}$. À ce point, la demande dépasse la quantité avec une chance d'environ $\frac{s}{m + s}$. La quantité suffit donc avec la chance restante : $1 - \frac{s}{m + s} = \frac{m}{m + s}$.
:::

:::methode titre="Des prix à la commande"
1. Noter le prix de vente, le coût d'achat et la valeur d'un reste.
2. Calculer le coût de manque et le coût de surplus.
3. Diviser le coût de manque par la somme des deux.
4. Chercher la demande à ce niveau : dans une liste rangée, entre deux bornes, ou sur une courbe en cloche.
5. Vérifier le sens : un manque cher donne un niveau haut.
:::

:::exemple titre="Entre deux bornes"
La demande va de 100 à 300, toutes les valeurs aussi probables. Un manque coûte 6 €, un surplus 2 €. Combien commander ?

--- solution ---

Niveau : $6 \div 8 = 75$ %. Quantité : $100 + 0{,}75 \times 200 = 250$. La demande ne dépassera 250 qu'une fois sur quatre environ.
:::

:::attention
Ce niveau est la chance de ne pas manquer. Ce n'est pas la part des clients servis, en général plus élevée : un soir de rupture, la plupart des clients ont quand même eu leur repas.
:::

:::point id=P3 type=nombre reponse="70" unite="%"
Un manque coûte 7 €, un surplus 3 €. Quel niveau faut-il viser ?
:::

## Des repas, des affiches, un vaccin {#S5}

:::exemple titre="Des affiches"
Imprimer 500 affiches coûte 200 €, en imprimer 600 coûte 210 €. Quel coût de surplus prendre ?

--- solution ---

Celui des affiches ajoutées : $10 \div 100 = 0{,}10$ €. Le coût moyen, $210 \div 600 = 0{,}35$ €, contient le réglage de la machine, déjà payé quelle que soit la quantité.
:::

:::exemple titre="Un vaccin"
Une dose coûte 15 €. Une personne qui repart sans dose ne pourra pas revenir, et coûte en moyenne 300 € de soins. Quel niveau viser ?

--- solution ---

Manque : $300 - 15 = 285$ €. Surplus : 15 €. Niveau : $285 \div 300 = 95$ %. Ce calcul ne compte ni la souffrance, ni les doses qui manqueraient ailleurs.
:::

:::attention
Quand tout est vendu avant la fin, la demande était au moins égale aux ventes, et peut-être plus grande. Note l'heure de la rupture, sinon la prochaine commande risque d'être trop petite.
:::

:::methode titre="Changer le problème"
1. Peut-on compléter pendant la vente ? On prépare alors moins au départ.
2. Quelqu'un peut-il racheter les restes ? Le coût de surplus baisse, le niveau monte.
3. Un coût est-il mal connu ? On refait le calcul avec une valeur basse et une valeur haute, et on montre les deux.
:::

:::point id=P4 type=nombre reponse="20" unite="centimes"
Imprimer 1 000 programmes coûte 300 €, en imprimer 1 200 coûte 340 €. Combien coûte, en centimes, chaque programme en plus ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment choisissez-vous la quantité pour un événement ? »"
On nomme les deux erreurs, on donne le niveau, puis la limite.

--- solution ---

Pour raisonner : chiffrer le manque, chiffrer le surplus, en tirer le niveau, puis lire la demande à ce niveau.

Pour le dire : « Un repas qui manque nous coûte 6 €, un repas en trop 2 €, donc je prends la quantité qui suffit trois fois sur quatre. Je vérifie ensuite que les soirées passées ressemblent à celle-ci, et je note l'heure si nous tombons à court. » L'exemple est fictif.
:::

## Récapitulatif {#S7}

:::resume
- Un manque coûte une marge, un surplus coûte l'achat non récupéré.
- On ajoute une unité tant qu'elle rapporte en moyenne.
- Niveau à viser : manque ÷ (manque + surplus).
- Compte le coût d'une unité en plus, pas le coût moyen.
- Après une rupture, les ventes cachent des clients.
- Dis les limites du calcul avant de décider.
:::

:::references
- [mit-esd-260j] couvre : les systèmes logistiques, dont la prévision et les stocks, vus par un responsable. En anglais.
- [hyndman-prevision] couvre : les méthodes de prévision, sur lesquelles la quantité s'appuie. En anglais.
:::
