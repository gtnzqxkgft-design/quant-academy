## Vingt patients faciles {#S1}

:::mission ref=K01 kp=IA-301.C5:plis retour=S2 titre="Vingt patients faciles"
Un hôpital, cent dossiers, pas un de plus.
--- apres ---
**Une note dépend de qui passe l'examen.** En faisant tourner les rôles, chaque exemple note une fois et apprend les autres fois. La note finale tremble beaucoup moins.
:::

:::predire ref=K02 kp=IA-301.C5:tri titre="Qui range le mieux ?"
Deux modèles, quatre notes. Ne regarde pas seulement la plus grande.
--- apres ---
Souvent, on veut seulement savoir **qui passer en premier**. La valeur de la note importe peu : l'ordre suffit.
:::

## Chacun son tour {#S2}

:::exemple ref=K03/3 kp=IA-301.C5:plis figure=plis pourquoi_apres=1 titre="Trois plis"
90 exemples, trois parts.
--- etape but="La taille d'un pli" ---
$90 / 3 = 30$.
--- etape but="Ceux qui apprennent" ---
$90 - 30 = 60$. On recommence trois fois, avec un autre pli qui note. Au total, les 90 exemples ont tous noté, sans jamais noter ce qu'ils avaient appris.
:::

:::carte ref=K04 kp=IA-301.C5:plis titre="Une seule note"
Cinq tours, cinq erreurs. On annonce quoi ?
:::

:::carte ref=K05 kp=IA-301.C5:plis titre="Dans quel ordre ?"
Un seul geste mal placé, et la note ne vaut plus rien.
:::

:::carte ref=K06 kp=IA-301.C5:plis titre="Distribuer les cartes"
Un, deux, trois, un, deux, trois…
:::

:::piege ref=K07 kp=IA-301.C5:plis confiance=oui titre="« Le meilleur des cinq »"
Ils sont là, tous les cinq, déjà entraînés.
--- apres ---
Combien de plis choisir ? **Cinq ou dix, le plus souvent.** Davantage de plis, c'est plus d'exemples pour apprendre à chaque tour, et plus d'heures de calcul.
:::

:::recap refs=P1,K03/1 kp=IA-301.C5:plis titre="Les plis"
:::

## Noter un nombre {#S3}

:::exemple ref=K08/3 kp=IA-301.C5:mesure pourquoi_apres=1 titre="Sans les signes"
Erreurs : +6, −1, +8.
--- etape but="Enlever les signes" ---
6, 1 et 8. Une erreur dans l'autre sens reste une erreur.
--- etape but="La moyenne" ---
$15 / 3 = 5$. Elle se lit dans l'unité de départ : « on se trompe de 5 jours, en moyenne ».
:::

:::estompe ref=K09 kp=IA-301.C5:mesure montrer=0 titre="Deux notes pour une liste"
**L'idée** : la même liste, avec et sans carrés.
--- etape but="Sans carré" ---
Une moyenne toute simple.
--- etape but="Avec carré" ---
Carrés, moyenne, racine.
--- etape but="La comparaison" ---
Quelle erreur pèse le plus dans la seconde ?
:::

:::exemple ref=K10/3 kp=IA-301.C5:mesure pourquoi_apres=1 titre="Le R²"
Ton erreur : 5. Celle de la moyenne : 50.
--- etape but="Ce qui reste" ---
$5 / 50 = 0{,}1$.
--- etape but="Ce que tu as gagné" ---
$1 - 0{,}1 = 0{,}9$. Tu as effacé 90 % de l'erreur de départ. Le R² te compare donc toujours à quelqu'un qui n'a rien regardé.
:::

:::manipuler modele=fonction famille=affine ref=K11 kp=IA-301.C5:mesure titre="Là où il ne sert plus" m=-0.04 p=1 x=2 x_min=0 x_max=40 x_pas=1 y_min=-1 y_max=1.2 nom_x="ton erreur" nom_y="R²" nom_zero="il ne sert plus" sans=formule masquer=racines
Fais grandir ton erreur. Le R² descend. Où passe-t-il sous zéro ?
--- apres ---
Au-delà de ce point, **ton modèle fait pire que la moyenne**. Le R² devient négatif, et ce n'est pas une erreur de calcul.
:::

:::carte ref=K12 kp=IA-301.C5:mesure titre="Dix jours, un contrat"
Choisis la mesure en pensant à la facture.
:::

:::piege ref=K13 kp=IA-301.C5:mesure confiance=oui titre="« Un pour cent »"
Le contrat est sur la table, le stylo aussi.
--- apres ---
Quelle réponse toute bête comparer ? **Hier, la moyenne, ou la même semaine l'an dernier.** Prends la meilleure des trois.
:::

:::recap refs=P2,K08/2 kp=IA-301.C5:mesure titre="Les erreurs"
:::

## Noter un classement {#S4}

:::exemple ref=K14/3 kp=IA-301.C5:tri pourquoi_apres=1 titre="Une note exigeante"
Précision 0,8. Rappel 0,2.
--- etape but="En haut" ---
$2 \times 0{,}8 \times 0{,}2 = 0{,}32$.
--- etape but="En bas" ---
$0{,}8 + 0{,}2 = 1$, donc F1 vaut 0,32. La moyenne ordinaire dirait 0,5. F1 reste près de la plus faible des deux : on ne cache pas un mauvais rappel derrière une belle précision.
:::

:::estompe ref=K15 kp=IA-301.C5:tri montrer=2 titre="Tous les duels"
**L'idée** : chaque malade affronte chaque personne saine.
--- etape but="Faire les duels" ---
Deux boucles, l'une dans l'autre.
--- etape but="Compter les victoires" ---
Un point si le malade est devant, un demi en cas d'égalité.
--- etape but="Diviser" ---
Par le nombre de duels.
:::

:::carte ref=K16 kp=IA-301.C5:tri titre="Compter les duels gagnés"
Combien de rencontres possibles ?
:::

:::carte ref=K17 kp=IA-301.C5:tri titre="Un sur deux"
Une note de 0,5. Bonne, ou mauvaise ?
:::

:::classer ref=K18 kp=IA-301.C5:tri titre="Quelle mesure ?"
Demande-toi toujours ce qui se passe après.
:::

:::piege ref=K19 kp=IA-301.C5:tri confiance=oui titre="« 0,95 »"
Un beau nombre, et une conclusion de trop.
--- apres ---
Et comment trouver ce seuil ? **Donne un prix à chaque erreur, puis cherche le total le plus bas**, sur la validation.
:::

:::recap refs=P3,K16/2 kp=IA-301.C5:tri titre="Le classement"
:::

## Ne pas se mentir {#S5}

:::exemple ref=K20/3 kp=IA-301.C5:honnete pourquoi_apres=1 titre="La note tremble"
50 % de bonnes réponses, 100 exemples.
--- etape but="Sous la racine" ---
$50 \times 50 / 100 = 25$.
--- etape but="La racine" ---
5 points. Un autre tirage donnerait facilement 45 ou 55. Pour diviser ce tremblement par deux, il faut quatre fois plus d'exemples.
:::

:::carte ref=K21 kp=IA-301.C5:honnete titre="Un point d'écart"
84 contre 85. Le podium est-il sûr ?
:::

:::carte ref=K22 kp=IA-301.C5:honnete titre="Mardi, mercredi, jeudi"
Les jours se suivent. Et tes plis ?
:::

:::carte ref=K23 kp=IA-301.C5:honnete figure=temps titre="Avancer dans le temps"
Le passé grandit, le jour noté avance.
:::

:::carte ref=K24 kp=IA-301.C5:honnete titre="Dix radios chacun"
Cinq cents images, cinquante visages.
:::

:::carte ref=K25 kp=IA-301.C5:honnete titre="Vingt colonnes sur cinq mille"
Tout est fait dans l'ordre… ou presque.
:::

:::piege ref=K26 kp=IA-301.C5:honnete confiance=oui titre="« Plus besoin de test »"
Les plis ont tourné, la note est belle.
--- apres ---
Et si l'on n'a vraiment pas assez d'exemples ? **On met une validation croisée dans une autre** : celle de l'intérieur choisit, celle de l'extérieur juge.
:::

:::recap refs=P4,K20/1 kp=IA-301.C5:honnete titre="L'honnêteté"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-301.C5:plis titre="« C'est quoi ? »"
Une phrase pour le geste, une pour la raison.
--- apres ---
Ajoute la limite avant qu'on te la demande : **« Si les données ont une date, je ne mélange pas. »**
:::

:::predire ref=K28 kp=IA-301.C5:mesure titre="« Négatif ? »"
Il pose la question avec un petit sourire.
--- apres ---
Donne la suite du raisonnement : **« Je vérifie alors que ces exemples ressemblent à ceux que j'ai appris. »**
:::

:::carte ref=K29 kp=IA-301.C5:tri titre="« Une simple moyenne ? »"
0,9 et 0,1. Que dirait la moyenne ?
:::

:::carte ref=K30 kp=IA-301.C5:honnete titre="« Honnête ? »"
La question qui sépare les sérieux des autres.
:::

:::recap refs=K20/2,K04/2 kp=IA-301.C5:honnete titre="Avant de partir"
:::
