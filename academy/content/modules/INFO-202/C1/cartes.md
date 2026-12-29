## Trois cent quarante adresses {#S1}

:::mission ref=K01 kp=INFO-202.C1:tables retour=S6 figure=grand titre="Un client déménage"
Un seul grand tableau, bien rempli.
--- apres ---
Une information répétée finit par se contredire. Une **base de données** range chaque information à un seul endroit.
:::

:::predire ref=K02 kp=INFO-202.C1:tables titre="De haut en bas"
Une entreprise par ligne.
--- apres ---
Une **table** a un nom, des colonnes fixées à l'avance, et autant de lignes que l'on veut.
:::

## Lire une table {#S2}

:::classer ref=K04 kp=INFO-202.C1:tables titre="Quel type ?"
Entier, à virgule, ou texte.
:::

:::carte ref=K05 kp=INFO-202.C1:tables lire=def-table titre="Une case sans prix"
Quatre lettres à la place d'un nombre.
:::

:::piege ref=K06 kp=INFO-202.C1:tables confiance=oui titre="La moyenne des cinq prix"
Quatre nombres et un `NULL`.
--- apres ---
`NULL` est ignoré par les moyennes et les sommes. Demande-toi toujours combien il en manque.
:::

:::recap refs=P1,K03/1 kp=INFO-202.C1:tables titre="Lignes et cases"
:::

## Ta première requête {#S3}

:::predire ref=K07 kp=INFO-202.C1:premiere titre="Trois lignes, une question"
Une demande presque en anglais courant.
--- apres ---
Une **requête** décrit ce que tu veux. La base se charge de le trouver.
:::

:::carte ref=K08 kp=INFO-202.C1:premiere lire=def-requete titre="À toi d'écrire"
Une ligne manque.
:::

:::piege ref=K10 kp=INFO-202.C1:premiere confiance=oui titre="Lire, ou modifier ?"
Tu n'as demandé que deux colonnes.
--- apres ---
`SELECT` ne modifie rien. Essaie, trompe-toi, recommence.
:::

:::estompe ref=K11 kp=INFO-202.C1:premiere montrer=2 titre="Calculer dans la requête"
**L'idée** : écrire le calcul à la place d'une colonne.
--- etape but="La colonne de départ" ---
`prix` contient le prix de chaque ligne.
--- etape but="Le nom du résultat" ---
`AS cible` baptise la nouvelle colonne.
--- etape but="Le calcul" ---
Le double du prix.
:::

:::carte ref=K12 kp=INFO-202.C1:premiere titre="L'ordre des mots"
SQL est strict sur ce point.
:::

:::recap refs=P2 kp=INFO-202.C1:premiere titre="Compter les colonnes"
:::

## Des clés {#S4}

:::predire ref=K13 kp=INFO-202.C1:cles titre="Deux fois Delta"
Même nom, deux entreprises.
--- apres ---
La **clé primaire** identifie une ligne, et une seule.
:::

:::classer ref=K14 kp=INFO-202.C1:cles titre="Bonne ou mauvaise clé ?"
Unique, remplie, stable.
:::

:::carte ref=K15 kp=INFO-202.C1:cles lire=def-cles figure=lien titre="Un 3 dans une autre table"
Il ne compte rien. Il montre.
:::

:::piege ref=K17 kp=INFO-202.C1:cles confiance=oui titre="L'entreprise 99"
Un simple nombre dans une colonne de nombres.
--- apres ---
Une clé étrangère doit montrer une ligne qui **existe**.
:::

:::recap refs=P3,K16/1 kp=INFO-202.C1:cles titre="Uniques ou répétées"
:::

## Plusieurs tables {#S5}

:::predire ref=K19 kp=INFO-202.C1:doublons titre="Le même déménagement"
Cette fois, deux tables.
--- apres ---
Séparer les sujets supprime les répétitions. Les clés gardent le lien.
:::

:::exemple ref=K21/1 kp=INFO-202.C1:doublons pourquoi_apres=1 titre="Des adresses en trop"
700 opérations, 35 clients.
--- etape but="Ce qui est écrit" ---
700 adresses, une par ligne.
--- etape but="Ce qui suffirait" ---
35 adresses, une par client.
--- etape but="En trop" ---
$700 - 35 = 665$.
:::

:::estompe ref=K20 kp=INFO-202.C1:doublons montrer=0 titre="Séparer un grand tableau"
**L'idée** : se demander de quoi parle chaque colonne.
--- etape but="L'adresse" ---
Elle décrit quelqu'un.
--- etape but="Le montant" ---
Il décrit un mouvement.
--- etape but="Le lien" ---
Un numéro commun.
:::

:::piege ref=K22 kp=INFO-202.C1:doublons confiance=oui titre="Une ligne de moins"
Une petite opération, effacée.
--- apres ---
Dans un tableau unique, effacer un fait peut en effacer un autre, sans prévenir.
:::

:::recap refs=P4 kp=INFO-202.C1:doublons titre="Une seule adresse"
:::

## Comme un quant {#S6}

:::carte ref=K23 kp=INFO-202.C1:doublons titre="« C'est trop compliqué »"
Un collègue préfère son grand tableau.
:::

:::carte ref=K24 kp=INFO-202.C1:doublons titre="Les ordres du jour"
Que sait vraiment la table `ordres` ?
:::

:::carte ref=K26 kp=INFO-202.C1:premiere titre="Vendre un peu moins cher"
Un calcul et un nom.
:::

:::carte ref=K27 kp=INFO-202.C1:cles titre="Une entreprise change de nom"
Il était pourtant unique.
:::

:::recap refs=K30,K29/1 kp=INFO-202.C1:doublons titre="Clés et cases"
:::
