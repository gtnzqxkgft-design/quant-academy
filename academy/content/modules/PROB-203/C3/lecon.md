## Le dé de ton ami {#S1}

:::presentation
Jusqu'ici, on comparait des moyennes. Ce chapitre compare des **répartitions** : combien de fois chaque face d'un dé est sortie, combien de clients dans chaque ville ont acheté. Un seul nombre, le khi-deux, dit si les écarts sont trop grands pour venir du hasard.
:::

:::objectifs
- Calculer les effectifs attendus sous une idée donnée.
- Calculer un khi-deux et compter ses degrés de liberté.
- Tester un lien entre deux questions dans un tableau.
- Lire le résultat : quelle case, quelle importance, quelles limites.
:::

Tous les exemples de ce chapitre sont fictifs.

## Ce que l'on attend {#S2}

:::definition id=def-attendu titre="Effectif attendu"
C'est le nombre que l'on trouverait en moyenne dans une case, si l'idée testée était vraie : $n \times p$, où $n$ est le nombre total et $p$ la probabilité de la case. Il se calcule sans regarder les données, et il peut ne pas être entier.
:::

:::point id=P1 type=nombre reponse="20"
Un dé honnête est lancé 120 fois. Combien de six attends-tu ?
:::

## Un seul nombre pour tous les écarts {#S3}

:::definition id=def-khideux titre="Khi-deux"
$$K = \sum \frac{(O - A)^2}{A}$$
On l'écrit aussi avec la lettre grecque khi, au carré. Ici, $O$ est l'effectif observé et $A$ l'effectif attendu de chaque case. Chaque terme est la **contribution** d'une case.
:::

Le carré empêche les écarts de s'annuler. La division par $A$ tient compte de la taille : un écart de 10 est énorme sur 20, et banal sur 1 000.

:::point id=P2 type=nombre reponse="4"
Attendu 16, observé 24. Quelle est la contribution de cette case ?
:::

## Est-ce beaucoup ? {#S4}

:::propriete id=prop-degres titre="Degrés de liberté et seuil"
Pour une répartition en $k$ cases entièrement annoncée à l'avance, il y a $k - 1$ degrés de liberté : le total fixe la dernière case. Si l'idée est vraie, le khi-deux vaut en moyenne ce nombre. On rejette l'idée quand il dépasse le seuil de la table.
:::

| Degrés de liberté | Seuil à 5 % |
|---|---|
| 1 | 3,84 |
| 2 | 5,99 |
| 3 | 7,81 |
| 4 | 9,49 |
| 5 | 11,07 |

Et le dé du début ? Seize six au lieu de dix font déjà une contribution de $3{,}6$. Le seuil est de $11{,}07$ : il faut connaître les cinq autres faces avant d'accuser quelqu'un.

:::point id=P3 type=nombre reponse="4"
On répartit des clients en 5 catégories, et l'on teste une répartition annoncée. Combien de degrés de liberté ?
:::

## Deux questions croisées {#S5}

:::propriete id=prop-croise titre="Test d'indépendance"
Si les deux questions n'ont aucun lien, l'effectif attendu d'une case est
$$A = \frac{\text{total de la ligne} \times \text{total de la colonne}}{\text{total général}}$$
Avec $l$ lignes et $c$ colonnes, il y a $(l - 1)(c - 1)$ degrés de liberté.
:::

:::attention
Un lien n'est pas une cause. Le test voit que deux réponses vont ensemble ; il ne dit pas pourquoi.
:::

:::point id=P4 type=nombre reponse="30"
Total de la ligne : 60. Total de la colonne : 50. Total général : 100. Quel est l'effectif attendu ?
:::

## Lire sans se tromper {#S6}

:::propriete id=prop-conditions titre="Conditions et limites"
- On travaille avec des **effectifs**, pas des pourcentages.
- Chaque réponse compte une seule fois, et les réponses sont indépendantes.
- Les effectifs **attendus** valent au moins 5 environ ; sinon, on regroupe des cases.
- Le khi-deux grandit avec la taille de l'échantillon : il ne mesure pas l'importance du lien.
:::

Quand le test rejette, on regarde les contributions : la plus grosse montre où se trouve l'écart.

:::point id=P5 type=nombre reponse="6"
Un khi-deux vaut 3. On double tous les effectifs, observés et attendus. Que vaut-il maintenant ?
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« Votre modèle annonce une grosse perte 5 % des jours. En 500 jours, il y en a eu 37. Il est bon ? » (exemple fictif)

--- solution ---

1. **L'attendu.** $5$ % de $500$ : 25 jours de grosse perte, et 475 jours ordinaires.
2. **Le khi-deux.** $\frac{12^2}{25} + \frac{12^2}{475} \approx 6{,}06$.
3. **Le seuil.** Deux cases, donc un degré de liberté : $3{,}84$. Je rejette.
4. **Le sens.** Il y a trop de pertes : le modèle sous-estime le risque.
5. **Le doute.** Ces 37 jours sont-ils groupés dans une seule crise ? Si oui, les jours ne sont pas indépendants, et le modèle réagit trop lentement.
:::

**Ton tour.** Lance un dé 60 fois et note les faces. Calcule le khi-deux. Dépasse-t-il 11,07 ?

## Récapitulatif {#S8}

:::resume
- Attendu : ce que donnerait l'idée testée.
- Khi-deux : somme des écarts au carré, chacun sur son attendu.
- Répartition : cases moins un degrés de liberté.
- Tableau : (lignes − 1) × (colonnes − 1).
- Des effectifs, pas des pourcentages.
- Un lien n'est pas une cause.
:::

:::references
- [mit-18-05] couvre : les tests du khi-deux ; en anglais.
- [bertsekas-tsitsiklis] couvre : les tests d'hypothèses et l'adéquation ; en anglais.
:::
