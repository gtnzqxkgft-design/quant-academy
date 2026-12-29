## Le total a doublé {#S1}

:::presentation
Le nom d'une entreprise est dans une table, ses ordres dans une autre. Pour connaître le montant acheté par secteur, il faut réunir les deux, puis résumer. Ces deux gestes, joindre et regrouper, forment l'essentiel du SQL demandé en entretien. Mal faits, ils donnent un total faux sans aucun message.
:::

:::objectifs
- Réunir deux tables avec `JOIN … ON …`.
- Garder les lignes sans correspondance avec `LEFT JOIN`.
- Résumer des groupes avec `GROUP BY` et les fonctions `COUNT`, `SUM`, `AVG`, `MIN` et `MAX`.
- Filtrer les groupes avec `HAVING`.
:::

Les tables sont celles du chapitre 1. Quatre ordres : Nina achète 10 Alba, Omar 5 Cobalt, Omar 20 Alba, Nina 2 Delta.

## Réunir deux tables {#S2}

:::definition id=def-jointure titre="Jointure"
`A JOIN B ON condition` forme tous les couples d'une ligne de A et d'une ligne de B qui remplissent la condition. En général, la condition relie une clé étrangère à une clé primaire. Une ligne sans couple disparaît.
:::

```python
from base import lire
q = """
SELECT nom, quantite
FROM ordres
JOIN titres
  ON titre_id = titres.id
"""
lire(q)
```

:::propriete id=prop-couples titre="Le nombre de lignes"
Si une valeur est écrite $a$ fois à gauche et $b$ fois à droite, elle donne $a \times b$ lignes.
:::

:::demonstration de=prop-couples
Chaque ligne de gauche qui porte cette valeur forme un couple avec chacune des $b$ lignes de droite. Il y a $a$ lignes de gauche, donc $a \times b$ couples. Quand la valeur est une clé primaire à droite, $b = 1$ : la jointure garde exactement une ligne par ligne de gauche.
:::

:::point id=P1 type=nombre reponse="80"
Il y a 80 ordres et 500 entreprises. Chaque ordre montre une entreprise existante. Combien de lignes donne la jointure ?
:::

## Garder les absents {#S3}

:::definition id=def-left titre="Jointure externe"
`A LEFT JOIN B ON condition` garde toutes les lignes de A. Une ligne de A sans correspondance sort une fois, avec `NULL` dans les colonnes de B. Pour trouver ces lignes seules, on ajoute `WHERE B.id IS NULL`.
:::

:::point id=P2 type=nombre reponse="38"
Il y a 30 ordres valables, et 8 entreprises sans aucun ordre. Combien de lignes donne `titres LEFT JOIN ordres` ?
:::

## Regrouper {#S4}

:::definition id=def-groupes titre="Groupes et résumés"
`GROUP BY colonne` rassemble les lignes qui ont la même valeur dans cette colonne. Le résultat a une ligne par groupe. Les fonctions `COUNT`, `SUM`, `AVG`, `MIN` et `MAX` résument chaque groupe. Elles ignorent les `NULL`, sauf `COUNT(*)`, qui compte les lignes.
:::

:::attention
Dans une requête groupée, demande seulement les colonnes du groupe et des résumés. SQLite accepte le reste et choisit une valeur sans te prévenir. D'autres bases refusent.
:::

:::point id=P3 type=nombre reponse="7"
Une table de 200 entreprises couvre 7 pays. Combien de lignes donne une requête avec `GROUP BY pays` ?
:::

## Filtrer les groupes {#S5}

:::definition id=def-having titre="Filtre de groupes"
`HAVING condition` garde les groupes où la condition est vraie. Il vient après `GROUP BY`. `WHERE` agit avant : il choisit les lignes qui entrent dans les groupes.
:::

La base travaille dans cet ordre : `FROM` et `JOIN`, `WHERE`, `GROUP BY`, `HAVING`, `SELECT`, `ORDER BY`, `LIMIT`.

:::point id=P4 type=nombre reponse="2"
Les totaux de quatre clients sont 12, 25, 40 et 8. Combien de lignes garde `HAVING SUM(quantite) > 20` ?
:::

## Comme un quant {#S6}

:::exemple titre="Le montant par secteur"
Écris une requête qui donne le montant total acheté dans chaque secteur.

--- solution ---

`SELECT secteur, SUM(quantite * prix) AS t FROM ordres JOIN titres ON titre_id = titres.id GROUP BY secteur`. Énergie : $10 \times 40 + 5 \times 60 + 20 \times 40 = 1\,500$. Santé : $2 \times 90 = 180$. La banque n'apparaît pas : aucun ordre ne la concerne.
:::

:::methode titre="Une jointure sans surprise"
1. Vérifie que la clé de droite est unique : `GROUP BY cle HAVING COUNT(*) > 1` doit être vide.
2. Compte les lignes avant.
3. Écris la jointure.
4. Compte les lignes après : le nombre doit s'expliquer.
5. Seulement ensuite, additionne.
:::

**Ton tour.** Ajoute une ligne à la requête de la section 2 pour ne garder que les ordres d'Omar.

## Récapitulatif {#S7}

:::resume
- `JOIN … ON …` : les couples qui remplissent la condition.
- Une clé répétée multiplie les lignes.
- `LEFT JOIN` garde les absents.
- `GROUP BY` : une ligne par groupe.
- `WHERE` pour les lignes, `HAVING` pour les groupes.
:::

:::references
- [sqlite-select] couvre : les jointures, `GROUP BY` et `HAVING` ; en anglais.
:::
