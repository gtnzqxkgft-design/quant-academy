## Une offre tombe à 8 heures {#S1}

:::presentation
Une entreprise propose d'en racheter une autre. Le cours bondit, sans atteindre le prix proposé. Ce chapitre apprend à lire cet écart : ce qu'il rapporte, la probabilité qu'il contient, et ce que l'on perd le jour où l'offre échoue.
:::

:::objectifs
- Calculer la marge d'une offre, et la ramener à un an.
- Tirer une probabilité de succès d'un cours.
- Fixer la marge d'une offre payée en actions.
- Choisir la taille d'une position à partir de la perte possible.
- Reconnaître une scission, une dette en détresse et un fonds activiste.
:::

Les entreprises, les offres et les chiffres de ce chapitre sont inventés.

## Mesurer la marge {#S2}

:::definition id=def-evenementiel titre="Stratégie événementielle"
Elle parie sur l'issue d'un événement daté : rachat, scission, faillite, changement d'indice. En anglais : *event-driven*. Le *merger arbitrage* en est la branche la plus connue : on achète la cible après l'annonce de l'offre.
:::

La **marge** est l'écart entre l'offre et le cours, divisé par le cours. On la ramène à un an pour comparer des offres de durées différentes.

:::point id=P1 type=nombre reponse="5" unite="%"
Une offre est à 63 €, le cours à 60 €. Quelle est la marge, en % du prix payé ?
:::

## La probabilité dans le cours {#S3}

:::propriete id=prop-implicite titre="Probabilité implicite"
Avec un prix d'offre $O$, un cours $P$ et un cours $E$ en cas d'échec, le pari est équitable quand la probabilité de succès vaut
$$p = \frac{P - E}{O - E}$$
:::

:::demonstration de=prop-implicite
Le pari est équitable si le cours est égal à la valeur moyenne à l'arrivée : $P = p \, O + (1 - p) E$. On développe : $P - E = p (O - E)$. On divise par $O - E$, qui n'est pas nul.
:::

Ce calcul néglige le coût de l'argent pendant l'attente. Il dépend surtout de $E$, que personne ne connaît vraiment.

:::point id=P2 type=nombre reponse="0.8" forme=probabilite
Offre : 30 €. Cours : 28 €. En cas d'échec : 20 €. Quelle est la probabilité implicite de succès ?
:::

## Payée en actions {#S4}

:::propriete id=met-echange titre="Fixer la marge d'un échange"
Chaque action B sera échangée contre $q$ actions A. Pour chaque B achetée, on vend à découvert $q$ actions A. À la fin, on reçoit exactement les A que l'on doit rendre.
:::

:::demonstration de=met-echange
Notons $A_0$ et $A_1$ les cours de A au début et à la fin. L'achat de B rapporte $q A_1 - B$, et la vente $q (A_0 - A_1)$. La somme vaut $q A_0 - B$ : le cours final $A_1$ a disparu.
:::

:::point id=P3 type=nombre reponse="30" unite="€"
L'acheteur A propose 0,5 de ses actions pour chaque action B. A vaut 60 €. Que vaut l'offre, par action B ?
:::

## Le jour où ça casse {#S5}

Une offre peut être bloquée par une autorité de la concurrence, par un financement qui disparaît, ou par des actionnaires qui refusent.

:::propriete id=prop-taille titre="Taille d'une position"
Si un échec coûte une part $b$ de la position, et que l'on accepte de perdre une part $c$ du capital, la position ne dépasse pas $\frac{c}{b}$ du capital.
:::

:::demonstration de=prop-taille
Une position de poids $w$ perd $w b$ du capital en cas d'échec. On veut $w b \leq c$, donc $w \leq \frac{c}{b}$.
:::

:::point id=P4 type=nombre reponse="7"
Un succès rapporte 4 %, un échec coûte 28 %. Combien de succès effacent un échec ?
:::

## D'autres événements {#S6}

:::definition id=def-detresse titre="Dette en détresse"
Les obligations d'une entreprise en faillite, ou tout près de l'être. Elles s'échangent à une fraction de leur valeur. On parie sur ce que les créanciers récupéreront.
:::

Une **scission** sépare une entreprise en deux. Un fonds **activiste** achète une part du capital et réclame un changement. Une entrée dans un **indice** oblige certains fonds à acheter.

:::point id=P5 type=nombre reponse="40" unite="%"
On achète des obligations à 30 % de leur valeur. On récupère 42 %. Quel est le gain, en % du prix payé ?
:::

## Comme un quant {#S7}

:::exemple titre="La fiche d'une offre"
Écris la fiche d'une offre en six lignes.

--- solution ---

1. **Offre** : 60 € en argent, dans six mois environ.
2. **Cours** : 57 €, donc une marge de 5,3 %.
3. **Échec** : entre 40 et 45 €, selon l'état du secteur.
4. **Probabilité implicite** : avec 42 €, $15 \div 18 \approx 83$ %.
5. **Mon avis** : 90 %, car les deux entreprises n'ont aucun client en commun.
6. **Taille** : un échec coûte 26 % de la position. Pour perdre au plus 0,5 % du capital, je m'arrête à 1,9 %.
:::

:::attention
Une information qui n'est pas publique ne s'utilise pas, et ne se transmet pas. C'est un délit.
:::

**Ton tour.** Cherche dans la presse une offre annoncée ce mois-ci. Remplis les lignes 1 et 2, puis propose ta ligne 3.

## Récapitulatif {#S8}

:::resume
- Marge : écart divisé par le cours, puis ramené à un an.
- Probabilité implicite : $\frac{P - E}{O - E}$.
- Échange d'actions : vendre $q$ actions de l'acheteur par action achetée.
- Taille : perte acceptée sur perte possible.
- Marge énorme : le marché n'y croit plus.
:::

:::references
- [cfa-programme] couvre : les stratégies événementielles et l'arbitrage de fusion ; en anglais.
- [bkm-investments] couvre : les fonds alternatifs et la mesure de leurs risques ; en anglais.
:::
