## Trois cent quarante adresses {#S1}

:::presentation
Les prix, les clients et les ordres d'une banque vivent dans des bases de données. On leur parle avec un langage simple et très demandé en entretien : SQL. Ce premier chapitre montre comment les données sont rangées en tables, comment des clés relient ces tables, et comment poser tes premières questions.
:::

:::objectifs
- Lire une table : lignes, colonnes, types, valeurs absentes.
- Écrire une requête `SELECT … FROM …`.
- Reconnaître une clé primaire et une clé étrangère.
- Expliquer pourquoi l'on sépare les données en plusieurs tables.
:::

Toutes les entreprises, tous les clients et tous les prix de ce module sont inventés.

## Lire une table {#S2}

Voici la table `titres`, qui sert dans tout le module :

| id | nom | secteur | pays | prix |
|---|---|---|---|---|
| 1 | Alba | énergie | France | 40 |
| 2 | Boréal | banque | Suède | 25 |
| 3 | Cobalt | énergie | France | 60 |
| 4 | Delta | santé | Italie | 90 |
| 5 | Eiger | banque | Suisse | NULL |

:::definition id=def-table titre="Table"
Une table contient des lignes, qui décrivent chacune une chose, et des colonnes, qui ont un nom et un type : `INTEGER` (entier), `REAL` (à virgule), `TEXT` (texte). Une case sans valeur connue contient `NULL`. Ce n'est ni zéro, ni un texte vide.
:::

:::point id=P1 type=nombre reponse="5"
Combien de lignes de données contient la table `titres` ci-dessus ?
:::

## Ta première requête {#S3}

:::definition id=def-requete titre="Requête de lecture"
`SELECT colonnes FROM table` renvoie les colonnes demandées, dans l'ordre demandé. L'étoile `*` les demande toutes. `AS` donne un nom à un calcul. `LIMIT n` garde au plus $n$ lignes. Une requête de lecture ne modifie jamais la table.
:::

Dans l'app, `lire` envoie ta requête à la base et affiche le résultat :

```python
from base import lire
q = """
SELECT nom, prix
FROM titres
LIMIT 3
"""
lire(q)
```

Les mots de SQL s'écrivent souvent en majuscules. C'est une habitude, pas une obligation.

:::point id=P2 type=nombre reponse="3"
Combien de colonnes renvoie `SELECT nom, pays, prix FROM titres` ?
:::

## Des clés {#S4}

:::definition id=def-cles titre="Deux sortes de clés"
La **clé primaire** identifie chaque ligne d'une table : toujours remplie, jamais répétée. Une **clé étrangère** contient la clé primaire d'une ligne d'une autre table. Elle peut se répéter.
:::

La table `ordres` montre les entreprises grâce à `titre_id` :

| id | titre_id | client | quantite |
|---|---|---|---|
| 1 | 1 | Nina | 10 |
| 2 | 3 | Omar | 5 |
| 3 | 1 | Omar | 20 |
| 4 | 4 | Nina | 2 |

L'ordre 2 porte sur l'entreprise dont l'`id` vaut 3 : Cobalt.

:::attention
Une bonne clé ne veut rien dire. Un nom, une adresse ou un prix peuvent changer : il faudrait alors changer toutes les lignes qui les utilisent.
:::

:::point id=P3 type=nombre reponse="1"
Dans une table, combien de lignes au plus peuvent avoir un `id` donné, si `id` est la clé primaire ?
:::

## Plusieurs tables {#S5}

:::propriete id=prop-separer titre="Une information, un seul endroit"
Quand une information est répétée, il faut corriger toutes ses copies, elle disparaît avec la dernière ligne qui la contient, et deux copies peuvent se contredire. On range donc chaque sujet dans sa table, et on garde le lien avec des clés.
:::

:::exemple titre="Séparer un fichier de ventes"
Un fichier contient : date, produit, prix du produit, magasin, ville du magasin, quantité. Quelles tables proposes-tu ?

--- solution ---

`produits` (id, nom, prix), `magasins` (id, nom, ville) et `ventes` (id, date, produit_id, magasin_id, quantite). La ville est écrite une fois par magasin.
:::

:::point id=P4 type=nombre reponse="1"
Un client a 40 opérations. Les clients ont leur propre table. Combien de lignes corrige-t-on quand il déménage ?
:::

## Comme un quant {#S6}

:::methode titre="Découvrir une base inconnue"
1. Fais la liste des tables.
2. Regarde quelques lignes de chacune avec `LIMIT 5`.
3. Repère les clés primaires, puis les colonnes en `_id`.
4. Dessine les flèches entre les tables.
5. Compte les `NULL` des colonnes dont tu as besoin.
:::

**Ton tour.** Change la requête de la section 3 : demande le nom et le prix multiplié par 1,1, sous le nom `cible`.

## Récapitulatif {#S7}

:::resume
- Une ligne : une chose. Une colonne : une information, un type.
- `NULL` : valeur inconnue, pas zéro.
- `SELECT` choisit les colonnes, `FROM` la table.
- Clé primaire : unique. Clé étrangère : un lien.
- Une information, un seul endroit.
:::

:::references
- [sqlite-select] couvre : la commande `SELECT`, avec `AS` et `LIMIT` ; en anglais.
:::
