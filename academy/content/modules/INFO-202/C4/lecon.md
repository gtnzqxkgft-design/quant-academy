## Un nom bien étrange {#S1}

:::presentation
Une requête tapée à la main répond à une question. Un programme peut en poser mille, ajouter des prix chaque soir, puis passer le résultat à pandas. Python sait déjà parler à une base SQLite : le module `sqlite3` est fourni avec lui. Ce chapitre montre comment le faire sans danger.
:::

:::objectifs
- Ouvrir une base, envoyer une requête et lire la réponse.
- Passer les valeurs à part, avec des `?`.
- Ajouter des lignes, valider ou annuler.
- Charger une requête dans pandas et contrôler le résultat.
:::

Dans l'app, `ouvrir()` donne une connexion à une copie neuve de la base du cours. Sur ton ordinateur, tu écrirais `sqlite3.connect('marche.db')`.

## Parler à une base {#S2}

:::definition id=def-connexion titre="Connexion et résultat"
Une connexion relie ton programme à une base. `lien.execute(q)` envoie la requête `q`. Le résultat se lit ligne par ligne : `fetchone()` rend la suivante, `fetchall()` toutes celles qui restent, dans une liste. Chaque ligne est un n-uplet. Un résultat ne se lit qu'une fois.
:::

```python
from base import ouvrir
lien = ouvrir()
q = "SELECT nom FROM titres"
r = lien.execute(q)
for ligne in r:
    print(ligne[0])
```

:::point id=P1 type=nombre reponse="12"
Une requête trouve 12 lignes de 3 colonnes. Combien d'éléments a la liste rendue par `fetchall()` ?
:::

## Des valeurs à part {#S3}

:::definition id=def-parametre titre="Paramètre"
Un `?` dans la requête réserve la place d'une valeur. Les valeurs arrivent à part, dans un n-uplet : `lien.execute(q, (pays,))`. Il en faut autant que de `?`, dans le même ordre.
:::

:::propriete id=prop-injection titre="Pourquoi ne jamais coller"
Si l'on colle un texte dans une requête, une apostrophe de ce texte ferme la chaîne de caractères. La suite est alors lue comme du SQL. Avec un `?`, la base reçoit la requête déjà complète, et compare la valeur telle quelle.
:::

:::attention
Une f-string colle, elle aussi. Pour une seule valeur, n'oublie pas la virgule : `(pays,)`.
:::

:::point id=P2 type=nombre reponse="2"
Combien de valeurs faut-il fournir avec `SELECT nom FROM titres WHERE pays = ? AND prix < ?` ?
:::

## Ajouter, valider, annuler {#S4}

:::definition id=def-transaction titre="Transaction"
Une transaction est un groupe de changements que la base accepte en entier, ou pas du tout. `lien.commit()` les valide. `lien.rollback()` annule tout ce qui n'a pas été validé.
:::

`INSERT INTO table (colonnes) VALUES (?, ?)` ajoute une ligne. `UPDATE table SET colonne = ? WHERE …` modifie. `DELETE FROM table WHERE …` efface. Sans `WHERE`, les deux dernières touchent toute la table.

:::point id=P3 type=nombre reponse="105"
Une table a 100 lignes. Un programme en ajoute 5, valide, en ajoute 3, puis appelle `rollback`. Combien de lignes contient-elle ?
:::

## De la base à pandas {#S5}

:::definition id=def-readsql titre="Charger une requête"
`pd.read_sql_query(q, lien)` envoie la requête et rend une table pandas. `NULL` y devient `NaN`. Les valeurs à part se donnent avec `params=(…)`.
:::

La base filtre et résume mieux que pandas sur de grandes tables, car rien ne voyage. pandas prend le relais pour les calculs fins et les graphiques.

:::point id=P4 type=nombre reponse="5"
Une base contient 8 000 entreprises de 5 secteurs. Tu charges dans pandas le prix moyen par secteur, calculé par la base. Combien de lignes a la table ?
:::

## Comme un quant {#S6}

:::exemple titre="Charger, puis contrôler"
Tu charges les ordres dans pandas. Quels contrôles fais-tu avant le premier calcul ?

--- solution ---

Je compare `len(t)` avec `SELECT COUNT(*)`. Je compare la somme d'une colonne calculée des deux côtés. Je compte les `NaN` de chaque colonne utile, puis je regarde les types.
:::

:::methode titre="Un programme qui parle à une base"
1. La requête dans un nom, avec des `?`.
2. Les valeurs dans un n-uplet.
3. Le filtre et le résumé dans la base.
4. Un contrôle : lignes, somme, cases vides.
5. `commit` une seule fois, quand tout est juste.
:::

**Ton tour.** Dans le programme de la section 2, demande aussi le prix, et affiche les deux valeurs de chaque ligne.

## Récapitulatif {#S7}

:::resume
- `execute`, puis `fetchall` : une liste de n-uplets.
- Les valeurs passent par des `?`, jamais collées.
- `commit` valide, `rollback` annule.
- `read_sql_query` : de la base à pandas.
- Résumer dans la base, analyser dans pandas.
:::

:::references
- [python-sqlite3-fr] couvre : la connexion, les paramètres `?` et les transactions ; traduction partielle.
- [sqlite-select] couvre : les requêtes de lecture ; en anglais.
:::
