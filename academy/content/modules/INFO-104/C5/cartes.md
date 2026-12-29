## Le total qui double {#S1}

:::mission ref=K01 kp=INFO-104.C5:fusion retour=S6 titre="Un nom en trop"
Une table de positions, une table de secteurs.
--- apres ---
Rapprocher deux tables est le geste le plus utile de pandas, et le plus dangereux. Il se contrôle avant et après.
:::

:::predire ref=K02 kp=INFO-104.C5:decaler titre="Chaque jour et sa veille"
Trois prix, deux comparaisons.
--- apres ---
`pct_change` calcule tous les rendements d'une colonne de prix.
:::

## Comparer avec la veille {#S2}

:::exemple ref=K03/1 kp=INFO-104.C5:decaler pourquoi_apres=1 titre="Combien d'écarts ?"
Quatre prix : 10, 11, 12, 15.
--- etape but="Le premier jour" ---
Pas de veille : la case reste vide.
--- etape but="Les suivants" ---
De 10 à 11, de 11 à 12, de 12 à 15 : trois rendements.
:::

:::carte ref=K04 kp=INFO-104.C5:decaler lire=def-decaler titre="Décaler, soustraire"
Deux mots pour parler de la veille.
:::

:::estompe ref=K07 kp=INFO-104.C5:decaler montrer=2 titre="Des prix à la courbe"
**L'idée** : des prix, des rendements, puis 100 € qui suivent le mouvement.
--- etape but="Les rendements" ---
`pct_change`, sur toute la série.
--- etape but="Le premier jour" ---
`fillna(0)` : il ne s'est encore rien passé.
--- etape but="Enchaîner" ---
Les facteurs, multipliés depuis le début.
:::

:::carte ref=K05 kp=INFO-104.C5:decaler figure=fenetre titre="Une fenêtre qui roule"
Toujours le même nombre de jours, toujours les derniers.
:::

:::piege ref=K08 kp=INFO-104.C5:decaler confiance=oui titre="La stratégie trop belle"
Elle achète les jours de hausse.
--- apres ---
Chaque signal doit être décalé avant de toucher un rendement. C'est la faute la plus fréquente des premiers tests de stratégie.
:::

:::recap refs=P1,K06/1 kp=INFO-104.C5:decaler titre="Cases vides, cases pleines"
:::

## Mettre dans l'ordre {#S3}

:::predire ref=K09 kp=INFO-104.C5:trier titre="Et les étiquettes ?"
Trois lignes à ranger.
--- apres ---
Trier déplace des lignes entières. L'étiquette fait partie de la ligne.
:::

:::piege ref=K10 kp=INFO-104.C5:trier confiance=oui titre="La ligne 0"
La table est triée, tu veux la première.
--- apres ---
Après un tri ou un filtre, les étiquettes 0, 1, 2 ne suivent plus la place. `reset_index(drop=True)` les refait.
:::

:::carte ref=K11 kp=INFO-104.C5:trier titre="Les meilleures d'abord"
Un classement, puis une coupe.
:::

:::classer ref=K12 kp=INFO-104.C5:trier titre="Trois rangements"
Des valeurs, des étiquettes, ou seulement le haut.
:::

:::recap refs=P2,K13/1 kp=INFO-104.C5:trier titre="Le haut du classement"
:::

## Regrouper {#S4}

:::predire ref=K14 kp=INFO-104.C5:grouper titre="Un paquet par nom"
Trois lignes, deux noms.
--- apres ---
C'est la question « **par** quoi ? » : par secteur, par mois, par client.
:::

:::classer ref=K15 kp=INFO-104.C5:grouper titre="Total, nombre, moyenne"
Les paquets sont faits. Que leur demander ?
:::

:::estompe ref=K16 kp=INFO-104.C5:grouper montrer=2 titre="Le total par secteur"
**L'idée** : faire les paquets, choisir une colonne, poser une question.
--- etape but="La question" ---
Un total : `sum`.
--- etape but="Le résultat" ---
Un nombre par secteur, rendu en dictionnaire.
--- etape but="Les paquets" ---
Par `s`, sur la colonne `v`.
:::

:::carte ref=K20 kp=INFO-104.C5:grouper lire=def-grouper titre="Une série par groupes"
Que reste-t-il des anciennes lignes ?
:::

:::piege ref=K18/1 kp=INFO-104.C5:grouper confiance=oui titre="La moyenne des moyennes"
Deux secteurs, deux moyennes.
--- apres ---
Après un regroupement, on ne sait plus combien de lignes portait chaque nombre. Demande aussi `count()`.
:::

:::carte ref=K19 kp=INFO-104.C5:grouper titre="Du jour au mois"
Une date coupée fait un très bon paquet.
:::

:::recap refs=P3,K17/1 kp=INFO-104.C5:grouper titre="Par nom"
:::

## Fusionner {#S5}

:::predire ref=K21 kp=INFO-104.C5:fusion titre="Deux tables, un nom"
Des quantités d'un côté, des prix de l'autre.
--- apres ---
`merge` travaille par nom, comme l'alignement, mais entre des tables entières.
:::

:::carte ref=K22 kp=INFO-104.C5:fusion lire=prop-fusion titre="La position sans prix"
Un seul réglage change.
:::

:::classer ref=K23 kp=INFO-104.C5:fusion titre="Que refuses-tu de perdre ?"
Trois réglages, trois promesses.
:::

:::carte ref=K25 kp=INFO-104.C5:fusion titre="Le contrôle d'avant"
Un nom, une ligne : à vérifier.
:::

:::carte ref=K26 kp=INFO-104.C5:fusion titre="La valeur par secteur"
Fusionner, puis regrouper.
:::

:::recap refs=P4,K24/1 kp=INFO-104.C5:fusion titre="Combien de lignes ?"
:::

## Comme un quant {#S6}

:::carte ref=K30 kp=INFO-104.C5:fusion titre="Quatre gestes"
Dont deux contrôles.
:::

:::carte ref=K28 kp=INFO-104.C5:decaler titre="Le plus bas de la courbe"
Cinq lignes en désordre.
:::

:::carte ref=K27 kp=INFO-104.C5:decaler titre="Acheter le lendemain"
Ta première stratégie, sans tricher.
:::

:::piege ref=K29 kp=INFO-104.C5:grouper confiance=oui titre="Le meilleur jour de la semaine"
Un regroupement, un gagnant.
--- apres ---
Regrouper fabrique toujours un premier. La question est de savoir s'il le restera.
:::

:::recap refs=K18/2,K24/2 kp=INFO-104.C5:grouper titre="Groupes et doublons"
:::
