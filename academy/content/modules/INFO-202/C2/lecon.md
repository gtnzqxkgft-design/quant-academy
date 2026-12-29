## Une entreprise a disparu {#S1}

:::presentation
Une table de marché peut avoir des millions de lignes. Tu n'en veux que quelques-unes : les banques, les moins chères, celles dont le nom contient un mot. Ce chapitre montre comment filtrer, chercher, trier et couper, et pourquoi une valeur inconnue peut faire disparaître une ligne sans prévenir.
:::

:::objectifs
- Écrire des conditions avec `WHERE`, `AND` et `OR`.
- Chercher dans une liste, entre deux bornes, ou selon un motif.
- Prévoir ce que devient une valeur inconnue.
- Trier, couper et retirer les répétitions.
:::

Les données sont celles du chapitre 1, toutes inventées : Alba (énergie, France, 40), Boréal (banque, Suède, 25), Cobalt (énergie, France, 60), Delta (santé, Italie, 90) et Eiger (banque, Suisse, prix inconnu).

## Choisir des lignes {#S2}

:::definition id=def-where titre="Filtre"
`WHERE condition` garde les lignes où la condition est vraie. On compare avec `=`, `<>` (différent), `<`, `<=`, `>` et `>=`. Un texte se met entre apostrophes. `AND` demande deux conditions à la fois, `OR` se contente d'une seule. `AND` se lit avant `OR` : des parenthèses changent cet ordre.
:::

```python
from base import lire
q = """
SELECT nom, prix
FROM titres
WHERE secteur = 'énergie'
  AND prix < 50
"""
lire(q)
```

:::point id=P1 type=nombre reponse="2"
Dans la table du chapitre, combien de lignes donne `WHERE pays = 'France'` ?
:::

## Listes, bornes et motifs {#S3}

:::definition id=def-motifs titre="Trois raccourcis"
- `pays IN ('Suède', 'Suisse')` : la valeur est dans la liste.
- `prix BETWEEN 25 AND 60` : de 25 à 60, les deux bornes comprises. La petite borne s'écrit d'abord.
- `nom LIKE '%o%'` : le nom contient un « o ». Le signe `%` remplace n'importe quelle suite de lettres, même vide.

`NOT` devant `IN`, `BETWEEN` ou `LIKE` donne le contraire.
:::

:::point id=P2 type=nombre reponse="3"
Des prix valent 30, 40, 50, 60 et 70. Combien en garde `BETWEEN 40 AND 60` ?
:::

## Les valeurs inconnues {#S4}

:::propriete id=prop-null titre="Une comparaison sans réponse"
Comparer une valeur à `NULL` ne donne ni vrai, ni faux. La ligne n'est donc gardée ni par `prix > 50`, ni par `prix <= 50`, ni par `prix <> 40`. Pour chercher les cases vides, on écrit `prix IS NULL`. Pour les écarter, `prix IS NOT NULL`.
:::

:::attention
`prix = NULL` ne trouve rien, et aucun message ne le signale.
:::

:::point id=P3 type=nombre reponse="7"
Une table a 20 entreprises : 8 prix sont inconnus, et 5 dépassent 50 €. Combien de lignes donne `WHERE prix <= 50` ?
:::

## Trier et couper {#S5}

:::definition id=def-tri titre="Ordre et limite"
`ORDER BY prix` trie du plus petit au plus grand, `ORDER BY prix DESC` du plus grand au plus petit. Une seconde colonne départage les égalités. `LIMIT n` garde les $n$ premières lignes. `SELECT DISTINCT` retire les lignes répétées.
:::

Une requête s'écrit dans cet ordre : `SELECT`, `FROM`, `WHERE`, `ORDER BY`, `LIMIT`. Sans `ORDER BY`, l'ordre des lignes n'est pas garanti.

:::point id=P4 type=nombre reponse="60"
Les prix sont 40, 25, 60 et 90. Après `ORDER BY prix DESC`, quel prix est sur la deuxième ligne ?
:::

## Comme un quant {#S6}

:::exemple titre="Un premier tri d'actions"
Tu veux les cinq banques les moins chères, parmi les prix connus. Écris la requête.

--- solution ---

`SELECT nom, prix FROM titres WHERE secteur = 'banque' AND prix IS NOT NULL ORDER BY prix LIMIT 5`. Le filtre écarte les autres secteurs et les prix inconnus, le tri met les moins chères en haut, la limite garde cinq lignes.
:::

:::methode titre="Vérifier un filtre"
1. Compte les lignes que garde la condition.
2. Compte celles que garde la condition contraire.
3. Compte les `NULL` de la colonne.
4. Additionne : tu dois retrouver toutes les lignes de la table.
:::

**Ton tour.** Dans le programme de la section 2, remplace `AND` par `OR`. Prévois le résultat, puis lance.

## Récapitulatif {#S7}

:::resume
- `WHERE` choisit les lignes.
- `AND` avant `OR` : mets des parenthèses.
- `IN`, `BETWEEN` (bornes comprises), `LIKE` avec `%`.
- `IS NULL`, jamais `= NULL`.
- Pas d'ordre promis sans `ORDER BY`.
:::

:::references
- [sqlite-select] couvre : `WHERE`, `ORDER BY`, `LIMIT` et `DISTINCT` ; en anglais.
:::
