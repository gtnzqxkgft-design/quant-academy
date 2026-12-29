## Un nom bien étrange {#S1}

:::mission ref=K01 kp=INFO-202.C4:parametres retour=S6 titre="Douze caractères"
Le programme fait confiance à ce que l'on tape.
--- apres ---
Un texte collé dans une requête devient du SQL : c'est une **injection**. On envoie donc la requête d'un côté, et les valeurs de l'autre.
:::

:::predire ref=K02 kp=INFO-202.C4:connexion titre="La première ligne"
Python envoie la requête, la base répond.
--- apres ---
Une ligne de la base arrive toujours dans un **n-uplet**.
:::

## Parler à une base {#S2}

:::classer ref=K03 kp=INFO-202.C4:connexion figure=trajet titre="Trois gestes"
Ouvrir, demander, lire.
:::

:::carte ref=K04 kp=INFO-202.C4:connexion lire=def-connexion titre="Des noms, tout simplement"
On ouvre chaque n-uplet.
:::

:::piege ref=K06 kp=INFO-202.C4:connexion confiance=oui titre="Lire deux fois"
Le même appel, répété.
--- apres ---
Un résultat déjà lu est vide, sans erreur. Garde la liste dans un nom.
:::

:::recap refs=P1,K05/1 kp=INFO-202.C4:connexion titre="Des lignes et des valeurs"
:::

## Des valeurs à part {#S3}

:::estompe ref=K07 kp=INFO-202.C4:parametres montrer=2 titre="Le point d'interrogation"
**L'idée** : la requête garde une place vide, la valeur arrive à côté.
--- etape but="La place" ---
`WHERE pays = ?`, sans apostrophes.
--- etape but="La valeur" ---
Un n-uplet : `(p,)`, avec sa virgule.
--- etape but="L'envoi" ---
`execute` reçoit les deux.
:::

:::predire ref=K08 kp=INFO-202.C4:parametres titre="Le même visiteur"
Il tape exactement le même texte.
--- apres ---
Une valeur passée à part n'est jamais lue comme du SQL.
:::

:::classer ref=K09 kp=INFO-202.C4:parametres titre="Sûre, ou pas ?"
Cherche ce qui est collé.
:::

:::piege ref=K11 kp=INFO-202.C4:parametres confiance=oui titre="Madame D'Alba"
Une cliente tout à fait ordinaire.
--- apres ---
Les paramètres protègent des attaques, et des noms ordinaires.
:::

:::recap refs=P2,K10/1 kp=INFO-202.C4:parametres titre="Une valeur par place"
:::

## Ajouter, valider, annuler {#S4}

:::predire ref=K12 kp=INFO-202.C4:ecrire titre="L'ordre envolé"
Aucune erreur, hier soir.
--- apres ---
Un changement reste provisoire jusqu'à `commit`. `rollback` l'annule.
:::

:::carte ref=K13 kp=INFO-202.C4:ecrire lire=def-transaction titre="Tout effacer, puis revenir"
Un effacement, sans validation.
:::

:::carte ref=K14 kp=INFO-202.C4:ecrire titre="Un nouvel ordre"
Trois places, trois valeurs.
:::

:::piege ref=K15 kp=INFO-202.C4:ecrire confiance=oui titre="Cent euros en route"
Le courant est coupé au mauvais moment.
--- apres ---
Les écritures qui vont ensemble se valident ensemble.
:::

:::carte ref=K17 kp=INFO-202.C4:ecrire titre="Un ajout bien fait"
Quand vérifier ?
:::

:::recap refs=P3,K16/1 kp=INFO-202.C4:ecrire titre="Ce qui reste"
:::

## De la base à pandas {#S5}

:::predire ref=K18 kp=INFO-202.C4:tables titre="Une requête, une table"
Cinq lignes, et combien de colonnes ?
--- apres ---
`read_sql_query` rend une table prête à l'emploi. Regarde sa forme aussitôt.
:::

:::carte ref=K19 kp=INFO-202.C4:tables lire=def-readsql titre="Charger les ordres"
Quoi, et à qui ?
:::

:::carte ref=K20 kp=INFO-202.C4:tables titre="Que devient NULL ?"
Le prix d'Eiger voyage.
:::

:::classer ref=K21 kp=INFO-202.C4:tables titre="Dans la base, ou dans pandas ?"
50 millions de lignes.
:::

:::exemple ref=K22/1 kp=INFO-202.C4:tables pourquoi_apres=1 titre="La place en mémoire"
2 millions de lignes de 5 nombres.
--- etape but="Une ligne" ---
$5 \times 8 = 40$ octets.
--- etape but="Toute la table" ---
$2 \times 40 = 80$ millions d'octets.
--- etape but="En mégaoctets" ---
80 Mo.
:::

:::recap refs=P4,K22/2 kp=INFO-202.C4:tables titre="Charger peu"
:::

## Comme un quant {#S6}

:::carte ref=K26 kp=INFO-202.C4:parametres titre="« On est entre nous »"
Trois collègues, aucun pirate.
:::

:::carte ref=K24 kp=INFO-202.C4:tables titre="Six cents lignes de moins"
Aucun message d'erreur.
:::

:::estompe ref=K25 kp=INFO-202.C4:tables montrer=2 titre="Deux chemins, un total"
**L'idée** : faire calculer le même total des deux côtés.
--- etape but="Charger" ---
`read_sql_query` rend la table des ordres.
--- etape but="Demander le total à la base" ---
`SUM(quantite)`, lu avec `fetchone`.
--- etape but="Le demander à pandas" ---
La même somme, sur la colonne chargée.
:::

:::carte ref=K29 kp=INFO-202.C4:ecrire titre="Une panne à la ligne 6 000"
Que retrouve-t-on dans la table ?
:::

:::recap refs=K27,K30/1 kp=INFO-202.C4:tables titre="Filtrer, puis charger"
:::
