## Un salaire de rêve {#S1}

:::mission ref=K01 kp=INFO-106.C2:centre retour=S2 titre="Un salaire de rêve"
L'annonce ne ment pas. Et pourtant.
--- apres ---
Une seule valeur extrême déplace la **moyenne**. Neuf personnes sur dix peuvent être en dessous.
:::

:::predire ref=K02 kp=INFO-106.C2:centre titre="Le milieu de la file"
Dix personnes, de la moins payée à la mieux payée.
--- apres ---
**Médiane** : autant de monde au-dessous qu'au-dessus.
:::

## Moyenne ou médiane {#S2}

:::estompe ref=K03 kp=INFO-106.C2:centre montrer=0 titre="Un très mauvais vendredi"
**L'idée** : la même semaine, avec et sans son pire jour.
--- etape but="Le milieu" ---
Range d'abord.
--- etape but="La moyenne" ---
Cinq jours.
--- etape but="Sans le krach" ---
Quatre jours.
:::

:::piege ref=K04 kp=INFO-106.C2:centre confiance=oui titre="Dix fois pire"
Regarde sa place, pas sa valeur.
--- apres ---
Une erreur énorme change-t-elle la médiane ? Non, tant que l'ordre reste le même.
:::

:::carte ref=K06 kp=INFO-106.C2:centre titre="La médiane en Python"
Que faut-il faire avant de prendre le milieu ?
:::

:::recap refs=P1,K05/1 kp=INFO-106.C2:centre titre="Deux milieux"
:::

## Mesurer les secousses {#S3}

:::predire ref=K07 kp=INFO-106.C2:ecart figure=fonds titre="Deux fonds, une moyenne"
Lequel te laisse dormir ?
--- apres ---
L'**écart type** mesure la distance typique à la moyenne.
:::

:::estompe ref=K08 kp=INFO-106.C2:ecart montrer=0 titre="Un écart type à la main"
**L'idée** : une moyenne de carrés, puis une racine.
--- etape but="La moyenne" ---
Trois jours.
--- etape but="Les carrés" ---
Écarts : −3, 0, +3.
--- etape but="L'écart type" ---
Divise par 2, puis racine.
:::

:::manipuler ref=K11 kp=INFO-106.C2:ecart modele=fonction famille=trinome a=3 b=-6 c=21 x=-3 x_min=-4 x_max=5 x_pas=1 y_min=0 y_max=100 nom_x="centre" nom_y="somme des carrés" sans=racines,delta,sommet,formule titre="Le centre idéal"
Déplace le centre, cran par cran.
:::

:::exemple ref=K09/2 kp=INFO-106.C2:ecart pourquoi_apres=1 titre="Cinq jours de bourse"
Somme des carrés des écarts : 16, sur 5 jours.
--- etape but="La division" ---
$16 \div 4 = 4$ : un jour de moins.
--- etape but="La racine" ---
$\sqrt{4} = 2$ %.
:::

:::carte ref=K10 kp=INFO-106.C2:ecart titre="Un jour de moins"
D'où vient la moyenne ?
:::

:::carte ref=K12 kp=INFO-106.C2:ecart titre="Le réglage que tout le monde oublie"
Trois lettres et un f.
:::

:::recap refs=P2,K09/1 kp=INFO-106.C2:ecart titre="Deux écarts types"
:::

## Du pire au meilleur {#S4}

:::predire ref=K13 kp=INFO-106.C2:quantile titre="La file des jours"
Le pire jour est devant.
--- apres ---
Un **quantile** est une place dans la file, donnée en part des jours.
:::

:::classer ref=K14 kp=INFO-106.C2:quantile titre="Trois places dans la file"
Où se trouve chacune ?
:::

:::estompe ref=K15 kp=INFO-106.C2:quantile montrer=0 figure=file titre="Vingt jours rangés"
**L'idée** : compter depuis la gauche.
--- etape but="Une part" ---
Un dixième de vingt.
--- etape but="Les grosses pertes" ---
−3 compris.
--- etape but="Le milieu" ---
Entre le dixième et le onzième.
:::

:::piege ref=K18 kp=INFO-106.C2:quantile confiance=oui titre="Le pire est-il là ?"
Et les jours placés avant ?
--- apres ---
Un quantile donne-t-il la pire perte ? Il compte les jours pires. Il ne dit rien de leur taille.
:::

:::carte ref=K17 kp=INFO-106.C2:quantile titre="Compter, puis lire"
Une part devient un numéro de place.
:::

:::recap refs=P3,K16/1 kp=INFO-106.C2:quantile titre="Combien de jours pires ?"
:::

## D'un jour à une année {#S5}

:::predire ref=K19 kp=INFO-106.C2:annee titre="252 petites secousses"
Certaines s'annulent.
--- apres ---
Moyenne : **fois** le nombre de jours. Écart type : fois sa **racine**.
:::

:::estompe ref=K20 kp=INFO-106.C2:annee montrer=0 titre="Une année de 256 jours"
**L'idée** : deux règles différentes.
--- etape but="La moyenne" ---
Fois 256.
--- etape but="L'écart type" ---
Fois 16.
--- etape but="Le rapport" ---
Ce que l'on gagne pour chaque point de risque.
:::

:::piege ref=K22 kp=INFO-106.C2:annee confiance=oui titre="Quand les jours se suivent"
Les secousses s'annulent-elles autant ?
--- apres ---
La racine marche-t-elle toujours ? Seulement si les jours sont indépendants.
:::

:::carte ref=K23 kp=INFO-106.C2:annee titre="Le résumé d'une année"
Deux nombres, deux règles.
:::

:::recap refs=P4,K21/1 kp=INFO-106.C2:annee titre="Aller et retour"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=INFO-106.C2:quantile lire=def-quantile titre="Le quantile, étape par étape"
Que faut-il nettoyer d'abord ?
:::

:::piege ref=K26 kp=INFO-106.C2:centre confiance=oui titre="« 12 % en moyenne »"
Et le client ordinaire ?
--- apres ---
Une moyenne suffit-elle ? Sans la médiane, un seul succès peut cacher trente-neuf échecs.
:::

:::carte ref=K27 kp=INFO-106.C2:ecart titre="Deux outils, deux réponses"
Compte les jours.
:::

:::carte ref=K28 kp=INFO-106.C2:quantile titre="La moitié du milieu"
Attention au signe.
:::

:::carte ref=K29 kp=INFO-106.C2:annee titre="Une perte, combien d'écarts types ?"
Ramène d'abord la volatilité à un jour.
:::

:::recap refs=K30/1,K30/2 kp=INFO-106.C2:annee titre="Une année de moyennes"
:::
