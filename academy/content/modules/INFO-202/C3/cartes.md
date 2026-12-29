## Le total a doublé {#S1}

:::mission ref=K01 kp=INFO-202.C3:jointure retour=S6 figure=double titre="Mille euros, deux fois Nina"
Un seul ordre, deux lignes de cliente.
--- apres ---
Une **jointure** forme tous les couples qui remplissent la condition. Un doublon d'un côté multiplie les lignes de l'autre.
:::

:::predire ref=K02 kp=INFO-202.C3:jointure titre="Quatre ordres, quatre noms"
Les ordres n'ont que des numéros. On va chercher les noms.
--- apres ---
Chaque ligne du résultat réunit un ordre et son entreprise.
:::

## Réunir deux tables {#S2}

:::classer ref=K03 kp=INFO-202.C3:jointure titre="Combien de couples ?"
4 ordres, 5 entreprises.
:::

:::carte ref=K04 kp=INFO-202.C3:jointure lire=def-jointure titre="La condition"
Le lien entre les deux tables.
:::

:::piege ref=K05 kp=INFO-202.C3:jointure confiance=oui titre="Quel numéro ?"
Une colonne toute simple.
--- apres ---
Quand deux tables ont une colonne du même nom, écris `table.colonne`.
:::

:::exemple ref=K06/1 kp=INFO-202.C3:jointure pourquoi_apres=1 titre="Deux fois d'un côté, cinq de l'autre"
Un code écrit 2 fois à gauche, 5 fois à droite.
--- etape but="La première ligne de gauche" ---
Elle trouve 5 lignes à droite.
--- etape but="La seconde" ---
5 autres couples.
--- etape but="En tout" ---
$2 \times 5 = 10$ lignes.
:::

:::carte ref=K07 kp=INFO-202.C3:jointure titre="Le montant d'un ordre"
La quantité et le prix ne sont pas dans la même table.
:::

:::recap refs=P1,K06/2 kp=INFO-202.C3:jointure titre="Compter les couples"
:::

## Garder les absents {#S3}

:::predire ref=K09 kp=INFO-202.C3:externe titre="Boréal, sans aucun ordre"
Elle est pourtant dans la table des entreprises.
--- apres ---
`JOIN` ne garde que les couples. `LEFT JOIN` garde aussi les lignes de gauche restées seules.
:::

:::carte ref=K10 kp=INFO-202.C3:externe lire=def-left titre="La table de gauche"
Une ligne par ordre, et les solitaires.
:::

:::classer ref=K13 kp=INFO-202.C3:externe titre="Avec, ou sans les absents ?"
Relis bien chaque demande.
:::

:::estompe ref=K11 kp=INFO-202.C3:externe montrer=2 titre="Trouver ce qui manque"
**L'idée** : garder tout le monde, puis chercher les cases vides.
--- etape but="Garder tout le monde" ---
Les entreprises à gauche, avec `LEFT JOIN`.
--- etape but="Relier" ---
La même condition `ON` qu'avant.
--- etape but="Garder les vides" ---
Une entreprise sans ordre n'a pas de numéro d'ordre.
:::

:::recap refs=P2,K12/1 kp=INFO-202.C3:externe titre="Les couples et les solitaires"
:::

## Regrouper {#S4}

:::predire ref=K14 kp=INFO-202.C3:groupes titre="Combien de prix ?"
Cinq lignes, une case vide.
--- apres ---
`COUNT(*)` compte les lignes, `COUNT(prix)` compte les prix connus.
:::

:::classer ref=K16 kp=INFO-202.C3:groupes titre="Compter, additionner, comparer"
Une fonction par question.
:::

:::carte ref=K15 kp=INFO-202.C3:groupes lire=def-groupes figure=groupes titre="Un total par client"
Quatre ordres, deux clients.
:::

:::estompe ref=K19 kp=INFO-202.C3:groupes montrer=2 titre="Une moyenne par secteur"
**L'idée** : former les groupes, puis résumer chacun.
--- etape but="Les groupes" ---
`GROUP BY secteur` : un groupe par secteur.
--- etape but="Le nom du résultat" ---
`AS moyenne`.
--- etape but="Le résumé" ---
La moyenne des prix de chaque groupe.
:::

:::piege ref=K18 kp=INFO-202.C3:groupes confiance=oui titre="La quantité d'Omar"
Deux ordres, une seule ligne.
--- apres ---
Dans une requête groupée, toute colonne est soit dans `GROUP BY`, soit dans une fonction comme `SUM`.
:::

:::recap refs=P3,K17/1 kp=INFO-202.C3:groupes titre="Une ligne par groupe"
:::

## Filtrer les groupes {#S5}

:::predire ref=K20 kp=INFO-202.C3:having titre="Au moins deux"
Un nouveau mot, après `GROUP BY`.
--- apres ---
`WHERE` choisit des lignes, `HAVING` choisit des groupes.
:::

:::classer ref=K21 kp=INFO-202.C3:having titre="Ligne ou groupe ?"
De quoi parle la condition ?
:::

:::piege ref=K23 kp=INFO-202.C3:having confiance=oui titre="Une erreur bien connue"
La condition semble pourtant claire.
--- apres ---
Un total n'existe qu'après `GROUP BY`.
:::

:::carte ref=K22 kp=INFO-202.C3:having titre="Six morceaux"
Du premier mot au dernier.
:::

:::carte ref=K24 kp=INFO-202.C3:having titre="Les gros clients"
Une condition sur un total.
:::

:::recap refs=P4,K25/1 kp=INFO-202.C3:having titre="Qui reste ?"
:::

## Comme un quant {#S6}

:::carte ref=K29 kp=INFO-202.C3:jointure titre="Le contrôle à faire"
Nina était comptée deux fois.
:::

:::carte ref=K27 kp=INFO-202.C3:having titre="Trouver les doublons"
Avant la jointure, de préférence.
:::

:::carte ref=K26 kp=INFO-202.C3:jointure titre="Le montant par secteur"
Tout le chapitre en une requête.
:::

:::carte ref=K30 kp=INFO-202.C3:groupes titre="Deux façons de compter"
L'étoile, ou la colonne.
:::

:::recap refs=K28/1 kp=INFO-202.C3:jointure titre="Un total trop beau"
:::
