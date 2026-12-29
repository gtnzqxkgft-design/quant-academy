## Onze semaines d'avance {#S1}

:::mission ref=K01 kp=INFO-202.C5:temps retour=S6 titre="Une base qui sait tout trop tôt"
Le test de la stratégie est magnifique. Trop.
--- apres ---
Une base financière garde deux dates : la période dont parle un chiffre, et le jour où il a été **publié**.
:::

:::predire ref=K03 kp=INFO-202.C5:schema titre="Combien de tables ?"
Des sociétés, des prix, des comptes.
--- apres ---
Un sujet, une table. Ce qui ne change pas au même rythme se sépare.
:::

## Dessiner les tables {#S2}

:::classer ref=K02 kp=INFO-202.C5:schema figure=tables titre="À quel rythme ?"
Chaque jour, chaque année, presque jamais.
:::

:::carte ref=K04 kp=INFO-202.C5:schema lire=def-create titre="Créer la table des cours"
Un nom et un type par colonne.
:::

:::carte ref=K05/1 kp=INFO-202.C5:schema titre="La taille de la table"
Compte avant de créer.
:::

:::piege ref=K06 kp=INFO-202.C5:schema confiance=oui titre="Une colonne par société"
C'est ainsi que beaucoup de tableurs sont faits.
--- apres ---
Dans une base, on ajoute des lignes tous les jours, et des colonnes presque jamais.
:::

:::recap refs=P1,K05/2 kp=INFO-202.C5:schema titre="Un sujet, une table"
:::

## Interdire les erreurs {#S3}

:::predire ref=K07 kp=INFO-202.C5:contraintes titre="Le fichier chargé deux fois"
Cela arrive à tout le monde.
--- apres ---
Une **contrainte** est une règle que la base vérifie à chaque ajout.
:::

:::classer ref=K08 kp=INFO-202.C5:contraintes titre="Quelle règle ?"
Trois erreurs, trois contraintes.
:::

:::carte ref=K09 kp=INFO-202.C5:contraintes lire=def-composee titre="La clé des cours"
Qu'est-ce qui ne doit pas se répéter ?
:::

:::estompe ref=K10 kp=INFO-202.C5:contraintes montrer=2 titre="Un seul prix par jour"
**L'idée** : écrire la règle dans la table, puis charger sans crainte.
--- etape but="Les colonnes" ---
Le titre, le jour, le prix.
--- etape but="L'ajout prudent" ---
`INSERT OR IGNORE` saute ce que la table refuse.
--- etape but="La règle" ---
Une clé faite de deux colonnes.
:::

:::piege ref=K12 kp=INFO-202.C5:contraintes confiance=oui titre="« Je vérifierai plus tard »"
Le chargement irait plus vite.
--- apres ---
Une règle à l'entrée coûte peu. Une erreur trouvée six mois après coûte cher.
:::

:::recap refs=P2,K11/1 kp=INFO-202.C5:contraintes titre="Charger sans doubler"
:::

## Répondre vite {#S4}

:::predire ref=K13 kp=INFO-202.C5:index titre="L'annuaire"
Mille pages, un nom.
--- apres ---
Un **index** est une liste triée. Trier une fois permet de chercher vite, mille fois.
:::

:::exemple ref=K14/2 kp=INFO-202.C5:index figure=coupes pourquoi_apres=1 titre="Couper en deux"
Une liste triée de 32 noms.
--- etape but="Première coupe" ---
Il reste 16 noms.
--- etape but="On continue" ---
8, puis 4, puis 2, puis 1.
--- etape but="Le compte" ---
5 coupes, car $2^5 = 32$.
:::

:::carte ref=K15 kp=INFO-202.C5:index lire=def-index titre="Quel index ?"
Regarde les conditions de la requête.
:::

:::carte ref=K17 kp=INFO-202.C5:index titre="Demander son plan à la base"
Elle cherche, ou elle lit tout ?
:::

:::piege ref=K18 kp=INFO-202.C5:index confiance=oui titre="Trié par quoi, d'abord ?"
Tous les prix du 4 mai.
--- apres ---
Un index sur deux colonnes aide d'abord ceux qui connaissent la première.
:::

:::recap refs=P3,K14/1 kp=INFO-202.C5:index titre="La moitié, à chaque fois"
:::

## Dates et versions {#S5}

:::carte ref=K19 kp=INFO-202.C5:temps lire=met-dates titre="Écrire une date"
Un tri de textes doit donner l'ordre du temps.
:::

:::predire ref=K20 kp=INFO-202.C5:temps titre="La plus petite date"
Trois dates, à la française.
--- apres ---
Un texte se compare caractère par caractère, en partant de la gauche.
:::

:::classer ref=K21 kp=INFO-202.C5:temps figure=deuxdates titre="Laquelle des deux dates ?"
La période, ou la publication.
:::

:::estompe ref=K22 kp=INFO-202.C5:temps montrer=2 titre="Ce que l'on savait ce jour-là"
**L'idée** : ne garder que ce qui était publié, puis prendre le plus récent.
--- etape but="Les données" ---
Trois années, chacune avec son jour de publication.
--- etape but="La question" ---
Un jour, donné à part avec un `?`.
--- etape but="Le filtre" ---
Publié avant ce jour, le plus récent d'abord.
:::

:::piege ref=K24 kp=INFO-202.C5:temps confiance=oui titre="La société disparue"
Elle n'est plus cotée depuis trois ans.
--- apres ---
Une base qui oublie les disparues ne montre que des succès.
:::

:::recap refs=P4,K25/1 kp=INFO-202.C5:temps titre="Vivantes et disparues"
:::

## Comme un quant {#S6}

:::carte ref=K23 kp=INFO-202.C5:temps titre="Un résultat corrigé"
15, puis 13.
:::

:::carte ref=K26 kp=INFO-202.C5:schema titre="Ranger un calcul ?"
Deux colonnes suffisent à le retrouver.
:::

:::carte ref=K27 kp=INFO-202.C5:contraintes titre="Un prix négatif"
Ta règle disait que c'était impossible.
:::

:::carte ref=K30 kp=INFO-202.C5:temps titre="Dans quel ordre ?"
De la page blanche à la base.
:::

:::recap refs=K29,K28/1 kp=INFO-202.C5:index titre="Avant d'utiliser une base"
:::
