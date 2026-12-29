## Douze mille euros sortis de nulle part {#S1}

:::presentation
Les données arrivent rarement dans la bonne forme. Il faut les résumer par groupe, les croiser, les coller à d'autres tables. Ces gestes ne donnent presque jamais d'erreur. Ils donnent un résultat faux, et il faut savoir le voir.
:::

:::objectifs
- Regrouper selon plusieurs clés et demander plusieurs résumés.
- Rendre un résultat de groupe à chaque ligne.
- Passer d'une table longue à une table large, et revenir.
- Fusionner deux tables sans multiplier les lignes.
:::

## Regrouper par plusieurs clés {#S2}

:::definition id=def-groupes titre="Plusieurs clés, plusieurs résumés"
`t.groupby(['ville', 'jour'])['n']` fait un groupe par couple qui existe. `.agg(['count', 'max'])` calcule plusieurs résumés : une ligne par groupe, une colonne par geste. Les clés vides sont retirées, sauf avec `dropna=False`.
:::

:::propriete id=prop-ponderee titre="Moyenne de groupes"
Des groupes de tailles $n_1, \dots, n_k$ et de moyennes $m_1, \dots, m_k$ ont ensemble pour moyenne $\frac{n_1 m_1 + \dots + n_k m_k}{n_1 + \dots + n_k}$.
:::

:::demonstration de=prop-ponderee
Le total du groupe $i$ vaut $n_i m_i$. On additionne les totaux, puis on divise par le nombre total de lignes.
:::

:::point id=P1 type=nombre reponse="3"
Une table a quatre ventes : Paris lundi, Paris mardi, Lyon lundi, Paris lundi. Combien de groupes selon la ville et le jour ?
:::

## Résumer ou rendre à chaque ligne {#S3}

:::definition id=def-transform titre="transform"
`g.transform('sum')` calcule un nombre par groupe, puis le recopie en face de chaque ligne du groupe. Le résultat a autant de lignes que la table de départ.
:::

:::point id=P2 type=nombre reponse="6"
Une table a 6 lignes et 2 villes. Combien de nombres donne `transform('sum')` ?
:::

## Table longue, table large {#S4}

:::definition id=def-formes titre="Deux formes"
Dans une table **longue**, chaque ligne contient une observation. Dans une table **large**, une clé est devenue l'ensemble des colonnes. `pivot_table` va de la longue à la large, `melt` fait le chemin inverse.
:::

:::attention
`pivot_table` fait la moyenne quand deux lignes visent la même case. Compte les doublons avant, avec `t.duplicated(['jour', 'action']).sum()`.
:::

:::point id=P3 type=nombre reponse="12"
Une table large a 3 dates et 4 actions, sans trou. Combien de prix contient-elle ?
:::

## Fusionner sans multiplier {#S5}

:::definition id=def-validate titre="Fusionner sous contrôle"
`a.merge(b, on='c', how='left', validate='m:1')` garde toutes les lignes de `a` et s'arrête si une clé est répétée dans `b`. `indicator=True` ajoute la colonne `_merge` : `both`, `left_only` ou `right_only`.
:::

:::propriete id=prop-croise titre="Taille d'une fusion"
Une clé présente $a$ fois à gauche et $b$ fois à droite donne $a \times b$ lignes.
:::

:::demonstration de=prop-croise
Chacune des $a$ lignes de gauche rencontre chacune des $b$ lignes de droite. Il y a donc $a \times b$ couples, et chaque couple fait une ligne.
:::

:::point id=P4 type=nombre reponse="6"
Une clé apparaît 2 fois à gauche et 3 fois à droite. Combien de lignes donne-t-elle après la fusion ?
:::

## Comme un quant {#S6}

:::exemple titre="Ajouter le secteur à des prix"
Tu as des prix quotidiens et une table des secteurs. Que fais-tu ?

--- solution ---

Je nettoie le nom des actions des deux côtés. Je vérifie qu'une action n'a qu'un secteur. Je fusionne avec `how='left'` et `validate='m:1'`, puis je compare le nombre de lignes et le total des prix avant et après. J'affiche enfin les actions sans secteur.
:::

:::methode titre="Avant de croire un tableau"
1. Combien de lignes avant, combien après ?
2. Le total d'une colonne connue a-t-il bougé ?
3. Combien de clés sans correspondance ?
4. Y a-t-il des doublons que le croisement a cachés ?
5. L'information collée était-elle connue à cette date ?
:::

**Ton tour.** Prends deux petites tables, répète une clé des deux côtés, et prévois le nombre de lignes avant de fusionner.

## Récapitulatif {#S7}

:::resume
- `groupby` avec une liste : un groupe par couple.
- `agg` résume, `transform` rend à chaque ligne.
- `pivot_table` croise, `melt` déplie.
- `merge` multiplie les lignes quand la clé se répète.
- `validate`, `indicator`, et le compte des lignes.
:::

:::references
- [pandas-10-minutes] couvre : `groupby`, `pivot_table` et `merge` ; en anglais.
- [python-tutoriel-fr] couvre : les listes et les exceptions.
:::
