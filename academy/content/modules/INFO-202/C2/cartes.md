## Une entreprise a disparu {#S1}

:::mission ref=K01 kp=INFO-202.C2:inconnu retour=S6 figure=disparue titre="Tout sauf 40"
Cinq entreprises, une seule condition.
--- apres ---
`WHERE` ne garde que les lignes où la condition est **vraie**. Avec une valeur inconnue, elle ne l'est jamais.
:::

:::predire ref=K02 kp=INFO-202.C2:filtres titre="Au-dessus de 50"
Un nouveau mot, sur la quatrième ligne.
--- apres ---
`SELECT` choisit les colonnes. `WHERE` choisit les lignes.
:::

## Choisir des lignes {#S2}

:::classer ref=K03 kp=INFO-202.C2:filtres titre="Trois conditions"
Égal, plus petit, différent.
:::

:::carte ref=K04 kp=INFO-202.C2:filtres lire=def-where titre="L'énergie seulement"
À toi d'écrire la condition.
:::

:::piege ref=K06 kp=INFO-202.C2:filtres confiance=oui titre="Françaises et suisses"
La phrase est claire. La requête aussi ?
--- apres ---
Le « et » d'une phrase devient souvent un `OR`. Demande-toi ce qu'**une seule ligne** doit remplir.
:::

:::exemple ref=K05/1 kp=INFO-202.C2:filtres pourquoi_apres=1 titre="Compter avec OR"
20 entreprises en Italie, 15 dans la santé, 6 dans les deux.
--- etape but="Les deux groupes" ---
$20 + 15 = 35$.
--- etape but="Ce qui est compté deux fois" ---
Les 6 entreprises italiennes de la santé.
--- etape but="Le résultat" ---
$35 - 6 = 29$ lignes.
:::

:::estompe ref=K07 kp=INFO-202.C2:filtres montrer=2 titre="Deux conditions"
**L'idée** : une condition par ligne, un mot entre les deux.
--- etape but="La première" ---
`WHERE secteur = 'énergie'`.
--- etape but="Le mot de liaison" ---
Les deux doivent être vraies : `AND`.
--- etape but="La seconde" ---
Le prix, sous 50.
:::

:::piege ref=K08 kp=INFO-202.C2:filtres confiance=oui titre="Une banque à 80 €"
Trois conditions à la suite, sans parenthèses.
--- apres ---
Dès que tu mélanges `AND` et `OR`, mets des parenthèses.
:::

:::recap refs=P1,K05/2 kp=INFO-202.C2:filtres titre="Compter les lignes"
:::

## Listes, bornes et motifs {#S3}

:::predire ref=K10 kp=INFO-202.C2:motifs titre="Une liste de pays"
Deux pays entre parenthèses.
--- apres ---
`IN` : la valeur est-elle dans la liste ?
:::

:::carte ref=K11 kp=INFO-202.C2:motifs lire=def-motifs titre="De 25 à 60"
Attention aux bornes.
:::

:::classer ref=K13 kp=INFO-202.C2:motifs titre="Que trouve ce motif ?"
Regarde où se trouve le `%`.
:::

:::carte ref=K14 kp=INFO-202.C2:motifs titre="Un « o » quelque part"
Au début, au milieu ou à la fin.
:::

:::recap refs=P2,K12/1 kp=INFO-202.C2:motifs titre="Bornes comprises"
:::

## Les valeurs inconnues {#S4}

:::piege ref=K15 kp=INFO-202.C2:inconnu confiance=oui titre="Égal à NULL"
Trois prix manquent. On les cherche.
--- apres ---
`IS NULL`, sans signe égal. Aucune erreur ne te prévient, si tu l'oublies.
:::

:::classer ref=K24 kp=INFO-202.C2:inconnu titre="Eiger sort-elle ?"
Même entreprise, trois conditions.
:::

:::carte ref=K16 kp=INFO-202.C2:inconnu lire=prop-null titre="Les cases vides"
Deux mots suffisent.
:::

:::recap refs=P3,K25/1 kp=INFO-202.C2:inconnu titre="Ni d'un côté, ni de l'autre"
:::

## Trier et couper {#S5}

:::predire ref=K17 kp=INFO-202.C2:tri titre="Du plus petit au plus grand"
Un filtre, puis un tri.
--- apres ---
Le tri vient après le filtre, et ne change pas la table.
:::

:::estompe ref=K18 kp=INFO-202.C2:tri montrer=2 titre="Les deux plus chères"
**L'idée** : mettre les plus chères en haut, puis couper.
--- etape but="Trier" ---
`ORDER BY prix` range du plus petit au plus grand.
--- etape but="Retourner" ---
`DESC` met le plus grand en haut.
--- etape but="Couper" ---
`LIMIT` garde les premières lignes.
:::

:::carte ref=K19 kp=INFO-202.C2:tri figure=etapes titre="Cinq morceaux"
Un ordre fixe, à savoir par cœur.
:::

:::piege ref=K22 kp=INFO-202.C2:tri confiance=oui titre="Toujours dans le même ordre"
Dix essais, dix fois pareil.
--- apres ---
Ce que l'on observe n'est pas ce qui est promis. Si l'ordre compte, écris `ORDER BY`.
:::

:::carte ref=K20 kp=INFO-202.C2:tri titre="Sans répétition"
Un mot de plus après `SELECT`.
:::

:::recap refs=P4,K21/1 kp=INFO-202.C2:tri titre="Trier, dédoublonner"
:::

## Comme un quant {#S6}

:::carte ref=K26 kp=INFO-202.C2:inconnu titre="Cinquante lignes manquent"
Deux requêtes devaient tout couvrir.
:::

:::carte ref=K23 kp=INFO-202.C2:tri titre="La moins chère, vraiment ?"
Un résultat étrange, sans erreur.
:::

:::carte ref=K28 kp=INFO-202.C2:tri titre="La moins chère, pour de bon"
Écarte d'abord les inconnus.
:::

:::carte ref=K29 kp=INFO-202.C2:tri titre="Dix banques"
Qui passe en premier : le filtre, ou la coupe ?
:::

:::recap refs=K30 kp=INFO-202.C2:tri titre="Deux tris à la fois"
:::
