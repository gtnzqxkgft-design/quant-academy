## Douze mille euros sortis de nulle part {#S1}

:::mission ref=K01 kp=INFO-105.C4:fusion retour=S6 titre="Un total qui grossit"
Une fusion, aucun message, 12 000 € de plus.
--- apres ---
Une clé répétée à droite **multiplie** les lignes de gauche. Le total grossit en silence : on compte les lignes avant et après.
:::

:::predire ref=K02 kp=INFO-105.C4:grouper titre="Ville et jour"
Quatre ventes, deux clés.
--- apres ---
Avec deux clés, chaque **couple** qui existe forme un groupe.
:::

## Regrouper par plusieurs clés {#S2}

:::classer ref=K03 kp=INFO-105.C4:grouper titre="Un nombre par quoi ?"
Trois questions sur la même table.
:::

:::carte ref=K04 kp=INFO-105.C4:grouper lire=def-groupes titre="Une liste de clés"
Deux clés, entre crochets.
:::

:::carte ref=K05 kp=INFO-105.C4:grouper titre="Deux résumés à la fois"
Un nombre de ventes, et la plus grosse.
:::

:::piege ref=K06 kp=INFO-105.C4:grouper confiance=oui titre="La moyenne des moyennes"
Deux fonds d'un côté, huit de l'autre.
--- apres ---
On repart des totaux, ou on pondère par la taille de chaque groupe.
:::

:::recap refs=P1,K26 kp=INFO-105.C4:grouper titre="Compter les groupes"
:::

## Résumer ou rendre à chaque ligne {#S3}

:::carte ref=K07 kp=INFO-105.C4:rendre titre="Un total en face de chaque vente"
De quoi as-tu besoin pour diviser ?
:::

:::predire ref=K08 kp=INFO-105.C4:rendre figure=rendre titre="Trois lignes entrent"
Combien de nombres sortent ?
--- apres ---
`sum` résume le groupe. `transform('sum')` rend le total à chacune de ses lignes.
:::

:::estompe ref=K09 kp=INFO-105.C4:rendre montrer=2 titre="La part de chaque vente"
**L'idée** : mettre le total de la ville en face de chaque vente, puis diviser.
--- etape but="Les groupes" ---
Un groupe par ville.
--- etape but="La division" ---
La vente, divisée par le total de sa ville.
--- etape but="Le total rendu" ---
Un total sur chaque ligne.
:::

:::classer ref=K10 kp=INFO-105.C4:rendre titre="Combien de lignes à la fin ?"
Une par groupe, une par ligne, ou une seule.
:::

:::piege ref=K11 kp=INFO-105.C4:rendre confiance=oui titre="La moyenne du secteur"
Quinze ans de données dans un seul groupe.
--- apres ---
Un groupe qui mélange les dates mélange le passé et l'avenir. On ajoute la date dans les clés.
:::

:::recap refs=P2,K29/1 kp=INFO-105.C4:rendre titre="Une part, un secteur"
:::

## Table longue, table large {#S4}

:::classer ref=K12 kp=INFO-105.C4:forme figure=formes titre="Longue ou large ?"
Les mêmes prix, deux rangements.
:::

:::predire ref=K13 kp=INFO-105.C4:forme titre="Croiser deux colonnes"
Trois prix, deux dates, deux actions.
--- apres ---
Un tableau croisé a une case pour chaque couple, même si le prix n'existe pas.
:::

:::estompe ref=K14 kp=INFO-105.C4:forme montrer=2 titre="De la longue à la large"
**L'idée** : dire ce qui devient une ligne, ce qui devient une colonne, et ce qui remplit les cases.
--- etape but="La table longue" ---
Un jour, une action, un prix par ligne.
--- etape but="Les cases" ---
`values` : le prix.
--- etape but="Lignes et colonnes" ---
Un jour par ligne, une action par colonne.
:::

:::exemple ref=K17/1 kp=INFO-105.C4:forme pourquoi_apres=1 titre="Du tableau à la liste"
Un tableau de 7 jours et 3 villes.
--- etape but="Une ligne du tableau" ---
Elle contient 3 températures.
--- etape but="Tout le tableau" ---
$7 \times 3 = 21$ températures.
--- etape but="La table longue" ---
Une température par ligne : 21 lignes.
:::

:::piege ref=K15 kp=INFO-105.C4:forme confiance=oui titre="Deux prix pour une case"
La table longue contient un doublon.
--- apres ---
`pivot_table` fait la moyenne sans prévenir. `pivot`, lui, s'arrête quand deux lignes veulent la même case.
:::

:::carte ref=K16 kp=INFO-105.C4:forme titre="De la liste à la corrélation"
Cinq gestes, un seul bon ordre.
:::

:::recap refs=P3,K28 kp=INFO-105.C4:forme titre="La bonne forme"
:::

## Fusionner sans multiplier {#S5}

:::predire ref=K18 kp=INFO-105.C4:fusion figure=croiser titre="Deux fois deux"
Le client 7 est répété des deux côtés.
--- apres ---
Chaque ligne de gauche rencontre **toutes** les lignes de droite de même clé.
:::

:::classer ref=K20 kp=INFO-105.C4:fusion titre="Un ou plusieurs ?"
Gauche, puis droite.
:::

:::carte ref=K19 kp=INFO-105.C4:fusion lire=def-validate titre="Refuser les doublons"
Un arrêt net plutôt qu'un total faux.
:::

:::carte ref=K21 kp=INFO-105.C4:fusion titre="Les ventes sans fiche"
Une colonne dit d'où vient chaque ligne.
:::

:::piege ref=K22 kp=INFO-105.C4:fusion confiance=oui titre="La même banque"
Deux écritures, une seule entreprise.
--- apres ---
Une clé se compare lettre par lettre. On nettoie, puis on compte les lignes sans correspondance.
:::

:::recap refs=P4,K23/1 kp=INFO-105.C4:fusion titre="Compter avant de croire"
:::

## Comme un quant {#S6}

:::carte ref=K24 kp=INFO-105.C4:fusion titre="Le contrôle d'une ligne"
Juste après la fusion.
:::

:::carte ref=K27 kp=INFO-105.C4:rendre titre="Un score neutre"
Comparer une action à ses voisines, le même jour.
:::

:::carte ref=K25 kp=INFO-105.C4:fusion titre="Le bénéfice du trimestre"
Aucun doublon, et pourtant.
:::

:::carte ref=K31 kp=INFO-105.C4:fusion titre="Le secteur d'aujourd'hui"
Des prix de 2015, une table de cette année.
:::

:::recap refs=K30/1 kp=INFO-105.C4:fusion titre="Toutes les ventes"
:::
