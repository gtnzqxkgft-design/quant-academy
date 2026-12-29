## Onze semaines d'avance {#S1}

:::presentation
Tu sais lire une base. Ici, tu en dessines une : une petite base de marchés, avec des sociétés, des cours et des comptes. Les choix faits au début décident de tout le reste. Une date oubliée suffit à rendre une stratégie de Bourse merveilleuse sur le papier, et ruineuse en vrai.
:::

:::objectifs
- Choisir les tables et leurs clés.
- Écrire des contraintes qui refusent les erreurs.
- Créer un index utile, et savoir ce qu'il coûte.
- Garder les dates de publication et les versions.
:::

Toutes les sociétés de ce chapitre sont inventées.

## Dessiner les tables {#S2}

:::definition id=def-create titre="Créer une table"
`CREATE TABLE cours (titre_id INTEGER, jour TEXT, prix REAL)` crée une table vide. Chaque colonne a un nom et un type : `INTEGER` pour un nombre entier, `REAL` pour un nombre à virgule, `TEXT` pour un texte.
:::

| Table | Une ligne par | Colonnes |
|---|---|---|
| `societes` | société | id, code, nom, secteur, entrée, sortie |
| `cours` | société et jour | société, jour, prix |
| `comptes` | société, année et version | société, année, publication, bénéfice |

:::point id=P1 type=nombre reponse="3"
Combien de tables faut-il pour des sociétés, leurs cours quotidiens et leurs comptes annuels ?
:::

## Interdire les erreurs {#S3}

:::definition id=def-contrainte titre="Contraintes"
Une contrainte est une règle écrite dans la table. `NOT NULL` refuse une case vide. `UNIQUE` refuse une valeur répétée. `CHECK (…)` refuse ce qui ne respecte pas une condition. `REFERENCES` demande que la ligne citée existe dans l'autre table.
:::

:::definition id=def-composee titre="Clé composée"
Une clé primaire peut réunir plusieurs colonnes : `PRIMARY KEY (titre_id, jour)`. C'est alors le couple qui ne doit pas se répéter.
:::

:::attention
Dans SQLite, les règles `REFERENCES` ne sont vérifiées qu'après `PRAGMA foreign_keys = ON`, à chaque connexion.
:::

:::point id=P2 type=nombre reponse="1"
La clé est `(titre_id, jour)`. Combien de lignes la table peut-elle avoir pour le titre 7 et le 4 mai 2026 ?
:::

## Répondre vite {#S4}

:::definition id=def-index titre="Index"
Un index est une liste triée des valeurs d'une ou plusieurs colonnes, avec la place de chaque ligne. `CREATE INDEX i_cours ON cours (titre_id, jour)` en crée un. La base y cherche en écartant la plupart des lignes à chaque étape, au lieu de tout lire.
:::

Un index prend de la place et ralentit chaque ajout. On en crée pour les recherches fréquentes. `EXPLAIN QUERY PLAN` montre si la base s'en sert : `SEARCH` quand elle cherche, `SCAN` quand elle lit tout.

:::point id=P3 type=nombre reponse="10"
Une liste triée a 1 024 noms. En écartant la moitié à chaque étape, combien d'étapes pour n'en garder qu'un ?
:::

## Dates et versions {#S5}

:::propriete id=met-dates titre="Les dates en texte"
Écrites année-mois-jour, avec deux chiffres pour le mois et le jour, les dates se trient dans l'ordre du temps : `2025-12-08` vient avant `2026-03-09`.
:::

:::propriete id=prop-publication titre="Ce que l'on savait"
Un chiffre de comptes a une période et un jour de publication. Pour savoir ce qui était connu à une date, on garde les lignes publiées au plus tard ce jour-là, puis la plus récente. Une correction est une nouvelle ligne.
:::

:::attention
Garde aussi les sociétés disparues, avec leur date de sortie. Une base de survivantes donne des résultats trop beaux.
:::

:::point id=P4 type=nombre reponse="12"
Le résultat 2024, 12 millions d'euros, est publié en février 2025. Le résultat 2025, 15 millions, est publié le 20 mars 2026. Quel est le dernier résultat connu le 1er mars 2026, en millions d'euros ?
:::

## Comme un quant {#S6}

:::exemple titre="Relire le schéma d'un autre"
On te donne une table `comptes(societe, annee, benefice)`. Que demandes-tu ?

--- solution ---

Je demande le jour de publication, l'unité et la monnaie du bénéfice, et ce que l'on fait des corrections. Je demande aussi si les sociétés disparues sont là. Sans ces réponses, je n'utilise pas la table pour tester une stratégie.
:::

:::methode titre="Concevoir une base"
1. Les questions auxquelles elle doit répondre.
2. Une table par sujet, avec sa clé.
3. Les contraintes, avant le premier chargement.
4. Deux dates pour chaque chiffre publié.
5. Les index des recherches fréquentes.
6. Une phrase de documentation par colonne : sens, unité, source.
:::

**Ton tour.** Dessine sur papier la base de ta bibliothèque de films : les tables, leurs clés, et trois contraintes.

## Récapitulatif {#S7}

:::resume
- Un sujet et un rythme : une table.
- Les règles s'écrivent dans la table : clé composée, `NOT NULL`, `CHECK`.
- Un index : chercher vite, ajouter un peu moins vite.
- Deux dates : la période et la publication.
- On garde les versions et les disparues.
:::

:::references
- [sqlite-select] couvre : les requêtes de lecture utilisées ici ; en anglais.
- [python-sqlite3-fr] couvre : `executescript`, les paramètres et `rowcount` ; traduction partielle.
:::
